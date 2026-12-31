# Programming, Systems & Cryptography — Negative-Space Constraints (`149` verified)

> Outage postmortems, distributed systems, K8s, Postgres Don't-Do-This, FHE & concurrency  
> **Compressed constraints:** `149` | **Back to:** [README.md](../README.md)

## Tier S — Hard Laws, Proofs, Filings, Recalls, Exploits & Precedents (114)

### `PROG-001` — architecture/state-management
- **DON'T:** DO NOT implement the Singleton design pattern (global static field, private constructor, no explicit teardown) merely because an application requires a single long-lived instance.
- **WHEN (Context/Regime):** Managing single-instance application state such as configuration, UI, filesystem handles, or cached server data shared across multiple components/screens.
- **WHY IT BREAKS:** Locking a single instance behind a private constructor and global static accessor prevents interface substitution and subclassing, embeds hidden global coupling across components, blocks mocking/faking in unit tests, and forces heavy locking around mutable state under parallel access.
- **PROOF:** "The Singleton design pattern is a very specific type of single instance, specifically one that is: Accessible via a global, static instance field; Created either on program initialization or upon first access; No public constructor (cannot instantiate directly); Never explicitly freed ... introduces several potential long-term problems: Inability to use abstract or interface classes; Inability to subclass; High coupling across the application (difficult to modify); Difficult to test (can't fake/mock in unit tests); Difficult to parallelize in the case of mutable state (requires extensive locking)" ([source](https://softwareengineering.stackexchange.com/a/40610))

### `PROG-002` — build_systems_perl_dependencies
- **DON'T:** Do not run OpenSSL 1.1.0+ (post-`refactor-build`) MinGW builds in CI environments using only the Perl core packages that sufficed for OpenSSL 1.0.2 or 1.1.0-pre1/2.
- **WHEN (Context/Regime):** When configuring or building OpenSSL after the `refactor-build` changes on MinGW / Windows CI (e.g., AppVeyor).
- **WHY IT BREAKS:** The refactored OpenSSL build system invokes `util/dofile.pl` during configuration, which requires the non-core `Text::Template` Perl module (`Text/Template.pm`), causing a fatal `BEGIN` compilation abort if it is absent from `@INC`.
- **PROOF:** GitHub issue openssl/openssl#625 ("mingw after refactor-build: misc issues", AppVeyor build `harbour-deps` 1.0.380) shows MinGW configuration that succeeded on 1.0.2 and 1.1.0-pre1/2 immediately aborting at `util/dofile.pl` line 45 (`parent.pm` line 20) with `Can't locate Text/Template.pm in @INC`. ([source](https://github.com/openssl/openssl/issues/625))

### `PROG-003` — c_toolchain_portability
- **DON'T:** Do not assume GCC compiler semantics or native Linux syscall availability when porting OpenSSL/C build targets to NonStop NSX/NSE.
- **WHEN (Context/Regime):** When authoring platform configurations (`Configurations/*.conf`) or C source extensions for OpenSSL on NonStop NSX/NSE.
- **WHY IT BREAKS:** NonStop builds invoke a `c99` compiler rather than `gcc` (breaking GCC-specific flags/extensions) and lack direct Linux syscall/libc parity unless explicit FLOSS method redirects are wired into the port.
- **PROOF:** GitHub issue openssl/openssl#5087 notes that `Configurations/x-nonstop.conf` for NonStop NSX and NSE deviates from standard OpenSSL targets by compiling under `c99` rather than `gcc` and requiring platform FLOSS method redirects to emulate Linux behavior. ([source](https://github.com/openssl/openssl/issues/5087))

### `PROG-004` — caching_systems
- **DON'T:** NEVER allow concurrent requests on a high-traffic expired cache key to independently recompute the missing value without coordination or request coalescing.
- **WHEN (Context/Regime):** Parallel server farms caching expensive-to-render resources (e.g., via memcached) under sustained high request concurrency.
- **WHY IT BREAKS:** When the cached entry expires, concurrent worker threads do not know others are already regenerating it, so all incoming requests trigger simultaneous expensive recomputations that exhaust shared resources, cause every regeneration attempt to time out before re-populating the cache, drop the cache hit rate to zero, and lock the system in continuous congestion collapse.
- **PROOF:** Worked example from the artifact: a page taking 3 s to render at 10 req/s spawns 30 simultaneous recomputing processes upon cache expiration, driving hit rate to 0% and sustaining congestion collapse. ([source](https://en.wikipedia.org/wiki/Cache_stampede))

### `PROG-005` — concurrency
- **DON'T:** NEVER allow multiple writers to contend on shared state or deploy algorithms worse than O(1) or O(log n) on low-latency hot paths.
- **WHEN (Context/Regime):** When designing hot-path data structures and concurrency coordination for low-latency systems.
- **WHY IT BREAKS:** Multi-writer contention causes queueing delays under Little's Law and caps parallel scaling per Amdahl's Law, while super-logarithmic algorithms and cache-unfriendly layouts dominate latency once system and I/O overhead are tuned out.
- **PROOF:** Follow the "Single Writer Principle" to avoid contention and the queueing effect implications of Little's Law, plus study Amdhal's Law for what can be parallel and is it worth it. Model you business domain and ensure all your algorithms are O(1) or at least O(log n). This is probably the biggest cause of performance issues in my experience. ([source](https://softwareengineering.stackexchange.com/a/142901))

### `PROG-006` — concurrency
- **DON'T:** NEVER assume shared memory is unmodified between two reads solely because both reads return the identical value A.
- **WHEN (Context/Regime):** In lock-free or multithreaded synchronization where Thread P1 reads value A, can be preempted before its second read, and Thread P2 can interleave.
- **WHY IT BREAKS:** While P1 is preempted, P2 can mutate the location from A to B, execute side effects that violate P1's invariants, and write A back before P1 resumes; P1's second read observes A and proceeds under the false assumption nothing changed, corrupting shared state.
- **PROOF:** Process P1 reads value A from some shared memory location, P1 is preempted... P2 writes value B... P2 writes value A... P1 reads value A from the shared memory location, P1 determines that the shared memory value has not changed and continues. Although P1 can continue executing, it is possible that the behavior will not be correct due to the "hidden" modification in shared memory. ([source](https://en.wikipedia.org/wiki/ABA_problem))

### `PROG-007` — concurrency/deadlocks
- **DON'T:** NEVER acquire multiple locks (A and B) in opposite orders across concurrent code paths without an atomic locking discipline or a shared outer lock (Z).
- **WHEN (Context/Regime):** Two concurrent threads or transactions non-atomically acquire shared resources A and B in reversed sequence (or update tables lacking a primary key inside cursors).
- **WHY IT BREAKS:** Preemption between acquiring the first lock and the second allows Block 1 to hold A while waiting on B and Block 2 to hold B while waiting on A, creating a circular wait deadlock unless both paths share an outer guard lock Z or enforce identical lock ordering.
- **PROOF:** "Code Block 1 locks resource A, then resource B, in that order. Code Block 2 locks resource B, then resource A, in that order. ... if the locking of both the resources is not atomic, the Code Block 1 can lock A and be pre-empted, then Code Block 2 locks B before A gets processing time back. Now you have deadlock." ([source](https://dba.stackexchange.com/a/160))

### `PROG-008` — concurrency_synchronization
- **DON'T:** NEVER leave shared mutable state unprotected across concurrent or distributed execution paths whose timing or ordering cannot be controlled.
- **WHEN (Context/Regime):** Concurrent threads, distributed systems, or logic circuits sharing state under non-deterministic scheduling or event arrival timing.
- **WHY IT BREAKS:** Without mutual exclusion or explicit synchronization, variations in uncontrollable execution timing alter the interleaving of operations, producing unexpected, inconsistent, or erroneous system states.
- **PROOF:** Race condition definition: substantive behavior depends on the timing or sequence of uncontrollable events in concurrent/distributed software or logic circuits; mutual exclusion prevents the hazard. ([source](https://en.wikipedia.org/wiki/Race_condition))

### `PROG-009` — controlled_concurrency_testing
- **DON'T:** Do not rely on semantics-blind controlled thread scheduling to detect or reproduce concurrency bugs in large programs under a fixed testing time budget.
- **WHEN (Context/Regime):** Exploring thread interleavings in multi-threaded programs whose scale causes combinatorial interleaving explosion under bounded test budgets.
- **WHY IT BREAKS:** Uninformed schedulers ignore variable accesses and synchronization semantics, wasting limited execution budgets on interleavings unrelated to shared-state race or ordering conditions.
- **PROOF:** In "REINS: Agent-guided Thread Scheduling for Concurrency Bug Detection and Reproduction", combining runtime observations with static concurrency semantics to form falsifiable hypotheses over event orders and variable states outperformed existing techniques across three public benchmarks within the same time budget and uncovered 6 previously unknown concurrency bugs in real-world projects (3 developer-confirmed). ([source](http://arxiv.org/abs/2610.13421v2))

### `PROG-010` — database_backup_recovery
- **DON'T:** Do NOT rely solely on Firebird's standard gbak utility for backup when partial database corruption may require single-table backup and recovery.
- **WHEN (Context/Regime):** Designing backup and disaster-recovery procedures for Firebird relational databases vulnerable to partial database corruption.
- **WHY IT BREAKS:** Firebird's standard gbak utility does not support backing up or restoring individual database tables, blocking selective table-level extraction and recovery when a database becomes partially corrupted.
- **PROOF:** In "Firebird Database Backup by Serialized Database Table Dump" (arXiv:cs/0702075v1), the fb_dump/fb_load utility (retrieving tables via kinterbasdb and serializing with Python's marshal module) explicitly addresses gbak's inability to back up and restore single database tables for corrupted-database recovery. ([source](http://arxiv.org/abs/cs/0702075v1))

### `PROG-011` — database_backup_recovery
- **DON'T:** Do NOT store Firebird database recovery dumps exclusively in gbak's compressed backup format when maximum resilience against backup-stream corruption is required.
- **WHEN (Context/Regime):** Archiving Firebird database backups for long-term resilience against file or stream corruption.
- **WHY IT BREAKS:** gbak's compressed backup encoding is less resilient to corruption than uncompressed text-coded per-table serialization (such as marshal-encoded table dumps), increasing data-loss risk if the backup artifact suffers partial damage.
- **PROOF:** In "Firebird Database Backup by Serialized Database Table Dump" (arXiv:cs/0702075v1), the text-coded serialization output produced by Python's marshal module in fb_dump/fb_load is shown to be more resilient against corruption than gbak's compressed text backup format. ([source](http://arxiv.org/abs/cs/0702075v1))

### `PROG-012` — database_security
- **DON'T:** NEVER construct SQL or document-oriented NoSQL queries using unvalidated, weakly typed, or naively escape-filtered user input instead of prepared statements, stored procedures, and input validation.
- **WHEN (Context/Regime):** Data-driven applications querying SQL databases or document-oriented NoSQL databases with user-supplied fields.
- **WHY IT BREAKS:** Weak typing or incomplete escape-character filtering allows user-supplied strings to break out of data literals and be parsed as executable database commands, enabling identity spoofing, unauthorized data disclosure, tampering, data destruction, or administrative takeover.
- **PROOF:** OWASP SQLi guidance: concatenating unvalidated or weakly typed input—or relying on faulty string-literal escape filtering—lets attackers inject executable commands to dump, tamper, void balances/transactions, destroy data, or gain DB admin access across both SQL and NoSQL document databases. ([source](https://en.wikipedia.org/wiki/SQL_injection))

### `PROG-013` — database_storage_engines
- **DON'T:** Do NOT store large Fully Homomorphic Encryption (FHE) ciphertexts directly inline inside primary LSM/key-value database metadata engines like RocksDB.
- **WHEN (Context/Regime):** General-purpose relational SQL databases storing and querying FHE-encrypted tables with schema-aware, type-safe records.
- **WHY IT BREAKS:** FHE ciphertext expansion inflates record sizes dramatically; storing large ciphertexts inline in a key-value metadata store like RocksDB causes severe storage and write-amplification overhead unless ciphertexts are offloaded to blob storage via indirection.
- **PROOF:** "FHE-SQL: Fully Homomorphic Encrypted SQL Database" mitigates the high cost of ciphertext space by introducing an indirection architecture that separates compact metadata in RocksDB from large ciphertexts in blob storage, backed by multi-tier caching and garbage collection. ([source](http://arxiv.org/abs/2510.15413v1))

### `PROG-014` — databases
- **DON'T:** NEVER allow a microservice to read directly from a database or database views owned by another microservice, even when writes are restricted to an API.
- **WHEN (Context/Regime):** When integrating multiple microservices over a shared RDBMS or exposed SQL views instead of service-owned APIs.
- **WHY IT BREAKS:** Databases expose schema structure rather than encapsulating it; direct external reads tightly couple consumers to the storage engine and table layout, preventing the owning service from denormalizing hot tables, inserting transparent cache layers, or switching from an RDBMS to a document or graph database without breaking readers.
- **PROOF:** Databases are not very good at information hiding... you tie a couple of components to an RDBMS directly, and you see one particular component becoming a performance bottle-neck for which you might want to denormalize the database, but you can't because all other components would be affected. You may even realize that you'd be better off with a document store or a graph database ([source](https://softwareengineering.stackexchange.com/a/263745))

### `PROG-015` — databases
- **DON'T:** NEVER couple microservice design or code to whether services share a single database instance or run on separate database instances.
- **WHEN (Context/Regime):** When provisioning databases for multiple microservices running the same database engine and version (e.g., logical DBs on one AWS RDS instance vs. separate RDS instances).
- **WHY IT BREAKS:** Hardcoding host/instance co-location at design time turns optional infrastructure consolidation into mandatory resource sharing; when co-located databases later exhaust shared CPU, I/O, or connections under load, you cannot isolate them onto dedicated instances at deployment time without modifying application code.
- **PROOF:** if you use different database or db instances is a decision you should not need to make at design time. Instead, you should be able to make the decision at deployment time... Design your services to be agnostic of the place where other services' databases are hosted... it violates it when sharing the resource becomes mandatory. ([source](https://softwareengineering.stackexchange.com/a/372797))

### `PROG-016` — databases
- **DON'T:** NEVER span ACID database transactions or synchronous distributed locks across multiple autonomous microservices.
- **WHEN (Context/Regime):** When implementing multi-service business workflows (such as inter-bank transfers) across microservices with separate datastores.
- **WHY IT BREAKS:** Distributed DB transactions across autonomous services trigger cross-service deadlocks and fail when backends run heterogeneous engines; workflows must keep DB transactions strictly internal per service and coordinate globally via compensating rollbacks or holding-account reservations.
- **PROOF:** Within our own architecture, we have been using distributed transactions to resolve this, but they come with their own issues. Especially deadlocks have been a pain so far... transactions can be developed in context of the service as a whole (ie not part of usual DB transactions, though you can still have DB transactions internal to the service)... implement a rollback mechanism that un-does the original operation, or a 2-phase commit system that reserves the original operation ([source](https://softwareengineering.stackexchange.com/a/290952))

### `PROG-017` — databases
- **DON'T:** NEVER expose a microservice's live transactional internal state directly to external readers instead of read-only views.
- **WHEN (Context/Regime):** When external microservices read data owned by a service executing concurrent write transactions.
- **WHY IT BREAKS:** Direct access to transactional state exposes inconsistent intermediate states or stale versions to external readers and risks acquiring database locks that contend with and block the owning service's transactions.
- **PROOF:** Another point to consider is (transactional) data sharing (as opposed to read only views) if you expose your internal state the reader might get the wrong state of your data, or the wrong version, and also will potentially lock your data ([source](https://softwareengineering.stackexchange.com/a/333851))

### `PROG-018` — dbms_fuzzing
- **DON'T:** Do NOT use off-the-shelf external random SQL testers (such as SQLancer or SQLSmith) as the primary automated correctness oracle on an actively evolving, feature-incomplete DBMS during early development.
- **WHEN (Context/Regime):** Testing an actively developed DBMS while SQL features remain incomplete (such as early-stage OLTP engines like Turso).
- **WHY IT BREAKS:** External fuzzers like SQLancer and SQLSmith assume mature, feature-complete SQL engines and decouple test generation from the DBMS's implemented surface, yielding high false-positive rates and low actionability on incomplete features; integrating generation actions directly inside the DBMS evolves tests in tandem with the system and eliminates false positives by construction.
- **PROOF:** In "DIRT: Database-Integrated Random Testing" (arXiv:2604.16373v1), evaluating DBMS-integrated testing with developer-specified generation actions on Turso (an actively developed SQLite-compatible OLTP engine) uncovered 23 unique, confirmed bugs and significantly outperformed off-the-shelf SQLancer variants in true positive rate and bug-report usefulness. ([source](http://arxiv.org/abs/2604.16373v1))

### `PROG-019` — deadlock_avoidance
- **DON'T:** NEVER allow concurrent processes to wait cyclically for locks or wait indefinitely on peer signals without handling signal loss or corruption.
- **WHEN (Context/Regime):** Multiprocessing/distributed systems using locks for synchronization or communications protocols waiting on remote peer messages.
- **WHY IT BREAKS:** In lock-based systems, cyclic wait dependencies leave every involved process blocked indefinitely waiting for another waiting peer to release a lock; in communications protocols, lost or corrupted signals leave receivers stalled forever even when no resource contention exists.
- **PROOF:** Deadlock taxonomy: in OS/multiprocessing, process A waits on a resource held by waiting process B in a cycle; in communications systems, signal loss or corruption induces deadlocks even without resource contention. ([source](https://en.wikipedia.org/wiki/Deadlock_%28computer_science%29))

### `PROG-020` — debugging_observability
- **DON'T:** NEVER conclude a defect is absent or fixed merely because attaching a debugger, logger, or test probe stops the failure from reproducing.
- **WHEN (Context/Regime):** Investigating timing-sensitive, state-dependent, or hardware-probed software defects in production or test rigs.
- **WHY IT BREAKS:** By the observer (probe) effect, the act of observing or instrumenting a running program inevitably perturbs its state or execution timing, masking the exact triggering condition and allowing the underlying defect to remain active in uninstrumented production runs.
- **PROOF:** Heisenbug / probe-effect mechanism: attaching a test probe or diagnostic instrumentation alters the system's internal state or timing, causing the bug to disappear or mutate during observation. ([source](https://en.wikipedia.org/wiki/Heisenbug))

### `PROG-021` — distributed-systems
- **DON'T:** NEVER chain synchronous inter-service calls across microservices for state-changing operations.
- **WHEN (Context/Regime):** When a microservice triggers state mutations across downstream microservices rather than performing read queries.
- **WHY IT BREAKS:** Synchronous chaining creates runtime availability coupling so that any failure or outage in a downstream microservice renders the upstream caller partially or completely dysfunctional; state mutations must be decoupled via fire-and-forget messaging or pub/sub events.
- **PROOF:** I would generally advise against having microservices do synchronous communication with each other, the big issue is coupling, it means the services are now coupled to each other, if one of them fails the second is now fully or partially disfunctional. I would make a clear distinction between state changing operations and read operations (CQS Command Query Separation). For state changing operations i would use some kind of messaging infrastructure and go for fire and forget. ([source](https://softwareengineering.stackexchange.com/a/333851))

### `PROG-022` — distributed-transactions
- **DON'T:** DO NOT issue reads at max_u64 that ignore uncommitted locks immediately after an async commit transaction while expecting linearizable read-your-writes.
- **WHEN (Context/Regime):** In a distributed transactional KV store (e.g., TiKV) using async commit, when a read in the same session uses a max u64 timestamp right after an async-committed write.
- **WHY IT BREAKS:** Async commit returns to the client before its locks are fully committed. Because a read at max u64 ignores pending locks, it bypasses the uncommitted lock from the preceding async commit and reads stale pre-commit data instead of the just-written value.
- **PROOF:** TiKV issue #8589 demonstrates that reading with max u64 immediately after an async commit transaction in the same session can fail to observe the latest changes because the previous transaction's lock is not yet committed and max u64 reads ignore locks. ([source](https://github.com/tikv/tikv/issues/8589))

### `PROG-023` — distributed-transactions
- **DON'T:** DO NOT assign an async commit transaction's commit timestamp solely from the target region leader's local max_read_ts without enforcing global causal or real-time ordering across regions.
- **WHEN (Context/Regime):** In a multi-region distributed transactional KV store using async commit where causally ordered writes target keys in separate regions whose leaders hold divergent max_read_ts values.
- **WHY IT BREAKS:** If an earlier transaction commits k1=1@100 while the k2 region leader's max_read_ts is 50, a later async commit on k2 can receive commit_ts=51 (< 100). A subsequent snapshot read at start_ts=80 (between 51 and 100) then sees k2=1 alongside k1=0, inverting real-time commit order and breaking external consistency.
- **PROOF:** TiKV issue #8589 gives an explicit counterexample: committing k1=1@100 first, then prewriting and async-committing k2=1@51 against a k2 region leader with max_read_ts=50, causes a subsequent transaction with start_ts=80 to read k1=0 and k2=1, violating external consistency. ([source](https://github.com/tikv/tikv/issues/8589))

### `PROG-024` — distributed_consensus
- **DON'T:** DO NOT assume distributed nodes share a consistent view of failures or strategies when participating actors can emit conflicting observations to different peers.
- **WHEN (Context/Regime):** Distributed computing networks where actors must agree on a common strategy in the presence of unreliable or faulty nodes.
- **WHY IT BREAKS:** Unreliable actors send conflicting fault reports to different observers; healthy observers cannot identify which reports are truthful, adopt diverging strategies while remaining unaware of the disagreement, and drive the system into catastrophic failure unless Byzantine fault tolerance (BFT) protocols are used.
- **PROOF:** Byzantine fault formalization: different observers receive conflicting information about a fault and cannot determine which observations are reliable or whether a failure occurred, causing healthy actors to disagree unknowingly. ([source](https://en.wikipedia.org/wiki/Byzantine_fault))

### `PROG-025` — distributed_consensus
- **DON'T:** NEVER apply asynchronous DNS or infrastructure state plans without verifying at execution time that the plan has not been superseded and invalidated by newer plans.
- **WHEN (Context/Regime):** Distributed control planes and DNS/endpoint management pipelines executing queued or asynchronous state-change plans concurrently with plan cleanup.
- **WHY IT BREAKS:** If an older plan executes after a newer plan has already completed and cleaned up prior state, the stale plan acts on obsolete assumptions and deletes active endpoint IP addresses, causing regional service outages.
- **PROOF:** 2025 AWS DynamoDB US-EAST-1 outage: a TOCTOU race condition in DNS management applied outdated DNS plans after newer plans had already been cleaned up, deleting endpoint IP addresses and causing widespread service failure. ([source](https://en.wikipedia.org/wiki/Time-of-check_to_time-of-use))

### `PROG-026` — distributed_consensus
- **DON'T:** Do NOT design an anonymous distributed consensus protocol around implementing the anonymous failure detector class A_Omega, even in fully synchronous networks.
- **WHEN (Context/Regime):** Crash-prone anonymous distributed systems (the extreme homonymous case where all processes share the same or no distinct identifier) with no initial membership knowledge.
- **WHY IT BREAKS:** Because processes lack distinguishable identities, the anonymous leader detector A_Omega is provably unimplementable even with synchronous timing bounds, whereas homonymous failure detector H_Omega avoids this impossibility under partial synchrony.
- **PROOF:** "Failure Detectors in Homonymous Distributed Systems (with an Application to Consensus)" (arXiv:1110.1842v3) proves that while the homonymous failure detector H_Omega can be implemented under partial synchrony, the analogous anonymous class A_Omega cannot be implemented even in synchronous systems. ([source](http://arxiv.org/abs/1110.1842v3))

### `PROG-027` — distributed_consensus
- **DON'T:** Do NOT deploy H_Omega-only consensus (without H_Sigma) in homonymous or anonymous asynchronous distributed systems lacking initial membership knowledge unless a strict majority of processes are guaranteed not to crash.
- **WHEN (Context/Regime):** Crash-tolerant consensus in homonymous, anonymous, or unique-ID asynchronous systems with no initial knowledge of system membership when omitting H_Sigma and relying solely on H_Omega.
- **WHY IT BREAKS:** Dropping the quorum-style failure detector H_Sigma removes the survival/intersection guarantee provided by <H_Omega, H_Sigma>, causing consensus safety or liveness to break if a majority of processes are not correct.
- **PROOF:** "Failure Detectors in Homonymous Distributed Systems (with an Application to Consensus)" (arXiv:1110.1842v3) presents consensus algorithms without membership knowledge showing that <H_Omega, H_Sigma> solves general consensus, whereas the H_Omega-only algorithm (and its partial-synchrony anonymous corollary) requires a majority of correct processes. ([source](http://arxiv.org/abs/1110.1842v3))

### `PROG-028` — distributed_consensus
- **DON'T:** Do NOT rely on single-function code analysis or non-domain-aware LLM agents to verify safety properties of production consensus protocol implementations.
- **WHEN (Context/Regime):** Verifying or auditing production consensus protocols (such as Raft, EPaxos, HotStuff, or BullShark) for safety-property violations.
- **WHY IT BREAKS:** Consensus safety bugs stem from deep protocol-level logic errors involving complex, state-dependent behaviors spanning multiple execution stages and global invariants; single-function inspection fails to track cross-stage state transitions or synthesize multi-step attack scenarios across global protocol state.
- **PROOF:** In "Agora: Toward Autonomous Bug Detection in Production-Level Consensus Protocols with LLM Agents" (arXiv:2605.29910v1), evaluation across Raft, EPaxos, HotStuff, and BullShark using four SOTA LLMs showed existing LLM-based agents detected 0 protocol-level safety logic bugs, whereas Agora discovered 15 previously unknown safety-violating bugs via hypothesis-driven multi-agent state-space exploration and domain-constrained attack synthesis. ([source](http://arxiv.org/abs/2605.29910v1))

### `PROG-029` — distributed_consensus
- **DON'T:** Do NOT attempt to implement deterministic crash-tolerant consensus in a purely asynchronous distributed system without augmenting it with an asynchronous failure detector at least as strong as Omega.
- **WHEN (Context/Regime):** Designing crash-tolerant consensus protocols over an asynchronous distributed system where processes may crash.
- **WHY IT BREAKS:** By the FLP impossibility result, purely asynchronous systems cannot guarantee crash-tolerant consensus; circumventing FLP requires external (potentially unreliable) crash information equivalent to at least the weakest asynchronous failure detector Omega.
- **PROOF:** In "Consensus using Asynchronous Failure Detectors" (arXiv:1502.02538v2), formal I/O automata modeling of the FLP impossibility and CHT results establishes the exact execution mechanism by which asynchronous failure detectors circumvent FLP and proves Omega is a weakest asynchronous failure detector for solving crash-tolerant consensus. ([source](http://arxiv.org/abs/1502.02538v2))

### `PROG-030` — distributed_databases
- **DON'T:** Do NOT allow mutually interfering concurrent updates on a partitioned, eventually consistent graph database while assuming fault-free hardware and bug-free software prevent silent structural corruption.
- **WHEN (Context/Regime):** Operating a partitioned, distributed, eventually consistent graph database where loosely cooperating servers accept concurrent updates that can interfere with one another.
- **WHY IT BREAKS:** Even with zero hardware faults and zero implementation bugs, asynchronous reconciliation of concurrent interfering updates across graph partitions violates structural invariants and causes corruption to accumulate and propagate extensively across the graph within normal production lifetimes.
- **PROOF:** "Modeling Corruption in Eventually-Consistent Graph Databases" (arXiv:1904.04702v1) models contemporary distributed graph DBMS designs across two common graph topologies and shows that whenever updates can interfere, corruption occurs and spreads significantly through the graph within a production database lifetime despite completely fault-free hardware and bug-free software. ([source](http://arxiv.org/abs/1904.04702v1))

### `PROG-031` — distributed_databases
- **DON'T:** Do NOT rely on centralized-DBMS test suites or single-node query generators to test query processing and optimization in Distributed Database Management Systems (DDBMSs).
- **WHEN (Context/Regime):** Testing query execution and optimizer correctness in Distributed Database Management Systems (DDBMSs).
- **WHY IT BREAKS:** Distributed query execution plans and optimizer rules depend on combinations of logical schemas and physical data distribution strategies; centralized-DBMS test approaches ignore distribution strategies and fail to trigger diverse distributed execution behaviors.
- **PROOF:** In "Distribution-Aware Distributed Database Testing (Extended Version)" (arXiv:2609.18501v1), applying Distribution-Aware Testing (DistRanger) across four widely used production DDBMSs uncovered 31 previously unknown bugs, 28 of which were specifically in distributed query processing and optimization that centralized-DBMS testers missed. ([source](http://arxiv.org/abs/2609.18501v1))

### `PROG-032` — distributed_databases
- **DON'T:** Do NOT run random or mutated SQL test generation against a DDBMS without distribution-aware schema constraints and historical query-executability feedback.
- **WHEN (Context/Regime):** Automated mutation-based fuzzing of distributed SQL query engines across partitioned schemas.
- **WHY IT BREAKS:** Query generators unaware of distributed schema and data-distribution constraints produce high rates of non-executable queries that fail validation before reaching deep distributed query-processing and optimization paths.
- **PROOF:** In "Distribution-Aware Distributed Database Testing (Extended Version)" (arXiv:2609.18501v1), existing centralized approaches suffered from low query executability, whereas DistRanger paired logical-schema/distribution-strategy combinations with historical-feedback-guided mutation to raise executability and outperform SOTA testers across four production DDBMSs (31 new bugs found). ([source](http://arxiv.org/abs/2609.18501v1))

### `PROG-033` — distributed_storage
- **DON'T:** NEVER allow partitioned or disconnected servers with overlapping data scopes to maintain independent mutable datasets without synchronization.
- **WHEN (Context/Regime):** Multi-node storage or service clusters experiencing a network partition or designed without continuous inter-node data synchronization.
- **WHY IT BREAKS:** When nodes cannot communicate and synchronize while still holding overlapping responsibility, each side maintains a separate dataset that diverges from the other, creating irreconcilable data or availability inconsistencies.
- **PROOF:** Split-brain failure condition: network partitions or unsynchronized server designs produce two separate datasets with overlapping scope, causing data and availability inconsistencies. ([source](https://en.wikipedia.org/wiki/Split-brain_%28computing%29))

### `PROG-034` — fault_tolerant_consensus
- **DON'T:** Do NOT deploy rational uniform consensus under general omission failures with n <= 2t + 1 total agents for t potentially faulty agents.
- **WHEN (Context/Regime):** Distributed uniform consensus among n rational agents that prefer consensus, where up to t agents may commit general omission failures (crash, send omission, or receive omission).
- **WHY IT BREAKS:** Send and receive omissions obscure which endpoint failed and require combining link-endpoint failures with message-chain validation; the Nash equilibrium guaranteeing rational agents gain nothing by deviating breaks down unless n > 2t + 1.
- **PROOF:** "Rational Uniform Consensus with General Omission Failures" (arXiv:2208.07740v1) establishes that its rational uniform consensus protocol with link-state conversion and message-chain validation forms a Nash equilibrium when n > 2t + 1. ([source](http://arxiv.org/abs/2208.07740v1))

### `PROG-035` — fault_tolerant_consensus
- **DON'T:** Do NOT rely on single-node crash-detection assumptions when faulty consensus agents can commit send or receive omission failures.
- **WHEN (Context/Regime):** Consensus protocols in distributed systems where faulty agents may omit sending or receiving required messages without halting cleanly.
- **WHY IT BREAKS:** An omitted message leaves it ambiguous whether the sender failed to transmit or the receiver failed to accept, preventing single-node fault attribution unless failures at both ends of each link are combined into a link-state model and messages are verified via message chains.
- **PROOF:** "Rational Uniform Consensus with General Omission Failures" (arXiv:2208.07740v1) demonstrates that send/receive omissions defeat single-node crash detection and must be converted into a two-endpoint link-state model paired with a message-chain validation mechanism to detect faulty behavior. ([source](http://arxiv.org/abs/2208.07740v1))

### `PROG-036` — fhe_compiler_verification
- **DON'T:** Do NOT rely on crash monitoring or manual ground-truth test oracles to verify FHE programming frameworks that compile high-level programs into low-level FHE operations.
- **WHEN (Context/Regime):** Developing, testing, or operating multi-layered FHE software stacks translating high-level programs into FHE operations for privacy-sensitive cloud, finance, or healthcare workloads.
- **WHY IT BREAKS:** Implementation logic bugs in the multi-layered FHE translation pipeline rarely cause crashes and instead silently corrupt encrypted computations while returning valid-looking ciphertexts, compromising integrity and availability unless tested with FHE-semantic metamorphic relations.
- **PROOF:** "Detecting and Understanding Vulnerabilities in Fully Homomorphic Encryption Frameworks" (arXiv:2606.22519v1) evaluated the FHE-semantic metamorphic testing tool HERTA across 3 leading industry FHE frameworks and uncovered 21 previously unknown bugs impacting integrity and availability. ([source](http://arxiv.org/abs/2606.22519v1))

### `PROG-037` — floating_point_numerics
- **DON'T:** NEVER treat fixed-digit floating-point arithmetic (especially base-2) as exact real-number or exact finite-decimal arithmetic.
- **WHEN (Context/Regime):** Any computation using binary or decimal floating-point representations with a fixed-digit significand for division, addition, or rational/decimal values.
- **WHY IT BREAKS:** Values requiring more significand digits than allocated—or non-terminating expansions in the chosen base—are rounded to the nearest representable floating-point value after operations, silently introducing approximation error relative to exact real arithmetic.
- **PROOF:** In 5-digit base-10 floating point, 7716/625 = 12.3456 cannot be represented exactly and rounds to 12.346, while 1/3 = 0.3333... is non-terminating in any finite base-10 digit width. ([source](https://en.wikipedia.org/wiki/Floating-point_arithmetic))

### `PROG-038` — floating_point_numerics
- **DON'T:** DO NOT assume uniform precision or constant step spacing between consecutive representable floating-point values across different orders of magnitude.
- **WHEN (Context/Regime):** Floating-point arithmetic combining values of differing magnitudes or relying on fixed absolute granularity across exponents.
- **WHY IT BREAKS:** Because a floating-point number encodes a fixed-width significand scaled by an exponent, the gap between adjacent representable numbers grows with the exponent, causing low-order digits of smaller addends to round away silently when added to larger values.
- **PROOF:** In 5-digit base-10 floating point, 12.345 + 1.0001 = 13.3451 must be rounded to 13.345, discarding the 0.0001 precision as the magnitude shifts. ([source](https://en.wikipedia.org/wiki/Floating-point_arithmetic))

### `PROG-039` — garbage_collection
- **DON'T:** DO NOT create new references to an object inside its garbage-collector finalizer unless the runtime explicitly supports object resurrection.
- **WHEN (Context/Regime):** Object-oriented garbage-collected runtimes executing user-defined finalizers during object reclamation.
- **WHY IT BREAKS:** Garbage collection guarantees reference safety by destroying only unreachable objects with zero incoming pointers; if a finalizer stores a new reference to the object being destroyed without resurrection semantics, that newly created reference becomes dangling upon reclamation.
- **PROOF:** GC finalization invariant: garbage collectors avoid dangling references via reachability tracing or reference counting, but a finalizer creating new incoming references breaks unreachability unless object resurrection is handled. ([source](https://en.wikipedia.org/wiki/Dangling_pointer))

### `PROG-040` — go_dependency_management_grpc
- **DON'T:** Do not run `go get google.golang.org/grpc@latest` or upgrade `google.golang.org/grpc` to `v1.30.0` in Go modules that depend on `go.etcd.io/etcd/v3/clientv3/naming`.
- **WHEN (Context/Regime):** Updating gRPC dependencies via Go modules in services importing `go.etcd.io/etcd/v3/clientv3/naming`.
- **WHY IT BREAKS:** `grpc-go` PR #3314 deleted the previously deprecated `google.golang.org/grpc/naming` package in `v1.30.0`, causing `go mod tidy` and compilation of etcd `clientv3/naming` dependents to fail with missing-package errors.
- **PROOF:** GitHub issue etcd-io/etcd#12124 (referencing `grpc/grpc-go#3314`): running `go get google.golang.org/grpc@latest` (resolving `v1.30.0`) followed by `go mod tidy` failed because `go.etcd.io/etcd/v3/clientv3/naming` imports `google.golang.org/grpc/naming`, which `grpc-go` removed in `v1.30.0` in favor of `google.golang.org/grpc/resolver`. ([source](https://github.com/etcd-io/etcd/issues/12124))

### `PROG-041` — go_production_binary_debugging
- **DON'T:** Do not rely exclusively on compiler-aided static or dynamic concurrency detectors to pinpoint Go concurrency bugs in production or mixed-language (Go plus external non-Go libraries) binaries.
- **WHEN (Context/Regime):** Diagnosing goroutine/channel concurrency bugs in production environments lacking source code for the application or external libraries, or in polyglot programs mixing Go with other languages.
- **WHY IT BREAKS:** Compiler-instrumented Go detectors require full source availability and recompilation of all components and only support pure Go codebases, rendering them inapplicable to closed-source production deployments and hybrid binaries.
- **PROOF:** In "BinGo: Pinpointing Concurrency Bugs in Go via Binary Analysis", dynamic binary analysis correlated with Go goroutine and channel semantics identified concurrency bugs in real applications with zero false positives and moderate overhead without source code, recompilation, or runtime modification. ([source](http://arxiv.org/abs/2201.06753v2))

### `PROG-042` — homomorphic-encryption
- **DON'T:** DO NOT pre-generate a TFHE-rs radix WoPBS lookup table with WopbsKey::generate_lut_radix(&ct, ...) and reuse it after operations like server_key.smart_mul that alter the ciphertext's degree or carry state.
- **WHEN (Context/Regime):** When evaluating radix lookup tables using tfhe::integer::wopbs::WopbsKey (e.g., PARAM_MESSAGE_2_CARRY_2_KS_PBS with WOPBS_PARAM_MESSAGE_2_CARRY_2_KS_PBS) on ciphertexts whose degree varies across homomorphic operations prior to wopbs().
- **WHY IT BREAKS:** WopbsKey::generate_lut_radix is not carry-invariant and depends on the passed ciphertext's degree/carry state; once smart_mul changes ct's degree, applying the pre-generated LUT via wopbs(&ct, &lut) after keyswitch_to_wopbs_params mismatches the ciphertext's degree and produces an incorrect decrypted value.
- **PROOF:** tfhe-rs issue #1016: generating lut_1 via wopbs_key.generate_lut_radix(&ct, ...) on ct=encrypt(2), running ct = server_key.smart_mul(&mut ct, &mut ct_2) (2*4=8), keyswitching to WoPBS params, and running wopbs(&ct, &lut_1) does not yield the expected LUT output for 8. ([source](https://github.com/zama-ai/tfhe-rs/issues/1016))

### `PROG-043` — hybrid_program_analysis
- **DON'T:** Do NOT run standalone symbolic execution across entire large programs expecting it to maximize deep function coverage efficiently.
- **WHEN (Context/Regime):** When analyzing large programs to maximize in-depth function coverage under finite time and solver budgets.
- **WHY IT BREAKS:** Pure symbolic execution suffers from exponential path explosion and heavy SMT solver query bottlenecks on shallow paths, exhausting time budgets before reaching deep functions.
- **PROOF:** In "Improving Function Coverage with Munch: A Hybrid Fuzzing and Directed Symbolic Execution Approach", testing nine large open-source programs showed that hybrid fuzzing plus directed symbolic execution achieved higher in-depth function coverage with lower total analysis time and fewer SMT solver queries than symbolic execution alone. ([source](http://arxiv.org/abs/1711.09362v2))

### `PROG-044` — integer_arithmetic
- **DON'T:** NEVER perform unguarded arithmetic on fixed-width integers when inputs or intermediate values can exceed the representable signed or unsigned bit-width bounds.
- **WHEN (Context/Regime):** Fixed-width integer operations in binary or decimal hardware/software without overflow checks or wider accumulators.
- **WHY IT BREAKS:** When an operation produces a mathematical value outside the allocated W-bit range, standard processors store the result modulo 2^W; in two's complement this can flip the high-order sign bit (turning positive results negative), creating silent numerical corruption and reliability or security vulnerabilities.
- **PROOF:** In 32-bit binary arithmetic, unsigned integers span 0 to 2^32 - 1 (4,294,967,295) and signed two's-complement integers span -2^31 (-2,147,483,648) to 2^31 - 1 (2,147,483,647); exceeding the limit wraps modulo 2^W and flips the two's-complement sign bit. ([source](https://en.wikipedia.org/wiki/Integer_overflow))

### `PROG-045` — integer_arithmetic
- **DON'T:** DO NOT assume integer overflow produces identical wraparound behavior across standard CPUs and GPU/DSP architectures.
- **WHEN (Context/Regime):** Porting or sharing integer arithmetic logic between general-purpose CPUs and GPUs/DSPs that implement saturation arithmetic.
- **WHY IT BREAKS:** Where CPUs wrap overflowed bits modulo 2^W, saturation-arithmetic hardware clamps results above the maximum or below the minimum to the range boundary, yielding completely different values for the same overflowing inputs.
- **PROOF:** Standard integer units yield results modulo 2^W on overflow, whereas processors with saturation arithmetic (GPUs and DSPs) clamp out-of-range values to the minimum or maximum representable bound. ([source](https://en.wikipedia.org/wiki/Integer_overflow))

### `PROG-046` — java_orm_jdbc_database_access
- **DON'T:** Do not assume adopting an ORM such as Hibernate eliminates relational database access defects or keeps failures concentrated in SQL syntax rather than framework API misuse.
- **WHEN (Context/Regime):** When maintaining or auditing large-scale Java applications backed by relational DBMSs (such as MySQL or PostgreSQL) using JDBC or Hibernate.
- **WHY IT BREAKS:** Switching from raw JDBC to Hibernate shifts the dominant failure mode from hand-written SQL query bugs (54% in JDBC) to ORM API misuse (38.7% in Hibernate) alongside Schema defects rather than removing application-DB boundary bugs.
- **PROOF:** In "An Empirical Study on the Characteristics of Database Access Bugs in Java Applications" (423 bugs across seven large-scale Java open-source applications), SQL queries, Schema, and API bugs covered 84.2% of all database access bugs, with SQL queries dominating JDBC (54%) and API misuse dominating Hibernate (38.7%). ([source](http://arxiv.org/abs/2405.15008v1))

### `PROG-047` — java_persistence
- **DON'T:** Do NOT apply uniform bug-prevention strategies across JDBC and Hibernate database-access layers, or assume an ORM eliminates DB-access defects by replacing raw SQL.
- **WHEN (Context/Regime):** Developing or maintaining Java applications backed by relational DBMSs (MySQL, PostgreSQL) via JDBC or Hibernate.
- **WHY IT BREAKS:** While SQL queries, Schema, and API defects cover 84.2% of database-access bugs, changing the persistence layer shifts the dominant failure mode: raw SQL query errors account for 54% of DB-access bugs in JDBC, whereas ORM API misuse accounts for 38.7% in Hibernate (and DB-access bug fixes modify different files than non-DB bug fixes).
- **PROOF:** In "An Empirical Study on the Characteristics of Database Access Bugs in Java Applications" (arXiv:2405.15008v1), manual analysis of 423 database access bugs across seven large-scale Java open-source applications using MySQL/PostgreSQL found SQL queries, Schema, and API caused 84.2% of bugs, with SQL query bugs dominating JDBC (54%) and API bugs dominating Hibernate (38.7%). ([source](http://arxiv.org/abs/2405.15008v1))

### `PROG-048` — memory_safety
- **DON'T:** NEVER retain or dereference a pointer to deleted or deallocated memory without clearing or updating every pointer referencing that address.
- **WHEN (Context/Regime):** Manual memory management or object destruction in systems languages where pointers outlive deallocated heap/stack allocations.
- **WHY IT BREAKS:** Deallocation does not invalidate existing pointer values; once the allocator reuses that address for different data, another process, or allocator metadata, dereferencing or writing through the stale pointer causes unpredictable reads, silent data corruption, segfaults/GPFs, or kernel instability.
- **PROOF:** Dangling pointer failure modes: allocator reuse causes silent corruption of unrelated data on write, segfaults (UNIX/Linux) or general protection faults (Windows) if reallocated to another process, or system instability if privileged code overwrites kernel allocator bookkeeping. ([source](https://en.wikipedia.org/wiki/Dangling_pointer))

### `PROG-049` — memory_safety
- **DON'T:** NEVER use or dereference a declared pointer prior to explicitly initializing it to a valid target or known null state.
- **WHEN (Context/Regime):** Programming languages that permit declaring pointer variables without mandatory default initialization.
- **WHY IT BREAKS:** An uninitialized (wild) pointer holds an arbitrary bit pattern rather than a valid object address, so dereferencing it reads garbage, silently corrupts unrelated memory, or triggers protection faults.
- **PROOF:** Wild pointer behavior: uninitialized pointers exhibit the same erratic memory-corruption and fault modes as dangling pointers when read or written before assignment. ([source](https://en.wikipedia.org/wiki/Dangling_pointer))

### `PROG-050` — mysql/ddl
- **DON'T:** DO NOT use CREATE INDEX IF NOT EXISTS syntax in MySQL DDL scripts.
- **WHEN (Context/Regime):** Writing idempotent index-creation migrations for MySQL databases.
- **WHY IT BREAKS:** MySQL grammar lacks the CREATE INDEX IF NOT EXISTS clause, causing migration scripts to abort immediately with ERROR 1064 (42000) syntax error.
- **PROOF:** "MySQL does not support the obvious format: CREATE INDEX IF NOT EXISTS index_name ON table(column) ERROR 1064 (42000): You have an error in your SQL syntax" ([source](https://dba.stackexchange.com/a/24541))

### `PROG-051` — mysql/ddl
- **DON'T:** DO NOT run ALTER TABLE ... ADD INDEX (col) in MySQL without first querying INFORMATION_SCHEMA.STATISTICS to verify the index does not already exist.
- **WHEN (Context/Regime):** Re-running schema setup or migration scripts that add indexes via ALTER TABLE ... ADD INDEX in MySQL.
- **WHY IT BREAKS:** ALTER TABLE ... ADD INDEX performs no existence check and silently creates duplicate indexes under auto-suffixed names (such as col and col_1), consuming extra storage and degrading write throughput.
- **PROOF:** "ALTER TABLE table_name ADD INDEX (column_to_index); ALTER TABLE table_name ADD INDEX (column_to_index); This will definitely create two indexes without checking. Each index will be assigned a name (perhaps column_to_index,column_to_index_1)." ([source](https://dba.stackexchange.com/a/24541))

### `PROG-052` — package_management
- **DON'T:** DO NOT force a single global installed version of a shared package or library when multiple installed software packages require incompatible versions of it.
- **WHEN (Context/Regime):** Software environments where multiple installed packages depend on the same shared library at conflicting versions.
- **WHY IT BREAKS:** When only one version of a shared package can reside in the environment, replacing it with an older or newer version to fix one dependent invalidates the version constraints of other dependents, creating a cascading chain of broken packages instead of resolving the conflict.
- **PROOF:** Dependency hell mechanism: upgrading or downgrading a single-version shared package to satisfy one dependent breaks other dependents, shifting incompatibility to another package set. ([source](https://en.wikipedia.org/wiki/Dependency_hell))

### `PROG-053` — paid-acquisition-checkout
- **DON'T:** DO NOT create the user record, charge a credit card via a third-party processor, and return confirmation inside one combined SPA checkout transaction.
- **WHEN (Context/Regime):** When building a Single-Page Application (SPA) paid-signup or checkout funnel backed by an external third-party payment gateway.
- **WHY IT BREAKS:** If your internal database transaction fails or rolls back after the external gateway already captured the card charge, the customer's money is debited while your database retains zero record of the user or order—creating orphaned paying customers with no account and no automated recovery path.
- **PROOF:** In HN #33681263, a Starlink buyer's SPA signup captured payment to Starlink Internet Services Limited with no account or confirmation for weeks; [coding123] diagnoses the combined DB+CC rollback trap and specifies committing the user record in a separate transaction before displaying card collection. ([source](https://news.ycombinator.com/item?id=33681263))

### `PROG-054` — performance
- **DON'T:** NEVER assume internal network bandwidth is the microservice bottleneck or expect wire-rate throughput when endpoints execute uncached database queries.
- **WHEN (Context/Regime):** When sizing microservice throughput over 1 Gbps+ internal networks serving ~5 KB JSON payloads backed by ~10 ms uncached database queries.
- **WHY IT BREAKS:** A 1 Gbps link carries ~26,214 5-KB JSON responses/s per server pair, whereas an uncached 10 ms database query caps throughput at 100 queries/s—over 260x slower than the wire—so adding API servers hits the database latency wall immediately without caching and query optimization.
- **PROOF:** 1 Gbps is 131 072 KB per second. If an average JSON response is 5 KB (which is quite a lot!), you can send 26 214 responses per second through the wire with just with one pair of machines... If an average non-cached query to a database takes 10 ms., you're limited to 100 queries per second. 100 queries. 26 214 responses. ([source](https://softwareengineering.stackexchange.com/a/275741))

### `PROG-055` — postgresql/administration
- **DON'T:** DO NOT assume DROP DATABASE ... WITH (FORCE) (or dropdb on PostgreSQL 12 and earlier) will unconditionally drop a database that still has active state or unprivileged callers.
- **WHEN (Context/Regime):** Force-dropping a PostgreSQL database via dropdb or DROP DATABASE mydb WITH (FORCE) while sessions, replication, or 2PC transactions exist.
- **WHY IT BREAKS:** On PostgreSQL 12 and earlier, dropdb wraps plain DROP DATABASE and fails on any active connection; on PostgreSQL 13+, WITH (FORCE) still aborts if prepared transactions, active logical replication slots, or subscriptions exist, or if the executing user lacks pg_terminate_backend privileges.
- **PROOF:** "In PostgreSQL 12 and earlier , you cannot drop a database while clients are connected to it. At least, not with the dropdb utility" and for PG 13+ WITH (FORCE): "It doesn't terminate if prepared transactions, active logical replication slots or subscriptions are present in the target database. This will fail if the current user has no permissions to terminate other connections." ([source](https://dba.stackexchange.com/a/11895))

### `PROG-056` — postgresql/administration
- **DON'T:** DO NOT rely on ALTER DATABASE <db> CONNECTION LIMIT 0 to lock out reconnections during a manual force-drop, and DO NOT execute the drop while connected to the target database.
- **WHEN (Context/Regime):** Executing the three-step manual force-drop sequence (block connections, pg_terminate_backend, DROP DATABASE) on PostgreSQL 12 and earlier.
- **WHY IT BREAKS:** CONNECTION LIMIT 0 does not prevent superusers from reconnecting in the race window between pg_terminate_backend and DROP DATABASE (requiring pg_database.datallowconn = 'false' as superuser to block all logins), and being connected to the target database prevents dropping it.
- **PROOF:** "Do not use the database you want to drop." and "/* Method 2: use ALTER DATABASE. Superusers still can connect! ALTER DATABASE mydb CONNECTION LIMIT 0; */" vs "UPDATE pg_database SET datallowconn = 'false' WHERE datname = 'mydb';". ([source](https://dba.stackexchange.com/a/11895))

### `PROG-057` — postgresql/authentication
- **DON'T:** DO NOT switch PostgreSQL pg_hba.conf from md5 to scram-sha-256 without verifying client driver support, and DO NOT retain md5 where determined password attacks are in threat scope.
- **WHEN (Context/Regime):** Configuring pg_hba.conf authentication methods for external or legacy application clients connecting to PostgreSQL.
- **WHY IT BREAKS:** MD5 password hashing in pg_hba.conf is vulnerable to determined cryptographic attacks, whereas upgrading the rule to scram-sha-256 causes older PostgreSQL client libraries lacking SCRAM support to fail authentication outright.
- **PROOF:** "The authentication method was updated from md5 to scram-sha-256 because \"the MD5 hash algorithm is nowadays no longer considered secure against determined attacks.\" Please note that scram-sha-256 \"is the most secure of the currently provided methods, but it is not supported by older client libraries.\"" ([source](https://dba.stackexchange.com/a/84002))

### `PROG-058` — postgresql/indexing
- **DON'T:** DO NOT index opposing-direction multi-column range queries (col1 <= X AND col2 >= Y) with uniform ascending B-tree sort order on both range columns.
- **WHEN (Context/Regime):** Querying an interval table with an equality predicate followed by two range bounds of opposite direction (e.g., id_phi = 0 AND start_date_time <= t1 AND end_date_time >= t2) over millions of rows.
- **WHY IT BREAKS:** While single-column B-trees can scan backwards nearly as fast as forwards, an all-ascending index on (eq_col, start_ts, end_ts) forces PostgreSQL to scan every row matching the first two columns and post-filter the third; inverting the third column (end_date_time DESC) orders qualifying rows first so range traversal stops immediately at the first non-qualifying boundary.
- **PROOF:** "CREATE INDEX idx_time_limits_ts_inverse ON time_limits (id_phi, start_date_time, end_date_time DESC ); ... These are queried with range conditions of inverted sort order ( <= , >= ). ... The way you had the index, it has to read all rows matching on the first two columns and then filter on the third." ([source](https://dba.stackexchange.com/a/39599))

### `PROG-059` — postgresql/indexing
- **DON'T:** DO NOT add a separate single-column B-tree index on (a) when a composite B-tree index on (a, b) already exists.
- **WHEN (Context/Regime):** Maintaining default B-tree indexes in PostgreSQL where queries filter on both (a, b) and (a) alone.
- **WHY IT BREAKS:** Because a B-tree on (a, b) already satisfies all queries that an index on (a) can serve, keeping a standalone (a) index wastes disk/MAXALIGN-padded space, splits buffer cache residency across two structures instead of keeping one shared index hot, and adds write overhead.
- **PROOF:** "All of this applies to (default) B-tree indices, not other types. A composite index on (a,b) supports every query that an index on just (a) would. ... So an additional index on just (a) is redundant. ... The chance for it (or parts of it) to reside in (fast) cache grows when shared." ([source](https://dba.stackexchange.com/a/27493))

### `PROG-060` — postgresql/indexing
- **DON'T:** DO NOT assume a composite B-tree index on (b, a) serves queries on (a) like (a, b) does, or that adding b to (a) preserves PostgreSQL 13+ index deduplication savings.
- **WHEN (Context/Regime):** Choosing column order in a PostgreSQL composite B-tree index or consolidating (a) into (a, b) on PostgreSQL 13+.
- **WHY IT BREAKS:** B-tree leading-column usability is asymmetric so (b, a) cannot optimize standalone (a) predicates, and appending b reduces key duplication (even when a is unique under MVCC multi-version entries), shrinking PostgreSQL 13+ index deduplication compression.
- **PROOF:** "The same is not true for (b,a) vs. (a) ." and "Since Postgres 13 , index deduplication changes the picture gradually. Repeated index values can be compressed. An index on (a,b) is often less duplicative, so it gains less from deduplication. ... (There can still be duplicative entries due to the MVCC model, only one visible to any transaction at the same time, so adding b can still have a minor effect.)" ([source](https://dba.stackexchange.com/a/27493))

### `PROG-061` — postgresql/psql
- **DON'T:** DO NOT expect psql commands like \d or \dt to display tables belonging to other databases in the same PostgreSQL cluster or schemas outside search_path.
- **WHEN (Context/Regime):** Connecting to PostgreSQL via psql (e.g., landing in the default postgres database) after creating tables in another database or non-search_path schema.
- **WHY IT BREAKS:** PostgreSQL binds psql metadata visibility strictly to the single connected database and active search_path; tables in other databases remain completely hidden until you switch connections with \c <db_name>, and bare \dt omits schemas outside search_path unless you use \dt *..
- **PROOF:** "You will never see tables in other databases, these tables aren't visible. You have to connect to the correct database to see its tables (and other objects)." and "\dt : list all tables in the current database using your search_path" vs "\dt *. : list all tables in the current database regardless your search_path". ([source](https://dba.stackexchange.com/a/1288))

### `PROG-062` — postgresql/sql
- **DON'T:** DO NOT write INSERT INTO ... VALUES (SELECT ...) or rely on INSERT INTO target SELECT * positional column ordering without listing columns explicitly on both sides.
- **WHEN (Context/Regime):** Copying rows between tables in PostgreSQL (especially when target and source schemas differ, such as an audit/version table with an extra surrogate serial id, or when columns evolve).
- **WHY IT BREAKS:** Wrapping a SELECT inside VALUES (...) triggers an immediate SQL syntax error, and omitting explicit column lists in INSERT INTO ... SELECT * couples correctness to identical column counts and positional order, causing insertion errors or silent mis-mapping whenever columns differ or are altered.
- **PROOF:** "INSERT INTO items_ver VALUES (SELECT * FROM items WHERE item_id = 2); ... ERROR: syntax error at or near \"select\"" and "relying on column order is a bug waiting to happen (it can change, as can the number of columns) ... you should explicitly list columns for both the table you are inserting into and the query you are using for the source data". ([source](https://dba.stackexchange.com/a/2974))

### `PROG-063` — postgresql_character_encodings
- **DON'T:** DO NOT create PostgreSQL databases with the SQL_ASCII encoding for general text storage or when encoding conversions are needed.
- **WHEN (Context/Regime):** When storing text from clients or expecting PostgreSQL encoding conversion functions to transcode characters between encodings.
- **WHY IT BREAKS:** SQL_ASCII performs no character conversions in PostgreSQL encoding conversion functions; original raw bytes are simply treated as being in the target encoding subject only to validity checks without regard for byte meaning, causing a database to silently accumulate a mixture of different encodings with no reliable way to recover the original characters.
- **PROOF:** PostgreSQL 'Don't Do This' wiki documents that SQL_ASCII means 'no conversions' for all encoding conversion functions, resulting in an unrecoverable mixture of encodings unless extreme external care is taken. ([source](https://wiki.postgresql.org/wiki/Don%27t_Do_This))

### `PROG-064` — postgresql_character_encodings
- **DON'T:** DO NOT default to SQL_ASCII as the first choice even when ingesting unlabelled mixed-encoding inputs such as IRC channel logs or non-MIME-compliant emails.
- **WHEN (Context/Regime):** When designing PostgreSQL storage for legacy or unlabelled byte streams with mixed or unknown character encodings.
- **WHY IT BREAKS:** Using SQL_ASCII mixes arbitrary byte sequences inside text fields without encoding boundaries; storing raw bytes in bytea preserves binary payloads without false text conversion semantics, or autodetecting UTF8 while assuming non-UTF8 bytes belong to a specific fallback encoding like WIN1252 enforces deterministic decoding.
- **PROOF:** PostgreSQL 'Don't Do This' wiki explicitly advises using bytea or UTF8 autodetection with a specific fallback such as WIN1252 before considering SQL_ASCII as a last resort. ([source](https://wiki.postgresql.org/wiki/Don%27t_Do_This))

### `PROG-065` — postgresql_data_types
- **DON'T:** NEVER use PostgreSQL's money data type for financial amounts that require sub-cent precision or exact rounding semantics.
- **WHEN (Context/Regime):** When designing PostgreSQL database schemas for monetary values, pricing, interest, or currency calculations where fractional cents occur or predictable decimal rounding is required.
- **WHY IT BREAKS:** PostgreSQL implements money as a fixed-point machine integer that cannot represent fractions of a cent (or equivalent currency subunits) and applies built-in rounding behavior that diverges from standard financial rounding rules, silently truncating or misrounding amounts; numeric should be used instead.
- **PROOF:** PostgreSQL wiki "Don't Do This" documents that the money type is implemented as a machine int lacking sub-cent precision and producing undesirable rounding behavior, recommending numeric instead. ([source](https://wiki.postgresql.org/wiki/Don%27t_Do_This))

### `PROG-066` — postgresql_data_types
- **DON'T:** DO NOT store currency values in PostgreSQL's money column type without an explicit currency column, nor alter lc_monetary on databases containing money columns.
- **WHEN (Context/Regime):** When storing monetary amounts across multiple currencies or in PostgreSQL clusters where the lc_monetary locale setting may change across sessions, migrations, or servers.
- **WHY IT BREAKS:** The money type stores no currency identifier alongside the numeric value and assumes every money column matches the database's current lc_monetary locale setting, so changing lc_monetary silently reinterprets stored amounts under a different currency symbol and formatting scale.
- **PROOF:** PostgreSQL wiki "Don't Do This" shows that inserting '$10.00' into a money column while lc_monetary is 'en_US.UTF-8' retrieves as '10,00 Lei' or '¥1,000' if lc_monetary is subsequently changed. ([source](https://wiki.postgresql.org/wiki/Don%27t_Do_This))

### `PROG-067` — postgresql_datetime
- **DON'T:** DO NOT store now() into a reduced-precision timestamp or time column assuming PostgreSQL truncates sub-second fractional digits
- **WHEN (Context/Regime):** When inserting or defaulting high-precision timestamps such as now() into a PostgreSQL column that drops fractional seconds
- **WHY IT BREAKS:** PostgreSQL rounds off the fractional part instead of truncating it, so timestamps with fractional seconds >= 0.5 are rounded up and stored up to half a second in the future.
- **PROOF:** PostgreSQL Don't Do This wiki explains that storing now() into a column with reduced fractional precision rounds the fractional part and can store a value half a second in the future. ([source](https://wiki.postgresql.org/wiki/Don%27t_Do_This))

### `PROG-068` — postgresql_identifiers
- **DON'T:** DO NOT use uppercase characters in PostgreSQL table, column, or function identifiers; restrict names to `a-z`, `0-9`, and `_`.
- **WHEN (Context/Regime):** Defining PostgreSQL tables, columns, functions, or other schema objects accessed by hand or across multiple database tools/ORMs that quote identifiers inconsistently.
- **WHY IT BREAKS:** PostgreSQL folds all unquoted identifiers to lowercase while preserving exact casing on double-quoted identifiers. Any mismatch between tools that auto-quote identifiers and queries or tools that do not causes identifier lookup failures ("no such table").
- **PROOF:** `create table Foo()` creates `foo` (causing `select * from "Foo"` to fail with "no such table"), whereas `create table "Bar"()` creates `Bar` (causing `select * from Bar` and `select * from bar` to fail with "no such table"). ([source](https://wiki.postgresql.org/wiki/Don%27t_Do_This))

### `PROG-069` — postgresql_identifiers
- **DON'T:** DO NOT bake mixed-case or space-separated "pretty" report labels directly into PostgreSQL table or column definitions.
- **WHEN (Context/Regime):** Designing PostgreSQL tables whose columns need human-readable capitalization or spacing in report outputs.
- **WHY IT BREAKS:** Encoding presentation casing into underlying table or column names forces every query and tool to double-quote those identifiers consistently or fail with missing-identifier errors, whereas query-level `AS "..."` aliases achieve the display format without polluting schema identifiers.
- **PROOF:** Keep schema identifiers lowercase and apply output aliases at query time, e.g., `select character_name as "Character Name" from foo`. ([source](https://wiki.postgresql.org/wiki/Don%27t_Do_This))

### `PROG-070` — postgresql_partitioning
- **DON'T:** NEVER use PostgreSQL table inheritance (INHERITS) to implement table partitioning.
- **WHEN (Context/Regime):** When partitioning a large table across child tables in PostgreSQL (outside niche temporal_tables row-versioning shortcuts, which still carry parent-table caveats).
- **WHY IT BREAKS:** Inheritance-based partitioning requires bespoke code to route tuples and manage child tables, whereas PostgreSQL's native declarative partitioning handles tuple routing directly in the engine without custom code.
- **PROOF:** PostgreSQL 'Don't Do This' wiki states table inheritance should 'Never …almost' be used because native table partitioning replaced it with built-in tuple routing without bespoke code. ([source](https://wiki.postgresql.org/wiki/Don%27t_Do_This))

### `PROG-071` — postgresql_plpgsql_migration
- **DON'T:** DO NOT port temporary-table-based intermediate result patterns directly from other database systems as the default in PostgreSQL functions.
- **WHEN (Context/Regime):** When migrating stored procedures from other RDBMSs or returning small/short-lived intermediate result sets from PL/pgSQL functions.
- **WHY IT BREAKS:** Other database systems implement temporary tables with different storage and performance characteristics, whereas PostgreSQL incurs full table DDL and DML overhead for creation, population, and deletion; subqueries, WITH CTEs, RETURN QUERY, and PL/pgSQL composite-type arrays avoid catalog churn and DDL overhead.
- **PROOF:** PostgreSQL 'Don't Do This' wiki highlights cross-database migration traps and recommends replacing temporary-table-and-return functions with RETURNS TABLE + RETURN QUERY, WITH CTEs, subqueries, or arrays of composite types. ([source](https://wiki.postgresql.org/wiki/Don%27t_Do_This))

### `PROG-072` — postgresql_psql_authentication
- **DON'T:** DO NOT pass --password or -W to psql to connect routinely or to test whether a database user's password works.
- **WHEN (Context/Regime):** When connecting with psql, especially against a server configured for peer authentication or when verifying user credentials and permissions.
- **WHY IT BREAKS:** Passing --password/-W forces psql to prompt for a password before attempting to connect, even if the server does not require one. Under peer authentication, psql still logs you in when the user has no password set or when you enter the wrong password, creating the false impression that password authentication is enforced and your password is valid while subsequent connections from localhost or other OS users fail.
- **PROOF:** PostgreSQL 'Don't Do This' wiki notes that psql prompts automatically whenever the server requires a password, whereas -W causes misleading login successes under peer authentication. ([source](https://wiki.postgresql.org/wiki/Don%27t_Do_This))

### `PROG-073` — postgresql_query_execution
- **DON'T:** DO NOT assume that replacing temporary tables with WITH CTEs, RETURN QUERY, or PL/pgSQL composite arrays guarantees all intermediate processing remains in RAM.
- **WHEN (Context/Regime):** When processing sufficiently large intermediate result sets via CTEs, RETURN QUERY, or PL/pgSQL arrays of composite types.
- **WHY IT BREAKS:** Although CTEs, RETURN QUERY, and composite arrays eliminate system catalog DDL churn and work in read-only transactions, PostgreSQL does not pin all intermediate query/procedural state to RAM and will spill sufficiently large intermediate results to temporary files on disk.
- **PROOF:** PostgreSQL 'Don't Do This' wiki notes that temp-table alternatives 'do not guarantee that all processing occurs in RAM; sufficiently large intermediate results may spill to temporary files'. ([source](https://wiki.postgresql.org/wiki/Don%27t_Do_This))

### `PROG-074` — postgresql_query_planning
- **DON'T:** DO NOT use char(n) columns in tables queried by drivers that bind string parameters explicitly as text or varchar
- **WHEN (Context/Regime):** When an indexed char(n) column is compared against a parameterized query whose database driver explicitly types the bound parameter as text or varchar
- **WHY IT BREAKS:** The type discrepancy between char(n) and the explicitly typed text or varchar parameter can prevent PostgreSQL from using an index on the char(n) column, causing hidden production slowdowns that do not appear when running ad-hoc manual queries.
- **PROOF:** PostgreSQL Don't Do This wiki warns that comparing a char(n) field against a parameter typed by a driver as text or varchar can unexpectedly prevent index usage and does not show up in manual queries. ([source](https://wiki.postgresql.org/wiki/Don%27t_Do_This))

### `PROG-075` — postgresql_replication_hot_standby
- **DON'T:** NEVER create or modify temporary tables inside PostgreSQL functions or queries intended to run on read-only replicas (hot standbys).
- **WHEN (Context/Regime):** When running read queries or STABLE PL/pgSQL functions against PostgreSQL hot-standby read-only replicas.
- **WHY IT BREAKS:** Temporary tables cannot be created or modified on PostgreSQL hot standbys; a function that otherwise only reads permanent tables becomes completely unusable on a read-only replica solely because it creates a temporary table for intermediate results.
- **PROOF:** PostgreSQL 'Don't Do This' wiki warns that temporary tables cannot be created or modified on hot standbys, whereas subqueries, CTEs (WITH), RETURN QUERY, and composite arrays run in read-only transactions. ([source](https://wiki.postgresql.org/wiki/Don%27t_Do_This))

### `PROG-076` — postgresql_rules_and_triggers
- **DON'T:** NEVER write non-trivial PostgreSQL RULEs (CREATE RULE) to implement conditional trigger-like logic.
- **WHEN (Context/Regime):** When intercepting SQL statements (INSERT, UPDATE, DELETE, SELECT) where developers intend conditional procedural behavior.
- **WHY IT BREAKS:** PostgreSQL rules appear to express conditional logic, but they actually rewrite the incoming query to modify it or append additional queries to it, causing non-trivial rules to behave incorrectly under query rewriting semantics.
- **PROOF:** PostgreSQL 'Don't Do This' wiki explicitly states that rules rewrite queries rather than acting as conditional logic and warns that 'all non-trivial rules are incorrect'. ([source](https://wiki.postgresql.org/wiki/Don%27t_Do_This))

### `PROG-077` — postgresql_schema_validation
- **DON'T:** DO NOT use char(n) to store or enforce fixed-length identifiers such as country codes, hashes, or external IDs
- **WHEN (Context/Regime):** When modeling columns whose values must always be exactly N characters long in PostgreSQL
- **WHY IT BREAKS:** char(n) does not reject values shorter than n characters—it silently pads them with trailing spaces—providing no exact-length enforcement and no format validation compared to text with a CHECK constraint.
- **PROOF:** PostgreSQL Don't Do This wiki recommends text or a domain over text with CHECK(length(VALUE)=3) or CHECK(VALUE ~ '^[[:alpha:]]{3}$') instead of char(n) for country codes and hashes. ([source](https://wiki.postgresql.org/wiki/Don%27t_Do_This))

### `PROG-078` — postgresql_schema_validation
- **DON'T:** DO NOT rely on varchar(n) alone to enforce real string-format constraints on constrained text columns
- **WHEN (Context/Regime):** When a PostgreSQL text field requires validation rules beyond a maximum character count, such as minimum length or restricted character sets
- **WHY IT BREAKS:** varchar(n) only checks the upper character count and silently accepts empty strings, under-length values, or invalid characters, whereas a CHECK constraint on text/varchar enforces minimum length, character set, and maximum length in one place.
- **PROOF:** PostgreSQL Don't Do This wiki recommends replacing arbitrary varchar(n) caps with CHECK constraints that enforce minimum length, allowed characters, and maximum string length together. ([source](https://wiki.postgresql.org/wiki/Don%27t_Do_This))

### `PROG-079` — postgresql_sql
- **DON'T:** DO NOT use `NOT IN (SELECT ...)` in PostgreSQL when the subquery column can return `NULL`.
- **WHEN (Context/Regime):** Excluding rows in SQL using a subquery (`NOT IN (SELECT ...)`), unless the inner column is guaranteed non-null and `NULL` short-circuiting is intentionally desired.
- **WHY IT BREAKS:** `col IN (val, NULL)` evaluates to `TRUE` if `col = val` and `NULL` otherwise—never `FALSE`. Since `NOT (NULL)` evaluates to `NULL` rather than `TRUE`, `NOT (col IN (...))` can never evaluate to `TRUE` whenever any `NULL` appears in the subquery result, causing the entire query to return 0 rows.
- **PROOF:** `select * from foo where foo.col not in (select bar.x from bar);` returns 0 rows if any value of `bar.x` is `NULL`; rewriting as `select * from foo where not exists (select from bar where foo.col = bar.x);` avoids the `NULL` trap. ([source](https://wiki.postgresql.org/wiki/Don%27t_Do_This))

### `PROG-080` — postgresql_sql
- **DON'T:** DO NOT pass value lists or bound parameters that may contain `NULL` into PostgreSQL `NOT IN (...)`.
- **WHEN (Context/Regime):** Filtering with `NOT IN (list_of_values)` when values are supplied dynamically (e.g., via query parameters) or could include `NULL`, rather than strictly fixed non-null constants.
- **WHY IT BREAKS:** Three-valued SQL logic causes `col IN (..., NULL)` to return either `TRUE` or `NULL` (never `FALSE`). Negating `NULL` yields `NULL`, which fails the `WHERE` predicate for every row and silently drops the entire result set.
- **PROOF:** `select * from foo where col not in (1,null);` always returns 0 rows regardless of the values in `foo.col`. ([source](https://wiki.postgresql.org/wiki/Don%27t_Do_This))

### `PROG-081` — postgresql_sql
- **DON'T:** DO NOT use `NOT IN (SELECT ...)` for row exclusion on PostgreSQL tables that can grow beyond small test sizes.
- **WHEN (Context/Regime):** Writing exclusion queries between tables whose subquery output size can exceed PostgreSQL's small hashed-Subplan threshold.
- **WHY IT BREAKS:** Because of `NOT IN`'s `NULL` semantics, the PostgreSQL query planner cannot rewrite `NOT IN (SELECT ...)` into an anti-join and must execute either a hashed Subplan (permitted only for small result sets) or a plain Subplan with O(N^2) complexity.
- **PROOF:** Small-scale tests using `NOT IN (SELECT ...)` pass quickly via a hashed Subplan, but production queries degrade to an O(N^2) plain Subplan and slow down by 5 or more orders of magnitude once the size threshold is crossed; `NOT EXISTS (SELECT ...)` enables proper anti-join planning. ([source](https://wiki.postgresql.org/wiki/Don%27t_Do_This))

### `PROG-082` — postgresql_storage_performance
- **DON'T:** DO NOT use char(n) expecting fixed-width storage or faster string operations than varchar(n) or text
- **WHEN (Context/Regime):** When designing PostgreSQL table columns with multi-byte character encodings or seeking fixed-width storage efficiency
- **WHY IT BREAKS:** Multi-byte characters vary in byte length so PostgreSQL stores char(n) as a variable-length type anyway; the mandatory space-padding wastes disk/memory space and slows operations because spaces must be stripped in many execution contexts.
- **PROOF:** PostgreSQL Don't Do This wiki explains that char(n) is not a fixed-width storage type because characters can occupy multiple bytes, so it wastes space on padding while still using variable-length storage and running slower due to space stripping. ([source](https://wiki.postgresql.org/wiki/Don%27t_Do_This))

### `PROG-083` — postgresql_temporal
- **DON'T:** DO NOT use `BETWEEN` with date literals to filter PostgreSQL `timestamp` or `timestamptz` columns across consecutive periods.
- **WHEN (Context/Regime):** Querying continuous timestamp ranges (including translating habits from discrete integer or `date` `BETWEEN` queries).
- **WHY IT BREAKS:** `BETWEEN` evaluates a closed interval inclusive of both endpoints (`>=` start AND `<=` end). A date literal upper bound casts to midnight (`00:00:00.000000`), omitting the rest of that day while double-counting exact-midnight rows if the next period starts on the same date.
- **PROOF:** `SELECT * FROM blah WHERE timestampcol BETWEEN '2018-06-01' AND '2018-06-08'` includes `2018-06-08 00:00:00.000000` while excluding later timestamps on `2018-06-08`; replace with `SELECT * FROM blah WHERE timestampcol >= '2018-06-01' AND timestampcol < '2018-06-08'`. ([source](https://wiki.postgresql.org/wiki/Don%27t_Do_This))

### `PROG-084` — postgresql_temporal
- **DON'T:** DO NOT use `timestamp` (`timestamp without time zone`) in PostgreSQL to store real points in time that undergo cross-timezone or cross-DST arithmetic.
- **WHEN (Context/Regime):** Storing event instants whenever timestamps may originate from multiple locations/timezones or be compared or subtracted across Daylight Saving Time transitions.
- **WHY IT BREAKS:** `timestamp without time zone` records only a wall-clock date and time with no timezone or offset context, so PostgreSQL cannot resolve what absolute instant it represents when computing intervals across zones or across DST shifts.
- **PROOF:** `timestamptz` stores an absolute point in time (microseconds since January 1st, 2000 in UTC) and computes differences accurately across timezones and Daylight Saving Time changes, whereas `timestamp` stores only a timezone-less calendar-and-clock snapshot and produces wrong answers between different locations or summer vs. winter timestamps. ([source](https://wiki.postgresql.org/wiki/Don%27t_Do_This))

### `PROG-085` — postgresql_temporal
- **DON'T:** DO NOT store UTC timestamps in a PostgreSQL `timestamp` (`timestamp without time zone`) column.
- **WHEN (Context/Regime):** Migrating schemas or conventions from databases without proper timezone support to PostgreSQL where UTC storage is desired (use `timestamptz` instead).
- **WHY IT BREAKS:** PostgreSQL has no metadata indicating that a `timestamp without time zone` column holds UTC values, breaking implicit instant-aware timezone conversions and forcing error-prone multi-step `AT TIME ZONE` re-interpretation chains for every local-time calculation.
- **PROOF:** Finding "the midnight prior to `x.datecol` in `u.timezone`" on a naive UTC `timestamp without time zone` column requires `date_trunc('day', x.datecol AT TIME ZONE 'UTC' AT TIME ZONE u.timezone) AT TIME ZONE u.timezone AT TIME ZONE 'UTC'` instead of native `timestamptz` operations. ([source](https://wiki.postgresql.org/wiki/Don%27t_Do_This))

### `PROG-086` — postgresql_temporal
- **DON'T:** DO NOT truncate or compare `now()` directly against a naive UTC `timestamp without time zone` column without explicit round-trip `AT TIME ZONE` conversions.
- **WHEN (Context/Regime):** Computing user-timezone boundaries (such as local midnight) from `now()` when querying or comparing against a `timestamp without time zone` column storing UTC values.
- **WHY IT BREAKS:** Because `now()` returns `timestamptz` while a `timestamp without time zone` UTC column lacks timezone metadata, `AT TIME ZONE u.timezone` converts `now()` into an untyped local wall-clock `timestamp` that must be converted back through `u.timezone` to `timestamptz` and then re-cast to `'UTC'` to match the naive UTC column.
- **PROOF:** Computing "last midnight in `u.timezone`" as a naive UTC timestamp requires `date_trunc('day', now() AT TIME ZONE u.timezone) AT TIME ZONE u.timezone AT TIME ZONE 'UTC'`. ([source](https://wiki.postgresql.org/wiki/Don%27t_Do_This))

### `PROG-087` — postgresql_temporary_tables
- **DON'T:** DO NOT create and drop temporary tables inside frequently executed application code, functions, or stored procedures.
- **WHEN (Context/Regime):** When holding short-lived intermediate query results inside frequently called functions, stored procedures, or hot-path transactions.
- **WHY IT BREAKS:** PostgreSQL temporary tables are real database tables rather than pure in-memory collections; repeatedly creating and dropping them modifies system catalogs and generates dead tuples in those catalogs, causing system catalog bloat and database-wide performance degradation alongside unnecessary DDL and DML overhead.
- **PROOF:** PostgreSQL 'Don't Do This' wiki documents that temporary tables are real cataloged tables whose repeated creation and deletion generates dead tuples in system catalogs, degrading database-wide performance. ([source](https://wiki.postgresql.org/wiki/Don%27t_Do_This))

### `PROG-088` — postgresql_temporary_tables
- **DON'T:** DO NOT repeatedly create and drop a temporary table per statement or function call when a workload genuinely requires a temporary table for multi-statement reuse, indexing, or ANALYZE.
- **WHEN (Context/Regime):** When intermediate results must be reused across multiple SQL statements, indexed, or analyzed within a primary read-write session.
- **WHY IT BREAKS:** Repeated CREATE TEMP TABLE and DROP TABLE cycles continuously insert and delete system catalog rows, causing catalog bloat; creating the temporary table once per session and reusing it eliminates repeated catalog DDL churn (though it still cannot execute on read-only replicas).
- **PROOF:** PostgreSQL 'Don't Do This' wiki advises creating necessary temporary tables once per session and reusing them rather than repeatedly creating and dropping them to reduce system catalog churn. ([source](https://wiki.postgresql.org/wiki/Don%27t_Do_This))

### `PROG-089` — postgresql_text_types
- **DON'T:** DO NOT rely on char(n) comparison ordering in whitespace-sensitive collations or mix char(n) with LIKE, regular expressions, varchar, or text
- **WHEN (Context/Regime):** When comparing char(n) values under collations where whitespace is significant (such as collate "C"), converting char(n) to other string types, or matching with LIKE/regex
- **WHY IT BREAKS:** char(n) physically pads values with spaces to width n but ignores trailing spaces during character-to-character comparison while stripping trailing spaces upon conversion to other string types, whereas varchar, text, LIKE, and regular expressions treat trailing spaces as semantically significant.
- **PROOF:** PostgreSQL Don't Do This wiki shows SELECT 'a '::CHAR(2) collate "C" < E'a\n'::CHAR(2) evaluates to true even though space sorts after newline in C locale, and warns trailing spaces are stripped when converting character to text/varchar while remaining significant in LIKE and regex. ([source](https://wiki.postgresql.org/wiki/Don%27t_Do_This))

### `PROG-090` — postgresql_text_types
- **DON'T:** DO NOT set an arbitrary length cap like varchar(20) or cargo-culted varchar(255) when you actually want unbounded text
- **WHEN (Context/Regime):** When choosing string column types for fields like surnames or general text without a true domain upper-bound requirement
- **WHY IT BREAKS:** varchar(n) provides zero space savings and zero performance benefit over varchar (without length) or text, yet throws hard insert errors whenever real-world data exceeds n characters.
- **PROOF:** PostgreSQL Don't Do This wiki notes that varchar(n), varchar, and text use the exact same storage space and have no measurable performance difference for identical strings, while varchar(20) on a surname fails on "Hubert Blaine Wolfeschlegelsteinhausenbergerdorff". ([source](https://wiki.postgresql.org/wiki/Don%27t_Do_This))

### `PROG-091` — postgresql_timezones
- **DON'T:** DO NOT pass a bare fixed numeric offset string (instead of an ISO zone name, abbreviation, or INTERVAL) to AT TIME ZONE
- **WHEN (Context/Regime):** When applying AT TIME ZONE with a fixed numeric offset rather than an ISO time zone name/abbreviation or an INTERVAL value
- **WHY IT BREAKS:** PostgreSQL does not accept fixed offsets in place of ISO zone names and interprets them as custom POSIX time zone specifications, where positive values shift west and negative values shift east—inverting ISO sign conventions.
- **PROOF:** PostgreSQL Don't Do This wiki states that fixed offset strings invoke POSIX sign rules where positive shifts west, whereas AT TIME ZONE INTERVAL '04:00' follows ISO offset convention. ([source](https://wiki.postgresql.org/wiki/Don%27t_Do_This))

### `PROG-092` — realtime_scheduling
- **DON'T:** DO NOT let high-priority and low-priority tasks contend for a shared resource under strict priority scheduling without priority-inheritance or lock-protection mechanisms.
- **WHEN (Context/Regime):** Priority-scheduled concurrent systems where tasks of differing priorities share contended locks or resources.
- **WHY IT BREAKS:** If a low-priority task acquires the shared resource and is then preempted by a higher-priority (intermediate) task before releasing it, the highest-priority task waiting on that resource cannot run until the lower-priority tasks finish, effectively inverting assigned task priorities.
- **PROOF:** Priority inversion scheduling mechanism: a low-priority task holding a contended resource is preempted by a higher-priority task, indirectly blocking the highest-priority task and violating the model that a task is only blocked by higher-priority work. ([source](https://en.wikipedia.org/wiki/Priority_inversion))

### `PROG-093` — regex-engines
- **DON'T:** DO NOT evaluate backtracking (Perl/NFA-style) regular expressions with unbounded greedy quantifiers before an anchor or mismatching suffix (e.g., `\s+$` or complex URL patterns) on untrusted or unbounded-length inputs.
- **WHEN (Context/Regime):** String validation, trimming, or HTTP proxy URL routing using a backtracking NFA regex engine (rather than a Thompson NFA/DFA engine or substring scan) on strings tens of thousands of characters long.
- **WHY IT BREAKS:** When a greedy quantifier consumes a long matching run (e.g., 20,000+ spaces) and fails at `$` or a trailing token, the backtracking engine unwinds and retries sub-alignments across shrinking prefixes, scaling CPU time superlinearly/quadratically with input length and saturating server CPUs into a denial-of-service outage.
- **PROOF:** Stack Overflow outage caused by `\s+$` on ~20,000 consecutive spaces without end-of-string; replicated by HN commenter `junke` on 40,000 spaces ending in `+`; and `chubot`'s proxy server DoS outage from a URL-matching regex. ([source](https://news.ycombinator.com/item?id=12131909))

### `PROG-094` — regex-engines
- **DON'T:** DO NOT use an end-anchored unbounded repetition (`\s+$`) in a backtracking regex engine to check trailing-whitespace runs when a substring check or an explicit optional non-matching absorber (`\s+\S?`) can be used instead.
- **WHEN (Context/Regime):** Using a backtracking regex engine where switching to a DFA engine or non-regex parser is unavailable and the pattern checks whether a greedy character-class run reaches end-of-string.
- **WHY IT BREAKS:** An end anchor forces a failing mismatch that triggers repeated backtracking across the consumed run and subsequent start positions, whereas appending an optional complementary character (`[^\s]?`) lets the match succeed on the first pass and lets the caller check in O(1) whether that optional capture is empty.
- **PROOF:** Empirical benchmark in HN thread #12131909 (`junke`): `(:greedy-repetition 1 nil :whitespace-char-class)` + `$` exhibited rapidly growing non-match time on 40,000 spaces ending in `+`, whereas replacing `$` with `(:greedy-repetition 0 1 :non-whitespace-char-class)` terminated immediately on both 40,000-char matching and non-matching strings. ([source](https://news.ycombinator.com/item?id=12131909))

### `PROG-095` — rust-unsafe-concurrency
- **DON'T:** DO NOT dereference raw pointers to create intermediate references or reborrows (such as `(*ptr).as_ptr()` on `MaybeUninit<T>`) on lock-free queue slots concurrently written via non-atomic moves (`write_via_move`).
- **WHEN (Context/Regime):** Unsafe Rust lock-free ring buffers or multi-threaded work-stealing task queues where one worker writes a slot via non-atomic move (`intrinsics::write_via_move`) while another worker reads or steals from the buffer.
- **WHY IT BREAKS:** In Rust's aliasing/memory model, dereferencing or copying/moving a reference triggers a retag event that licenses compiler optimizations to insert speculative reads or writes; from a data-race standpoint, a retag is equivalent to a read or write, causing immediate Undefined Behavior against a concurrent non-atomic write.
- **PROOF:** Miri data-race UB reproduced deterministically in `tokio-1.48.0/src/runtime/scheduler/multi_thread/queue.rs:525` (`self.0.buffer[src_idx].with(|ptr| unsafe { ptr::read((*ptr).as_ptr()) })`) triggered by safe caller code in `atomic-waitgroup-rs` wrapping `Waker` with `parking_lot::Mutex`. ([source](https://github.com/tokio-rs/tokio/issues/7712))

### `PROG-096` — rust_allocators_memory_safety
- **DON'T:** Do NOT use unchecked arithmetic (`+` or `*`) in `Layout` allocator helper implementations; use overflowing arithmetic (`overflowing_add`, `overflowing_mul`) instead.
- **WHEN (Context/Regime):** Implementing or auditing default methods on `struct Layout` in Rust's `alloc` / `std::heap` allocator interfaces.
- **WHY IT BREAKS:** Unchecked addition and multiplication in `Layout` size or alignment calculations silently overflow or wrap on boundary inputs instead of catching arithmetic overflow, corrupting allocation layout invariants.
- **PROOF:** Rust Allocator traits and `std::heap` tracking issue `rust-lang/rust#32838` (PR `rust-lang/rust#42313`) flags a source-code FIXME to audit `Layout` default implementations specifically for overflow errors and switch to `overflowing_add` and `overflowing_mul` as necessary. ([source](https://github.com/rust-lang/rust/issues/32838))

### `PROG-097` — rust_unsafe_memory_model
- **DON'T:** Do NOT call `std::mem::zeroed()` on any type `T` whose validity invariant is not satisfied by an all-zero bit pattern; use `MaybeUninit<T>` instead.
- **WHEN (Context/Regime):** Zero-initializing values of type `T` in Rust via `mem::zeroed` rather than initializing incrementally through `MaybeUninit<T>`.
- **WHY IT BREAKS:** Constructing a value via `mem::zeroed` produces immediate undefined behavior ("insta-UB") at the moment of construction—before any read occurs—whenever an all-0-bits representation violates `T`'s validity invariant.
- **PROOF:** Rust RFC 1892 tracking issue `rust-lang/rust#53491` explicitly states when deciding not to deprecate `mem::zeroed` that documentation must warn developers "this is insta-UB if all-0-bits does not satisfy the type's validity invariant." ([source](https://github.com/rust-lang/rust/issues/53491))

### `PROG-098` — rust_unsafe_memory_model
- **DON'T:** Do NOT call `MaybeUninit::into_inner` (or deprecated `mem::uninitialized`) on an uninhabited type `T`.
- **WHEN (Context/Regime):** Attempting to extract an initialized value of an uninhabited type `T` from `MaybeUninit<T>` in Rust.
- **WHY IT BREAKS:** Uninhabited types have no valid bit patterns or inhabitants; `MaybeUninit::into_inner` explicitly panics at runtime when `T` is uninhabited (mirroring `mem::uninitialized`) rather than permitting undefined behavior or returning a value.
- **PROOF:** Rust RFC 1892 tracking issue `rust-lang/rust#53491` records as completed (`done`) making `MaybeUninit::into_inner` panic when `T` is uninhabited, matching `mem::uninitialized`'s existing panic behavior. ([source](https://github.com/rust-lang/rust/issues/53491))

### `PROG-099` — security_race_conditions
- **DON'T:** NEVER separate a filesystem, socket, or security-credential check from the subsequent operation on that target as two non-atomic steps.
- **WHEN (Context/Regime):** Filesystem operations, temporary file creation (`mktemp()`), Unix domain sockets, credential checks, or database transactions where state can mutate between verification and use.
- **WHY IT BREAKS:** An attacker or concurrent actor can alter the underlying target (e.g., swapping a temporary file path or socket) in the window between the state/permission check and the privileged use, causing the program to act on an unintended or compromised resource.
- **PROOF:** Documented TOCTOU exploits: BSD 4.3 UNIX `mail` using `mktemp()`, early OpenSSH Unix domain sockets, a 2019 Docker bug granting host root filesystem access, and the 2023 Pwn2Own Vancouver Tesla Model 3 gateway compromise. ([source](https://en.wikipedia.org/wiki/Time-of-check_to_time-of-use))

### `PROG-100` — software_maintenance_bug_localization
- **DON'T:** Do not assume database access bugs share the same modified-file footprint in bug-fixing commits as non-database application bugs.
- **WHEN (Context/Regime):** When building or applying bug localization, code-review routing, or defect-prediction heuristics calibrated on general non-database commits in RDBMS-backed Java codebases.
- **WHY IT BREAKS:** Although reported bug counts trend similarly, fixes for database access defects span distinct SQL, schema, configuration, and DB-API files rather than general business-logic files, causing general localization heuristics to mispredict fix locations.
- **PROOF:** Manual analysis of bug reports and commit histories for 423 database access bugs across seven Java applications in "An Empirical Study on the Characteristics of Database Access Bugs in Java Applications" found that DB and non-DB access bugs follow similar reporting trends but touch different sets of modified files in bug-fixing commits. ([source](http://arxiv.org/abs/2405.15008v1))

### `PROG-101` — sql/indexing
- **DON'T:** NEVER define both a UNIQUE constraint and an explicit CREATE UNIQUE INDEX on the same column.
- **WHEN (Context/Regime):** Defining a table column that needs both uniqueness enforcement and indexed lookup performance.
- **WHY IT BREAKS:** A UNIQUE constraint already creates an underlying unique index automatically, and the RDBMS does not deduplicate an additional explicit CREATE UNIQUE INDEX on that field—maintaining two identical indexes that waste storage and double index maintenance overhead on every INSERT and UPDATE.
- **PROOF:** "if you use both a unique constraint and a unique index on the same field the database will not be bright enough to see the duplication, so you will end up with two indexes which will consume extra space and slow down row inserts/updates." ([source](https://dba.stackexchange.com/a/147))

### `PROG-102` — sql/indexing
- **DON'T:** DO NOT rely on an implicit UNIQUE constraint's backing index when queries depend on index hints or must retain the index if uniqueness is later removed.
- **WHEN (Context/Regime):** Using a column for frequent searching, sorting, filtering, or explicit WITH(INDEX(...)) query hints while also enforcing uniqueness.
- **WHY IT BREAKS:** Implicit constraint indexes have generated names that cannot be reliably targeted in index hints, and dropping the UNIQUE constraint when business rules relax deletes the backing index outright—silently regressing query plans unless replaced by an explicit non-unique index.
- **PROOF:** "if the uniqueness requirement is changed in a later revision of the application you (or some other coder) will know to make sure a non-unique index is put in place of the unique one (just removing a unique constraint would remove the index completely). Also a specific index can be named in an index hint (i.e. WITH(INDEX(ix_index_name)), which I don't think is the case for the index created behind the scenes for managing uniqueness as you are unlikely to know its name." ([source](https://dba.stackexchange.com/a/147))

### `PROG-103` — sql/query-semantics
- **DON'T:** NEVER rely on SELECT query result ordering in MySQL or any SQL RDBMS without specifying an ORDER BY clause.
- **WHEN (Context/Regime):** Executing SELECT statements (even against simple indexed tables such as MySQL MEMORY tables) where downstream code assumes insertion order or stable row order.
- **WHY IT BREAKS:** By the SQL-92 standard, relational tables have no inherent row order; without an explicit ORDER BY clause, row ordering is strictly implementation-dependent and the engine provides zero guarantee of consistency across queries, plans, or versions.
- **PROOF:** "MySQL sorts the records however it wants without any guarantee of consistency. If you intend to rely on this order for anything, you must specify your desired order using ORDER BY . ... SQL-92 spec ... If an <order by clause> is not specified, then the ordering of the rows of Q is implementation-dependent." ([source](https://dba.stackexchange.com/a/6053))

### `PROG-104` — sql_query_engines
- **DON'T:** Do NOT patch a SQL dispatch-handler bug (in argument extraction, type checking, or permission validation) in a DBMS without systematically auditing and fixing syntactic sibling handlers that share the same implementation pattern.
- **WHEN (Context/Regime):** Fixing parser or executor bugs in grammar-driven SQL DBMSs (such as MariaDB, MySQL, OceanBase, or CockroachDB).
- **WHY IT BREAKS:** DBMSs implement distinct SQL constructs through grammar-driven dispatch handlers that share common patterns for argument extraction, type checking, and permission validation; hardening only the handler exercised by a single bug report leaves identical semantic flaws unpatched in syntactic sibling handlers.
- **PROOF:** In "Fix One, Miss Another: Leveraging Historical Bug Fixes to Uncover Residual Bugs in Database Systems" (arXiv:2611.07739v1), projecting historical bug-fix trigger profiles onto syntactic siblings via Reaper across MariaDB, MySQL, OceanBase, and CockroachDB uncovered 61 previously unknown sibling bugs (57 confirmed by developers, 13 fixed). ([source](http://arxiv.org/abs/2611.07739v1))

### `PROG-105` — sql_query_engines
- **DON'T:** Do NOT validate mutated sibling-handler DBMS test outputs using naive behavioral checks without a fix-derived validation profile and staged validation.
- **WHEN (Context/Regime):** Automated grammar-guided test mutation to detect residual sibling bugs across complex SQL DBMSs.
- **WHY IT BREAKS:** Complex DBMS semantics produce legitimate behavioral variations under mutated sibling SQL constructs; without a validation profile capturing the exact semantic evidence that separates buggy from valid behavior and staged filtering, automated testing produces excessive false positives.
- **PROOF:** In "Fix One, Miss Another: Leveraging Historical Bug Fixes to Uncover Residual Bugs in Database Systems" (arXiv:2611.07739v1), Reaper uses an inferred validation profile combined with staged validation specifically to reduce false positives caused by complex DBMS behavior, achieving 57 developer confirmations out of 61 reported bugs. ([source](http://arxiv.org/abs/2611.07739v1))

### `PROG-106` — sqlserver/diagnostics
- **DON'T:** DO NOT expect SQL Server deadlocks to be recorded in the error log unless trace flags 1204 and 3605 are explicitly enabled.
- **WHEN (Context/Regime):** Investigating intermittent application deadlock exceptions in SQL Server after they occur in production.
- **WHY IT BREAKS:** SQL Server suppresses deadlock details from the error log by default, leaving no post-mortem deadlock trace unless trace flags 1204 and 3605 were turned on beforehand.
- **PROOF:** "By default, deadlocks are not written in the error log. You can cause SQL to write deadlocks to the error log with trace flags 1204 and 3605. Write deadlock info to the SQL Server error log: DBCC TRACEON(-1, 1204, 3605)" ([source](https://dba.stackexchange.com/a/160))

### `PROG-107` — sqlserver/parallel-deadlocks
- **DON'T:** DO NOT treat SQL Server "deadlocked on lock | communication buffer resources" as a standard two-transaction table lock or simple low-memory failure without inspecting the parallel query execution plan.
- **WHEN (Context/Regime):** Diagnosing a SQL Server deadlock mentioning "communication buffer resources" where the XML deadlock graph (from system_health) shows e_waitPipeGetRow consumer waiters and multiple processes at the same execution stack point.
- **WHY IT BREAKS:** The failure is an intra-query parallel deadlock across parallel exchange pipe buffers within a single query's execution plan rather than contention between separate application queries, so tuning external transaction locking or assuming pure RAM exhaustion misses the root cause.
- **PROOF:** "Transaction (Process ID 53) was deadlocked on lock | communication buffer resources with another process ... This lock type is commonly seen with deadlock queries that SQL Server has executed as parallel, sometimes referred to as \"intra-query parallel deadlocks\". ... you will notice different process IDs showing the same bit of code within the execution stack. ... <waiter event=\"e_waitPipeGetRow\" type=\"consumer\"" ([source](https://dba.stackexchange.com/a/72170))

### `PROG-108` — systems-programming
- **DON'T:** NEVER send latency-critical production traffic to an unwarmed JVM or let transaction-path classes load lazily or evict from perm generation.
- **WHEN (Context/Regime):** When running low-latency Java transaction flows on a Hotspot JVM.
- **WHY IT BREAKS:** Hotspot interprets bytecode until ~10,000 observations trigger server JIT compilation, and classloading performs sequential disk I/O; cold execution or class eviction from perm generation stalls hot transactions on interpretation and synchronous disk reads.
- **PROOF:** Warm up your JVM. Bytecode starts starts off being interpreted for Hotspot and then gets compiled on the server after 10K observations... Classloading is a sequential process that involves IO to disk. Make sure all the classes for your main transaction flows are loaded upfront and that they never get evicted from the perm generation. ([source](https://softwareengineering.stackexchange.com/a/142901))

### `PROG-109` — systems-programming
- **DON'T:** NEVER run hard low-latency services on a hypervisor or oversubscribe runnable threads beyond physical CPU cores without core pinning.
- **WHEN (Context/Regime):** When building low-latency systems where CPU cache residency and scheduling determinism govern tail latency.
- **WHY IT BREAKS:** Hypervisor virtualization and thread oversubscription force OS preemption, context switches, and CPU cache misses—the single largest latency cost—so runnable threads must have dedicated physical cores pinned with taskset or numactl.
- **PROOF:** If you need low-latency don't run on a hypervisor. Ensure you have sufficient cores for all threads that need to be in the runnable state. Cache misses are your biggest cost to performance. Use algorithms that are cache friendly and set affinity to processor cores either with taskset or numactl ([source](https://softwareengineering.stackexchange.com/a/142901))

### `PROG-110` — systems-programming
- **DON'T:** NEVER size a fixed memory buffer on the assumption that inputs will stay below an expected bound without enforcing write bounds.
- **WHEN (Context/Regime):** When copying or parsing external, anomalous, or crafted inputs into fixed-size memory buffers.
- **WHY IT BREAKS:** Any input exceeding the assumed bound writes past the allocated buffer end into adjacent memory, overwriting neighboring program data or known executable code locations and causing memory faults, corrupted results, crashes, or malicious code execution.
- **PROOF:** if one assumes all inputs will be smaller than a certain size and the buffer is created to be that size, then an anomalous transaction that produces more data could cause it to write past the end of the buffer. If this overwrites adjacent data or executable code, this may result in erratic program behavior, including memory access errors, incorrect results, and crashes... possible to write into areas known to hold executable code and replace it with malicious ([source](https://en.wikipedia.org/wiki/Buffer_overflow))

### `PROG-111` — systems_programming
- **DON'T:** NEVER wake all blocked processes or threads simultaneously when only a single waiting consumer can claim the event or resource.
- **WHEN (Context/Regime):** OS schedulers, network servers, or thread pools waiting on a shared socket, lock, or single-consumer resource availability signal.
- **WHY IT BREAKS:** Simultaneous wakeup triggers a stampede of contenders where only one succeeds and every other awakened process fails and re-sleeps, wasting CPU and system resources while slowing down even the single winning process.
- **PROOF:** Thundering herd mechanism: waking a large pool on a single-slot event forces all but one process to fail and return to sleep, burning CPU and degrading the succeeding process. ([source](https://en.wikipedia.org/wiki/Thundering_herd_problem))

### `PROG-112` — time_representation
- **DON'T:** NEVER store Unix epoch timestamps—especially for future-dated calculations or long-lived embedded systems—in signed 32-bit integers.
- **WHEN (Context/Regime):** Systems tracking seconds elapsed since 00:00:00 UTC on 1 January 1970, particularly embedded/infrequently updated systems or applications computing future dates.
- **WHY IT BREAKS:** Once seconds since epoch exceed the signed 32-bit maximum at 03:14:07 UTC on 19 January 2038, integer overflow wraps the timestamp to the minimum negative value, causing systems to interpret future times as dates in the past and fail fatally.
- **PROOF:** Year 2038 boundary: signed 32-bit Unix time overflows after 03:14:07 UTC on 19 January 2038 to its negative minimum value (whereas signed 64-bit avoids overflow for ~292 billion years). ([source](https://en.wikipedia.org/wiki/Year_2038_problem))

### `PROG-113` — time_representation
- **DON'T:** DO NOT assume running on a 64-bit OS or runtime protects an application from Year 2038 overflow if any intermediate code path converts timestamps to a signed 32-bit integer.
- **WHEN (Context/Regime):** 64-bit software stacks integrating legacy libraries, schemas, wire formats, or casts that narrow timestamps to 32-bit signed ints.
- **WHY IT BREAKS:** A single intermediate conversion to a signed 32-bit integer truncates or overflows timestamps past 19 January 2038 back into negative values regardless of the host architecture's 64-bit native word size.
- **PROOF:** Year 2038 persistence finding: software on 64-bit systems remains vulnerable if it converts a timestamp to a signed 32-bit integer at any point, and such truncation paths are hard to locate. ([source](https://en.wikipedia.org/wiki/Year_2038_problem))

### `PROG-114` — zkvm_fuzzing_and_testing
- **DON'T:** Do NOT test zkVM constraint systems solely using honest prover executions without active fault injection and metamorphic equivalence checks.
- **WHEN (Context/Regime):** Automated testing and bug-hunting in zkVM execution logic and arithmetic constraint systems.
- **WHY IT BREAKS:** Honest prover runs naturally satisfy intended execution invariants and therefore fail to exercise under-constrained witness states; without fault injection to mimic a malicious or buggy prover, overly weak constraints that break soundness remain undetected.
- **PROOF:** "Arguzz: Testing zkVMs for Soundness and Completeness Bugs" combines semantically equivalent program pairs merged into a single Rust program with known output (metamorphic testing) and active VM fault injection to expose overly weak constraints across RISC Zero, Nexus, Jolt, SP1, OpenVM, and Pico. ([source](http://arxiv.org/abs/2509.10819v1))

## Tier A — Repeated Empirical Failure Modes & Postmortems (35)

### `PROG-115` — api-design
- **DON'T:** NEVER break backward compatibility or alter existing fields in a producer's published DTO contract when downstream microservices consume it independently.
- **WHEN (Context/Regime):** When an upstream service publishes DTO messages to a broker consumed asynchronously by multiple frontend and analytics services.
- **WHY IT BREAKS:** Downstream consumers parse the producer's DTO on independent deployment schedules; mutating or removing existing fields breaks deserialization across already-deployed consumers that depend on the established contract.
- **PROOF:** The service that sends the DTO needs to be rigid in his message contract, like an Rest API. The service can't change the DTO in a way that could break the other services that are already consuming the information from the DTO. ([source](https://softwareengineering.stackexchange.com/a/366237))

### `PROG-116` — api_contracts
- **DON'T:** Do not expect any programming language—even one with strictly defined low-level semantics like Java—to define valid runtime behavior for programs that violate high-level API preconditions (such as null-pointer dereferences or passing cyclic graphs to DAG-only algorithms).
- **WHEN (Context/Regime):** When writing or calling APIs whose correctness relies on structural invariants (e.g., acyclicity) or non-null pointer contracts.
- **WHY IT BREAKS:** Violating a documented API precondition is a programmer logic error producing an incorrect program; low-level platforms cannot cleanly surface high-level invariant failures without excluding targets, and defining more machine semantics cannot make a DAG-only algorithm valid on a cyclic graph.
- **PROOF:** Chandler Carruth at CppCon 2016 ("Garbage In, Garbage Out") uses a "find a sink in a DAG" routine to show that passing a cyclic graph produces an incorrect program in both C++ and Java, proving behavior cannot be meaningfully defined for all incorrect programs. ([source](https://www.youtube.com/watch?v=yG1OZ69H_-o))

### `PROG-117` — async-runtimes
- **DON'T:** DO NOT share a single async runtime between data-plane forwarding work and control-plane tasks (metrics, service discovery lookups).
- **WHEN (Context/Regime):** High-throughput network proxies or servers running latency-sensitive I/O forwarding alongside bursty or blocking control-plane telemetry and discovery workloads in one process.
- **WHY IT BREAKS:** Co-locating both workloads on a single runtime allows heavy control-plane work (metrics scraping, service discovery) to starve data-plane packet/request forwarding or vice versa, degrading tail latency and availability across the entire service.
- **PROOF:** linkerd2-proxy architecture documented in Tokio issue #2435, which splits data-plane forwarding and control-plane tasks onto a pair of separate single-threaded Tokio runtimes. ([source](https://github.com/tokio-rs/tokio/issues/2435))

### `PROG-118` — async-runtimes
- **DON'T:** DO NOT force isolated workloads onto a multi-threaded work-stealing async runtime when separate single-threaded runtimes can host !Sync futures.
- **WHEN (Context/Regime):** Multi-core async services whose tasks can be cleanly partitioned by role or shard without cross-thread task stealing.
- **WHY IT BREAKS:** Multi-threaded work-stealing runtimes require futures to be Send/Sync so tasks can migrate across worker threads, forcing atomic/mutex synchronization overhead on state that never needed cross-thread sharing.
- **PROOF:** linkerd2-proxy's dual single-threaded runtime setup cited in Tokio issue #2435 to run !Sync futures without synchronization overhead while avoiding making the entire application single-threaded. ([source](https://github.com/tokio-rs/tokio/issues/2435))

### `PROG-119` — backup_rpo_and_filesystem_corruption
- **DON'T:** Do not rely solely on once-nightly backups for a live, continuously mutated production server once community or user activity becomes high-value.
- **WHEN (Context/Regime):** Operating a live user-generated web database (Hacker News) on a single disk with early-stage nightly-only backup intervals.
- **WHY IT BREAKS:** When a disk failure wedges the server and a subsequent reboot corrupts the filesystem, restoring from the latest nightly backup permanently erases all submissions and comments created since that backup—resulting in two days of unrecoverable activity loss.
- **PROOF:** Comments by [pg] (Paul Graham) and [theGimp] (citing @HNStatus) in HN thread 'Ask PG: Postmortem of the outage?' following a 2-day Hacker News data loss. ([source](https://news.ycombinator.com/item?id=7015133))

### `PROG-120` — change_management
- **DON'T:** Do not verbally authorize technicians to start "prep work" ahead of a scheduled maintenance window on live primary routers without re-verifying every initial step of the current runbook.
- **WHEN (Context/Regime):** An implementation technician asks to begin initial steps early ahead of a maintenance window on primary live-traffic routers, especially after the procedure was recently edited.
- **WHY IT BREAKS:** Assuming early steps remain non-disruptive based on prior runs ignores recent runbook edits (such as global find-and-replace errors), triggering an immediate production outage during peak live traffic instead of an isolated maintenance window.
- **PROOF:** Ask HN thread "What huge mistake did you make early in your career?" (id=27548204), comment by [raman325] on greenlighting Sunday afternoon pre-window prep work during the World Cup that knocked out Philadelphia cellular data for 2 hours. ([source](https://news.ycombinator.com/item?id=27548204))

### `PROG-121` — cloud-storage-recovery
- **DON'T:** DO NOT use object storage (S3) as a log-structured, append-only database for live operational metadata that must be replayed on instance recovery.
- **WHEN (Context/Regime):** Stateful cloud services running on ephemeral compute (e.g., EC2) recovering operational state after hardware or instance failure.
- **WHY IT BREAKS:** Log-structured storage rewrites log entries to reclaim space upon deletion, leaving entries out of chronological order in object storage; recovery cannot stream and apply operations on the fly, forcing a two-phase bottleneck that reads every metadata header from S3, sorts all entries by sequence number, and only then replays them locally.
- **PROOF:** Tarsnap July 2023 outage postmortem (HN #36888954), where recovering EC2 instance state required fetching all metadata headers from S3, sorting sequence numbers, and replaying locally—extending downtime enough that Tarsnap credited users 50% of a month's storage. ([source](https://news.ycombinator.com/item?id=36888954))

### `PROG-122` — code-architecture
- **DON'T:** DO NOT thread "tramp data" parameters through multi-level intermediary call chains merely to eliminate a global variable.
- **WHEN (Context/Regime):** When refactoring a global variable out of a deep call chain (higherlevel -> level1 -> level2 -> level3) where intermediate functions never use the parameter.
- **WHY IT BREAKS:** Passing unused parameters through intermediaries couples every intermediate method signature to leaf data, blocks local refactoring along the entire call chain, leaks architectural knowledge to unrelated modules, and pollutes namespaces whenever declaring the pass-through type forces new imports.
- **PROOF:** The data itself is called "tramp data"... Increases rigidity of code, especially in the call chain. You are much more constrained in how you refactor any method in the call chain... If you need to declare the data that is just passing through, and the declaration requires a new import, you have polluted the name space. ([source](https://softwareengineering.stackexchange.com/a/335013))

### `PROG-123` — code-architecture
- **DON'T:** DO NOT store static mutable state in helper/utility classes or turn a catch-all "helpers"/"utils" file into an unthemed dumping ground for one-off functions.
- **WHEN (Context/Regime):** When extracting shared utility functions into static helper classes or files across an application.
- **WHY IT BREAKS:** Storing static state breaks referential transparency so callers and tests become order-dependent and hard to maintain, while lacking a tight cohesive theme degrades the file into a "kitchen drawer" cluttered with single-use or dead functions.
- **PROOF:** The danger is the "kitchen drawer" problem, where a class simply gathers new kitchen tools and implements, many of which never get used, or only get used once... static methods in classes of this kind tend to be easier to write, maintain and test, so long as they're always "pure" methods (i.e. referentially transparent, and you don't store static state in them). ([source](https://softwareengineering.stackexchange.com/a/422920))

### `PROG-124` — database-operations
- **DON'T:** DO NOT run MongoDB index compaction on a single-node instance or an active primary serving live production traffic.
- **WHEN (Context/Regime):** Production MongoDB deployments experiencing index fragmentation/bloat that require periodic index compaction without halting application writes/reads.
- **WHY IT BREAKS:** MongoDB lacks non-blocking online index compaction on an active primary; compacting indexes in place stalls production traffic, requiring at least a two-server primary/secondary topology so compaction runs offline on a secondary before rotating roles.
- **PROOF:** Practitioner report (`tmountain`) in the Foursquare MongoDB postmortem thread (HN #1769761) confirming MongoDB is a minimum two-server product because index compaction cannot be executed online without using a secondary ("slave"). ([source](https://news.ycombinator.com/item?id=1769761))

### `PROG-125` — disaster-recovery
- **DON'T:** DO NOT rely on unautomated, multi-hundred-step manual server setup procedures to rebuild and restore stateful production environments from backups.
- **WHEN (Context/Regime):** Emergency full-stack environment reconstruction triggered while production is completely offline (e.g., migrating providers mid-DDoS).
- **WHY IT BREAKS:** Manual provisioning across hundreds of small setup tasks turns recovery into a slow, error-prone, multi-day all-hands engineering bottleneck under incident stress, multiplying downtime far beyond the time required to simply restore backup data onto automated infrastructure.
- **PROOF:** SourceHut network outage post-mortem (HN #39056902), where setting up SourceHut from scratch during an ongoing DDoS attack required executing hundreds of small tasks across the entire team over several days. ([source](https://news.ycombinator.com/item?id=39056902))

### `PROG-126` — distributed-consensus
- **DON'T:** DO NOT place a strongly consistent (CP) distributed consensus store (such as Consul) as a synchronous critical-path dependency for service discovery when stale reads are acceptable.
- **WHEN (Context/Regime):** Large-scale microservice fleets whose service endpoints change infrequently relative to request rate and where deploys are halted during incidents anyway.
- **WHY IT BREAKS:** Under network partitions or consensus overload, a CP system sacrifices availability to preserve linearizability, turning consensus degradation into total fleet-wide discovery failure—even though service discovery tolerates stale AP/DNS-style cached entries, especially during outages when endpoint churn drops near zero.
- **PROOF:** Roblox October outage postmortem (70+ hours full outage with multiple failed recovery/redeploy attempts) analyzed in HN #30013919 as a CAP-trap from heavy reliance on Consul for service discovery. ([source](https://news.ycombinator.com/item?id=30013919))

### `PROG-127` — distributed-databases
- **DON'T:** DO NOT use unfiltered conditional puts (CPut) during schema-change backfills without first filtering out keys that are already present.
- **WHEN (Context/Regime):** During online SQL schema-change backfills in a distributed KV database (such as CockroachDB's sql/backfill.go) writing into key ranges where valid target keys may already exist.
- **WHY IT BREAKS:** CPut enforces a conditional write check rather than acting as an idempotent overwrite; when the backfill encounters an already-written-and-correct key that was not filtered out beforehand, the CPut fails to write to it and breaks the backfill.
- **PROOF:** CockroachDB issue #5817 documents that using CPut in sql/backfill.go without filtering out already-present keys causes schema-change backfills to fail whenever they encounter an already-written-and-correct key. ([source](https://github.com/cockroachdb/cockroach/issues/5817))

### `PROG-128` — incident_postmortems
- **DON'T:** Do not blame individuals or focus on "who" caused an outage during a post-mortem, even when the failure traces to a single person's action.
- **WHEN (Context/Regime):** Analyzing a production failure (such as a web app or API outage) in a post-mortem meeting, including incidents triggered by a single operator action.
- **WHY IT BREAKS:** Blaming individuals destroys psychological safety and induces a culture of fear where engineers conceal tracks and withhold concerns or blind spots, blocking discovery of the systemic flaw (e.g., unsafe UI/button design or inadequate onboarding) that made the error rational at the time.
- **PROOF:** Speaker in "How to run a Post-Mortem meeting, step-by-step (Part 1)": warns that blame "decreases the psychological safety... creates a Culture of Fear where people would rather cover up their tracks than be honest" and "actively prevents people from learning from their mistakes it prevents you from finding the root cause," advising to treat even a single individual pressing a button as a systemic/onboarding/design failure. ([source](https://www.youtube.com/watch?v=9JYVOUKNQ3A))

### `PROG-129` — incident_postmortems
- **DON'T:** Do not return straight to business as usual after fixing a production outage, and do not enter a post-mortem without preparing a written definition of failure and an initial timeline.
- **WHEN (Context/Regime):** Following resolution of a production software incident and prior to convening a post-mortem review.
- **WHY IT BREAKS:** Skipping analysis guarantees repeat failures by keeping the team reactive, while running a post-mortem without an initial failure definition and baseline timeline prevents efficient alignment on what actually broke.
- **PROOF:** Speaker in "How to run a Post-Mortem meeting, step-by-step (Part 1)": argues that merely fixing the incident leaves the team reactive instead of preventing future problems, and specifies two mandatory preparation steps before the meeting: "write up a definition of failure and create a first timeline of the failure." ([source](https://www.youtube.com/watch?v=9JYVOUKNQ3A))

### `PROG-130` — incident_postmortems
- **DON'T:** Do not jump into dissecting an outage timeline in a post-mortem without first explicitly setting psychological safety and factual-language ground rules with the group.
- **WHEN (Context/Regime):** Opening a post-mortem meeting, especially with participants new to blameless incident reviews.
- **WHY IT BREAKS:** Without explicit upfront framing around non-punishment, precise factual phrasing, and generous interpretation, participants fear humiliation or retribution and withhold critical details about decisions and mistakes.
- **PROOF:** Speaker in "How to run a Post-Mortem meeting, step-by-step (Part 2)": recommends "set the tone first" by instructing the group to be "very precise and careful with their words to be very factual," reading aloud that "we will not focus on the people we will work with the assumption that nobody has ill intent and we try to assume the most generous interpretation" before reviewing the failure definition and timeline. ([source](https://www.youtube.com/watch?v=9JYVOUKNQ3A))

### `PROG-131` — incident_timeline_analysis
- **DON'T:** Do not start an incident timeline rigidly at the moment the alert fired without leaving space to the left to map earlier commits, deploys, and decisions.
- **WHEN (Context/Regime):** Building and reviewing a post-mortem incident timeline from cloud alert through fix deployment.
- **WHY IT BREAKS:** Anchoring the timeline at the alert hides the upstream causal window between the originating commit/decision and when symptoms were first detected, truncating root-cause investigation.
- **PROOF:** Speaker in "How to run a Post-Mortem meeting, step-by-step (Part 2)": notes the reported cloud alert sits "in the Middle" of the timeline and instructs: "leave some room on the left so that you can fill in the cause as a team," tracing back before the deploy to the earlier commit or developer decision. ([source](https://www.youtube.com/watch?v=9JYVOUKNQ3A))

### `PROG-132` — input-validation
- **DON'T:** NEVER validate email addresses by asserting that the string contains exactly one '@' character.
- **WHEN (Context/Regime):** When implementing email-field validation logic for user-supplied email addresses.
- **WHY IT BREAKS:** Real-world valid email addresses can contain multiple '@' characters; enforcing count('@') == 1 breaks on valid addresses containing extra '@' characters and falsely rejects them.
- **PROOF:** kdeldycke/awesome-falsehood documents 'valid email address exactly has one @ character' as a programmer falsehood, noting that valid email addresses can contain multiple '@' characters. ([source](https://github.com/kdeldycke/awesome-falsehood))

### `PROG-133` — memory-management
- **DON'T:** DO NOT rely on 4KB OS virtual-memory page swapping to handle working-set RAM overflow in web-application datastores.
- **WHEN (Context/Regime):** Random-access, in-memory-oriented web datastores whose working set exceeds physical node RAM under live query traffic.
- **WHY IT BREAKS:** 4KB OS VM pages are far coarser than individual web objects/keys: reading or updating one hot item faults an entire 4KB page containing cold keys and triggers random disk I/O thrashing, collapsing datastore throughput rather than degrading gracefully.
- **PROOF:** Foursquare MongoDB RAM-exhaustion outage discussion (`jasonwatkinspdx`, HN #1769761), noting the outage validates Redis's VM position against 4KB OS page swapping for web storage. ([source](https://news.ycombinator.com/item?id=1769761))

### `PROG-134` — microservices
- **DON'T:** NEVER adopt a microservices architecture to bypass organizational communication silos or team misalignment.
- **WHEN (Context/Regime):** When a large organization (e.g., ~100 developers) suffers from misaligned priorities and poor inter-team communication inside a monolith.
- **WHY IT BREAKS:** Splitting into microservices lets siloed teams avoid communicating before release, masking a visible pre-shipping ("compile-time") bottleneck until production, where newly introduced network boundaries, payload parsing errors, and cross-service latency turn unresolved team misalignment into live runtime failures.
- **PROOF:** Microservices shift your organizational dysfunction from a compile time problem to a run time problem... it allows them to ignore the organisational dysfunction... once the software is running in production, good communication becomes just as important... increase latency of your through-put... increase the number of "network interfaces" in your code where there could be potential run-time errors of parsing. ([source](https://softwareengineering.stackexchange.com/a/339253))

### `PROG-135` — microservices
- **DON'T:** DO NOT extract a shared DTO library across microservices before validating the abstraction across at least three independent consumers.
- **WHEN (Context/Regime):** When multiple microservices exchange JSON DTOs over a message broker and fields are still evolving.
- **WHY IT BREAKS:** Building reusable components costs 3x the effort of single-use code, and sharing a DTO library forces lockstep dependency updates across all consumers whenever fields are added—negating JSON's ability to let unconcerned consumers ignore new unmapped attributes.
- **PROOF:** Do not share these DTOs among the applications in any kind of library... Using JSON as content-type you have the flexibility to create and send new attributes without breaks the code of the services that don't map these new fields on his actual versions of DTO... There are two "Rules of Three" in reuse: (a) It is three times as difficult to build reusable components as single use components, and (b) a reusable component should be tried out in three different applications ([source](https://softwareengineering.stackexchange.com/a/366237))

### `PROG-136` — microservices
- **DON'T:** NEVER share a single unified domain model (such as a shared User entity/DTO) across separate microservices.
- **WHEN (Context/Regime):** When two distinct microservices (e.g., Authentication and User Management) both reference the same real-world domain concept across API boundaries.
- **WHY IT BREAKS:** Sharing the domain model couples both services' internal representations and evolution, forcing teams to coordinate schema changes across boundaries and blocking independent programming language or stack choices per service.
- **PROOF:** If you share the model you are coupling microservices and lose one of the greatest advantages in which each team can develop its microservice without restrictions and the need of knowing how evolve others microservices. Remember that you can even use different languages in each one, this would be difficult if you start to couple microservices. ([source](https://softwareengineering.stackexchange.com/a/290953))

### `PROG-137` — network-infrastructure
- **DON'T:** DO NOT host critical internet-facing services in a single colocation facility without an independent out-of-band access route or pre-arranged alternate DDoS-mitigation path.
- **WHEN (Context/Regime):** Self-hosted or colocated production infrastructure exposed to volumetric DDoS attacks on shared colocation transit.
- **WHY IT BREAKS:** To protect their broader network during a DDoS attack, colocation providers routinely BGP null-route the target's IP space and often refuse or lack mechanisms for per-source exceptions over alternate paths—severing both user traffic and operators' access to manage or migrate servers in place.
- **PROOF:** SourceHut network outage post-mortem (HN #39056902), where their original colocation host BGP null-routed their IP space during a DDoS attack and could not grant selective source access over an alternate path. ([source](https://news.ycombinator.com/item?id=39056902))

### `PROG-138` — network_ops_runbooks
- **DON'T:** Do not run an unreviewed global find-and-replace on a router upgrade Method of Procedure (MOP) and send it straight to the execution team.
- **WHEN (Context/Regime):** Patching command syntax bugs (such as extra arguments) in a production runbook targeting primary backhaul routers that carry all live traffic.
- **WHY IT BREAKS:** A blind find-and-replace across a multi-step CLI procedure can silently corrupt unrelated steps or convert benign commands into service-impacting changes on primary routers with zero path redundancy.
- **PROOF:** Ask HN thread "What huge mistake did you make early in your career?" (id=27548204), comment by [raman325] on taking down all Philadelphia cellular data traffic for 2 hours during an LTE backhaul upgrade. ([source](https://news.ycombinator.com/item?id=27548204))

### `PROG-139` — operational_governance
- **DON'T:** DO NOT ship an automated production command-interception tool that lacks native change-management features.
- **WHEN (Context/Regime):** Operations teams deploying an automated CLI wrapper as a centralized change-control layer over production infrastructure.
- **WHY IT BREAKS:** Enterprises still require formal change-management governance; shipping automated command execution without change-management features forces adopting teams to build and maintain a separate change-management system around the tool.
- **PROOF:** HN Launch feedback on Runops (YC W21) by 0xbadcafebee noting adopters would have to build a change-management system around Runops. ([source](https://news.ycombinator.com/item?id=26385434))

### `PROG-140` — operational_safety_and_tooling
- **DON'T:** DO NOT allow production cloud shells to look visually identical to development terminal windows.
- **WHEN (Context/Regime):** Engineering and operations workflows where personnel switch between dev and non-dev/production shells across work interruptions.
- **WHY IT BREAKS:** Without unmistakable visual cues indicating a non-dev environment, an operator who steps away (e.g., for coffee) and returns can misidentify the terminal window and accidentally execute commands directly in production.
- **PROOF:** HN Launch operational safety critique on Runops (YC W21) by tyingq highlighting coffee-break window-confusion risk. ([source](https://news.ycombinator.com/item?id=26385434))

### `PROG-141` — outage_recovery_routing
- **DON'T:** Do not configure outage/maintenance redirects on the root URL ('/') independently of application subpath recovery without verifying and clearing the root route upon restoration.
- **WHEN (Context/Regime):** Restoring a web application after a downtime incident during which a maintenance redirect to an error page was placed on the canonical root URL.
- **WHY IT BREAKS:** Application routes like '/news' can come back online and serve live requests while the root URL ('/') continues redirecting visitors to 'Sorry for the downtime', leaving the site effectively broken for default entry traffic.
- **PROOF:** Comment by [nmc] in HN thread 'Ask PG: Postmortem of the outage?' observing https://news.ycombinator.com/news serving live traffic while https://news.ycombinator.com still redirected to the downtime message. ([source](https://news.ycombinator.com/item?id=7015133))

### `PROG-142` — payment_disbursement_validation
- **DON'T:** DO NOT execute automated benefit or payment disbursement runs without validating destination account numbers before sending payments.
- **WHEN (Context/Regime):** When building or operating automated social-service or financial disbursement software (such as Germany's A2LL system).
- **WHY IT BREAKS:** Disbursing funds without strict pre-execution account-number validation sends real payment batches to invalid accounts, producing large-scale administrative and payment errors.
- **PROOF:** A2LL system (Germany, 2004): software for handling unemployment and social services presented errors with large-scale consequences, including sending payments to invalid account numbers. ([source](https://en.wikipedia.org/wiki/List_of_software_bugs))

### `PROG-143` — platform_dependency_risk
- **DON'T:** DO NOT concentrate all core digital dependencies (email, calendar, contacts, cloud storage, and DRM media) under a single large provider's consumer account.
- **WHEN (Context/Regime):** Using consumer cloud ecosystems governed by private Terms of Service, particularly when routing traffic through VPNs or foreign IPs that can trigger automated compliance flags.
- **WHY IT BREAKS:** Private providers operate under civil contract law rather than judicial due process: they owe no formal charges or explanation upon suspected breach, locking out all bundled services simultaneously and forcing you to hire a lawyer or sue merely to learn the allegation or reclaim data.
- **PROOF:** HN thread (id=17627093) documenting an unexplained Microsoft account suspension following AWS Ohio VPN usage from Turkey, with commenters detailing civil-contract limits on user recourse and multi-vendor separation (custom-domain email, separate storage, DRM-free media). ([source](https://news.ycombinator.com/item?id=17627093))

### `PROG-144` — postmortem_automated_regression_guards
- **DON'T:** Do not leave concrete engineering outage lessons solely in written post-mortem documents when they can be encoded as automated scripts or unit tests.
- **WHEN (Context/Regime):** Conducting DevOps/SRE or software outage post-mortems triggered by concrete, repeatable edge cases (such as malformed file-parsing errors crashing a server).
- **WHY IT BREAKS:** Passive written summaries fail to reliably change future behavior as teams evolve, whereas small, concrete failure guards encoded into scripts and unit tests permanently enforce institutional knowledge automatically.
- **PROOF:** Comment by [thu2111] in HN thread 'Ask HN: How does your company keep track of lessons learned?'. ([source](https://news.ycombinator.com/item?id=22297780))

### `PROG-145` — release_engineering
- **DON'T:** Do NOT cherry-pick fixes for regressions predating the immediate prior minor release (`2.6.x` for `2.7.0`) or non-critical tweaks to recent features onto a PyTorch minor release branch under standard cherry-pick rules.
- **WHEN (Context/Regime):** Nominating regression or feature-fix cherry-picks onto a finalized PyTorch minor release branch (`release/2.7`) during Phase 1.
- **WHY IT BREAKS:** Standard cherry-pick criteria deliberately scope regression and feature fixes to the immediate prior minor release to bound change surface; broadening scope introduces late churn without protecting the immediate upgrade path.
- **PROOF:** PyTorch [v.2.7.0] Release Tracker (pytorch/pytorch#149044, release managers @atalman, @malfet, @ZainRizvi) restricts Criterion 1 to regressions against the most recent minor release (`2.6.x`) and Criterion 3 to critical fixes to new features introduced in `2.6.x`. ([source](https://github.com/pytorch/pytorch/issues/149044))

### `PROG-146` — release_engineering
- **DON'T:** Do NOT cherry-pick minor memory-usage optimizations or small leaks onto a cut PyTorch release branch under the critical-fix exception without Special Dispensation.
- **WHEN (Context/Regime):** Evaluating whether a memory fix qualifies for Phase 1 cherry-pick onto `release/2.9` ahead of Release Candidate testing.
- **WHY IT BREAKS:** Minor memory-usage refactors fall outside the "(large) memory leaks" threshold and introduce unnecessary code churn and potential new regressions into frozen release candidates.
- **PROOF:** PyTorch [v.2.9.0] Release Tracker (pytorch/pytorch#162497) explicitly limits the Criterion 2 memory exception to "(large) memory leaks" alongside silent correctness, backwards compatibility, crashes, and deadlocks. ([source](https://github.com/pytorch/pytorch/issues/162497))

### `PROG-147` — remediation_tracking
- **DON'T:** Do not try to execute all post-mortem improvement ideas at once or leave chosen follow-up actions without an assigned owner and a deadline set during the meeting.
- **WHEN (Context/Regime):** Selecting and assigning remediation follow-ups at the end of a post-mortem meeting.
- **WHY IT BREAKS:** Committing to an unprioritized backlog of ~10 ideas dilutes execution capacity so nothing ships, and any remediation item left without a named owner and concrete deadline set in the meeting is routinely abandoned.
- **PROOF:** Speaker in "How to run a Post-Mortem meeting, step-by-step (Part 3)": warns "if you have 10 IDs you're not going to do them all you probably won't have time for them" so the team must discuss/vote on which has merit, and concludes "an action will only happen if it's concrete enough it has an owner and a deadline set it at that time." ([source](https://www.youtube.com/watch?v=9JYVOUKNQ3A))

### `PROG-148` — sharded-databases
- **DON'T:** DO NOT operate a memory-bound sharded datastore without capacity-exhaustion alerts calibrated well ahead of the full shard data-migration duration.
- **WHEN (Context/Regime):** Growing stateful workloads sized to keep active data in physical RAM across a small shard count (e.g., 2 cloud nodes) where adding capacity requires network data migration.
- **WHY IT BREAKS:** Adding a new shard and rebalancing data over the network takes many hours (12+ hours in Foursquare's case); if memory exhaustion is not detected days or at least >12 hours before hitting 100% RAM, existing nodes saturate and crash/stall before data migration can relieve them.
- **PROOF:** Foursquare MongoDB outage postmortem (HN #1769761), where 2 cloud instances exhausted RAM and migrating data to a newly added 3rd shard required ~12 hours, causing prolonged production downtime. ([source](https://news.ycombinator.com/item?id=1769761))

### `PROG-149` — sharded-databases
- **DON'T:** DO NOT rely on naive consistent hashing alone to distribute sharded storage data without capacity-aware placement or topology (rack) awareness.
- **WHEN (Context/Regime):** Stateful distributed clusters where individual shards can reach physical RAM or disk capacity limits under growth or skew.
- **WHY IT BREAKS:** Naive consistent hashing assigns keys purely by hash-ring position without tracking node utilization or failure domains, so it cannot gracefully throttle, divert writes, or rebalance away from a shard hitting physical capacity before the node fails.
- **PROOF:** Analysis of Foursquare's MongoDB capacity exhaustion outage (`jasonwatkinspdx`, HN #1769761), contrasting naive consistent hashing with capacity-aware distribution algorithms (Weil et al., SC'06 / CRUSH, `weil-sc06.pdf`). ([source](https://news.ycombinator.com/item?id=1769761))
