# Compilers, UB & Formal Verification (`258` constraints)

> Strict aliasing, Rustonomicon UB, memory ordering & SMT/spec loopholes  
> Pillar: [Computing, Math & Security](README.md) · [Root](../../README.md)

## Tier S — Hard Laws, Proofs, Filings, Recalls, Exploits & Precedents (158)

### `COMP-006` — compiler_backend_testing (`PRIMARY`)
- **DON'T:** Do NOT rely on generic end-to-end fuzzing or unconstrained IR mutations to test compiler backend code generation and instruction selection.
- **WHEN:** When fuzzing complex compiler backends such as LLVM instruction selection across mature targets.
- **WHY:** Unconstrained mutations fail IR validity checks before reaching code generation, and end-to-end fuzzing lacks visibility into backend instruction-selection execution, failing to achieve coverage in complex backend components.
- **PROOF:** In "IRFuzzer: Specialized Fuzzing for LLVM Backend Code Generation", combining validity-constrained IR mutations (structured control flow, vector types, function definitions) with instruction-selection instrumentation across 29 mature LLVM backend targets uncovered 74 confirmed upstream LLVM bugs (49 fixed, 5 backported to LLVM 15). ([source](http://arxiv.org/abs/2402.05256v2))

### `COMP-007` — compiler_fault_localization (`PRIMARY`)
- **DON'T:** Do not isolate LLVM or GCC compiler bugs solely by mutating compilation inputs to generate passing/failing tests without analyzing the causal sequence of internal compilation steps.
- **WHEN:** Localizing root-cause compiler code elements behind failing test cases in complex multi-pass compilers such as LLVM and GCC.
- **WHY:** Input-mutation techniques lack causal attribution over internal compilation step sequences, causing imprecise suspiciousness rankings and higher isolation latency across complex compiler pipelines.
- **PROOF:** In "Isolating Compiler Bugs through Compilation Steps Analysis", CompSCAN isolated 50, 85, 100, and 123 of 185 real-world LLVM and GCC bugs within Top-1/3/5/10 ranks while running faster per bug, outperforming input-mutation baselines ETEM (by 44.51%/50.18%/36.24%/24.49%) and ODFL (by 31.58%/49.12%/44.93%/21.78%). ([source](http://arxiv.org/abs/2510.13128v1))

### `COMP-008` — compiler_fuzzing_feedback (`PRIMARY`)
- **DON'T:** Do NOT guide compiler backend IR mutators using target-agnostic code coverage alone without instruction-selection matcher feedback.
- **WHEN:** When fuzzing multi-target compiler code generation backends with diverse target architectures.
- **WHY:** Standard coverage feedback does not track which backend instruction-selection matcher table entries were exercised, depriving the IR mutator of architecture-specific guidance needed to trigger target-dependent codegen bugs.
- **PROOF:** IRFuzzer ("IRFuzzer: Specialized Fuzzing for LLVM Backend Code Generation") instrumented compiler coding patterns to compute "matcher table coverage" and supply architecture-specific guidance to the mutator, finding 74 confirmed bugs across 29 mature LLVM backend targets. ([source](http://arxiv.org/abs/2402.05256v2))

### `COMP-009` — compiler_fuzzing_impact (`PRIMARY`)
- **DON'T:** Do NOT use compilation-time bug-trigger frequency or binary propagation counts of fuzzer-found miscompilation bugs as a proxy for real-world runtime divergence or test-suite failure rates in mature C/C++ compilers.
- **WHEN:** Evaluating practical impact or triaging historical fuzzer-found (or user/formal-verification) miscompilation bugs in mature compilers like Clang/LLVM across large real-world C/C++ codebases.
- **WHY:** Although nearly half of fuzzer-found bugs trigger during compilation and propagate to binaries in some packages, they mostly affect narrow corner cases, rarely alter generated assembly syntax, and seldom manifest as runtime divergences or regression test failures.
- **PROOF:** arXiv:1902.09334v3 ("A Systematic Impact Study for Fuzzer-Found Compiler Bugs") compiled >10M LOC across 309 Debian packages using 12% of historical fixed fuzzer-found Clang/LLVM bugs and 18 user/formal-verification bugs, finding almost half of fuzzer-found bugs propagate during compilation yet yield only 2 regression test failures total (1 for user/formal bugs) and no easily triggered runtime divergences. ([source](http://arxiv.org/abs/1902.09334v3))

### `COMP-010` — compiler_fuzzing_mutators (`PRIMARY`)
- **DON'T:** Do NOT limit mutational compiler fuzzers on mature compilers (GCC, LLVM) to generic mutators while ignoring mutators mined from historical bug reports, even when seeding with the full compiler test suite.
- **WHEN:** Running mutational fuzz testing against mature compilers (GCC, LLVM) seeded with existing compiler test corpora.
- **WHY:** Generic syntax/program mutators miss the specific bug-inducing program-element combinations documented in prior compiler issue histories, leaving real compiler defects unreached even with complete test-suite seed corpora.
- **PROOF:** arXiv:2510.07834v1 ("Bug Histories as Sources of Compiler Fuzzing Mutators") mined 587 mutators from 1,760 GCC and LLVM bug reports via IssueMut and, using all compiler test inputs as seeds, found 28 new bugs in GCC and 37 in LLVM (60 confirmed or fixed) missed by a state-of-the-art mutational compiler fuzzer. ([source](http://arxiv.org/abs/2510.07834v1))

### `COMP-022` — interactive_theorem_proving (`PRIMARY`)
- **DON'T:** Do NOT treat LLM-generated formal proofs as monolithic all-or-nothing outputs or trust them without proof-assistant verification and subgoal decomposition.
- **WHEN:** When automating formal verification in proof assistants like Coq using large language models.
- **WHY:** LLMs are inherently unsound and fail to synthesize complete proofs for complex theorems in one shot; accepting unverified output breaks soundness, while rejecting partially correct proofs discards valid sub-proofs that divide-and-conquer verification can salvage.
- **PROOF:** In "Cobblestone: A Divide-and-Conquer Approach for Automating Formal Verification", decomposing LLM-generated Coq proof candidates into simpler parts, automatically identifying verified parts, and iterating on remaining obligations produced guaranteed-sound proofs outperforming prior LLM and non-LLM tools at an average cost of $1.25 and 14.7 minutes (up to 58% theorems proved with external oracle hints). ([source](http://arxiv.org/abs/2410.19940v4))

### `COMP-023` — language_parsing_grammars (`PRIMARY`)
- **DON'T:** Do NOT build a Solidity parser assuming a clean, unambiguous context-free grammar without context-sensitive disambiguation.
- **WHEN:** Implementing a custom parser or language frontend for Solidity source code.
- **WHY:** Solidity's grammar is convoluted and contains context-sensitive ambiguities—specifically, the comma operator is completely ambiguous in context—causing standard context-free parsing rules to misparse or diverge from compiler behavior.
- **PROOF:** Trail of Bits speaker recounting comma-operator parsing ambiguities while implementing a Solidity parser, corroborated by a peer-reviewed academic paper detailing the extensive workarounds needed to parse Solidity rigorously. ([source](https://www.youtube.com/watch?v=JaUIxMJAOsA))

### `COMP-033` — p4_packet_processing_compilers (`PRIMARY`)
- **DON'T:** Do not assume P4-16 compilers (P4C and target backends like Barefoot Tofino or the P4 reference software switch) preserve packet-processing semantics or reflect an unambiguous language specification solely because compilation succeeds without crashing.
- **WHEN:** Compiling P4-16 packet-processing programs onto programmable switches or network interface cards via P4C and vendor/reference backends.
- **WHY:** Front-end and target-specific backends contain semantic miscompilation bugs and expose ambiguities in the P4-16 specification that silently alter packet-processing instructions without triggering abnormal compiler termination.
- **PROOF:** In "Gauntlet: Finding Bugs in Compilers for Programmable Packet Processing", 8 months of domain-specific crash and semantic testing across P4C, the reference software switch backend, and the Barefoot Tofino backend uncovered 96 confirmed bugs (62 crash bugs and 34 silent semantic miscompilations) and prompted 6 P4-16 specification changes. ([source](http://arxiv.org/abs/2006.01074v2))

### `COMP-034` — rust_aliasing_model (`PRIMARY`)
- **DON'T:** NEVER create or pass a shared reference (`&T`) and a mutable reference (`&mut T`) that refer to overlapping memory regions (e.g., `compute(&x, &mut x)`).
- **WHEN:** Coercing raw pointers or using `unsafe` Rust to supply `&T` and `&mut T` pointing to the same or overlapping addresses.
- **WHY:** Rust's aliasing rules let the compiler hoist `*input` into a register across writes to `*output`; if they overlap, `*output = 1` overwrites `*input`, causing the optimized register-cached branch (`*output = 2`) to diverge from unoptimized memory reads and breaking soundness.
- **PROOF:** Rustonomicon `compute(input: &u32, output: &mut u32)` aliasing optimization proof in src/aliasing.md (`*input == *output == 20` at `0xabad1dea`). ([source](https://github.com/rust-lang/nomicon/blob/master/src/aliasing.md))

### `COMP-035` — rust_aliasing_model (`PRIMARY`)
- **DON'T:** DO NOT assume plain Rust memory reads and writes model memory-mapped hardware or interrupt-driven mutations without explicitly informing the compiler.
- **WHEN:** Accessing memory-mapped I/O (MMIO) registers or memory modified concurrently by hardware interrupts in Rust.
- **WHY:** Rust's optimization and aliasing model assumes single-threaded, interrupt-free execution with no external memory mutations unless explicitly told otherwise, permitting register caching and reordering that silently drop or corrupt hardware accesses.
- **PROOF:** Rustonomicon memory-model caveats in src/aliasing.md (single-threaded, interrupt-free execution assumption ignoring memory-mapped hardware). ([source](https://github.com/rust-lang/nomicon/blob/master/src/aliasing.md))

### `COMP-036` — rust_concurrency_memory_model (`PRIMARY`)
- **DON'T:** NEVER allow two or more threads to concurrently access the same memory location when at least one access is a write and at least one is unsynchronized.
- **WHEN:** Multithreaded Rust programs using `unsafe` code, raw pointers, or custom `Send`/`Sync` implementations around shared state.
- **WHY:** Concurrent unsynchronized access with at least one write defines a data race, which is Undefined Behavior in Rust and invalidates all memory-safety guarantees.
- **PROOF:** Rustonomicon three-part Data Race Undefined Behavior definition in src/races.md. ([source](https://github.com/rust-lang/nomicon/blob/master/src/races.md))

### `COMP-037` — rust_drop_check (`PRIMARY`)
- **DON'T:** NEVER assume inclusive lifetime outlives (`'a: 'b`) or container drop ordering permits adding a `Drop` destructor to a struct whose fields hold same-lifetime references to sibling fields.
- **WHEN:** Adding `impl Drop` to generic or self-referential structs like `World<'a>` containing `Option<Inspector<'a>>` and `Box<u8>`, or relying on library-managed drop order like `Vec` elements.
- **WHY:** `'a: 'b` is inclusive (`'a` can live exactly as long as `'b`), and the borrow checker cannot verify manual pure-library drop order (such as `Vec`); when a destructor is present, drop check must prevent the destructor from potentially reading an already-dropped sibling reference and dangling pointer.
- **PROOF:** Rustonomicon `dropck.md` `Inspector<'a>` and `World<'a>` example (compiles without a destructor, fails to compile once `Drop` is added) and `Vec` / tuple drop-order analysis (RFC 1857). ([source](https://github.com/rust-lang/nomicon/blob/master/src/dropck.md))

### `COMP-038` — rust_exception_safety (`PRIMARY`)
- **DON'T:** NEVER leave an array, `Vec`, or other data structure in a transiently unsound or exposed-uninitialized state while calling user-provided code that can panic and unwind.
- **WHEN:** Writing `unsafe` Rust that manipulates arrays of temporarily uninitialized data while invoking caller-supplied methods (e.g., `Clone::clone`), unwraps, indexing, division, or debug-mode arithmetic.
- **WHY:** Almost any safe Rust operation can panic and unwind the stack (including debug arithmetic overflow); if unwinding witnesses a transiently broken invariant or uninitialized slots without non-panicking sections or cleanup guards, destructors read uninitialized memory or corrupt state, violating minimal exception safety and causing UB.
- **PROOF:** Rustonomicon `exception-safety.md` minimal vs. maximal exception safety rules and `Vec::push_all` uninitialized-buffer hazard. ([source](https://github.com/rust-lang/nomicon/blob/master/src/exception-safety.md))

### `COMP-039` — rust_uninitialized_memory (`PRIMARY`)
- **DON'T:** NEVER interpret runtime-allocated, uninitialized memory as a value of *any* Rust type before explicit initialization.
- **WHEN:** Working with newly allocated stack or heap memory in `unsafe` Rust prior to initialization.
- **WHY:** All runtime-allocated memory in Rust begins as an indeterminate pile of bits that may not represent a valid state for the inhabited type; interpreting it as any type invokes immediate Undefined Behavior.
- **PROOF:** Rustonomicon `uninitialized.md` rule ("Attempting to interpret this memory as a value of *any* type will cause Undefined Behavior. Do Not Do This."). ([source](https://github.com/rust-lang/nomicon/blob/master/src/uninitialized.md))

### `COMP-040` — rust_unsafe_ub (`PRIMARY`)
- **DON'T:** NEVER dereference a dangling or unaligned raw pointer, or construct a reference or Box that is dangling, unaligned, or points to an invalid value.
- **WHEN:** Inside unsafe Rust blocks when applying `*` to `*const T`/`*mut T` or creating `&T`, `&mut T`, or `Box<T>` from raw pointers.
- **WHY:** Rust's core language rules classify dereferencing dangling/unaligned pointers and holding dangling, unaligned, or invalid-target references/`Box` values as Undefined Behavior, granting the compiler license to perform arbitrarily destructive optimizations.
- **PROOF:** Rustonomicon pointer and reference validity rules in src/what-unsafe-does.md. ([source](https://github.com/rust-lang/nomicon/blob/master/src/what-unsafe-does.md))

### `COMP-041` — rust_unsafe_ub (`PRIMARY`)
- **DON'T:** NEVER call a function using a mismatched call ABI or allow unwinding across a function boundary with an incompatible unwind ABI.
- **WHEN:** Calling `unsafe` functions, FFI functions, or compiler intrinsics across ABI boundaries or when panics unwind across `extern` boundaries.
- **WHY:** Mismatched call or unwind ABIs violate Rust's core Undefined Behavior contract, corrupting calling-convention state or stack unwinding and enabling arbitrary compiler miscompilation.
- **PROOF:** Rustonomicon ABI Undefined Behavior specification in src/what-unsafe-does.md. ([source](https://github.com/rust-lang/nomicon/blob/master/src/what-unsafe-does.md))

### `COMP-042` — rust_unsafe_ub (`PRIMARY`)
- **DON'T:** NEVER execute code compiled with CPU target features that the executing thread does not support.
- **WHEN:** Invoking `unsafe` functions or intrinsics compiled with architecture-specific target features without verifying support on the current thread of execution.
- **WHY:** Running instructions or codegen targeting unsupported CPU features triggers immediate Undefined Behavior under Rust's core language rules.
- **PROOF:** Rustonomicon target-feature Undefined Behavior rule in src/what-unsafe-does.md. ([source](https://github.com/rust-lang/nomicon/blob/master/src/what-unsafe-does.md))

### `COMP-043` — rust_unsafe_ub (`PRIMARY`)
- **DON'T:** NEVER produce an invalid bit-pattern for any Rust type—including a `bool` not equal to 0 or 1, an invalid `enum` discriminant, a null `fn` pointer, a `char` outside `[0x0, 0xD7FF]` and `[0xE000, 0x10FFFF]`, any value of `!`, or a null `NonNull`—either standalone or as a field of a compound type.
- **WHEN:** Writing raw memory, reading `union` fields, or constructing primitive, enum, or niche types via `unsafe` Rust.
- **WHY:** Rust enforces type validity invariants recursively across compound types (`enum`, `struct`, array, tuple); any invalid discriminant or niche value invokes immediate Undefined Behavior.
- **PROOF:** Rustonomicon invalid-value Undefined Behavior list in src/what-unsafe-does.md (`enum`/`struct`/array/tuple fields and `NonNull` custom invalid values). ([source](https://github.com/rust-lang/nomicon/blob/master/src/what-unsafe-does.md))

### `COMP-044` — rust_unsafe_ub (`PRIMARY`)
- **DON'T:** NEVER construct a wide reference, `Box`, or raw pointer whose `dyn Trait` vtable pointer does not match the pointee's actual dynamic type or whose slice length metadata is read from uninitialized memory.
- **WHEN:** Assembling or transmuting fat pointers (`dyn Trait` or slice `[T]` pointers/references/`Box`) in `unsafe` Rust.
- **WHY:** Invalid `dyn Trait` vtable metadata or slice length metadata not representing a valid initialized `usize` triggers immediate Undefined Behavior even before element access.
- **PROOF:** Rustonomicon wide-pointer metadata Undefined Behavior rules in src/what-unsafe-does.md. ([source](https://github.com/rust-lang/nomicon/blob/master/src/what-unsafe-does.md))

### `COMP-045` — rust_unsafe_ub (`PRIMARY`)
- **DON'T:** DO NOT read an integer (`i*`/`u*`), floating-point value (`f*`), raw pointer, or `str` from uninitialized memory.
- **WHEN:** Reading numeric primitives, pointers, or string slices out of uninitialized buffers or `union` fields in `unsafe` Rust.
- **WHY:** Rust treats uninitialized bytes read into `i*`/`u*`, `f*`, raw pointers, or `str` as invalid values, causing immediate Undefined Behavior.
- **PROOF:** Rustonomicon uninitialized primitive and `str` Undefined Behavior clause in src/what-unsafe-does.md. ([source](https://github.com/rust-lang/nomicon/blob/master/src/what-unsafe-does.md))

### `COMP-046` — smt_solver_fuzzing (`PRIMARY`)
- **DON'T:** Do NOT generate full SMT fuzzer test formulas directly via iterative, per-testcase LLM calls inside the fuzzing loop.
- **WHEN:** When applying LLMs to fuzz rapidly evolving SMT solvers such as Z3 and cvc5.
- **WHY:** Nearly half of directly LLM-generated SMT formulas are syntactically invalid and fail before reaching solver logic, while iterative LLM round-trips impose prohibitive computational overhead during fuzzing.
- **PROOF:** "Once4All: Skeleton-Guided SMT Solver Fuzzing with LLM-Synthesized Generators" reports that direct LLM formula generation yields nearly 50% syntactically invalid formulas and substantial iterative overhead; shifting to one-time LLM synthesis of composable term generators lowered runtime cost and uncovered 43 confirmed bugs (40 fixed) in Z3 and cvc5. ([source](http://arxiv.org/abs/2508.20340v4))

### `COMP-047` — smt_solver_fuzzing (`PRIMARY`)
- **DON'T:** Do NOT fuzz actively evolving SMT solvers using only static, legacy theory grammars that omit solver-specific documentation extensions.
- **WHEN:** When testing modern SMT solvers that continuously introduce new features and solver-specific theory extensions.
- **WHY:** Prior static testing techniques cannot keep pace with rapidly evolving solver features and undocumented-in-fuzzer extensions, leaving bugs in new theory handlers unexercised.
- **PROOF:** In "Once4All: Skeleton-Guided SMT Solver Fuzzing with LLM-Synthesized Generators", extracting CFGs including solver-specific extensions directly from documentation to synthesize composable term generators populated into structural skeletons uncovered 43 confirmed bugs (40 fixed) in Z3 and cvc5 that prior testing techniques missed. ([source](http://arxiv.org/abs/2508.20340v4))

### `COMP-048` — smt_solver_fuzzing (`PRIMARY`)
- **DON'T:** Do NOT apply type-blind or ill-typed mutations to SMT seed formulas when testing core solver decision procedures.
- **WHEN:** When mutating seed formulas to stress-test SMT solvers such as Z3 and CVC4 for deep core-component and soundness bugs.
- **WHY:** Untyped mutations violate sort/type rules and are rejected before reaching deep reasoning engines, whereas type-aware operator mutations guarantee well-typed mutant formulas that penetrate core solver components and expose soundness defects.
- **PROOF:** In "On the Unusual Effectiveness of Type-Aware Operator Mutations for Testing SMT Solvers" (OpFuzz), one year of mutating operators of conforming types within seed formulas yielded 819 unique confirmed bugs (685 fixed) across Z3 and CVC4, including 184 critical soundness bugs affecting core solver components. ([source](http://arxiv.org/abs/2004.08799v4))

### `COMP-049` — smt_solver_soundness (`PRIMARY`)
- **DON'T:** Do NOT treat mature SMT solvers as an infallible verification oracle or deploy new solver features without prior blackbox mutational fuzzing.
- **WHEN:** When relying on SMT solvers in formal verification, systematic test generation, or program synthesis, or when deploying new features to mature SMT solver codebases.
- **WHY:** Complex SMT solver implementations harbor latent bugs that return unsound satisfiability results, silently invalidating the soundness of downstream software verification, test generation, or program synthesis.
- **PROOF:** In "Detecting Critical Bugs in SMT Solvers Using Blackbox Mutational Fuzzing" (STORM), blackbox mutational fuzzing across seven mature SMT solvers uncovered 29 previously unknown critical soundness bugs, prompting solver developers to run STORM on new features before deployment. ([source](http://arxiv.org/abs/2004.05934v1))

### `COMP-050` — smt_solver_soundness (`PRIMARY`)
- **DON'T:** Do NOT assume default solver modes or historically stable SMT solvers (such as CVC4) are free of critical soundness bugs.
- **WHEN:** When configuring SMT solvers in default mode or trusting mature, stable solver releases in verification workflows.
- **WHY:** Core solver components active under default configurations still contain subtle logic bugs across logics and configurations, so skipping default-mode soundness testing leaves the primary production execution path exposed.
- **PROOF:** OpFuzz ("On the Unusual Effectiveness of Type-Aware Operator Mutations for Testing SMT Solvers") found 489 of its 819 confirmed bugs in default solver modes and exposed 27 critical soundness bugs specifically in CVC4 despite its reputation as a very stable solver. ([source](http://arxiv.org/abs/2004.08799v4))

### `COMP-053` — symbolic_emi_compiler_fuzzing (`PRIMARY`)
- **DON'T:** Do not restrict Equivalence Modulo Inputs (EMI) compiler fuzzing to fixed concrete inputs when testing compiler transformations with off-the-shelf symbolic execution engines or fuzzers.
- **WHEN:** Using EMI metamorphic transformations to detect semantic miscompilations in bytecode-targeted compilers analyzed by fuzzers or symbolic execution tools.
- **WHY:** Concrete-input EMI only guards equivalence under single concrete executions, missing semantic divergences triggered across symbolic input spaces unless recorded coverage is lifted to guard symbolic product-program assertions.
- **PROOF:** In "Soliduzz: Finding Miscompilations in Smart-Contract Compilers with Assertion-Driven Equivalence Oracles", generalizing EMI to symbolic input spaces (recording original computation coverage to guard mutations in the transformed computation) enabled standard bytecode fuzzers and symbolic analyzers to uncover 29 bugs (24 in solc/solx/vyper and 5 in analysis tools). ([source](http://arxiv.org/abs/2610.18165v1))

### `COMP-054` — symbolic_execution_solving (`PRIMARY`)
- **DON'T:** Do NOT restrict concolic execution and hybrid fuzzing engines exclusively to exact classic SMT solvers when symbolic expression queries stall path exploration.
- **WHEN:** When solving symbolic path-condition queries generated by concolic execution or hybrid fuzzing engines.
- **WHY:** Classic exact SMT solving (e.g., Z3) can stall on complex symbolic expressions where approximate fuzzing-based constraint checking quickly finds satisfying assignments on complementary query classes.
- **PROOF:** In "Fuzzing Symbolic Expressions", the approximate fuzzing-based solver FUZZY-SAT was demonstrated to be both competitive with and complementary to Z3 on symbolic queries generated by concolic and hybrid fuzzing engines. ([source](http://arxiv.org/abs/2102.06580v1))

### `COMP-057` — type_inference_and_edition_migrations (`PRIMARY`)
- **DON'T:** Do NOT change type-inference fallback for diverging expressions from `()` to `!` unconditionally across all language editions at once.
- **WHEN:** Stabilizing the never type (`!`) and migrating unconstrained diverging expression fallback away from `()` in Rust.
- **WHY:** Existing code relies on diverging expressions falling back to `()`; flipping the fallback to `!` globally without an edition transition breaks backwards compatibility and causes ecosystem regressions that forced reverting stabilization.
- **PROOF:** Rust RFC 1216 tracking issue `rust-lang/rust#35121` documents that stabilization PR `#65355` had to be reverted in PR `#67224` due to regressions `#66757` and `#67225`, leading to the FCPed plan (`#123508`) to gate the `!` fallback change behind Rust 2024 first (`#123748`) before switching globally later. ([source](https://github.com/rust-lang/rust/issues/35121))

### `COMP-073` — cpp_const_container_invariance (`PRIMARY`)
- **DON'T:** NEVER design C++ APIs expecting std::vector<T*> to pass directly to a const std::vector<const T*>& parameter, or mix const-correct and const-agnostic modules across a shared codebase.
- **WHEN:** Passing standard containers of non-const pointers to read-only interfaces, or integrating const-correct modules with code that omits const.
- **WHY:** In C++, std::vector<T*> and std::vector<const T*> are distinct unrelated template instantiations even though T* converts implicitly to const T*, forcing an extra temporary vector allocation and pointer copy; meanwhile, any boundary between const-using and non-const code cannot pass temporaries to non-const references and propagates const_cast throughout callers.
- **PROOF:** C++ FQA [18.1]: std::vector<T*> and std::vector<const T*> are unrelated types requiring a temporary copy, and mixing const and non-const code triggers an explosion of const_cast. ([source](https://yosefk.com/c++fqa/const.html))

### `COMP-074` — cpp_smart_pointer_const_propagation (`PRIMARY`)
- **DON'T:** NEVER apply a top-level const qualifier to a C++ iterator or smart-pointer wrapper expecting it to make the pointed-to element immutable.
- **WHEN:** Writing or consuming C++ pointer-like wrappers, smart pointers, or container iterators where pointee immutability is intended.
- **WHY:** Unlike raw pointers, which provide separate syntactic positions for pointer vs. pointee constness, C++ has no language syntax to project a const qualifier onto the target of a user-defined pointer-like class; const applies only to the wrapper instance itself while still allowing mutation of the target object.
- **PROOF:** C++ FQA [18.2]: declaring 'const iterator' makes the iterator object itself immutable rather than the pointed-to element, forcing standard containers to maintain separate iterator and const_iterator types. ([source](https://yosefk.com/c++fqa/const.html))

### `COMP-076` — cpp_const_aliasing_optimization_myth (`PRIMARY`)
- **DON'T:** NEVER rely on C++ const pointer parameters, const local scalars, or const member functions as guarantees of immutability during debugging or as compiler alias-analysis optimization hints.
- **WHEN:** Debugging unexpected state mutations on const objects or annotating local variables and pointer parameters with const to obtain faster generated code.
- **WHY:** Because C++ allows const_cast, mutable fields, unrestricted non-const aliases to the same address, and indirect mutation through member pointers, a const qualification does not prove non-aliasing or runtime immutability; compilers cannot optimize from the qualifier and must perform independent dataflow analysis anyway.
- **PROOF:** C++ FQA [18.4]: const Fred* p can still be mutated via const_cast, mutable class members, non-const pointer aliases, or member pointers/references, preventing compiler optimizations based on const alone. ([source](https://yosefk.com/c++fqa/const.html))

### `COMP-077` — cpp_const_accessor_indirect_mutation (`PRIMARY`)
- **DON'T:** NEVER assume the C++ compiler will block a const member function from returning a non-const reference to logically owned state held via a member reference or pointer.
- **WHEN:** Implementing const member accessors in C++ classes that store references or pointers to subobjects and return references to that state.
- **WHY:** C++ constness is bitwise-shallow and stops at the immediate member pointer or reference stored inside the class; the compiler treats the referent as external to the object and permits returning a mutable reference from a const method, silently breaking logical encapsulation or forcing callers into const_cast if returned as const.
- **PROOF:** C++ FQA [18.11]: objects referenced by a member reference are not treated as part of the enclosing object, so the compiler fails to catch const accessors returning mutable references to them. ([source](https://yosefk.com/c++fqa/const.html))

### `COMP-078` — cpp_private_member_abi_coupling (`PRIMARY`)
- **DON'T:** NEVER modify private data members of a C++ class in a shared header without forcing recompilation of all client translation units that use the class.
- **WHEN:** Editing private fields in C++ class definitions distributed across multiple compilation units or libraries without an incomplete-type opaque handle.
- **WHY:** Because C++ constructors do not allocate memory and instead initialize storage reserved by the caller, every call site bakes in sizeof(MyClass) and field layouts from header inclusion; altering private members invalidates existing callers' layouts and causes silent memory corruption when stale object files link without ABI version detection.
- **PROOF:** C++ FQA [10.1]: caller-side object allocation embeds sizeof(MyClass) including all private members at every use site, and C++ provides no automatic check for object files compiled against an outdated class definition. ([source](https://yosefk.com/c++fqa/ctors.html))

### `COMP-079` — cpp_most_vexing_parse_ambiguity (`PRIMARY`)
- **DON'T:** NEVER write empty parentheses when default-constructing a C++ object (`List x();`) or assume `A f(B, C);` parses as a variable declaration without verifying name lookup.
- **WHEN:** Declaring default-constructed local objects or parenthesized-argument declarations where identifiers could resolve to either types or value expressions.
- **WHY:** C++ overloads declaration syntax for both function prototypes and object initialization: `List x();` is unambiguously parsed as a zero-argument function declaration returning `List`, and `A f(B, C);` requires full semantic lookup (potentially across multiple inheritance and `sizeof`-parameterized templates) to determine if it declares a function or constructs a variable.
- **PROOF:** C++ FQA [10.2]: List x(); declares a function returning List rather than a default-constructed object, and A f(B,C); flips between function declaration and constructor call depending on whether B and C are types or objects. ([source](https://yosefk.com/c++fqa/ctors.html))

### `COMP-080` — cpp_placement_new_self_delegation (`PRIMARY`)
- **DON'T:** NEVER invoke placement new on the `this` pointer inside a C++ constructor to delegate initialization to another constructor of the same class.
- **WHEN:** Trying to reuse initialization logic across multiple overloaded C++ constructors without helper methods or delegating constructor support.
- **WHY:** Placement new on `this` constructs a fresh object over storage whose base subobjects, vptrs, and members have already begun initialization, violating C++ object lifetime rules and causing double construction, skipped destructors on unwind, or corrupted subobject state as class complexity grows.
- **PROOF:** C++ FQA [10.3]: calling placement new inside a constructor to run another constructor breaks C++ object rules and collapses under complex member and inheritance semantics. ([source](https://yosefk.com/c++fqa/ctors.html))

### `COMP-081` — cpp_implicit_copy_ctor_resource_leak (`PRIMARY`)
- **DON'T:** NEVER omit an explicit copy constructor on a C++ class that acquires heap memory or external resources under the assumption that implicit functions will not interfere.
- **WHEN:** Writing C++ classes that own raw pointers, handles, or other manually managed resources without explicitly defining or disabling copy semantics.
- **WHY:** When a class omits copy constructors, the C++ compiler silently synthesizes them at each calling translation unit and performs memberwise shallow copies of every field, causing double-frees, dangling handles, or leaked resources whenever an instance is passed by value or copied.
- **PROOF:** C++ FQA [10.4]: compiler-generated invisible default and copy constructors are synthesized inline at every caller site and become lethal when a class acquires resources like memory. ([source](https://yosefk.com/c++fqa/ctors.html))

### `COMP-082` — cpp_placement_new_array_alignment_ub (`PRIMARY`)
- **DON'T:** NEVER use placement new over a raw byte array to construct arrays of non-default-constructible C++ objects without explicit alignment guarantees and exception-rollback logic.
- **WHEN:** Preallocating uninitialized storage to construct fixed arrays of objects whose constructors take arguments while avoiding std::vector overhead.
- **WHY:** Raw buffer placement new cannot portably guarantee the target type's alignment requirements without special alignment handling, and if a constructor throws on element `k`, already-constructed elements `0..k-1` are not automatically destroyed, leaking resources or corrupting memory.
- **PROOF:** C++ FQA [10.5]: initializing arrays of non-default-constructible objects via placement new requires non-portable storage alignment and is hard to make exception-safe if construction throws partway through. ([source](https://yosefk.com/c++fqa/ctors.html))

### `COMP-083` — cpp_initializer_list_declaration_order (`PRIMARY`)
- **DON'T:** NEVER pass one class member to another member's constructor in a C++ initializer list while assuming initialization executes in the order written in the list.
- **WHEN:** Writing C++ constructor initializer lists where one member depends on a sibling member already being initialized.
- **WHY:** C++ initializes members strictly in the order they appear in the class body, silently ignoring the order written in the initializer list; any mismatch passes an uninitialized member to a sibling constructor, while debuggers cannot isolate which initializer crashed because compilers map the entire list to the opening brace line.
- **PROOF:** C++ FQA [10.6]: member initialization order strictly follows class declaration order rather than initializer-list order, and compilers attribute all initializer code to the constructor's opening brace line in debug info. ([source](https://yosefk.com/c++fqa/ctors.html))

### `COMP-084` — cpp_virtual_dispatch_in_constructor (`PRIMARY`)
- **DON'T:** NEVER call a virtual member function from inside a C++ constructor (directly or via `this`) expecting it to dispatch dynamically to a derived class override.
- **WHEN:** Using polymorphic `this->method()` calls inside a base-class constructor to trigger derived-class setup or access derived-class state.
- **WHY:** While a base constructor is executing, the derived subobject does not yet exist and the object's active vptr points to the base class vtable; virtual dispatch therefore resolves to the base class's own implementation (or pure virtual abort) and can never access derived-class members.
- **PROOF:** C++ FQA [10.7]: calling a virtual function from a constructor invokes the implementation of the class defining the constructor rather than that of the derived class. ([source](https://yosefk.com/c++fqa/ctors.html))

### `COMP-085` — cpp_constructor_signature_collision (`PRIMARY`)
- **DON'T:** NEVER use standard C++ constructors when a class must distinguish multiple construction modes that share identical parameter types (such as rectangular vs. polar `(float, float)`).
- **WHEN:** Designing a C++ class with two semantically distinct initialization paths or allocation policies whose input parameter types are identical.
- **WHY:** Because C++ forces every constructor of a class to carry the exact class name without a distinct method identifier, identical parameter lists produce immediate overload ambiguity that cannot be resolved by constructor syntax without static factory methods or artificial tag parameters.
- **PROOF:** C++ FQA [10.8]: rectangular and polar 2D point constructors both taking two floats share the class name and cause unresolvable overload ambiguity unless replaced by static Named Constructor functions. ([source](https://yosefk.com/c++fqa/ctors.html))

### `COMP-087` — cpp_linkonce_odr_flag_mismatch (`PRIMARY`)
- **DON'T:** NEVER link C++ translation units compiled with differing compiler settings or preprocessor flags when sharing header templates or vtables
- **WHEN:** When building multi-file C++ binaries or libraries that instantiate identical templates or virtual tables across separate object files
- **WHY:** Compilers emit duplicate global definitions in every including object file and rely on linker deduplication (such as GNU linkonce) that discards N-1 copies and keeps one without type-safe linkage or verifying setting/preprocessor consistency, causing silent ABI corruption.
- **PROOF:** C++ FQA [10.11] — GNU linkonce deduplication discarding N-1 template/vtable copies without type-safe linkage ([source](https://yosefk.com/c++fqa/ctors.html))

### `COMP-088` — cpp_destructor_error_swallowing (`PRIMARY`)
- **DON'T:** NEVER rely on C++ destructors to handle or report recoverable errors when releasing non-memory resources
- **WHEN:** When deterministic cleanup of OS handles, locks, or semaphores in a destructor can fail and requires caller error handling
- **WHY:** C++ destructors have no return value and cannot throw exceptions, forcing any resource-release error encountered during scope exit or unwinding to be silently dropped or trigger fatal termination instead of propagating to callers.
- **PROOF:** C++ FQA [11.1] — deterministic non-memory resource cleanup failure in C++ destructors lacking return values and exception propagation ([source](https://yosefk.com/c++fqa/dtor.html))

### `COMP-089` — cpp_raii_subobject_dangling_pointer (`PRIMARY`)
- **DON'T:** DO NOT retain unowned pointers to child nodes of an RAII-managed tree or container after releasing the parent owner
- **WHEN:** When extracting a leaf or node from an owning data structure (such as a 3D model, XML tree, or std::list) and freeing the parent to reclaim memory
- **WHY:** Single-owner RAII destructors unconditionally destroy every owned element when the container dies regardless of live external references, leaving extracted pointers dangling unless the sub-data is explicitly copied or ownership is transferred.
- **PROOF:** C++ FQA [11.1] — 3D model / XML tree leaf extraction and std::list node destruction under single-owner RAII ([source](https://yosefk.com/c++fqa/dtor.html))

### `COMP-090` — cpp_array_delete_mismatch (`PRIMARY`)
- **DON'T:** NEVER deallocate a heap array allocated with new[] using scalar delete instead of delete[]
- **WHEN:** When freeing any dynamically allocated array of objects created via new T[N]
- **WHY:** Scalar delete ignores the array element count associated with new[], skipping destructors for elements beyond the first and triggering undefined behavior across allocator metadata and object lifetimes.
- **PROOF:** C++ FQA [11.3] — scalar delete on new[] allocation omitting element destructors and triggering UB ([source](https://yosefk.com/c++fqa/dtor.html))

### `COMP-091` — cpp_local_explicit_destructor_double_dtor (`PRIMARY`)
- **DON'T:** NEVER call a destructor explicitly on a local stack variable without reconstructing a valid object in-place before scope exit
- **WHEN:** When invoking obj.~Class() early to release a resource held by an automatic local variable inside a lexical block
- **WHY:** The compiler unconditionally emits an implicit destructor call at the closing brace of the variable's scope; without an intervening placement new (new (&obj) Class(...)), the destructor executes twice on the same storage and crashes or corrupts state.
- **PROOF:** C++ FQA [11.5] — AMiserableFileClass explicit ~AMiserableFileClass() without placement new before scope exit ([source](https://yosefk.com/c++fqa/dtor.html))

### `COMP-094` — cpp_placement_new_alignment_ub (`PRIMARY`)
- **DON'T:** NEVER invoke placement new into raw byte-array storage without enforcing strict type alignment in addition to sizeof capacity
- **WHEN:** When building custom memory pools backed by untyped buffers such as char pool[N * sizeof(C)]
- **WHY:** A raw char buffer guarantees byte capacity via sizeof but lacks platform alignment guarantees for type C, leading to misaligned object construction, hardware traps or undefined behavior, and degraded debugger inspection.
- **PROOF:** C++ FQA [11.10] — placement new into char pool[N*sizeof(C)] lacking platform alignment guarantees ([source](https://yosefk.com/c++fqa/dtor.html))

### `COMP-095` — cpp_shallow_raw_pointer_destructor_leak (`PRIMARY`)
- **DON'T:** NEVER rely on implicit member destruction to deallocate heap objects referenced by raw pointer data members
- **WHEN:** When a C++ class stores raw pointers initialized via new and omits an explicit destructor calling delete
- **WHY:** C++ defines only the pointer variable—not the pointed-to allocation—as the class member, so the implicit destructor executes only the pointer's no-op destructor and silently leaks every heap-allocated pointee.
- **PROOF:** C++ FQA [11.11] — raw pointer member no-op destructor leaking pointed-to new allocations ([source](https://yosefk.com/c++fqa/dtor.html))

### `COMP-096` — cpp_shallow_const_pointer_semantics (`PRIMARY`)
- **DON'T:** NEVER rely on C++ const qualification to enforce logical immutability of objects reachable through pointer members
- **WHEN:** When auditing or designing const methods and const object invariants on classes holding pointers to external state
- **WHY:** Because C++ treats only the pointer slot itself as part of the enclosing object, const prevents reassigning the pointer address while still allowing writes through the pointer to mutate the pointed-to object.
- **PROOF:** C++ FQA [11.11] — shallow const semantics permitting mutation of objects pointed to by class pointer members ([source](https://yosefk.com/c++fqa/dtor.html))

### `COMP-098` — cpp_double_delete_heap_corruption (`PRIMARY`)
- **DON'T:** NEVER delete the same pointer more than once, even if initial tests pass without crashing
- **WHEN:** When multiple code paths or objects hold aliases to the same heap pointer without single-destruction tracking
- **WHY:** The first delete marks the address free so another allocation can immediately reuse it; the second delete corrupts allocator metadata stored adjacent to the block or destroys the newly allocated unrelated object, causing latent data corruption.
- **PROOF:** C++ FQA [16.2] — double delete corrupting adjacent allocator metadata and wiping newly allocated objects ([source](https://yosefk.com/c++fqa/heap.html))

### `COMP-099` — cpp_cross_allocator_free_delete_mismatch (`PRIMARY`)
- **DON'T:** NEVER mix allocation families by passing new-allocated pointers to free() or malloc-allocated pointers to delete
- **WHEN:** When bridging C APIs and C++ components or refactoring legacy C memory allocations into C++ codebases
- **WHY:** malloc/free and new/delete are distinct facilities that need not share block headers or even the same heap, and mismatching them skips destructors or runs destructors on raw memory while corrupting allocator state, even when simple tests happen to pass.
- **PROOF:** C++ FQA [16.3] — mismatched free(new) and delete(malloc) allocator corruption and skipped destructors ([source](https://yosefk.com/c++fqa/heap.html))

### `COMP-100` — cpp_malloc_non_trivial_constructor_ub (`PRIMARY`)
- **DON'T:** NEVER allocate C++ objects of classes with non-trivial constructors using raw malloc() without placement new
- **WHEN:** When instantiating C++ classes whose virtual tables, invariants, or subobjects depend on constructor execution
- **WHY:** malloc() returns uninitialized bytes without invoking constructors, leaving virtual pointers, member state, and class invariants uninitialized and causing fatal runtime misbehavior when methods or destructors execute.
- **PROOF:** C++ FQA [16.4] — malloc() leaving non-trivial class constructors unexecuted and causing fatal misbehavior ([source](https://yosefk.com/c++fqa/heap.html))

### `COMP-101` — cpp_realloc_on_new_self_pointer_ub (`PRIMARY`)
- **DON'T:** NEVER resize or relocate objects allocated with new by calling realloc()
- **WHEN:** When growing buffers or arrays of C++ class objects without reimplementing allocation via custom allocators or containers
- **WHY:** realloc() may bitwise-copy memory to a new address without invoking copy constructors or operator=, invalidating self-referential internal pointers that still target the old address and potentially crossing incompatible new vs malloc heaps.
- **PROOF:** C++ FQA [16.5] — realloc() bitwise relocation breaking self-referential C++ objects and separate new/malloc heaps ([source](https://yosefk.com/c++fqa/heap.html))

### `COMP-102` — cpp_compaction_and_dual_heap_assumptions (`PRIMARY`)
- **DON'T:** NEVER design C++ runtimes or hooks assuming automatic object compaction is sound or that replacing malloc also intercepts new
- **WHEN:** When installing custom malloc replacements or attempting relocating memory management for general C++ object graphs
- **WHY:** Proving zero external pointers remain to a moved C++ object reduces to the halting problem (preventing sound automatic compaction), and C++ implementations are legally permitted to back new/delete and malloc/free with two separate heaps, causing malloc-only replacements to miss new allocations and worsen fragmentation.
- **PROOF:** C++ FQA [16.5] — halting-problem impossibility of general C++ heap compaction and legal separate malloc/new heaps ([source](https://yosefk.com/c++fqa/heap.html))

### `COMP-104` — cpp_static_init_new_handler (`PRIMARY`)
- **DON'T:** NEVER rely on std::set_new_handler registered in a global object's constructor to catch OOM during static initialization.
- **WHEN:** When global or static objects before main() allocate heap memory with operator new across translation units.
- **WHY:** C++ leaves the initialization order of global variables across translation units undefined, so another global's constructor can run first, exhaust memory, and call new before your handler-registering constructor ever executes.
- **PROOF:** C++ FQA [16.7] (heap.html): global variable constructors invoking new before another global constructor sets std::set_new_handler ([source](https://yosefk.com/c++fqa/heap.html))

### `COMP-106` — cpp_placement_new_constructor_leak (`PRIMARY`)
- **DON'T:** NEVER throw exceptions from a constructor invoked with custom-allocator placement new without explicit deallocation handling.
- **WHEN:** When instantiating objects into custom memory pools or arenas using placement syntax such as new (pool.alloc()) Fred().
- **WHY:** While standard new T() wraps construction in an implicit try/catch that frees memory via operator delete on throw, custom placement new bypasses default cleanup and leaks the pool-allocated block unless explicitly caught and freed.
- **PROOF:** C++ FQA [16.10] (heap.html): custom allocator placement pattern new (pool.alloc()) Fred() bypassing implicit operator delete cleanup ([source](https://yosefk.com/c++fqa/heap.html))

### `COMP-109` — cpp_destructor_double_exception_terminate (`PRIMARY`)
- **DON'T:** NEVER throw an exception or call an unverified potentially-throwing function from inside a C++ destructor.
- **WHEN:** When a destructor may execute during stack unwinding triggered by an already-active exception.
- **WHY:** Stack unwinding invokes destructors to clean up resources; throwing a second exception while one is active creates an unresolvable ambiguity and forces C++ to call terminate(), killing the process—and the compiler cannot statically check callees.
- **PROOF:** C++ FQA [17.3] (exceptions.html): double-exception invocation of terminate() during stack unwinding and lack of compiler enforcement of exception-freeness ([source](https://yosefk.com/c++fqa/exceptions.html))

### `COMP-110` — cpp_constructor_partial_init_leak (`PRIMARY`)
- **DON'T:** NEVER hold newly acquired resources in bare pointer members inside a C++ constructor that can throw exceptions.
- **WHEN:** When a constructor allocates memory or system handles before performing operations or sub-object constructions that may throw.
- **WHY:** When a constructor exits via an exception, the class's own destructor is never invoked—only destructors of already-constructed sub-objects run—so any resource stored only in a bare pointer member leaks permanently.
- **PROOF:** C++ FQA [17.4] (exceptions.html): skipped enclosing class destructor when constructor throws versus sub-object destructor invocation ([source](https://yosefk.com/c++fqa/exceptions.html))

### `COMP-112` — cpp_catch_all_seh_masking (`PRIMARY`)
- **DON'T:** NEVER throw built-in types like string literals or rely on catch(...) as a general-purpose error boundary in C++.
- **WHEN:** When propagating errors across C++ subsystems or running on platforms where hardware faults map into exception unwinding.
- **WHY:** Because C++ has no mandatory common exception base class, arbitrary thrown values force callers into catch(...), which discards the thrown object, type, and origin—and on some systems intercepts illegal memory accesses, masking real crashes.
- **PROOF:** C++ FQA [17.6] (exceptions.html): throw string literal undebuggable crash and catch(...) intercepting illegal memory access on some systems ([source](https://yosefk.com/c++fqa/exceptions.html))

### `COMP-113` — cpp_polymorphic_throw_static_slicing (`PRIMARY`)
- **DON'T:** NEVER throw an exception object through a base-class reference expecting downstream catch blocks to match its derived type.
- **WHEN:** When passing a DerivedEx instance into a helper taking BaseEx& and executing throw e; while callers write catch(DerivedEx&).
- **WHY:** Unlike virtual method dispatch, C++ throw binds solely to the static compile-time type of its operand expression (BaseEx), re-typing the thrown exception so catch(DerivedEx&) blocks fail to match and silently miss it.
- **PROOF:** C++ FQA [17.8] (exceptions.html): void f(BaseEx& e) { throw e; } failing to enter catch(DerivedEx&) due to static-type binding of throw ([source](https://yosefk.com/c++fqa/exceptions.html))

### `COMP-114` — cpp_throw_copy_ctor_requirement (`PRIMARY`)
- **DON'T:** NEVER throw an exception type lacking an accessible copy constructor even if you assume the compiler will elide copies.
- **WHEN:** When designing custom exception classes in C++ across compilers or optimization settings.
- **WHY:** C++ allows implementations to copy a thrown exception object zero or more times unpredictably, so the compiler strictly requires a copy constructor at compile time even when runtime copy elision produces zero copies.
- **PROOF:** C++ FQA [17.9] (exceptions.html): compiler requirement for a copy constructor on thrown objects despite zero-or-more runtime copy semantics ([source](https://yosefk.com/c++fqa/exceptions.html))

### `COMP-116` — cpp_template_separate_compilation (`PRIMARY`)
- **DON'T:** DO NOT place C++ template definitions in separate implementation files expecting cross-translation-unit linkage or runtime code generation.
- **WHEN:** When authoring C++ templates shared across multiple translation units or attempting metaprogramming beyond types and integral constants.
- **WHY:** Templates are uncompiled syntactic rules parameterized only by compile-time types and integral constants, and because C++ has no mechanism to locate compiled template code by name, definitions must live in #include headers and be recompiled in every translation unit.
- **PROOF:** C++ FQA [35.1] (templates.html): compile-time-only integral/type parameters, absence of compiled-template name lookup, and forced #include recompilation per translation unit ([source](https://yosefk.com/c++fqa/templates.html))

### `COMP-118` — cpp_naive_template_parameterization (`PRIMARY`)
- **DON'T:** DO NOT parameterize an existing concrete C++ class into a template<typename T> class while assuming identical name lookup and parsing rules.
- **WHEN:** Converting non-template classes that reference dependent nested types or nondependent symbols into C++ class templates.
- **WHY:** Template definitions change name resolution via nondependent name lookup rules and require explicit typename disambiguation for dependent types, causing previously valid member declarations to fail compilation.
- **PROOF:** C++ FQA [35.2]: nondependent name lookup and mandatory typename keyword breaking naive class-to-template conversion ([source](https://yosefk.com/c++fqa/templates.html))

### `COMP-119` — cpp_template_deduction_literal_mismatch (`PRIMARY`)
- **DON'T:** DO NOT pass unsuffixed integer literals alongside non-int numeric variables to multi-argument function templates expecting implicit conversion.
- **WHEN:** Calling a function template such as std::max(x, 5) where multiple parameters constrain a single deduced type T and x is float or short.
- **WHY:** C++ template argument deduction does not perform implicit arithmetic conversions to unify T across arguments; it deduces 5 as int and x as float or short, triggering a deduction conflict and compile error.
- **PROOF:** C++ FQA [35.3] & [35.4]: std::max(x, 5) compiles for int x but fails to compile when x is float or short ([source](https://yosefk.com/c++fqa/templates.html))

### `COMP-122` — cpp_specialization_tu_visibility (`PRIMARY`)
- **DON'T:** NEVER instantiate a C++ template in any translation unit where all relevant template specializations have not been #included and made visible.
- **WHEN:** Splitting a primary template definition and its explicit or partial specializations across separate headers in a multi-file C++ build.
- **WHY:** Translation units that miss a specialization header instantiate the generic primary version instead of the specialized layout, producing two incompatible binary representations of the same type and causing undefined behavior and crashes across call boundaries.
- **PROOF:** C++ FQA [35.7]: two incompatible kinds of vector<bool> instantiated across translation units causing undefined behavior and crash ([source](https://yosefk.com/c++fqa/templates.html))

### `COMP-123` — cpp_external_template_specialization (`PRIMARY`)
- **DON'T:** NEVER specialize templates owned by external code, and DO NOT design libraries that require callers to specialize library-defined templates.
- **WHEN:** Providing customization hooks in a C++ library or overriding behavior for a template instantiated inside third-party translation units.
- **WHY:** Because you cannot guarantee your specialization headers are #included in code you did not write, third-party code instantiates the unspecialized template while your code uses the specialization, triggering ODR/undefined-behavior crashes.
- **PROOF:** C++ FQA [35.7]: specializing others' templates causes invisible-specialization ABI mismatch and undefined behavior ([source](https://yosefk.com/c++fqa/templates.html))

### `COMP-125` — cpp_function_template_partial_spec (`PRIMARY`)
- **DON'T:** DO NOT rely on partial specialization of C++ function templates to dispatch over parameterized type families like vector<U>.
- **WHEN:** Authoring a function template that needs specialized behavior for any instantiation of another class template (e.g., all vectors of any element type).
- **WHY:** Unlike class templates, C++ function templates do not support partial specialization in the language grammar, causing compilation failure unless rewritten with overloads or class-template delegation.
- **PROOF:** C++ FQA [35.7]: function templates do not support partial specialization for type patterns like vectors of any T ([source](https://yosefk.com/c++fqa/templates.html))

### `COMP-127` — abi_type_width_mismatch (`PRIMARY`)
- **DON'T:** NEVER link C/C++ translation units compiled with divergent off_t or ABI type widths.
- **WHEN:** When building memory-unsafe runtimes or native extensions across mixed compile flags or toolchains.
- **WHY:** Inconsistent off_t sizes across compilation units misalign struct offsets and buffer bounds checks, causing out-of-bounds reads, writes, or segmentation faults.
- **PROOF:** CWE-119 / CVE-2025-47153 (JavaScript runtime build with inconsistent off_t sizes causing CWE-119 OOB access) ([source](https://cwe.mitre.org/data/definitions/119.html))

### `COMP-128` — asymmetric_parser_counter_overflow (`PRIMARY`)
- **DON'T:** DO NOT copy into fixed buffers using depth or nesting counters updated only on one delimiter.
- **WHEN:** When parsing or escaping nested comment/tag syntax into a pre-sized output buffer in C or C++.
- **WHY:** Incrementing a state counter on one token without matching decrements makes computed bounds diverge from input size, overflowing the output buffer.
- **PROOF:** CWE-120 / CVE-2002-1337 (buffer overflow when incrementing counter for '>' without decrementing for '<') ([source](https://cwe.mitre.org/data/definitions/120.html))

### `COMP-129` — heap_narrowing_cast_overflow (`PRIMARY`)
- **DON'T:** NEVER cast an unsigned 64-bit length to 32 bits before sizing or indexing a heap allocation.
- **WHEN:** When translating 64-bit lengths or offsets into 32-bit allocator parameters in C/C++ engines.
- **WHY:** Narrowing wraps large lengths to small 32-bit sizes, under-allocating the heap buffer so subsequent writes corrupt adjacent heap metadata, vtables, or GOT entries.
- **PROOF:** CWE-122 / CVE-2021-43537 (forced u64-to-u32 cast causing integer overflow and heap corruption) ([source](https://cwe.mitre.org/data/definitions/122.html))

### `COMP-130` — arbitrary_write_control_data (`PRIMARY`)
- **DON'T:** DO NOT allow unvalidated computed offsets or counts to index target write addresses.
- **WHEN:** When performing indexed writes or image/mesh decoding in memory-unsafe C/C++ code.
- **WHY:** Integer overflow in address calculation turns a bounded write into a write-what-where primitive, letting a single-byte or pointer-width overwrite flip privilege flags or function pointers.
- **PROOF:** CWE-123 / CVE-2022-0545 (3D renderer integer overflow yielding write-what-where via crafted image) ([source](https://cwe.mitre.org/data/definitions/123.html))

### `COMP-131` — buffer_underwrite_length_mismatch (`PRIMARY`)
- **DON'T:** NEVER index backward from a buffer pointer using an unvalidated or mismatched length parameter.
- **WHEN:** When computing reverse offsets or verifying firmware/protocol buffers against an explicit size field.
- **WHY:** A small or inconsistent length value paired with a larger buffer drives the index before the buffer base, silently corrupting preceding variables or adjacent control data.
- **PROOF:** CWE-124 / CVE-2007-4580 (length parameter inconsistency CWE-130 causing buffer underflow) and CVE-2021-24018 ([source](https://cwe.mitre.org/data/definitions/124.html))

### `COMP-132` — sentinel_dependent_buffer_read (`PRIMARY`)
- **DON'T:** DO NOT scan variable-length buffers by relying solely on an in-band sentinel such as NUL.
- **WHEN:** When reading untrusted strings, audio/packet frames, or TPM payloads without an explicit bound.
- **WHY:** If the input omits the expected sentinel, the read continues past the buffer end into global or adjacent memory, leaking ASLR addresses or keys or triggering a segfault.
- **PROOF:** CWE-125 / CVE-2026-7320 (browser audio OOB read of global data) and CVE-2023-1018 (TPM 2-byte OOB read) ([source](https://cwe.mitre.org/data/definitions/125.html))

### `COMP-133` — unverified_protocol_length_overread (`PRIMARY`)
- **DON'T:** NEVER use a caller-supplied length field to bound a response copy without checking actual payload size.
- **WHEN:** When serializing or echoing buffered messages in C/C++ network or parser code.
- **WHY:** An inconsistent length parameter exceeding the real payload forces reads past the buffer end, disclosing adjacent heap secrets such as private keys and ASLR pointers.
- **PROOF:** CWE-126 / CVE-2014-0160 (Heartbleed inconsistent length parameter enabling out-of-bounds heap read) ([source](https://cwe.mitre.org/data/definitions/126.html))

### `COMP-134` — negative_index_buffer_underread (`PRIMARY`)
- **DON'T:** DO NOT dereference pointer offsets or signed indices without verifying they are non-negative.
- **WHEN:** When stepping backward through parser or document buffers in C/C++ conversion routines.
- **WHY:** A negative or underflowed offset reads memory prior to the buffer start, causing segmentation faults or leaking adjacent addresses that weaken ASLR.
- **PROOF:** CWE-127 / CVE-2021-40985 (HTML conversion package buffer under-read causing crash) ([source](https://cwe.mitre.org/data/definitions/127.html))

### `COMP-135` — signedness_truncation_alloc_size (`PRIMARY`)
- **DON'T:** NEVER pass allocation sizes derived from signed-to-unsigned promotions or integer truncations.
- **WHEN:** When computing byte counts from signed shorts or wider integers before calling heap or kernel pool allocators.
- **WHY:** Sign extension on negative values or bit truncation produces an unexpectedly small allocation size while the copy uses the original larger count, causing an out-of-bounds write.
- **PROOF:** CWE-131 / CVE-2025-27363 (signed short to unsigned long wraparound) and CVE-2020-17087 (integer truncation) ([source](https://cwe.mitre.org/data/definitions/131.html))

### `COMP-136` — unbounded_per_item_stack_alloc (`PRIMARY`)
- **DON'T:** DO NOT allocate stack buffers per input element or inside loops lacking an aggregate memory cap.
- **WHEN:** When iterating over filesystem entries, image dimensions, or decoded string chunks.
- **WHY:** Per-element stack allocations or overflow-induced infinite loops grow memory consumption linearly without bound, exhausting stack space or triggering out-of-memory crashes.
- **PROOF:** CWE-1325 / CVE-2019-20176 (per-file stack allocation exhaustion) and CVE-2013-1591 (overflow loop stack exhaustion) ([source](https://cwe.mitre.org/data/definitions/1325.html))

### `COMP-137` — external_format_string_variadic (`PRIMARY`)
- **DON'T:** NEVER pass externally controlled strings as the format argument to printf, syslog, or variadic formatters.
- **WHEN:** When logging or formatting user-derived text in C, C++, Perl, or Python variadic formatting APIs.
- **WHY:** Format specifiers injected by untrusted input cause variadic functions to pop unprovided stack/register arguments, leaking memory or writing arbitrary values to memory.
- **PROOF:** CWE-134 / CVE-2001-0717 and CVE-2002-0573 (externally-controlled format strings in syslog calls) ([source](https://cwe.mitre.org/data/definitions/134.html))

### `COMP-138` — monotonicity_wraparound_ub (`PRIMARY`)
- **DON'T:** DO NOT assume arithmetic increments or epoch timestamps remain greater than their prior values.
- **WHEN:** When validating buffer lengths, loop bounds, or 32-bit Unix timestamps near representation limits.
- **WHY:** Integer overflow wraps values to small or negative numbers (and triggers UB for signed integers in C/C++), breaking bounds checks, allocation math, and time-based protections.
- **PROOF:** CWE-190 / CVE-2025-55067 (2038 epoch rollover breaking auth) and CVE-2025-46687 (overflow before allocation) ([source](https://cwe.mitre.org/data/definitions/190.html))

### `COMP-139` — unzeroized_buffer_reuse_leak (`PRIMARY`)
- **DON'T:** NEVER release heap blocks or emit padded network frames without zeroizing residual bytes first.
- **WHEN:** When freeing cryptographic buffers or padding short NIC/protocol frames before reuse or transmission.
- **WHY:** Reused allocators and unpadded packet trailers retain prior sensitive contents in slack bytes, exposing private keys or kernel memory to subsequent readers.
- **PROOF:** CWE-226 / CVE-2003-0001 (NIC drivers omitting null-byte padding) and CVE-2019-3733 (uncleared crypto heap) ([source](https://cwe.mitre.org/data/definitions/226.html))

### `COMP-140` — realloc_sensitive_heap_leak (`PRIMARY`)
- **DON'T:** DO NOT call realloc() to resize heap buffers containing cryptographic keys or sensitive secrets.
- **WHEN:** When growing or shrinking C/C++ heap allocations that store sensitive material.
- **WHY:** When realloc() relocates the buffer to a new address, it copies the payload and frees the old chunk without zeroizing it, leaving plaintext secrets on the free list.
- **PROOF:** CWE-244 / CVE-2019-3733 (cryptography library failing to clear heap memory before release/realloc) ([source](https://cwe.mitre.org/data/definitions/244.html))

### `COMP-141` — c_signal_handler_reentrancy (`PRIMARY`)
- **DON'T:** NEVER invoke non-async-signal-safe library functions or mutate shared global state inside a C/C++ signal handler without masking concurrent signals.
- **WHEN:** When registering POSIX or C/C++ signal handlers in processes that share global data structures or run with elevated privileges.
- **WHY:** An incoming signal can preempt main execution or an active handler mid-update, corrupting global invariants and allowing unguarded library calls to execute arbitrary code with the interrupted context's privileges.
- **PROOF:** CWE-364; CVE-1999-0035, CVE-2001-0905, CVE-2001-1349 ([source](https://cwe.mitre.org/data/definitions/364.html))

### `COMP-142` — concurrent_thread_resource_teardown (`PRIMARY`)
- **DON'T:** DO NOT allow one thread to destroy or deallocate a shared object while another thread holds an unsynchronized live reference to it.
- **WHEN:** When two or more threads access a shared heap object or resource concurrently without mutual exclusion or atomic lifetime tracking.
- **WHY:** Overcoming or omitting synchronization lets the destroying thread free the backing memory mid-operation in the sibling thread, turning a thread-level race into undefined execution and a use-after-free.
- **PROOF:** CWE-366; CVE-2022-2621 ([source](https://cwe.mitre.org/data/definitions/366.html))

### `COMP-143` — toctou_uninitialized_state_race (`PRIMARY`)
- **DON'T:** NEVER rely on a pre-use validation check or allow execution abort paths to leave partially initialized structures reachable across threads.
- **WHEN:** When verifying external artifacts before execution or initializing shared runtime structures in multi-threaded or abortable execution paths.
- **WHY:** Because validation and consumption are non-atomic, a concurrent actor can swap the verified resource or abort initialization mid-flight, causing subsequent operations to execute untrusted code or hit dangling pointers.
- **PROOF:** CWE-367; CVE-2015-1743, CVE-2003-0813, CVE-2004-0594 ([source](https://cwe.mitre.org/data/definitions/367.html))

### `COMP-144` — c_error_path_double_free (`PRIMARY`)
- **DON'T:** DO NOT invoke free() on a pointer in error-recovery or signal-handler cleanup paths without nullifying the pointer or guaranteeing single ownership.
- **WHEN:** In C/C++ memory-unsafe code during error unwinding, exception handling, or signal handlers that perform heap cleanup.
- **WHY:** Error branches or reentrant signal races can re-enter cleanup for an already-freed address, corrupting allocator free-list metadata and enabling arbitrary memory modification or code execution.
- **PROOF:** CWE-415; CVE-2006-5051, CVE-2004-0642, CVE-2004-0772 ([source](https://cwe.mitre.org/data/definitions/415.html))

### `COMP-145` — c_dangling_pointer_use_after_free (`PRIMARY`)
- **DON'T:** NEVER retain or dereference a pointer after its backing heap allocation is freed, even before the memory appears overwritten.
- **WHEN:** In C/C++ or memory-unsafe runtimes when pointers outlive free() across missing lock checks or asynchronous lifecycle transitions.
- **WHY:** The allocator can reassign the freed chunk to an unrelated object or consolidate adjacent chunks, so reads via the stale pointer leak heap contents and writes silently corrupt new allocations or chunk headers.
- **PROOF:** CWE-416; CVE-2023-38160, CVE-2023-5447, CVE-2022-20141 ([source](https://cwe.mitre.org/data/definitions/416.html))

### `COMP-146` — c_sizeof_pointer_misallocation (`PRIMARY`)
- **DON'T:** DO NOT pass a pointer variable or pointer type to sizeof() when computing buffer allocation or copy byte counts.
- **WHEN:** In C/C++ allocation, memcpy, or buffer-sizing expressions where the operand is a pointer rather than the dereferenced pointee or array.
- **WHY:** sizeof(ptr) evaluates to the fixed pointer width instead of the target struct or buffer size, producing severe under-allocations that trigger out-of-bounds reads, buffer overflows, or crashes.
- **PROOF:** CWE-467; CVE-2025-33132 ([source](https://cwe.mitre.org/data/definitions/467.html))

### `COMP-147` — async_timer_null_dereference (`PRIMARY`)
- **DON'T:** NEVER assume a table entry or pointer remains non-NULL across asynchronous timer callbacks, failed I/O reads, or zero-page-mappable privileged execution.
- **WHEN:** When timers mutate shared lookup tables, I/O operations can fail silently, or privileged code runs on platforms where address 0x0 can be mapped.
- **WHY:** Timer races or unhandled read failures leave pointers NULL at dereference sites, crashing the process or—if 0x0 is mapped in privileged contexts—reading and writing attacker-controlled zero-page memory.
- **PROOF:** CWE-476; CVE-2024-41130, CVE-2005-3274, CVE-2002-1912 ([source](https://cwe.mitre.org/data/definitions/476.html))

### `COMP-148` — c_non_struct_pointer_cast (`PRIMARY`)
- **DON'T:** NEVER cast a non-structure or mismatched union pointer to a structure type and dereference its member fields.
- **WHEN:** In C/C++ decoders, parsers, or low-level code that type-puns raw pointers or accesses union variants without verifying the active type.
- **WHY:** Field offsets computed from the target struct layout read or overwrite adjacent variables in memory outside the actual object bounds, causing memory access faults or silent data corruption.
- **PROOF:** CWE-588; CVE-2021-3510 ([source](https://cwe.mitre.org/data/definitions/588.html))

### `COMP-149` — c_free_non_heap_pointer (`PRIMARY`)
- **DON'T:** DO NOT pass stack, static, or non-allocator pointers to free() or reallocation routines expecting heap-allocated chunks.
- **WHEN:** In C parsers or buffer-expansion paths where a pointer may still reference a stack or non-heap buffer instead of malloc/calloc/realloc memory.
- **WHY:** Heap management treats adjacent stack or static data before the pointer as allocator chunk metadata, corrupting free lists and potentially yielding an arbitrary write-what-where primitive.
- **PROOF:** CWE-590; CVE-2023-22291 ([source](https://cwe.mitre.org/data/definitions/590.html))

### `COMP-150` — unbounded_recursion_stack_exhaustion (`PRIMARY`)
- **DON'T:** NEVER recurse on user-controlled nesting, cyclic references, or mutable termination inputs without an explicit depth bound and cycle detection.
- **WHEN:** In parsers, serializers, or interpreters processing deeply nested arrays, self-referential pointers, or inputs mutated during recursive descent.
- **WHY:** Unbounded call frames exhaust stack or interpreter memory limits, crashing the process or triggering runtime termination errors that can leak internal paths and state.
- **PROOF:** CWE-674; CVE-2007-1285, CVE-2007-3409, CVE-2016-10707 ([source](https://cwe.mitre.org/data/definitions/674.html))

### `COMP-151` — integer_narrowing_heap_underallocation (`PRIMARY`)
- **DON'T:** NEVER narrow 64-bit unsigned size values or perform unchecked integer arithmetic when computing heap allocation byte counts.
- **WHEN:** In C/C++ memory allocation size calculations driven by message metadata or 64-bit lengths cast down to 32-bit integers.
- **WHY:** Truncation or integer wraparound produces a small allocation size while subsequent copy loops use the original un-truncated length, causing immediate heap buffer overflow.
- **PROOF:** CWE-680; CVE-2021-43537, CVE-2017-1000121 ([source](https://cwe.mitre.org/data/definitions/680.html))

### `COMP-152` — unchecked_allocator_null_return (`PRIMARY`)
- **DON'T:** DO NOT dereference pointers returned by malloc() or input-splitting parsers without immediately checking for NULL.
- **WHEN:** In C/C++ code handling attacker-controlled allocation sizes (e.g., Content-Length) or malformed delimiter inputs.
- **WHY:** Oversized length fields cause malloc() to fail and return NULL, and missing delimiters cause parsers to return NULL, leading directly to process crashes or 0x0 memory access in privileged environments.
- **PROOF:** CWE-690; CVE-2008-1052, CVE-2006-6227, CVE-2006-2555 ([source](https://cwe.mitre.org/data/definitions/690.html))

### `COMP-153` — narrowing_integer_cast_truncation (`PRIMARY`)
- **DON'T:** NEVER forcibly cast an unsigned 64-bit integer to a 32-bit integer before bounds or allocation checks.
- **WHEN:** When computing buffer sizes or offsets from 64-bit lengths in C/C++ memory-unsafe code.
- **WHY:** Narrowing discards upper bits, causing wraparound into small values that under-allocate heap buffers and lead to corruption.
- **PROOF:** CWE-704 / CVE-2021-43537: 64-bit to 32-bit unsigned integer cast caused overflow and heap corruption. ([source](https://cwe.mitre.org/data/definitions/704.html))

### `COMP-154` — ub_overflow_check_elimination (`PRIMARY`)
- **DON'T:** DO NOT rely on post-hoc signed arithmetic overflow checks that depend on undefined behavior in C/C++.
- **WHEN:** When compiling security-critical bounds or overflow guards under optimizing C/C++ compilers.
- **WHY:** Compilers assume undefined overflow never occurs and legally eliminate the guard as dead code, leaving memory writes unprotected.
- **PROOF:** CWE-733 / CVE-2008-1685 & CVE-2019-1010006: compiler optimization removed overflow checks. ([source](https://cwe.mitre.org/data/definitions/733.html))

### `COMP-155` — interior_pointer_deallocation (`PRIMARY`)
- **DON'T:** NEVER pass an interior offset pointer returned from a heap buffer into free() instead of the base allocation pointer.
- **WHEN:** When a helper allocates a buffer via calloc/malloc and returns a pointer advanced to an internal index.
- **WHY:** Heap allocators expect metadata immediately preceding the base address, so freeing an interior pointer corrupts allocator state or crashes.
- **PROOF:** CWE-761 / CVE-2019-11930: helper returned an indexed pointer inside a calloc buffer that callers passed to free(). ([source](https://cwe.mitre.org/data/definitions/761.html))

### `COMP-156` — mismatched_allocator_deallocator (`PRIMARY`)
- **DON'T:** NEVER deallocate a malloc-allocated buffer using C++ delete or delete[] across allocator boundaries.
- **WHEN:** When mixing C heap routines and C++ object array operators in the same rendering or runtime codebase.
- **WHY:** Incompatible routines expect different heap headers and destructor semantics, causing heap metadata corruption or crashes.
- **PROOF:** CWE-762 / CVE-2025-11015: 3D engine rendering backend called delete[] on a buffer allocated with malloc(). ([source](https://cwe.mitre.org/data/definitions/762.html))

### `COMP-157` — pointer_decrement_underflow (`PRIMARY`)
- **DON'T:** DO NOT decrement a buffer scan index or pointer in a trimming loop without enforcing a start-of-buffer lower bound.
- **WHEN:** When scanning backward over strings or buffers that may consist entirely of delimiter or whitespace bytes.
- **WHY:** Unbounded backward iteration steps past index zero into memory preceding the buffer, corrupting adjacent state or crashing.
- **PROOF:** CWE-786 / CVE-2007-1584: all-whitespace string caused a backward search counter to decrement before the buffer. ([source](https://cwe.mitre.org/data/definitions/786.html))

### `COMP-158` — signed_to_unsigned_size_promotion (`PRIMARY`)
- **DON'T:** NEVER assign a signed short value directly to an unsigned long allocation size or omit parentheses in size arithmetic.
- **WHEN:** When computing buffer allocation sizes from signed fields or multi-operator expressions in C/C++.
- **WHY:** Sign extension or unexpected operator precedence produces wrapped or miscalculated lengths, allocating undersized buffers for writes.
- **PROOF:** CWE-787 / CVE-2025-27363 & CVE-2026-7270: signed short to unsigned long conversion and missing parentheses caused OOB writes. ([source](https://cwe.mitre.org/data/definitions/787.html))

### `COMP-159` — unbounded_format_precision_overflow (`PRIMARY`)
- **DON'T:** DO NOT pass untrusted or unbounded precision specifiers into formatted string output into fixed buffers.
- **WHEN:** When formatting strings using dynamic width or precision fields against stack or heap destination buffers.
- **WHY:** Excessive precision values expand formatted output past the buffer tail, overwriting adjacent control data or application flags.
- **PROOF:** CWE-788 / CVE-2009-0689: large precision value in a format string triggered a buffer overflow. ([source](https://cwe.mitre.org/data/definitions/788.html))

### `COMP-160` — unbounded_alloca_stack_exhaustion (`PRIMARY`)
- **DON'T:** NEVER pass untrusted or unvalidated message sizes to stack allocation primitives such as ::alloca().
- **WHEN:** When encoding variable-length messages or multi-band data whose size originates from external input.
- **WHY:** Stack allocators lack graceful failure signaling and over-extend past the stack guard page, causing immediate segfaults or exhaustion.
- **PROOF:** CWE-789 / CVE-2010-3701: using ::alloca() for message encoding allowed large messages to trigger segmentation faults. ([source](https://cwe.mitre.org/data/definitions/789.html))

### `COMP-161` — uninitialized_length_buffer_copy (`PRIMARY`)
- **DON'T:** DO NOT use a length value read from uninitialized memory or unvalidated packet headers in sequential buffer copies.
- **WHEN:** When invoking sequential read or copy primitives whose byte count derives from local variables or packet fields.
- **WHY:** Garbage stack values or mismatched packet lengths exceed destination capacity, triggering out-of-bounds memory access or infinite loops.
- **PROOF:** CWE-805 / CVE-2011-0105 & CVE-2011-1848: uninitialized or packet-derived length values caused out-of-bounds buffer access. ([source](https://cwe.mitre.org/data/definitions/805.html))

### `COMP-162` — untrusted_handle_pointer_cast (`PRIMARY`)
- **DON'T:** NEVER cast raw integer values or unvalidated handles from external IPC/network messages directly into pointers.
- **WHEN:** When deserializing opaque handles or packet fields across process or privilege boundaries in C/C++.
- **WHY:** Dereferencing or invoking a forged address bypasses type guarantees and redirects control flow or memory accesses arbitrarily.
- **PROOF:** CWE-822 / CVE-2007-5655 & CVE-2010-2299: packet values and unreplaced handles were interpreted directly as pointers. ([source](https://cwe.mitre.org/data/definitions/822.html))

### `COMP-163` — unvalidated_pointer_arithmetic_offset (`PRIMARY`)
- **DON'T:** DO NOT perform pointer arithmetic using file-derived size or opcode offset fields without range validation.
- **WHEN:** When parsing binary records, media containers, or bytecode opcodes to compute in-memory or file pointers.
- **WHY:** Out-of-range offsets advance a valid base pointer outside its allocated object, permitting arbitrary reads or memory corruption.
- **PROOF:** CWE-823 / CVE-2009-3129 & CVE-2010-1281: invalid record size and untrusted file values used as pointer offsets. ([source](https://cwe.mitre.org/data/definitions/823.html))

### `COMP-164` — uninitialized_union_pointer_access (`PRIMARY`)
- **DON'T:** NEVER read or free pointer members inside local structs or C unions before explicitly initializing every active field.
- **WHEN:** When stack-allocated structs or discriminated C unions hold pointer fields across conditional initialization paths.
- **WHY:** Uninitialized pointer slots retain stale stack bit patterns, causing crashes or arbitrary frees during cleanup or dereference.
- **PROOF:** CWE-824 / CVE-2018-14641 & CVE-2024-32878: uninitialized C union member and pointer led to invalid pointer access and free. ([source](https://cwe.mitre.org/data/definitions/824.html))

### `COMP-165` — multi_purpose_variable_lifetime_aliasing (`PRIMARY`)
- **DON'T:** NEVER reuse a single pointer variable for multiple unrelated lifetimes or roles within the same function.
- **WHEN:** When complex control flow in C/C++ shares one local pointer across distinct allocation and cleanup paths.
- **WHY:** Overlapping lifetimes obscure whether the referenced memory was already released, causing expired pointer dereferences.
- **PROOF:** CWE-825 / CVE-2023-26463: reusing one variable for multiple purposes in a function led to expired pointer dereference. ([source](https://cwe.mitre.org/data/definitions/825.html))

### `COMP-166` — loose_type_confusion_and_size_mismatch (`PRIMARY`)
- **DON'T:** NEVER access an allocated object through an incompatible type pointer or compare hashes with type-coercing operators.
- **WHEN:** When casting polymorphic structures in C/C++ or comparing cryptographic digests in dynamically typed languages like PHP.
- **WHY:** Type confusion causes reads past smaller backing buffers in native code or numeric coercion bypasses in dynamic equality checks.
- **PROOF:** CWE-843 / CVE-2011-0611 & CVE-2025-32352: size inconsistency enabled code execution; PHP MD5 numeric coercion bypassed auth. ([source](https://cwe.mitre.org/data/definitions/843.html))

### `COMP-168` — opaque_types_and_lifetimes (`PRIMARY`)
- **DON'T:** NEVER accept return-position `impl Trait` opaque types without filtering captured lifetimes and checking for self-referential recursion and invalid nesting.
- **WHEN:** Implementing existential `impl Trait` return types in a compiler type checker with generic parameters and lifetime elision.
- **WHY:** Existential return types conceal concrete underlying types; without explicit lifetime filtering (#44725) and cycle/nesting validation, the compiler accepts unsound out-of-scope lifetimes (#46541), fails to catch infinitely recursive types (#38064), accepts invalid nested `impl Trait` (#48072), and ICEs on elision or universal/existential combinations.
- **PROOF:** rust-lang/rust#34511 (issues #46541 out-of-scope lifetimes, #38064 undetected infinitely recursive types, PR #48072 nested impl Trait, and ICEs #43396, #46685, #46464) ([source](https://github.com/rust-lang/rust/issues/34511))

### `COMP-171` — rust_memory_model_and_aliasing (`PRIMARY`)
- **DON'T:** NEVER use `static mut` for global mutable state when interior mutability inside a `Sync`-abstracted `static` (`UnsafeCell` / `SyncUnsafeCell`) can guard accesses.
- **WHEN:** Holding mutable global state or implementing custom synchronization wrappers for statics in Rust.
- **WHY:** Taking references to `static mut` forces the programmer to prove that every borrow anywhere in the program is globally non-reentrant—an almost impossible invariant even in mature crates like `lazy-static`—whereas `static` with `UnsafeCell`/`SyncUnsafeCell` only requires reentrancy-freedom at actual synchronized data accesses.
- **PROOF:** rust-lang/rust#53639 and lazy-static.rs#117 (reentrancy UB analysis motivating `SyncUnsafeCell` in PR #95438) ([source](https://github.com/rust-lang/rust/issues/53639))

### `COMP-172` — rust_soundness_trust_boundaries (`PRIMARY`)
- **DON'T:** NEVER assume safe OS filesystem APIs (`File::open`, `OpenOptions::open`) preserve memory safety or try to patch them by blocklisting `/proc` paths.
- **WHEN:** Defining or auditing safe-vs-unsafe language trust boundaries for filesystem I/O on OSes that expose process memory files like `/proc/self/mem`.
- **WHY:** Safe Rust with zero `unsafe` code can open `/proc/self/mem` for writing, seek to a stack variable's address cast from a raw pointer, and overwrite arbitrary process memory; blocklisting `/proc` path prefixes fails because symlinks created anywhere on the filesystem can resolve to `/proc/self/mem`.
- **PROOF:** rust-lang/rust#32670 (zero-`unsafe` arbitrary memory overwrite via `OpenOptions::open("/proc/self/mem")`, `seek`, and `write`) ([source](https://github.com/rust-lang/rust/issues/32670))

### `COMP-173` — compiler_codegen_and_alias_analysis (`PRIMARY`)
- **DON'T:** NEVER enable LLVM `noalias` emission on mutable references unconditionally without verifying LLVM optimizer passes against miscompilation regressions.
- **WHEN:** Lowering exclusive mutable borrow semantics (`&mut T`) to LLVM IR `noalias` pointer/argument attributes in a compiler codegen backend.
- **WHY:** Repeated LLVM bugs in handling mutable `noalias` annotations caused silent miscompilations of valid Rust programs, forcing `rustc` to disable mutable `noalias` by default via `-Zmutable-noalias=no` across multiple release cycles before re-enabling it.
- **PROOF:** rust-lang/rust#54878 (tracking re-enablement after `-Zmutable-noalias=no` default in PR #54639 and earlier LLVM noalias regression #31681) ([source](https://github.com/rust-lang/rust/issues/54878))

### `COMP-174` — const_eval_and_static_allocation (`PRIMARY`)
- **DON'T:** NEVER emit unnamed nested allocations to LLVM when lowering `&mut` references inside `static` or `static mut` item initializers.
- **WHEN:** Supporting `&mut T` in `const`/`static` contexts where one `static mut` item is initialized from another (`static mut BAR = FOO`).
- **WHY:** If `static mut FOO: &'static mut i32 = &mut 42` contains an unnamed inner allocation and `static mut BAR: &'static mut i32 = FOO` reuses it, LLVM duplicates the inner mutable allocation instead of aliasing the single target; nested static allocations must carry names relative to their original static item so LLVM neither duplicates nor deduplicates them.
- **PROOF:** rust-lang/rust#57349 and #79738 (LLVM duplication of inner `&mut i32` across `static mut FOO` and `static mut BAR`) ([source](https://github.com/rust-lang/rust/issues/57349))

### `COMP-175` — const_eval_and_interning (`PRIMARY`)
- **DON'T:** NEVER rely on the declared static Rust type structure to drive `const` result interning when `transmute` is allowed in `const` evaluation.
- **WHEN:** Interning final evaluated allocations and values in a CTFE engine that permits both `&mut` references and `transmute` inside `const` blocks.
- **WHY:** Because `const` `transmute` can reinterpret arbitrary memory representations across unrelated types, an interner that inspects the declared outer type to decide allocation mutability or equivalence misclassifies reinterpreted data and corrupts const-allocation invariants, requiring type-independent interning.
- **PROOF:** rust-lang/rust#57349 (`const` interning over-reliance on types with `const` `transmute`, fixed in PR #119044) ([source](https://github.com/rust-lang/rust/issues/57349))

### `COMP-177` — ffi_and_abi_soundness (`PRIMARY`)
- **DON'T:** NEVER call a C-compatible variadic function across FFI unless caller and callee agree on both variadicity and the exact count of fixed arguments.
- **WHEN:** Declaring `extern` bindings or invoking `c_variadic` (`...`) functions across Rust/C FFI boundaries.
- **WHY:** Target ABIs pass variadic and non-variadic calls using distinct register-saving, stack-spilling, and vector-count conventions anchored to the fixed parameter boundary; any mismatch in variadicity or fixed-argument count between caller and callee causes misread registers/stack slots and undefined behavior.
- **PROOF:** rust-lang/rust#44930 (RFC 2137 ABI compatibility UB requirement on variadicity and fixed argument count agreement) ([source](https://github.com/rust-lang/rust/issues/44930))

### `COMP-178` — ffi_and_abi_soundness (`PRIMARY`)
- **DON'T:** DO NOT pass a `VaList` produced under one calling convention (such as `sysv64` on Linux) into an `extern` function expecting a different ABI like `extern "win64"`.
- **WHEN:** Forwarding `VaList` values across `extern` functions with explicit platform calling conventions in C-variadic FFI code.
- **WHY:** Each calling convention defines its own incompatible `VaList` memory layout and register-save-area offsets; passing a Linux `sysv64` `VaList` to an `extern "win64"` signature silently mismatches the underlying ABI representation and corrupts variadic argument extraction.
- **PROOF:** rust-lang/rust#44930 (unresolved cross-ABI `VaList` issue passing Linux `sysv64` `VaList` into `extern "win64"` `fn foo(_: VaList)`) ([source](https://github.com/rust-lang/rust/issues/44930))

### `COMP-179` — ffi_and_abi_soundness (`PRIMARY`)
- **DON'T:** NEVER allow a `VaList` created inside a C-variadic function to carry an unanchored lifetime that lets it outlive its originating function invocation.
- **WHEN:** Type-checking and lifetime-lowering `VaList<'_>` parameters or locals in C-compatible variadic functions.
- **WHY:** A `VaList` references stack slots and caller-argument save areas tied to the active variadic call frame; if the compiler fails to synthesize an internal lifetime bounding `VaList<'_>` to that function call, the `VaList` can escape via return values or closures and cause dangling stack-frame UB.
- **PROOF:** rust-lang/rust#44930 (RFC 2137 requirement that the compiler internally determine `VaList<'_>` lifetime so it cannot outlive its creating variadic function) ([source](https://github.com/rust-lang/rust/issues/44930))

### `COMP-215` — kernel_projection_soundness (`PRIMARY`)
- **DON'T:** DO NOT treat Lean 4 checked kernel declarations (addDecl) as sound if they contain raw metaprogrammed Expr.proj nodes
- **WHEN:** When constructing or auditing Lean 4 kernel Expr ASTs via metaprogramming (mkProj) and submitting them through the checked addDecl path.
- **WHY:** The Lean 4 kernel accepts a checked inductive declaration containing an Expr.proj whose structure name (C) does not match the projected value's type (W), which combined with hash/approxDepth-colliding expressions permits an axiom-free proof of False without sorry, unsafeCast, FFI, or skipKernelTC.
- **PROOF:** leanprover/lean4#14576: Metaprogrammed Bug.lean submits an inductive declaration E via checked addDecl using mkProj ``C 0 (mkProj ``C 0 w) on w : W and proves False with zero axioms. ([source](https://github.com/leanprover/lean4/issues/14576))

### `COMP-220` — runtime_io_buffer_overflow (`PRIMARY`)
- **DON'T:** DO NOT pass untrusted or near-SIZE_MAX USize counts directly to IO.FS.Handle.read in Lean 4
- **WHEN:** When reading from an IO.FS.Handle in Lean 4 with a USize byte count close to USize.size - 1 (e.g., (0 : USize) - 1 on 64-bit).
- **WHY:** An integer overflow in the C runtime function lean_io_prim_handle_read computes a tiny heap allocation while forwarding the original huge count to fread, triggering a heap buffer overflow and crashing the process with bad address (error code 14).
- **PROOF:** leanprover/lean4#13388: Calling 'h.read ((0 : USize) - 1)' on Lean 4.31.0-nightly-2026-04-13 triggers Valgrind memcheck errors and crashes with 'uncaught exception: bad address (error code: 14)'. ([source](https://github.com/leanprover/lean4/issues/13388))

### `COMP-236` — cpp_relaxed_atomics_oota (`PRIMARY`)
- **DON'T:** DO NOT rely on C++ memory_order_relaxed loads feeding atomic stores to prevent circular out-of-thin-air values across threads.
- **WHEN:** When designing lock-free code where two or more threads perform memory_order_relaxed loads whose results feed into stores to another thread's atomic variables.
- **WHY:** Hardware or compilers can speculatively predict a value (such as 42) for both relaxed loads, execute the dependent stores to the peer atomic variables, and then validate their initial guesses against the peer thread's speculatively written values, creating a self-justifying cycle not prohibited by the formal memory model.
- **PROOF:** Paul E. McKenney and Hans Boehm (CppCon 2020, 'A Relaxed Guide to memory_order_relaxed') show that two threads reading x/y with memory_order_relaxed and storing 42 back can legitimately produce r1 == r2 == 42 under the C++ memory model. ([source](https://www.youtube.com/watch?v=cWkUqK71DZ0))

### `COMP-237` — cpp_relaxed_atomics_ub_speculation (`PRIMARY`)
- **DON'T:** NEVER index an array or trigger potential undefined behavior using an unvalidated memory_order_relaxed load alongside concurrent atomic writes.
- **WHEN:** When a memory_order_relaxed load is used as an array index, pointer offset, or branch condition before verifying it is within valid bounds.
- **WHY:** If the compiler or CPU speculates an invalid out-of-bounds value for the relaxed load, the resulting out-of-bounds access triggers C++ undefined behavior, which formally allows corrupting the partner atomic variable with the speculated value and confirming r1 == r2 == 42 out of thin air.
- **PROOF:** Paul E. McKenney and Hans Boehm (CppCon 2020, 'A Relaxed Guide to memory_order_relaxed') demonstrate that an unchecked relaxed load r1 used in a[r1] = 42 can speculatively trigger an out-of-bounds UB write that populates y = 42 even when no valid store of 42 exists in the program. ([source](https://www.youtube.com/watch?v=cWkUqK71DZ0))

### `COMP-239` — cpp_relaxed_atomics_compiler_reordering (`PRIMARY`)
- **DON'T:** NEVER assume unexecuted fallback branches or post-load assignments after a memory_order_relaxed load cannot cause compiler store-hoisting.
- **WHEN:** When writing branches or value-normalization logic (e.g., clamping or fallback assignment) between a memory_order_relaxed load and a subsequent atomic store.
- **WHY:** Even if the fallback branch never executes at runtime, compiler dataflow analysis sees that the local variable must equal the constant after the `if`, allowing the optimizer to eliminate the dependency and hoist the atomic store ahead of the relaxed load in existing implementations.
- **PROOF:** Hans Boehm (CppCon 2020, 'A Relaxed Guide to memory_order_relaxed') shows an example adding an unexecuted `if (r2 != 42) r2 = 42;` branch after a relaxed load, which convinces existing C++ compilers that r2 is always 42 and triggers real out-of-thin-air execution. ([source](https://www.youtube.com/watch?v=cWkUqK71DZ0))

### `COMP-240` — cpp_posix_thread_safety_aliasing (`PRIMARY`)
- **DON'T:** NEVER assume a POSIX-documented "thread-safe" function like memcpy is safe to call concurrently when threads share a mutable or output argument.
- **WHEN:** When invoking standard C or POSIX library functions documented as "thread-safe" across multiple threads that pass pointers or references to the same object.
- **WHY:** Function-level POSIX thread safety only guarantees that the function does not corrupt hidden internal static state; concurrent invocations still write concurrently to the caller-supplied destination address, causing data races and silent memory corruption.
- **PROOF:** Geoffrey Romer (CppCon 2018, 'What do you mean "thread-safe"?') demonstrates that concurrent calls to POSIX-thread-safe `memcpy` into a shared global `out` buffer race and clobber each other, whereas writing to thread-local buffers is safe. ([source](https://www.youtube.com/watch?v=s5PCh_FaMfM))

### `COMP-242` — cpp_stdlib_api_races (`PRIMARY`)
- **DON'T:** NEVER perform concurrent non-const operations (or read concurrently with a modification) on a std::string or class type without synchronization.
- **WHEN:** When sharing std::string or standard library objects across threads where at least one thread performs a non-const operation.
- **WHY:** Even if a specific standard library implementation happened to avoid a raw scalar data race via internal atomics, calling operations concurrently outside the type's API contract constitutes an API race, triggering undefined behavior and breaking invariants across platforms.
- **PROOF:** Geoffrey Romer (CppCon 2018, 'What do you mean "thread-safe"?') notes that although class types like `std::string` are not standardese 'memory locations' (and a vendor could theoretically use internal atomics), concurrent unsynchronized modification and access is an API race and always undefined behavior. ([source](https://www.youtube.com/watch?v=s5PCh_FaMfM))

### `COMP-244` — cpp_thread_safe_object_lifetime (`PRIMARY`)
- **DON'T:** NEVER destroy even a fully "thread-safe" internally synchronized C++ object concurrently with any other operation on that object.
- **WHEN:** When tearing down or deleting an internally synchronized C++ object (such as one guarded by an internal mutex) while worker threads still hold references to it.
- **WHY:** The object's destructor tears down its internal mutex or synchronization state; any concurrent thread accessing the object during or after destruction attempts to lock or read destroyed memory, resulting in use-after-free undefined behavior.
- **PROOF:** Geoffrey Romer (CppCon 2018, 'What do you mean "thread-safe"?') explicitly warns that even for thread-safe types, destruction cannot race with any other operation and requires external lifetime coordination such as `std::shared_ptr`. ([source](https://www.youtube.com/watch?v=s5PCh_FaMfM))

### `COMP-247` — cpp_logical_const_thread_compatibility (`PRIMARY`)
- **DON'T:** NEVER mutate `mutable` members or physical state inside a C++ `const` method or friend function without internal synchronization.
- **WHEN:** When implementing lazy initialization, caching, memoization, or reference counting inside `const` methods of a thread-compatible C++ class.
- **WHY:** Callers and the C++ type system rely on `const` method signatures to prove that concurrent calls will not mutate state; an unsynchronized write to a `mutable` member inside a `const` method silently triggers data races and API races under concurrent read-only sharing.
- **PROOF:** Geoffrey Romer (CppCon 2018, 'What do you mean "thread-safe"?') explains Google's 'thread-compatible' contract: `const` guarantees safe concurrent reads unless `mutable` fields or friend functions modify physical state behind a logically `const` interface. ([source](https://www.youtube.com/watch?v=s5PCh_FaMfM))

### `COMP-250` — cpp_moved_from_container_state (`PRIMARY`)
- **DON'T:** NEVER assume a moved-from std::vector or standard object is empty or treat queries on it as an error-condition check.
- **WHEN:** When calling state-querying methods like empty() on a standard container after it has been passed to std::move().
- **WHY:** The C++ standard guarantees only a valid-but-unspecified state after a move, meaning empty() can legitimately return either true or false depending on implementation and small-buffer or allocator behavior, breaking code that relies on post-move emptiness.
- **PROOF:** Jason Turner ("Back to Basics: C++ API Design", CppCon 2022) explains that calling is_empty() on a moved-from std::vector is not an error condition and can return either false or true because moved-from standard objects are only guaranteed to be in a valid-but-unspecified state. ([source](https://www.youtube.com/watch?v=zL-vn_pGGgY))

### `COMP-254` — cpp_noexcept_compile_acceptance (`PRIMARY`)
- **DON'T:** NEVER assume declaring a C++ function noexcept prevents code that throws exceptions from compiling inside it.
- **WHEN:** When adding noexcept to C++ function signatures whose bodies or indirect callees still contain throw paths.
- **WHY:** The C++ standard requires compilers to accept throw expressions inside noexcept functions rather than rejecting them at compile time, turning any executed throw path into an immediate unrecoverable std::terminate() process crash at runtime.
- **PROOF:** Jason Turner ("Back to Basics: C++ API Design", CppCon 2022) live-compiles a noexcept function containing a direct throw statement, proving the compiler is required to accept it while GCC and Clang only emit a warning that throwing will always call std::terminate. ([source](https://www.youtube.com/watch?v=zL-vn_pGGgY))

### `COMP-255` — cpp_noexcept_try_catch_elision (`PRIMARY`)
- **DON'T:** DO NOT wrap a noexcept C++ function call in a try/catch block expecting to catch exceptions thrown inside it.
- **WHEN:** When writing caller error-handling logic around functions annotated with noexcept in C++.
- **WHY:** No exception can unwind past a noexcept boundary; compilers like GCC aggressively optimize away the caller's try/catch block entirely, and any exception thrown inside the noexcept function unconditionally invokes std::terminate().
- **PROOF:** Jason Turner ("Back to Basics: C++ API Design", CppCon 2022) demonstrates a try/catch block in main() calling a throwing noexcept function, explaining that the try/catch is irrelevant because GCC removes it and relies on the runtime to call std::terminate while Clang inserts terminate directly. ([source](https://www.youtube.com/watch?v=zL-vn_pGGgY))

### `COMP-258` — cpp_lambda_nodiscard_standard_support (`PRIMARY`)
- **DON'T:** DO NOT apply [[nodiscard]] directly to a C++ lambda declarator when targeting C++20 or earlier language standards.
- **WHEN:** When annotating inline lambda functions whose return values should not be discarded in pre-C++23 codebases.
- **WHY:** A grammar loophole in C++17 and C++20 disallowed [[nodiscard]] on lambda declarators, causing portability or compilation failures unless targeting C++23 or returning a [[nodiscard]]-annotated type instead.
- **PROOF:** Jason Turner ("Back to Basics: C++ API Design", CppCon 2022) notes that C++23 specifically closed a minor loophole in the standard that previously prohibited applying [[nodiscard]] to a lambda. ([source](https://www.youtube.com/watch?v=zL-vn_pGGgY))

### `COMP-001` — algorithms_and_invariants (`ENCYC`)
- **DON'T:** NEVER execute binary search on an unsorted array.
- **WHEN:** Searching an array of n elements via midpoint comparison and half-interval elimination prior to sorting.
- **WHY:** Binary search eliminates the half-interval where the target cannot lie under monotonic order; on an unsorted array, discarding a half eliminates valid regions containing the target and yields false misses in O(log n) steps.
- **PROOF:** Half-interval elimination precondition invariant of binary search. ([source](https://en.wikipedia.org/wiki/Binary_search))

### `COMP-002` — binary_representation (`ENCYC`)
- **DON'T:** NEVER hardcode two's complement bit-level assumptions as universal across all computing hardware.
- **WHEN:** Writing low-level bit-manipulation, serialization, or portable binary integer code targeting heterogeneous or mainframe hardware such as Unisys ClearPath Dorado series.
- **WHY:** Bit sequences encoding negative numbers differ fundamentally between two's complement, ones' complement (used by ClearPath Dorado), sign-magnitude, and offset binary, misinterpreting values and signs when two's complement layout is assumed.
- **PROOF:** Unisys ClearPath Dorado series mainframes using ones' complement signed integer representation alongside sign-magnitude, offset binary, and base -2 representations. ([source](https://en.wikipedia.org/wiki/Signed_number_representations))

### `COMP-003` — c_format_string_security (`ENCYC`)
- **DON'T:** NEVER pass unchecked user input as the format string parameter to printf() or other C formatting functions.
- **WHEN:** Any C/C++ call to printf()-family formatting functions where external, unvalidated input is passed directly as the format string argument.
- **WHY:** Attacker-supplied %s and %x format tokens cause printf() to interpret words on the call stack and other memory locations as format arguments, printing sensitive stack and process memory.
- **PROOF:** Uncontrolled format string vulnerability class (discovered ~1989) exploiting %s and %x tokens in C printf(). ([source](https://en.wikipedia.org/wiki/Uncontrolled_format_string))

### `COMP-004` — c_format_string_security (`ENCYC`)
- **DON'T:** NEVER expose C printf()-family format-string evaluation with %n enabled to untrusted or user-controlled format strings.
- **WHEN:** C formatting calls accepting untrusted format strings where stack-resident values can serve as target addresses.
- **WHY:** The %n token commands printf() to write the number of bytes formatted so far to an address read from the stack, turning formatting into an arbitrary memory write that crashes the program or executes harmful code.
- **PROOF:** Uncontrolled format string arbitrary-write primitive via the C %n specifier (discovered ~1989). ([source](https://en.wikipedia.org/wiki/Uncontrolled_format_string))

### `COMP-005` — cache_coherency (`ENCYC`)
- **DON'T:** NEVER co-locate thread-private or read-mostly data inside the same cache block (cache line) as data modified by another core.
- **WHEN:** Multicore or multiprocessor systems with hardware cache coherence where one participant reads immutable data sharing a cache block with data mutated by another participant.
- **WHY:** Coherence hardware tracks ownership at the smallest cache-block unit rather than per variable; mutations by one core invalidate the entire block, forcing unaffected readers to reload the full cache block and pay true-sharing coherence overhead.
- **PROOF:** False sharing across distributed coherent caches operating at fixed cache-block granularity. ([source](https://en.wikipedia.org/wiki/False_sharing))

### `COMP-011` — computability (`ENCYC`)
- **DON'T:** NEVER attempt to build a general static analyzer or decision procedure that determines halting for all arbitrary program-input pairs.
- **WHEN:** Analyzing arbitrary programs and inputs in any Turing-complete computation model without restricting the program class or permitting incomplete/unknown outcomes.
- **WHY:** For any candidate decider f, a pathological program g can feed its own source and input to f and execute the opposite behavior (halt if f predicts infinite loop, loop if f predicts halt), forcing f to be wrong.
- **PROOF:** Alan Turing's 1937 Halting Problem undecidability proof via diagonalization with self-referential program g inverting decider f. ([source](https://en.wikipedia.org/wiki/Halting_problem))

### `COMP-012` — computability_and_formal_logic (`ENCYC`)
- **DON'T:** NEVER attempt to build a universal decision procedure for first-order logical validity (Hilbert's Entscheidungsproblem), arbitrary program halting, or formal truth inside the same system.
- **WHEN:** Constructing automated theorem provers, general program terminators, or formal semantic truth predicates intended to decide all inputs.
- **WHY:** Diagonalization limits establish that truth is formally undefinable (Tarski), Hilbert's Entscheidungsproblem has no decision procedure (Church), and no algorithm can solve the halting problem (Turing).
- **PROOF:** Tarski's undefinability theorem, Church's proof on Hilbert's Entscheidungsproblem, and Turing's halting-problem undecidability theorem. ([source](https://en.wikipedia.org/wiki/G%C3%B6del%27s_incompleteness_theorems))

### `COMP-013` — concurrency_and_logic_circuits (`ENCYC`)
- **DON'T:** DO NOT allow shared state in concurrent software, distributed systems, or sequential switching circuits to depend on the sequence or timing of uncontrollable events without mutual exclusion.
- **WHEN:** Concurrent or distributed software programs and sequential digital logic circuits where multiple threads, nodes, or signals interact without serialization.
- **WHY:** Uncontrolled timing or event-ordering variations alter the system's substantive execution sequence, driving it into unexpected, inconsistent, or undesirable states.
- **PROOF:** David A. Huffman (1954), "The synthesis of sequential switching circuits", and concurrency race-hazard theory mitigated by mutual exclusion. ([source](https://en.wikipedia.org/wiki/Race_condition))

### `COMP-014` — cpu_microarchitecture_security (`ENCYC`)
- **DON'T:** DO NOT rely on architectural memory protection or OS privilege boundaries alone to prevent cross-process memory reads on unpatched speculative-execution CPUs.
- **WHEN:** Running untrusted or multi-tenant processes on Intel x86, IBM Power, or affected ARM processors (cloud servers, mobile devices, smart TVs, printers, networking gear) without Meltdown mitigations.
- **WHY:** Speculative execution (Rogue Data Cache Load) lets a rogue process bypass architectural authorization checks and read all memory across unpatched iOS, Linux, macOS, and Windows systems.
- **PROOF:** Meltdown / Rogue Data Cache Load (RDCL), CVE-2017-5754 (disclosed January 2018). ([source](https://en.wikipedia.org/wiki/Meltdown_%28security_vulnerability%29))

### `COMP-015` — cpu_speculative_execution (`ENCYC`)
- **DON'T:** NEVER rely on software bounds checks or branch conditions alone to isolate private memory from untrusted code or JIT-compiled scripts on speculative-execution CPUs.
- **WHEN:** Modern microprocessors with branch prediction and speculative execution, including browser JavaScript JIT engines and OS/user-mode boundaries.
- **WHY:** On branch misprediction, the CPU speculatively executes memory accesses that depend on private data; even though architectural state is rolled back, the resulting data cache state creates an observable timing side-channel that attackers probe to extract the private data.
- **PROOF:** CVE-2017-5753 (Spectre-V1 bounds check bypass) and CVE-2017-5715 (Spectre-V2 branch target injection), including JavaScript JIT engines reading cross-origin or browser process memory. ([source](https://en.wikipedia.org/wiki/Spectre_%28security_vulnerability%29))

### `COMP-016` — cpu_speculative_execution (`ENCYC`)
- **DON'T:** DO NOT assume Intel's 2018 CPU hardware redesigns for Meltdown and Spectre-V2 eliminate Spectre-V1 bounds-check bypass vulnerabilities.
- **WHEN:** Deploying software on processors with Meltdown and Spectre-V2 hardware mitigations without software-level Spectre-V1 protections.
- **WHY:** The 2018 microarchitectural redesign specifically addressed Spectre-V2 and Meltdown, leaving Spectre-V1 bounds-check bypass speculative cache side-channels unmitigated in hardware and requiring OS/application software patches at a performance cost.
- **PROOF:** Intel's early 2018 CPU hardware mitigation announcement, which explicitly targeted Spectre variant 2 and Meltdown while excluding Spectre variant 1 (CVE-2017-5753). ([source](https://en.wikipedia.org/wiki/Spectre_%28security_vulnerability%29))

### `COMP-017` — formal_logic_and_verification (`ENCYC`)
- **DON'T:** NEVER attempt to build an algorithmically enumerable, consistent formal axiom system expected to prove or disprove every statement of natural-number arithmetic.
- **WHEN:** Designing formal axiomatic theories or proof systems whose theorems can be listed by an effective procedure over natural-number arithmetic.
- **WHY:** By Gödel's diagonal argument, any consistent, effectively enumerable arithmetic axiom system necessarily contains true statements that cannot be proved and false statements that cannot be disproved within the system.
- **PROOF:** Kurt Gödel (1931), First Incompleteness Theorem, refuting Hilbert's completeness program. ([source](https://en.wikipedia.org/wiki/G%C3%B6del%27s_incompleteness_theorems))

### `COMP-018` — formal_logic_and_verification (`ENCYC`)
- **DON'T:** NEVER rely on a consistent, effectively enumerable formal arithmetic system to prove its own consistency.
- **WHEN:** Attempting internal self-certification of consistency inside any consistent formal system expressive enough for natural-number arithmetic.
- **WHY:** By Gödel's second incompleteness theorem, no consistent formal system whose theorems can be listed by an algorithm can demonstrate its own consistency from within its own axioms.
- **PROOF:** Kurt Gödel (1931), Second Incompleteness Theorem. ([source](https://en.wikipedia.org/wiki/G%C3%B6del%27s_incompleteness_theorems))

### `COMP-019` — hardware_fpu_verification (`ENCYC`)
- **DON'T:** NEVER ship hardware floating-point division units without exhaustively validating every entry in the FPU division lookup table.
- **WHEN:** Designing or qualifying hardware floating-point division algorithms (such as early Intel Pentium FPUs) for high-precision binary floating-point operands.
- **WHY:** Missing values in the FPU's division lookup table inject small calculation errors on specific high-precision operand pairs that can recur frequently and compound into significant deviations.
- **PROOF:** Intel Pentium FDIV bug (1994, discovered by Prof. Thomas R. Nicely), forcing Intel's first full microprocessor recall and a $475 million pretax charge. ([source](https://en.wikipedia.org/wiki/Pentium_FDIV_bug))

### `COMP-020` — integer_arithmetic (`ENCYC`)
- **DON'T:** NEVER assume binary integer arithmetic preserves mathematical ordering or bounds across the W-bit representable range without overflow checks.
- **WHEN:** Arithmetic operations on W-bit binary integers whose mathematical result exceeds the maximum or falls below the minimum representable value.
- **WHY:** Instead of storing the mathematical result, standard binary arithmetic stores the bit-pattern modulo 2^W, silently wrapping values across the boundary and breaking reliability and security invariants.
- **PROOF:** 32-bit unsigned [0, 4,294,967,295] and signed two's complement [-2,147,483,648, 2,147,483,647] modulo 2^W wrap-around behavior. ([source](https://en.wikipedia.org/wiki/Integer_overflow))

### `COMP-021` — integer_arithmetic (`ENCYC`)
- **DON'T:** DO NOT assume integer overflow wraps modulo 2^W across all processor classes when targeting GPUs or DSPs.
- **WHEN:** Executing integer arithmetic that exceeds representable bounds on GPUs or DSPs using saturation arithmetic rather than modular wrap-around.
- **WHY:** Saturating hardware clamps out-of-range values to the representable minimum or maximum instead of reducing modulo 2^W, breaking algorithms that depend on wrap-around bit patterns.
- **PROOF:** Saturation arithmetic on graphics processing units (GPUs) and digital signal processors (DSPs) clamping overflowed results to representable min/max bounds. ([source](https://en.wikipedia.org/wiki/Integer_overflow))

### `COMP-024` — memory_ordering (`ENCYC`)
- **DON'T:** NEVER rely on program source order to synchronize multithreaded shared memory or memory-mapped I/O (MMIO) without memory barriers.
- **WHEN:** Multithreaded execution or memory-mapped I/O (MMIO) accesses outside isolated single-threaded code.
- **WHY:** Both the compiler and CPU only guarantee that reordering does not alter ordinary single-threaded output; another thread or MMIO hardware observes reordered loads/stores and breaks naive parallel algorithms.
- **PROOF:** Compiler compile-time instruction reordering and CPU runtime execution reordering preserving only single-threaded output equivalence. ([source](https://en.wikipedia.org/wiki/Memory_ordering))

### `COMP-025` — memory_ordering (`ENCYC`)
- **DON'T:** NEVER assume x86-64's strong memory ordering guarantees store-before-load visibility across threads without a barrier.
- **WHEN:** Concurrent code on x86-64 executing a memory store followed by a memory load across shared addresses without a memory barrier.
- **WHY:** Despite having the strongest memory model among common architectures, x86-64 hardware may still defer store instructions until after subsequent load instructions, breaking synchronization protocols that assume strict sequential consistency.
- **PROOF:** x86-64 StoreLoad reordering rule (deferring memory store instructions until after memory load instructions). ([source](https://en.wikipedia.org/wiki/Memory_ordering))

### `COMP-026` — memory_ordering (`ENCYC`)
- **DON'T:** NEVER port lock-free or concurrent code to weakly ordered architectures such as DEC Alpha without explicit memory barrier instructions.
- **WHEN:** Running multithreaded algorithms relying on inter-thread memory visibility order on DEC Alpha or similar weakly ordered CPUs.
- **WHY:** DEC Alpha makes practically no guarantees about cross-thread memory ordering to maximize cache and memory-bank bandwidth, causing arbitrary reordering failures unless explicit memory barrier instructions are inserted.
- **PROOF:** DEC Alpha weak memory ordering model providing practically no hardware memory-order guarantees. ([source](https://en.wikipedia.org/wiki/Memory_ordering))

### `COMP-027` — memory_safety (`ENCYC`)
- **DON'T:** NEVER dereference or write through a pointer after deallocating its target object without clearing or reassigning the pointer.
- **WHEN:** Manual memory management after free/delete when the pointer retains the freed address and the system reallocates or unmaps that memory.
- **WHY:** Reallocated memory holds unrelated object data or allocator metadata; reads return corrupted values, writes silently corrupt unrelated structures or kernel bookkeeping, and cross-process reallocation causes segfaults or general protection faults.
- **PROOF:** Dangling pointer dereference/write triggers UNIX/Linux segmentation faults, Windows general protection faults, or kernel memory-allocator bookkeeping corruption. ([source](https://en.wikipedia.org/wiki/Dangling_pointer))

### `COMP-028` — memory_safety (`ENCYC`)
- **DON'T:** NEVER allow a garbage-collected object's finalizer to create new incoming references to that object unless the runtime performs object resurrection.
- **WHEN:** Executing a finalizer on an unreachable object immediately prior to garbage-collector destruction.
- **WHY:** If the GC destroys the object after its finalizer re-attaches a reachable reference, the newly created reference becomes a dangling reference pointing to reclaimed memory.
- **PROOF:** Tracing and reference-counting GC finalizer resurrection requirement to prevent dangling references upon object reclamation. ([source](https://en.wikipedia.org/wiki/Dangling_pointer))

### `COMP-029` — memory_safety (`ENCYC`)
- **DON'T:** NEVER read or dereference a pointer variable before explicitly initializing it to a known valid address or null sentinel.
- **WHEN:** Declaring pointer variables in languages that permit uninitialized state and bypassing or ignoring compile-time uninitialized-variable warnings.
- **WHY:** The uninitialized pointer interprets arbitrary pre-existing bit patterns as a memory address, causing erratic reads, silent data corruption, or access faults identical to dangling pointers.
- **PROOF:** Wild (uninitialized) pointer memory-safety violation exhibiting erratic behavior identical to dangling pointers when compiler warnings are absent or ignored. ([source](https://en.wikipedia.org/wiki/Dangling_pointer))

### `COMP-030` — numerical_analysis (`ENCYC`)
- **DON'T:** NEVER subtract two approximate numbers of nearly equal magnitude expecting bounded relative error in the difference, even when each operand has <0.2% relative error.
- **WHEN:** Computing a - b on measured or rounded inputs whose true difference |a - b| is comparable to the absolute input approximation error.
- **WHY:** Leading matching digits cancel while input approximation errors do not, shrinking the true difference signal while preserving full absolute error and driving relative error toward or beyond 100%.
- **PROOF:** Catastrophic cancellation of L1=253.51 cm and L2=252.49 cm rounded to 254 cm and 252 cm (<0.2% input error) yields 2 cm vs true 1.02 cm (~100% difference error). ([source](https://en.wikipedia.org/wiki/Catastrophic_cancellation))

### `COMP-031` — numerical_analysis (`ENCYC`)
- **DON'T:** DO NOT assume exact floating-point subtraction guaranteed by the Sterbenz lemma prevents catastrophic cancellation.
- **WHEN:** Subtracting two nearby floating-point values whose stored bits already reflect prior rounding or measurement error.
- **WHY:** Sterbenz lemma only eliminates new rounding error during the subtraction step itself; prior rounding/measurement errors embedded in the operands still dominate once leading digits cancel.
- **PROOF:** Sterbenz lemma guarantees zero rounding error in floating-point subtraction of nearby numbers, yet catastrophic cancellation still occurs when inputs carry prior approximation error. ([source](https://en.wikipedia.org/wiki/Catastrophic_cancellation))

### `COMP-032` — numerical_analysis (`ENCYC`)
- **DON'T:** DO NOT assume increasing operand magnitude or shifting units (e.g., cm to km) reduces subtraction cancellation error.
- **WHEN:** Subtracting two large-magnitude approximate quantities separated by a small difference comparable to their input error.
- **WHY:** Cancellation relative error is invariant to input scale and depends solely on the magnitude of the difference relative to the absolute input errors.
- **PROOF:** Subtracting 2.00052 km from 2.00054 km (approximating 2.0005249 km and 2.0005351 km) produces the exact same relative error explosion as 54 cm - 52 cm. ([source](https://en.wikipedia.org/wiki/Catastrophic_cancellation))

### `COMP-051` — static_analysis_and_undecidability (`ENCYC`)
- **DON'T:** NEVER attempt to implement an exact general-purpose static analyzer that decides any non-trivial semantic property of arbitrary programs.
- **WHEN:** Building static analysis or verification tools to decide behavioral properties (such as universal termination, correctness, or error-free execution) rather than syntactic properties (such as containing an if-then-else statement).
- **WHY:** Rice's theorem proves that all non-trivial semantic properties—those neither true for all programs nor false for all programs—are undecidable, generalizing the halting problem and making an exact checker impossible.
- **PROOF:** Henry Gordon Rice (1951), Rice's theorem (Syracuse University doctoral dissertation). ([source](https://en.wikipedia.org/wiki/Rice%27s_theorem))

### `COMP-052` — static_analysis_and_undecidability (`ENCYC`)
- **DON'T:** DO NOT expect or require a decidable semantic static analysis tool to eliminate both false positives and false negatives simultaneously.
- **WHEN:** Implementing or configuring static analysis tools for program correctness or runtime-error checking in production toolchains.
- **WHY:** Because exact decision of non-trivial semantic properties is impossible under Rice's theorem, any implementable analyzer must systematically either overestimate (accepting false positives) or underestimate (accepting missed errors).
- **PROOF:** Rice's theorem (1951) corollary forcing over-approximation vs. under-approximation in practical static analysis. ([source](https://en.wikipedia.org/wiki/Rice%27s_theorem))

### `COMP-055` — tls_implementation_security (`ENCYC`)
- **DON'T:** NEVER omit input-length bounds checks on peer-supplied payload lengths in TLS extension handlers such as OpenSSL's heartbeat implementation.
- **WHEN:** Implementing or running TLS heartbeat message parsing on either TLS servers or TLS clients using unpatched C cryptography libraries (OpenSSL 2012–April 2014).
- **WHY:** Improper input validation without a bounds check enables a buffer over-read, letting an attacker on either side of the connection read more memory than allowed from the peer's process space.
- **PROOF:** Heartbleed vulnerability in OpenSSL (CVE-2014-0160, introduced 2012, disclosed 7 April 2014). ([source](https://en.wikipedia.org/wiki/Heartbleed))

### `COMP-056` — tls_implementation_security (`ENCYC`)
- **DON'T:** DO NOT assume a sound network protocol specification protects individual library implementations from catastrophic memory-disclosure defects.
- **WHEN:** Deploying or auditing TLS-enabled infrastructure across diverse cryptographic stacks (OpenSSL vs GnuTLS, Mozilla NSS, or Windows TLS).
- **WHY:** Buffer over-reads and missing bounds checks arise inside a specific codebase's implementation (OpenSSL) independently of protocol soundness, leaving compliant peer libraries (GnuTLS, NSS, Windows TLS) immune while OpenSSL leaks memory.
- **PROOF:** Heartbleed (CVE-2014-0160) affected OpenSSL specifically while GnuTLS, Mozilla NSS, and Windows TLS were unaffected. ([source](https://en.wikipedia.org/wiki/Heartbleed))

### `COMP-058` — undefined_behavior (`ENCYC`)
- **DON'T:** NEVER rely on observed compiler behavior, platform ABI documentation, or hardware wrap-around for constructs classified as Undefined Behavior (UB).
- **WHEN:** Executing any language construct whose specification imposes no requirements (Undefined Behavior), as distinct from implementation-defined or unspecified behavior.
- **WHY:** Unlike implementation-defined behavior (which defers to ABI/platform docs), UB imposes zero requirements on the language implementation, legally permitting arbitrary miscompilation or "nasal demons" across compilers, flags, or runs.
- **PROOF:** C specification Undefined Behavior ("nasal demons", comp.std.c) contrasted with unspecified behavior and ABI/translator-governed implementation-defined behavior. ([source](https://en.wikipedia.org/wiki/Undefined_behavior))

## Tier A — Empirical Failure Modes & Postmortems (100)

### `COMP-064` — language_design (`PRIMARY`)
- **DON'T:** Do not design or demand C++ to abolish all undefined behavior, implementation-defined behavior, and portability differences to emulate one fixed virtual machine (e.g., 32-bit x86 Linux) forever.
- **WHEN:** When proposing C++ language semantics intended to guarantee identical low-level execution across every platform.
- **WHY:** Unlike fully virtualized languages, C++ is built to expose underlying hardware rather than completely abstract it away; forcing C++ to lock into one legacy hardware model breaks its core systems-programming purpose and hardware portability.
- **PROOF:** Chandler Carruth at CppCon 2016 ("Garbage In, Garbage Out") recounts debating Dan's demand for zero UB/implementation-defined behavior matching an old 32-bit x86 Linux machine forever, noting C++ exposes hardware rather than abstracting it completely away. ([source](https://www.youtube.com/watch?v=yG1OZ69H_-o))

### `COMP-067` — rust_concurrency_memory_model (`PRIMARY`)
- **DON'T:** DO NOT assume Safe Rust prevents general race conditions (resource races or deadlocks), and NEVER rely on thread execution timing in `unsafe` code without controlling the scheduler/preemption.
- **WHEN:** Running multithreaded Rust under a normal OS scheduler where preemption is not controlled by the program.
- **WHY:** Preventing general race conditions is mathematically impossible without controlling preemption; while Safe Rust keeps resource races memory-safe, pairing an uncontrolled interleaving with `unsafe` code invariants (or omitting `Arc`/lifetime bounds) violates memory safety.
- **PROOF:** Rustonomicon `races.md` distinction between data races and general race conditions (noting RTIC preemption control vs. standard OS schedulers and `Arc<AtomicUsize>` lifetime requirements in `thread::spawn`). ([source](https://github.com/rust-lang/nomicon/blob/master/src/races.md))

### `COMP-068` — rust_type_casts (`PRIMARY`)
- **DON'T:** NEVER cast a raw slice pointer (`*const [T] as *const [U]`) expecting Rust to rescale the slice length metadata to match the byte size of the new element type.
- **WHEN:** Using `as` to cast raw slice pointers between element types of different sizes (`*const [u16] as *const [u8]`).
- **WHY:** Raw slice `as` casts preserve the element count metadata verbatim without adjusting for element width, silently truncating the viewed memory span when narrowing element size (or overshooting it when widening).
- **PROOF:** Rustonomicon `casts.md` raw slice cast example (`*const [u16] as *const [u8]` yields a slice covering only half the original memory). ([source](https://github.com/rust-lang/nomicon/blob/master/src/casts.md))

### `COMP-069` — rust_type_casts (`PRIMARY`)
- **DON'T:** DO NOT assume `as` casts signal runtime corner-case failures or obey transitivity (`e as U1 as U2` implies `e as U2`), or treat safe integer-to-raw-pointer casts as safe to use.
- **WHEN:** Chaining `expr as Type` casts across numeric or raw-pointer types, or casting integers to raw pointers in safe Rust.
- **WHY:** True `as` casts are silently infallible at runtime—giving no indication on subtle corner cases—and non-transitive at the type level (`e as U2` may be rejected or differ from `e as U1 as U2`), while integer-to-pointer casts compile in safe code and fail catastrophically once dereferenced in `unsafe`.
- **PROOF:** Rustonomicon `casts.md` "Safety of casting" and "Transitivity" rules (`7u8 as bool` rejected statically, runtime casts infallible, `e as U1 as U2` non-transitive). ([source](https://github.com/rust-lang/nomicon/blob/master/src/casts.md))

### `COMP-071` — undefined_behavior (`PRIMARY`)
- **DON'T:** Do not use hyperbolic "nasal demons" metaphors—claiming library Undefined Behavior will magically delete hard-drive files or emit arbitrary syscalls—when debating UB with developers.
- **WHEN:** When educating C++ users or discussing the impact of Undefined Behavior in production libraries.
- **WHY:** Compilers will not magically cause a program to make system calls it never contained; hyperbolic straw-man claims provoke defensive pushback ("when we're arguing, we're losing") and obscure practical explanations of how UB and compiler contracts actually operate.
- **PROOF:** Chandler Carruth at CppCon 2016 ("Garbage In, Garbage Out: Arguing about Undefined Behavior...") warns that "nasal demons" and "remove files from the hard drive" straw men derail discussions into losing Twitter arguments with game programmers. ([source](https://www.youtube.com/watch?v=yG1OZ69H_-o))

### `COMP-072` — undefined_behavior (`PRIMARY`)
- **DON'T:** Do not dismiss Undefined Behavior sanitizers and contract-checking tools on the assumption that platform owners can just define every hardware behavior directly.
- **WHEN:** When building software on a known target platform and deciding whether to invest in sanitizers and static/dynamic UB tooling.
- **WHY:** Focusing purely on low-level hardware semantics ignores programming-language contracts; without sanitizers and contract-checking tools, out-of-contract programmer mistakes remain undetected regardless of how well the hardware platform is defined.
- **PROOF:** Chandler Carruth at CppCon 2016 ("Garbage In, Garbage Out") critiques game developer Jonathan Blow's claim that platforms do not need UB sanitizers if they define hardware behavior, explaining it loses sight of the programming language level. ([source](https://www.youtube.com/watch?v=yG1OZ69H_-o))

### `COMP-075` — cpp_const_template_code_bloat (`PRIMARY`)
- **DON'T:** NEVER instantiate heavy C++ templates separately across const T* and T* (or const-qualified vs. unqualified type parameters) without checking binary size impact.
- **WHEN:** Compiling template containers and algorithms with both const-qualified and non-const type arguments in size-constrained C++ binaries.
- **WHY:** C++ treats T* and const T* as distinct types during template instantiation, causing the compiler to generate and emit duplicate copies of identical machine code under separate mangled symbols for every const variant.
- **PROOF:** C++ FQA [18.2] & [18.10]: instantiating std::vector or member templates over const and non-const pointer types emits duplicate symbol-table functions containing identical assembly code. ([source](https://yosefk.com/c++fqa/const.html))

### `COMP-086` — cpp_compiler_rvo_unpredictability (`PRIMARY`)
- **DON'T:** NEVER rely on unverified return-by-value copy elision in performance-critical C++ hot paths
- **WHEN:** When writing latency- or throughput-sensitive C++ loops where predictable machine-code size and copy counts matter
- **WHY:** C++ compiler backends primarily optimize the lowered C subset rather than C++-specific constructs, so failed copy elision silently emits large, slow copy sequences that bloat binaries and thrash instruction caches.
- **PROOF:** C++ FQA [10.9] — compiler C-subset lowering emitting large/slow return-by-value code and instruction-cache penalties ([source](https://yosefk.com/c++fqa/ctors.html))

### `COMP-092` — cpp_raii_close_destructor_idempotency (`PRIMARY`)
- **DON'T:** DO NOT add an explicit close() method to an RAII class unless the destructor checks whether the resource was already closed
- **WHEN:** When retrofitting a resource-owning class with an imperative close() method to release handles before scope exit
- **WHY:** Even after close() runs, the compiler still invokes the destructor when the object goes out of scope; without shared closed-state tracking between close() and the destructor, the destructor attempts to close an already-closed handle.
- **PROOF:** C++ FQA [11.8] — AMiserableFileClass close() vs destructor attempting to close an already-closed file ([source](https://yosefk.com/c++fqa/dtor.html))

### `COMP-093` — cpp_placement_new_mmio_hardware (`PRIMARY`)
- **DON'T:** NEVER use placement new with constructing classes to bind C++ objects onto memory-mapped hardware device registers
- **WHEN:** When mapping peripheral devices (such as hardware timers) at fixed memory-mapped I/O addresses in embedded or driver code
- **WHY:** Placement new executes the class constructor against the target MMIO address, directly writing to and mutating live hardware register state instead of cleanly binding an init/access interface to pre-existing physical hardware.
- **PROOF:** C++ FQA [11.10] — placement new Timer(place) mutating memory-mapped hardware timer registers ([source](https://yosefk.com/c++fqa/dtor.html))

### `COMP-097` — cpp_manual_heap_external_fragmentation (`PRIMARY`)
- **DON'T:** NEVER rely on uncompacted bare-pointer new/delete allocations across long-running production processes with mixed object sizes
- **WHEN:** When engineering C++ services intended for long or unlimited uptime under continuous dynamic heap churn
- **WHY:** Without managed pointers capable of heap compaction, freed gaps too small for subsequent allocation requests accumulate between live objects (external memory fragmentation), exhausting usable heap space despite ample aggregate free bytes.
- **PROOF:** C++ FQA [16.1] — external memory fragmentation under new/delete in long-uptime production systems ([source](https://yosefk.com/c++fqa/heap.html))

### `COMP-103` — cpp_oom_exception_recovery (`PRIMARY`)
- **DON'T:** DO NOT rely on C++ operator new throwing exceptions as your sole mechanism for graceful out-of-memory recovery.
- **WHEN:** When building C++ applications expected to report OOM errors cleanly or survive memory exhaustion without crashing.
- **WHY:** C++ does not throw exceptions on stack overflow so recursive code still crashes hard, recovery logic inside catch blocks itself requires memory unless pre-reserved in advance, and exception unwinding obscures the failing call stack.
- **PROOF:** C++ FQA [16.6] (heap.html): lack of stack-overflow exceptions under recursion, unreserved memory needed in OOM catch blocks, and obscured call stacks ([source](https://yosefk.com/c++fqa/heap.html))

### `COMP-105` — cpp_private_layout_recompilation (`PRIMARY`)
- **DON'T:** DO NOT assume C++ private class members encapsulate object layout or shield callers of new T from recompilation.
- **WHEN:** When classes are directly instantiated via new T across translation units in a C++ codebase.
- **WHY:** Decoupling allocation (operator new) from construction (T()) forces the call site to know sizeof(T) at compile time, exposing all private members in headers and triggering widespread recompilation whenever private fields change.
- **PROOF:** C++ FQA [16.9] (heap.html): decoupling of operator new and T() requiring compile-time sizeof(T) knowledge at call sites ([source](https://yosefk.com/c++fqa/heap.html))

### `COMP-107` — cpp_exception_binary_bloat (`PRIMARY`)
- **DON'T:** DO NOT enable C++ exception support in resource-constrained systems assuming unused exceptions carry zero cost.
- **WHEN:** When targeting memory- or code-size-constrained environments, even when user code never writes try, catch, or throw.
- **WHY:** Compiler exception machinery emits large unwinding tables and implicit cleanup code that inflate executable size and add runtime overhead even if no exception is ever raised, while intermediate functions still require resource cleanup logic that can trigger secondary errors.
- **PROOF:** C++ FQA [17.1] (exceptions.html): executable code-size and runtime overhead observed with exception support enabled even when exceptions are never raised or mentioned ([source](https://yosefk.com/c++fqa/exceptions.html))

### `COMP-108` — cpp_fallible_constructor_zombies (`PRIMARY`)
- **DON'T:** DO NOT perform complex fallible initialization inside C++ constructors expecting clean, readable error recovery.
- **WHEN:** When object creation can fail (such as opening files or acquiring external resources) or member constructors can throw.
- **WHY:** Constructors cannot return error codes, catching exceptions from member initializers requires convoluted function-try-block colon syntax, and non-throwing alternatives like std::ofstream force every caller to check a zombie validity flag.
- **PROOF:** C++ FQA [17.2] (exceptions.html): zombie std::ofstream pattern requiring validity checks and convoluted colon syntax for catching member constructor exceptions ([source](https://yosefk.com/c++fqa/exceptions.html))

### `COMP-111` — cpp_template_typedef_diagnostics (`PRIMARY`)
- **DON'T:** DO NOT rely on typedef aliases over complex template smart pointers to keep compiler error messages or ownership semantics simple.
- **WHEN:** When building C++ codebases with Boost/TR1-style parameterized smart pointers wrapped in convenience typedefs.
- **WHY:** Compilers expand every typedef alias back into its full underlying template instantiation in error messages, flooding diagnostics while obscuring subtle semantic differences in ownership rules across distinct smart-pointer instantiations.
- **PROOF:** C++ FQA [17.4] (exceptions.html): compiler substitution of full template names for typedefs in diagnostics and Boost/TR1 smart-pointer semantic complexity ([source](https://yosefk.com/c++fqa/exceptions.html))

### `COMP-115` — cpp_exception_contract_bug_masking (`PRIMARY`)
- **DON'T:** DO NOT throw exceptions to handle programmer contract bugs like illegal null pointers or differentiate errors solely via data members.
- **WHEN:** When enforcing caller preconditions in C++ APIs or structuring catch blocks across subsystems.
- **WHY:** Throwing on an illegal caller invariant leaves the defective call site unfixed while disguising a bug as a runtime error, and classifying errors by exception data members forces catch blocks to intercept unhandleable errors and rethrow.
- **PROOF:** C++ FQA [17.10] (exceptions.html): confusing illegal null-pointer bugs with runtime errors and data-member exception categorization forcing catch-and-rethrow ([source](https://yosefk.com/c++fqa/exceptions.html))

### `COMP-117` — cpp_recursive_template_metaprogramming (`PRIMARY`)
- **DON'T:** NEVER compute compile-time values using recursive class template instantiations when non-template constants or simpler facilities suffice.
- **WHEN:** Performing compile-time arithmetic or sequence generation across N steps using recursive template structs like Factorial<N>.
- **WHY:** Each recursive step instantiates a distinct class type (N+1 classes for Factorial<N>), forcing the compiler to allocate a sizable internal class data structure per step and causing severe compile-time blowup.
- **PROOF:** C++ FQA [35.2]: template<int N> struct Factorial generates N+1 compiler class structures at compile time ([source](https://yosefk.com/c++fqa/templates.html))

### `COMP-120` — cpp_value_semantics_heavy_raii (`PRIMARY`)
- **DON'T:** NEVER retrofit heavyweight resource-owning classes with full-copy value semantics just to reuse generic algorithms like std::swap.
- **WHEN:** Defining default constructors, copy constructors, and operator= on classes managing heavy external state such as disk partitions.
- **WHY:** Generic value-based algorithms and pass-by-value call paths freely invoke copy construction and assignment, silently creating and wiping extra disk partitions or triggering exceptions across hidden temporary copies.
- **PROOF:** C++ FQA [35.3]: FileSystem class implementing partition-copying copy ctor and partition-wiping operator= to reuse std::swap ([source](https://yosefk.com/c++fqa/templates.html))

### `COMP-121` — cpp_explicit_template_call_syntax (`PRIMARY`)
- **DON'T:** DO NOT use explicit template instantiation syntax like g<long>(45) at call sites when an argument cast or literal suffix like g(45L) suffices.
- **WHEN:** Disambiguating overloaded or deduced numeric argument types at a function call site where the callee does not inherently need to be a template.
- **WHY:** Writing g<long>(45) syntactically forces the callee to be implemented as a function template, coupling every call site to that implementation choice and blocking future refactoring to a non-template function.
- **PROOF:** C++ FQA [35.4]: g<long>(45) vs g(45L) locking callers into template-only callee implementations ([source](https://yosefk.com/c++fqa/templates.html))

### `COMP-124` — cpp_specialization_representation_drift (`PRIMARY`)
- **DON'T:** DO NOT write a template specialization that alters the storage representation or access-speed contract of a generic container.
- **WHEN:** Specializing a sequence container template such as vector<bool> to pack bits instead of bytes while preserving logical container operations.
- **WHY:** Callers treat performance and direct byte-level element access as observable behavior; bit-packing silently introduces bit-manipulation overhead and breaks the user's uniform mental model of the container.
- **PROOF:** C++ FQA [35.7]: STL vector<bool> bit-packing specialization breaking performance predictability and uniform vector semantics ([source](https://yosefk.com/c++fqa/templates.html))

### `COMP-126` — cpp_type_keyed_formatting_spec (`PRIMARY`)
- **DON'T:** DO NOT use type-keyed template specialization to control value formatting when the same type requires different formats across call sites.
- **WHEN:** Building stringification or logging utilities (e.g., stringify) where integers may need decimal, hex, or padded outputs like "%08x".
- **WHY:** Specializing on static type T forces every value of T into one global format, compelling wrapper templates (HexInt<T>), creator helpers (hexint), and partial specializations that inflate compile times and pollute debugger traces with template noise.
- **PROOF:** C++ FQA [35.8]: stringify template specialization forcing HexInt<T> wrapper, hexint() creator, and partial specialization for hex output ([source](https://yosefk.com/c++fqa/templates.html))

### `COMP-167` — type_inference_and_editions (`PRIMARY`)
- **DON'T:** NEVER switch unconstrained type-variable fallback for diverging expressions (!) from () to ! globally outside an edition migration.
- **WHEN:** Stabilizing the never type (!) in a type checker whose inference engine historically falls back unconstrained diverging branches to ().
- **WHY:** Existing code relies on diverging expressions defaulting to () when type inference leaves variables unconstrained; switching fallback to ! globally breaks compiling crates, forcing Rust to revert stabilization PR #65355 via #67224 over regressions #66757 and #67225 and gate the switch on Rust 2024 plus future-compatibility warnings.
- **PROOF:** rust-lang/rust#35121 (PR #65355 reverted by PR #67224 due to regressions #66757 and #67225; staged via Rust 2024 #123748 and PR #141937) ([source](https://github.com/rust-lang/rust/issues/35121))

### `COMP-169` — stdlib_synchronization_and_allocators (`PRIMARY`)
- **DON'T:** NEVER allocate a standard library lock implementation's wait-queue table through the user-overridable global allocator.
- **WHEN:** Implementing std::sync::{Mutex, RwLock, Condvar} in user space (such as parking_lot's global hash table) in a language supporting custom global allocators.
- **WHY:** Custom global allocators defined by user programs routinely synchronize internally using standard library locks; if the standard library's locks call back into the global allocator to allocate their wait-queue hash table, locking requires allocating and allocating requires locking, producing a cyclic deadlock.
- **PROOF:** rust-lang/rust#93740 (cyclic dependency blocker analysis for replacing std::sync locks with parking_lot in PR #56410) ([source](https://github.com/rust-lang/rust/issues/93740))

### `COMP-170` — stdlib_synchronization_and_movability (`PRIMARY`)
- **DON'T:** NEVER wrap non-movable OS primitives like `pthread_mutex_t` inline inside movable language lock types without heap indirection.
- **WHEN:** Designing standard library `Mutex`, `RwLock`, or `Condvar` abstractions in a language with move-by-default value semantics.
- **WHY:** Primitives such as `pthread_mutex_t` cannot be relocated in memory after initialization, so embedding them directly in a movable struct violates their address-stability invariant; avoiding this forces `Box` heap allocation and pointer indirection on every lock and blocks `const` constructors for `static` locks.
- **PROOF:** rust-lang/rust#93740 (analysis of `pthread_mutex_t` non-movability forcing `Box` indirection and preventing `const` constructors in `std::sync`) ([source](https://github.com/rust-lang/rust/issues/93740))

### `COMP-176` — type_system_and_normalization (`PRIMARY`)
- **DON'T:** NEVER eagerly normalize type-level constant expressions or associated-type projections everywhere during typechecking before equality or layout demands it.
- **WHEN:** Resolving associated types (`<T as Trait>::AssocType`) and unevaluated const generics (`[T; {1+1}]`) in a compiler type checker.
- **WHY:** Eager normalization forces enclosing definitions to evaluate type-level constants they contain immediately, triggering cyclic dependency errors between a constant and its parent item—so severe that a one-line fix for #43408 breaks `libcore` compilation—whereas deferring normalization until type unification or miri/codegen layout avoids the cycle.
- **PROOF:** rust-lang/rust#60471 and #72219 (eager constant normalization cycle breaking `libcore` when attempting to fix #43408) ([source](https://github.com/rust-lang/rust/issues/60471))

### `COMP-180` — type_system_generics (`PRIMARY`)
- **DON'T:** NEVER write generic Go functions expecting duck-typed operations (like arithmetic or ordering) on an unconstrained [T any] type parameter.
- **WHEN:** Authoring or type-checking generic functions and parameterized types using Go type parameters.
- **WHY:** Unlike C++ templates that delay operation checks until monomorphized instantiation, Go enforces explicit interface type constraints (including lists of predeclared types) up front, rejecting any operation not explicitly permitted by the parameter's constraint.
- **PROOF:** golang/go#43651 ("spec: add generic programming using type parameters") specifies that generic functions may only use operations permitted by their interface type constraints, with 'any' permitting arbitrary types. ([source](https://github.com/golang/go/issues/43651))

### `COMP-181` — error_handling_control_flow (`PRIMARY`)
- **DON'T:** NEVER introduce a try()-style error-propagation builtin that implicitly returns zero values from the enclosing function and delegates error wrapping to defer.
- **WHEN:** Designing error-handling syntax extensions for languages with multi-value returns and explicit error values.
- **WHY:** A try() builtin hides early-return control flow inside expressions, restricts usage strictly to functions whose final return parameter is error, forces preceding return values to zero values, and pushes error augmentation into disconnected defer blocks.
- **PROOF:** golang/go#32437 ("Proposal: A built-in Go error check function, try"), closed in issuecomment-512035919 after community design review. ([source](https://github.com/golang/go/issues/32437))

### `COMP-182` — generic_stdlib_equality (`PRIMARY`)
- **DON'T:** DO NOT use slices.Equal[T comparable] to compare slices that may contain floating-point NaNs when identical NaN positions should count as equal.
- **WHEN:** Comparing two []float32 or []float64 slices using Go's generic slices.Equal function.
- **WHY:** slices.Equal compares elements sequentially with the built-in == operator under the comparable constraint; because IEEE-754 NaN != NaN, any matching NaN pair causes Equal to short-circuit and return false, requiring slices.EqualFunc with custom NaN handling instead.
- **PROOF:** golang/go#45955 ("slices: new package to provide generic slice functions") explicitly documents on Equal[T comparable] that "Floating point NaNs are not considered equal." ([source](https://github.com/golang/go/issues/45955))

### `COMP-183` — build_system_portability (`PRIMARY`)
- **DON'T:** DO NOT permit unrestricted Unicode characters in compiler import paths, module paths, or source file names without cross-platform filesystem normalization checks.
- **WHEN:** Designing compiler package discovery, module resolution, or source file naming rules targeting multiple operating systems.
- **WHY:** Case-insensitive filesystems and OS-specific Unicode path handling introduce subtle cross-platform resolution and collision bugs, breaking the guarantee that modules work identically across all supported systems.
- **PROOF:** golang/go#59968 (citing golang/go#45549 on Unicode in import paths, module paths, and file names across case-insensitive filesystems). ([source](https://github.com/golang/go/issues/59968))

### `COMP-184` — compiler_frontend_tooling (`PRIMARY`)
- **DON'T:** NEVER gate breaking language semantics (such as loop-variable scoping or build-tag parsing) behind an alternate source file extension.
- **WHEN:** Migrating a language toolchain across incompatible semantic changes in existing compilers, build tools, and editor integrations.
- **WHY:** Build systems (go/build GoFiles lists), compiler drivers (go tool compile), and editor plugins hardcode the .go suffix, while older toolchains silently ignore unrecognized extensions—causing fractured builds, silent file omission, and broken IDE support.
- **PROOF:** golang/go#59968 ("cmd/go: add .ʕ◔ϖ◔ʔ as an alternate spelling of .go in file names"), illustrating suffix-based semantic splits for #57001 and #56010. ([source](https://github.com/golang/go/issues/59968))

### `COMP-185` — build_system_reproducibility (`PRIMARY`)
- **DON'T:** NEVER allow go build or go install to execute arbitrary user code or code generators during compilation to embed static assets.
- **WHEN:** Designing build-time asset embedding or preprocessing pipelines in Go toolchains (cmd/go).
- **WHY:** Running arbitrary code during go build or go install violates Go's compilation safety policy; conversely, checking in go:generate-produced *.go asset wrappers bloats Git history with larger duplicate copies, whereas omitting them breaks go install and forces custom Makefiles.
- **PROOF:** golang/go#35950 ("cmd/go: support embedding static assets (files) in binaries") affirms "No code execution at compilation time; that is a long-standing Go policy" and details go:generate Git-history bloat vs go install breakage. ([source](https://github.com/golang/go/issues/35950))

### `COMP-186` — type_system_dispatch (`PRIMARY`)
- **DON'T:** NEVER design Go generic libraries, stream pipelines, or fluent DSLs that require declaring new type parameters on receiver methods.
- **WHEN:** Architecting polymorphic APIs in Go (such as stream Map[OUT], test assertions, or mocking builders) on generic receiver types.
- **WHY:** Go's type-parameter specification forbids parameterized methods (allowing type parameters only on functions and types), and technical challenges leave generic methods at an impasse—causing chained generic methods like stream[IN].Map[OUT] to be rejected at compile time.
- **PROOF:** golang/go#49085 ("spec: allow type parameters in methods"), citing #43651 (#no-parameterized-methods), issuecomment-2316352221, and the Go FAQ ("We do not anticipate that Go will ever add generic methods"). ([source](https://github.com/golang/go/issues/49085))

### `COMP-187` — type_system_addressability (`PRIMARY`)
- **DON'T:** NEVER allow taking the address of an untyped constant literal (such as &3) in Go-like expression semantics.
- **WHEN:** Extending address-of (&) rules beyond addressable lvalues and typed composite literals (&S{}) to scalar constant expressions.
- **WHY:** Unlike composite literals that carry an explicit type S, an untyped constant like 3 has no concrete runtime type, leaving storage allocation size, memory representation, and pointer type (*int vs *int64 vs *float64) ambiguous without an explicit type.
- **PROOF:** golang/go#45624 ("spec: expression to create pointer to simple types") states &3 fails because "3 does not have a type, so that just won't work" (contrasted with typed &S{} or new(int, 3)). ([source](https://github.com/golang/go/issues/45624))

### `COMP-188` — garbage_collection_runtime (`PRIMARY`)
- **DON'T:** NEVER implement parallel tri-color GC marking as an unclustered, memory-oblivious pointer graph flood on modern multi-core or NUMA systems.
- **WHEN:** Scaling tracing garbage collection where CPU clock speeds outpace DRAM latency and multiple cores contend on shared memory buses.
- **WHY:** Processing heap edges without spatial, temporal, or NUMA topology awareness causes random jumps across distant memory pages and repeated accesses spread across the GC cycle; in Go's runtime, 85% of GC time goes to the scan loop and >35% of scan-loop cycles stall solely on memory accesses.
- **PROOF:** golang/go#73581 ("runtime: green tea garbage collector") measures 85% average GC time spent in the scan loop and >35% of scan-loop CPU cycles stalled solely on memory accesses. ([source](https://github.com/golang/go/issues/73581))

### `COMP-189` — coverage_guided_fuzzing (`PRIMARY`)
- **DON'T:** NEVER ship or enable a -keepfuzzing (continue-past-first-crash) flag in a coverage-guided fuzzer before implementing crash deduplication.
- **WHEN:** Designing or operating an automated mutating fuzzer (such as Go's testing.F FuzzFoo engine) over long runs.
- **WHY:** Without crash deduplication across distinct mutated inputs, a single underlying bug hit by slightly different mutations repeatedly emits duplicate crash reports, drowning unique defects in noise.
- **PROOF:** golang/go#44551 ("testing: add fuzz test support") explicitly lists deduplication of similar crashes caused by different mutations as a prerequisite to implementing -keepfuzzing ("to reduce noise"). ([source](https://github.com/golang/go/issues/44551))

### `COMP-190` — coverage_guided_fuzzing (`PRIMARY`)
- **DON'T:** DO NOT rely on Go 1.18's initial testing.F fuzzing engine for -race/-msan sanitized runs, struct parameters, or Go 1 backward-compatibility stability.
- **WHEN:** Writing Go fuzz targets (FuzzFoo) in Go 1.18 or depending on testing.F APIs and sanitizers.
- **WHY:** Go 1.18 shipped fuzzing as an experimental feature excluded from the Go 1 compatibility promise, explicitly omitting -race and -msan support, custom dictionaries, per-package coverage scoping, and structured/non-primitive fuzz parameters.
- **PROOF:** golang/go#44551 ("testing: add fuzz test support") marks Go 1.18 fuzzing as experimental outside the Go 1 compatibility promise and lists -race/-msan, dictionaries, and struct/non-primitive fuzzing as omitted. ([source](https://github.com/golang/go/issues/44551))

### `COMP-191` — lexical_scoping_concurrency (`PRIMARY`)
- **DON'T:** NEVER capture a for-loop variable declared with := inside a goroutine or deferred closure (such as t.Parallel) in modules targeting pre-fix Go versions without per-iteration shadowing (v := v).
- **WHEN:** Writing concurrent closures or parallel subtests inside for/range loops under Go module versions using one-instance-per-loop scoping.
- **WHY:** One-instance-per-loop allocation binds every closure to the same variable address; by the time deferred closures or t.Parallel subtests run after the loop finishes, every invocation reads only the final iteration's value—silently masking earlier failing inputs.
- **PROOF:** golang/go#60078 ("spec: less error-prone loop variable scoping") demonstrates TestAllEvenBuggy over testCases {1, 2, 4, 6} silently passing because every parallel closure reads the final value 6. ([source](https://github.com/golang/go/issues/60078))

### `COMP-192` — syntax_and_lexer_design (`PRIMARY`)
- **DON'T:** DO NOT repurpose unescaped '$' or '{}' characters as string interpolation triggers inside Go double-quoted string literals.
- **WHEN:** When designing string interpolation syntax for an existing language under strict Go 1 source-level backward compatibility.
- **WHY:** Valid existing Go programs already use literal '$' and '{}' sequences inside standard string literals, so reinterpreting them as interpolation delimiters breaks backward compatibility and silently alters existing string values.
- **PROOF:** golang/go#34174 (proposal: Go 2: string interpolation) ([source](https://github.com/golang/go/issues/34174))

### `COMP-193` — type_system_and_qualifiers (`PRIMARY`)
- **DON'T:** DO NOT overload Go's compile-time 'const' keyword to represent runtime immutable type qualifiers.
- **WHEN:** When adding immutable type qualifiers to Go's type system while preserving existing Go 1.x constant semantics.
- **WHY:** Overloading 'const' conflates compile-time constants with runtime read-only type qualifiers, creating semantic ambiguity and syntactic friction identified as a major flaw requiring redesign in golang/go#27975.
- **PROOF:** golang/go#27975 (proposal: spec: immutable type qualifier, Oct 7 revision update) ([source](https://github.com/golang/go/issues/27975))

### `COMP-194` — type_system_and_qualifiers (`PRIMARY`)
- **DON'T:** DO NOT design Go immutability qualifiers with viral 'const'-poisoning semantics across function and interface signatures.
- **WHEN:** When introducing immutability into a Go 1.x-compatible type system where existing packages lack immutability annotations.
- **WHY:** Viral 'const'-poisoning forces cascading qualifier annotations and verbosity across callers and interfaces, making adoption impractical and motivating a second-revision redesign in golang/go#27975.
- **PROOF:** golang/go#27975 (proposal: spec: immutable type qualifier, Oct 7 revision update) ([source](https://github.com/golang/go/issues/27975))

### `COMP-195` — concurrency_and_shared_state (`PRIMARY`)
- **DON'T:** DO NOT rely solely on defensive manual copying and prose comments to enforce immutability across concurrent Go APIs.
- **WHEN:** When sharing mutable composite data structures across goroutines in Go 1.x without language-level immutable type qualifiers.
- **WHY:** Manual copying degrades runtime performance and code readability while leaving author intent ambiguous and documentation misleading, so mutable shared state bugs remain hard to identify and fix in concurrent code.
- **PROOF:** golang/go#27975 (proposal: spec: immutable type qualifier, Introduction) ([source](https://github.com/golang/go/issues/27975))

### `COMP-196` — integer_semantics_and_overflow (`PRIMARY`)
- **DON'T:** DO NOT allow unsigned constants on the scale of math.MaxUint64 to be automatically promoted into Go's signed 'int' type.
- **WHEN:** When evaluating expressions or untyped large constants in Go where the target or default integer type is platform-sized signed 'int'.
- **WHY:** Because Go's 'int' is fixed to 32 or 64 signed bits, promoting values like math.MaxUint64 exceeds the maximum signed 'int' range and triggers overflow rather than preserving the constant's magnitude.
- **PROOF:** golang/go#19623 (proposal: spec: change int to be arbitrary precision) ([source](https://github.com/golang/go/issues/19623))

### `COMP-197` — memory_model_and_addressing (`PRIMARY`)
- **DON'T:** DO NOT assume a Go '[]byte' slice can allocate or address more than half of the virtual address space on 32-bit targets.
- **WHEN:** When sizing large byte buffers or slices in Go programs compiled for 32-bit architectures.
- **WHY:** Go's 'len' and slice indices use the signed platform-sized 'int' type, which on 32-bit machines caps the maximum slice length at 2^31 - 1 and restricts any single '[]byte' slice to half the address space.
- **PROOF:** golang/go#19623 (proposal: spec: change int to be arbitrary precision) ([source](https://github.com/golang/go/issues/19623))

### `COMP-198` — integer_semantics_and_overflow (`PRIMARY`)
- **DON'T:** DO NOT use Go's default 'int' type for large-magnitude arithmetic while assuming overflow will trap instead of wrapping.
- **WHEN:** When writing arithmetic over platform-sized 'int' values in Go without explicit bounds checks or arbitrary-precision integers.
- **WHY:** Go's 'int' is 32 or 64 bits and overflows silently without a runtime error, corrupting calculations even though developers who intentionally want wraparound semantics use explicitly sized integer types.
- **PROOF:** golang/go#19623 (proposal: spec: change int to be arbitrary precision) ([source](https://github.com/golang/go/issues/19623))

### `COMP-199` — type_conversions_and_truncation (`PRIMARY`)
- **DON'T:** DO NOT convert potentially large integer values into Go's 'int' type without explicit range validation prior to conversion.
- **WHEN:** When converting wider or unsigned integer types into Go's platform-sized 'int' across 32-bit and 64-bit targets.
- **WHY:** Go integer conversions into fixed-width 32-bit or 64-bit 'int' do not trap on out-of-range inputs, causing upper bits to be discarded and information to be lost silently during conversion.
- **PROOF:** golang/go#19623 (proposal: spec: change int to be arbitrary precision) ([source](https://github.com/golang/go/issues/19623))

### `COMP-200` — compiler_directives_and_build_tooling (`PRIMARY`)
- **DON'T:** DO NOT emit or expect '//go:embed' directives to work in a Go source file without an explicit 'import "embed"' (or 'import _ "embed"').
- **WHEN:** When using '//go:embed' in Go 1.16+ to initialize a 'string' or '[]byte' variable directly without referencing 'embed.FS'.
- **WHY:** The Go toolchain and tooling such as 'goimports' and 'gopls' use the '"embed"' import as the required signal flagging a file for '//go:embed' processing; without it, embedded file directives are not processed.
- **PROOF:** golang/go#41191 (embed, cmd/go: add support for embedded files) ([source](https://github.com/golang/go/issues/41191))

### `COMP-201` — compiler_directives_and_build_tooling (`PRIMARY`)
- **DON'T:** DO NOT use glob patterns or directory-matching paths in a '//go:embed' directive that initializes a plain 'string' or '[]byte' variable.
- **WHEN:** When using the direct-bytes '//go:embed' form in Go 1.16+ to embed assets into a 'string' or '[]byte' rather than a filesystem type.
- **WHY:** Direct initialization of a 'string' or '[]byte' via '//go:embed' is restricted to naming a single file with no glob patterns or directory matching allowed, because multi-file sets require the filesystem interface design.
- **PROOF:** golang/go#41191 (embed, cmd/go: add support for embedded files) ([source](https://github.com/golang/go/issues/41191))

### `COMP-202` — clang_tidy_header_analysis_latency (`PRIMARY`)
- **DON'T:** DO NOT assume clang-tidy skips analyzing included headers when header-filter diagnostics are suppressed in editor integrations.
- **WHEN:** Running clang-tidy interactively in an IDE or on-save linter against translation units that include large external headers such as <napi.h>.
- **WHY:** Even though clang-tidy hides diagnostics from non-matching headers by default, it still executes checks across all included headers (generating 52k+ suppressed warnings), degrading lint latency from near-instant to ~3 seconds per edit while header-filter options fail to prevent the work.
- **PROOF:** llvm/llvm-project#52959: clang-tidy suppresses output yet checks all #include files, generating 52k+ suppressed warnings and ~3s lag on <napi.h>. ([source](https://github.com/llvm/llvm-project/issues/52959))

### `COMP-203` — libcpp_header_preprocess_bloat (`PRIMARY`)
- **DON'T:** DO NOT rely on -D_LIBCPP_REMOVE_TRANSITIVE_INCLUDES or C++17 mode to keep libc++ core header preprocessing lightweight.
- **WHEN:** Compiling C++17 or newer translation units against libc++ that include foundational containers like <vector> or <string>.
- **WHY:** Internal libc++ headers such as __compare/strong_order.h wrap their implementations in #if _LIBCPP_STD_VER >= 20 while leaving top-level #include directives unguarded, pulling <string>, <cmath>, <tuple>, <locale>, <atomic>, and <mutex> into every TU and expanding #include <vector> alone to 2,077,167 bytes (2,467,776 bytes without transitive-include removal).
- **PROOF:** llvm/llvm-project#80196: single-line #include <vector> expands to 2,077,167 bytes with -D_LIBCPP_REMOVE_TRANSITIVE_INCLUDES via __format and __compare/strong_order.h. ([source](https://github.com/llvm/llvm-project/issues/80196))

### `COMP-204` — asan_stack_use_after_scope_false_positive (`PRIMARY`)
- **DON'T:** NEVER treat Clang 15 AddressSanitizer stack-use-after-scope reports inside realloc or memcpy paths as definitive stack bugs without checking pointer provenance.
- **WHEN:** Upgrading large C++ codebases such as ClickHouse to Clang 15 with AddressSanitizer enabled on custom allocator or realloc paths.
- **WHY:** Clang 15 ASan interceptor and stack-size limit changes can trigger spurious stack-use-after-scope errors inside __asan_memcpy called from realloc on heap buffers whose target addresses lie ~8 GB away from the thread's bp and sp stack registers.
- **PROOF:** llvm/llvm-project#58633: Clang 15 ASan reports stack-use-after-scope in __asan_memcpy from Allocator::realloc at 0x7f151225d980 while bp is 0x7f16fbf4f4f0. ([source](https://github.com/llvm/llvm-project/issues/58633))

### `COMP-205` — clang_tidy_quiet_stderr_logging (`PRIMARY`)
- **DON'T:** DO NOT redirect stderr to /dev/null to silence clang-tidy --quiet warning count summaries in CI or build scripts.
- **WHEN:** Invoking clang-tidy --quiet across hundreds of source files where build logs must remain clean while still catching setup failures.
- **WHY:** clang-tidy --quiet still emits 'N warnings generated.' notices to stderr; discarding stderr with 2>/dev/null silently swallows fatal configuration errors such as a missing compile_commands.json.
- **PROOF:** llvm/llvm-project#47042: 'clang-tidy --quiet tmp.c >/dev/null' still prints '2 warnings generated.' to stderr alongside fatal errors. ([source](https://github.com/llvm/llvm-project/issues/47042))

### `COMP-206` — clang_format_nested_struct_indentation (`PRIMARY`)
- **DON'T:** NEVER combine IndentAccessModifiers: true with nested struct declarations inside classes in Clang-Format 15 if you expect single-level member indentation.
- **WHEN:** Using .clang-format (LLVM base style, IndentWidth: 4, BreakBeforeBraces: Allman) with IndentAccessModifiers: true, even when paired with AccessModifierOffset: -4.
- **WHY:** IndentAccessModifiers: true causes Clang-Format 15.0.6 to add an extra indentation level inside a struct defined under a class access specifier, pushing nested struct fields two indents deeper than the struct braces regardless of setting AccessModifierOffset: -4.
- **PROOF:** llvm/llvm-project#61631: Clang-Format 15.0.6 indents MyStruct fields by 8 spaces past struct MyStruct braces under public: when IndentAccessModifiers: true. ([source](https://github.com/llvm/llvm-project/issues/61631))

### `COMP-207` — llvm_apt_debian_trixie_sha1_key (`PRIMARY`)
- **DON'T:** DO NOT run apt.llvm.org/llvm.sh unpatched on Debian Trixie expecting apt-get update to accept the LLVM repository OpenPGP key.
- **WHEN:** Installing LLVM toolchains on Debian Trixie (where apt uses sqv enforcing the 2026-02-01 SHA1 rejection policy) via apt.llvm.org/trixie.
- **WHY:** The LLVM repository OpenPGP key 6084F3CF814B57C1CF12EFD515CF4D18AF4F7421 relies on a SHA1 PositiveCertification binding signature, which sqv rejects for lacking second pre-image resistance, causing apt-get update to mark the repo unsigned and abort installation.
- **PROOF:** llvm/llvm-project#179148: ./llvm.sh 21 on Debian Trixie fails apt-get update as sqv rejects key 6084F3CF814B57C1CF12EFD515CF4D18AF4F7421 for SHA1. ([source](https://github.com/llvm/llvm-project/issues/179148))

### `COMP-208` — clang_tidy_derived_move_ctor_false_positive (`PRIMARY`)
- **DON'T:** DO NOT pass std::move(derived) directly to the base class move constructor in a member initializer list when clang-tidy bugprone-use-after-move is enforced.
- **WHEN:** Writing a C++ derived-class move constructor that initializes its base subobject from the parameter before moving derived-class fields from the same parameter.
- **WHY:** After LLVM commit 8c10256734cd47274671fcabe94f24f15ecd6209 extended bugprone-use-after-move to constructor initializer lists, clang-tidy treats Base{std::move(sp)} as consuming the entire object and flags subsequent member{std::move(sp.field)} initializers as use-after-move unless static_cast<Base&&>(sp) is used.
- **PROOF:** llvm/llvm-project#63202: 'SpecialPerson(SpecialPerson&& sp) : Person{std::move(sp)}, surname{std::move(sp.surname)}' triggers false-positive bugprone-use-after-move. ([source](https://github.com/llvm/llvm-project/issues/63202))

### `COMP-209` — llvm_sh_all_ubuntu20_aarch64_packaging (`PRIMARY`)
- **DON'T:** NEVER pass the 'all' meta-argument to apt.llvm.org/llvm.sh in automated Ubuntu 20.04 aarch64 container builds.
- **WHEN:** Building Docker images from ubuntu:20.04 on aarch64 that install LLVM 18 via './llvm.sh 18 all'.
- **WHY:** Expanding 'all' instructs apt-get to install every LLVM 18 subpackage simultaneously (including libclang-rt-18-dev, libpolly-18-dev, libc++-18-dev, and lldb-18), triggering unresolved dependency version mismatches on ubuntu:20.04 aarch64 that abort the build.
- **PROOF:** llvm/llvm-project#99453: Dockerfile on ubuntu:20.04 aarch64 running './llvm.sh 18 all' fails during apt-get install with unmet package dependencies. ([source](https://github.com/llvm/llvm-project/issues/99453))

### `COMP-210` — clang_format_trailing_qualifier_wrapping (`PRIMARY`)
- **DON'T:** DO NOT assume clang-format will split function parameters across lines before orphaning trailing const, override, or final qualifiers.
- **WHEN:** Formatting C++ member function declarations near ColumnLimit that carry trailing specifiers such as const, override, or final.
- **WHY:** When a declaration slightly exceeds ColumnLimit, clang-format can keep the entire parameter list on one line and break immediately before const/override/final onto an indented continuation line, with no configuration option to discourage or forbid breaks before those specifiers.
- **PROOF:** llvm/llvm-project#90880: 'void MyFunction(const std::string& input1, const std::string& input2) const;' is formatted with 'const;' alone on the next line. ([source](https://github.com/llvm/llvm-project/issues/90880))

### `COMP-211` — clang_format_binpack_columnlimit_coupling (`PRIMARY`)
- **DON'T:** NEVER expect BinPackParameters: false or break penalties in clang-format to split multi-argument lists that fit within ColumnLimit.
- **WHEN:** Configuring .clang-format with BinPackParameters, AllowAllParametersOfDeclarationOnNextLine, ExperimentalAutoDetectBinPacking, or PenaltyBreak* to enforce one-per-line parameters or arguments.
- **WHY:** clang-format's bin-packing and break-penalty settings only govern how lines are split once ColumnLimit is exceeded, leaving multi-parameter declarations and multi-argument calls packed onto a single line whenever they fit within ColumnLimit.
- **PROOF:** llvm/llvm-project#53190: BinPackParameters, AllowAllParametersOfDeclarationOnNextLine, and PenaltyBreak* options cannot force breaks on short multi-item lists. ([source](https://github.com/llvm/llvm-project/issues/53190))

### `COMP-212` — libcpp_macos_abi_linking (`PRIMARY`)
- **DON'T:** DO NOT assume macOS libc++ availability markups prevent __hash_memory undefined-symbol link regressions when building C++ projects with a self-built Clang.
- **WHEN:** Using a self-built Clang from LLVM trunk at or after commit 17d05695388128353662fbb80bbb7a13d172b41d on arm64 macOS 26 beta or x86_64 macOS 13 to build CMake.
- **WHY:** Starting at commit 17d05695388128353662fbb80bbb7a13d172b41d, instantiated string-hashing templates (std::__1::__do_string_hash[abi:se210000]<char const*>) emit references to std::__1::__hash_memory(void const*, unsigned long) that fail to resolve at link time into binaries such as libCMakeLib.a, even on macOS where libc++ availability markups exist (unlike Linux issue #79933).
- **PROOF:** llvm/llvm-project#155531: bisected to commit 17d05695388128353662fbb80bbb7a13d172b41d; Undefined symbols for architecture arm64: "std::__1::__hash_memory(void const*, unsigned long)" referenced from libCMakeLib.a(cmBinUtilsLinuxELFLinker.cxx.o). ([source](https://github.com/llvm/llvm-project/issues/155531))

### `COMP-213` — llvm_macos_sdk_toolchain_linking (`PRIMARY`)
- **DON'T:** DO NOT upgrade macOS builds using -stdlib=libc++ and Xcode's MacOSX.sdk to prebuilt LLVM 21.1.0 without verifying __hash_memory symbol resolution.
- **WHEN:** Compiling and linking C++ targets (e.g., protobuf 3.21.12.0) with /opt/llvm21.1.0/bin/clang++, -stdlib=libc++, -isysroot MacOSX.sdk, -mmacosx-version-min=15.6, and ld64.lld.
- **WHY:** LLVM 21.1.0 libc++ headers instantiate std::__1::__do_string_hash[abi:ne210100]<char const*> and std::__1::hash<T const*>::operator()[abi:ne210100] with calls to std::__1::__hash_memory(void const*, unsigned long), which ld64.lld rejects with an undefined symbol error when linking against the MacOSX.sdk target.
- **PROOF:** llvm/llvm-project#155606: linking protoc-3.21.12.0 with LLVM 21.1.0 and ld64.lld fails with "ld64.lld: error: undefined symbol: std::__1::__hash_memory(void const*, unsigned long)" from command_line_interface.cc.o and file.cc.o. ([source](https://github.com/llvm/llvm-project/issues/155606))

### `COMP-214` — llvm_windows_binary_packaging (`PRIMARY`)
- **DON'T:** DO NOT treat the official Windows MSVC LLVM binary tarball as self-contained for downstream CMake builds using Visual Studio 2022 Community.
- **WHEN:** Unpacking clang+llvm-18.1.2-x86_64-pc-windows-msvc.tar.xz and building a downstream CMake/Ninja C++ tool (such as include-what-you-use) under Visual Studio 2022 Community.
- **WHY:** The 18.1.2 Windows binary distribution retains a hardcoded build-host dependency on C:/Program Files (x86)/Microsoft Visual Studio/2019/Professional/DIA SDK/lib/amd64/diaguids.lib, so Ninja aborts with a missing target rule error on machines without Visual Studio 2019 Professional installed.
- **PROOF:** llvm/llvm-project#86250: building include-what-you-use.exe against clang+llvm-18.1.2-x86_64-pc-windows-msvc.tar.xz in VS 2022 Community fails because Ninja cannot find 'C:/Program Files (x86)/Microsoft Visual Studio/2019/Professional/DIA SDK/lib/amd64/diaguids.lib'. ([source](https://github.com/llvm/llvm-project/issues/86250))

### `COMP-216` — code_generator_noncomputable (`PRIMARY`)
- **DON'T:** DO NOT rely on Lean 4's IR generator to automatically flag or reject computable definitions that pattern-match on a noncomputable value
- **WHEN:** When defining a computable def whose body inspects a noncomputable declaration (such as one built via Classical or Nat.find using @[implemented_by] WellFounded.fix') in a match expression.
- **WHY:** The code generator can fail to propagate the noncomputable marker from the matched noncomputable helper (char) to the caller (bug), causing compilation to abort late with 'IR check failed at bug._rarg, error: unknown declaration char' instead of an elaboration-time noncomputable diagnostic.
- **PROOF:** leanprover/lean4#1785: Calling match char R inside computable def bug (where noncomputable def char uses Nat.find and @[implemented_by] WellFounded.fix') fails IR verification with unknown declaration 'char'. ([source](https://github.com/leanprover/lean4/issues/1785))

### `COMP-217` — typeclass_transparency_leak (`PRIMARY`)
- **DON'T:** DO NOT use a reducible or plain def type synonym to isolate a type from existing typeclass instances
- **WHEN:** When defining a type copy via 'def my_copy (E : Type*) := E' in Lean 4 to selectively omit instances (like Norm) present on the underlying type E.
- **WHY:** Typeclass synthesis can see through the def alias during pending-synthesis and projection resolution, erroneously caching and synthesizing the underlying type's Norm instance on 'my_copy E →L[𝕜] my_copy E' even though no Norm instance was registered for my_copy.
- **PROOF:** leanprover/lean4#9077: In Lean 4.21.0-rc3 with Mathlib, '#synth Norm (my_copy E →L[𝕜] my_copy E)' succeeds despite my_copy E lacking a Norm instance, corrupting Riemannian metric formalizations. ([source](https://github.com/leanprover/lean4/issues/9077))

### `COMP-218` — constructive_axiom_hygiene (`PRIMARY`)
- **DON'T:** DO NOT use the split tactic on decidable if-then-else (ite/dite) terms in proofs that must remain axiom-free
- **WHEN:** When proving properties about decidable conditionals (e.g., 'if n = 0 then 0 else 0') in Lean 4 where #print axioms must report no classical axioms.
- **WHY:** Instead of consuming the Decidable instance already bundled in the ite/dite expression, the split tactic falls back to Classical.em, silently polluting the resulting theorem with [Classical.choice, Quot.sound, propext].
- **PROOF:** leanprover/lean4#2414: Proving 'ifthisthenthat (n : Nat) : (if n = 0 then 0 else 0) = 0' via 'by split <;> rfl' causes '#print axioms' to depend on [Classical.choice, Quot.sound, propext]. ([source](https://github.com/leanprover/lean4/issues/2414))

### `COMP-219` — typeclass_diamond_synthesis (`PRIMARY`)
- **DON'T:** NEVER assume diamond class inheritance in Lean 4 avoids generating redundant direct-parent coercion instances
- **WHEN:** When building multi-layer typeclass hierarchies where a class E extends C and non-preferred parent D, and D extends multiple classes A and B.
- **WHY:** Lean 4 generates a shortcut instance (E.toB) for the non-direct ancestor B via non-preferred parent D alongside D.toB and E.toD, injecting redundant branches into typeclass search and measurably degrading synthesis performance across large hierarchies.
- **PROOF:** leanprover/lean4#2905: 'getInstancePriority? `E.toB' returns 'some 1000', causing trace.Meta.synthInstance to try E.toB in addition to D.toB/E.toD; disabling these shortcuts sped up Mathlib4 PR #6403. ([source](https://github.com/leanprover/lean4/issues/2905))

### `COMP-221` — tactic_search_symm_explosion (`PRIMARY`)
- **DON'T:** DO NOT rely on apply? suggestions without manual editing when symmetric relations or equality hypotheses are in context
- **WHEN:** When invoking the 'apply?' tactic in Lean 4 with local hypotheses involving relations tagged with @[symm] (including standard equality).
- **WHY:** apply? interacts pathologically with @[symm], producing syntactically invalid suggestions like '(?_ (id (r.symm h₁)))', multiplying spurious 'h → g' subgoals when 'g' is already open, and flooding the infoview enough to stall VSCode scrolling and typing.
- **PROOF:** leanprover/lean4#3922: Adding @[symm] to a binary relation r causes 'apply?' to emit broken '(?_ (id (r.symm h₁)))' snippets and blow up subgoal lists in the infoview. ([source](https://github.com/leanprover/lean4/issues/3922))

### `COMP-222` — native_plugin_linking_macos (`PRIMARY`)
- **DON'T:** DO NOT enable precompileModules in Lake projects targeting macOS 15.4+ without verifying __DATA_CONST segment flags
- **WHEN:** When building a Lean 4 project with 'precompileModules' enabled on macOS Sequoia 15.4 so Lean dynamically loads compiled .dylib plugins via dlopen.
- **WHY:** macOS 15.4 dyld rejects the generated plugin shared library because its __DATA_CONST segment lacks the SG_READ_ONLY flag, causing dlopen to throw an uncaught lean::exception and abort the build with exit code 134.
- **PROOF:** leanprover/lean4#7917: Building PrecompileBugRepro on macOS 15.4 (nightly-2025-04-10) fails at dlopen of PrecompileBugRepro_Basic.dylib with '(__DATA_CONST segment missing SG_READ_ONLY flag)' and exit code 134. ([source](https://github.com/leanprover/lean4/issues/7917))

### `COMP-223` — tactic_auto_param_resolution (`PRIMARY`)
- **DON'T:** NEVER invoke 'apply lemma' bare or parenthesized as 'apply (lemma)' when expecting auto-param defaults to fire
- **WHEN:** When applying a Lean 4 theorem that carries an auto-param obligation (e.g., '(hn : 0 < n := by ...)') in tactic mode.
- **WHY:** Calling bare 'apply my_lemma' silently skips firing the auto-param tactic, while parenthesizing it as 'apply (my_lemma)' wrongly generalizes the target goal to the auto-param type with an unbound variable; only passing an explicit placeholder 'apply my_lemma _' triggers the default tactic.
- **PROOF:** leanprover/lean4#10681: In Lean 4.25.0-nightly-2025-10-05, 'apply my_lemma; done' leaves the auto-param unsolved and 'apply (my_lemma)' mis-generalizes to '0 < n', whereas 'apply my_lemma _' succeeds. ([source](https://github.com/leanprover/lean4/issues/10681))

### `COMP-224` — universe_level_normalization (`PRIMARY`)
- **DON'T:** DO NOT rely on Lean 4's kernel or elaborator to reduce 'imax 1 u' to 'u' in nested inductive definitions
- **WHEN:** When defining an inductive type whose constructors wrap recursive occurrences inside a function space or type alias such as 'Foo (α : Type) := Unit → α'.
- **WHY:** Neither the kernel nor the elaborator normalizes universe levels of the form 'imax 1 u' to 'u', producing an un-unifiable Sort (max (max 1 (imax 1 u)) 1 u) vs Sort (max 1 u) type mismatch during automatic recursor and .below generation.
- **PROOF:** leanprover/lean4#7096: In Lean 4.17.0-rc1, 'inductive Bar : Type where | sub : Foo Bar → Bar' (with Foo α := Unit → α) fails .below generation with an application type mismatch on 'imax 1 u'. ([source](https://github.com/leanprover/lean4/issues/7096))

### `COMP-225` — recursive_unfold_lemma_codegen (`PRIMARY`)
- **DON'T:** DO NOT nest a structural-recursion match underneath an unrelated outer match if callers must unfold the function
- **WHEN:** When writing a structurally recursive Lean 4 function that branches on an auxiliary expression (like 'match f t with') before pattern-matching on the decreasing argument.
- **WHY:** Lean 4's unfold-theorem generator fails to synthesize the equation lemma when the structural recursion match is nested inside a non-recursive outer match, causing 'unfold fn' to error even though hoisting the structural match to the outer level succeeds.
- **PROOF:** leanprover/lean4#2962: In Lean 4.3.0-rc2, 'unfold replace' (outer 'match f t', inner 'match t') fails with 'failed to generate unfold theorem for replace', while 'replace'' with swapped matches succeeds. ([source](https://github.com/leanprover/lean4/issues/2962))

### `COMP-226` — lake_package_manager (`PRIMARY`)
- **DON'T:** DO NOT run `lake update` on a project with a `[[require]]` `path` dependency unless the required `name` matches the target package's actual name.
- **WHEN:** In Lean v4.13.0-rc4 when package `A` requires a local package `B` via `path = "../B"` and `B` already has a `lake-manifest.json`.
- **WHY:** When `name` in `lakefile.toml` differs from the target package name (e.g., `"X"` vs `"B"`), `lake update` prints `error: A: package 'B' was required as 'X'` yet still deletes the entire `B` directory outside `.lake`.
- **PROOF:** leanprover/lean4#5876: package A requiring `name = "X", path = "../B"` when B has `lake-manifest.json` causes `lake update` to print `error: A: package 'B' was required as 'X'` and delete directory B. ([source](https://github.com/leanprover/lean4/issues/5876))

### `COMP-227` — lake_package_manager (`PRIMARY`)
- **DON'T:** NEVER point a `lakefile.toml` `[[require]]` `path` to `".."` and run `lake update` without first verifying the exact dependency `name`.
- **WHEN:** When organizing nested Lean 4 packages where a subpackage requires its parent directory via `path = ".."`.
- **WHY:** A typo in the required package `name` triggers Lake's directory-removal path on `".."` before aborting, wiping the entire parent directory along with the current working directory (`cwd`) itself.
- **PROOF:** leanprover/lean4#5876: author reports a `name` typo with `path = ".."` caused `lake update` to delete the whole parent directory including `cwd`. ([source](https://github.com/leanprover/lean4/issues/5876))

### `COMP-228` — build_tool_security (`PRIMARY`)
- **DON'T:** NEVER execute `lake update` on an untrusted or uninspected `lakefile.toml` that contains `[[require]]` `path` entries.
- **WHEN:** When cloning, auditing, or building third-party Lean 4 repositories on Lean v4.13.0-rc4.
- **WHY:** A malicious `lakefile.toml` can pair any target `path` outside `.lake` with a mismatched `name` field, causing `lake update` to delete arbitrary local directories on disk while reporting a package-name error.
- **PROOF:** leanprover/lean4#5876: issue confirms `lake update` can be made to delete any path outside `.lake` using a malicious `lakefile.toml` with a `name` error on a `[[require]]` `path`. ([source](https://github.com/leanprover/lean4/issues/5876))

### `COMP-229` — kernel_reduction_performance (`PRIMARY`)
- **DON'T:** DO NOT use the kernel `decide` tactic on nested quantifiers over lists built with `List.insert` instead of constructor literals or `native_decide`.
- **WHEN:** When checking decidable propositions like `∀ x ∈ parts, ∀ y ∈ parts, x ++ y ∉ parts` with custom `Decidable` `match` instances (`decidableBex`/`decidableBall`).
- **WHY:** Kernel reduction evaluates `match` and `if a ∈ l then l else a :: l` expressions in `List.insert` slowly during `decide`, exhausting default heartbeats (requiring `set_option maxHeartbeats 600000`) even on a 7-element list where `native_decide` is fast.
- **PROOF:** leanprover/lean4#2564: `∀ (x) (_ : x ∈ parts) (y) (_ : y ∈ parts), x ++ y ∉ parts` is fast under `native_decide` but requires `set_option maxHeartbeats 600000` under `decide` on a 7-element `List.insert` list. ([source](https://github.com/leanprover/lean4/issues/2564))

### `COMP-230` — kernel_reduction_performance (`PRIMARY`)
- **DON'T:** NEVER assume that two definitions proven definitionally equal by `rfl` have comparable `decide` kernel-reduction latency.
- **WHEN:** When replacing an explicit list literal (`parts2`) with an `rfl`-equivalent programmatic construction (`parts` via `List.insert`) in Lean 4.
- **WHY:** Although `parts = parts2 := rfl` succeeds quickly, `decide` on `parts2` finishes rapidly whereas `decide` on `parts` repeatedly reduces nested `if`/`match` branches inside `List.insert` and `Decidable` instances, hitting heartbeat blowup.
- **PROOF:** leanprover/lean4#2564: `parts = parts2 := rfl` and `decide` on literal `parts2` are both quick, while `decide` on `parts` (nested `List.insert`) hits heartbeat blowup. ([source](https://github.com/leanprover/lean4/issues/2564))

### `COMP-231` — kernel_reduction_performance (`PRIMARY`)
- **DON'T:** DO NOT rely on `@[inline]` annotations on recursive list helpers to eliminate kernel `match`-reduction slowdowns under `decide`.
- **WHEN:** When marking functions containing `if`/`match` conditionals (like `@[inline] protected def List.insert`) that are later evaluated by `decide`.
- **WHY:** `@[inline]` optimizes compiled code used by `native_decide` (which runs fast on `parts`), but Lean's kernel reducer ignores compilation inlining during `decide`, still requiring `maxHeartbeats 600000` to reduce the unreduced `match` trees.
- **PROOF:** leanprover/lean4#2564: `@[inline] protected def List.insert` runs fast via `native_decide` on `parts`, yet `decide` on `parts` still blows past default heartbeats and needs `maxHeartbeats 600000`. ([source](https://github.com/leanprover/lean4/issues/2564))

### `COMP-232` — universe_unification (`PRIMARY`)
- **DON'T:** DO NOT rely on `inferInstance` to synthesize a Lean 4 typeclass instance whose head is `Type max a b` with an unresolved universe variable.
- **WHEN:** When defining or querying universe-polymorphic typeclasses (such as `HLOS.{a} (Type max a b)`) without explicit universe arguments.
- **WHY:** Lean 4's universe unification cannot solve `max a b =?= max a ?u` to instantiate `?u`, causing `inferInstance` to fail with `stuck at max a b =?= max a ?u` whereas explicit `HLOS_max.{a, max a b}` succeeds.
- **PROOF:** leanprover/lean4#2297: with `instance HLOS_max : HLOS.{a} (Type max a b)`, `HLOS_max.{a, max a b}` succeeds while `inferInstance : HLOS.{a} (Type max a b)` fails with `stuck at max a b =?= max a ?u`. ([source](https://github.com/leanprover/lean4/issues/2297))

### `COMP-233` — universe_unification (`PRIMARY`)
- **DON'T:** NEVER assume Lean 4's universe unifier solves `max u v =?= max u ?v` or `max u v =?= max v ?u` when porting Lean 3 typeclasses.
- **WHEN:** When migrating Lean 3 universe-inequality patterns (e.g., `HasLimitsOfSize` / `HLOS`) that rely on implicit `max` level unification.
- **WHY:** Unlike Lean 3, Lean 4 leaves `?u`/`?v` unsolved whenever a constraint has `max` on both sides (`max u v =?= max u ?v` or `max v ?u`), breaking automatic typeclass synthesis and `rfl` equations that worked in Lean 3.
- **PROOF:** leanprover/lean4#2297: issue notes Lean 3 solved `max u v =?= max u ?v` and `max u v =?= max v ?u`, whereas Lean 4 fails synthesis for mathlib4's `HasLimitsOfSize` pattern. ([source](https://github.com/leanprover/lean4/issues/2297))

### `COMP-234` — universe_unification (`PRIMARY`)
- **DON'T:** DO NOT partially instantiate a multi-universe `abbrev` (`TypeMax.{v}` for `Type max u v`) and expect `rfl` to unify it with `Type max v u`.
- **WHEN:** When using an `abbrev TypeMax := Type max u v` alias and omitting one universe argument in equality goals like `Type max v u = TypeMax.{v}`.
- **WHY:** Omitting the second universe argument introduces an implicit metavariable (`?u`), forcing the unifier to face `max u v =?= max v ?u` (or `max u v =?= max u ?u` for `TypeMax.{u}`), both of which get stuck and fail `rfl`.
- **PROOF:** leanprover/lean4#2297: `example : Type max v u = TypeMax.{v} := rfl` fails with `max u v =?= max v ?u` and `Type max v u = TypeMax.{u} := rfl` fails with `max u v =?= max u ?u`. ([source](https://github.com/leanprover/lean4/issues/2297))

### `COMP-235` — typeclass_synthesis (`PRIMARY`)
- **DON'T:** DO NOT treat an `abbrev TypeMax` plus a `(priority := high)` instance as a complete fix for `Type max a b` synthesis failures.
- **WHEN:** When downstream Lean 4 goals still normalize or appear syntactically as `Type max a b` rather than `TypeMax.{a, b}`.
- **WHY:** Although `inferInstance` succeeds directly on `HLOS.{a} (TypeMax.{a, b})`, contexts that expose raw `Type max a b` still trigger `max a b =?= max a ?u` unification against the base instance and fail synthesis.
- **PROOF:** leanprover/lean4#2297: despite `instance (priority := high) HLOS_max' : HLOS.{a} (TypeMax.{a, b})`, mathlib4 still hits failing syntheses of `HLOS.{a} (Type max a b)`. ([source](https://github.com/leanprover/lean4/issues/2297))

### `COMP-238` — cpp_memory_model_formal_spec (`PRIMARY`)
- **DON'T:** DO NOT treat the C++ standard's informal "no out-of-thin-air" sentence as a formal guarantee when proving relaxed atomic algorithms correct.
- **WHEN:** When auditing or formally reasoning about lock-free protocols under strict C++20 memory-model semantics without acquire/release ordering.
- **WHY:** WG21 concurrency authors acknowledge the anti-OOTA prose is too imprecise to constrain real compilers or hardware; relying on it instead of strict formal C++20 rules (such as acquire/release synchronization) leaves subtle cyclic-dependency bugs unaddressed.
- **PROOF:** Hans Boehm and Paul E. McKenney (CppCon 2020, 'A Relaxed Guide to memory_order_relaxed') state that WG21 left the post-C++11 wording ('should ensure that no out of thin air values are computed that circularly depend on their own computation') in the standard out of necessity despite knowing it is 'embarrassingly hand wavy' and insufficient. ([source](https://www.youtube.com/watch?v=cWkUqK71DZ0))

### `COMP-241` — cpp_concurrency_api_contracts (`PRIMARY`)
- **DON'T:** DO NOT define or evaluate C++ object "thread safety" as freedom from high-level race conditions instead of freedom from API and data races.
- **WHEN:** When documenting concurrency guarantees or reviewing class interfaces in multi-threaded C++ codebases.
- **WHY:** High-level race conditions are properties of global interleaving and cannot be prevented locally by a class or function; targeting them obscures locally enforceable contracts against data races and API races, leaving callers unsure which concurrent method calls invoke undefined behavior.
- **PROOF:** Geoffrey Romer (CppCon 2018, 'What do you mean "thread-safe"?', Google C++ Concurrency & Style Guide author) explains why 'race condition' is the wrong criterion—unlike data/API races, race conditions depend on global scheduling and are not locally avoidable. ([source](https://www.youtube.com/watch?v=s5PCh_FaMfM))

### `COMP-243` — cpp_concurrency_type_composition (`PRIMARY`)
- **DON'T:** DO NOT verify concurrent safety on a shared object by auditing pairwise method docs or inspecting transitive callee implementations.
- **WHEN:** When passing a shared object into multiple unrelated functions or separate classes across different threads.
- **WHY:** Unrelated functions have no knowledge of each other's pairwise concurrency contracts, and reading transitive function bodies does not hold across future edits—any downstream refactor in a callee can silently introduce an API race at the caller site.
- **PROOF:** Geoffrey Romer (CppCon 2018, 'What do you mean "thread-safe"?') shows how unrelated functions `foo(shared_widget)` and `bar(shared_widget)` create an O(N^2) documentation problem and break whenever any transitive callee changes its implementation details. ([source](https://www.youtube.com/watch?v=s5PCh_FaMfM))

### `COMP-245` — cpp_internal_mutex_overuse (`PRIMARY`)
- **DON'T:** DO NOT add internal mutexes to ordinary value or container classes unless their primary purpose is direct shared mutation across threads.
- **WHEN:** When designing general-purpose C++ data structures or domain types that are typically owned by one thread or wrapped inside higher-level synchronized components.
- **WHY:** Internal mutexes increase every instance's memory footprint, impose lock/unlock overhead on every operation, introduce lock-ordering deadlock risks, and become completely redundant whenever an enclosing class uses its own mutex to protect cross-member invariants.
- **PROOF:** Geoffrey Romer (CppCon 2018, 'What do you mean "thread-safe"?') illustrates `JobRunner` holding an outer mutex plus two internally synchronized sets: `JobRunner` pays memory and lock/unlock overhead for three mutexes even though two of them do zero useful work. ([source](https://www.youtube.com/watch?v=s5PCh_FaMfM))

### `COMP-246` — cpp_external_mutex_encapsulation (`PRIMARY`)
- **DON'T:** DO NOT design a C++ class that bundles data with a mutex while placing the burden of locking that mutex on the client caller.
- **WHEN:** When deciding whether synchronization should live inside a data-holding class or in the owning/coordinating layer in C++.
- **WHY:** Splitting state ownership from lock acquisition invites callers to forget locking, acquire locks inconsistently across compound operations, and suffer redundant nested locking when composed inside higher-level synchronized types.
- **PROOF:** Geoffrey Romer (CppCon 2018, 'What do you mean "thread-safe"?') explicitly critiques Herb Sutter's plenary example of a class holding data and a mutex locked by the client as problematic for composition and redundant locking. ([source](https://www.youtube.com/watch?v=s5PCh_FaMfM))

### `COMP-248` — cpp_api_nodiscard_accessors (`PRIMARY`)
- **DON'T:** DO NOT omit [[nodiscard]] on non-mutating const getters, accessors, and pure query functions such as empty() or cos().
- **WHEN:** When designing C++17 or newer APIs with read-only const member functions or pure mathematical queries.
- **WHY:** Callers frequently confuse state-query functions like empty() with mutating actions like clear() and discard the return value; without [[nodiscard]], the compiler stays silent and a guaranteed logic bug ships undetected.
- **PROOF:** Jason Turner ("Back to Basics: C++ API Design", CppCon 2022) demonstrates dropping the return value of vector::empty() and explains that every non-mutating const accessor such as is_empty() or cos() should carry [[nodiscard]] (ideally with an explanatory reason string in C++20+). ([source](https://www.youtube.com/watch?v=zL-vn_pGGgY))

### `COMP-249` — cpp_nodiscard_compiler_qoi (`PRIMARY`)
- **DON'T:** DO NOT assume [[nodiscard]] guarantees a compiler warning across all C++ toolchains without verifying your compiler's QoI behavior.
- **WHEN:** When relying on [[nodiscard]] annotations to enforce return-value handling across different compilers or CI toolchains.
- **WHY:** The C++ standard permits compilers to accept discarded [[nodiscard]] values without emitting a diagnostic as a quality-of-implementation choice, so unverified toolchains can silently swallow dropped error codes or query results.
- **PROOF:** Jason Turner ("Back to Basics: C++ API Design", CppCon 2022) points out that standards committee members emphasize the compiler is not required to warn on ignored [[nodiscard]] return values, calling it a quality-of-implementation issue where you should switch compilers if yours ignores it. ([source](https://www.youtube.com/watch?v=zL-vn_pGGgY))

### `COMP-251` — cpp_error_code_nodiscard_types (`PRIMARY`)
- **DON'T:** DO NOT design exception-free C++ APIs that return status or error-code types without marking the error type itself [[nodiscard]].
- **WHEN:** When building C++ libraries or subsystems where exceptions are disabled and failures are reported via returned error objects.
- **WHY:** Relying on per-function [[nodiscard]] annotations is error-prone as an API expands; any omitted function allows callers to ignore failure statuses and proceed with corrupted or uninitialized program state.
- **PROOF:** Jason Turner ("Back to Basics: C++ API Design", CppCon 2022), referencing Bjarne Stroustrup's CppCon opening keynote on error-code handling without exceptions, recommends defining a strong error-code type annotated directly with [[nodiscard]]. ([source](https://www.youtube.com/watch?v=zL-vn_pGGgY))

### `COMP-252` — cpp_raii_nodiscard_constructors (`PRIMARY`)
- **DON'T:** DO NOT leave resource-acquiring or non-empty RAII constructors unmarked by [[nodiscard]] in C++20+ when an empty default constructor exists.
- **WHEN:** When writing C++20 or newer RAII wrappers, lock guards, or owning types whose parameterized constructors acquire a resource.
- **WHY:** If a caller forgets the variable name and writes an unnamed temporary construction statement, the object is constructed and immediately destroyed at the semicolon, silently releasing the lock or discarding the owned resource without a warning.
- **PROOF:** Jason Turner ("Back to Basics: C++ API Design", CppCon 2022) highlights C++20 support for [[nodiscard]] on constructors—citing owning RAII types or a non-empty unique_ptr-style constructor—to catch immediately discarded statement temporaries while still allowing harmless default-constructed temporaries. ([source](https://www.youtube.com/watch?v=zL-vn_pGGgY))

### `COMP-253` — cpp_nodiscard_mutating_iterators (`PRIMARY`)
- **DON'T:** DO NOT mark mutating functions like container::insert() [[nodiscard]] when their return value is merely an optional convenience iterator.
- **WHEN:** When deciding which mutating C++ container or builder methods should receive [[nodiscard]] annotations.
- **WHY:** Most valid callers of mutating methods like vector::insert() do not need the returned iterator; forcing [[nodiscard]] floods builds with false-positive warnings, training developers to spam (void) casts or disable [[nodiscard]] diagnostics altogether.
- **PROOF:** Jason Turner ("Back to Basics: C++ API Design", CppCon 2022) contrasts cos() (which must be [[nodiscard]]) with std::vector::insert() (which returns an iterator to the inserted element or range start) and rejects making insert() [[nodiscard]] because ignoring that iterator is normal valid usage. ([source](https://www.youtube.com/watch?v=zL-vn_pGGgY))

### `COMP-256` — cpp_factory_raw_pointer_ownership (`PRIMARY`)
- **DON'T:** NEVER return a bare raw pointer (T*) from a C++ factory function without explicit ownership semantics in the type.
- **WHEN:** When designing C++ factory functions that construct, look up, or vend widget or polymorphic object instances to callers.
- **WHY:** A bare raw pointer hides whether the caller owns the memory (leaking on ignored return or early return), borrows a singleton or static registry entry (causing double-free or UB if deleted), or receives an internally reference-counted object like Qt's QObject.
- **PROOF:** Jason Turner ("Back to Basics: C++ API Design", CppCon 2022) critiques a raw Widget* create_widget() factory, showing callers cannot tell whether the pointer is a heap allocation that leaks if ignored, a static-holder or singleton reference, or a self-managing QObject. ([source](https://www.youtube.com/watch?v=zL-vn_pGGgY))

### `COMP-257` — cpp_factory_enum_domain_types (`PRIMARY`)
- **DON'T:** DO NOT pass raw unconstrained integers (such as int for a 0..5 selector) into factory or API functions instead of an enum.
- **WHEN:** When a C++ factory or API function accepts a small fixed set of discrete variant IDs or configuration options.
- **WHY:** An unconstrained int parameter conceals the valid domain (such as 0..5) from callers and disables type checking, allowing arbitrary out-of-range integers to compile cleanly and fail only at runtime.
- **PROOF:** Jason Turner ("Back to Basics: C++ API Design", CppCon 2022) asks the audience for the valid input range of an int-taking create_widget(int) factory (0 through 5) and shows replacing the raw int parameter with an enum so invalid out-of-range inputs cannot be passed silently. ([source](https://www.youtube.com/watch?v=zL-vn_pGGgY))

### `COMP-059` — algorithms_and_invariants (`ENCYC`)
- **DON'T:** DO NOT default to binary search over linear search on small arrays, or over hash tables for pure exact-match lookups.
- **WHEN:** Searching small arrays below the linear-scan crossover, or pure membership lookups that do not require next-smallest/next-largest range queries.
- **WHY:** Linear search executes faster than binary search on small arrays, and specialized structures like hash tables answer exact lookups more efficiently than binary search.
- **PROOF:** Complexity and empirical crossover between O(log n) binary search, linear search on small n, and hash tables. ([source](https://en.wikipedia.org/wiki/Binary_search))

### `COMP-060` — compiler_optimization (`ENCYC`)
- **DON'T:** NEVER assume a variable or pointer target remains unchanged across a write through a different symbolic name without proving non-aliasing.
- **WHEN:** Programs or compiler optimization passes where two distinct symbolic names or pointers can refer to the same memory location.
- **WHY:** Modifying data through one symbolic name implicitly mutates the value read through every aliased name, breaking local reasoning and invalidating unverified compiler optimizations unless aliasing analysis proves disjointness.
- **PROOF:** Memory aliasing implicit mutation across multiple symbolic names referencing the same memory location. ([source](https://en.wikipedia.org/wiki/Aliasing_%28computing%29))

### `COMP-061` — cpu_microarchitecture_security (`ENCYC`)
- **DON'T:** DO NOT deploy speculative-execution software patches to production or specialized workloads without capacity benchmarking and reboot-regression validation.
- **WHEN:** Applying Meltdown and Spectre software workarounds across servers, specialized workloads, older CPUs, or even 8th-generation Intel Core platforms.
- **WHY:** Purely software Meltdown workarounds slow specialized workloads by 5–30%, Spectre patches cut 8th-gen Core benchmarks by 2–14% (and more on older hardware), and early patches caused unwanted reboots even on newer Intel chips.
- **PROOF:** Meltdown (CVE-2017-5754) 5–30% specialized slowdown, Spectre 2–14% 8th-gen Core benchmark drops, and 18 January 2018 unwanted-reboot reports on patched Intel systems. ([source](https://en.wikipedia.org/wiki/Meltdown_%28security_vulnerability%29))

### `COMP-062` — floating_point (`ENCYC`)
- **DON'T:** NEVER assume fixed-width floating-point registers preserve meaningful significant digits across massive operation counts (e.g., petaflop workloads).
- **WHEN:** Large-scale numerical computations at high operation counts (petaflop scale) where significant data digits fall beyond fixed register capacity.
- **WHY:** Because real numbers cannot be represented accurately in fixed register space, accumulated rounding pushes the major portion of significant digits past register capacity, leaving results meaningless or totally erroneous.
- **PROOF:** Huberto M. Sierra 1956 patent ("Floating Decimal Point Arithmetic Control Means for Calculator") and contrast between 1936 Zuse Z1 millisecond rates and modern petaflop error accumulation. ([source](https://en.wikipedia.org/wiki/Floating-point_error_mitigation))

### `COMP-063` — hardware_fpu_verification (`ENCYC`)
- **DON'T:** DO NOT dismiss ultra-rare random hardware arithmetic defect rates (e.g., 1 in 9 billion random divides) as operationally negligible.
- **WHEN:** Evaluating silicon FPU flaws affecting specific high-precision parameter combinations to decide on remediation or recall.
- **WHY:** Although random inputs hit missing lookup-table entries only once in ~9 billion divides, structured mathematical workloads can repeatedly hit those parameter regions, turning a rare defect into systemic failure and forced chip recalls.
- **PROOF:** Pentium FDIV bug (1994): Byte magazine 1-in-9-billion random-divide estimate vs. Thomas R. Nicely's discovery and Intel's December 1994 $475 million full recall. ([source](https://en.wikipedia.org/wiki/Pentium_FDIV_bug))

### `COMP-065` — memory_management (`ENCYC`)
- **DON'T:** NEVER drop or overwrite all reachable references to manually allocated memory before releasing it.
- **WHEN:** Long-running programs using manual memory management where allocated objects lose all pointers from running code before deallocation.
- **WHY:** Once stored memory becomes unreachable by running code without being freed, the program can no longer reclaim it, progressively exhausting available system memory and causing software aging failures.
- **PROOF:** Unreachable-memory leak mechanism causing progressive system memory exhaustion and software aging. ([source](https://en.wikipedia.org/wiki/Memory_leak))

### `COMP-066` — resource_management (`ENCYC`)
- **DON'T:** NEVER rely on a garbage collector to release non-memory operating system or external handles.
- **WHEN:** Allocating network sockets, database handles, windows, file descriptors, or device descriptors in a garbage-collected runtime without deterministic close/destructor mechanisms.
- **WHY:** Garbage collection only tracks and reclaims unreferenced memory, leaving non-memory OS handles open until external destructors or explicit release routines run, leading to descriptor/handle exhaustion.
- **PROOF:** Garbage collection non-memory resource limitation (network sockets, database handles, windows, file descriptors, device descriptors) requiring explicit destructors. ([source](https://en.wikipedia.org/wiki/Garbage_collection_%28computer_science%29))

### `COMP-070` — security_operations_and_patching (`ENCYC`)
- **DON'T:** DO NOT assume releasing an urgent cryptographic patch rapidly eliminates internet-facing exposure across servers and embedded devices.
- **WHEN:** Managing public HTTPS servers (Apache httpd, Nginx), wireless infrastructure, or internet-connected devices after a critical TLS patch such as OpenSSL's 7 April 2014 fix.
- **WHY:** Administrator patching delays leave huge exposed tails for years: 309,197 public web servers remained vulnerable in June 2014, ~180,000 devices in Jan 2017, 144,000 in July 2017, and 91,063 devices (81% HTTPS) in July 2019.
- **PROOF:** Shodan scans (Jan 2017–July 2019) and 2014 TLS surveys tracking unpatched CVE-2014-0160 (Heartbleed) hosts over five years post-disclosure. ([source](https://en.wikipedia.org/wiki/Heartbleed))
