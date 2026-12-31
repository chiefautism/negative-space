# Programming & Distributed Systems (`404` constraints)

> Outage postmortems, K8s, Postgres Don't-Do-This, FHE & concurrency  
> Pillar: [Computing, Math & Security](README.md) · [Root](../../README.md)

## Tier S — Hard Laws, Proofs, Filings, Recalls, Exploits & Precedents (198)

### `PROG-001` — architecture/state-management (`PRIMARY`)
- **DON'T:** DO NOT implement the Singleton design pattern (global static field, private constructor, no explicit teardown) merely because an application requires a single long-lived instance.
- **WHEN:** Managing single-instance application state such as configuration, UI, filesystem handles, or cached server data shared across multiple components/screens.
- **WHY:** Locking a single instance behind a private constructor and global static accessor prevents interface substitution and subclassing, embeds hidden global coupling across components, blocks mocking/faking in unit tests, and forces heavy locking around mutable state under parallel access.
- **PROOF:** "The Singleton design pattern is a very specific type of single instance, specifically one that is: Accessible via a global, static instance field; Created either on program initialization or upon first access; No public constructor (cannot instantiate directly); Never explicitly freed ... introduces several potential long-term problems: Inability to use abstract or interface classes; Inability to subclass; High coupling across the application (difficult to modify); Difficult to test (can't fake/mock in unit tests); Difficult to parallelize in the case of mutable state (requires extensive locking)" ([source](https://softwareengineering.stackexchange.com/a/40610))

### `PROG-002` — build_systems_perl_dependencies (`PRIMARY`)
- **DON'T:** Do not run OpenSSL 1.1.0+ (post-`refactor-build`) MinGW builds in CI environments using only the Perl core packages that sufficed for OpenSSL 1.0.2 or 1.1.0-pre1/2.
- **WHEN:** When configuring or building OpenSSL after the `refactor-build` changes on MinGW / Windows CI (e.g., AppVeyor).
- **WHY:** The refactored OpenSSL build system invokes `util/dofile.pl` during configuration, which requires the non-core `Text::Template` Perl module (`Text/Template.pm`), causing a fatal `BEGIN` compilation abort if it is absent from `@INC`.
- **PROOF:** GitHub issue openssl/openssl#625 ("mingw after refactor-build: misc issues", AppVeyor build `harbour-deps` 1.0.380) shows MinGW configuration that succeeded on 1.0.2 and 1.1.0-pre1/2 immediately aborting at `util/dofile.pl` line 45 (`parent.pm` line 20) with `Can't locate Text/Template.pm in @INC`. ([source](https://github.com/openssl/openssl/issues/625))

### `PROG-003` — c_toolchain_portability (`PRIMARY`)
- **DON'T:** Do not assume GCC compiler semantics or native Linux syscall availability when porting OpenSSL/C build targets to NonStop NSX/NSE.
- **WHEN:** When authoring platform configurations (`Configurations/*.conf`) or C source extensions for OpenSSL on NonStop NSX/NSE.
- **WHY:** NonStop builds invoke a `c99` compiler rather than `gcc` (breaking GCC-specific flags/extensions) and lack direct Linux syscall/libc parity unless explicit FLOSS method redirects are wired into the port.
- **PROOF:** GitHub issue openssl/openssl#5087 notes that `Configurations/x-nonstop.conf` for NonStop NSX and NSE deviates from standard OpenSSL targets by compiling under `c99` rather than `gcc` and requiring platform FLOSS method redirects to emulate Linux behavior. ([source](https://github.com/openssl/openssl/issues/5087))

### `PROG-005` — concurrency (`PRIMARY`)
- **DON'T:** NEVER allow multiple writers to contend on shared state or deploy algorithms worse than O(1) or O(log n) on low-latency hot paths.
- **WHEN:** When designing hot-path data structures and concurrency coordination for low-latency systems.
- **WHY:** Multi-writer contention causes queueing delays under Little's Law and caps parallel scaling per Amdahl's Law, while super-logarithmic algorithms and cache-unfriendly layouts dominate latency once system and I/O overhead are tuned out.
- **PROOF:** Follow the "Single Writer Principle" to avoid contention and the queueing effect implications of Little's Law, plus study Amdhal's Law for what can be parallel and is it worth it. Model you business domain and ensure all your algorithms are O(1) or at least O(log n). This is probably the biggest cause of performance issues in my experience. ([source](https://softwareengineering.stackexchange.com/a/142901))

### `PROG-007` — concurrency/deadlocks (`PRIMARY`)
- **DON'T:** NEVER acquire multiple locks (A and B) in opposite orders across concurrent code paths without an atomic locking discipline or a shared outer lock (Z).
- **WHEN:** Two concurrent threads or transactions non-atomically acquire shared resources A and B in reversed sequence (or update tables lacking a primary key inside cursors).
- **WHY:** Preemption between acquiring the first lock and the second allows Block 1 to hold A while waiting on B and Block 2 to hold B while waiting on A, creating a circular wait deadlock unless both paths share an outer guard lock Z or enforce identical lock ordering.
- **PROOF:** "Code Block 1 locks resource A, then resource B, in that order. Code Block 2 locks resource B, then resource A, in that order. ... if the locking of both the resources is not atomic, the Code Block 1 can lock A and be pre-empted, then Code Block 2 locks B before A gets processing time back. Now you have deadlock." ([source](https://dba.stackexchange.com/a/160))

### `PROG-009` — controlled_concurrency_testing (`PRIMARY`)
- **DON'T:** Do not rely on semantics-blind controlled thread scheduling to detect or reproduce concurrency bugs in large programs under a fixed testing time budget.
- **WHEN:** Exploring thread interleavings in multi-threaded programs whose scale causes combinatorial interleaving explosion under bounded test budgets.
- **WHY:** Uninformed schedulers ignore variable accesses and synchronization semantics, wasting limited execution budgets on interleavings unrelated to shared-state race or ordering conditions.
- **PROOF:** In "REINS: Agent-guided Thread Scheduling for Concurrency Bug Detection and Reproduction", combining runtime observations with static concurrency semantics to form falsifiable hypotheses over event orders and variable states outperformed existing techniques across three public benchmarks within the same time budget and uncovered 6 previously unknown concurrency bugs in real-world projects (3 developer-confirmed). ([source](http://arxiv.org/abs/2610.13421v2))

### `PROG-010` — database_backup_recovery (`PRIMARY`)
- **DON'T:** Do NOT rely solely on Firebird's standard gbak utility for backup when partial database corruption may require single-table backup and recovery.
- **WHEN:** Designing backup and disaster-recovery procedures for Firebird relational databases vulnerable to partial database corruption.
- **WHY:** Firebird's standard gbak utility does not support backing up or restoring individual database tables, blocking selective table-level extraction and recovery when a database becomes partially corrupted.
- **PROOF:** In "Firebird Database Backup by Serialized Database Table Dump" (arXiv:cs/0702075v1), the fb_dump/fb_load utility (retrieving tables via kinterbasdb and serializing with Python's marshal module) explicitly addresses gbak's inability to back up and restore single database tables for corrupted-database recovery. ([source](http://arxiv.org/abs/cs/0702075v1))

### `PROG-011` — database_backup_recovery (`PRIMARY`)
- **DON'T:** Do NOT store Firebird database recovery dumps exclusively in gbak's compressed backup format when maximum resilience against backup-stream corruption is required.
- **WHEN:** Archiving Firebird database backups for long-term resilience against file or stream corruption.
- **WHY:** gbak's compressed backup encoding is less resilient to corruption than uncompressed text-coded per-table serialization (such as marshal-encoded table dumps), increasing data-loss risk if the backup artifact suffers partial damage.
- **PROOF:** In "Firebird Database Backup by Serialized Database Table Dump" (arXiv:cs/0702075v1), the text-coded serialization output produced by Python's marshal module in fb_dump/fb_load is shown to be more resilient against corruption than gbak's compressed text backup format. ([source](http://arxiv.org/abs/cs/0702075v1))

### `PROG-013` — database_storage_engines (`PRIMARY`)
- **DON'T:** Do NOT store large Fully Homomorphic Encryption (FHE) ciphertexts directly inline inside primary LSM/key-value database metadata engines like RocksDB.
- **WHEN:** General-purpose relational SQL databases storing and querying FHE-encrypted tables with schema-aware, type-safe records.
- **WHY:** FHE ciphertext expansion inflates record sizes dramatically; storing large ciphertexts inline in a key-value metadata store like RocksDB causes severe storage and write-amplification overhead unless ciphertexts are offloaded to blob storage via indirection.
- **PROOF:** "FHE-SQL: Fully Homomorphic Encrypted SQL Database" mitigates the high cost of ciphertext space by introducing an indirection architecture that separates compact metadata in RocksDB from large ciphertexts in blob storage, backed by multi-tier caching and garbage collection. ([source](http://arxiv.org/abs/2510.15413v1))

### `PROG-014` — databases (`PRIMARY`)
- **DON'T:** NEVER allow a microservice to read directly from a database or database views owned by another microservice, even when writes are restricted to an API.
- **WHEN:** When integrating multiple microservices over a shared RDBMS or exposed SQL views instead of service-owned APIs.
- **WHY:** Databases expose schema structure rather than encapsulating it; direct external reads tightly couple consumers to the storage engine and table layout, preventing the owning service from denormalizing hot tables, inserting transparent cache layers, or switching from an RDBMS to a document or graph database without breaking readers.
- **PROOF:** Databases are not very good at information hiding... you tie a couple of components to an RDBMS directly, and you see one particular component becoming a performance bottle-neck for which you might want to denormalize the database, but you can't because all other components would be affected. You may even realize that you'd be better off with a document store or a graph database ([source](https://softwareengineering.stackexchange.com/a/263745))

### `PROG-015` — databases (`PRIMARY`)
- **DON'T:** NEVER couple microservice design or code to whether services share a single database instance or run on separate database instances.
- **WHEN:** When provisioning databases for multiple microservices running the same database engine and version (e.g., logical DBs on one AWS RDS instance vs. separate RDS instances).
- **WHY:** Hardcoding host/instance co-location at design time turns optional infrastructure consolidation into mandatory resource sharing; when co-located databases later exhaust shared CPU, I/O, or connections under load, you cannot isolate them onto dedicated instances at deployment time without modifying application code.
- **PROOF:** if you use different database or db instances is a decision you should not need to make at design time. Instead, you should be able to make the decision at deployment time... Design your services to be agnostic of the place where other services' databases are hosted... it violates it when sharing the resource becomes mandatory. ([source](https://softwareengineering.stackexchange.com/a/372797))

### `PROG-016` — databases (`PRIMARY`)
- **DON'T:** NEVER span ACID database transactions or synchronous distributed locks across multiple autonomous microservices.
- **WHEN:** When implementing multi-service business workflows (such as inter-bank transfers) across microservices with separate datastores.
- **WHY:** Distributed DB transactions across autonomous services trigger cross-service deadlocks and fail when backends run heterogeneous engines; workflows must keep DB transactions strictly internal per service and coordinate globally via compensating rollbacks or holding-account reservations.
- **PROOF:** Within our own architecture, we have been using distributed transactions to resolve this, but they come with their own issues. Especially deadlocks have been a pain so far... transactions can be developed in context of the service as a whole (ie not part of usual DB transactions, though you can still have DB transactions internal to the service)... implement a rollback mechanism that un-does the original operation, or a 2-phase commit system that reserves the original operation ([source](https://softwareengineering.stackexchange.com/a/290952))

### `PROG-017` — databases (`PRIMARY`)
- **DON'T:** NEVER expose a microservice's live transactional internal state directly to external readers instead of read-only views.
- **WHEN:** When external microservices read data owned by a service executing concurrent write transactions.
- **WHY:** Direct access to transactional state exposes inconsistent intermediate states or stale versions to external readers and risks acquiring database locks that contend with and block the owning service's transactions.
- **PROOF:** Another point to consider is (transactional) data sharing (as opposed to read only views) if you expose your internal state the reader might get the wrong state of your data, or the wrong version, and also will potentially lock your data ([source](https://softwareengineering.stackexchange.com/a/333851))

### `PROG-018` — dbms_fuzzing (`PRIMARY`)
- **DON'T:** Do NOT use off-the-shelf external random SQL testers (such as SQLancer or SQLSmith) as the primary automated correctness oracle on an actively evolving, feature-incomplete DBMS during early development.
- **WHEN:** Testing an actively developed DBMS while SQL features remain incomplete (such as early-stage OLTP engines like Turso).
- **WHY:** External fuzzers like SQLancer and SQLSmith assume mature, feature-complete SQL engines and decouple test generation from the DBMS's implemented surface, yielding high false-positive rates and low actionability on incomplete features; integrating generation actions directly inside the DBMS evolves tests in tandem with the system and eliminates false positives by construction.
- **PROOF:** In "DIRT: Database-Integrated Random Testing" (arXiv:2604.16373v1), evaluating DBMS-integrated testing with developer-specified generation actions on Turso (an actively developed SQLite-compatible OLTP engine) uncovered 23 unique, confirmed bugs and significantly outperformed off-the-shelf SQLancer variants in true positive rate and bug-report usefulness. ([source](http://arxiv.org/abs/2604.16373v1))

### `PROG-021` — distributed-systems (`PRIMARY`)
- **DON'T:** NEVER chain synchronous inter-service calls across microservices for state-changing operations.
- **WHEN:** When a microservice triggers state mutations across downstream microservices rather than performing read queries.
- **WHY:** Synchronous chaining creates runtime availability coupling so that any failure or outage in a downstream microservice renders the upstream caller partially or completely dysfunctional; state mutations must be decoupled via fire-and-forget messaging or pub/sub events.
- **PROOF:** I would generally advise against having microservices do synchronous communication with each other, the big issue is coupling, it means the services are now coupled to each other, if one of them fails the second is now fully or partially disfunctional. I would make a clear distinction between state changing operations and read operations (CQS Command Query Separation). For state changing operations i would use some kind of messaging infrastructure and go for fire and forget. ([source](https://softwareengineering.stackexchange.com/a/333851))

### `PROG-022` — distributed-transactions (`PRIMARY`)
- **DON'T:** DO NOT issue reads at max_u64 that ignore uncommitted locks immediately after an async commit transaction while expecting linearizable read-your-writes.
- **WHEN:** In a distributed transactional KV store (e.g., TiKV) using async commit, when a read in the same session uses a max u64 timestamp right after an async-committed write.
- **WHY:** Async commit returns to the client before its locks are fully committed. Because a read at max u64 ignores pending locks, it bypasses the uncommitted lock from the preceding async commit and reads stale pre-commit data instead of the just-written value.
- **PROOF:** TiKV issue #8589 demonstrates that reading with max u64 immediately after an async commit transaction in the same session can fail to observe the latest changes because the previous transaction's lock is not yet committed and max u64 reads ignore locks. ([source](https://github.com/tikv/tikv/issues/8589))

### `PROG-023` — distributed-transactions (`PRIMARY`)
- **DON'T:** DO NOT assign an async commit transaction's commit timestamp solely from the target region leader's local max_read_ts without enforcing global causal or real-time ordering across regions.
- **WHEN:** In a multi-region distributed transactional KV store using async commit where causally ordered writes target keys in separate regions whose leaders hold divergent max_read_ts values.
- **WHY:** If an earlier transaction commits k1=1@100 while the k2 region leader's max_read_ts is 50, a later async commit on k2 can receive commit_ts=51 (< 100). A subsequent snapshot read at start_ts=80 (between 51 and 100) then sees k2=1 alongside k1=0, inverting real-time commit order and breaking external consistency.
- **PROOF:** TiKV issue #8589 gives an explicit counterexample: committing k1=1@100 first, then prewriting and async-committing k2=1@51 against a k2 region leader with max_read_ts=50, causes a subsequent transaction with start_ts=80 to read k1=0 and k2=1, violating external consistency. ([source](https://github.com/tikv/tikv/issues/8589))

### `PROG-026` — distributed_consensus (`PRIMARY`)
- **DON'T:** Do NOT design an anonymous distributed consensus protocol around implementing the anonymous failure detector class A_Omega, even in fully synchronous networks.
- **WHEN:** Crash-prone anonymous distributed systems (the extreme homonymous case where all processes share the same or no distinct identifier) with no initial membership knowledge.
- **WHY:** Because processes lack distinguishable identities, the anonymous leader detector A_Omega is provably unimplementable even with synchronous timing bounds, whereas homonymous failure detector H_Omega avoids this impossibility under partial synchrony.
- **PROOF:** "Failure Detectors in Homonymous Distributed Systems (with an Application to Consensus)" (arXiv:1110.1842v3) proves that while the homonymous failure detector H_Omega can be implemented under partial synchrony, the analogous anonymous class A_Omega cannot be implemented even in synchronous systems. ([source](http://arxiv.org/abs/1110.1842v3))

### `PROG-027` — distributed_consensus (`PRIMARY`)
- **DON'T:** Do NOT deploy H_Omega-only consensus (without H_Sigma) in homonymous or anonymous asynchronous distributed systems lacking initial membership knowledge unless a strict majority of processes are guaranteed not to crash.
- **WHEN:** Crash-tolerant consensus in homonymous, anonymous, or unique-ID asynchronous systems with no initial knowledge of system membership when omitting H_Sigma and relying solely on H_Omega.
- **WHY:** Dropping the quorum-style failure detector H_Sigma removes the survival/intersection guarantee provided by <H_Omega, H_Sigma>, causing consensus safety or liveness to break if a majority of processes are not correct.
- **PROOF:** "Failure Detectors in Homonymous Distributed Systems (with an Application to Consensus)" (arXiv:1110.1842v3) presents consensus algorithms without membership knowledge showing that <H_Omega, H_Sigma> solves general consensus, whereas the H_Omega-only algorithm (and its partial-synchrony anonymous corollary) requires a majority of correct processes. ([source](http://arxiv.org/abs/1110.1842v3))

### `PROG-028` — distributed_consensus (`PRIMARY`)
- **DON'T:** Do NOT rely on single-function code analysis or non-domain-aware LLM agents to verify safety properties of production consensus protocol implementations.
- **WHEN:** Verifying or auditing production consensus protocols (such as Raft, EPaxos, HotStuff, or BullShark) for safety-property violations.
- **WHY:** Consensus safety bugs stem from deep protocol-level logic errors involving complex, state-dependent behaviors spanning multiple execution stages and global invariants; single-function inspection fails to track cross-stage state transitions or synthesize multi-step attack scenarios across global protocol state.
- **PROOF:** In "Agora: Toward Autonomous Bug Detection in Production-Level Consensus Protocols with LLM Agents" (arXiv:2605.29910v1), evaluation across Raft, EPaxos, HotStuff, and BullShark using four SOTA LLMs showed existing LLM-based agents detected 0 protocol-level safety logic bugs, whereas Agora discovered 15 previously unknown safety-violating bugs via hypothesis-driven multi-agent state-space exploration and domain-constrained attack synthesis. ([source](http://arxiv.org/abs/2605.29910v1))

### `PROG-029` — distributed_consensus (`PRIMARY`)
- **DON'T:** Do NOT attempt to implement deterministic crash-tolerant consensus in a purely asynchronous distributed system without augmenting it with an asynchronous failure detector at least as strong as Omega.
- **WHEN:** Designing crash-tolerant consensus protocols over an asynchronous distributed system where processes may crash.
- **WHY:** By the FLP impossibility result, purely asynchronous systems cannot guarantee crash-tolerant consensus; circumventing FLP requires external (potentially unreliable) crash information equivalent to at least the weakest asynchronous failure detector Omega.
- **PROOF:** In "Consensus using Asynchronous Failure Detectors" (arXiv:1502.02538v2), formal I/O automata modeling of the FLP impossibility and CHT results establishes the exact execution mechanism by which asynchronous failure detectors circumvent FLP and proves Omega is a weakest asynchronous failure detector for solving crash-tolerant consensus. ([source](http://arxiv.org/abs/1502.02538v2))

### `PROG-030` — distributed_databases (`PRIMARY`)
- **DON'T:** Do NOT allow mutually interfering concurrent updates on a partitioned, eventually consistent graph database while assuming fault-free hardware and bug-free software prevent silent structural corruption.
- **WHEN:** Operating a partitioned, distributed, eventually consistent graph database where loosely cooperating servers accept concurrent updates that can interfere with one another.
- **WHY:** Even with zero hardware faults and zero implementation bugs, asynchronous reconciliation of concurrent interfering updates across graph partitions violates structural invariants and causes corruption to accumulate and propagate extensively across the graph within normal production lifetimes.
- **PROOF:** "Modeling Corruption in Eventually-Consistent Graph Databases" (arXiv:1904.04702v1) models contemporary distributed graph DBMS designs across two common graph topologies and shows that whenever updates can interfere, corruption occurs and spreads significantly through the graph within a production database lifetime despite completely fault-free hardware and bug-free software. ([source](http://arxiv.org/abs/1904.04702v1))

### `PROG-031` — distributed_databases (`PRIMARY`)
- **DON'T:** Do NOT rely on centralized-DBMS test suites or single-node query generators to test query processing and optimization in Distributed Database Management Systems (DDBMSs).
- **WHEN:** Testing query execution and optimizer correctness in Distributed Database Management Systems (DDBMSs).
- **WHY:** Distributed query execution plans and optimizer rules depend on combinations of logical schemas and physical data distribution strategies; centralized-DBMS test approaches ignore distribution strategies and fail to trigger diverse distributed execution behaviors.
- **PROOF:** In "Distribution-Aware Distributed Database Testing (Extended Version)" (arXiv:2609.18501v1), applying Distribution-Aware Testing (DistRanger) across four widely used production DDBMSs uncovered 31 previously unknown bugs, 28 of which were specifically in distributed query processing and optimization that centralized-DBMS testers missed. ([source](http://arxiv.org/abs/2609.18501v1))

### `PROG-032` — distributed_databases (`PRIMARY`)
- **DON'T:** Do NOT run random or mutated SQL test generation against a DDBMS without distribution-aware schema constraints and historical query-executability feedback.
- **WHEN:** Automated mutation-based fuzzing of distributed SQL query engines across partitioned schemas.
- **WHY:** Query generators unaware of distributed schema and data-distribution constraints produce high rates of non-executable queries that fail validation before reaching deep distributed query-processing and optimization paths.
- **PROOF:** In "Distribution-Aware Distributed Database Testing (Extended Version)" (arXiv:2609.18501v1), existing centralized approaches suffered from low query executability, whereas DistRanger paired logical-schema/distribution-strategy combinations with historical-feedback-guided mutation to raise executability and outperform SOTA testers across four production DDBMSs (31 new bugs found). ([source](http://arxiv.org/abs/2609.18501v1))

### `PROG-034` — fault_tolerant_consensus (`PRIMARY`)
- **DON'T:** Do NOT deploy rational uniform consensus under general omission failures with n <= 2t + 1 total agents for t potentially faulty agents.
- **WHEN:** Distributed uniform consensus among n rational agents that prefer consensus, where up to t agents may commit general omission failures (crash, send omission, or receive omission).
- **WHY:** Send and receive omissions obscure which endpoint failed and require combining link-endpoint failures with message-chain validation; the Nash equilibrium guaranteeing rational agents gain nothing by deviating breaks down unless n > 2t + 1.
- **PROOF:** "Rational Uniform Consensus with General Omission Failures" (arXiv:2208.07740v1) establishes that its rational uniform consensus protocol with link-state conversion and message-chain validation forms a Nash equilibrium when n > 2t + 1. ([source](http://arxiv.org/abs/2208.07740v1))

### `PROG-035` — fault_tolerant_consensus (`PRIMARY`)
- **DON'T:** Do NOT rely on single-node crash-detection assumptions when faulty consensus agents can commit send or receive omission failures.
- **WHEN:** Consensus protocols in distributed systems where faulty agents may omit sending or receiving required messages without halting cleanly.
- **WHY:** An omitted message leaves it ambiguous whether the sender failed to transmit or the receiver failed to accept, preventing single-node fault attribution unless failures at both ends of each link are combined into a link-state model and messages are verified via message chains.
- **PROOF:** "Rational Uniform Consensus with General Omission Failures" (arXiv:2208.07740v1) demonstrates that send/receive omissions defeat single-node crash detection and must be converted into a two-endpoint link-state model paired with a message-chain validation mechanism to detect faulty behavior. ([source](http://arxiv.org/abs/2208.07740v1))

### `PROG-036` — fhe_compiler_verification (`PRIMARY`)
- **DON'T:** Do NOT rely on crash monitoring or manual ground-truth test oracles to verify FHE programming frameworks that compile high-level programs into low-level FHE operations.
- **WHEN:** Developing, testing, or operating multi-layered FHE software stacks translating high-level programs into FHE operations for privacy-sensitive cloud, finance, or healthcare workloads.
- **WHY:** Implementation logic bugs in the multi-layered FHE translation pipeline rarely cause crashes and instead silently corrupt encrypted computations while returning valid-looking ciphertexts, compromising integrity and availability unless tested with FHE-semantic metamorphic relations.
- **PROOF:** "Detecting and Understanding Vulnerabilities in Fully Homomorphic Encryption Frameworks" (arXiv:2606.22519v1) evaluated the FHE-semantic metamorphic testing tool HERTA across 3 leading industry FHE frameworks and uncovered 21 previously unknown bugs impacting integrity and availability. ([source](http://arxiv.org/abs/2606.22519v1))

### `PROG-040` — go_dependency_management_grpc (`PRIMARY`)
- **DON'T:** Do not run `go get google.golang.org/grpc@latest` or upgrade `google.golang.org/grpc` to `v1.30.0` in Go modules that depend on `go.etcd.io/etcd/v3/clientv3/naming`.
- **WHEN:** Updating gRPC dependencies via Go modules in services importing `go.etcd.io/etcd/v3/clientv3/naming`.
- **WHY:** `grpc-go` PR #3314 deleted the previously deprecated `google.golang.org/grpc/naming` package in `v1.30.0`, causing `go mod tidy` and compilation of etcd `clientv3/naming` dependents to fail with missing-package errors.
- **PROOF:** GitHub issue etcd-io/etcd#12124 (referencing `grpc/grpc-go#3314`): running `go get google.golang.org/grpc@latest` (resolving `v1.30.0`) followed by `go mod tidy` failed because `go.etcd.io/etcd/v3/clientv3/naming` imports `google.golang.org/grpc/naming`, which `grpc-go` removed in `v1.30.0` in favor of `google.golang.org/grpc/resolver`. ([source](https://github.com/etcd-io/etcd/issues/12124))

### `PROG-041` — go_production_binary_debugging (`PRIMARY`)
- **DON'T:** Do not rely exclusively on compiler-aided static or dynamic concurrency detectors to pinpoint Go concurrency bugs in production or mixed-language (Go plus external non-Go libraries) binaries.
- **WHEN:** Diagnosing goroutine/channel concurrency bugs in production environments lacking source code for the application or external libraries, or in polyglot programs mixing Go with other languages.
- **WHY:** Compiler-instrumented Go detectors require full source availability and recompilation of all components and only support pure Go codebases, rendering them inapplicable to closed-source production deployments and hybrid binaries.
- **PROOF:** In "BinGo: Pinpointing Concurrency Bugs in Go via Binary Analysis", dynamic binary analysis correlated with Go goroutine and channel semantics identified concurrency bugs in real applications with zero false positives and moderate overhead without source code, recompilation, or runtime modification. ([source](http://arxiv.org/abs/2201.06753v2))

### `PROG-042` — homomorphic-encryption (`PRIMARY`)
- **DON'T:** DO NOT pre-generate a TFHE-rs radix WoPBS lookup table with WopbsKey::generate_lut_radix(&ct, ...) and reuse it after operations like server_key.smart_mul that alter the ciphertext's degree or carry state.
- **WHEN:** When evaluating radix lookup tables using tfhe::integer::wopbs::WopbsKey (e.g., PARAM_MESSAGE_2_CARRY_2_KS_PBS with WOPBS_PARAM_MESSAGE_2_CARRY_2_KS_PBS) on ciphertexts whose degree varies across homomorphic operations prior to wopbs().
- **WHY:** WopbsKey::generate_lut_radix is not carry-invariant and depends on the passed ciphertext's degree/carry state; once smart_mul changes ct's degree, applying the pre-generated LUT via wopbs(&ct, &lut) after keyswitch_to_wopbs_params mismatches the ciphertext's degree and produces an incorrect decrypted value.
- **PROOF:** tfhe-rs issue #1016: generating lut_1 via wopbs_key.generate_lut_radix(&ct, ...) on ct=encrypt(2), running ct = server_key.smart_mul(&mut ct, &mut ct_2) (2*4=8), keyswitching to WoPBS params, and running wopbs(&ct, &lut_1) does not yield the expected LUT output for 8. ([source](https://github.com/zama-ai/tfhe-rs/issues/1016))

### `PROG-043` — hybrid_program_analysis (`PRIMARY`)
- **DON'T:** Do NOT run standalone symbolic execution across entire large programs expecting it to maximize deep function coverage efficiently.
- **WHEN:** When analyzing large programs to maximize in-depth function coverage under finite time and solver budgets.
- **WHY:** Pure symbolic execution suffers from exponential path explosion and heavy SMT solver query bottlenecks on shallow paths, exhausting time budgets before reaching deep functions.
- **PROOF:** In "Improving Function Coverage with Munch: A Hybrid Fuzzing and Directed Symbolic Execution Approach", testing nine large open-source programs showed that hybrid fuzzing plus directed symbolic execution achieved higher in-depth function coverage with lower total analysis time and fewer SMT solver queries than symbolic execution alone. ([source](http://arxiv.org/abs/1711.09362v2))

### `PROG-046` — java_orm_jdbc_database_access (`PRIMARY`)
- **DON'T:** Do not assume adopting an ORM such as Hibernate eliminates relational database access defects or keeps failures concentrated in SQL syntax rather than framework API misuse.
- **WHEN:** When maintaining or auditing large-scale Java applications backed by relational DBMSs (such as MySQL or PostgreSQL) using JDBC or Hibernate.
- **WHY:** Switching from raw JDBC to Hibernate shifts the dominant failure mode from hand-written SQL query bugs (54% in JDBC) to ORM API misuse (38.7% in Hibernate) alongside Schema defects rather than removing application-DB boundary bugs.
- **PROOF:** In "An Empirical Study on the Characteristics of Database Access Bugs in Java Applications" (423 bugs across seven large-scale Java open-source applications), SQL queries, Schema, and API bugs covered 84.2% of all database access bugs, with SQL queries dominating JDBC (54%) and API misuse dominating Hibernate (38.7%). ([source](http://arxiv.org/abs/2405.15008v1))

### `PROG-047` — java_persistence (`PRIMARY`)
- **DON'T:** Do NOT apply uniform bug-prevention strategies across JDBC and Hibernate database-access layers, or assume an ORM eliminates DB-access defects by replacing raw SQL.
- **WHEN:** Developing or maintaining Java applications backed by relational DBMSs (MySQL, PostgreSQL) via JDBC or Hibernate.
- **WHY:** While SQL queries, Schema, and API defects cover 84.2% of database-access bugs, changing the persistence layer shifts the dominant failure mode: raw SQL query errors account for 54% of DB-access bugs in JDBC, whereas ORM API misuse accounts for 38.7% in Hibernate (and DB-access bug fixes modify different files than non-DB bug fixes).
- **PROOF:** In "An Empirical Study on the Characteristics of Database Access Bugs in Java Applications" (arXiv:2405.15008v1), manual analysis of 423 database access bugs across seven large-scale Java open-source applications using MySQL/PostgreSQL found SQL queries, Schema, and API caused 84.2% of bugs, with SQL query bugs dominating JDBC (54%) and API bugs dominating Hibernate (38.7%). ([source](http://arxiv.org/abs/2405.15008v1))

### `PROG-050` — mysql/ddl (`PRIMARY`)
- **DON'T:** DO NOT use CREATE INDEX IF NOT EXISTS syntax in MySQL DDL scripts.
- **WHEN:** Writing idempotent index-creation migrations for MySQL databases.
- **WHY:** MySQL grammar lacks the CREATE INDEX IF NOT EXISTS clause, causing migration scripts to abort immediately with ERROR 1064 (42000) syntax error.
- **PROOF:** "MySQL does not support the obvious format: CREATE INDEX IF NOT EXISTS index_name ON table(column) ERROR 1064 (42000): You have an error in your SQL syntax" ([source](https://dba.stackexchange.com/a/24541))

### `PROG-051` — mysql/ddl (`PRIMARY`)
- **DON'T:** DO NOT run ALTER TABLE ... ADD INDEX (col) in MySQL without first querying INFORMATION_SCHEMA.STATISTICS to verify the index does not already exist.
- **WHEN:** Re-running schema setup or migration scripts that add indexes via ALTER TABLE ... ADD INDEX in MySQL.
- **WHY:** ALTER TABLE ... ADD INDEX performs no existence check and silently creates duplicate indexes under auto-suffixed names (such as col and col_1), consuming extra storage and degrading write throughput.
- **PROOF:** "ALTER TABLE table_name ADD INDEX (column_to_index); ALTER TABLE table_name ADD INDEX (column_to_index); This will definitely create two indexes without checking. Each index will be assigned a name (perhaps column_to_index,column_to_index_1)." ([source](https://dba.stackexchange.com/a/24541))

### `PROG-053` — paid-acquisition-checkout (`PRIMARY`)
- **DON'T:** DO NOT create the user record, charge a credit card via a third-party processor, and return confirmation inside one combined SPA checkout transaction.
- **WHEN:** When building a Single-Page Application (SPA) paid-signup or checkout funnel backed by an external third-party payment gateway.
- **WHY:** If your internal database transaction fails or rolls back after the external gateway already captured the card charge, the customer's money is debited while your database retains zero record of the user or order—creating orphaned paying customers with no account and no automated recovery path.
- **PROOF:** In HN #33681263, a Starlink buyer's SPA signup captured payment to Starlink Internet Services Limited with no account or confirmation for weeks; [coding123] diagnoses the combined DB+CC rollback trap and specifies committing the user record in a separate transaction before displaying card collection. ([source](https://news.ycombinator.com/item?id=33681263))

### `PROG-054` — performance (`PRIMARY`)
- **DON'T:** NEVER assume internal network bandwidth is the microservice bottleneck or expect wire-rate throughput when endpoints execute uncached database queries.
- **WHEN:** When sizing microservice throughput over 1 Gbps+ internal networks serving ~5 KB JSON payloads backed by ~10 ms uncached database queries.
- **WHY:** A 1 Gbps link carries ~26,214 5-KB JSON responses/s per server pair, whereas an uncached 10 ms database query caps throughput at 100 queries/s—over 260x slower than the wire—so adding API servers hits the database latency wall immediately without caching and query optimization.
- **PROOF:** 1 Gbps is 131 072 KB per second. If an average JSON response is 5 KB (which is quite a lot!), you can send 26 214 responses per second through the wire with just with one pair of machines... If an average non-cached query to a database takes 10 ms., you're limited to 100 queries per second. 100 queries. 26 214 responses. ([source](https://softwareengineering.stackexchange.com/a/275741))

### `PROG-055` — postgresql/administration (`PRIMARY`)
- **DON'T:** DO NOT assume DROP DATABASE ... WITH (FORCE) (or dropdb on PostgreSQL 12 and earlier) will unconditionally drop a database that still has active state or unprivileged callers.
- **WHEN:** Force-dropping a PostgreSQL database via dropdb or DROP DATABASE mydb WITH (FORCE) while sessions, replication, or 2PC transactions exist.
- **WHY:** On PostgreSQL 12 and earlier, dropdb wraps plain DROP DATABASE and fails on any active connection; on PostgreSQL 13+, WITH (FORCE) still aborts if prepared transactions, active logical replication slots, or subscriptions exist, or if the executing user lacks pg_terminate_backend privileges.
- **PROOF:** "In PostgreSQL 12 and earlier , you cannot drop a database while clients are connected to it. At least, not with the dropdb utility" and for PG 13+ WITH (FORCE): "It doesn't terminate if prepared transactions, active logical replication slots or subscriptions are present in the target database. This will fail if the current user has no permissions to terminate other connections." ([source](https://dba.stackexchange.com/a/11895))

### `PROG-056` — postgresql/administration (`PRIMARY`)
- **DON'T:** DO NOT rely on ALTER DATABASE <db> CONNECTION LIMIT 0 to lock out reconnections during a manual force-drop, and DO NOT execute the drop while connected to the target database.
- **WHEN:** Executing the three-step manual force-drop sequence (block connections, pg_terminate_backend, DROP DATABASE) on PostgreSQL 12 and earlier.
- **WHY:** CONNECTION LIMIT 0 does not prevent superusers from reconnecting in the race window between pg_terminate_backend and DROP DATABASE (requiring pg_database.datallowconn = 'false' as superuser to block all logins), and being connected to the target database prevents dropping it.
- **PROOF:** "Do not use the database you want to drop." and "/* Method 2: use ALTER DATABASE. Superusers still can connect! ALTER DATABASE mydb CONNECTION LIMIT 0; */" vs "UPDATE pg_database SET datallowconn = 'false' WHERE datname = 'mydb';". ([source](https://dba.stackexchange.com/a/11895))

### `PROG-057` — postgresql/authentication (`PRIMARY`)
- **DON'T:** DO NOT switch PostgreSQL pg_hba.conf from md5 to scram-sha-256 without verifying client driver support, and DO NOT retain md5 where determined password attacks are in threat scope.
- **WHEN:** Configuring pg_hba.conf authentication methods for external or legacy application clients connecting to PostgreSQL.
- **WHY:** MD5 password hashing in pg_hba.conf is vulnerable to determined cryptographic attacks, whereas upgrading the rule to scram-sha-256 causes older PostgreSQL client libraries lacking SCRAM support to fail authentication outright.
- **PROOF:** "The authentication method was updated from md5 to scram-sha-256 because \"the MD5 hash algorithm is nowadays no longer considered secure against determined attacks.\" Please note that scram-sha-256 \"is the most secure of the currently provided methods, but it is not supported by older client libraries.\"" ([source](https://dba.stackexchange.com/a/84002))

### `PROG-058` — postgresql/indexing (`PRIMARY`)
- **DON'T:** DO NOT index opposing-direction multi-column range queries (col1 <= X AND col2 >= Y) with uniform ascending B-tree sort order on both range columns.
- **WHEN:** Querying an interval table with an equality predicate followed by two range bounds of opposite direction (e.g., id_phi = 0 AND start_date_time <= t1 AND end_date_time >= t2) over millions of rows.
- **WHY:** While single-column B-trees can scan backwards nearly as fast as forwards, an all-ascending index on (eq_col, start_ts, end_ts) forces PostgreSQL to scan every row matching the first two columns and post-filter the third; inverting the third column (end_date_time DESC) orders qualifying rows first so range traversal stops immediately at the first non-qualifying boundary.
- **PROOF:** "CREATE INDEX idx_time_limits_ts_inverse ON time_limits (id_phi, start_date_time, end_date_time DESC ); ... These are queried with range conditions of inverted sort order ( <= , >= ). ... The way you had the index, it has to read all rows matching on the first two columns and then filter on the third." ([source](https://dba.stackexchange.com/a/39599))

### `PROG-059` — postgresql/indexing (`PRIMARY`)
- **DON'T:** DO NOT add a separate single-column B-tree index on (a) when a composite B-tree index on (a, b) already exists.
- **WHEN:** Maintaining default B-tree indexes in PostgreSQL where queries filter on both (a, b) and (a) alone.
- **WHY:** Because a B-tree on (a, b) already satisfies all queries that an index on (a) can serve, keeping a standalone (a) index wastes disk/MAXALIGN-padded space, splits buffer cache residency across two structures instead of keeping one shared index hot, and adds write overhead.
- **PROOF:** "All of this applies to (default) B-tree indices, not other types. A composite index on (a,b) supports every query that an index on just (a) would. ... So an additional index on just (a) is redundant. ... The chance for it (or parts of it) to reside in (fast) cache grows when shared." ([source](https://dba.stackexchange.com/a/27493))

### `PROG-060` — postgresql/indexing (`PRIMARY`)
- **DON'T:** DO NOT assume a composite B-tree index on (b, a) serves queries on (a) like (a, b) does, or that adding b to (a) preserves PostgreSQL 13+ index deduplication savings.
- **WHEN:** Choosing column order in a PostgreSQL composite B-tree index or consolidating (a) into (a, b) on PostgreSQL 13+.
- **WHY:** B-tree leading-column usability is asymmetric so (b, a) cannot optimize standalone (a) predicates, and appending b reduces key duplication (even when a is unique under MVCC multi-version entries), shrinking PostgreSQL 13+ index deduplication compression.
- **PROOF:** "The same is not true for (b,a) vs. (a) ." and "Since Postgres 13 , index deduplication changes the picture gradually. Repeated index values can be compressed. An index on (a,b) is often less duplicative, so it gains less from deduplication. ... (There can still be duplicative entries due to the MVCC model, only one visible to any transaction at the same time, so adding b can still have a minor effect.)" ([source](https://dba.stackexchange.com/a/27493))

### `PROG-061` — postgresql/psql (`PRIMARY`)
- **DON'T:** DO NOT expect psql commands like \d or \dt to display tables belonging to other databases in the same PostgreSQL cluster or schemas outside search_path.
- **WHEN:** Connecting to PostgreSQL via psql (e.g., landing in the default postgres database) after creating tables in another database or non-search_path schema.
- **WHY:** PostgreSQL binds psql metadata visibility strictly to the single connected database and active search_path; tables in other databases remain completely hidden until you switch connections with \c <db_name>, and bare \dt omits schemas outside search_path unless you use \dt *..
- **PROOF:** "You will never see tables in other databases, these tables aren't visible. You have to connect to the correct database to see its tables (and other objects)." and "\dt : list all tables in the current database using your search_path" vs "\dt *. : list all tables in the current database regardless your search_path". ([source](https://dba.stackexchange.com/a/1288))

### `PROG-062` — postgresql/sql (`PRIMARY`)
- **DON'T:** DO NOT write INSERT INTO ... VALUES (SELECT ...) or rely on INSERT INTO target SELECT * positional column ordering without listing columns explicitly on both sides.
- **WHEN:** Copying rows between tables in PostgreSQL (especially when target and source schemas differ, such as an audit/version table with an extra surrogate serial id, or when columns evolve).
- **WHY:** Wrapping a SELECT inside VALUES (...) triggers an immediate SQL syntax error, and omitting explicit column lists in INSERT INTO ... SELECT * couples correctness to identical column counts and positional order, causing insertion errors or silent mis-mapping whenever columns differ or are altered.
- **PROOF:** "INSERT INTO items_ver VALUES (SELECT * FROM items WHERE item_id = 2); ... ERROR: syntax error at or near \"select\"" and "relying on column order is a bug waiting to happen (it can change, as can the number of columns) ... you should explicitly list columns for both the table you are inserting into and the query you are using for the source data". ([source](https://dba.stackexchange.com/a/2974))

### `PROG-063` — postgresql_character_encodings (`PRIMARY`)
- **DON'T:** DO NOT create PostgreSQL databases with the SQL_ASCII encoding for general text storage or when encoding conversions are needed.
- **WHEN:** When storing text from clients or expecting PostgreSQL encoding conversion functions to transcode characters between encodings.
- **WHY:** SQL_ASCII performs no character conversions in PostgreSQL encoding conversion functions; original raw bytes are simply treated as being in the target encoding subject only to validity checks without regard for byte meaning, causing a database to silently accumulate a mixture of different encodings with no reliable way to recover the original characters.
- **PROOF:** PostgreSQL 'Don't Do This' wiki documents that SQL_ASCII means 'no conversions' for all encoding conversion functions, resulting in an unrecoverable mixture of encodings unless extreme external care is taken. ([source](https://wiki.postgresql.org/wiki/Don%27t_Do_This))

### `PROG-064` — postgresql_character_encodings (`PRIMARY`)
- **DON'T:** DO NOT default to SQL_ASCII as the first choice even when ingesting unlabelled mixed-encoding inputs such as IRC channel logs or non-MIME-compliant emails.
- **WHEN:** When designing PostgreSQL storage for legacy or unlabelled byte streams with mixed or unknown character encodings.
- **WHY:** Using SQL_ASCII mixes arbitrary byte sequences inside text fields without encoding boundaries; storing raw bytes in bytea preserves binary payloads without false text conversion semantics, or autodetecting UTF8 while assuming non-UTF8 bytes belong to a specific fallback encoding like WIN1252 enforces deterministic decoding.
- **PROOF:** PostgreSQL 'Don't Do This' wiki explicitly advises using bytea or UTF8 autodetection with a specific fallback such as WIN1252 before considering SQL_ASCII as a last resort. ([source](https://wiki.postgresql.org/wiki/Don%27t_Do_This))

### `PROG-065` — postgresql_data_types (`PRIMARY`)
- **DON'T:** NEVER use PostgreSQL's money data type for financial amounts that require sub-cent precision or exact rounding semantics.
- **WHEN:** When designing PostgreSQL database schemas for monetary values, pricing, interest, or currency calculations where fractional cents occur or predictable decimal rounding is required.
- **WHY:** PostgreSQL implements money as a fixed-point machine integer that cannot represent fractions of a cent (or equivalent currency subunits) and applies built-in rounding behavior that diverges from standard financial rounding rules, silently truncating or misrounding amounts; numeric should be used instead.
- **PROOF:** PostgreSQL wiki "Don't Do This" documents that the money type is implemented as a machine int lacking sub-cent precision and producing undesirable rounding behavior, recommending numeric instead. ([source](https://wiki.postgresql.org/wiki/Don%27t_Do_This))

### `PROG-066` — postgresql_data_types (`PRIMARY`)
- **DON'T:** DO NOT store currency values in PostgreSQL's money column type without an explicit currency column, nor alter lc_monetary on databases containing money columns.
- **WHEN:** When storing monetary amounts across multiple currencies or in PostgreSQL clusters where the lc_monetary locale setting may change across sessions, migrations, or servers.
- **WHY:** The money type stores no currency identifier alongside the numeric value and assumes every money column matches the database's current lc_monetary locale setting, so changing lc_monetary silently reinterprets stored amounts under a different currency symbol and formatting scale.
- **PROOF:** PostgreSQL wiki "Don't Do This" shows that inserting '$10.00' into a money column while lc_monetary is 'en_US.UTF-8' retrieves as '10,00 Lei' or '¥1,000' if lc_monetary is subsequently changed. ([source](https://wiki.postgresql.org/wiki/Don%27t_Do_This))

### `PROG-067` — postgresql_datetime (`PRIMARY`)
- **DON'T:** DO NOT store now() into a reduced-precision timestamp or time column assuming PostgreSQL truncates sub-second fractional digits
- **WHEN:** When inserting or defaulting high-precision timestamps such as now() into a PostgreSQL column that drops fractional seconds
- **WHY:** PostgreSQL rounds off the fractional part instead of truncating it, so timestamps with fractional seconds >= 0.5 are rounded up and stored up to half a second in the future.
- **PROOF:** PostgreSQL Don't Do This wiki explains that storing now() into a column with reduced fractional precision rounds the fractional part and can store a value half a second in the future. ([source](https://wiki.postgresql.org/wiki/Don%27t_Do_This))

### `PROG-068` — postgresql_identifiers (`PRIMARY`)
- **DON'T:** DO NOT use uppercase characters in PostgreSQL table, column, or function identifiers; restrict names to `a-z`, `0-9`, and `_`.
- **WHEN:** Defining PostgreSQL tables, columns, functions, or other schema objects accessed by hand or across multiple database tools/ORMs that quote identifiers inconsistently.
- **WHY:** PostgreSQL folds all unquoted identifiers to lowercase while preserving exact casing on double-quoted identifiers. Any mismatch between tools that auto-quote identifiers and queries or tools that do not causes identifier lookup failures ("no such table").
- **PROOF:** `create table Foo()` creates `foo` (causing `select * from "Foo"` to fail with "no such table"), whereas `create table "Bar"()` creates `Bar` (causing `select * from Bar` and `select * from bar` to fail with "no such table"). ([source](https://wiki.postgresql.org/wiki/Don%27t_Do_This))

### `PROG-069` — postgresql_identifiers (`PRIMARY`)
- **DON'T:** DO NOT bake mixed-case or space-separated "pretty" report labels directly into PostgreSQL table or column definitions.
- **WHEN:** Designing PostgreSQL tables whose columns need human-readable capitalization or spacing in report outputs.
- **WHY:** Encoding presentation casing into underlying table or column names forces every query and tool to double-quote those identifiers consistently or fail with missing-identifier errors, whereas query-level `AS "..."` aliases achieve the display format without polluting schema identifiers.
- **PROOF:** Keep schema identifiers lowercase and apply output aliases at query time, e.g., `select character_name as "Character Name" from foo`. ([source](https://wiki.postgresql.org/wiki/Don%27t_Do_This))

### `PROG-070` — postgresql_partitioning (`PRIMARY`)
- **DON'T:** NEVER use PostgreSQL table inheritance (INHERITS) to implement table partitioning.
- **WHEN:** When partitioning a large table across child tables in PostgreSQL (outside niche temporal_tables row-versioning shortcuts, which still carry parent-table caveats).
- **WHY:** Inheritance-based partitioning requires bespoke code to route tuples and manage child tables, whereas PostgreSQL's native declarative partitioning handles tuple routing directly in the engine without custom code.
- **PROOF:** PostgreSQL 'Don't Do This' wiki states table inheritance should 'Never …almost' be used because native table partitioning replaced it with built-in tuple routing without bespoke code. ([source](https://wiki.postgresql.org/wiki/Don%27t_Do_This))

### `PROG-071` — postgresql_plpgsql_migration (`PRIMARY`)
- **DON'T:** DO NOT port temporary-table-based intermediate result patterns directly from other database systems as the default in PostgreSQL functions.
- **WHEN:** When migrating stored procedures from other RDBMSs or returning small/short-lived intermediate result sets from PL/pgSQL functions.
- **WHY:** Other database systems implement temporary tables with different storage and performance characteristics, whereas PostgreSQL incurs full table DDL and DML overhead for creation, population, and deletion; subqueries, WITH CTEs, RETURN QUERY, and PL/pgSQL composite-type arrays avoid catalog churn and DDL overhead.
- **PROOF:** PostgreSQL 'Don't Do This' wiki highlights cross-database migration traps and recommends replacing temporary-table-and-return functions with RETURNS TABLE + RETURN QUERY, WITH CTEs, subqueries, or arrays of composite types. ([source](https://wiki.postgresql.org/wiki/Don%27t_Do_This))

### `PROG-072` — postgresql_psql_authentication (`PRIMARY`)
- **DON'T:** DO NOT pass --password or -W to psql to connect routinely or to test whether a database user's password works.
- **WHEN:** When connecting with psql, especially against a server configured for peer authentication or when verifying user credentials and permissions.
- **WHY:** Passing --password/-W forces psql to prompt for a password before attempting to connect, even if the server does not require one. Under peer authentication, psql still logs you in when the user has no password set or when you enter the wrong password, creating the false impression that password authentication is enforced and your password is valid while subsequent connections from localhost or other OS users fail.
- **PROOF:** PostgreSQL 'Don't Do This' wiki notes that psql prompts automatically whenever the server requires a password, whereas -W causes misleading login successes under peer authentication. ([source](https://wiki.postgresql.org/wiki/Don%27t_Do_This))

### `PROG-073` — postgresql_query_execution (`PRIMARY`)
- **DON'T:** DO NOT assume that replacing temporary tables with WITH CTEs, RETURN QUERY, or PL/pgSQL composite arrays guarantees all intermediate processing remains in RAM.
- **WHEN:** When processing sufficiently large intermediate result sets via CTEs, RETURN QUERY, or PL/pgSQL arrays of composite types.
- **WHY:** Although CTEs, RETURN QUERY, and composite arrays eliminate system catalog DDL churn and work in read-only transactions, PostgreSQL does not pin all intermediate query/procedural state to RAM and will spill sufficiently large intermediate results to temporary files on disk.
- **PROOF:** PostgreSQL 'Don't Do This' wiki notes that temp-table alternatives 'do not guarantee that all processing occurs in RAM; sufficiently large intermediate results may spill to temporary files'. ([source](https://wiki.postgresql.org/wiki/Don%27t_Do_This))

### `PROG-074` — postgresql_query_planning (`PRIMARY`)
- **DON'T:** DO NOT use char(n) columns in tables queried by drivers that bind string parameters explicitly as text or varchar
- **WHEN:** When an indexed char(n) column is compared against a parameterized query whose database driver explicitly types the bound parameter as text or varchar
- **WHY:** The type discrepancy between char(n) and the explicitly typed text or varchar parameter can prevent PostgreSQL from using an index on the char(n) column, causing hidden production slowdowns that do not appear when running ad-hoc manual queries.
- **PROOF:** PostgreSQL Don't Do This wiki warns that comparing a char(n) field against a parameter typed by a driver as text or varchar can unexpectedly prevent index usage and does not show up in manual queries. ([source](https://wiki.postgresql.org/wiki/Don%27t_Do_This))

### `PROG-075` — postgresql_replication_hot_standby (`PRIMARY`)
- **DON'T:** NEVER create or modify temporary tables inside PostgreSQL functions or queries intended to run on read-only replicas (hot standbys).
- **WHEN:** When running read queries or STABLE PL/pgSQL functions against PostgreSQL hot-standby read-only replicas.
- **WHY:** Temporary tables cannot be created or modified on PostgreSQL hot standbys; a function that otherwise only reads permanent tables becomes completely unusable on a read-only replica solely because it creates a temporary table for intermediate results.
- **PROOF:** PostgreSQL 'Don't Do This' wiki warns that temporary tables cannot be created or modified on hot standbys, whereas subqueries, CTEs (WITH), RETURN QUERY, and composite arrays run in read-only transactions. ([source](https://wiki.postgresql.org/wiki/Don%27t_Do_This))

### `PROG-076` — postgresql_rules_and_triggers (`PRIMARY`)
- **DON'T:** NEVER write non-trivial PostgreSQL RULEs (CREATE RULE) to implement conditional trigger-like logic.
- **WHEN:** When intercepting SQL statements (INSERT, UPDATE, DELETE, SELECT) where developers intend conditional procedural behavior.
- **WHY:** PostgreSQL rules appear to express conditional logic, but they actually rewrite the incoming query to modify it or append additional queries to it, causing non-trivial rules to behave incorrectly under query rewriting semantics.
- **PROOF:** PostgreSQL 'Don't Do This' wiki explicitly states that rules rewrite queries rather than acting as conditional logic and warns that 'all non-trivial rules are incorrect'. ([source](https://wiki.postgresql.org/wiki/Don%27t_Do_This))

### `PROG-077` — postgresql_schema_validation (`PRIMARY`)
- **DON'T:** DO NOT use char(n) to store or enforce fixed-length identifiers such as country codes, hashes, or external IDs
- **WHEN:** When modeling columns whose values must always be exactly N characters long in PostgreSQL
- **WHY:** char(n) does not reject values shorter than n characters—it silently pads them with trailing spaces—providing no exact-length enforcement and no format validation compared to text with a CHECK constraint.
- **PROOF:** PostgreSQL Don't Do This wiki recommends text or a domain over text with CHECK(length(VALUE)=3) or CHECK(VALUE ~ '^[[:alpha:]]{3}$') instead of char(n) for country codes and hashes. ([source](https://wiki.postgresql.org/wiki/Don%27t_Do_This))

### `PROG-078` — postgresql_schema_validation (`PRIMARY`)
- **DON'T:** DO NOT rely on varchar(n) alone to enforce real string-format constraints on constrained text columns
- **WHEN:** When a PostgreSQL text field requires validation rules beyond a maximum character count, such as minimum length or restricted character sets
- **WHY:** varchar(n) only checks the upper character count and silently accepts empty strings, under-length values, or invalid characters, whereas a CHECK constraint on text/varchar enforces minimum length, character set, and maximum length in one place.
- **PROOF:** PostgreSQL Don't Do This wiki recommends replacing arbitrary varchar(n) caps with CHECK constraints that enforce minimum length, allowed characters, and maximum string length together. ([source](https://wiki.postgresql.org/wiki/Don%27t_Do_This))

### `PROG-079` — postgresql_sql (`PRIMARY`)
- **DON'T:** DO NOT use `NOT IN (SELECT ...)` in PostgreSQL when the subquery column can return `NULL`.
- **WHEN:** Excluding rows in SQL using a subquery (`NOT IN (SELECT ...)`), unless the inner column is guaranteed non-null and `NULL` short-circuiting is intentionally desired.
- **WHY:** `col IN (val, NULL)` evaluates to `TRUE` if `col = val` and `NULL` otherwise—never `FALSE`. Since `NOT (NULL)` evaluates to `NULL` rather than `TRUE`, `NOT (col IN (...))` can never evaluate to `TRUE` whenever any `NULL` appears in the subquery result, causing the entire query to return 0 rows.
- **PROOF:** `select * from foo where foo.col not in (select bar.x from bar);` returns 0 rows if any value of `bar.x` is `NULL`; rewriting as `select * from foo where not exists (select from bar where foo.col = bar.x);` avoids the `NULL` trap. ([source](https://wiki.postgresql.org/wiki/Don%27t_Do_This))

### `PROG-080` — postgresql_sql (`PRIMARY`)
- **DON'T:** DO NOT pass value lists or bound parameters that may contain `NULL` into PostgreSQL `NOT IN (...)`.
- **WHEN:** Filtering with `NOT IN (list_of_values)` when values are supplied dynamically (e.g., via query parameters) or could include `NULL`, rather than strictly fixed non-null constants.
- **WHY:** Three-valued SQL logic causes `col IN (..., NULL)` to return either `TRUE` or `NULL` (never `FALSE`). Negating `NULL` yields `NULL`, which fails the `WHERE` predicate for every row and silently drops the entire result set.
- **PROOF:** `select * from foo where col not in (1,null);` always returns 0 rows regardless of the values in `foo.col`. ([source](https://wiki.postgresql.org/wiki/Don%27t_Do_This))

### `PROG-081` — postgresql_sql (`PRIMARY`)
- **DON'T:** DO NOT use `NOT IN (SELECT ...)` for row exclusion on PostgreSQL tables that can grow beyond small test sizes.
- **WHEN:** Writing exclusion queries between tables whose subquery output size can exceed PostgreSQL's small hashed-Subplan threshold.
- **WHY:** Because of `NOT IN`'s `NULL` semantics, the PostgreSQL query planner cannot rewrite `NOT IN (SELECT ...)` into an anti-join and must execute either a hashed Subplan (permitted only for small result sets) or a plain Subplan with O(N^2) complexity.
- **PROOF:** Small-scale tests using `NOT IN (SELECT ...)` pass quickly via a hashed Subplan, but production queries degrade to an O(N^2) plain Subplan and slow down by 5 or more orders of magnitude once the size threshold is crossed; `NOT EXISTS (SELECT ...)` enables proper anti-join planning. ([source](https://wiki.postgresql.org/wiki/Don%27t_Do_This))

### `PROG-082` — postgresql_storage_performance (`PRIMARY`)
- **DON'T:** DO NOT use char(n) expecting fixed-width storage or faster string operations than varchar(n) or text
- **WHEN:** When designing PostgreSQL table columns with multi-byte character encodings or seeking fixed-width storage efficiency
- **WHY:** Multi-byte characters vary in byte length so PostgreSQL stores char(n) as a variable-length type anyway; the mandatory space-padding wastes disk/memory space and slows operations because spaces must be stripped in many execution contexts.
- **PROOF:** PostgreSQL Don't Do This wiki explains that char(n) is not a fixed-width storage type because characters can occupy multiple bytes, so it wastes space on padding while still using variable-length storage and running slower due to space stripping. ([source](https://wiki.postgresql.org/wiki/Don%27t_Do_This))

### `PROG-083` — postgresql_temporal (`PRIMARY`)
- **DON'T:** DO NOT use `BETWEEN` with date literals to filter PostgreSQL `timestamp` or `timestamptz` columns across consecutive periods.
- **WHEN:** Querying continuous timestamp ranges (including translating habits from discrete integer or `date` `BETWEEN` queries).
- **WHY:** `BETWEEN` evaluates a closed interval inclusive of both endpoints (`>=` start AND `<=` end). A date literal upper bound casts to midnight (`00:00:00.000000`), omitting the rest of that day while double-counting exact-midnight rows if the next period starts on the same date.
- **PROOF:** `SELECT * FROM blah WHERE timestampcol BETWEEN '2018-06-01' AND '2018-06-08'` includes `2018-06-08 00:00:00.000000` while excluding later timestamps on `2018-06-08`; replace with `SELECT * FROM blah WHERE timestampcol >= '2018-06-01' AND timestampcol < '2018-06-08'`. ([source](https://wiki.postgresql.org/wiki/Don%27t_Do_This))

### `PROG-084` — postgresql_temporal (`PRIMARY`)
- **DON'T:** DO NOT use `timestamp` (`timestamp without time zone`) in PostgreSQL to store real points in time that undergo cross-timezone or cross-DST arithmetic.
- **WHEN:** Storing event instants whenever timestamps may originate from multiple locations/timezones or be compared or subtracted across Daylight Saving Time transitions.
- **WHY:** `timestamp without time zone` records only a wall-clock date and time with no timezone or offset context, so PostgreSQL cannot resolve what absolute instant it represents when computing intervals across zones or across DST shifts.
- **PROOF:** `timestamptz` stores an absolute point in time (microseconds since January 1st, 2000 in UTC) and computes differences accurately across timezones and Daylight Saving Time changes, whereas `timestamp` stores only a timezone-less calendar-and-clock snapshot and produces wrong answers between different locations or summer vs. winter timestamps. ([source](https://wiki.postgresql.org/wiki/Don%27t_Do_This))

### `PROG-085` — postgresql_temporal (`PRIMARY`)
- **DON'T:** DO NOT store UTC timestamps in a PostgreSQL `timestamp` (`timestamp without time zone`) column.
- **WHEN:** Migrating schemas or conventions from databases without proper timezone support to PostgreSQL where UTC storage is desired (use `timestamptz` instead).
- **WHY:** PostgreSQL has no metadata indicating that a `timestamp without time zone` column holds UTC values, breaking implicit instant-aware timezone conversions and forcing error-prone multi-step `AT TIME ZONE` re-interpretation chains for every local-time calculation.
- **PROOF:** Finding "the midnight prior to `x.datecol` in `u.timezone`" on a naive UTC `timestamp without time zone` column requires `date_trunc('day', x.datecol AT TIME ZONE 'UTC' AT TIME ZONE u.timezone) AT TIME ZONE u.timezone AT TIME ZONE 'UTC'` instead of native `timestamptz` operations. ([source](https://wiki.postgresql.org/wiki/Don%27t_Do_This))

### `PROG-086` — postgresql_temporal (`PRIMARY`)
- **DON'T:** DO NOT truncate or compare `now()` directly against a naive UTC `timestamp without time zone` column without explicit round-trip `AT TIME ZONE` conversions.
- **WHEN:** Computing user-timezone boundaries (such as local midnight) from `now()` when querying or comparing against a `timestamp without time zone` column storing UTC values.
- **WHY:** Because `now()` returns `timestamptz` while a `timestamp without time zone` UTC column lacks timezone metadata, `AT TIME ZONE u.timezone` converts `now()` into an untyped local wall-clock `timestamp` that must be converted back through `u.timezone` to `timestamptz` and then re-cast to `'UTC'` to match the naive UTC column.
- **PROOF:** Computing "last midnight in `u.timezone`" as a naive UTC timestamp requires `date_trunc('day', now() AT TIME ZONE u.timezone) AT TIME ZONE u.timezone AT TIME ZONE 'UTC'`. ([source](https://wiki.postgresql.org/wiki/Don%27t_Do_This))

### `PROG-087` — postgresql_temporary_tables (`PRIMARY`)
- **DON'T:** DO NOT create and drop temporary tables inside frequently executed application code, functions, or stored procedures.
- **WHEN:** When holding short-lived intermediate query results inside frequently called functions, stored procedures, or hot-path transactions.
- **WHY:** PostgreSQL temporary tables are real database tables rather than pure in-memory collections; repeatedly creating and dropping them modifies system catalogs and generates dead tuples in those catalogs, causing system catalog bloat and database-wide performance degradation alongside unnecessary DDL and DML overhead.
- **PROOF:** PostgreSQL 'Don't Do This' wiki documents that temporary tables are real cataloged tables whose repeated creation and deletion generates dead tuples in system catalogs, degrading database-wide performance. ([source](https://wiki.postgresql.org/wiki/Don%27t_Do_This))

### `PROG-088` — postgresql_temporary_tables (`PRIMARY`)
- **DON'T:** DO NOT repeatedly create and drop a temporary table per statement or function call when a workload genuinely requires a temporary table for multi-statement reuse, indexing, or ANALYZE.
- **WHEN:** When intermediate results must be reused across multiple SQL statements, indexed, or analyzed within a primary read-write session.
- **WHY:** Repeated CREATE TEMP TABLE and DROP TABLE cycles continuously insert and delete system catalog rows, causing catalog bloat; creating the temporary table once per session and reusing it eliminates repeated catalog DDL churn (though it still cannot execute on read-only replicas).
- **PROOF:** PostgreSQL 'Don't Do This' wiki advises creating necessary temporary tables once per session and reusing them rather than repeatedly creating and dropping them to reduce system catalog churn. ([source](https://wiki.postgresql.org/wiki/Don%27t_Do_This))

### `PROG-089` — postgresql_text_types (`PRIMARY`)
- **DON'T:** DO NOT rely on char(n) comparison ordering in whitespace-sensitive collations or mix char(n) with LIKE, regular expressions, varchar, or text
- **WHEN:** When comparing char(n) values under collations where whitespace is significant (such as collate "C"), converting char(n) to other string types, or matching with LIKE/regex
- **WHY:** char(n) physically pads values with spaces to width n but ignores trailing spaces during character-to-character comparison while stripping trailing spaces upon conversion to other string types, whereas varchar, text, LIKE, and regular expressions treat trailing spaces as semantically significant.
- **PROOF:** PostgreSQL Don't Do This wiki shows SELECT 'a '::CHAR(2) collate "C" < E'a\n'::CHAR(2) evaluates to true even though space sorts after newline in C locale, and warns trailing spaces are stripped when converting character to text/varchar while remaining significant in LIKE and regex. ([source](https://wiki.postgresql.org/wiki/Don%27t_Do_This))

### `PROG-090` — postgresql_text_types (`PRIMARY`)
- **DON'T:** DO NOT set an arbitrary length cap like varchar(20) or cargo-culted varchar(255) when you actually want unbounded text
- **WHEN:** When choosing string column types for fields like surnames or general text without a true domain upper-bound requirement
- **WHY:** varchar(n) provides zero space savings and zero performance benefit over varchar (without length) or text, yet throws hard insert errors whenever real-world data exceeds n characters.
- **PROOF:** PostgreSQL Don't Do This wiki notes that varchar(n), varchar, and text use the exact same storage space and have no measurable performance difference for identical strings, while varchar(20) on a surname fails on "Hubert Blaine Wolfeschlegelsteinhausenbergerdorff". ([source](https://wiki.postgresql.org/wiki/Don%27t_Do_This))

### `PROG-091` — postgresql_timezones (`PRIMARY`)
- **DON'T:** DO NOT pass a bare fixed numeric offset string (instead of an ISO zone name, abbreviation, or INTERVAL) to AT TIME ZONE
- **WHEN:** When applying AT TIME ZONE with a fixed numeric offset rather than an ISO time zone name/abbreviation or an INTERVAL value
- **WHY:** PostgreSQL does not accept fixed offsets in place of ISO zone names and interprets them as custom POSIX time zone specifications, where positive values shift west and negative values shift east—inverting ISO sign conventions.
- **PROOF:** PostgreSQL Don't Do This wiki states that fixed offset strings invoke POSIX sign rules where positive shifts west, whereas AT TIME ZONE INTERVAL '04:00' follows ISO offset convention. ([source](https://wiki.postgresql.org/wiki/Don%27t_Do_This))

### `PROG-093` — regex-engines (`PRIMARY`)
- **DON'T:** DO NOT evaluate backtracking (Perl/NFA-style) regular expressions with unbounded greedy quantifiers before an anchor or mismatching suffix (e.g., `\s+$` or complex URL patterns) on untrusted or unbounded-length inputs.
- **WHEN:** String validation, trimming, or HTTP proxy URL routing using a backtracking NFA regex engine (rather than a Thompson NFA/DFA engine or substring scan) on strings tens of thousands of characters long.
- **WHY:** When a greedy quantifier consumes a long matching run (e.g., 20,000+ spaces) and fails at `$` or a trailing token, the backtracking engine unwinds and retries sub-alignments across shrinking prefixes, scaling CPU time superlinearly/quadratically with input length and saturating server CPUs into a denial-of-service outage.
- **PROOF:** Stack Overflow outage caused by `\s+$` on ~20,000 consecutive spaces without end-of-string; replicated by HN commenter `junke` on 40,000 spaces ending in `+`; and `chubot`'s proxy server DoS outage from a URL-matching regex. ([source](https://news.ycombinator.com/item?id=12131909))

### `PROG-094` — regex-engines (`PRIMARY`)
- **DON'T:** DO NOT use an end-anchored unbounded repetition (`\s+$`) in a backtracking regex engine to check trailing-whitespace runs when a substring check or an explicit optional non-matching absorber (`\s+\S?`) can be used instead.
- **WHEN:** Using a backtracking regex engine where switching to a DFA engine or non-regex parser is unavailable and the pattern checks whether a greedy character-class run reaches end-of-string.
- **WHY:** An end anchor forces a failing mismatch that triggers repeated backtracking across the consumed run and subsequent start positions, whereas appending an optional complementary character (`[^\s]?`) lets the match succeed on the first pass and lets the caller check in O(1) whether that optional capture is empty.
- **PROOF:** Empirical benchmark in HN thread #12131909 (`junke`): `(:greedy-repetition 1 nil :whitespace-char-class)` + `$` exhibited rapidly growing non-match time on 40,000 spaces ending in `+`, whereas replacing `$` with `(:greedy-repetition 0 1 :non-whitespace-char-class)` terminated immediately on both 40,000-char matching and non-matching strings. ([source](https://news.ycombinator.com/item?id=12131909))

### `PROG-095` — rust-unsafe-concurrency (`PRIMARY`)
- **DON'T:** DO NOT dereference raw pointers to create intermediate references or reborrows (such as `(*ptr).as_ptr()` on `MaybeUninit<T>`) on lock-free queue slots concurrently written via non-atomic moves (`write_via_move`).
- **WHEN:** Unsafe Rust lock-free ring buffers or multi-threaded work-stealing task queues where one worker writes a slot via non-atomic move (`intrinsics::write_via_move`) while another worker reads or steals from the buffer.
- **WHY:** In Rust's aliasing/memory model, dereferencing or copying/moving a reference triggers a retag event that licenses compiler optimizations to insert speculative reads or writes; from a data-race standpoint, a retag is equivalent to a read or write, causing immediate Undefined Behavior against a concurrent non-atomic write.
- **PROOF:** Miri data-race UB reproduced deterministically in `tokio-1.48.0/src/runtime/scheduler/multi_thread/queue.rs:525` (`self.0.buffer[src_idx].with(|ptr| unsafe { ptr::read((*ptr).as_ptr()) })`) triggered by safe caller code in `atomic-waitgroup-rs` wrapping `Waker` with `parking_lot::Mutex`. ([source](https://github.com/tokio-rs/tokio/issues/7712))

### `PROG-096` — rust_allocators_memory_safety (`PRIMARY`)
- **DON'T:** Do NOT use unchecked arithmetic (`+` or `*`) in `Layout` allocator helper implementations; use overflowing arithmetic (`overflowing_add`, `overflowing_mul`) instead.
- **WHEN:** Implementing or auditing default methods on `struct Layout` in Rust's `alloc` / `std::heap` allocator interfaces.
- **WHY:** Unchecked addition and multiplication in `Layout` size or alignment calculations silently overflow or wrap on boundary inputs instead of catching arithmetic overflow, corrupting allocation layout invariants.
- **PROOF:** Rust Allocator traits and `std::heap` tracking issue `rust-lang/rust#32838` (PR `rust-lang/rust#42313`) flags a source-code FIXME to audit `Layout` default implementations specifically for overflow errors and switch to `overflowing_add` and `overflowing_mul` as necessary. ([source](https://github.com/rust-lang/rust/issues/32838))

### `PROG-097` — rust_unsafe_memory_model (`PRIMARY`)
- **DON'T:** Do NOT call `std::mem::zeroed()` on any type `T` whose validity invariant is not satisfied by an all-zero bit pattern; use `MaybeUninit<T>` instead.
- **WHEN:** Zero-initializing values of type `T` in Rust via `mem::zeroed` rather than initializing incrementally through `MaybeUninit<T>`.
- **WHY:** Constructing a value via `mem::zeroed` produces immediate undefined behavior ("insta-UB") at the moment of construction—before any read occurs—whenever an all-0-bits representation violates `T`'s validity invariant.
- **PROOF:** Rust RFC 1892 tracking issue `rust-lang/rust#53491` explicitly states when deciding not to deprecate `mem::zeroed` that documentation must warn developers "this is insta-UB if all-0-bits does not satisfy the type's validity invariant." ([source](https://github.com/rust-lang/rust/issues/53491))

### `PROG-098` — rust_unsafe_memory_model (`PRIMARY`)
- **DON'T:** Do NOT call `MaybeUninit::into_inner` (or deprecated `mem::uninitialized`) on an uninhabited type `T`.
- **WHEN:** Attempting to extract an initialized value of an uninhabited type `T` from `MaybeUninit<T>` in Rust.
- **WHY:** Uninhabited types have no valid bit patterns or inhabitants; `MaybeUninit::into_inner` explicitly panics at runtime when `T` is uninhabited (mirroring `mem::uninitialized`) rather than permitting undefined behavior or returning a value.
- **PROOF:** Rust RFC 1892 tracking issue `rust-lang/rust#53491` records as completed (`done`) making `MaybeUninit::into_inner` panic when `T` is uninhabited, matching `mem::uninitialized`'s existing panic behavior. ([source](https://github.com/rust-lang/rust/issues/53491))

### `PROG-100` — software_maintenance_bug_localization (`PRIMARY`)
- **DON'T:** Do not assume database access bugs share the same modified-file footprint in bug-fixing commits as non-database application bugs.
- **WHEN:** When building or applying bug localization, code-review routing, or defect-prediction heuristics calibrated on general non-database commits in RDBMS-backed Java codebases.
- **WHY:** Although reported bug counts trend similarly, fixes for database access defects span distinct SQL, schema, configuration, and DB-API files rather than general business-logic files, causing general localization heuristics to mispredict fix locations.
- **PROOF:** Manual analysis of bug reports and commit histories for 423 database access bugs across seven Java applications in "An Empirical Study on the Characteristics of Database Access Bugs in Java Applications" found that DB and non-DB access bugs follow similar reporting trends but touch different sets of modified files in bug-fixing commits. ([source](http://arxiv.org/abs/2405.15008v1))

### `PROG-101` — sql/indexing (`PRIMARY`)
- **DON'T:** NEVER define both a UNIQUE constraint and an explicit CREATE UNIQUE INDEX on the same column.
- **WHEN:** Defining a table column that needs both uniqueness enforcement and indexed lookup performance.
- **WHY:** A UNIQUE constraint already creates an underlying unique index automatically, and the RDBMS does not deduplicate an additional explicit CREATE UNIQUE INDEX on that field—maintaining two identical indexes that waste storage and double index maintenance overhead on every INSERT and UPDATE.
- **PROOF:** "if you use both a unique constraint and a unique index on the same field the database will not be bright enough to see the duplication, so you will end up with two indexes which will consume extra space and slow down row inserts/updates." ([source](https://dba.stackexchange.com/a/147))

### `PROG-102` — sql/indexing (`PRIMARY`)
- **DON'T:** DO NOT rely on an implicit UNIQUE constraint's backing index when queries depend on index hints or must retain the index if uniqueness is later removed.
- **WHEN:** Using a column for frequent searching, sorting, filtering, or explicit WITH(INDEX(...)) query hints while also enforcing uniqueness.
- **WHY:** Implicit constraint indexes have generated names that cannot be reliably targeted in index hints, and dropping the UNIQUE constraint when business rules relax deletes the backing index outright—silently regressing query plans unless replaced by an explicit non-unique index.
- **PROOF:** "if the uniqueness requirement is changed in a later revision of the application you (or some other coder) will know to make sure a non-unique index is put in place of the unique one (just removing a unique constraint would remove the index completely). Also a specific index can be named in an index hint (i.e. WITH(INDEX(ix_index_name)), which I don't think is the case for the index created behind the scenes for managing uniqueness as you are unlikely to know its name." ([source](https://dba.stackexchange.com/a/147))

### `PROG-103` — sql/query-semantics (`PRIMARY`)
- **DON'T:** NEVER rely on SELECT query result ordering in MySQL or any SQL RDBMS without specifying an ORDER BY clause.
- **WHEN:** Executing SELECT statements (even against simple indexed tables such as MySQL MEMORY tables) where downstream code assumes insertion order or stable row order.
- **WHY:** By the SQL-92 standard, relational tables have no inherent row order; without an explicit ORDER BY clause, row ordering is strictly implementation-dependent and the engine provides zero guarantee of consistency across queries, plans, or versions.
- **PROOF:** "MySQL sorts the records however it wants without any guarantee of consistency. If you intend to rely on this order for anything, you must specify your desired order using ORDER BY . ... SQL-92 spec ... If an <order by clause> is not specified, then the ordering of the rows of Q is implementation-dependent." ([source](https://dba.stackexchange.com/a/6053))

### `PROG-104` — sql_query_engines (`PRIMARY`)
- **DON'T:** Do NOT patch a SQL dispatch-handler bug (in argument extraction, type checking, or permission validation) in a DBMS without systematically auditing and fixing syntactic sibling handlers that share the same implementation pattern.
- **WHEN:** Fixing parser or executor bugs in grammar-driven SQL DBMSs (such as MariaDB, MySQL, OceanBase, or CockroachDB).
- **WHY:** DBMSs implement distinct SQL constructs through grammar-driven dispatch handlers that share common patterns for argument extraction, type checking, and permission validation; hardening only the handler exercised by a single bug report leaves identical semantic flaws unpatched in syntactic sibling handlers.
- **PROOF:** In "Fix One, Miss Another: Leveraging Historical Bug Fixes to Uncover Residual Bugs in Database Systems" (arXiv:2611.07739v1), projecting historical bug-fix trigger profiles onto syntactic siblings via Reaper across MariaDB, MySQL, OceanBase, and CockroachDB uncovered 61 previously unknown sibling bugs (57 confirmed by developers, 13 fixed). ([source](http://arxiv.org/abs/2611.07739v1))

### `PROG-105` — sql_query_engines (`PRIMARY`)
- **DON'T:** Do NOT validate mutated sibling-handler DBMS test outputs using naive behavioral checks without a fix-derived validation profile and staged validation.
- **WHEN:** Automated grammar-guided test mutation to detect residual sibling bugs across complex SQL DBMSs.
- **WHY:** Complex DBMS semantics produce legitimate behavioral variations under mutated sibling SQL constructs; without a validation profile capturing the exact semantic evidence that separates buggy from valid behavior and staged filtering, automated testing produces excessive false positives.
- **PROOF:** In "Fix One, Miss Another: Leveraging Historical Bug Fixes to Uncover Residual Bugs in Database Systems" (arXiv:2611.07739v1), Reaper uses an inferred validation profile combined with staged validation specifically to reduce false positives caused by complex DBMS behavior, achieving 57 developer confirmations out of 61 reported bugs. ([source](http://arxiv.org/abs/2611.07739v1))

### `PROG-106` — sqlserver/diagnostics (`PRIMARY`)
- **DON'T:** DO NOT expect SQL Server deadlocks to be recorded in the error log unless trace flags 1204 and 3605 are explicitly enabled.
- **WHEN:** Investigating intermittent application deadlock exceptions in SQL Server after they occur in production.
- **WHY:** SQL Server suppresses deadlock details from the error log by default, leaving no post-mortem deadlock trace unless trace flags 1204 and 3605 were turned on beforehand.
- **PROOF:** "By default, deadlocks are not written in the error log. You can cause SQL to write deadlocks to the error log with trace flags 1204 and 3605. Write deadlock info to the SQL Server error log: DBCC TRACEON(-1, 1204, 3605)" ([source](https://dba.stackexchange.com/a/160))

### `PROG-107` — sqlserver/parallel-deadlocks (`PRIMARY`)
- **DON'T:** DO NOT treat SQL Server "deadlocked on lock | communication buffer resources" as a standard two-transaction table lock or simple low-memory failure without inspecting the parallel query execution plan.
- **WHEN:** Diagnosing a SQL Server deadlock mentioning "communication buffer resources" where the XML deadlock graph (from system_health) shows e_waitPipeGetRow consumer waiters and multiple processes at the same execution stack point.
- **WHY:** The failure is an intra-query parallel deadlock across parallel exchange pipe buffers within a single query's execution plan rather than contention between separate application queries, so tuning external transaction locking or assuming pure RAM exhaustion misses the root cause.
- **PROOF:** "Transaction (Process ID 53) was deadlocked on lock | communication buffer resources with another process ... This lock type is commonly seen with deadlock queries that SQL Server has executed as parallel, sometimes referred to as \"intra-query parallel deadlocks\". ... you will notice different process IDs showing the same bit of code within the execution stack. ... <waiter event=\"e_waitPipeGetRow\" type=\"consumer\"" ([source](https://dba.stackexchange.com/a/72170))

### `PROG-108` — systems-programming (`PRIMARY`)
- **DON'T:** NEVER send latency-critical production traffic to an unwarmed JVM or let transaction-path classes load lazily or evict from perm generation.
- **WHEN:** When running low-latency Java transaction flows on a Hotspot JVM.
- **WHY:** Hotspot interprets bytecode until ~10,000 observations trigger server JIT compilation, and classloading performs sequential disk I/O; cold execution or class eviction from perm generation stalls hot transactions on interpretation and synchronous disk reads.
- **PROOF:** Warm up your JVM. Bytecode starts starts off being interpreted for Hotspot and then gets compiled on the server after 10K observations... Classloading is a sequential process that involves IO to disk. Make sure all the classes for your main transaction flows are loaded upfront and that they never get evicted from the perm generation. ([source](https://softwareengineering.stackexchange.com/a/142901))

### `PROG-109` — systems-programming (`PRIMARY`)
- **DON'T:** NEVER run hard low-latency services on a hypervisor or oversubscribe runnable threads beyond physical CPU cores without core pinning.
- **WHEN:** When building low-latency systems where CPU cache residency and scheduling determinism govern tail latency.
- **WHY:** Hypervisor virtualization and thread oversubscription force OS preemption, context switches, and CPU cache misses—the single largest latency cost—so runnable threads must have dedicated physical cores pinned with taskset or numactl.
- **PROOF:** If you need low-latency don't run on a hypervisor. Ensure you have sufficient cores for all threads that need to be in the runnable state. Cache misses are your biggest cost to performance. Use algorithms that are cache friendly and set affinity to processor cores either with taskset or numactl ([source](https://softwareengineering.stackexchange.com/a/142901))

### `PROG-114` — zkvm_fuzzing_and_testing (`PRIMARY`)
- **DON'T:** Do NOT test zkVM constraint systems solely using honest prover executions without active fault injection and metamorphic equivalence checks.
- **WHEN:** Automated testing and bug-hunting in zkVM execution logic and arithmetic constraint systems.
- **WHY:** Honest prover runs naturally satisfy intended execution invariants and therefore fail to exercise under-constrained witness states; without fault injection to mimic a malicious or buggy prover, overly weak constraints that break soundness remain undetected.
- **PROOF:** "Arguzz: Testing zkVMs for Soundness and Completeness Bugs" combines semantically equivalent program pairs merged into a single Rust program with known output (metamorphic testing) and active VM fault injection to expose overly weak constraints across RISC Zero, Nexus, Jolt, SP1, OpenVM, and Pico. ([source](http://arxiv.org/abs/2509.10819v1))

### `PROG-157` — bash_arithmetic_command_injection (`PRIMARY`)
- **DON'T:** NEVER pass unsanitized external input into (( ... )), let, array indices, [[ -gt ]], or unquoted [ $var -gt ... ] comparisons
- **WHEN:** Whenever comparing or computing integers derived from untrusted or external input in Bash or POSIX shells
- **WHY:** Shell arithmetic contexts (( )), let, array subscripts, and [[ -gt ]] evaluate variable contents as full arithmetic expressions rather than decimal literals, enabling arbitrary command execution via array subscript command substitution such as a[$(reboot)]; unquoted [ $foo -gt 7 ] is similarly exploitable via option/expression payloads like '-v a[$(reboot)] -o 8'.
- **PROOF:** Wooledge BashPitfalls ("[[ $foo > 7 ]]"): payload a[$(reboot)] inside arithmetic evaluation or '-v a[$(reboot)] -o 8' in unquoted [ $foo -gt 7 ] executes reboot ([source](https://mywiki.wooledge.org/BashPitfalls))

### `PROG-175` — bash_printf_format_string_injection (`PRIMARY`)
- **DON'T:** NEVER pass a variable directly as the first argument to printf without an explicit format string.
- **WHEN:** Whenever printing strings held in variables via printf, especially if variable contents are external or untrusted.
- **WHY:** printf interprets its first argument as a format template, so any % format specifiers or backslash escapes inside $foo are executed as formatting directives rather than printed literally, creating format-string corruption and exploit vectors.
- **PROOF:** BashPitfalls: `printf "$foo"` constitutes a format string exploit when `$foo` contains `\` or `%` characters not strictly under the author's control; requires explicit format specifiers `printf %s "$foo"` or `printf '%s\n' "$foo"`. ([source](https://mywiki.wooledge.org/BashPitfalls))

### `PROG-186` — bash_arithmetic_code_injection (`PRIMARY`)
- **DON'T:** NEVER pass unvalidated variables or quoted expansions like "$x" inside Bash arithmetic expressions or array subscripts
- **WHEN:** When evaluating $(( ... )) or array indices with data from user input, stdin, or external variables
- **WHY:** Bash arithmetic expansion runs an initial expansion pass and passes the resulting text (e.g., array[$(date >&2)]) to the symbol-table name resolver, which executes command substitutions inside array brackets recursively even when quoted or when the array does not exist.
- **PROOF:** x='$(date >&2)'; y=$((array["$x"])) and echo 'a[$(echo injection >&2)]' | bash -c 'read num; echo $((num+1))' execute injected commands (BashPitfalls) ([source](https://mywiki.wooledge.org/BashPitfalls))

### `PROG-191` — xargs_parallel_nonatomic_write (`PRIMARY`)
- **DON'T:** DO NOT write parallel xargs -P worker outputs directly to a shared pipe or file without serialization
- **WHEN:** When running xargs -P n with lines exceeding the OS write atomicity buffer (e.g., >8192 bytes) or emitting multiple echo/printf calls per job
- **WHY:** Output exceeding the buffer limit (8192 bytes on Linux) or spanning multiple printf/echo calls is split across multiple non-atomic write() syscalls, allowing concurrent -P workers to interleave bytes mid-line and corrupt output.
- **PROOF:** strace -e write bash -c 'read -r foo < foo; echo "$foo"' on a 10,000-char line splits into write(1, ..., 8192) and write(1, ..., 1809); multi-printf slowprint under xargs -P4 interleaves lines (BashPitfalls) ([source](https://mywiki.wooledge.org/BashPitfalls))

### `PROG-192` — find_exec_sh_code_injection (`PRIMARY`)
- **DON'T:** NEVER embed {} inside a shell command string passed to find -exec sh -c '...'
- **WHEN:** When invoking a subshell per matched file with find -exec sh -c or find -exec bash -c
- **WHY:** GNU find substitutes {} directly into the inline script argument before sh parses it, so filenames containing shell metacharacters like ; or $(...) execute as arbitrary shell code (and POSIX leaves {} inside larger arguments unspecified across implementations).
- **PROOF:** find . -exec sh -c 'echo {}' \; executes shell metacharacters in filenames on GNU find (whereas HP-UX B.10.20 leaves {} unexpanded); safe form is find . -exec sh -c 'echo "$1"' x {} \; (BashPitfalls) ([source](https://mywiki.wooledge.org/BashPitfalls))

### `PROG-195` — bash_fd_close_vs_devnull (`PRIMARY`)
- **DON'T:** NEVER close stdin, stdout, or stderr with <&-, >&-, or 2>&- as a shorthand for /dev/null
- **WHEN:** When silencing standard streams of any program or subprocess in shell scripts
- **WHY:** Programs rely on the POSIX guarantee that FDs 0, 1, and 2 are open and writable; closing FD 2 causes write() to fail instead of succeeding harmlessly as /dev/null does, triggering unpredictable aborts, silent corruption, or FD-reuse hazards.
- **PROOF:** myprogram 2>&- causes write-to-stderr failures and unpredictable exit/error behavior vs myprogram 2>/dev/null (BashPitfalls) ([source](https://mywiki.wooledge.org/BashPitfalls))

### `PROG-202` — python_walrus_operator_precedence (`PRIMARY`)
- **DON'T:** NEVER use Python's walrus operator (:=) unparenthesized as a standalone statement or expect (a, b := expr1, expr2) to perform tuple unpacking.
- **WHEN:** Writing assignment expressions in Python 3.8+ as top-level statements or alongside comma-separated tuple literals.
- **WHY:** Unparenthesized assignment expressions are forbidden at top level (raising SyntaxError), and := only accepts a single NAME identifier on its left-hand side; thus (a, b := 16, 19) parses as (a, (b := 16), 19), leaving 'a' unmodified, binding 'b' to 16, and yielding a 3-tuple instead of unpacking.
- **PROOF:** wtfpython example "First things first!": a := "wtf_walrus" raises SyntaxError and (a, b := 16, 19) evaluates to (6, 16, 19) with a remaining 6. ([source](https://github.com/satwikkansal/wtfpython))

### `PROG-204` — python_chained_comparison_semantics (`PRIMARY`)
- **DON'T:** NEVER chain heterogeneous comparison, identity, or membership operators (such as 'a == b in c' or 'a is b == c') expecting binary left-to-right evaluation.
- **WHEN:** Combining '==', '!=', '<', '>', 'is', or 'in' in a single Python expression without explicit parentheses.
- **WHY:** Per Python's comparison grammar, 'a op1 b op2 c' desugars to '(a op1 b) and (b op2 c)' with each operand evaluated at most once rather than passing a boolean result forward; consequently 'False == False in [False]' becomes '(False == False) and (False in [False])' (True) instead of '(False == False) in [False]' or 'False == (False in [False])' (both False).
- **PROOF:** wtfpython example "Be careful with chained operations" and Python 3 Reference Manual (expressions.html#comparisons): False == False in [False] evaluates to True while both parenthesized groupings evaluate to False. ([source](https://github.com/satwikkansal/wtfpython))

### `PROG-206` — python_dict_equivalent_key_preservation (`PRIMARY`)
- **DON'T:** NEVER assign to a dict using a numerically equal key of a different type (e.g., int 5 over float 5.0) expecting the stored key's type or object to be replaced in place.
- **WHEN:** Inserting or updating keys in a Python dict or set where distinct types compare equal and share a hash (such as int 5, float 5.0, and complex 5 + 0j).
- **WHY:** Python dicts determine key uniqueness by equality and hash equivalence rather than identity; when 'some_dict[5] = "Python"' runs after 'some_dict[5.0] = "Ruby"', Python locates the matching bucket via equal hashes (hash(5) == hash(5.0) == hash(5 + 0j)), overwrites the value in place, and retains the original key 5.0 unless explicitly deleted first.
- **PROOF:** wtfpython example "Hash brownies": setting some_dict[5.0] = "Ruby" followed by some_dict[5] = "Python" leaves the dict as {5.0: 'Python'} and allows lookup via 5 + 0j. ([source](https://github.com/satwikkansal/wtfpython))

### `PROG-208` — python_ordereddict_intransitive_equality (`PRIMARY`)
- **DON'T:** NEVER mix OrderedDict and regular dict instances in equality chains or custom hashable sets assuming transitive equality or order-independent set sizes.
- **WHEN:** Comparing OrderedDict objects against both regular dicts and differently ordered OrderedDicts, or inserting mixed dict/OrderedDict subclasses with colliding hashes into a set.
- **WHY:** OrderedDict.__eq__ performs order-sensitive comparison against another OrderedDict but order-insensitive comparison against other Mapping objects like dict; this breaks equality transitivity (d == od1 and d == od2 are True while od1 == od2 is False) and makes set deduplication size depend on insertion order ({d, od1, od2} has length 1 while {od1, od2, d} has length 2).
- **PROOF:** wtfpython example "Disorder within order" and Python collections.OrderedDict docs: len({dictionary, ordered_dict, another_ordered_dict}) == 1 while len({ordered_dict, another_ordered_dict, dictionary}) == 2. ([source](https://github.com/satwikkansal/wtfpython))

### `PROG-209` — python_finally_control_flow_suppression (`PRIMARY`)
- **DON'T:** NEVER place 'return', 'break', or 'continue' statements inside a Python 'finally' block when exceptions or prior 'try' return values must be preserved.
- **WHEN:** Writing cleanup logic inside a 'finally' suite of a 'try...except...finally' block or inside a loop enclosing a 'try...finally'.
- **WHY:** A 'finally' clause always executes on exit from 'try'/'except'; executing a 'return' inside 'finally' overwrites any pending return value from 'try', and executing 'return' or 'break' inside 'finally' silently discards any active uncaught or re-raised exception that was temporarily saved.
- **PROOF:** wtfpython example "Keep trying...": some_func() returns 'from_finally' instead of 'from_try', and one_more_func() executes 'break' inside 'finally' after 'raise ZeroDivisionError', silently swallowing the exception. ([source](https://github.com/satwikkansal/wtfpython))

### `PROG-210` — python_generator_evaluation_time_split (`PRIMARY`)
- **DON'T:** NEVER rebind variables referenced in a generator expression's inner 'for' or 'if' clauses—or mutate the outermost iterable in-place—expecting declaration-time snapshot semantics.
- **WHEN:** Declaring a Python generator expression whose outer iterable, inner nested 'for' iterables, or 'if' filter conditions reference variables that are rebound or mutated before consumption.
- **WHY:** Per PEP-289, only the outermost 'for' iterable expression is evaluated eagerly at generator declaration time, while inner 'for' iterables and 'if' predicates are deferred until iteration runtime; rebinding the outer variable leaves the generator pointing to the old list, whereas slice-mutating it ('arr[:] = ...') or rebinding inner/filter variables silently alters yielded results.
- **PROOF:** wtfpython example "Evaluation time discrepancy" and PEP-289: in (i + j for i in array_3 for j in array_4), rebinding both arrays changes only array_4 at runtime, yielding [401, 501, 601, ...]. ([source](https://github.com/satwikkansal/wtfpython))

### `PROG-213` — python_abc_issubclass_intransitivity (`PRIMARY`)
- **DON'T:** NEVER assume Python's issubclass() relation is transitive when testing against Abstract Base Classes or metaclasses with custom __subclasscheck__ hooks.
- **WHEN:** Checking inheritance or interface conformance with issubclass() involving ABCs such as collections.abc.Hashable across built-in or user-defined types.
- **WHY:** Any metaclass can override __subclasscheck__; collections.abc.Hashable checks for a non-Falsey '__hash__' method on the class or its MRO rather than strict inheritance, so issubclass(list, object) is True and issubclass(object, Hashable) is True, yet issubclass(list, Hashable) is False because list sets __hash__ = None.
- **PROOF:** wtfpython example "Subclass relationships": issubclass(list, object) == True and issubclass(object, Hashable) == True, while issubclass(list, Hashable) == False. ([source](https://github.com/satwikkansal/wtfpython))

### `PROG-216` — python_pre36_varargs_trailing_comma (`PRIMARY`)
- **DON'T:** NEVER place a trailing comma after *args or **kwargs in a Python function signature when compatibility with Python versions earlier than 3.6 is required.
- **WHEN:** Defining or auto-formatting multi-line function parameter lists containing *args or **kwargs in codebases supporting Python < 3.6.
- **WHY:** Prior to Python 3.6, the formal parameter grammar mixed leading-comma and trailing-comma rules in a conflicting way that accepted trailing commas after positional/default arguments like 'def f(x, y,):' but rejected trailing commas after '*args' or '**kwargs' with a compile-time SyntaxError.
- **PROOF:** wtfpython example "The surprising comma" and Python issue #9232 (bugs.python.org/issue9232): def h(x, **kwargs,): and def h(*args,): raise SyntaxError in Python < 3.6. ([source](https://github.com/satwikkansal/wtfpython))

### `PROG-220` — python_yield_in_comprehension (`PRIMARY`)
- **DON'T:** NEVER place a `yield` expression inside a Python list comprehension or generator expression.
- **WHEN:** Running comprehensions or generator expressions on Python <= 3.7.x (banned with `SyntaxError` in Python 3.8+).
- **WHY:** Due to a CPython compilation bug (bugs.python.org/issue10544), `yield` inside a list comprehension silently converts the comprehension into a generator object instead of returning a list, and inside a generator expression causes `list(...)` to yield interleaved `None` values because the outer generator yields the inner `yield`'s send-return value (`None`) on each step.
- **PROOF:** wtfpython 'yielding None' / CPython bugs.python.org/issue10544: `[(yield x) for x in ('a', 'b')]` returns a `<generator object <listcomp>>` and `list((yield x) for x in ('a', 'b'))` returns `['a', None, 'b', None]` in Python <= 3.7.x. ([source](https://github.com/satwikkansal/wtfpython))

### `PROG-222` — python_nan_container_identity_equality (`PRIMARY`)
- **DON'T:** DO NOT rely on Python container equality (`==`) to compare collections that may hold IEEE 754 `float('nan')` values.
- **WHEN:** Comparing Python lists or containers containing `NaN` floats where the same `NaN` object may be aliased versus freshly constructed.
- **WHY:** Python's container equality optimization assumes reflexivity (`x == x`) and short-circuits to `True` when two slots share object identity (`x is y`) before calling `__eq__`. Because IEEE 754 defines `NaN != NaN`, `[x] == [x]` evaluates to `True` for a single `NaN` instance even though `x == x` is `False`, while `[x] == [y]` for two distinct `NaN` objects evaluates to `False`.
- **PROOF:** wtfpython 'Nan-reflexivity': for `x = float('nan')` and `y = float('nan')`, `x == x` is `False` and `[x] == [y]` is `False`, yet `[x] == [x]` returns `True`. ([source](https://github.com/satwikkansal/wtfpython))

### `PROG-228` — python_dict_mutation_during_iteration (`PRIMARY`)
- **DON'T:** NEVER delete and insert keys in a Python `dict` while iterating over that `dict`.
- **WHEN:** Iterating directly over a `dict` (`for k in d:`) while adding or removing keys inside the loop body.
- **WHY:** In Python 2.7 through 3.5, deleting and inserting keys during iteration silently exits the loop once deleted dummy entries trigger an internal hash-table resize (after an implementation-specific count of 8 steps, dropping remaining work without any error), while Python 3.7.6+ aborts with `RuntimeError: dictionary keys changed during iteration`.
- **PROOF:** wtfpython 'Modifying a dictionary while iterating over it': `for i in x: del x[i]; x[i+1] = None` starting from `{0: None}` silently terminates after printing `0..7` (8 iterations) in Python 2.7–3.5 and raises `RuntimeError` in Python 3.7.6+. ([source](https://github.com/satwikkansal/wtfpython))

### `PROG-233` — python_for_loop_scope_leak (`PRIMARY`)
- **DON'T:** NEVER assume a Python for-loop control variable is block-scoped or preserve an outer variable sharing its name across the loop.
- **WHEN:** In any Python module or function scope where a for-loop (or Python 2.x list comprehension) reuses an identifier referenced outside the loop.
- **WHY:** Python for-loops execute directly in their enclosing namespace rather than creating a loop-local scope, so each iteration rebinds the enclosing variable (e.g., overwriting x = -1 with x = 6) and leaves it bound to the final iteration's value after loop exit; Python 2.x list comprehensions leak identically.
- **PROOF:** wtfpython 'Loop variables leaking out!' (x = -1; for x in range(7): ... leaves x == 6; Python 2.x [x for x in range(5)] overwrites x = 1 with 4) and What's New In Python 3.0. ([source](https://github.com/satwikkansal/wtfpython))

### `PROG-234` — python_mutable_default_argument (`PRIMARY`)
- **DON'T:** NEVER use a mutable literal or object (such as [] or {}) as a Python function default parameter when the function mutates or returns it.
- **WHEN:** When defining any Python function whose default parameter value may be appended to, updated in place, or returned across multiple calls omitting that argument.
- **WHY:** Python evaluates default argument expressions once at def execution time and stores them persistently in func.__defaults__, not per invocation; every subsequent call omitting the argument mutates the exact same shared object, leaking state across unrelated calls.
- **PROOF:** wtfpython 'Beware of default mutable arguments!' showing def some_func(default_arg=[]): accumulating ['some_string', 'some_string', 'some_string'] inside some_func.__defaults__ across calls. ([source](https://github.com/satwikkansal/wtfpython))

### `PROG-235` — python_except_tuple_syntax (`PRIMARY`)
- **DON'T:** NEVER write unparenthesized comma-separated exception types (except IndexError, ValueError:) in a Python except clause.
- **WHEN:** When catching multiple exception classes in Python 2.x or maintaining legacy Python exception-handling code.
- **WHY:** In Python 2.x, except IndexError, ValueError: binds the raised IndexError instance to a local target variable named ValueError instead of catching ValueError, letting actual ValueError exceptions escape uncaught; in Python 3.x, comma-separated exception binding is rejected with SyntaxError.
- **PROOF:** wtfpython 'Catching the Exceptions' showing except IndexError, ValueError: catching list[4] IndexError while failing to catch ValueError on list.remove(4) in Python 2.x and raising SyntaxError in Python 3.x. ([source](https://github.com/satwikkansal/wtfpython))

### `PROG-236` — python_inplace_iadd_aliasing (`PRIMARY`)
- **DON'T:** NEVER treat Python's a += rhs as semantically identical to a = a + rhs when a is an aliased mutable object such as a list.
- **WHEN:** Whenever multiple references (e.g., b = a) alias the same mutable Python container like a list and += is executed on one reference.
- **WHY:** Augmented assignment a += rhs invokes __iadd__ (mapped to list.extend), mutating the existing list object in place so all aliases observe the added items, whereas a = a + rhs calls __add__, allocating a new list and rebinding only a while leaving aliases like b pointing to the original list.
- **PROOF:** wtfpython 'Same operands, different story!' showing b = a; a += [5, 6, 7, 8] mutating b to [1, 2, 3, 4, 5, 6, 7, 8] whereas b = a; a = a + [5, 6, 7, 8] leaves b as [1, 2, 3, 4]. ([source](https://github.com/satwikkansal/wtfpython))

### `PROG-237` — python_class_scope_comprehension (`PRIMARY`)
- **DON'T:** NEVER reference a class-body attribute directly inside a generator expression or Python 3 list comprehension defined at class scope.
- **WHEN:** Inside a Python class definition body when initializing a class attribute with a generator expression (or a list comprehension in Python 3.x).
- **WHY:** Generator expressions and Python 3.x list comprehensions execute in their own nested scope, and Python's LEGB name lookup skips enclosing class namespaces for nested scopes inside a class body, silently resolving the name to a module/global variable (5 instead of 17) or failing with NameError.
- **PROOF:** wtfpython 'Name resolution ignoring class scope' where module x = 5 and class SomeClass: x = 17; y = (x for i in range(10)) yields list(SomeClass.y)[0] == 5 (and SomeClass.y[0] == 5 in Python 3.x list comprehensions). ([source](https://github.com/satwikkansal/wtfpython))

### `PROG-238` — python_bankers_rounding_half_even (`PRIMARY`)
- **DON'T:** NEVER rely on Python 3's round() or numpy.round() to round .5 ties away from zero for midpoint indexing or schoolbook rounding.
- **WHEN:** In Python 3.x (and NumPy) whenever rounding half-integer (.5) values, especially when computing array midpoint indices like round(len(xs) / 2) - 1.
- **WHY:** Since Python 3.0, round() implements IEEE 754 round-half-to-even (banker's rounding), rounding 0.5 to 0 and 2.5 to 2 rather than away from zero; computing round(len([1..5])/2) - 1 produces index 1 (value 2) instead of middle index 2 (value 3), and len==1 yields index -1.
- **PROOF:** wtfpython 'Rounding like a banker *' demonstrating round(0.5) == 0, round(2.5) == 2, numpy.round(2.5) == 2.0, and get_middle([1,2,3,4,5]) returning 2 instead of 3. ([source](https://github.com/satwikkansal/wtfpython))

### `PROG-240` — python_implicit_string_concatenation (`PRIMARY`)
- **DON'T:** NEVER omit a trailing comma after a string literal element in a multi-line Python list, tuple, or set literal.
- **WHEN:** When formatting multi-line Python collection literals (lists, tuples, sets) whose elements are adjacent string literals.
- **WHY:** Python performs compile-time implicit string literal concatenation across adjacent string literals separated only by whitespace or newlines, silently merging "that"\n"consists" into 'thatconsists' and shrinking the collection length without raising a SyntaxError.
- **PROOF:** wtfpython 'Needles in a Haystack *' #3 showing ten_words_list with a missing comma after "that" evaluating len(ten_words_list) == 9 with element 'thatconsists'. ([source](https://github.com/satwikkansal/wtfpython))

### `PROG-241` — python_single_element_tuple_comma (`PRIMARY`)
- **DON'T:** NEVER construct a single-element Python tuple as ('one') without placing a trailing comma inside the parentheses.
- **WHEN:** When creating a 1-tuple in Python containing a string or other iterable value passed to loops or *args unpacking.
- **WHY:** Parentheses around a single expression without a trailing comma act only as grouping rather than tuple creation, evaluating ('one') to a bare str; iterating over it in a for-loop silently yields individual characters ('o', 'n', 'e') instead of one string element.
- **PROOF:** wtfpython 'Needles in a Haystack *' #2 showing t = ('one'); for i in t: print(i) printing 'o', 'n', 'e' character by character instead of 'one'. ([source](https://github.com/satwikkansal/wtfpython))

### `PROG-243` — python_ternary_tuple_precedence (`PRIMARY`)
- **DON'T:** NEVER write an unparenthesized tuple-unpacking target with a ternary expression on the right-hand side like x, y = (0, 1) if cond else None, None.
- **WHEN:** When unpacking a multi-variable tuple from a Python conditional (if/else) expression whose fallback branch is also a tuple.
- **WHY:** Python's comma operator has lower precedence than the conditional if/else operator, so (0, 1) if True else None, None parses as ((0, 1) if True else None), None, binding x to the tuple (0, 1) and y to None instead of unpacking 0 and 1.
- **PROOF:** wtfpython 'Needles in a Haystack *' #1 showing x, y = (0, 1) if True else None, None evaluating x, y to ((0, 1), None) instead of (0, 1). ([source](https://github.com/satwikkansal/wtfpython))

### `PROG-245` — js_loose_equality_boolean_coercion (`PRIMARY`)
- **DON'T:** NEVER use JavaScript loose equality (== true or == false) to test whether a value is truthy or falsy.
- **WHEN:** In JavaScript comparisons involving boolean literals against arrays, objects, null, strings, or numbers under Abstract Equality Comparison.
- **WHY:** ECMA-262 7.2.15 converts boolean operands via ToNumber (true->1, false->0) instead of ToBoolean: ToNumber([]) is 0 so false == [] is true while true == [] is false despite !![] being true; meanwhile null never coerces to 0, making null == false return false despite !!null being false.
- **PROOF:** wtfjs Abstract Equality Comparison examples (false == [] -> true, true == [] -> false, !![] -> true, null == false -> false, 0 == false -> true) per ECMA-262 7.2.15. ([source](https://github.com/denysdovhan/wtfjs))

### `PROG-246` — js_truthy_string_false_coercion (`PRIMARY`)
- **DON'T:** NEVER coerce serialized boolean strings like "false" with !! or Boolean(), nor compare them with == true or == false in JavaScript.
- **WHEN:** When parsing boolean-like strings ("false", "true") from query strings, DOM attributes, environment variables, or untyped configs in JavaScript.
- **WHY:** Any non-empty string is truthy under ToBoolean so !!"false" evaluates to true (making !!"false" == !!"true" return true); conversely, loose equality converts the string via ToNumber("false") -> NaN, causing both false == "false" and true == "true" to return false.
- **PROOF:** wtfjs 'true is false' showing !!"false" == !!"true" -> true, !!"false" -> true, false == "false" -> false, and true == "true" -> false (ECMA-262 7.2.15). ([source](https://github.com/denysdovhan/wtfjs))

### `PROG-247` — js_strict_equality_nan_signed_zero (`PRIMARY`)
- **DON'T:** NEVER check for NaN using x === NaN or assume JavaScript === matches Object.is() semantics for NaN and signed zero (-0).
- **WHEN:** In JavaScript equality checks, memoization caches, or state-change detectors where numeric results can yield NaN (e.g., 0/0) or -0.
- **WHY:** Under ECMA-262 7.2.14 Strict Equality Comparison (and IEEE 754 unordered comparison rules), NaN compares unequal to everything including itself (NaN === NaN is false) while -0 === 0 is true; Object.is() flips both, returning true for Object.is(NaN, NaN) and false for Object.is(-0, 0).
- **PROOF:** wtfjs 'NaN is not a NaN' and 'Object.is() and === weird cases' citing ECMA-262 7.2.14, TC39 Object.is, and IEEE 754 unordered NaN rules. ([source](https://github.com/denysdovhan/wtfjs))

### `PROG-248` — js_binary_plus_string_coercion (`PRIMARY`)
- **DON'T:** NEVER apply JavaScript's binary + operator to objects or arrays expecting arithmetic addition instead of ToPrimitive string concatenation.
- **WHEN:** In JavaScript expressions combining objects, arrays, or booleans with + without prior explicit Number() conversion.
- **WHY:** Binary + invokes ToPrimitive -> [[DefaultValue]] (calling toString()) on object/array operands and performs string concatenation if either side resolves to a string, turning ![] + [] into 'false' and [] + {} into '[object Object]', whereas unary + forces numeric conversion (+{} -> NaN).
- **PROOF:** wtfjs 'It\'s a fail' explanation demonstrating ![] + [] -> 'false', [] + {} -> '[object Object]', and +{} -> NaN via binary + -> ToPrimitive -> [[DefaultValue]]. ([source](https://github.com/denysdovhan/wtfjs))

### `PROG-249` — js_browser_document_all_falsy_object (`PRIMARY`)
- **DON'T:** NEVER rely on typeof x === 'undefined' or x == null in browser JavaScript to prove a value is absent or not an object when document.all may be inspected.
- **WHEN:** In browser DOM JavaScript type-guards, polyfills, or feature checks that may receive legacy host objects such as document.all (not applicable in Node.js).
- **WHY:** By a WHATWG HTML specification willful violation of ECMA-262 for legacy IE compatibility, document.all remains an object (document.all instanceof Object is true), yet typeof document.all returns 'undefined', document.all == null is true, and strict === undefined or === null are both false.
- **PROOF:** wtfjs 'document.all is an object, but it is undefined' citing WHATWG HTML spec 'Obsolete features - document.all' and YDKJS Chapter 4 'Falsy objects'. ([source](https://github.com/denysdovhan/wtfjs))

### `PROG-251` — js_extends_null_class (`PRIMARY`)
- **DON'T:** NEVER define or instantiate a JavaScript subclass using `class Foo extends null` while expecting `new Foo()` or `super()` to initialize an object without a parent constructor.
- **WHEN:** Creating a JavaScript class with `extends null` in ES6+ runtimes such as V8/Chrome or Node.js.
- **WHY:** `extends null` sets `Object.getPrototypeOf(Foo.prototype)` to `null`, creating a derived class whose superclass is `null` (which is not a constructor despite `typeof null === "object"`). Omitting `constructor()` or calling `super()` throws `TypeError: Super constructor null of Foo is not a constructor`, while defining `constructor()` without `super()` throws `ReferenceError: Must call super constructor in derived class before accessing 'this' or returning from derived constructor`.
- **PROOF:** `class Foo extends null {}` / `new Foo()` on Chrome 71 and Node.js v11.8.0 (denysdovhan/wtfjs PR #102 discussion r259143582) ([source](https://github.com/denysdovhan/wtfjs))

### `PROG-252` — js_array_plus_concatenation (`PRIMARY`)
- **DON'T:** NEVER use the `+` operator to merge or concatenate JavaScript arrays such as `[1, 2, 3] + [4, 5, 6]`.
- **WHEN:** Combining two or more JavaScript `Array` instances where an array result or element-preserving merge is expected.
- **WHY:** The binary `+` operator invokes `.toString()` on both array operands before performing string concatenation (`"1,2,3" + "4,5,6"`), silently producing a single string `'1,2,34,5,6'` with the last element of the left array and first element of the right array fused together without a comma delimiter.
- **PROOF:** `[1, 2, 3] + [4, 5, 6]` evaluating to `'1,2,34,5,6'` in wtfjs ("Adding arrays") ([source](https://github.com/denysdovhan/wtfjs))

### `PROG-253` — js_array_trailing_elision_length (`PRIMARY`)
- **DON'T:** NEVER count commas in a sparse JavaScript array literal like `[, , ,]` to infer `array.length` as comma-count plus one.
- **WHEN:** Writing or reading JavaScript array literals containing empty elided slots with a trailing comma before the closing bracket.
- **WHY:** JavaScript ignores a single trailing comma after the final element position so multi-line additions produce cleaner diffs, which causes `[, , ,]` (three commas) to allocate an array of `length === 3` (`toString()` returning `',,'`) rather than 4 empty slots.
- **PROOF:** `let a = [, , ,]; a.length === 3; a.toString() === ',,'` in wtfjs ("Trailing commas in array") ([source](https://github.com/denysdovhan/wtfjs))

### `PROG-254` — js_abstract_equality_array_coercion (`PRIMARY`)
- **DON'T:** NEVER compare JavaScript arrays against primitives (`''`, `0`) or test array emptiness using loose equality `==` instead of `===` or `.length`.
- **WHEN:** Evaluating equality checks involving JavaScript arrays against strings, numbers, or nullish placeholders.
- **WHY:** ECMA-262 Section 7.2.15 Abstract Equality Comparison coerces object/array operands via `ToPrimitive`/`.toString()`—flattening nested single-element arrays and turning `null` or `undefined` elements into `''`—and then coerces `''` to `0` when compared with a number, causing `[null] == 0`, `[undefined] == ''`, and `[[[[[[undefined]]]]]] == 0` to evaluate to `true` while `[0] == ''` is `false`.
- **PROOF:** ECMA-262 Section 7.2.15 Abstract Equality Comparison: `[[[[[[ null ]]]]]] == 0` (`true`) vs `[0] == ''` (`false`) ([source](https://github.com/denysdovhan/wtfjs))

### `PROG-255` — js_number_undefined_vs_empty_call (`PRIMARY`)
- **DON'T:** NEVER pass an explicit `undefined` value into `Number(x)` assuming it behaves identically to invoking `Number()` with zero arguments.
- **WHEN:** Forwarding optional parameters or unset variables that can evaluate to `undefined` directly into the `Number(...)` constructor.
- **WHY:** Per ECMA-262 Section 20.1.1 and Section 7.1.3 (`ToNumber`), calling `Number()` with no arguments takes a separate branch that returns `+0`, whereas passing `undefined` triggers `ToNumber(undefined)`, which returns `NaN`.
- **PROOF:** ECMA-262 Section 20.1.1 (The Number Constructor) and Section 7.1.3 (`ToNumber`): `Number() === 0` vs `Number(undefined)` returning `NaN` ([source](https://github.com/denysdovhan/wtfjs))

### `PROG-256` — js_parseint_prefix_and_implicit_radix (`PRIMARY`)
- **DON'T:** NEVER call `parseInt(value)` without an explicit radix `10` or use `parseInt` to validate that an entire input string is a valid integer.
- **WHEN:** Parsing user-supplied strings, zero-prefixed numbers (`"08"`), or non-string values (`null`, `Infinity`) in JavaScript.
- **WHY:** `parseInt` coerces non-strings to text (`null` becomes `"null"`, `Infinity` becomes `"Infinity"`), parses character-by-character until the first invalid digit in the radix to silently return partial prefixes (`parseInt("f*ck", 16) === 15`, `parseInt(null, 24) === 23`, `parseInt("Infinity", 19) === 18`), and on pre-ES5 engines infers octal radix 8 from a leading `"0"` when radix is omitted (`parseInt("08") === 0`).
- **PROOF:** `parseInt("f*ck", 16) === 15`, `parseInt("Infinity", 19) === 18`, `parseInt(null, 24) === 23`, and pre-ES5 `parseInt("08") === 0` ([source](https://github.com/denysdovhan/wtfjs))

### `PROG-257` — js_typeof_nan_is_number (`PRIMARY`)
- **DON'T:** NEVER rely solely on `typeof x === 'number'` to validate numeric values or guard downstream arithmetic against invalid numbers.
- **WHEN:** Type-checking results from arithmetic, `Number(...)`, `parseInt(...)`, or unary `+` coercions in JavaScript.
- **WHY:** Per ECMA-262 Section 12.5.5, the `typeof` operator returns `'number'` for `NaN`, allowing failed numeric conversions to bypass `typeof x === 'number'` checks and poison subsequent computations with `NaN`.
- **PROOF:** ECMA-262 Section 12.5.5 (`typeof` Operator): `typeof NaN === 'number'` ([source](https://github.com/denysdovhan/wtfjs))

### `PROG-258` — js_typeof_null_and_array_object (`PRIMARY`)
- **DON'T:** NEVER use `typeof x === 'object'` to confirm that a value is a non-null plain object or to distinguish objects from arrays or dates.
- **WHEN:** Writing runtime type guards for dictionaries, JSON objects, or polymorphic arguments in JavaScript.
- **WHY:** Per ECMA-262 Section 13.5.3 Table 37, `typeof` returns `'object'` for `null` (even though `null instanceof Object` is `false`), arrays (`[]`), and `Date` objects, causing null-pointer TypeErrors or array/object confusion unless checked explicitly or via `Object.prototype.toString.call(x)`.
- **PROOF:** ECMA-262 Section 13.5.3 Table 37: `typeof null === 'object'`, `typeof [] === 'object'`, `null instanceof Object === false` ([source](https://github.com/denysdovhan/wtfjs))

### `PROG-259` — js_ieee754_large_integer_rounding (`PRIMARY`)
- **DON'T:** NEVER perform exact integer arithmetic or store 16+ digit integer identifiers in standard JavaScript `Number` values at or above `10^16`.
- **WHEN:** Incrementing counters, handling 64-bit IDs, or computing exact integers reaching 16 digits (`9999999999999999`) in JavaScript `Number`s.
- **WHY:** JavaScript `Number` uses IEEE 754-2008 64-bit binary floating-point (ECMA-262 Section 6.1.6) and rounds to the nearest even representable float at that scale: `9999999999999999` silently rounds to `10000000000000000`, adding `1` yields `10000000000000000` unchanged, and adding `1.1` jumps by `2` to `10000000000000002`.
- **PROOF:** ECMA-262 Section 6.1.6 / IEEE 754-2008: `9999999999999999 === 10000000000000000`, `10000000000000000 + 1 === 10000000000000000`, `10000000000000000 + 1.1 === 10000000000000002` ([source](https://github.com/denysdovhan/wtfjs))

### `PROG-260` — js_ieee754_decimal_strict_equality (`PRIMARY`)
- **DON'T:** NEVER compare sums of binary floating-point decimal literals using strict equality `===` (such as `0.1 + 0.2 === 0.3`).
- **WHEN:** Asserting exact decimal results after floating-point addition in IEEE 754 double-precision languages like JavaScript.
- **WHY:** Binary `double` approximations of decimal constants do not cancel symmetrically: the closest `double` to `0.2` is slightly larger than rational `0.2` while the closest `double` to `0.3` is slightly smaller than rational `0.3`, so `0.1 + 0.2` sums to `0.30000000000000004` and disagrees with the `0.3` literal under `===`.
- **PROOF:** `0.1 + 0.2 === 0.30000000000000004` and `0.1 + 0.2 === 0.3` returning `false` (StackOverflow #588004 / 0.30000000000000004.com) ([source](https://github.com/denysdovhan/wtfjs))

### `PROG-261` — js_chained_relational_operators (`PRIMARY`)
- **DON'T:** NEVER chain relational comparisons like `3 > 2 > 1` or `a < b < c` in JavaScript expecting mathematical interval evaluation.
- **WHEN:** Writing compound numeric ordering or bounds checks in a single JavaScript relational expression.
- **WHY:** Per ECMA-262 Section 12.10, relational operators associate left-to-right and pass the resulting boolean into the next comparison where `ToNumber` coerces `true` to `1` and `false` to `+0`; thus `3 > 2 > 1` reduces to `true > 1` (`1 > 1`), returning `false`, whereas `1 < 2 < 3` passes only by coincidence because `1 < 3` is `true`.
- **PROOF:** ECMA-262 Section 12.10 Relational Operators: `3 > 2 > 1` evaluating to `false` while `1 < 2 < 3` evaluates to `true` ([source](https://github.com/denysdovhan/wtfjs))

### `PROG-262` — js_leading_brace_block_ambiguity (`PRIMARY`)
- **DON'T:** NEVER place an unparenthesized `{}` on the left-hand side of `+` at statement start (such as `{} + []`) expecting object-to-string addition.
- **WHEN:** Evaluating `{}` followed by `+` in statement position (scripts, REPLs, or console) without surrounding parentheses.
- **WHY:** Without parentheses, the parser interprets a leading `{}` as an empty block statement rather than an object literal, then parses `+ []` as a unary `+` operator that coerces `[]` via `ToNumber` to `0`, whereas `({} + [])` or `[] + {}` invokes binary `+` with `ToPrimitive`/`ToString` to produce `'[object Object]'`.
- **PROOF:** `{} + [] === 0` vs `({} + []) === '[object Object]'` and `[] + {} === '[object Object]'` (ECMA-262 Sections 12.5.6 and 12.8.3) ([source](https://github.com/denysdovhan/wtfjs))

### `PROG-263` — js_plus_vs_minus_string_coercion (`PRIMARY`)
- **DON'T:** NEVER use the `+` operator on unvalidated numeric strings (like `'3' + 1`) expecting the automatic numeric coercion behavior of `-` or `*`.
- **WHEN:** Applying arithmetic operators to mixed string/number inputs or single-element arrays in JavaScript.
- **WHY:** Per ECMA-262 Section 12.8.3, if either operand of binary `+` yields a string after `ToPrimitive`, `+` performs string concatenation (`'3' + 1 === '31'`) instead of addition, whereas `-` and `*` unconditionally coerce operands via `ToNumber` (`'3' - 1 === 2`, `'222' - -'111' === 333`, `[4] * [4] === 16`, `[4, 4] * [4, 4] === NaN`).
- **PROOF:** ECMA-262 Section 12.8.3: `'3' + 1 === '31'` vs `'3' - 1 === 2`, and `[4] * [4] === 16` vs `[4, 4] * [4, 4]` returning `NaN` ([source](https://github.com/denysdovhan/wtfjs))

### `PROG-264` — js_primitive_string_instanceof_vs_wrapper (`PRIMARY`)
- **DON'T:** NEVER test string primitives with `x instanceof String`, and DO NOT construct strings with `new String(...)` when `typeof === 'string'` is expected.
- **WHEN:** Checking string types or constructing string values across codebases mixing `typeof` and `instanceof` checks.
- **WHY:** Per ECMA-262 Section 21.1.1, string literals and `String("str")` calls return primitive strings where `typeof` is `'string'` but `instanceof String` is `false`, whereas `new String("str")` creates a `String` wrapper object whose `typeof` evaluates to `'object'` rather than `'string'`.
- **PROOF:** ECMA-262 Section 21.1.1 (The String Constructor): `"str" instanceof String === false`, `typeof "str" === 'string'`, and `typeof new String("str") === 'object'` ([source](https://github.com/denysdovhan/wtfjs))

### `PROG-311` — posix_file_atomicity (`PRIMARY`)
- **DON'T:** DO NOT update an existing file in-place with pwrite() without a crash-recovery undo log or copy-on-write mechanism.
- **WHEN:** Modifying existing multi-byte or multi-sector records in a file that must remain consistent across unexpected crashes or power loss.
- **WHY:** pwrite() is not guaranteed to be atomic across sectors or blocks, so crashing mid-write leaves a torn update (e.g., turning 'a foo' into 'a boo' or 'a far') and silently corrupts the file.
- **PROOF:** Dan Luu ('Files are hard' and Deconstruct 2019 talk 'Files are fraught with peril') demonstrating non-atomic pwrite(fd, 'bar', 3, 2) over 'a foo' leaving 'a boo', 'a bor', or 'a far' on crash. ([source](https://danluu.com/file-consistency/))

### `PROG-312` — crash_consistent_undo_logging (`PRIMARY`)
- **DON'T:** NEVER issue pwrite() on the target file before calling fsync() on your undo log file descriptor when running on ext3 or ext4.
- **WHEN:** Implementing undo-log crash recovery on Linux ext3 or ext4 filesystems mounted in the default data=ordered mode.
- **WHY:** Under data=ordered, the kernel can reorder the write() to the undo log after the pwrite() to the target file; a crash in between leaves the target file half-modified ('a boo') while the undo log is still empty or incomplete ('2,3,fo').
- **PROOF:** Dan Luu (Deconstruct 2019 'Files are fraught with peril') showing creat(/d/log) + write(/d/log) + pwrite(/d/orig) without fsync(/d/log) reordering on ext3/ext4 data=ordered. ([source](https://danluu.com/deconstruct-files/))

### `PROG-313` — wal_checksum_verification (`PRIMARY`)
- **DON'T:** NEVER trust an undo log or recovery file on disk based solely on header length or format without verifying an embedded checksum.
- **WHEN:** Recovering from an undo log on ext3 or ext4 mounted with data=writeback (or any mode that decouples metadata size updates from data blocks).
- **WHY:** In data=writeback mode, the filesystem can commit the increased file-size metadata to the journal before writing the log's data blocks; after a crash, recovery reads uninitialized disk garbage ('2,3,WAT') as valid undo instructions and corrupts the original file.
- **PROOF:** Dan Luu ('Files are hard' and Deconstruct 2019 talk) showing data=writeback leaving d/log as '2,3,WAT' and d/orig as 'a boo' unless a checksum guards the log payload. ([source](https://danluu.com/deconstruct-files/))

### `PROG-314` — directory_durability_fsync (`PRIMARY`)
- **DON'T:** NEVER assume a newly created file is durable after a crash just because you called fsync() on the new file's descriptor.
- **WHEN:** Creating a new undo log, WAL segment, or replacement file via creat() or open(O_CREAT) that recovery code must locate after a crash.
- **WHY:** Calling fsync() on the file descriptor flushes the file's data and inode, not the parent directory entry; without fsync() on the parent directory, a crash can lose the filename-to-inode link so the recovery routine sees no log file while the target file is already torn.
- **PROOF:** Dan Luu ('Files are hard' and Deconstruct 2019 talk) showing d/orig left as 'a boo' with a missing d/log until fsync(/dir) is issued after fsync(/dir/log). ([source](https://danluu.com/file-consistency/))

### `PROG-315` — directory_durability_fsync (`PRIMARY`)
- **DON'T:** DO NOT consider a crash-safe file update or undo-log unlink complete until you call fsync() on the parent directory at the very end.
- **WHEN:** Finalizing a multi-step file update by calling fsync() on the modified target file and unlink() on the temporary undo log.
- **WHY:** Without a final fsync() on the parent directory after unlink(/dir/log), the directory entry removal is not forced to disk, so a crash can resurrect the unlinked log or leave the operation unpersisted even though the target file contents were written.
- **PROOF:** Dan Luu ('Files are hard') adding a trailing fsync(/dir) after unlink(/dir/log) to guarantee both consistency and post-completion visibility of 'bar'. ([source](https://danluu.com/file-consistency/))

### `PROG-316` — macos_disk_flush_semantics (`PRIMARY`)
- **DON'T:** NEVER rely on standard fsync() on OS X / macOS to flush writes to physical storage; call fcntl(fd, F_FULLFSYNC) instead.
- **WHEN:** Writing crash-consistent databases, logs, or durable state files on Apple OS X / macOS.
- **WHY:** OS X deliberately avoids issuing a full disk-cache flush on standard fsync() in order to score higher in benchmarks, leaving acknowledged writes sitting in volatile disk caches where power loss wipes or corrupts committed state.
- **PROOF:** Dan Luu ('Files are hard') contrasting OS X fsync() behavior against fcntl(F_FULLFSYNC) and debunking 2005-era claims that OS X fsync matches Linux. ([source](https://danluu.com/file-consistency/))

### `PROG-317` — filesystem_flush_hardware_lies (`PRIMARY`)
- **DON'T:** DO NOT assume fsync() physically flushes every write on older ext3 kernels or on commodity drives that ignore flush directives.
- **WHEN:** Running durable storage workloads on older ext3 deployments or unverified consumer/enterprise disks without testing power-loss flush compliance.
- **WHY:** Some ext3 versions skip flushing if the inode did not change (limiting flushes to once per second due to 1-second mtime granularity), and many disks silently ignore flush commands to win benchmarks, causing silent data loss on power failure.
- **PROOF:** Dan Luu ('Files are hard') citing ext3 inode-mtime flush skipping and Rajimwale et al. (DSN '11) on disks ignoring flush directives. ([source](https://danluu.com/file-consistency/))

### `PROG-318` — cross_filesystem_reordering (`PRIMARY`)
- **DON'T:** NEVER assume directory operations cannot be reordered with other filesystem operations just because your code works on ext3 or ext4.
- **WHEN:** Shipping software that relies on ordering between file writes, creates, renames, and unlinks across Linux filesystems such as btrfs, ext2, or byte-level NVRAM.
- **WHY:** Unlike ext3 and ext4, btrfs and ext2 permit directory operations to be reordered relative to other operations; applications coded against ext3/ext4's stricter ordering routinely corrupt data when deployed on btrfs.
- **PROOF:** Dan Luu ('Files are hard' and Deconstruct 2019 talk) citing Pillai et al. (OSDI '14) trace matrix showing btrfs and ext2 directory-op reordering causing widespread app corruption. ([source](https://danluu.com/file-consistency/))

### `PROG-319` — filesystem_append_atomicity (`PRIMARY`)
- **DON'T:** NEVER assume file appends are crash-atomic across Linux filesystems, especially on ext2 or on ext3/ext4 mounted with data=writeback.
- **WHEN:** Writing append-only logs or event streams where recovery assumes each append either fully lands or does not appear at all.
- **WHY:** While appends happen to be atomic in common ext3/ext4 default modes, ext2 (in any mode) and ext3/ext4 with data=writeback do not make appends atomic, allowing torn records or uninitialized disk data to appear in the log after a crash.
- **PROOF:** Dan Luu (Deconstruct 2019 'Files are fraught with peril') listing exact filesystem/mode exceptions where append atomicity breaks. ([source](https://danluu.com/deconstruct-files/))

### `PROG-323` — filesystem_disk_fault_handling (`PRIMARY`)
- **DON'T:** NEVER assume the filesystem safely detects or propagates disk I/O errors; ext3 ignores most write errors and remounts read-only on transient read errors.
- **WHEN:** Running stateful applications on ext3, NTFS, or reiserfs under real hardware where transient read faults or disk write failures occur.
- **WHY:** Prabhakaran et al. (SOSP '05) fault injection showed ext3 ignored write failures in most paths (causing silent data corruption), remounted read-only on transient read errors, and skipped consistency checks; even error-focused reiserfs leaked space and committed corrupt journal transactions on specific faults.
- **PROOF:** Dan Luu ('Files are hard') citing Prabhakaran et al. (SOSP '05) disk-fault injection across ext3, reiserfs, and NTFS (including ext3 comments like 'I really hope a write error doesn't happen here'). ([source](https://danluu.com/file-consistency/))

### `PROG-324` — silent_disk_corruption_detection (`PRIMARY`)
- **DON'T:** DO NOT omit application-level end-to-end checksums on stored data based on vendor datasheet bit-error rates.
- **WHEN:** Designing long-lived storage or stateful file formats where silent data corruption on disk cannot be tolerated.
- **WHY:** Real-world disks can silently corrupt data at rates roughly five million times higher than claimed in vendor datasheets, and mainstream filesystems like ext3 perform minimal consistency checking, leaving bit-rot undetected until data is already lost.
- **PROOF:** Dan Luu (Deconstruct 2019 'Files are fraught with peril') citing empirical disk corruption rates 5,000,000x above datasheet specs alongside weak filesystem checks. ([source](https://danluu.com/deconstruct-files/))

### `PROG-325` — ci_flaky_test_retries (`PRIMARY`)
- **DON'T:** DO NOT configure `@flaky` or CI test-retry decorators to pass a test suite if any single retry succeeds.
- **WHEN:** When handling intermittent or nondeterministic test failures in Python or large-scale infrastructure CI pipelines.
- **WHY:** Marking a test green whenever one of multiple retries passes masks real race conditions and regressions, lulling engineers into trusting a suite that ships broken storage and infrastructure code.
- **PROOF:** Dan Luu ('Normalization of Deviance in Software', danluu.com/wat/) documents Python-using SF Bay Area unicorns and storage infrastructure companies using `@flaky` in pass-if-any-passes mode while co-workers falsely assumed it failed if any run failed. ([source](https://danluu.com/wat/))

### `PROG-326` — trunk_precommit_testing (`PRIMARY`)
- **DON'T:** NEVER allow developers to check in code to a shared branch without running a build and tests first.
- **WHEN:** When multiple engineers commit concurrently to a shared repository or mainline codebase.
- **WHY:** Unvalidated check-ins break the shared build multiple times daily, destroying collective engineering velocity even when developers rationalize the breakage because it slows everyone down equally.
- **PROOF:** Dan Luu ('Normalization of Deviance in Software', danluu.com/wat/) describes losing the fight to get teammates to run a build or tests before checking in, resulting in the shared build breaking multiple times per day. ([source](https://danluu.com/wat/))

### `PROG-327` — security_endpoint_obscurity (`PRIMARY`)
- **DON'T:** DO NOT rely on obscure URL suffixes (such as appending `z` like `/somenamez`) to protect internal monitoring endpoints.
- **WHEN:** When exposing service metrics, diagnostics, or internal monitoring data over HTTP or shared networks.
- **WHY:** Security by obscurity provides zero access control; once the suffix convention is guessed or leaked, sensitive internal telemetry is exposed until embarrassing incidents force real authentication and authorization.
- **PROOF:** Dan Luu ('Normalization of Deviance in Software', danluu.com/wat/) recounts early Google exposing monitoring endpoints at `google.com/somenamez` for 'security' before repeated embarrassments forced proper security engineering practices. ([source](https://danluu.com/wat/))

### `PROG-328` — alert_fatigue_alarm_suppression (`PRIMARY`)
- **DON'T:** NEVER configure operational alarms or monitoring alerts to 'suspend indefinite' or silence them permanently to stop noisy beeping.
- **WHEN:** When operating safety-critical or production systems where frequent irritating alerts tempt operators to mute notifications.
- **WHY:** Disabling noisy monitoring instrumentation removes the last automated safeguard against human slips; when an operator forgets to undo a manual action, the failure goes completely undetected until catastrophe hits.
- **PROOF:** Dan Luu ('Normalization of Deviance in Software', danluu.com/wat/, citing Banja 2005, pp. 87-101) details an OR fatality where anesthesia alarms were programmed to 'suspend indefinite' due to irritating beeping, leaving the team unalerted when a ventilator stayed off. ([source](https://danluu.com/wat/))

### `PROG-329` — manual_safety_override_verification (`PRIMARY`)
- **DON'T:** DO NOT rely on human memory to restore a safety-critical system after temporarily disabling it for a 'few seconds' manual operation.
- **WHEN:** When manually toggling off live safeguards, monitors, or critical subsystems during brief maintenance or inspection.
- **WHY:** Under routine distraction or time pressure, operators frequently forget to re-enable the safeguard or falsely recall having done so, turning a brief pause into an unrecovered prolonged outage or fatal failure.
- **PROOF:** Dan Luu ('Normalization of Deviance in Software', danluu.com/wat/, citing Banja 2005) notes an anesthesiologist turned off a ventilator for a few seconds for an x-ray and forgot or thought he turned it back on, causing fatal global anoxia—a direct parallel to tech postmortems. ([source](https://danluu.com/wat/))

### `PROG-342` — financial_ledger_monetary_types (`PRIMARY`)
- **DON'T:** NEVER store or compute monetary amounts using floats or separated integer dollars and pennies; use fixed decimal types or parse strings into typed money representations.
- **WHEN:** When designing or refactoring billing, coupon, postage, or accounting software that ingests, converts, or settles currency amounts.
- **WHY:** Floating-point inaccuracy or splitting dollars and cents across separate fields invites decimal-point shifts during serialization or arithmetic, silently multiplying charges or credits by 100x in production ledgers.
- **PROOF:** Etsy's accounting system postmortem (100x postage over-charges from a missing decimal point) and Rachel By The Bay's 'Twenty five thousand dollars of funny money' on Google Ads turning $250 internal coupons into $25,000 when separating pennies from dollars. ([source](https://github.com/kdeldycke/awesome-falsehood))

### `PROG-344` — legal_entity_name_sanitization (`PRIMARY`)
- **DON'T:** NEVER treat registered company or legal entity names as safe plain text; always HTML-escape output and parameterize SQL queries against them.
- **WHEN:** When ingesting, storing, indexing, or rendering official corporate names from government business registries such as UK Companies House.
- **WHY:** Jurisdictions such as the UK permit characters like '<', '>', ';', quotes, and ampersands in legal company names, allowing adversaries to inject persistent XSS and SQL injection payloads through legitimate registry records.
- **PROOF:** AWS forum XSS disclosure and UK Companies House registrations where an attacker legally registered '\"><SCRIPT SRC=MJT.XSS.HT></SCRIPT> LTD', '; DROP TABLE \"COMPANIES\";-- LTD', 'BETTS &AMP; TWINE LTD', and 'SAFDASD & SFSAF \\' SFDAASF\\\" LTD'. ([source](https://github.com/kdeldycke/awesome-falsehood))

### `PROG-348` — web3_token_decimal_scaling (`PRIMARY`)
- **DON'T:** NEVER misalign token decimal places or hardcode fixed decimal exponents when calculating smart-contract swaps or refund amounts.
- **WHEN:** When writing DeFi swap, settlement, or refund logic for tokens and stablecoins that have heterogeneous decimal precision.
- **WHY:** A single misplaced decimal scaling factor in irreversible on-chain refund arithmetic inflates a routine $5 refund by 12 orders of magnitude into $5 trillion per execution, draining or bricking protocol liquidity.
- **PROOF:** Web3 Is Going Just Great incident report ('User trying to swap $5 in stablecoins via Decentral Bank ends up with \"$10 trillion\"') where a refund with a misplaced decimal point returned $5 trillion instead of $5 twice. ([source](https://github.com/kdeldycke/awesome-falsehood))

### `PROG-349` — unix_time_leap_seconds (`PRIMARY`)
- **DON'T:** NEVER assume Unix timestamps advance monotonically without leap-second discontinuities or that every UTC day equals exactly 86,400 Unix seconds.
- **WHEN:** When computing exact elapsed durations, monotonic ordering, or day boundaries directly from Unix epoch seconds in distributed or timing-critical systems.
- **WHY:** Because Unix time steps or smears across leap seconds rather than tracking pure SI seconds, naive 86,400-second day math or monotonicity assumptions produce off-by-one-second errors, duplicate timestamps, or broken ordering during leap-second events.
- **PROOF:** Alex Chan's 'Falsehoods about Unix Time' ('Mind the leap second!') detailing how Unix time interacts with leap seconds. ([source](https://github.com/kdeldycke/awesome-falsehood))

### `PROG-350` — iso8601_date_string_formatting (`PRIMARY`)
- **DON'T:** NEVER use the week-numbering year token `YYYY` instead of the calendar year token `yyyy` in ISO-8601 date formatting strings.
- **WHEN:** When formatting or serializing calendar dates into human-readable strings or filenames using standard date-format pattern tokens.
- **WHY:** `YYYY` formats the ISO week-based year rather than the calendar year `yyyy`, causing dates around late December and early January to silently print the wrong year while passing tests run mid-year.
- **PROOF:** Erica Sadun's 'ISO-8601, YYYY, yyyy, and why your year may be wrong' highlighting how date format strings silently produce the wrong year. ([source](https://github.com/kdeldycke/awesome-falsehood))

### `PROG-353` — historical_timezone_offset_arithmetic (`PRIMARY`)
- **DON'T:** NEVER subtract epoch millisecond timestamps across distant historical dates assuming modern or constant local timezone offsets.
- **WHEN:** When parsing historical dates (such as early 20th-century timestamps) into local timezones and subtracting their epoch milliseconds.
- **WHY:** Historical tzdb transitions include mid-year political standardizations and non-hour-aligned local mean time adjustments, causing two consecutive local timestamps in 1927 to differ by unexpected seconds or minutes instead of the apparent wall-clock delta.
- **PROOF:** StackOverflow postmortem (ID 6841333, 'Why is subtracting these two times (in 1927) giving a strange result?') and the IANA Time Zone Database historical offset records. ([source](https://github.com/kdeldycke/awesome-falsehood))

### `PROG-354` — calendar_payroll_rounding_accounting (`PRIMARY`)
- **DON'T:** NEVER rely on unverified rounding or approximate calendar-period math in payroll, benefit, or statutory tax accounting code.
- **WHEN:** When implementing government, labor, tax, or payroll collection schedules across calendar periods and fractional rates.
- **WHY:** Subtle rounding discrepancies and calendar-accounting shortcuts compound across every affected contributor and billing cycle, creating systemic statutory overcollections and costly public-sector remediation.
- **PROOF:** Vermont Public Radio report '$26,000 Overcollection by Labor Department' documenting how a rounding and calendar-accounting error in code led to $26,000 in overcollections. ([source](https://github.com/kdeldycke/awesome-falsehood))

### `PROG-355` — rfc_email_address_validation (`PRIMARY`)
- **DON'T:** NEVER use custom regular expressions to validate or parse email addresses; use an RFC-compliant parser or live confirmation delivery instead.
- **WHEN:** When validating user sign-up emails, parsing address headers, or enforcing email syntax rules in frontend and backend forms.
- **WHY:** RFC-822 and subsequent email standards permit intricate constructs (quoted local parts, comments, unusual characters) that naive regexes falsely reject, locking out legitimate users while still failing to verify actual deliverability.
- **PROOF:** FOSDEM 2018 talk 'So you think you can validate email addresses', Phil Haack's 'I Knew How to Validate an Email Address Until I Read the RFC', `netmeister.org` 'Your E-Mail Validation Logic is Wrong', and `libvldmail`. ([source](https://github.com/kdeldycke/awesome-falsehood))

### `PROG-359` — biometric_identity_uniqueness (`PRIMARY`)
- **DON'T:** NEVER treat fingerprints or single biometric scans as globally unique, collision-free primary identifiers for human identity.
- **WHEN:** Designing authentication, deduplication, or identity-keying systems backed by fingerprint biometric data.
- **WHY:** Fingerprints are not strictly unique across human populations, so keying identity records or uniqueness constraints on a fingerprint causes false collisions, account lockouts, and misattributed user records.
- **PROOF:** Kevin Deldycke's awesome-falsehood Human Identity section citing Terence Eden's "Falsehoods about Biometrics" (shkspr.mobi) proving fingerprints are not unique. ([source](https://github.com/kdeldycke/awesome-falsehood))

### `PROG-361` — input_sanitization_personal_names (`PRIMARY`)
- **DON'T:** NEVER assume personal name fields contain only harmless alphabetic characters and omit parameterized SQL queries or output escaping.
- **WHEN:** Storing, querying, or interpolating user-supplied personal names in database statements or web templates.
- **WHY:** Relying on naive name-character assumptions instead of parameterized queries allows punctuation and SQL payloads inside real or malicious name strings to execute arbitrary database commands.
- **PROOF:** Kevin Deldycke's awesome-falsehood Human Identity section citing XKCD #327 ("Exploits of a Mom") on how naive name assumptions lead to injection vulnerabilities. ([source](https://github.com/kdeldycke/awesome-falsehood))

### `PROG-362` — sentinel_string_name_handling (`PRIMARY`)
- **DON'T:** NEVER conflate the literal surname string "Null" (or other sentinel tokens) in a personal name field with an empty or missing database value.
- **WHEN:** Parsing CSV/JSON payloads, validating web forms, or serializing personal names across APIs and database layers.
- **WHY:** Real people carry the legal surname "Null", and systems that coerce unquoted `"Null"` strings into database `NULL` or empty values erase their records, crash validation, or block them from essential services.
- **PROOF:** Kevin Deldycke's awesome-falsehood Human Identity section citing Wired's "Hello, I'm Mr. Null. My Name Makes Me Invisible to Computers" real-world case study. ([source](https://github.com/kdeldycke/awesome-falsehood))

### `PROG-363` — unicode_grapheme_substring_slicing (`PRIMARY`)
- **DON'T:** NEVER slice, index, or measure string lengths by raw code units or code points when manipulating internationalized Unicode text.
- **WHEN:** Truncating, indexing, calculating display widths, or running substring operations on user-facing Unicode text.
- **WHY:** Unicode text involves normalization forms, ligatures, surrogate pairs, variable character widths, and multi-code-point grapheme clusters, so slicing by raw code units or code points splits characters mid-cluster and corrupts rendering.
- **PROOF:** Kevin Deldycke's awesome-falsehood Internationalization section citing "Falsehoods about text" (wiesmann.codiferes.net) on surrogate pairs, ligatures, and grapheme clusters. ([source](https://github.com/kdeldycke/awesome-falsehood))

### `PROG-364` — unicode_non_latin_assumptions (`PRIMARY`)
- **DON'T:** NEVER extrapolate Latin-1 assumptions about case mapping, code-point semantics, or character-count parity to non-Latin scripts.
- **WHEN:** Implementing case folding, length validation, sorting, or text normalization across multilingual Unicode inputs.
- **WHY:** Non-Latin scripts violate Latin-1 assumptions regarding 1:1 code-point-to-character mapping, reversible case changes, and byte-length bounds, causing broken comparisons, truncated strings, and mojibake.
- **PROOF:** Kevin Deldycke's awesome-falsehood Internationalization section citing Manish Goregaokar ("Breaking Our Latin-1 Assumptions", "Let's Stop Ascribing Meaning to Code Points") and "Unicode misconceptions". ([source](https://github.com/kdeldycke/awesome-falsehood))

### `PROG-365` — i18n_temperature_delta_conversion (`PRIMARY`)
- **DON'T:** NEVER convert relative temperature differences or deltas using the same affine offset formula (such as +32 for °C to °F) used for absolute temperatures.
- **WHEN:** Localizing temperature changes, tolerances, or forecast deltas between Celsius and Fahrenheit in UI or telemetry pipelines.
- **WHY:** Absolute scale conversions add a zero-point offset (`+32`), so applying an absolute temperature formula to a relative temperature difference introduces a systematic 32-degree error instead of multiplying purely by `9/5`.
- **PROOF:** Kevin Deldycke's awesome-falsehood Internationalization section citing Bruce Dawson (randomascii.wordpress.com) in "Localization Failure: Temperature is Hard". ([source](https://github.com/kdeldycke/awesome-falsehood))

### `PROG-367` — ip_address_parsing_and_ssrf_filtering (`PRIMARY`)
- **DON'T:** NEVER validate, parse, or blocklist IPv4/IPv6 addresses using naive dot-splitting or strict dotted-quad decimal string matching.
- **WHEN:** Building URL validators, SSRF protections, IP allowlists/blocklists, or network parsers accepting user-supplied host strings.
- **WHY:** IPv4 addresses allow omitted octets, single integer decimal forms, and octal notations alongside varied IPv6 encodings, enabling non-canonical IP representations to evade naive regex or string-based security filters.
- **PROOF:** Kevin Deldycke's awesome-falsehood Networks section citing Mattias Geniar ("There's more than one way to write an IP address", ma.ttias.be) on omitted parts, decimal/octal notations, and IPv6. ([source](https://github.com/kdeldycke/awesome-falsehood))

### `PROG-368` — idn_homograph_spoofing_defense (`PRIMARY`)
- **DON'T:** NEVER compare or display Internationalized Domain Names (IDNs) as raw Unicode strings without accounting for homograph and heterograph spoofing.
- **WHEN:** Rendering URLs in security-critical UI or matching hostnames against allowlists in network clients and auth flows.
- **WHY:** International characters in domain names introduce visually indistinguishable homographs and heterographs across scripts, allowing attackers to spoof trusted domains or bypass naive hostname comparisons.
- **PROOF:** Kevin Deldycke's awesome-falsehood Networks section citing Daniel Stenberg ("IDN is crazy", daniel.haxx.se) on homographs and heterographs in domain names. ([source](https://github.com/kdeldycke/awesome-falsehood))

### `PROG-377` — cross_platform_file_paths (`PRIMARY`)
- **DON'T:** DO NOT assume that a file path starting with a forward slash / is a valid or standard path on Windows.
- **WHEN:** When writing cross-platform path validation, parsing, or normalization logic targeting both Unix-derived OSes and Windows.
- **WHY:** While a path starting with / is unambiguously a path on Unix-derived systems, Windows does not follow that rule, causing Unix-centric slash-prefix assumptions to misclassify or break Windows file paths.
- **PROOF:** Kevin Deldycke's awesome-falsehood Software Engineering section quoting "The weird world of Windows file paths" (fileside.app): on Unix-derived systems a path starting with / is simple, which is not true on Windows. ([source](https://github.com/kdeldycke/awesome-falsehood))

### `PROG-378` — undefined_behavior_semantics (`PRIMARY`)
- **DON'T:** DO NOT invoke undefined behavior assuming its runtime effects will remain localized, predictable, or benign.
- **WHEN:** When writing, refactoring, or optimizing code in languages where constructs can trigger undefined behavior.
- **WHY:** Invoking undefined behavior can cause anything to happen—for a much broader definition of "anything" than most developers expect—invalidating assumptions about program state or failure modes.
- **PROOF:** Kevin Deldycke's awesome-falsehood Software Engineering section citing "Falsehoods about Undefined Behavior" (predr.ag): invoking undefined behavior can cause anything to happen, for a much broader definition of "anything" than one might think. ([source](https://github.com/kdeldycke/awesome-falsehood))

### `PROG-387` — tcp_network_reliability (`PRIMARY`)
- **DON'T:** DO NOT assume TCP guarantees message delivery or bounded latency without handling dead links and severe packet-loss stalls at the application layer.
- **WHEN:** When building networked applications over TCP/IP across physical cables, switches, and hubs that can drop packets or lose connectivity.
- **WHY:** TCP is a leaky abstraction over unreliable IP: if a physical link is severed so no IP packets pass, TCP cannot deliver anything; if an overloaded hub drops most IP packets, TCP retries keep running but application throughput collapses into extreme slowdowns.
- **PROOF:** Joel Spolsky in 'The Law of Leaky Abstractions', demonstrating that TCP cannot deliver anything if a pet snake chews through the network cable and slows to a crawl through an overloaded hub. ([source](https://www.joelonsoftware.com/2002/11/11/the-law-of-leaky-abstractions/))

### `PROG-388` — sql_query_optimizer_leaks (`PRIMARY`)
- **DON'T:** NEVER assume logically equivalent SQL WHERE clauses execute at the same speed without verifying the execution plan in the query plan analyzer.
- **WHEN:** When writing multi-table or transitive SQL queries and relying on SQL's declarative syntax to choose an optimal retrieval procedure.
- **WHY:** SQL's declarative abstraction leaks into the optimizer: omitting seemingly redundant transitive predicates (writing 'where a=b and b=c' instead of 'where a=b and b=c and a=c') can cause some SQL engines to pick a plan thousands of times slower for the exact same result set.
- **PROOF:** Joel Spolsky in 'The Law of Leaky Abstractions', citing SQL servers running thousands of times faster on 'where a=b and b=c and a=c' than on 'where a=b and b=c', forcing developers to inspect the query plan analyzer. ([source](https://www.joelonsoftware.com/2002/11/11/the-law-of-leaky-abstractions/))

### `PROG-389` — nfs_remote_filesystem_reliability (`PRIMARY`)
- **DON'T:** DO NOT treat NFS- or SMB-mounted remote files as interchangeable with local files for critical daemon lookups like per-user '.forward' mail files.
- **WHEN:** When placing user home directories on NFS/SMB shares while automated services such as mail delivery daemons read user configuration files on arrival.
- **WHY:** The remote-as-local file abstraction leaks whenever the network lags or the NFS server goes down; during an outage, the mail daemon cannot find the '.forward' file and silently drops incoming messages on the floor instead of forwarding them.
- **PROOF:** Joel Spolsky in 'The Law of Leaky Abstractions', describing Unix sysadmins mounting home directories over NFS where an NFS outage hides users' '.forward' files and causes incoming email messages to be dropped on the floor. ([source](https://www.joelonsoftware.com/2002/11/11/the-law-of-leaky-abstractions/))

### `PROG-390` — cpp_string_abstraction_leaks (`PRIMARY`)
- **DON'T:** DO NOT expect C++ string class operator+ overloading to work on two adjacent string literals such as '"foo" + "bar"'.
- **WHEN:** When writing C++ string concatenation expressions using standard or custom string wrapper classes alongside raw string literals.
- **WHY:** C++ string classes only overload operator+ when at least one operand is already a string object; string literals remain raw 'char*' pointers, so the abstraction leaks and '"foo" + "bar"' fails because C++ does not support adding two pointers.
- **PROOF:** Joel Spolsky in 'The Law of Leaky Abstractions', noting that no C++ string class lets you write '"foo" + "bar"' because string literals in C++ are always raw char* pointers rather than string objects. ([source](https://www.joelonsoftware.com/2002/11/11/the-law-of-leaky-abstractions/))

### `PROG-391` — memory_cache_locality (`PRIMARY`)
- **DON'T:** DO NOT assume uniform element access time when iterating across large two-dimensional arrays without considering memory traversal order.
- **WHEN:** When scanning large 2D arrays in latency-sensitive loops where CPU cache and memory paging effects become visible.
- **WHY:** The flat-memory abstraction leaks through hardware memory hierarchies, causing non-contiguous memory fetches to take significantly more nanoseconds than sequential fetches and silently wrecking loop performance.
- **PROOF:** Joel Spolsky in 'The Law of Leaky Abstractions', observing that iterating over a large 2D array exposes leaky memory abstractions where certain memory fetches take far more nanoseconds than others. ([source](https://www.joelonsoftware.com/2002/11/11/the-law-of-leaky-abstractions/))

### `PROG-004` — caching_systems (`ENCYC`)
- **DON'T:** NEVER allow concurrent requests on a high-traffic expired cache key to independently recompute the missing value without coordination or request coalescing.
- **WHEN:** Parallel server farms caching expensive-to-render resources (e.g., via memcached) under sustained high request concurrency.
- **WHY:** When the cached entry expires, concurrent worker threads do not know others are already regenerating it, so all incoming requests trigger simultaneous expensive recomputations that exhaust shared resources, cause every regeneration attempt to time out before re-populating the cache, drop the cache hit rate to zero, and lock the system in continuous congestion collapse.
- **PROOF:** Worked example from the artifact: a page taking 3 s to render at 10 req/s spawns 30 simultaneous recomputing processes upon cache expiration, driving hit rate to 0% and sustaining congestion collapse. ([source](https://en.wikipedia.org/wiki/Cache_stampede))

### `PROG-006` — concurrency (`ENCYC`)
- **DON'T:** NEVER assume shared memory is unmodified between two reads solely because both reads return the identical value A.
- **WHEN:** In lock-free or multithreaded synchronization where Thread P1 reads value A, can be preempted before its second read, and Thread P2 can interleave.
- **WHY:** While P1 is preempted, P2 can mutate the location from A to B, execute side effects that violate P1's invariants, and write A back before P1 resumes; P1's second read observes A and proceeds under the false assumption nothing changed, corrupting shared state.
- **PROOF:** Process P1 reads value A from some shared memory location, P1 is preempted... P2 writes value B... P2 writes value A... P1 reads value A from the shared memory location, P1 determines that the shared memory value has not changed and continues. Although P1 can continue executing, it is possible that the behavior will not be correct due to the "hidden" modification in shared memory. ([source](https://en.wikipedia.org/wiki/ABA_problem))

### `PROG-008` — concurrency_synchronization (`ENCYC`)
- **DON'T:** NEVER leave shared mutable state unprotected across concurrent or distributed execution paths whose timing or ordering cannot be controlled.
- **WHEN:** Concurrent threads, distributed systems, or logic circuits sharing state under non-deterministic scheduling or event arrival timing.
- **WHY:** Without mutual exclusion or explicit synchronization, variations in uncontrollable execution timing alter the interleaving of operations, producing unexpected, inconsistent, or erroneous system states.
- **PROOF:** Race condition definition: substantive behavior depends on the timing or sequence of uncontrollable events in concurrent/distributed software or logic circuits; mutual exclusion prevents the hazard. ([source](https://en.wikipedia.org/wiki/Race_condition))

### `PROG-012` — database_security (`ENCYC`)
- **DON'T:** NEVER construct SQL or document-oriented NoSQL queries using unvalidated, weakly typed, or naively escape-filtered user input instead of prepared statements, stored procedures, and input validation.
- **WHEN:** Data-driven applications querying SQL databases or document-oriented NoSQL databases with user-supplied fields.
- **WHY:** Weak typing or incomplete escape-character filtering allows user-supplied strings to break out of data literals and be parsed as executable database commands, enabling identity spoofing, unauthorized data disclosure, tampering, data destruction, or administrative takeover.
- **PROOF:** OWASP SQLi guidance: concatenating unvalidated or weakly typed input—or relying on faulty string-literal escape filtering—lets attackers inject executable commands to dump, tamper, void balances/transactions, destroy data, or gain DB admin access across both SQL and NoSQL document databases. ([source](https://en.wikipedia.org/wiki/SQL_injection))

### `PROG-019` — deadlock_avoidance (`ENCYC`)
- **DON'T:** NEVER allow concurrent processes to wait cyclically for locks or wait indefinitely on peer signals without handling signal loss or corruption.
- **WHEN:** Multiprocessing/distributed systems using locks for synchronization or communications protocols waiting on remote peer messages.
- **WHY:** In lock-based systems, cyclic wait dependencies leave every involved process blocked indefinitely waiting for another waiting peer to release a lock; in communications protocols, lost or corrupted signals leave receivers stalled forever even when no resource contention exists.
- **PROOF:** Deadlock taxonomy: in OS/multiprocessing, process A waits on a resource held by waiting process B in a cycle; in communications systems, signal loss or corruption induces deadlocks even without resource contention. ([source](https://en.wikipedia.org/wiki/Deadlock_%28computer_science%29))

### `PROG-020` — debugging_observability (`ENCYC`)
- **DON'T:** NEVER conclude a defect is absent or fixed merely because attaching a debugger, logger, or test probe stops the failure from reproducing.
- **WHEN:** Investigating timing-sensitive, state-dependent, or hardware-probed software defects in production or test rigs.
- **WHY:** By the observer (probe) effect, the act of observing or instrumenting a running program inevitably perturbs its state or execution timing, masking the exact triggering condition and allowing the underlying defect to remain active in uninstrumented production runs.
- **PROOF:** Heisenbug / probe-effect mechanism: attaching a test probe or diagnostic instrumentation alters the system's internal state or timing, causing the bug to disappear or mutate during observation. ([source](https://en.wikipedia.org/wiki/Heisenbug))

### `PROG-024` — distributed_consensus (`ENCYC`)
- **DON'T:** DO NOT assume distributed nodes share a consistent view of failures or strategies when participating actors can emit conflicting observations to different peers.
- **WHEN:** Distributed computing networks where actors must agree on a common strategy in the presence of unreliable or faulty nodes.
- **WHY:** Unreliable actors send conflicting fault reports to different observers; healthy observers cannot identify which reports are truthful, adopt diverging strategies while remaining unaware of the disagreement, and drive the system into catastrophic failure unless Byzantine fault tolerance (BFT) protocols are used.
- **PROOF:** Byzantine fault formalization: different observers receive conflicting information about a fault and cannot determine which observations are reliable or whether a failure occurred, causing healthy actors to disagree unknowingly. ([source](https://en.wikipedia.org/wiki/Byzantine_fault))

### `PROG-025` — distributed_consensus (`ENCYC`)
- **DON'T:** NEVER apply asynchronous DNS or infrastructure state plans without verifying at execution time that the plan has not been superseded and invalidated by newer plans.
- **WHEN:** Distributed control planes and DNS/endpoint management pipelines executing queued or asynchronous state-change plans concurrently with plan cleanup.
- **WHY:** If an older plan executes after a newer plan has already completed and cleaned up prior state, the stale plan acts on obsolete assumptions and deletes active endpoint IP addresses, causing regional service outages.
- **PROOF:** 2025 AWS DynamoDB US-EAST-1 outage: a TOCTOU race condition in DNS management applied outdated DNS plans after newer plans had already been cleaned up, deleting endpoint IP addresses and causing widespread service failure. ([source](https://en.wikipedia.org/wiki/Time-of-check_to_time-of-use))

### `PROG-033` — distributed_storage (`ENCYC`)
- **DON'T:** NEVER allow partitioned or disconnected servers with overlapping data scopes to maintain independent mutable datasets without synchronization.
- **WHEN:** Multi-node storage or service clusters experiencing a network partition or designed without continuous inter-node data synchronization.
- **WHY:** When nodes cannot communicate and synchronize while still holding overlapping responsibility, each side maintains a separate dataset that diverges from the other, creating irreconcilable data or availability inconsistencies.
- **PROOF:** Split-brain failure condition: network partitions or unsynchronized server designs produce two separate datasets with overlapping scope, causing data and availability inconsistencies. ([source](https://en.wikipedia.org/wiki/Split-brain_%28computing%29))

### `PROG-037` — floating_point_numerics (`ENCYC`)
- **DON'T:** NEVER treat fixed-digit floating-point arithmetic (especially base-2) as exact real-number or exact finite-decimal arithmetic.
- **WHEN:** Any computation using binary or decimal floating-point representations with a fixed-digit significand for division, addition, or rational/decimal values.
- **WHY:** Values requiring more significand digits than allocated—or non-terminating expansions in the chosen base—are rounded to the nearest representable floating-point value after operations, silently introducing approximation error relative to exact real arithmetic.
- **PROOF:** In 5-digit base-10 floating point, 7716/625 = 12.3456 cannot be represented exactly and rounds to 12.346, while 1/3 = 0.3333... is non-terminating in any finite base-10 digit width. ([source](https://en.wikipedia.org/wiki/Floating-point_arithmetic))

### `PROG-038` — floating_point_numerics (`ENCYC`)
- **DON'T:** DO NOT assume uniform precision or constant step spacing between consecutive representable floating-point values across different orders of magnitude.
- **WHEN:** Floating-point arithmetic combining values of differing magnitudes or relying on fixed absolute granularity across exponents.
- **WHY:** Because a floating-point number encodes a fixed-width significand scaled by an exponent, the gap between adjacent representable numbers grows with the exponent, causing low-order digits of smaller addends to round away silently when added to larger values.
- **PROOF:** In 5-digit base-10 floating point, 12.345 + 1.0001 = 13.3451 must be rounded to 13.345, discarding the 0.0001 precision as the magnitude shifts. ([source](https://en.wikipedia.org/wiki/Floating-point_arithmetic))

### `PROG-039` — garbage_collection (`ENCYC`)
- **DON'T:** DO NOT create new references to an object inside its garbage-collector finalizer unless the runtime explicitly supports object resurrection.
- **WHEN:** Object-oriented garbage-collected runtimes executing user-defined finalizers during object reclamation.
- **WHY:** Garbage collection guarantees reference safety by destroying only unreachable objects with zero incoming pointers; if a finalizer stores a new reference to the object being destroyed without resurrection semantics, that newly created reference becomes dangling upon reclamation.
- **PROOF:** GC finalization invariant: garbage collectors avoid dangling references via reachability tracing or reference counting, but a finalizer creating new incoming references breaks unreachability unless object resurrection is handled. ([source](https://en.wikipedia.org/wiki/Dangling_pointer))

### `PROG-044` — integer_arithmetic (`ENCYC`)
- **DON'T:** NEVER perform unguarded arithmetic on fixed-width integers when inputs or intermediate values can exceed the representable signed or unsigned bit-width bounds.
- **WHEN:** Fixed-width integer operations in binary or decimal hardware/software without overflow checks or wider accumulators.
- **WHY:** When an operation produces a mathematical value outside the allocated W-bit range, standard processors store the result modulo 2^W; in two's complement this can flip the high-order sign bit (turning positive results negative), creating silent numerical corruption and reliability or security vulnerabilities.
- **PROOF:** In 32-bit binary arithmetic, unsigned integers span 0 to 2^32 - 1 (4,294,967,295) and signed two's-complement integers span -2^31 (-2,147,483,648) to 2^31 - 1 (2,147,483,647); exceeding the limit wraps modulo 2^W and flips the two's-complement sign bit. ([source](https://en.wikipedia.org/wiki/Integer_overflow))

### `PROG-045` — integer_arithmetic (`ENCYC`)
- **DON'T:** DO NOT assume integer overflow produces identical wraparound behavior across standard CPUs and GPU/DSP architectures.
- **WHEN:** Porting or sharing integer arithmetic logic between general-purpose CPUs and GPUs/DSPs that implement saturation arithmetic.
- **WHY:** Where CPUs wrap overflowed bits modulo 2^W, saturation-arithmetic hardware clamps results above the maximum or below the minimum to the range boundary, yielding completely different values for the same overflowing inputs.
- **PROOF:** Standard integer units yield results modulo 2^W on overflow, whereas processors with saturation arithmetic (GPUs and DSPs) clamp out-of-range values to the minimum or maximum representable bound. ([source](https://en.wikipedia.org/wiki/Integer_overflow))

### `PROG-048` — memory_safety (`ENCYC`)
- **DON'T:** NEVER retain or dereference a pointer to deleted or deallocated memory without clearing or updating every pointer referencing that address.
- **WHEN:** Manual memory management or object destruction in systems languages where pointers outlive deallocated heap/stack allocations.
- **WHY:** Deallocation does not invalidate existing pointer values; once the allocator reuses that address for different data, another process, or allocator metadata, dereferencing or writing through the stale pointer causes unpredictable reads, silent data corruption, segfaults/GPFs, or kernel instability.
- **PROOF:** Dangling pointer failure modes: allocator reuse causes silent corruption of unrelated data on write, segfaults (UNIX/Linux) or general protection faults (Windows) if reallocated to another process, or system instability if privileged code overwrites kernel allocator bookkeeping. ([source](https://en.wikipedia.org/wiki/Dangling_pointer))

### `PROG-049` — memory_safety (`ENCYC`)
- **DON'T:** NEVER use or dereference a declared pointer prior to explicitly initializing it to a valid target or known null state.
- **WHEN:** Programming languages that permit declaring pointer variables without mandatory default initialization.
- **WHY:** An uninitialized (wild) pointer holds an arbitrary bit pattern rather than a valid object address, so dereferencing it reads garbage, silently corrupts unrelated memory, or triggers protection faults.
- **PROOF:** Wild pointer behavior: uninitialized pointers exhibit the same erratic memory-corruption and fault modes as dangling pointers when read or written before assignment. ([source](https://en.wikipedia.org/wiki/Dangling_pointer))

### `PROG-052` — package_management (`ENCYC`)
- **DON'T:** DO NOT force a single global installed version of a shared package or library when multiple installed software packages require incompatible versions of it.
- **WHEN:** Software environments where multiple installed packages depend on the same shared library at conflicting versions.
- **WHY:** When only one version of a shared package can reside in the environment, replacing it with an older or newer version to fix one dependent invalidates the version constraints of other dependents, creating a cascading chain of broken packages instead of resolving the conflict.
- **PROOF:** Dependency hell mechanism: upgrading or downgrading a single-version shared package to satisfy one dependent breaks other dependents, shifting incompatibility to another package set. ([source](https://en.wikipedia.org/wiki/Dependency_hell))

### `PROG-092` — realtime_scheduling (`ENCYC`)
- **DON'T:** DO NOT let high-priority and low-priority tasks contend for a shared resource under strict priority scheduling without priority-inheritance or lock-protection mechanisms.
- **WHEN:** Priority-scheduled concurrent systems where tasks of differing priorities share contended locks or resources.
- **WHY:** If a low-priority task acquires the shared resource and is then preempted by a higher-priority (intermediate) task before releasing it, the highest-priority task waiting on that resource cannot run until the lower-priority tasks finish, effectively inverting assigned task priorities.
- **PROOF:** Priority inversion scheduling mechanism: a low-priority task holding a contended resource is preempted by a higher-priority task, indirectly blocking the highest-priority task and violating the model that a task is only blocked by higher-priority work. ([source](https://en.wikipedia.org/wiki/Priority_inversion))

### `PROG-099` — security_race_conditions (`ENCYC`)
- **DON'T:** NEVER separate a filesystem, socket, or security-credential check from the subsequent operation on that target as two non-atomic steps.
- **WHEN:** Filesystem operations, temporary file creation (`mktemp()`), Unix domain sockets, credential checks, or database transactions where state can mutate between verification and use.
- **WHY:** An attacker or concurrent actor can alter the underlying target (e.g., swapping a temporary file path or socket) in the window between the state/permission check and the privileged use, causing the program to act on an unintended or compromised resource.
- **PROOF:** Documented TOCTOU exploits: BSD 4.3 UNIX `mail` using `mktemp()`, early OpenSSH Unix domain sockets, a 2019 Docker bug granting host root filesystem access, and the 2023 Pwn2Own Vancouver Tesla Model 3 gateway compromise. ([source](https://en.wikipedia.org/wiki/Time-of-check_to_time-of-use))

### `PROG-110` — systems-programming (`ENCYC`)
- **DON'T:** NEVER size a fixed memory buffer on the assumption that inputs will stay below an expected bound without enforcing write bounds.
- **WHEN:** When copying or parsing external, anomalous, or crafted inputs into fixed-size memory buffers.
- **WHY:** Any input exceeding the assumed bound writes past the allocated buffer end into adjacent memory, overwriting neighboring program data or known executable code locations and causing memory faults, corrupted results, crashes, or malicious code execution.
- **PROOF:** if one assumes all inputs will be smaller than a certain size and the buffer is created to be that size, then an anomalous transaction that produces more data could cause it to write past the end of the buffer. If this overwrites adjacent data or executable code, this may result in erratic program behavior, including memory access errors, incorrect results, and crashes... possible to write into areas known to hold executable code and replace it with malicious ([source](https://en.wikipedia.org/wiki/Buffer_overflow))

### `PROG-111` — systems_programming (`ENCYC`)
- **DON'T:** NEVER wake all blocked processes or threads simultaneously when only a single waiting consumer can claim the event or resource.
- **WHEN:** OS schedulers, network servers, or thread pools waiting on a shared socket, lock, or single-consumer resource availability signal.
- **WHY:** Simultaneous wakeup triggers a stampede of contenders where only one succeeds and every other awakened process fails and re-sleeps, wasting CPU and system resources while slowing down even the single winning process.
- **PROOF:** Thundering herd mechanism: waking a large pool on a single-slot event forces all but one process to fail and return to sleep, burning CPU and degrading the succeeding process. ([source](https://en.wikipedia.org/wiki/Thundering_herd_problem))

### `PROG-112` — time_representation (`ENCYC`)
- **DON'T:** NEVER store Unix epoch timestamps—especially for future-dated calculations or long-lived embedded systems—in signed 32-bit integers.
- **WHEN:** Systems tracking seconds elapsed since 00:00:00 UTC on 1 January 1970, particularly embedded/infrequently updated systems or applications computing future dates.
- **WHY:** Once seconds since epoch exceed the signed 32-bit maximum at 03:14:07 UTC on 19 January 2038, integer overflow wraps the timestamp to the minimum negative value, causing systems to interpret future times as dates in the past and fail fatally.
- **PROOF:** Year 2038 boundary: signed 32-bit Unix time overflows after 03:14:07 UTC on 19 January 2038 to its negative minimum value (whereas signed 64-bit avoids overflow for ~292 billion years). ([source](https://en.wikipedia.org/wiki/Year_2038_problem))

### `PROG-113` — time_representation (`ENCYC`)
- **DON'T:** DO NOT assume running on a 64-bit OS or runtime protects an application from Year 2038 overflow if any intermediate code path converts timestamps to a signed 32-bit integer.
- **WHEN:** 64-bit software stacks integrating legacy libraries, schemas, wire formats, or casts that narrow timestamps to 32-bit signed ints.
- **WHY:** A single intermediate conversion to a signed 32-bit integer truncates or overflows timestamps past 19 January 2038 back into negative values regardless of the host architecture's 64-bit native word size.
- **PROOF:** Year 2038 persistence finding: software on 64-bit systems remains vulnerable if it converts a timestamp to a signed 32-bit integer at any point, and such truncation paths are hard to locate. ([source](https://en.wikipedia.org/wiki/Year_2038_problem))

## Tier A — Empirical Failure Modes & Postmortems (196)

### `PROG-115` — api-design (`PRIMARY`)
- **DON'T:** NEVER break backward compatibility or alter existing fields in a producer's published DTO contract when downstream microservices consume it independently.
- **WHEN:** When an upstream service publishes DTO messages to a broker consumed asynchronously by multiple frontend and analytics services.
- **WHY:** Downstream consumers parse the producer's DTO on independent deployment schedules; mutating or removing existing fields breaks deserialization across already-deployed consumers that depend on the established contract.
- **PROOF:** The service that sends the DTO needs to be rigid in his message contract, like an Rest API. The service can't change the DTO in a way that could break the other services that are already consuming the information from the DTO. ([source](https://softwareengineering.stackexchange.com/a/366237))

### `PROG-116` — api_contracts (`PRIMARY`)
- **DON'T:** Do not expect any programming language—even one with strictly defined low-level semantics like Java—to define valid runtime behavior for programs that violate high-level API preconditions (such as null-pointer dereferences or passing cyclic graphs to DAG-only algorithms).
- **WHEN:** When writing or calling APIs whose correctness relies on structural invariants (e.g., acyclicity) or non-null pointer contracts.
- **WHY:** Violating a documented API precondition is a programmer logic error producing an incorrect program; low-level platforms cannot cleanly surface high-level invariant failures without excluding targets, and defining more machine semantics cannot make a DAG-only algorithm valid on a cyclic graph.
- **PROOF:** Chandler Carruth at CppCon 2016 ("Garbage In, Garbage Out") uses a "find a sink in a DAG" routine to show that passing a cyclic graph produces an incorrect program in both C++ and Java, proving behavior cannot be meaningfully defined for all incorrect programs. ([source](https://www.youtube.com/watch?v=yG1OZ69H_-o))

### `PROG-117` — async-runtimes (`PRIMARY`)
- **DON'T:** DO NOT share a single async runtime between data-plane forwarding work and control-plane tasks (metrics, service discovery lookups).
- **WHEN:** High-throughput network proxies or servers running latency-sensitive I/O forwarding alongside bursty or blocking control-plane telemetry and discovery workloads in one process.
- **WHY:** Co-locating both workloads on a single runtime allows heavy control-plane work (metrics scraping, service discovery) to starve data-plane packet/request forwarding or vice versa, degrading tail latency and availability across the entire service.
- **PROOF:** linkerd2-proxy architecture documented in Tokio issue #2435, which splits data-plane forwarding and control-plane tasks onto a pair of separate single-threaded Tokio runtimes. ([source](https://github.com/tokio-rs/tokio/issues/2435))

### `PROG-118` — async-runtimes (`PRIMARY`)
- **DON'T:** DO NOT force isolated workloads onto a multi-threaded work-stealing async runtime when separate single-threaded runtimes can host !Sync futures.
- **WHEN:** Multi-core async services whose tasks can be cleanly partitioned by role or shard without cross-thread task stealing.
- **WHY:** Multi-threaded work-stealing runtimes require futures to be Send/Sync so tasks can migrate across worker threads, forcing atomic/mutex synchronization overhead on state that never needed cross-thread sharing.
- **PROOF:** linkerd2-proxy's dual single-threaded runtime setup cited in Tokio issue #2435 to run !Sync futures without synchronization overhead while avoiding making the entire application single-threaded. ([source](https://github.com/tokio-rs/tokio/issues/2435))

### `PROG-119` — backup_rpo_and_filesystem_corruption (`PRIMARY`)
- **DON'T:** Do not rely solely on once-nightly backups for a live, continuously mutated production server once community or user activity becomes high-value.
- **WHEN:** Operating a live user-generated web database (Hacker News) on a single disk with early-stage nightly-only backup intervals.
- **WHY:** When a disk failure wedges the server and a subsequent reboot corrupts the filesystem, restoring from the latest nightly backup permanently erases all submissions and comments created since that backup—resulting in two days of unrecoverable activity loss.
- **PROOF:** Comments by [pg] (Paul Graham) and [theGimp] (citing @HNStatus) in HN thread 'Ask PG: Postmortem of the outage?' following a 2-day Hacker News data loss. ([source](https://news.ycombinator.com/item?id=7015133))

### `PROG-120` — change_management (`PRIMARY`)
- **DON'T:** Do not verbally authorize technicians to start "prep work" ahead of a scheduled maintenance window on live primary routers without re-verifying every initial step of the current runbook.
- **WHEN:** An implementation technician asks to begin initial steps early ahead of a maintenance window on primary live-traffic routers, especially after the procedure was recently edited.
- **WHY:** Assuming early steps remain non-disruptive based on prior runs ignores recent runbook edits (such as global find-and-replace errors), triggering an immediate production outage during peak live traffic instead of an isolated maintenance window.
- **PROOF:** Ask HN thread "What huge mistake did you make early in your career?" (id=27548204), comment by [raman325] on greenlighting Sunday afternoon pre-window prep work during the World Cup that knocked out Philadelphia cellular data for 2 hours. ([source](https://news.ycombinator.com/item?id=27548204))

### `PROG-121` — cloud-storage-recovery (`PRIMARY`)
- **DON'T:** DO NOT use object storage (S3) as a log-structured, append-only database for live operational metadata that must be replayed on instance recovery.
- **WHEN:** Stateful cloud services running on ephemeral compute (e.g., EC2) recovering operational state after hardware or instance failure.
- **WHY:** Log-structured storage rewrites log entries to reclaim space upon deletion, leaving entries out of chronological order in object storage; recovery cannot stream and apply operations on the fly, forcing a two-phase bottleneck that reads every metadata header from S3, sorts all entries by sequence number, and only then replays them locally.
- **PROOF:** Tarsnap July 2023 outage postmortem (HN #36888954), where recovering EC2 instance state required fetching all metadata headers from S3, sorting sequence numbers, and replaying locally—extending downtime enough that Tarsnap credited users 50% of a month's storage. ([source](https://news.ycombinator.com/item?id=36888954))

### `PROG-122` — code-architecture (`PRIMARY`)
- **DON'T:** DO NOT thread "tramp data" parameters through multi-level intermediary call chains merely to eliminate a global variable.
- **WHEN:** When refactoring a global variable out of a deep call chain (higherlevel -> level1 -> level2 -> level3) where intermediate functions never use the parameter.
- **WHY:** Passing unused parameters through intermediaries couples every intermediate method signature to leaf data, blocks local refactoring along the entire call chain, leaks architectural knowledge to unrelated modules, and pollutes namespaces whenever declaring the pass-through type forces new imports.
- **PROOF:** The data itself is called "tramp data"... Increases rigidity of code, especially in the call chain. You are much more constrained in how you refactor any method in the call chain... If you need to declare the data that is just passing through, and the declaration requires a new import, you have polluted the name space. ([source](https://softwareengineering.stackexchange.com/a/335013))

### `PROG-123` — code-architecture (`PRIMARY`)
- **DON'T:** DO NOT store static mutable state in helper/utility classes or turn a catch-all "helpers"/"utils" file into an unthemed dumping ground for one-off functions.
- **WHEN:** When extracting shared utility functions into static helper classes or files across an application.
- **WHY:** Storing static state breaks referential transparency so callers and tests become order-dependent and hard to maintain, while lacking a tight cohesive theme degrades the file into a "kitchen drawer" cluttered with single-use or dead functions.
- **PROOF:** The danger is the "kitchen drawer" problem, where a class simply gathers new kitchen tools and implements, many of which never get used, or only get used once... static methods in classes of this kind tend to be easier to write, maintain and test, so long as they're always "pure" methods (i.e. referentially transparent, and you don't store static state in them). ([source](https://softwareengineering.stackexchange.com/a/422920))

### `PROG-124` — database-operations (`PRIMARY`)
- **DON'T:** DO NOT run MongoDB index compaction on a single-node instance or an active primary serving live production traffic.
- **WHEN:** Production MongoDB deployments experiencing index fragmentation/bloat that require periodic index compaction without halting application writes/reads.
- **WHY:** MongoDB lacks non-blocking online index compaction on an active primary; compacting indexes in place stalls production traffic, requiring at least a two-server primary/secondary topology so compaction runs offline on a secondary before rotating roles.
- **PROOF:** Practitioner report (`tmountain`) in the Foursquare MongoDB postmortem thread (HN #1769761) confirming MongoDB is a minimum two-server product because index compaction cannot be executed online without using a secondary ("slave"). ([source](https://news.ycombinator.com/item?id=1769761))

### `PROG-125` — disaster-recovery (`PRIMARY`)
- **DON'T:** DO NOT rely on unautomated, multi-hundred-step manual server setup procedures to rebuild and restore stateful production environments from backups.
- **WHEN:** Emergency full-stack environment reconstruction triggered while production is completely offline (e.g., migrating providers mid-DDoS).
- **WHY:** Manual provisioning across hundreds of small setup tasks turns recovery into a slow, error-prone, multi-day all-hands engineering bottleneck under incident stress, multiplying downtime far beyond the time required to simply restore backup data onto automated infrastructure.
- **PROOF:** SourceHut network outage post-mortem (HN #39056902), where setting up SourceHut from scratch during an ongoing DDoS attack required executing hundreds of small tasks across the entire team over several days. ([source](https://news.ycombinator.com/item?id=39056902))

### `PROG-126` — distributed-consensus (`PRIMARY`)
- **DON'T:** DO NOT place a strongly consistent (CP) distributed consensus store (such as Consul) as a synchronous critical-path dependency for service discovery when stale reads are acceptable.
- **WHEN:** Large-scale microservice fleets whose service endpoints change infrequently relative to request rate and where deploys are halted during incidents anyway.
- **WHY:** Under network partitions or consensus overload, a CP system sacrifices availability to preserve linearizability, turning consensus degradation into total fleet-wide discovery failure—even though service discovery tolerates stale AP/DNS-style cached entries, especially during outages when endpoint churn drops near zero.
- **PROOF:** Roblox October outage postmortem (70+ hours full outage with multiple failed recovery/redeploy attempts) analyzed in HN #30013919 as a CAP-trap from heavy reliance on Consul for service discovery. ([source](https://news.ycombinator.com/item?id=30013919))

### `PROG-127` — distributed-databases (`PRIMARY`)
- **DON'T:** DO NOT use unfiltered conditional puts (CPut) during schema-change backfills without first filtering out keys that are already present.
- **WHEN:** During online SQL schema-change backfills in a distributed KV database (such as CockroachDB's sql/backfill.go) writing into key ranges where valid target keys may already exist.
- **WHY:** CPut enforces a conditional write check rather than acting as an idempotent overwrite; when the backfill encounters an already-written-and-correct key that was not filtered out beforehand, the CPut fails to write to it and breaks the backfill.
- **PROOF:** CockroachDB issue #5817 documents that using CPut in sql/backfill.go without filtering out already-present keys causes schema-change backfills to fail whenever they encounter an already-written-and-correct key. ([source](https://github.com/cockroachdb/cockroach/issues/5817))

### `PROG-128` — incident_postmortems (`PRIMARY`)
- **DON'T:** Do not blame individuals or focus on "who" caused an outage during a post-mortem, even when the failure traces to a single person's action.
- **WHEN:** Analyzing a production failure (such as a web app or API outage) in a post-mortem meeting, including incidents triggered by a single operator action.
- **WHY:** Blaming individuals destroys psychological safety and induces a culture of fear where engineers conceal tracks and withhold concerns or blind spots, blocking discovery of the systemic flaw (e.g., unsafe UI/button design or inadequate onboarding) that made the error rational at the time.
- **PROOF:** Speaker in "How to run a Post-Mortem meeting, step-by-step (Part 1)": warns that blame "decreases the psychological safety... creates a Culture of Fear where people would rather cover up their tracks than be honest" and "actively prevents people from learning from their mistakes it prevents you from finding the root cause," advising to treat even a single individual pressing a button as a systemic/onboarding/design failure. ([source](https://www.youtube.com/watch?v=9JYVOUKNQ3A))

### `PROG-129` — incident_postmortems (`PRIMARY`)
- **DON'T:** Do not return straight to business as usual after fixing a production outage, and do not enter a post-mortem without preparing a written definition of failure and an initial timeline.
- **WHEN:** Following resolution of a production software incident and prior to convening a post-mortem review.
- **WHY:** Skipping analysis guarantees repeat failures by keeping the team reactive, while running a post-mortem without an initial failure definition and baseline timeline prevents efficient alignment on what actually broke.
- **PROOF:** Speaker in "How to run a Post-Mortem meeting, step-by-step (Part 1)": argues that merely fixing the incident leaves the team reactive instead of preventing future problems, and specifies two mandatory preparation steps before the meeting: "write up a definition of failure and create a first timeline of the failure." ([source](https://www.youtube.com/watch?v=9JYVOUKNQ3A))

### `PROG-130` — incident_postmortems (`PRIMARY`)
- **DON'T:** Do not jump into dissecting an outage timeline in a post-mortem without first explicitly setting psychological safety and factual-language ground rules with the group.
- **WHEN:** Opening a post-mortem meeting, especially with participants new to blameless incident reviews.
- **WHY:** Without explicit upfront framing around non-punishment, precise factual phrasing, and generous interpretation, participants fear humiliation or retribution and withhold critical details about decisions and mistakes.
- **PROOF:** Speaker in "How to run a Post-Mortem meeting, step-by-step (Part 2)": recommends "set the tone first" by instructing the group to be "very precise and careful with their words to be very factual," reading aloud that "we will not focus on the people we will work with the assumption that nobody has ill intent and we try to assume the most generous interpretation" before reviewing the failure definition and timeline. ([source](https://www.youtube.com/watch?v=9JYVOUKNQ3A))

### `PROG-131` — incident_timeline_analysis (`PRIMARY`)
- **DON'T:** Do not start an incident timeline rigidly at the moment the alert fired without leaving space to the left to map earlier commits, deploys, and decisions.
- **WHEN:** Building and reviewing a post-mortem incident timeline from cloud alert through fix deployment.
- **WHY:** Anchoring the timeline at the alert hides the upstream causal window between the originating commit/decision and when symptoms were first detected, truncating root-cause investigation.
- **PROOF:** Speaker in "How to run a Post-Mortem meeting, step-by-step (Part 2)": notes the reported cloud alert sits "in the Middle" of the timeline and instructs: "leave some room on the left so that you can fill in the cause as a team," tracing back before the deploy to the earlier commit or developer decision. ([source](https://www.youtube.com/watch?v=9JYVOUKNQ3A))

### `PROG-132` — input-validation (`PRIMARY`)
- **DON'T:** NEVER validate email addresses by asserting that the string contains exactly one '@' character.
- **WHEN:** When implementing email-field validation logic for user-supplied email addresses.
- **WHY:** Real-world valid email addresses can contain multiple '@' characters; enforcing count('@') == 1 breaks on valid addresses containing extra '@' characters and falsely rejects them.
- **PROOF:** kdeldycke/awesome-falsehood documents 'valid email address exactly has one @ character' as a programmer falsehood, noting that valid email addresses can contain multiple '@' characters. ([source](https://github.com/kdeldycke/awesome-falsehood))

### `PROG-133` — memory-management (`PRIMARY`)
- **DON'T:** DO NOT rely on 4KB OS virtual-memory page swapping to handle working-set RAM overflow in web-application datastores.
- **WHEN:** Random-access, in-memory-oriented web datastores whose working set exceeds physical node RAM under live query traffic.
- **WHY:** 4KB OS VM pages are far coarser than individual web objects/keys: reading or updating one hot item faults an entire 4KB page containing cold keys and triggers random disk I/O thrashing, collapsing datastore throughput rather than degrading gracefully.
- **PROOF:** Foursquare MongoDB RAM-exhaustion outage discussion (`jasonwatkinspdx`, HN #1769761), noting the outage validates Redis's VM position against 4KB OS page swapping for web storage. ([source](https://news.ycombinator.com/item?id=1769761))

### `PROG-134` — microservices (`PRIMARY`)
- **DON'T:** NEVER adopt a microservices architecture to bypass organizational communication silos or team misalignment.
- **WHEN:** When a large organization (e.g., ~100 developers) suffers from misaligned priorities and poor inter-team communication inside a monolith.
- **WHY:** Splitting into microservices lets siloed teams avoid communicating before release, masking a visible pre-shipping ("compile-time") bottleneck until production, where newly introduced network boundaries, payload parsing errors, and cross-service latency turn unresolved team misalignment into live runtime failures.
- **PROOF:** Microservices shift your organizational dysfunction from a compile time problem to a run time problem... it allows them to ignore the organisational dysfunction... once the software is running in production, good communication becomes just as important... increase latency of your through-put... increase the number of "network interfaces" in your code where there could be potential run-time errors of parsing. ([source](https://softwareengineering.stackexchange.com/a/339253))

### `PROG-135` — microservices (`PRIMARY`)
- **DON'T:** DO NOT extract a shared DTO library across microservices before validating the abstraction across at least three independent consumers.
- **WHEN:** When multiple microservices exchange JSON DTOs over a message broker and fields are still evolving.
- **WHY:** Building reusable components costs 3x the effort of single-use code, and sharing a DTO library forces lockstep dependency updates across all consumers whenever fields are added—negating JSON's ability to let unconcerned consumers ignore new unmapped attributes.
- **PROOF:** Do not share these DTOs among the applications in any kind of library... Using JSON as content-type you have the flexibility to create and send new attributes without breaks the code of the services that don't map these new fields on his actual versions of DTO... There are two "Rules of Three" in reuse: (a) It is three times as difficult to build reusable components as single use components, and (b) a reusable component should be tried out in three different applications ([source](https://softwareengineering.stackexchange.com/a/366237))

### `PROG-136` — microservices (`PRIMARY`)
- **DON'T:** NEVER share a single unified domain model (such as a shared User entity/DTO) across separate microservices.
- **WHEN:** When two distinct microservices (e.g., Authentication and User Management) both reference the same real-world domain concept across API boundaries.
- **WHY:** Sharing the domain model couples both services' internal representations and evolution, forcing teams to coordinate schema changes across boundaries and blocking independent programming language or stack choices per service.
- **PROOF:** If you share the model you are coupling microservices and lose one of the greatest advantages in which each team can develop its microservice without restrictions and the need of knowing how evolve others microservices. Remember that you can even use different languages in each one, this would be difficult if you start to couple microservices. ([source](https://softwareengineering.stackexchange.com/a/290953))

### `PROG-137` — network-infrastructure (`PRIMARY`)
- **DON'T:** DO NOT host critical internet-facing services in a single colocation facility without an independent out-of-band access route or pre-arranged alternate DDoS-mitigation path.
- **WHEN:** Self-hosted or colocated production infrastructure exposed to volumetric DDoS attacks on shared colocation transit.
- **WHY:** To protect their broader network during a DDoS attack, colocation providers routinely BGP null-route the target's IP space and often refuse or lack mechanisms for per-source exceptions over alternate paths—severing both user traffic and operators' access to manage or migrate servers in place.
- **PROOF:** SourceHut network outage post-mortem (HN #39056902), where their original colocation host BGP null-routed their IP space during a DDoS attack and could not grant selective source access over an alternate path. ([source](https://news.ycombinator.com/item?id=39056902))

### `PROG-138` — network_ops_runbooks (`PRIMARY`)
- **DON'T:** Do not run an unreviewed global find-and-replace on a router upgrade Method of Procedure (MOP) and send it straight to the execution team.
- **WHEN:** Patching command syntax bugs (such as extra arguments) in a production runbook targeting primary backhaul routers that carry all live traffic.
- **WHY:** A blind find-and-replace across a multi-step CLI procedure can silently corrupt unrelated steps or convert benign commands into service-impacting changes on primary routers with zero path redundancy.
- **PROOF:** Ask HN thread "What huge mistake did you make early in your career?" (id=27548204), comment by [raman325] on taking down all Philadelphia cellular data traffic for 2 hours during an LTE backhaul upgrade. ([source](https://news.ycombinator.com/item?id=27548204))

### `PROG-139` — operational_governance (`PRIMARY`)
- **DON'T:** DO NOT ship an automated production command-interception tool that lacks native change-management features.
- **WHEN:** Operations teams deploying an automated CLI wrapper as a centralized change-control layer over production infrastructure.
- **WHY:** Enterprises still require formal change-management governance; shipping automated command execution without change-management features forces adopting teams to build and maintain a separate change-management system around the tool.
- **PROOF:** HN Launch feedback on Runops (YC W21) by 0xbadcafebee noting adopters would have to build a change-management system around Runops. ([source](https://news.ycombinator.com/item?id=26385434))

### `PROG-140` — operational_safety_and_tooling (`PRIMARY`)
- **DON'T:** DO NOT allow production cloud shells to look visually identical to development terminal windows.
- **WHEN:** Engineering and operations workflows where personnel switch between dev and non-dev/production shells across work interruptions.
- **WHY:** Without unmistakable visual cues indicating a non-dev environment, an operator who steps away (e.g., for coffee) and returns can misidentify the terminal window and accidentally execute commands directly in production.
- **PROOF:** HN Launch operational safety critique on Runops (YC W21) by tyingq highlighting coffee-break window-confusion risk. ([source](https://news.ycombinator.com/item?id=26385434))

### `PROG-141` — outage_recovery_routing (`PRIMARY`)
- **DON'T:** Do not configure outage/maintenance redirects on the root URL ('/') independently of application subpath recovery without verifying and clearing the root route upon restoration.
- **WHEN:** Restoring a web application after a downtime incident during which a maintenance redirect to an error page was placed on the canonical root URL.
- **WHY:** Application routes like '/news' can come back online and serve live requests while the root URL ('/') continues redirecting visitors to 'Sorry for the downtime', leaving the site effectively broken for default entry traffic.
- **PROOF:** Comment by [nmc] in HN thread 'Ask PG: Postmortem of the outage?' observing https://news.ycombinator.com/news serving live traffic while https://news.ycombinator.com still redirected to the downtime message. ([source](https://news.ycombinator.com/item?id=7015133))

### `PROG-143` — platform_dependency_risk (`PRIMARY`)
- **DON'T:** DO NOT concentrate all core digital dependencies (email, calendar, contacts, cloud storage, and DRM media) under a single large provider's consumer account.
- **WHEN:** Using consumer cloud ecosystems governed by private Terms of Service, particularly when routing traffic through VPNs or foreign IPs that can trigger automated compliance flags.
- **WHY:** Private providers operate under civil contract law rather than judicial due process: they owe no formal charges or explanation upon suspected breach, locking out all bundled services simultaneously and forcing you to hire a lawyer or sue merely to learn the allegation or reclaim data.
- **PROOF:** HN thread (id=17627093) documenting an unexplained Microsoft account suspension following AWS Ohio VPN usage from Turkey, with commenters detailing civil-contract limits on user recourse and multi-vendor separation (custom-domain email, separate storage, DRM-free media). ([source](https://news.ycombinator.com/item?id=17627093))

### `PROG-144` — postmortem_automated_regression_guards (`PRIMARY`)
- **DON'T:** Do not leave concrete engineering outage lessons solely in written post-mortem documents when they can be encoded as automated scripts or unit tests.
- **WHEN:** Conducting DevOps/SRE or software outage post-mortems triggered by concrete, repeatable edge cases (such as malformed file-parsing errors crashing a server).
- **WHY:** Passive written summaries fail to reliably change future behavior as teams evolve, whereas small, concrete failure guards encoded into scripts and unit tests permanently enforce institutional knowledge automatically.
- **PROOF:** Comment by [thu2111] in HN thread 'Ask HN: How does your company keep track of lessons learned?'. ([source](https://news.ycombinator.com/item?id=22297780))

### `PROG-145` — release_engineering (`PRIMARY`)
- **DON'T:** Do NOT cherry-pick fixes for regressions predating the immediate prior minor release (`2.6.x` for `2.7.0`) or non-critical tweaks to recent features onto a PyTorch minor release branch under standard cherry-pick rules.
- **WHEN:** Nominating regression or feature-fix cherry-picks onto a finalized PyTorch minor release branch (`release/2.7`) during Phase 1.
- **WHY:** Standard cherry-pick criteria deliberately scope regression and feature fixes to the immediate prior minor release to bound change surface; broadening scope introduces late churn without protecting the immediate upgrade path.
- **PROOF:** PyTorch [v.2.7.0] Release Tracker (pytorch/pytorch#149044, release managers @atalman, @malfet, @ZainRizvi) restricts Criterion 1 to regressions against the most recent minor release (`2.6.x`) and Criterion 3 to critical fixes to new features introduced in `2.6.x`. ([source](https://github.com/pytorch/pytorch/issues/149044))

### `PROG-146` — release_engineering (`PRIMARY`)
- **DON'T:** Do NOT cherry-pick minor memory-usage optimizations or small leaks onto a cut PyTorch release branch under the critical-fix exception without Special Dispensation.
- **WHEN:** Evaluating whether a memory fix qualifies for Phase 1 cherry-pick onto `release/2.9` ahead of Release Candidate testing.
- **WHY:** Minor memory-usage refactors fall outside the "(large) memory leaks" threshold and introduce unnecessary code churn and potential new regressions into frozen release candidates.
- **PROOF:** PyTorch [v.2.9.0] Release Tracker (pytorch/pytorch#162497) explicitly limits the Criterion 2 memory exception to "(large) memory leaks" alongside silent correctness, backwards compatibility, crashes, and deadlocks. ([source](https://github.com/pytorch/pytorch/issues/162497))

### `PROG-147` — remediation_tracking (`PRIMARY`)
- **DON'T:** Do not try to execute all post-mortem improvement ideas at once or leave chosen follow-up actions without an assigned owner and a deadline set during the meeting.
- **WHEN:** Selecting and assigning remediation follow-ups at the end of a post-mortem meeting.
- **WHY:** Committing to an unprioritized backlog of ~10 ideas dilutes execution capacity so nothing ships, and any remediation item left without a named owner and concrete deadline set in the meeting is routinely abandoned.
- **PROOF:** Speaker in "How to run a Post-Mortem meeting, step-by-step (Part 3)": warns "if you have 10 IDs you're not going to do them all you probably won't have time for them" so the team must discuss/vote on which has merit, and concludes "an action will only happen if it's concrete enough it has an owner and a deadline set it at that time." ([source](https://www.youtube.com/watch?v=9JYVOUKNQ3A))

### `PROG-148` — sharded-databases (`PRIMARY`)
- **DON'T:** DO NOT operate a memory-bound sharded datastore without capacity-exhaustion alerts calibrated well ahead of the full shard data-migration duration.
- **WHEN:** Growing stateful workloads sized to keep active data in physical RAM across a small shard count (e.g., 2 cloud nodes) where adding capacity requires network data migration.
- **WHY:** Adding a new shard and rebalancing data over the network takes many hours (12+ hours in Foursquare's case); if memory exhaustion is not detected days or at least >12 hours before hitting 100% RAM, existing nodes saturate and crash/stall before data migration can relieve them.
- **PROOF:** Foursquare MongoDB outage postmortem (HN #1769761), where 2 cloud instances exhausted RAM and migrating data to a newly added 3rd shard required ~12 hours, causing prolonged production downtime. ([source](https://news.ycombinator.com/item?id=1769761))

### `PROG-149` — sharded-databases (`PRIMARY`)
- **DON'T:** DO NOT rely on naive consistent hashing alone to distribute sharded storage data without capacity-aware placement or topology (rack) awareness.
- **WHEN:** Stateful distributed clusters where individual shards can reach physical RAM or disk capacity limits under growth or skew.
- **WHY:** Naive consistent hashing assigns keys purely by hash-ring position without tracking node utilization or failure domains, so it cannot gracefully throttle, divert writes, or rebalance away from a shard hitting physical capacity before the node fails.
- **PROOF:** Analysis of Foursquare's MongoDB capacity exhaustion outage (`jasonwatkinspdx`, HN #1769761), contrasting naive consistent hashing with capacity-aware distribution algorithms (Weil et al., SC'06 / CRUSH, `weil-sc06.pdf`). ([source](https://news.ycombinator.com/item?id=1769761))

### `PROG-150` — bash_ls_find_loop_splitting (`PRIMARY`)
- **DON'T:** NEVER iterate over filenames using for f in $(ls ...), for f in $(find ...), or array=($(find ...))
- **WHEN:** When looping over or capturing arbitrary file paths in Bash or POSIX shells
- **WHY:** Command substitution strips trailing newlines and subjects output to IFS word splitting and pathname globbing, splitting spaces into separate iterations and expanding *, while ls can mangle non-printable characters to '?' and omit filenames or emit leading hyphens parsed as options; double-quoting "$(ls ...)" fails by merging all paths into one word.
- **PROOF:** Wooledge BashPitfalls ("for f in $(ls *.mp3)"): filename "01 - Don't Eat the Yellow Snow.mp3" splits into separate loop words 01, -, Don't, Eat ([source](https://mywiki.wooledge.org/BashPitfalls))

### `PROG-151` — bash_unquoted_expansion_splitting (`PRIMARY`)
- **DON'T:** NEVER leave variable or command-substitution expansions unquoted in command arguments such as cp $file $target or cd $(dirname "$f")
- **WHEN:** Whenever passing filenames or strings through parameter expansion or $(...) in Bash or POSIX shells
- **WHY:** Unquoted expansions undergo IFS word splitting and pathname expansion (globbing on *, ?, and [), breaking paths with spaces into nonexistent separate arguments and expanding wildcards into matching filenames; inside "$(dirname -- "$f")", $(...) creates a separate quoting nesting level so inner and outer double quotes do not collide.
- **PROOF:** Wooledge BashPitfalls ("cp $file $target" & "cd $(dirname \"$f\")"): cp 01 - Don't Eat the Yellow Snow.mp3 /mnt/usb fails with cp: cannot stat '01': No such file or directory ([source](https://mywiki.wooledge.org/BashPitfalls))

### `PROG-152` — bash_leading_dash_filename_option (`PRIMARY`)
- **DON'T:** NEVER pass unprefixed filenames or bare globs like *.mp3 or "$file" to commands without -- or a ./ directory prefix
- **WHEN:** When expanding globs or passing filenames from variables in directories that may contain files starting with '-'
- **WHY:** In most locales '-' sorts before letters, so expanded globs like *.mp3 place '-foo.mp3' first where commands interpret the leading '-' as a CLI flag; even '--' fails on utilities with custom or non-POSIX option parsers (such as echo), whereas prefixing './' (./*.mp3 or "./$i") prevents option parsing reliably.
- **PROOF:** Wooledge BashPitfalls ("Filenames with leading dashes"): glob *.mp3 expands '-foo.mp3' first due to locale collation, causing cp to parse it as a command-line option ([source](https://mywiki.wooledge.org/BashPitfalls))

### `PROG-153` — bash_unquoted_posix_test_operand (`PRIMARY`)
- **DON'T:** NEVER leave variable expansions unquoted inside POSIX [ ... ] test brackets such as [ $foo = "bar" ]
- **WHEN:** When comparing variables using POSIX [ or test in shell scripts where variables may be unset, empty, or contain spaces
- **WHY:** An unset or empty unquoted variable disappears completely, reducing the command to [ = "bar" ] and throwing "unary operator expected" because '=' is a binary operator; internal whitespace splits the value into multiple words, causing a syntax error in [.
- **PROOF:** Wooledge BashPitfalls ("[ $foo = \"bar\" ]"): blank $foo produces [ = "bar" ] failing with "unary operator expected" ([source](https://mywiki.wooledge.org/BashPitfalls))

### `PROG-154` — bash_double_bracket_rhs_globbing (`PRIMARY`)
- **DON'T:** NEVER leave a right-hand-side variable unquoted in Bash/Ksh [[ $foo == $match ]] equality checks when literal matching is intended
- **WHEN:** When comparing a variable against another variable or string containing *, ?, or [...] inside [[ ... ]]
- **WHY:** Although [[ ]] suppresses word splitting and pathname expansion on the left-hand side, the '=' and '==' operators perform pattern matching against an unquoted right-hand side, so match=b*r matches strings like "bar" instead of only the literal text "b*r".
- **PROOF:** Wooledge BashPitfalls ("[ $foo = \"bar\" ]"): match=b*r with unquoted [[ $foo == $match ]] matches against the glob pattern b*r rather than literal b*r ([source](https://mywiki.wooledge.org/BashPitfalls))

### `PROG-155` — bash_posix_test_compound_operators (`PRIMARY`)
- **DON'T:** NEVER place &&, ||, -a, -o, or grouping parentheses inside POSIX [ ... ] test brackets
- **WHEN:** When writing compound conditional expressions in POSIX sh or Bash [ ... ] test commands
- **WHY:** The shell parser breaks on && and || before [ sees its arguments, creating malformed commands missing ']'; meanwhile -a, -o, and ( ) are obsolescent POSIX-2008 XSI extensions, and POSIX leaves test/[ behavior with more than 4 arguments unspecified, making multi-condition [ expressions non-portable and ambiguous.
- **PROOF:** Wooledge BashPitfalls ("[ \"$foo\" = bar && \"$bar\" = foo ]"): POSIX-2008 marks -a, -o, and ( ) obsolescent and leaves [ with >4 arguments unspecified ([source](https://mywiki.wooledge.org/BashPitfalls))

### `PROG-156` — bash_bracket_numeric_comparison (`PRIMARY`)
- **DON'T:** NEVER use > or < inside [[ ... ]] or [ ... ] to perform integer comparisons
- **WHEN:** When comparing numeric variables in Bash/Ksh [[ ... ]] or POSIX [ ... ] conditional expressions
- **WHY:** Inside [[ ... ]], '>' performs a locale-dependent lexicographical string comparison rather than integer ordering; inside [ ... ], '>' is parsed as an output redirection operator, silently creating an empty file named after the right-hand operand (e.g., '7') while succeeding whenever the left-hand variable is non-empty.
- **PROOF:** Wooledge BashPitfalls ("[[ $foo > 7 ]]"): [ $foo > 7 ] creates a file named 7 via stdout redirection and succeeds whenever $foo is non-empty ([source](https://mywiki.wooledge.org/BashPitfalls))

### `PROG-158` — bash_pipeline_subshell_state_loss (`PRIMARY`)
- **DON'T:** NEVER rely on variable assignments or counter updates inside a piped while loop surviving after the pipeline completes
- **WHEN:** When piping command output into while read (e.g. grep foo bar | while read -r; do ((count++)); done) in portable shell or Bash without lastpipe
- **WHY:** Each command in a pipeline executes in a separate subshell process (and POSIX leaves whether the last command runs in a subshell unspecified, while Bash only avoids a subshell on >= 4.2 with shopt -s lastpipe), so variable mutations occur in a forked child and are silently lost when the subshell exits.
- **PROOF:** Wooledge BashPitfalls ("grep foo bar | while read -r; do ((count++)); done"): increments to count vanish outside the loop due to pipeline subshell execution ([source](https://mywiki.wooledge.org/BashPitfalls))

### `PROG-159` — bash_if_bracket_as_syntax (`PRIMARY`)
- **DON'T:** NEVER treat [ or [[ as C-style if-statement parentheses around commands, literals, or unspaced expressions such as if [grep ...] or [bar="$foo"]
- **WHEN:** When writing conditional branches in Bash or POSIX shell scripts
- **WHY:** In shell syntax, 'if' executes any command and checks its exit status while '[' is a standalone command requiring whitespace between every argument and a trailing ']'; writing 'if [ false ]' tests whether the literal string "false" is non-empty (always true), '[bar="$foo"]' tries to execute a command literally named '[bar=...', and 'if [grep ...]' fails to run grep.
- **PROOF:** Wooledge BashPitfalls ("if [grep foo myfile]" & "if [bar=\"$foo\"]"): if [ false ] and if test false always print "HELP" because "false" is non-empty ([source](https://mywiki.wooledge.org/BashPitfalls))

### `PROG-160` — bash_read_dollar_indirection (`PRIMARY`)
- **DON'T:** NEVER prefix the target variable name with a $ sign when invoking read (e.g. read $foo)
- **WHEN:** When reading a line from standard input into a shell variable using the read builtin
- **WHY:** The shell expands $foo before invoking read, so read receives the current value of foo as the destination variable name(s) and writes input into whatever variable(s) $foo names (or fails/assigns to REPLY if empty) rather than storing input in foo.
- **PROOF:** Wooledge BashPitfalls ("read $foo"): read $foo writes input into the variable(s) named by $foo's expansion instead of into foo ([source](https://mywiki.wooledge.org/BashPitfalls))

### `PROG-161` — bash_inplace_pipeline_truncation (`PRIMARY`)
- **DON'T:** NEVER redirect a pipeline's output back to its own input file (e.g. cat file | sed ... > file) or rely on sponge without crash-safe atomic staging
- **WHEN:** When modifying a file in place from a shell pipeline or command stream
- **WHY:** The shell opens and truncates the '>' target file to 0 bytes before the upstream reader finishes (or ever starts), clobbering the file to 0 bytes or OS pipe-buffer size, or growing it until disk/ulimit exhaustion; even sponge buffers everything in memory before reopening the file without a backup copy on disk, causing data loss on a crash (and tmpfile + mv requires sync before mv for power-loss safety).
- **PROOF:** Wooledge BashPitfalls ("cat file | sed s/foo/bar/ > file"): truncates target to 0 bytes or pipe-buffer size, or fills disk; sponge loses data on crash before write completes ([source](https://mywiki.wooledge.org/BashPitfalls))

### `PROG-162` — bash_echo_untrusted_string (`PRIMARY`)
- **DON'T:** NEVER use echo to print arbitrary or unquoted variables (e.g. echo $foo or echo "$foo")
- **WHEN:** When printing variable contents that may contain spaces, globs, or leading hyphens such as -n
- **WHY:** Unquoted $foo undergoes IFS word splitting and pathname globbing (expanding tokens like *.zip into matching filenames), and even double-quoted echo "$foo" treats values like -n as command-line options instead of literal text; only printf '%s\n' "$foo" prints arbitrary strings safely.
- **PROOF:** Wooledge BashPitfalls ("echo $foo"): var="*.zip" expands to "freenfss.zip lw35nfss.zip" unquoted, and echo treats "-n" in "$foo" as an option ([source](https://mywiki.wooledge.org/BashPitfalls))

### `PROG-163` — bash_echo_heredoc_stdin (`PRIMARY`)
- **DON'T:** NEVER redirect a here-document (<<EOF) into echo expecting it to print the block
- **WHEN:** When embedding multi-line text blocks in a shell script to print or output
- **WHY:** Here-documents redirect their body lines to the command's standard input, whereas echo ignores standard input completely and only prints command-line arguments, silently discarding the entire text block.
- **PROOF:** Wooledge BashPitfalls ("echo <<EOF"): echo <<EOF ... EOF silently discards the redirected lines because echo does not read stdin ([source](https://mywiki.wooledge.org/BashPitfalls))

### `PROG-164` — openbsd_su_omitted_username_c (`PRIMARY`)
- **DON'T:** NEVER omit the target username before -c when passing a shell command to su (e.g. su -c 'cmd')
- **WHEN:** When running commands via su across BSD and Unix-like operating systems
- **WHY:** Although su defaults to root when invoked without a username, platforms such as OpenBSD reserve su's own -c flag to specify a login class rather than forwarding -c to the target shell, causing su -c '...' to fail or misinterpret the command string as a login class.
- **PROOF:** Wooledge BashPitfalls ("su -c 'some command'"): on OpenBSD, $ su -c 'echo hello' fails with "su: only the superuser may specify a login class" ([source](https://mywiki.wooledge.org/BashPitfalls))

### `PROG-165` — bash_unchecked_cd_and_cdpath (`PRIMARY`)
- **DON'T:** NEVER sequence commands after cd with a semicolon (cd /foo; bar) or run relative cd without guarding CDPATH and subshell scope
- **WHEN:** When changing directories before executing destructive or path-sensitive commands or inside directory-traversal loops
- **WHY:** If cd fails due to a missing path or permissions, a semicolon unconditionally executes subsequent commands such as rm -f * inside the original directory, while an inherited CDPATH can hijack relative cd destinations and unisolated cd mutates the parent shell's cwd across loop iterations.
- **PROOF:** Wooledge BashPitfalls ("cd /foo; bar"): failed cd followed by rm -f * deletes files in the wrong directory; recommends (CDPATH= cd -P -- "$subdir" || exit; ...) ([source](https://mywiki.wooledge.org/BashPitfalls))

### `PROG-166` — bash_posix_bracket_equality (`PRIMARY`)
- **DON'T:** NEVER use the == operator inside single-bracket [ ... ] test commands in shell scripts.
- **WHEN:** When writing portable POSIX shell scripts or scripts that may run under non-Bash /bin/sh interpreters.
- **WHY:** POSIX [ only defines = for string equality and rejects == as an invalid operator; Bash silently accepts == inside [ as a non-standard extension, masking the portability bug until the script runs under a strict POSIX shell.
- **PROOF:** BashPitfalls: `[ bar == "$foo" ]` is accepted as a Bash extension in Bash, leading programmers to mistake it for valid POSIX `[` syntax instead of `[ bar = "$foo" ]` or `[[ bar == $foo ]]`. ([source](https://mywiki.wooledge.org/BashPitfalls))

### `PROG-167` — bash_and_or_ternary_emulation (`PRIMARY`)
- **DON'T:** NEVER emulate if-then-else using cmd1 && cmd2 || cmd3 when cmd2 can return a non-zero exit status.
- **WHEN:** Whenever branching on cmd1 in Bash or Bourne shell and the success-branch cmd2 can evaluate to false or fail.
- **WHY:** The || operator evaluates the exit status of cmd2, not cmd1; if cmd1 succeeds and cmd2 returns non-zero, the shell falls through and executes cmd3 as well, running both branches.
- **PROOF:** BashPitfalls: `i=0; true && ((i++)) || ((i--))` prints `0` because C-style post-increment `((i++))` evaluates to 0 (exit status 1), triggering `((i--))`; likewise `true && { echo true; false; } || { echo false; true; }` prints both lines. ([source](https://mywiki.wooledge.org/BashPitfalls))

### `PROG-168` — bash_interactive_history_expansion (`PRIMARY`)
- **DON'T:** NEVER leave exclamation marks unescaped or rely on backslash-escaping \! inside double quotes in interactive Bash.
- **WHEN:** When running interactive Bash shells with default histexpand enabled, especially prior to Bash 4.3 or before parens/quotes.
- **WHY:** Interactive Bash enables csh-style history expansion on ! even inside double quotes, causing event-not-found errors or unintended substitutions, while backslash-escaping as \! inside double quotes preserves a literal backslash in the string.
- **PROOF:** BashPitfalls: `echo "Hello World!"` throws `bash: !": event not found` prior to Bash 4.3, `echo "hi\!"` outputs `hi\!`, and even in Bash 4.3+ `echo "Hello, World!(and the rest of the Universe)"` and `echo "foo!'bar'"` trigger history expansion unless `set +H` is set. ([source](https://mywiki.wooledge.org/BashPitfalls))

### `PROG-169` — bash_unquoted_positional_params_loop (`PRIMARY`)
- **DON'T:** NEVER iterate over positional parameters with for arg in $* or unquoted for arg in $@.
- **WHEN:** When looping over script or function positional arguments that may contain whitespace or multiple words.
- **WHY:** Unquoted $* and $@ expand to a flat list of words subjected to word splitting, breaking single arguments containing spaces into multiple loop iterations instead of preserving each parameter boundary.
- **PROOF:** BashPitfalls: `for x in $*` invoked via `./myscript 'arg 1' arg2 arg3` splits `'arg 1'` into two iterations (`parameter: 'arg'` and `parameter: '1'`), whereas `for x in "$@"` or bare `for x` preserves `'arg 1'`. ([source](https://mywiki.wooledge.org/BashPitfalls))

### `PROG-170` — bash_quoted_tilde_expansion (`PRIMARY`)
- **DON'T:** NEVER place quotes around or immediately before the tilde in ~/path expressions.
- **WHEN:** When constructing home-directory paths containing spaces or variable arguments in shell commands.
- **WHY:** Tilde expansion only fires when ~ is completely unquoted; quoting the whole path or writing ~"/dir" suppresses expansion and passes a literal tilde character instead of expanding to the user's home directory.
- **PROOF:** BashPitfalls: when `$HOME` is `/home/my photos`, both `"~/dir with spaces"` and `~"/dir with spaces"` remain literal `~/dir with spaces`, whereas `~/"dir with spaces"` or `"$HOME/dir with spaces"` expand properly. ([source](https://mywiki.wooledge.org/BashPitfalls))

### `PROG-171` — bash_local_command_sub_masking (`PRIMARY`)
- **DON'T:** NEVER combine local, export, or readonly with a command substitution on the same line when checking $?.
- **WHEN:** When capturing a command's output into a local, exported, or readonly variable and inspecting its exit status or running across shells.
- **WHY:** Declaration builtins like local execute as commands whose own zero exit status overwrites $?, masking command substitution failures, and non-Bash shells parse the unquoted RHS as regular arguments subject to word splitting rather than an assignment.
- **PROOF:** BashPitfalls: `local var=$(cmd)` masks `cmd`'s exit status `$?` with `local`'s status and undergoes word splitting in shells that do not treat `local` as a special assignment context; safe form requires `local var; var=$(cmd); rc=$?`. ([source](https://mywiki.wooledge.org/BashPitfalls))

### `PROG-172` — bash_export_tilde_and_root_double_slash (`PRIMARY`)
- **DON'T:** NEVER rely on tilde expansion inside export/local arguments or concatenate $HOME/path without stripping a trailing slash.
- **WHEN:** When exporting or declaring paths relative to home in portable scripts or when $HOME may equal /.
- **WHY:** Tilde expansion is only guaranteed at word start or directly after = in a pure assignment, so export foo=~/bar fails to expand in non-Bash shells, and naive $HOME/bar yields //bar when $HOME is /, triggering special POSIX double-slash path semantics on some systems.
- **PROOF:** BashPitfalls: `export foo=~/bar` fails tilde expansion in some shells because `export` is not always treated as an assignment, and `"$HOME/bar"` produces `//bar` when `$HOME` is `/` (common for root), requiring `export foo="${HOME%/}/bar"`. ([source](https://mywiki.wooledge.org/BashPitfalls))

### `PROG-173` — bash_tr_unquoted_brackets_locale (`PRIMARY`)
- **DON'T:** NEVER pass unquoted [A-Z] [a-z] ranges to tr without setting LC_COLLATE=C or using POSIX character classes.
- **WHEN:** When performing ASCII case conversion with tr in arbitrary working directories or non-C locales.
- **WHY:** Unquoted [A-Z] and [a-z] act as shell globs that silently expand to any single-letter filenames in the current directory, literal brackets tell tr to map [ to [ and ] to ], and non-C locales reorder collation so z falls mid-alphabet and corrupts range mapping.
- **PROOF:** BashPitfalls: `tr [A-Z] [a-z]` breaks whenever single-letter files exist in CWD, translates `[` and `]` needlessly, and mis-maps characters in locales where `z` is in the middle of the alphabet, requiring `LC_COLLATE=C tr A-Z a-z` or `tr '[:upper:]' '[:lower:]'`. ([source](https://mywiki.wooledge.org/BashPitfalls))

### `PROG-174` — bash_ps_grep_process_matching (`PRIMARY`)
- **DON'T:** NEVER identify or kill processes using ps ax | grep <name> or unanchored pgrep/pkill substring matches.
- **WHEN:** When programmatically discovering PIDs or terminating running daemons/services in shell pipelines.
- **WHY:** ps ax | grep <name> races with the grep process itself appearing in the process table, process names can be spoofed or differ (e.g., firefox-bin), and substring matching in pgrep/pkill ssh also matches and kills unrelated processes like sshd.
- **PROOF:** BashPitfalls: `ps ax | grep gedit` spuriously returns `32118 pts/0 R+ 0:00 grep gedit` depending on a race condition, `firefox` runs as `firefox-bin`, and `pgrep/pkill ssh` matches `sshd` processes. ([source](https://mywiki.wooledge.org/BashPitfalls))

### `PROG-176` — bash_brace_expansion_variable_order (`PRIMARY`)
- **DON'T:** NEVER put shell variables inside numeric brace expansions such as {1..$n}.
- **WHEN:** When generating integer iteration sequences whose upper or lower bound is only known at runtime in Bash.
- **WHY:** The Bash parser runs brace expansion before parameter expansion, so {1..$n} sees the literal non-numeric string $n and refuses to expand into a sequence; additionally, brace expansion pre-allocates every expanded element in memory.
- **PROOF:** BashPitfalls: `for i in {1..$n}` fails to expand because BashParser performs BraceExpansion prior to parameter substitution, requiring C-style arithmetic loops `for ((i=1; i<=n; i++))`. ([source](https://mywiki.wooledge.org/BashPitfalls))

### `PROG-177` — bash_double_bracket_quoted_regex (`PRIMARY`)
- **DON'T:** NEVER quote the right-hand side pattern of =~ or glob patterns on = inside [[ ... ]] conditionals.
- **WHEN:** When matching strings against regular expressions with =~ or wildcard globs with = inside Bash [[ ... ]].
- **WHY:** Quoting any part of the right-hand side of =~ forces Bash to perform literal substring comparison instead of regex matching (and quoting ="*.glob" forces literal equality), while inline unquoted regexes break across Bash versions unless stored in a variable.
- **PROOF:** BashPitfalls: `[[ $foo =~ 'some RE' ]]` and `[[ $foo = "*.glob" ]]` treat the patterns as literal strings rather than regex or glob patterns; storing `re='some RE'` and running `[[ $foo =~ $re ]]` also avoids cross-version `=~` differences in Bash. ([source](https://mywiki.wooledge.org/BashPitfalls))

### `PROG-178` — bash_single_bracket_unquoted_expansion (`PRIMARY`)
- **DON'T:** NEVER leave variable or command substitutions unquoted inside single-bracket [ -n $foo ] or [ -z $foo ] tests.
- **WHEN:** When testing string emptiness or non-emptiness with the POSIX [ command on variables that may be empty or multi-word.
- **WHY:** Unlike [[ ... ]], the [ builtin is a normal command subject to word splitting and glob expansion, so an unquoted $foo expands to 0 words when empty or multiple words when containing spaces, violating ['s strict argument count and breaking test syntax or inverting results.
- **PROOF:** BashPitfalls: `[ -n $foo ]` and `[ -z $foo ]` fail whenever `$foo` expands to 0 words, 42 words, or any word count other than 1, requiring `"$foo"` quoting or `[[ -n $foo ]]`. ([source](https://mywiki.wooledge.org/BashPitfalls))

### `PROG-179` — bash_broken_symlink_existence_check (`PRIMARY`)
- **DON'T:** NEVER rely solely on [ -e "$path" ] or [[ -e "$path" ]] to test whether a filesystem entry or symlink exists.
- **WHEN:** When checking path existence in directories that may contain dangling/broken symlinks or symlinks into unreadable directories.
- **WHY:** The -e test operator follows symlinks via stat rather than lstat, so when a symlink target is missing or resides in an inaccessible directory, -e returns exit status 1 (does not exist) even though the symlink entry itself exists on disk.
- **PROOF:** BashPitfalls: `[[ -e "$broken_symlink" ]]` returns 1 even though `$broken_symlink` exists because `test` follows symlinks; detecting both regular entries and broken symlinks requires `[[ -e "$broken_symlink" || -L "$broken_symlink" ]]`. ([source](https://mywiki.wooledge.org/BashPitfalls))

### `PROG-180` — ed_bre_zero_min_occurrence (`PRIMARY`)
- **DON'T:** DO NOT use zero as the minimum bound in \{0,n\} BRE quantifiers when invoking ed
- **WHEN:** When writing ed scripts or one-liners using POSIX Basic Regular Expression interval syntax \{m,n\}
- **WHY:** Despite POSIX section 5 specifying that BRE accepts 0 as a minimum occurrence count, ed rejects \{0,3\} and fails on the regex, whereas \{1,3\} succeeds.
- **PROOF:** ed file <<<"g/d\{0,3\}/s//e/g" fails while ed file <<<"g/d\{1,3\}/s//e/g" succeeds (BashPitfalls) ([source](https://mywiki.wooledge.org/BashPitfalls))

### `PROG-181` — expr_match_keyword_collision (`PRIMARY`)
- **DON'T:** DO NOT pass unprefixed variables to expr string-matching expressions like expr "$word" : ".\(.*\)"
- **WHEN:** When matching arbitrary strings with expr : in shell scripts instead of POSIX parameter expansion
- **WHY:** expr reserves "match" as an operator keyword, so when $word equals "match" the parser misinterprets the operand as a keyword and fails (and GNU's + prefix workaround is non-portable).
- **PROOF:** word=match; expr "$word" : ".\(.*\)" fails, whereas word=abcde succeeds and ${word#?} works universally (BashPitfalls) ([source](https://mywiki.wooledge.org/BashPitfalls))

### `PROG-182` — unix_shebang_utf8_bom (`PRIMARY`)
- **DON'T:** NEVER save Unix shell scripts, source code, or config files with a UTF-8 Byte-Order Mark (BOM)
- **WHEN:** When authoring UTF-8 text files parsed by Unix shells, interpreters, or automated tooling
- **WHY:** Unix 8-bit environments expect specific ASCII bytes at offset 0 (such as "#!" for the kernel shebang loader), so the leading 3-byte UTF-8 BOM makes the file header syntactically illegal and breaks script execution.
- **PROOF:** Unicode UTF-8 BOM FAQ (http://unicode.org/faq/utf_bom.html#bom5) cited in BashPitfalls: leading BOM breaks "#!" at start of Unix shell scripts ([source](https://mywiki.wooledge.org/BashPitfalls))

### `PROG-183` — command_sub_trailing_newline_strip (`PRIMARY`)
- **DON'T:** DO NOT rely on command substitution ($(...) or $(<file)) to preserve trailing newlines verbatim
- **WHEN:** When capturing literal command output or file contents where trailing newline presence or count is significant (e.g., exact paths or binary-safe text)
- **WHY:** All shell command substitution forms (`...`, $(...), $(<file), ${ ...; }) strip every trailing newline character, making it impossible downstream to tell whether or how many trailing newlines originally existed without an explicit sentinel suffix.
- **PROOF:** content=$(<file) and readlink -fn -- "$dir_path" trailing-newline stripping documented in BashPitfalls, requiring printf x / ${x%x} sentinel workaround ([source](https://mywiki.wooledge.org/BashPitfalls))

### `PROG-184` — dot_slash_prefix_glob_collision (`PRIMARY`)
- **DON'T:** DO NOT apply basename patterns like *.* directly to filenames prefixed with ./ for option-injection safety
- **WHEN:** When iterating over ./* to guard commands against leading-hyphen filenames and filtering with pattern matching
- **WHY:** The ./ prefix introduces a literal dot before the slash, so [[ $file != *.* ]] always evaluates false on ./filename regardless of whether the actual filename contains an extension.
- **PROOF:** for file in ./*; do if [[ $file != *.* ]] silently skips every file because ./ matches *.* (BashPitfalls) ([source](https://mywiki.wooledge.org/BashPitfalls))

### `PROG-185` — redirection_order_stdout_stderr (`PRIMARY`)
- **DON'T:** NEVER place 2>&1 before >>logfile when attempting to redirect both stdout and stderr to a file
- **WHEN:** When combining stdout and stderr redirections on a single shell command line
- **WHY:** Shell redirections are evaluated left-to-right before command execution: 2>&1 copies stdout's current target (the terminal/tty) to stderr first, and >>logfile then redirects only stdout, leaving stderr still writing to the tty.
- **PROOF:** somecmd 2>&1 >>logfile sends stderr to tty instead of logfile; must be ordered somecmd >>logfile 2>&1 (BashPitfalls) ([source](https://mywiki.wooledge.org/BashPitfalls))

### `PROG-187` — posix_ifs_field_terminator (`PRIMARY`)
- **DON'T:** DO NOT use IFS-delimited read or read -ra on CSV/colon-delimited lines without appending a trailing delimiter
- **WHEN:** When splitting delimited records where the final field may be empty or the last variable must preserve a single trailing separator
- **WHY:** POSIX mandates IFS acts as a field terminator rather than a separator, so read silently drops a trailing empty field and strips a single trailing separator from the final "rest" variable while leaving multiple trailing separators intact—causing latent bugs.
- **PROOF:** IFS=, read -ra fields <<< "a,b," yields 2 elements ([0]="a" [1]="b"), and echo 'foo:bar:' | { IFS=: read -r f1 rest; } strips the trailing ':' (BashPitfalls) ([source](https://mywiki.wooledge.org/BashPitfalls))

### `PROG-188` — exported_cdpath_script_hijack (`PRIMARY`)
- **DON'T:** NEVER export CDPATH into the environment (keep it unexported in interactive .bashrc only)
- **WHEN:** When configuring CDPATH in shell startup files on a system that also runs shell scripts
- **WHY:** An exported CDPATH hijacks relative cd calls in child scripts to match remote directories first (running subsequent commands in the wrong directory) and causes cd to print the resolved path to stdout, corrupting command-substitution captures like $(cd some/dir && cmd).
- **PROOF:** export CDPATH=.:~/myProject redirects cd some/dir to ~/myProject/some/dir and pollutes output=$(cd some/dir && some command) with /home/user/some/dir on stdout (BashPitfalls) ([source](https://mywiki.wooledge.org/BashPitfalls))

### `PROG-189` — ifs_save_restore_unset_collapse (`PRIMARY`)
- **DON'T:** NEVER save and restore IFS with naive OIFS="$IFS"; ...; IFS="$OIFS" without tracking unset state
- **WHEN:** When temporarily overriding IFS in global shell scope where IFS may initially be unset
- **WHY:** Copying $IFS into OIFS turns an unset IFS into a set-but-empty string ""; restoring IFS="" completely disables word splitting instead of reverting to default <space><tab><newline> splitting, silently breaking subsequent unquoted expansions.
- **PROOF:** OIFS="$IFS"; ...; IFS="$OIFS" converts unset IFS into IFS="" (empty), altering word-splitting semantics; requires ${IFS+_${IFS}} prefix check, local IFS, or subshell (BashPitfalls) ([source](https://mywiki.wooledge.org/BashPitfalls))

### `PROG-190` — unquoted_command_sub_array_glob (`PRIMARY`)
- **DON'T:** NEVER populate a Bash array using unquoted command substitution like arr=( $(cmd) )
- **WHEN:** When reading command output lines or tokens into an indexed array in Bash
- **WHY:** Unquoted $(...) undergoes IFS word splitting across all whitespace (even inside quotes) followed by pathname globbing, so tokens like *, eh?, or [abc] expand into matching filenames from the current working directory instead of literal output.
- **PROOF:** hosts=( $(aws ...) ) expands *, ?, and [abc] tokens against cwd filenames; safe alternatives require read -ra / readarray -t < <(aws ...) (BashPitfalls) ([source](https://mywiki.wooledge.org/BashPitfalls))

### `PROG-193` — sudo_parent_shell_redirection (`PRIMARY`)
- **DON'T:** NEVER use > or >> redirection directly on a sudo command to write root-owned files
- **WHEN:** When redirecting output of a privileged command to a file writable only by root
- **WHY:** The unprivileged parent shell opens the redirection target before executing sudo, so the write fails with permission denied under the caller's UID instead of running under sudo-granted privileges.
- **PROOF:** sudo mycmd > /myfile opens /myfile as the unprivileged user; requires sudo sh -c 'mycmd > /myfile' or mycmd | sudo tee /myfile >/dev/null (BashPitfalls) ([source](https://mywiki.wooledge.org/BashPitfalls))

### `PROG-194` — sudo_parent_shell_globbing (`PRIMARY`)
- **DON'T:** NEVER pass an unquoted pathname glob like /foo/* directly as an argument to sudo
- **WHEN:** When listing or operating on files inside a directory unreadable by the invoking user
- **WHY:** Pathname expansion runs in the unprivileged parent shell before sudo executes, so the glob fails to read the restricted directory and either passes an unexpanded literal or misses root-only entries.
- **PROOF:** sudo ls /foo/* performs globbing before privilege elevation; requires sudo sh -c 'ls /foo/*' (BashPitfalls) ([source](https://mywiki.wooledge.org/BashPitfalls))

### `PROG-196` — bash_xargs_whitespace_quote_splitting (`PRIMARY`)
- **DON'T:** NEVER pipe unquoted or newline-delimited filenames into xargs without the -0 NUL-delimiter flag.
- **WHEN:** When processing arbitrary file paths from find, shell globs, or GUI-created directories that may contain spaces, single quotes, or double quotes.
- **WHY:** Without -0, xargs splits arguments on any whitespace and interprets single and double quotes as special quoting delimiters; an unmatched quote aborts with "xargs: unmatched single quote", whereas paired quotes across filenames silently merge or mis-split paths with zero warning.
- **PROOF:** BashPitfalls ("Using xargs without -0"): find . -type f | xargs wc fails with "xargs: unmatched single quote" on Dad's "famous" 1' pizza.txt, while find *famous* -type f | xargs wc and echo * | xargs wc fail silently on 2"x1' wood.txt and 2"x4" wood.txt. ([source](https://mywiki.wooledge.org/BashPitfalls))

### `PROG-197` — bash_newline_splitting_gnu_parallel (`PRIMARY`)
- **DON'T:** DO NOT rely on newline-delimited batch runners like default GNU Parallel as a safe drop-in replacement for NUL-delimited xargs -0 on arbitrary paths.
- **WHEN:** When processing user-supplied, GUI-created, or untrusted filesystem paths where filenames are not strictly guaranteed to exclude literal newline characters.
- **WHY:** POSIX filenames permit embedded newline (\n) characters, which occur through ordinary human error as well as malice; any tool that splits input lines on \n breaks a single filename containing a newline into separate invalid path arguments.
- **PROOF:** BashPitfalls ("Using xargs without -0"): documents that GNU Parallel splits on \n by default and breaks on filenames containing newlines, which occur via ordinary human error as well as malice. ([source](https://mywiki.wooledge.org/BashPitfalls))

### `PROG-198` — bash_unset_array_glob_expansion (`PRIMARY`)
- **DON'T:** NEVER pass an unquoted indexed array element like unset a[0] to the bash unset builtin.
- **WHEN:** When unsetting indexed array elements in any shell script whose current working directory could contain a file matching the array-index character class.
- **WHY:** Bash performs pathname expansion on unquoted bracket expressions before executing unset, so if a file named a0 exists in the working directory, unset a[0] expands to unset a0 and silently operates on the wrong variable instead of array element a[0].
- **PROOF:** BashPitfalls ("unset a[0]"): when a file named a0 exists in the current directory, unquoted unset a[0] globs to a0 and executes unset a0 instead of unsetting array element 0. ([source](https://mywiki.wooledge.org/BashPitfalls))

### `PROG-199` — bash_unset_function_fallback (`PRIMARY`)
- **DON'T:** NEVER call unset on a variable name without passing the -v flag when only variable removal is intended.
- **WHEN:** When unsetting variables or array elements in scripts where the target variable might not exist and a shell function with the same name may be defined.
- **WHY:** Without -v, if the specified variable does not exist, unset falls back to searching for and deleting a shell function of the same name instead of being a no-op; relying on [...] in array syntax to block function unsetting in Bash is undocumented behavior.
- **PROOF:** BashPitfalls ("unset a[0]"): advises unset -v 'a[0]' because omitting -v causes unset to remove a matching shell function when the variable does not exist, and bash's [...] exception is undocumented. ([source](https://mywiki.wooledge.org/BashPitfalls))

### `PROG-200` — bash_multiple_date_calls_midnight_skew (`PRIMARY`)
- **DON'T:** NEVER invoke date multiple times to read separate calendar or clock components for the same logical timestamp.
- **WHEN:** When capturing month, day, year, or time fields sequentially across separate command substitutions in scripts that can execute near midnight or period boundaries.
- **WHY:** Each date invocation reads the system clock independently; if month=$(date +%m) executes one millisecond before midnight on April 30 and day=$(date +%d) executes one millisecond after midnight on May 1, the script combines them into the inconsistent hybrid date month=04 day=01.
- **PROOF:** BashPitfalls ("month=$(date +%m); day=$(date +%d)"): crossing midnight between April 30 and May 1 produces month=04 and day=01 instead of a consistent date. ([source](https://mywiki.wooledge.org/BashPitfalls))

### `PROG-201` — bash_eval_unquoted_locale_date_fields (`PRIMARY`)
- **DON'T:** DO NOT omit inner double quotes around %A or %B date format specifiers inside strings evaluated with eval.
- **WHEN:** When packing multiple date or printf '%(...)T' fields (especially locale-dependent weekday %A or month %B names) into an assignment string passed to eval.
- **WHY:** Weekday and month names produced by %A and %B are locale-dependent and can contain spaces or shell metacharacters in certain locales; without inner quotes around the expanded value, eval performs word splitting or interprets trailing tokens as shell syntax/commands.
- **PROOF:** BashPitfalls ("month=$(date +%m); day=$(date +%d)"): eval "$(date +'... dayname="%A" monthname="%B"')" requires quotes around %A and %B because locale-dependent names can contain spaces or shell-special characters. ([source](https://mywiki.wooledge.org/BashPitfalls))

### `PROG-203` — cpython_string_interning_identity (`PRIMARY`)
- **DON'T:** NEVER use the 'is' operator to check string equality in Python, even when identity checks appear to pass for short or simple literals.
- **WHEN:** Comparing strings in Python across script vs interactive shell (REPL), runtime constructions (''.join), strings with punctuation, or >20-char strings in Python < 3.7.
- **WHY:** CPython's implicit compile-time string interning only reuses objects for strings composed of ASCII letters, digits, or underscores (plus length 0-1 strings and <=20-char constant-folded strings in < 3.7); strings with punctuation like 'wtf!', runtime joins, or separate REPL lines allocate distinct objects, causing 'is' to return False for equal strings.
- **PROOF:** wtfpython example "Strings can be tricky sometimes" and CPython Objects/codeobject.c interning rule: "wtf!" fails interning across separate REPL lines and 'a' * 21 is 'a' * 21 is False in Python < 3.7. ([source](https://github.com/satwikkansal/wtfpython))

### `PROG-205` — cpython_small_int_cache_identity (`PRIMARY`)
- **DON'T:** NEVER use 'is' to compare integer values or container values in Python, regardless of whether tests pass for small numbers or single-line assignments.
- **WHEN:** Checking equality of integers outside [-5, 256], across separate statements, in Python 3.7.x tuple assignments, or on newly constructed mutable containers like [].
- **WHY:** CPython preallocates and reuses integer singletons only for [-5, 256] (and immutable empty tuples '()'); integers like 257 allocate distinct objects across statements—and even on the same line 'a, b = 257, 257' in Python 3.7.x—while mutable lists '[]' always allocate separate objects, causing 'is' to return False for equal values.
- **PROOF:** wtfpython example "How not to use is operator" and Python 3 C-API Long docs (c-api/long.html): a = 256; b = 256; a is b is True, whereas a = 257; b = 257; a is b is False (and a, b = 257, 257 is False in Python 3.7.x). ([source](https://github.com/satwikkansal/wtfpython))

### `PROG-207` — cpython_id_memory_address_reuse (`PRIMARY`)
- **DON'T:** NEVER compare id() or default object hash() values of sequentially created temporary expressions like 'id(Cls()) == id(Cls())' to assert distinct instances.
- **WHEN:** Calling id() or hash() inline on ephemeral objects whose lifetimes end before the next temporary object is allocated in CPython.
- **WHY:** An object's id() in CPython is its memory address and is only unique over that object's lifetime; in 'id(WTF()) == id(WTF())', the first temporary instance is destroyed via __del__ immediately after id() returns, freeing its memory address for immediate reuse by the second WTF() allocation.
- **PROOF:** wtfpython example "Deep down, we're all the same": WTF() is WTF() returns False (both alive simultaneously: I, I, D, D), whereas id(WTF()) == id(WTF()) and hash(WTF()) == hash(WTF()) both return True (I, D, I, D). ([source](https://github.com/satwikkansal/wtfpython))

### `PROG-211` — python_nested_list_multiplication_aliasing (`PRIMARY`)
- **DON'T:** NEVER create nested mutable containers such as 2D grids using sequence multiplication like '[row] * n' or '[[]] * n'.
- **WHEN:** Initializing multi-dimensional lists or arrays of mutable objects in Python that will later be mutated by index.
- **WHY:** List multiplication duplicates object references rather than cloning the inner list, so every outer index points to the exact same inner list object in memory; mutating a single cell like 'board[0][0] = "X"' simultaneously mutates 'board[1][0]' and 'board[2][0]'.
- **PROOF:** wtfpython example "A tic-tac-toe where X wins in the first attempt!" (wtfpython issue #68): board = [row] * 3 followed by board[0][0] = "X" produces [['X', '', ''], ['X', '', ''], ['X', '', '']]. ([source](https://github.com/satwikkansal/wtfpython))

### `PROG-212` — python_loop_closure_late_binding (`PRIMARY`)
- **DON'T:** NEVER define functions or lambdas inside a Python loop that reference the loop variable as a free variable without capturing it via a default argument.
- **WHEN:** Building collections of callbacks, lambdas, or helper functions inside a 'for' loop or list comprehension to be called after the loop advances or exits.
- **WHY:** Python closures bind free variables by scope lookup rather than value at creation time; when the deferred functions execute, every closure looks up the enclosing or global loop variable and reads its final post-loop value (or any subsequent mutation to that variable).
- **PROOF:** wtfpython example "Schrödinger's variable": [lambda x: x**i for i in range(10)] returns [512, ..., 512] when invoked with 2, and inspect.getclosurevars(funcs[0]) shows globals={'x': 6}. ([source](https://github.com/satwikkansal/wtfpython))

### `PROG-214` — python_descriptor_bound_method_identity (`PRIMARY`)
- **DON'T:** NEVER use the 'is' operator to test identity across repeated dot-accesses of an instance method or a @classmethod (e.g., 'obj.method is obj.method').
- **WHEN:** Comparing method references for identity or caching/deduplicating bound methods accessed on an instance or @classmethod descriptors on a class.
- **WHY:** Functions and @classmethod objects implement the descriptor protocol; each attribute access on an instance (or on a class for @classmethod) invokes __get__ and allocates a brand-new bound method wrapper object, so consecutive accesses return equal ('==') but distinct ('is' == False) objects.
- **PROOF:** wtfpython example "Methods equality and identity": SomeClass.classm is SomeClass.classm evaluates to False and o1.method is o1.method evaluates to False, whereas o1.method == o1.method is True. ([source](https://github.com/satwikkansal/wtfpython))

### `PROG-215` — python_all_vacuous_and_shallow_truthiness (`PRIMARY`)
- **DON'T:** NEVER pass unvalidated or nested iterables directly to Python's all() assuming it guards against empty outer sequences or detects deep emptiness.
- **WHEN:** Using all(iterable) as a validation predicate on dynamically constructed lists, nested collections, or potentially empty sequences.
- **WHY:** all() returns True on an empty iterable ('all([]) == True') because the loop never hits a falsy element, and only inspects immediate element truthiness; thus 'all([[]])' is False (single empty list is falsy), while 'all([[[]]])' and deeper nestings evaluate to True because a non-empty list '[[]]' is truthy.
- **PROOF:** wtfpython example "All-true-ation": all([]) evaluates to True, all([[]]) evaluates to False, and all([[[]]]) evaluates to True. ([source](https://github.com/satwikkansal/wtfpython))

### `PROG-217` — python_raw_string_trailing_backslash (`PRIMARY`)
- **DON'T:** DO NOT end a Python raw string literal (`r'...'` or `r"..."`) with an odd number of backslashes.
- **WHEN:** Writing raw string literals in Python for regexes or Windows paths where a trailing backslash precedes the closing quote.
- **WHY:** In Python raw strings, backslashes are kept literally in the string value, but the lexer still treats a backslash as escaping the immediately following quote character. A trailing backslash escapes the closing delimiter, causing `SyntaxError: EOL while scanning string literal` or consuming subsequent code until the next matching quote.
- **PROOF:** wtfpython 'Strings and the backslashes': `print(r"\")` raises `SyntaxError: EOL while scanning string literal`, while `r'\'' == "\\'"` evaluates to `True`. ([source](https://github.com/satwikkansal/wtfpython))

### `PROG-218` — python_bool_subclass_isinstance_order (`PRIMARY`)
- **DON'T:** NEVER check `isinstance(x, int)` before `isinstance(x, bool)` when branching on Python primitive types.
- **WHEN:** Writing `if/elif` type-dispatch logic over mixed collections in Python that contain both `int` and `bool` values.
- **WHY:** In Python, `bool` is a subclass of `int` (`issubclass(bool, int)` is `True`), with `True` having integer value `1` and `False` having `0`. Consequently `isinstance(True, int)` and `isinstance(False, int)` both return `True`, trapping boolean elements in the `int` branch so the `elif isinstance(item, bool):` branch is never reached.
- **PROOF:** wtfpython 'What's wrong with booleans?': iterating `[False, 1.0, "some_string", 3, True, [], False]` with `isinstance(item, int)` before `elif isinstance(item, bool)` yields `integers_found_so_far == 4` and `booleans_found_so_far == 0`. ([source](https://github.com/satwikkansal/wtfpython))

### `PROG-219` — python_mutable_class_attr_inplace_mutation (`PRIMARY`)
- **DON'T:** DO NOT mutate a class-level mutable attribute via in-place augmented assignment (`self.attr += ...` or `.append()`) inside instance methods.
- **WHEN:** Defining a Python class with a mutable class attribute (such as a `list`) that instances modify in `__init__` or methods.
- **WHY:** Attribute lookup falls back to the class dictionary when the attribute is absent from `self.__dict__`, and `+=` mutates mutable objects in-place before rebinding. Thus `self.another_list += [x]` mutates the shared class-level list directly rather than creating a per-instance copy, silently leaking one instance's elements into `SomeClass.another_list` and all other instances.
- **PROOF:** wtfpython 'Class attributes and instance attributes': calling `SomeClass(420)` then `SomeClass(111)` with `self.another_list += [x]` yields `another_obj.another_list == [5, 420, 111]` and `another_obj.another_list is SomeClass.another_list` is `True`. ([source](https://github.com/satwikkansal/wtfpython))

### `PROG-221` — python_generator_return_value_swallowed (`PRIMARY`)
- **DON'T:** DO NOT use `return <value>` inside a Python generator function expecting callers iterating with `for` or `list()` to receive that value.
- **WHEN:** Writing a Python >= 3.3 function containing both `yield`/`yield from` and a non-empty `return expr` statement.
- **WHY:** Per PEP 380, `return expr` inside a generator compiles to raising `StopIteration(expr)` rather than yielding `expr`. Standard iteration consumers such as `for` loops and `list(...)` automatically catch and suppress `StopIteration`, silently discarding `expr` and returning an empty sequence unless the caller explicitly catches `StopIteration as e` and reads `e.value`.
- **PROOF:** wtfpython 'Yielding from... return!' / PEP 380: calling `list(some_func(3))` on a generator that executes `return ["wtf"]` when `x == 3` silently produces `[]`. ([source](https://github.com/satwikkansal/wtfpython))

### `PROG-223` — python_tuple_inplace_iadd_partial_mutation (`PRIMARY`)
- **DON'T:** NEVER use in-place augmented assignment (`+=`) on a mutable element stored inside a Python `tuple`, even inside a `try/except TypeError` block.
- **WHEN:** Updating a mutable object (such as a `list`) referenced at an index of an immutable `tuple` via `t[i] += val`.
- **WHY:** `t[i] += val` executes in two distinct steps: first calling `__iadd__` to mutate the referenced mutable object in place, and then attempting tuple item assignment `t[i] = result`. Although the tuple assignment raises `TypeError: 'tuple' object does not support item assignment`, the underlying list has already been permanently mutated before the exception fires.
- **PROOF:** wtfpython 'Mutating the immutable!' & Python 3 FAQ: executing `another_tuple[2] += [99, 999]` on `([1, 2], [3, 4], [5, 6])` raises `TypeError` yet mutates `another_tuple` to `([1, 2], [3, 4], [5, 6, 99, 999])`. ([source](https://github.com/satwikkansal/wtfpython))

### `PROG-224` — python_except_as_deletes_outer_var (`PRIMARY`)
- **DON'T:** DO NOT reuse an existing variable name from the enclosing scope as the `except Exception as <name>:` target in Python 3.
- **WHEN:** Catching exceptions with `except E as e:` inside a module or function scope where `e` is already bound and used afterward.
- **WHY:** In Python 3, `except E as N:` is translated with an implicit `finally: del N` at the end of the `except` block to break reference cycles between exception tracebacks and stack frames. Because `try/except` blocks do not introduce a separate scope, exiting the `except` clause unconditionally deletes `N` from the enclosing namespace, causing `NameError` or `UnboundLocalError` on later reads.
- **PROOF:** wtfpython 'The disappearing variable from outer scope' & Python 3 compound_stmts docs: setting `e = 7` before `try: raise Exception() except Exception as e: pass` makes `print(e)` raise `NameError: name 'e' is not defined`. ([source](https://github.com/satwikkansal/wtfpython))

### `PROG-225` — python_subclass_dict_key_collision (`PRIMARY`)
- **DON'T:** DO NOT insert instances of a built-in subclass (e.g., `class Sub(str)`) alongside base-type keys in a `dict` without overriding both `__eq__` and `__hash__`.
- **WHEN:** Using a subclass of `str` (or another hashable built-in) as a distinct dictionary key type alongside plain `str` keys.
- **WHY:** The subclass inherits `__hash__` and `__eq__` from `str`, so `SomeClass('s') == 's'` is `True` with identical hashes. Assigning `some_dict[SomeClass('s')] = 40` when `'s'` is already present silently overwrites `'s'`'s value while keeping the original `str` key object intact; furthermore, overriding `__eq__` alone sets `__hash__ = None` and breaks hashability unless `__hash__` is explicitly restored.
- **PROOF:** wtfpython 'The mysterious key type conversion': inserting `SomeClass('s')` with value `40` into `{'s': 42}` produces `{'s': 40}` with a single `str` key rather than two keys. ([source](https://github.com/satwikkansal/wtfpython))

### `PROG-226` — python_chained_assignment_circular_ref (`PRIMARY`)
- **DON'T:** DO NOT use chained assignment where a later target indexes into a variable assigned by an earlier target (e.g., `a, b = a[b] = {}, 5`).
- **WHEN:** Writing multi-target chained assignments `(target_list =)+ expr` in Python involving mutable containers.
- **WHY:** Python evaluates the RHS expression once and unpacks/assigns the resulting object reference to target lists strictly from left to right. Thus `a` and `b` are bound first to `{}` and `5`, and `a[b]` then mutates the newly bound `a` to reference `({}, 5)`, silently creating a self-referential circular structure (`a[b][0] is a`) instead of raising an error or assigning independent values.
- **PROOF:** wtfpython 'Let's see if you can guess this?': `a, b = a[b] = {}, 5` produces `{5: ({...}, 5)}` where `a[b][0] is a` is `True`, and `some_list = some_list[0] = [0]` produces `[[...]]`. ([source](https://github.com/satwikkansal/wtfpython))

### `PROG-227` — python_int_max_str_digits_4300_limit (`PRIMARY`)
- **DON'T:** DO NOT parse or serialize integers exceeding 4300 decimal digits via `int()` or `str()` without configuring `int_max_str_digits`.
- **WHEN:** Converting between `int` and `str` for values with more than 4300 digits on Python 3.10.8+ (or patched 3.x releases).
- **WHY:** Starting in Python 3.10.8, CPython enforces a default 4300-digit cap on integer-to-string and string-to-integer conversions even though arbitrary-precision integer arithmetic itself still works. Unconfigured calls like `int("2" * 5432)` crash at runtime with `ValueError: Exceeds the limit (4300) for integer string conversion` unless raised via `sys.set_int_max_str_digits()`, `-X int_max_str_digits`, or `PYTHONINTMAXSTRDIGITS`.
- **PROOF:** wtfpython 'Exceeds the limit for integer string conversion': `int("2" * 5432)` succeeds in Python 3.10.6 but raises `ValueError: Exceeds the limit (4300) for integer string conversion` in Python 3.10.8. ([source](https://github.com/satwikkansal/wtfpython))

### `PROG-229` — python_del_statement_non_deterministic_finalizer (`PRIMARY`)
- **DON'T:** DO NOT rely on `del x` to synchronously invoke `x.__del__()` or release underlying resources immediately.
- **WHEN:** Deleting objects with `__del__` finalizers in Python when aliases or interactive REPL `_` references may exist.
- **WHY:** `del x` only unbinds the name `x` from the current namespace and decrements the object's reference count by 1; `__del__()` runs only when the reference count hits zero. Any surviving alias—including the REPL's `_` variable capturing the last non-`None` expression—keeps the refcount positive and silently defers `__del__()` until that reference is overwritten.
- **PROOF:** wtfpython 'Stubborn `del` operation': evaluating `y` on the REPL before `del y` binds `_` to the `SomeClass` instance, preventing `"Deleted!"` from printing until `globals()` overwrites `_`. ([source](https://github.com/satwikkansal/wtfpython))

### `PROG-230` — python_augmented_assign_unbound_local (`PRIMARY`)
- **DON'T:** DO NOT use augmented assignment (`+=`, `-=`, etc.) on an outer-scope variable inside a Python function or closure without declaring `global` or `nonlocal`.
- **WHEN:** Modifying a module-level or enclosing-closure variable inside an inner Python function via `x += 1`.
- **WHY:** Any assignment target inside a function body causes Python's compiler to bind that name as a local variable for the entire function scope, unlike read-only access. Because `a += 1` reads `a` before assigning to it, Python attempts to read an uninitialized local slot instead of the outer variable, crashing at runtime with `UnboundLocalError: local variable 'a' referenced before assignment`.
- **PROOF:** wtfpython 'The out of scope variable': `def another_func(): a += 1; return a` raises `UnboundLocalError` for both module-level `a = 1` and closure `a = 1`, whereas read-only `return a` returns `1`. ([source](https://github.com/satwikkansal/wtfpython))

### `PROG-231` — python_list_mutation_skips_elements_during_iteration (`PRIMARY`)
- **DON'T:** NEVER call `.remove()` or `.pop(idx)` on a Python `list` while iterating directly over that same `list`.
- **WHEN:** Filtering or deleting elements from a `list` inside a `for item in lst:` or `for idx, item in enumerate(lst):` loop.
- **WHY:** Python list iteration advances an internal index counter by 1 on each step, while `.remove()` and `.pop()` shift all remaining elements left by 1 index in-place. Deleting element at index `i` moves element `i+1` into slot `i`, so advancing to index `i+1` silently skips every alternate element; conversely, `del item` only unbinds the loop variable and leaves the list untouched.
- **PROOF:** wtfpython 'Deleting a list item while iterating': calling `list_2.remove(item)` or `list_4.pop(idx)` while iterating `[1, 2, 3, 4]` silently leaves `[2, 4]` instead of `[]`, whereas iterating `list_3[:]` yields `[]`. ([source](https://github.com/satwikkansal/wtfpython))

### `PROG-232` — python_zip_iterator_consumes_extra_element (`PRIMARY`)
- **DON'T:** NEVER pass a partially consumed or reusable Python iterator before a shorter iterable in `zip(it, shorter)`.
- **WHEN:** Zipping a stateful iterator with multiple sequential shorter iterables to partition or consume chunks of the iterator.
- **WHY:** On each tuple step, `zip` calls `next()` on its iterable arguments strictly left to right and immediately returns upon hitting `StopIteration` on any iterable, discarding any values already fetched from earlier iterables in that step. Placing `numbers_iter` before `first_three` consumes one extra item from `numbers_iter` when `first_three` exhausts, silently losing that element from subsequent reads.
- **PROOF:** wtfpython 'Lossy zip of iterators': `list(zip(numbers_iter, first_three))` followed by `list(zip(numbers_iter, remaining))` on `range(7)` yields `[(0, 0), (1, 1), (2, 2)]` and `[(4, 3), (5, 4), (6, 5)]`, permanently losing element `3`. ([source](https://github.com/satwikkansal/wtfpython))

### `PROG-239` — python_parenthesized_assert_tuple (`PRIMARY`)
- **DON'T:** NEVER wrap a Python assert condition and failure message inside outer parentheses like assert(cond, "msg").
- **WHEN:** Whenever writing a Python assert statement with an error message argument in tests or runtime invariant guards.
- **WHY:** Because assert is a statement rather than a function call, assert(a == b, "msg") passes a single non-empty 2-tuple as the expression to test; non-empty tuples are always truthy in Python, so the assertion unconditionally succeeds and never raises AssertionError even when a != b.
- **PROOF:** wtfpython 'Needles in a Haystack *' #4 showing assert("python" == "javascript", "Both languages are different") raising no AssertionError. ([source](https://github.com/satwikkansal/wtfpython))

### `PROG-242` — python_inplace_method_returns_none (`PRIMARY`)
- **DON'T:** NEVER assign the return value of in-place Python container mutators like list.append() or dict.update() back to the variable.
- **WHEN:** When mutating Python lists or dictionaries using in-place methods such as append(), extend(), sort(), or update().
- **WHY:** Python's in-place mutating container methods modify the receiver in memory and return None to signal in-place mutation, so rebinding some_list = some_list.append(4) immediately discards the reference to the mutated container and overwrites the variable with None.
- **PROOF:** wtfpython 'Needles in a Haystack *' #5 showing some_list = some_list.append(4) and some_dict = some_dict.update({"key_4": 4}) both setting the variables to None. ([source](https://github.com/satwikkansal/wtfpython))

### `PROG-244` — python_str_split_none_vs_space (`PRIMARY`)
- **DON'T:** NEVER treat str.split() and str.split(' ') as interchangeable when splitting Python strings on whitespace.
- **WHEN:** When tokenizing Python strings that may be empty (''), whitespace-only, or contain leading, trailing, or consecutive spaces.
- **WHY:** With default sep=None, str.split() collapses consecutive whitespace and strips outer whitespace, returning [] (len 0) for '' and ['a'] for ' a '; passing explicit ' ' disables collapsing and stripping, returning [''] (len 1) for '' and ['', 'a', ''] for ' a '.
- **PROOF:** wtfpython 'Splitsies *' and Python 3 str.split docs showing len(''.split()) == 0 vs len(''.split(' ')) == 1 and ' a '.split(' ') == ['', 'a', '']. ([source](https://github.com/satwikkansal/wtfpython))

### `PROG-250` — js_number_min_value_positive (`PRIMARY`)
- **DON'T:** NEVER use Number.MIN_VALUE as a negative lower-bound sentinel or initial accumulator when comparing against zero or negative numbers in JavaScript.
- **WHEN:** In JavaScript min/max reductions, boundary checks, or range initializers assuming Number.MIN_VALUE is the most negative number like -Number.MAX_VALUE or Number.NEGATIVE_INFINITY.
- **WHY:** Number.MIN_VALUE equals 5e-324—the smallest positive representable IEEE 754 float above zero—so Number.MIN_VALUE > 0 is true; using it as a negative floor or initial max/min sentinel silently fails on zero or negative numbers (e.g., max stays 5e-324 when all inputs are negative).
- **PROOF:** wtfjs 'Minimal value is greater than zero' showing Number.MIN_VALUE > 0 === true (5e-324) per ECMA-262 20.1.2.9. ([source](https://github.com/denysdovhan/wtfjs))

### `PROG-265` — js_prototype_constructor_rce (`PRIMARY`)
- **DON'T:** NEVER allow untrusted or user-controlled keys in bracket property lookups (obj[key]) even on primitive strings without blocking "constructor".
- **WHEN:** Evaluating dynamic property chains like val[key1][key2](payload) on JavaScript objects or primitives in expression evaluators or template sandboxes.
- **WHY:** Object.prototype.constructor (ECMA-262 19.1.3.1) returns the instance's constructor (e.g., String for a string primitive), and reading .constructor on String returns the global Function constructor, so c[c][c]('...')() compiles and executes arbitrary code strings.
- **PROOF:** wtfjs "A constructor property" example: const c = "constructor"; c[c][c]('console.log("WTF?")')() logs WTF? via String -> Function (ECMA-262 19.1.3.1). ([source](https://github.com/denysdovhan/wtfjs))

### `PROG-266` — js_object_computed_key_collision (`PRIMARY`)
- **DON'T:** NEVER use plain objects as computed property keys ({ [obj]: val }) or bracket-lookup keys (dict[obj]) expecting per-instance uniqueness.
- **WHEN:** Storing or indexing values in plain JavaScript objects using object references as dynamic keys instead of Map or WeakMap.
- **WHY:** Object initializers and bracket property access coerce non-Symbol object keys to strings, turning every plain object {} into the identical key '[object Object]', so ({ [{}]: { [{}]: {} } }[{}][{}]) silently aliases and overwrites distinct object keys.
- **PROOF:** wtfjs "Object as a key of object's property" example: { [{}]: {} } evaluates to { '[object Object]': {} }, and ({ [{}]: { [{}]: {} } }[{}][{}]) resolves to {} (ECMA-262 12.2.6). ([source](https://github.com/denysdovhan/wtfjs))

### `PROG-267` — js_primitive_toobject_proto_autoboxing (`PRIMARY`)
- **DON'T:** NEVER probe __proto__ on a JavaScript value as a test for whether it is a primitive rather than an object with a prototype chain.
- **WHEN:** Inspecting prototype chains or type-checking arbitrary runtime values that may include numbers, strings, or other primitives.
- **WHY:** Property lookup invokes ECMA-262 7.1.13 ToObject on primitives, silently wrapping 1 into a Number wrapper object so (1).__proto__ returns [Number: 0], (1).__proto__.__proto__ returns {}, and only the third hop reaches null.
- **PROOF:** wtfjs "Accessing prototypes with __proto__" example: (1).__proto__ evaluates to [Number: 0] and (1).__proto__.__proto__.__proto__ evaluates to null (ECMA-262 B.2.2.1 & 7.1.13). ([source](https://github.com/denysdovhan/wtfjs))

### `PROG-268` — builtin_shadowing (`PRIMARY`)
- **DON'T:** NEVER assign a variable using the name of a Python built-in function such as list.
- **WHEN:** When naming local or module variables in Python scopes where built-in functions may be called later.
- **WHY:** Assigning to a built-in identifier overwrites the reference to the built-in function in that scope, so any subsequent call to that built-in (potentially hundreds of lines later) invokes the bound value instead and fails with a TypeError such as "'list' object is not callable".
- **PROOF:** Assigning list = [1, 2, 3] followed by cars = list() raises TypeError: 'list' object is not callable (Python Documentation: Built-in functions). ([source](https://github.com/quantifiedcode/python-anti-patterns/blob/master/src/correctness/assigning_to_builtin.rst))

### `PROG-269` — exception_clause_ordering (`PRIMARY`)
- **DON'T:** NEVER place a base-class except clause like Exception before a more specific subclass clause like ZeroDivisionError.
- **WHEN:** When handling multiple exception types in a single Python try-except block with inheritance relationships.
- **WHY:** Python evaluates except clauses linearly from top to bottom and executes the first clause whose type is the raised exception or any of its base classes, skipping all subsequent clauses and rendering downstream subclass handlers like ZeroDivisionError permanently unreachable.
- **PROOF:** In try: 5 / 0 except Exception: ... except ZeroDivisionError: ..., the ZeroDivisionError branch is unreachable dead code because ZeroDivisionError subclasses Exception. ([source](https://github.com/quantifiedcode/python-anti-patterns/blob/master/src/correctness/bad_except_clauses_order.rst))

### `PROG-270` — python2_super_invocation (`PRIMARY`)
- **DON'T:** NEVER pass self as the first argument to Python 2.x super() instead of the child class type.
- **WHEN:** When calling super(ChildClass, self) in Python 2.x single-inheritance class methods.
- **WHY:** In Python 2.x, super() requires the current child class object as its first argument and the instance reference self as its second argument; swapping them to super(self, Square) causes Python to raise a TypeError at runtime and abort initialization.
- **PROOF:** Calling super(self, Square).__init__(length, length) inside Square.__init__ raises TypeError at runtime so print(s.area) never executes. ([source](https://github.com/quantifiedcode/python-anti-patterns/blob/master/src/correctness/bad_first_argument_given_to_super.rst))

### `PROG-271` — loop_else_semantics (`PRIMARY`)
- **DON'T:** NEVER attach an else clause to a Python for or while loop unless the loop body contains a break statement.
- **WHEN:** When using a loop-else construct to handle the not-found or fallback case after searching an iterable.
- **WHY:** Python executes a loop's else clause whenever the loop terminates normally by exhausting its sequence; without a break statement to exit early on a match, the sequence always becomes empty and the else block executes unconditionally on every run.
- **PROOF:** contains_magic_number(range(10), 5) without break prints both "This list contains the magic number" and "This list does NOT contain the magic number." ([source](https://github.com/quantifiedcode/python-anti-patterns/blob/master/src/correctness/else_clause_on_loop_without_a_break_statement.rst))

### `PROG-272` — context_manager_protocol (`PRIMARY`)
- **DON'T:** NEVER define a context manager __exit__ method without accepting the three exception arguments after self.
- **WHEN:** When implementing __enter__ and __exit__ on a Python class used in a with statement.
- **WHY:** Python's with-statement protocol invokes EXPRESSION.__exit__(exception_type, exception_value, traceback) on block exit; if __exit__ lacks those three parameters after self, the signature violates the context management protocol and __exit__ fails to run cleanup or handle exceptions such as ZeroDivisionError.
- **PROOF:** Python Language Reference context management protocol: Rectangle.__exit__ missing (exception_type, exception_value, traceback) is never called as expected when divide_by_zero triggers ZeroDivisionError. ([source](https://github.com/quantifiedcode/python-anti-patterns/blob/master/src/correctness/exit_must_accept_three_arguments.rst))

### `PROG-273` — object_initialization (`PRIMARY`)
- **DON'T:** NEVER return a computed value explicitly from a Python class __init__ method.
- **WHEN:** When implementing __init__ to initialize instance attributes on newly allocated Python objects.
- **WHY:** __init__ is invoked automatically solely to initialize instance state on newly allocated memory; adding an explicit return value like return self.area triggers an "Explicit return in __init__" error instead of delegating computed values to a method or @property.
- **PROOF:** Rectangle.__init__ executing return self.area triggers the "Explicit return in __init__" error and must be moved to a @property method. ([source](https://github.com/quantifiedcode/python-anti-patterns/blob/master/src/correctness/explicit_return_in_init.rst))

### `PROG-274` — future_imports (`PRIMARY`)
- **DON'T:** NEVER place a from __future__ import statement after any executable non-docstring statement in a module.
- **WHEN:** When enabling future-version language behavior such as division via __future__ imports in a Python module.
- **WHY:** Allowing __future__ mid-file would split a single module between incompatible old and new semantics (e.g., 8 / 7 yielding 1 before the import and 1.1428571428571428 after), so Python rejects non-leading __future__ imports with a SyntaxError and halts execution.
- **PROOF:** Placing print(8 / 7) before from __future__ import division raises SyntaxError and halts execution. ([source](https://github.com/quantifiedcode/python-anti-patterns/blob/master/src/correctness/future_import_is_not_the_first_statement.rst))

### `PROG-275` — method_decorators (`PRIMARY`)
- **DON'T:** NEVER define a parameterless or instance-independent method inside a class without @staticmethod or @classmethod.
- **WHEN:** When adding utility or class-level logic inside a Python class definition that does not reference self.
- **WHY:** A method without self or cls and without @staticmethod or @classmethod creates an ambiguous definition flagged as "Method could be a function" because Python cannot treat it cleanly as a static helper or a classmethod receiving cls.
- **PROOF:** Rectangle.area(width, height) without @staticmethod and Rectangle.print_class_name() without @classmethod and cls raise "Method could be a function". ([source](https://github.com/quantifiedcode/python-anti-patterns/blob/master/src/correctness/method_could_be_a_function.rst))

### `PROG-276` — method_binding_parameters (`PRIMARY`)
- **DON'T:** NEVER omit the explicit self or cls first parameter when defining Python instance methods or @classmethod methods.
- **WHEN:** When writing an instance method or @classmethod that accesses instance or class attributes in Python.
- **WHY:** Python does not inject implicit instance or class references into method bodies behind the scenes; omitting self or cls leaves self or cls undefined inside the method body and breaks attribute/class lookup.
- **PROOF:** Defining def area(): return self.area or @classmethod def print_class_name(): print(cls) leaves self and cls undefined inside the method body. ([source](https://github.com/quantifiedcode/python-anti-patterns/blob/master/src/correctness/method_has_no_argument.rst))

### `PROG-277` — python2_super_arguments (`PRIMARY`)
- **DON'T:** NEVER call zero-argument super() in Python 2.x code instead of passing the child class and self.
- **WHEN:** When invoking parent methods via super() in Python 2.x or codebases targeting Python 2.x compatibility.
- **WHY:** Python 2.x super() requires at least one argument (the child class type, plus self for bound access); invoking zero-argument super() raises a TypeError at runtime and prevents the parent initializer from running.
- **PROOF:** PyLint E1004 (missing-super-argument): super().__init__(length, length) in Square.__init__ raises TypeError at runtime in Python 2.x. ([source](https://github.com/quantifiedcode/python-anti-patterns/blob/master/src/correctness/missing_argument_to_super.rst))

### `PROG-278` — mutable_default_arguments (`PRIMARY`)
- **DON'T:** NEVER use a mutable list or dictionary literal as a default parameter value in a Python function definition.
- **WHEN:** When a function parameter defaults to an empty container meant to be fresh on each call.
- **WHY:** Python creates a single persistent list or dictionary object once and reuses that same object across every subsequent call that omits the argument, causing mutations from prior calls to accumulate and leak into future calls.
- **PROOF:** def append(number, number_list=[]): accumulates state across calls: append(5) returns [5], append(7) returns [5, 7], and append(2) returns [5, 7, 2]. ([source](https://github.com/quantifiedcode/python-anti-patterns/blob/master/src/correctness/mutable_default_value_as_argument.rst))

### `PROG-279` — bare_except_clauses (`PRIMARY`)
- **DON'T:** NEVER write a bare except: clause without specifying explicit exception types in Python.
- **WHEN:** When guarding operations like division with try-except blocks to handle specific runtime failures.
- **WHY:** An untyped except: catches unrelated programming errors (such as passing a string to division and raising TypeError) alongside the anticipated failure (ZeroDivisionError), silently masking bugs and discarding all exception type and argument diagnostics.
- **PROOF:** In divide(a, b), bare except: result = None hides TypeError when b is a string alongside ZeroDivisionError, losing e.args and error identity. ([source](https://github.com/quantifiedcode/python-anti-patterns/blob/master/src/correctness/no_exception_type_specified.rst))

### `PROG-280` — django_path_settings (`PRIMARY`)
- **DON'T:** DO NOT use backslashes (`\`) in Django path settings (`STATICFILES_DIRS`, `TEMPLATE_DIRS`, `DATABASES[...]['NAME']`, or `FIXTURE_DIRS`), even on Windows.
- **WHEN:** Configuring filesystem path settings in Django `settings.py`, including deployments running on Windows hosts.
- **WHY:** Django explicitly requires forward slashes (`/`) across these path settings regardless of OS; using Windows-style backslashes violates Django's settings contract and breaks template, fixture, static file, and database path resolution.
- **PROOF:** Django Settings documentation (`TEMPLATE_DIRS`, `FIXTURE_DIRS`, `STATICFILES_DIRS`, `HOST`) documented in `quantifiedcode/python-anti-patterns` (`not_using_forward_slashes.rst`). ([source](https://github.com/quantifiedcode/python-anti-patterns/blob/master/src/django/all/correctness/not_using_forward_slashes.rst))

### `PROG-281` — django_model_fields (`PRIMARY`)
- **DON'T:** NEVER define nullable boolean columns using `models.NullBooleanField()` in Django models; use `models.BooleanField(null=True)` instead.
- **WHEN:** Authoring or maintaining Django database models on Django 2.1+ that require a tri-state boolean (`True`, `False`, `NULL`).
- **WHY:** `models.NullBooleanField()` was superseded by `BooleanField(null=True)` in Django 2.1, deprecated in Django 3.1, and completely removed in Django 4.0, causing `AttributeError` failures and broken migrations on any Django 4.0+ upgrade.
- **PROOF:** Django 3.1 Model Field Reference (`NullBooleanField` deprecation and Django 4.0 removal), documented in `quantifiedcode/python-anti-patterns` (`using_null_boolean_field.rst`). ([source](https://github.com/quantifiedcode/python-anti-patterns/blob/master/src/django/all/correctness/using_null_boolean_field.rst))

### `PROG-282` — django_orm_projections (`PRIMARY`)
- **DON'T:** NEVER iterate over an unprojected `Model.objects.all()` QuerySet when your view or loop only reads a small subset of model fields.
- **WHEN:** Querying Django models that contain many columns or millions of rows when only specific fields (e.g., `car.make`) are needed.
- **WHY:** Evaluating a standard Django QuerySet emits `SELECT <all columns>` and caches every column of every matching row in memory upon iteration, inflating database I/O, network transfer, and view latency instead of restricting SQL projection via `.values()` or `.values_list()`.
- **PROOF:** Django ORM `SELECT make, model, wheels, ... FROM vehicles_cars` full-column fetch analysis in `quantifiedcode/python-anti-patterns` (`inefficient_database_queries.rst`). ([source](https://github.com/quantifiedcode/python-anti-patterns/blob/master/src/django/all/performance/inefficient_database_queries.rst))

### `PROG-283` — django_host_header_security (`PRIMARY`)
- **DON'T:** NEVER leave `ALLOWED_HOSTS` empty (`[]`) or unset in Django `settings.py` when `DEBUG = False` in production.
- **WHEN:** Deploying a Django application with `DEBUG = False` behind web servers or reverse proxies handling external HTTP requests.
- **WHY:** Without an explicit `ALLOWED_HOSTS` allowlist when `DEBUG = False`, attackers can send requests with forged HTTP `Host` headers to poison web caches and inject malicious domain links into generated password-reset emails.
- **PROOF:** Django Settings documentation (`ALLOWED_HOSTS`) host-header cache and password-reset poisoning mechanism in `quantifiedcode/python-anti-patterns` (`allowed_hosts_setting_missing.rst`). ([source](https://github.com/quantifiedcode/python-anti-patterns/blob/master/src/django/all/security/allowed_hosts_setting_missing.rst))

### `PROG-284` — django_secret_management (`PRIMARY`)
- **DON'T:** NEVER hardcode Django's `SECRET_KEY` literal inside `settings.py`, commit it to source control, or reuse the production key outside production.
- **WHEN:** Configuring `SECRET_KEY` in a Django project stored in version control or deployed across dev, staging, and production environments.
- **WHY:** Publishing `SECRET_KEY` in `settings.py` or sharing it outside production allows anyone with repository or non-production environment access to extract the signing key, compromising cryptographic protections that rely on it; load it at runtime via `os.environ['SECRET_KEY']` or a restricted file.
- **PROOF:** Django Deployment Checklist (`SECRET_KEY` exposure rule) documented in `quantifiedcode/python-anti-patterns` (`django_secrect_key_published.rst`). ([source](https://github.com/quantifiedcode/python-anti-patterns/blob/master/src/django/all/security/django_secrect_key_published.rst))

### `PROG-285` — django_static_media_isolation (`PRIMARY`)
- **DON'T:** NEVER point `STATIC_ROOT` and `MEDIA_ROOT` to the same filesystem directory in Django `settings.py`.
- **WHEN:** Configuring `STATIC_ROOT` and `MEDIA_ROOT` for a Django application that serves both collected static assets and user-uploaded media files.
- **WHY:** Sharing one directory between `STATIC_ROOT` and `MEDIA_ROOT` mixes trusted static assets with untrusted user uploads—recreating Django's legacy `MEDIA_ROOT` static-fallback security exposure—and triggers Django's built-in validation checks to reject the configuration.
- **PROOF:** Django Settings documentation (`MEDIA_ROOT` vs `STATIC_ROOT` validation and security implications) in `quantifiedcode/python-anti-patterns` (`same_value_for_media_root_and_static_root.rst`). ([source](https://github.com/quantifiedcode/python-anti-patterns/blob/master/src/django/all/security/same_value_for_media_root_and_static_root.rst))

### `PROG-286` — django_settings_configuration (`PRIMARY`)
- **DON'T:** NEVER assign identical URL prefixes to STATIC_URL and MEDIA_URL in Django settings.py.
- **WHEN:** When configuring static asset and user-uploaded media serving in a Django project settings module.
- **WHY:** Pointing both STATIC_URL and MEDIA_URL to the same path (such as /static) violates Django's required separation between application static files and user-uploaded media, causing URL routing and security boundary collisions between STATIC_ROOT and MEDIA_ROOT assets.
- **PROOF:** quantifiedcode/python-anti-patterns src/django/all/security/same_value_for_media_url_and_static_url.rst and Django 1.8 Settings Documentation (MEDIA_URL and MEDIA_ROOT) ([source](https://github.com/quantifiedcode/python-anti-patterns/blob/master/src/django/all/security/same_value_for_media_url_and_static_url.rst))

### `PROG-289` — python_module_imports (`PRIMARY`)
- **DON'T:** NEVER use wildcard imports of the form from module import * in Python source files.
- **WHEN:** When importing functions, classes, or constants from standard library or third-party modules into a module namespace.
- **WHY:** Wildcard imports dump an unbounded, opaque set of symbols into the importing module's namespace, preventing Python static validators from detecting undefined names and obscuring which module actually defines any given symbol.
- **PROOF:** quantifiedcode/python-anti-patterns src/maintainability/from_module_import_all_used.rst (from math import * defeating validator undefined-name checks) ([source](https://github.com/quantifiedcode/python-anti-patterns/blob/master/src/maintainability/from_module_import_all_used.rst))

### `PROG-290` — python_module_imports (`PRIMARY`)
- **DON'T:** DO NOT use bare from module import Name when the imported identifier collides with a built-in or existing local symbol.
- **WHEN:** When importing module-specific symbols whose names match built-ins or other objects in scope, such as asyncio.TimeoutError.
- **WHY:** Direct symbol binding silently overwrites or collides with the existing name in the current module namespace and strips away the parent module context at call sites, whereas importing the module (or an alias like import multiprocessing as mp) keeps every reference qualified.
- **PROOF:** quantifiedcode/python-anti-patterns src/maintainability/from_module_import_all_used.rst (from asyncio import TimeoutError name collision example) ([source](https://github.com/quantifiedcode/python-anti-patterns/blob/master/src/maintainability/from_module_import_all_used.rst))

### `PROG-291` — python_resource_management (`PRIMARY`)
- **DON'T:** NEVER open files with a bare open() call and a trailing manual f.close() instead of a with context manager.
- **WHEN:** When reading or writing files in Python 2.5+ where operations between open() and close() can raise exceptions.
- **WHY:** If any exception (such as ZeroDivisionError) is raised before the manual f.close() line is reached, execution exits the block without closing the handle, bypassing __exit__() cleanup and causing file handle/memory leaks or file corruption.
- **PROOF:** quantifiedcode/python-anti-patterns src/maintainability/not_using_with_to_open_files.rst and effbot "Understanding Python's with statement" ([source](https://github.com/quantifiedcode/python-anti-patterns/blob/master/src/maintainability/not_using_with_to_open_files.rst))

### `PROG-292` — python_error_handling (`PRIMARY`)
- **DON'T:** NEVER return None as an error sentinel from a function whose normal return contract is a value type like str, list, tuple, or dict.
- **WHEN:** When a function encounters invalid arguments, a failed precondition (such as a wrong password), or a runtime failure.
- **WHY:** Returning mixed types forces every caller into defensive is None / type checks before operating on the result; if a caller omits the check, None propagates into downstream string formatting or container operations instead of failing explicitly via an exception like ValueError.
- **PROOF:** quantifiedcode/python-anti-patterns src/maintainability/returning_more_than_one_variable_type_from_function_call.rst (get_secret_code returning None vs raising ValueError) ([source](https://github.com/quantifiedcode/python-anti-patterns/blob/master/src/maintainability/returning_more_than_one_variable_type_from_function_call.rst))

### `PROG-293` — python_state_management (`PRIMARY`)
- **DON'T:** NEVER share or mutate state across functions using module-level variables modified via the global statement.
- **WHEN:** When multiple functions (such as geometry or state-computing routines) read and overwrite shared module variables.
- **WHY:** Mutating globals inside functions creates hidden cross-call side effects where one function acts on a global before another sets it or silently overwrites values read elsewhere (as when area(3, 4) permanently alters global WIDTH and HEIGHT), forcing readers to trace every function and module.
- **PROOF:** quantifiedcode/python-anti-patterns src/maintainability/using_the_global_statement.rst (area/perimeter mutating global WIDTH and HEIGHT) ([source](https://github.com/quantifiedcode/python-anti-patterns/blob/master/src/maintainability/using_the_global_statement.rst))

### `PROG-294` — python2_memory_performance (`PRIMARY`)
- **DON'T:** NEVER call .items() to iterate over large dictionaries in Python 2.x when .iteritems() is available.
- **WHEN:** When running loops over large dictionaries (such as millions of entries) under Python 2.x.
- **WHY:** In Python 2.x, dict.items() eagerly materializes and stores the entire list of (key, value) pairs in memory (~1.6 GB for a 10M-entry dict) before the for loop can even begin iterating, whereas PEP 234 iterator-based dict.iteritems() streams pairs lazily using roughly 50% less memory (~800 MB).
- **PROOF:** PEP 234 (Iterators) and quantifiedcode/python-anti-patterns src/performance/not_using_iteritems_to_iterate_large_dict.rst (~1.6GB items() vs ~800MB iteritems() on 10M-entry dict) ([source](https://github.com/quantifiedcode/python-anti-patterns/blob/master/src/performance/not_using_iteritems_to_iterate_large_dict.rst))

### `PROG-295` — python_data_structures (`PRIMARY`)
- **DON'T:** NEVER use key in list for membership testing on collections when a set or dict lookup can be used instead.
- **WHEN:** When checking whether a target value exists inside a collection of n items, especially inside loops or on large collections.
- **WHY:** Evaluating key in list performs an O(n) linear scan that iterates through the list and compares elements one by one until a match or the end is reached, whereas converting the collection to a set or dict enables direct hash-based lookup without iterating through every item.
- **PROOF:** quantifiedcode/python-anti-patterns src/performance/using_key_in_list_to_check_if_key_is_contained_in_a_list.rst (O(n) linear scan vs direct set lookup) ([source](https://github.com/quantifiedcode/python-anti-patterns/blob/master/src/performance/using_key_in_list_to_check_if_key_is_contained_in_a_list.rst))

### `PROG-296` — python_code_execution_security (`PRIMARY`)
- **DON'T:** NEVER dynamically execute strings containing Python source code via the exec statement or function.
- **WHEN:** When logic can be expressed as normal Python functions or structured control flow instead of runtime string evaluation.
- **WHY:** Composing strings of Python code and passing them to exec enables arbitrary runtime code execution, creating security exposure while defeating static analysis, readability, and unit testability compared to direct function definitions.
- **PROOF:** PyLint W0122 (exec-used) and Python 2 Language Reference ("The exec statement") via quantifiedcode/python-anti-patterns src/security/use_of_exec.rst ([source](https://github.com/quantifiedcode/python-anti-patterns/blob/master/src/security/use_of_exec.rst))

### `PROG-297` — singleton_pattern_abuse (`PRIMARY`)
- **DON'T:** DO NOT implement application-wide single-instance caches or managers using the Singleton design pattern (private constructor, global static accessor, implicit program-exit lifetime).
- **WHEN:** Designing an application component such as a config store or server-state cache where only one instance is needed at runtime.
- **WHY:** Hiding the constructor behind a global static accessor prevents using interfaces or subclassing, couples every consumer to concrete global state, blocks test faking/mocking, and forces extensive locking if mutable state is accessed concurrently.
- **PROOF:** SoftwareEngineering.SE 'So Singletons are bad, then what?' (+903): thick-client server-state cache implemented as a Singleton manager breaks abstract/interface substitution, subclassing, and unit-test mocking. ([source](https://softwareengineering.stackexchange.com/questions/40373/so-singletons-are-bad-then-what))

### `PROG-298` — tramp_data_coupling (`PRIMARY`)
- **DON'T:** DO NOT pass 'tramp data' parameters verbatim through intermediate functions in a multi-layer call chain solely to feed a deeply nested callee.
- **WHEN:** Refactoring away global variables or hardcoded constants across a legacy call stack of three or more intermediate functions.
- **WHY:** Threading unused parameters through intermediaries couples unrelated method signatures to distant data semantics, pollutes intermediate namespaces with extra type imports, and rigidifies the entire call chain against refactoring.
- **PROOF:** SoftwareEngineering.SE 'Is there a name for the (anti-) pattern of passing parameters that will only be used several levels deep in the call chain?' (+229): higherlevel(newParam)->level1(newParam)->level2(newParam)->level3(newParam) global-removal refactor. ([source](https://softwareengineering.stackexchange.com/questions/335005/is-there-a-name-for-the-anti-pattern-of-passing-parameters-that-will-only-be))

### `PROG-299` — magic_strings (`PRIMARY`)
- **DON'T:** NEVER pass raw, unvalidated 'magic string' literals across function boundaries to select behaviors or represent discrete domain variants in compiled languages.
- **WHEN:** Implementing branching logic, state identifiers, or API options in compiled codebases where valid values belong to a known finite set.
- **WHY:** Compilers cannot verify string contents against valid variants, so typos like 'barr' silently fail at runtime, callers cannot discover valid inputs without reading the implementation, and global Find & Replace corrupts unrelated sites that coincidentally share the literal.
- **PROOF:** SoftwareEngineering.SE 'What is wrong with magic strings?' (+273): passing func("barr") instead of func("bar") bypasses compile-time validation and breaks under global Find & Replace collisions. ([source](https://softwareengineering.stackexchange.com/questions/365339/what-is-wrong-with-magic-strings))

### `PROG-300` — exceptions_as_control_flow (`PRIMARY`)
- **DON'T:** NEVER throw exceptions to drive normal finite-state-machine transitions or expected MVC controller routing instead of returning a result value.
- **WHEN:** Designing state machines, telephony handlers, or MVC controller action methods that route execution based on valid user inputs.
- **WHY:** Exceptions are designed to abort when a routine lacks context to handle an anomaly or must prevent data corruption; using them for expected transitions forces callers to intercept non-error control paths via catch blocks and obscures actual failure handling.
- **PROOF:** SoftwareEngineering.SE 'Are exceptions as control flow considered a serious antipattern?' (+195): telephony FSM and MVC void action methods throwing StateTransitionException instead of returning a ViewResult. ([source](https://softwareengineering.stackexchange.com/questions/189222/are-exceptions-as-control-flow-considered-a-serious-antipattern-if-so-why))

### `PROG-301` — exception_swallowing (`PRIMARY`)
- **DON'T:** NEVER catch and swallow bug-induced ('boneheaded') exceptions or fatal runtime errors like OutOfMemory inside business logic to simulate graceful degradation.
- **WHEN:** Writing server-side request handlers or enterprise services that already sit behind a framework thread-isolation boundary or load balancer.
- **WHY:** Suppressing bug-induced exceptions converts loud, immediately detectable failures into silent wrong answers or corrupted state with severe downstream financial impact, whereas letting the request crash allows the framework or load balancer to return a safe HTTP 500.
- **PROOF:** SoftwareEngineering.SE 'Why should boneheaded exceptions not be caught, especially in server code?' (+246): enterprise server failure analysis referencing Eric Lippert's 'Vexing exceptions' and Spring/load-balancer 500 propagation. ([source](https://softwareengineering.stackexchange.com/questions/403318/why-should-boneheaded-exceptions-not-be-caught-especially-in-server-code))

### `PROG-302` — utility_module_hygiene (`PRIMARY`)
- **DON'T:** DO NOT dump unrelated, single-use functions or static methods with mutable static state into a catch-all 'helpers' or 'utils' file.
- **WHEN:** Extracting shared transformations (object key omission, string formatting, URL construction) into utility modules across JS, Java, or C# projects.
- **WHY:** Unthemed helper files accumulate dead or single-use functions into an unnavigable 'kitchen drawer', and storing static state inside static utility methods breaks referential transparency, destroying testability and safe reuse.
- **PROOF:** SoftwareEngineering.SE 'Is putting general-use functions in a helpers file an anti-pattern or code smell?' (+102): 'kitchen drawer' utility-file degradation contrasted with pure, tightly themed classes like Java/C# Math. ([source](https://softwareengineering.stackexchange.com/questions/422907/is-putting-general-use-functions-in-a-helpers-file-an-anti-pattern-or-code-sme))

### `PROG-303` — dependency_bloat (`PRIMARY`)
- **DON'T:** DO NOT import, configure, and write type adapters for an entire external framework or library solely to replace two lines of straightforward business logic.
- **WHEN:** Deciding whether to pull in an external library or framework for a small, self-contained transformation or utility operation.
- **WHY:** Instantiating a heavy framework, converting domain types to its interface, and maintaining the dependency adds disproportionate configuration complexity and upgrade liability compared to owning two transparent lines of local code.
- **PROOF:** SoftwareEngineering.SE 'What's the name of the antipattern opposite to reinventing the wheel?' (+51): Golden Hammer / xkcd 801 dependency bloat wrapping two lines of logic under heavy abstraction layers. ([source](https://softwareengineering.stackexchange.com/questions/347328/whats-the-name-of-the-antipattern-opposite-to-reinventing-the-wheel))

### `PROG-304` — database_retry_loops (`PRIMARY`)
- **DON'T:** NEVER wrap a failing database connection call in an unbounded retry loop like while(!$conn) to paper over connection timeouts or pool exhaustion.
- **WHEN:** Handling database connection failures or timeouts in client/server code when the database server is near or at its connection limit.
- **WHY:** Brute-force retrying without backoff or error diagnosis piles new connection attempts onto an already saturated database server, exacerbating connection-pool exhaustion while masking the root cause of the timeouts.
- **PROOF:** SoftwareEngineering.SE 'Which things instantly ring alarm bells when looking at code?' (+129): production PHP snippet `while(!$conn) { $conn = mysql_connect(...); }` hammering an overloaded MySQL instance. ([source](https://softwareengineering.stackexchange.com/questions/14297/which-things-instantly-ring-alarm-bells-when-looking-at-code))

### `PROG-305` — code_comment_hygiene (`PRIMARY`)
- **DON'T:** NEVER write inline comments that merely paraphrase what the code syntax executes, and NEVER modify an algorithm without updating or removing its accompanying rationale comment.
- **WHEN:** Authoring or refactoring non-trivial algorithms, performance optimizations, or decision branches in shared codebases.
- **WHY:** Comments describing mechanics duplicate readable code without explaining intent, and leaving old rationale comments intact after swapping or fixing an algorithm creates stale comments that actively deceive future maintainers about why the code behaves as it does.
- **PROOF:** SoftwareEngineering.SE 'Comments are a code smell' (+166): analysis of how redundant 'what' comments add noise while unmaintained comments after algorithm edits become misleading stale artifacts. ([source](https://softwareengineering.stackexchange.com/questions/1/comments-are-a-code-smell))

### `PROG-306` — eav_schema_design (`PRIMARY`)
- **DON'T:** DO NOT model core or frequently queried relational domain attributes with an Entity-Attribute-Value (EAV) schema instead of standard typed columns.
- **WHEN:** Designing relational database tables for entities like products that share common queryable attributes alongside sparse per-category properties.
- **WHY:** Storing attributes as generic key-value rows destroys relational query optimization, causing severe performance collapse on multi-attribute or ill-defined queries while enabling ad-hoc data practices that overwhelm subsequent maintainers.
- **PROOF:** SoftwareEngineering.SE 'EAV - is it really bad in all scenarios?' (+124): e-commerce product catalog analysis noting severe query degradation on ill-defined queries and maintainability collapse. ([source](https://softwareengineering.stackexchange.com/questions/93124/eav-is-it-really-bad-in-all-scenarios))

### `PROG-307` — output_parameter_mutation (`PRIMARY`)
- **DON'T:** NEVER mutate incoming method parameters to act as 'output arguments' in object-oriented languages when the method can return the constructed or converted result directly.
- **WHEN:** Writing object-oriented converters, mappers, or helper methods in languages like Java that support returning rich objects directly.
- **WHY:** Callers assume function arguments are read-only inputs; mutating an argument in place forces every reader to inspect the callee signature and body to track hidden side effects, causing cognitive breaks and unexpected aliasing bugs.
- **PROOF:** SoftwareEngineering.SE 'Is modifying an incoming parameter an antipattern?' (+94): Java converter `void MyObject2OtherObject(MyObject mo, OtherObject oo)` flagged against Clean Code output-argument rules. ([source](https://softwareengineering.stackexchange.com/questions/245767/is-modifying-an-incoming-parameter-an-antipattern))

### `PROG-308` — field_scope_abuse (`PRIMARY`)
- **DON'T:** NEVER declare an instance field on a class merely to share temporary scratch state across methods when the value does not persist between calls.
- **WHEN:** Writing class methods in stateful OOP languages like Java where multiple methods temporarily instantiate and use the same helper type.
- **WHY:** Promoting local variables to instance fields makes methods non-reentrant under recursion or multithreading, leaks stale state across calls if reinitialization is omitted, bloats every instance's memory footprint, and forces readers to audit all methods for aliasing.
- **PROOF:** SoftwareEngineering.SE 'Name for this antipattern? Fields as local variables' (+89): Java class `Foo` storing `private Bar bar` and clearing `bar = null` in `MethodA` and `MethodB`. ([source](https://softwareengineering.stackexchange.com/questions/163163/name-for-this-antipattern-fields-as-local-variables))

### `PROG-309` — orm_impedance_mismatch (`PRIMARY`)
- **DON'T:** NEVER adopt an Object-Relational Mapper (ORM) as a substitute for understanding the underlying relational database's data types, transactions, integrity constraints, and contention semantics.
- **WHEN:** Using an ORM to bridge object-oriented application code with a relational database in production systems.
- **WHY:** Fundamental object-relational impedance mismatch in data types, structural integrity, manipulation, and transaction semantics means ignoring database mechanics causes subtle data-integrity, locking, and query-performance failures that the ORM abstraction cannot hide.
- **PROOF:** SoftwareEngineering.SE 'Is ORM an Anti-Pattern?' (+93): analysis of object-relational impedance mismatch across types, integrity, transactions, and contention. ([source](https://softwareengineering.stackexchange.com/questions/120321/is-orm-an-anti-pattern))

### `PROG-310` — idempotent_api_naming (`PRIMARY`)
- **DON'T:** NEVER name an idempotent check-and-act operation with an unconditional action verb like startHttpServer instead of ensureHttpServerIsRunning or makeSureHttpServerIsRunning.
- **WHEN:** Exposing high-level API methods that inspect current state and perform an initialization or startup step only if not already active.
- **WHY:** An imperative name like `startHttpServer` signals to callers that each invocation spawns a new server—prompting redundant external state-tracking—while hiding that the operation may return before asynchronous startup has fully stabilized.
- **PROOF:** SoftwareEngineering.SE 'Term (or pattern?) for Do something if it's not already done' (+128): colleague dispute over `startHttpServer` silently no-oping when a server is already running. ([source](https://softwareengineering.stackexchange.com/questions/356347/term-or-pattern-for-do-something-if-its-not-already-done))

### `PROG-320` — filesystem_documentation_and_lore (`PRIMARY`)
- **DON'T:** DO NOT trust Linux filesystem manpages, outdated mailing-list posts, or folk beliefs about POSIX to determine crash-ordering guarantees.
- **WHEN:** Designing file persistence protocols or debugging crash-consistency edge cases using manpages or web-archived kernel discussions.
- **WHY:** The ext manpage literally cites 'rumour' for data=writeback and omits required fsync barriers, kernel behavior shifts over time (e.g., Linux 2.4 vs 2.6+ fsync around 2008), and developers routinely assert false 'POSIX forbids that' claims without spec backing.
- **PROOF:** Dan Luu ('Files are hard') quoting the ext manpage ('rumoured to be the highest-throughput option'), 2005 OS X vs Linux fsync myths, and OSDI '14 developer pushback. ([source](https://danluu.com/file-consistency/))

### `PROG-321` — crash_consistency_testing (`PRIMARY`)
- **DON'T:** DO NOT treat clean unit/integration tests or the absence of violations in trace runs as proof that your file persistence code is crash-safe.
- **WHEN:** Validating databases, version control, or stateful services that rely on POSIX file APIs for durability across crashes.
- **WHY:** Crash-consistency failures are infrequent and non-deterministic like concurrency races, and block-trace checkers can only falsify properties rather than prove them; Pillai et al. (OSDI '14) found crash bugs in LevelDB, HDFS, ZooKeeper, and Git despite heavy testing.
- **PROOF:** Dan Luu ('Files are hard' and Deconstruct 2019 talk) citing Pillai et al. (OSDI '14) finding crash-consistency bugs in LevelDB, HDFS, ZooKeeper, LMDB, and Git (with only SQLite in one mode passing). ([source](https://danluu.com/deconstruct-files/))

### `PROG-322` — storage_abstraction_portability (`PRIMARY`)
- **DON'T:** NEVER assume the OS kernel's file API hides behavioral differences across filesystems for storage or file-syncing applications.
- **WHEN:** Choosing which filesystems to officially support for data-critical desktop, sync, or storage software on Linux.
- **WHY:** File API semantics are a leaky abstraction with radically different atomicity, ordering, and error behaviors across ext2, ext3, ext4, btrfs, and xfs; supporting arbitrary filesystems multiplies silent corruption modes, forcing teams like Dropbox to restrict Linux support to ext4.
- **PROOF:** Dan Luu (Deconstruct 2019 'Files are fraught with peril') analyzing Dropbox dropping support for all Linux filesystems except ext4. ([source](https://danluu.com/deconstruct-files/))

### `PROG-330` — high_friction_compliance_bypass (`PRIMARY`)
- **DON'T:** DO NOT design deployment or safety-compliance gates around tedious, inefficient manual steps that engineers can easily circumvent.
- **WHEN:** When enforcing operational controls such as config pushes, code deploys, or multi-person verification procedures.
- **WHY:** Rules perceived as stupid and slow are routinely skipped under pressure (e.g., force-pushing bad configs), causing minor rule violations and latent discrepancies to accumulate unnoticed until multiple lapses coalesce into an outage.
- **PROOF:** Dan Luu ('Normalization of Deviance in Software', danluu.com/wat/) connects Banja's newborn-medication two-nurse password bypasses to technical postmortems starting with a programmer force-pushing a bad config or code because the required workflow was inefficient. ([source](https://danluu.com/wat/))

### `PROG-331` — hardware_vendor_bug_hoarding (`PRIMARY`)
- **DON'T:** DO NOT withhold hardware bug reports from vendors and maintain private firmware forks to prevent competitors from getting the fixes.
- **WHEN:** When discovering hardware or firmware defects in vendor-supplied infrastructure components.
- **WHY:** Avoiding upstream vendor bug reports forces your team to pull raw firmware and maintain private, out-of-tree patches indefinitely, multiplying maintenance complexity and operational risk for negligible competitive protection.
- **PROOF:** Dan Luu ('Normalization of Deviance in Software', danluu.com/wat/) cites an infrastructure team so secretive they refused to report hardware bugs to their vendor—requesting the firmware to patch bugs themselves—so competitors could not use upstream fixes. ([source](https://danluu.com/wat/))

### `PROG-332` — research_paper_omitted_tweaks (`PRIMARY`)
- **DON'T:** DO NOT omit essential stabilizing parameters or implementation 'tweaks' from published technical papers to protect proprietary advantages.
- **WHEN:** When publishing algorithms, systems designs, or empirical results to the broader engineering or academic community.
- **WHY:** Withholding the stabilizing tweaks turns a published technique into an unstable, unreproducible artifact, wasting external practitioners' time and eroding trust in the organization's technical publications.
- **PROOF:** Dan Luu ('Normalization of Deviance in Software', danluu.com/wat/) describes external engineers trying to reproduce a company's published algorithm and encountering unusual instability, only to be told by an author that undisclosed 'tweaks' were left out of the paper. ([source](https://danluu.com/wat/))

### `PROG-333` — b2b_infrastructure_reliability_debt (`PRIMARY`)
- **DON'T:** DO NOT keep startup-era product-growth-only reliability shortcuts (yielding ~2 9s availability) once customers depend on your platform.
- **WHEN:** When an engineering organization scales past initial product growth into a platform where customer operations halt during downtime.
- **WHY:** Early growth-first shortcuts leave infrastructure stuck at 99% ('2 9s') availability long after reaching billion-dollar scale, halting dependent customer businesses during outages and burning out experienced ops hires who leave when they cannot reform the culture.
- **PROOF:** Dan Luu ('Normalization of Deviance in Software', danluu.com/wat/) observes multiple $1B+ infrastructure-selling companies stuck at 2 9s of reliability from lingering early-growth habits, forcing dependent customers to pause operations during outages and driving veteran ops hires from Google/Amazon to quit. ([source](https://danluu.com/wat/))

### `PROG-334` — penny_wise_tooling_bottlenecks (`PRIMARY`)
- **DON'T:** DO NOT subject hundred-dollar equipment or tooling requests from high-leverage engineering teams to months-long procurement denials.
- **WHEN:** When small, high-leverage engineering teams manage multi-hundred-million-dollar budgets or billion-dollar business impact.
- **WHY:** Blocking or delaying trivial hundred-dollar purchases creates severe friction and slows down teams whose time is worth orders of magnitude more, turning penny-pinching approval bureaucracy into a massive opportunity-cost drain.
- **PROOF:** Dan Luu ('Normalization of Deviance in Software', danluu.com/wat/) reports working on a four-person effort with a multi-hundred-million-dollar budget and $1B/year impact where requests costing hundreds of dollars routinely took months or were denied. ([source](https://danluu.com/wat/))

### `PROG-335` — passive_process_enforcement (`PRIMARY`)
- **DON'T:** DO NOT rely solely on reminders, speeches, or documentation to enforce reliability and security practices that guard against rare catastrophes.
- **WHEN:** When rolling out security, testing, or operational hygiene standards to protect against low-probability, high-severity failures.
- **WHY:** Humans consistently rationalize taking shortcuts against rare catastrophic events; passive reminders and essays are easily ignored, whereas structural enforcement gates like mandatory code review compel compliance and measurably reduce incidents.
- **PROOF:** Dan Luu ('Normalization of Deviance in Software', danluu.com/wat/) compares hospital hand-washing interventions—where signs help slightly but stationed observers forcing compliance save far more lives—to enforcing better engineering practices via mandatory code review. ([source](https://danluu.com/wat/))

### `PROG-336` — legacy_success_bias_against_security (`PRIMARY`)
- **DON'T:** DO NOT reject security or operational process reforms on the grounds that the company grew successfully without them.
- **WHEN:** When introducing security or reliability rigor into an established company that achieved early success with lax practices.
- **WHY:** Survivorship bias ('why change what worked?') fuels fierce political resistance to foundational safeguards, leaving growing systems exposed until catastrophic public security exploits or outages force a brutal, reactive overhaul.
- **PROOF:** Dan Luu ('Normalization of Deviance in Software', danluu.com/wat/) notes Microsoft circa 2003 faced vicious internal political pushback against top-down security mandates from people arguing the company reached its size without wasting time on security, until disastrous exploits forced change. ([source](https://danluu.com/wat/))

### `PROG-343` — erp_compensation_field_limits (`PRIMARY`)
- **DON'T:** NEVER hardcode narrow numeric precision or sub-billion upper bounds on ERP compensation, payroll, or financial ledger schemas.
- **WHEN:** When configuring database column widths, integer/decimal precision, or validation ceilings in HR, payroll, and ERP platforms.
- **WHY:** Assuming executive or specialist compensation cannot reach $1,000,000,000 causes fixed-width numeric fields and legacy ERP workflows to overflow or reject legitimate compensation entries during market spikes.
- **PROOF:** Twitter/X practitioner report ('The system can't handle a billion dollars') documenting how nine-to-ten-figure AI-boom compensation packages at Meta broke enterprise ERP systems. ([source](https://github.com/kdeldycke/awesome-falsehood))

### `PROG-345` — corporate_entity_name_validation (`PRIMARY`)
- **DON'T:** DO NOT assume corporate naming validation rules or formatting constraints are consistent between state incorporation registries and federal tax authorities.
- **WHEN:** When building business onboarding, KYC, or tax-filing integrations that validate or sync legal company names across state and federal agencies.
- **WHY:** Validation logic calibrated to one authority (such as Delaware state filings) rejects or corrupts valid legal names required by another (such as the IRS), causing automated filings and entity matching to fail.
- **PROOF:** Nathan Smith's 'Minutiae of company names' thread demonstrating how the company naming rules of the State of Delaware and the IRS do not intersect cleanly. ([source](https://github.com/kdeldycke/awesome-falsehood))

### `PROG-346` — cross_border_payment_iban_routing (`PRIMARY`)
- **DON'T:** DO NOT assume International Bank Account Numbers (IBAN) are universally issued or accepted across all countries in global payment pipelines.
- **WHEN:** When designing bank account collection forms, payout schemas, or validation gates for international B2B or consumer payments.
- **WHY:** Requiring an IBAN field or assuming global IBAN coverage blocks users and payouts in major jurisdictions outside the IBAN system, forcing manual workarounds or broken checkout flows.
- **PROOF:** The php-iban project's 'Falsehoods about IBANs' documentation ('International Bank Account Numbers are not international'). ([source](https://github.com/kdeldycke/awesome-falsehood))

### `PROG-347` — cldr_currency_date_ranges (`PRIMARY`)
- **DON'T:** NEVER assume a country's or territory's currency validity date ranges are mutually exclusive and non-overlapping in historical or current lookups.
- **WHEN:** When mapping a country code and transaction timestamp to a single active ISO currency via CLDR or financial reference tables.
- **WHY:** Revolts, invasions, constitutional changes, and phased currency transitions create overlapping legal tender windows, causing single-currency uniqueness assumptions or date-range lookups to crash or pick the wrong currency.
- **PROOF:** Unicode CLDR `supplementalData.xml` currency definitions showing overlapping currency validity date ranges caused by revolts, invasions, new constitutions, and slow planned adoption. ([source](https://github.com/kdeldycke/awesome-falsehood))

### `PROG-351` — civil_time_utc_storage (`PRIMARY`)
- **DON'T:** DO NOT blindly store all timestamps exclusively in UTC as a universal solution for civil, recurring, or future scheduled events.
- **WHEN:** When persisting future appointments, recurring local schedules, or civil dates across regions whose governments may alter DST or timezone rules.
- **WHY:** If a country changes its UTC offset or DST schedule after an event is persisted only in UTC, converting that stored instant back to local time shifts the appointment by an hour or more relative to the user's intended wall-clock time.
- **PROOF:** Jon Skeet's 'Storing UTC is not a silver bullet' and Zach Holman's 'UTC is Enough for everyone, right?' detailing production edge cases where UTC-only storage fails. ([source](https://github.com/kdeldycke/awesome-falsehood))

### `PROG-352` — astronomical_and_atomic_time_standards (`PRIMARY`)
- **DON'T:** DO NOT default to UTC when your system requires strict leap-second-free SI seconds or direct alignment with Earth's rotation; explicitly choose TAI, UT1, or UTC.
- **WHEN:** When architecting telemetry, scientific instrumentation, satellite/astronomy pipelines, or distributed clocks with strict physical time invariants.
- **WHY:** UTC compromises between atomic SI seconds and Earth rotation by inserting leap seconds; using UTC where continuous SI seconds (TAI) or true solar/Earth orientation (UT1) is needed introduces step discontinuities or angular drift.
- **PROOF:** Hacker News engineering breakdown 'How to choose between UT1, TAI and UTC' contrasting SI seconds, Earth rotation sync, and leap-second avoidance. ([source](https://github.com/kdeldycke/awesome-falsehood))

### `PROG-356` — dst_transition_edge_cases (`PRIMARY`)
- **DON'T:** NEVER write custom timezone or DST transition logic assuming local wall-clock times map 1-to-1 to instants or that timezones can be simplified away.
- **WHEN:** When scheduling jobs, billing windows, or UI date pickers across local Daylight Saving Time spring-forward or fall-back transitions.
- **WHY:** During DST transitions, some local wall-clock times never exist (skipped hour) while others occur twice (ambiguous repeated hour), causing custom offset math without IANA tzdb rules to crash, misbill, or double-fire scheduled jobs.
- **PROOF:** Zain Rizvi's 'Falsehoods about Time Zones' on DST transition edge cases, qntm's 'So You Want to Abolish Time Zones', and Erik Naggum's 'The Long, Painful History of Time'. ([source](https://github.com/kdeldycke/awesome-falsehood))

### `PROG-357` — geospatial_country_code_modeling (`PRIMARY`)
- **DON'T:** DO NOT derive currency, customs/import rules, utility/health eligibility, or passage rights solely from a location's country code.
- **WHEN:** Modeling regional billing, shipping/customs logic, or service eligibility from country-code lookups in international software.
- **WHY:** Enclaves and exclaves reside inside another country's borders, so currency, importing goods, utilities, health services, and passage rights depend on local host-nation arrangements rather than the sovereign country code.
- **PROOF:** Kevin Deldycke's awesome-falsehood Geography section documenting enclave and exclave realities where host-nation cooperation overrides parent country attributes. ([source](https://github.com/kdeldycke/awesome-falsehood))

### `PROG-358` — japanese_place_name_transliteration (`PRIMARY`)
- **DON'T:** DO NOT assume native speakers or automated kanji transliteration rules can reliably parse or predict Japanese place-name readings.
- **WHEN:** Building phonetic search, furigana generation, or address validation for Japanese geographic and municipal names.
- **WHY:** Japanese place names use specialized, irregular kanji readings that even native Japanese speakers struggle to read, causing naive dictionary or phonetic transliteration pipelines to misread or reject valid locations.
- **PROOF:** Kevin Deldycke's awesome-falsehood Geography section citing SoraNews24 ("Top 5 most insane kanji place names in Japan") on place-name kanji stumping Japanese natives. ([source](https://github.com/kdeldycke/awesome-falsehood))

### `PROG-360` — identity_family_schema_design (`PRIMARY`)
- **DON'T:** DO NOT enforce rigid binary gender, fixed parent counts, or single-household constraints when modeling human families and marriages in a database.
- **WHEN:** Designing relational schemas, HR/benefits workflows, or legal relationship tables for marriages and family units.
- **WHY:** Real-world families and marriages violate strict rules on gender pairing, parent count, naming, and household structure, causing rigid schemas to reject valid users or corrupt relationship records.
- **PROOF:** Kevin Deldycke's awesome-falsehood Human Identity section citing "Falsehoods about Families" (shkspr.mobi) and "Gay Marriage: The Database Engineering Perspective" (qntm.org). ([source](https://github.com/kdeldycke/awesome-falsehood))

### `PROG-366` — multilayer_character_encoding_pipelines (`PRIMARY`)
- **DON'T:** DO NOT pass text across chained ingestion, storage, and printing layers without enforcing explicit character-encoding contracts at every boundary.
- **WHEN:** Routing user-entered names or addresses through web forms, databases, APIs, and physical label/PDF printers.
- **WHY:** Each intermediate layer that guesses or re-encodes strings under a mismatched charset compounds corruption on top of earlier mis-decodings, producing irreversible multi-layered mojibake on downstream outputs like shipping labels.
- **PROOF:** Kevin Deldycke's awesome-falsehood Internationalization section citing "Ode to a shipping label" showing compounded multi-layer encoding corruption. ([source](https://github.com/kdeldycke/awesome-falsehood))

### `PROG-369` — international_phone_number_validation (`PRIMARY`)
- **DON'T:** DO NOT roll custom regexes or fixed-length validators to parse, format, or validate international phone numbers instead of using libphonenumber.
- **WHEN:** Implementing signup forms, SMS/2FA verification, or contact normalization for international phone numbers.
- **WHY:** International phone numbers defy static assumptions about length, delimiters, country prefixes, and subscriber semantics, causing custom regexes to block legitimate users or corrupt dialing formats that require `libphonenumber`'s maintained rule tables.
- **PROOF:** Kevin Deldycke's awesome-falsehood Phone Numbers section citing Google's `libphonenumber` and `FALSEHOODS.md` across Java, C++, JS, Python, PHP, C#, and Obj-C. ([source](https://github.com/kdeldycke/awesome-falsehood))

### `PROG-370` — postal_address_regex_antipattern (`PRIMARY`)
- **DON'T:** NEVER use regular expressions to parse, validate, or enforce structure on street and postal addresses.
- **WHEN:** Validating shipping forms, splitting street lines into components, or normalizing user-entered postal addresses.
- **WHY:** Street addresses do not follow a regular grammar and vary widely in format and component ordering, so regex patterns reject valid addresses or mis-extract street fields where locale-aware libraries like `libaddressinput` are needed.
- **PROOF:** Kevin Deldycke's awesome-falsehood Postal Addresses section citing SmartyStreets ("Regex and Postal Addresses") and Google's `libaddressinput`. ([source](https://github.com/kdeldycke/awesome-falsehood))

### `PROG-371` — international_address_schema_flexibility (`PRIMARY`)
- **DON'T:** NEVER require every deliverable physical destination to have a standard street name, house number, or postal code on global forms.
- **WHEN:** Designing global checkout, delivery, or KYC onboarding forms expecting structured street numbers and street names.
- **WHY:** Regions like Costa Rica rely on landmark- and history-based descriptions instead of numbered streets, and rural mail (such as an Icelandic farm reached via a hand-drawn map) can be delivered with no street address at all, so rigid field requirements lock out real users.
- **PROOF:** Kevin Deldycke's awesome-falsehood Postal Addresses section citing Boing Boing's documented Icelandic farm letter delivered with no name and no address, plus Costa Rica Daily on landmark addresses. ([source](https://github.com/kdeldycke/awesome-falsehood))

### `PROG-372` — postal_code_geocoding_assumptions (`PRIMARY`)
- **DON'T:** NEVER assume a postal or ZIP code maps uniquely to a geographic neighborhood, street polygon, or municipal area.
- **WHEN:** Using ZIP or postal codes to geocode locations, infer municipal boundaries, or validate residential street membership.
- **WHY:** High-volume non-geographic recipients such as Smokey Bear (`20252`) receive dedicated ZIP codes based on mail volume rather than residential geography, breaking geographic lookup and boundary-mapping assumptions.
- **PROOF:** Kevin Deldycke's awesome-falsehood Postal Addresses section citing Kottke ("The Bear with Its Own ZIP Code": Smokey Bear's dedicated ZIP `20252`). ([source](https://github.com/kdeldycke/awesome-falsehood))

### `PROG-373` — person_residence_data_modeling (`PRIMARY`)
- **DON'T:** DO NOT model a person's residence as a static 1:1 attribute or immutable link to a single postal address.
- **WHEN:** Designing CRM, billing, identity, or shipping schemas linking users to residential postal addresses.
- **WHY:** The relationship between a person and a residence is temporal and non-exclusive (people have multiple, shared, changing, or zero fixed residences), causing 1:1 residential address schemas to break real-world user lifecycles.
- **PROOF:** Kevin Deldycke's awesome-falsehood Postal Addresses section citing Sam Phippen ("Falsehoods about Residence"). ([source](https://github.com/kdeldycke/awesome-falsehood))

### `PROG-374` — national_postal_dataset_ingestion (`PRIMARY`)
- **DON'T:** DO NOT assume official national postal datasets (such as Japan Post's CSV) conform to standard CSV syntax or uniform single-country address patterns.
- **WHEN:** Ingesting official postal-code CSVs or historical property address datasets for autocomplete, geocoding, or validation.
- **WHY:** Authoritative datasets like Japan's postal CSV contain bizarre formatting choices that break standard CSV parsers, while single-country property records like England and Wales sales since 1995 exhibit structural oddities that defeat uniform parsing rules.
- **PROOF:** Kevin Deldycke's awesome-falsehood Postal Addresses section citing dampfkraft.com ("Parsing the Infamous Japanese Postal CSV") and Paul Plowman ("UK Address Oddities" since 1995). ([source](https://github.com/kdeldycke/awesome-falsehood))

### `PROG-375` — airline_reservation_name_parsing (`PRIMARY`)
- **DON'T:** DO NOT strip or treat trailing MR or MRS suffixes in passenger names as honorific titles during reservation parsing.
- **WHEN:** When parsing, normalizing, or validating passenger names for airline booking and reservation systems.
- **WHY:** Old airline reservation systems interpret a trailing MR suffix as the honorific Mister and silently drop it from the name, causing booking failures for passengers whose actual names end with MR.
- **PROOF:** Kevin Deldycke's awesome-falsehood Transportation section citing Travel StackExchange ("My name causes an issue with any booking!"): old airline reservation systems consider the MR suffix as Mister and drop it. ([source](https://github.com/kdeldycke/awesome-falsehood))

### `PROG-376` — csv_parsing_and_ingestion (`PRIMARY`)
- **DON'T:** DO NOT assume external CSV files conform to RFC 4180 or treat RFC 4180 as a definitive specification.
- **WHEN:** When building CSV parsers, importers, or data pipelines that ingest CSV files from external producers.
- **WHY:** Although RFC 4180 exists, it is far from definitive and goes largely ignored in practice, so parsers built around strict RFC 4180 compliance fail when ingesting real-world CSV inputs.
- **PROOF:** Kevin Deldycke's awesome-falsehood Software Engineering section citing "Falsehoods about CSVs" (donatstudios.com): RFC 4180 exists, yet is far from definitive and goes largely ignored. ([source](https://github.com/kdeldycke/awesome-falsehood))

### `PROG-379` — airline_seat_map_modeling (`PRIMARY`)
- **DON'T:** DO NOT model airline seat maps as a uniform 2D grid of neat rows and columns of seats.
- **WHEN:** When designing data models, parsers, or UI layouts for airline cabin seating and seat selection.
- **WHY:** Airline seat maps are far more complex than just neat rows and columns of seats, so rigid row-and-column grid abstractions fail to accurately represent real aircraft seating layouts.
- **PROOF:** Kevin Deldycke's awesome-falsehood Transportation section citing "Falsehoods about Airline Seat Maps" (duffel.com): airline seat maps are far more complex than just neat rows and columns of seats. ([source](https://github.com/kdeldycke/awesome-falsehood))

### `PROG-380` — legacy_codebase_rewrites (`PRIMARY`)
- **DON'T:** NEVER throw away a working commercial codebase to rewrite it from scratch just because the legacy code looks messy to read.
- **WHEN:** When maintaining or modernizing a shipped commercial product whose functions have accumulated dense, hard-to-read legacy logic.
- **WHY:** Because reading code is harder than writing it, teams mistake battle-tested fixes for junk, discard years of production bug fixes, freeze shipping for 2-3 years, hand market share to competitors, and end up maintaining an obsolete release unable to respond strategically.
- **PROOF:** Joel Spolsky in 'Things You Should Never Do, Part I', citing Netscape 6.0 (nearly 3-year gap after 4.0 while market share plummeted), Borland's dBase for Windows / Quattro Pro rewrites (losing to MS Access and shipping stripped-down features), and Microsoft's canceled Word Pyramid rewrite. ([source](https://www.joelonsoftware.com/2000/04/06/things-you-should-never-do-part-i/))

### `PROG-381` — greenfield_rewrite_team_fallacy (`PRIMARY`)
- **DON'T:** DO NOT apply 'build one to throw away' to an entire commercial product under the assumption that the rewrite team has learned from v1 and will do better.
- **WHEN:** When deciding whether to scrap a whole large-scale commercial application rather than limiting throwaway rewrites to an individual function or class.
- **WHY:** Large-scale rewrites rarely retain the original version-one programming team, meaning the rewrite team lacks the original contextual experience and ends up repeating most of the old mistakes while introducing brand-new regressions across previously stable features.
- **PROOF:** Joel Spolsky in 'Things You Should Never Do, Part I', warning that throwing away a whole large-scale commercial program fails when v1's programmers have moved on, leaving the new team no more experienced than the first. ([source](https://www.joelonsoftware.com/2000/04/06/things-you-should-never-do-part-i/))

### `PROG-382` — legacy_code_maintenance (`PRIMARY`)
- **DON'T:** NEVER delete unexplained branches, extra checks, or old API calls (like LoadLibrary) inside a multi-page legacy function without tracing which bug they fixed.
- **WHEN:** When cleaning up a long production routine (such as a two-page window-display function) cluttered with seemingly unrelated defensive code.
- **WHY:** Those ugly 'little hairs' are often hard-won fixes—sometimes just one line or two characters—for rare field bugs that took weeks to surface and days to reproduce, such as missing Internet Explorer dependencies, low memory, ejected floppy disks mid-write, or Windows 95 compatibility.
- **PROOF:** Joel Spolsky in 'Things You Should Never Do, Part I', explaining how a two-page window-display function's 'little hairs' were fixes for missing Internet Explorer, low memory, ejected floppy disks, and Windows 95 LoadLibrary compatibility. ([source](https://www.joelonsoftware.com/2000/04/06/things-you-should-never-do-part-i/))

### `PROG-383` — performance_optimization_scope (`PRIMARY`)
- **DON'T:** NEVER rewrite an entire codebase from scratch to fix slow execution when the bottleneck lives inside a single isolatable subsystem.
- **WHEN:** When an application suffers from speed issues concentrated in one component, such as a sluggish rendering engine.
- **WHY:** Performance tuning follows extreme leverage where optimizing or rewriting just 1% of the hot path delivers 99% of the speed gain; scrapping the entire working codebase wastes years of effort and destabilizes unrelated subsystems that were never slow.
- **PROOF:** Joel Spolsky in 'Things You Should Never Do, Part I', citing Netscape's slow rendering code and noting that optimizing or rewriting only the slow part yields 99% of the speed gain from 1% of the work. ([source](https://www.joelonsoftware.com/2000/04/06/things-you-should-never-do-part-i/))

### `PROG-384` — codebase_style_remediation (`PRIMARY`)
- **DON'T:** DO NOT discard and rewrite working modules solely because of inconsistent variable prefixes (such as mixed '_' and 'm_') or ugly internal type names.
- **WHEN:** When inheriting a production codebase whose naming conventions drifted mid-project or contain embarrassing internal identifiers.
- **WHY:** Cosmetic inconsistency carries zero runtime defect risk and can be normalized across the codebase in five minutes with an automated editor macro (such as an Emacs macro), whereas a full rewrite sacrifices proven stability for purely aesthetic cleanup.
- **PROOF:** Joel Spolsky in 'Things You Should Never Do, Part I', citing a codebase with a 'FuckedString' type and another mixing '_' and 'm_' member prefixes, fixable in five minutes with an Emacs macro rather than a rewrite. ([source](https://www.joelonsoftware.com/2000/04/06/things-you-should-never-do-part-i/))

### `PROG-385` — incremental_rearchitecting (`PRIMARY`)
- **DON'T:** DO NOT fix tangled module boundaries (like networking code popping up UI dialogs) via a parallel rewrite instead of cohesive, single-commit refactoring on the live codebase.
- **WHEN:** When an active multi-developer codebase suffers from architectural violations across layers that need cleaner separation and base classes.
- **WHY:** Even major architectural repairs can be done on the existing codebase by one careful programmer moving code, extracting base classes, and sharpening interfaces in atomic check-ins without disrupting teammates or introducing regressions, whereas a rewrite halts progress and breaks working code.
- **PROOF:** Joel Spolsky in 'Things You Should Never Do, Part I', detailing the Juno project spending several months carefully rearchitecting base classes and sharp module interfaces on the existing codebase without introducing new bugs. ([source](https://www.joelonsoftware.com/2000/04/06/things-you-should-never-do-part-i/))

### `PROG-392` — mime_charset_parsing (`PRIMARY`)
- **DON'T:** NEVER trust a third-party MIME email parsing component to handle non-ASCII character sets (such as Japanese or Cyrillic) without testing its raw decoded output.
- **WHEN:** When integrating a commercial or third-party MIME parser (such as an ActiveX email control) into software that ingests international emails.
- **WHY:** Faulty parsers silently apply incorrect character-set conversions—turning subjects into '????' or corrupting Japanese messages—forcing engineers to write complex, heroic workaround code just to undo the component's wrong conversion and redo it properly.
- **PROOF:** Joel Spolsky in 'The Absolute Minimum Every Software Developer Must Know About Unicode', recounting how FogBUGZ's commercial ActiveX MIME parser broke Japanese email by doing the exact wrong charset conversion, forcing heroic code to undo and redo it. ([source](https://www.joelonsoftware.com/2003/10/08/the-absolute-minimum-every-software-developer-absolutely-positively-must-know-about-unicode-and-character-sets-no-excuses/))

### `PROG-393` — distributed_systems_architecture (`PRIMARY`)
- **DON'T:** DO NOT adopt a microservice architecture unless your system is already too complex to manage as a monolith.
- **WHEN:** Evaluating architecture for a new or growing software project before hitting monolith size, multi-tenancy, or team-scaling limits.
- **WHY:** Microservices impose a high distributed-systems premium—requiring automated deployment, monitoring, partial-failure handling, and eventual consistency—which adds cost, risk, and slows development far more than the monolith pain it tries to avoid.
- **PROOF:** Martin Fowler in 'Microservice Premium' citing ThoughtWorks Radar ('Microservice Envy') and teams running 200 services with just 4 developers. ([source](https://martinfowler.com/bliki/MicroservicePremium.html))

### `PROG-394` — monolith_modularization (`PRIMARY`)
- **DON'T:** DO NOT split a system across separate network services solely to achieve code modularity when internal monolith boundaries suffice.
- **WHEN:** Structuring domain boundaries in a single-application codebase where teams are tempted to enforce decoupling via service boundaries.
- **WHY:** Turning internal modules into network-separated microservices replaces cheap in-process calls with distributed failure modes, eventual consistency, and operational overhead without solving underlying design coupling.
- **PROOF:** Martin Fowler in 'Microservice Premium': 'The majority of software systems should be built as a single monolithic application. Do pay attention to good modularity within that monolith, but don't try to separate it into separate services.' ([source](https://martinfowler.com/bliki/MicroservicePremium.html))

### `PROG-395` — continuous_delivery_architecture (`PRIMARY`)
- **DON'T:** DO NOT migrate from a monolith to microservices under the false premise that Continuous Delivery is impossible on a monolith.
- **WHEN:** Diagnosing slow release cycles or deployment bottlenecks in a monolithic application where teams propose breaking up the codebase to ship faster.
- **WHY:** Adopting microservices to fix deployment friction piles distributed-system complexity (monitoring, failure recovery, eventual consistency) onto an already-struggling release process, whereas cookie-cutter monolith deployment works even at massive scale.
- **PROOF:** Martin Fowler in 'Microservice Premium' refuting the Continuous Delivery monolith myth by citing Facebook and Etsy succeeding with cookie-cutter monolith deployments. ([source](https://martinfowler.com/bliki/MicroservicePremium.html))

### `PROG-397` — evolutionary_feature_scheduling (`PRIMARY`)
- **DON'T:** DO NOT build a presumptive feature months before it is actually usable; delay implementation until its build duration aligns with the launch window.
- **WHEN:** Working on an upstream component (such as a pricing engine) where a downstream capability (such as piracy-risk pricing) will not be needed for six months.
- **WHY:** Building a two-month feature four months early delays current revenue-generating features (like storm insurance) by two months, wastes build/test effort if market realities change before launch, and forces every intervening feature to pay a complexity tax.
- **PROOF:** Martin Fowler in 'Yagni' using the Minas Tirith shipping-insurance example (deferring a 2-month piracy pricing feature for 4 months when needed in 6, avoiding wasted work if Gondor Navy wipes out pirates). ([source](https://martinfowler.com/bliki/Yagni.html))

### `PROG-398` — feature_roi_estimation (`PRIMARY`)
- **DON'T:** DO NOT justify building speculative features early on 'it is cheaper now' claims without pricing in delay cost and the >= 2/3 odds the feature fails.
- **WHEN:** Debating whether to bundle a future capability into an active component refactor to supposedly save duplicate engineering effort later.
- **WHY:** Empirical product data shows at least two-thirds of carefully planned features fail to improve target metrics; ignoring that failure probability plus the lost revenue from delaying today's release makes speculative 'build now' math systematically wrong.
- **PROOF:** Martin Fowler in 'Yagni' citing Kohavi et al.'s Microsoft study finding that even with careful up-front analysis, only 1/3 of deployed features improved the metrics they were designed to improve. ([source](https://martinfowler.com/bliki/Yagni.html))

### `PROG-399` — codebase_complexity_hygiene (`PRIMARY`)
- **DON'T:** DO NOT add unused fields, methods, regex capture branches, or extensibility hooks in anticipation of a use case you do not have yet.
- **WHEN:** Writing everyday implementation code (such as a regex line-highlighter) where a developer is tempted to spend an extra hour adding support for an unrequested edge case.
- **WHY:** Every unused extensibility point imposes a recurring cost of carry—making the code harder to read, modify, and debug on every subsequent task—and requires further cleanup cost to delete if the anticipated case never materializes.
- **PROOF:** Martin Fowler in 'Yagni' quoting Jeremy Miller ('any extensibility point that's never used isn't just wasted effort, it's likely to also get in your way as well') and Fowler's own refusal to add regex-group highlighting until needed. ([source](https://martinfowler.com/bliki/Yagni.html))

### `PROG-400` — speculative_feature_debt (`PRIMARY`)
- **DON'T:** DO NOT build future-dated features early on the assumption that your current design matches how the system and tools will work six months later.
- **WHEN:** Implementing capabilities slated for future quarters in an actively evolving codebase where user understanding and dependencies continue shifting.
- **WHY:** Teams continuously learn about users, codebase interactions, and upgraded tools; coding early frequently yields the 'right feature built wrong,' creating technical debt that requires expensive rework or permanent workarounds when the feature finally ships.
- **PROOF:** Martin Fowler in 'Yagni' describing the third outcome on the presumptive-feature spectrum: 'the right feature built wrong', where 6 months of learning and tool upgrades turn early code into Technical Debt. ([source](https://martinfowler.com/bliki/Yagni.html))

### `PROG-401` — abstraction_design (`PRIMARY`)
- **DON'T:** DO NOT introduce speculative abstractions that make the code harder to understand for current requirements; treat such abstractions as guilty until proven useful.
- **WHEN:** Designing interfaces or generalizing pricing/domain functions around anticipated future variants rather than only existing requirements.
- **WHY:** Current guesses about future abstractions rarely align with the realities discovered when the second or third use case actually arrives, while immediately slowing down comprehension and increasing change friction for current work.
- **PROOF:** Martin Fowler in 'Yagni': 'any abstraction that makes it harder to understand the code for current requirements is presumed guilty.' ([source](https://martinfowler.com/bliki/Yagni.html))

### `PROG-402` — evolutionary_design_prerequisites (`PRIMARY`)
- **DON'T:** NEVER invoke YAGNI as an excuse to skip refactoring, SelfTestingCode, or ContinuousDelivery while deferring features.
- **WHEN:** Practicing incremental delivery under schedule pressure where developers consider neglecting code health, tests, or refactoring under the banner of YAGNI.
- **WHY:** YAGNI relies on the codebase remaining malleable so deferred features are cheap to add later; without continuous refactoring, automated tests, and continuous delivery, the codebase rigidifies and YAGNI turns from a benefit into a curse.
- **PROOF:** Martin Fowler in 'Yagni': 'without [refactoring, SelfTestingCode, and ContinuousDelivery] yagni turns from a beneficial practice into a curse. Yagni is not a justification for neglecting the health of your code base.' ([source](https://martinfowler.com/bliki/Yagni.html))

### `PROG-404` — low_cost_extensibility (`PRIMARY`)
- **DON'T:** DO NOT apply YAGNI to block trivial, near-zero-complexity groundwork such as storing error messages in lookup tables instead of inline literals.
- **WHEN:** Mentoring developers on simple structural choices that reduce future change costs (like localization) without complicating current code.
- **WHY:** Misapplying YAGNI to patterns that add virtually no complexity forfeits cheap future flexibility (such as later message translation) for zero savings in build time, delay cost, or comprehension.
- **PROOF:** Martin Fowler in 'Yagni' noting that 'Using lookup tables for error messages rather than inline literals are an example that are simple yet make later translations easier to support' and do not violate YAGNI. ([source](https://martinfowler.com/bliki/Yagni.html))

### `PROG-142` — payment_disbursement_validation (`ENCYC`)
- **DON'T:** DO NOT execute automated benefit or payment disbursement runs without validating destination account numbers before sending payments.
- **WHEN:** When building or operating automated social-service or financial disbursement software (such as Germany's A2LL system).
- **WHY:** Disbursing funds without strict pre-execution account-number validation sends real payment batches to invalid accounts, producing large-scale administrative and payment errors.
- **PROOF:** A2LL system (Germany, 2004): software for handling unemployment and social services presented errors with large-scale consequences, including sending payments to invalid account numbers. ([source](https://en.wikipedia.org/wiki/List_of_software_bugs))

## Tier B — Behavioral, Cognitive & Social Mechanics (10)

### `PROG-287` — python_dynamic_attributes (`PRIMARY`)
- **DON'T:** NEVER populate Python object attributes dynamically by looping over input dictionaries with setattr(self, key, value).
- **WHEN:** When mapping structured input dictionaries onto a class instance in __init__ or data-loading helpers.
- **WHY:** Dynamic setattr binding leaves zero lexical occurrences of the resulting attribute names in source code, defeating grep/ack_grep searches and static refactoring tools when engineers later need to trace where an instance attribute originates.
- **PROOF:** quantifiedcode/python-anti-patterns src/maintainability/dynamically_creating_names.rst (MyAwesomeClass setattr loop over data_dict) ([source](https://github.com/quantifiedcode/python-anti-patterns/blob/master/src/maintainability/dynamically_creating_names.rst))

### `PROG-288` — python_dynamic_attributes (`PRIMARY`)
- **DON'T:** NEVER synthesize counter-indexed fallback attribute names like setattr(self, 'unknown' + str(counter), value) for unrecognized keys.
- **WHEN:** When ingesting dictionaries that contain unexpected keys outside an expected allowlist such as data_list.
- **WHY:** Concatenating a runtime counter onto a string prefix creates opaque, order-dependent attributes (unknown0, unknown1) whose mapping to input keys depends on dict iteration order and cannot be statically traced or audited later instead of keeping data in a dict or list.
- **PROOF:** quantifiedcode/python-anti-patterns src/maintainability/dynamically_creating_names.rst (unknown0/unknown1 counter-indexed setattr example) ([source](https://github.com/quantifiedcode/python-anti-patterns/blob/master/src/maintainability/dynamically_creating_names.rst))

### `PROG-337` — stack_ranking_externality_blindness (`PRIMARY`)
- **DON'T:** NEVER incentivize engineers solely via individual stack-ranked productivity metrics without penalizing shared-infrastructure breakage.
- **WHEN:** When designing performance evaluation and stack-ranking systems for engineers sharing a codebase and build pipeline.
- **WHY:** When relative individual output is all that counts, engineers treat shared-build breakage as a uniform tax affecting everyone equally, removing any personal incentive to keep the build green and locking in chronic team-wide slowdowns.
- **PROOF:** Dan Luu ('Normalization of Deviance in Software', danluu.com/wat/) was told daily broken builds were fine because they affected everyone equally and only individual stack-ranked productivity mattered, so collective build breakage was dismissed as no cause for concern. ([source](https://danluu.com/wat/))

### `PROG-338` — recruiter_screen_jargon_gatekeeping (`PRIMARY`)
- **DON'T:** DO NOT let non-technical recruiter screens override strong engineering referrals with arbitrary jargon questions.
- **WHEN:** When screening referred engineering candidates or executing large-scale technical and diversity recruiting pipelines.
- **WHY:** Non-technical screeners using contrived gatekeeping questions like 'algorithms vs. just coding' filter out qualified engineers before technical interviews, directly nullifying strong internal referrals and undermining hiring initiatives.
- **PROOF:** Dan Luu ('Normalization of Deviance in Software', danluu.com/wat/) recounts a company with massive initiatives to hire women engineers still rejecting women in recruiter screens—despite his very strong referral—after asking 'was your experience with algorithms or just coding?'. ([source](https://danluu.com/wat/))

### `PROG-339` — unstructured_freedom_attrition (`PRIMARY`)
- **DON'T:** DO NOT adopt an unstructured 'near total freedom' engineering culture without onboarding guardrails or clear expectations.
- **WHEN:** When designing onboarding and autonomy norms for a high-freedom engineering organization modeled on Valve or Netflix.
- **WHY:** Granting near-total unstructured freedom without explicit expectations causes roughly half of new hires to wash out or leave within their first year, creating constant churn and institutional instability even in a pleasant workplace.
- **PROOF:** Dan Luu ('Normalization of Deviance in Software', danluu.com/wat/) describes the nicest Valve-and-Netflix-style company he worked at—offering near total freedom to do whatever you want—routinely losing roughly half of all new hires in their first year, both voluntarily and involuntarily. ([source](https://danluu.com/wat/))

### `PROG-340` — draconian_leak_intimidation (`PRIMARY`)
- **DON'T:** NEVER enforce corporate secrecy by publicly announcing firings for minor leaks during orientation and company all-hands meetings.
- **WHEN:** When communicating information-security rules and leak enforcement policies to employees across an organization.
- **WHY:** Intimidating staff with public firings for trivial leaks induces paranoia over routine emails like health insurance updates, driving employees to photograph screens on personal phones or retype messages on external computers—creating unmonitored shadow data flows.
- **PROOF:** Dan Luu ('Normalization of Deviance in Software', danluu.com/wat/) describes a secretive company touting the firing of someone who leaked an office concert at orientation and all-hands, making employees too terrified to forward health-insurance emails to spouses without retyping or photographing them. ([source](https://danluu.com/wat/))

### `PROG-341` — manager_feud_tolerance (`PRIMARY`)
- **DON'T:** NEVER tolerate an active personal feud between co-located engineering managers where they refuse to occupy the same room.
- **WHEN:** When two managers oversee the core or adjacent teams operating out of the same physical office.
- **WHY:** Allowing a multi-year personal feud to persist at the leadership level fractures cross-team collaboration into isolated silos and normalizes extreme interpersonal dysfunction across the entire local office.
- **PROOF:** Dan Luu ('Normalization of Deviance in Software', danluu.com/wat/) recounts an office where the two managers of the office's only two teams maintained a decade-long feud so severe that for years they literally could not be in the same room without risking an outburst. ([source](https://danluu.com/wat/))

### `PROG-386` — code_reuse_psychology (`PRIMARY`)
- **DON'T:** DO NOT let engineers write duplicate utility functions (such as custom string-splitting helpers) simply because reading the existing helper feels harder than writing a new one.
- **WHEN:** When team members encounter unfamiliar shared helpers and propose reimplementing them from scratch rather than reading the existing code.
- **WHY:** Because reading code is inherently harder than writing it, developers confuse unfamiliarity with bad code and duplicate trivial helpers across the codebase, destroying code reuse and multiplying subtle behavioral inconsistencies.
- **PROOF:** Joel Spolsky in 'Things You Should Never Do, Part I', citing the cardinal law 'It's harder to read code than to write it' as the reason every teammate writes a different function for splitting strings into arrays. ([source](https://www.joelonsoftware.com/2000/04/06/things-you-should-never-do-part-i/))

### `PROG-396` — architecture_hype_evaluation (`PRIMARY`)
- **DON'T:** DO NOT let conference hype or Microservice Envy push a small team into splitting a simple domain into dozens of services.
- **WHEN:** Planning service topology after industry conferences or peer case studies where teams feel pressured to look modern with microservices.
- **WHY:** Mimicking big-company service counts without their organizational or scaling complexity—such as a 4-person team owning 200 services—saddles a small engineering group with an unsustainable distributed operations tax that stalls feature delivery.
- **PROOF:** Martin Fowler in 'Microservice Premium' recounting O'Reilly Software Architecture Conference hype, ThoughtWorks Radar's 'Microservice Envy', and a 4-person team running 200 services. ([source](https://martinfowler.com/bliki/MicroservicePremium.html))

### `PROG-403` — engineering_cognitive_bias (`PRIMARY`)
- **DON'T:** DO NOT abandon YAGNI simply because past cases where a deferred change proved expensive stick vividly in your memory.
- **WHEN:** Conducting architecture postmortems or up-front design reviews after encountering a painful late-stage change that would have been cheaper upfront.
- **WHY:** Availability bias makes rare, painful YAGNI failures far easier to recall than the numerous silent wins where YAGNI prevented wasted build cost, delayed releases, and ongoing complexity—leading teams back into costly speculative over-engineering.
- **PROOF:** Martin Fowler in 'Yagni' warning that 'yagni-failures are relatively rare and their costs are easily outweighed by when yagni succeeds', noting the recall distortion as availability bias. ([source](https://martinfowler.com/bliki/Yagni.html))
