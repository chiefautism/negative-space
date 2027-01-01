# Compilers, UB & Formal Verification (`301` walls · `212` code-provable [70.4%] · `89` informal-only · `88` Diamond S3)

> Strict aliasing, Rustonomicon UB, memory ordering & SMT/spec loopholes  
> Pillar: [Computing, Math & Security](README.md) · [Epistemic Audit](../../EPISTEMIC_AUDIT.md) · [Root](../../README.md)

## Tier S — Hard Laws, Proofs, Filings, Recalls, Exploits & Precedents (183)

### `COMP-172` — rust_soundness_trust_boundaries (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** NEVER assume safe OS filesystem APIs (`File::open`, `OpenOptions::open`) preserve memory safety or try to patch them by blocklisting `/proc` paths.
- **WHEN:** Defining or auditing safe-vs-unsafe language trust boundaries for filesystem I/O on OSes that expose process memory files like `/proc/self/mem`.
- **WHY:** Safe Rust with zero `unsafe` code can open `/proc/self/mem` for writing, seek to a stack variable's address cast from a raw pointer, and overwrite arbitrary process memory; blocklisting `/proc` path prefixes fails because symlinks created anywhere on the filesystem can resolve to `/proc/self/mem`.
- **PROOF:** rust-lang/rust#32670 (zero-`unsafe` arbitrary memory overwrite via `OpenOptions::open("/proc/self/mem")`, `seek`, and `write`) ([source](https://github.com/rust-lang/rust/issues/32670))

### `COMP-175` — const_eval_and_interning (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** NEVER rely on the declared static Rust type structure to drive `const` result interning when `transmute` is allowed in `const` evaluation.
- **WHEN:** Interning final evaluated allocations and values in a CTFE engine that permits both `&mut` references and `transmute` inside `const` blocks.
- **WHY:** Because `const` `transmute` can reinterpret arbitrary memory representations across unrelated types, an interner that inspects the declared outer type to decide allocation mutability or equivalence misclassifies reinterpreted data and corrupts const-allocation invariants, requiring type-independent interning.
- **PROOF:** rust-lang/rust#57349 (`const` interning over-reliance on types with `const` `transmute`, fixed in PR #119044) ([source](https://github.com/rust-lang/rust/issues/57349))

### `COMP-215` — kernel_projection_soundness (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:lean4_math`)
- **DON'T:** DO NOT treat Lean 4 checked kernel declarations (addDecl) as sound if they contain raw metaprogrammed Expr.proj nodes
- **WHEN:** When constructing or auditing Lean 4 kernel Expr ASTs via metaprogramming (mkProj) and submitting them through the checked addDecl path.
- **WHY:** The Lean 4 kernel accepts a checked inductive declaration containing an Expr.proj whose structure name (C) does not match the projected value's type (W), which combined with hash/approxDepth-colliding expressions permits an axiom-free proof of False without sorry, unsafeCast, FFI, or skipKernelTC.
- **PROOF:** leanprover/lean4#14576: Metaprogrammed Bug.lean submits an inductive declaration E via checked addDecl using mkProj ``C 0 (mkProj ``C 0 w) on w : W and proves False with zero axioms. ([source](https://github.com/leanprover/lean4/issues/14576))

### `COMP-236` — cpp_relaxed_atomics_oota (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:lean4_math`)
- **DON'T:** DO NOT rely on C++ memory_order_relaxed loads feeding atomic stores to prevent circular out-of-thin-air values across threads.
- **WHEN:** When designing lock-free code where two or more threads perform memory_order_relaxed loads whose results feed into stores to another thread's atomic variables.
- **WHY:** Hardware or compilers can speculatively predict a value (such as 42) for both relaxed loads, execute the dependent stores to the peer atomic variables, and then validate their initial guesses against the peer thread's speculatively written values, creating a self-justifying cycle not prohibited by the formal memory model.
- **PROOF:** Paul E. McKenney and Hans Boehm (CppCon 2020, 'A Relaxed Guide to memory_order_relaxed') show that two threads reading x/y with memory_order_relaxed and storing 42 back can legitimately produce r1 == r2 == 42 under the C++ memory model. ([source](https://www.youtube.com/watch?v=cWkUqK71DZ0))

### `COMP-239` — cpp_relaxed_atomics_compiler_reordering (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:lean4_math`)
- **DON'T:** NEVER assume unexecuted fallback branches or post-load assignments after a memory_order_relaxed load cannot cause compiler store-hoisting.
- **WHEN:** When writing branches or value-normalization logic (e.g., clamping or fallback assignment) between a memory_order_relaxed load and a subsequent atomic store.
- **WHY:** Even if the fallback branch never executes at runtime, compiler dataflow analysis sees that the local variable must equal the constant after the `if`, allowing the optimizer to eliminate the dependency and hoist the atomic store ahead of the relaxed load in existing implementations.
- **PROOF:** Hans Boehm (CppCon 2020, 'A Relaxed Guide to memory_order_relaxed') shows an example adding an unexecuted `if (r2 != 42) r2 = 42;` branch after a relaxed load, which convinces existing C++ compilers that r2 is always 42 and triggers real out-of-thin-air execution. ([source](https://www.youtube.com/watch?v=cWkUqK71DZ0))

### `COMP-260` — constant_time_compilation (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** NEVER rely on C/C++ bitwise selection masks without compiler-enforced constant-time intrinsics under -O2/-O3
- **WHEN:** Implementing branchless selection idioms such as (mask & a) | (~mask & b) in C/C++ cryptography
- **WHY:** Mid-end optimization passes recognize the algebraic equivalence to conditional choice, synthesize an IR select, and allow later passes to lower it into secret-dependent control-flow branches.
- **PROOF:** Geimer & Maurice (arXiv:2507.06112, DIMVA 2026) proved LLVM/GCC InstCombine, jump_threading, loop_unswitching, and path_splitting rewrite branchless masks into IR select and conditional branches. ([source](https://arxiv.org/html/2507.06112v1))

### `COMP-267` — protocol_prover_soundness (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:proverif_tamarin`)
- **DON'T:** DO NOT restrict construction-rule instantiations for custom associative-commutative operators in symbolic provers without proving deduction-chain completeness.
- **WHEN:** Extending Tamarin or ProVerif equational theories with custom AC operators such as multiset union or XOR.
- **WHY:** Over-aggressive heuristic pruning on AC construction rules drops valid normal-form derivations, causing the prover to terminate with a false security proof.
- **PROOF:** Dreier, Klein, and Kremer (IEEE CSF, "Tamarin Unchained: Handling User-Defined AC Operators") documented how naive construction-rule restrictions for AC symbols like XOR produce unsound proofs. ([source](https://hal.science/hal-05196126))

### `COMP-268` — compiler_constant_time_breakage (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** NEVER certify constant-time security on C, Rust, or LLVM IR source alone without verifying compiled machine code or using Post-RA constant-time intrinsics.
- **WHEN:** Compiling formally verified branchless primitives from Fiat-Crypto or HACL* with GCC or LLVM optimization passes (-O2/-O3/-Os).
- **WHY:** Passes like InstCombine, SimplifyCFG, and jump-threading optimize arithmetic bitmasks back into secret-dependent conditional jumps or variable-time instructions.
- **PROOF:** Schneider, Dutly, and Capkun ("Breaking Bad: How Compilers Break Constant-Time Implementations") tested 44,604 targets including Fiat-Crypto and HACL* and found widespread compiler-injected secret-dependent branches across x86-64, ARM, and RISC-V. ([source](https://arxiv.org/pdf/2410.13489))

### `COMP-270` — speculative_constant_time (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** NEVER treat sequential non-interference proofs as sufficient against Spectre transient execution without speculative load hardening or value-dependent flow typing.
- **WHEN:** Verifying cryptographic assembly in Jasmin, Vale, or CompCert targeted at out-of-order CPUs.
- **WHY:** Branch misprediction transiently executes bounds-checked paths and loads secret-indexed cache lines before architectural rollback, bypassing sequential constant-time guarantees.
- **PROOF:** Jasmin and modified-CompCert speculative constant-time frameworks demonstrated sequential CT code leaks secrets under Spectre v1/v1.1/RSB semantics unless hardened with SLH or fence insertion. ([source](https://softwarefoundations.cis.upenn.edu/secf-current/Postscript.html))

### `COMP-275` — r1cs_compiler_optimization (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:zk_circuit_poc`)
- **DON'T:** NEVER declare a public input in a Circom 2.0 circuit solely to bind metadata to a proof without referencing it in at least one R1CS constraint.
- **WHEN:** Writing Circom 2.0 circuits that expose public signals like message or signal hashes compiled with the default R1CS optimizer.
- **WHY:** Circom 2.0's default R1CS optimizer strips unconstrained signals from the constraint system even when listed in main{public [...]}, allowing anyone to mutate that public input on an existing valid proof and replay it successfully.
- **PROOF:** 0xPARC/zk-bug-tracker README.md section '5. Unused Public Inputs Optimized Out' (UnusedPubInput / Semaphore signal hash example). ([source](https://github.com/0xPARC/zk-bug-tracker/blob/main/README.md))

### `COMP-288` — ffi_heap_overflow (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** NEVER copy or clone an FFI context's internal tables using sizes read from `appliedParams` when a multithreaded mode mutates parameters without resizing the context's own tables.
- **WHEN:** Copying C compression contexts whose single-threaded workspace tables coexist with multithreaded worker parameter blocks (`NbWorkers`).
- **WHY:** Starting a multithreaded frame overwrites the context's applied parameters with the workers' parameters without resizing the parent context's tables, causing a subsequent context clone after an abandoned frame to read or write up to 512 KiB past heap allocations.
- **PROOF:** RUSTSEC-2026-0402 (zstd-rs commit 682b8b29 / PR #384) in zstd_safe::CCtx::try_clone with `zstdmt`. ([source](https://github.com/rustsec/advisory-db/blob/main/crates/zstd-safe/RUSTSEC-2026-0402.md))

### `COMP-290` — rust_lifetime_variance_ffi (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** NEVER constrain only the inner payload lifetime `'b: 'a` on a reference `&Wrapper<'b>` passed to an FFI context `'a` without tying the outer reference lifetime (`&'a Wrapper<'b>`) to `'a`.
- **WHEN:** Binding Rust references to FFI-backed dictionary or handle wrappers inside a context struct with lifetime `'a`.
- **WHY:** Requiring only `'b: 'a` on `&CDict<'b>` leaves the `CDict` handle's own borrow unconstrained, allowing safe code to drop the `CDict` struct while the C context `'a` retains a dangling raw pointer to it, triggering use-after-free.
- **PROOF:** RUSTSEC-2026-0399 (zstd-rs commit e00e7928 / PR #384) in zstd_safe::{CCtx::init_using_cdict, DCtx::init_using_ddict}. ([source](https://github.com/rustsec/advisory-db/blob/main/crates/zstd-safe/RUSTSEC-2026-0399.md))

### `COMP-294` — interior_mutability_aliasing (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** NEVER allow a zero-copy wrapper `Ref<B, T>` to project an inner lifetime `'a` out into `&'a T` or `&'a mut T` while dropping `B` when `B` can be an interior-mutability RAII guard.
- **WHEN:** Designing generic zero-copy view types parameterized over arbitrary `Deref`/`ByteSlice` buffer containers in Rust.
- **WHY:** When `B` is `core::cell::Ref` or `RefMut`, consuming `Ref<B, T>` to return `&'a T` drops the runtime `RefCell` borrow guard while keeping the `'a` reference alive, enabling safe code to call `RefCell::borrow_mut()` and violate Rust's aliasing rules.
- **PROOF:** RUSTSEC-2023-0074 (GHSA-3mv5-343c-w2qg / google/zerocopy#716) in zerocopy::Ref::{into_ref,into_mut,into_slice,into_mut_slice}. ([source](https://github.com/rustsec/advisory-db/blob/main/crates/zerocopy/RUSTSEC-2023-0074.md))

### `COMP-300` — smt_regex_proof_generation (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:z3_smt`)
- **DON'T:** NEVER assume enabling SMT proof generation (proof=true) is a passive observer that leaves solver semantics unchanged on regex formulas.
- **WHEN:** Enabling proof=true in Z3 when solving string or regular-expression equality constraints (RegLan, re.++, re.*).
- **WHY:** Proof-producing solver and rewriter paths diverge from the default solving pipeline and can turn a trivially satisfiable regex equality into a false unsat verdict.
- **PROOF:** Z3Prover/z3#10137: Enabling proof=true flips (= pre (re.++ (re.++ (re.* re.allchar) (str.to_re "@")) (str.to_re "a"))) from sat to unsat. ([source](https://github.com/Z3Prover/z3/issues/10137))

### `COMP-306` — smt_transcendental_arithmetic (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:z3_smt`)
- **DON'T:** NEVER trust an SMT solver's sat verdict or model_validate=true check on queries combining transcendental functions (sin) with nonlinear polynomial constraints.
- **WHEN:** Verifying or falsifying real-arithmetic constraints containing sin/cos over bounded intervals alongside any polynomial equations (even variable-disjoint ones).
- **WHY:** Even a variable-disjoint nonlinear constraint like e*e=2 shifts the NLSAT/transcendental solver path to return a bogus sat model (h = -1/8 for sin(h)=0 on [-0.314, -0.105]) that model_validate=true silently accepts without error.
- **PROOF:** Z3Prover/z3#11361: Z3 returns sat with h = -1/8 (and passes model_validate=true) for sin(h)=0 on [-0.314, -0.104] when unrelated e*e=2 is asserted. ([source](https://github.com/Z3Prover/z3/issues/11361))

### `COMP-307` — smt_theory_combination (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:z3_smt`)
- **DON'T:** NEVER bundle variable-disjoint FiniteSet cardinality assertions into the same SMT query as transcendental (sin, exp) arithmetic constraints.
- **WHEN:** Checking satisfiability or proving unreachability across independent formula components in a single monolithic Z3 context.
- **WHY:** Including an unrelated (= (set.size S) 1) assertion alters theory/tactic dispatch and causes Z3's transcendental reasoning to return a false unsat in 0.01s on satisfiable inequalities like sin(x)+exp(x) >= 4.
- **PROOF:** Z3Prover/z3#11431: Adding variable-disjoint (= (set.size S) 1) causes Z3 to return false unsat on (>= (+ (sin x) (exp x)) 4.0) (sat at x=y=2, S={0}). ([source](https://github.com/Z3Prover/z3/issues/11431))

### `COMP-311` — smt_floating_point_incremental (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:z3_smt`)
- **DON'T:** NEVER assume incremental push or check-sat-assuming queries over QF_FP formulas with symbolic RoundingMode conditions preserve monolithic solver soundness.
- **WHEN:** Solving incremental floating-point formulas where a symbolic RoundingMode equality like (= r RTP) selects between floats via ite before push/assert.
- **WHY:** FPA-to-BV rewriting state desynchronizes across incremental scopes, turning trivially unsatisfiable constraints into sat with an invalid model across Float16, Float32, and Float64.
- **PROOF:** Z3Prover/z3#12523: Z3 4.8.17 to 5.5.0 returns false sat on (fp.isZero x), (not (fp.isZero (ite (= r RTP) x y))), (push 1), (= r RTP). ([source](https://github.com/Z3Prover/z3/issues/12523))

### `COMP-320` — trait_specialization (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** NEVER allow trait specialization dispatch to depend on erased lifetime constraints or unenforced impl bounds when lifetimes are erased before monomorphization.
- **WHEN:** Designing or implementing specialization rules in a monomorphizing compiler where lifetime parameters are erased before code generation.
- **WHY:** Because lifetimes do not exist at monomorphization time, dispatching to a specialized impl based on lifetime equality or `'static` bounds cannot be soundly checked at runtime, letting non-`'static` or mismatched-lifetime types execute specialized code and trigger UB in safe code.
- **PROOF:** rust-lang/rust#31844 (RFC 1210 specialization tracking issue documenting lifetime dispatch and unenforced bounds as soundness holes causing UB without unsafe) ([source](https://github.com/rust-lang/rust/issues/31844))

### `COMP-321` — lifetime_subtyping_variance (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** NEVER combine implied outlives bounds from nested references with function-pointer subtyping or variance without re-validating implied bounds across coerced signatures.
- **WHEN:** Type-checking function pointer coercions and well-formedness implied bounds on nested references like `&'a &'b ()` in the presence of variance.
- **WHY:** A nested reference `&'a &'b ()` implies `'b: 'a`, which variance lets a caller satisfy by supplying `&'static &'static ()` after coercing the function pointer type, turning the implied outlives relation into an unsound `'a -> 'static` lifetime extension.
- **PROOF:** rust-lang/rust#25860 (coercing `fn(&'a &'b (), &'b T, &()) -> &'a T` to `fn(_, &'a T, &()) -> &'static T` and passing `&'static &'static ()` extends `'a` to `'static`) ([source](https://github.com/rust-lang/rust/issues/25860))

### `COMP-322` — borrow_checker_and_variance (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** NEVER allow covariant field assignment on a generic struct with lifetime bounds and `Drop` without proving the struct's type-parameter bounds hold for the assigned value.
- **WHEN:** Checking partial field writes or subtyping-mediated field assignments on structs whose generic parameters carry `'static` bounds and custom destructors.
- **WHY:** If initializing `Q(None)` lets field assignment `q.0 = Some(&l)` narrow or unify `T` via covariance without re-checking `T: 'static`, the destructor `Drop` runs under the assumption that `T: 'static` holds and can store the local reference in global state, causing stack use-after-scope.
- **PROOF:** rust-lang/rust#164250 (`struct Q<T: 'static + Send>(Option<T>)` initialized with `Q(None)` then `q.0 = Some(&l)` compiles and leaks dangling `&'static String` on `Drop`, triggering ASan stack-use-after-scope) ([source](https://github.com/rust-lang/rust/issues/164250))

### `COMP-324` — pointer_provenance_codegen (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** NEVER assume pointer equality (`a == b`) agrees with integer address equality (`a as usize == b as usize`) across non-overlapping stack allocations under optimizing compilers.
- **WHEN:** Comparing pointers derived from distinct stack-allocated objects whose lifetimes do not overlap, or relying on pointer equality after stack-slot reuse.
- **WHY:** Optimizer alias analysis treats pointers originating from separate `alloca` allocations as non-aliasing and folds `a == b` to `false`, even when stack coloring reuses the exact same physical stack address for both variables.
- **PROOF:** rust-lang/rust/issues/107975 (sequential block-scoped stack arrays `[u8; 16]` at the same address print `(140728325198984, 140728325198984, false)` for `(a as usize, b as usize, a == b)` at `-Copt-level=3`) ([source](https://github.com/rust-lang/rust/issues/107975))

### `COMP-325` — llvm_codegen_miscompilation (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** NEVER lower side-effect-free infinite loops to an IR backend that assumes forward progress when uninhabited return types rely on non-termination for soundness.
- **WHEN:** Compiling safe languages with empty/uninhabited types (`!` or zero-variant enums) onto backends like C/LLVM whose loop optimizations assume finite progress.
- **WHY:** Because C-style forward-progress semantics permit deleting pure endless loops as dead or terminating, the backend eliminates `loop {}` and falls straight through into unreachable pattern matches on uninhabited types, turning sound divergence into UB and crashes.
- **PROOF:** rust-lang/rust/issues/28728 (`fn foo() -> Null { loop {} }` called before a finite loop is deleted by LLVM's loop optimization in release mode, causing execution to enter empty `match n {}` and crash) ([source](https://github.com/rust-lang/rust/issues/28728))

### `COMP-328` — concurrency_memory_ordering (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** NEVER use a `Relaxed` atomic load to check uniqueness in reference-counted `get_mut` / `is_unique` methods before granting `&mut T` access.
- **WHEN:** Implementing atomic reference-count decrement and uniqueness-promotion paths (`Arc::drop` paired with `Arc::get_mut`).
- **WHY:** Even when `drop` performs a `Release` decrement, a `Relaxed` load observing `strong_count == 1` establishes no happens-before edge, so prior reads or writes on the dropping thread race with the surviving thread's newly granted `&mut T` mutation.
- **PROOF:** rust-lang/rust/issues/51780 (`Arc::drop` used a `Release` store while `Arc::get_mut` via `is_unique` used a `Relaxed` load on the strong count, creating a data race between `*a1` read + `drop(a1)` and `*m = 1u32`) ([source](https://github.com/rust-lang/rust/issues/51780))

### `COMP-335` — pointer_provenance_codegen (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** NEVER rely on comparing an external pointer's integer address against `alloca.wrapping_add(i).addr()` over the entire address space to escape optimizer provenance folding.
- **WHEN:** Exhaustively comparing or reconstructing pointer addresses from a local stack allocation via `wrapping_add` in LLVM-backed code.
- **WHY:** Even when `i` spans `0..=usize::MAX` and `.addr()` is extracted under strict provenance, LLVM propagates provenance/non-aliasing assumptions from `&local` across `wrapping_add` and constant-folds every address comparison against `x` to `false`.
- **PROOF:** rust-lang/rust/issues/130388 (looping `i in 0..=usize::MAX` comparing `x.addr() == ptr::from_ref(&local).wrapping_add(i).addr()` compiles to `ret i1 false` in LLVM IR) ([source](https://github.com/rust-lang/rust/issues/130388))

### `COMP-344` — axiom_tracking_and_codegen_soundness (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:lean4_math`)
- **DON'T:** NEVER omit axioms or sorry used inside @[csimp] rewrite proofs from axiom-dependency tracking when native_decide or compiled evaluation executes the rewritten code.
- **WHEN:** Supporting proven compiler-substitution attributes (@[csimp]) alongside native compiled proof evaluation (native_decide / Lean.ofReduceBool).
- **WHY:** Because native_decide evaluates compiled code where @[csimp] rewrites were applied without propagating the rewrite lemma's axiom footprint, an axiom or sorry inside @[csimp] silently proves false theorems while #print axioms looks clean.
- **PROOF:** leanprover/lean4#7463: @[csimp] can be used to smuggle axioms and unsafe into a proof — a theorem proved via native_decide using a cheating @[csimp] lemma reports only [Lean.ofReduceBool] in #print axioms. ([source](https://github.com/leanprover/lean4/issues/7463))

### `COMP-358` — wasm_runtime_stack_isolation (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** NEVER recompute a fresh stack-limit offset from the current stack pointer when synchronously re-entering sandboxed guest code on an already-active async fiber.
- **WHEN:** Host lowering or component-model adapters (such as guest realloc or task.return) invoke a guest function on the same native fiber stack.
- **WHY:** A fresh max_wasm_stack budget added on top of an already-deep guest frame lets the guest consume up to 2x max_wasm_stack, blowing past async_stack_size into the fiber guard page and aborting the host process instead of raising a StackOverflow trap.
- **PROOF:** bytecodealliance/wasmtime GHSA-gcf4-4grr-pjg8 ([source](https://github.com/bytecodealliance/wasmtime/security/advisories/GHSA-gcf4-4grr-pjg8))

### `COMP-361` — sandbox_trap_poisoning (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** NEVER enforce a poisoned or trapped sandbox invariant only on forward host-to-guest entry while allowing host callbacks or destructors to swallow nested traps and return Ok to executing guest frames.
- **WHEN:** Host resource destructors, inline stream producers, or host functions make nested calls into multi-component stores and catch or handle errors from those calls.
- **WHY:** Swallowing the nested trap lets the outer guest resume inside a poisoned store with stale current-task state pointing at the trapped component, pairing one component instance with another's internal indices and panicking the host.
- **PROOF:** bytecodealliance/wasmtime GHSA-68w3-gjjh-vrrc ([source](https://github.com/bytecodealliance/wasmtime/security/advisories/GHSA-68w3-gjjh-vrrc))

### `COMP-367` — constant_merging_lto (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** NEVER allow unnamed_addr constant merging to coalesce constants containing undef bytes with zero-initialized constants while optimization passes assume distinctness.
- **WHEN:** Lowering private unnamed_addr constants with undef bytes for linker ICF alongside pointer-equality assumptions in GVN or SCCP.
- **WHY:** The linker treats undef as compatible with zeroinitializer and gives @a and @b the same address at runtime, whereas GVN/SCCP assume @a's undef bytes remain uninitialized and fold a valid load from @b (via %p == @a) into undef.
- **PROOF:** LLVM Issue #220091: Linker merges `private unnamed_addr constant` `@a` (`{ [4 x i8] undef, [4 x i8] zeroinitializer }`) with `@b` (`zeroinitializer`) so `icmp ne ptr @a, @b` evaluates to 0, while GVN and SCCP optimize a load after `assume(%p == @a)` to `undef`. ([source](https://github.com/llvm/llvm-project/issues/220091))

### `COMP-368` — wasm_lowering (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** NEVER lower zero-length llvm.memcpy directly to WebAssembly bulk-memory memory.copy without guarding out-of-bounds pointers.
- **WHEN:** Compiling llvm.memcpy with dynamic or sentinel out-of-bounds pointers and length 0 for WebAssembly with bulk-memory enabled.
- **WHY:** LLVM LangRef guarantees zero-length memcpy is a no-op even when pointers are not dereferenceable, whereas WebAssembly's memory.copy instruction traps on out-of-bounds addresses even when the copy length is 0.
- **PROOF:** LLVM Issue #63755: Lowering `@llvm.memcpy` with length 0 and destination `inttoptr (i32 -1 to ptr)` under WebAssembly `bulk-memory` emits an unguarded `memory.copy` instruction that traps at runtime. ([source](https://github.com/llvm/llvm-project/issues/63755))

### `COMP-369` — pointer_provenance (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:z3_smt`)
- **DON'T:** NEVER blindly simplify inttoptr(ptrtoint(x)) to x or replace integer comparisons of ptrtoint values with direct pointer comparisons.
- **WHEN:** Running peephole or InstCombine passes on pointer-to-integer round-trips and integer comparisons across adjacent stack or heap allocations.
- **WHY:** Integer equality between addresses (such as &x and one-past-the-end y+1) does not equate their pointer provenance; collapsing inttoptr(ptrtoint(x)) to x lets alias analysis discard valid writes through the cast pointer.
- **PROOF:** LLVM Issue #33896: InstCombine folds `inttoptr(ptrtoint(x)) == x` and replaces `(uintptr_t)&x != (uintptr_t)(y+1)` with pointer comparison, miscompiling `*(int *)pi = 15` to print `a=0 x=0` at `-O2` instead of `a=0 x=15` or `a=100 x=0`. ([source](https://github.com/llvm/llvm-project/issues/33896))

### `COMP-375` — calling_conventions (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** NEVER save and restore return-value registers (such as rdx) in the callee-saved epilogue of a coldcc function returning multi-register aggregates.
- **WHEN:** Generating prologue/epilogue callee-saved spills and caller assumptions for coldcc functions with multi-register struct returns on x86_64.
- **WHY:** Treating ABI return registers as callee-saved causes the epilogue restore pop to overwrite the returned value right before ret, while optimizer passes mismodel the calling convention and optimize callers into unreachable.
- **PROOF:** LLVM Issue #72321: A `coldcc` function returning `{ptr, i64}` on x86_64 emits `pop rdx` in the epilogue at `-O0` (clobbering the second return field) and causes `main` to collapse to `unreachable` at `-O2`. ([source](https://github.com/llvm/llvm-project/issues/72321))

### `COMP-381` — bfloat16_rounding (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:z3_smt`)
- **DON'T:** NEVER lower integer-to-bfloat (sitofp/uitofp i32 to bfloat) by chaining an integer-to-f32 conversion into f32-to-bf16 truncation.
- **WHEN:** Lowering scalar or vector integer-to-bfloat conversions in SelectionDAG for sources with magnitude >= 2^24.
- **WHY:** The intermediate f32 conversion rounds values >= 2^24 onto an exact bf16 ties-to-even midpoint and destroys lower-bit sticky information, causing the second rounding to go the wrong way by one ULP.
- **PROOF:** LLVM Issue #235731: X86 lowers `sitofp`/`uitofp` `i32 -> bfloat` via `vcvtsi2ss`/`vcvtusi2ss` followed by `__truncsfbf2`, misrounding `16842753` (`2^24 + 2^16 + 1`) to `0x4B80` (`16777216.0`) instead of `0x4B81` (`16908288.0`). ([source](https://github.com/llvm/llvm-project/issues/235731))

### `COMP-387` — ieee754_subnormals_ftz (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:python_math_sim`)
- **DON'T:** DO NOT enable Flush-To-Zero (FTZ) or disable IEEE-754 subnormals in code that branches on (x != y) to guard against division by (x - y).
- **WHEN:** When running iterative solvers, geometric predicates, or SIMD kernels with FTZ/DAZ hardware flags active near the underflow threshold.
- **WHY:** Without gradual underflow (subnormals), subtracting two distinct tiny normalized floats whose difference falls below the minimum normal exponent flushes x - y to exact 0, breaking the invariant x = y <=> x - y = 0 and triggering spurious division-by-zero or NaN propagation.
- **PROOF:** Goldberg (1991, "Denormalized Numbers", Eq. 10): with e_min = -98 in decimal, 6.87×10^-97 - 6.81×10^-97 = 6.0×10^-99 flushes to 0 without subnormals, breaking x = y <=> x - y = 0 and crashing `if (x != y) z = 1/(x - y)` with division by zero. ([source](https://docs.oracle.com/cd/E19957-01/806-3568/ncg_goldberg.html))

### `COMP-390` — v8_turbofan_range_analysis (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** NEVER delete CheckBounds nodes completely during TurboFan Simplified Lowering solely on Typer integer range proofs
- **WHEN:** compiling array indexing in V8 TurboFan where Typer range inference claims index < length
- **WHY:** Any single off-by-one discrepancy in arithmetic, bitwise, or Phi range propagation lets an out-of-range runtime index proceed without bounds checks or deoptimization, turning a logical range bug into direct OOB backing-store R/W.
- **PROOF:** Google Project Zero (Sergei Glazunov & Mark Brand) documented TurboFan off-by-one range bugs (e.g., 67108862 vs 67108863) prompting V8 to lower CheckBounds to aborting SIGTRAP guards rather than deleting them. ([source](https://projectzero.google/2021/01/in-wild-series-chrome-infinity-bug.html))

### `COMP-391` — v8_turbofan_typer (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** DO NOT trust Typer static ranges without post-lowering verification when machine truncation narrows or wraps integer representations
- **WHEN:** TurboFan Simplified Lowering converts high-level JS numeric IR nodes into 32-bit machine operations
- **WHY:** If the Typer phase computes abstract min/max bounds over JS number semantics that diverge from truncated or Phi-merged machine values, downstream passes treat an unchecked boundary value as statically safe.
- **PROOF:** Project Zero analysis of V8 TurboFan range analysis flaws shows arithmetic/bitwise truncation mismatches between Typer intervals and Simplified Lowering eliminate essential CheckBounds guards. ([source](https://projectzero.google/2021/01/in-wild-series-chrome-infinity-bug.html))

### `COMP-395` — v8_side_effect_modeling (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** DO NOT model object allocation nodes like JSCreate as side-effect-free when new_target or prototype lookup can dispatch to a Proxy trap
- **WHEN:** lowering JS allocation or constructor paths in optimizing JIT compilers
- **WHY:** Reading prototype properties from a Proxy-wrapped new_target triggers arbitrary JS execution during allocation, allowing attackers to mutate receiver Maps and element kinds before subsequent unguarded accesses.
- **PROOF:** Google Project Zero ('Trashing the Flow of Data' / in-the-wild analysis) showed JSCreate triggering Proxy traps on new_target, mutating object structures mid-flight past JIT guards. ([source](https://projectzero.google/2021/01/in-wild-series-chrome-exploits.html))

### `COMP-400` — ebpf_verifier_bounds (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** NEVER update 32-bit sub-register ALU32 bitwise bounds without synchronizing tnum masks and 64-bit upper bounds
- **WHEN:** Implementing 32-bit bitwise AND, OR, or XOR abstract transfer functions in an eBPF verifier
- **WHY:** Failure to propagate ALU32 sub-register updates to tnum value/mask pairs and 64-bit range bounds lets the verifier over-constrain a register's static range relative to runtime values, causing out-of-bounds memory access.
- **PROOF:** CVE-2021-3490, fixed in Linux commit 049c4e13714e ("bpf: Fix alu32 const subreg bound tracking on bitwise operations") ([source](https://www.cve.org/CVERecord?id=CVE-2021-3490))

### `COMP-401` — ebpf_state_pruning (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** NEVER prune equivalent eBPF verifier paths unless backward precision tainting covers every bit and bound dependency
- **WHEN:** Implementing state-pruning equivalence checks across branched paths in an abstract-interpretation verifier
- **WHY:** If a scalar register affecting a safety check is not marked precise across prior bitwise or bound operations, the pruning pass treats an unsafe state as subsumed by a safe state and skips verification.
- **PROOF:** CVE-2023-2163 (Linux >= 5.4), caused by missing register precision taints during verifier state pruning ([source](https://www.cve.org/CVERecord?id=CVE-2023-2163))

### `COMP-405` — recursive_types (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:lean4_math`)
- **DON'T:** DO NOT equate two types A and B solely because both satisfy the same equirecursive equation A = F[A] and B = F[B] when F can be an arbitrary higher-kinded type constructor.
- **WHEN:** When combining equirecursive types with higher-kinded polymorphism, abstract type constructors, or GADT equality witnesses.
- **WHY:** Unlike standard inductive definitions with a unique solution, an arbitrary type-level function such as F[X] = X has every type as a fixpoint (Int = F[Int] and String = F[String]), so equating A and B by identical infinite expansions manufactures an unsound equality witness.
- **PROOF:** Stephen Dolan's OCaml counterexample defining Fix(F) with type 'a fix = ('a, 'a F.f) eq and uniq : a fix -> b fix -> (a, b) eq, instantiating F as the identity constructor to cast unrelated types (src/underdetermined-recursion.md). ([source](https://github.com/stedolan/counterexamples/blob/main/src/underdetermined-recursion.md))

### `COMP-407` — totality_termination (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:lean4_math`)
- **DON'T:** NEVER assume syntactic structural subterm checks (treating match branches or lambdas returning subterms of an argument as structurally smaller) remain sound alongside propositional extensionality.
- **WHEN:** When building or extending a total proof assistant's termination checker (such as Coq Fixpoint) while permitting axioms like ClassicalFacts propositional extensionality.
- **WHY:** Propositional extensionality equates logically equivalent propositions such as (False -> False) = True; transporting along this equality inside a match turns a zero-constructor True into a function whose lambda body satisfies the subterm check, enabling infinite recursion that proves False.
- **PROOF:** Maxime Dénès's Coq counterexample using Hypothesis Heq : (False -> False) = True inside Fixpoint contradiction (u : True) : False to derive False from provable_prop_extensionality (src/suspicious-subterms.md). ([source](https://github.com/stedolan/counterexamples/blob/main/src/suspicious-subterms.md))

### `COMP-408` — totality_termination (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:lean4_math`)
- **DON'T:** NEVER permit inductive or recursive datatypes whose recursive reference sits to the left of an even, non-zero number of function arrows (positive but not strictly positive).
- **WHEN:** When specifying positivity checks for inductive datatypes in total dependent type theories or proof assistants.
- **WHY:** Even though double-negation-like recursion (A -> Prop) -> Prop is formally positive rather than negative, an inductive constructor gives an injection from the double powerset Phi(A) back into A, violating Cantor's theorem and making the logic inconsistent.
- **PROOF:** Coquand and Paulin's COLOG-88 counterexample (translated to Coq by Vilhelm Sjöberg) showing Definition Phi (a : Type) := (a -> Prop) -> Prop with an inductive constructor introA : Phi A -> A creates an impossible injection from Phi A to A (src/strict-positivity.md). ([source](https://github.com/stedolan/counterexamples/blob/main/src/strict-positivity.md))

### `COMP-411` — subtyping_variance (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:lean4_math`)
- **DON'T:** DO NOT exempt private fields or methods from declaration-site variance checking unless visibility is strictly object-private rather than class-private.
- **WHEN:** When designing or auditing declaration-site variance (+T / -T) in object-oriented languages where private members are accessible across distinct instances of the same class.
- **WHY:** Under class-private visibility, a method or static function receiving a covariantly upcast Box<mixed> can mutate the private field of an instance originally typed as Box<int>, corrupting the value read from the original reference without any public setter.
- **PROOF:** Emir et al.'s C# Bad<+X> counterexample (writing new Button() into bo.item after upcasting Bad<string> to Bad<object>) and Andrew Kennedy's Hack Box<+T> static method morphIntToString overwriting an int with a string (src/privacy-violation.md). ([source](https://github.com/stedolan/counterexamples/blob/main/src/privacy-violation.md))

### `COMP-412` — refinement_and_unions (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:lean4_math`)
- **DON'T:** NEVER refine a polymorphic untagged union `x: T | Array<T>` to `Array<T>` solely because a runtime test establishes `x instanceof Array`.
- **WHEN:** When implementing flow-sensitive type narrowing on untagged union types inside generic or polymorphic functions.
- **WHY:** When `T` is unconstrained, `T` itself can be instantiated as `Array<U>`, making both branches of `T | Array<T>` match `instanceof Array`. Narrowing to `Array<T>` treats an `Array<U>` from the `T` branch as `Array<Array<U>>`, causing unsound element extraction.
- **PROOF:** The Flow and TypeScript `orSingleton<T>(x: T | Array<T>): Array<T>` and `id<T>(x: T): T` counterexample where `const digits: number[] = id([3, 1, 4])` typechecks despite `x instanceof Array` matching `T = Array<number>` (src/polymorphic-union-refinement.md). ([source](https://github.com/stedolan/counterexamples/blob/main/src/polymorphic-union-refinement.md))

### `COMP-415` — recursive_types (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:lean4_math`)
- **DON'T:** DO NOT validate lower-bound-to-upper-bound consistency (`L <: U`) on mutually recursive abstract type members by assuming those same declarations as valid axioms during the check.
- **WHEN:** When checking subtyping bounds on mutually recursive abstract type members or bounded type parameters.
- **WHY:** Splitting an unsatisfiable bound like `Any <: Nothing` across two mutually recursive type members allows each member's consistency check to rely circularly on the other's assumed bounds, manufacturing an impossible subtype chain from `Any` to `Nothing`.
- **PROOF:** Nada Amin's Scala counterexample (`trait O { type A >: Any <: B; type B >: A <: Nothing }`, scala/bug/issues/9715) allowing `def id(a: Any): Nothing = (a: o.B)` and `id("Boom")` to typecheck (src/overdetermined-recursion.md). ([source](https://github.com/stedolan/counterexamples/blob/main/src/overdetermined-recursion.md))

### `COMP-416` — equality_and_coercions (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:lean4_math`)
- **DON'T:** NEVER allow zero-cost coercion or deriving mechanisms to substitute a wrapper type for its underlying type inside arbitrary type constructors when another feature distinguishes them.
- **WHEN:** When designing zero-cost newtype coercions or deriving mechanisms alongside non-parametric type-level features such as open type or data families.
- **WHY:** A type system can have at most one reflexive substitutive equality relation: coercing `c Int -> c Moo` for an arbitrary `c` lets a caller substitute `Moo` for `Int` inside a type family `Z` that assigns incompatible memory layouts to `Z Int` and `Z Moo`, causing segfaults.
- **PROOF:** Stefan O'Rear's GHC ticket #1496 Haskell counterexample using GeneralizedNewtypeDeriving(IsInt) over `data family Z` (`Z Int = ZI Double`, `Z Moo = ZM (Int, Int)`) to segfault on `isInt (ZI 4.0)` (src/only-one-leibniz.md). ([source](https://github.com/stedolan/counterexamples/blob/main/src/only-one-leibniz.md))

### `COMP-418` — pattern_matching (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:lean4_math`)
- **DON'T:** NEVER coalesce or reuse earlier pattern-match constructor checks across a pattern guard when the scrutinized data structure contains mutable fields.
- **WHEN:** When compiling pattern-matching decision trees in languages with mutable fields, arbitrary guard expressions, and existential types or GADTs.
- **WHY:** Decision-tree optimization assumes a field's matched tag stays unchanged if a guard returns false; mutating the field inside the guard swaps in a new existential payload while the next branch skips re-testing the constructor, invoking a function with an incompatible type.
- **PROOF:** Stephen Dolan's OCaml GADT counterexample (`when (r.b <- app2; false)` mutating `mutable b : app` before falling through to `App (Some f, x)`) and Iulian Dragos's Scala `Bomb` counterexample (src/mutable-matching.md). ([source](https://github.com/stedolan/counterexamples/blob/main/src/mutable-matching.md))

### `COMP-420` — dependent_types_and_universes (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:lean4_math`)
- **DON'T:** NEVER assume arbitrary type constructors taking higher-order Set -> Set parameters are injective in a dependent type theory that permits classical axioms like excluded middle.
- **WHEN:** When defining type equality, unification, or universe rules for type constructors in dependent proof assistants (such as Agda).
- **WHY:** Injectivity of a type constructor `F : (Set -> Set) -> Set` embeds the function space `Set -> Set` into `Set`; combined with classical excluded middle, Cantor's theorem proves no injection can exist from a powerset-sized space into `Set`, deriving `Empty`.
- **PROOF:** Chung Kil Hur's Agda `cantor` module counterexample combining postulated excluded middle `exmid` with type-constructor injectivity for a `Set -> Set` parameter to derive a contradiction (src/lawvere.md). ([source](https://github.com/stedolan/counterexamples/blob/main/src/lawvere.md))

### `COMP-421` — intersection_types_mutation (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:lean4_math`)
- **DON'T:** NEVER allow expressions that allocate mutable references to be typed at an intersection of distinct reference types (`A ref /\ B ref`) without applying a value restriction.
- **WHEN:** When combining intersection types (`A /\ B`) and subtyping with ML-style mutable reference cells or mutable containers.
- **WHY:** Even without universal `forall` polymorphism, giving `ref 1` the type `nat ref /\ pos ref` lets one use treat the single cell as `nat ref` (writing `0`) and another use treat the same cell as `pos ref` (reading `0` as positive), breaking soundness.
- **PROOF:** Rowan Davies and Frank Pfenning's counterexample (`let x : nat ref /\ pos ref = ref 1 in let () = (x := 0) in ( !x : pos )`) producing zero at type `pos` in src/intersecting-references.md. ([source](https://github.com/stedolan/counterexamples/blob/main/src/intersecting-references.md))

### `COMP-433` — undefined_behavior (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** NEVER assume Undefined Behavior remains locally contained or merely produces an unspecified value at the offending expression.
- **WHEN:** When writing, optimizing, or auditing C, C++, or unsafe systems code containing potential UB execution paths.
- **WHY:** Optimizing compilers exploit the assumed impossibility of UB globally, allowing any UB path to trigger dead-code removal, branch inversion, or arbitrary miscompilation across surrounding control flow.
- **PROOF:** readme.md (Software Engineering section): cites 'Falsehoods about Undefined Behavior' warning that invoking UB can cause 'anything' to happen for a far broader definition of 'anything' than programmers think. ([source](https://github.com/kdeldycke/awesome-falsehood/blob/main/readme.md))

### `COMP-434` — pointer_provenance (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** NEVER treat null pointers as simple zero-valued integers or assume they are exempt from compiler pointer-provenance rules.
- **WHEN:** When casting between integers and pointers, performing pointer arithmetic near null, or writing low-level memory code.
- **WHY:** Pointer provenance already complicates pointer semantics, and null pointers carry even subtler language and optimizer invariants that invalidate naive zero-integer-address assumptions.
- **PROOF:** readme.md (Software Engineering section): cites 'Falsehoods about null pointers' explaining null pointers are even more cursed than regular pointers and provenance already makes pointers complicated. ([source](https://github.com/kdeldycke/awesome-falsehood/blob/main/readme.md))

### `COMP-445` — termination_guard_soundness_hole (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:lean4_math`)
- **DON'T:** NEVER assume a structural termination guard checker is infallible on nested mutual fixpoints with uniform inductive parameters.
- **WHEN:** Auditing complex recursive inductive definitions or running untrusted Coq/Rocq developments.
- **WHY:** If the syntactic guard checker misclassifies cross-calls or uniform parameters across nested mutual fixpoints as structurally decreasing, general recursion slips through and inhabits False.
- **PROOF:** Coq/Rocq Issues #21682 ("cross-calls in nested mutual fixpoints") and #21797 ("uniform parameters in the guard condition") uncovered soundness holes allowing non-terminating derivations of False to bypass the guard checker. ([source](https://github.com/rocq-prover/rocq/issues/21682))

### `COMP-140` — realloc_sensitive_heap_leak (`DIAMOND-S3` · `CRAFT` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** DO NOT call realloc() to resize heap buffers containing cryptographic keys or sensitive secrets.
- **WHEN:** When growing or shrinking C/C++ heap allocations that store sensitive material.
- **WHY:** When realloc() relocates the buffer to a new address, it copies the payload and frees the old chunk without zeroizing it, leaving plaintext secrets on the free list.
- **PROOF:** CWE-244 / CVE-2019-3733 (cryptography library failing to clear heap memory before release/realloc) ([source](https://cwe.mitre.org/data/definitions/244.html))

### `COMP-263` — pqc_arithmetic_timing (`DIAMOND-S3` · `CRAFT` · `CODE-PROVABLE:crypto_poc_script`)
- **DON'T:** NEVER use C/C++ division (/) or modulo (%) operators on secret-dependent integers even when dividing by a compile-time constant
- **WHEN:** Implementing Barrett/Montgomery reduction or compression in lattice cryptography in C/C++
- **WHY:** Compilers may lower constant division or remainder into hardware divide instructions or software helper routines whose cycle count varies with operand magnitude rather than multiply-shift sequences.
- **PROOF:** KyberSlash1/2 (Bernstein, Kannwischer et al., IACR TCHES 2025) broke Kyber/ML-KEM key secrecy in minutes to hours when compilers emitted variable-time division instructions on Arm Cortex-M4/A7. ([source](https://kyberslash.cr.yp.to/papers.html))

### `COMP-009` — compiler_fuzzing_impact (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** Do NOT use compilation-time bug-trigger frequency or binary propagation counts of fuzzer-found miscompilation bugs as a proxy for real-world runtime divergence or test-suite failure rates in mature C/C++ compilers.
- **WHEN:** Evaluating practical impact or triaging historical fuzzer-found (or user/formal-verification) miscompilation bugs in mature compilers like Clang/LLVM across large real-world C/C++ codebases.
- **WHY:** Although nearly half of fuzzer-found bugs trigger during compilation and propagate to binaries in some packages, they mostly affect narrow corner cases, rarely alter generated assembly syntax, and seldom manifest as runtime divergences or regression test failures.
- **PROOF:** arXiv:1902.09334v3 ("A Systematic Impact Study for Fuzzer-Found Compiler Bugs") compiled >10M LOC across 309 Debian packages using 12% of historical fixed fuzzer-found Clang/LLVM bugs and 18 user/formal-verification bugs, finding almost half of fuzzer-found bugs propagate during compilation yet yield only 2 regression test failures total (1 for user/formal bugs) and no easily triggered runtime divergences. ([source](http://arxiv.org/abs/1902.09334v3))

### `COMP-057` — type_inference_and_edition_migrations (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** Do NOT change type-inference fallback for diverging expressions from `()` to `!` unconditionally across all language editions at once.
- **WHEN:** Stabilizing the never type (`!`) and migrating unconstrained diverging expression fallback away from `()` in Rust.
- **WHY:** Existing code relies on diverging expressions falling back to `()`; flipping the fallback to `!` globally without an edition transition breaks backwards compatibility and causes ecosystem regressions that forced reverting stabilization.
- **PROOF:** Rust RFC 1216 tracking issue `rust-lang/rust#35121` documents that stabilization PR `#65355` had to be reverted in PR `#67224` due to regressions `#66757` and `#67225`, leading to the FCPed plan (`#123508`) to gate the `!` fallback change behind Rust 2024 first (`#123748`) before switching globally later. ([source](https://github.com/rust-lang/rust/issues/35121))

### `COMP-076` — cpp_const_aliasing_optimization_myth (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER rely on C++ const pointer parameters, const local scalars, or const member functions as guarantees of immutability during debugging or as compiler alias-analysis optimization hints.
- **WHEN:** Debugging unexpected state mutations on const objects or annotating local variables and pointer parameters with const to obtain faster generated code.
- **WHY:** Because C++ allows const_cast, mutable fields, unrestricted non-const aliases to the same address, and indirect mutation through member pointers, a const qualification does not prove non-aliasing or runtime immutability; compilers cannot optimize from the qualifier and must perform independent dataflow analysis anyway.
- **PROOF:** C++ FQA [18.4]: const Fred* p can still be mutated via const_cast, mutable class members, non-const pointer aliases, or member pointers/references, preventing compiler optimizations based on const alone. ([source](https://yosefk.com/c++fqa/const.html))

### `COMP-122` — cpp_specialization_tu_visibility (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER instantiate a C++ template in any translation unit where all relevant template specializations have not been #included and made visible.
- **WHEN:** Splitting a primary template definition and its explicit or partial specializations across separate headers in a multi-file C++ build.
- **WHY:** Translation units that miss a specialization header instantiate the generic primary version instead of the specialized layout, producing two incompatible binary representations of the same type and causing undefined behavior and crashes across call boundaries.
- **PROOF:** C++ FQA [35.7]: two incompatible kinds of vector<bool> instantiated across translation units causing undefined behavior and crash ([source](https://yosefk.com/c++fqa/templates.html))

### `COMP-432` — isa_dispatch_and_toolchains (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER compile C++ translation units containing static/global constructors with AVX flags for binaries shipped to general x86_64 CPUs.
- **WHEN:** Building portable C++ database binaries or extensions that intend to use runtime CPUID dispatch for SIMD instructions.
- **WHY:** Even when runtime kernels check CPUID, compiler-emitted AVX instructions inside global static initializers (`_GLOBAL__sub_I_*`) execute before `main()` and immediately terminate the process with `SIGILL` on non-AVX hardware.
- **PROOF:** https://github.com/duckdb/duckdb/issues/27691 — DuckDB v2.0.0 crashes on startup with `SIGILL` in `_GLOBAL__sub_I_shell.cpp` executing `vmovups -0x1103c2(%rip),%xmm0` on an Intel Pentium Silver N6000 (SSE4.2 only, no AVX) due to compiler flag change `84c0e6cebe`. ([source](https://github.com/duckdb/duckdb/issues/27691))

### `COMP-106` — cpp_placement_new_constructor_leak (`DIAMOND-S3` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** NEVER throw exceptions from a constructor invoked with custom-allocator placement new without explicit deallocation handling.
- **WHEN:** When instantiating objects into custom memory pools or arenas using placement syntax such as new (pool.alloc()) Fred().
- **WHY:** While standard new T() wraps construction in an implicit try/catch that frees memory via operator delete on throw, custom placement new bypasses default cleanup and leaks the pool-allocated block unless explicitly caught and freed.
- **PROOF:** C++ FQA [16.10] (heap.html): custom allocator placement pattern new (pool.alloc()) Fred() bypassing implicit operator delete cleanup ([source](https://yosefk.com/c++fqa/heap.html))

### `COMP-425` — cpp_overload_resolution_and_conversions (`DIAMOND-S3` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** NEVER overload a function on both `bool` and `std::string_view` (or `std::string`) in the same overload set.
- **WHEN:** Designing serialization, formatting, or logging overloads that accept both `bool` and string types (`std::string_view`/`std::string`).
- **WHY:** String literals have type `const char[N]`, which undergoes built-in array-to-pointer decay and pointer-to-`bool` conversion; C++ overload resolution ranks standard built-in conversions ahead of user-defined constructors, silently turning strings into `true`.
- **PROOF:** In Nekrolm/ubbook syntax/implicit_bool.md, `stringify("string")` calls `stringify(bool)` and outputs `"true"` instead of selecting `stringify(std::string_view)` because `const char[7]` -> `const char*` -> `bool` uses built-in conversions that outrank the user-defined `std::string_view` constructor. ([source](https://github.com/Nekrolm/ubbook/blob/master/syntax/implicit_bool.md))

### `COMP-428` — cpp_initialization_and_triviality (`DIAMOND-S3` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** NEVER move `ClassName() = default;` out-of-line into a `.cpp` file on classes with uninitialized trivial members.
- **WHEN:** Following legacy coding standards that separate all constructor definitions, including `= default;`, into `.cpp` implementation files.
- **WHY:** A special member function defaulted outside its first declaration in the class body is classified as user-provided (non-trivial), which causes value-initialization (`T a{};`) to skip zero-initialization and invoke the default constructor directly, leaving POD fields uninitialized (UB).
- **PROOF:** In Nekrolm/ubbook syntax/default_default_constructor.md, `Point2D() = default;` inline inside the class keeps the default constructor trivial so `Point2D a{};` zero-initializes `x` and `y`, whereas defining `Point2D::Point2D() = default;` out-of-line in `Point.cpp` makes it user-provided and leaves `x` and `y` uninitialized. ([source](https://github.com/Nekrolm/ubbook/blob/master/syntax/default_default_constructor.md))

### `COMP-035` — rust_aliasing_model (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** DO NOT assume plain Rust memory reads and writes model memory-mapped hardware or interrupt-driven mutations without explicitly informing the compiler.
- **WHEN:** Accessing memory-mapped I/O (MMIO) registers or memory modified concurrently by hardware interrupts in Rust.
- **WHY:** Rust's optimization and aliasing model assumes single-threaded, interrupt-free execution with no external memory mutations unless explicitly told otherwise, permitting register caching and reordering that silently drop or corrupt hardware accesses.
- **PROOF:** Rustonomicon memory-model caveats in src/aliasing.md (single-threaded, interrupt-free execution assumption ignoring memory-mapped hardware). ([source](https://github.com/rust-lang/nomicon/blob/master/src/aliasing.md))

### `COMP-050` — smt_solver_soundness (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:z3_smt`)
- **DON'T:** Do NOT assume default solver modes or historically stable SMT solvers (such as CVC4) are free of critical soundness bugs.
- **WHEN:** When configuring SMT solvers in default mode or trusting mature, stable solver releases in verification workflows.
- **WHY:** Core solver components active under default configurations still contain subtle logic bugs across logics and configurations, so skipping default-mode soundness testing leaves the primary production execution path exposed.
- **PROOF:** OpFuzz ("On the Unusual Effectiveness of Type-Aware Operator Mutations for Testing SMT Solvers") found 489 of its 819 confirmed bugs in default solver modes and exposed 27 critical soundness bugs specifically in CVC4 despite its reputation as a very stable solver. ([source](http://arxiv.org/abs/2004.08799v4))

### `COMP-127` — abi_type_width_mismatch (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** NEVER link C/C++ translation units compiled with divergent off_t or ABI type widths.
- **WHEN:** When building memory-unsafe runtimes or native extensions across mixed compile flags or toolchains.
- **WHY:** Inconsistent off_t sizes across compilation units misalign struct offsets and buffer bounds checks, causing out-of-bounds reads, writes, or segmentation faults.
- **PROOF:** CWE-119 / CVE-2025-47153 (JavaScript runtime build with inconsistent off_t sizes causing CWE-119 OOB access) ([source](https://cwe.mitre.org/data/definitions/119.html))

### `COMP-139` — unzeroized_buffer_reuse_leak (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** NEVER release heap blocks or emit padded network frames without zeroizing residual bytes first.
- **WHEN:** When freeing cryptographic buffers or padding short NIC/protocol frames before reuse or transmission.
- **WHY:** Reused allocators and unpadded packet trailers retain prior sensitive contents in slack bytes, exposing private keys or kernel memory to subsequent readers.
- **PROOF:** CWE-226 / CVE-2003-0001 (NIC drivers omitting null-byte padding) and CVE-2019-3733 (uncleared crypto heap) ([source](https://cwe.mitre.org/data/definitions/226.html))

### `COMP-143` — toctou_uninitialized_state_race (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** NEVER rely on a pre-use validation check or allow execution abort paths to leave partially initialized structures reachable across threads.
- **WHEN:** When verifying external artifacts before execution or initializing shared runtime structures in multi-threaded or abortable execution paths.
- **WHY:** Because validation and consumption are non-atomic, a concurrent actor can swap the verified resource or abort initialization mid-flight, causing subsequent operations to execute untrusted code or hit dangling pointers.
- **PROOF:** CWE-367; CVE-2015-1743, CVE-2003-0813, CVE-2004-0594 ([source](https://cwe.mitre.org/data/definitions/367.html))

### `COMP-147` — async_timer_null_dereference (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** NEVER assume a table entry or pointer remains non-NULL across asynchronous timer callbacks, failed I/O reads, or zero-page-mappable privileged execution.
- **WHEN:** When timers mutate shared lookup tables, I/O operations can fail silently, or privileged code runs on platforms where address 0x0 can be mapped.
- **WHY:** Timer races or unhandled read failures leave pointers NULL at dereference sites, crashing the process or—if 0x0 is mapped in privileged contexts—reading and writing attacker-controlled zero-page memory.
- **PROOF:** CWE-476; CVE-2024-41130, CVE-2005-3274, CVE-2002-1912 ([source](https://cwe.mitre.org/data/definitions/476.html))

### `COMP-150` — unbounded_recursion_stack_exhaustion (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** NEVER recurse on user-controlled nesting, cyclic references, or mutable termination inputs without an explicit depth bound and cycle detection.
- **WHEN:** In parsers, serializers, or interpreters processing deeply nested arrays, self-referential pointers, or inputs mutated during recursive descent.
- **WHY:** Unbounded call frames exhaust stack or interpreter memory limits, crashing the process or triggering runtime termination errors that can leak internal paths and state.
- **PROOF:** CWE-674; CVE-2007-1285, CVE-2007-3409, CVE-2016-10707 ([source](https://cwe.mitre.org/data/definitions/674.html))

### `COMP-168` — opaque_types_and_lifetimes (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:lean4_math`)
- **DON'T:** NEVER accept return-position `impl Trait` opaque types without filtering captured lifetimes and checking for self-referential recursion and invalid nesting.
- **WHEN:** Implementing existential `impl Trait` return types in a compiler type checker with generic parameters and lifetime elision.
- **WHY:** Existential return types conceal concrete underlying types; without explicit lifetime filtering (#44725) and cycle/nesting validation, the compiler accepts unsound out-of-scope lifetimes (#46541), fails to catch infinitely recursive types (#38064), accepts invalid nested `impl Trait` (#48072), and ICEs on elision or universal/existential combinations.
- **PROOF:** rust-lang/rust#34511 (issues #46541 out-of-scope lifetimes, #38064 undetected infinitely recursive types, PR #48072 nested impl Trait, and ICEs #43396, #46685, #46464) ([source](https://github.com/rust-lang/rust/issues/34511))

### `COMP-173` — compiler_codegen_and_alias_analysis (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** NEVER enable LLVM `noalias` emission on mutable references unconditionally without verifying LLVM optimizer passes against miscompilation regressions.
- **WHEN:** Lowering exclusive mutable borrow semantics (`&mut T`) to LLVM IR `noalias` pointer/argument attributes in a compiler codegen backend.
- **WHY:** Repeated LLVM bugs in handling mutable `noalias` annotations caused silent miscompilations of valid Rust programs, forcing `rustc` to disable mutable `noalias` by default via `-Zmutable-noalias=no` across multiple release cycles before re-enabling it.
- **PROOF:** rust-lang/rust#54878 (tracking re-enablement after `-Zmutable-noalias=no` default in PR #54639 and earlier LLVM noalias regression #31681) ([source](https://github.com/rust-lang/rust/issues/54878))

### `COMP-174` — const_eval_and_static_allocation (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** NEVER emit unnamed nested allocations to LLVM when lowering `&mut` references inside `static` or `static mut` item initializers.
- **WHEN:** Supporting `&mut T` in `const`/`static` contexts where one `static mut` item is initialized from another (`static mut BAR = FOO`).
- **WHY:** If `static mut FOO: &'static mut i32 = &mut 42` contains an unnamed inner allocation and `static mut BAR: &'static mut i32 = FOO` reuses it, LLVM duplicates the inner mutable allocation instead of aliasing the single target; nested static allocations must carry names relative to their original static item so LLVM neither duplicates nor deduplicates them.
- **PROOF:** rust-lang/rust#57349 and #79738 (LLVM duplication of inner `&mut i32` across `static mut FOO` and `static mut BAR`) ([source](https://github.com/rust-lang/rust/issues/57349))

### `COMP-178` — ffi_and_abi_soundness (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** DO NOT pass a `VaList` produced under one calling convention (such as `sysv64` on Linux) into an `extern` function expecting a different ABI like `extern "win64"`.
- **WHEN:** Forwarding `VaList` values across `extern` functions with explicit platform calling conventions in C-variadic FFI code.
- **WHY:** Each calling convention defines its own incompatible `VaList` memory layout and register-save-area offsets; passing a Linux `sysv64` `VaList` to an `extern "win64"` signature silently mismatches the underlying ABI representation and corrupts variadic argument extraction.
- **PROOF:** rust-lang/rust#44930 (unresolved cross-ABI `VaList` issue passing Linux `sysv64` `VaList` into `extern "win64"` `fn foo(_: VaList)`) ([source](https://github.com/rust-lang/rust/issues/44930))

### `COMP-179` — ffi_and_abi_soundness (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** NEVER allow a `VaList` created inside a C-variadic function to carry an unanchored lifetime that lets it outlive its originating function invocation.
- **WHEN:** Type-checking and lifetime-lowering `VaList<'_>` parameters or locals in C-compatible variadic functions.
- **WHY:** A `VaList` references stack slots and caller-argument save areas tied to the active variadic call frame; if the compiler fails to synthesize an internal lifetime bounding `VaList<'_>` to that function call, the `VaList` can escape via return values or closures and cause dangling stack-frame UB.
- **PROOF:** rust-lang/rust#44930 (RFC 2137 requirement that the compiler internally determine `VaList<'_>` lifetime so it cannot outlive its creating variadic function) ([source](https://github.com/rust-lang/rust/issues/44930))

### `COMP-220` — runtime_io_buffer_overflow (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** DO NOT pass untrusted or near-SIZE_MAX USize counts directly to IO.FS.Handle.read in Lean 4
- **WHEN:** When reading from an IO.FS.Handle in Lean 4 with a USize byte count close to USize.size - 1 (e.g., (0 : USize) - 1 on 64-bit).
- **WHY:** An integer overflow in the C runtime function lean_io_prim_handle_read computes a tiny heap allocation while forwarding the original huge count to fread, triggering a heap buffer overflow and crashing the process with bad address (error code 14).
- **PROOF:** leanprover/lean4#13388: Calling 'h.read ((0 : USize) - 1)' on Lean 4.31.0-nightly-2026-04-13 triggers Valgrind memcheck errors and crashes with 'uncaught exception: bad address (error code: 14)'. ([source](https://github.com/leanprover/lean4/issues/13388))

### `COMP-237` — cpp_relaxed_atomics_ub_speculation (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:lean4_math`)
- **DON'T:** NEVER index an array or trigger potential undefined behavior using an unvalidated memory_order_relaxed load alongside concurrent atomic writes.
- **WHEN:** When a memory_order_relaxed load is used as an array index, pointer offset, or branch condition before verifying it is within valid bounds.
- **WHY:** If the compiler or CPU speculates an invalid out-of-bounds value for the relaxed load, the resulting out-of-bounds access triggers C++ undefined behavior, which formally allows corrupting the partner atomic variable with the speculated value and confirming r1 == r2 == 42 out of thin air.
- **PROOF:** Paul E. McKenney and Hans Boehm (CppCon 2020, 'A Relaxed Guide to memory_order_relaxed') demonstrate that an unchecked relaxed load r1 used in a[r1] = 42 can speculatively trigger an out-of-bounds UB write that populates y = 42 even when no valid store of 42 exists in the program. ([source](https://www.youtube.com/watch?v=cWkUqK71DZ0))

### `COMP-272` — proof_assistant_kernel_tcb (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:lean4_math`)
- **DON'T:** NEVER assume a proof assistant kernel is immune to higher-order fixpoint non-termination without pinning patched kernel versions and auditing axioms.
- **WHEN:** Certifying cryptographic libraries such as Fiat-Crypto or CompCert inside Rocq/Coq proof pipelines.
- **WHY:** Guard-checker omissions on fixpoints passing themselves as higher-order arguments allow non-terminating terms that inhabit `False`, letting sabotaged code pass verification.
- **PROOF:** CVE-2026-72705 (fixed in Rocq 9.2.0) allowed constructing a type definitionally equal to its own negation via higher-order fixpoint self-application, proving `False` and impacting Fiat-Crypto pipelines. ([source](https://nvd.nist.gov/vuln/detail/CVE-2026-72705))

### `COMP-273` — reflection_metaprogramming_soundness (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:lean4_math`)
- **DON'T:** DO NOT expose unverified reflection or tactic metaprogramming round-trips inside the trusted proof-checking boundary of cryptographic verifiers.
- **WHEN:** Using F* tactics or reflection APIs to synthesize or validate HACL* or EverCrypt correctness proofs.
- **WHY:** Serialization mismatches between internal ASTs and reflected inductive signatures let metaprograms assert false invariants and derive `False` without custom axioms.
- **PROOF:** FStarLang/FStar Issue #4480 ("`inspect_pack_sigelt` is false for *every* Sg_Inductive: the reflection API proves `False`") demonstrated proof forgery via reflection round-trip inconsistency. ([source](https://github.com/FStarLang/FStar/issues/4480))

### `COMP-276` — rust_abi_memory_layout (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** NEVER use bare #[repr(packed)] when unsafe code, transmutes, or zero-copy derives assume declaration field order; require #[repr(C, packed)].
- **WHEN:** Defining packed Rust structs accessed via raw pointers, byte slices, or zero-copy serialization macros.
- **WHY:** Rust's #[repr(packed)] only eliminates inter-field padding and does not guarantee declaration field order; compiler versions starting with rustc 1.80.0-beta reorder #[repr(packed)] fields, causing illegal memory accesses and type confusion.
- **PROOF:** RUSTSEC-2024-0346 (GHSA-74r5-g7vc-j2v2) in zerovec-derive referencing rust-lang/rust#125360 ([source](https://github.com/rustsec/advisory-db/blob/main/crates/zerovec-derive/RUSTSEC-2024-0346.md))

### `COMP-277` — jit_metering_optimizations (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** NEVER allow Loop-Invariant Code Motion (LICM) or loop optimizations to hoist or reorder metered operations independently of fuel checks.
- **WHEN:** Compiling sandboxed guest code with compiler-inserted fuel or instruction-count metering.
- **WHY:** When LICM moves work or alters loop structure across fuel-accounting boundaries, actual execution time can become superlinear in consumed fuel, breaking bounded-execution guarantees and enabling CPU DoS within small fuel budgets.
- **PROOF:** RUSTSEC-2026-0638 (GHSA-pv4f-cfmc-gph7) in wasmtime ([source](https://github.com/rustsec/advisory-db/blob/main/crates/wasmtime/RUSTSEC-2026-0638.md))

### `COMP-279` — baseline_jit_calling_convention (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** NEVER emit baseline JIT sequences for multi-operand bulk table operations (table.copy, table.fill, table.init) without verifying exact stack-pointer restoration across every exit path.
- **WHEN:** Lowering bulk table instructions via helper calls or inline stack arguments in a single-pass JIT compiler.
- **WHY:** If the emitted code desynchronizes the native stack pointer across argument pushes or helper returns, subsequent guest frames read and write wrong stack offsets, allowing the guest to corrupt host memory.
- **PROOF:** RUSTSEC-2026-0692 (GHSA-pjcp-54pf-p75p) in wasmtime Winch ([source](https://github.com/rustsec/advisory-db/blob/main/crates/wasmtime/RUSTSEC-2026-0692.md))

### `COMP-280` — gc_compiled_code_caching (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** NEVER keep a cached GC heap base pointer live in registers or stack slots across operations that can resize or relocate the GC heap.
- **WHEN:** Generating JIT/AOT code that caches VMContext or GC heap base pointers across allocations or safepoints.
- **WHY:** When a GC cycle or heap growth reallocates the backing region, any compiled code continuing to dereference a stale cached base pointer accesses unmapped or reallocated memory, allowing a guest to abort the host.
- **PROOF:** RUSTSEC-2026-0568 (GHSA-43j2-gcp4-m22g) in wasmtime ([source](https://github.com/rustsec/advisory-db/blob/main/crates/wasmtime/RUSTSEC-2026-0568.md))

### `COMP-281` — register_allocation_frame_layout (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** NEVER encode stack spill-slot offsets in fixed-width narrow integers without overflow checks or large-frame lowering fallback.
- **WHEN:** Computing stack frame offsets for register-allocator spill slots in JIT/AOT compiler backends.
- **WHY:** Functions with very large stack frames cause spill-slot byte offsets to wrap around integer bounds, aliasing distinct spill slots or pointing outside the frame and causing silent memory corruption and arbitrary code execution.
- **PROOF:** RUSTSEC-2026-0634 (CVE-2026-147383, GHSA-grwg-pjfq-cww7) in wasmtime Cranelift ([source](https://github.com/rustsec/advisory-db/blob/main/crates/wasmtime/RUSTSEC-2026-0634.md))

### `COMP-282` — cross_engine_type_isolation (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** NEVER allow host-created GC struct types with supertypes to be shared or matched across separate compiler or runtime engine instances without engine-scoped identity checks.
- **WHEN:** Supporting host-defined nominal or structural subtyped GC types in runtimes with multiple independent Engine registries.
- **WHY:** Type indices or canonical type IDs generated in one engine can collide or misalign with another engine's subtype hierarchy, leading to cross-engine type confusion when passing host-created typed values across stores.
- **PROOF:** RUSTSEC-2026-0423 (CVE-2026-126409, GHSA-qw58-7h65-crq2) in wasmtime ([source](https://github.com/rustsec/advisory-db/blob/main/crates/wasmtime/RUSTSEC-2026-0423.md))

### `COMP-284` — ffi_integer_overflow (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** NEVER validate an FFI buffer's total length by summing an untrusted element-size array with unchecked addition or `.sum()` in Rust.
- **WHEN:** Passing a flat data buffer alongside an array of element lengths into a C FFI function that accepts no explicit buffer-length parameter.
- **WHY:** Rust release builds disable integer overflow checks, so adversarial sample sizes summing to 2^64 + buffer.len() wrap around modulo 2^64, pass the equality check against buffer.len(), and cause the C library to read past the end of the Rust slice.
- **PROOF:** RUSTSEC-2026-0401 (zstd-rs commit 781ea454 / PR #384) in zstd_safe::train_from_buffer wrapping ZDICT_trainFromBuffer. ([source](https://github.com/rustsec/advisory-db/blob/main/crates/zstd-safe/RUSTSEC-2026-0401.md))

### `COMP-285` — ffi_uninitialized_memory (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** NEVER commit an FFI output cursor or extend a Rust Vec via `set_len` using a C routine's reported written-position before checking the call's error status.
- **WHEN:** Wrapping streaming C decoders or encoders that update an out-buffer `pos` field alongside returning an error code.
- **WHY:** On error paths—such as a 5-byte corrupt zstd legacy frame—the C library can set `output.pos` to full buffer capacity without writing any bytes, causing `Vec::set_len(pos)` to mark up to 32 KiB of stale heap memory as initialized and leak it to safe code.
- **PROOF:** RUSTSEC-2026-0403 (zstd-rs commit 006e1d1a / PR #384) in zstd_safe::DCtx::decompress_stream on legacy v0.4-v0.7 frames. ([source](https://github.com/rustsec/advisory-db/blob/main/crates/zstd-safe/RUSTSEC-2026-0403.md))

### `COMP-286` — ffi_concurrency_soundness (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** NEVER permit dictionary unloading, session resets, or worker-count changes on a multithreaded FFI context while an unfinished frame's background jobs may still be running.
- **WHEN:** Wrapping multithreaded C libraries (`zstdmt`) that spawn internal worker threads and only join them on context drop or next frame start.
- **WHY:** Resetting the session allows Rust to free a borrowed dictionary or resize the job table while C worker threads from an abandoned frame are still asynchronously reading them, causing cross-thread use-after-free until workers are explicitly joined.
- **PROOF:** RUSTSEC-2026-0406 (zstd-rs commit e224018a / PR #384) in zstd_safe::CCtx with `zstdmt` (`NbWorkers`). ([source](https://github.com/rustsec/advisory-db/blob/main/crates/zstd-safe/RUSTSEC-2026-0406.md))

### `COMP-289` — ffi_state_machine_uaf (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** NEVER assume a C library's one-shot API call resets or isolates context state when an unfinished stream may still be open on that context.
- **WHEN:** Allowing both streaming and one-shot FFI methods with temporarily borrowed dictionaries or buffers on the same context object.
- **WHY:** The C library leaves the open stream intact during the one-shot call and binds the one-shot call's temporary dictionary/buffer pointer into the active stream, causing subsequent streaming calls to dereference freed heap memory after the temporary borrow ends.
- **PROOF:** RUSTSEC-2026-0400 (zstd-rs commit d34502a0 / PR #384) in zstd_safe::DCtx::decompress_using_dict / CCtx. ([source](https://github.com/rustsec/advisory-db/blob/main/crates/zstd-safe/RUSTSEC-2026-0400.md))

### `COMP-291` — ffi_pointer_caching (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** NEVER expose an FFI "stable/zero-copy buffer" parameter when the safe Rust wrapper only borrows the buffer slice for a single method call.
- **WHEN:** Wrapping C stateful streaming APIs that offer optimization flags to retain input/output pointers across calls.
- **WHY:** With `StableInBuffer(true)`, the C library caches the input pointer and reads from it during later `flush_stream` or `end_stream` calls that take no input slice, causing safe Rust code that drops or reuses the slice between calls to compress freed memory.
- **PROOF:** RUSTSEC-2026-0395 (zstd-rs commit 53a8a290 / PR #384) in zstd_safe::CCtx::set_parameter(CParameter::StableInBuffer). ([source](https://github.com/rustsec/advisory-db/blob/main/crates/zstd-safe/RUSTSEC-2026-0395.md))

### `COMP-292` — llvm_codegen_tco (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** NEVER rely on implicit LLVM tail-call optimization for recursive state-machine transitions on untrusted input in Rust without an explicit `loop + match` driver.
- **WHEN:** Implementing parsers, decompressors, or VM dispatch loops in Rust using tail-recursive helper calls without guaranteed `become` TCO.
- **WHY:** LLVM can centralize function epilogue cleanup into a shared basic block (`jmp .LBB...`) that invalidates tail-call lowering into a `jmp`, allowing specially crafted inputs to trigger unbounded stack-frame growth and fatal stack-overflow crashes.
- **PROOF:** RUSTSEC-2024-0401 (GHSA-j3px-q95c-9683 / zlib-rs#248) in zlib_rs::inflate::inflate. ([source](https://github.com/rustsec/advisory-db/blob/main/crates/zlib-rs/RUSTSEC-2024-0401.md))

### `COMP-293` — abi_layout_reordering (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** NEVER assume source-declaration field order on `#[repr(packed)]` structs for unsafe zero-copy memory overlays without explicitly writing `#[repr(C, packed)]`.
- **WHEN:** Defining packed structs in Rust for transmuting or casting raw byte slices into typed views.
- **WHY:** The Rust reference does not guarantee field order for `#[repr(packed)]` alone (only alignment=1); compiler updates (Rust 1.80) actively reorder `#[repr(packed)]` fields, silently turning assumed field offsets into illegal memory accesses and UB.
- **PROOF:** RUSTSEC-2024-0347 (GHSA-xrv3-jmcp-374j / rust-lang/rust#125360) in zerovec. ([source](https://github.com/rustsec/advisory-db/blob/main/crates/zerovec/RUSTSEC-2024-0347.md))

### `COMP-301` — smt_local_search_assumptions (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:z3_smt`)
- **DON'T:** NEVER run stochastic local search (SLS) sub-solvers on asserted formulas alone without injecting active assumption literals and :named core proxies.
- **WHEN:** Implementing or integrating local search propagation (such as Z3 theory_sls::propagate) inside an SMT solver supporting check-sat-assuming or unsat cores.
- **WHY:** When local search finds a model for only the unassumed assertions (e.g., setting assumed p=false to falsify p => phi), check_finalize promotes it to l_true (sat) despite violating the active assumptions.
- **PROOF:** Z3Prover/z3#12487: theory_sls::propagate ignores m_assumptions, causing smt.sls.enable=true to return sat with p=false for (check-sat-assuming (p)) on (=> p (= (* x x) (+ 2 (* 5 y)))). ([source](https://github.com/Z3Prover/z3/issues/12487))

### `COMP-302` — smt_theory_model_construction (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:z3_smt`)
- **DON'T:** NEVER materialize finite-set or container models in mk_value() by collecting term members without preserving negative membership polarity.
- **WHEN:** Constructing candidate set or collection models from recorded membership atoms in an SMT theory solver combined with MBQI.
- **WHY:** Retaining an element whose (set.in 0 S) assignment is false and unioning it into S without its polarity produces a corrupted proto-model that slips past Boolean-only model validation and satisfies quantified MBQI checks erroneously.
- **PROOF:** Z3Prover/z3#11250: In Z3 theory_finite_set.cpp, collect_members/get_dependencies/mk_value unions excluded element 0 into S without polarity, returning sat on unsatisfiable quantified FiniteSet membership. ([source](https://github.com/Z3Prover/z3/issues/11250))

### `COMP-303` — nlsat_transcendental_refinement (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:z3_smt`)
- **DON'T:** NEVER lift a single-point transcendental evaluation into an output bound across a widened input box during NLSAT refinement.
- **WHEN:** Implementing interval or box refinement clauses for transcendental functions like atan2 in a nonlinear real arithmetic (QF_NTA) solver.
- **WHY:** Comparing a candidate model's assigned output v against f(x_0) at one point does not hold uniformly over the widened box, so asserting that point bound over the whole box prunes valid solutions and causes refutational unsoundness (unsat).
- **PROOF:** Z3Prover/z3#11033: Z3 nlsat_transcendentals.cpp atan2 refinement imposes a single-point bound over a widened box, returning false unsat on y < 1 and atan2(y, 1) > 0.5 (sat at y = 3/4). ([source](https://github.com/Z3Prover/z3/issues/11033))

### `COMP-304` — smt_bitvector_ast_validation (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:z3_smt`)
- **DON'T:** NEVER validate slice or bitvector extract ranges with only (low <= high && high < width) without enforcing (low >= 0) when indices pass through signed integers.
- **WHEN:** Parsing or constructing indexed operations (such as SMT-LIB (_ extract hi lo) or Z3_mk_extract) where unsigned 32-bit parameters are stored as signed int.
- **WHY:** Values like 4294967295 (0xFFFFFFFF) wrap to -1, pass low <= high, compute an inflated width (high - (-1) + 1), and trigger downstream segfaults in power_of_two or assertion failures in model evaluators.
- **PROOF:** Z3Prover/z3#11891: bv_decl_plugin::get_extract_size omits low >= 0, allowing ((_ extract 3 4294967295) x) to be accepted as width 5 and crash in model evaluation. ([source](https://github.com/Z3Prover/z3/issues/11891))

### `COMP-305` — smt_preprocessing_witness_reconstruction (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:z3_smt`)
- **DON'T:** NEVER abstract multiple bitvector comparator predicates sharing a variable into unconstrained Boolean proxies unless witness reconstruction enforces their joint range.
- **WHEN:** Running preprocessing passes like smt.elim_unconstrained alongside alternate solver cores (such as sat.smt=true) on boolean combinations of BV inequalities.
- **WHY:** Witness reconstruction satisfies each abstracted comparator predicate independently without checking cross-predicate consistency, emitting models (e.g., k=0 for 1 <= k < 3) that falsify the original conjunction, disjunction, or xor.
- **PROOF:** Z3Prover/z3#9463: Combining sat.smt=true with smt.elim_unconstrained produces invalid model k=#x0 for (and (bvuge k #x1) (bvult k #x3)). ([source](https://github.com/Z3Prover/z3/issues/9463))

### `COMP-308` — smt_array_lambda_theory (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:z3_smt`)
- **DON'T:** NEVER equate two array store chains whose base arrays are a lambda expression and a const array without extensional quantifier checks.
- **WHEN:** Encoding array equivalence or datatype-wrapped array equality in Z3 when identical outer stores mask distinct default/lambda base arrays.
- **WHY:** Z3 fails to propagate the base-array discrepancy past matching outer stores (e.g., store(lambda x. x, 7, 0) = store(const 3, 7, 0)), returning sat with contradictory select values at index 0 while model_validate=true stays silent.
- **PROOF:** Z3Prover/z3#11267: Z3 returns unsound sat (and passes model_validate=true) for (= (store (lambda ((x Int)) x) 7 0) (store ((as const (Array Int Int)) 3) 7 0)). ([source](https://github.com/Z3Prover/z3/issues/11267))

### `COMP-309` — smt_finiteset_cardinality (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:z3_smt`)
- **DON'T:** NEVER rely on Z3 FiniteSet set.size constraints over set.union or intersection-emptiness formulas without independent model checking and solver cross-verification.
- **WHEN:** Using Z3's FiniteSet theory with cardinality (set.size) assertions, self-unions (set.union B B), or non-default relevancy settings.
- **WHY:** FiniteSet cardinality propagation both emits invalid set.unique models that evade model_validate=true (for C U A = empty and |A| != 0) and falsely reports unsat on satisfiable self-unions like |B U B| = 4.
- **PROOF:** Z3Prover/z3#11747: Z3 FiniteSet returns bogus set.unique model for empty union with |A|!=0 (unflagged by model_validate=true) and false unsat for |B U B|=4. ([source](https://github.com/Z3Prover/z3/issues/11747))

### `COMP-312` — smt_sequence_theory (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:z3_smt`)
- **DON'T:** NEVER accept an unsat verdict on sequence formulas mixing seq.extract over concatenated elements with out-of-bounds seq.nth equalities without cross-checking another solver.
- **WHEN:** Verifying parameterized sequence properties (such as (Seq String) or nested (Seq (Seq Int))) where seq.nth may be evaluated at index 0 of empty sequences.
- **WHY:** Z3's sequence solver decomposes concatenated/extracted terms into internal seq.nth_i axioms that generate spurious unsatisfiable conflict kernels even when substituting the empty sequence trivially satisfies both sides.
- **PROOF:** Z3Prover/z3#11545: Z3 4.13.3 to 5.3.4 returns false unsat when comparing (seq.nth b 0) = (seq.nth c 0) with empty seq.extract terms (sat in cvc5). ([source](https://github.com/Z3Prover/z3/issues/11545))

### `COMP-313` — smt_datatype_array_quantifiers (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:z3_smt`)
- **DON'T:** NEVER wrap (Array U Bool) fields inside algebraic datatype constructor equalities alongside quantified finite-universe cardinality bounds in Z3's default core.
- **WHEN:** Encoding state-machine or model-checking records containing map/set arrays over bounded uninterpreted sorts (forall x: x = c).
- **WHY:** Z3's default SMT core (unlike field-flattened equalities or sat.euf=true) fails to reconcile constructor-wrapped array stores with finite sort cardinality axioms, silently returning false unsat across releases 4.8.17 to 5.4.1.
- **PROOF:** Z3Prover/z3#11927: Default Z3 core returns false unsat on datatype mkS((Array U Bool), Bool) equality under (forall ((x U)) (= x c)), whereas flattened fields return sat. ([source](https://github.com/Z3Prover/z3/issues/11927))

### `COMP-323` — trait_solver_normalization (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** NEVER permit cyclically-defined associated types in trait bounds or impls to discharge type-equality obligations without productive cycle rejection.
- **WHEN:** Resolving and normalizing associated-type projections inside `where` bounds when trait implementations can reference their own associated types recursively.
- **WHY:** Without strict cycle detection during projection normalization, a recursive associated-type definition can coinductively manufacture a witness equating two distinct types `L` and `R`, allowing safe code to coerce `L` into `R` and perform arbitrary memory transmutation.
- **PROOF:** rust-lang/rust/issues/135011 (cyclic `type ProofDef = <P::Proof<()> as TyEq>::ProofDef` with `RewriteReflRight<FakeRefl<L, R>>` normalizes `TypeIs<RHS, Is = LHS>` and achieves safe `transmute`) ([source](https://github.com/rust-lang/rust/issues/135011))

### `COMP-326` — opaque_types_unsizing (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** NEVER allow coercion or unsizing of a function item with an opaque `impl Trait` return type to `dyn Fn(...) -> ConcreteType` without constraining the hidden return type.
- **WHEN:** Type-checking trait-object coercions (`Box::new(fn_item)`) when the source function's signature contains an existential opaque return type.
- **WHY:** If `Fn` trait-goal matching fails to unify or reject mismatches between the opaque return type's hidden concrete type (`*const u8`) and the target `dyn Fn` return type (`Box<u8>`), vtable codegen pairs an incompatible callee with a caller expecting a valid `Box<u8>` and dereferences null.
- **PROOF:** rust-lang/rust/issues/98608 (`fn hi() -> impl Sized { std::ptr::null::<u8>() }` coerced to `Box<dyn Fn() -> Box<u8>>` compiles on nightly and segfaults on dereference) ([source](https://github.com/rust-lang/rust/issues/98608))

### `COMP-330` — macro_expansion_hygiene (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** NEVER rely on built-in `#[derive]` macro expansions remaining sound when user-defined attribute macros in the same attribute stack can discard or replace the item.
- **WHEN:** Ordering built-in derive macros and procedural attribute macros on ADTs whose generated code assumes closed variant exhaustiveness.
- **WHY:** Built-in derives like `PartialEq` inspect the pre-attribute AST and emit code assuming an exact variant count; if a subsequent attribute macro discards the item and another definition with the same identifier exists, the generated impl enters unreachable UB branches.
- **PROOF:** rust-lang/rust/issues/148423 (`#[derive(PartialEq)]` above `#[dep::discard]` on a 2-variant `enum Thing` expands against the discarded enum while a second 3-variant `enum Thing` takes its name, hitting UB in `discriminant_value` matching under Miri) ([source](https://github.com/rust-lang/rust/issues/148423))

### `COMP-331` — type_identity_and_hashing (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** NEVER derive runtime `TypeId` hashes from non-canonicalized higher-ranked binder syntax when the type checker treats mutually subtyping types as identical.
- **WHEN:** Implementing `TypeId` generation and `Any::downcast` soundness invariants for types containing higher-ranked lifetime binders (`for<'a>`).
- **WHY:** Type equality via mutual subtyping ignores redundant or merged lifetime binders, whereas hashing unnormalized binder syntax assigns distinct `TypeId`s to interchangeable types, violating `Any::downcast` guarantees after valid coercions.
- **PROOF:** rust-lang/rust/issues/97156 (`for<'a> fn(&'a (), &'a ())` and `for<'a, 'b> fn(&'a (), &'b ())` are mutually subtypes and interchangeable in `Foo<T>`, yet yield different `TypeId::of::<T>()` values and trigger `unreachable_unchecked` UB on `downcast_ref`) ([source](https://github.com/rust-lang/rust/issues/97156))

### `COMP-332` — closures_and_lifetimes (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** NEVER mark a closure, `FnDef`, or future type `'static` solely from its captured environment without checking lifetimes in its return or associated signature types.
- **WHEN:** Computing outlives bounds (`'static`) for callable or generator types whose signatures project non-captured lifetimes as associated types.
- **WHY:** A trait impl mapping `F: Fn() -> R` to `type Associated = R` lets `F: 'static` prove `F::Associated: 'static`; if `F` is `'static` despite returning `&'a str`, the type system launders a short-lived `'a` reference into `'static` and causes use-after-free.
- **PROOF:** rust-lang/rust/issues/84366 (zero-capture closure `|| -> &'a str { "" }` satisfies `T: 'static`, allowing `impl<R, F: Fn() -> R> Trait for F` to infer `T::Associated: 'static` for `&'a str` and print dangling stack memory) ([source](https://github.com/rust-lang/rust/issues/84366))

### `COMP-333` — trait_coherence (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** NEVER check trait-object coherence only against direct `impl Trait for dyn Trait` definitions while ignoring blanket `impl<T: ?Sized> Trait for T` implementations.
- **WHEN:** Validating coherence between compiler-synthesized trait-object implementations and user-written blanket trait implementations over `?Sized` types.
- **WHY:** Because `dyn Trait` is `?Sized`, a blanket `impl<T: ?Sized> Trait for T` overlaps with the builtin object impl; if trait selection prefers the builtin candidate while coherence misses the blanket impl, conflicting associated-type projections yield arbitrary safe `transmute`.
- **PROOF:** rust-lang/rust/issues/57893 (blanket `impl<T: ?Sized, U> Object<U> for T { type Output = U; }` overlaps with the builtin `dyn Object<U, Output = T>` candidate and permits safe `transmute<T, U>`) ([source](https://github.com/rust-lang/rust/issues/57893))

### `COMP-334` — borrow_checker_mir (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** NEVER treat `ConstantIndex` and dynamic `Index` projections on the same aggregate as disjoint paths during borrow-checker move and alias analysis.
- **WHEN:** Checking partial-move conflicts and subpath aliasing across MIR `PlaceElem::ConstantIndex` and `PlaceElem::Index` projections.
- **WHY:** Treating `ConstantIndex{0}` and runtime `Index(_6)` as non-overlapping siblings misses that the runtime index can evaluate to `0`, letting an index expression move and drop the backing array while a mutable reference to `arr[0][idx]` survives.
- **PROOF:** rust-lang/rust/issues/160525 (`&mut arr[0][{ let [row] = arr; drop(row); 0 }]` compiles despite moving `arr` inside the index expression, causing use-after-free of `arr`'s dead stack slot under Miri) ([source](https://github.com/rust-lang/rust/issues/160525))

### `COMP-336` — abi_and_target_features (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** NEVER link crates or precompiled standard libraries compiled with mismatched `-C target-feature` or `-C target-cpu` flags across a feature-sensitive `"Rust"` ABI without ABI isolation.
- **WHEN:** Using `RUSTFLAGS="-C target-cpu=native"` or per-crate `-C target-feature` when precompiled crates such as `libstd` remain compiled with baseline features.
- **WHY:** Target features like `sse` alter the calling convention (for example passing `f32` in XMM vs x87 registers) of the `"Rust"` ABI, so safe cross-crate calls between differently-featured compilation units corrupt arguments and invoke ABI mismatch UB.
- **PROOF:** rust-lang/rust/issues/64609 (compiling crate A without SSE and crate B with `-C target-feature=+sse` causes safe `A::foo(42.0)` calls to mismatch x87 vs XMM registers and trigger call-ABI UB) ([source](https://github.com/rust-lang/rust/issues/64609))

### `COMP-337` — ffi_codegen_and_llvm_ir (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** NEVER emit external FFI function declarations from separate modules into a shared global LLVM symbol namespace where one declaration's attributes overwrite another's.
- **WHEN:** Lowering multiple `extern` declarations of the same C symbol name with differing Rust return/parameter types into LLVM IR.
- **WHY:** Because LLVM keys declarations in a module-global namespace by symbol name, a second ill-typed FFI signature—even if never called—mutates or replaces attributes like `nonnull` on the shared declaration, silently deleting null checks in unrelated valid callers.
- **PROOF:** rust-lang/rust/issues/46188 (an uncalled `bad::malloc(usize) -> &'static mut ()` declaration overwrites LLVM's global `malloc` symbol with `nonnull`, causing `good::foo`'s `if p.is_null()` check to miscompile and print `p is not null and 0x0`) ([source](https://github.com/rust-lang/rust/issues/46188))

### `COMP-338` — unsafe_abstractions_and_traits (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** NEVER invoke an untrusted safe trait method like `Borrow::borrow()` twice (first to compute allocation length and again to copy data) when initializing a string or buffer.
- **WHEN:** Writing `unsafe` buffer-allocation and initialization code generic over safe traits such as `Borrow`, `AsRef`, or `Iterator` that lack purity guarantees.
- **WHY:** Safe implementations of `Borrow::borrow()` can use interior mutability to return a longer `&str` during the sizing pass and a shorter `&str` during the copy pass, leaving the tail of the buffer uninitialized when `set_len` commits the first length.
- **PROOF:** rust-lang/rust/issues/80335 (`[Borrow<str>]::join` via `join_generic_copy` called `.borrow()` once for length calculation and a second time inside `spezialize_for_lengths` before `set_len`, creating non-UTF-8 strings with uninitialized bytes in safe Rust) ([source](https://github.com/rust-lang/rust/issues/80335))

### `COMP-339` — dependent_type_kernel_soundness (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:lean4_math`)
- **DON'T:** NEVER accept Expr.proj nodes in a dependent type checker's kernel without verifying that the projected expression's inferred type head matches the projection's declared structure name.
- **WHEN:** Type-checking or reducing structural projection expressions (mkProj) submitted through checked kernel declaration APIs.
- **WHY:** Accepting mismatched structure names lets an attacker reinterpret fields of an arbitrary inductive value at an unrelated structure's field layout and type, forging inhabitants of empty or contradictory types and deriving False with zero axioms.
- **PROOF:** leanprover/lean4#14576: Kernel accepts wrong-structure projections, allowing an axiom-free proof of False via addDecl and mkProj ``C 0 (mkProj ``C 0 w) on w : W. ([source](https://github.com/leanprover/lean4/issues/14576))

### `COMP-340` — kernel_expression_hashing (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:lean4_math`)
- **DON'T:** NEVER allow expression equality checks, deduplication, or kernel caches to treat matching (hash, approxDepth) pairs as structural equivalence without full structural verification.
- **WHEN:** Comparing, memoizing, or normalizing syntax/AST Expr nodes in a proof kernel or elaborator cache.
- **WHY:** Fixed-width hashes and shallow depth tags are non-injective, so crafted padding terms (e.g., dummy lambda-nat applications) can force Bool.false and Bool.true to collide and bypass equality or cache invariants, enabling soundness exploits.
- **PROOF:** leanprover/lean4#14576: Repro constructs pad (mkConst ``Bool.false) 78670 and pad (mkConst ``Bool.true) 24083 with colliding f.hash == t.hash && f.approxDepth == t.approxDepth to derive False without axioms. ([source](https://github.com/leanprover/lean4/issues/14576))

### `COMP-341` — kernel_elaborator_trust_boundary (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:lean4_math`)
- **DON'T:** NEVER let a proof-checking kernel infer inductive properties like large elimination, rule-K, projections, or eta via implicit heuristics independently of the elaborator.
- **WHEN:** Designing the interface between a dependent type elaborator and its trusted checking kernel for inductive declarations.
- **WHY:** When both elaborator and kernel run separate heuristics or per-instantiation feature checks, slight corner-case discrepancies between code paths create unsoundness holes and complicate formal verification of the kernel.
- **PROOF:** leanprover/lean4#14977: Meta issue: Lean Kernel Logic renovation notes summer soundness bugs from kernel inference/heuristics diverging across code paths and mandates explicit elaborator-to-kernel feature flags. ([source](https://github.com/leanprover/lean4/issues/14977))

### `COMP-342` — proof_irrelevance_and_conversion (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:lean4_math`)
- **DON'T:** NEVER invoke whnf or definitional reduction on terms known to be proofs during kernel type checking or conversion.
- **WHEN:** Implementing definitional equality conversion and weak-head normal form reduction inside a proof-irrelevant dependent type kernel.
- **WHY:** Reducing proof terms during type checking leaks proof bodies into conversion, breaks modular compilation when proofs are omitted from module interfaces, and introduces unnecessary non-termination or kernel divergence vectors.
- **PROOF:** leanprover/lean4#14977: Meta issue: Lean Kernel Logic renovation requires that whnf only be called on non-proof terms so proofs never have to be reduced and modules can safely omit proofs. ([source](https://github.com/leanprover/lean4/issues/14977))

### `COMP-343` — definitional_equality_transitivity (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:lean4_math`)
- **DON'T:** NEVER omit eta-expansion in conversion for partial constructor/recursor applications, subsingleton recursor majors, or Pi types with unit-like codomains and proof-irrelevant structures.
- **WHEN:** Implementing structural eta-equality and recursor reduction inside a kernel conversion checker.
- **WHY:** Missing eta rules on partial applications, subsingleton majors, or unit-like Pi codomains make definitional equality non-transitive, causing terms equal via an intermediate eta-expanded form to fail direct conversion checks.
- **PROOF:** leanprover/lean4#14977: Meta issue: Lean Kernel Logic renovation (#15371, #15372, #15373, #15374) fixes eta-conversion gaps on unit-like Pi codomains, proof-irrelevant structures, subsingleton majors, and partial applications. ([source](https://github.com/leanprover/lean4/issues/14977))

### `COMP-353` — termination_and_logical_consistency (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:lean4_math`)
- **DON'T:** NEVER compile partial or non-terminating recursive functions into axiom-free opaque kernel definitions without enforcing an Inhabited witness on the return type.
- **WHEN:** Adding pre-definition elaboration strategies for non-terminating, monadic, or tail-recursive functions in a consistent dependent type theory.
- **WHY:** Making a non-terminating function opaque without an Inhabited witness would allow defining an element of an empty type like False or Empty without any explicit axiom, rendering the logic inconsistent.
- **PROOF:** leanprover/lean4#2812: RFC: Extensible pre-definition-elaboration notes partial definitions avoid axioms by becoming opaque, which strictly requires the result type to be Inhabited. ([source](https://github.com/leanprover/lean4/issues/2812))

### `COMP-359` — jit_compiler_codegen (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** NEVER emit register spills inside an inline codegen loop body instead of hoisting them to the pre-loop prologue when lowering bulk table or memory instructions.
- **WHEN:** Compiling loop-lowered instructions (e.g., Wasm table.copy, table.fill, table.init) in a single-pass baseline JIT that tracks stack-pointer offsets statically.
- **WHY:** Executing the spill on every iteration shifts the native stack pointer by N-1 extra slots for any count != 1, desynchronizing subsequent stack slot reads and writes and letting guest code corrupt saved frame pointers and return addresses in the epilogue.
- **PROOF:** bytecodealliance/wasmtime GHSA-pjcp-54pf-p75p ([source](https://github.com/bytecodealliance/wasmtime/security/advisories/GHSA-pjcp-54pf-p75p))

### `COMP-362` — concurrent_gc_stack_walking (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** NEVER trigger or run garbage collection on a different OS thread using a Store or Caller moved out of an active sync host call when stack activation roots live in thread-local storage.
- **WHEN:** A synchronous host function transfers its Caller or Store handle to a worker thread while guest Wasm frames remain suspended on the originating thread's native stack.
- **WHY:** Thread-local activation lists on the new thread omit the suspended Wasm frames on the original thread, causing GC to collect live externrefs or objects still held on that stack and leaving dangling references upon return.
- **PROOF:** bytecodealliance/wasmtime GHSA-2fwf-9c8x-wc25 ([source](https://github.com/bytecodealliance/wasmtime/security/advisories/GHSA-2fwf-9c8x-wc25))

### `COMP-364` — alias_analysis (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** NEVER mark recursive alias-analysis queries as definitive in the cache when their evaluation depended on an optimistic NoAlias cycle-breaking assumption.
- **WHEN:** Evaluating def-use cycles (such as cross-iteration loop alias queries in BasicAA) before SLP vectorization or load/store widening.
- **WHY:** A dependent node whose recursion hit an unverified NoAlias assumption gets committed as definitive once its own edges finish, allowing SLP vectorization to merge overlapping memory accesses into wider vector loads and stores.
- **PROOF:** LLVM Issue #98978: BasicAliasAnalysis.cpp initializes cycle-breaking entries with optimistic NoAlias and promotes dependent query %7 to definitive while relying on assumption-based %3, causing slp-vectorizer to merge overlapping 8-byte accesses into 16-byte vector ops. ([source](https://github.com/llvm/llvm-project/issues/98978))

### `COMP-365` — riscv_vector_codegen (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** NEVER emit RISC-V Vector vsetvl or vsetivli with fractional LMUL=1/8 (mf8) on zve32* embedded targets where ELEN=32.
- **WHEN:** Selecting vector register multipliers for 8-bit element operations on embedded RVV targets such as rv32gcv_zve32x.
- **WHY:** When VLEN=ELEN=32, LMUL=1/8 provides only 4 bits of storage (< SEW_MIN=8) and violates LMUL >= SEW_MIN/ELEN; compliant implementations set vill, crashing all subsequent vector instructions.
- **PROOF:** LLVM Issue #92772: Compiling with `-march=rv32gcv_zve32x -O3` emits `vsetivli zero, 2, e8, mf8, ta, ma`, which sets `vill` in Spike (`vsew > min(vflmul, 1.0f) * ELEN`) per RVV 1.0 Section 3.4.2. ([source](https://github.com/llvm/llvm-project/issues/92772))

### `COMP-366` — abi_inlining (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** NEVER inline a callee into a caller with different ABI-affecting target features (e.g., +avx) without preserving the original call-site ABI classification.
- **WHEN:** Applying alwaysinline or cross-function inlining between functions compiled with heterogeneous target-features attributes.
- **WHY:** Lowering of an LLVM call instruction inspects the enclosing caller's target features, so relocating a call into a caller with +avx silently changes register-vs-stack argument passing for wide vectors and mismatches the callee's ABI.
- **PROOF:** LLVM Issue #70563: Inlining `alwaysinline` callee `@no_target_feature_intermediate` into `+avx` caller `@with_target_feature` moves the `<8 x float>` call into an AVX context, switching the call site from no-avx ABI to AVX ABI and breaking the callee contract. ([source](https://github.com/llvm/llvm-project/issues/70563))

### `COMP-370` — x86_64_variadic_abi (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** NEVER let frontend ABI classification and backend calling-convention rules disagree on whether a named wide vector in a variadic call uses registers or stack.
- **WHEN:** Compiling variadic x86-64 functions with -mavx that take a named <=256-bit vector parameter before variadic arguments.
- **WHY:** Frontend and backend diverge on register accounting (%al=6 vs 7 SSE registers), causing the caller to pass the vararg in memory while the callee's va_arg reads uninitialized register-save slots at every optimization level.
- **PROOF:** LLVM Issue #241282: Under `-mavx`, Clang's `X86_64ABIInfo` counts a named 256-bit vector in a variadic function as one SSE register and spills a `_Complex double` vararg to memory, while `CC_X86_64_C` (`CCIfNotVarArg`) puts the vector on the stack, causing `va_arg` to read stale `xmm6`/`xmm7` save slots. ([source](https://github.com/llvm/llvm-project/issues/241282))

### `COMP-373` — cpp_memory_model_forward_progress (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** NEVER classify a loop whose only side effect is std::atomic_thread_fence as lacking forward progress or compile it to unreachable.
- **WHEN:** Running loop deletion or forward-progress UB optimizations at -O3 on loops containing memory fences.
- **WHY:** Under the C++ forward-progress rules, atomic operations—including std::atomic_thread_fence—constitute valid forward progress, so an infinite loop executing a fence is legal and deleting it as unreachable breaks standard conformance.
- **PROOF:** LLVM Issue #96702: Compiling `while (b) { std::atomic_thread_fence(std::memory_order_seq_cst); }` with `clang -O3` eliminates the loop into `unreachable`. ([source](https://github.com/llvm/llvm-project/issues/96702))

### `COMP-374` — x86_simd_lowering (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** NEVER lower upper-half vector lane extractions or zero-extensions to AMD SSE4A EXTRQ when any extracted field bit offset exceeds 63.
- **WHEN:** Lowering vector zext or upper-half lane shuffles on x86 targets with +sse4a and without SSE4.1 (such as barcelona or btver1).
- **WHY:** The SSE4A EXTRQ instruction only extracts from the low 64 bits of an XMM register and masks the bit index to 6 bits, so bit offsets 64 and 80 silently wrap to 0 and 16 and read the lower half.
- **PROOF:** LLVM Issue #255955: `lowerShuffleAsSpecificExtension` emits `extrq $64, $16` and `extrq $80, $16` for upper-half `<8 x i16>` lanes under `-march=barcelona -O2`, duplicating elements 0..3 instead of 4..7 and miscomputing a sum loop as 12 instead of 28. ([source](https://github.com/llvm/llvm-project/issues/255955))

### `COMP-376` — vector_legalization (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:z3_smt`)
- **DON'T:** NEVER widen non-power-of-2 vector reductions (e.g., 3/5/7/9 lanes) for demanded-sign-bit folding without ensuring padding lanes hold the reduction's identity element.
- **WHEN:** Legalizing and optimizing demanded-bits vector reductions on non-power-of-2 vector widths in the backend.
- **WHY:** When demanded-sign-bit analysis lowers a umax reduction into an any-lane-sign-bit check over a power-of-2 widened vector, non-neutral or uninitialized padding lanes flip the aggregate sign bit and corrupt active lanes.
- **PROOF:** LLVM Issue #244753: `lshr (xor V, splat(vector.reduce.umax A)), 63` on `<9 x i64>` (and 3/5/7 lanes) miscompiles at `-O1` and above, returning `0` instead of `1` in lane 8 because widened padding lanes are non-neutral. ([source](https://github.com/llvm/llvm-project/issues/244753))

### `COMP-378` — ir_alloca_sinking (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** NEVER sink a static entry-block alloca into a conditionally executed or loop-nested select-conversion block.
- **WHEN:** Running SelectOptimize or branch-sinking passes on an entry-block alloca referenced by a select instruction inside a loop.
- **WHY:** Sinking an entry-block alloca into a loop block converts a single static frame slot into a dynamic stack allocation per iteration, yielding fresh uninitialized storage on each pass and causing unbounded stack growth.
- **PROOF:** LLVM Issue #248694: `select-optimize` sinks a single-use entry-block `alloca` into `select.true.sink` inside a loop on AArch64 (`llc -O3`), losing prior iterations' stores and growing the stack on every iteration. ([source](https://github.com/llvm/llvm-project/issues/248694))

### `COMP-379` — aarch64_windows_abi (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** NEVER omit copying the x1 sret pointer into x0 before returning from a Windows AArch64 MSVC-ABI non-static member function returning a >16-byte struct.
- **WHEN:** Lowering sret aggregate return values (>16 bytes) for C++ non-static member functions under aarch64-pc-windows-msvc.
- **WHY:** Unlike free functions, Windows ARM64 member functions pass `this` in x0 and the sret pointer in x1 while still obligating the callee to return the sret pointer in x0; omitting `mov x0, x1` breaks ABI compatibility with MSVC callers.
- **PROOF:** LLVM Issue #225060: Targeting `aarch64-pc-windows-msvc` with `clang-cl`, `Big Holder::make() const` fails to copy `x1` (sret) into `x0` before returning, crashing callers compiled with MSVC. ([source](https://github.com/llvm/llvm-project/issues/225060))

### `COMP-380` — wasm_reference_types (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** NEVER constant-fold a const local of an opaque WebAssembly target("wasm.funcref") type into a ptrtoint constant expression.
- **WHEN:** Folding constant local initializers of opaque target("wasm.funcref") reference types in Clang IRGen on wasm32.
- **WHY:** Bypassing `@llvm.wasm.ptr.to_funcref` with a `ptrtoint` constant leaves the Wasm backend unable to materialize a `funcref` local, feeding an uninitialized `i32` into `table.set` and failing module validation.
- **PROOF:** LLVM Issue #223672: Compiling `const Fn t = (Fn)f;` (`__funcref`) at `-O0` for `wasm32 -mreference-types` emits `ptrtoint (ptr @_Z1fv to target("wasm.funcref"))`, causing the backend to pass an uninitialized `i32` local to `table.set` and fail V8 Wasm validation. ([source](https://github.com/llvm/llvm-project/issues/223672))

### `COMP-382` — ms_abi_inline_asm (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** NEVER ignore sub-register aliasing between wider vector registers (YMM6-YMM15) and callee-saved XMM6-XMM15 in MS-ABI inline assembly when AVX flags are disabled.
- **WHEN:** Tracking clobbers in Intel-style inline assembly blocks inside MS-ABI functions when -mavx/-mavx2 is not passed.
- **WHY:** In MS-ABI, XMM6-XMM15 are callee-saved, and YMM6 aliases XMM6; failing to record YMM6 clobbers as XMM6 clobbers without -mavx2 skips prologue/epilogue spills and silently corrupts caller XMM state.
- **PROOF:** LLVM Issue #50566: Compiling `VPXOR YMM6, YMM6, YMM6` inside `__asm` in an MS-ABI function with `clang-cl /O2` (or `-fasm-blocks` without `-mavx2`) omits the `XMM6` spill/reload and clobbers the caller's `XMM6`. ([source](https://github.com/llvm/llvm-project/issues/50566))

### `COMP-386` — floating_point_compiler_passes (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:python_math_sim`)
- **DON'T:** NEVER compile compensated summation loops (e.g., Kahan summation) under associative-math compiler flags that treat floating-point addition as algebraic.
- **WHEN:** When building numerical kernels, Monte Carlo accumulators, or dot products that rely on error-free compensation variables C = (T - S) - Y.
- **WHY:** An algebraic optimizer assuming associativity simplifies C = [(S + Y) - S] - Y to identically 0 and eliminates the compensation term, silently reverting error scaling from 2ε per term back to O(nε) catastrophic drift.
- **PROOF:** Goldberg (1991, ACM Computing Surveys, Theorem 8 "Kahan Summation Formula"): Kahan summation perturbs each summand by at most 2ε versus nε for naive summation, but an optimizer assuming real-number algebra reduces C = [(S + Y) - S] - Y = 0, destroying the compensation completely. ([source](https://docs.oracle.com/cd/E19957-01/806-3568/ncg_goldberg.html))

### `COMP-388` — ieee754_performance_scaling (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:python_math_sim`)
- **DON'T:** NEVER feed unscaled dimensional quantities near the floating-point underflow threshold into IEEE-754 hot loops with subnormals enabled.
- **WHEN:** When executing physics, Monte Carlo, or iterative optimization loops in raw physical units whose magnitudes decay into the subnormal range.
- **WHY:** Subnormal representations drop the implicit leading significand bit and trigger microcode or software-assist traps on many FPU pipelines, degrading throughput by up to two orders of magnitude until inputs are nondimensionalized near O(1).
- **PROOF:** Lafage (2020, arXiv:2012.02492v1, Section 2 & Section 4.2): reports that handling subnormal (denormal) IEEE-754 numbers can slow down computation by as much as 100x, advocating nondimensionalization to keep values O(1) where representable float density is highest. ([source](https://arxiv.org/html/2012.02492v1))

### `COMP-389` — ieee754_intermediate_precision (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:python_math_sim`)
- **DON'T:** DO NOT evaluate intermediate floating-point expressions in the narrowest precision of their inputs and outputs ("barely more precise than the data").
- **WHEN:** When implementing transcendental, geometric, or financial formulas (e.g., (x-1)/(exp(x-1)-1) or Heron's triangle area) in strict all-float arithmetic like Java.
- **WHY:** Even well-conditioned expressions lose up to half their significand bits via intermediate cancellation or ill-ordered subtractions when temporaries are rounded to 24-bit float, whereas evaluating intermediates in double preserves full float accuracy.
- **PROOF:** Kahan & Darcy (1998/2004, JAVAhurt.pdf, pp. 26-28 & 31-43): evaluating Å(X) = (X-1)/(exp(X-1)-1) in 24-bit binary float near X=1 produces worst-case errors of +-2900 ≈ +-2^11.5 ULPs (losing nearly half of all 24 bits), falsifying the rule of thumb against wider intermediate evaluation. ([source](https://people.eecs.berkeley.edu/~wkahan/JAVAhurt.pdf))

### `COMP-392` — webkit_jsc_dfg_b3 (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** NEVER allow Common Subexpression Elimination or B3 bounds-check elimination to merge or drop guards across paths with distinct overflow semantics
- **WHEN:** optimizing integer arithmetic and array bounds checks across WebKit JSC DFG and B3 compiler tiers
- **WHY:** If CSE or bounds-check elimination reuses an unguarded or overflowed value from a sibling expression, speculative execution bypasses structure and bounds checks, defeating Gigacage and StructureID randomization.
- **PROOF:** Google Project Zero's JITSploitation series (Samuel Groß, CVE-2020-9802) demonstrated DFG/B3 bounds-check elimination flaws yielding full R/W primitives past Gigacage and StructureID randomization. ([source](https://projectzero.google/2020/09/jitsploitation-two.html))

### `COMP-394` — v8_map_inference (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** NEVER preserve inferred receiver Map assumptions across IR nodes lacking explicit write-effect barriers without forcing kUnreliableMaps re-validation
- **WHEN:** inferring hidden-class Maps in V8 TurboFan across operations that may invoke user callbacks or Proxies
- **WHY:** If map inference misses a write flag check or fails to mark receiver maps as kUnreliableMaps, user JS executes mid-flight and transitions the Map, causing JIT code to read/write stale offsets.
- **PROOF:** V8 security bug reports and Project Zero analyses document InferReceiverMapsUnsafe missing write-flag checks and kUnreliableMaps bypasses leading to double-vs-compressed-pointer type confusion. ([source](https://projectzero.google/2019/05/trashing-flow-of-data.html))

### `COMP-396` — v8_hidden_class_transitions (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** NEVER omit CodeDependencies for Map deprecation unless every field representation along the entire Map transition tree is strictly immutable
- **WHEN:** registering deoptimization dependencies for stable hidden classes in V8 TurboFan
- **WHY:** If a Map's field representation shifts without firing a deprecation cascade via CodeDependencies, optimized machine code continues reading stale property offsets and misinterpreting tagged vs. unboxed fields.
- **PROOF:** Chromium V8 Map deprecation analyses show CanBeDeprecated assumptions failing to fire forced deoptimization cascades across transition trees, leaving optimized code with stale field offsets. ([source](https://project-zero.issues.chromium.org/42451215))

### `COMP-397` — spidermonkey_ionmonkey (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** NEVER mark JS built-in methods such as Array.prototype.pop or sort as pure or side-effect-free when prototypes, getters, or Proxy elements can intercept them
- **WHEN:** modeling alias sets and side effects of built-in array methods in an optimizing JIT
- **WHY:** If the JIT trusts an array's pre-call element kind or shape after a built-in call that secretly invokes a prototype getter or comparator, subsequent accesses suffer type confusion.
- **PROOF:** Project Zero analyses of SpiderMonkey IonMonkey CVE-2019-11707 (Array.pop type confusion) and CVE-2019-9810 proved misclassified built-in side effects led directly to in-the-wild RCE. ([source](https://googleprojectzero.github.io/0days-in-the-wild/0day-RCAs/2019/CVE-2019-11707.html))

### `COMP-404` — dependent_and_path_types (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:lean4_math`)
- **DON'T:** NEVER allow non-pure or mutable expressions (such as method calls, conditionals, or mutable fields) as path prefixes for abstract type members or first-class module unpackings.
- **WHEN:** When designing or implementing path-dependent types, first-class modules, or abstract type members in a language with side effects or mutation.
- **WHY:** Evaluating the same non-stable type path twice can yield two different concrete types (T != T), allowing a value created under one evaluation to be stored into or read at an incompatible type under the second evaluation.
- **PROOF:** Russo's SML functor counterexample (A.y B.x across if X.b) and Vladimir Reshetnikov's Scala counterexample where B.f(B) runs x.y.v = x.y.v on a stateful def y : A switching between Int and String, causing ClassCastException (src/unstable-types.md). ([source](https://github.com/stedolan/counterexamples/blob/main/src/unstable-types.md))

### `COMP-409` — subtyping_inheritance (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:lean4_math`)
- **DON'T:** DO NOT assume that if class C implements an interface P with Self types and subclass D inherits C's implementation, then D validly implements P or is a subtype of C.
- **WHEN:** When designing OOP interfaces, traits, or protocols that support Self parameter or Self return types alongside class inheritance and subtyping.
- **WHY:** Argument Self types (like equals(x: Self)) make subclass D's method accept a narrower type than C's, breaking D <: C subtyping, while inherited return Self methods defined on C still return C instead of D, breaking P's contract on D.
- **PROOF:** The OCaml coercion rejection for class c / class d binary method equals(x : 'self) and the Swift and Rust soundness issues cited for inherited methods returning Self (src/selfishness.md). ([source](https://github.com/stedolan/counterexamples/blob/main/src/selfishness.md))

### `COMP-413` — polymorphism_mutation (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:lean4_math`)
- **DON'T:** NEVER try to fix polymorphic mutable reference unsoundness merely by banning generalization on types that visibly mention ref or mutable types; closures hide mutable state behind pure function types.
- **WHEN:** When implementing let-polymorphism or generic generalization in any language with mutable reference cells, mutable arrays, or first-class continuations (`call/cc`).
- **WHY:** A function expression like `let r = ref None in fun x -> ...` has a plain function type `'a -> 'a` with no mutable type visible in its signature, yet different polymorphic instantiations share the captured heap cell `r` (or continuation) and corrupt types across calls.
- **PROOF:** The ML closure-hidden `ref None` counterexample (`let _ = f 42 in print_string (f "hello")`) and the Standard ML of New Jersey `call/cc` polymorphic state-sharing bug cited in src/polymorphic-references.md. ([source](https://github.com/stedolan/counterexamples/blob/main/src/polymorphic-references.md))

### `COMP-414` — overloading_and_generics (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:lean4_math`)
- **DON'T:** NEVER emit erased-signature bridge methods containing downcasts without checking whether the bridge signature overrides an existing same-erasure method in a superclass.
- **WHEN:** When compiling generic interfaces with type erasure into bridge methods on a VM with virtual dispatch and method overloading.
- **WHY:** To implement Comparable<B>, the compiler generates a bridge `compareTo(Object)` that casts to B and delegates to `compareTo(B)`. If superclass A already defines `compareTo(Object)`, the bridge silently overrides A's method and intercepts direct `Object` calls with a failing cast.
- **PROOF:** Hiromasa Kido's Java counterexample (`class B extends A implements Comparable<B>`) and Kota Mizushima's Scala translation causing a cast-free ClassCastException on `new B().compareTo(new Object())` (src/overloading-polymorphism.md). ([source](https://github.com/stedolan/counterexamples/blob/main/src/overloading-polymorphism.md))

### `COMP-419` — modules_and_representation (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:lean4_math`)
- **DON'T:** DO NOT switch a composite type's runtime representation based on whether an abstract field's concrete type is revealed if doing so breaks compilation of valid abstraction clients.
- **WHEN:** When designing type-directed memory layout optimizations (such as unboxed float-only records) across module abstraction boundaries.
- **WHY:** Revealing `type t = float` triggers a specialized unboxed record representation inside `M` whose layout conflicts with `M`'s abstract signature that hides `t`, violating monotonicity so exposing more type information causes previously valid code to fail compilation.
- **PROOF:** The OCaml module `F` (`type t = float`) and `M` (`type t; type r = { foo : t }`) counterexample in src/little-knowledge.md, where deleting `= float` from F's signature makes the program compile. ([source](https://github.com/stedolan/counterexamples/blob/main/src/little-knowledge.md))

### `COMP-422` — subtyping_variance (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:lean4_math`)
- **DON'T:** DO NOT exempt constructor parameters from declaration-site variance checking in covariant classes if constructors are exposed via inner classes or covariant class-reference metatypes.
- **WHEN:** When checking declaration-site covariance (`+A`) in languages with path-dependent inner classes (Scala) or first-class covariant constructor metatypes (Hack `classname`).
- **WHY:** Upcasting `C[String]` to `C[Any]` or `classname<A<Derived>>` to `classname<A<Base>>` exposes the constructor through the supertype interface, allowing callers to pass `Int` or `Base` into code and fields expecting `String` or `Derived`.
- **PROOF:** Martin Odersky's Scala `C[+A]` `Inner(x: A)` counterexample throwing `ClassCastException: Integer cannot be cast to String`, and Derek Lam's Hack `<<__ConsistentConstruct>>` `classname<A<Base>>` crash on `new $v(new Base())` (src/incomplete-variance.md). ([source](https://github.com/stedolan/counterexamples/blob/main/src/incomplete-variance.md))

### `COMP-440` — vacuous_strategy_quantification (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:lean4_math`)
- **DON'T:** DO NOT formalize winning-strategy or protocol theorems without explicit legality predicates over every opponent move and state history.
- **WHEN:** Encoding two-player games, adversarial protocols, or multi-step invariants in Lean 4, Coq, or Isabelle.
- **WHY:** If the opponent's move set or game legality condition is under-constrained, no valid game trace satisfies the premise or degenerate moves escape legality, letting a proof succeed without an actual strategy.
- **PROOF:** PutnamBench recorded a formalization defect in Lean 4 problem putnam_2023_a6 where insufficiently constraining Bob's strategy/move space allowed strategies to satisfy the winning predicate vacuously. ([source](https://posttrain.dev/open-defect/defects/putnambench__trishullab__putnambench__issue-285))

### `COMP-441` — typeclass_diamond_defeq_breakage (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:lean4_math`)
- **DON'T:** NEVER build algebraic or metric typeclass hierarchies along multiple paths by re-implementing data fields instead of using forgetful inheritance.
- **WHEN:** Extending bundled structures like Semiring, Module, Quotient, or NormedAddCommGroup in Lean Mathlib or Coq.
- **WHY:** When a type inherits an operation like SMul both via ring multiplication and repeated Nat addition, distinct synthesis paths yield non-definitionally-equal terms that silently break rfl, simp, and rewriting.
- **PROOF:** Eric Wieser's Mathlib analysis ("Multiple-inheritance hazards in dependently typed algebraic hierarchies") documents SMul/Module and NormedAddCommGroup diamonds where competing synthesis paths break definitional equality unless built with forgetful inheritance and subsingleton lemmas. ([source](https://arxiv.org/pdf/2306.00617))

### `COMP-442` — decidable_fintype_diamonds (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:lean4_math`)
- **DON'T:** DO NOT register competing computable and classical Decidable or Fintype instances globally without subsingleton coherence or scoped instance control.
- **WHEN:** Writing finite sums, subtype decidability, or executable specifications over Finset/Fintype in Lean 4.
- **WHY:** Import order and instance priority can cause Lean to synthesize a classical instance in a hypothesis and a computable one in the goal, breaking definitional equality and triggering typeclass search loops.
- **PROOF:** Lean Mathlib Zulip threads and docs document how competing Classical.decPred vs computable Decidable instances or Subtype.fintype with set membership cause non-defeq goal mismatches and instance-search cycles unless gated by [local instance] or Subsingleton lemmas. ([source](https://leanprover-community.github.io/archive/stream/113488-general/topic/Extra.20defeq.20rules.html))

### `COMP-042` — rust_unsafe_ub (`SCAR-S2` · `CRAFT` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** NEVER execute code compiled with CPU target features that the executing thread does not support.
- **WHEN:** Invoking `unsafe` functions or intrinsics compiled with architecture-specific target features without verifying support on the current thread of execution.
- **WHY:** Running instructions or codegen targeting unsupported CPU features triggers immediate Undefined Behavior under Rust's core language rules.
- **PROOF:** Rustonomicon target-feature Undefined Behavior rule in src/what-unsafe-does.md. ([source](https://github.com/rust-lang/nomicon/blob/master/src/what-unsafe-does.md))

### `COMP-165` — multi_purpose_variable_lifetime_aliasing (`SCAR-S2` · `CRAFT` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** NEVER reuse a single pointer variable for multiple unrelated lifetimes or roles within the same function.
- **WHEN:** When complex control flow in C/C++ shares one local pointer across distinct allocation and cleanup paths.
- **WHY:** Overlapping lifetimes obscure whether the referenced memory was already released, causing expired pointer dereferences.
- **PROOF:** CWE-825 / CVE-2023-26463: reusing one variable for multiple purposes in a function led to expired pointer dereference. ([source](https://cwe.mitre.org/data/definitions/825.html))

### `COMP-264` — pqc_arithmetic_timing (`SCAR-S2` · `CRAFT` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** DO NOT treat x86-64 constant-time test results as valid for embedded Arm or cross-compiled PQC targets
- **WHEN:** Validating constant-time cryptographic libraries deployed across heterogeneous CPU architectures
- **WHY:** Instruction selection for arithmetic, division, and shifts differs by ABI and target microarchitecture, introducing variable-time instructions only on specific targets.
- **PROOF:** KyberSlash (IACR TCHES 2025) bypassed x86-oriented reviews and leaked keys on Arm Cortex-M4/Cortex-A7, prompting Valgrind secret-taint checks across compiled SUPERCOP primitives. ([source](https://kannwischer.eu/papers/2024_kyberslash_preprint20240628.pdf))

### `COMP-310` — smt_simplifier_unsat_core (`SCAR-S2` · `CRAFT` · `CODE-PROVABLE:z3_smt`)
- **DON'T:** NEVER combine (set-simplifier elim-predicates) with :unsat_core true and :named assertions in SMT-LIB scripts.
- **WHEN:** Extracting unsat cores on named assertions in Z3 (4.12.2+) while applying predicate-elimination simplifiers.
- **WHY:** Predicate elimination interacts unsoundly with the internal tracking literals generated for :named assertions under unsat_core=true, flipping an unsatisfiable formula (p = (y>0) and p and y<0) to sat with an invalid model.
- **PROOF:** Z3Prover/z3#11983: Combining (set-option :unsat_core true), (set-simplifier elim-predicates), and :named assertions causes Z3 4.12.2 to master to return false sat. ([source](https://github.com/Z3Prover/z3/issues/11983))

### `COMP-314` — smt_integer_euclidean_division (`SCAR-S2` · `CRAFT` · `CODE-PROVABLE:z3_smt`)
- **DON'T:** DO NOT enable sat.smt=true on integer arithmetic queries containing Euclidean div with disequality (distinct 0 (div x k)) or sign-dependent branches.
- **WHEN:** Using Z3's sat.smt=true solver core on QF_LIA or QF_NIA constraints where dividends can be negative.
- **WHY:** The sat.smt arithmetic integration effectively ignores negative dividend ranges for Euclidean div (treating (div x 5) != 0 as x >= 5, missing x = -1 where div(-1, 5) = -1), yielding both false unsat and invalid sat models.
- **PROOF:** Z3Prover/z3#11746: z3 sat.smt=true returns false unsat for (<= x 4) and (distinct 0 (div x 5)) (sat at x = -1) and invalid sat on QF_NIA div. ([source](https://github.com/Z3Prover/z3/issues/11746))

### `COMP-446` — pollack_inconsistency_pretty_printing (`SCAR-S2` · `CRAFT` · `CODE-PROVABLE:lean4_math`)
- **DON'T:** DO NOT audit formal theorem statements solely from pretty-printed output without inspecting raw elaborated ASTs and active notation bindings.
- **WHEN:** Reviewing untrusted Lean, Coq, or Isabelle theorem statements that use custom notations, coercions, or implicit arguments.
- **WHY:** Because pretty-printers omit implicit types and honor user-defined syntax overrides, parse(print(t1)) can diverge from t1 or render a true internal term as an apparently false statement to human reviewers.
- **PROOF:** Freek Wiedijk's 2012 paper "Pollack-inconsistency" showed that Isabelle's notation True ("False") and omitted implicit type constraints in HOL Light and Isabelle allow valid theorems to print visually as False. ([source](https://www.cs.ru.nl/~freek/pubs/rap.pdf))

### `COMP-006` — compiler_backend_testing (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** Do NOT rely on generic end-to-end fuzzing or unconstrained IR mutations to test compiler backend code generation and instruction selection.
- **WHEN:** When fuzzing complex compiler backends such as LLVM instruction selection across mature targets.
- **WHY:** Unconstrained mutations fail IR validity checks before reaching code generation, and end-to-end fuzzing lacks visibility into backend instruction-selection execution, failing to achieve coverage in complex backend components.
- **PROOF:** In "IRFuzzer: Specialized Fuzzing for LLVM Backend Code Generation", combining validity-constrained IR mutations (structured control flow, vector types, function definitions) with instruction-selection instrumentation across 29 mature LLVM backend targets uncovered 74 confirmed upstream LLVM bugs (49 fixed, 5 backported to LLVM 15). ([source](http://arxiv.org/abs/2402.05256v2))

### `COMP-007` — compiler_fault_localization (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** Do not isolate LLVM or GCC compiler bugs solely by mutating compilation inputs to generate passing/failing tests without analyzing the causal sequence of internal compilation steps.
- **WHEN:** Localizing root-cause compiler code elements behind failing test cases in complex multi-pass compilers such as LLVM and GCC.
- **WHY:** Input-mutation techniques lack causal attribution over internal compilation step sequences, causing imprecise suspiciousness rankings and higher isolation latency across complex compiler pipelines.
- **PROOF:** In "Isolating Compiler Bugs through Compilation Steps Analysis", CompSCAN isolated 50, 85, 100, and 123 of 185 real-world LLVM and GCC bugs within Top-1/3/5/10 ranks while running faster per bug, outperforming input-mutation baselines ETEM (by 44.51%/50.18%/36.24%/24.49%) and ODFL (by 31.58%/49.12%/44.93%/21.78%). ([source](http://arxiv.org/abs/2510.13128v1))

### `COMP-008` — compiler_fuzzing_feedback (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** Do NOT guide compiler backend IR mutators using target-agnostic code coverage alone without instruction-selection matcher feedback.
- **WHEN:** When fuzzing multi-target compiler code generation backends with diverse target architectures.
- **WHY:** Standard coverage feedback does not track which backend instruction-selection matcher table entries were exercised, depriving the IR mutator of architecture-specific guidance needed to trigger target-dependent codegen bugs.
- **PROOF:** IRFuzzer ("IRFuzzer: Specialized Fuzzing for LLVM Backend Code Generation") instrumented compiler coding patterns to compute "matcher table coverage" and supply architecture-specific guidance to the mutator, finding 74 confirmed bugs across 29 mature LLVM backend targets. ([source](http://arxiv.org/abs/2402.05256v2))

### `COMP-010` — compiler_fuzzing_mutators (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** Do NOT limit mutational compiler fuzzers on mature compilers (GCC, LLVM) to generic mutators while ignoring mutators mined from historical bug reports, even when seeding with the full compiler test suite.
- **WHEN:** Running mutational fuzz testing against mature compilers (GCC, LLVM) seeded with existing compiler test corpora.
- **WHY:** Generic syntax/program mutators miss the specific bug-inducing program-element combinations documented in prior compiler issue histories, leaving real compiler defects unreached even with complete test-suite seed corpora.
- **PROOF:** arXiv:2510.07834v1 ("Bug Histories as Sources of Compiler Fuzzing Mutators") mined 587 mutators from 1,760 GCC and LLVM bug reports via IssueMut and, using all compiler test inputs as seeds, found 28 new bugs in GCC and 37 in LLVM (60 confirmed or fixed) missed by a state-of-the-art mutational compiler fuzzer. ([source](http://arxiv.org/abs/2510.07834v1))

### `COMP-023` — language_parsing_grammars (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** Do NOT build a Solidity parser assuming a clean, unambiguous context-free grammar without context-sensitive disambiguation.
- **WHEN:** Implementing a custom parser or language frontend for Solidity source code.
- **WHY:** Solidity's grammar is convoluted and contains context-sensitive ambiguities—specifically, the comma operator is completely ambiguous in context—causing standard context-free parsing rules to misparse or diverge from compiler behavior.
- **PROOF:** Trail of Bits speaker recounting comma-operator parsing ambiguities while implementing a Solidity parser, corroborated by a peer-reviewed academic paper detailing the extensive workarounds needed to parse Solidity rigorously. ([source](https://www.youtube.com/watch?v=JaUIxMJAOsA))

### `COMP-033` — p4_packet_processing_compilers (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** Do not assume P4-16 compilers (P4C and target backends like Barefoot Tofino or the P4 reference software switch) preserve packet-processing semantics or reflect an unambiguous language specification solely because compilation succeeds without crashing.
- **WHEN:** Compiling P4-16 packet-processing programs onto programmable switches or network interface cards via P4C and vendor/reference backends.
- **WHY:** Front-end and target-specific backends contain semantic miscompilation bugs and expose ambiguities in the P4-16 specification that silently alter packet-processing instructions without triggering abnormal compiler termination.
- **PROOF:** In "Gauntlet: Finding Bugs in Compilers for Programmable Packet Processing", 8 months of domain-specific crash and semantic testing across P4C, the reference software switch backend, and the Barefoot Tofino backend uncovered 96 confirmed bugs (62 crash bugs and 34 silent semantic miscompilations) and prompted 6 P4-16 specification changes. ([source](http://arxiv.org/abs/2006.01074v2))

### `COMP-046` — smt_solver_fuzzing (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** Do NOT generate full SMT fuzzer test formulas directly via iterative, per-testcase LLM calls inside the fuzzing loop.
- **WHEN:** When applying LLMs to fuzz rapidly evolving SMT solvers such as Z3 and cvc5.
- **WHY:** Nearly half of directly LLM-generated SMT formulas are syntactically invalid and fail before reaching solver logic, while iterative LLM round-trips impose prohibitive computational overhead during fuzzing.
- **PROOF:** "Once4All: Skeleton-Guided SMT Solver Fuzzing with LLM-Synthesized Generators" reports that direct LLM formula generation yields nearly 50% syntactically invalid formulas and substantial iterative overhead; shifting to one-time LLM synthesis of composable term generators lowered runtime cost and uncovered 43 confirmed bugs (40 fixed) in Z3 and cvc5. ([source](http://arxiv.org/abs/2508.20340v4))

### `COMP-047` — smt_solver_fuzzing (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** Do NOT fuzz actively evolving SMT solvers using only static, legacy theory grammars that omit solver-specific documentation extensions.
- **WHEN:** When testing modern SMT solvers that continuously introduce new features and solver-specific theory extensions.
- **WHY:** Prior static testing techniques cannot keep pace with rapidly evolving solver features and undocumented-in-fuzzer extensions, leaving bugs in new theory handlers unexercised.
- **PROOF:** In "Once4All: Skeleton-Guided SMT Solver Fuzzing with LLM-Synthesized Generators", extracting CFGs including solver-specific extensions directly from documentation to synthesize composable term generators populated into structural skeletons uncovered 43 confirmed bugs (40 fixed) in Z3 and cvc5 that prior testing techniques missed. ([source](http://arxiv.org/abs/2508.20340v4))

### `COMP-048` — smt_solver_fuzzing (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** Do NOT apply type-blind or ill-typed mutations to SMT seed formulas when testing core solver decision procedures.
- **WHEN:** When mutating seed formulas to stress-test SMT solvers such as Z3 and CVC4 for deep core-component and soundness bugs.
- **WHY:** Untyped mutations violate sort/type rules and are rejected before reaching deep reasoning engines, whereas type-aware operator mutations guarantee well-typed mutant formulas that penetrate core solver components and expose soundness defects.
- **PROOF:** In "On the Unusual Effectiveness of Type-Aware Operator Mutations for Testing SMT Solvers" (OpFuzz), one year of mutating operators of conforming types within seed formulas yielded 819 unique confirmed bugs (685 fixed) across Z3 and CVC4, including 184 critical soundness bugs affecting core solver components. ([source](http://arxiv.org/abs/2004.08799v4))

### `COMP-049` — smt_solver_soundness (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** Do NOT treat mature SMT solvers as an infallible verification oracle or deploy new solver features without prior blackbox mutational fuzzing.
- **WHEN:** When relying on SMT solvers in formal verification, systematic test generation, or program synthesis, or when deploying new features to mature SMT solver codebases.
- **WHY:** Complex SMT solver implementations harbor latent bugs that return unsound satisfiability results, silently invalidating the soundness of downstream software verification, test generation, or program synthesis.
- **PROOF:** In "Detecting Critical Bugs in SMT Solvers Using Blackbox Mutational Fuzzing" (STORM), blackbox mutational fuzzing across seven mature SMT solvers uncovered 29 previously unknown critical soundness bugs, prompting solver developers to run STORM on new features before deployment. ([source](http://arxiv.org/abs/2004.05934v1))

### `COMP-053` — symbolic_emi_compiler_fuzzing (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** Do not restrict Equivalence Modulo Inputs (EMI) compiler fuzzing to fixed concrete inputs when testing compiler transformations with off-the-shelf symbolic execution engines or fuzzers.
- **WHEN:** Using EMI metamorphic transformations to detect semantic miscompilations in bytecode-targeted compilers analyzed by fuzzers or symbolic execution tools.
- **WHY:** Concrete-input EMI only guards equivalence under single concrete executions, missing semantic divergences triggered across symbolic input spaces unless recorded coverage is lifted to guard symbolic product-program assertions.
- **PROOF:** In "Soliduzz: Finding Miscompilations in Smart-Contract Compilers with Assertion-Driven Equivalence Oracles", generalizing EMI to symbolic input spaces (recording original computation coverage to guard mutations in the transformed computation) enabled standard bytecode fuzzers and symbolic analyzers to uncover 29 bugs (24 in solc/solx/vyper and 5 in analysis tools). ([source](http://arxiv.org/abs/2610.18165v1))

### `COMP-054` — symbolic_execution_solving (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** Do NOT restrict concolic execution and hybrid fuzzing engines exclusively to exact classic SMT solvers when symbolic expression queries stall path exploration.
- **WHEN:** When solving symbolic path-condition queries generated by concolic execution or hybrid fuzzing engines.
- **WHY:** Classic exact SMT solving (e.g., Z3) can stall on complex symbolic expressions where approximate fuzzing-based constraint checking quickly finds satisfying assignments on complementary query classes.
- **PROOF:** In "Fuzzing Symbolic Expressions", the approximate fuzzing-based solver FUZZY-SAT was demonstrated to be both competitive with and complementary to Z3 on symbolic queries generated by concolic and hybrid fuzzing engines. ([source](http://arxiv.org/abs/2102.06580v1))

### `COMP-073` — cpp_const_container_invariance (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER design C++ APIs expecting std::vector<T*> to pass directly to a const std::vector<const T*>& parameter, or mix const-correct and const-agnostic modules across a shared codebase.
- **WHEN:** Passing standard containers of non-const pointers to read-only interfaces, or integrating const-correct modules with code that omits const.
- **WHY:** In C++, std::vector<T*> and std::vector<const T*> are distinct unrelated template instantiations even though T* converts implicitly to const T*, forcing an extra temporary vector allocation and pointer copy; meanwhile, any boundary between const-using and non-const code cannot pass temporaries to non-const references and propagates const_cast throughout callers.
- **PROOF:** C++ FQA [18.1]: std::vector<T*> and std::vector<const T*> are unrelated types requiring a temporary copy, and mixing const and non-const code triggers an explosion of const_cast. ([source](https://yosefk.com/c++fqa/const.html))

### `COMP-077` — cpp_const_accessor_indirect_mutation (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER assume the C++ compiler will block a const member function from returning a non-const reference to logically owned state held via a member reference or pointer.
- **WHEN:** Implementing const member accessors in C++ classes that store references or pointers to subobjects and return references to that state.
- **WHY:** C++ constness is bitwise-shallow and stops at the immediate member pointer or reference stored inside the class; the compiler treats the referent as external to the object and permits returning a mutable reference from a const method, silently breaking logical encapsulation or forcing callers into const_cast if returned as const.
- **PROOF:** C++ FQA [18.11]: objects referenced by a member reference are not treated as part of the enclosing object, so the compiler fails to catch const accessors returning mutable references to them. ([source](https://yosefk.com/c++fqa/const.html))

### `COMP-085` — cpp_constructor_signature_collision (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER use standard C++ constructors when a class must distinguish multiple construction modes that share identical parameter types (such as rectangular vs. polar `(float, float)`).
- **WHEN:** Designing a C++ class with two semantically distinct initialization paths or allocation policies whose input parameter types are identical.
- **WHY:** Because C++ forces every constructor of a class to carry the exact class name without a distinct method identifier, identical parameter lists produce immediate overload ambiguity that cannot be resolved by constructor syntax without static factory methods or artificial tag parameters.
- **PROOF:** C++ FQA [10.8]: rectangular and polar 2D point constructors both taking two floats share the class name and cause unresolvable overload ambiguity unless replaced by static Named Constructor functions. ([source](https://yosefk.com/c++fqa/ctors.html))

### `COMP-087` — cpp_linkonce_odr_flag_mismatch (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER link C++ translation units compiled with differing compiler settings or preprocessor flags when sharing header templates or vtables
- **WHEN:** When building multi-file C++ binaries or libraries that instantiate identical templates or virtual tables across separate object files
- **WHY:** Compilers emit duplicate global definitions in every including object file and rely on linker deduplication (such as GNU linkonce) that discards N-1 copies and keeps one without type-safe linkage or verifying setting/preprocessor consistency, causing silent ABI corruption.
- **PROOF:** C++ FQA [10.11] — GNU linkonce deduplication discarding N-1 template/vtable copies without type-safe linkage ([source](https://yosefk.com/c++fqa/ctors.html))

### `COMP-088` — cpp_destructor_error_swallowing (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER rely on C++ destructors to handle or report recoverable errors when releasing non-memory resources
- **WHEN:** When deterministic cleanup of OS handles, locks, or semaphores in a destructor can fail and requires caller error handling
- **WHY:** C++ destructors have no return value and cannot throw exceptions, forcing any resource-release error encountered during scope exit or unwinding to be silently dropped or trigger fatal termination instead of propagating to callers.
- **PROOF:** C++ FQA [11.1] — deterministic non-memory resource cleanup failure in C++ destructors lacking return values and exception propagation ([source](https://yosefk.com/c++fqa/dtor.html))

### `COMP-096` — cpp_shallow_const_pointer_semantics (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER rely on C++ const qualification to enforce logical immutability of objects reachable through pointer members
- **WHEN:** When auditing or designing const methods and const object invariants on classes holding pointers to external state
- **WHY:** Because C++ treats only the pointer slot itself as part of the enclosing object, const prevents reassigning the pointer address while still allowing writes through the pointer to mutate the pointed-to object.
- **PROOF:** C++ FQA [11.11] — shallow const semantics permitting mutation of objects pointed to by class pointer members ([source](https://yosefk.com/c++fqa/dtor.html))

### `COMP-102` — cpp_compaction_and_dual_heap_assumptions (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER design C++ runtimes or hooks assuming automatic object compaction is sound or that replacing malloc also intercepts new
- **WHEN:** When installing custom malloc replacements or attempting relocating memory management for general C++ object graphs
- **WHY:** Proving zero external pointers remain to a moved C++ object reduces to the halting problem (preventing sound automatic compaction), and C++ implementations are legally permitted to back new/delete and malloc/free with two separate heaps, causing malloc-only replacements to miss new allocations and worsen fragmentation.
- **PROOF:** C++ FQA [16.5] — halting-problem impossibility of general C++ heap compaction and legal separate malloc/new heaps ([source](https://yosefk.com/c++fqa/heap.html))

### `COMP-104` — cpp_static_init_new_handler (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER rely on std::set_new_handler registered in a global object's constructor to catch OOM during static initialization.
- **WHEN:** When global or static objects before main() allocate heap memory with operator new across translation units.
- **WHY:** C++ leaves the initialization order of global variables across translation units undefined, so another global's constructor can run first, exhaust memory, and call new before your handler-registering constructor ever executes.
- **PROOF:** C++ FQA [16.7] (heap.html): global variable constructors invoking new before another global constructor sets std::set_new_handler ([source](https://yosefk.com/c++fqa/heap.html))

### `COMP-112` — cpp_catch_all_seh_masking (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER throw built-in types like string literals or rely on catch(...) as a general-purpose error boundary in C++.
- **WHEN:** When propagating errors across C++ subsystems or running on platforms where hardware faults map into exception unwinding.
- **WHY:** Because C++ has no mandatory common exception base class, arbitrary thrown values force callers into catch(...), which discards the thrown object, type, and origin—and on some systems intercepts illegal memory accesses, masking real crashes.
- **PROOF:** C++ FQA [17.6] (exceptions.html): throw string literal undebuggable crash and catch(...) intercepting illegal memory access on some systems ([source](https://yosefk.com/c++fqa/exceptions.html))

### `COMP-123` — cpp_external_template_specialization (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER specialize templates owned by external code, and DO NOT design libraries that require callers to specialize library-defined templates.
- **WHEN:** Providing customization hooks in a C++ library or overriding behavior for a template instantiated inside third-party translation units.
- **WHY:** Because you cannot guarantee your specialization headers are #included in code you did not write, third-party code instantiates the unspecialized template while your code uses the specialization, triggering ODR/undefined-behavior crashes.
- **PROOF:** C++ FQA [35.7]: specializing others' templates causes invisible-specialization ABI mismatch and undefined behavior ([source](https://yosefk.com/c++fqa/templates.html))

### `COMP-074` — cpp_smart_pointer_const_propagation (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** NEVER apply a top-level const qualifier to a C++ iterator or smart-pointer wrapper expecting it to make the pointed-to element immutable.
- **WHEN:** Writing or consuming C++ pointer-like wrappers, smart pointers, or container iterators where pointee immutability is intended.
- **WHY:** Unlike raw pointers, which provide separate syntactic positions for pointer vs. pointee constness, C++ has no language syntax to project a const qualifier onto the target of a user-defined pointer-like class; const applies only to the wrapper instance itself while still allowing mutation of the target object.
- **PROOF:** C++ FQA [18.2]: declaring 'const iterator' makes the iterator object itself immutable rather than the pointed-to element, forcing standard containers to maintain separate iterator and const_iterator types. ([source](https://yosefk.com/c++fqa/const.html))

### `COMP-080` — cpp_placement_new_self_delegation (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** NEVER invoke placement new on the `this` pointer inside a C++ constructor to delegate initialization to another constructor of the same class.
- **WHEN:** Trying to reuse initialization logic across multiple overloaded C++ constructors without helper methods or delegating constructor support.
- **WHY:** Placement new on `this` constructs a fresh object over storage whose base subobjects, vptrs, and members have already begun initialization, violating C++ object lifetime rules and causing double construction, skipped destructors on unwind, or corrupted subobject state as class complexity grows.
- **PROOF:** C++ FQA [10.3]: calling placement new inside a constructor to run another constructor breaks C++ object rules and collapses under complex member and inheritance semantics. ([source](https://yosefk.com/c++fqa/ctors.html))

### `COMP-082` — cpp_placement_new_array_alignment_ub (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** NEVER use placement new over a raw byte array to construct arrays of non-default-constructible C++ objects without explicit alignment guarantees and exception-rollback logic.
- **WHEN:** Preallocating uninitialized storage to construct fixed arrays of objects whose constructors take arguments while avoiding std::vector overhead.
- **WHY:** Raw buffer placement new cannot portably guarantee the target type's alignment requirements without special alignment handling, and if a constructor throws on element `k`, already-constructed elements `0..k-1` are not automatically destroyed, leaking resources or corrupting memory.
- **PROOF:** C++ FQA [10.5]: initializing arrays of non-default-constructible objects via placement new requires non-portable storage alignment and is hard to make exception-safe if construction throws partway through. ([source](https://yosefk.com/c++fqa/ctors.html))

### `COMP-110` — cpp_constructor_partial_init_leak (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** NEVER hold newly acquired resources in bare pointer members inside a C++ constructor that can throw exceptions.
- **WHEN:** When a constructor allocates memory or system handles before performing operations or sub-object constructions that may throw.
- **WHY:** When a constructor exits via an exception, the class's own destructor is never invoked—only destructors of already-constructed sub-objects run—so any resource stored only in a bare pointer member leaks permanently.
- **PROOF:** C++ FQA [17.4] (exceptions.html): skipped enclosing class destructor when constructor throws versus sub-object destructor invocation ([source](https://yosefk.com/c++fqa/exceptions.html))

### `COMP-113` — cpp_polymorphic_throw_static_slicing (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** NEVER throw an exception object through a base-class reference expecting downstream catch blocks to match its derived type.
- **WHEN:** When passing a DerivedEx instance into a helper taking BaseEx& and executing throw e; while callers write catch(DerivedEx&).
- **WHY:** Unlike virtual method dispatch, C++ throw binds solely to the static compile-time type of its operand expression (BaseEx), re-typing the thrown exception so catch(DerivedEx&) blocks fail to match and silently miss it.
- **PROOF:** C++ FQA [17.8] (exceptions.html): void f(BaseEx& e) { throw e; } failing to enter catch(DerivedEx&) due to static-type binding of throw ([source](https://yosefk.com/c++fqa/exceptions.html))

### `COMP-118` — cpp_naive_template_parameterization (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT parameterize an existing concrete C++ class into a template<typename T> class while assuming identical name lookup and parsing rules.
- **WHEN:** Converting non-template classes that reference dependent nested types or nondependent symbols into C++ class templates.
- **WHY:** Template definitions change name resolution via nondependent name lookup rules and require explicit typename disambiguation for dependent types, causing previously valid member declarations to fail compilation.
- **PROOF:** C++ FQA [35.2]: nondependent name lookup and mandatory typename keyword breaking naive class-to-template conversion ([source](https://yosefk.com/c++fqa/templates.html))

### `COMP-424` — cpp_move_semantics_and_ownership (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** NEVER accept an rvalue reference (`T&&`, e.g. `std::unique_ptr<T>&&`) as a sink parameter to avoid a move-constructor call when callers expect ownership transfer.
- **WHEN:** Designing C++ sink APIs that take ownership of `std::unique_ptr` or movable handles via `std::move(arg)` at call sites.
- **WHY:** `std::move` performs zero runtime work—it only casts an lvalue to an rvalue reference—so unless the callee explicitly constructs or assigns from `p`, no move occurs and the caller retains live ownership while believing the object was consumed.
- **PROOF:** In Nekrolm/ubbook syntax/move.md, `consume_v2(std::unique_ptr<int>&& p)` receives `std::move(x)` from `test_v2()`, does not move from `p`, and triggers `assert(!x); // fire!` because `x` remains non-null, unlike pass-by-value `consume_v1(std::unique_ptr<int> p)`. ([source](https://github.com/Nekrolm/ubbook/blob/master/syntax/move.md))

### `COMP-426` — cpp_exceptions_and_object_lifetime (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT rely on a constructor function-try-block `catch` handler to swallow member-initializer exceptions and return a constructed object.
- **WHEN:** Writing C++ constructor function-try-blocks (`Ctor() try : member(...) {} catch (...) {}`) to handle base or field construction failures.
- **WHY:** Because a member or base subobject failed to initialize, the enclosing object does not exist in a valid state; therefore the C++ standard mandates an implicit rethrow at the end of a constructor function-try-block `catch` unless the handler itself throws or terminates.
- **PROOF:** In Nekrolm/ubbook syntax/function-try-catch.md, `TryStruct1() try {} catch (const std::exception& e) { ... }` catches the exception thrown by member `ThrowInCtor c`, yet the exception still propagates out of `TryStruct1`'s constructor via implicit rethrow. ([source](https://github.com/Nekrolm/ubbook/blob/master/syntax/function-try-catch.md))

### `COMP-427` — cpp_overload_resolution_and_conversions (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** NEVER take `std::string&&` as a C++ parameter expecting to forbid implicit conversions from non-string literals like `0`.
- **WHEN:** Authoring C++ APIs that accept moved `std::string` ownership (`std::string&&`) while intending to block unintended caller arguments.
- **WHY:** Because `std::string` has a non-`explicit` `const char*` constructor and integer literal `0` is a null pointer constant, `0` silently converts to a temporary `std::string(nullptr)` that throws `std::logic_error` or segfaults at runtime instead of failing compilation.
- **PROOF:** In Nekrolm/ubbook syntax/explicit_but_implicit.md, `m.set("Metric", val, 0)` against `void set(std::string_view, MetricSample, std::string&&)` compiles cleanly, passes `0` as a null `const char*` to `std::string`, and crashes at runtime with `std::logic_error: basic_string: construction from null is not valid` / `SIGSEGV`; constraining with `std::same_as<std::string> auto&&` rejects `0`. ([source](https://github.com/Nekrolm/ubbook/blob/master/syntax/explicit_but_implicit.md))

### `COMP-429` — cpp_pointer_provenance_and_lifetime (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** NEVER declare `const` data members on value structs stored in reusable raw-storage containers like `std::vector` unless container internals `std::launder` every placement.
- **WHEN:** Embedding `const` fields in structs stored in `std::vector`, `std::optional`, or custom placement-new pools.
- **WHY:** The compiler is permitted to assume a `const` subobject never changes at a given pointer provenance/address, so reconstructing a new object in the same slot after `pop_back()` lets aggressive optimizers propagate the previous object's `const` value unless barriers like `std::launder` inhibit it.
- **PROOF:** In Nekrolm/ubbook syntax/const_launder.md, `struct Unit { const int id; int health; };` breaks assignment/`std::swap`, and `units.emplace_back(Unit{1, 2}); ... units.pop_back(); units.emplace_back(Unit{2, 3});` can print `1 1` instead of `1 2` when the optimizer caches the `const` field across object lifetimes. ([source](https://github.com/Nekrolm/ubbook/blob/master/syntax/const_launder.md))

### `COMP-431` — cpp_ranges_iterator_evaluation (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** NEVER place a computationally expensive or side-effecting function inside `std::views::transform` before `std::views::filter` in a C++20 ranges pipeline.
- **WHEN:** Composing `std::ranges::views::transform` followed by `std::ranges::views::filter` in C++20+ pipelines.
- **WHY:** `filter_view::iterator::operator++` advances via `ranges::find_if`, which dereferences the underlying `transform_view` iterator to test the predicate, and the caller's `*it` dereferences it a second time—re-evaluating the transform callable on every passing element by standard design.
- **PROOF:** In Nekrolm/ubbook standard_lib/transform_filter_ranges.md, `v | views::transform(square) | views::filter(small)` benchmarks ~2x slower than a manual loop across libstdc++/libc++ and GCC/Clang; per `[range.filter.iterator]` and `[range.transform.iterator]`, `find_if` dereferences `transform`'s iterator during `++it` and the loop body dereferences `*it` again, invoking `transform`'s function twice. ([source](https://github.com/Nekrolm/ubbook/blob/master/standard_lib/transform_filter_ranges.md))

## Tier A — Empirical Failure Modes & Postmortems (111)

### `COMP-167` — type_inference_and_editions (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:lean4_math`)
- **DON'T:** NEVER switch unconstrained type-variable fallback for diverging expressions (!) from () to ! globally outside an edition migration.
- **WHEN:** Stabilizing the never type (!) in a type checker whose inference engine historically falls back unconstrained diverging branches to ().
- **WHY:** Existing code relies on diverging expressions defaulting to () when type inference leaves variables unconstrained; switching fallback to ! globally breaks compiling crates, forcing Rust to revert stabilization PR #65355 via #67224 over regressions #66757 and #67225 and gate the switch on Rust 2024 plus future-compatibility warnings.
- **PROOF:** rust-lang/rust#35121 (PR #65355 reverted by PR #67224 due to regressions #66757 and #67225; staged via Rust 2024 #123748 and PR #141937) ([source](https://github.com/rust-lang/rust/issues/35121))

### `COMP-169` — stdlib_synchronization_and_allocators (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** NEVER allocate a standard library lock implementation's wait-queue table through the user-overridable global allocator.
- **WHEN:** Implementing std::sync::{Mutex, RwLock, Condvar} in user space (such as parking_lot's global hash table) in a language supporting custom global allocators.
- **WHY:** Custom global allocators defined by user programs routinely synchronize internally using standard library locks; if the standard library's locks call back into the global allocator to allocate their wait-queue hash table, locking requires allocating and allocating requires locking, producing a cyclic deadlock.
- **PROOF:** rust-lang/rust#93740 (cyclic dependency blocker analysis for replacing std::sync locks with parking_lot in PR #56410) ([source](https://github.com/rust-lang/rust/issues/93740))

### `COMP-216` — code_generator_noncomputable (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:lean4_math`)
- **DON'T:** DO NOT rely on Lean 4's IR generator to automatically flag or reject computable definitions that pattern-match on a noncomputable value
- **WHEN:** When defining a computable def whose body inspects a noncomputable declaration (such as one built via Classical or Nat.find using @[implemented_by] WellFounded.fix') in a match expression.
- **WHY:** The code generator can fail to propagate the noncomputable marker from the matched noncomputable helper (char) to the caller (bug), causing compilation to abort late with 'IR check failed at bug._rarg, error: unknown declaration char' instead of an elaboration-time noncomputable diagnostic.
- **PROOF:** leanprover/lean4#1785: Calling match char R inside computable def bug (where noncomputable def char uses Nat.find and @[implemented_by] WellFounded.fix') fails IR verification with unknown declaration 'char'. ([source](https://github.com/leanprover/lean4/issues/1785))

### `COMP-219` — typeclass_diamond_synthesis (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:lean4_math`)
- **DON'T:** NEVER assume diamond class inheritance in Lean 4 avoids generating redundant direct-parent coercion instances
- **WHEN:** When building multi-layer typeclass hierarchies where a class E extends C and non-preferred parent D, and D extends multiple classes A and B.
- **WHY:** Lean 4 generates a shortcut instance (E.toB) for the non-direct ancestor B via non-preferred parent D alongside D.toB and E.toD, injecting redundant branches into typeclass search and measurably degrading synthesis performance across large hierarchies.
- **PROOF:** leanprover/lean4#2905: 'getInstancePriority? `E.toB' returns 'some 1000', causing trace.Meta.synthInstance to try E.toB in addition to D.toB/E.toD; disabling these shortcuts sped up Mathlib4 PR #6403. ([source](https://github.com/leanprover/lean4/issues/2905))

### `COMP-222` — native_plugin_linking_macos (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** DO NOT enable precompileModules in Lake projects targeting macOS 15.4+ without verifying __DATA_CONST segment flags
- **WHEN:** When building a Lean 4 project with 'precompileModules' enabled on macOS Sequoia 15.4 so Lean dynamically loads compiled .dylib plugins via dlopen.
- **WHY:** macOS 15.4 dyld rejects the generated plugin shared library because its __DATA_CONST segment lacks the SG_READ_ONLY flag, causing dlopen to throw an uncaught lean::exception and abort the build with exit code 134.
- **PROOF:** leanprover/lean4#7917: Building PrecompileBugRepro on macOS 15.4 (nightly-2025-04-10) fails at dlopen of PrecompileBugRepro_Basic.dylib with '(__DATA_CONST segment missing SG_READ_ONLY flag)' and exit code 134. ([source](https://github.com/leanprover/lean4/issues/7917))

### `COMP-225` — recursive_unfold_lemma_codegen (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:lean4_math`)
- **DON'T:** DO NOT nest a structural-recursion match underneath an unrelated outer match if callers must unfold the function
- **WHEN:** When writing a structurally recursive Lean 4 function that branches on an auxiliary expression (like 'match f t with') before pattern-matching on the decreasing argument.
- **WHY:** Lean 4's unfold-theorem generator fails to synthesize the equation lemma when the structural recursion match is nested inside a non-recursive outer match, causing 'unfold fn' to error even though hoisting the structural match to the outer level succeeds.
- **PROOF:** leanprover/lean4#2962: In Lean 4.3.0-rc2, 'unfold replace' (outer 'match f t', inner 'match t') fails with 'failed to generate unfold theorem for replace', while 'replace'' with swapped matches succeeds. ([source](https://github.com/leanprover/lean4/issues/2962))

### `COMP-226` — lake_package_manager (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** DO NOT run `lake update` on a project with a `[[require]]` `path` dependency unless the required `name` matches the target package's actual name.
- **WHEN:** In Lean v4.13.0-rc4 when package `A` requires a local package `B` via `path = "../B"` and `B` already has a `lake-manifest.json`.
- **WHY:** When `name` in `lakefile.toml` differs from the target package name (e.g., `"X"` vs `"B"`), `lake update` prints `error: A: package 'B' was required as 'X'` yet still deletes the entire `B` directory outside `.lake`.
- **PROOF:** leanprover/lean4#5876: package A requiring `name = "X", path = "../B"` when B has `lake-manifest.json` causes `lake update` to print `error: A: package 'B' was required as 'X'` and delete directory B. ([source](https://github.com/leanprover/lean4/issues/5876))

### `COMP-227` — lake_package_manager (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** NEVER point a `lakefile.toml` `[[require]]` `path` to `".."` and run `lake update` without first verifying the exact dependency `name`.
- **WHEN:** When organizing nested Lean 4 packages where a subpackage requires its parent directory via `path = ".."`.
- **WHY:** A typo in the required package `name` triggers Lake's directory-removal path on `".."` before aborting, wiping the entire parent directory along with the current working directory (`cwd`) itself.
- **PROOF:** leanprover/lean4#5876: author reports a `name` typo with `path = ".."` caused `lake update` to delete the whole parent directory including `cwd`. ([source](https://github.com/leanprover/lean4/issues/5876))

### `COMP-230` — kernel_reduction_performance (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:lean4_math`)
- **DON'T:** NEVER assume that two definitions proven definitionally equal by `rfl` have comparable `decide` kernel-reduction latency.
- **WHEN:** When replacing an explicit list literal (`parts2`) with an `rfl`-equivalent programmatic construction (`parts` via `List.insert`) in Lean 4.
- **WHY:** Although `parts = parts2 := rfl` succeeds quickly, `decide` on `parts2` finishes rapidly whereas `decide` on `parts` repeatedly reduces nested `if`/`match` branches inside `List.insert` and `Decidable` instances, hitting heartbeat blowup.
- **PROOF:** leanprover/lean4#2564: `parts = parts2 := rfl` and `decide` on literal `parts2` are both quick, while `decide` on `parts` (nested `List.insert`) hits heartbeat blowup. ([source](https://github.com/leanprover/lean4/issues/2564))

### `COMP-238` — cpp_memory_model_formal_spec (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:lean4_math`)
- **DON'T:** DO NOT treat the C++ standard's informal "no out-of-thin-air" sentence as a formal guarantee when proving relaxed atomic algorithms correct.
- **WHEN:** When auditing or formally reasoning about lock-free protocols under strict C++20 memory-model semantics without acquire/release ordering.
- **WHY:** WG21 concurrency authors acknowledge the anti-OOTA prose is too imprecise to constrain real compilers or hardware; relying on it instead of strict formal C++20 rules (such as acquire/release synchronization) leaves subtle cyclic-dependency bugs unaddressed.
- **PROOF:** Hans Boehm and Paul E. McKenney (CppCon 2020, 'A Relaxed Guide to memory_order_relaxed') state that WG21 left the post-C++11 wording ('should ensure that no out of thin air values are computed that circularly depend on their own computation') in the standard out of necessity despite knowing it is 'embarrassingly hand wavy' and insufficient. ([source](https://www.youtube.com/watch?v=cWkUqK71DZ0))

### `COMP-261` — constant_time_compilation (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** DO NOT assume LLVM IR select instructions guarantee branchless machine code without post-RA lowering protection
- **WHEN:** Authoring or auditing LLVM-compiled constant-time libraries targeting x86-64 or AArch64
- **WHY:** Standard IR select remains transparent to target-agnostic and backend optimization passes that can split paths or emit variable-latency conditional moves on tainted operands.
- **PROOF:** Trail of Bits LLVM Constant-Time Coding Support RFC documents IR select leaking via backend if-conversion/branching, motivating __builtin_ct_select expanded only post-register-allocation to CMOV/CSEL. ([source](https://blog.trailofbits.com/2025/12/02/introducing-constant-time-support-for-llvm-to-protect-cryptographic-code/))

### `COMP-269` — compiler_ir_lowering (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** DO NOT expand constant-time conditional-selection intrinsics into target IR prior to register allocation in LLVM backends.
- **WHEN:** Lowering branchless cryptographic selection primitives across target-independent LLVM optimization and instruction-selection pipelines.
- **WHY:** Mid-end and pre-RA machine passes treat generic `select` nodes as optimizable value choices, converting them into branches when heuristic cost models favor jumping.
- **PROOF:** Trail of Bits and LLVM developers ("Constant-Time Coding Support in LLVM") deferred `llvm.ct.select` expansion to Post-RA Expansion so `cmov`/`csel` survives optimizer lowering. ([source](https://llvm.org/devmtg/2025-10/slides/quick_talks/alexandre.pdf))

### `COMP-319` — smt_quantified_strings_uf (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:z3_smt`)
- **DON'T:** NEVER assume a quantified disjunction with a trivially satisfiable UF branch protects an SMT query from refutational unsoundness in adjacent string/regex terms.
- **WHEN:** Checking satisfiability of universally quantified formulas that combine uninterpreted functions with str.replace_re_all, str.at, and integer mod.
- **WHY:** Solver simplifications and string/quantifier interactions can still derive a false unsat verdict even when setting an uninterpreted function (e.g., n(y, "") = 0) vacuously satisfies the entire forall disjunction.
- **PROOF:** Z3Prover/z3#9943: Z3 returns false unsat on a quantified disjunction satisfiable via n(y, "") = 0 alongside str.replace_re_all/str.at/mod (sat in cvc5 --mbqi). ([source](https://github.com/Z3Prover/z3/issues/9943))

### `COMP-327` — concurrency_auto_traits (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** NEVER implement `Sync` for a lock-guard type `MutexGuard<T>` gated only on `T: Send` instead of `T: Sync`.
- **WHEN:** Writing `unsafe impl Sync` bounds for RAII guard or smart-pointer types that implement `Deref<Target = T>`.
- **WHY:** Sharing `&MutexGuard<T>` across multiple threads grants simultaneous `&T` access via `Deref`; when `T` is `Send` but `!Sync` (such as `Cell<i32>`), concurrent threads perform unsynchronized interior mutations and trigger an immediate data race.
- **PROOF:** rust-lang/rust/issues/41622 (`MutexGuard<Cell<i32>>` satisfied `Sync` because `MutexGuard<T>: Sync` required only `T: Send`, enabling unsynchronized `Cell::get`/`set` data races across `rayon::join` threads) ([source](https://github.com/rust-lang/rust/issues/41622))

### `COMP-363` — llvm_ir_pointer_semantics (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:z3_smt`)
- **DON'T:** NEVER infer a nonnull return or pointer attribute from a non-inbounds getelementptr whose base pointer is nonnull.
- **WHEN:** Propagating nonnull attributes in interprocedural analyses (like FunctionAttrs) across pointer arithmetic.
- **WHY:** Without the inbounds guarantee, pointer arithmetic can wrap or offset back to zero and legitimately evaluate to null (e.g., %arg + -8 when %arg is 8), causing downstream null-check elimination to miscompile.
- **PROOF:** LLVM Issue #91177: FunctionAttrs.cpp incorrectly infers nonnull on `getelementptr i8, ptr %arg, i64 -8` from a nonnull `%arg` because it lacks the inbounds constraint. ([source](https://github.com/llvm/llvm-project/issues/91177))

### `COMP-372` — linker_script_optimization (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** NEVER assume linker-script section boundary symbols (__start_* and __stop_*) denote distinct non-empty memory ranges during loop optimization.
- **WHEN:** Optimizing loops bounded by linker-synthesized __start_<section> and __stop_<section> symbols that may refer to an empty section.
- **WHY:** Because the optimizer assumes two distinct external symbols cannot share the same address, it can eliminate the initial loop guard (converting for into do-while) and dereference an empty linker section.
- **PROOF:** LLVM Issue #61173: Under `-O1` with lld linker scripts, iterating over an empty `soc_observer` section delimited by linker-generated `__start`/`__stop` symbols converts the `for` loop into a `do-while` loop and crashes at runtime. ([source](https://github.com/llvm/llvm-project/issues/61173))

### `COMP-402` — tnum_abstract_domain (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:z3_smt`)
- **DON'T:** DO NOT rely on intuitive bitmask identities for tnum multiplication or bitwise operators without formal domain proofs
- **WHEN:** Designing or optimizing tristate number (value/mask) arithmetic or bitwise transfer functions
- **WHY:** Tristate mask-value pairs interact non-monotonically under carry propagation and bit shifts, so unverified simplifications produce unsound bit assertions that fail to enclose concrete outputs.
- **PROOF:** "Semantics Verification and Efficient Implementations for Tristate Numbers" (CGO / arXiv) proving soundness gaps in tnum operators ([source](https://arxiv.org/html/2611.23584v1))

### `COMP-417` — polymorphism_and_bounds (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:lean4_math`)
- **DON'T:** DO NOT interpret `forall a. T[a]` as implicitly quantified only over `a` that make `T[a]` well-formed unless those implied constraints are tracked across every instantiation and subtyping step.
- **WHEN:** When designing polymorphic quantification over constrained type constructors or lifetime-bounded references (such as `&'a &'b T`).
- **WHY:** Unlike GADTs (which are well-formed for all parameters and simply uninhabited when invalid), constrained types are ill-formed unless side conditions hold; implicit well-formedness bounds are easily dropped during higher-ranked instantiation or subtyping, breaking soundness.
- **PROOF:** The comparison of constrained type constructors vs GADTs and the Rust implied-bounds soundness bug for lifetime-constrained `&'a T` references documented in src/nearly-universal.md. ([source](https://github.com/stedolan/counterexamples/blob/main/src/nearly-universal.md))

### `COMP-068` — rust_type_casts (`DIAMOND-S3` · `CRAFT` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** NEVER cast a raw slice pointer (`*const [T] as *const [U]`) expecting Rust to rescale the slice length metadata to match the byte size of the new element type.
- **WHEN:** Using `as` to cast raw slice pointers between element types of different sizes (`*const [u16] as *const [u8]`).
- **WHY:** Raw slice `as` casts preserve the element count metadata verbatim without adjusting for element width, silently truncating the viewed memory span when narrowing element size (or overshooting it when widening).
- **PROOF:** Rustonomicon `casts.md` raw slice cast example (`*const [u16] as *const [u8]` yields a slice covering only half the original memory). ([source](https://github.com/rust-lang/nomicon/blob/master/src/casts.md))

### `COMP-229` — kernel_reduction_performance (`DIAMOND-S3` · `CRAFT` · `CODE-PROVABLE:lean4_math`)
- **DON'T:** DO NOT use the kernel `decide` tactic on nested quantifiers over lists built with `List.insert` instead of constructor literals or `native_decide`.
- **WHEN:** When checking decidable propositions like `∀ x ∈ parts, ∀ y ∈ parts, x ++ y ∉ parts` with custom `Decidable` `match` instances (`decidableBex`/`decidableBall`).
- **WHY:** Kernel reduction evaluates `match` and `if a ∈ l then l else a :: l` expressions in `List.insert` slowly during `decide`, exhausting default heartbeats (requiring `set_option maxHeartbeats 600000`) even on a 7-element list where `native_decide` is fast.
- **PROOF:** leanprover/lean4#2564: `∀ (x) (_ : x ∈ parts) (y) (_ : y ∈ parts), x ++ y ∉ parts` is fast under `native_decide` but requires `set_option maxHeartbeats 600000` under `decide` on a 7-element `List.insert` list. ([source](https://github.com/leanprover/lean4/issues/2564))

### `COMP-231` — kernel_reduction_performance (`DIAMOND-S3` · `CRAFT` · `CODE-PROVABLE:lean4_math`)
- **DON'T:** DO NOT rely on `@[inline]` annotations on recursive list helpers to eliminate kernel `match`-reduction slowdowns under `decide`.
- **WHEN:** When marking functions containing `if`/`match` conditionals (like `@[inline] protected def List.insert`) that are later evaluated by `decide`.
- **WHY:** `@[inline]` optimizes compiled code used by `native_decide` (which runs fast on `parts`), but Lean's kernel reducer ignores compilation inlining during `decide`, still requiring `maxHeartbeats 600000` to reduce the unreduced `match` trees.
- **PROOF:** leanprover/lean4#2564: `@[inline] protected def List.insert` runs fast via `native_decide` on `parts`, yet `decide` on `parts` still blows past default heartbeats and needs `maxHeartbeats 600000`. ([source](https://github.com/leanprover/lean4/issues/2564))

### `COMP-316` — smt_parallel_solving (`DIAMOND-S3` · `CRAFT` · `CODE-PROVABLE:z3_smt`)
- **DON'T:** NEVER trust sat models returned under Z3 parallel.enable=True without re-evaluating every original assertion against the returned model.
- **WHEN:** Enabling parallel bitvector solving (set_option("parallel.enable", True)) on combined hash, rotation, and byte-range constraints.
- **WHY:** Parallel solving can emit sat models whose variable assignments blatantly violate explicit input range bounds (e.g., returning 0xf00039 for a variable constrained to ASCII hex digits).
- **PROOF:** Z3Prover/z3#7596: Z3 with parallel.enable=True returns sat with flag_1=0xf00039 and flag_d=0x3d despite explicit [0-9a-f] range assertions. ([source](https://github.com/Z3Prover/z3/issues/7596))

### `COMP-093` — cpp_placement_new_mmio_hardware (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER use placement new with constructing classes to bind C++ objects onto memory-mapped hardware device registers
- **WHEN:** When mapping peripheral devices (such as hardware timers) at fixed memory-mapped I/O addresses in embedded or driver code
- **WHY:** Placement new executes the class constructor against the target MMIO address, directly writing to and mutating live hardware register state instead of cleanly binding an init/access interface to pre-existing physical hardware.
- **PROOF:** C++ FQA [11.10] — placement new Timer(place) mutating memory-mapped hardware timer registers ([source](https://yosefk.com/c++fqa/dtor.html))

### `COMP-103` — cpp_oom_exception_recovery (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT rely on C++ operator new throwing exceptions as your sole mechanism for graceful out-of-memory recovery.
- **WHEN:** When building C++ applications expected to report OOM errors cleanly or survive memory exhaustion without crashing.
- **WHY:** C++ does not throw exceptions on stack overflow so recursive code still crashes hard, recovery logic inside catch blocks itself requires memory unless pre-reserved in advance, and exception unwinding obscures the failing call stack.
- **PROOF:** C++ FQA [16.6] (heap.html): lack of stack-overflow exceptions under recursion, unreserved memory needed in OOM catch blocks, and obscured call stacks ([source](https://yosefk.com/c++fqa/heap.html))

### `COMP-181` — error_handling_control_flow (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER introduce a try()-style error-propagation builtin that implicitly returns zero values from the enclosing function and delegates error wrapping to defer.
- **WHEN:** Designing error-handling syntax extensions for languages with multi-value returns and explicit error values.
- **WHY:** A try() builtin hides early-return control flow inside expressions, restricts usage strictly to functions whose final return parameter is error, forces preceding return values to zero values, and pushes error augmentation into disconnected defer blocks.
- **PROOF:** golang/go#32437 ("Proposal: A built-in Go error check function, try"), closed in issuecomment-512035919 after community design review. ([source](https://github.com/golang/go/issues/32437))

### `COMP-184` — compiler_frontend_tooling (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER gate breaking language semantics (such as loop-variable scoping or build-tag parsing) behind an alternate source file extension.
- **WHEN:** Migrating a language toolchain across incompatible semantic changes in existing compilers, build tools, and editor integrations.
- **WHY:** Build systems (go/build GoFiles lists), compiler drivers (go tool compile), and editor plugins hardcode the .go suffix, while older toolchains silently ignore unrecognized extensions—causing fractured builds, silent file omission, and broken IDE support.
- **PROOF:** golang/go#59968 ("cmd/go: add .ʕ◔ϖ◔ʔ as an alternate spelling of .go in file names"), illustrating suffix-based semantic splits for #57001 and #56010. ([source](https://github.com/golang/go/issues/59968))

### `COMP-204` — asan_stack_use_after_scope_false_positive (`DIAMOND-S3` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** NEVER treat Clang 15 AddressSanitizer stack-use-after-scope reports inside realloc or memcpy paths as definitive stack bugs without checking pointer provenance.
- **WHEN:** Upgrading large C++ codebases such as ClickHouse to Clang 15 with AddressSanitizer enabled on custom allocator or realloc paths.
- **WHY:** Clang 15 ASan interceptor and stack-size limit changes can trigger spurious stack-use-after-scope errors inside __asan_memcpy called from realloc on heap buffers whose target addresses lie ~8 GB away from the thread's bp and sp stack registers.
- **PROOF:** llvm/llvm-project#58633: Clang 15 ASan reports stack-use-after-scope in __asan_memcpy from Allocator::realloc at 0x7f151225d980 while bp is 0x7f16fbf4f4f0. ([source](https://github.com/llvm/llvm-project/issues/58633))

### `COMP-067` — rust_concurrency_memory_model (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:tla_dst_chaos`)
- **DON'T:** DO NOT assume Safe Rust prevents general race conditions (resource races or deadlocks), and NEVER rely on thread execution timing in `unsafe` code without controlling the scheduler/preemption.
- **WHEN:** Running multithreaded Rust under a normal OS scheduler where preemption is not controlled by the program.
- **WHY:** Preventing general race conditions is mathematically impossible without controlling preemption; while Safe Rust keeps resource races memory-safe, pairing an uncontrolled interleaving with `unsafe` code invariants (or omitting `Arc`/lifetime bounds) violates memory safety.
- **PROOF:** Rustonomicon `races.md` distinction between data races and general race conditions (noting RTIC preemption control vs. standard OS schedulers and `Arc<AtomicUsize>` lifetime requirements in `thread::spawn`). ([source](https://github.com/rust-lang/nomicon/blob/master/src/races.md))

### `COMP-069` — rust_type_casts (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:z3_smt`)
- **DON'T:** DO NOT assume `as` casts signal runtime corner-case failures or obey transitivity (`e as U1 as U2` implies `e as U2`), or treat safe integer-to-raw-pointer casts as safe to use.
- **WHEN:** Chaining `expr as Type` casts across numeric or raw-pointer types, or casting integers to raw pointers in safe Rust.
- **WHY:** True `as` casts are silently infallible at runtime—giving no indication on subtle corner cases—and non-transitive at the type level (`e as U2` may be rejected or differ from `e as U1 as U2`), while integer-to-pointer casts compile in safe code and fail catastrophically once dereferenced in `unsafe`.
- **PROOF:** Rustonomicon `casts.md` "Safety of casting" and "Transitivity" rules (`7u8 as bool` rejected statically, runtime casts infallible, `e as U1 as U2` non-transitive). ([source](https://github.com/rust-lang/nomicon/blob/master/src/casts.md))

### `COMP-170` — stdlib_synchronization_and_movability (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** NEVER wrap non-movable OS primitives like `pthread_mutex_t` inline inside movable language lock types without heap indirection.
- **WHEN:** Designing standard library `Mutex`, `RwLock`, or `Condvar` abstractions in a language with move-by-default value semantics.
- **WHY:** Primitives such as `pthread_mutex_t` cannot be relocated in memory after initialization, so embedding them directly in a movable struct violates their address-stability invariant; avoiding this forces `Box` heap allocation and pointer indirection on every lock and blocks `const` constructors for `static` locks.
- **PROOF:** rust-lang/rust#93740 (analysis of `pthread_mutex_t` non-movability forcing `Box` indirection and preventing `const` constructors in `std::sync`) ([source](https://github.com/rust-lang/rust/issues/93740))

### `COMP-176` — type_system_and_normalization (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:lean4_math`)
- **DON'T:** NEVER eagerly normalize type-level constant expressions or associated-type projections everywhere during typechecking before equality or layout demands it.
- **WHEN:** Resolving associated types (`<T as Trait>::AssocType`) and unevaluated const generics (`[T; {1+1}]`) in a compiler type checker.
- **WHY:** Eager normalization forces enclosing definitions to evaluate type-level constants they contain immediately, triggering cyclic dependency errors between a constant and its parent item—so severe that a one-line fix for #43408 breaks `libcore` compilation—whereas deferring normalization until type unification or miri/codegen layout avoids the cycle.
- **PROOF:** rust-lang/rust#60471 and #72219 (eager constant normalization cycle breaking `libcore` when attempting to fix #43408) ([source](https://github.com/rust-lang/rust/issues/60471))

### `COMP-182` — generic_stdlib_equality (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:python_math_sim`)
- **DON'T:** DO NOT use slices.Equal[T comparable] to compare slices that may contain floating-point NaNs when identical NaN positions should count as equal.
- **WHEN:** Comparing two []float32 or []float64 slices using Go's generic slices.Equal function.
- **WHY:** slices.Equal compares elements sequentially with the built-in == operator under the comparable constraint; because IEEE-754 NaN != NaN, any matching NaN pair causes Equal to short-circuit and return false, requiring slices.EqualFunc with custom NaN handling instead.
- **PROOF:** golang/go#45955 ("slices: new package to provide generic slice functions") explicitly documents on Equal[T comparable] that "Floating point NaNs are not considered equal." ([source](https://github.com/golang/go/issues/45955))

### `COMP-217` — typeclass_transparency_leak (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:lean4_math`)
- **DON'T:** DO NOT use a reducible or plain def type synonym to isolate a type from existing typeclass instances
- **WHEN:** When defining a type copy via 'def my_copy (E : Type*) := E' in Lean 4 to selectively omit instances (like Norm) present on the underlying type E.
- **WHY:** Typeclass synthesis can see through the def alias during pending-synthesis and projection resolution, erroneously caching and synthesizing the underlying type's Norm instance on 'my_copy E →L[𝕜] my_copy E' even though no Norm instance was registered for my_copy.
- **PROOF:** leanprover/lean4#9077: In Lean 4.21.0-rc3 with Mathlib, '#synth Norm (my_copy E →L[𝕜] my_copy E)' succeeds despite my_copy E lacking a Norm instance, corrupting Riemannian metric formalizations. ([source](https://github.com/leanprover/lean4/issues/9077))

### `COMP-228` — build_tool_security (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** NEVER execute `lake update` on an untrusted or uninspected `lakefile.toml` that contains `[[require]]` `path` entries.
- **WHEN:** When cloning, auditing, or building third-party Lean 4 repositories on Lean v4.13.0-rc4.
- **WHY:** A malicious `lakefile.toml` can pair any target `path` outside `.lake` with a mismatched `name` field, causing `lake update` to delete arbitrary local directories on disk while reporting a package-name error.
- **PROOF:** leanprover/lean4#5876: issue confirms `lake update` can be made to delete any path outside `.lake` using a malicious `lakefile.toml` with a `name` error on a `[[require]]` `path`. ([source](https://github.com/leanprover/lean4/issues/5876))

### `COMP-235` — typeclass_synthesis (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:lean4_math`)
- **DON'T:** DO NOT treat an `abbrev TypeMax` plus a `(priority := high)` instance as a complete fix for `Type max a b` synthesis failures.
- **WHEN:** When downstream Lean 4 goals still normalize or appear syntactically as `Type max a b` rather than `TypeMax.{a, b}`.
- **WHY:** Although `inferInstance` succeeds directly on `HLOS.{a} (TypeMax.{a, b})`, contexts that expose raw `Type max a b` still trigger `max a b =?= max a ?u` unification against the base instance and fail synthesis.
- **PROOF:** leanprover/lean4#2297: despite `instance (priority := high) HLOS_max' : HLOS.{a} (TypeMax.{a, b})`, mathlib4 still hits failing syntheses of `HLOS.{a} (Type max a b)`. ([source](https://github.com/leanprover/lean4/issues/2297))

### `COMP-259` — fhe_compiler_inputset_overflow (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:z3_smt`)
- **DON'T:** NEVER size FHE compiler integer bit-widths solely from sample input-sets without worst-case range proofs
- **WHEN:** Compiling high-level arithmetic programs to FHE circuits (such as Concrete or HEIR) using calibration datasets
- **WHY:** FHE runtimes do not trap on integer overflow; any production input exceeding the profiled intermediate range (such as int8*int8 products) silently wraps modulo the allocated plaintext bit-width.
- **PROOF:** Zama Concrete documentation and compiler bug reports show that incomplete profiling input-sets or signed/unsigned MLIR lowering flaws cause silent integer overflow and ciphertext corruption in production. ([source](https://docs.zama.org/concrete-ml/developers/debug_support_submit_issues))

### `COMP-262` — constant_time_verification (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** NEVER certify source-level constant-time C/Rust code without analyzing lowered IR and compiled target binaries
- **WHEN:** Auditing cryptographic codebases across compiler upgrades or target architecture changes
- **WHY:** Source audits miss compiler-synthesized control flow because constant-time invariants are non-compositional across optimization passes and ISA backends.
- **PROOF:** CT-LLVM (University of Waterloo) demonstrated large-scale automated detection of tainted IR select instructions and insecure machine code introduced after source-level constant-time authoring. ([source](https://uwspace.uwaterloo.ca/bitstreams/795c5a90-ec0e-4ad6-b905-e837e9189c09/download))

### `COMP-265` — speculative_constant_time (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** DO NOT deploy unhardened conditional memory loads in cryptographic boundaries without speculative load hardening or formal SCT typing
- **WHEN:** Compiling high-assurance cryptographic primitives for speculative out-of-order CPU pipelines
- **WHY:** Standard sequential constant-time type systems ignore transient control-flow paths; only data-flow poisoning (SLH) or speculative information-flow verification bounds transient leaks.
- **PROOF:** Speculative constant-time frameworks using Jasmin/Coq value-dependent information-flow types and LightSLH (USENIX Security) eliminate speculative cache leakage with verified masking. ([source](https://repository.ubn.ru.nl/bitstream/handle/2066/318170/318170.pdf?sequence=1))

### `COMP-271` — verified_extraction_tcb (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** DO NOT treat C, Go, or Rust code extracted from Fiat-Crypto outside verified backends like Bedrock2 as end-to-end semantics-preserving.
- **WHEN:** Deploying Coq-synthesized finite-field arithmetic emitted through unverified pretty-printers and C integer-cast rules.
- **WHY:** Unverified emitters assume C/Rust integer-promotion and wrap-around semantics match Coq's mathematical integers, risking silent UB or carry-truncation mismatches.
- **PROOF:** Fiat-Crypto backend architecture notes document that code emitters outside Bedrock2 lack end-to-end Coq proofs for integer-size casts and target-language semantics. ([source](https://github.com/mit-plv/fiat-crypto))

### `COMP-274` — smt_oracle_soundness (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:z3_smt`)
- **DON'T:** DO NOT rely on a single uncertified SMT solver's `unsat` verdict as ground truth for cryptographic equivalence without proof reconstruction.
- **WHEN:** Running auto-active verifiers (`Vale`, `ct-verif`, `Picus`, `QED2`) over bit-vectors, arrays, and nonlinear arithmetic.
- **WHY:** Theory-solver or preprocessor bugs in Z3/cvc5 can return false `unsat` on satisfiable attack formulas, silently certifying broken assembly or under-constrained circuits.
- **PROOF:** Studies on SMT oracle reliability in program verifiers show bit-vector and nonlinear theory bugs in Z3/cvc5 compromise end-to-end soundness unless proof-producing checkers (e.g., eDRAT) verify verdicts. ([source](https://arxiv.org/html/2611.05668))

### `COMP-278` — type_soundness_table_growth (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** NEVER commit a table resize or leave uninitialized sentinel nulls in a non-nullable reference table when a resource-limiter call hook errors during table.grow.
- **WHEN:** Growing runtime-managed reference tables with non-nullable element types under fallible host hooks.
- **WHY:** A call-hook error after partial growth leaves null references inside a table statically typed as non-nullable, violating type soundness and causing a host segfault when compiled code dereferences those entries without null checks.
- **PROOF:** RUSTSEC-2026-0636 (GHSA-3w86-2w25-m799) in wasmtime ([source](https://github.com/rustsec/advisory-db/blob/main/crates/wasmtime/RUSTSEC-2026-0636.md))

### `COMP-283` — serialization_memory_amplification (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** NEVER clone or embed full type-signature metadata inside every nested node of a deserialized dynamic value AST without sharing or enforcing an allocation budget.
- **WHEN:** Deserializing untrusted nested wire formats (e.g., D-Bus/GVariant Value trees) into dynamically typed container representations.
- **WHY:** Each small nested container duplicates its parent/self signature string or AST metadata, enabling ~1,000x memory amplification (1 MiB wire input expanding to 1 GiB heap) and panicking when mismatched runtime struct arities are converted into fixed-size tuples.
- **PROOF:** RUSTSEC-2026-0741 (GHSA-v9rf-3vmw-55xv / zbus#2273) in zvariant: per-container signature copies amplify 1 MiB of input to 1 GiB of RAM. ([source](https://github.com/rustsec/advisory-db/blob/main/crates/zvariant/RUSTSEC-2026-0741.md))

### `COMP-287` — ffi_ownership_aliasing (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** NEVER implement `Clone` or `try_clone` on an FFI context via a C shallow-copy primitive without rejecting owned sub-pointers, mid-stream states, and re-applying excluded limits.
- **WHEN:** Exposing context duplication for opaque C structs that may hold owned dictionaries, active stream state, or non-copied resource limits.
- **WHY:** Shallowly duplicating the C struct aliases raw pointers to owned dictionaries into a double-free on drop, leaves mid-frame clones resuming on uninitialized stream state, and silently strips safety caps like `WindowLogMax`.
- **PROOF:** RUSTSEC-2026-0404 (zstd-rs commit cee6529b / PR #384) in zstd_safe::DCtx::try_clone. ([source](https://github.com/rustsec/advisory-db/blob/main/crates/zstd-safe/RUSTSEC-2026-0404.md))

### `COMP-329` — abi_and_linking (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** NEVER treat `#[no_mangle]` symbols as safe to call across Rust crates when linkers can silently resolve duplicate symbol names to an incompatible signature.
- **WHEN:** Linking multiple static or dynamic libraries where unmangled symbol names bypass compiler type-encoded name mangling.
- **WHY:** Static and dynamic linkers match unmangled symbols purely by string name (often picking the first library), so an unmangled function with an incompatible parameter or return type silently shadows another crate's definition and breaks type safety without `unsafe`.
- **PROOF:** rust-lang/rust/issues/28179 (crates `one` and `two` both export `#[no_mangle] pub fn convert` taking `&'static i32` vs `&'static f32`; linking both silently calls `one::convert` from `two::convert(&X)` and reinterprets `f32` bits as `i32`) ([source](https://github.com/rust-lang/rust/issues/28179))

### `COMP-345` — definitional_equality_performance (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:lean4_math`)
- **DON'T:** NEVER defer universe-level canonicalization until after syntactic equality or structure-eta fast paths in a definitional equality checker.
- **WHEN:** Checking definitional equality of polymorphic terms instantiated with algebraically equivalent but syntactically distinct universe levels (e.g., max u v vs max v u).
- **WHY:** Syntactic comparison rejects {max v u} != {max u v} before normalization runs, causing the checker to miss the identical-head fast path and recursively unfold massive proof/data terms, triggering orders-of-magnitude slowdowns or timeouts.
- **PROOF:** leanprover/lean4#12102: Universe normalization is too late to prevent unfolding in defeq check — B.toA bar.{max v u} = B.toA bar.{max u v} misses fast path and unfolds bar, inflating kernel heartbeats from 97 to 114,901. ([source](https://github.com/leanprover/lean4/issues/12102))

### `COMP-346` — universe_polymorphism_normalization (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:lean4_math`)
- **DON'T:** NEVER omit the identity imax 1 u = u from universe-level normalization in dependent type theories with impredicative Prop (Sort 0).
- **WHEN:** Normalizing impredicative function universe levels (imax) for Pi types whose domain lives in Type 0 (Sort 1) during elaboration or kernel conversion.
- **WHY:** Since imax 1 0 = 0 and imax 1 (v+1) = v+1, failing to simplify imax 1 u to u breaks syntactic/level equality for auto-generated recursor auxiliaries like .below, triggering spurious application type mismatches.
- **PROOF:** leanprover/lean4#7096: Normalization of imax 1 u — missing imax 1 u -> u causes inductive Bar with Foo Bar := Unit -> Bar to fail generating .below due to Sort (max 1 u) vs Sort (max (max 1 (imax 1 u)) 1 u) mismatch. ([source](https://github.com/leanprover/lean4/issues/7096))

### `COMP-348` — higher_order_unification_performance (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:lean4_math`)
- **DON'T:** NEVER discard or reset transient unification memoization caches between pairwise argument unification and head-constant unfolding when metavariables are present.
- **WHEN:** Solving higher-order unification goals f a1 .. an =?= f b1 .. bn containing metavariables, especially across nested typeclass projections like Field/CommRing -> Mul.
- **WHY:** Unfolding f exposes the same arguments a_i and b_i across multiple levels, so clearing the transient metavariable cache forces identical sub-unifications to be recomputed repeatedly, causing exponential blowups and deterministic timeouts.
- **PROOF:** leanprover/lean4#10414: Exponential slowness in unification when there are metavariables — resetting the transient cache between argument unification and head unfolding forces repeated subgoals a_i =?= b_i to re-run from scratch. ([source](https://github.com/leanprover/lean4/issues/10414))

### `COMP-349` — tactic_axiom_hygiene (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:lean4_math`)
- **DON'T:** NEVER emit Classical.em inside case-splitting tactics on ite or dite expressions that already carry an explicit Decidable witness.
- **WHEN:** Implementing proof-state splitting tactics over decidable conditional expressions (ite/dite) in a constructive or axiom-audited proof assistant.
- **WHY:** Falling back to Classical.em ignores the constructive Decidable witness embedded in the term, silently tainting computable or axiom-free theorems with Classical.choice, propext, and Quot.sound.
- **PROOF:** leanprover/lean4#2414: RFC: avoid using Classical.em to split ifs — split on (if n = 0 then 0 else 0) = 0 injects [Classical.choice, Quot.sound, propext] despite Nat equality having a Decidable instance. ([source](https://github.com/leanprover/lean4/issues/2414))

### `COMP-350` — runtime_representation_soundness (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:lean4_math`)
- **DON'T:** NEVER keep generated constructors, projections, or eliminators computable when overriding an inductive type's runtime representation, or permit @[implemented_by] on regular inductive projections.
- **WHEN:** Decoupling a type's logical proof-friendly model from an optimized or coinductive runtime memory representation via FFI/representation attributes.
- **WHY:** Default compiled constructors, projections, and casesOn assume the logical inductive's memory layout; running them against an overridden runtime representation causes type-confused memory reads unless marked noncomputable and explicitly replaced.
- **PROOF:** leanprover/lean4#9508: RFC: @[override_repr] attribute — overriding runtime representation of InfiniteList with InfiniteListImpl invalidates default constructor/projection layouts and requires noncomputable defaults plus unsafeCast. ([source](https://github.com/leanprover/lean4/issues/9508))

### `COMP-351` — elaborator_variable_binding (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:lean4_math`)
- **DON'T:** NEVER assume local let-binding abstraction across nested dependent if-then-else (dite) proof branches preserves closedness before kernel declaration checking.
- **WHEN:** Compiling or elaborating functions with shadowed or deeply nested let bindings interleaved with dependent if-then-else branches that bind proof witnesses.
- **WHY:** Improper fvar abstraction across shadowed let bindings and dependent dite hypothesis binders leaves dangling free variables in the elaborated Expr, causing the kernel to reject valid user definitions.
- **PROOF:** leanprover/lean4#4375: Bug with nested ifs and lets — getHexDigit? with three nested let bindings and dependent if h : n < 16 branches fails with (kernel) declaration has free variables. ([source](https://github.com/leanprover/lean4/issues/4375))

### `COMP-360` — gc_host_ffi_rooting (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** NEVER return a LIFO-scoped GC root handle that aliases the raw rooting-table index of a long-lived OwnedRooted or ManuallyRooted handle during downcast.
- **WHEN:** Designing host FFI APIs that downcast or project owned or manual garbage-collected references into scoped handles.
- **WHY:** Sharing the same rooting slot decouples handle lifetime from slot ownership, allowing slot reuse or unrooting to leave the derived handle pointing to freed memory or an unrelated GC object, causing host panics or GC heap corruption.
- **PROOF:** bytecodealliance/wasmtime GHSA-5465-gf7f-ghgp ([source](https://github.com/bytecodealliance/wasmtime/security/advisories/GHSA-5465-gf7f-ghgp))

### `COMP-371` — x86_64_variadic_abi (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** NEVER assume va_arg lowering on x86_64 works when a va_list pointer parameter is spilled to and reloaded from an alloca stack slot.
- **WHEN:** Emitting or lowering LLVM IR that spills a va_list pointer argument through a stack alloca before passing it to va_arg on x86_64.
- **WHY:** Backend x86_64 va_arg lowering mishandles the reloaded pointer indirection from the stack alloca, dereferencing uninitialized stack data instead of the caller's va_list structure.
- **PROOF:** LLVM Issue #141361: Storing `ptr %0` (`va_list`) into `alloca ptr`, reloading `%2`, and calling `va_arg ptr %2, i64` miscompiles on x86_64 and segfaults reading uninitialized stack memory (`0x100000000000011`), while direct `va_arg ptr %0, i64` succeeds. ([source](https://github.com/llvm/llvm-project/issues/141361))

### `COMP-377` — cpp_consteval_semantics (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** NEVER allow a non-consteval lambda returned from a consteval function to invoke a consteval callee at runtime without enforcing constant evaluation.
- **WHEN:** Type-checking and codegen of nested lambdas where an immediate consteval outer lambda returns a non-consteval inner lambda referencing an immediate function.
- **WHY:** Because consteval functions have no runtime symbol or address, failing to reject or immediate-escalate the indirect call outside a manifestly constant-evaluated context produces an unresolvable runtime PLT call and linker error.
- **PROOF:** LLVM Issue #183415: Clang 22.1.0 accepts a `consteval` lambda returning a non-`consteval` lambda `[](int x){ f(x); }` calling `consteval void f(int)`, emitting a PLT call to `f` when called with runtime `x = 42` and failing at link time. ([source](https://github.com/llvm/llvm-project/issues/183415))

### `COMP-383` — tail_call_optimization (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** NEVER perform tail-call optimization (TCO) between functions whose calling conventions have incompatible caller-saved and callee-saved register sets.
- **WHEN:** Lowering sibling or tail calls when caller and callee differ in register-preservation calling conventions (such as no_caller_saved_registers).
- **WHY:** A tail jump transfers control without running the caller's epilogue to restore preserved registers, allowing a callee with a broader volatile register set to clobber registers the caller promised to preserve.
- **PROOF:** LLVM Issue #52734: Functions marked `no_caller_saved_registers` must imply no TCO because tail-calling across mismatched volatile/nonvolatile register conventions breaks register preservation. ([source](https://github.com/llvm/llvm-project/issues/52734))

### `COMP-393` — jit_ir_passes (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** DO NOT run Global Value Numbering or Sparse Conditional Constant Propagation without preserving side-effect and speculation dependencies on every eliminated guard
- **WHEN:** implementing GVN, SCCP, or type lowering passes in an optimizing JS JIT compiler
- **WHY:** Eliminating a seemingly redundant check based on constant propagation or value equivalence removes the runtime bailout guard that catches unexpected type transitions on re-entrant paths.
- **PROOF:** Phrack architectural analysis of JS JIT logic bugs maps how GVN, SCCP, and type lowering break speculative invariants when eliminated guards mask runtime type divergence. ([source](https://phrack.org/issues/70/exploiting-logic-bugs-in-javascript-jit-engines))

### `COMP-398` — js_elements_kind_aliasing (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** DO NOT reuse pre-callback PACKED_SMI_ELEMENTS or unboxed backing-store assumptions after any user callback, valueOf, or toString coercion
- **WHEN:** compiling array built-ins (sort, fill, pop) or implicit coercions on packed arrays
- **WHY:** User callbacks or coercion hooks can transition the array from PACKED_SMI_ELEMENTS to PACKED_ELEMENTS or shrink its backing store mid-operation, causing type confusion on subsequent writes.
- **PROOF:** V8 array-builtin security audits demonstrate callback-induced transitions between PACKED_SMI_ELEMENTS and PACKED_ELEMENTS bypassing post-callback element-kind re-checks. ([source](https://xia0.sh/blog/visit-the-map/visit-the-map))

### `COMP-399` — js_wasm_boundary (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** NEVER trust JS-side speculative type feedback across the JavaScript-to-WebAssembly import/export boundary without explicit runtime marshaling guards
- **WHEN:** inlining or fast-calling WebAssembly functions directly from JIT-compiled JavaScript
- **WHY:** Semantic discrepancies between dynamic JS value representations and strict Wasm linear-memory/value-type contracts cause interpreter-vs-JIT divergence and memory corruption at the ABI boundary.
- **PROOF:** arXiv research on Weaver (cross-boundary JS-WebAssembly fuzzing in SpiderMonkey and JSC) uncovered subtle semantic bugs spanning JS JIT speculation and Wasm runtime contracts. ([source](https://arxiv.org/html/2603.18789v1))

### `COMP-403` — ebpf_domain_coupling (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:z3_smt`)
- **DON'T:** NEVER verify eBPF interval-bounds and tnum-bitmask transfer functions in isolation without checking cross-domain reduction
- **WHEN:** Auditing verifier passes that combine signed/unsigned min-max intervals with tristate tnum bitmasks
- **WHY:** Reconciling refined intervals with tnum masks can invert or narrow bounds inconsistently when one domain encodes constraints the coupled reduction step assumes are impossible.
- **PROOF:** "Fixing Latent Unsound Abstract Operators in the eBPF Verifier of the Linux Kernel" (SAS) modular verification analysis ([source](https://par.nsf.gov/servlets/purl/10651959))

### `COMP-406` — initialization_soundness (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:lean4_math`)
- **DON'T:** DO NOT treat final or non-nullable fields as guaranteed-initialized inside methods reachable from a constructor, or allow this to escape via calls or exceptions before all fields are assigned.
- **WHEN:** When designing non-null or final-field initialization rules for imperative constructors, or auditing code that passes this to helpers or throws during construction.
- **WHY:** Imperative objects are allocated blank and populated sequentially, so any method invocation or caught exception holding this during construction can observe uninitialized zero/null values in supposedly immutable final or non-nullable fields.
- **PROOF:** Joshua Rosen's Kotlin counterexample where init calls this.crash() before assigning val nonNull: String (crashing on a non-nullable field), and the Java Ex.leak(this) counterexample leaving final int thing uninitialized after catching RuntimeException (src/under-construction.md). ([source](https://github.com/stedolan/counterexamples/blob/main/src/under-construction.md))

### `COMP-410` — type_inference_scoping (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:lean4_math`)
- **DON'T:** NEVER allow unification or type-family constraint solving inside a higher-rank polymorphic scope to unify an outer inference variable with a type mentioning the locally bound rigid variable.
- **WHEN:** When implementing type inference alongside higher-rank polymorphism, existential patterns, GADTs, or type families.
- **WHY:** If an outer variable's inferred type captures a locally quantified skolem variable directly or inside a type family application, the resulting ill-scoped type crashes later compiler passes or creates soundness holes such as polymorphic references.
- **PROOF:** Simon Peyton Jones's GHC Haskell counterexample using MultiParamTypeClasses and TypeFamilies (let g :: C (F a) => a -> Int) inside higher-rank h, triggering an internal compiler error in Core Lint (src/scope-escape.md). ([source](https://github.com/stedolan/counterexamples/blob/main/src/scope-escape.md))

### `COMP-266` — constant_time_compilation (`SCAR-S2` · `CRAFT` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** NEVER disable compiler constant-time protections or rely on volatile hacks without verifying the emitted assembly across optimization levels
- **WHEN:** Configuring build flags (-O2/-O3/LTO) for C/C++ cryptographic modules without dedicated compiler intrinsics
- **WHY:** Higher optimization and link-time optimization passes apply cross-procedural constant propagation and path splitting that undo local inline obfuscations or volatile barriers.
- **PROOF:** Geimer & Maurice (arXiv:2507.06112) and LLVM constant-time RFC findings show compiler flag variations and mid-end passes silently reintroduce secret-dependent branches across optimization tiers. ([source](https://discourse.llvm.org/t/rfc-constant-time-coding-support/87781))

### `COMP-295` — dynamic_symbolic_execution (`SCAR-S2` · `CRAFT` · `CODE-PROVABLE:zk_circuit_poc`)
- **DON'T:** NEVER rely on standalone coverage-driven symbolic exploration alone to detect multi-transaction state corruption or threshold bugs that reuse already-explored branches.
- **WHEN:** Running automated symbolic execution (such as Manticore standalone mode) on smart contracts to verify multi-transaction invariants without scripted call sequences.
- **WHY:** Standalone DSE halts adding symbolic transactions as soon as a new transaction fails to explore new control-flow paths, and stops extending paths after any revert. Bugs requiring multiple identical-path calls (such as repeated add() accumulations) are silently missed unless explicitly scripted.
- **PROOF:** running-under-manticore.md documents that standalone Manticore stops adding symbolic transactions once no new paths are explored and does not continue after a failing/reverting transaction. ([source](https://github.com/crytic/building-secure-contracts/blob/master/program-analysis/manticore/running-under-manticore.md))

### `COMP-296` — symbolic_execution_oracles (`SCAR-S2` · `CRAFT` · `CODE-PROVABLE:zk_circuit_poc`)
- **DON'T:** NEVER evaluate exploit reachability across m.all_states without filtering to m.ready_states, nor evaluate DoS or assertion-failure properties solely on m.ready_states.
- **WHEN:** Writing custom Manticore Python verification scripts that inspect symbolic blockchain states to detect exploit conditions or unexpected reverts.
- **WHY:** m.all_states mixes surviving non-reverting states (m.ready_states) with aborted states that hit REVERT or INVALID (m.killed_states). Querying exploits over all_states yields false positives from transactions that reverted on-chain, while ignoring killed states blinds the check to forced-revert DoS paths.
- **PROOF:** getting-throwing-paths.md and exercise1.md distinguish m.ready_states (alive non-reverting states required to confirm free-token exploits) from killed states that reached REVERT/INVALID. ([source](https://github.com/crytic/building-secure-contracts/blob/master/program-analysis/manticore/getting-throwing-paths.md))

### `COMP-297` — property_based_fuzzing (`SCAR-S2` · `CRAFT` · `CODE-PROVABLE:zk_circuit_poc`)
- **DON'T:** NEVER replace unclamped fuzz-target functions solely with modulo-clamped wrappers (MIN + x % (MAX - MIN)) to avoid reverts without retaining an unclamped entrypoint.
- **WHEN:** Optimizing Echidna fuzzing throughput by narrowing large uint256 input domains with modulo arithmetic instead of require() filters.
- **WHY:** While modulo clamping eliminates high revert rates and accelerates happy-path exploration, it makes every out-of-range input unreachable to the fuzzer, silently hiding integer overflows, boundary bypasses, and missing-require bugs in production code.
- **PROOF:** fuzzing_tips.md warns that modulo input filtering prevents code paths from being tested unless both unclamped operation(uint256) and clamped safeOperation(uint256) are exposed. ([source](https://github.com/crytic/building-secure-contracts/blob/master/program-analysis/echidna/fuzzing_tips.md))

### `COMP-298` — smart_contract_fuzzing_configuration (`SCAR-S2` · `CRAFT` · `CODE-PROVABLE:zk_circuit_poc`)
- **DON'T:** NEVER rely on Echidna's testMode: "overflow" to detect arithmetic wrapping bugs in smart contracts compiled with Solidity <0.8.0.
- **WHEN:** Auditing or fuzzing legacy Solidity codebases (<0.8.0) using automated overflow-detection fuzzer test modes.
- **WHY:** Echidna's overflow test mode depends on Solidity >=0.8.0 checked-arithmetic traps and is unavailable on <0.8.0 contracts where arithmetic silently wraps without reverting, yielding zero findings even when overflows are trivially exploitable.
- **PROOF:** configuration.md explicitly notes that testMode "overflow" is only available in Solidity 0.8.0 or greater. ([source](https://github.com/crytic/building-secure-contracts/blob/master/program-analysis/echidna/configuration.md))

### `COMP-299` — property_based_fuzzing (`SCAR-S2` · `CRAFT` · `CODE-PROVABLE:zk_circuit_poc`)
- **DON'T:** NEVER write Echidna echidna_* invariant functions that either mutate state expecting persistence across calls or perform operations that can revert on valid reachable states.
- **WHEN:** Authoring Solidity property predicates (echidna_*) for property-based smart contract fuzzing.
- **WHY:** Echidna discards all state side-effects produced inside a property check after evaluating it, while treating any thrown error or revert inside an echidna_* function as a violated invariant—turning benign property reverts into false-positive failures and stateful property updates into no-ops.
- **PROOF:** how-to-test-a-property.md states that Echidna discards side-effects when calling a property and reports any transaction leading a property to return false or throw an error. ([source](https://github.com/crytic/building-secure-contracts/blob/master/program-analysis/echidna/introduction/how-to-test-a-property.md))

### `COMP-315` — smt_floating_point_tactics (`SCAR-S2` · `CRAFT` · `CODE-PROVABLE:z3_smt`)
- **DON'T:** DO NOT bypass the default floating-point bit-blasting tactic with (check-sat-using smt) on QF_FP formulas distinguishing +zero and -zero.
- **WHEN:** Solving IEEE-754 floating-point queries involving fp.max/fp.min signed-zero edge cases and equality (=) vs distinct.
- **WHY:** Invoking the raw smt tactic without FPA bit-blasting can conflate +zero and -zero under fp.max(-zero, +zero), returning sat with x = +zero despite explicit assertions requiring x = -zero and (distinct x +zero).
- **PROOF:** Z3Prover/z3#4843: (check-sat-using smt) returns an invalid model (x = +zero) for (= x (fp.max -zero +zero)) and (= x -zero) and (distinct x +zero). ([source](https://github.com/Z3Prover/z3/issues/4843))

### `COMP-317` — smt_tactic_goal_api (`SCAR-S2` · `CRAFT` · `CODE-PROVABLE:z3_smt`)
- **DON'T:** NEVER call Z3_goal_convert_model() on a Z3_goal unless you created that goal with models_enabled=true and tracked that invariant externally.
- **WHEN:** Using Z3's C/C++ tactic-and-goal API to apply tactics and convert subgoal models back to original variables.
- **WHY:** Z3 provides no public API to inspect whether a goal has model generation enabled and silently converts against a missing or disabled model converter, returning corrupted garbage models instead of raising Z3_INVALID_ARG.
- **PROOF:** Z3Prover/z3#12540: Z3_goal_convert_model() silently produces garbage when the goal lacks /*models=*/true, with no public API to query the flag. ([source](https://github.com/Z3Prover/z3/issues/12540))

### `COMP-318` — smt_bindings_memory_management (`SCAR-S2` · `CRAFT` · `CODE-PROVABLE:z3_smt`)
- **DON'T:** NEVER assume repeatedly creating and calling Dispose() on managed Z3 Context instances frees all native memory, nor that reusing one Context across queries is side-effect-free.
- **WHEN:** Running high-volume SMT solving loops in managed language bindings (such as .NET C# Z3.Context) across hundreds of thousands of queries.
- **WHY:** Disposing Context objects in a tight loop leaks gigabytes of native working set despite GC.Collect(), while reusing a single Context carries over internal solver state that can induce non-termination on later queries.
- **PROOF:** Z3Prover/z3#5043: 100,000 Context create/Dispose cycles leak ~12 GB in .NET despite GC.Collect(), whereas Context reuse triggers cross-query non-termination. ([source](https://github.com/Z3Prover/z3/issues/5043))

### `COMP-064` — language_design (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** Do not design or demand C++ to abolish all undefined behavior, implementation-defined behavior, and portability differences to emulate one fixed virtual machine (e.g., 32-bit x86 Linux) forever.
- **WHEN:** When proposing C++ language semantics intended to guarantee identical low-level execution across every platform.
- **WHY:** Unlike fully virtualized languages, C++ is built to expose underlying hardware rather than completely abstract it away; forcing C++ to lock into one legacy hardware model breaks its core systems-programming purpose and hardware portability.
- **PROOF:** Chandler Carruth at CppCon 2016 ("Garbage In, Garbage Out") recounts debating Dan's demand for zero UB/implementation-defined behavior matching an old 32-bit x86 Linux machine forever, noting C++ exposes hardware rather than abstracting it completely away. ([source](https://www.youtube.com/watch?v=yG1OZ69H_-o))

### `COMP-072` — undefined_behavior (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** Do not dismiss Undefined Behavior sanitizers and contract-checking tools on the assumption that platform owners can just define every hardware behavior directly.
- **WHEN:** When building software on a known target platform and deciding whether to invest in sanitizers and static/dynamic UB tooling.
- **WHY:** Focusing purely on low-level hardware semantics ignores programming-language contracts; without sanitizers and contract-checking tools, out-of-contract programmer mistakes remain undetected regardless of how well the hardware platform is defined.
- **PROOF:** Chandler Carruth at CppCon 2016 ("Garbage In, Garbage Out") critiques game developer Jonathan Blow's claim that platforms do not need UB sanitizers if they define hardware behavior, explaining it loses sight of the programming language level. ([source](https://www.youtube.com/watch?v=yG1OZ69H_-o))

### `COMP-075` — cpp_const_template_code_bloat (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER instantiate heavy C++ templates separately across const T* and T* (or const-qualified vs. unqualified type parameters) without checking binary size impact.
- **WHEN:** Compiling template containers and algorithms with both const-qualified and non-const type arguments in size-constrained C++ binaries.
- **WHY:** C++ treats T* and const T* as distinct types during template instantiation, causing the compiler to generate and emit duplicate copies of identical machine code under separate mangled symbols for every const variant.
- **PROOF:** C++ FQA [18.2] & [18.10]: instantiating std::vector or member templates over const and non-const pointer types emits duplicate symbol-table functions containing identical assembly code. ([source](https://yosefk.com/c++fqa/const.html))

### `COMP-097` — cpp_manual_heap_external_fragmentation (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER rely on uncompacted bare-pointer new/delete allocations across long-running production processes with mixed object sizes
- **WHEN:** When engineering C++ services intended for long or unlimited uptime under continuous dynamic heap churn
- **WHY:** Without managed pointers capable of heap compaction, freed gaps too small for subsequent allocation requests accumulate between live objects (external memory fragmentation), exhausting usable heap space despite ample aggregate free bytes.
- **PROOF:** C++ FQA [16.1] — external memory fragmentation under new/delete in long-uptime production systems ([source](https://yosefk.com/c++fqa/heap.html))

### `COMP-107` — cpp_exception_binary_bloat (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT enable C++ exception support in resource-constrained systems assuming unused exceptions carry zero cost.
- **WHEN:** When targeting memory- or code-size-constrained environments, even when user code never writes try, catch, or throw.
- **WHY:** Compiler exception machinery emits large unwinding tables and implicit cleanup code that inflate executable size and add runtime overhead even if no exception is ever raised, while intermediate functions still require resource cleanup logic that can trigger secondary errors.
- **PROOF:** C++ FQA [17.1] (exceptions.html): executable code-size and runtime overhead observed with exception support enabled even when exceptions are never raised or mentioned ([source](https://yosefk.com/c++fqa/exceptions.html))

### `COMP-108` — cpp_fallible_constructor_zombies (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT perform complex fallible initialization inside C++ constructors expecting clean, readable error recovery.
- **WHEN:** When object creation can fail (such as opening files or acquiring external resources) or member constructors can throw.
- **WHY:** Constructors cannot return error codes, catching exceptions from member initializers requires convoluted function-try-block colon syntax, and non-throwing alternatives like std::ofstream force every caller to check a zombie validity flag.
- **PROOF:** C++ FQA [17.2] (exceptions.html): zombie std::ofstream pattern requiring validity checks and convoluted colon syntax for catching member constructor exceptions ([source](https://yosefk.com/c++fqa/exceptions.html))

### `COMP-115` — cpp_exception_contract_bug_masking (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT throw exceptions to handle programmer contract bugs like illegal null pointers or differentiate errors solely via data members.
- **WHEN:** When enforcing caller preconditions in C++ APIs or structuring catch blocks across subsystems.
- **WHY:** Throwing on an illegal caller invariant leaves the defective call site unfixed while disguising a bug as a runtime error, and classifying errors by exception data members forces catch blocks to intercept unhandleable errors and rethrow.
- **PROOF:** C++ FQA [17.10] (exceptions.html): confusing illegal null-pointer bugs with runtime errors and data-member exception categorization forcing catch-and-rethrow ([source](https://yosefk.com/c++fqa/exceptions.html))

### `COMP-120` — cpp_value_semantics_heavy_raii (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER retrofit heavyweight resource-owning classes with full-copy value semantics just to reuse generic algorithms like std::swap.
- **WHEN:** Defining default constructors, copy constructors, and operator= on classes managing heavy external state such as disk partitions.
- **WHY:** Generic value-based algorithms and pass-by-value call paths freely invoke copy construction and assignment, silently creating and wiping extra disk partitions or triggering exceptions across hidden temporary copies.
- **PROOF:** C++ FQA [35.3]: FileSystem class implementing partition-copying copy ctor and partition-wiping operator= to reuse std::swap ([source](https://yosefk.com/c++fqa/templates.html))

### `COMP-124` — cpp_specialization_representation_drift (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT write a template specialization that alters the storage representation or access-speed contract of a generic container.
- **WHEN:** Specializing a sequence container template such as vector<bool> to pack bits instead of bytes while preserving logical container operations.
- **WHY:** Callers treat performance and direct byte-level element access as observable behavior; bit-packing silently introduces bit-manipulation overhead and breaks the user's uniform mental model of the container.
- **PROOF:** C++ FQA [35.7]: STL vector<bool> bit-packing specialization breaking performance predictability and uniform vector semantics ([source](https://yosefk.com/c++fqa/templates.html))

### `COMP-183` — build_system_portability (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT permit unrestricted Unicode characters in compiler import paths, module paths, or source file names without cross-platform filesystem normalization checks.
- **WHEN:** Designing compiler package discovery, module resolution, or source file naming rules targeting multiple operating systems.
- **WHY:** Case-insensitive filesystems and OS-specific Unicode path handling introduce subtle cross-platform resolution and collision bugs, breaking the guarantee that modules work identically across all supported systems.
- **PROOF:** golang/go#59968 (citing golang/go#45549 on Unicode in import paths, module paths, and file names across case-insensitive filesystems). ([source](https://github.com/golang/go/issues/59968))

### `COMP-185` — build_system_reproducibility (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER allow go build or go install to execute arbitrary user code or code generators during compilation to embed static assets.
- **WHEN:** Designing build-time asset embedding or preprocessing pipelines in Go toolchains (cmd/go).
- **WHY:** Running arbitrary code during go build or go install violates Go's compilation safety policy; conversely, checking in go:generate-produced *.go asset wrappers bloats Git history with larger duplicate copies, whereas omitting them breaks go install and forces custom Makefiles.
- **PROOF:** golang/go#35950 ("cmd/go: support embedding static assets (files) in binaries") affirms "No code execution at compilation time; that is a long-standing Go policy" and details go:generate Git-history bloat vs go install breakage. ([source](https://github.com/golang/go/issues/35950))

### `COMP-187` — type_system_addressability (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER allow taking the address of an untyped constant literal (such as &3) in Go-like expression semantics.
- **WHEN:** Extending address-of (&) rules beyond addressable lvalues and typed composite literals (&S{}) to scalar constant expressions.
- **WHY:** Unlike composite literals that carry an explicit type S, an untyped constant like 3 has no concrete runtime type, leaving storage allocation size, memory representation, and pointer type (*int vs *int64 vs *float64) ambiguous without an explicit type.
- **PROOF:** golang/go#45624 ("spec: expression to create pointer to simple types") states &3 fails because "3 does not have a type, so that just won't work" (contrasted with typed &S{} or new(int, 3)). ([source](https://github.com/golang/go/issues/45624))

### `COMP-188` — garbage_collection_runtime (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER implement parallel tri-color GC marking as an unclustered, memory-oblivious pointer graph flood on modern multi-core or NUMA systems.
- **WHEN:** Scaling tracing garbage collection where CPU clock speeds outpace DRAM latency and multiple cores contend on shared memory buses.
- **WHY:** Processing heap edges without spatial, temporal, or NUMA topology awareness causes random jumps across distant memory pages and repeated accesses spread across the GC cycle; in Go's runtime, 85% of GC time goes to the scan loop and >35% of scan-loop cycles stall solely on memory accesses.
- **PROOF:** golang/go#73581 ("runtime: green tea garbage collector") measures 85% average GC time spent in the scan loop and >35% of scan-loop CPU cycles stalled solely on memory accesses. ([source](https://github.com/golang/go/issues/73581))

### `COMP-189` — coverage_guided_fuzzing (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER ship or enable a -keepfuzzing (continue-past-first-crash) flag in a coverage-guided fuzzer before implementing crash deduplication.
- **WHEN:** Designing or operating an automated mutating fuzzer (such as Go's testing.F FuzzFoo engine) over long runs.
- **WHY:** Without crash deduplication across distinct mutated inputs, a single underlying bug hit by slightly different mutations repeatedly emits duplicate crash reports, drowning unique defects in noise.
- **PROOF:** golang/go#44551 ("testing: add fuzz test support") explicitly lists deduplication of similar crashes caused by different mutations as a prerequisite to implementing -keepfuzzing ("to reduce noise"). ([source](https://github.com/golang/go/issues/44551))

### `COMP-190` — coverage_guided_fuzzing (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT rely on Go 1.18's initial testing.F fuzzing engine for -race/-msan sanitized runs, struct parameters, or Go 1 backward-compatibility stability.
- **WHEN:** Writing Go fuzz targets (FuzzFoo) in Go 1.18 or depending on testing.F APIs and sanitizers.
- **WHY:** Go 1.18 shipped fuzzing as an experimental feature excluded from the Go 1 compatibility promise, explicitly omitting -race and -msan support, custom dictionaries, per-package coverage scoping, and structured/non-primitive fuzz parameters.
- **PROOF:** golang/go#44551 ("testing: add fuzz test support") marks Go 1.18 fuzzing as experimental outside the Go 1 compatibility promise and lists -race/-msan, dictionaries, and struct/non-primitive fuzzing as omitted. ([source](https://github.com/golang/go/issues/44551))

### `COMP-193` — type_system_and_qualifiers (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT overload Go's compile-time 'const' keyword to represent runtime immutable type qualifiers.
- **WHEN:** When adding immutable type qualifiers to Go's type system while preserving existing Go 1.x constant semantics.
- **WHY:** Overloading 'const' conflates compile-time constants with runtime read-only type qualifiers, creating semantic ambiguity and syntactic friction identified as a major flaw requiring redesign in golang/go#27975.
- **PROOF:** golang/go#27975 (proposal: spec: immutable type qualifier, Oct 7 revision update) ([source](https://github.com/golang/go/issues/27975))

### `COMP-194` — type_system_and_qualifiers (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT design Go immutability qualifiers with viral 'const'-poisoning semantics across function and interface signatures.
- **WHEN:** When introducing immutability into a Go 1.x-compatible type system where existing packages lack immutability annotations.
- **WHY:** Viral 'const'-poisoning forces cascading qualifier annotations and verbosity across callers and interfaces, making adoption impractical and motivating a second-revision redesign in golang/go#27975.
- **PROOF:** golang/go#27975 (proposal: spec: immutable type qualifier, Oct 7 revision update) ([source](https://github.com/golang/go/issues/27975))

### `COMP-197` — memory_model_and_addressing (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT assume a Go '[]byte' slice can allocate or address more than half of the virtual address space on 32-bit targets.
- **WHEN:** When sizing large byte buffers or slices in Go programs compiled for 32-bit architectures.
- **WHY:** Go's 'len' and slice indices use the signed platform-sized 'int' type, which on 32-bit machines caps the maximum slice length at 2^31 - 1 and restricts any single '[]byte' slice to half the address space.
- **PROOF:** golang/go#19623 (proposal: spec: change int to be arbitrary precision) ([source](https://github.com/golang/go/issues/19623))

### `COMP-241` — cpp_concurrency_api_contracts (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT define or evaluate C++ object "thread safety" as freedom from high-level race conditions instead of freedom from API and data races.
- **WHEN:** When documenting concurrency guarantees or reviewing class interfaces in multi-threaded C++ codebases.
- **WHY:** High-level race conditions are properties of global interleaving and cannot be prevented locally by a class or function; targeting them obscures locally enforceable contracts against data races and API races, leaving callers unsure which concurrent method calls invoke undefined behavior.
- **PROOF:** Geoffrey Romer (CppCon 2018, 'What do you mean "thread-safe"?', Google C++ Concurrency & Style Guide author) explains why 'race condition' is the wrong criterion—unlike data/API races, race conditions depend on global scheduling and are not locally avoidable. ([source](https://www.youtube.com/watch?v=s5PCh_FaMfM))

### `COMP-243` — cpp_concurrency_type_composition (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT verify concurrent safety on a shared object by auditing pairwise method docs or inspecting transitive callee implementations.
- **WHEN:** When passing a shared object into multiple unrelated functions or separate classes across different threads.
- **WHY:** Unrelated functions have no knowledge of each other's pairwise concurrency contracts, and reading transitive function bodies does not hold across future edits—any downstream refactor in a callee can silently introduce an API race at the caller site.
- **PROOF:** Geoffrey Romer (CppCon 2018, 'What do you mean "thread-safe"?') shows how unrelated functions `foo(shared_widget)` and `bar(shared_widget)` create an O(N^2) documentation problem and break whenever any transitive callee changes its implementation details. ([source](https://www.youtube.com/watch?v=s5PCh_FaMfM))

### `COMP-245` — cpp_internal_mutex_overuse (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT add internal mutexes to ordinary value or container classes unless their primary purpose is direct shared mutation across threads.
- **WHEN:** When designing general-purpose C++ data structures or domain types that are typically owned by one thread or wrapped inside higher-level synchronized components.
- **WHY:** Internal mutexes increase every instance's memory footprint, impose lock/unlock overhead on every operation, introduce lock-ordering deadlock risks, and become completely redundant whenever an enclosing class uses its own mutex to protect cross-member invariants.
- **PROOF:** Geoffrey Romer (CppCon 2018, 'What do you mean "thread-safe"?') illustrates `JobRunner` holding an outer mutex plus two internally synchronized sets: `JobRunner` pays memory and lock/unlock overhead for three mutexes even though two of them do zero useful work. ([source](https://www.youtube.com/watch?v=s5PCh_FaMfM))

### `COMP-246` — cpp_external_mutex_encapsulation (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT design a C++ class that bundles data with a mutex while placing the burden of locking that mutex on the client caller.
- **WHEN:** When deciding whether synchronization should live inside a data-holding class or in the owning/coordinating layer in C++.
- **WHY:** Splitting state ownership from lock acquisition invites callers to forget locking, acquire locks inconsistently across compound operations, and suffer redundant nested locking when composed inside higher-level synchronized types.
- **PROOF:** Geoffrey Romer (CppCon 2018, 'What do you mean "thread-safe"?') explicitly critiques Herb Sutter's plenary example of a class holding data and a mutex locked by the client as problematic for composition and redundant locking. ([source](https://www.youtube.com/watch?v=s5PCh_FaMfM))

### `COMP-249` — cpp_nodiscard_compiler_qoi (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT assume [[nodiscard]] guarantees a compiler warning across all C++ toolchains without verifying your compiler's QoI behavior.
- **WHEN:** When relying on [[nodiscard]] annotations to enforce return-value handling across different compilers or CI toolchains.
- **WHY:** The C++ standard permits compilers to accept discarded [[nodiscard]] values without emitting a diagnostic as a quality-of-implementation choice, so unverified toolchains can silently swallow dropped error codes or query results.
- **PROOF:** Jason Turner ("Back to Basics: C++ API Design", CppCon 2022) points out that standards committee members emphasize the compiler is not required to warn on ignored [[nodiscard]] return values, calling it a quality-of-implementation issue where you should switch compilers if yours ignores it. ([source](https://www.youtube.com/watch?v=zL-vn_pGGgY))

### `COMP-251` — cpp_error_code_nodiscard_types (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT design exception-free C++ APIs that return status or error-code types without marking the error type itself [[nodiscard]].
- **WHEN:** When building C++ libraries or subsystems where exceptions are disabled and failures are reported via returned error objects.
- **WHY:** Relying on per-function [[nodiscard]] annotations is error-prone as an API expands; any omitted function allows callers to ignore failure statuses and proceed with corrupted or uninitialized program state.
- **PROOF:** Jason Turner ("Back to Basics: C++ API Design", CppCon 2022), referencing Bjarne Stroustrup's CppCon opening keynote on error-code handling without exceptions, recommends defining a strong error-code type annotated directly with [[nodiscard]]. ([source](https://www.youtube.com/watch?v=zL-vn_pGGgY))

### `COMP-252` — cpp_raii_nodiscard_constructors (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT leave resource-acquiring or non-empty RAII constructors unmarked by [[nodiscard]] in C++20+ when an empty default constructor exists.
- **WHEN:** When writing C++20 or newer RAII wrappers, lock guards, or owning types whose parameterized constructors acquire a resource.
- **WHY:** If a caller forgets the variable name and writes an unnamed temporary construction statement, the object is constructed and immediately destroyed at the semicolon, silently releasing the lock or discarding the owned resource without a warning.
- **PROOF:** Jason Turner ("Back to Basics: C++ API Design", CppCon 2022) highlights C++20 support for [[nodiscard]] on constructors—citing owning RAII types or a non-empty unique_ptr-style constructor—to catch immediately discarded statement temporaries while still allowing harmless default-constructed temporaries. ([source](https://www.youtube.com/watch?v=zL-vn_pGGgY))

### `COMP-253` — cpp_nodiscard_mutating_iterators (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT mark mutating functions like container::insert() [[nodiscard]] when their return value is merely an optional convenience iterator.
- **WHEN:** When deciding which mutating C++ container or builder methods should receive [[nodiscard]] annotations.
- **WHY:** Most valid callers of mutating methods like vector::insert() do not need the returned iterator; forcing [[nodiscard]] floods builds with false-positive warnings, training developers to spam (void) casts or disable [[nodiscard]] diagnostics altogether.
- **PROOF:** Jason Turner ("Back to Basics: C++ API Design", CppCon 2022) contrasts cos() (which must be [[nodiscard]]) with std::vector::insert() (which returns an iterator to the inserted element or range start) and rejects making insert() [[nodiscard]] because ignoring that iterator is normal valid usage. ([source](https://www.youtube.com/watch?v=zL-vn_pGGgY))

### `COMP-071` — undefined_behavior (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** Do not use hyperbolic "nasal demons" metaphors—claiming library Undefined Behavior will magically delete hard-drive files or emit arbitrary syscalls—when debating UB with developers.
- **WHEN:** When educating C++ users or discussing the impact of Undefined Behavior in production libraries.
- **WHY:** Compilers will not magically cause a program to make system calls it never contained; hyperbolic straw-man claims provoke defensive pushback ("when we're arguing, we're losing") and obscure practical explanations of how UB and compiler contracts actually operate.
- **PROOF:** Chandler Carruth at CppCon 2016 ("Garbage In, Garbage Out: Arguing about Undefined Behavior...") warns that "nasal demons" and "remove files from the hard drive" straw men derail discussions into losing Twitter arguments with game programmers. ([source](https://www.youtube.com/watch?v=yG1OZ69H_-o))

### `COMP-086` — cpp_compiler_rvo_unpredictability (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** NEVER rely on unverified return-by-value copy elision in performance-critical C++ hot paths
- **WHEN:** When writing latency- or throughput-sensitive C++ loops where predictable machine-code size and copy counts matter
- **WHY:** C++ compiler backends primarily optimize the lowered C subset rather than C++-specific constructs, so failed copy elision silently emits large, slow copy sequences that bloat binaries and thrash instruction caches.
- **PROOF:** C++ FQA [10.9] — compiler C-subset lowering emitting large/slow return-by-value code and instruction-cache penalties ([source](https://yosefk.com/c++fqa/ctors.html))

### `COMP-121` — cpp_explicit_template_call_syntax (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT use explicit template instantiation syntax like g<long>(45) at call sites when an argument cast or literal suffix like g(45L) suffices.
- **WHEN:** Disambiguating overloaded or deduced numeric argument types at a function call site where the callee does not inherently need to be a template.
- **WHY:** Writing g<long>(45) syntactically forces the callee to be implemented as a function template, coupling every call site to that implementation choice and blocking future refactoring to a non-template function.
- **PROOF:** C++ FQA [35.4]: g<long>(45) vs g(45L) locking callers into template-only callee implementations ([source](https://yosefk.com/c++fqa/templates.html))

### `COMP-202` — clang_tidy_header_analysis_latency (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT assume clang-tidy skips analyzing included headers when header-filter diagnostics are suppressed in editor integrations.
- **WHEN:** Running clang-tidy interactively in an IDE or on-save linter against translation units that include large external headers such as <napi.h>.
- **WHY:** Even though clang-tidy hides diagnostics from non-matching headers by default, it still executes checks across all included headers (generating 52k+ suppressed warnings), degrading lint latency from near-instant to ~3 seconds per edit while header-filter options fail to prevent the work.
- **PROOF:** llvm/llvm-project#52959: clang-tidy suppresses output yet checks all #include files, generating 52k+ suppressed warnings and ~3s lag on <napi.h>. ([source](https://github.com/llvm/llvm-project/issues/52959))

### `COMP-203` — libcpp_header_preprocess_bloat (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT rely on -D_LIBCPP_REMOVE_TRANSITIVE_INCLUDES or C++17 mode to keep libc++ core header preprocessing lightweight.
- **WHEN:** Compiling C++17 or newer translation units against libc++ that include foundational containers like <vector> or <string>.
- **WHY:** Internal libc++ headers such as __compare/strong_order.h wrap their implementations in #if _LIBCPP_STD_VER >= 20 while leaving top-level #include directives unguarded, pulling <string>, <cmath>, <tuple>, <locale>, <atomic>, and <mutex> into every TU and expanding #include <vector> alone to 2,077,167 bytes (2,467,776 bytes without transitive-include removal).
- **PROOF:** llvm/llvm-project#80196: single-line #include <vector> expands to 2,077,167 bytes with -D_LIBCPP_REMOVE_TRANSITIVE_INCLUDES via __format and __compare/strong_order.h. ([source](https://github.com/llvm/llvm-project/issues/80196))

### `COMP-205` — clang_tidy_quiet_stderr_logging (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT redirect stderr to /dev/null to silence clang-tidy --quiet warning count summaries in CI or build scripts.
- **WHEN:** Invoking clang-tidy --quiet across hundreds of source files where build logs must remain clean while still catching setup failures.
- **WHY:** clang-tidy --quiet still emits 'N warnings generated.' notices to stderr; discarding stderr with 2>/dev/null silently swallows fatal configuration errors such as a missing compile_commands.json.
- **PROOF:** llvm/llvm-project#47042: 'clang-tidy --quiet tmp.c >/dev/null' still prints '2 warnings generated.' to stderr alongside fatal errors. ([source](https://github.com/llvm/llvm-project/issues/47042))

### `COMP-206` — clang_format_nested_struct_indentation (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** NEVER combine IndentAccessModifiers: true with nested struct declarations inside classes in Clang-Format 15 if you expect single-level member indentation.
- **WHEN:** Using .clang-format (LLVM base style, IndentWidth: 4, BreakBeforeBraces: Allman) with IndentAccessModifiers: true, even when paired with AccessModifierOffset: -4.
- **WHY:** IndentAccessModifiers: true causes Clang-Format 15.0.6 to add an extra indentation level inside a struct defined under a class access specifier, pushing nested struct fields two indents deeper than the struct braces regardless of setting AccessModifierOffset: -4.
- **PROOF:** llvm/llvm-project#61631: Clang-Format 15.0.6 indents MyStruct fields by 8 spaces past struct MyStruct braces under public: when IndentAccessModifiers: true. ([source](https://github.com/llvm/llvm-project/issues/61631))

### `COMP-207` — llvm_apt_debian_trixie_sha1_key (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT run apt.llvm.org/llvm.sh unpatched on Debian Trixie expecting apt-get update to accept the LLVM repository OpenPGP key.
- **WHEN:** Installing LLVM toolchains on Debian Trixie (where apt uses sqv enforcing the 2026-02-01 SHA1 rejection policy) via apt.llvm.org/trixie.
- **WHY:** The LLVM repository OpenPGP key 6084F3CF814B57C1CF12EFD515CF4D18AF4F7421 relies on a SHA1 PositiveCertification binding signature, which sqv rejects for lacking second pre-image resistance, causing apt-get update to mark the repo unsigned and abort installation.
- **PROOF:** llvm/llvm-project#179148: ./llvm.sh 21 on Debian Trixie fails apt-get update as sqv rejects key 6084F3CF814B57C1CF12EFD515CF4D18AF4F7421 for SHA1. ([source](https://github.com/llvm/llvm-project/issues/179148))

### `COMP-209` — llvm_sh_all_ubuntu20_aarch64_packaging (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** NEVER pass the 'all' meta-argument to apt.llvm.org/llvm.sh in automated Ubuntu 20.04 aarch64 container builds.
- **WHEN:** Building Docker images from ubuntu:20.04 on aarch64 that install LLVM 18 via './llvm.sh 18 all'.
- **WHY:** Expanding 'all' instructs apt-get to install every LLVM 18 subpackage simultaneously (including libclang-rt-18-dev, libpolly-18-dev, libc++-18-dev, and lldb-18), triggering unresolved dependency version mismatches on ubuntu:20.04 aarch64 that abort the build.
- **PROOF:** llvm/llvm-project#99453: Dockerfile on ubuntu:20.04 aarch64 running './llvm.sh 18 all' fails during apt-get install with unmet package dependencies. ([source](https://github.com/llvm/llvm-project/issues/99453))

### `COMP-210` — clang_format_trailing_qualifier_wrapping (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT assume clang-format will split function parameters across lines before orphaning trailing const, override, or final qualifiers.
- **WHEN:** Formatting C++ member function declarations near ColumnLimit that carry trailing specifiers such as const, override, or final.
- **WHY:** When a declaration slightly exceeds ColumnLimit, clang-format can keep the entire parameter list on one line and break immediately before const/override/final onto an indented continuation line, with no configuration option to discourage or forbid breaks before those specifiers.
- **PROOF:** llvm/llvm-project#90880: 'void MyFunction(const std::string& input1, const std::string& input2) const;' is formatted with 'const;' alone on the next line. ([source](https://github.com/llvm/llvm-project/issues/90880))

### `COMP-211` — clang_format_binpack_columnlimit_coupling (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** NEVER expect BinPackParameters: false or break penalties in clang-format to split multi-argument lists that fit within ColumnLimit.
- **WHEN:** Configuring .clang-format with BinPackParameters, AllowAllParametersOfDeclarationOnNextLine, ExperimentalAutoDetectBinPacking, or PenaltyBreak* to enforce one-per-line parameters or arguments.
- **WHY:** clang-format's bin-packing and break-penalty settings only govern how lines are split once ColumnLimit is exceeded, leaving multi-parameter declarations and multi-argument calls packed onto a single line whenever they fit within ColumnLimit.
- **PROOF:** llvm/llvm-project#53190: BinPackParameters, AllowAllParametersOfDeclarationOnNextLine, and PenaltyBreak* options cannot force breaks on short multi-item lists. ([source](https://github.com/llvm/llvm-project/issues/53190))

### `COMP-212` — libcpp_macos_abi_linking (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT assume macOS libc++ availability markups prevent __hash_memory undefined-symbol link regressions when building C++ projects with a self-built Clang.
- **WHEN:** Using a self-built Clang from LLVM trunk at or after commit 17d05695388128353662fbb80bbb7a13d172b41d on arm64 macOS 26 beta or x86_64 macOS 13 to build CMake.
- **WHY:** Starting at commit 17d05695388128353662fbb80bbb7a13d172b41d, instantiated string-hashing templates (std::__1::__do_string_hash[abi:se210000]<char const*>) emit references to std::__1::__hash_memory(void const*, unsigned long) that fail to resolve at link time into binaries such as libCMakeLib.a, even on macOS where libc++ availability markups exist (unlike Linux issue #79933).
- **PROOF:** llvm/llvm-project#155531: bisected to commit 17d05695388128353662fbb80bbb7a13d172b41d; Undefined symbols for architecture arm64: "std::__1::__hash_memory(void const*, unsigned long)" referenced from libCMakeLib.a(cmBinUtilsLinuxELFLinker.cxx.o). ([source](https://github.com/llvm/llvm-project/issues/155531))

### `COMP-213` — llvm_macos_sdk_toolchain_linking (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT upgrade macOS builds using -stdlib=libc++ and Xcode's MacOSX.sdk to prebuilt LLVM 21.1.0 without verifying __hash_memory symbol resolution.
- **WHEN:** Compiling and linking C++ targets (e.g., protobuf 3.21.12.0) with /opt/llvm21.1.0/bin/clang++, -stdlib=libc++, -isysroot MacOSX.sdk, -mmacosx-version-min=15.6, and ld64.lld.
- **WHY:** LLVM 21.1.0 libc++ headers instantiate std::__1::__do_string_hash[abi:ne210100]<char const*> and std::__1::hash<T const*>::operator()[abi:ne210100] with calls to std::__1::__hash_memory(void const*, unsigned long), which ld64.lld rejects with an undefined symbol error when linking against the MacOSX.sdk target.
- **PROOF:** llvm/llvm-project#155606: linking protoc-3.21.12.0 with LLVM 21.1.0 and ld64.lld fails with "ld64.lld: error: undefined symbol: std::__1::__hash_memory(void const*, unsigned long)" from command_line_interface.cc.o and file.cc.o. ([source](https://github.com/llvm/llvm-project/issues/155606))

### `COMP-214` — llvm_windows_binary_packaging (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT treat the official Windows MSVC LLVM binary tarball as self-contained for downstream CMake builds using Visual Studio 2022 Community.
- **WHEN:** Unpacking clang+llvm-18.1.2-x86_64-pc-windows-msvc.tar.xz and building a downstream CMake/Ninja C++ tool (such as include-what-you-use) under Visual Studio 2022 Community.
- **WHY:** The 18.1.2 Windows binary distribution retains a hardcoded build-host dependency on C:/Program Files (x86)/Microsoft Visual Studio/2019/Professional/DIA SDK/lib/amd64/diaguids.lib, so Ninja aborts with a missing target rule error on machines without Visual Studio 2019 Professional installed.
- **PROOF:** llvm/llvm-project#86250: building include-what-you-use.exe against clang+llvm-18.1.2-x86_64-pc-windows-msvc.tar.xz in VS 2022 Community fails because Ninja cannot find 'C:/Program Files (x86)/Microsoft Visual Studio/2019/Professional/DIA SDK/lib/amd64/diaguids.lib'. ([source](https://github.com/llvm/llvm-project/issues/86250))

### `COMP-423` — cpp_standard_version_skew_and_odr (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** NEVER guard a multi-argument `operator[]` in a header behind `#ifdef __cpp_multidimensional_subscript` if a 1-argument `operator[]` returns an assignable proxy.
- **WHEN:** Adding C++23 multidimensional subscripting to a library header consumed across mixed C++ standard flags.
- **WHY:** In pre-C++23 translation units, `m[i, j]` is still syntactically valid via the built-in comma operator, evaluating and discarding `i` and calling the legacy 1-arg `operator[](j)`, silently turning single-cell writes into full-row overwrites or ODR mismatches.
- **PROOF:** In Nekrolm/ubbook syntax/multidimensional_subscript.md, `Matrix` defines both `Row operator[](size_t)` (where `Row::operator=(int)` fills the whole row) and `#ifdef __cpp_multidimensional_subscript int& operator[](size_t, size_t)`; calling `m[i, j] = i * j` in `compute()` under pre-C++23 silently invokes the comma operator and `operator[](j)`. ([source](https://github.com/Nekrolm/ubbook/blob/master/syntax/multidimensional_subscript.md))

### `COMP-430` — cpp_stdlib_portability_and_constraints (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** NEVER instantiate `std::uniform_int_distribution<uint8_t>` or `std::uniform_int_distribution<std::byte>` in portable C++ code.
- **WHEN:** Generating uniform random bytes with `<random>` in C++ codebases that target or may port to MSVC/Windows.
- **WHY:** Per C++ standard `[rand.req.genl]/1.5`, `uniform_int_distribution` is only defined for `short`, `int`, `long`, `long long` and their unsigned equivalents; GCC/Clang permit `uint8_t` as a non-standard extension, causing silent portability debt that breaks cross-platform MSVC builds.
- **PROOF:** In Nekrolm/ubbook standard_lib/uniform_int_distribution.md, `std::uniform_int_distribution<uint8_t> distrib{};` compiles and runs on GCC and Clang, but fails on MSVC with `error C2338: static_assert failed` citing `N4950 [rand.req.genl]/1.5` (requiring `short` or wider integer types). ([source](https://github.com/Nekrolm/ubbook/blob/master/standard_lib/uniform_int_distribution.md))

## Tier B — Behavioral, Cognitive & Social Mechanics (7)

### `COMP-347` — universe_level_canonicalization (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:lean4_math`)
- **DON'T:** NEVER normalize associative universe-level operators like max in the opposite associativity direction from the surface parser without aligning canonical representations.
- **WHEN:** Parsing and normalizing multi-argument universe level expressions such as max u v w in dependent type elaborators.
- **WHY:** Divergent associativity between parsed user annotations (max u (max v w)) and auto-derived normalized levels (max (max u v) w) creates unnecessary syntactic tree mismatches and confusing pretty-printed type signatures.
- **PROOF:** leanprover/lean4#5695: Universe level normalization has associativity of max backwards from parsing associativity — max u v w parses right-associatively but normalizes to max (max u v) w. ([source](https://github.com/leanprover/lean4/issues/5695))

### `COMP-352` — nested_inductive_elaboration (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:lean4_math`)
- **DON'T:** NEVER reuse an existing type's private constructor naming scheme when lowering nested inductive recursion into auxiliary flat inductives.
- **WHEN:** Lowering nested inductive types that recurse through wrapper structures or inductives declared with private constructors.
- **WHY:** The nested-inductive auxiliary constructor synthesis generates the same mangled _private module-scoped constant name as the original wrapper's private constructor, triggering a fatal kernel name-collision error.
- **PROOF:** leanprover/lean4#10789: Cannot recurse through type with a private constructor — structure Rec referencing Option (Box Rec) where Box has private mk fails with (kernel) constant has already been declared. ([source](https://github.com/leanprover/lean4/issues/10789))

### `COMP-354` — typeclass_diamond_coherence (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:lean4_math`)
- **DON'T:** NEVER combine a non-canonical implicit instance {inst : C alpha} in the expected type with typeclass synthesis [C alpha] in structure or where elaboration without explicit qualification.
- **WHEN:** Defining structures or functions via where-notation when multiple distinct instances of the same typeclass are simultaneously in the local context.
- **WHY:** Typeclass search resolves [C alpha] to the canonical local instance while typing rules infer the non-canonical implicit instance from the signature, causing an unexpected definitional-equality mismatch before any fields are written.
- **PROOF:** leanprover/lean4#5086: myKernel (alpha : Type) {noncanonical : MeasurableSpace alpha} [canonical : MeasurableSpace alpha] : @Kernel alpha alpha noncanonical canonical where fails with synthesized TC instance not defeq to inferred expression. ([source](https://github.com/leanprover/lean4/issues/5086))

### `COMP-355` — namespace_and_projection_resolution (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:lean4_math`)
- **DON'T:** NEVER rely on dot-notation field projection (.field) resolving uniformly on a def alias of a protected structure across open namespaces.
- **WHEN:** Using named dot-notation field accessors on values typed by a non-reducible or def alias of a protected structure inside an open namespace.
- **WHY:** Opening the target namespace causes field-projection resolution to attempt matching a shadowed Foo.field helper rather than unfolding the alias to Special.Foo.field, breaking code that works with numeric .1 projections.
- **PROOF:** leanprover/lean4#16044: Field projections may fail due to open namespaces — for def Foo := Special.Foo, h.a works outside open Special but fails inside open Special even though h.1 still succeeds. ([source](https://github.com/leanprover/lean4/issues/16044))

### `COMP-356` — kernel_reduction_stack_limits (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:lean4_math`)
- **DON'T:** NEVER expect kernel reduction over DecidableRel and if-then-else expressions to remain stack-safe when wrapping Option binds around symbolic BitVec.toNat arithmetic.
- **WHEN:** Type-checking theorems containing monadic Option-wrapper binds, if-then-else conditionals, and synthesized DecidableRel proofs over symbolic bitvector arithmetic.
- **WHY:** Interleaving structure-wrapped Option binds with branching and unfolded DecidableRel terms triggers deep recursive reduction inside the kernel's definitional equality checker, crashing with deep recursion detected.
- **PROOF:** leanprover/lean4#8898: (kernel) deep recursion detected with BitVec.umulOverflow in an if-then-else — PoisonOr Option wrapper + bind + unfolded DecidableRel over x.toNat * y.toNat >= 0 exhausts kernel recursion stack. ([source](https://github.com/leanprover/lean4/issues/8898))

### `COMP-357` — kernel_match_reduction_complexity (`SCAR-S2` · `CRAFT` · `CODE-PROVABLE:lean4_math`)
- **DON'T:** NEVER rely on kernel decide to efficiently evaluate Decidable match chains over non-literal terms built from @[inline] functions like List.insert instead of canonical literals.
- **WHEN:** Using kernel-checked decide on quantified Decidable predicates over data structures constructed via helper functions rather than reduced constructor literals.
- **WHY:** Unlike native_decide, kernel decide reduces nested match and Decidable combinators symbolically over unreduced helper applications, causing massive heartbeat blowups even on small data sets that are trivially defeq to literals.
- **PROOF:** leanprover/lean4#2564: match reduction is slow — decide succeeds rapidly on literal list parts2 and rfl proves parts = parts2 quickly, yet decide on List.insert-constructed parts hits maxHeartbeats 600000. ([source](https://github.com/leanprover/lean4/issues/2564))

### `COMP-384` — static_tensor_typing (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT assume variadic-generic static tensor shape annotations can verify general matmul broadcasting or dynamic concatenation ops like Tensor.cat
- **WHEN:** Applying static shape type checkers (e.g., Pyre variadic tensor stubs) to PyTorch neural network code
- **WHY:** Variadic tensor shape typing only handles simple cases like scalar rhs broadcasting on __add__, failing to statically verify general Tensor.matmul broadcasting or shape-concatenating ops like Tensor.cat without manual annotations.
- **PROOF:** PyTorch issue #26889 (Statically checked tensor shapes known limitations) ([source](https://github.com/pytorch/pytorch/issues/26889))
