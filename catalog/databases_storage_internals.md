# Database Internals, WAL, Consensus & Storage — Negative-Space Constraints (`88` verified)

> Write skew, RAID write hole, XID wraparound, fsync lies, Raft/Paxos & LSM compaction  
> **Compressed constraints:** `88` | **Back to:** [README.md](../README.md)

## Tier S — Hard Laws, Proofs, Filings, Recalls, Exploits & Precedents (83)

### `DB-001` — acid_vs_base_architecture
- **DON'T:** DO NOT expect immediate consistency from BASE NoSQL stores or partial-state availability from ACID SQL databases.
- **WHEN (Context/Regime):** When querying or failing transactions across ACID SQL engines versus BASE NoSQL engines.
- **WHY IT BREAKS:** Per CAP, a database leans toward ACID or BASE and cannot be both: BASE serves temporarily inconsistent data to remain basically available before eventual convergence, whereas ACID aborts the entire transaction on error rather than exposing inconsistent state.
- **PROOF:** ACID vs. BASE architectural dichotomy: SQL ACID (MySQL, PostgreSQL, AWS RedShift) vs. NoSQL BASE (DynamoDB, ElasticSearch) under CAP theorem. ([source](https://en.wikipedia.org/wiki/ACID))

### `DB-002` — agentic_filesystem_crash_testing
- **DON'T:** Do not apply traditional file-system crash-consistency checkers blindly to LLM agent workloads without mapping system calls to agent runtime tool-call semantics.
- **WHEN (Context/Regime):** When testing long-horizon coding or computer-use LLM agents that execute millions of file-system operations over persistent files.
- **WHY IT BREAKS:** Unlike traditional storage software with fixed, hardened update protocols, LLM agents dynamically synthesize ad-hoc per-task write workflows at massive syscall scale; lacking runtime tool-call semantics prevents traditional checkers from pruning and prioritizing the resulting crash state space.
- **PROOF:** In "Promptly Crashed: Systematic Crash Consistency Testing for LLM Agents", PromptCrash traced both the file system and agent runtime layers to map syscalls to issuing tool calls across 767 tasks, uncovering 185 crash consistency bugs in Claude Code and Codex agents. ([source](http://arxiv.org/abs/2612.18011v1))

### `DB-003` — agentic_storage_durability
- **DON'T:** Do not assume durable snapshots protect persistent file-system state during long-horizon LLM agent workflows from power-loss or kernel-crash corruption.
- **WHEN (Context/Regime):** When relying on periodic or durable storage snapshots as the crash-recovery boundary for long-horizon agentic file manipulation tasks.
- **WHY IT BREAKS:** Because agent workflows issue millions of uncoordinated, dynamically synthesized file-system mutations between or across tool calls without storage-co-designed atomicity, a power outage or kernel crash leaves partially mutated tool-workflow state on disk that snapshots fail to make consistent.
- **PROOF:** Evaluating 767 tasks across four agent benchmarks in "Promptly Crashed: Systematic Crash Consistency Testing for LLM Agents" demonstrated 185 crash consistency bugs in Claude Code and Codex and showed that durable snapshots remain vulnerable to crashes. ([source](http://arxiv.org/abs/2612.18011v1))

### `DB-004` — concurrency_linearizability
- **DON'T:** NEVER treat overlapping concurrent operations on a shared object as safe unless in-flight invocations can be completed into a valid sequential history.
- **WHEN (Context/Regime):** Multiple processes concurrently reading and mutating a shared object with overlapping invocations and unreturned responses.
- **WHY IT BREAKS:** Without linearizability making each operation appear instantaneous within an extendable sequential history, another process's mutation during an active access causes operations to complete unexpectedly and unpredictably.
- **PROOF:** Linearizability formal safety condition requiring invocation-response histories (extended with pending responses) to match a sequential/serializable schedule. ([source](https://en.wikipedia.org/wiki/Linearizability))

### `DB-005` — concurrency_snapshot_isolation
- **DON'T:** NEVER assume an isolation level passing all ANSI SQL-92 anomaly checks—or labeled "serializable" by Oracle—provides true serializability.
- **WHEN (Context/Regime):** Executing concurrent transactions under MVCC Snapshot Isolation (including Oracle's "serializable" isolation mode).
- **WHY IT BREAKS:** Snapshot isolation exhibits none of the anomalies prohibited by ANSI SQL-92 yet is strictly weaker than true serializability, allowing non-serializable schedules to commit under the "serializable" label.
- **PROOF:** Snapshot isolation ANSI SQL-92 critique and Oracle's "serializable" naming of snapshot isolation across MVCC engines (InterBase, Firebird, Oracle, PostgreSQL, MySQL, SQL Server, MongoDB, SQL Anywhere). ([source](https://en.wikipedia.org/wiki/Snapshot_isolation))

### `DB-006` — concurrency_snapshot_isolation
- **DON'T:** DO NOT assume MVCC snapshot isolation aborts transactions when concurrent commits invalidate their read set without a write-write conflict.
- **WHEN (Context/Regime):** Concurrent transactions reading from their start-time MVCC snapshot and updating disjoint items.
- **WHY IT BREAKS:** Because commit validation checks only whether a transaction's own updates conflict with concurrent updates made since its snapshot, transactions writing disjoint keys based on stale snapshot reads succeed and violate serializability.
- **PROOF:** Snapshot isolation MVCC commit rule (reads see last committed values at start time; commit fails only if transaction updates conflict with concurrent updates since that snapshot). ([source](https://en.wikipedia.org/wiki/Snapshot_isolation))

### `DB-007` — connection_management
- **DON'T:** DO NOT open and close a fresh connection per query against stateful binary SQL databases without connection pooling.
- **WHEN (Context/Regime):** When clients execute repeated queries against SQL databases using stateful binary protocols.
- **WHY IT BREAKS:** Stateful SQL protocols maintain session-specific transaction states and prepared statements on each connection; repeatedly establishing and tearing down connections imposes heavy session-creation overhead that degrades performance and scalability.
- **PROOF:** SQL stateful binary protocol pooling requirement vs. stateless HTTP NoSQL architectures. ([source](https://en.wikipedia.org/wiki/Connection_pool))

### `DB-008` — connection_management
- **DON'T:** DO NOT forego reusing established connections under high throughput on stateless HTTP NoSQL databases assuming statelessness eliminates connection cost.
- **WHEN (Context/Regime):** In high-throughput applications issuing frequent requests to stateless HTTP-based NoSQL databases like Azure Cosmos DB or Amazon DynamoDB.
- **WHY IT BREAKS:** Even though stateless HTTP removes the need to track SQL-style session state per connection, creating a fresh connection for every request still incurs connection-creation overhead that bottlenecks throughput unless connections are reused.
- **PROOF:** Azure Cosmos DB and Amazon DynamoDB stateless HTTP connection reuse guidance for high-throughput workloads. ([source](https://en.wikipedia.org/wiki/Connection_pool))

### `DB-009` — consensus_paxos_flp
- **DON'T:** NEVER expect a deterministic fault-tolerant consensus protocol (including Paxos) to guarantee progress in an asynchronous network.
- **WHEN (Context/Regime):** Deterministic fault-tolerant consensus protocols operating over an asynchronous network with unreliable or unresponsive processors.
- **WHY IT BREAKS:** By the FLP impossibility result, no deterministic fault-tolerant consensus protocol can guarantee liveness in an asynchronous network; Paxos preserves safety (consistency) by allowing progress to stall under adversarial timing or unresponsiveness.
- **PROOF:** Fischer, Lynch, and Paterson (FLP) impossibility theorem applied to Paxos state machine replication. ([source](https://en.wikipedia.org/wiki/Paxos_%28computer_science%29))

### `DB-010` — consensus_paxos_flp
- **DON'T:** DO NOT substitute ad-hoc replication coordination for principled consensus (such as Paxos) in fault-tolerant state machines.
- **WHEN (Context/Regime):** Replicating durable state across unreliable processors where participants and network links experience failures.
- **WHY IT BREAKS:** Ad-hoc replication protocols leave corner-case failure interleavings unresolved when replicas drop out or recover, breaking state consistency across the replicated state machine.
- **PROOF:** Lamport and Schneider's state machine replication foundation for Paxos showing ad-hoc techniques leave failure cases unresolved. ([source](https://en.wikipedia.org/wiki/Paxos_%28computer_science%29))

### `DB-011` — consensus_raft_bft
- **DON'T:** NEVER deploy base Raft in untrusted or adversarial environments expecting Byzantine fault tolerance.
- **WHEN (Context/Regime):** Clusters where compromised or malicious nodes may deviate arbitrarily rather than cleanly crashing.
- **WHY IT BREAKS:** Base Raft assumes all participants are trustworthy and nodes blindly trust the elected leader, yielding only crash fault tolerance; without cryptographic-signature extensions, a faulty or malicious leader can corrupt replicated state.
- **PROOF:** Base Raft specification (crash-fault-tolerant only; requires cryptographic-signature variants for Byzantine fault tolerance). ([source](https://en.wikipedia.org/wiki/Raft_%28algorithm%29))

### `DB-012` — cxl_storage_benchmarking
- **DON'T:** Do not assume userspace DRAM-buffered snapshotting (Snapshot) universally outperforms transactional PM libraries like PMDK across every CXL workload without workload-specific benchmarking.
- **WHEN (Context/Regime):** Migrating a KV-store from PMDK transactions to userspace failure-atomic msync() (Snapshot) on CXL memory-semantic SSDs.
- **WHY IT BREAKS:** Workload access and sync patterns on CXL memory-semantic SSDs can invert the performance ratio, allowing PMDK's explicit transaction path to run 1.2x faster than Snapshot on specific YCSB workloads.
- **PROOF:** arXiv:2310.16300v1 ("Snapshot: Fast, Userspace Crash Consistency for CXL and PM Using msync") reports that on an emulated CXL memory-semantic SSD running YCSB, Snapshot beats PMDK by up to 10.9x on all workloads except one YCSB workload where PMDK is 1.2x faster. ([source](http://arxiv.org/abs/2310.16300v1))

### `DB-013` — data_integrity_corruption
- **DON'T:** DO NOT rely on storage-media checks or post-hoc application repair instead of end-to-end data integrity verification.
- **WHEN (Context/Regime):** Data moving through writing, reading, storage, transmission, or processing stages, or when corruption hits critical OS/hardware files.
- **WHY IT BREAKS:** Undesired alterations can occur during transmission, processing, or access (including unintentional corruption by non-malicious viruses), and once corruption exceeds an application's built-in recovery capability or alters critical OS/hardware files, automatic repair fails and the system crashes or becomes unusable.
- **PROOF:** End-to-end data integrity failure modes across writing, reading, storage, transmission, processing, and unrecoverable OS/hardware file corruption. ([source](https://en.wikipedia.org/wiki/Data_corruption))

### `DB-014` — database_backup_and_recovery
- **DON'T:** Do not rely exclusively on Firebird's standard whole-database backup utility (gbak) when you need to recover individual corrupted tables.
- **WHEN (Context/Regime):** Backing up Firebird databases that may suffer localized table corruption requiring selective table-level restoration.
- **WHY IT BREAKS:** gbak performs monolithic whole-database backups rather than per-table dumps, preventing isolated backup and restoration of individual tables when a database becomes partially corrupted.
- **PROOF:** arXiv:cs/0702075v1 ("Firebird Database Backup by Serialized Database Table Dump") demonstrates that standard gbak lacks single-table backup and restore, motivating the kinterbasdb-based fb_dump/fb_load utility for recovering corrupted databases table by table. ([source](http://arxiv.org/abs/cs/0702075v1))

### `DB-015` — database_backup_and_recovery
- **DON'T:** Do not store Firebird recovery backups solely in gbak's compressed text format when resilience against backup-file damage is required.
- **WHEN (Context/Regime):** Archiving Firebird database backups for disaster recovery where backup stream corruption resistance matters.
- **WHY IT BREAKS:** Compressed text backups produced by gbak are structurally more fragile than uncompressed text-coded per-table serializations (such as marshal-coded dumps), reducing resilience during recovery.
- **PROOF:** arXiv:cs/0702075v1 ("Firebird Database Backup by Serialized Database Table Dump") shows that text-coded serialization via Python's marshal module in fb_dump/fb_load produces backups more resilient than gbak's compressed text output. ([source](http://arxiv.org/abs/cs/0702075v1))

### `DB-016` — distributed_atomic_commitment
- **DON'T:** NEVER emit a 2PC commit decision unless every participating cohort voted "Yes" in the commit-request phase.
- **WHEN (Context/Regime):** During the commit phase of a distributed atomic transaction after the commit-request (voting) phase completes.
- **WHY IT BREAKS:** Any "No" vote indicates a participant detected a local execution problem; committing globally despite a "No" vote violates atomic commitment and leaves local transactional resources divergent across cohorts.
- **PROOF:** Two-phase commit protocol (2PC / tupac): commit phase commits only if all participants voted "Yes", and aborts otherwise. ([source](https://en.wikipedia.org/wiki/Two-phase_commit_protocol))

### `DB-017` — distributed_atomic_commitment
- **DON'T:** DO NOT omit durable logging of 2PC protocol states on coordinator or participants to bypass slow log writes.
- **WHEN (Context/Regime):** Whenever running 2PC across processes or network nodes susceptible to process, node, or communication failures.
- **WHY IT BREAKS:** Although protocol log records are slow to generate, 2PC recovery procedures rely on those surviving state logs to reconstruct transaction outcomes automatically after temporary failures; without them, recovering participants cannot resolve in-flight transactions.
- **PROOF:** Two-phase commit protocol recovery architecture: participants persist slow-to-generate state log records that survive failures to drive recovery. ([source](https://en.wikipedia.org/wiki/Two-phase_commit_protocol))

### `DB-018` — distributed_atomic_commitment
- **DON'T:** NEVER assume two-phase commit (2PC) recovers automatically from every possible failure configuration without operator intervention.
- **WHEN (Context/Regime):** Under compound or non-recoverable process, network node, or communication failure configurations during 2PC.
- **WHY IT BREAKS:** 2PC is not resilient to all possible failure configurations; when an unhandled failure state blocks automated log-based recovery, the transaction outcome remains unresolved until manual intervention remedies it.
- **PROOF:** Two-phase commit protocol resilience boundary: documented as non-resilient to all possible failure configurations, requiring manual intervention in rare cases. ([source](https://en.wikipedia.org/wiki/Two-phase_commit_protocol))

### `DB-019` — distributed_consistency_cap
- **DON'T:** NEVER assume a distributed data store can simultaneously provide both CAP Consistency and CAP Availability during a network partition.
- **WHEN (Context/Regime):** A network partition failure drops or arbitrarily delays messages between distributed nodes.
- **WHY IT BREAKS:** Under a partition, a node cannot forward writes to isolated peers; it must either cancel the operation (decreasing CAP Availability to preserve Consistency) or proceed locally (preserving Availability while risking stale, inconsistent responses).
- **PROOF:** CAP theorem (Brewer's theorem, formalized by Gilbert and Lynch) partition-failure impossibility. ([source](https://en.wikipedia.org/wiki/CAP_theorem))

### `DB-020` — distributed_consistency_cap
- **DON'T:** DO NOT mark a distributed write successful before forwarding or replicating it to all other nodes if CAP Consistency is required.
- **WHEN (Context/Regime):** Distributed data stores guaranteeing CAP Consistency across clients connecting to arbitrary nodes.
- **WHY IT BREAKS:** Acknowledging a write before instant replication completes lets subsequent reads on non-updated nodes return stale values rather than the most recent write or an error.
- **PROOF:** CAP Consistency definition under Brewer's theorem requiring every client read across all nodes to see the most recent write or an error. ([source](https://en.wikipedia.org/wiki/CAP_theorem))

### `DB-021` — distributed_consistency_cap
- **DON'T:** DO NOT equate CAP Availability with architectural high availability, or CAP Consistency with ACID transaction consistency.
- **WHEN (Context/Regime):** Designing or auditing distributed data stores against SLA and correctness requirements using CAP terminology.
- **WHY IT BREAKS:** CAP Availability mandates a response from every non-failing node even when stale, while CAP Consistency means every read sees the latest write; conflating them leads to misconfigured partition handlers that either unexpectedly reject requests or violate transaction invariants.
- **PROOF:** Gilbert and Lynch's formal CAP definitions distinguishing CAP Availability and CAP Consistency from software high availability and ACID consistency. ([source](https://en.wikipedia.org/wiki/CAP_theorem))

### `DB-022` — distributed_consistency_cap
- **DON'T:** DO NOT treat normal-operation testing (zero dropped or delayed messages) as proof that a distributed store satisfies both CAP Consistency and CAP Availability.
- **WHEN (Context/Regime):** Distributed data stores operating during healthy network periods without packet drops or delays.
- **WHY IT BREAKS:** During normal operations a store satisfies Consistency, Availability, and Partition tolerance simultaneously, hiding the forced trade-off that activates only when a real network partition occurs.
- **PROOF:** CAP theorem normal-operation vs. partition-failure behavior (all three properties hold only while the network is unpartitioned). ([source](https://en.wikipedia.org/wiki/CAP_theorem))

### `DB-023` — distributed_consistency_eventual
- **DON'T:** NEVER build application logic assuming an eventually consistent store immediately returns the value just written (single-threaded variable semantics).
- **WHEN (Context/Regime):** Distributed BASE / optimistically replicated stores queried before replica convergence completes.
- **WHY IT BREAKS:** Eventual consistency provides only a liveness guarantee without safety guarantees; soft-state replicas can return arbitrary intermediate or stale values across consecutive queries, and transient values can change over time even without external triggers or inputs.
- **PROOF:** BASE soft-state and optimistic replication semantics (eventual consistency provides liveness without safety guarantees). ([source](https://en.wikipedia.org/wiki/Eventual_consistency))

### `DB-024` — distributed_consistency_eventual
- **DON'T:** DO NOT expect replica convergence in an eventually consistent system while updates are still arriving at the same data item.
- **WHEN (Context/Regime):** Continuous concurrent updates targeting the same key in an eventually consistent data store.
- **WHY IT BREAKS:** Replica convergence is strictly conditional on updates ceasing; ongoing mutations keep soft-state replicas in transient states where different queries observe different values.
- **PROOF:** Formal definition of eventual consistency (convergence across read accesses is conditioned on no new updates being made). ([source](https://en.wikipedia.org/wiki/Eventual_consistency))

### `DB-025` — distributed_consistency_tradeoffs
- **DON'T:** DO NOT architect a distributed database expecting both minimal latency (L) and strict consistency (C) during normal partition-free operation.
- **WHEN (Context/Regime):** Under healthy, partition-free network conditions (the "Else" regime of PACELC) in a distributed data store.
- **WHY IT BREAKS:** Consistency requires cross-node coordination that adds round-trip delay; even when no partition exists, reducing latency (L) requires relaxing consistency (C), and enforcing C increases L.
- **PROOF:** PACELC design principle: even in the Else (E) case without partitions, distributed systems must choose between latency (L) and consistency (C). ([source](https://en.wikipedia.org/wiki/PACELC_design_principle))

### `DB-026` — distributed_consistency_tradeoffs
- **DON'T:** NEVER expect a distributed system to maintain both availability (A) and strict consistency (C) across a network partition.
- **WHEN (Context/Regime):** Whenever a network partition (P) isolates nodes in a distributed computer system.
- **WHY IT BREAKS:** Partitioned nodes cannot synchronize state; continuing to serve operations on both sides (A) produces inconsistent state (violating C), while refusing operations to preserve C sacrifices A.
- **PROOF:** PACELC design principle / CAP theorem: under network partitioning (P), systems must choose between availability (A) and consistency (C). ([source](https://en.wikipedia.org/wiki/PACELC_design_principle))

### `DB-027` — distributed_database_testing
- **DON'T:** Do not rely on centralized DBMS test suites and query generators to validate Distributed DBMS (DDBMS) query engines and optimizers.
- **WHEN (Context/Regime):** Testing production distributed database management systems for correctness and optimizer bugs.
- **WHY IT BREAKS:** Centralized testing approaches ignore distribution-specific schemas, sharding/data-distribution strategies, and distributed execution plans, failing to exercise distributed optimizer paths where real DDBMS bugs reside.
- **PROOF:** arXiv:2609.18501v1 ("Distribution-Aware Distributed Database Testing (Extended Version)") shows that Distribution-Aware Testing (DAT) implemented in DistRanger uncovered 31 previously unknown bugs across four production DDBMSs—28 specifically in distributed query processing and optimization—outperforming existing testers. ([source](http://arxiv.org/abs/2609.18501v1))

### `DB-028` — distributed_database_testing
- **DON'T:** Do not generate mutated SQL queries for DDBMS fuzzing without distribution-strategy awareness and historical executability feedback.
- **WHEN (Context/Regime):** Running automated query generation and mutation pipelines against distributed SQL databases.
- **WHY IT BREAKS:** Query mutation disconnected from data distribution metadata and prior execution feedback suffers from low query executability and fails to trigger diverse distributed query execution behaviors.
- **PROOF:** arXiv:2609.18501v1 ("Distribution-Aware Distributed Database Testing (Extended Version)") demonstrates that combining diverse logical schemas with data distribution strategies and guiding mutation via historical feedback overcomes the low query executability of blind testers. ([source](http://arxiv.org/abs/2609.18501v1))

### `DB-029` — distributed_graph_eventual_consistency
- **DON'T:** Do not permit interfering concurrent updates across loosely cooperating partitions in an eventually-consistent graph database on the assumption that fault-free hardware and bug-free software prevent data corruption.
- **WHEN (Context/Regime):** When operating a partitioned, distributed graph database under eventual consistency where loosely cooperating servers accept concurrent graph mutations.
- **WHY IT BREAKS:** Even in the absence of hardware faults or implementation bugs, concurrent interfering mutations create local topological inconsistencies that propagate across connected edges and compound throughout the graph over normal production lifetimes.
- **PROOF:** In "Modeling Corruption in Eventually-Consistent Graph Databases", a high-fidelity model evaluated across two common graph topologies proved that when concurrent updates can interfere with each other, corruption occurs and spreads significantly through the graph within a production database's lifetime even with fault-free hardware and bug-free software. ([source](http://arxiv.org/abs/1904.04702v1))

### `DB-030` — distributed_locking_failover
- **DON'T:** Do not use a single Redis primary with SET IF NOT EXISTS and a TTL for mutual-exclusion locking when backup replication is asynchronous.
- **WHEN (Context/Regime):** Enforcing distributed locks via a single Redis instance (SET NX + 10s TTL) backed by asynchronous replication.
- **WHY IT BREAKS:** Because replication is asynchronous, if the Redis primary crashes immediately after granting Worker 1 the lock and before replicating it, the newly promoted backup lacks the lock record and grants the exact same lock to Worker 2.
- **PROOF:** "Distributed Locks, Quorum & Raft/Paxos Consensus | System Design #15" traces the single-Redis async failover failure mode where Worker 1 and Worker 2 simultaneously acquire the same lock after primary crash. ([source](https://www.youtube.com/watch?v=x92VOm5bhuw))

### `DB-031` — distributed_locking_redlock
- **DON'T:** Do not use Redlock (locking 3 of 5 independent Redis nodes) to protect money or enforce strict safety invariants; restrict Redis locks strictly to efficiency (avoiding duplicate work).
- **WHEN (Context/Regime):** Protecting financial balances or correctness-critical state transitions where clients can experience GC pauses or host wall-clock jumps.
- **WHY IT BREAKS:** Five independent Redis caches share no consensus log and cannot issue a global strictly monotonic fencing counter, so a wall-clock jump or a client pause (e.g., 15s) exceeding the lease (e.g., 10s) allows two clients to hold the lock and write concurrently.
- **PROOF:** Martin Kleppmann's analysis in Designing Data-Intensive Applications, presented in "Distributed Locks, Quorum & Raft/Paxos Consensus | System Design #15", demonstrates Redlock safety failure under wall-clock jumps and 15-second client pauses. ([source](https://www.youtube.com/watch?v=x92VOm5bhuw))

### `DB-032` — duckdb_extension_distribution_abi
- **DON'T:** Do not run `duckdb.query("install 'httpfs';")` expecting automatic extension download inside `python:3.11-slim` ARM64/aarch64 Docker containers on DuckDB 0.8.1.
- **WHEN (Context/Regime):** Deploying Python DuckDB 0.8.1 inside an arm64/aarch64 Linux container (`python:3.11-slim`) that installs remote extensions such as `httpfs` at runtime.
- **WHY IT BREAKS:** The Python DuckDB 0.8.1 wheel on Linux aarch64 resolves its platform target to `linux_arm64_gcc4`, but `extensions.duckdb.org/v0.8.1/` does not publish `linux_arm64_gcc4` extension binaries, causing extension installation to fail with an HTTP error.
- **PROOF:** GitHub issue duckdb/duckdb#8035 (reported by Michael Conrad Tadpol Tilstra, Exosite): running `pip install duckdb` and `duckdb.query("install 'httpfs';")` inside `python:3.11-slim` on Docker/macOS aarch64 failed with `HTTP Error: Failed to download extension "httpfs" at URL "http://extensions.duckdb.org/v0.8.1/linux_arm64_gcc4/httpfs.duckdb_extension.gz"`. ([source](https://github.com/duckdb/duckdb/issues/8035))

### `DB-033` — duckdb_extension_distribution_abi
- **DON'T:** Do not manually copy DuckDB `linux_arm64` extension binaries into `~/.duckdb/extensions/v0.8.1/linux_arm64_gcc4/` as a workaround when `linux_arm64_gcc4` downloads are missing.
- **WHEN (Context/Regime):** Attempting to sideload DuckDB 0.8.1 `linux_arm64` extension artifacts into a Python runtime expecting the `linux_arm64_gcc4` ABI target.
- **WHY IT BREAKS:** The `linux_arm64` extension build targets a different toolchain/ABI than the `linux_arm64_gcc4` DuckDB Python binary, so DuckDB refuses to load the manually placed extension file.
- **PROOF:** GitHub issue duckdb/duckdb#8035 (reported by Michael Conrad Tadpol Tilstra, Exosite): manually fetching extensions from `linux_arm64` and placing them in `~/.duckdb/extensions/v0.8.1/linux_arm64_gcc4/` still failed to load in Python DuckDB 0.8.1. ([source](https://github.com/duckdb/duckdb/issues/8035))

### `DB-034` — duckdb_memory_management_window_execution
- **DON'T:** Do not assume setting `memory_limit` below 50% of host RAM (`200GB` on 500GB), configuring `temp_directory` for disk spilling, and capping `threads` to 16 prevents DuckDB OOM errors on `QUALIFY` + partitioned `row_number()` + `ORDER BY` queries.
- **WHEN (Context/Regime):** Executing DuckDB queries combining partitioned window functions (`row_number() OVER (PARTITION BY ... ORDER BY ...)`), `QUALIFY`, and a final `ORDER BY` on high-memory multi-core Linux VMs, even with `temp_directory` enabled and `threads` reduced per `duckdb/duckdb#8135`.
- **WHY IT BREAKS:** Reducing thread count (which mitigated prior queries in `duckdb/duckdb#8135`), capping `memory_limit` under half of system RAM, and enabling `temp_directory` fail to stop non-deterministic block allocation failures (`13230080 bytes`) during window/sort execution, aborting the query despite 300GB of free host memory.
- **PROOF:** GitHub issue duckdb/duckdb#9880: on GCP `n2-highmem-64` (64 CPU, 500GB RAM plus swap), running `CREATE TABLE tbl_out AS SELECT A, B, C, row_number() OVER (PARTITION BY A, B ORDER BY C DESC) AS D FROM tbl_in QUALIFY row_number() OVER (PARTITION BY A, B ORDER BY C DESC) <= 5 ORDER BY A, B, D ASC;` with `SET threads TO 16`, `SET memory_limit = '200GB'`, and `SET temp_directory='tmp'` still randomly threw `Out of Memory Error: Failed to allocate block of 13230080 bytes` while 300GB of RAM remained free. ([source](https://github.com/duckdb/duckdb/issues/9880))

### `DB-035` — duckdb_memory_management_window_execution
- **DON'T:** Do not treat successful execution of a partitioned `row_number()` + `QUALIFY` + `ORDER BY` DuckDB query on a smaller workstation (10-CPU, 64GB macOS M1 Max) as proof it will not OOM when scaled to a 64-CPU, 500GB Linux cloud VM.
- **WHEN (Context/Regime):** Promoting a cardinality-tested DuckDB window/sort workload from an Apple Silicon workstation (10 CPUs, 64GB RAM) to a high-vCPU cloud instance (`n2-highmem-64`, `threads=16`).
- **WHY IT BREAKS:** Higher configured/available thread concurrency (`16` vs `10` CPUs) and Linux server execution trigger non-deterministic block allocation OOMs in DuckDB at identical data cardinality even when total RAM is ~8x larger (500GB vs 64GB).
- **PROOF:** GitHub issue duckdb/duckdb#9880: the exact `row_number()` + `QUALIFY` + `ORDER BY` query succeeded on OSX M1 Max (10 CPUs, 64GB RAM) but randomly failed with `Out of Memory Error: Failed to allocate block of XXXX bytes` on GCP `n2-highmem-64` (64 CPUs, 500GB RAM, `threads=16`, `memory_limit='200GB'`) even on synthetic Parquet data matching the original cardinality. ([source](https://github.com/duckdb/duckdb/issues/9880))

### `DB-036` — duckdb_parquet_compression_fsst
- **DON'T:** Do not run bulk `CREATE TABLE ... AS SELECT ... FROM read_parquet('.../*.snappy.parquet')` over Spark (Scala)-generated Snappy Parquet files in DuckDB 0.6.1–0.6.2dev without verifying FSST string compression compatibility.
- **WHEN (Context/Regime):** Materializing DuckDB tables from Spark (Scala)-produced `.snappy.parquet` file globs (~80MB per file) in DuckDB 0.6.1 / 0.6.2dev447.
- **WHY IT BREAKS:** During table creation, DuckDB attempts to compress ingested string columns using FSST, hits an internal size-calculation mismatch on the Spark-originated string payloads, and aborts the entire CTAS load with `InternalException`.
- **PROOF:** GitHub issue duckdb/duckdb#5675 (reported by Rik Nauta, LMU AB): executing `CREATE TABLE xxx AS SELECT tbl.*, '12345' AS dedup_group FROM read_parquet('path/glob/*.snappy.parquet') AS tbl;` over ~80MB Spark (Scala) Snappy Parquet files on DuckDB 0.6.1 and 0.6.2dev447 (Python, macOS) aborted after dozens of seconds with `InternalException: INTERNAL Error: FSST string compression failed due to incorrect size calculation`. ([source](https://github.com/duckdb/duckdb/issues/5675))

### `DB-037` — etcd_linearizability_process_pause
- **DON'T:** Do not assume an etcd member experiencing a process pause will stop serving client reads and writes or preserve linearizability while its revision is stalled.
- **WHEN (Context/Regime):** Operating etcd clusters subject to VM/container/scheduler process pauses while clients issue read and write requests.
- **WHY IT BREAKS:** A paused member whose store revision fails to advance does not automatically fence itself from accepting reads and writes, allowing it to serve stale state and break linearizability guarantees.
- **PROOF:** GitHub issue etcd-io/etcd#20418 (Antithesis fault-injection report): when an etcd member's process paused and its revision stopped progressing for a long period, it still accepted reads and writes, producing stale reads and linearizability violations. ([source](https://github.com/etcd-io/etcd/issues/20418))

### `DB-038` — etcd_raft_consistency_reads
- **DON'T:** Do not use `--consistency="s"` (serializable reads) in `etcdctl` / etcd v3.3.11 for workflows requiring consistent or read-after-write results.
- **WHEN (Context/Regime):** Querying an etcd v3.3.11 cluster using serializable read consistency (`--consistency="s"`) when cluster members are at unequal revisions.
- **WHY IT BREAKS:** Serializable reads bypass Raft quorum linearizability and read directly from whichever member handles the request; if a member lags behind (`revision: 10495` vs `36802`), queries return old `create_revision` data or disagree across consecutive requests.
- **PROOF:** GitHub issue etcd-io/etcd#13503: running `ETCDCTL_API=3 etcdctl get /test --write-out json --consistency="s"` returned empty on `member_id: 7511149175418186860` (`revision: 36793`) and `member_id: 12240595110633392601` (`revision: 36802`), while `member_id: 14491470182485552592` (`revision: 10495`) returned a superseded value (`create_revision: 6830`, `mod_revision: 6830`). ([source](https://github.com/etcd-io/etcd/issues/13503))

### `DB-039` — etcd_raft_consistency_reads
- **DON'T:** Do not assume consecutive `etcdctl get` calls immediately after `etcdctl put` returning `OK` will deterministically return the written key in etcd v3.3.11 when a member's revision lags behind the cluster.
- **WHEN (Context/Regime):** Executing immediate read-after-write `etcdctl get` or `get --prefix=true` queries against an etcd v3.3.11 cluster where one member trails in revision.
- **WHY IT BREAKS:** Requests routed across members with diverged revisions (`10511` vs `36818`) observe non-monotonic store states, causing `get` to flip randomly between missing keys, stale values, and current writes.
- **PROOF:** GitHub issue etcd-io/etcd#13503: immediately after `etcdctl put /test thisistestvalue` returned `OK`, sequential `etcdctl get /test` invocations returned empty twice and then `thisistestvalue` twice, and `etcdctl get /test1 --prefix=true` alternated between `revision: 36818` and `revision: 10511`. ([source](https://github.com/etcd-io/etcd/issues/13503))

### `DB-040` — etcd_raft_consistency_reads
- **DON'T:** Do not treat identical `raft_term` values across etcd v3.3.11 cluster members as evidence that their key-value store revisions have converged.
- **WHEN (Context/Regime):** Inspecting etcd v3.3.11 cluster health or diagnosing read inconsistencies by checking `raft_term` equality across members.
- **WHY IT BREAKS:** A member can participate in the current `raft_term` (`16`) while its applied store `revision` remains over 26,000 revisions behind its peers (`10511` vs `36818`), silently serving stale/missing data if queried.
- **PROOF:** GitHub issue etcd-io/etcd#13503: JSON read headers showed all three cluster members sharing `raft_term: 16`, yet `member_id: 14491470182485552592` sat at `revision: 10495`–`10511` while the other two members (`7511149175418186860` and `12240595110633392601`) were at `revision: 36793`–`36818`. ([source](https://github.com/etcd-io/etcd/issues/13503))

### `DB-041` — etcd_storage_write_latency
- **DON'T:** Do not extrapolate etcd storage `put` latency SLAs linearly from small key-count benchmarks (e.g., 1,000 keys).
- **WHEN (Context/Regime):** Capacity planning or latency benchmarking etcd storage `put` operations across increasing write batch sizes (1,000 vs 10,000 keys).
- **WHY IT BREAKS:** While minimum write latency stays nearly constant (`1.545µs` vs `1.719µs`), increasing the key count 10x from 1,000 to 10,000 causes ~69x higher total write time, ~6.9x higher average latency, and a ~7,800x tail-latency spike to `142.16ms`.
- **PROOF:** GitHub issue etcd-io/etcd#4111 (referencing `coreos/etcd#4070` and confirmed by `@xiang90`): running `./benchmark storage put --total 1000` yielded `total: 2.686489ms`, `average: 2.686µs`, `maximum: 18.209µs`, whereas scaling 10x to `--total 10000` degraded to `total: 184.821125ms`, `average: 18.482µs`, and `maximum: 142.160798ms` (>100ms). ([source](https://github.com/etcd-io/etcd/issues/4111))

### `DB-042` — fencing_tokens_storage_safety
- **DON'T:** Do not rely on lock lease/TTL expiration alone without issuing strictly increasing fencing tokens from a consensus core and validating them at the storage layer.
- **WHEN (Context/Regime):** Using consensus-backed distributed locks (such as etcd or ZooKeeper) where a lock holder can freeze in a GC pause or network stall longer than the lease TTL.
- **WHY IT BREAKS:** Without storage-side monotonicity checks (rejecting any write whose token is less than max_seen_token), a zombie client waking from a pause after lease expiry will silently overwrite newer writes committed by the subsequent lock holder.
- **PROOF:** "Distributed Locks, Quorum & Raft/Paxos Consensus | System Design #15" illustrates Client 1 acquiring token 33, pausing 15s past a 10s lease, Client 2 writing with token 34, and the database rejecting zombie Client 1's stale token 33 because 33 < 34. ([source](https://www.youtube.com/watch?v=x92VOm5bhuw))

### `DB-043` — filesystem_crash_consistency
- **DON'T:** Do not express crash-consistency invariants implicitly inside write paths or rely on standard functional test suites to catch storage crash-consistency regressions.
- **WHEN (Context/Regime):** When building or maintaining file systems and storage engines that defer and batch writes for performance.
- **WHY IT BREAKS:** Write deferral and batching preserve normal crash-free execution while silently breaking crash-time ordering invariants, leaving defects invisible to standard functional tests for years.
- **PROOF:** "RESIST: Compiler-Assisted Crash-Consistency Enforcement for Self-Improving Storage Systems" reports that across four Linux file systems, 87 crash-consistency bugs took a median of 4.0 years to fix and standard tests caught only 8 of them. ([source](http://arxiv.org/abs/2612.43961v1))

### `DB-044` — filesystem_write_ordering_durability
- **DON'T:** Do not enforce storage crash consistency by forcing synchronous durability on every write instead of enforcing write ordering with asynchronous durability.
- **WHEN (Context/Regime):** When designing crash-consistent POSIX file systems targeting fsync-bound SSD workloads where write batching and deferral are needed for throughput.
- **WHY IT BREAKS:** Conflating crash-consistency ordering with synchronous durability eliminates write batching and deferral opportunities, incurring severe fsync-bound latency penalties without adding ordering safety beyond explicit order enforcement.
- **PROOF:** ResistFS in "RESIST: Compiler-Assisted Crash-Consistency Enforcement for Self-Improving Storage Systems" enforces write ordering while letting writes become durable asynchronously, running 1.06-2.49x faster than ext4 through FUSE on fsync-bound SSD workloads and 1.6-17.5x faster than formally verified DFSCQ. ([source](http://arxiv.org/abs/2612.43961v1))

### `DB-045` — flash_ssd_internals
- **DON'T:** DO NOT issue frequent in-place or small rewrites to NAND flash SSDs assuming disk-like block-overwrite cost.
- **WHEN (Context/Regime):** When rewriting previously used portions of flash memory where erase granularity is much coarser than write granularity.
- **WHY IT BREAKS:** Flash must be erased before rewriting at coarse erase-block boundaries, forcing the controller to read existing user data and metadata, update the target, erase a previously used destination block, and rewrite much larger portions of flash—multiplying physical writes (Write Amplification), shortening SSD operational life, and consuming flash bandwidth.
- **PROOF:** Intel and SiliconSystems (Western Digital, 2008) SSD write amplification findings on coarse erase vs. write granularity. ([source](https://en.wikipedia.org/wiki/Write_amplification))

### `DB-046` — flash_ssd_internals
- **DON'T:** NEVER size flash SSD endurance or write bandwidth assuming Write Amplification (WA) below 1.0 without compression.
- **WHEN (Context/Regime):** When estimating physical flash writes relative to logical host writes on uncompressed SSD workloads.
- **WHY IT BREAKS:** WA is the ratio of physical writes committed to flash memory to host writes; due to erase-before-rewrite relocation without data reduction, uncompressed WA cannot drop below 1.0, so assuming sub-1.0 wear without controller compression underestimates physical flash exhaustion.
- **PROOF:** SandForce SF-2281 controller vs. uncompressed flash physics: WA cannot drop below 1 without compression (0.5 typical / 0.14 best-case only with compression). ([source](https://en.wikipedia.org/wiki/Write_amplification))

### `DB-047` — graph_database_differential_testing
- **DON'T:** Do not rely exclusively on single-engine validation or manually authored, dialect-specific query suites to verify result correctness in graph database engines.
- **WHEN (Context/Regime):** When testing graph database engines supporting Cypher or Gremlin for silent query-evaluation inaccuracies across domains like knowledge graphs, bioinformatics, or recommenders.
- **WHY IT BREAKS:** Hand-crafted, language-specific test suites require extensive prior query-language expertise and cover too narrow a semantic space to expose subtle engine-level miscomputations, allowing silent wrong-result bugs to survive into latest production releases without cross-engine differential oracles.
- **PROOF:** In "Effective Bug Detection in Graph Database Engines: An LLM-based Approach", DGDB used ChatGPT to generate ~4,000 Gremlin and ~4,000 Cypher queries and applied differential testing, uncovering 10 silent wrong-result bugs in the latest releases of Neo4j (2), AgensGraph (5), and JanusGraph (3). ([source](http://arxiv.org/abs/2402.00292v1))

### `DB-048` — hardware_timing_clock_skew
- **DON'T:** NEVER set synchronous digital circuit clock frequency from nominal combinational delay alone without budgeting for physical clock skew.
- **WHEN (Context/Regime):** Synchronous circuits with sequentially adjacent edge-triggered registers Ri and Rj connected by combinational logic.
- **WHY IT BREAKS:** Gate and wire propagation delays cause the single-source clock edge to arrive at Ri and Rj at different times (T_skew i,j = T_Cj - T_Ci) under temperature, physical composition, and path-length variance, causing inputs to miss settling before the next clock tick.
- **PROOF:** Synchronous edge-triggered register timing equation T_skew(i,j) = T_Cj - T_Ci across physical composition, temperature, and wire-length variance. ([source](https://en.wikipedia.org/wiki/Clock_skew))

### `DB-049` — horizontal_sharding
- **DON'T:** NEVER route queries for horizontally partitioned records to arbitrary shards or assume partitioned data exists on every shard.
- **WHEN (Context/Regime):** In horizontally sharded databases or search engines distributed across separate server instances where only shared data resides on all shards.
- **WHY IT BREAKS:** Records stored in a single horizontal partition have only that shard as their single source of truth; querying a different shard misses the subset unless shared data is replicated across all shards or queries target the owning shard.
- **PROOF:** Database horizontal sharding architecture: each shard acts as the single source for its partitioned subset unless data is explicitly replicated across all shards. ([source](https://en.wikipedia.org/wiki/Shard_%28database_architecture%29))

### `DB-050` — indexing_overhead
- **DON'T:** DO NOT add secondary database indexes on write-heavy tables expecting read speedups without write and storage penalties.
- **WHEN (Context/Regime):** When creating indexes on database tables subject to frequent mutations or tight storage limits.
- **WHY IT BREAKS:** An index duplicates selected columns plus keys or direct row links to the base table; every modification to indexed data forces additional writes to update the index structure and consumes extra storage space.
- **PROOF:** Database index cost model: rapid lookups via copied columns and row keys/links require additional writes and storage space for index maintenance. ([source](https://en.wikipedia.org/wiki/Database_index))

### `DB-051` — indexing_overhead
- **DON'T:** DO NOT expect a standard raw-column index to store function-transformed values, and DO NOT index full tables when only a conditional subset is queried.
- **WHEN (Context/Regime):** When queries filter on transformed expressions (e.g., upper(last_name)) or target only rows matching a specific conditional predicate.
- **WHY IT BREAKS:** Raw indexes do not hold transformed values such as upper-case strings unless an expression index is defined, and indexing every row instead of using a partial index creates unnecessary index entries that waste storage and write-maintenance work.
- **PROOF:** Expression index (e.g., upper(last_name)) and conditional partial index mechanisms in relational database indexing. ([source](https://en.wikipedia.org/wiki/Database_index))

### `DB-052` — nvm_crash_consistency_testing
- **DON'T:** Do not rely on exhaustive crash-state enumeration or manual source-code annotations to detect crash-consistency bugs in Non-Volatile Memory (NVM) programs.
- **WHEN (Context/Regime):** When testing persistent data structures, servers, or PMDK applications accessing NVM behind volatile CPU caches.
- **WHY IT BREAKS:** Volatile cache reordering creates a combinatorial explosion of possible crash-time memory states that breaks exhaustive exploration, while manual source-code annotations fail to scale and miss unannotated persistence invariants.
- **PROOF:** In "WITCHER : Detecting Crash Consistency Bugs in Non-volatile Memory Programs", inferring likely invariants from source code and NVM access traces eliminated manual annotations and test-space explosion while uncovering 37 confirmed crash consistency bugs (32 new) across 10 persistent data structures, 2 servers, and 5 Intel PMDK examples. ([source](http://arxiv.org/abs/2012.06086v1))

### `DB-053` — nvm_crash_consistency_testing
- **DON'T:** Do not classify raw likely-invariant violations in NVM crash traces as confirmed crash-consistency bugs without output equivalence checking.
- **WHEN (Context/Regime):** When using automated invariant inference over source code and NVM access traces to synthesize simulated crash images.
- **WHY IT BREAKS:** A simulated crash image that violates an inferred likely invariant may still produce identical observable program behavior upon recovery, causing unvalidated invariant checkers to emit false positives unless checked against non-crashing outputs.
- **PROOF:** WITCHER ("WITCHER : Detecting Crash Consistency Bugs in Non-volatile Memory Programs") validates every candidate invariant-violating crash image via output equivalence checking against crash-free execution, achieving zero false positives across 37 confirmed bugs. ([source](http://arxiv.org/abs/2012.06086v1))

### `DB-054` — paxos_consensus_livelock
- **DON'T:** Do not run multiple uncoordinated proposers on classic two-phase single-decree Paxos without electing a single stable leader (Multi-Paxos).
- **WHEN (Context/Regime):** Two or more Paxos proposers contend concurrently using prepare/promise and accept/accepted phases on the same decision slot.
- **WHY IT BREAKS:** Proposer 1 wins a prepare(1) promise, Proposer 2 preempts acceptors with a higher prepare(2) before Proposer 1's accept completes, and Proposer 1 retries with prepare(3)—causing an infinite preemption livelock that never reaches consensus.
- **PROOF:** Leslie Lamport's classic Paxos paper livelock scenario demonstrated in "Distributed Locks, Quorum & Raft/Paxos Consensus | System Design #15", noting Google Chubby and Spanner eliminate it via Multi-Paxos with a stable leader. ([source](https://www.youtube.com/watch?v=x92VOm5bhuw))

### `DB-055` — persistent_memory_crash_consistency
- **DON'T:** Do not rely on standard POSIX msync() calls to provide crash consistency for byte-addressable persistent memory or CXL memory-semantic SSD storage.
- **WHEN (Context/Regime):** Persisting updates to KV-stores or applications backed by persistent memory (e.g., Intel Optane) or CXL memory-semantic SSDs.
- **WHY IT BREAKS:** Standard POSIX msync() does not track updates atomically or guarantee all-or-nothing durability across modified regions, leaving backing storage in an inconsistent state if a crash occurs mid-flush.
- **PROOF:** arXiv:2310.16300v1 ("Snapshot: Fast, Userspace Crash Consistency for CXL and PM Using msync") contrasts conventional POSIX msync()—noting it is non-crash-consistent—against Snapshot's failure-atomic userspace tracking on Intel Optane and emulated CXL memory-semantic SSDs. ([source](http://arxiv.org/abs/2310.16300v1))

### `DB-056` — persistent_memory_crash_consistency
- **DON'T:** Do not implement failure-atomic msync() (FAMS) using kernel page-level dirty tracking and direct in-place persistent-memory writes under write-heavy KV workloads.
- **WHEN (Context/Regime):** Designing FAMS-based crash consistency for KV-stores or Kyoto Cabinet commits on Intel Optane PM or CXL memory-semantic SSDs.
- **WHY IT BREAKS:** Conventional FAMS incurs heavy msync() syscall overhead and severe write amplification from coarse page-level dirty data tracking, whereas DRAM buffering with fine-grained userspace tracking avoids flushing unmodified bytes within dirty pages.
- **PROOF:** arXiv:2310.16300v1 ("Snapshot: Fast, Userspace Crash Consistency for CXL and PM Using msync") shows that moving dirty tracking to compiler-annotated userspace updates over a DRAM working copy eliminates msync() overhead and page-level write amplification, beating Kyoto Cabinet's built-in msync() commits by up to 8.0x and PMDK by at least 1.2x on Intel Optane and up to 10.9x on CXL SSDs. ([source](http://arxiv.org/abs/2310.16300v1))

### `DB-057` — query_planning
- **DON'T:** DO NOT design a query optimizer to exhaustively search all possible query execution plans for the exact optimum.
- **WHEN (Context/Regime):** When optimizing non-trivial queries in RDBMS, NoSQL, or graph engines with multiple access structures and join orders.
- **WHY IT BREAKS:** The combinatorial space of data-structure accesses and execution orders makes finding the exact optimal plan too time-consuming, costly, and practically impossible; exhaustive search delays execution longer than comparing common-sense alternatives for a good-enough plan.
- **PROOF:** Query optimizer complexity bound: exact global optimum search across all plan possibilities is too costly and practically impossible, forcing common-sense approximation. ([source](https://en.wikipedia.org/wiki/Query_optimization))

### `DB-058` — query_planning
- **DON'T:** DO NOT assume query execution time is insensitive to access path, data-structure choice, or join order on complex queries.
- **WHEN (Context/Regime):** When submitting or hinting execution plans for multi-predicate or multi-table queries (e.g., complex range/join queries).
- **WHY IT BREAKS:** Because required rows can be collected via different data structures and access orders, selecting an inefficient plan can inflate runtime from a fraction of a second to hours for the exact same query.
- **PROOF:** Query optimization execution-time variance: identical queries range from a fraction of a second to hours depending on chosen execution method. ([source](https://en.wikipedia.org/wiki/Query_optimization))

### `DB-059` — raft_leader_election
- **DON'T:** Do not configure Raft consensus nodes with a fixed, identical election timeout (e.g., 200 ms on every node).
- **WHEN (Context/Regime):** Setting election timeout parameters across nodes in a Raft cluster.
- **WHY IT BREAKS:** Deterministic identical timers cause multiple nodes to become candidates simultaneously, split votes evenly (e.g., 2-to-2), fail to reach majority quorum, and loop indefinitely without electing a leader.
- **PROOF:** "Distributed Locks, Quorum & Raft/Paxos Consensus | System Design #15" contrasts a fixed 200 ms timer causing endless 2-to-2 split votes against randomized 150-300 ms election timeouts (with 1 ms RTT and 50 ms heartbeats) where one node wakes at 162 ms and wins 3 of 5 votes. ([source](https://www.youtube.com/watch?v=x92VOm5bhuw))

### `DB-060` — raft_linearizable_reads
- **DON'T:** Do not serve linearizable reads from a Raft leader from local state alone without first executing a read-index heartbeat quorum check.
- **WHEN (Context/Regime):** Handling linearizable read requests on a Raft leader that could be isolated behind a network partition.
- **WHY IT BREAKS:** An isolated leader from a stale term (e.g., term 3) may be unaware that the majority partition already elected a newer-term leader (term 4) and committed newer writes, causing local reads without a quorum heartbeat check to return stale data.
- **PROOF:** "Distributed Locks, Quorum & Raft/Paxos Consensus | System Design #15" specifies that on a linearizable read, the Raft leader first runs a read-index heartbeat quorum check before returning lock ownership. ([source](https://www.youtube.com/watch?v=x92VOm5bhuw))

### `DB-061` — raft_log_replication
- **DON'T:** Do not expose Raft write-ahead log entries to readers before those entries advance past the majority-replicated high-watermark commit index.
- **WHEN (Context/Regime):** Serving reads or state transitions from a Raft WAL while entries are still awaiting majority acknowledgment.
- **WHY IT BREAKS:** Uncommitted entries have not been copied to a majority quorum and can be safely truncated and discarded if a partitioned leader steps down to a higher-term leader, leaking rolled-back state if read prematurely.
- **PROOF:** "Distributed Locks, Quorum & Raft/Paxos Consensus | System Design #15" details Raft's high-watermark commit index hiding uncommitted writes and traces an isolated term 3 leader's uncommitted index 35 entry being truncated after term 4 followers reject it. ([source](https://www.youtube.com/watch?v=x92VOm5bhuw))

### `DB-062` — raft_safety_invariants
- **DON'T:** Do not implement Raft election or replication without enforcing generation-term rejection and denying votes to candidates missing committed entries.
- **WHEN (Context/Regime):** Implementing leader election voting and AppendEntries validation in a Raft consensus engine.
- **WHY IT BREAKS:** If followers accept stale-term leaders or voters elect candidates lacking entries already replicated to a majority, a returning partitioned leader can overwrite committed history and violate linearizability.
- **PROOF:** "Distributed Locks, Quorum & Raft/Paxos Consensus | System Design #15" highlights Raft's two safety rules—followers rejecting term 3 < term 4 replication (forcing step-down and truncation) and voters rejecting candidates missing committed entries—so committed entries past the high watermark can never be overridden. ([source](https://www.youtube.com/watch?v=x92VOm5bhuw))

### `DB-063` — rdb_backup_verification
- **DON'T:** Do NOT treat a completed `bgsave` on a Redis 6.0.9 cluster replica as a valid backup or upload it to S3 as trusted recovery media without running `redis-check-rdb` validation.
- **WHEN (Context/Regime):** Automating periodic `bgsave` snapshots from Redis 6.0.9 cluster replicas to object storage (such as S3) after waiting for `bgsave` completion.
- **WHY IT BREAKS:** Redis 6.0.9 replica `bgsave` exits normally even when key serialization intermittently corrupts the RDB stream, silently storing unrecoverable snapshots that crash `redis-server` during disaster recovery.
- **PROOF:** Production backup corruption report redis/redis#8124 shows hourly `bgsave` runs on Redis 6.0.9 cluster replicas finishing cleanly and uploading RDBs to S3 that subsequently crash `redis-check-rdb` and `redis-server` on inspection or load. ([source](https://github.com/redis/redis/issues/8124))

### `DB-064` — rdb_corruption_diagnostics
- **DON'T:** Do NOT rely solely on `redis-check-rdb` to diagnose the root cause when it aborts with `Server crash checking the specified RDB file!` on a `hash-ziplist` key.
- **WHEN (Context/Regime):** Investigating a corrupt Redis 6.0.9 RDB file where `redis-check-rdb` reports `--- RDB ERROR DETECTED ---` followed immediately by a tool crash.
- **WHY IT BREAKS:** `redis-check-rdb` terminates abruptly at the offending object offset without exposing the structural key-serialization defect; independent RDB parsing is needed to identify duplicate blank-serialized keys.
- **PROOF:** In redis/redis#8124, `redis-check-rdb` crashed at offset 2382879483 (`read-object-value`, `type 13 (hash-ziplist)`), and external RDB parsing tools were required to discover that multiple keys had been saved as blanks causing duplicate keys. ([source](https://github.com/redis/redis/issues/8124))

### `DB-065` — rdb_serialization_corruption
- **DON'T:** Do NOT assume Redis 6.0.9 RDB serialization preserves non-blank unique keys for `hash-ziplist` objects or degrades safely when blank-key collisions occur.
- **WHEN (Context/Regime):** Generating or restoring RDB snapshots containing `type 13 (hash-ziplist)` keys on Redis 6.0.9 cluster replicas (~10.47M keys, 42,807 expires).
- **WHY IT BREAKS:** Multiple keys are intermittently written as blanks during RDB creation, producing duplicate keys in the RDB file; reading the corrupted stream during `read-object-value` causes a fatal crash in both `redis-check-rdb` and `redis-server`.
- **PROOF:** In redis/redis#8124, RDB parsing tools established that Redis 6.0.9 intermittently saved multiple keys as blank strings—creating duplicate keys—which crashed `redis-check-rdb` at offset 2382879483 while reading key `'artist:33654978'` (`type 13 (hash-ziplist)`). ([source](https://github.com/redis/redis/issues/8124))

### `DB-066` — relational_integrity_constraints
- **DON'T:** NEVER reference non-candidate-key attributes in a foreign key or insert child foreign-key values absent from the parent relation.
- **WHEN (Context/Regime):** When defining or populating a foreign key in relation R referencing relation S.
- **WHY IT BREAKS:** Relational foreign keys enforce an inclusion dependency requiring both that referenced attributes in S are a candidate key and that every referencing tuple in R exists in S; violating either breaks referential integrity.
- **PROOF:** Relational foreign key inclusion dependency constraint (e.g., TEAM.MEMBER_NAME referencing candidate key PERSON.PERSON_NAME in PERSON). ([source](https://en.wikipedia.org/wiki/Foreign_key))

### `DB-067` — sandbox_crash_consistency
- **DON'T:** Do not persist sandbox filesystem deltas independently from process-state references during MicroVM checkpointing.
- **WHEN (Context/Regime):** Checkpointing and rolling back coupled process and filesystem state inside stateful KVM MicroVM sandboxes.
- **WHY IT BREAKS:** Writing filesystem deltas separately from process-state references breaks coupled-state atomicity across boundaries, causing state divergence upon abrupt termination (e.g., SIGKILL) or rollback.
- **PROOF:** arXiv:2612.33321v1 ("AgentFS: Rethinking MicroVM Sandbox Filesystems for Stateful AI Agents") seals a 4 KiB copy-on-write journal with single-barrier and per-shard group-committed durability alongside process-state references, achieving 1.3-73x faster durable snapshots and 1,200/1,200 SIGKILL crash consistency. ([source](http://arxiv.org/abs/2612.33321v1))

### `DB-068` — schema_normalization
- **DON'T:** DO NOT apply denormalization directly to an unnormalized data model expecting controlled read-performance gains.
- **WHEN (Context/Regime):** When attempting to optimize relational read performance via redundant copies or data grouping before normalizing the schema.
- **WHY IT BREAKS:** Denormalization relies on a previously normalized foundation where dependencies are governed by integrity constraints; applying redundancy to an unnormalized model fails to realize the intended benefits of controlled denormalization.
- **PROOF:** Denormalization precondition relative to Edgar F. Codd's normalization: denormalization benefits are only fully realized on an otherwise normalized schema. ([source](https://en.wikipedia.org/wiki/Denormalization))

### `DB-069` — schema_normalization
- **DON'T:** DO NOT denormalize a normalized relational database on write-dominated workloads.
- **WHEN (Context/Regime):** When considering redundant data copies or pre-grouping on relational tables not dominated by very large read volumes.
- **WHY IT BREAKS:** Denormalization boosts read throughput by duplicating data across structures, which forces extra updates across redundant copies and directly degrades write performance.
- **PROOF:** Relational denormalization write penalty: adding redundant copies or grouping data improves read performance at the expense of write performance. ([source](https://en.wikipedia.org/wiki/Denormalization))

### `DB-070` — self_improving_storage_systems
- **DON'T:** Do not let self-improving coding agents iteratively modify storage system code without per-round compile-time and run-time crash-consistency enforcement.
- **WHEN (Context/Regime):** When coding agents edit storage or file-system client logic across multiple iterative improvement rounds.
- **WHY IT BREAKS:** Any implicit crash-consistency bug missed by tests in an early editing round remains embedded in the codebase and compounds as subsequent agent rounds build new features on top of broken write-path assumptions.
- **PROOF:** In "RESIST: Compiler-Assisted Crash-Consistency Enforcement for Self-Improving Storage Systems", rewriting 77 crash-violating programs authored by coding agents under RESIST caused 55 to be rejected at compile time and 22 at run time. ([source](http://arxiv.org/abs/2612.43961v1))

### `DB-071` — storage_engines_lsm_tree
- **DON'T:** DO NOT flush LSM-tree in-memory (C0) updates to disk (C1) as separate random-access writes.
- **WHEN (Context/Regime):** High-insert-volume LSM-tree engines when C0 exceeds its size threshold and must migrate entries to disk-resident C1.
- **WHY IT BREAKS:** Emitting individual random-access disk writes forfeits sequential batch merging, reintroducing high HDD seek times and elevated SSD write latency.
- **PROOF:** Patrick O'Neil's two-level LSM-tree rolling-batch merge-sort architecture (C0 in memory merged sequentially into C1 on disk). ([source](https://en.wikipedia.org/wiki/Log-structured_merge-tree))

### `DB-072` — storage_engines_lsm_tree
- **DON'T:** NEVER terminate an LSM-tree key query after checking only Level 0 or a single on-disk sorted run.
- **WHEN (Context/Regime):** Point lookups in multi-level or Stepped-Merge LSM trees where disk data is partitioned into multiple sorted runs.
- **WHY IT BREAKS:** Because a given key can appear in several distinct on-disk runs across levels, stopping after Level 0 or a single run misses existing entries residing in other sorted runs.
- **PROOF:** Multi-level and Stepped-Merge LSM-tree lookup invariant (keys may appear across several runs, requiring search across Level 0 and each sorted run). ([source](https://en.wikipedia.org/wiki/Log-structured_merge-tree))

### `DB-073` — storage_indexing_btrees
- **DON'T:** DO NOT use a two-child binary search tree for disk-backed database or file-system indexes.
- **WHEN (Context/Regime):** Trees stored in secondary storage (e.g., disk drives) with high access latency and large block sizes.
- **WHY IT BREAKS:** Restricting nodes to two children increases tree height and scatters entries across many separate blocks, forcing repeated high-latency disk block fetches per search, insertion, or deletion.
- **PROOF:** B-tree secondary-storage design principle (increasing node fanout above two children reduces tree height and packs data into fewer large disk blocks). ([source](https://en.wikipedia.org/wiki/B-tree))

### `DB-074` — storage_indexing_btrees
- **DON'T:** DO NOT ignore node fanout and block packing when deploying search trees purely in main memory.
- **WHEN (Context/Regime):** In-memory index trees executing on modern CPUs that rely heavily on hardware CPU caches.
- **WHY IT BREAKS:** Low-fanout binary trees increase tree height and scatter nodes across memory, triggering CPU cache misses whose subsequent main-memory reads cost significant time compared to cache hits.
- **PROOF:** CPU cache-hierarchy latency behavior on in-memory B-trees vs. two-child binary search trees. ([source](https://en.wikipedia.org/wiki/B-tree))

### `DB-075` — storage_media_integrity
- **DON'T:** NEVER assume idle, unaccessed data on storage devices remains free from corruption over time.
- **WHEN (Context/Regime):** When storing cold or infrequently accessed data long-term on physical storage devices.
- **WHY IT BREAKS:** Non-critical failures in storage hardware accumulate gradually regardless of read/write activity, causing silent bit rot and declining data quality even when the data is never utilized.
- **PROOF:** Data degradation (bit rot / data decay / digital decay) across storage media affecting unutilized data. ([source](https://en.wikipedia.org/wiki/Data_degradation))

### `DB-076` — storage_trusted_interface_enforcement
- **DON'T:** Do not permit untrusted storage logic to execute writes or signal completion without unforgeable typed evidence verified by both the host interface and trusted storage library.
- **WHEN (Context/Regime):** When enforcing crash-consistency rules across modular or agent-modifiable storage clients sitting between an upper host interface and a lower storage library.
- **WHY IT BREAKS:** Without unforgeable evidence from typed, state-checked storage library calls required by both upper and lower boundaries, untrusted client code can bypass ordering constraints or spoof completion to upper callers while leaving on-disk state inconsistent.
- **PROOF:** In RESIST ("RESIST: Compiler-Assisted Crash-Consistency Enforcement for Self-Improving Storage Systems"), isolating agent-modified client code between a trusted host and storage library requiring unforgeable typed call evidence enabled ResistFS to grow from 1.7K to 10.8K lines across 17 file-system feature sets and recover cleanly from 42.5 million crash states. ([source](http://arxiv.org/abs/2612.43961v1))

### `DB-077` — timekeeping_leap_seconds
- **DON'T:** NEVER assume UTC advances monotonically without discontinuities or equals International Atomic Time (TAI) in systems requiring continuous timestamping.
- **WHEN (Context/Regime):** Computational, networking, or satellite systems relying on UTC for continuous, precise timestamp ordering.
- **WHY IT BREAKS:** Because UTC receives positive leap-second adjustments to stay within ±0.9 s of solar time (UT1) and different systems implement those adjustments non-uniformly, timestamp discontinuities trigger anomalies across distributed clocks and networks.
- **PROOF:** IERS leap-second record (27 positive leap seconds added 1972-2016, leaving UTC 37 seconds behind TAI) causing anomalies in computational, networking, and satellite systems. ([source](https://en.wikipedia.org/wiki/Leap_second))

### `DB-078` — timekeeping_leap_seconds
- **DON'T:** DO NOT hardcode a fixed schedule or long-horizon forecast for UTC-UT1 leap-second insertions or thresholds.
- **WHEN (Context/Regime):** Long-lived timekeeping, scheduling, or satellite software projecting UTC-UT1 offsets beyond a six-month window.
- **WHY IT BREAKS:** Earth's rotation varies unpredictably with climatic and geological events—limiting IERS advance notice to roughly six months—and standards themselves shift, such as the CGPM vote increasing maximum DUT1 from 0.9 s to 3600 s effective May 2027.
- **PROOF:** IERS irregular leap-second cadence (announced ~6 months ahead due to climatic/geological rotation changes) and CGPM's 15 October 2026 vote raising DUT1 to 3600 s effective 20 May 2027. ([source](https://en.wikipedia.org/wiki/Leap_second))

### `DB-079` — transaction_atomicity
- **DON'T:** NEVER commit partial modifications from an ACID transaction after an error occurs in any step.
- **WHEN (Context/Regime):** During multi-step state mutations (such as debiting one bank account and crediting another) in an ACID transaction.
- **WHY IT BREAKS:** ACID prioritizes consistency over availability; persisting earlier steps when a subsequent step fails leaves logically linked mutations half-applied and corrupts data validity.
- **PROOF:** ACID model (Jim Gray; Andreas Reuter & Theo Härder, 1983; IBM IMS, 1973): whole fund-transfer transaction fails if an error occurs in any step. ([source](https://en.wikipedia.org/wiki/ACID))

### `DB-080` — transaction_isolation_acid
- **DON'T:** DO NOT lower database transaction isolation levels for higher concurrency without mitigating dirty reads and lost updates.
- **WHEN (Context/Regime):** Multi-user transactional workloads relaxing isolation levels to allow broader concurrent access to shared data.
- **WHY IT BREAKS:** Lowering isolation exposes intermediate or overlapping transaction modifications across concurrent users, directly introducing concurrency anomalies such as dirty reads and lost updates that break transaction integrity.
- **PROOF:** ACID transaction isolation trade-off in multi-user relational database systems. ([source](https://en.wikipedia.org/wiki/Isolation_%28database_systems%29))

### `DB-081` — transaction_isolation_acid
- **DON'T:** DO NOT raise database transaction isolation uniformly on contended workloads without provisioning for blocking amplification and higher system resource consumption.
- **WHEN (Context/Regime):** High-concurrency transactional databases raising isolation levels to suppress concurrency anomalies.
- **WHY IT BREAKS:** Higher isolation consumes more system resources and increases the probability that one transaction blocks another, degrading concurrent access throughput under contention.
- **PROOF:** ACID isolation resource-and-blocking boundary where higher isolation increases resource demand and inter-transaction blocking. ([source](https://en.wikipedia.org/wiki/Isolation_%28database_systems%29))

### `DB-082` — wal_crash_recovery
- **DON'T:** NEVER write modified data pages to the database before flushing their write-ahead log (WAL) records to stable storage.
- **WHEN (Context/Regime):** During any database update relying on write-ahead logging for ACID atomicity and durability.
- **WHY IT BREAKS:** Crash and transaction recovery depend on the append-only auxiliary log already residing on stable storage; if database files are altered prior to durable log writes, a crash before log flush leaves unrecoverable partial or lost updates.
- **PROOF:** Write-ahead logging (WAL) ordering invariant: changes are first recorded in an append-only disk-resident log on stable storage before database writes. ([source](https://en.wikipedia.org/wiki/Write-ahead_logging))

### `DB-083` — wire_protocol_compatibility
- **DON'T:** Do NOT abruptly remove or replace the `slave` token in Redis `INFO` and `ROLE` command replies on a backward-compatible release (`Redis 5 RC`).
- **WHEN (Context/Regime):** Migrating `master-slave` replication terminology in a stateful database whose operational commands expose role labels in wire-protocol replies.
- **WHY IT BREAKS:** Existing clients, cluster tools, and monitoring parsers match on the literal `slave` protocol token returned by `INFO` and `ROLE`; altering those reply strings breaks wire-protocol backward compatibility.
- **PROOF:** Salvatore Sanfilippo (`antirez`) in redis/redis#5335 ("Changing Redis master-slave replication terms with something else") notes that commands such as `INFO` and `ROLE` emit protocol replies containing `slave` and that Redis 5 RC maintains backward compatibility. ([source](https://github.com/redis/redis/issues/5335))

## Tier A — Repeated Empirical Failure Modes & Postmortems (5)

### `DB-084` — consensus_cluster_sizing
- **DON'T:** Do not deploy an even number of nodes (such as 4 nodes) in a majority-quorum consensus cluster like etcd or ZooKeeper.
- **WHEN (Context/Regime):** Provisioning nodes for a Raft, Paxos, etcd, or ZooKeeper cluster where quorum requires floor(n / 2) + 1 votes.
- **WHY IT BREAKS:** Moving from 3 to 4 nodes raises the majority quorum from 2 to 3, which still tolerates only 1 node crash (4 - 3 = 1) while imposing higher replication write latency and extra node cost for zero additional fault tolerance.
- **PROOF:** "Distributed Locks, Quorum & Raft/Paxos Consensus | System Design #15" computes majority quorum floor(n/2)+1 for 3 nodes (quorum 2, 1 crash) vs 4 nodes (quorum 3, still 1 crash), explaining why production etcd and ZooKeeper clusters strictly use odd sizes (3, 5). ([source](https://www.youtube.com/watch?v=x92VOm5bhuw))

### `DB-085` — database_migration_rollback
- **DON'T:** Do not treat a pre-migration legacy database as a viable rollback target once post-migration production writes have landed on the new database without reverse replication.
- **WHEN (Context/Regime):** After cutting production traffic over to a new database when bidirectional or reverse replication back to the legacy database has not been configured.
- **WHY IT BREAKS:** As soon as new application writes hit the target database without reverse replication, the legacy database becomes stale and diverged, making fallback to the old system unacceptable to application teams if the new instance is lost or corrupted.
- **PROOF:** Speaker on the PGConf.EU 2026 panel "Postgres On-Call Confessions: Worst Practices 101" asked the application team if they could live with the old database's data after deleting the new instance and was rejected because post-migration writes had already arrived with no replication back to the old system. ([source](https://www.youtube.com/watch?v=ry2g6_aHpzw))

### `DB-086` — database_migrations_and_naming
- **DON'T:** Do not assign the same system or database name to both the old pre-migration instance and the new post-migration instance.
- **WHEN (Context/Regime):** When provisioning a replacement database alongside an existing database during a migration and subsequent cutover/decommission.
- **WHY IT BREAKS:** Identical names eliminate unambiguous visual and identifier separation between the retired and active environments, causing both the decommissioning engineer and IaC peer reviewers to mistake the live production system for the old one and delete production.
- **PROOF:** Speaker on the PGConf.EU 2026 panel "Postgres On-Call Confessions: Worst Practices 101" identified identical naming between old and new systems as a key contributor to deleting the wrong database during post-migration decommissioning ("Also, don't give the same names to the old system and the new. That also does not help."). ([source](https://www.youtube.com/watch?v=ry2g6_aHpzw))

### `DB-087` — postgresql_query_observability
- **DON'T:** Do not send SQL SELECT queries with tens of thousands of varying inline literal constants (e.g., 49,888 vs. 50,001 comma-separated values of mixed inferred types) when `pg_stat_statements` is active; pass a single array (`IN array`) instead.
- **WHEN (Context/Regime):** When running high-throughput PostgreSQL queries with tens of thousands of parameters (especially after avoiding bind variables in favor of constants) while `pg_stat_statements` is collecting.
- **WHY IT BREAKS:** Each distinct literal count and Postgres-inferred constant type (`int`, `real`, etc.) creates a separate entry in `pg_stat_statements`, rapidly filling its hash table and forcing frequent garbage collection; during garbage collection, everything freezes—including Patroni's 2-second heartbeat—causing unprovoked primary failovers.
- **PROOF:** Henrietta Dombrovskaya at PGConf.EU 2026 ("Postgres On-Call Confessions: Worst Practices 101") traced random trading-firm Patroni failovers to ~50,000-literal queries of varying lengths/types flooding `pg_stat_statements` and triggering freezing hash-table GC, noting `IN array` collapses it into one statement. ([source](https://www.youtube.com/watch?v=ry2g6_aHpzw))

### `DB-088` — postgresql_query_observability
- **DON'T:** Do not leave `pg_stat_statements` tracking enabled for all queries by default in production PostgreSQL clusters when you are not actively investigating an issue.
- **WHEN (Context/Regime):** When operating latency-sensitive production PostgreSQL clusters (such as trading systems) with HA failover timers.
- **WHY IT BREAKS:** Continuous collection lets high-cardinality or varying-parameter queries bloat the `pg_stat_statements` hash table and trigger synchronous garbage-collection freezes that stall production traffic and trip HA health checks; keep it installed with tracking set to `none` until needed.
- **PROOF:** Henrietta Dombrovskaya at PGConf.EU 2026 ("Postgres On-Call Confessions: Worst Practices 101") advises: "do not turn pg_stat_statements for everything by default... You can have it installed, but you set it to none if you do not want to collect everything all the time." ([source](https://www.youtube.com/watch?v=ry2g6_aHpzw))
