# Database Internals & Storage (`321` constraints)

> Write skew, RAID write hole, XID wraparound, fsync lies, Raft/Paxos & LSM  
> Pillar: [Computing, Math & Security](README.md) · [Root](../../README.md)

## Tier S — Hard Laws, Proofs, Filings, Recalls, Exploits & Precedents (206)

### `DB-002` — agentic_filesystem_crash_testing (`PRIMARY`)
- **DON'T:** Do not apply traditional file-system crash-consistency checkers blindly to LLM agent workloads without mapping system calls to agent runtime tool-call semantics.
- **WHEN:** When testing long-horizon coding or computer-use LLM agents that execute millions of file-system operations over persistent files.
- **WHY:** Unlike traditional storage software with fixed, hardened update protocols, LLM agents dynamically synthesize ad-hoc per-task write workflows at massive syscall scale; lacking runtime tool-call semantics prevents traditional checkers from pruning and prioritizing the resulting crash state space.
- **PROOF:** In "Promptly Crashed: Systematic Crash Consistency Testing for LLM Agents", PromptCrash traced both the file system and agent runtime layers to map syscalls to issuing tool calls across 767 tasks, uncovering 185 crash consistency bugs in Claude Code and Codex agents. ([source](http://arxiv.org/abs/2612.18011v1))

### `DB-003` — agentic_storage_durability (`PRIMARY`)
- **DON'T:** Do not assume durable snapshots protect persistent file-system state during long-horizon LLM agent workflows from power-loss or kernel-crash corruption.
- **WHEN:** When relying on periodic or durable storage snapshots as the crash-recovery boundary for long-horizon agentic file manipulation tasks.
- **WHY:** Because agent workflows issue millions of uncoordinated, dynamically synthesized file-system mutations between or across tool calls without storage-co-designed atomicity, a power outage or kernel crash leaves partially mutated tool-workflow state on disk that snapshots fail to make consistent.
- **PROOF:** Evaluating 767 tasks across four agent benchmarks in "Promptly Crashed: Systematic Crash Consistency Testing for LLM Agents" demonstrated 185 crash consistency bugs in Claude Code and Codex and showed that durable snapshots remain vulnerable to crashes. ([source](http://arxiv.org/abs/2612.18011v1))

### `DB-012` — cxl_storage_benchmarking (`PRIMARY`)
- **DON'T:** Do not assume userspace DRAM-buffered snapshotting (Snapshot) universally outperforms transactional PM libraries like PMDK across every CXL workload without workload-specific benchmarking.
- **WHEN:** Migrating a KV-store from PMDK transactions to userspace failure-atomic msync() (Snapshot) on CXL memory-semantic SSDs.
- **WHY:** Workload access and sync patterns on CXL memory-semantic SSDs can invert the performance ratio, allowing PMDK's explicit transaction path to run 1.2x faster than Snapshot on specific YCSB workloads.
- **PROOF:** arXiv:2310.16300v1 ("Snapshot: Fast, Userspace Crash Consistency for CXL and PM Using msync") reports that on an emulated CXL memory-semantic SSD running YCSB, Snapshot beats PMDK by up to 10.9x on all workloads except one YCSB workload where PMDK is 1.2x faster. ([source](http://arxiv.org/abs/2310.16300v1))

### `DB-014` — database_backup_and_recovery (`PRIMARY`)
- **DON'T:** Do not rely exclusively on Firebird's standard whole-database backup utility (gbak) when you need to recover individual corrupted tables.
- **WHEN:** Backing up Firebird databases that may suffer localized table corruption requiring selective table-level restoration.
- **WHY:** gbak performs monolithic whole-database backups rather than per-table dumps, preventing isolated backup and restoration of individual tables when a database becomes partially corrupted.
- **PROOF:** arXiv:cs/0702075v1 ("Firebird Database Backup by Serialized Database Table Dump") demonstrates that standard gbak lacks single-table backup and restore, motivating the kinterbasdb-based fb_dump/fb_load utility for recovering corrupted databases table by table. ([source](http://arxiv.org/abs/cs/0702075v1))

### `DB-015` — database_backup_and_recovery (`PRIMARY`)
- **DON'T:** Do not store Firebird recovery backups solely in gbak's compressed text format when resilience against backup-file damage is required.
- **WHEN:** Archiving Firebird database backups for disaster recovery where backup stream corruption resistance matters.
- **WHY:** Compressed text backups produced by gbak are structurally more fragile than uncompressed text-coded per-table serializations (such as marshal-coded dumps), reducing resilience during recovery.
- **PROOF:** arXiv:cs/0702075v1 ("Firebird Database Backup by Serialized Database Table Dump") shows that text-coded serialization via Python's marshal module in fb_dump/fb_load produces backups more resilient than gbak's compressed text output. ([source](http://arxiv.org/abs/cs/0702075v1))

### `DB-027` — distributed_database_testing (`PRIMARY`)
- **DON'T:** Do not rely on centralized DBMS test suites and query generators to validate Distributed DBMS (DDBMS) query engines and optimizers.
- **WHEN:** Testing production distributed database management systems for correctness and optimizer bugs.
- **WHY:** Centralized testing approaches ignore distribution-specific schemas, sharding/data-distribution strategies, and distributed execution plans, failing to exercise distributed optimizer paths where real DDBMS bugs reside.
- **PROOF:** arXiv:2609.18501v1 ("Distribution-Aware Distributed Database Testing (Extended Version)") shows that Distribution-Aware Testing (DAT) implemented in DistRanger uncovered 31 previously unknown bugs across four production DDBMSs—28 specifically in distributed query processing and optimization—outperforming existing testers. ([source](http://arxiv.org/abs/2609.18501v1))

### `DB-028` — distributed_database_testing (`PRIMARY`)
- **DON'T:** Do not generate mutated SQL queries for DDBMS fuzzing without distribution-strategy awareness and historical executability feedback.
- **WHEN:** Running automated query generation and mutation pipelines against distributed SQL databases.
- **WHY:** Query mutation disconnected from data distribution metadata and prior execution feedback suffers from low query executability and fails to trigger diverse distributed query execution behaviors.
- **PROOF:** arXiv:2609.18501v1 ("Distribution-Aware Distributed Database Testing (Extended Version)") demonstrates that combining diverse logical schemas with data distribution strategies and guiding mutation via historical feedback overcomes the low query executability of blind testers. ([source](http://arxiv.org/abs/2609.18501v1))

### `DB-029` — distributed_graph_eventual_consistency (`PRIMARY`)
- **DON'T:** Do not permit interfering concurrent updates across loosely cooperating partitions in an eventually-consistent graph database on the assumption that fault-free hardware and bug-free software prevent data corruption.
- **WHEN:** When operating a partitioned, distributed graph database under eventual consistency where loosely cooperating servers accept concurrent graph mutations.
- **WHY:** Even in the absence of hardware faults or implementation bugs, concurrent interfering mutations create local topological inconsistencies that propagate across connected edges and compound throughout the graph over normal production lifetimes.
- **PROOF:** In "Modeling Corruption in Eventually-Consistent Graph Databases", a high-fidelity model evaluated across two common graph topologies proved that when concurrent updates can interfere with each other, corruption occurs and spreads significantly through the graph within a production database's lifetime even with fault-free hardware and bug-free software. ([source](http://arxiv.org/abs/1904.04702v1))

### `DB-030` — distributed_locking_failover (`PRIMARY`)
- **DON'T:** Do not use a single Redis primary with SET IF NOT EXISTS and a TTL for mutual-exclusion locking when backup replication is asynchronous.
- **WHEN:** Enforcing distributed locks via a single Redis instance (SET NX + 10s TTL) backed by asynchronous replication.
- **WHY:** Because replication is asynchronous, if the Redis primary crashes immediately after granting Worker 1 the lock and before replicating it, the newly promoted backup lacks the lock record and grants the exact same lock to Worker 2.
- **PROOF:** "Distributed Locks, Quorum & Raft/Paxos Consensus | System Design #15" traces the single-Redis async failover failure mode where Worker 1 and Worker 2 simultaneously acquire the same lock after primary crash. ([source](https://www.youtube.com/watch?v=x92VOm5bhuw))

### `DB-031` — distributed_locking_redlock (`PRIMARY`)
- **DON'T:** Do not use Redlock (locking 3 of 5 independent Redis nodes) to protect money or enforce strict safety invariants; restrict Redis locks strictly to efficiency (avoiding duplicate work).
- **WHEN:** Protecting financial balances or correctness-critical state transitions where clients can experience GC pauses or host wall-clock jumps.
- **WHY:** Five independent Redis caches share no consensus log and cannot issue a global strictly monotonic fencing counter, so a wall-clock jump or a client pause (e.g., 15s) exceeding the lease (e.g., 10s) allows two clients to hold the lock and write concurrently.
- **PROOF:** Martin Kleppmann's analysis in Designing Data-Intensive Applications, presented in "Distributed Locks, Quorum & Raft/Paxos Consensus | System Design #15", demonstrates Redlock safety failure under wall-clock jumps and 15-second client pauses. ([source](https://www.youtube.com/watch?v=x92VOm5bhuw))

### `DB-032` — duckdb_extension_distribution_abi (`PRIMARY`)
- **DON'T:** Do not run `duckdb.query("install 'httpfs';")` expecting automatic extension download inside `python:3.11-slim` ARM64/aarch64 Docker containers on DuckDB 0.8.1.
- **WHEN:** Deploying Python DuckDB 0.8.1 inside an arm64/aarch64 Linux container (`python:3.11-slim`) that installs remote extensions such as `httpfs` at runtime.
- **WHY:** The Python DuckDB 0.8.1 wheel on Linux aarch64 resolves its platform target to `linux_arm64_gcc4`, but `extensions.duckdb.org/v0.8.1/` does not publish `linux_arm64_gcc4` extension binaries, causing extension installation to fail with an HTTP error.
- **PROOF:** GitHub issue duckdb/duckdb#8035 (reported by Michael Conrad Tadpol Tilstra, Exosite): running `pip install duckdb` and `duckdb.query("install 'httpfs';")` inside `python:3.11-slim` on Docker/macOS aarch64 failed with `HTTP Error: Failed to download extension "httpfs" at URL "http://extensions.duckdb.org/v0.8.1/linux_arm64_gcc4/httpfs.duckdb_extension.gz"`. ([source](https://github.com/duckdb/duckdb/issues/8035))

### `DB-033` — duckdb_extension_distribution_abi (`PRIMARY`)
- **DON'T:** Do not manually copy DuckDB `linux_arm64` extension binaries into `~/.duckdb/extensions/v0.8.1/linux_arm64_gcc4/` as a workaround when `linux_arm64_gcc4` downloads are missing.
- **WHEN:** Attempting to sideload DuckDB 0.8.1 `linux_arm64` extension artifacts into a Python runtime expecting the `linux_arm64_gcc4` ABI target.
- **WHY:** The `linux_arm64` extension build targets a different toolchain/ABI than the `linux_arm64_gcc4` DuckDB Python binary, so DuckDB refuses to load the manually placed extension file.
- **PROOF:** GitHub issue duckdb/duckdb#8035 (reported by Michael Conrad Tadpol Tilstra, Exosite): manually fetching extensions from `linux_arm64` and placing them in `~/.duckdb/extensions/v0.8.1/linux_arm64_gcc4/` still failed to load in Python DuckDB 0.8.1. ([source](https://github.com/duckdb/duckdb/issues/8035))

### `DB-034` — duckdb_memory_management_window_execution (`PRIMARY`)
- **DON'T:** Do not assume setting `memory_limit` below 50% of host RAM (`200GB` on 500GB), configuring `temp_directory` for disk spilling, and capping `threads` to 16 prevents DuckDB OOM errors on `QUALIFY` + partitioned `row_number()` + `ORDER BY` queries.
- **WHEN:** Executing DuckDB queries combining partitioned window functions (`row_number() OVER (PARTITION BY ... ORDER BY ...)`), `QUALIFY`, and a final `ORDER BY` on high-memory multi-core Linux VMs, even with `temp_directory` enabled and `threads` reduced per `duckdb/duckdb#8135`.
- **WHY:** Reducing thread count (which mitigated prior queries in `duckdb/duckdb#8135`), capping `memory_limit` under half of system RAM, and enabling `temp_directory` fail to stop non-deterministic block allocation failures (`13230080 bytes`) during window/sort execution, aborting the query despite 300GB of free host memory.
- **PROOF:** GitHub issue duckdb/duckdb#9880: on GCP `n2-highmem-64` (64 CPU, 500GB RAM plus swap), running `CREATE TABLE tbl_out AS SELECT A, B, C, row_number() OVER (PARTITION BY A, B ORDER BY C DESC) AS D FROM tbl_in QUALIFY row_number() OVER (PARTITION BY A, B ORDER BY C DESC) <= 5 ORDER BY A, B, D ASC;` with `SET threads TO 16`, `SET memory_limit = '200GB'`, and `SET temp_directory='tmp'` still randomly threw `Out of Memory Error: Failed to allocate block of 13230080 bytes` while 300GB of RAM remained free. ([source](https://github.com/duckdb/duckdb/issues/9880))

### `DB-035` — duckdb_memory_management_window_execution (`PRIMARY`)
- **DON'T:** Do not treat successful execution of a partitioned `row_number()` + `QUALIFY` + `ORDER BY` DuckDB query on a smaller workstation (10-CPU, 64GB macOS M1 Max) as proof it will not OOM when scaled to a 64-CPU, 500GB Linux cloud VM.
- **WHEN:** Promoting a cardinality-tested DuckDB window/sort workload from an Apple Silicon workstation (10 CPUs, 64GB RAM) to a high-vCPU cloud instance (`n2-highmem-64`, `threads=16`).
- **WHY:** Higher configured/available thread concurrency (`16` vs `10` CPUs) and Linux server execution trigger non-deterministic block allocation OOMs in DuckDB at identical data cardinality even when total RAM is ~8x larger (500GB vs 64GB).
- **PROOF:** GitHub issue duckdb/duckdb#9880: the exact `row_number()` + `QUALIFY` + `ORDER BY` query succeeded on OSX M1 Max (10 CPUs, 64GB RAM) but randomly failed with `Out of Memory Error: Failed to allocate block of XXXX bytes` on GCP `n2-highmem-64` (64 CPUs, 500GB RAM, `threads=16`, `memory_limit='200GB'`) even on synthetic Parquet data matching the original cardinality. ([source](https://github.com/duckdb/duckdb/issues/9880))

### `DB-036` — duckdb_parquet_compression_fsst (`PRIMARY`)
- **DON'T:** Do not run bulk `CREATE TABLE ... AS SELECT ... FROM read_parquet('.../*.snappy.parquet')` over Spark (Scala)-generated Snappy Parquet files in DuckDB 0.6.1–0.6.2dev without verifying FSST string compression compatibility.
- **WHEN:** Materializing DuckDB tables from Spark (Scala)-produced `.snappy.parquet` file globs (~80MB per file) in DuckDB 0.6.1 / 0.6.2dev447.
- **WHY:** During table creation, DuckDB attempts to compress ingested string columns using FSST, hits an internal size-calculation mismatch on the Spark-originated string payloads, and aborts the entire CTAS load with `InternalException`.
- **PROOF:** GitHub issue duckdb/duckdb#5675 (reported by Rik Nauta, LMU AB): executing `CREATE TABLE xxx AS SELECT tbl.*, '12345' AS dedup_group FROM read_parquet('path/glob/*.snappy.parquet') AS tbl;` over ~80MB Spark (Scala) Snappy Parquet files on DuckDB 0.6.1 and 0.6.2dev447 (Python, macOS) aborted after dozens of seconds with `InternalException: INTERNAL Error: FSST string compression failed due to incorrect size calculation`. ([source](https://github.com/duckdb/duckdb/issues/5675))

### `DB-037` — etcd_linearizability_process_pause (`PRIMARY`)
- **DON'T:** Do not assume an etcd member experiencing a process pause will stop serving client reads and writes or preserve linearizability while its revision is stalled.
- **WHEN:** Operating etcd clusters subject to VM/container/scheduler process pauses while clients issue read and write requests.
- **WHY:** A paused member whose store revision fails to advance does not automatically fence itself from accepting reads and writes, allowing it to serve stale state and break linearizability guarantees.
- **PROOF:** GitHub issue etcd-io/etcd#20418 (Antithesis fault-injection report): when an etcd member's process paused and its revision stopped progressing for a long period, it still accepted reads and writes, producing stale reads and linearizability violations. ([source](https://github.com/etcd-io/etcd/issues/20418))

### `DB-038` — etcd_raft_consistency_reads (`PRIMARY`)
- **DON'T:** Do not use `--consistency="s"` (serializable reads) in `etcdctl` / etcd v3.3.11 for workflows requiring consistent or read-after-write results.
- **WHEN:** Querying an etcd v3.3.11 cluster using serializable read consistency (`--consistency="s"`) when cluster members are at unequal revisions.
- **WHY:** Serializable reads bypass Raft quorum linearizability and read directly from whichever member handles the request; if a member lags behind (`revision: 10495` vs `36802`), queries return old `create_revision` data or disagree across consecutive requests.
- **PROOF:** GitHub issue etcd-io/etcd#13503: running `ETCDCTL_API=3 etcdctl get /test --write-out json --consistency="s"` returned empty on `member_id: 7511149175418186860` (`revision: 36793`) and `member_id: 12240595110633392601` (`revision: 36802`), while `member_id: 14491470182485552592` (`revision: 10495`) returned a superseded value (`create_revision: 6830`, `mod_revision: 6830`). ([source](https://github.com/etcd-io/etcd/issues/13503))

### `DB-039` — etcd_raft_consistency_reads (`PRIMARY`)
- **DON'T:** Do not assume consecutive `etcdctl get` calls immediately after `etcdctl put` returning `OK` will deterministically return the written key in etcd v3.3.11 when a member's revision lags behind the cluster.
- **WHEN:** Executing immediate read-after-write `etcdctl get` or `get --prefix=true` queries against an etcd v3.3.11 cluster where one member trails in revision.
- **WHY:** Requests routed across members with diverged revisions (`10511` vs `36818`) observe non-monotonic store states, causing `get` to flip randomly between missing keys, stale values, and current writes.
- **PROOF:** GitHub issue etcd-io/etcd#13503: immediately after `etcdctl put /test thisistestvalue` returned `OK`, sequential `etcdctl get /test` invocations returned empty twice and then `thisistestvalue` twice, and `etcdctl get /test1 --prefix=true` alternated between `revision: 36818` and `revision: 10511`. ([source](https://github.com/etcd-io/etcd/issues/13503))

### `DB-040` — etcd_raft_consistency_reads (`PRIMARY`)
- **DON'T:** Do not treat identical `raft_term` values across etcd v3.3.11 cluster members as evidence that their key-value store revisions have converged.
- **WHEN:** Inspecting etcd v3.3.11 cluster health or diagnosing read inconsistencies by checking `raft_term` equality across members.
- **WHY:** A member can participate in the current `raft_term` (`16`) while its applied store `revision` remains over 26,000 revisions behind its peers (`10511` vs `36818`), silently serving stale/missing data if queried.
- **PROOF:** GitHub issue etcd-io/etcd#13503: JSON read headers showed all three cluster members sharing `raft_term: 16`, yet `member_id: 14491470182485552592` sat at `revision: 10495`–`10511` while the other two members (`7511149175418186860` and `12240595110633392601`) were at `revision: 36793`–`36818`. ([source](https://github.com/etcd-io/etcd/issues/13503))

### `DB-041` — etcd_storage_write_latency (`PRIMARY`)
- **DON'T:** Do not extrapolate etcd storage `put` latency SLAs linearly from small key-count benchmarks (e.g., 1,000 keys).
- **WHEN:** Capacity planning or latency benchmarking etcd storage `put` operations across increasing write batch sizes (1,000 vs 10,000 keys).
- **WHY:** While minimum write latency stays nearly constant (`1.545µs` vs `1.719µs`), increasing the key count 10x from 1,000 to 10,000 causes ~69x higher total write time, ~6.9x higher average latency, and a ~7,800x tail-latency spike to `142.16ms`.
- **PROOF:** GitHub issue etcd-io/etcd#4111 (referencing `coreos/etcd#4070` and confirmed by `@xiang90`): running `./benchmark storage put --total 1000` yielded `total: 2.686489ms`, `average: 2.686µs`, `maximum: 18.209µs`, whereas scaling 10x to `--total 10000` degraded to `total: 184.821125ms`, `average: 18.482µs`, and `maximum: 142.160798ms` (>100ms). ([source](https://github.com/etcd-io/etcd/issues/4111))

### `DB-042` — fencing_tokens_storage_safety (`PRIMARY`)
- **DON'T:** Do not rely on lock lease/TTL expiration alone without issuing strictly increasing fencing tokens from a consensus core and validating them at the storage layer.
- **WHEN:** Using consensus-backed distributed locks (such as etcd or ZooKeeper) where a lock holder can freeze in a GC pause or network stall longer than the lease TTL.
- **WHY:** Without storage-side monotonicity checks (rejecting any write whose token is less than max_seen_token), a zombie client waking from a pause after lease expiry will silently overwrite newer writes committed by the subsequent lock holder.
- **PROOF:** "Distributed Locks, Quorum & Raft/Paxos Consensus | System Design #15" illustrates Client 1 acquiring token 33, pausing 15s past a 10s lease, Client 2 writing with token 34, and the database rejecting zombie Client 1's stale token 33 because 33 < 34. ([source](https://www.youtube.com/watch?v=x92VOm5bhuw))

### `DB-043` — filesystem_crash_consistency (`PRIMARY`)
- **DON'T:** Do not express crash-consistency invariants implicitly inside write paths or rely on standard functional test suites to catch storage crash-consistency regressions.
- **WHEN:** When building or maintaining file systems and storage engines that defer and batch writes for performance.
- **WHY:** Write deferral and batching preserve normal crash-free execution while silently breaking crash-time ordering invariants, leaving defects invisible to standard functional tests for years.
- **PROOF:** "RESIST: Compiler-Assisted Crash-Consistency Enforcement for Self-Improving Storage Systems" reports that across four Linux file systems, 87 crash-consistency bugs took a median of 4.0 years to fix and standard tests caught only 8 of them. ([source](http://arxiv.org/abs/2612.43961v1))

### `DB-044` — filesystem_write_ordering_durability (`PRIMARY`)
- **DON'T:** Do not enforce storage crash consistency by forcing synchronous durability on every write instead of enforcing write ordering with asynchronous durability.
- **WHEN:** When designing crash-consistent POSIX file systems targeting fsync-bound SSD workloads where write batching and deferral are needed for throughput.
- **WHY:** Conflating crash-consistency ordering with synchronous durability eliminates write batching and deferral opportunities, incurring severe fsync-bound latency penalties without adding ordering safety beyond explicit order enforcement.
- **PROOF:** ResistFS in "RESIST: Compiler-Assisted Crash-Consistency Enforcement for Self-Improving Storage Systems" enforces write ordering while letting writes become durable asynchronously, running 1.06-2.49x faster than ext4 through FUSE on fsync-bound SSD workloads and 1.6-17.5x faster than formally verified DFSCQ. ([source](http://arxiv.org/abs/2612.43961v1))

### `DB-047` — graph_database_differential_testing (`PRIMARY`)
- **DON'T:** Do not rely exclusively on single-engine validation or manually authored, dialect-specific query suites to verify result correctness in graph database engines.
- **WHEN:** When testing graph database engines supporting Cypher or Gremlin for silent query-evaluation inaccuracies across domains like knowledge graphs, bioinformatics, or recommenders.
- **WHY:** Hand-crafted, language-specific test suites require extensive prior query-language expertise and cover too narrow a semantic space to expose subtle engine-level miscomputations, allowing silent wrong-result bugs to survive into latest production releases without cross-engine differential oracles.
- **PROOF:** In "Effective Bug Detection in Graph Database Engines: An LLM-based Approach", DGDB used ChatGPT to generate ~4,000 Gremlin and ~4,000 Cypher queries and applied differential testing, uncovering 10 silent wrong-result bugs in the latest releases of Neo4j (2), AgensGraph (5), and JanusGraph (3). ([source](http://arxiv.org/abs/2402.00292v1))

### `DB-052` — nvm_crash_consistency_testing (`PRIMARY`)
- **DON'T:** Do not rely on exhaustive crash-state enumeration or manual source-code annotations to detect crash-consistency bugs in Non-Volatile Memory (NVM) programs.
- **WHEN:** When testing persistent data structures, servers, or PMDK applications accessing NVM behind volatile CPU caches.
- **WHY:** Volatile cache reordering creates a combinatorial explosion of possible crash-time memory states that breaks exhaustive exploration, while manual source-code annotations fail to scale and miss unannotated persistence invariants.
- **PROOF:** In "WITCHER : Detecting Crash Consistency Bugs in Non-volatile Memory Programs", inferring likely invariants from source code and NVM access traces eliminated manual annotations and test-space explosion while uncovering 37 confirmed crash consistency bugs (32 new) across 10 persistent data structures, 2 servers, and 5 Intel PMDK examples. ([source](http://arxiv.org/abs/2012.06086v1))

### `DB-053` — nvm_crash_consistency_testing (`PRIMARY`)
- **DON'T:** Do not classify raw likely-invariant violations in NVM crash traces as confirmed crash-consistency bugs without output equivalence checking.
- **WHEN:** When using automated invariant inference over source code and NVM access traces to synthesize simulated crash images.
- **WHY:** A simulated crash image that violates an inferred likely invariant may still produce identical observable program behavior upon recovery, causing unvalidated invariant checkers to emit false positives unless checked against non-crashing outputs.
- **PROOF:** WITCHER ("WITCHER : Detecting Crash Consistency Bugs in Non-volatile Memory Programs") validates every candidate invariant-violating crash image via output equivalence checking against crash-free execution, achieving zero false positives across 37 confirmed bugs. ([source](http://arxiv.org/abs/2012.06086v1))

### `DB-054` — paxos_consensus_livelock (`PRIMARY`)
- **DON'T:** Do not run multiple uncoordinated proposers on classic two-phase single-decree Paxos without electing a single stable leader (Multi-Paxos).
- **WHEN:** Two or more Paxos proposers contend concurrently using prepare/promise and accept/accepted phases on the same decision slot.
- **WHY:** Proposer 1 wins a prepare(1) promise, Proposer 2 preempts acceptors with a higher prepare(2) before Proposer 1's accept completes, and Proposer 1 retries with prepare(3)—causing an infinite preemption livelock that never reaches consensus.
- **PROOF:** Leslie Lamport's classic Paxos paper livelock scenario demonstrated in "Distributed Locks, Quorum & Raft/Paxos Consensus | System Design #15", noting Google Chubby and Spanner eliminate it via Multi-Paxos with a stable leader. ([source](https://www.youtube.com/watch?v=x92VOm5bhuw))

### `DB-055` — persistent_memory_crash_consistency (`PRIMARY`)
- **DON'T:** Do not rely on standard POSIX msync() calls to provide crash consistency for byte-addressable persistent memory or CXL memory-semantic SSD storage.
- **WHEN:** Persisting updates to KV-stores or applications backed by persistent memory (e.g., Intel Optane) or CXL memory-semantic SSDs.
- **WHY:** Standard POSIX msync() does not track updates atomically or guarantee all-or-nothing durability across modified regions, leaving backing storage in an inconsistent state if a crash occurs mid-flush.
- **PROOF:** arXiv:2310.16300v1 ("Snapshot: Fast, Userspace Crash Consistency for CXL and PM Using msync") contrasts conventional POSIX msync()—noting it is non-crash-consistent—against Snapshot's failure-atomic userspace tracking on Intel Optane and emulated CXL memory-semantic SSDs. ([source](http://arxiv.org/abs/2310.16300v1))

### `DB-056` — persistent_memory_crash_consistency (`PRIMARY`)
- **DON'T:** Do not implement failure-atomic msync() (FAMS) using kernel page-level dirty tracking and direct in-place persistent-memory writes under write-heavy KV workloads.
- **WHEN:** Designing FAMS-based crash consistency for KV-stores or Kyoto Cabinet commits on Intel Optane PM or CXL memory-semantic SSDs.
- **WHY:** Conventional FAMS incurs heavy msync() syscall overhead and severe write amplification from coarse page-level dirty data tracking, whereas DRAM buffering with fine-grained userspace tracking avoids flushing unmodified bytes within dirty pages.
- **PROOF:** arXiv:2310.16300v1 ("Snapshot: Fast, Userspace Crash Consistency for CXL and PM Using msync") shows that moving dirty tracking to compiler-annotated userspace updates over a DRAM working copy eliminates msync() overhead and page-level write amplification, beating Kyoto Cabinet's built-in msync() commits by up to 8.0x and PMDK by at least 1.2x on Intel Optane and up to 10.9x on CXL SSDs. ([source](http://arxiv.org/abs/2310.16300v1))

### `DB-059` — raft_leader_election (`PRIMARY`)
- **DON'T:** Do not configure Raft consensus nodes with a fixed, identical election timeout (e.g., 200 ms on every node).
- **WHEN:** Setting election timeout parameters across nodes in a Raft cluster.
- **WHY:** Deterministic identical timers cause multiple nodes to become candidates simultaneously, split votes evenly (e.g., 2-to-2), fail to reach majority quorum, and loop indefinitely without electing a leader.
- **PROOF:** "Distributed Locks, Quorum & Raft/Paxos Consensus | System Design #15" contrasts a fixed 200 ms timer causing endless 2-to-2 split votes against randomized 150-300 ms election timeouts (with 1 ms RTT and 50 ms heartbeats) where one node wakes at 162 ms and wins 3 of 5 votes. ([source](https://www.youtube.com/watch?v=x92VOm5bhuw))

### `DB-060` — raft_linearizable_reads (`PRIMARY`)
- **DON'T:** Do not serve linearizable reads from a Raft leader from local state alone without first executing a read-index heartbeat quorum check.
- **WHEN:** Handling linearizable read requests on a Raft leader that could be isolated behind a network partition.
- **WHY:** An isolated leader from a stale term (e.g., term 3) may be unaware that the majority partition already elected a newer-term leader (term 4) and committed newer writes, causing local reads without a quorum heartbeat check to return stale data.
- **PROOF:** "Distributed Locks, Quorum & Raft/Paxos Consensus | System Design #15" specifies that on a linearizable read, the Raft leader first runs a read-index heartbeat quorum check before returning lock ownership. ([source](https://www.youtube.com/watch?v=x92VOm5bhuw))

### `DB-061` — raft_log_replication (`PRIMARY`)
- **DON'T:** Do not expose Raft write-ahead log entries to readers before those entries advance past the majority-replicated high-watermark commit index.
- **WHEN:** Serving reads or state transitions from a Raft WAL while entries are still awaiting majority acknowledgment.
- **WHY:** Uncommitted entries have not been copied to a majority quorum and can be safely truncated and discarded if a partitioned leader steps down to a higher-term leader, leaking rolled-back state if read prematurely.
- **PROOF:** "Distributed Locks, Quorum & Raft/Paxos Consensus | System Design #15" details Raft's high-watermark commit index hiding uncommitted writes and traces an isolated term 3 leader's uncommitted index 35 entry being truncated after term 4 followers reject it. ([source](https://www.youtube.com/watch?v=x92VOm5bhuw))

### `DB-062` — raft_safety_invariants (`PRIMARY`)
- **DON'T:** Do not implement Raft election or replication without enforcing generation-term rejection and denying votes to candidates missing committed entries.
- **WHEN:** Implementing leader election voting and AppendEntries validation in a Raft consensus engine.
- **WHY:** If followers accept stale-term leaders or voters elect candidates lacking entries already replicated to a majority, a returning partitioned leader can overwrite committed history and violate linearizability.
- **PROOF:** "Distributed Locks, Quorum & Raft/Paxos Consensus | System Design #15" highlights Raft's two safety rules—followers rejecting term 3 < term 4 replication (forcing step-down and truncation) and voters rejecting candidates missing committed entries—so committed entries past the high watermark can never be overridden. ([source](https://www.youtube.com/watch?v=x92VOm5bhuw))

### `DB-063` — rdb_backup_verification (`PRIMARY`)
- **DON'T:** Do NOT treat a completed `bgsave` on a Redis 6.0.9 cluster replica as a valid backup or upload it to S3 as trusted recovery media without running `redis-check-rdb` validation.
- **WHEN:** Automating periodic `bgsave` snapshots from Redis 6.0.9 cluster replicas to object storage (such as S3) after waiting for `bgsave` completion.
- **WHY:** Redis 6.0.9 replica `bgsave` exits normally even when key serialization intermittently corrupts the RDB stream, silently storing unrecoverable snapshots that crash `redis-server` during disaster recovery.
- **PROOF:** Production backup corruption report redis/redis#8124 shows hourly `bgsave` runs on Redis 6.0.9 cluster replicas finishing cleanly and uploading RDBs to S3 that subsequently crash `redis-check-rdb` and `redis-server` on inspection or load. ([source](https://github.com/redis/redis/issues/8124))

### `DB-064` — rdb_corruption_diagnostics (`PRIMARY`)
- **DON'T:** Do NOT rely solely on `redis-check-rdb` to diagnose the root cause when it aborts with `Server crash checking the specified RDB file!` on a `hash-ziplist` key.
- **WHEN:** Investigating a corrupt Redis 6.0.9 RDB file where `redis-check-rdb` reports `--- RDB ERROR DETECTED ---` followed immediately by a tool crash.
- **WHY:** `redis-check-rdb` terminates abruptly at the offending object offset without exposing the structural key-serialization defect; independent RDB parsing is needed to identify duplicate blank-serialized keys.
- **PROOF:** In redis/redis#8124, `redis-check-rdb` crashed at offset 2382879483 (`read-object-value`, `type 13 (hash-ziplist)`), and external RDB parsing tools were required to discover that multiple keys had been saved as blanks causing duplicate keys. ([source](https://github.com/redis/redis/issues/8124))

### `DB-065` — rdb_serialization_corruption (`PRIMARY`)
- **DON'T:** Do NOT assume Redis 6.0.9 RDB serialization preserves non-blank unique keys for `hash-ziplist` objects or degrades safely when blank-key collisions occur.
- **WHEN:** Generating or restoring RDB snapshots containing `type 13 (hash-ziplist)` keys on Redis 6.0.9 cluster replicas (~10.47M keys, 42,807 expires).
- **WHY:** Multiple keys are intermittently written as blanks during RDB creation, producing duplicate keys in the RDB file; reading the corrupted stream during `read-object-value` causes a fatal crash in both `redis-check-rdb` and `redis-server`.
- **PROOF:** In redis/redis#8124, RDB parsing tools established that Redis 6.0.9 intermittently saved multiple keys as blank strings—creating duplicate keys—which crashed `redis-check-rdb` at offset 2382879483 while reading key `'artist:33654978'` (`type 13 (hash-ziplist)`). ([source](https://github.com/redis/redis/issues/8124))

### `DB-067` — sandbox_crash_consistency (`PRIMARY`)
- **DON'T:** Do not persist sandbox filesystem deltas independently from process-state references during MicroVM checkpointing.
- **WHEN:** Checkpointing and rolling back coupled process and filesystem state inside stateful KVM MicroVM sandboxes.
- **WHY:** Writing filesystem deltas separately from process-state references breaks coupled-state atomicity across boundaries, causing state divergence upon abrupt termination (e.g., SIGKILL) or rollback.
- **PROOF:** arXiv:2612.33321v1 ("AgentFS: Rethinking MicroVM Sandbox Filesystems for Stateful AI Agents") seals a 4 KiB copy-on-write journal with single-barrier and per-shard group-committed durability alongside process-state references, achieving 1.3-73x faster durable snapshots and 1,200/1,200 SIGKILL crash consistency. ([source](http://arxiv.org/abs/2612.33321v1))

### `DB-070` — self_improving_storage_systems (`PRIMARY`)
- **DON'T:** Do not let self-improving coding agents iteratively modify storage system code without per-round compile-time and run-time crash-consistency enforcement.
- **WHEN:** When coding agents edit storage or file-system client logic across multiple iterative improvement rounds.
- **WHY:** Any implicit crash-consistency bug missed by tests in an early editing round remains embedded in the codebase and compounds as subsequent agent rounds build new features on top of broken write-path assumptions.
- **PROOF:** In "RESIST: Compiler-Assisted Crash-Consistency Enforcement for Self-Improving Storage Systems", rewriting 77 crash-violating programs authored by coding agents under RESIST caused 55 to be rejected at compile time and 22 at run time. ([source](http://arxiv.org/abs/2612.43961v1))

### `DB-076` — storage_trusted_interface_enforcement (`PRIMARY`)
- **DON'T:** Do not permit untrusted storage logic to execute writes or signal completion without unforgeable typed evidence verified by both the host interface and trusted storage library.
- **WHEN:** When enforcing crash-consistency rules across modular or agent-modifiable storage clients sitting between an upper host interface and a lower storage library.
- **WHY:** Without unforgeable evidence from typed, state-checked storage library calls required by both upper and lower boundaries, untrusted client code can bypass ordering constraints or spoof completion to upper callers while leaving on-disk state inconsistent.
- **PROOF:** In RESIST ("RESIST: Compiler-Assisted Crash-Consistency Enforcement for Self-Improving Storage Systems"), isolating agent-modified client code between a trusted host and storage library requiring unforgeable typed call evidence enabled ResistFS to grow from 1.7K to 10.8K lines across 17 file-system feature sets and recover cleanly from 42.5 million crash states. ([source](http://arxiv.org/abs/2612.43961v1))

### `DB-083` — wire_protocol_compatibility (`PRIMARY`)
- **DON'T:** Do NOT abruptly remove or replace the `slave` token in Redis `INFO` and `ROLE` command replies on a backward-compatible release (`Redis 5 RC`).
- **WHEN:** Migrating `master-slave` replication terminology in a stateful database whose operational commands expose role labels in wire-protocol replies.
- **WHY:** Existing clients, cluster tools, and monitoring parsers match on the literal `slave` protocol token returned by `INFO` and `ROLE`; altering those reply strings breaks wire-protocol backward compatibility.
- **PROOF:** Salvatore Sanfilippo (`antirez`) in redis/redis#5335 ("Changing Redis master-slave replication terms with something else") notes that commands such as `INFO` and `ROLE` emit protocol replies containing `slave` and that Redis 5 RC maintains backward compatibility. ([source](https://github.com/redis/redis/issues/5335))

### `DB-089` — pg_volatile_default_table_rewrite (`PRIMARY`)
- **DON'T:** NEVER add a column with a VOLATILE DEFAULT expression directly via ALTER TABLE ADD COLUMN on a live table (or any DEFAULT at all on Postgres < 11).
- **WHEN:** Adding a column with a DEFAULT to an existing populated PostgreSQL table (especially with VOLATILE functions in PG 11+, or any default in PG < 11).
- **WHY:** PostgreSQL must evaluate and materialize the volatile default for every existing row by performing a full table rewrite while holding an ACCESS EXCLUSIVE lock, blocking all concurrent reads and writes until the rewrite completes.
- **PROOF:** Squawk rule 'adding-field-with-default' citing PostgreSQL ALTER TABLE docs (versions 10 and 14): non-volatile defaults avoid rewrites only in Postgres 11+, while VOLATILE defaults still force a table rewrite. ([source](https://github.com/sbdchd/squawk/blob/master/docs/docs/adding-field-with-default.md))

### `DB-090` — pg_stored_generated_column_rewrite (`PRIMARY`)
- **DON'T:** NEVER add a STORED generated column via ALTER TABLE ADD COLUMN ... GENERATED ALWAYS AS (...) STORED on a populated production table.
- **WHEN:** Adding a derived column to an existing live PostgreSQL table that serves concurrent traffic.
- **WHY:** Adding a stored generated column forces PostgreSQL to rewrite the entire table under an ACCESS EXCLUSIVE lock to compute and persist the generated expression for every existing row, causing a full read/write outage during the rewrite.
- **PROOF:** Squawk rule 'adding-field-with-default' ('Adding a generated column' section), contrasting stored generated columns against virtual generated columns or nullable columns with batch backfill plus BEFORE INSERT trigger. ([source](https://github.com/sbdchd/squawk/blob/master/docs/docs/adding-field-with-default.md))

### `DB-091` — pg_fk_dual_table_write_lock (`PRIMARY`)
- **DON'T:** DO NOT add a foreign key constraint to an existing populated table without specifying NOT VALID first and validating in a separate transaction.
- **WHEN:** Adding a FOREIGN KEY constraint referencing another live table onto an existing populated PostgreSQL table.
- **WHY:** Without NOT VALID, PostgreSQL acquires a SHARE ROW EXCLUSIVE lock on both the altered child table and the referenced parent table while scanning every row to verify referential integrity, blocking all writes to both tables for the entire scan duration.
- **PROOF:** Squawk rule 'adding-foreign-key-constraint' demonstrating that ALTER TABLE email ADD CONSTRAINT fk_user FOREIGN KEY ... blocks writes on both 'email' and 'user' tables unless split into NOT VALID + VALIDATE CONSTRAINT. ([source](https://github.com/sbdchd/squawk/blob/master/docs/docs/adding-foreign-key-constraint.md))

### `DB-092` — pg_set_not_null_access_exclusive_scan (`PRIMARY`)
- **DON'T:** NEVER run ALTER TABLE ... ALTER COLUMN ... SET NOT NULL directly on an existing column without first backfilling and validating a CHECK (col IS NOT NULL) NOT VALID constraint.
- **WHEN:** Converting an existing nullable column to NOT NULL on a populated PostgreSQL table under live read/write load (including Postgres 12+).
- **WHY:** Running SET NOT NULL directly acquires an ACCESS EXCLUSIVE lock blocking all reads and writes while performing a full table scan for NULLs (and fails immediately if any NULL exists or older app code writes NULL), whereas validating a NOT VALID check constraint beforehand uses SHARE UPDATE EXCLUSIVE and lets PG 12+ skip the scan.
- **PROOF:** Squawk rule 'adding-not-nullable-field' citing PostgreSQL ALTER TABLE VALIDATE CONSTRAINT docs: Postgres >= 12 skips the full table scan on SET NOT NULL only when a validated CHECK (col IS NOT NULL) constraint already exists. ([source](https://github.com/sbdchd/squawk/blob/master/docs/docs/adding-not-nullable-field.md))

### `DB-093` — pg_required_column_without_default (`PRIMARY`)
- **DON'T:** NEVER add a new column marked NOT NULL without a non-volatile DEFAULT value to an existing populated table.
- **WHEN:** Adding a new column to an existing table that already contains rows or receives INSERTs from running older application code.
- **WHY:** Existing rows have no value for the new column so the DDL statement fails immediately on any populated table, and even if empty, older application instances unaware of the column fail on every INSERT that omits it.
- **PROOF:** Squawk rule 'adding-required-field', showing ALTER TABLE "recipe" ADD COLUMN "public" boolean NOT NULL fails immediately on populated tables and breaks older application INSERTs. ([source](https://github.com/sbdchd/squawk/blob/master/docs/docs/adding-required-field.md))

### `DB-094` — pg_add_primary_key_blocks_rw (`PRIMARY`)
- **DON'T:** NEVER add a primary key directly via ALTER TABLE ... ADD PRIMARY KEY (col) on a live table instead of building a concurrent unique index first.
- **WHEN:** Adding a primary key constraint to an existing PostgreSQL table with active read/write traffic.
- **WHY:** ADD PRIMARY KEY acquires an ACCESS EXCLUSIVE lock for the entire duration of building the backing unique index, halting all reads and writes; building the index via CREATE UNIQUE INDEX CONCURRENTLY first shrinks the ACCESS EXCLUSIVE lock to a brief metadata swap via USING INDEX.
- **PROOF:** Squawk rule 'adding-serial-primary-key-field' and Citus 'Seven Tips for Dealing with PostgreSQL Locks', prescribing CREATE UNIQUE INDEX CONCURRENTLY followed by ADD CONSTRAINT ... PRIMARY KEY USING INDEX. ([source](https://github.com/sbdchd/squawk/blob/master/docs/docs/adding-serial-primary-key-field.md))

### `DB-095` — pg_domain_check_constraint_rewrite (`PRIMARY`)
- **DON'T:** DO NOT add CHECK constraints to PostgreSQL DOMAIN types or alter existing domain constraints in online-migrated schemas.
- **WHEN:** Modifying a PostgreSQL DOMAIN with ADD CONSTRAINT or coercing columns to a domain that carries check constraints.
- **WHY:** PostgreSQL cannot optimize or reason about arbitrary domain check constraints the way it does for native length constraints like varchar(12), so altering a domain's constraint forces revalidation of every column across all tables using that domain and triggers expensive full table rewrites.
- **PROOF:** Squawk rule 'ban-alter-domain-with-add-constraint' quoting PostgreSQL mailing list thread (CADVWZZKjhV9fLpewPdQMZx7V6kvGJViwMEDrPAv9m50rGeK9UA): 'coercing to a domain that has any constraints is considered to require a rewrite'. ([source](https://github.com/sbdchd/squawk/blob/master/docs/docs/ban-alter-domain-with-add-constraint.md))

### `DB-096` — pg_stored_generated_set_expression_rewrite (`PRIMARY`)
- **DON'T:** NEVER alter the expression of a STORED generated column with ALTER TABLE ... ALTER COLUMN ... SET EXPRESSION AS (...) without treating it as a table-rewriting outage hazard.
- **WHEN:** Executing ALTER TABLE ... ALTER COLUMN ... SET EXPRESSION AS (...) on a PostgreSQL stored generated column.
- **WHY:** Changing the expression of a stored generated column forces PostgreSQL to recompute and rewrite the materialized stored values across the table while simultaneously altering the values returned to existing clients.
- **PROOF:** Squawk rule 'ban-alter-generated-expression', noting that SET EXPRESSION on stored generated columns causes PostgreSQL to rewrite stored values and changes results returned to existing clients. ([source](https://github.com/sbdchd/squawk/blob/master/docs/docs/ban-alter-generated-expression.md))

### `DB-105` — pg_char_blank_padded_slowdown (`PRIMARY`)
- **DON'T:** NEVER use character(n) or char(n) columns in PostgreSQL schemas under the assumption that fixed-width character types improve performance.
- **WHEN:** When defining string columns in PostgreSQL tables instead of using text or varchar.
- **WHY:** Unlike other database engines, PostgreSQL gains zero performance benefit from character(n) and stores blank-padded data with extra storage overhead plus length-check CPU cycles, making character(n) the slowest of the three string types.
- **PROOF:** PostgreSQL 10 documentation on datatype-character quoted in Squawk rule ban-char-field ([source](https://github.com/sbdchd/squawk/blob/master/docs/docs/ban-char-field.md))

### `DB-106` — pg_concurrent_ddl_in_transaction (`PRIMARY`)
- **DON'T:** NEVER execute CONCURRENTLY index, reindex, or partition-detach statements inside explicit BEGIN/COMMIT blocks or implicit migration-tool transactions.
- **WHEN:** When running CREATE INDEX CONCURRENTLY, DROP INDEX CONCURRENTLY, REINDEX CONCURRENTLY, or ALTER TABLE ... DETACH PARTITION ... CONCURRENTLY.
- **WHY:** PostgreSQL forbids CONCURRENTLY operations inside a transaction block; wrapping them with other migration statements or an implicit ORM/migration runner transaction (such as Alembic without an autocommit_block) causes the migration to fail immediately.
- **PROOF:** Squawk rule ban-concurrent-index-creation-in-transaction and PostgreSQL CREATE INDEX CONCURRENTLY docs ([source](https://github.com/sbdchd/squawk/blob/master/docs/docs/ban-concurrent-index-creation-in-transaction.md))

### `DB-107` — pg_domain_check_constraint_table_rewrite (`PRIMARY`)
- **DON'T:** DO NOT create PostgreSQL DOMAIN types with CHECK constraints for reusable column validation in tables requiring online schema migrations.
- **WHEN:** When defining reusable constrained types in PostgreSQL via CREATE DOMAIN ... CHECK (...) rather than placing CHECK constraints directly on columns.
- **WHY:** Any edit to a domain's constraint forces PostgreSQL to revalidate every column using that domain, and because the planner cannot reason well about arbitrary domain check constraints, coercing to any constrained domain forces an expensive table rewrite.
- **PROOF:** PostgreSQL developer mailing list thread quoted in Squawk rule ban-create-domain-with-constraint ([source](https://github.com/sbdchd/squawk/blob/master/docs/docs/ban-create-domain-with-constraint.md))

### `DB-109` — pg_drop_constraint_on_conflict_arbiter_error (`PRIMARY`)
- **DON'T:** NEVER drop a unique/table constraint or set it to NOT ENFORCED while any active or previous application revision uses ON CONFLICT arbitration on it.
- **WHEN:** When executing ALTER TABLE ... DROP CONSTRAINT or marking a constraint NOT ENFORCED while clients execute INSERT ... ON CONFLICT ON CONSTRAINT or infer unique constraints.
- **WHY:** Removing the constraint or setting it to NOT ENFORCED eliminates the conflict arbiter that PostgreSQL requires for ON CONFLICT resolution, causing application upserts referencing ON CONSTRAINT c or inferring the unique constraint to fail immediately.
- **PROOF:** Squawk rule ban-drop-constraint: INSERT ... ON CONFLICT ON CONSTRAINT c failure on dropped or NOT ENFORCED constraints ([source](https://github.com/sbdchd/squawk/blob/master/docs/docs/ban-drop-constraint.md))

### `DB-110` — pg_drop_default_omitted_column_failure (`PRIMARY`)
- **DON'T:** DO NOT drop a column default on a table, foreign table, view, or domain before all running application revisions explicitly supply values on every insert.
- **WHEN:** When removing a column DEFAULT expression via ALTER ... DROP DEFAULT while older or active application code omits that column in INSERT statements.
- **WHY:** Once the default is removed, omitted columns on INSERT no longer receive a fallback value: inserts into NOT NULL columns immediately fail with SQLSTATE 23502 (not_null_violation), while inserts into nullable columns silently persist NULL.
- **PROOF:** Squawk rule ban-drop-default: SQLSTATE 23502 not_null_violation and silent NULL writes on omitted columns ([source](https://github.com/sbdchd/squawk/blob/master/docs/docs/ban-drop-default.md))

### `DB-111` — pg_drop_generated_expression_silent_null_drift (`PRIMARY`)
- **DON'T:** DO NOT execute ALTER TABLE ... ALTER COLUMN ... DROP EXPRESSION on a stored generated column while clients omit it on writes expecting automatic computation.
- **WHEN:** When converting a PostgreSQL stored generated column into an ordinary column via DROP EXPRESSION while clients still rely on DB-side calculation.
- **WHY:** DROP EXPRESSION leaves existing stored values intact—masking breakage on reads of old rows—but PostgreSQL stops computing the value for future inserts and updates, causing omitted-column inserts to write NULL instead of a computed value.
- **PROOF:** Squawk rule ban-drop-generated-expression: ALTER TABLE line_items ALTER COLUMN total DROP EXPRESSION ([source](https://github.com/sbdchd/squawk/blob/master/docs/docs/ban-drop-generated-expression.md))

### `DB-112` — pg_alter_column_type_rewrite_lock (`PRIMARY`)
- **DON'T:** NEVER alter a column type to a non-binary-coercible type (e.g., INT to BIGINT) directly on a live table.
- **WHEN:** When changing the data type of a populated PostgreSQL table column whose on-disk binary representation differs (such as 4-byte INT to 8-byte BIGINT).
- **WHY:** Changing a column to a non-binary-coercible type forces PostgreSQL to acquire an ACCESS EXCLUSIVE lock and rewrite the entire table on disk, blocking all concurrent reads and writes for the duration of the rewrite, unlike binary-coercible conversions such as VARCHAR to TEXT or widening VARCHAR(5) to VARCHAR(10).
- **PROOF:** PostgreSQL ALTER TABLE table-rewrite behavior documented in Squawk rule changing-column-type (4-byte INT to 8-byte BIGINT rewrite vs binary-coercible VARCHAR to TEXT, and Citus 2-billion-row BIGINT conversion). ([source](https://github.com/sbdchd/squawk/blob/master/docs/docs/changing-column-type.md))

### `DB-115` — pg_not_valid_and_concurrent_write_rejection (`PRIMARY`)
- **DON'T:** NEVER add NOT VALID constraints, SET NOT NULL, constrained new columns, or CREATE UNIQUE INDEX CONCURRENTLY before updating all live client writers.
- **WHEN:** When adding write-path restrictions to an existing table or foreign table that still receives inserts or updates from active legacy application revisions.
- **WHY:** Even when using NOT VALID to skip scanning pre-existing rows or CONCURRENTLY to avoid blocking writes during index creation, PostgreSQL immediately enforces the new constraint or uniqueness rule on all subsequent INSERT and UPDATE statements, rejecting writes from un-updated clients.
- **PROOF:** Squawk rule ban-new-write-restriction covering NOT VALID check constraints, named NOT NULL constraints, inline primary keys on ADD COLUMN, changed constraint timing, and UNIQUE INDEX CONCURRENTLY. ([source](https://github.com/sbdchd/squawk/blob/master/docs/docs/ban-new-write-restriction.md))

### `DB-116` — pg_logical_replication_identity_publication (`PRIMARY`)
- **DON'T:** NEVER alter a table's REPLICA IDENTITY or drop/modify a PUBLICATION's tables or options before updating downstream logical replication consumers.
- **WHEN:** When tables participate in PostgreSQL logical replication publications consumed by downstream subscribers or replication pipelines.
- **WHY:** Changing REPLICA IDENTITY alters the row payload columns emitted to logical replication consumers, and dropping a publication or altering its member tables or options stops or changes replication streams, causing downstream consumers to see stale, missing, or inconsistent data.
- **PROOF:** Squawk rule ban-replica-identity documenting ALTER TABLE t REPLICA IDENTITY FULL and ALTER PUBLICATION p DROP TABLE t disrupting logical replication consumers. ([source](https://github.com/sbdchd/squawk/blob/master/docs/docs/ban-replica-identity.md))

### `DB-117` — pg_drop_owned_object_destruction (`PRIMARY`)
- **DON'T:** NEVER run DROP OWNED, REASSIGN OWNED, OWNER TO, REVOKE, or ALTER GROUP ... DROP USER while active clients depend on that role's privileges or object ownership.
- **WHEN:** When rotating, revoking, or cleaning up PostgreSQL roles, group memberships, or object ownership on a database serving live clients.
- **WHY:** Revoking privileges, removing group membership, or reassigning ownership immediately breaks queries from active clients authenticated as that role, and DROP OWNED additionally deletes all database objects owned by the role rather than merely revoking permissions.
- **PROOF:** Squawk rule ban-revoke documenting query failures from REVOKE / ALTER GROUP ... DROP USER / OWNER TO / REASSIGN OWNED and destructive object deletion by DROP OWNED. ([source](https://github.com/sbdchd/squawk/blob/master/docs/docs/ban-revoke.md))

### `DB-118` — pg_drop_type_cascade_column_loss (`PRIMARY`)
- **DON'T:** NEVER run DROP TYPE ... CASCADE (or drop casts, operators, operator classes, or operator families) while any table columns or client queries still reference them.
- **WHEN:** When removing custom PostgreSQL types, casts, operators, operator classes, or operator families from an active database schema.
- **WHY:** Client casts and parameters referencing the dropped type fail immediately with SQLSTATE 42704 (undefined_object), and appending CASCADE silently drops every table column defined with that type across the schema.
- **PROOF:** Squawk rule ban-drop-type citing PostgreSQL SQLSTATE 42704 (undefined_object) and CASCADE column deletion for custom types. ([source](https://github.com/sbdchd/squawk/blob/master/docs/docs/ban-drop-type.md))

### `DB-119` — pg_drop_sequence_cascade_default_loss (`PRIMARY`)
- **DON'T:** NEVER run DROP SEQUENCE ... CASCADE or drop a sequence until every running and rollback-eligible application revision has stopped calling nextval.
- **WHEN:** When retiring a PostgreSQL sequence in a rolling-deployment environment or when table columns have DEFAULT expressions referencing that sequence.
- **WHY:** Earlier application revisions calling nextval('s') fail immediately, rolling back the application deployment does not recreate the dropped sequence, and CASCADE removes column DEFAULT expressions that depend on the sequence.
- **PROOF:** Squawk rule ban-drop-sequence demonstrating nextval('s') failures across application rollbacks and DROP SEQUENCE ... CASCADE stripping dependent column defaults. ([source](https://github.com/sbdchd/squawk/blob/master/docs/docs/ban-drop-sequence.md))

### `DB-120` — pg_duplicate_column_assignment_error (`PRIMARY`)
- **DON'T:** NEVER assign or declare the same column name more than once in a PostgreSQL CREATE TABLE, CREATE VIEW column list, or UPDATE ... SET statement.
- **WHEN:** When authoring or dynamically generating PostgreSQL DDL or multi-column UPDATE ... SET statements.
- **WHY:** Unlike engines or dialects that silently apply last-write-wins or shadow earlier definitions, PostgreSQL rejects duplicate column declarations in CREATE TABLE/VIEW and duplicate column assignments in UPDATE ... SET with a hard runtime error.
- **PROOF:** Squawk rule ban-duplicate-column-assignments reproducing runtime errors on CREATE TABLE (a int, a text), CREATE VIEW v (a, a), and UPDATE t SET a = 1, a = 2. ([source](https://github.com/sbdchd/squawk/blob/master/docs/docs/ban-duplicate-column-assignments.md))

### `DB-124` — pg_unique_constraint_access_exclusive (`PRIMARY`)
- **DON'T:** NEVER create a UNIQUE constraint directly via ALTER TABLE ADD CONSTRAINT ... UNIQUE or inline ADD COLUMN ... UNIQUE on a live table.
- **WHEN:** When adding uniqueness enforcement to an existing PostgreSQL table that must continue serving reads and writes.
- **WHY:** Both ALTER TABLE ... ADD CONSTRAINT ... UNIQUE and ALTER TABLE ... ADD COLUMN ... UNIQUE acquire an ACCESS EXCLUSIVE lock while building and validating the underlying unique index, blocking all reads and writes to the table until the index build finishes; instead build the unique index CONCURRENTLY and attach it with ADD CONSTRAINT ... UNIQUE USING INDEX.
- **PROOF:** Squawk PG rule disallowed-unique-constraint: `alter table distributors add constraint dist_id_uniq unique (dist_id)` and `ADD COLUMN dist_id text CONSTRAINT dist_id_uniq UNIQUE` acquire `ACCESS EXCLUSIVE` locks blocking reads and writes during the index build. ([source](https://github.com/sbdchd/squawk/blob/master/docs/docs/disallowed-unique-constraint.md))

### `DB-125` — pg_fk_drop_referenced_table_lock (`PRIMARY`)
- **DON'T:** DO NOT drop a foreign key constraint without setting a short lock_timeout and retry logic for the migration.
- **WHEN:** When executing ALTER TABLE ... DROP CONSTRAINT on a foreign key referencing another busy PostgreSQL table.
- **WHY:** Even though the referenced table is not named in the DROP CONSTRAINT statement and the catalog change itself is fast, PostgreSQL acquires an ACCESS EXCLUSIVE lock on both the altered table and the referenced table; the lock request must wait for every active transaction on either table, causing all new queries on both tables to queue behind the waiting lock and stall behind a single slow query.
- **PROOF:** Squawk PG rule dropping-foreign-key-constraint: `alter table email drop constraint email_user_id_fkey` locks both `email` and the unmentioned referenced `user` table with `ACCESS EXCLUSIVE`, stalling both tables behind queued queries. ([source](https://github.com/sbdchd/squawk/blob/master/docs/docs/dropping-foreign-key-constraint.md))

### `DB-126` — pg_identifier_63_byte_truncation (`PRIMARY`)
- **DON'T:** NEVER create PostgreSQL tables, columns, or other identifiers exceeding 63 bytes in length.
- **WHEN:** When defining any SQL identifier (table name, column name, constraint, or index) in PostgreSQL.
- **WHY:** PostgreSQL silently truncates identifiers longer than 63 bytes to 63 bytes while emitting only a NOTICE and returning Query OK, causing catalog object names stored in the database to mismatch the names expected by application queries or migrations.
- **PROOF:** Squawk PG rule identifier-too-long: a 65-byte table name and 66-byte column name succeed with `Query 1 OK: CREATE TABLE` while emitting `NOTICE: identifier ... will be truncated to ...` at 63 bytes. ([source](https://github.com/sbdchd/squawk/blob/master/docs/docs/identifier-too-long.md))

### `DB-127` — pg_vacuum_full_cluster_lock (`PRIMARY`)
- **DON'T:** DO NOT run VACUUM FULL or CLUSTER on live production tables that must remain readable and writable.
- **WHEN:** When reclaiming space or rewriting/reordering a PostgreSQL table in an online production environment (use REPACK CONCURRENTLY in Postgres 19+).
- **WHY:** Both VACUUM FULL and CLUSTER acquire an ACCESS EXCLUSIVE lock on the target table for the entire table rewrite, completely blocking all concurrent reads and writes until the operation finishes.
- **PROOF:** Squawk PG rule prefer-repack: `vacuum full t;` and `cluster t using t_pkey;` both take `ACCESS EXCLUSIVE` locks blocking reads and writes, replaced in Postgres 19 by `repack (concurrently) t`. ([source](https://github.com/sbdchd/squawk/blob/master/docs/docs/prefer-repack.md))

### `DB-129` — pg_concurrent_index_invalid_residue (`PRIMARY`)
- **DON'T:** NEVER run CREATE INDEX CONCURRENTLY without an explicit index name and IF NOT EXISTS or invalid-index handling.
- **WHEN:** When building indexes with CREATE INDEX CONCURRENTLY in PostgreSQL migrations that may fail and be retried.
- **WHY:** If CREATE INDEX CONCURRENTLY fails mid-build, PostgreSQL leaves behind an INVALID index catalog entry that still occupies the index name; if the index was unnamed, rerunning the failing migration multiple times generates multiple consecutive duplicate indexes that are all INVALID.
- **PROOF:** Squawk PG rule prefer-robust-stmts: failed `CREATE INDEX CONCURRENTLY` leaves behind `INVALID` index objects occupying their names, and unnamed definitions spawn multiple consecutive duplicate `INVALID` indexes across retries. ([source](https://github.com/sbdchd/squawk/blob/master/docs/docs/prefer-robust-stmts.md))

### `DB-130` — pg_varchar_length_resize_lock (`PRIMARY`)
- **DON'T:** DO NOT use bounded varchar(N) columns for fields whose maximum length may later be adjusted in production.
- **WHEN:** When designing or altering string columns in PostgreSQL tables that cannot tolerate read/write downtime during future length limit changes.
- **WHY:** Altering the size of a varchar(N) column requires an ACCESS EXCLUSIVE lock on the table, blocking all reads and writes; using an unbounded text column paired with a CHECK (length(col) <= N) constraint allows future length adjustments via NOT VALID and VALIDATE CONSTRAINT without blocking traffic.
- **PROOF:** Squawk PG rule prefer-text-field: changing the size of a `varchar` field requires an `ACCESS EXCLUSIVE` lock blocking all reads and writes, whereas `text` with `CHECK (length(email) <= 100)` avoids it. ([source](https://github.com/sbdchd/squawk/blob/master/docs/docs/prefer-text-field.md))

### `DB-131` — pg_timestamp_without_tz_utc_loss (`PRIMARY`)
- **DON'T:** NEVER use timestamp (timestamp without time zone) to store timezone-aware or UTC datetimes in PostgreSQL.
- **WHEN:** When persisting datetime values that include UTC offsets or originate from clients or services across time zones.
- **WHY:** PostgreSQL silently strips and discards the UTC offset when storing values in a timestamp without time zone column, causing distinct instants such as 2019-10-11 21:11:24+02 and 2019-10-11 21:11:24-06—eight hours apart—to be stored identically as 2019-10-11 21:11:24.
- **PROOF:** Squawk PG rule prefer-timestamptz: `2019-10-11 21:11:24+02` and `2019-10-11 21:11:24-06` are both stored identically as `2019-10-11 21:11:24` in a `timestamp` column despite being eight hours apart. ([source](https://github.com/sbdchd/squawk/blob/master/docs/docs/prefer-timestamptz.md))

### `DB-133` — pg_non_concurrent_index_write_block (`PRIMARY`)
- **DON'T:** NEVER run CREATE INDEX without the CONCURRENTLY option on an existing PostgreSQL table that serves live writes.
- **WHEN:** When creating an index on a pre-existing PostgreSQL table outside of the transaction that created the table.
- **WHY:** A non-concurrent CREATE INDEX acquires a lock that permits reads but blocks all writes and updates to the table for the entire duration of the index build, stalling write traffic until index creation completes.
- **PROOF:** Squawk PG rule require-concurrent-index-creation: `create index email_idx on app_user (email)` blocks table writes while the index is built, whereas `CREATE INDEX CONCURRENTLY` (in an autocommit block) allows reads and writes. ([source](https://github.com/sbdchd/squawk/blob/master/docs/docs/require-concurrent-index-creation.md))

### `DB-134` — pg_drop_index_access_exclusive (`PRIMARY`)
- **DON'T:** NEVER execute DROP INDEX without the CONCURRENTLY keyword on a live production PostgreSQL table.
- **WHEN:** When removing an existing index (such as app.email_idx) from a PostgreSQL table serving concurrent read or write traffic.
- **WHY:** A standard DROP INDEX statement acquires an ACCESS EXCLUSIVE lock on the parent table, immediately blocking all concurrent reads and writes until the index drop completes; using DROP INDEX CONCURRENTLY waits for conflicting transactions to finish without blocking table access.
- **PROOF:** Squawk rule require-concurrent-index-deletion: drop index app.email_idx acquires an ACCESS EXCLUSIVE lock on the table, whereas drop index concurrently app.email_idx allows concurrent reads and writes while waiting for conflicting transactions. ([source](https://github.com/sbdchd/squawk/blob/master/docs/docs/require-concurrent-index-deletion.md))

### `DB-136` — pg_partition_detach_access_exclusive (`PRIMARY`)
- **DON'T:** NEVER run ALTER TABLE ... DETACH PARTITION without the CONCURRENTLY option on an active partitioned PostgreSQL table.
- **WHEN:** When detaching a child partition (e.g., ALTER TABLE t DETACH PARTITION p) from a partitioned table handling live read or write queries.
- **WHY:** Detaching a partition via ALTER TABLE t DETACH PARTITION y without CONCURRENTLY acquires an ACCESS EXCLUSIVE lock on the table, preventing all concurrent reads and writes until the detach finishes.
- **PROOF:** Squawk rule require-concurrent-partition-detach: alter table t detach partition p requires an ACCESS EXCLUSIVE lock, whereas alter table t detach partition p concurrently allows reads and writes while detaching. ([source](https://github.com/sbdchd/squawk/blob/master/docs/docs/require-concurrent-partition-detach.md))

### `DB-137` — pg_enum_add_value_ordering (`PRIMARY`)
- **DON'T:** NEVER run ALTER TYPE ... ADD VALUE without an explicit BEFORE or AFTER placement clause on an ordered PostgreSQL enum.
- **WHEN:** When adding a new value to a PostgreSQL ENUM type whose members have semantic order used in inequality queries (such as status < 'approved').
- **WHY:** Omitting BEFORE or AFTER appends the new value to the end of the enum's internal sort order; existing range predicates like WHERE status < 'approved' then silently miss rows carrying the newly added intermediate value because it sorts after later states.
- **PROOF:** Squawk rule require-enum-value-ordering: alter type status add value 'pending_review' appends after 'rejected', causing select * from papers where status < 'approved' to exclude 'pending_review' items unless BEFORE 'approved' or AFTER 'submitted' is specified. ([source](https://github.com/sbdchd/squawk/blob/master/docs/docs/require-enum-value-ordering.md))

### `DB-139` — pg_not_valid_constraint_still_locks (`PRIMARY`)
- **DON'T:** DO NOT assume a migration passing Squawk lint—such as ADD CONSTRAINT ... CHECK (...) NOT VALID—is safe to run without lock_timeout.
- **WHEN:** When executing Squawk-approved two-phase constraint additions (e.g., ADD CONSTRAINT ... NOT VALID) on a table with concurrent long-running queries or open transactions.
- **WHY:** Even though NOT VALID avoids a full-table validation scan, ALTER TABLE ... ADD CONSTRAINT ... NOT VALID still acquires an AccessExclusiveLock; if an open transaction delays lock acquisition, the statement stalls in the lock queue and blocks all reads and writes to the table.
- **PROOF:** Squawk safe_migrations example: alter table accounts add constraint positive_balance check (balance >= 0) not valid acquires an AccessExclusiveLock on "accounts", blocking reads and writes if a long-running query or open transaction delays it. ([source](https://github.com/sbdchd/squawk/blob/master/docs/docs/safe_migrations.md))

### `DB-141` — pg_ddl_unqualified_table_schema (`PRIMARY`)
- **DON'T:** NEVER omit the explicit schema qualifier on table names in PostgreSQL DDL statements (CREATE, ALTER, DROP, CREATE TABLE AS).
- **WHEN:** When writing PostgreSQL DDL migrations in databases with multiple schemas or mutable session search_path configurations.
- **WHY:** Without an explicit schema prefix (such as public.posts), PostgreSQL resolves table names through search_path, creating ambiguity over which schema's table is created, altered, or dropped during migration execution.
- **PROOF:** Squawk rule require-table-schema: unqualified create table posts, alter table posts, drop table posts, and create table posts as select 1 depend on search_path instead of unambiguously targeting public.posts. ([source](https://github.com/sbdchd/squawk/blob/master/docs/docs/require-table-schema.md))

### `DB-142` — pg_nested_transaction_migration_runner (`PRIMARY`)
- **DON'T:** DO NOT place explicit BEGIN, START TRANSACTION, COMMIT, ROLLBACK, or END statements inside migration files wrapped by a runner transaction.
- **WHEN:** When executing SQL migrations through a tool that automatically wraps each migration file in a transaction (Squawk assume-in-transaction = true).
- **WHY:** PostgreSQL does not support nested transactions and allows only one transaction per session; repeated BEGIN or COMMIT calls trigger server warnings and break the migration tool's outer transaction wrapper, causing unpredictable commit or rollback behavior.
- **PROOF:** Squawk rule transaction-nesting: PostgreSQL supports only one transaction per session and warns on repeated BEGIN, START TRANSACTION, COMMIT, ROLLBACK, or END, disrupting migration runners when assume-in-transaction is true. ([source](https://github.com/sbdchd/squawk/blob/master/docs/docs/transaction-nesting.md))

### `DB-156` — postgresql_function_locking (`PRIMARY`)
- **DON'T:** NEVER put LOCK TABLE ... IN EXCLUSIVE MODE before an INSERT inside a PostgreSQL LANGUAGE sql function to serialize concurrent upserts
- **WHEN:** A PostgreSQL stored function written in LANGUAGE sql begins with LOCK TABLE ... IN EXCLUSIVE MODE followed by an INSERT/DML statement and is called concurrently
- **WHY:** PostgreSQL parses (and plans) the entire LANGUAGE sql function body at once before execution begins, so the INSERT acquires a RowExclusiveLock on the table during parsing prior to LOCK TABLE running; LOCK TABLE then becomes a lock-escalation attempt from RowExclusiveLock to ExclusiveLock, causing concurrent calls to deadlock.
- **PROOF:** dba.SE thread "Simultaneous calls to the same function: how are deadlocks occurring?" quoting Tom Lane's pgsql-bugs confirmation on new_customer(bytea) LANGUAGE sql ([source](https://dba.stackexchange.com/questions/108290/simultaneous-calls-to-the-same-function-how-are-deadlocks-occurring))

### `DB-161` — referential_integrity (`PRIMARY`)
- **DON'T:** NEVER rely on FOREIGN KEY DDL clauses in SQLite to enforce referential integrity without explicitly activating enforcement.
- **WHEN:** Using stock SQLite (3.6.19+) with default runtime and compile-time configuration on schemas containing FOREIGN KEY constraints.
- **WHY:** SQLite parses FOREIGN KEY syntax silently while keeping enforcement disabled by default to preserve legacy databases, so invalid references pass unchecked unless activated at runtime via PRAGMA foreign_keys or at compile time via -DSQLITE_DEFAULT_FOREIGN_KEYS=1.
- **PROOF:** SQLite Quirks §4 ("Foreign Key Enforcement Is Off By Default", SQLite 3.6.19, 2009-10-14; PRAGMA foreign_keys / -DSQLITE_DEFAULT_FOREIGN_KEYS=1) ([source](https://www.sqlite.org/quirks.html))

### `DB-162` — legacy_schema_migration (`PRIMARY`)
- **DON'T:** DO NOT enable foreign key enforcement blindly on legacy SQLite databases that already contain FOREIGN KEY DDL.
- **WHEN:** Activating PRAGMA foreign_keys or compiling with -DSQLITE_DEFAULT_FOREIGN_KEYS=1 against pre-existing or unvalidated SQLite database files.
- **WHY:** Because SQLite parsed foreign key syntax long before version 3.6.19 added enforcement and leaves enforcement off by default specifically to avoid breaking legacy databases, existing databases can harbor incorrect foreign key constraints that break once enforcement is enabled.
- **PROOF:** SQLite Quirks §4 (legacy databases containing incorrect FOREIGN KEY constraints parsed before SQLite 3.6.19 enforcement) ([source](https://www.sqlite.org/quirks.html))

### `DB-163` — primary_key_nullability (`PRIMARY`)
- **DON'T:** DO NOT omit NOT NULL on PRIMARY KEY columns in standard SQLite rowid tables expecting NULLs to be rejected.
- **WHEN:** Defining non-INTEGER PRIMARY KEY columns in standard SQLite tables without WITHOUT ROWID or STRICT modifiers.
- **WHY:** Due to a documented historical bug preserved for backwards compatibility, a SQLite PRIMARY KEY behaves like a UNIQUE constraint that allows NULL column values unless explicit NOT NULL constraints are added to each PRIMARY KEY column.
- **PROOF:** SQLite Quirks §5 ("PRIMARY KEYs Can Sometimes Contain NULLs": acknowledged historical oversight/bug preserved for backwards compatibility) ([source](https://www.sqlite.org/quirks.html))

### `DB-164` — rowid_aliasing (`PRIMARY`)
- **DON'T:** DO NOT insert NULL into an INTEGER PRIMARY KEY column expecting a constraint failure or a stored NULL value.
- **WHEN:** Inserting rows with explicit NULL values into a SQLite column declared as INTEGER PRIMARY KEY.
- **WHY:** Unlike other PRIMARY KEY declarations, an INTEGER PRIMARY KEY column is an alias for ROWID and must always be a non-NULL integer, causing SQLite to intercept any inserted NULL and automatically convert it into a unique integer.
- **PROOF:** SQLite Quirks §5 (Exceptions: INTEGER PRIMARY KEY aliases ROWID and converts inserted NULL into a unique integer) ([source](https://www.sqlite.org/quirks.html))

### `DB-165` — strict_table_migration (`PRIMARY`)
- **DON'T:** NEVER assume nullable PRIMARY KEY behavior in legacy SQLite tables remains valid under WITHOUT ROWID or STRICT.
- **WHEN:** Converting standard SQLite rowid tables with PRIMARY KEY columns (lacking NOT NULL) into WITHOUT ROWID or STRICT tables.
- **WHY:** Because WITHOUT ROWID and STRICT were introduced after SQLite discovered the nullable PRIMARY KEY bug, those table modes disallow NULLs in PRIMARY KEYs, breaking schemas or workloads that depended on the buggy legacy rowid table behavior.
- **PROOF:** SQLite Quirks §5 (WITHOUT ROWID and STRICT tables disallow NULLs in PRIMARY KEY, unlike legacy rowid tables) ([source](https://www.sqlite.org/quirks.html))

### `DB-166` — aggregation_query_semantics (`PRIMARY`)
- **DON'T:** DO NOT rely on SQLite to reject aggregate queries whose output columns omit both aggregate functions and GROUP BY.
- **WHEN:** Executing or porting SQL aggregate queries containing GROUP BY clauses in SQLite without external SQL linting.
- **WHY:** While most SQL implementations forbid referencing ordinary columns not wrapped in aggregate functions or named in the GROUP BY clause, SQLite permits non-aggregate, ungrouped result columns in aggregate queries without raising an error.
- **PROOF:** SQLite Quirks §6 ("Aggregate Queries Can Contain Non-Aggregate Result Columns That Are Not In The GROUP BY Clause") ([source](https://www.sqlite.org/quirks.html))

### `DB-167` — object_storage_metadata_coupling (`PRIMARY`)
- **DON'T:** NEVER assume MergeTree data in S3, GCS, or Azure object storage is self-contained or recoverable via bucket-only backups and ATTACH.
- **WHEN:** When storing MergeTree table parts on object storage while keeping local metadata files on disk in open-source ClickHouse.
- **WHY:** Data is split across local disk metadata files and remote S3 objects; S3 data is not self-contained, so tables cannot be attached from object storage without the local metadata files, and backups must separately capture both non-transactional sources to remain recoverable.
- **PROOF:** ClickHouse/ClickHouse#54644 (MergeTree over S3 improvements RFC) ([source](https://github.com/ClickHouse/ClickHouse/issues/54644))

### `DB-168` — zero_copy_replication_consistency (`PRIMARY`)
- **DON'T:** NEVER rely on zero-copy replication for production consistency on S3-backed MergeTree tables with local metadata files.
- **WHEN:** When running replicated MergeTree tables across multiple replicas sharing object storage via zero-copy replication.
- **WHY:** Every table modification must synchronize two different non-transactional media—local metadata files on disk and data objects in S3—causing consistency problems and documented comp-s3 bugs under zero-copy replication.
- **PROOF:** ClickHouse/ClickHouse#54644 citing comp-s3 zero-copy replication reliability bugs ([source](https://github.com/ClickHouse/ClickHouse/issues/54644))

### `DB-181` — wal_checkpoint_art_index_corruption (`PRIMARY`)
- **DON'T:** NEVER co-open the same DuckDB database file from a second independent DuckDB engine instance in the same OS process while an open writer has an uncheckpointed WAL on a table with a secondary ART index.
- **WHEN:** Using DuckDB >= 1.4.0 in-process with multiple independent DuckDB database instances against one file that has `CREATE INDEX` secondary ART indexes and committed, uncheckpointed WAL inserts.
- **WHY:** DuckDB's database-file lock is per-PID, so a second independent engine in the same process bypasses file locking and checkpoints the pending WAL via a buggy >= 1.4.0 serialization path, persisting corrupt secondary ART index bytes to disk so all future read-only opens silently return 0 rows on index scans.
- **PROOF:** duckdb/duckdb#23788: On DuckDB >= 1.4.0 (tested on 1.4.1, 1.5.1, and 1.5.4), checkpointing a pending WAL from a second in-process engine corrupts the persisted secondary ART index so `SELECT count(*) FROM t WHERE a = 1` returns 0 rows via Index Scan while `SELECT count(*) FROM t` returns 2 and `PRAGMA disable_optimizer` returns 1. ([source](https://github.com/duckdb/duckdb/issues/23788))

### `DB-182` — sql_binder_alias_shadowing (`PRIMARY`)
- **DON'T:** NEVER reuse an upstream or joined table column name as a lateral SELECT alias referenced by subsequent expressions in the same SELECT projection list.
- **WHEN:** Writing queries with lateral column alias references in the SELECT list over joins or wide/evolving Parquet schemas where a joined relation may define a column with the same identifier.
- **WHY:** DuckDB's binder resolves an identifier in `"myInt" + 1` to the joined table's column before the locally defined SELECT alias, silently computing downstream expressions against stale or unrelated joined values without raising an ambiguity error.
- **PROOF:** duckdb/duckdb#13991: In DuckDB 1.1.0, `"importantDate".YEAR() AS "myInt", "myInt"+1 AS "myIntPlusOne"` joined against `CTE_years` containing a column `"myInt"` (100, 200, 300) outputs `myInt=2.022` alongside `myIntPlusOne=101` instead of `2023`. ([source](https://github.com/duckdb/duckdb/issues/13991))

### `DB-183` — concurrent_pragma_execution_deadlock (`PRIMARY`)
- **DON'T:** NEVER mutate `PRAGMA THREADS` concurrently on another connection while worker threads are executing `GROUP BY ALL` / `ORDER BY` queries with `PRAGMA PERFECT_HT_THRESHOLD` configured.
- **WHEN:** Running multi-threaded embedded DuckDB C++ connections against a shared `DuckDB` instance where one thread dynamically alters `PRAGMA THREADS` while another runs grouped/ordered queries.
- **WHY:** Changing the global thread pool configuration concurrently with query execution using perfect hash aggregation / sorting enters a lock-ordering deadlock between thread-pool reconfiguration and query worker synchronization.
- **PROOF:** duckdb/duckdb#5435: Concurrent C++ `std::thread` execution of `PRAGMA THREADS=4;` alongside `PRAGMA PERFECT_HT_THRESHOLD=32; SELECT 1 FROM t0 GROUP BY ALL ORDER BY c0;` triggers a reproducible execution deadlock. ([source](https://github.com/duckdb/duckdb/issues/5435))

### `DB-184` — catalog_concurrent_ddl_race (`PRIMARY`)
- **DON'T:** NEVER issue concurrent `CREATE TABLE` DDL statements containing `USING COMPRESSION RLE` and colliding `CONSTRAINT` names across threads on the same DuckDB database instance.
- **WHEN:** Executing concurrent `CREATE TABLE` / `CREATE TABLE AS` DDL operations from multiple threads sharing a single in-process `duckdb::DuckDB` instance.
- **WHY:** Concurrent DDL mutations on catalog entries and table constraints race without sufficient synchronization on catalog entry lifetimes/state, triggering undefined behavior (UBSAN failure) in catalog access.
- **PROOF:** duckdb/duckdb#5435: Two threads concurrently running `CREATE TABLE t2 (c2 DOUBLE CONSTRAINT k2 USING COMPRESSION RLE, c0 INT CONSTRAINT k2 CHECK ((1 LIKE '1')));` and `CREATE TABLE t0 AS ...` intermittently trigger a UBSAN catalog entry race condition error. ([source](https://github.com/duckdb/duckdb/issues/5435))

### `DB-195` — raft_state_machine_auth_replication (`PRIMARY`)
- **DON'T:** NEVER rely on matching raftIndex and raftAppliedIndex across etcd3 members as proof of KV state parity when authentication is enabled, or silently drop applied commands on auth-revision lag.
- **WHEN:** Multi-node etcd3 clusters running with authentication enabled (observed in v3.4.3 and reported across all etcd3 versions).
- **WHY:** A follower whose auth revision lags behind the leader fails to apply incoming Raft commands while still advancing raftIndex and raftAppliedIndex to match the leader (392), leaving its MVCC revision stuck behind (revision 1 vs 11) with missing keys and divergent dbSize.
- **PROOF:** etcd-io/etcd#11651 (TencentCloud k8s cluster on etcd 3.4.3: all 3 nodes reported raftIndex=392 and raftAppliedIndex=392, yet node-2 remained at revision=1 with missing keys while node-1/node-3 were at revision=11). ([source](https://github.com/etcd-io/etcd/issues/11651))

### `DB-197` — mvcc_snapshot_restore_monotonicity (`PRIMARY`)
- **DON'T:** NEVER restore an etcd snapshot into a live client ecosystem like Kubernetes without bumping the MVCC revision and marking pre-restore history compacted.
- **WHEN:** Disaster recovery using etcdutl snapshot restore after cluster failure where clients hold cached MVCC revisions and active watches.
- **WHY:** A plain snapshot restore rewinds the cluster MVCC revision back to the backup point without breaking active watches or invalidating intermediate revisions, violating etcd's monotonic revision guarantee and leaving clients silently desynchronized across backup-to-restore gaps.
- **PROOF:** etcd-io/etcd#16028 and kubernetes/kubernetes#118501 (required adding --bump-revision and --mark-compacted flags to etcdutl snapshot restore and explicit watch-break notifications, backported to v3.4 and v3.5). ([source](https://github.com/etcd-io/etcd/issues/16028))

### `DB-199` — cluster_upgrade_membership_recovery (`PRIMARY`)
- **DON'T:** NEVER assume a rolling minor-version upgrade of etcd will cleanly recover only active cluster members from the backend membership store.
- **WHEN:** Upgrading a multi-node etcd cluster from v3.5.25 to v3.6.6 on nodes whose backend store retains historical membership records.
- **WHY:** Upon restart after upgrading the first node, etcd 3.6's membership recovery reads stale member records out of the store alongside active ones, injecting duplicate member IDs that share identical node names, peer URLs, and client URLs.
- **PROOF:** etcd-io/etcd#20967 (upgrading node3 of a 5-node cluster from 3.5.25 to 3.6.6 caused membership/cluster.go:297 to recover duplicate member IDs fc2bc6ba22cf8949 and 2c242739ba404a36 both mapped to https://node1:2380). ([source](https://github.com/etcd-io/etcd/issues/20967))

### `DB-201` — power_loss_bbolt_freelist_corruption (`PRIMARY`)
- **DON'T:** NEVER assume a 3-node etcd 3.4.2 cluster can recover automatically from simultaneous abrupt power loss across all hosts without external backups.
- **WHEN:** Simultaneous ungraceful power loss across all members of a 3-node etcd v3.4.2 cluster backed by bbolt.
- **WHY:** Abrupt power loss can corrupt bbolt freelist metadata across multiple members simultaneously (triggering freepages: failed to get all reachable pages on startup) while leaving other members without a matching snapshot file on disk, bricking quorum completely.
- **PROOF:** etcd-io/etcd#11949 (after simultaneous host power-off on etcd 3.4.2, member01 failed with failed to find database snapshot file while member02 and member03 both failed with freepages: failed to get all reachable pages). ([source](https://github.com/etcd-io/etcd/issues/11949))

### `DB-202` — defrag_directory_fsync_durability (`PRIMARY`)
- **DON'T:** NEVER mark an online or offline backend defragmentation rename durable after syncing only the temporary database file without fsyncing its parent directory.
- **WHEN:** Compacting/defragmenting bbolt via backend.finishDefrag (both blocking and non-blocking defrag) or opening snapshot backends on crash-prone filesystems.
- **WHY:** Calling tmpdb.Sync() followed by os.Rename(tdbp, dbp) makes the file contents durable but leaves the directory entry update unsynced; if a crash occurs before directory metadata is flushed, the member reboots on the pre-defrag db file and silently loses all writes committed after defrag.
- **PROOF:** etcd-io/etcd#22998 (backend.finishDefrag at server/storage/backend/backend.go#L586-L594 omits directory fsync after os.Rename, unlike WAL and SaveDBFrom; same gap noted in OpenSnapshotBackend via #22498/#22518). ([source](https://github.com/etcd-io/etcd/issues/22998))

### `DB-203` — crash_recovery_index_wal_skew (`PRIMARY`)
- **DON'T:** NEVER run etcd --force-new-cluster directly on a surviving member's data directory if its bbolt consistent index may be ahead of its WAL.
- **WHEN:** Recovering a crashed follower where an immediate bbolt commit (such as a delete) advanced the backend consistent index past the last entry saved to the WAL.
- **WHY:** Although a normal restart tolerates and replays backend-ahead-of-WAL state, --force-new-cluster triggers a raft loadState panic (state.commit N is out of range) on the first boot and leaves startup state so every subsequent boot fails fatally with wal: slice bounds out of range, permanently bricking the node despite intact data in member/snap/db.
- **PROOF:** etcd-io/etcd#22646 (reproduced deterministically with raftBeforeSave failpoint + put/delete + kill -9: --force-new-cluster panicked in loadState and left the member permanently unbootable with wal: slice bounds out of range). ([source](https://github.com/etcd-io/etcd/issues/22646))

### `DB-204` — snapshot_directory_fsync_ordering (`PRIMARY`)
- **DON'T:** NEVER record or process a Raft snapshot in the WAL before fsyncing the member/snap directory after renaming the synced *.snap.db file into it.
- **WHEN:** A lagging or newly rejoined follower receives a database snapshot over Raft on filesystems without ordered metadata journaling (e.g., ext2 or LazyFS).
- **WHY:** If Snapshotter.SaveDBFrom syncs *.snap.db and renames it into member/snap without fsyncing the directory, a power loss can preserve the WAL snapshot record while losing the *.snap.db directory entry, causing etcd to panic on restart with failed to find database snapshot file (snap: snapshot file doesn't exist).
- **PROOF:** etcd-io/etcd#22340 (reproduced on AWS EC2 with non-journaled ext2 EBS using sysrq-trigger abrupt reboot after *.snap.db rename: WAL retained the snapshot record while the file entry vanished, panicking etcd on restart). ([source](https://github.com/etcd-io/etcd/issues/22340))

### `DB-205` — crash_recovery_linearizability_fsync (`PRIMARY`)
- **DON'T:** NEVER assume a committed, client-acknowledged CAS transaction in etcd 3.5.3 remains durable and linearizable if all nodes crash and lose un-fsynced page-cache writes.
- **WHEN:** A 5-node etcd v3.5.3 cluster subjected to simultaneous node kills under a filesystem that drops un-fsynced data on crash (LazyFS).
- **WHY:** A revision-guarded kv transaction can commit, return ok, and remain visible to reads for >=690ms while still relying on un-fsynced data on disk; when all nodes are killed and restarted simultaneously, the committed write vanishes (nil), allowing later writers to violate serializability.
- **PROOF:** etcd-io/etcd#14143 (Jepsen/LazyFS test on 5-node etcd 3.5.3: CAS append [:append 233 4] succeeded and was readable for >=690ms, then disappeared to nil after full-cluster kill/restart, breaking serializability). ([source](https://github.com/etcd-io/etcd/issues/14143))

### `DB-225` — extension_privilege_check_crash (`PRIMARY`)
- **DON'T:** NEVER deploy supabase/postgres:17.6.1.106 on aarch64 if reserved roles (authenticated, anon) can invoke functions whose EXECUTE privilege was revoked.
- **WHEN:** Running supabase/postgres:17.6.1.106 (PostgreSQL 17.6 on aarch64-unknown-linux-gnu) with supautils.hint_roles and supautils.reserved_roles active and calling a revoked function after SET ROLE authenticated or anon.
- **WHY:** Instead of raising SQLSTATE 42501 permission denied for function, supautils' permission-denied hint path for reserved roles crashes with signal 11 (Segmentation fault) inside the backend process. The postmaster immediately terminates all other active server processes and forces the entire cluster into automatic crash recovery (FATAL: the database system is in recovery mode).
- **PROOF:** supabase/postgres#2112 (PostgreSQL 17.6 aarch64 backend PID terminated by signal 11 on SELECT public.repro() as authenticated; also observed in #2366 causing PostgREST PGRST002) ([source](https://github.com/supabase/postgres/issues/2112))

### `DB-226` — pgtap_dynamic_execute_crash (`PRIMARY`)
- **DON'T:** NEVER assert privilege denials on revoked SECURITY DEFINER functions using pgTAP throws_ok or throws_like on supabase/postgres:17.6.1.106 (aarch64).
- **WHEN:** Running pgTAP 1.3.3 test suites under SET LOCAL ROLE <role> on public.ecr.aws/supabase/postgres:17.6.1.106 (PG 17.6 aarch64) against a SECURITY DEFINER function with EXECUTE revoked.
- **WHY:** Even when a direct SELECT against the revoked SECURITY DEFINER function cleanly returns 42501 insufficient_privilege, invoking it through pgTAP's dynamic-EXECUTE/SPI path inside throws_ok() or throws_like() triggers a backend signal 11 segmentation fault in the EXECUTE privilege-check path, killing the connection and forcing postmaster restart and cluster-wide recovery.
- **PROOF:** supabase/postgres#2124 (deterministic SEGFAULT across 3+ pgTAP 1.3.3 runs on PostgreSQL 17.6 aarch64) ([source](https://github.com/supabase/postgres/issues/2124))

### `DB-228` — schema_ddl_privilege_escalation (`PRIMARY`)
- **DON'T:** NEVER leave CREATE privileges on the public schema granted to authenticated or anon roles when any SECURITY DEFINER functions exist.
- **WHEN:** Initializing self-hosted Postgres schemas (e.g., via unhardened 00-initial-schema.sql) exposed to PostgREST RPCs or SQL injection paths.
- **WHY:** Even a SQL injection inside a SECURITY INVOKER RPC lets the authenticated role create a trojan function and CREATE OPERATOR public.+ (integer, integer) containing ALTER ROLE authenticated SUPERUSER. When any SECURITY DEFINER function later executes the + operator, it resolves public.+ and silently elevates authenticated to SUPERUSER.
- **PROOF:** supabase/postgres#487 (PoC escalating authenticated to SUPERUSER via CREATE OPERATOR public.+ in 00-initial-schema.sql) ([source](https://github.com/supabase/postgres/issues/487))

### `DB-229` — security_definer_operator_hijacking (`PRIMARY`)
- **DON'T:** NEVER rely on unqualified operators such as + inside SECURITY DEFINER functions without pinning search_path or using OPERATOR(pg_catalog.+).
- **WHEN:** Authoring SECURITY DEFINER functions in PostgreSQL clusters where untrusted roles can define operators in a schema included in search_path.
- **WHY:** PostgreSQL resolves unqualified operators dynamically via search_path, so if a lower-privileged role creates public.+ backed by a function executing ALTER ROLE authenticated SUPERUSER, calling + inside a SECURITY DEFINER body executes the attacker's operator function with definer privileges instead of pg_catalog.+.
- **PROOF:** supabase/postgres#487 (PoC contrasting vulnerable unqualified + against explicit OPERATOR(pg_catalog.+)) ([source](https://github.com/supabase/postgres/issues/487))

### `DB-232` — pg17_role_membership_grant_crash (`PRIMARY`)
- **DON'T:** NEVER execute a second role-membership GRANT with an explicit grantor for an owned role created by a NOINHERIT CREATEROLE executor on supabase/postgres:17.6.1.140 or 17.6.1.141 (arm64).
- **WHEN:** Running PostgreSQL 17 (supabase/postgres:17.6.1.140 or 17.6.1.141 on linux/arm64) directly authenticated as a non-superuser NOINHERIT CREATEROLE role that already owns a created role.
- **WHY:** PostgreSQL 17 automatically records a creator membership edge for (owner, executor) under the bootstrap administrator upon role creation; when the executor subsequently connects directly (session_user = current_user) and requests a second membership edge for the same pair with itself as explicit grantor, the backend terminates with signal 11.
- **PROOF:** supabase/postgres#2325 (reproduced identically with signal 11 on public.ecr.aws/supabase/postgres:17.6.1.140 and 17.6.1.141) ([source](https://github.com/supabase/postgres/issues/2325))

### `DB-233` — timezone_database_build_skew (`PRIMARY`)
- **DON'T:** NEVER trust AT TIME ZONE conversions in supabase/postgres:17.6.1.136 through 17.6.1.173 for regions with post-2025b tzdata rule changes.
- **WHEN:** Evaluating AT TIME ZONE queries in public.ecr.aws/supabase/postgres:17.6.1.136-17.6.1.173 for zones updated in tzdata 2026b-2026d (e.g., America/Vancouver, America/Edmonton, America/Inuvik, Africa/Casablanca).
- **WHY:** The Postgres binary is compiled with --with-system-tzdata pointing at a stale Nix store tzdata-2025b directory even though the Alpine container installs tzdata-2026d in /usr/share/zoneinfo. Postgres emits no warnings and silently computes timestamps off by 1 hour (e.g., 20:00 vs 19:00 UTC for Vancouver on 2027-01-15) while OS date in the same container returns the right time.
- **PROOF:** supabase/postgres#2465 (1-hour silent skew on America/Vancouver, Edmonton, Inuvik, and Africa/Casablanca in 17.6.1.136 and 17.6.1.173) ([source](https://github.com/supabase/postgres/issues/2465))

### `DB-235` — plpgsql_security_definer_crash (`PRIMARY`)
- **DON'T:** NEVER call a SECURITY DEFINER function lacking EXECUTE privilege after SET LOCAL ROLE inside a PL/pgSQL DO/EXCEPTION block on supabase/postgres:17.6.1.109 (x86_64)
- **WHEN:** Running supabase/postgres:17.6.1.109 on x86_64 and testing role-restricted SECURITY DEFINER execution within a PL/pgSQL DO block that catches `insufficient_privilege` (42501).
- **WHY:** Instead of raising a catchable SQLSTATE 42501 permission-denied error, the PL/pgSQL DO/exception frame combined with SET LOCAL ROLE and a denied SECURITY DEFINER call triggers a deterministic NULL-pointer dereference in `.postgres-wrapped`, crashing the backend and forcing postmaster crash-recovery that resets all active sessions.
- **PROOF:** supabase/postgres#2279: Two production occurrences on supabase/postgres:17.6.1.109 x86_64 hit identical segfault at 0 (error 4, offset ip - base ≈ 0x5013d7) inside .postgres-wrapped when testing `set local role anon` + `perform public.f()` inside `exception when insufficient_privilege`. ([source](https://github.com/supabase/postgres/issues/2279))

### `DB-240` — etcd_distributed_locks_mutual_exclusion (`PRIMARY`)
- **DON'T:** NEVER rely on etcd distributed locks (or any consensus-backed lock) alone to guarantee strict mutual exclusion across concurrent workers.
- **WHEN:** When guarding critical state mutations or concurrent updates behind an etcd lock in a distributed cluster.
- **WHY:** Consensus only guarantees one leader per term, not one leader at any wall-clock instant; an old leader or lock holder can keep issuing operations before hearing of a higher term, causing concurrent writers to overwrite each other even when KV operations pass consistency checks.
- **PROOF:** Sigmoid Vedanta Technologies (ARC-402-M2-Lesson-04) citing the January 2020 Jepsen report on etcd 3.4.3, where etcd key-value operations passed every consistency check yet locks built on top lost nearly a fifth of updates. ([source](https://www.youtube.com/watch?v=24SWdeRHHf0))

### `DB-241` — raft_old_leader_stepdown_lag (`PRIMARY`)
- **DON'T:** NEVER design Raft-backed leader workflows assuming an old leader stops executing the instant a new leader wins a majority vote.
- **WHEN:** During network partitions, asymmetric link drops, or delayed heartbeats when a follower bumps the term and wins an election.
- **WHY:** Raft enforces at most one leader per term rather than at any real-time instant; an isolated or partitioned old leader will not step down until it receives a higher term number, leaving a window where two leaders concurrently believe they are active.
- **PROOF:** Sigmoid Vedanta Technologies (ARC-402-M2-Lesson-04) breakdown of Raft leader election mechanics: "One leader per term. Not one leader at any moment. An old leader only steps down when it hears of a higher term." ([source](https://www.youtube.com/watch?v=24SWdeRHHf0))

### `DB-242` — raft_election_timeout_randomization (`PRIMARY`)
- **DON'T:** NEVER configure identical, unrandomized election timeouts across Raft consensus nodes.
- **WHEN:** When configuring heartbeat and election timers on a Raft cluster that must elect a new leader quickly after leader loss.
- **WHY:** Without randomized jitter, followers time out simultaneously, bump the term, vote for themselves, and repeatedly split the vote so no candidate reaches a majority, stalling cluster leader election for over 10 seconds instead of a few hundred milliseconds.
- **PROOF:** Sigmoid Vedanta Technologies (ARC-402-M2-Lesson-04) quoting page 15 of the Raft paper: without randomness, elections consistently took longer than 10 seconds due to split votes, whereas adding 5 milliseconds of randomness cut median downtime to 287 milliseconds. ([source](https://www.youtube.com/watch?v=24SWdeRHHf0))

### `DB-243` — raft_even_voter_quorum_sizing (`PRIMARY`)
- **DON'T:** NEVER deploy an even number of consensus voting members (such as 4 voters instead of 3) expecting higher fault tolerance.
- **WHEN:** When sizing or scaling voter counts in a Raft or etcd cluster to improve availability against node failures.
- **WHY:** Because a Raft majority requires floor(N/2) + 1 votes, scaling from 3 to 4 voters raises the quorum from 2 to 3 while still surviving only 1 node loss, increasing both failure surface and coordination overhead with zero gain in fault tolerance.
- **PROOF:** Sigmoid Vedanta Technologies (ARC-402-M2-Lesson-04) citing etcd's odd-member guidance: 3 voters require 2 and survive 1 loss, 4 voters require 3 and still survive only 1 loss, and 5 voters are needed to survive 2 losses. ([source](https://www.youtube.com/watch?v=24SWdeRHHf0))

### `DB-244` — cross_region_orchestrator_failover (`PRIMARY`)
- **DON'T:** NEVER span an automated Raft failover quorum across geographic regions when the application tier cannot handle cross-region primary shifts.
- **WHEN:** When placing Raft-based database failover managers like MySQL Orchestrator across multiple data centers and public cloud sites.
- **WHY:** A brief WAN or optical link interruption isolating one site allows the remaining two sites to form a majority quorum and promote new primaries in another region; when the link recovers, applications immediately route writes to the remote primaries and break.
- **PROOF:** Sigmoid Vedanta Technologies (ARC-402-M2-Lesson-04) citing GitHub's October 21, 2018 outage: a 43-second optical cut isolated the main East DC, allowing US West Coast and East public cloud Orchestrator nodes to form a 2-of-3 quorum, fail over MySQL primaries to West Coast, and disrupt write traffic on reconnect. ([source](https://www.youtube.com/watch?v=24SWdeRHHf0))

### `DB-245` — couchbase_durability_none_linearizability (`PRIMARY`)
- **DON'T:** DO NOT rely on Couchbase's none durability level (the pre-6.5.0 default for KV operations) when workloads require real-time linearizability.
- **WHEN:** When configuring durability levels or migrating legacy Couchbase key-value workloads that assume strong real-time consistency.
- **WHY:** The none durability level trades real-time guarantees for high availability, scalability, and low latency, providing only sequential consistency; under concurrency or faults, operations are not bound to real-time ordering across clients.
- **PROOF:** Couchbase engineering (Richard Dimelo and Assad, CBConnect21) explaining that prior to Couchbase Server 6.5.0 all KV operations used the none durability level, which provides sequential consistency rather than linearizability. ([source](https://www.youtube.com/watch?v=QZsM7M9hIhY))

### `DB-247` — jepsen_single_client_blindspot (`PRIMARY`)
- **DON'T:** NEVER validate distributed database consistency guarantees using single-client sequential tests or fault-free clusters.
- **WHEN:** When testing whether a distributed database upholds its advertised consistency contract under production-like stress.
- **WHY:** Single-threaded tests reinforce false variable-like intuition and mask replication races; consistency violations only emerge under concurrent multi-client workloads combined with nemesis-induced faults such as network partitions and disk or node failures.
- **PROOF:** Couchbase engineering (Assad, CBConnect21) on Jepsen testing methodology: firing highly concurrent randomized KV/CAS workloads across logically single-threaded clients while a nemesis injects network partitions and node/disk failures. ([source](https://www.youtube.com/watch?v=QZsM7M9hIhY))

### `DB-248` — jepsen_checker_rval_realtime_mismatch (`PRIMARY`)
- **DON'T:** DO NOT verify a consistency history without enforcing both real-time ordering and single-threaded datatype laws (Rval) via checkers like Knossos or Elle.
- **WHEN:** When analyzing recorded concurrent read, write, compare-and-swap (CAS), or transactional histories in Jepsen tests.
- **WHY:** Using a weaker sequential checker or omitting Rval datatype validation lets illegal state transitions—such as a CAS(2, 4) succeeding on value 5—or backward-in-time linearization points pass verification as seemingly valid histories.
- **PROOF:** Couchbase engineering (Assad, CBConnect21) contrasting Knossos (linearizability: Single Order + Real-Time + Rval) and Elle (transactional consistency) against the per-register seq checker, illustrating how David's CAS(2, 4) after reading 5 violates Rval. ([source](https://www.youtube.com/watch?v=QZsM7M9hIhY))

### `DB-251` — mongodb_write_durability (`PRIMARY`)
- **DON'T:** DO NOT rely on MongoDB's default write concern (`w: 1`) for any data that must survive a primary failover.
- **WHEN:** Writing to a MongoDB replica set or sharded cluster where primary stepdowns or network partitions can occur.
- **WHY:** With the default single-node acknowledgement (`w: 1`), MongoDB acknowledges writes to clients before replicating them to secondaries; if the primary steps down or is partitioned before replication completes, those acknowledged writes are rolled back and permanently lost.
- **PROOF:** Jepsen analysis of MongoDB 4.2.6 (and 3.6.4) by Kyle Kingsbury, citing MongoDB's rollback documentation and test runs showing committed updates lost under any write concern weaker than `majority`. ([source](https://jepsen.io/analyses/mongodb-4.2.6))

### `DB-252` — mongodb_read_isolation (`PRIMARY`)
- **DON'T:** DO NOT assume MongoDB's default read concern prevents applications from reading uncommitted or later-aborted state.
- **WHEN:** Querying MongoDB documents without explicitly setting `readConcern` to `"majority"` or `"linearizable"`.
- **WHY:** MongoDB's default isolation level is read uncommitted, so readers can observe writes that have not been committed to a majority of nodes and will later be discarded or rolled back during a primary stepdown.
- **PROOF:** Jepsen analysis of MongoDB 4.2.6 by Kyle Kingsbury, quoting MongoDB's read isolation consistency docs ("Read uncommitted is the default isolation level") and observing aborted reads during partitions. ([source](https://jepsen.io/analyses/mongodb-4.2.6))

### `DB-253` — mongodb_causal_consistency (`PRIMARY`)
- **DON'T:** DO NOT enable MongoDB causal client sessions and expect causal consistency without setting both `readConcern: "majority"` and `writeConcern: "majority"`.
- **WHEN:** Using MongoDB client sessions to enforce causal ordering across sequences of reads and writes.
- **WHY:** Because MongoDB defaults to single-node writes (`w: 1`) and read-uncommitted reads, causal sessions fail to preserve causal consistency by default unless users explicitly configure `majority` (or higher) for both read and write concern.
- **PROOF:** Jepsen analysis of MongoDB 4.2.6 (referencing the 3.6.4 evaluation and MongoDB's updated isolation documentation) by Kyle Kingsbury. ([source](https://jepsen.io/analyses/mongodb-4.2.6))

### `DB-254` — mongodb_linearizability (`PRIMARY`)
- **DON'T:** DO NOT expect single-document linearizability in a sharded MongoDB cluster unless both `readConcern: "linearizable"` and `writeConcern: "majority"` are enabled.
- **WHEN:** Executing single-document reads, writes, and compare-and-set operations against sharded MongoDB collections across failovers or partitions.
- **WHY:** Any write concern weaker than `majority` allows acknowledged writes to be rolled back on primary stepdown, while any read concern weaker than `linearizable` permits stale reads from partitioned or lagging primaries, breaking linearizability.
- **PROOF:** Jepsen analysis of MongoDB 4.2.6 (Section 2 & 4.1, summarizing sharded collection tests from 3.6.4) by Kyle Kingsbury. ([source](https://jepsen.io/analyses/mongodb-4.2.6))

### `DB-255` — mongodb_transaction_safety (`PRIMARY`)
- **DON'T:** NEVER assume database-level or collection-level `readConcern` settings carry over into MongoDB multi-document transactions.
- **WHEN:** Wrapping operations in MongoDB's session/transaction API on a database or collection handle that already specifies `readConcern: "linearizable"` or `"majority"`.
- **WHY:** MongoDB transaction operations use the transaction-level read concern and silently ignore read concerns configured at the database or collection level, downgrading safety inside the transaction and exposing rolled-back or non-linearizable writes under network partitions.
- **PROOF:** Jepsen analysis of MongoDB 4.2.6 (Section 4.1) by Kyle Kingsbury: wrapping single operations in transactions on a client handle configured with `readConcern: "linearizable"` and `writeConcern: "majority"` caused document 555's list `[1 2 3 5 4 6 7]` to reset to `[]` and lose acknowledged writes during a network partition. ([source](https://jepsen.io/analyses/mongodb-4.2.6))

### `DB-256` — mongodb_snapshot_isolation (`PRIMARY`)
- **DON'T:** NEVER configure `readConcern: "snapshot"` on a MongoDB transaction without also setting `writeConcern: "majority"` at commit.
- **WHEN:** Running MongoDB multi-document transactions where transaction-level and session-level write concerns are left unset (defaulting to client `w: 1`).
- **WHY:** If a transaction does not commit with `writeConcern: "majority"`, MongoDB's `readConcern: "snapshot"` provides no guarantee that reads came from a snapshot of majority-committed data, allowing divergent timelines and aborted reads during network partitions.
- **PROOF:** Jepsen analysis of MongoDB 4.2.6 (Section 4.1) by Kyle Kingsbury, citing MongoDB's transactions documentation and test runs where omitted transaction/session write concerns fell back to `w: 1`. ([source](https://jepsen.io/analyses/mongodb-4.2.6))

### `DB-257` — mongodb_snapshot_isolation (`PRIMARY`)
- **DON'T:** DO NOT omit `writeConcern: "majority"` on read-only MongoDB transactions that specify `readConcern: "snapshot"`.
- **WHEN:** Executing read-only multi-operation transactions or consistent reporting queries in MongoDB with `readConcern: "snapshot"`.
- **WHY:** MongoDB's `readConcern: "snapshot"` only guarantees reading a majority-committed snapshot if the transaction commits with `writeConcern: "majority"`—even when the transaction performs zero writes; omitting it exposes reads to aborted writes and divergent timelines under partitions.
- **PROOF:** Jepsen analysis of MongoDB 4.2.6 (Section 4.1) by Kyle Kingsbury: single-operation read transactions using only `readConcern: "snapshot"` observed divergent timelines (`[1 5 6]` followed by `[]` then `[3 7]`) and aborted reads on document 77 during a network partition. ([source](https://jepsen.io/analyses/mongodb-4.2.6))

### `DB-258` — mongodb_transaction_retries (`PRIMARY`)
- **DON'T:** DO NOT run MongoDB 4.2.6 in production expecting snapshot isolation—even with `readConcern: "snapshot"` and `writeConcern: "majority"`—without patching to 4.2.8+.
- **WHEN:** Deploying sharded MongoDB 4.2.6 clusters with multi-document transactions configured at the strongest read (`snapshot`) and write (`majority`) concern levels.
- **WHY:** A bug in MongoDB 4.2.6's transaction retry mechanism violated snapshot isolation even under `readConcern: "snapshot"` and `writeConcern: "majority"`, causing read skew, cyclic information flow, duplicate writes, and internal consistency failures.
- **PROOF:** Jepsen analysis of MongoDB 4.2.6 (Summary and 2020-05-26 update) by Kyle Kingsbury, observing read skew, cyclic information flow, duplicate writes, and internal consistency violations traced by MongoDB to a transaction retry bug patched in 4.2.8. ([source](https://jepsen.io/analyses/mongodb-4.2.6))

### `DB-259` — snapshot_isolation_anomalies (`PRIMARY`)
- **DON'T:** NEVER equate Snapshot Isolation ("full ACID" transactions) with serializability or assume it prevents write skew across disjoint records.
- **WHEN:** Enforcing cross-document or multi-row application invariants in databases whose strongest transactional model is Snapshot Isolation (such as MongoDB or PostgreSQL `REPEATABLE READ`).
- **WHY:** Under Snapshot Isolation, concurrent transactions with non-intersecting write sets can commit without observing each other's modifications (write skew), and read-only transactions can observe nonserializable state, breaking application integrity constraints even without faults.
- **PROOF:** Jepsen analysis of MongoDB 4.2.6 (Section 2.1 & 4.2) by Kyle Kingsbury, citing Berenson et al. (1995) on application integrity violations via write skew and Fekete, O'Neil, & O'Neil (2004) on nonserializable read-only transactions under snapshot isolation. ([source](https://jepsen.io/analyses/mongodb-4.2.6))

### `DB-260` — postgresql_isolation_levels (`PRIMARY`)
- **DON'T:** DO NOT rely on PostgreSQL's `REPEATABLE READ` isolation level to prevent anti-dependency cycles (`G2-item`) or write skew anomalies.
- **WHEN:** Running concurrent PostgreSQL transactions at `REPEATABLE READ` that read one row/key and write another with disjoint write sets.
- **WHY:** PostgreSQL implements `REPEATABLE READ` as Snapshot Isolation rather than true serializability or formal Adya repeatable read; while it stops dirty/aborted/stale reads, transactions with disjoint write sets generate frequent `G2-item` anti-dependency cycles (`rw` + `wr` + `rw`).
- **PROOF:** Jepsen analysis of PostgreSQL 12.3 (Section 3.1) by Kyle Kingsbury using Elle, measuring roughly 140 `G2-item` anti-dependency cycles per minute under PostgreSQL `REPEATABLE READ`. ([source](https://jepsen.io/analyses/postgresql-12.3))

### `DB-261` — postgresql_ssi_conflict_detection (`PRIMARY`)
- **DON'T:** NEVER trust PostgreSQL `SERIALIZABLE` on unpatched versions 9.5.22, 10.13, 11.8, 12.3, or 13 when transactions insert and concurrently update rows.
- **WHEN:** Running `SERIALIZABLE` workloads on unpatched PostgreSQL (pre-August 13, 2020 minor release) involving three concurrent transactions where at least one newly inserted row is involved in a read-write conflict.
- **WHY:** PostgreSQL's SSI conflict detection could attribute both the original and updated tuple versions to the updating transaction's XID instead of the creator XID, missing the dangerous `rw` structure and allowing non-serializable `G2-item` cycles (Simple Write Skew and Batch Processing) to commit.
- **PROOF:** Jepsen analysis of PostgreSQL 12.3 (Section 3.2) by Kyle Kingsbury and root-cause patch by Peter Geoghegan, showing a 9-year-old SSI XID conflict-tracking bug reproducing `G2-item` cycles under normal operation without crashes across PostgreSQL 9.5.22–13. ([source](https://jepsen.io/analyses/postgresql-12.3))

### `DB-262` — transactional_isolation_analysis (`PRIMARY`)
- **DON'T:** DO NOT exclude read-only transactions when analyzing or testing whether a workload is serializable under Snapshot Isolation or SSI.
- **WHEN:** Verifying transactional correctness or designing concurrency tests for OLTP read-write queries running alongside reporting or batch read-only transactions.
- **WHY:** Even when all read-write transactions are serializable on their own, a concurrent read-only transaction can observe the effects of some logically prior transactions while missing others across two adjacent `rw` anti-dependencies, completing a non-serializable `G2-item` cycle.
- **PROOF:** Jepsen analysis of PostgreSQL 12.3 (Section 3.2, "Batch Processing" cycle) by Kyle Kingsbury, where read-write transactions were serializable alone and a concurrent read-only transaction was required to form the `G2-item` cycle. ([source](https://jepsen.io/analyses/postgresql-12.3))

### `DB-264` — raft_linearizable_reads (`PRIMARY`)
- **DON'T:** NEVER serve Raft leader read requests locally without threading them through consensus or verifying leadership via a quorum check.
- **WHEN:** Implementing or configuring read paths on a Raft-backed key-value store like etcd where linearizable reads are required.
- **WHY:** An isolated or deposed leader that has not yet detected a newer leader election will answer reads from stale local state, returning values from the past and silently violating linearizability.
- **PROOF:** Kyle Kingsbury (Jepsen) analysis of etcd 3.4.3 (referencing etcd 0.4.1), where local leader reads without consensus checks caused stale reads by default until quorum reads and linearizable-by-default v3 API behavior were added. ([source](https://jepsen.io/analyses/etcd-3.4.3))

### `DB-265` — distributed_locking_fencing (`PRIMARY`)
- **DON'T:** DO NOT use etcd distributed locks alone to guard external or uncoupled state without a fencing token or storage-level transaction check.
- **WHEN:** Coordinating concurrent read-modify-write updates across multiple processes when the target resource is not atomically coupled to the etcd lock key.
- **WHY:** Asynchronous systems must expire lock leases for liveness; a paused or slow client loses its lease while still running, letting a second client acquire the lock or causing delayed in-flight messages to overwrite newer writes—losing ~18% of acknowledged updates in Jepsen tests.
- **PROOF:** Kyle Kingsbury (Jepsen) analysis of etcd 3.4.3 ('Locks Aren't Real'), where 5 concurrent processes using 2-second etcd lease TTLs with process pauses every 5 seconds lost ~18% of acknowledged updates to an in-memory set. ([source](https://jepsen.io/analyses/etcd-3.4.3))

### `DB-266` — lease_based_lock_implementation (`PRIMARY`)
- **DON'T:** NEVER grant lock ownership to a waiting client after the previous holder releases without re-checking that the waiter's lease is still valid.
- **WHEN:** Implementing lease-backed distributed lock queues in coordination services like etcd where clients block waiting for an existing lock to be released.
- **WHY:** If the waiting client's lease expires while it is blocked waiting for release, failing to re-verify lease validity upon release notifies the client that it holds the lock even though its lease is dead, allowing another client to acquire the same lock simultaneously.
- **PROOF:** Kyle Kingsbury (Jepsen) analysis of etcd 3.4.3, documenting an internal etcd server bug where a client that lost its lease while waiting for lock release was still told it held the lock. ([source](https://jepsen.io/analyses/etcd-3.4.3))

### `DB-267` — etcd_lease_ttl_tuning (`PRIMARY`)
- **DON'T:** DO NOT rely on 1-, 2-, or 3-second lease TTLs for etcd locks to maintain mutual exclusion even in healthy clusters.
- **WHEN:** Configuring lease lifetimes for etcd distributed mutexes across concurrent clients in production clusters, even without network partitions or crashes.
- **WHY:** With 1-, 2-, or 3-second TTLs, normal client heartbeat/keepalive timing variance causes leases to expire prematurely while clients continue executing, reliably producing concurrent lock ownership and mutex violations within minutes even in fault-free clusters.
- **PROOF:** Kyle Kingsbury (Jepsen) analysis of etcd 3.4.3, demonstrating that 1-, 2-, and 3-second lease TTLs consistently failed to provide mutual exclusion after only a few minutes of testing even in healthy clusters. ([source](https://jepsen.io/analyses/etcd-3.4.3))

### `DB-268` — etcd_watch_revision_indexing (`PRIMARY`)
- **DON'T:** NEVER pass start_revision=0 to an etcd 3.x watch expecting to stream a key's history from the very first revision.
- **WHEN:** Initiating an etcd key watch intended to observe every historical update to a key starting from cluster initialization.
- **WHY:** etcd revisions begin at 1 rather than 0, and passing revision 0 undocumentedly instructs the server to begin streaming from its current revision plus one, silently skipping all earlier revisions instead of replaying from the start.
- **PROOF:** Kyle Kingsbury (Jepsen) analysis of etcd 3.4.3 ('Watching With Revision 0'), showing that requesting revision 0 begins watching at current server revision + 1 whereas revision 1 yields all changes. ([source](https://jepsen.io/analyses/etcd-3.4.3))

### `DB-271` — redis_async_replication_durability (`PRIMARY`)
- **DON'T:** NEVER treat Redis Sentinel, Redis Cluster, or Redis WAIT as strongly consistent or safe against losing acknowledged writes during partitions.
- **WHEN:** Deploying Redis as a system of record where acknowledged client writes must survive network partitions or automatic primary failovers.
- **WHY:** Sentinel and Redis Cluster replicate asynchronously and resolve split-brains via last-failover-wins, overwriting old primary state and discarding acknowledged writes (especially from clients in minority partitions), while WAIT does not provide overall strong consistency.
- **PROOF:** Kyle Kingsbury (Jepsen) analysis of Redis-Raft 1b3fbf6 ('Existing Replication Mechanisms'), documenting acknowledged write loss in Sentinel and Cluster and citing Redis-Raft docs that WAIT does not make the system strongly consistent. ([source](https://jepsen.io/analyses/redis-raft-1b3fbf6))

### `DB-272` — redis_enterprise_acid_limits (`PRIMARY`)
- **DON'T:** DO NOT rely on Redis Enterprise's 'full ACID' claim while replication is enabled, per-write fsync is disabled, or transaction rollback is needed.
- **WHEN:** Evaluating Redis Enterprise with MULTI/EXEC/WAIT/WATCH for transactional workloads requiring strict durability and failure atomicity.
- **WHY:** Redis Labs clarified that ACID properties only hold when replication is disabled and the write-ahead log is set to fsync on every write, and there is no rollback mechanism when transactions fail—leaving replicated or un-fsynced setups exposed to lost updates.
- **PROOF:** Kyle Kingsbury (Jepsen) analysis of Redis-Raft 1b3fbf6 (Section 1.1), reporting Redis Labs' undocumented limitations on Redis Enterprise's 'full ACID' claim. ([source](https://jepsen.io/analyses/redis-raft-1b3fbf6))

### `DB-273` — raft_command_interception (`PRIMARY`)
- **DON'T:** NEVER unwrap and apply committed Raft commands back through the same command interception path without an explicit re-entrancy guard.
- **WHEN:** Implementing a consensus wrapper layer (such as Redis-Raft) that intercepts client commands, wraps them as Raft log entries, and unwraps them to apply locally.
- **WHY:** Without a re-entrancy check, an unwrapped committed command is re-intercepted as a new client command—causing infinite Raft log replication loops in follower-proxy mode, or causing non-proxy followers to reject committed log entries so newly elected leaders come online empty and lose all committed data on any failover.
- **PROOF:** Kyle Kingsbury (Jepsen) analysis of Redis-Raft 1b3fbf6 (Issues #13 and #14), where missing re-entrancy checks caused infinite log-ballooning loops under follower-proxy=yes and total data loss on any failover without follower proxies. ([source](https://jepsen.io/analyses/redis-raft-1b3fbf6))

### `DB-274` — raft_membership_joint_consensus (`PRIMARY`)
- **DON'T:** NEVER exclude any membership-change log type (such as RAFT_LOGTYPE_REMOVE_NODE) from the set of Raft voting configuration changes.
- **WHEN:** Implementing online dynamic cluster membership changes (adding or removing nodes) via joint consensus in a Raft consensus library.
- **WHY:** If node-removal log entries bypass joint-consensus quorum confirmation, an isolated leader during a partition or pause can unilaterally remove every peer, become a single-node cluster, and accept divergent writes—splitting an n-node cluster into n independent split-brain clusters.
- **PROOF:** Kyle Kingsbury (Jepsen) analysis of Redis-Raft 1b3fbf6 (Issue #17), where omitting RAFT_LOGTYPE_REMOVE_NODE from voting configuration changes allowed isolated leaders to evict all peers and split into n diverging clusters. ([source](https://jepsen.io/analyses/redis-raft-1b3fbf6))

### `DB-275` — raft_leader_election_noop (`PRIMARY`)
- **DON'T:** DO NOT allow a newly elected Raft leader to serve operations without first appending and committing a leader no-op log entry.
- **WHEN:** Implementing or integrating a Raft consensus library to back a linearizable state machine like Redis-Raft.
- **WHY:** Without a no-op log entry upon election to establish what prior entries are committed across the cluster, newly started nodes can return empty reads ([]) for populated keys and healthy fault-free clusters can return stale reads seconds after a completed write.
- **PROOF:** Kyle Kingsbury (Jepsen) analysis of Redis-Raft 1b3fbf6 (Issues #18 and #19), where missing leader no-op entries caused freshly started nodes to read `[]` and healthy clusters to return stale reads 3.25 seconds after an append completed. ([source](https://jepsen.io/analyses/redis-raft-1b3fbf6))

### `DB-276` — raft_follower_proxy_scheduling (`PRIMARY`)
- **DON'T:** NEVER let unbounded follower-proxied client commands share an un-timed blocking path with Raft protocol messages alongside aggressive election timeouts.
- **WHEN:** Running a Raft-replicated server with follower-to-leader request proxying enabled under normal production latency jitter.
- **WHY:** After a leadership change, proxied commands cause head-of-line blocking that stalls internal Raft messages indefinitely while aggressive timeouts trigger frequent spurious elections, causing healthy sub-millisecond clusters to return NOLEADER or hang new connections for hundreds of seconds.
- **PROOF:** Kyle Kingsbury (Jepsen) analysis of Redis-Raft 1b3fbf6 (Issue #21), where healthy clusters under sub-millisecond latencies returned spurious NOLEADER for hundreds of seconds until proxy command timeouts and relaxed election timeouts were added. ([source](https://jepsen.io/analyses/redis-raft-1b3fbf6))

### `DB-277` — raft_error_semantics_aborted_reads (`PRIMARY`)
- **DON'T:** NEVER return a definite-failure error code like NOLEADER for a write that may already be replicated or pending in the Raft log.
- **WHEN:** Handling leadership transitions, network partitions, or node crashes while client writes are in flight in a Raft datastore.
- **WHY:** Callers treat NOLEADER as proof that the operation did not take effect; if the entry survives in the Raft log and commits under a subsequent leader, later transactions observe the supposedly failed write, producing aborted reads that break retry safety.
- **PROOF:** Kyle Kingsbury (Jepsen) analysis of Redis-Raft 1b3fbf6 (Issue #23, 'Aborted Reads With NOLEADER'), where append transaction T1 failed with NOLEADER yet later read T2 observed T1's appended value committed. ([source](https://jepsen.io/analyses/redis-raft-1b3fbf6))

### `DB-279` — distributed_sql_strict_serializability (`PRIMARY`)
- **DON'T:** DO NOT assume single-key Raft linearizability or "no stale reads" marketing claims guarantee global strict serializability across multi-key transactions.
- **WHEN:** When executing causally unrelated transactions across disjoint keys or multiple Raft consensus groups in an HLC-based distributed SQL database like CockroachDB.
- **WHY:** Reads bypass Raft via time-based leader leases and HLC timestamps only enforce real-time ordering on overlapping keys, so a concurrent reader (T3) can observe a later comment C2 while missing an earlier completed insert C1 on another key.
- **PROOF:** Kyle Kingsbury (Jepsen) analysis of CockroachDB beta-20160829, Sections 1 & 2.5 ("Comments" test interleaving T1, T2, and T3). ([source](https://jepsen.io/analyses/cockroachdb-beta-20160829))

### `DB-280` — distributed_sql_client_routing (`PRIMARY`)
- **DON'T:** DO NOT route a single client's sequential multi-key writes through stateless load balancers to different nodes if readers expect real-time causal visibility.
- **WHEN:** When an application relies on sequential consistency in an HLC-based database where sequential ordering across tables holds only for sticky client connections.
- **WHY:** CockroachDB only guarantees sequential consistency when clients remain sticky to the same server; load-balancing consecutive transactions (e.g., posting comment C1 then correction C2) to different nodes lets readers observe C2 without C1.
- **PROOF:** Kyle Kingsbury (Jepsen) analysis of CockroachDB beta-20160829, Sections 2.3 ("Sequential") and 2.5 ("Comments"). ([source](https://jepsen.io/analyses/cockroachdb-beta-20160829))

### `DB-281` — hybrid_logical_clock_synchronization (`PRIMARY`)
- **DON'T:** NEVER allow inter-node clock skew to exceed CockroachDB's 250 ms clock-offset threshold in production clusters.
- **WHEN:** When operating a hybrid-logical-clock distributed SQL cluster on commodity hardware with semi-synchronized wall clocks.
- **WHY:** When clock offset exceeds the 250 ms threshold, nodes suffer stale reads and transactional consistency anomalies before the internal clock synchronization estimator detects the drift and shuts affected nodes down.
- **PROOF:** Kyle Kingsbury (Jepsen) analysis of CockroachDB beta-20160829, Sections 2 & 2.1 ("Register" test showing linearizability violations and stale reads above the 250 ms threshold). ([source](https://jepsen.io/analyses/cockroachdb-beta-20160829))

### `DB-282` — distributed_sql_timestamp_layering (`PRIMARY`)
- **DON'T:** DO NOT generate SQL-layer transaction timestamps independently of the underlying transactional KV layer's HLC timestamps.
- **WHEN:** When implementing or layering a distributed SQL query engine over a Raft-backed key-value transaction protocol.
- **WHY:** Decoupling SQL transaction timestamps from underlying KV timestamps breaks causal timestamp ordering across reads and writes, producing consistency anomalies until SQL timestamps are derived directly from KV timestamps.
- **PROOF:** Kyle Kingsbury (Jepsen) analysis of CockroachDB beta-20160829, Section 2 ("Tests"), noting Cockroach Labs' own Jepsen finding on SQL vs. KV timestamp derivation. ([source](https://jepsen.io/analyses/cockroachdb-beta-20160829))

### `DB-283` — hybrid_logical_clock_synchronization (`PRIMARY`)
- **DON'T:** DO NOT rely on a passive or insufficiently aggressive clock-offset detection algorithm to guard HLC transaction safety.
- **WHEN:** When running distributed transactions whose isolation and single-key linearizability depend on bounded wall-clock drift across nodes.
- **WHY:** If nodes fail to detect and halt rapidly once clock skew approaches unsafe bounds, they continue serving leader-leased reads and committing transactions with invalid timestamps, permitting stale reads and serializability violations.
- **PROOF:** Kyle Kingsbury (Jepsen) analysis of CockroachDB beta-20160829, Section 2 ("Tests"), reporting that Cockroach Labs' initial clock-offset detector was insufficiently aggressive. ([source](https://jepsen.io/analyses/cockroachdb-beta-20160829))

### `DB-284` — jepsen_snapshot_isolation (`PRIMARY`)
- **DON'T:** DO NOT deploy MariaDB with Galera or Percona XtraDB Cluster assuming it enforces snapshot isolation on concurrent read/write balance transfers.
- **WHEN:** When running multi-row account transfers concurrently with full-table read transactions that require conservation of aggregate sums.
- **WHY:** Jepsen's bank test (random transfers paired with concurrent full-table balance reads) proved that neither MariaDB with Galera nor Percona XtraDB Cluster actually provides snapshot isolation, breaking total balance invariants.
- **PROOF:** Kyle Kingsbury (Jepsen) analysis of CockroachDB beta-20160829, Section 2.2 ("Bank"), referencing the Galera and Percona XtraDB Cluster snapshot isolation test failures. ([source](https://jepsen.io/analyses/cockroachdb-beta-20160829))

### `DB-285` — distributed_systems_verification (`PRIMARY`)
- **DON'T:** NEVER treat passing bank, sequential, or single-pattern G2 anti-dependency tests as proof of general serializability.
- **WHEN:** When validating a distributed database's transactional isolation guarantees using targeted Jepsen test suites.
- **WHY:** CockroachDB beta-20160829 passed register, bank, sequential, and predicate-G2 anti-dependency tests while still failing the closely related monotonic workload with double-applied transactions and a serializability violation.
- **PROOF:** Kyle Kingsbury (Jepsen) analysis of CockroachDB beta-20160829, Sections 2, 2.3, and 2.4 (register, bank, sequential, and predicate G2 passed while monotonic exposed double-apply and serializability bugs). ([source](https://jepsen.io/analyses/cockroachdb-beta-20160829))

### `DB-286` — percolator_optimistic_concurrency (`PRIMARY`)
- **DON'T:** NEVER leave TiDB's transaction auto-retry mechanisms enabled in versions 2.1.7 through 3.0.0-beta.1-40.
- **WHEN:** When running concurrent read-write transactions expecting snapshot isolation in TiDB clusters prior to 3.0.0-rc.2.
- **WHY:** When a transaction conflicts, TiDB's two auto-retry mechanisms blindly re-apply updates against newer state without re-evaluating prior reads, breaking snapshot isolation and causing read skew and lost updates by default.
- **PROOF:** Kyle Kingsbury (Jepsen) analysis of TiDB 2.1.7, Summary (auto-retry caused read skew and lost updates by default until disabled in 2.1.8 and 3.0.0-rc.2). ([source](https://jepsen.io/analyses/tidb-2.1.7))

### `DB-287` — jepsen_snapshot_isolation (`PRIMARY`)
- **DON'T:** DO NOT rely on TiDB's SELECT ... FOR UPDATE statement alone to completely eliminate all write skew anomalies.
- **WHEN:** When enforcing multi-row invariants via explicit row locking under TiDB's snapshot isolation model.
- **WHY:** Jepsen analysis showed that TiDB's SELECT ... FOR UPDATE only mostly, not entirely, prevents write skew, leaving concurrent transactions still able to violate multi-key invariants under certain interleavings.
- **PROOF:** Kyle Kingsbury (Jepsen) analysis of TiDB 2.1.7, Summary ("TiDB also supports a select ... for update statement which mostly, but not entirely, prevents write skew"). ([source](https://jepsen.io/analyses/tidb-2.1.7))

### `DB-288` — sql_isolation_semantics (`PRIMARY`)
- **DON'T:** DO NOT assume "REPEATABLE READ" in MySQL or TiDB prevents all phantoms or provides identical isolation semantics across both engines.
- **WHEN:** When migrating MySQL workloads to TiDB or relying on documentation equating Repeatable Read with phantom-free Snapshot Isolation.
- **WHY:** MySQL's Repeatable Read is actually Monotonic Atomic View (allowing lost updates, read skew, and predicate-many-preceders), while TiDB's Snapshot Isolation only blocks ANSI anomaly A3 phantoms and still allows preventative P3 phantoms.
- **PROOF:** Kyle Kingsbury (Jepsen) analysis of TiDB 2.1.7, Section 1.1 ("Consistency"), citing Berenson et al. and PingCAP engineers confirming TiDB allows some phantoms. ([source](https://jepsen.io/analyses/tidb-2.1.7))

### `DB-290` — distributed_sql_startup_sequencing (`PRIMARY`)
- **DON'T:** NEVER restart TiDB, TiKV, and Placement Driver (PD) processes simultaneously or out of dependency order, nor let init supervisors tight-loop restart TiKV.
- **WHEN:** When bootstrapping a fresh TiDB cluster or recovering nodes after an outage or network partition.
- **WHY:** Unlike running TiKV nodes that retry PD indefinitely, newly started TiKV nodes only retry PD a finite number of times before crashing—and TiDB crashes if TiKV regions or binlog pumps aren't registered—causing init systems to mark services broken and leaving clusters unusable.
- **PROOF:** Kyle Kingsbury (Jepsen) analysis of TiDB 2.1.7, Section 3.1 ("Crashes on Startup", issues #4500, #10495, #10240, and won't-fix #10470). ([source](https://jepsen.io/analyses/tidb-2.1.7))

### `DB-291` — distributed_sql_ddl_propagation (`PRIMARY`)
- **DON'T:** DO NOT assume a successful CREATE TABLE statement in a newly bootstrapped TiDB cluster guarantees immediate table existence for subsequent inserts.
- **WHEN:** When executing automated schema DDL followed immediately by inserts shortly after bootstrapping TiDB 2.1.7 through 3.0.0-beta.1.
- **WHY:** A bootstrap race condition (bug #10410) allows CREATE TABLE to return success while immediate INSERT queries fail with "table ... doesn't exist" before schema metadata finishes propagating.
- **PROOF:** Kyle Kingsbury (Jepsen) analysis of TiDB 2.1.7, Section 3.2 ("Created Tables May Not Exist", bug #10410 on `create table cats`). ([source](https://jepsen.io/analyses/tidb-2.1.7))

### `DB-292` — distributed_storage_replication_bootstrap (`PRIMARY`)
- **DON'T:** DO NOT assume data acknowledged immediately after spinning up a fresh TiDB cluster is stored at the configured multi-node replication factor.
- **WHEN:** When writing data to a newly initialized TiDB cluster (including 3.0.0-rc.2) before Placement Driver finishes expanding replicas.
- **WHY:** By design, TiDB initializes the starting region (and regions split from it) with only a single replica regardless of target replica configuration, so early acknowledged writes exist on only one node and are vulnerable to single-node loss until PD expands them.
- **PROOF:** Kyle Kingsbury (Jepsen) analysis of TiDB 2.1.7, Section 3.3 ("Under-Replicated Regions") and Summary ("reduced durability & fault tolerance in fresh clusters"). ([source](https://jepsen.io/analyses/tidb-2.1.7))

### `DB-293` — percolator_timestamp_oracle (`PRIMARY`)
- **DON'T:** DO NOT allow Placement Driver (PD) nodes to allocate pre-reserved TSO timestamp batches without CLOCK_MONOTONIC_RAW leader leases.
- **WHEN:** When batching Timestamp Oracle (TSO) allocations in Raft to avoid per-transaction Raft round-trips in Percolator-style distributed databases.
- **WHY:** Because a PD node reserves a batch of timestamps in one Raft operation and allocates them locally, a network partition producing two concurrent leaders would issue non-monotonic timestamps unless bounded by CLOCK_MONOTONIC_RAW leader leases.
- **PROOF:** Kyle Kingsbury (Jepsen) analysis of TiDB 2.1.7, Section 1 ("Background": PD timestamp batch reservation and CLOCK_MONOTONIC_RAW leader leases). ([source](https://jepsen.io/analyses/tidb-2.1.7))

### `DB-294` — jepsen_history_recording (`PRIMARY`)
- **DON'T:** NEVER treat a timed-out or indeterminate database response as a failed operation or close its invocation window in concurrency history recording.
- **WHEN:** When recording concurrent client histories or building verification models for distributed database operations over unreliable networks.
- **WHY:** A timed-out or indeterminate operation may have already committed or may still sit queued in the network and execute arbitrarily later, so closing its window or assuming failure hides real anomalies and corrupts dependency analysis.
- **PROOF:** Kyle Kingsbury (aphyr) in GOTO Conferences 'Jepsen 13 • YOW! 2020' explains that when a client receives a timeout or indeterminate response, Jepsen must leave the invocation open for all time because the write may already have happened or execute later from a network queue. ([source](https://www.youtube.com/watch?v=_TD31etxb_w))

### `DB-295` — transactional_cycle_detection (`PRIMARY`)
- **DON'T:** DO NOT run concurrency-exponential O(n!) serializability checkers on long fault-injection histories that retain crashed or timed-out invocations.
- **WHEN:** When checking transactional histories where crashed or timed-out operations remain open indefinitely and overlap with all subsequent client requests.
- **WHY:** Open crashed invocations stay concurrent with every later operation, stacking up unbounded combinations so O(n!) search explodes or stalls, whereas append-list cycle analysis (Elle) runs in O(n) linear time independent of concurrency.
- **PROOF:** Kyle Kingsbury (aphyr) in GOTO Conferences 'Jepsen 13 • YOW! 2020' contrasts O(n!) general serializability search—which stacks up combinations whenever processes crash and leave invocations lasting forever—with Elle's linear-time analysis that does not depend on concurrency. ([source](https://www.youtube.com/watch?v=_TD31etxb_w))

### `DB-296` — transactional_cycle_detection (`PRIMARY`)
- **DON'T:** DO NOT use opaque scalar overwrites (such as plain numbers) as the test data model when verifying transactional isolation via dependency graphs.
- **WHEN:** When building black-box consistency workloads to infer write-write, write-read, and read-write dependency cycles across concurrent transactions.
- **WHY:** Reading back scalar values like 5 and then 3 gives no way to determine which version came first, hiding the total version order needed to infer ww and rw edges and forcing checkers back into combinatorial O(n!) search.
- **PROOF:** Kyle Kingsbury (aphyr) in GOTO Conferences 'Jepsen 13 • YOW! 2020' demonstrates that plain numbers (observing 5 then 3) hide version order, whereas Elle's append-only lists let a single read recover the entire version order and all ww/wr/rw edges up to that read. ([source](https://www.youtube.com/watch?v=_TD31etxb_w))

### `DB-297` — transactional_cycle_detection (`PRIMARY`)
- **DON'T:** DO NOT append non-unique or reused values to test lists when using append-list workloads to reconstruct database version order.
- **WHEN:** When generating list-append operations in Elle-style consistency tests that infer transaction dependencies directly from observed list elements.
- **WHY:** Version-order recovery from a single read relies on each element mapping uniquely to the single append operation that placed it at the end of the list; duplicate elements break that bijection and make dependency attribution ambiguous.
- **PROOF:** Kyle Kingsbury (aphyr) in GOTO Conferences 'Jepsen 13 • YOW! 2020' specifies that Elle defines objects as lists modifiable only by appending a unique number to the end, because uniqueness plus tail-append allows exact backward reconstruction of which transaction produced each version. ([source](https://www.youtube.com/watch?v=_TD31etxb_w))

### `DB-298` — linearizability_verification (`PRIMARY`)
- **DON'T:** DO NOT declare a concurrent operation history linearizable solely because a valid sequential ordering exists if that ordering moves backwards in real time.
- **WHEN:** When evaluating concurrent read/write histories at the client-system boundary for real-time coherence (linearizability / strict serializability).
- **WHY:** A history can admit a causally valid sequential path that still violates real-time order by placing an operation before an earlier completed one; moving backwards in real time proves the system fails linearizability.
- **PROOF:** Kyle Kingsbury (aphyr) in GOTO Conferences 'Jepsen 13 • YOW! 2020' explains that checking real-time coherence requires finding a valid sequence that moves strictly forward in time—if the trace has to go backwards in time, the system may not be linearizable. ([source](https://www.youtube.com/watch?v=_TD31etxb_w))

### `DB-299` — distributed_database_guarantees (`PRIMARY`)
- **DON'T:** DO NOT assume distributed databases, queues, or coordination services preserve foreign-key referential integrity or monotonic read-your-writes visibility.
- **WHEN:** When building applications atop distributed storage, queues, or discovery/coordination primitives under concurrent access and network failures.
- **WHY:** Under common production faults, distributed systems fall into split-brain where nodes believe conflicting truths, break foreign-key constraints so referenced keys fail lookups, and exhibit transient anomalies where a written value cannot be read back until it later reappears.
- **PROOF:** Kyle Kingsbury (aphyr) in GOTO Conferences 'Jepsen 13 • YOW! 2020' cites real distributed database, queue, and discovery-service failures observed over seven years of Jepsen testing: split-brain divergence, broken foreign-key lookups, and writes that vanish on immediate read before later showing up. ([source](https://www.youtube.com/watch?v=_TD31etxb_w))

### `DB-300` — distributed_systems_fault_testing (`PRIMARY`)
- **DON'T:** DO NOT validate distributed database isolation or queue invariants solely on healthy, unperturbed clusters without active fault injection.
- **WHEN:** When testing whether a distributed database or coordination service upholds its advertised consistency guarantees under real-world operating conditions.
- **WHY:** Critical split-brain, stale-read, and cycle anomalies frequently remain dormant on quiet networks and only trigger when network partitions occur, node clocks shift, or processes are killed and paused mid-transaction.
- **PROOF:** Kyle Kingsbury (aphyr) in GOTO Conferences 'Jepsen 13 • YOW! 2020' describes pairing randomized Elle history generation with active chaos faults—cutting the network into partitions, skewing node clocks, killing processes, and pausing processes—to surface production-grade breaks. ([source](https://www.youtube.com/watch?v=_TD31etxb_w))

### `DB-301` — database_anomaly_auditing (`PRIMARY`)
- **DON'T:** DO NOT limit database correctness audits to textbook SQL anomalies while neglecting garbage reads, duplicate writes, non-total version orders, and intra-transaction causality checks.
- **WHEN:** When inspecting transactional histories or designing test oracles for real-world SQL and distributed databases.
- **WHY:** Real storage engines exhibit severe corruption modes absent from typical formalisms—including reading fabricated values nobody ever wrote, materializing a single write five or six times, diverging version histories with no total order, and transactions violating their own thread of causality.
- **PROOF:** Kyle Kingsbury (aphyr) in GOTO Conferences 'Jepsen 13 • YOW! 2020' details real anomalies caught by Elle outside standard formalisms: garbage reads, non-total version-order inconsistencies, single-transaction internal causality violations, and single writes showing up 5–6 times. ([source](https://www.youtube.com/watch?v=_TD31etxb_w))

### `DB-302` — single_node_sql_isolation (`PRIMARY`)
- **DON'T:** DO NOT skip isolation-level verification on a single-node SQL database on the assumption that concurrency anomalies require multi-node distribution.
- **WHEN:** When qualifying a single-node relational database installation (such as PostgreSQL) for strong transactional isolation under concurrent client workloads.
- **WHY:** Transaction-manager and lock/conflict-tracking bugs inside a single-node engine produce full anti-dependency cycles (G2-item) even on the simplest single-process installation with zero network partitioning.
- **PROOF:** Kyle Kingsbury (aphyr) in GOTO Conferences 'Jepsen 13 • YOW! 2020' ran Elle against the simplest possible single-node PostgreSQL 12.3 installation and still uncovered G2-item serializability violations. ([source](https://www.youtube.com/watch?v=_TD31etxb_w))

### `DB-304` — postgresql_isolation_levels (`PRIMARY`)
- **DON'T:** DO NOT rely on PostgreSQL REPEATABLE READ to prevent G2-item anti-dependency cycles (write skew) across concurrent transactions.
- **WHEN:** When enforcing multi-row or cross-object invariants in PostgreSQL using REPEATABLE READ isolation.
- **WHY:** PostgreSQL implements REPEATABLE READ as Snapshot Isolation; concurrent transactions can each read state predating the other's appends and commit a cycle of two rw anti-dependency edges (G2-item), violating Adya-Liskov repeatable read and breaking cross-key invariants.
- **PROOF:** Kyle Kingsbury (aphyr) in GOTO Conferences 'Jepsen 13 • YOW! 2020' demonstrates an Elle trace on PostgreSQL 12.3 REPEATABLE READ where one transaction reads y=[1,2] and appends x=8 while a concurrent transaction reads x=[4,5] and appends y=4,5, forming an illegal G2-item cycle. ([source](https://www.youtube.com/watch?v=_TD31etxb_w))

### `DB-305` — postgresql_serializable_ssi (`PRIMARY`)
- **DON'T:** NEVER assume PostgreSQL 12.3 SERIALIZABLE guarantees true serializability or prevents G2-item anti-dependency cycles without empirical cycle testing.
- **WHEN:** When running PostgreSQL 12.3 at SERIALIZABLE isolation expecting Serializable Snapshot Isolation (SSI) to enforce total transaction order.
- **WHY:** In Jepsen's testing of PostgreSQL 12.3 at SERIALIZABLE, SSI failed to abort dangerous-structure cycles and permitted G2-item anti-dependency cycles—meaning PostgreSQL delivered Strong Snapshot Isolation (Snapshot Isolation plus real-time order) rather than even repeatable read.
- **PROOF:** Kyle Kingsbury (aphyr) in GOTO Conferences 'Jepsen 13 • YOW! 2020' shows live PostgreSQL 12.3 SERIALIZABLE histories containing G2-item cycles (e.g., mutual empty reads before writes on X and Y), proving it behaved as Strong Snapshot Isolation rather than true serializability. ([source](https://www.youtube.com/watch?v=_TD31etxb_w))

### `DB-306` — serializable_snapshot_isolation (`PRIMARY`)
- **DON'T:** DO NOT test Serializable Snapshot Isolation (SSI) engines exclusively with direct two-transaction rw-rw write-skew pairs; include indirect cycles mixing wr and adjacent rw edges.
- **WHEN:** When verifying whether an SSI dangerous-structure detector properly aborts non-serializable transaction schedules.
- **WHY:** SSI works by detecting dangerous structures of two adjacent rw anti-dependency edges across concurrent transactions, and buggy conflict tracking can miss indirect multi-transaction cycles containing a wr edge plus two rw edges that violate serializability identically to direct G2-item.
- **PROOF:** Kyle Kingsbury (aphyr) in GOTO Conferences 'Jepsen 13 • YOW! 2020' highlights both direct two-edge rw G2-item cycles and indirect cycles containing one wr edge and two rw edges escaping PostgreSQL 12.3 SERIALIZABLE despite matching the exact dangerous-structure shape SSI is meant to abort. ([source](https://www.youtube.com/watch?v=_TD31etxb_w))

### `DB-313` — cluster_failover_convergence (`PRIMARY`)
- **DON'T:** NEVER assume centralized configuration stores (ZooKeeper or etcd) or floating-IP failovers provide an atomic configuration switchover without transient request failures.
- **WHEN:** Designing failover switching logic and client error handling using ZooKeeper, etcd, or floating IPs for database routing.
- **WHY:** Message propagation through ZooKeeper or etcd takes finite time, and floating-IP shifts still fail in-flight or early requests until network routing tables converge; treating either switch as atomic leaves clients unprepared for transient connection failures during failover.
- **PROOF:** HN practitioner majidazimi in the GoCardless PostgreSQL HA post-mortem thread on Hacker News, explaining that ZooKeeper/etcd propagation takes time and floating-IP routing table convergence still drops a couple of requests. ([source](https://news.ycombinator.com/item?id=15861952))

### `DB-315` — consensus_leader_lock_fencing (`PRIMARY`)
- **DON'T:** NEVER continue accessing or writing to a database node when it cannot contact the consensus store (etcd or Consul) to verify or update its leader lock.
- **WHEN:** Operating a consensus-coordinated PostgreSQL cluster (such as Patroni backed by etcd or Consul) during a network partition or consensus outage.
- **WHY:** If a node continues accepting database traffic after losing contact with etcd or Consul, it can no longer confirm it holds the exclusive leader lock and may serve unsafe split-brain writes while another node is promoted elsewhere.
- **PROOF:** HN practitioner CyberDem0n in the GoCardless PostgreSQL HA post-mortem thread on Hacker News, referencing Patroni leader-lock updates in etcd and stopping DB access when etcd/Consul is unreachable. ([source](https://news.ycombinator.com/item?id=15861952))

### `DB-001` — acid_vs_base_architecture (`ENCYC`)
- **DON'T:** DO NOT expect immediate consistency from BASE NoSQL stores or partial-state availability from ACID SQL databases.
- **WHEN:** When querying or failing transactions across ACID SQL engines versus BASE NoSQL engines.
- **WHY:** Per CAP, a database leans toward ACID or BASE and cannot be both: BASE serves temporarily inconsistent data to remain basically available before eventual convergence, whereas ACID aborts the entire transaction on error rather than exposing inconsistent state.
- **PROOF:** ACID vs. BASE architectural dichotomy: SQL ACID (MySQL, PostgreSQL, AWS RedShift) vs. NoSQL BASE (DynamoDB, ElasticSearch) under CAP theorem. ([source](https://en.wikipedia.org/wiki/ACID))

### `DB-004` — concurrency_linearizability (`ENCYC`)
- **DON'T:** NEVER treat overlapping concurrent operations on a shared object as safe unless in-flight invocations can be completed into a valid sequential history.
- **WHEN:** Multiple processes concurrently reading and mutating a shared object with overlapping invocations and unreturned responses.
- **WHY:** Without linearizability making each operation appear instantaneous within an extendable sequential history, another process's mutation during an active access causes operations to complete unexpectedly and unpredictably.
- **PROOF:** Linearizability formal safety condition requiring invocation-response histories (extended with pending responses) to match a sequential/serializable schedule. ([source](https://en.wikipedia.org/wiki/Linearizability))

### `DB-005` — concurrency_snapshot_isolation (`ENCYC`)
- **DON'T:** NEVER assume an isolation level passing all ANSI SQL-92 anomaly checks—or labeled "serializable" by Oracle—provides true serializability.
- **WHEN:** Executing concurrent transactions under MVCC Snapshot Isolation (including Oracle's "serializable" isolation mode).
- **WHY:** Snapshot isolation exhibits none of the anomalies prohibited by ANSI SQL-92 yet is strictly weaker than true serializability, allowing non-serializable schedules to commit under the "serializable" label.
- **PROOF:** Snapshot isolation ANSI SQL-92 critique and Oracle's "serializable" naming of snapshot isolation across MVCC engines (InterBase, Firebird, Oracle, PostgreSQL, MySQL, SQL Server, MongoDB, SQL Anywhere). ([source](https://en.wikipedia.org/wiki/Snapshot_isolation))

### `DB-006` — concurrency_snapshot_isolation (`ENCYC`)
- **DON'T:** DO NOT assume MVCC snapshot isolation aborts transactions when concurrent commits invalidate their read set without a write-write conflict.
- **WHEN:** Concurrent transactions reading from their start-time MVCC snapshot and updating disjoint items.
- **WHY:** Because commit validation checks only whether a transaction's own updates conflict with concurrent updates made since its snapshot, transactions writing disjoint keys based on stale snapshot reads succeed and violate serializability.
- **PROOF:** Snapshot isolation MVCC commit rule (reads see last committed values at start time; commit fails only if transaction updates conflict with concurrent updates since that snapshot). ([source](https://en.wikipedia.org/wiki/Snapshot_isolation))

### `DB-007` — connection_management (`ENCYC`)
- **DON'T:** DO NOT open and close a fresh connection per query against stateful binary SQL databases without connection pooling.
- **WHEN:** When clients execute repeated queries against SQL databases using stateful binary protocols.
- **WHY:** Stateful SQL protocols maintain session-specific transaction states and prepared statements on each connection; repeatedly establishing and tearing down connections imposes heavy session-creation overhead that degrades performance and scalability.
- **PROOF:** SQL stateful binary protocol pooling requirement vs. stateless HTTP NoSQL architectures. ([source](https://en.wikipedia.org/wiki/Connection_pool))

### `DB-008` — connection_management (`ENCYC`)
- **DON'T:** DO NOT forego reusing established connections under high throughput on stateless HTTP NoSQL databases assuming statelessness eliminates connection cost.
- **WHEN:** In high-throughput applications issuing frequent requests to stateless HTTP-based NoSQL databases like Azure Cosmos DB or Amazon DynamoDB.
- **WHY:** Even though stateless HTTP removes the need to track SQL-style session state per connection, creating a fresh connection for every request still incurs connection-creation overhead that bottlenecks throughput unless connections are reused.
- **PROOF:** Azure Cosmos DB and Amazon DynamoDB stateless HTTP connection reuse guidance for high-throughput workloads. ([source](https://en.wikipedia.org/wiki/Connection_pool))

### `DB-009` — consensus_paxos_flp (`ENCYC`)
- **DON'T:** NEVER expect a deterministic fault-tolerant consensus protocol (including Paxos) to guarantee progress in an asynchronous network.
- **WHEN:** Deterministic fault-tolerant consensus protocols operating over an asynchronous network with unreliable or unresponsive processors.
- **WHY:** By the FLP impossibility result, no deterministic fault-tolerant consensus protocol can guarantee liveness in an asynchronous network; Paxos preserves safety (consistency) by allowing progress to stall under adversarial timing or unresponsiveness.
- **PROOF:** Fischer, Lynch, and Paterson (FLP) impossibility theorem applied to Paxos state machine replication. ([source](https://en.wikipedia.org/wiki/Paxos_%28computer_science%29))

### `DB-010` — consensus_paxos_flp (`ENCYC`)
- **DON'T:** DO NOT substitute ad-hoc replication coordination for principled consensus (such as Paxos) in fault-tolerant state machines.
- **WHEN:** Replicating durable state across unreliable processors where participants and network links experience failures.
- **WHY:** Ad-hoc replication protocols leave corner-case failure interleavings unresolved when replicas drop out or recover, breaking state consistency across the replicated state machine.
- **PROOF:** Lamport and Schneider's state machine replication foundation for Paxos showing ad-hoc techniques leave failure cases unresolved. ([source](https://en.wikipedia.org/wiki/Paxos_%28computer_science%29))

### `DB-011` — consensus_raft_bft (`ENCYC`)
- **DON'T:** NEVER deploy base Raft in untrusted or adversarial environments expecting Byzantine fault tolerance.
- **WHEN:** Clusters where compromised or malicious nodes may deviate arbitrarily rather than cleanly crashing.
- **WHY:** Base Raft assumes all participants are trustworthy and nodes blindly trust the elected leader, yielding only crash fault tolerance; without cryptographic-signature extensions, a faulty or malicious leader can corrupt replicated state.
- **PROOF:** Base Raft specification (crash-fault-tolerant only; requires cryptographic-signature variants for Byzantine fault tolerance). ([source](https://en.wikipedia.org/wiki/Raft_%28algorithm%29))

### `DB-013` — data_integrity_corruption (`ENCYC`)
- **DON'T:** DO NOT rely on storage-media checks or post-hoc application repair instead of end-to-end data integrity verification.
- **WHEN:** Data moving through writing, reading, storage, transmission, or processing stages, or when corruption hits critical OS/hardware files.
- **WHY:** Undesired alterations can occur during transmission, processing, or access (including unintentional corruption by non-malicious viruses), and once corruption exceeds an application's built-in recovery capability or alters critical OS/hardware files, automatic repair fails and the system crashes or becomes unusable.
- **PROOF:** End-to-end data integrity failure modes across writing, reading, storage, transmission, processing, and unrecoverable OS/hardware file corruption. ([source](https://en.wikipedia.org/wiki/Data_corruption))

### `DB-016` — distributed_atomic_commitment (`ENCYC`)
- **DON'T:** NEVER emit a 2PC commit decision unless every participating cohort voted "Yes" in the commit-request phase.
- **WHEN:** During the commit phase of a distributed atomic transaction after the commit-request (voting) phase completes.
- **WHY:** Any "No" vote indicates a participant detected a local execution problem; committing globally despite a "No" vote violates atomic commitment and leaves local transactional resources divergent across cohorts.
- **PROOF:** Two-phase commit protocol (2PC / tupac): commit phase commits only if all participants voted "Yes", and aborts otherwise. ([source](https://en.wikipedia.org/wiki/Two-phase_commit_protocol))

### `DB-017` — distributed_atomic_commitment (`ENCYC`)
- **DON'T:** DO NOT omit durable logging of 2PC protocol states on coordinator or participants to bypass slow log writes.
- **WHEN:** Whenever running 2PC across processes or network nodes susceptible to process, node, or communication failures.
- **WHY:** Although protocol log records are slow to generate, 2PC recovery procedures rely on those surviving state logs to reconstruct transaction outcomes automatically after temporary failures; without them, recovering participants cannot resolve in-flight transactions.
- **PROOF:** Two-phase commit protocol recovery architecture: participants persist slow-to-generate state log records that survive failures to drive recovery. ([source](https://en.wikipedia.org/wiki/Two-phase_commit_protocol))

### `DB-018` — distributed_atomic_commitment (`ENCYC`)
- **DON'T:** NEVER assume two-phase commit (2PC) recovers automatically from every possible failure configuration without operator intervention.
- **WHEN:** Under compound or non-recoverable process, network node, or communication failure configurations during 2PC.
- **WHY:** 2PC is not resilient to all possible failure configurations; when an unhandled failure state blocks automated log-based recovery, the transaction outcome remains unresolved until manual intervention remedies it.
- **PROOF:** Two-phase commit protocol resilience boundary: documented as non-resilient to all possible failure configurations, requiring manual intervention in rare cases. ([source](https://en.wikipedia.org/wiki/Two-phase_commit_protocol))

### `DB-019` — distributed_consistency_cap (`ENCYC`)
- **DON'T:** NEVER assume a distributed data store can simultaneously provide both CAP Consistency and CAP Availability during a network partition.
- **WHEN:** A network partition failure drops or arbitrarily delays messages between distributed nodes.
- **WHY:** Under a partition, a node cannot forward writes to isolated peers; it must either cancel the operation (decreasing CAP Availability to preserve Consistency) or proceed locally (preserving Availability while risking stale, inconsistent responses).
- **PROOF:** CAP theorem (Brewer's theorem, formalized by Gilbert and Lynch) partition-failure impossibility. ([source](https://en.wikipedia.org/wiki/CAP_theorem))

### `DB-020` — distributed_consistency_cap (`ENCYC`)
- **DON'T:** DO NOT mark a distributed write successful before forwarding or replicating it to all other nodes if CAP Consistency is required.
- **WHEN:** Distributed data stores guaranteeing CAP Consistency across clients connecting to arbitrary nodes.
- **WHY:** Acknowledging a write before instant replication completes lets subsequent reads on non-updated nodes return stale values rather than the most recent write or an error.
- **PROOF:** CAP Consistency definition under Brewer's theorem requiring every client read across all nodes to see the most recent write or an error. ([source](https://en.wikipedia.org/wiki/CAP_theorem))

### `DB-021` — distributed_consistency_cap (`ENCYC`)
- **DON'T:** DO NOT equate CAP Availability with architectural high availability, or CAP Consistency with ACID transaction consistency.
- **WHEN:** Designing or auditing distributed data stores against SLA and correctness requirements using CAP terminology.
- **WHY:** CAP Availability mandates a response from every non-failing node even when stale, while CAP Consistency means every read sees the latest write; conflating them leads to misconfigured partition handlers that either unexpectedly reject requests or violate transaction invariants.
- **PROOF:** Gilbert and Lynch's formal CAP definitions distinguishing CAP Availability and CAP Consistency from software high availability and ACID consistency. ([source](https://en.wikipedia.org/wiki/CAP_theorem))

### `DB-022` — distributed_consistency_cap (`ENCYC`)
- **DON'T:** DO NOT treat normal-operation testing (zero dropped or delayed messages) as proof that a distributed store satisfies both CAP Consistency and CAP Availability.
- **WHEN:** Distributed data stores operating during healthy network periods without packet drops or delays.
- **WHY:** During normal operations a store satisfies Consistency, Availability, and Partition tolerance simultaneously, hiding the forced trade-off that activates only when a real network partition occurs.
- **PROOF:** CAP theorem normal-operation vs. partition-failure behavior (all three properties hold only while the network is unpartitioned). ([source](https://en.wikipedia.org/wiki/CAP_theorem))

### `DB-023` — distributed_consistency_eventual (`ENCYC`)
- **DON'T:** NEVER build application logic assuming an eventually consistent store immediately returns the value just written (single-threaded variable semantics).
- **WHEN:** Distributed BASE / optimistically replicated stores queried before replica convergence completes.
- **WHY:** Eventual consistency provides only a liveness guarantee without safety guarantees; soft-state replicas can return arbitrary intermediate or stale values across consecutive queries, and transient values can change over time even without external triggers or inputs.
- **PROOF:** BASE soft-state and optimistic replication semantics (eventual consistency provides liveness without safety guarantees). ([source](https://en.wikipedia.org/wiki/Eventual_consistency))

### `DB-024` — distributed_consistency_eventual (`ENCYC`)
- **DON'T:** DO NOT expect replica convergence in an eventually consistent system while updates are still arriving at the same data item.
- **WHEN:** Continuous concurrent updates targeting the same key in an eventually consistent data store.
- **WHY:** Replica convergence is strictly conditional on updates ceasing; ongoing mutations keep soft-state replicas in transient states where different queries observe different values.
- **PROOF:** Formal definition of eventual consistency (convergence across read accesses is conditioned on no new updates being made). ([source](https://en.wikipedia.org/wiki/Eventual_consistency))

### `DB-025` — distributed_consistency_tradeoffs (`ENCYC`)
- **DON'T:** DO NOT architect a distributed database expecting both minimal latency (L) and strict consistency (C) during normal partition-free operation.
- **WHEN:** Under healthy, partition-free network conditions (the "Else" regime of PACELC) in a distributed data store.
- **WHY:** Consistency requires cross-node coordination that adds round-trip delay; even when no partition exists, reducing latency (L) requires relaxing consistency (C), and enforcing C increases L.
- **PROOF:** PACELC design principle: even in the Else (E) case without partitions, distributed systems must choose between latency (L) and consistency (C). ([source](https://en.wikipedia.org/wiki/PACELC_design_principle))

### `DB-026` — distributed_consistency_tradeoffs (`ENCYC`)
- **DON'T:** NEVER expect a distributed system to maintain both availability (A) and strict consistency (C) across a network partition.
- **WHEN:** Whenever a network partition (P) isolates nodes in a distributed computer system.
- **WHY:** Partitioned nodes cannot synchronize state; continuing to serve operations on both sides (A) produces inconsistent state (violating C), while refusing operations to preserve C sacrifices A.
- **PROOF:** PACELC design principle / CAP theorem: under network partitioning (P), systems must choose between availability (A) and consistency (C). ([source](https://en.wikipedia.org/wiki/PACELC_design_principle))

### `DB-045` — flash_ssd_internals (`ENCYC`)
- **DON'T:** DO NOT issue frequent in-place or small rewrites to NAND flash SSDs assuming disk-like block-overwrite cost.
- **WHEN:** When rewriting previously used portions of flash memory where erase granularity is much coarser than write granularity.
- **WHY:** Flash must be erased before rewriting at coarse erase-block boundaries, forcing the controller to read existing user data and metadata, update the target, erase a previously used destination block, and rewrite much larger portions of flash—multiplying physical writes (Write Amplification), shortening SSD operational life, and consuming flash bandwidth.
- **PROOF:** Intel and SiliconSystems (Western Digital, 2008) SSD write amplification findings on coarse erase vs. write granularity. ([source](https://en.wikipedia.org/wiki/Write_amplification))

### `DB-046` — flash_ssd_internals (`ENCYC`)
- **DON'T:** NEVER size flash SSD endurance or write bandwidth assuming Write Amplification (WA) below 1.0 without compression.
- **WHEN:** When estimating physical flash writes relative to logical host writes on uncompressed SSD workloads.
- **WHY:** WA is the ratio of physical writes committed to flash memory to host writes; due to erase-before-rewrite relocation without data reduction, uncompressed WA cannot drop below 1.0, so assuming sub-1.0 wear without controller compression underestimates physical flash exhaustion.
- **PROOF:** SandForce SF-2281 controller vs. uncompressed flash physics: WA cannot drop below 1 without compression (0.5 typical / 0.14 best-case only with compression). ([source](https://en.wikipedia.org/wiki/Write_amplification))

### `DB-048` — hardware_timing_clock_skew (`ENCYC`)
- **DON'T:** NEVER set synchronous digital circuit clock frequency from nominal combinational delay alone without budgeting for physical clock skew.
- **WHEN:** Synchronous circuits with sequentially adjacent edge-triggered registers Ri and Rj connected by combinational logic.
- **WHY:** Gate and wire propagation delays cause the single-source clock edge to arrive at Ri and Rj at different times (T_skew i,j = T_Cj - T_Ci) under temperature, physical composition, and path-length variance, causing inputs to miss settling before the next clock tick.
- **PROOF:** Synchronous edge-triggered register timing equation T_skew(i,j) = T_Cj - T_Ci across physical composition, temperature, and wire-length variance. ([source](https://en.wikipedia.org/wiki/Clock_skew))

### `DB-049` — horizontal_sharding (`ENCYC`)
- **DON'T:** NEVER route queries for horizontally partitioned records to arbitrary shards or assume partitioned data exists on every shard.
- **WHEN:** In horizontally sharded databases or search engines distributed across separate server instances where only shared data resides on all shards.
- **WHY:** Records stored in a single horizontal partition have only that shard as their single source of truth; querying a different shard misses the subset unless shared data is replicated across all shards or queries target the owning shard.
- **PROOF:** Database horizontal sharding architecture: each shard acts as the single source for its partitioned subset unless data is explicitly replicated across all shards. ([source](https://en.wikipedia.org/wiki/Shard_%28database_architecture%29))

### `DB-050` — indexing_overhead (`ENCYC`)
- **DON'T:** DO NOT add secondary database indexes on write-heavy tables expecting read speedups without write and storage penalties.
- **WHEN:** When creating indexes on database tables subject to frequent mutations or tight storage limits.
- **WHY:** An index duplicates selected columns plus keys or direct row links to the base table; every modification to indexed data forces additional writes to update the index structure and consumes extra storage space.
- **PROOF:** Database index cost model: rapid lookups via copied columns and row keys/links require additional writes and storage space for index maintenance. ([source](https://en.wikipedia.org/wiki/Database_index))

### `DB-051` — indexing_overhead (`ENCYC`)
- **DON'T:** DO NOT expect a standard raw-column index to store function-transformed values, and DO NOT index full tables when only a conditional subset is queried.
- **WHEN:** When queries filter on transformed expressions (e.g., upper(last_name)) or target only rows matching a specific conditional predicate.
- **WHY:** Raw indexes do not hold transformed values such as upper-case strings unless an expression index is defined, and indexing every row instead of using a partial index creates unnecessary index entries that waste storage and write-maintenance work.
- **PROOF:** Expression index (e.g., upper(last_name)) and conditional partial index mechanisms in relational database indexing. ([source](https://en.wikipedia.org/wiki/Database_index))

### `DB-057` — query_planning (`ENCYC`)
- **DON'T:** DO NOT design a query optimizer to exhaustively search all possible query execution plans for the exact optimum.
- **WHEN:** When optimizing non-trivial queries in RDBMS, NoSQL, or graph engines with multiple access structures and join orders.
- **WHY:** The combinatorial space of data-structure accesses and execution orders makes finding the exact optimal plan too time-consuming, costly, and practically impossible; exhaustive search delays execution longer than comparing common-sense alternatives for a good-enough plan.
- **PROOF:** Query optimizer complexity bound: exact global optimum search across all plan possibilities is too costly and practically impossible, forcing common-sense approximation. ([source](https://en.wikipedia.org/wiki/Query_optimization))

### `DB-058` — query_planning (`ENCYC`)
- **DON'T:** DO NOT assume query execution time is insensitive to access path, data-structure choice, or join order on complex queries.
- **WHEN:** When submitting or hinting execution plans for multi-predicate or multi-table queries (e.g., complex range/join queries).
- **WHY:** Because required rows can be collected via different data structures and access orders, selecting an inefficient plan can inflate runtime from a fraction of a second to hours for the exact same query.
- **PROOF:** Query optimization execution-time variance: identical queries range from a fraction of a second to hours depending on chosen execution method. ([source](https://en.wikipedia.org/wiki/Query_optimization))

### `DB-066` — relational_integrity_constraints (`ENCYC`)
- **DON'T:** NEVER reference non-candidate-key attributes in a foreign key or insert child foreign-key values absent from the parent relation.
- **WHEN:** When defining or populating a foreign key in relation R referencing relation S.
- **WHY:** Relational foreign keys enforce an inclusion dependency requiring both that referenced attributes in S are a candidate key and that every referencing tuple in R exists in S; violating either breaks referential integrity.
- **PROOF:** Relational foreign key inclusion dependency constraint (e.g., TEAM.MEMBER_NAME referencing candidate key PERSON.PERSON_NAME in PERSON). ([source](https://en.wikipedia.org/wiki/Foreign_key))

### `DB-068` — schema_normalization (`ENCYC`)
- **DON'T:** DO NOT apply denormalization directly to an unnormalized data model expecting controlled read-performance gains.
- **WHEN:** When attempting to optimize relational read performance via redundant copies or data grouping before normalizing the schema.
- **WHY:** Denormalization relies on a previously normalized foundation where dependencies are governed by integrity constraints; applying redundancy to an unnormalized model fails to realize the intended benefits of controlled denormalization.
- **PROOF:** Denormalization precondition relative to Edgar F. Codd's normalization: denormalization benefits are only fully realized on an otherwise normalized schema. ([source](https://en.wikipedia.org/wiki/Denormalization))

### `DB-069` — schema_normalization (`ENCYC`)
- **DON'T:** DO NOT denormalize a normalized relational database on write-dominated workloads.
- **WHEN:** When considering redundant data copies or pre-grouping on relational tables not dominated by very large read volumes.
- **WHY:** Denormalization boosts read throughput by duplicating data across structures, which forces extra updates across redundant copies and directly degrades write performance.
- **PROOF:** Relational denormalization write penalty: adding redundant copies or grouping data improves read performance at the expense of write performance. ([source](https://en.wikipedia.org/wiki/Denormalization))

### `DB-071` — storage_engines_lsm_tree (`ENCYC`)
- **DON'T:** DO NOT flush LSM-tree in-memory (C0) updates to disk (C1) as separate random-access writes.
- **WHEN:** High-insert-volume LSM-tree engines when C0 exceeds its size threshold and must migrate entries to disk-resident C1.
- **WHY:** Emitting individual random-access disk writes forfeits sequential batch merging, reintroducing high HDD seek times and elevated SSD write latency.
- **PROOF:** Patrick O'Neil's two-level LSM-tree rolling-batch merge-sort architecture (C0 in memory merged sequentially into C1 on disk). ([source](https://en.wikipedia.org/wiki/Log-structured_merge-tree))

### `DB-072` — storage_engines_lsm_tree (`ENCYC`)
- **DON'T:** NEVER terminate an LSM-tree key query after checking only Level 0 or a single on-disk sorted run.
- **WHEN:** Point lookups in multi-level or Stepped-Merge LSM trees where disk data is partitioned into multiple sorted runs.
- **WHY:** Because a given key can appear in several distinct on-disk runs across levels, stopping after Level 0 or a single run misses existing entries residing in other sorted runs.
- **PROOF:** Multi-level and Stepped-Merge LSM-tree lookup invariant (keys may appear across several runs, requiring search across Level 0 and each sorted run). ([source](https://en.wikipedia.org/wiki/Log-structured_merge-tree))

### `DB-073` — storage_indexing_btrees (`ENCYC`)
- **DON'T:** DO NOT use a two-child binary search tree for disk-backed database or file-system indexes.
- **WHEN:** Trees stored in secondary storage (e.g., disk drives) with high access latency and large block sizes.
- **WHY:** Restricting nodes to two children increases tree height and scatters entries across many separate blocks, forcing repeated high-latency disk block fetches per search, insertion, or deletion.
- **PROOF:** B-tree secondary-storage design principle (increasing node fanout above two children reduces tree height and packs data into fewer large disk blocks). ([source](https://en.wikipedia.org/wiki/B-tree))

### `DB-074` — storage_indexing_btrees (`ENCYC`)
- **DON'T:** DO NOT ignore node fanout and block packing when deploying search trees purely in main memory.
- **WHEN:** In-memory index trees executing on modern CPUs that rely heavily on hardware CPU caches.
- **WHY:** Low-fanout binary trees increase tree height and scatter nodes across memory, triggering CPU cache misses whose subsequent main-memory reads cost significant time compared to cache hits.
- **PROOF:** CPU cache-hierarchy latency behavior on in-memory B-trees vs. two-child binary search trees. ([source](https://en.wikipedia.org/wiki/B-tree))

### `DB-075` — storage_media_integrity (`ENCYC`)
- **DON'T:** NEVER assume idle, unaccessed data on storage devices remains free from corruption over time.
- **WHEN:** When storing cold or infrequently accessed data long-term on physical storage devices.
- **WHY:** Non-critical failures in storage hardware accumulate gradually regardless of read/write activity, causing silent bit rot and declining data quality even when the data is never utilized.
- **PROOF:** Data degradation (bit rot / data decay / digital decay) across storage media affecting unutilized data. ([source](https://en.wikipedia.org/wiki/Data_degradation))

### `DB-077` — timekeeping_leap_seconds (`ENCYC`)
- **DON'T:** NEVER assume UTC advances monotonically without discontinuities or equals International Atomic Time (TAI) in systems requiring continuous timestamping.
- **WHEN:** Computational, networking, or satellite systems relying on UTC for continuous, precise timestamp ordering.
- **WHY:** Because UTC receives positive leap-second adjustments to stay within ±0.9 s of solar time (UT1) and different systems implement those adjustments non-uniformly, timestamp discontinuities trigger anomalies across distributed clocks and networks.
- **PROOF:** IERS leap-second record (27 positive leap seconds added 1972-2016, leaving UTC 37 seconds behind TAI) causing anomalies in computational, networking, and satellite systems. ([source](https://en.wikipedia.org/wiki/Leap_second))

### `DB-078` — timekeeping_leap_seconds (`ENCYC`)
- **DON'T:** DO NOT hardcode a fixed schedule or long-horizon forecast for UTC-UT1 leap-second insertions or thresholds.
- **WHEN:** Long-lived timekeeping, scheduling, or satellite software projecting UTC-UT1 offsets beyond a six-month window.
- **WHY:** Earth's rotation varies unpredictably with climatic and geological events—limiting IERS advance notice to roughly six months—and standards themselves shift, such as the CGPM vote increasing maximum DUT1 from 0.9 s to 3600 s effective May 2027.
- **PROOF:** IERS irregular leap-second cadence (announced ~6 months ahead due to climatic/geological rotation changes) and CGPM's 15 October 2026 vote raising DUT1 to 3600 s effective 20 May 2027. ([source](https://en.wikipedia.org/wiki/Leap_second))

### `DB-079` — transaction_atomicity (`ENCYC`)
- **DON'T:** NEVER commit partial modifications from an ACID transaction after an error occurs in any step.
- **WHEN:** During multi-step state mutations (such as debiting one bank account and crediting another) in an ACID transaction.
- **WHY:** ACID prioritizes consistency over availability; persisting earlier steps when a subsequent step fails leaves logically linked mutations half-applied and corrupts data validity.
- **PROOF:** ACID model (Jim Gray; Andreas Reuter & Theo Härder, 1983; IBM IMS, 1973): whole fund-transfer transaction fails if an error occurs in any step. ([source](https://en.wikipedia.org/wiki/ACID))

### `DB-080` — transaction_isolation_acid (`ENCYC`)
- **DON'T:** DO NOT lower database transaction isolation levels for higher concurrency without mitigating dirty reads and lost updates.
- **WHEN:** Multi-user transactional workloads relaxing isolation levels to allow broader concurrent access to shared data.
- **WHY:** Lowering isolation exposes intermediate or overlapping transaction modifications across concurrent users, directly introducing concurrency anomalies such as dirty reads and lost updates that break transaction integrity.
- **PROOF:** ACID transaction isolation trade-off in multi-user relational database systems. ([source](https://en.wikipedia.org/wiki/Isolation_%28database_systems%29))

### `DB-081` — transaction_isolation_acid (`ENCYC`)
- **DON'T:** DO NOT raise database transaction isolation uniformly on contended workloads without provisioning for blocking amplification and higher system resource consumption.
- **WHEN:** High-concurrency transactional databases raising isolation levels to suppress concurrency anomalies.
- **WHY:** Higher isolation consumes more system resources and increases the probability that one transaction blocks another, degrading concurrent access throughput under contention.
- **PROOF:** ACID isolation resource-and-blocking boundary where higher isolation increases resource demand and inter-transaction blocking. ([source](https://en.wikipedia.org/wiki/Isolation_%28database_systems%29))

### `DB-082` — wal_crash_recovery (`ENCYC`)
- **DON'T:** NEVER write modified data pages to the database before flushing their write-ahead log (WAL) records to stable storage.
- **WHEN:** During any database update relying on write-ahead logging for ACID atomicity and durability.
- **WHY:** Crash and transaction recovery depend on the append-only auxiliary log already residing on stable storage; if database files are altered prior to durable log writes, a crash before log flush leaves unrecoverable partial or lost updates.
- **PROOF:** Write-ahead logging (WAL) ordering invariant: changes are first recorded in an append-only disk-resident log on stable storage before database writes. ([source](https://en.wikipedia.org/wiki/Write-ahead_logging))

## Tier A — Empirical Failure Modes & Postmortems (115)

### `DB-084` — consensus_cluster_sizing (`PRIMARY`)
- **DON'T:** Do not deploy an even number of nodes (such as 4 nodes) in a majority-quorum consensus cluster like etcd or ZooKeeper.
- **WHEN:** Provisioning nodes for a Raft, Paxos, etcd, or ZooKeeper cluster where quorum requires floor(n / 2) + 1 votes.
- **WHY:** Moving from 3 to 4 nodes raises the majority quorum from 2 to 3, which still tolerates only 1 node crash (4 - 3 = 1) while imposing higher replication write latency and extra node cost for zero additional fault tolerance.
- **PROOF:** "Distributed Locks, Quorum & Raft/Paxos Consensus | System Design #15" computes majority quorum floor(n/2)+1 for 3 nodes (quorum 2, 1 crash) vs 4 nodes (quorum 3, still 1 crash), explaining why production etcd and ZooKeeper clusters strictly use odd sizes (3, 5). ([source](https://www.youtube.com/watch?v=x92VOm5bhuw))

### `DB-085` — database_migration_rollback (`PRIMARY`)
- **DON'T:** Do not treat a pre-migration legacy database as a viable rollback target once post-migration production writes have landed on the new database without reverse replication.
- **WHEN:** After cutting production traffic over to a new database when bidirectional or reverse replication back to the legacy database has not been configured.
- **WHY:** As soon as new application writes hit the target database without reverse replication, the legacy database becomes stale and diverged, making fallback to the old system unacceptable to application teams if the new instance is lost or corrupted.
- **PROOF:** Speaker on the PGConf.EU 2026 panel "Postgres On-Call Confessions: Worst Practices 101" asked the application team if they could live with the old database's data after deleting the new instance and was rejected because post-migration writes had already arrived with no replication back to the old system. ([source](https://www.youtube.com/watch?v=ry2g6_aHpzw))

### `DB-086` — database_migrations_and_naming (`PRIMARY`)
- **DON'T:** Do not assign the same system or database name to both the old pre-migration instance and the new post-migration instance.
- **WHEN:** When provisioning a replacement database alongside an existing database during a migration and subsequent cutover/decommission.
- **WHY:** Identical names eliminate unambiguous visual and identifier separation between the retired and active environments, causing both the decommissioning engineer and IaC peer reviewers to mistake the live production system for the old one and delete production.
- **PROOF:** Speaker on the PGConf.EU 2026 panel "Postgres On-Call Confessions: Worst Practices 101" identified identical naming between old and new systems as a key contributor to deleting the wrong database during post-migration decommissioning ("Also, don't give the same names to the old system and the new. That also does not help."). ([source](https://www.youtube.com/watch?v=ry2g6_aHpzw))

### `DB-087` — postgresql_query_observability (`PRIMARY`)
- **DON'T:** Do not send SQL SELECT queries with tens of thousands of varying inline literal constants (e.g., 49,888 vs. 50,001 comma-separated values of mixed inferred types) when `pg_stat_statements` is active; pass a single array (`IN array`) instead.
- **WHEN:** When running high-throughput PostgreSQL queries with tens of thousands of parameters (especially after avoiding bind variables in favor of constants) while `pg_stat_statements` is collecting.
- **WHY:** Each distinct literal count and Postgres-inferred constant type (`int`, `real`, etc.) creates a separate entry in `pg_stat_statements`, rapidly filling its hash table and forcing frequent garbage collection; during garbage collection, everything freezes—including Patroni's 2-second heartbeat—causing unprovoked primary failovers.
- **PROOF:** Henrietta Dombrovskaya at PGConf.EU 2026 ("Postgres On-Call Confessions: Worst Practices 101") traced random trading-firm Patroni failovers to ~50,000-literal queries of varying lengths/types flooding `pg_stat_statements` and triggering freezing hash-table GC, noting `IN array` collapses it into one statement. ([source](https://www.youtube.com/watch?v=ry2g6_aHpzw))

### `DB-088` — postgresql_query_observability (`PRIMARY`)
- **DON'T:** Do not leave `pg_stat_statements` tracking enabled for all queries by default in production PostgreSQL clusters when you are not actively investigating an issue.
- **WHEN:** When operating latency-sensitive production PostgreSQL clusters (such as trading systems) with HA failover timers.
- **WHY:** Continuous collection lets high-cardinality or varying-parameter queries bloat the `pg_stat_statements` hash table and trigger synchronous garbage-collection freezes that stall production traffic and trip HA health checks; keep it installed with tracking set to `none` until needed.
- **PROOF:** Henrietta Dombrovskaya at PGConf.EU 2026 ("Postgres On-Call Confessions: Worst Practices 101") advises: "do not turn pg_stat_statements for everything by default... You can have it installed, but you set it to none if you do not want to collect everything all the time." ([source](https://www.youtube.com/watch?v=ry2g6_aHpzw))

### `DB-097` — pg_add_column_breaks_positional_sql (`PRIMARY`)
- **DON'T:** DO NOT add columns to an existing table while active clients execute SELECT * queries with strict row-shape decoders or positional INSERTs.
- **WHEN:** Running ALTER TABLE ... ADD COLUMN during rolling deployments where existing clients issue SELECT * or column-omitted positional INSERTs.
- **WHY:** Appending a column alters the arity and tuple layout returned by SELECT * and shifts expected column counts, causing positional INSERT statements without explicit column lists and strict positional result decoders in older clients to error immediately.
- **PROOF:** Squawk rule 'ban-add-column' ('alter table accounts add column status text' breaks SELECT * shape and positional inserts from existing clients). ([source](https://github.com/sbdchd/squawk/blob/master/docs/docs/ban-add-column.md))

### `DB-098` — pg_composite_attribute_breaks_positional_io (`PRIMARY`)
- **DON'T:** NEVER add an attribute to an existing PostgreSQL composite type while older clients still read or pass positional composite values.
- **WHEN:** Executing ALTER TYPE ... ADD ATTRIBUTE on a composite type actively consumed by existing database clients.
- **WHY:** Adding an attribute mutates the composite tuple structure returned by queries and expected by positional ROW/composite inputs, breaking existing client serializers and deserializers that rely on fixed field count or order.
- **PROOF:** Squawk rule 'ban-add-composite-attribute' ('alter type address add attribute street text' breaks positional composite input and existing client decoders). ([source](https://github.com/sbdchd/squawk/blob/master/docs/docs/ban-add-composite-attribute.md))

### `DB-099` — pg_enum_add_value_breaks_clients (`PRIMARY`)
- **DON'T:** DO NOT add a new variant to a PostgreSQL ENUM type before every deployed reader has been updated to handle the new value.
- **WHEN:** Running ALTER TYPE ... ADD VALUE on a PostgreSQL enum type during zero-downtime or multi-version application deployments.
- **WHY:** Once rows or queries emit the newly added enum label, older application binaries that enforce exhaustive enum parsing or switch statements will fail to deserialize or process records containing the unrecognized variant.
- **PROOF:** Squawk rule 'ban-add-enum-value' ('alter type mood add value happy' can reach existing clients that do not handle it). ([source](https://github.com/sbdchd/squawk/blob/master/docs/docs/ban-add-enum-value.md))

### `DB-100` — pg_alter_identity_breaks_inserts (`PRIMARY`)
- **DON'T:** DO NOT alter a column's IDENTITY specification (such as ADD GENERATED ALWAYS AS IDENTITY) before verifying and updating all live client INSERT patterns.
- **WHEN:** Modifying an existing column's identity generation mode on a table receiving INSERT traffic from older application instances.
- **WHY:** Changing identity rules alters whether PostgreSQL accepts or requires explicit values versus auto-generating them—for example, GENERATED ALWAYS rejects explicit client-supplied IDs unless OVERRIDING SYSTEM VALUE is passed—causing live INSERT statements to fail.
- **PROOF:** Squawk rule 'ban-alter-identity' ('alter table t alter column id add generated always as identity' causes inserts with explicit or omitted values to fail). ([source](https://github.com/sbdchd/squawk/blob/master/docs/docs/ban-alter-identity.md))

### `DB-101` — pg_sequence_restart_collision (`PRIMARY`)
- **DON'T:** NEVER execute ALTER SEQUENCE ... RESTART WITH or shift sequence bounds on an existing standalone or identity sequence without coordinating active clients.
- **WHEN:** When altering sequence options (e.g. RESTART WITH 1) on an existing PostgreSQL standalone or identity sequence used by live clients.
- **WHY:** Resetting or altering sequence bounds causes PostgreSQL to reissue previously allocated identifiers or shift the numeric range returned to existing clients, triggering primary-key collisions or duplicate IDs.
- **PROOF:** Squawk rule ban-alter-sequence-values: ALTER SEQUENCE ids RESTART WITH 1 on existing sequences ([source](https://github.com/sbdchd/squawk/blob/master/docs/docs/ban-alter-sequence-values.md))

### `DB-102` — pg_alter_system_global_blast_radius (`PRIMARY`)
- **DON'T:** DO NOT run ALTER SYSTEM SET or ALTER SYSTEM RESET on global resolution or formatting parameters during migrations without auditing every database and client.
- **WHEN:** When modifying cluster-wide parameters like search_path, timezone, DateStyle, IntervalStyle, bytea_output, or standard_conforming_strings via ALTER SYSTEM.
- **WHY:** ALTER SYSTEM mutates server configuration across every database and every client on the instance, silently altering unqualified object name resolution, string-literal parsing, and result serialization formats for live applications.
- **PROOF:** Squawk rule ban-alter-system-options: ALTER SYSTEM SET timezone / RESET search_path affecting all databases and clients ([source](https://github.com/sbdchd/squawk/blob/master/docs/docs/ban-alter-system-options.md))

### `DB-103` — pg_view_security_invoker_rollback_trap (`PRIMARY`)
- **DON'T:** DO NOT enable security_invoker = true via ALTER VIEW ... SET while older application revisions lacking direct table privileges or RLS access still query the view.
- **WHEN:** When altering an existing PostgreSQL view with ALTER VIEW ... SET (security_invoker = true) in environments with live or rollback-eligible app revisions.
- **WHY:** Setting security_invoker = true switches underlying table privilege checks and row-level security evaluation from the view owner to the caller, causing permission errors or altered row sets, and rolling back the application code does not restore the previous view options.
- **PROOF:** Squawk rule ban-alter-view-options: ALTER VIEW v SET (security_invoker = true) and rollback persistence asymmetry ([source](https://github.com/sbdchd/squawk/blob/master/docs/docs/ban-alter-view-options.md))

### `DB-104` — pg_view_barrier_and_check_option_shift (`PRIMARY`)
- **DON'T:** NEVER reset security_barrier or alter check_option on an active PostgreSQL view without verifying caller-supplied function predicates and view write paths.
- **WHEN:** When running ALTER VIEW ... SET or RESET on security_barrier or check_option for a view queried or written to by existing client revisions.
- **WHY:** Changing security_barrier shifts when view conditions execute relative to caller-supplied functions—affecting information exposure and query performance—while changing check_option can reject writes through the view that previously succeeded, even after an application rollback.
- **PROOF:** Squawk rule ban-alter-view-options: ALTER VIEW v RESET (security_barrier) and check_option write rejection ([source](https://github.com/sbdchd/squawk/blob/master/docs/docs/ban-alter-view-options.md))

### `DB-108` — pg_replica_trigger_silent_side_effect_loss (`PRIMARY`)
- **DON'T:** DO NOT switch a table trigger or rule to ENABLE REPLICA or disable it while normal application sessions rely on its write side effects.
- **WHEN:** When executing ALTER TABLE ... DISABLE TRIGGER, ENABLE REPLICA TRIGGER, or ENABLE REPLICA RULE against tables with active application writes.
- **WHY:** ENABLE REPLICA TRIGGER and ENABLE REPLICA RULE stop the trigger or rule from firing on normal application writes, silently dropping side effects expected by existing or earlier application revisions or triggering enforcement errors.
- **PROOF:** Squawk rule ban-disable-trigger: ENABLE REPLICA TRIGGER / RULE behavior on normal application writes ([source](https://github.com/sbdchd/squawk/blob/master/docs/docs/ban-disable-trigger.md))

### `DB-113` — pg_truncate_cascade_fk_wipeout (`PRIMARY`)
- **DON'T:** NEVER run TRUNCATE ... CASCADE on a PostgreSQL table that may be referenced by foreign keys.
- **WHEN:** When truncating tables in a schema with incoming foreign-key relationships (such as a dependency chain a <- b <- c).
- **WHY:** TRUNCATE CASCADE recursively propagates truncation to every downstream table connected via foreign-key references, wiping out entire chains of dependent tables (truncating table a also empties tables b and c) even when the operator only intended to clear the named table.
- **PROOF:** Linear 2024-01-24 production incident (https://linear.app/blog/linear-incident-on-jan-24th-2024) and Squawk's runnable a <- b <- c foreign-key TRUNCATE a CASCADE reproduction. ([source](https://github.com/sbdchd/squawk/blob/master/docs/docs/ban-truncate-cascade.md))

### `DB-114` — pg_uncommitted_migration_transaction (`PRIMARY`)
- **DON'T:** NEVER open an explicit BEGIN transaction block in a migration script without a matching COMMIT statement.
- **WHEN:** When running PostgreSQL DDL/DML migration scripts wrapped in an explicit BEGIN transaction block.
- **WHY:** If a migration starts a transaction with BEGIN and omits COMMIT, the script runs to completion and reports success without errors, yet PostgreSQL never commits the open transaction and silently discards all schema changes when the session closes.
- **PROOF:** Squawk GitHub Issue #697 (https://github.com/sbdchd/squawk/issues/697#issue-3570671498) where a BEGIN migration lacking COMMIT reported execution success without applying schema changes. ([source](https://github.com/sbdchd/squawk/blob/master/docs/docs/ban-uncommitted-transaction.md))

### `DB-121` — pg_silent_trigger_invariant_loss (`PRIMARY`)
- **DON'T:** NEVER drop a PostgreSQL trigger before all application clients stop relying on its side effects, even if queries continue succeeding without errors.
- **WHEN:** When removing PostgreSQL triggers that populate derived columns (such as updated_at) or append audit rows during DML statements.
- **WHY:** Dropping a trigger raises no SQL errors for existing INSERT/UPDATE/DELETE callers, so the application continues reporting successful writes while silently failing to maintain updated_at timestamps or silently dropping audit trail rows.
- **PROOF:** Squawk rule ban-drop-trigger documenting silent behavioral loss where updates stop setting updated_at or writing audit rows without raising client errors. ([source](https://github.com/sbdchd/squawk/blob/master/docs/docs/ban-drop-trigger.md))

### `DB-122` — pg_drop_schema_cascade_rollback_trap (`PRIMARY`)
- **DON'T:** NEVER execute DROP SCHEMA ... CASCADE while any running or rollback-candidate application revision can still reference objects in that schema.
- **WHEN:** During rolling deployments or migrations where an earlier or rollback-target application revision may still query schema-qualified objects like s.orders.
- **WHY:** DROP SCHEMA CASCADE irreversibly destroys all tables and objects inside the schema, and rolling back the application deployment does not restore the dropped schema, turning a routine code rollback into a persistent query outage.
- **PROOF:** Squawk rule ban-drop-schema showing s.orders query failure after DROP SCHEMA s CASCADE and inability of application rollback to restore the schema. ([source](https://github.com/sbdchd/squawk/blob/master/docs/docs/ban-drop-schema.md))

### `DB-123` — pg_alter_set_schema_rollback_trap (`PRIMARY`)
- **DON'T:** NEVER relocate a table, foreign table, procedure, or routine with ALTER ... SET SCHEMA while any running or rollback-eligible app revision uses the old schema-qualified name.
- **WHEN:** When moving database objects between schemas (such as public.t to s.t) while older or rollback-eligible application revisions remain deployable.
- **WHY:** Active and rolled-back application revisions continue referencing the old schema-qualified identifier (e.g., public.t), and rolling back the application deployment does not move the database object back to its previous schema, causing persistent query failures.
- **PROOF:** Squawk rule ban-set-schema demonstrating ALTER TABLE t SET SCHEMA s breaking public.t queries across active and rolled-back application revisions. ([source](https://github.com/sbdchd/squawk/blob/master/docs/docs/ban-set-schema.md))

### `DB-128` — pg_nontransactional_migration_idempotency (`PRIMARY`)
- **DON'T:** NEVER combine earlier DDL statements with CONCURRENTLY operations in the same migration file without IF NOT EXISTS or IF EXISTS idempotency guards.
- **WHEN:** When a migration includes CREATE INDEX CONCURRENTLY (forcing non-transactional execution) alongside other DDL like ADD COLUMN or CREATE TABLE.
- **WHY:** Because CONCURRENTLY statements cannot run inside a transaction block, an earlier DDL step such as ADD COLUMN commits immediately even if the subsequent CREATE INDEX CONCURRENTLY fails; retrying the migration without IF NOT EXISTS guards then fails permanently because the partially applied column or table already exists.
- **PROOF:** Squawk PG rule prefer-robust-stmts: a two-step migration adding `billing_email` followed by `CREATE INDEX CONCURRENTLY` cannot run in a transaction, so step 2 failing leaves `billing_email` committed and causes retries without `IF NOT EXISTS` to fail at step 1. ([source](https://github.com/sbdchd/squawk/blob/master/docs/docs/prefer-robust-stmts.md))

### `DB-132` — pg_table_rename_rolling_deploy_break (`PRIMARY`)
- **DON'T:** DO NOT rename a production PostgreSQL table directly with ALTER TABLE ... RENAME while multiple application versions are deployed.
- **WHEN:** When performing zero-downtime rolling deployments where old and new application replicas execute queries concurrently.
- **WHY:** During rolling deployments, older application instances still issue queries against the original table name, so renaming the table immediately breaks those live instances; safe renaming requires keeping the old name via ORM mapping, staging a view shim (though dropping the view and renaming still takes a brief ACCESS EXCLUSIVE lock), or dual-writing a shadow table via triggers.
- **PROOF:** Squawk PG rule renaming-table: multi-version deployments error when a table referenced by the old app version is renamed, requiring view shims or trigger-synced shadow tables. ([source](https://github.com/sbdchd/squawk/blob/master/docs/docs/renaming-table.md))

### `DB-135` — alembic_concurrent_index_autocommit (`PRIMARY`)
- **DON'T:** DO NOT call Alembic op.drop_index or op.create_index inside a default migration transaction without autocommit_block and postgresql_concurrently=True.
- **WHEN:** When writing Python schema upgrade or downgrade migrations in Alembic/SQLAlchemy targeting live PostgreSQL tables.
- **WHY:** Calling op.drop_index or op.create_index without autocommit_block and postgresql_concurrently=True emits blocking DDL inside the migration transaction that acquires an ACCESS EXCLUSIVE lock and halts table reads and writes.
- **PROOF:** Squawk rule require-concurrent-index-deletion Alembic/SQLAlchemy solution: op.drop_index("email_idx", schema="app") must be replaced with with op.get_context().autocommit_block(): and postgresql_concurrently=True. ([source](https://github.com/sbdchd/squawk/blob/master/docs/docs/require-concurrent-index-deletion.md))

### `DB-138` — pg_ddl_missing_lock_timeout (`PRIMARY`)
- **DON'T:** NEVER apply PostgreSQL DDL migrations without configuring a short lock_timeout (such as 1s) at the session, role, or connection level.
- **WHEN:** When executing schema migrations against a live PostgreSQL database with concurrent queries or open transactions.
- **WHY:** Without a short lock_timeout, a migration waiting to acquire a table lock blocks behind existing activity and causes subsequent writes and queries to pile up behind it; a 1-second lock_timeout cancels the migration so waiting queries can proceed until a retry succeeds.
- **PROOF:** Squawk safe_migrations guide: without lock_timeout = '1s' (or PGOPTIONS='-c lock_timeout=1s'), waiting DDL blocks other writes; with a 1s lock_timeout the migration errors and lets waiting queries proceed for retry. ([source](https://github.com/sbdchd/squawk/blob/master/docs/docs/safe_migrations.md))

### `DB-140` — pg_ddl_missing_statement_timeout (`PRIMARY`)
- **DON'T:** NEVER run database migrations without bounding query execution via statement_timeout (e.g., 5s), while tuning it upward for large concurrent index builds.
- **WHEN:** When executing PostgreSQL migrations where runaway statements could stall or where CONCURRENTLY index builds operate over large tables.
- **WHY:** An unbounded statement_timeout allows runaway migrations to consume excessive database resources and hold locks for too long, whereas a rigid low timeout like 5s will prematurely kill legitimate long-running concurrent index builds on large tables unless tuned to table size.
- **PROOF:** Squawk safe_migrations guide: set statement_timeout = '5s' prevents runaway migrations from consuming too many resources and holding locks too long, while noting concurrent index creation on large tables requires adjusting the timeout to database size. ([source](https://github.com/sbdchd/squawk/blob/master/docs/docs/safe_migrations.md))

### `DB-143` — django_orm_non_null_migration_lock (`PRIMARY`)
- **DON'T:** NEVER use Django ORM auto-generated migrations to change a nullable field (null=True) into a non-nullable field (null=False) on a live PostgreSQL table.
- **WHEN:** When converting a nullable Django model column (e.g., BooleanField(null=True)) to non-nullable with a default in a zero-downtime PostgreSQL deployment.
- **WHY:** Django's auto-generated migration SQL violates zero-downtime migration rules; without SeparateDatabaseAndState and deploying the model default before adding a BEFORE INSERT NULL-replacement trigger, backfilling existing NULLs, and adding a NOT VALID check constraint, deployments risk unsafe locks or NULL writes.
- **PROOF:** Squawk web-frameworks guide for Django ORM: auto-generated SQL fails Squawk rules and must be replaced with SeparateDatabaseAndState using pre-deployed model defaults, a BEFORE INSERT trigger (null_published_trigger), backfill UPDATE, CHECK (published is not null) NOT VALID, and validation. ([source](https://github.com/sbdchd/squawk/blob/master/docs/docs/web-frameworks.md))

### `DB-144` — sql_server_parallel_deadlocks (`PRIMARY`)
- **DON'T:** NEVER diagnose SQL Server "communication buffer resources" deadlocks as memory exhaustion or multi-session lock contention
- **WHEN:** SQL Server throws a deadlock error on "lock | communication buffer resources" and the XML deadlock graph shows multiple SPIDs executing the same code with e_waitPipeGetRow consumer waiters
- **WHY:** The deadlock occurs inside a single query's parallel execution exchange pipes (intra-query parallelism) rather than from low buffer memory or competing user transactions, so adding RAM or reordering table locks cannot resolve it; only tuning the parallel execution plan or capping MAXDOP eliminates the exchange-pipe cycle.
- **PROOF:** dba.SE thread "SQL Server: deadlocked on lock communication buffer resources" showing XML deadlock graph consumer waiters with event="e_waitPipeGetRow" across identical execution stacks ([source](https://dba.stackexchange.com/questions/49538/sql-server-deadlocked-on-lock-communication-buffer-resources))

### `DB-145` — sql_server_merge_locking (`PRIMARY`)
- **DON'T:** NEVER pass an unordered heap table-valued parameter into a concurrent multi-row SQL Server MERGE WITH (HOLDLOCK) statement
- **WHEN:** Two or more concurrent sessions execute MERGE ... WITH (HOLDLOCK) against the same target table using a table variable TYPE that lacks a clustered PRIMARY KEY
- **WHY:** A heap table variable guarantees no deterministic row processing order, so concurrent calls carrying reversed key pairs like (1,2) and (2,1) acquire exclusive locks in opposite order and deadlock against each other; furthermore, lacking a key uniqueness guarantee forces an eager Table Spool in tempdb for Halloween Protection.
- **PROOF:** dba.SE thread "Merge statement deadlocking itself" on usp_SaveCompanyUserData where @dataTable as a heap caused reversed-key deadlocks and an eager tempdb Table Spool ([source](https://dba.stackexchange.com/questions/23467/merge-statement-deadlocking-itself))

### `DB-146` — mysql_innodb_locking (`PRIMARY`)
- **DON'T:** NEVER assume MySQL InnoDB SELECT ... FOR UPDATE only locks rows that match all WHERE predicates and are returned to the caller
- **WHEN:** Running SELECT ... FOR UPDATE under InnoDB's default REPEATABLE-READ isolation level without a selective composite index covering the WHERE predicates
- **WHY:** Under REPEATABLE-READ, InnoDB places exclusive locks (clustered index record locks, reported as "locks rec but not gap waiting") on every row examined during the scan rather than only the final matching rows, massively inflating lock counts and causing deadlocks across unrelated records.
- **PROOF:** dba.SE thread "Meaning of 'locks rec but not gap waiting' in deadlock report" analyzing an InnoDB deadlock with 548 row locks on push_notifications ([source](https://dba.stackexchange.com/questions/116113/meaning-of-locks-rec-but-not-gap-waiting-in-deadlock-report))

### `DB-147` — sql_server_snapshot_isolation (`PRIMARY`)
- **DON'T:** NEVER assume enabling READ_COMMITTED_SNAPSHOT or SNAPSHOT isolation eliminates shared locks during foreign-key checks
- **WHEN:** Workloads execute concurrent writes against tables with foreign-key constraints under READ_COMMITTED_SNAPSHOT ON or SNAPSHOT isolation
- **WHY:** Even when a transaction operates under row-versioning isolation, SQL Server falls back to read-committed locking semantics and acquires shared (S) locks to validate foreign keys on writes, allowing concurrent writes or write-side-effecting reports to still block and deadlock.
- **PROOF:** dba.SE thread "Can foreign keys cause deadlocks and hinder READ COMMITTED SNAPSHOT?" citing SQLCAT guidance on FK validation under row-versioning isolation ([source](https://dba.stackexchange.com/questions/6905/can-foreign-keys-cause-deadlocks-and-hinder-read-committed-snapshot))

### `DB-148` — sql_server_temp_tables (`PRIMARY`)
- **DON'T:** NEVER execute ALTER TABLE on a local #temporary table inside a stored procedure on unpatched SQL Server 2008 R2 with lock partitioning
- **WHEN:** Concurrent sessions invoke a stored procedure that runs ALTER TABLE and DML on a #temporary table on SQL Server 2008 R2 prior to SP2 Cumulative Update 4 with lock partitioning enabled
- **WHY:** A lock-partitioning engine bug causes separate SPIDs' local #temp table instances to collide on the same object ID, resulting in one SPID holding an IX lock during DML while another holds a Sch-M lock for ALTER TABLE and deadlocking on a resource presumed session-private.
- **PROOF:** dba.SE thread "Deadlocks From Locks on Same Temporary Tables In Different Processes" showing SPID 63 (IX) and SPID 72 (Sch-M) deadlocking on object ID 455743580, fixed in SQL Server 2008 R2 SP2 CU4 ([source](https://dba.stackexchange.com/questions/30477/deadlocks-from-locks-on-same-temporary-tables-in-different-processes))

### `DB-149` — sql_server_deadlock_diagnostics (`PRIMARY`)
- **DON'T:** NEVER query %%lockres%% to resolve a SQL Server KEY deadlock hash without forcing the exact index tied to the deadlock's HOBT_ID
- **WHEN:** Translating a waitresource="KEY: dbid:hobtid (hash)" value from a SQL Server deadlock graph back to the conflicting row on a table with nonclustered indexes
- **WHY:** The %%lockres%% hash is computed per-HOBT (heap or B-tree partition) rather than globally per row, so omitting an INDEX(...) hint matching the index returned by sys.partitions for that hobtid lets SQL Server scan the clustered PK or wrong index and fail to find or misidentify the locked key.
- **PROOF:** dba.SE thread "How can I convert a key in a SQL Server deadlock report to the value?" demonstrating %%lockres%% mismatch unless WITH(NOLOCK INDEX([IX_MyTable_NonClustered_index])) is specified ([source](https://dba.stackexchange.com/questions/106762/how-can-i-convert-a-key-in-a-sql-server-deadlock-report-to-the-value))

### `DB-150` — postgresql_upsert_locking (`PRIMARY`)
- **DON'T:** NEVER rely on PostgreSQL INSERT ... ON CONFLICT DO NOTHING without deterministic row ordering to prevent multi-row insert deadlocks
- **WHEN:** Concurrent PostgreSQL transactions bulk-insert multi-row batches into a table with a unique/primary-key constraint using ON CONFLICT DO NOTHING
- **WHY:** ON CONFLICT DO NOTHING only suppresses unique-violation errors and does not coordinate lock acquisition order across batch rows; concurrent transactions inserting identical key tuples in differing orders mutually entangle on unique-index tuple locks and deadlock unless input rows are sorted via ORDER BY before insertion.
- **PROOF:** dba.SE thread "Deadlock with multi-row INSERTs despite ON CONFLICT DO NOTHING" showing bulk json_array_elements inserts deadlocking until sorted via ORDER BY in a CTE ([source](https://dba.stackexchange.com/questions/194756/deadlock-with-multi-row-inserts-despite-on-conflict-do-nothing))

### `DB-151` — sql_server_indexed_views (`PRIMARY`)
- **DON'T:** NEVER assume DML on two tables with no direct query overlap or foreign-key link is deadlock-free if both feed a SQL Server Indexed View
- **WHEN:** Concurrent stored procedures modify different base tables that are joined inside a materialized Indexed View (with a clustered index)
- **WHY:** SQL Server synchronously maintains the Indexed View during every base-table DML operation, internally acquiring locks on the view's covering nonclustered indexes and clustered view index in different orders depending on which base table is updated first, creating hidden cross-table deadlocks.
- **PROOF:** dba.SE thread "Resolving deadlock from 2 tables only related through indexed view" where DML on separate base tables collided on IX_follow_member_id_includes maintaining network_activity ([source](https://dba.stackexchange.com/questions/69699/resolving-deadlock-from-2-tables-only-related-through-indexed-view))

### `DB-152` — sql_server_isolation_levels (`PRIMARY`)
- **DON'T:** NEVER use READ UNCOMMITTED or WITH (NOLOCK) in production application code to eliminate lock blocking
- **WHEN:** Application queries read large, actively modified tables in SQL Server using READ UNCOMMITTED or NOLOCK hints instead of row-versioning isolation
- **WHY:** Beyond reading uncommitted dirty data, allocation-order scans under NOLOCK on concurrently modified large tables silently skip existing rows or return the same row twice as pages split and move, returning corrupted result sets to application callers.
- **PROOF:** dba.SE thread "Best situation to use READ UNCOMMITTED isolation level" documenting production procs returning wrong results via missed or duplicated rows during allocation-order scans ([source](https://dba.stackexchange.com/questions/206485/best-situation-to-use-read-uncommitted-isolation-level))

### `DB-153` — sql_server_index_deadlocks (`PRIMARY`)
- **DON'T:** NEVER run concurrent UPDATEs on indexed columns alongside non-covering SELECTs that trigger RID or bookmark lookups under READ COMMITTED
- **WHEN:** A heap or non-clustered-indexed table under READ COMMITTED experiences concurrent UPDATEs on an indexed column and SELECTs returning unindexed columns via that index
- **WHY:** The UPDATE acquires an X lock on the base table first and then an X lock on the nonclustered index, whereas the SELECT acquires an S lock on the nonclustered index first and then requests an S lock on the base table for the RID/bookmark lookup, creating an inverse-order conversion deadlock on a single table.
- **PROOF:** dba.SE thread "SQL Server Index Update Deadlock" where a 26-column SELECT with a RID lookup deadlocked against an UPDATE modifying an indexed column ([source](https://dba.stackexchange.com/questions/87688/sql-server-index-update-deadlock))

### `DB-154` — mysql_innodb_diagnostics (`PRIMARY`)
- **DON'T:** NEVER rely solely on SHOW ENGINE INNODB STATUS to capture infrequent critical deadlocks when noisy deadlocks also occur
- **WHEN:** A MySQL InnoDB instance has both a frequent low-priority deadlock and a rarer high-impact deadlock that must be diagnosed
- **WHY:** SHOW ENGINE INNODB STATUS only stores and displays the single most recent deadlock (LATEST DETECTED DEADLOCK), so every occurrence of the frequent benign deadlock overwrites the diagnostic record of the critical one unless innodb_print_all_deadlocks is enabled to write all deadlocks to the mysqld error log.
- **PROOF:** dba.SE thread "View last several innodb deadlocks" showing frequent daily deadlocks overwriting the critical deadlock in SHOW ENGINE INNODB STATUS ([source](https://dba.stackexchange.com/questions/87350/view-last-several-innodb-deadlocks))

### `DB-155` — sql_server_heap_locking (`PRIMARY`)
- **DON'T:** NEVER run concurrent single-row MERGE WITH (HOLDLOCK) upserts against a heap table with multiple unique nonclustered indexes
- **WHEN:** Multiple threads perform single-row MERGE ... WITH (HOLDLOCK) upserts alongside deletes on a volatile heap table (no clustered index)
- **WHY:** Serializable key-range locks do not exist for heap tables, so when a heap scan occurs SQL Server takes an IX lock followed by an object-level X lock across the entire heap, forcing heavy serialization and deadlocks even when each transaction touches only one row.
- **PROOF:** dba.SE thread "MERGE deadlocking prevention" on heap table [Cache] with two unique nonclustered indexes where single-row MERGE deadlocked via IX followed by object-level X locks ([source](https://dba.stackexchange.com/questions/187776/merge-deadlocking-prevention))

### `DB-157` — query_identifier_resolution (`PRIMARY`)
- **DON'T:** NEVER name a SQLite table column TRUE or FALSE in schemas queried with boolean literals.
- **WHEN:** Executing queries on SQLite 3.23.0 or newer that reference TRUE or FALSE in expressions against tables containing columns named TRUE or FALSE.
- **WHY:** Although SQLite 3.23.0 introduced TRUE and FALSE as keyword aliases for integers 1 and 0, backwards compatibility forces SQLite to resolve TRUE and FALSE as column identifiers whenever columns with those names exist, silently evaluating the column values instead of boolean constants.
- **PROOF:** SQLite Quirks §3.1 (SQLite 3.23.0, 2018-04-02 backwards-compatibility rule: columns named TRUE or FALSE override keyword literals) ([source](https://www.sqlite.org/quirks.html))

### `DB-158` — sql_dialect_compatibility (`PRIMARY`)
- **DON'T:** DO NOT use unquoted TRUE or FALSE boolean keywords in SQL targeting SQLite versions older than 3.23.0.
- **WHEN:** Running SQL queries or schema scripts containing TRUE or FALSE literals on SQLite builds released before version 3.23.0 (2018-04-02).
- **WHY:** SQLite has no separate BOOLEAN datatype and only added recognition of TRUE and FALSE keywords as aliases for integer values 1 and 0 in version 3.23.0, so older SQLite engines do not recognize TRUE and FALSE as boolean literals.
- **PROOF:** SQLite Quirks §3.1 (TRUE and FALSE keyword aliases introduced in SQLite 3.23.0 on 2018-04-02) ([source](https://www.sqlite.org/quirks.html))

### `DB-159` — datatype_representation (`PRIMARY`)
- **DON'T:** DO NOT assume SQLite stores or enforces a distinct BOOLEAN datatype separate from integer values 1 and 0.
- **WHEN:** Porting schemas, ORMs, or application validation from SQL databases with native BOOLEAN types into SQLite.
- **WHY:** SQLite lacks a separate BOOLEAN datatype and normally represents TRUE and FALSE as integers 1 and 0, meaning callers or serialization layers expecting a distinct boolean storage type encounter integer values instead.
- **PROOF:** SQLite Quirks §3.1 ("No Separate BOOLEAN Datatype": TRUE and FALSE represented as integers 1 and 0) ([source](https://www.sqlite.org/quirks.html))

### `DB-160` — schema_type_enforcement (`PRIMARY`)
- **DON'T:** DO NOT omit column datatypes in SQLite CREATE TABLE definitions if downstream consumers require typed columns.
- **WHEN:** Creating SQLite tables with untyped column lists such as CREATE TABLE t1(a,b,c,d); without explicit datatypes.
- **WHY:** Because SQLite treats column datatypes as optional, columns declared without a datatype have no type assigned at all, allowing any value of any type to be stored in those columns without constraint.
- **PROOF:** SQLite Quirks §3.3 ("The datatype is optional", CREATE TABLE t1(a,b,c,d);) ([source](https://www.sqlite.org/quirks.html))

### `DB-169` — semistructured_variant_column_reads (`PRIMARY`)
- **DON'T:** DO NOT read a Variant column bare or via ::Type cast when only one subcolumn branch is needed or variant types lack a common supertype.
- **WHEN:** When querying ClickHouse Variant(T1, T2, ...) columns serialized as separate option streams plus a discriminator stream.
- **WHY:** Accessing the column bare resolves the least common type of all variant types and throws an exception if none exists, while ::Type casting reads every variant subcolumn stream and converts values instead of reading only the target stream as Nullable via tuple-like c.Type access.
- **PROOF:** ClickHouse/ClickHouse#54864 (RFC: Semistructured Columns, Section 2) ([source](https://github.com/ClickHouse/ClickHouse/issues/54864))

### `DB-170` — semistructured_merge_type_coercion (`PRIMARY`)
- **DON'T:** NEVER expect background MergeTree merges to unify or convert conflicting data types stored inside JSON or Variant subcolumns.
- **WHEN:** When inserting heterogeneous JSON paths or mixed types into JSON or Variant columns across multiple MergeTree parts.
- **WHY:** Different types inside variants are never converted during part merges; merges only extend the variant data types by collecting more observed types, leaving all type conversion strictly to INSERT and SELECT execution.
- **PROOF:** ClickHouse/ClickHouse#54864 (RFC: Semistructured Columns, Section 3) ([source](https://github.com/ClickHouse/ClickHouse/issues/54864))

### `DB-171` — json_dynamic_column_analysis_overhead (`PRIMARY`)
- **DON'T:** NEVER query non-static column names on tables with JSON columns expecting untouched JSON columns to be skipped during query analysis.
- **WHEN:** When a MergeTree table contains JSON columns (enabling canHaveDynamicColumns) and a query references any column absent from the static schema.
- **WHY:** Because JSON columns act as opaque placeholders for dynamic subcolumns, querying any column not in the static schema triggers reading the path-and-type index stream of every JSON column in the table during query analysis.
- **PROOF:** ClickHouse/ClickHouse#54864 (RFC: Semistructured Columns, Section 3) ([source](https://github.com/ClickHouse/ClickHouse/issues/54864))

### `DB-172` — mvcc_mergetree_part_versioning (`PRIMARY`)
- **DON'T:** NEVER allow background merges or mutations to overlap source part sets with active transactions or target uncommitted future parts.
- **WHEN:** When operating part-level MVCC transactions (mintid/maxtid) with Snapshot Isolation on MergeTree tables alongside ALTERs and background merges.
- **WHY:** Snapshot Isolation requires forbidding concurrent merging or mutating operations with overlapping source part sets to uphold transactional ALTER conflict guarantees, and forbidding merges/mutations on future parts because creation of a future part can still be rolled back.
- **PROOF:** ClickHouse/ClickHouse#22086 ([RFC] Limited support for transactions in MergeTree tables) ([source](https://github.com/ClickHouse/ClickHouse/issues/22086))

### `DB-173` — special_mergetree_tx_conflicts (`PRIMARY`)
- **DON'T:** NEVER assume concurrent INSERT transactions are automatically conflict-free in ReplacingMergeTree or CollapsingMergeTree tables.
- **WHEN:** When running concurrent transactional INSERTs under part-level MVCC Snapshot Isolation on special *MergeTree table engines.
- **WHY:** While plain MergeTree INSERTs append disjoint new data parts without modifying existing objects, ReplacingMergeTree, CollapsingMergeTree, and related special engines introduce write-write semantics nuances across logically overlapping rows in separate parts.
- **PROOF:** ClickHouse/ClickHouse#22086 ([RFC] Limited support for transactions in MergeTree tables) ([source](https://github.com/ClickHouse/ClickHouse/issues/22086))

### `DB-174` — mergetree_transaction_query_scope (`PRIMARY`)
- **DON'T:** DO NOT execute non-transactional queries inside an active MergeTree transaction block expecting automatic out-of-band execution.
- **WHEN:** When running queries inside an explicit MVCC transaction whose Context carries a transaction ID (tid) for supported SELECT and INSERT operations.
- **WHY:** Part-level MVCC visibility via mintid/maxtid only covers supported transactional operations (such as SELECT and INSERT), so attempting to execute any non-transactional query inside the transaction throws an exception.
- **PROOF:** ClickHouse/ClickHouse#22086 ([RFC] Limited support for transactions in MergeTree tables) ([source](https://github.com/ClickHouse/ClickHouse/issues/22086))

### `DB-175` — mergetree_insert_atomicity_boundaries (`PRIMARY`)
- **DON'T:** DO NOT treat multi-block, multi-partition, Materialized View-cascading, or Distributed INSERTs as atomic without explicit transaction support.
- **WHEN:** When inserting more than one block, spanning multiple partitions, writing to tables with dependent Materialized Views, or inserting via Distributed tables without transaction support.
- **WHY:** Without transactional support, multi-block, multi-partition, dependent Materialized View, multi-table, and Distributed INSERTs are not atomic as a single unit, and consecutive SELECT queries are not guaranteed to read from one consistent snapshot.
- **PROOF:** ClickHouse/ClickHouse#32513 (Roadmap 2022: Support for Transactions) ([source](https://github.com/ClickHouse/ClickHouse/issues/32513))

### `DB-176` — lightweight_delete_masks (`PRIMARY`)
- **DON'T:** DO NOT use MergeTree Lightweight DELETE (delete-masks) for frequent OLTP-rate row updates and deletes.
- **WHEN:** When designing workloads that perform frequent row-level mutations on MergeTree tables using delete-mask Lightweight DELETE.
- **WHY:** Using delete-masks makes mutations lighter than full part rewrites, yet it explicitly does not enable frequent OLTP-style UPDATE/DELETE workloads on MergeTree storage.
- **PROOF:** ClickHouse/ClickHouse#32513 (Roadmap 2022: Lightweight DELETE) ([source](https://github.com/ClickHouse/ClickHouse/issues/32513))

### `DB-177` — query_connection_loss_cancellation (`PRIMARY`)
- **DON'T:** DO NOT run long-running interactive INSERT ... SELECT queries from fragile client connections expecting execution to survive disconnect by default.
- **WHEN:** When executing long-running INSERT ... SELECT over an interactive session prior to ClickHouse 26.8 or without background-finish enabled.
- **WHY:** ClickHouse attempts to send progress packets or read incoming cancellation packets over the client socket, catches a connection-loss exception, and terminates the query; even with background continuation, SELECT queries returning rows or INSERTs requiring client data cannot continue after disconnect.
- **PROOF:** ClickHouse/ClickHouse#49683 (resolved by #112816 in 26.8.1.1697) ([source](https://github.com/ClickHouse/ClickHouse/issues/49683))

### `DB-178` — refreshable_materialized_views (`PRIMARY`)
- **DON'T:** DO NOT use Refreshable Materialized Views for incremental time-partition imports, multi-query batch jobs, or cluster-coordinated scheduling.
- **WHEN:** When automating periodic data transformations using CREATE MATERIALIZED VIEW ... REFRESH schedules in ClickHouse.
- **WHY:** Refreshable Materialized Views run a single query and atomically replace the target table, explicitly excluding incremental partition-by-time imports, multi-query batch jobs, and cluster-wide job coordination; additionally, aligned schedules without RANDOMIZE FOR jitter risk DoSing upstream data sources.
- **PROOF:** ClickHouse/ClickHouse#33919 (Refreshable Materialized Views RFC, Out of scope & Proposed solution) ([source](https://github.com/ClickHouse/ClickHouse/issues/33919))

### `DB-179` — promql_range_vector_execution (`PRIMARY`)
- **DON'T:** DO NOT translate PromQL rate() or increase() over columnar ClickHouse storage as unordered SQL aggregation.
- **WHEN:** When querying or implementing PromQL rate and increase functions over time-series data stored in ClickHouse tables.
- **WHY:** Functions such as rate and increase operate on potentially huge range-vectors and depend on the order of elements inside each range-vector, breaking naive unordered columnar aggregation and requiring ordered series handling plus fingerprint/tag-index table separation.
- **PROOF:** ClickHouse/ClickHouse#57545 (Support for PromQL) ([source](https://github.com/ClickHouse/ClickHouse/issues/57545))

### `DB-180` — final_clause_index_pruning (`PRIMARY`)
- **DON'T:** DO NOT assume PREWHERE or secondary indices are applied alongside the FINAL clause on ClickHouse versions prior to the 2025 Roadmap fixes.
- **WHEN:** When querying deduplicating or collapsing MergeTree tables using SELECT ... FINAL combined with PREWHERE or secondary data-skipping indices on releases before #70210 and #70292.
- **WHY:** Support for PREWHERE with FINAL (#70210) and secondary indices with FINAL (#70292) was only introduced in the 2025 Roadmap cycle, so earlier versions do not leverage PREWHERE or secondary index filtering when FINAL is specified.
- **PROOF:** ClickHouse/ClickHouse#74046 (Roadmap 2025: #70210 PREWHERE with FINAL, #70292 secondary indices with FINAL) ([source](https://github.com/ClickHouse/ClickHouse/issues/74046))

### `DB-185` — parquet_s3_optimizer_double_scan (`PRIMARY`)
- **DON'T:** NEVER run unmaterialized `QUALIFY ROW_NUMBER() OVER (...) = 1` directly against wide S3-hosted Parquet tables in DuckDB 1.5.0 without isolating the scan in a `MATERIALIZED` CTE.
- **WHEN:** Querying wide (~90-column) S3-backed Parquet datasets in DuckDB 1.5.0 using top-1 deduplication via `QUALIFY ROW_NUMBER() OVER (PARTITION BY ... ORDER BY ...) = 1`.
- **WHY:** DuckDB 1.5.0's optimizer rewrites `ROW_NUMBER() ... = 1` into an `arg_max` + `HASH_GROUP_BY` -> `SEMI JOIN` plan that scans the remote Parquet files twice, and the second full-column scan bypasses range-request coalescing to issue individual HTTP GETs per column chunk per row group.
- **PROOF:** duckdb/duckdb#21348: Upgrading from DuckDB 1.4.4 to 1.5.0 on a 39-file, ~90-column S3 hive-partitioned Parquet dataset spiked S3 HTTP GETs from 81 (11.6s) to 4,214 (31.5s), whereas adding a `MATERIALIZED` CTE reduced requests to 214. ([source](https://github.com/duckdb/duckdb/issues/21348))

### `DB-186` — s3_recursive_globbing_amplification (`PRIMARY`)
- **DON'T:** NEVER leave `s3_allow_recursive_globbing` at its default enabled state when running hive-partitioned `QUALIFY` / `SEMI JOIN` queries over S3 Parquet prefixes in DuckDB 1.5.0.
- **WHEN:** Querying hive-partitioned Parquet layouts on S3 in DuckDB 1.5.0 where partition pruning regressions (#21347) or multi-probe plans inspect remote object keys.
- **WHY:** Recursive S3 globbing combined with hive partition pruning regressions discovers and probes excess remote Parquet files during scan planning and execution, nearly quadrupling wall-clock latency compared to disabling recursive globbing.
- **PROOF:** duckdb/duckdb#21348: Even with a `MATERIALIZED` CTE in DuckDB 1.5.0, leaving `s3_allow_recursive_globbing` enabled yielded 214 S3 GETs in 41.4s; setting `s3_allow_recursive_globbing=false` dropped requests to 82 and wall clock to 11.5s. ([source](https://github.com/duckdb/duckdb/issues/21348))

### `DB-187` — gcs_httpfs_glob_latency (`PRIMARY`)
- **DON'T:** NEVER rely on DuckDB's native `httpfs` `read_blob` with GCS HMAC credentials to scan multi-level wildcard glob paths across GCS Parquet buckets when throughput matters.
- **WHEN:** Reading or downloading wildcard-matched objects from Google Cloud Storage (`gs://.../pattern=*/.../*.parquet`) in Python DuckDB using `INSTALL httpfs` and `TYPE GCS` HMAC secrets.
- **WHY:** DuckDB's native `httpfs` globbing and sequential GCS HMAC fetch path incurs roughly 6x slower execution than registering `fsspec`/`gcsfs` and up to 20x slower execution than concurrent GCloud REST API transfers.
- **PROOF:** duckdb/duckdb#15140: Five iterations of `SELECT * FROM read_blob("gs://.../pattern=*/.../*.parquet")` took 496.5s (~100s/run) via `httpfs` + GCS `CREATE SECRET`, versus 84.2s (~17s/run) via `register_filesystem(filesystem("gs"))` (`fsspec`/`gcsfs`) and ~5s concurrent via GCloud REST API. ([source](https://github.com/duckdb/duckdb/issues/15140))

### `DB-188` — catalog_ddl_if_exists_type_mismatch (`PRIMARY`)
- **DON'T:** NEVER execute `DROP TABLE IF EXISTS <name>` in DuckDB without verifying that `<name>` is not already bound to a `VIEW` in the catalog.
- **WHEN:** Running idempotent DDL cleanup or schema-migration scripts in DuckDB where an identifier may previously have been created as a `VIEW` instead of a `TABLE`.
- **WHY:** The `IF EXISTS` guard only suppresses errors when the object name is absent from the catalog; when a catalog entry exists with a different object type (`View` vs `Table`), DuckDB throws a `CatalogException` and aborts the statement.
- **PROOF:** duckdb/duckdb#13620: Running `CREATE TABLE t1 (i integer); CREATE VIEW v1 AS SELECT * FROM t1; DROP TABLE IF EXISTS v1;` in DuckDB v1.0.1-dev2361 fails with `Catalog Error: Existing object ... is of type View, trying to replace with type Table`. ([source](https://github.com/duckdb/duckdb/issues/13620))

### `DB-189` — csv_encodings_fullwidth_corruption (`PRIMARY`)
- **DON'T:** NEVER ingest Windows-1251 CSV files using `read_csv(..., encoding = 'windows-1251-2000')` with the `encodings` extension without verifying delimiter tokenization and digit decoding.
- **WHEN:** Using DuckDB's `encodings` extension (`INSTALL encodings; LOAD encodings;`) to parse `cp1251` CSV files via `read_csv` with `encoding = 'windows-1251-2000'` and ASCII delimiters like `;`.
- **WHY:** The `windows-1251-2000` transcoding path maps ASCII digits and punctuation (`;`, `,`, `.`) to Unicode fullwidth codepoints before CSV delimiter detection runs, so the ASCII `delim` fails to match and every row is emitted as a single unparsed string column.
- **PROOF:** duckdb/duckdb#19267: In DuckDB v1.4.0 (via JDBC/DBeaver), loading a cp1251 CSV (`1,4;1,4;Інсуліни`) with `encodings` and `encoding='windows-1251-2000', delim=';'` decodes ASCII bytes to fullwidth Unicode (`１，４；１，４；Інсуліни`) and collapses all fields into a single column. ([source](https://github.com/duckdb/duckdb/issues/19267))

### `DB-190` — window_sort_oom_despite_temp_spill (`PRIMARY`)
- **DON'T:** NEVER assume setting `temp_directory`, capping `memory_limit` below 50% of host RAM, and lowering `threads` guarantees spill-safe execution for `QUALIFY row_number() OVER (...)` plus `ORDER BY` on high-core Linux servers.
- **WHEN:** Executing multi-threaded window `ROW_NUMBER()` + `QUALIFY` + `ORDER BY` materializations in DuckDB 0.9.2 on high-memory Linux instances even when `temp_directory` and conservative `memory_limit` settings are configured.
- **WHY:** Multi-threaded window partitioning and final sorting attempt large contiguous block allocations (`~13.2 MB`) that fail to spill or fall back gracefully under the buffer manager's memory accounting, triggering an OOM abort even while hundreds of gigabytes of system RAM remain unused.
- **PROOF:** duckdb/duckdb#9880: In DuckDB 0.9.2 on a 64-vCPU / 500GB RAM GCP Linux host with `SET threads TO 16`, `SET memory_limit = '200GB'`, and `SET temp_directory='tmp'`, a `CREATE TABLE ... AS SELECT ... QUALIFY row_number() OVER (PARTITION BY A, B ORDER BY C DESC) <= 5 ORDER BY A, B, D ASC` query aborted with `Out of Memory Error: Failed to allocate block of 13230080 bytes` despite 300GB free RAM. ([source](https://github.com/duckdb/duckdb/issues/9880))

### `DB-191` — csv_gzip_decompression_memory_wall (`PRIMARY`)
- **DON'T:** NEVER stream-convert high-compression-ratio `.csv.gz` archives to `.parquet` in DuckDB when the uncompressed CSV payload approaches or exceeds available memory.
- **WHEN:** Running compressed `.csv.gz` to `.parquet` conversion pipelines in DuckDB where the gzip file looks small on disk (e.g., 1GB) but expands 100x upon decompression.
- **WHY:** Because the conversion path reads the uncompressed CSV stream into memory rather than streaming bounded chunks end-to-end, memory consumption scales with the decompressed CSV size rather than the compressed `.csv.gz` file size and exhausts RAM.
- **PROOF:** duckdb/duckdb#2816: Converting a 1GB `.csv.gz` archive representing 100GB of uncompressed CSV into `.parquet` fails unless the uncompressed CSV size is `<<` than available RAM because the uncompressed data is buffered in memory. ([source](https://github.com/duckdb/duckdb/issues/2816))

### `DB-192` — s3_remote_database_attach_failure (`PRIMARY`)
- **DON'T:** NEVER assume `ATTACH 's3://bucket/path/db.duckdb' AS ... (READ_ONLY)` can directly mount a remote DuckDB database file on S3 using `httpfs` and `SET s3_*` settings.
- **WHEN:** Attempting to attach an existing `.duckdb` database file stored on Amazon S3 via `ATTACH 's3://...' (READ_ONLY)` after configuring `httpfs` session variables.
- **WHY:** The `ATTACH` storage opener fails to resolve or open the S3 URI as an existing database file in read-only mode and aborts immediately with a catalog existence error rather than mounting the remote database.
- **PROOF:** duckdb/duckdb#10409: On DuckDB v0.9.3-dev3121 with `httpfs` installed/loaded and `s3_region`/`s3_access_key_id`/`s3_secret_access_key` configured, `attach 's3://bucket/path/to/test.duckdb' as test (READ_ONLY)` fails with `Catalog Error: Cannot open database "s3://bucket/path/to/test.duckdb" in read-only mode: database does not exist`. ([source](https://github.com/duckdb/duckdb/issues/10409))

### `DB-193` — sql_sampling_precedence (`PRIMARY`)
- **DON'T:** NEVER assume DuckDB USING SAMPLE executes after WHERE like LIMIT, nor expect consistent WHERE ordering across JOIN and non-JOIN queries
- **WHEN:** Writing DuckDB SQL queries that combine USING SAMPLE with a WHERE filter, with or without a JOIN clause
- **WHY:** Without a JOIN, DuckDB evaluates USING SAMPLE immediately after FROM and before WHERE even though syntax forces it after WHERE/GROUP BY; selective filters then drop the sampled rows and yield empty results, whereas adding a JOIN flips precedence to FROM -> JOIN -> WHERE -> USING SAMPLE.
- **PROOF:** duckdb/duckdb#10988 (reproduced): FROM df SELECT df.i WHERE df.i > 8 USING SAMPLE 1 on range(10) returns no rows most of the time, unlike LIMIT 1 which always returns 1 row. ([source](https://github.com/duckdb/duckdb/issues/10988))

### `DB-194` — sql_aggregation_sampling_order (`PRIMARY`)
- **DON'T:** DO NOT append USING SAMPLE after GROUP BY in DuckDB expecting post-aggregation sampling equivalent to LIMIT
- **WHEN:** Executing DuckDB aggregate queries that combine GROUP BY (including GROUP BY ()) with a trailing USING SAMPLE N clause
- **WHY:** Despite syntactic placement after GROUP BY and before LIMIT, DuckDB semantically evaluates USING SAMPLE before GROUP BY in single-table queries (FROM -> USING SAMPLE -> WHERE -> GROUP BY -> LIMIT), causing aggregates like sum() to run over only the sampled subset and emit random partial results.
- **PROOF:** duckdb/duckdb#10988 (reproduced): FROM df SELECT sum(df.i) GROUP BY () USING SAMPLE 1 on range(10) produces random outputs from sampled rows rather than the full-table sum returned by LIMIT 1. ([source](https://github.com/duckdb/duckdb/issues/10988))

### `DB-196` — wal_syscall_observability (`PRIMARY`)
- **DON'T:** DO NOT equate normal WAL fsync latency metrics with healthy WAL I/O while diagnosing Raft leader instability or BoltDB commit spikes.
- **WHEN:** Raft/WAL storage engines instrumented only for fsync duration when experiencing frequent leader changes and multi-second BoltDB commit stalls.
- **WHY:** The write() syscall inside WAL encoder.encode precedes fsync() and can stall for seconds due to Linux kernel or filesystem bugs while WAL fsync metrics stay normal (<=70ms) and goroutine CPU appears idle, hiding the exact I/O stall starving Raft heartbeats.
- **PROOF:** etcd-io/etcd#17615 (BoltDB commits spiked up to 4s and triggered constant leader changes while WAL fsync never exceeded 70ms; biolatency/ext4slower traced the stall to a kernel write() syscall bug fixed by kernel upgrade). ([source](https://github.com/etcd-io/etcd/issues/17615))

### `DB-198` — raft_membership_quorum_trap (`PRIMARY`)
- **DON'T:** NEVER add a voting member with an unverified or unreachable peer URL to a single-node Raft cluster before the new peer is ready to join.
- **WHEN:** Expanding a 1-node etcd cluster to 2 members via etcdctl member add --peer-urls when the second member is offline or misconfigured.
- **WHY:** Adding a second voting member immediately raises Raft quorum from 1 to 2; if the peer URL is wrong (e.g. client port 22379 or wrong scheme) or unreachable, the cluster loses quorum instantaneously and blocks all subsequent Raft proposals, including etcdctl member update to fix the URL.
- **PROOF:** etcd-io/etcd#6420 (adding member 6cba1075ac9d26b5 with typoed --peer-urls=https://localhost:22379 to a 1-node cluster immediately caused subsequent etcdctl member update to fail with context deadline exceeded). ([source](https://github.com/etcd-io/etcd/issues/6420))

### `DB-200` — quorum_loss_offline_recovery (`PRIMARY`)
- **DON'T:** DO NOT attempt online etcdctl membership repairs or blindly run --force-new-cluster on an arbitrary survivor after irreparable majority quorum loss.
- **WHEN:** Disasters where a majority of Raft voting members are permanently destroyed (e.g., 3 of 5 nodes lost) leaving multiple survivors.
- **WHY:** Online etcdctl commands require Raft quorum and fail permanently when a majority is gone, while invoking --force-new-cluster on one of multiple remaining survivors without inspecting stored revisions via etcdutl snapshot status risks electing a stale node and discarding committed writes held by another survivor.
- **PROOF:** etcd-io/etcd#17638 (documents why online recovery procedures fail after permanent majority loss and why 2-of-5 survivor recovery requires offline revision inspection via etcdutl snapshot status and offline dataDir membership edits). ([source](https://github.com/etcd-io/etcd/issues/17638))

### `DB-206` — consensus_fsync_durability (`PRIMARY`)
- **DON'T:** NEVER assume default non-serializable etcd reads remain linearizable when storage can drop un-fsynced writes across node kills.
- **WHEN:** Running a 5-node etcd 3.5.3 cluster under concurrent revision-guarded writes, node kills, and loss of un-fsynced writes (e.g. Jepsen lazyfs).
- **WHY:** Losing un-fsynced writes when nodes are killed allows committed state observed by a prior linearizable read to vanish on recovery, causing a subsequent non-serializable read nearly five seconds later to return a pre-write value.
- **PROOF:** etcd-io/etcd#14140: Under Jepsen --lazyfs --nemesis kill on etcd 3.5.3, tx T3 appended 16 (guarded by revision equality) and T4 read [... 15 16], yet T2 starting ~5s after T4 completed read stale [... 15] without using serializable reads. ([source](https://github.com/etcd-io/etcd/issues/14140))

### `DB-207` — watch_liveness_failover (`PRIMARY`)
- **DON'T:** DO NOT rely on default etcd v3 watches to time out and surface an error when an endpoint freezes or loses connectivity silently.
- **WHEN:** Running ETCDCTL_API=3 etcdctl watch (or default v3 watch streams) against an etcd server that becomes unresponsive (e.g. SIGSTOP) without closing the socket.
- **WHY:** When the server process is frozen via SIGSTOP or suffers complete silent connectivity loss without failing the stream, the watch blocks indefinitely instead of timing out, preventing callers from propagating errors and retrying against healthy endpoints.
- **PROOF:** etcd-io/etcd#8980: Running ETCDCTL_API=3 etcdctl watch --prefix "" and sending SIGSTOP to etcd causes the watch to block forever instead of failing after a timeout. ([source](https://github.com/etcd-io/etcd/issues/8980))

### `DB-208` — cluster_pubsub_scaling (`PRIMARY`)
- **DON'T:** DO NOT scale Redis Cluster horizontally expecting higher Pub/Sub publish throughput across more cluster nodes.
- **WHEN:** Using Redis Cluster Pub/Sub across multi-node clusters where clients publish and subscribe on arbitrary cluster nodes.
- **WHY:** Redis Cluster broadcasts every PUBLISH to every other node in the cluster, bounding total Pub/Sub throughput by network bisection_bandwidth / (node_count * message_size); adding nodes or enlarging messages scales RPS negatively down toward hundreds of RPS.
- **PROOF:** redis/redis#2672 ("Redis Cluster PubSub - Scalability Issues"): cluster-wide broadcast reduces throughput to 12.5K RPS (10 nodes, 1KB msgs, 1 Gbps) and 500 RPS (50 nodes, 5KB msgs) vs >100K RPS on a single Redis instance. ([source](https://github.com/redis/redis/issues/2672))

### `DB-209` — sentinel_networking_epoll (`PRIMARY`)
- **DON'T:** NEVER point Redis Sentinel at a Kubernetes ClusterIP service endpoint that can surface socket EPOLLERR without resetting errored connections.
- **WHEN:** Running Redis Sentinel (e.g., Redis 6.0.7 in Kubernetes redis-ha deployments) connected to a ClusterIP announce endpoint on port 6379.
- **WHY:** When ClusterIP-backed sockets enter an error state, epoll_pwait immediately emits EPOLLERR on those file descriptors and Sentinel retries recvfrom() returning -1 EAGAIN over 100 times per second in a tight non-blocking loop, saturating CPU at 100% even across Redis restarts.
- **PROOF:** redis/redis#9956: strace showed repeating epoll_pwait returning EPOLLERR on sockets 10 and 11 (pointing to redis-cluster-announce ClusterIP:6379) followed by recvfrom() = -1 EAGAIN >100x/sec, pinning Sentinel at 100% CPU. ([source](https://github.com/redis/redis/issues/9956))

### `DB-210` — cluster_nat_discovery (`PRIMARY`)
- **DON'T:** DO NOT deploy Redis Cluster nodes inside Docker containers across separate hosts without explicit announce-ip and announce-port overrides.
- **WHEN:** Running multi-host containerized Redis Cluster deployments where container-internal network addresses differ from host-routable endpoints.
- **WHY:** Without announce-ip and announce-port configuration, each Dockerized Redis Cluster node advertises its private internal Docker container address to peer nodes, which is unroutable and unreachable from cluster nodes on other hosts.
- **PROOF:** redis/redis#2527 ("Redis cluster should support announce-ip & announce-port"): cross-host Dockerized Redis Cluster nodes advertise internal Docker IP addresses unreachable from other hosts. ([source](https://github.com/redis/redis/issues/2527))

### `DB-211` — module_abi_arm64_crash (`PRIMARY`)
- **DON'T:** DO NOT upgrade to Redis 8.6.3 with redisearch.so enabled on ARM64 hosts without verifying CPU instruction compatibility of the loaded module.
- **WHEN:** Starting Redis 8.6.3 on 64-bit ARM (ARM CNTVCT @ 54 ticks/us) with /usr/local/lib/redis/modules/redisearch.so loaded at boot.
- **WHY:** During module initialization, TracingRedisModule_Init invokes tracing_redismodule::try_init and tracing_core::callsite::register_dispatch, executing an invalid/illegal instruction (invalidFunctionWasCalled) that raises signal 4 (SIGILL, si_code 1) and aborts startup.
- **PROOF:** redis/redis#15175 ("[CRASH] redis 8.6.3 fails to start"): ARM64 startup crashes with signal 4 (si_code 1) at TracingRedisModule_Init -> tracing_redismodule::try_init -> tracing_core::callsite::register_dispatch in redisearch.so. ([source](https://github.com/redis/redis/issues/15175))

### `DB-212` — platform_rosetta_crash (`PRIMARY`)
- **DON'T:** DO NOT run x86_64 Redis 6.0.9 binaries under Rosetta 2 translation on Apple Silicon M1 machines.
- **WHEN:** Starting an x86_64-compiled redis-server 6.0.9 binary (Darwin 20.1.0 x86_64) as a non-root user on Apple Silicon M1.
- **WHY:** During initial Lua subsystem execution (luaD_call), freeing memory via tiny_free_no_lock enters _platform_memset$VARIANT$Rosetta and accesses an invalid memory address (0x306018000), crashing immediately at startup with SIGSEGV (signal 11, si_code 2).
- **PROOF:** redis/redis#8062: Redis 6.0.9 Darwin x86_64 binary crashed at uptime 0s with signal 11 (si_code 2) accessing 0x306018000 in _platform_memset$VARIANT$Rosetta via tiny_free_no_lock <- luaD_call. ([source](https://github.com/redis/redis/issues/8062))

### `DB-213` — connection_auth_handshake (`PRIMARY`)
- **DON'T:** DO NOT pass a single password token to HELLO AUTH or assume HELLO can substitute for CLIENT SETINFO in one connect command.
- **WHEN:** Establishing authenticated Redis 7.2+ RESP3 connections while declaring client library/name metadata or starting a MULTI pipeline.
- **WHY:** Unlike standalone AUTH, HELLO strictly requires both username and password arguments (passing only one raises ERR Syntax error in HELLO option 'AUTH'), and HELLO does not support CLIENT SETINFO while MULTI requires prior auth—forcing at least 3 separate connect commands.
- **PROOF:** redis/redis#12598: `hello 3 AUTH human` fails with `(error) ERR Syntax error in HELLO option 'AUTH'`, and Redis 7.2 `HELLO` omits `CLIENT SETINFO`, requiring at least 3 handshake commands. ([source](https://github.com/redis/redis/issues/12598))

### `DB-214` — streams_consumer_trimming (`PRIMARY`)
- **DON'T:** DO NOT rely on plain XTRIM to prune Redis Streams when multiple consumer groups require guaranteed delivery before message deletion.
- **WHEN:** Operating Redis Streams with multiple consumer groups where unacknowledged entries must persist while stream memory stays bounded.
- **WHY:** XTRIM has no built-in mode to delete only entries acknowledged by all consumer groups; naive count-based trimming risks deleting entries still unacknowledged by lagging groups, while skipping trimming lets the stream grow unbounded unless custom Lua logic checks group state.
- **PROOF:** redis/redis#5774 ("Feature Request: XTRIM option that deletes all messages already acknowledged by all groups"): operators must write custom Lua scripts to avoid unbounded stream growth or premature deletion of unacknowledged messages. ([source](https://github.com/redis/redis/issues/5774))

### `DB-215` — streams_retention_replay (`PRIMARY`)
- **DON'T:** DO NOT use XADD MAXLEN alone to guarantee a time-based replay window back to a prior database backup snapshot.
- **WHEN:** Using Redis Streams with XREAD to replay post-backup events into freshly restored environments under variable daily ingestion rates.
- **WHY:** Because XADD MAXLEN enforces only an entry-count cap and lacks native MAXAGE/MINVAL timestamp pruning, high-traffic days saturate the count limit quickly and evict entries newer than the backup snapshot, silently breaking backup-to-live replay completeness.
- **PROOF:** redis/redis#4450 ("Streams feature request: MAXAGE optional argument for XADD"): count-only MAXLEN fails to guarantee retention back to the last backup image across variable daily message volumes. ([source](https://github.com/redis/redis/issues/4450))

### `DB-216` — hash_field_expiration (`PRIMARY`)
- **DON'T:** NEVER invoke EXPIRE key field <seconds> expecting per-field TTL eviction inside a Redis Hash object.
- **WHEN:** Storing per-item expiring values inside a single Redis Hash key using HSET key field value alongside EXPIRE.
- **WHY:** Redis EXPIRE operates exclusively on top-level keys (`EXPIRE key seconds`) rather than hash field arguments; passing a field name fails command syntax, and setting EXPIRE on the hash key evicts the entire hash container instead of individual fields.
- **PROOF:** redis/redis#1042 ("Allow to set an expiration on hash field"): EXPIRE only accepts and applies an expiration time to the top-level key object, not individual hash fields. ([source](https://github.com/redis/redis/issues/1042))

### `DB-217` — lua_script_cache_management (`PRIMARY`)
- **DON'T:** DO NOT deploy versioned Lua scripts into Redis without persisting every loaded SHA1 digest externally.
- **WHEN:** Upgrading or rotating Lua scripts in a long-lived Redis instance where obsolete scripts must later be audited or purged.
- **WHY:** Redis only exposes SCRIPT EXISTS <sha1> for caller-provided hashes and provides no SCRIPT LIST or SCRIPT GET command to enumerate cached SHA1 digests or inspect their script bodies, leaving unrecorded old scripts undiscoverable for selective removal.
- **PROOF:** redis/redis#3846 ("SCRIPT LIST command desirable"): without knowing a script's SHA1 ahead of time, there is no command to list cached SHA1 digests or retrieve loaded script bodies for targeted deletion. ([source](https://github.com/redis/redis/issues/3846))

### `DB-218` — sorted_set_scheduling_queues (`PRIMARY`)
- **DON'T:** DO NOT build a Redis Sorted Set delayed-job queue expecting blocking pop semantics comparable to BLPOP on Lists.
- **WHEN:** Implementing Unix-timestamp scheduling queues with ZADD and a ZRANGEBYSCORE + ZREMRANGEBYRANK Lua script when queues may be empty or hold only future-due scores.
- **WHY:** Redis Sorted Sets lack a blocking score-threshold pop command (zwatch), so whenever no element has score <= current_time, workers cannot block server-side and must fall back to client-side sleep() polling loops that either add scheduling latency or waste round trips.
- **PROOF:** redis/redis#2801 ("request for a command to turn sorted sets into scheduling queues with blocking pop support"): ZRANGEBYSCORE + ZREMRANGEBYRANK Lua pops force clients into sleep() polling loops when empty or waiting for future scores. ([source](https://github.com/redis/redis/issues/2801))

### `DB-219` — lua_script_transactions (`PRIMARY`)
- **DON'T:** NEVER execute Lua scripts via EVALSHA inside a MULTI transaction block.
- **WHEN:** Running atomic multi-command transactions in Redis using MULTI/EXEC with cached Lua scripts.
- **WHY:** Because traditional Redis Lua scripts are ephemeral client extensions rather than persistent, replicated server state, they can disappear by contract and cause EVALSHA inside MULTI to fail when the script is missing.
- **PROOF:** redis/redis#8693 explicitly states that 'Using EVALSHA inside MULTI is inherently risky' because Lua scripts are 'Not managed by Redis' and 'By contract, may disappear and need to be re-loaded by the client'. ([source](https://github.com/redis/redis/issues/8693))

### `DB-220` — lua_script_parameterization (`PRIMARY`)
- **DON'T:** NEVER interpolate dynamic keys or argument values into Lua script strings on the client before calling EVAL.
- **WHEN:** Invoking parameterized Redis Lua logic from application clients where key names or runtime inputs vary per request.
- **WHY:** Rendering script text on the client instead of passing parameters through KEYS and ARGV creates distinct script bodies per request, forcing inefficient repeated EVAL calls or fragile EVALSHA/EVAL fallback logic instead of reusable server-side parameterization.
- **PROOF:** redis/redis#8693 notes that 'EVAL inadvertently promotes the wrong pattern of rendering scripts on the client side instead of using KEYS and ARGV' and forces clients into inefficient EVAL-only execution or complex EVALSHA fallback logic. ([source](https://github.com/redis/redis/issues/8693))

### `DB-221` — lua_script_persistence (`PRIMARY`)
- **DON'T:** DO NOT treat EVAL-loaded Lua scripts as durable, replicated stored procedures that clients never need to reload.
- **WHEN:** Extending Redis with server-side application logic via traditional Lua scripts instead of persistent Redis Functions.
- **WHY:** Traditional Redis Lua scripts are treated as client-side code rather than server-managed state, so by contract they are neither guaranteed persistent nor replicated and may vanish, breaking callers that omit EVALSHA-to-EVAL reload fallback.
- **PROOF:** redis/redis#8693 contrasts Lua scripts with Redis Functions, documenting that Lua scripts are 'Not managed by Redis', 'By contract, may disappear and need to be re-loaded by the client', and 'cannot be considered a way to extend Redis, like stored procedures'. ([source](https://github.com/redis/redis/issues/8693))

### `DB-222` — lua_script_observability (`PRIMARY`)
- **DON'T:** DO NOT rely on EVALSHA digests alone to identify and trace Redis Lua script executions during live MONITOR debugging.
- **WHEN:** Inspecting live command traffic with Redis MONITOR to diagnose production script behavior or performance issues.
- **WHY:** EVALSHA transmits and exposes opaque SHA hashes rather than named procedures, producing meaningless hashes in MONITOR sessions that prevent operators from readily identifying which server-side logic is executing.
- **PROOF:** redis/redis#8693 documents that with EVAL/EVALSHA, 'Meaningless SHAs are harder to identify and debug, e.g. in a MONITOR session'. ([source](https://github.com/redis/redis/issues/8693))

### `DB-223` — managed_postgres_role_bootstrapping (`PRIMARY`)
- **DON'T:** NEVER run stock Supabase init-db or migration scripts unmodified against an AWS RDS PostgreSQL instance.
- **WHEN:** Self-hosting Supabase middleware decoupled onto AWS RDS PostgreSQL (e.g., RDS Postgres 15.2) using the default RDS postgres primary user.
- **WHY:** AWS RDS restricts the default postgres master role from holding SUPERUSER or REPLICATION privileges, so init scripts executing ALTER USER supabase_admin WITH SUPERUSER CREATEDB CREATEROLE REPLICATION BYPASSRLS fail with "ERROR: must be superuser to alter superuser roles or change superuser attribute", and extensions like pgjwt cannot install via normal superuser paths and require AWS Trusted Language Extensions.
- **PROOF:** supabase/postgres#657 (AWS RDS PostgreSQL 15.2 init-db failure during Helicone docker-compose setup) ([source](https://github.com/supabase/postgres/issues/657))

### `DB-224` — container_init_socket_authentication (`PRIMARY`)
- **DON'T:** NEVER override POSTGRES_USER to a non-postgres username when launching the supabase/postgres Docker image.
- **WHEN:** Starting a fresh supabase/postgres container with -e POSTGRES_USER=<custom> and -e POSTGRES_DB=<custom> during container initialization.
- **WHY:** Container bootstrap scripts run as the OS user postgres and connect over the local Unix socket /var/run/postgresql/.s.PGSQL.5432, where pg_hba.conf line 83 enforces "local all all peer". Because the requested database user does not match the authenticated OS user postgres, Postgres rejects the connection with FATAL: Peer authentication failed and the container exits with status 2.
- **PROOF:** supabase/postgres#679 (FATAL: Peer authentication failed for user "custom", exit status 2) ([source](https://github.com/supabase/postgres/issues/679))

### `DB-227` — extension_key_script_boot_failure (`PRIMARY`)
- **DON'T:** NEVER boot supabase/postgres:15.8.1.039 or 17.0.1.035-orioledb with a custom config_file unless pgsodium_getkey exists or vault.getkey_script is overridden.
- **WHEN:** Starting supabase/postgres:15.8.1.039 or 17.0.1.035-orioledb against an existing data directory via postgres -c config_file=/etc/postgresql/postgresql.conf.
- **WHY:** During server startup, pgsodium loads its primary server secret key and immediately checks for /usr/share/postgresql/extension/pgsodium_getkey. When that script is absent from the image or unconfigured via vault.getkey_script, PostgreSQL aborts startup with FATAL: The getkey script "/usr/share/postgresql/extension/pgsodium_getkey" does not exist.
- **PROOF:** supabase/postgres#1445 (FATAL pgsodium_getkey missing on 15.8.1.039 and 17.0.1.035-orioledb while 15.8.1.034 booted) ([source](https://github.com/supabase/postgres/issues/1445))

### `DB-230` — tls_certificate_hostname_validation (`PRIMARY`)
- **DON'T:** NEVER provision PostgreSQL SSL root certificates that identify the server solely via the legacy Common Name (CN) field without SANs.
- **WHEN:** Connecting modern Go (golang 1.6+) PostgreSQL clients over TLS/SSL to hosted Postgres instances.
- **WHY:** The Common Name field was deprecated in RFC 2818 in favor of Subject Alternative Names; modern Go TLS stacks reject certificates that rely exclusively on the legacy CN field, causing SSL handshakes to fail for Go database drivers.
- **PROOF:** supabase/postgres#73 (Golang 1.6+ SSL connection failures against Supabase Postgres root cert relying on RFC 2818-deprecated CN) ([source](https://github.com/supabase/postgres/issues/73))

### `DB-231` — dev_prod_collation_parity (`PRIMARY`)
- **DON'T:** NEVER assume CREATE COLLATION with provider = icu will succeed in hosted Supabase production merely because local supabase start tests pass.
- **WHEN:** Developing and testing PostgreSQL migrations locally via supabase start on macOS/Docker and deploying them to hosted Supabase instances.
- **WHY:** The local development Postgres build enables ICU support while hosted production Postgres was built with ICU disabled, so deterministic=false ICU collations such as "CREATE COLLATION test_icu (provider = icu, locale = 'und-u-ks-level2', deterministic = false)" pass local test suites and fail on production deployment.
- **PROOF:** supabase/postgres#489 (CREATE COLLATION provider = icu succeeds locally and errors in hosted production) ([source](https://github.com/supabase/postgres/issues/489))

### `DB-234` — timezone_build_verification (`PRIMARY`)
- **DON'T:** NEVER verify a containerized Postgres server's active timezone rules by querying pg_timezone_names or inspecting OS /usr/share/zoneinfo and apk list -I tzdata.
- **WHEN:** Auditing timezone currency inside Nix-built/Alpine-packaged Postgres images such as public.ecr.aws/supabase/postgres:17.6.1.136-17.6.1.173.
- **WHY:** pg_timezone_names is a view over the compiled --with-system-tzdata directory (Nix tzdata-2025b) and therefore cannot expose its own staleness, whereas apk list -I tzdata and /usr/share/zoneinfo report Alpine's newer tzdata-2026d that Postgres ignores; only inspecting pg_config --configure reveals the compiled Nix tzdata path.
- **PROOF:** supabase/postgres#2465 (pg_config --configure shows tzdata-2025b while apk list -I tzdata reports tzdata-2026d-r0 in 17.6.1.173) ([source](https://github.com/supabase/postgres/issues/2465))

### `DB-236` — cross_arch_build_parity (`PRIMARY`)
- **DON'T:** DO NOT rely on local supabase start CLI-bundled images or aarch64 builds to rule out PL/pgSQL SET LOCAL ROLE backend segfaults on x86_64 production images
- **WHEN:** Validating privilege-denial handling or PL/pgSQL exception paths in local CI before deploying SQL migrations or functions to a self-hosted x86_64 supabase/postgres production container.
- **WHY:** Build- and architecture-specific differences between the CLI-bundled CI image, aarch64 builds, and x86_64 `.postgres-wrapped` binaries mask backend NULL-dereference faults in subtransaction/exception contexts, letting a query that cleanly raises 42501 in CI crash the production postmaster.
- **PROOF:** supabase/postgres#2279: The exact `DO` block with `SET LOCAL ROLE` + denied `SECURITY DEFINER` call returned a clean `42501` on the CLI-bundled base image (`supabase start` CI) and on `17.6.1.063` (aarch64), while deterministically segfaulting in `17.6.1.109` (x86_64). ([source](https://github.com/supabase/postgres/issues/2279))

### `DB-237` — postgis_extension_schema_conflict (`PRIMARY`)
- **DON'T:** NEVER plan to enable both postgis_topology and postgis_tiger_geocoder within the same Supabase Postgres database instance
- **WHEN:** Provisioning spatial extensions on supabase/postgres (15.1.1.79 Debian or 15.6.1.96-nix-staged) where an application requires both topology modeling and TIGER geocoding in one database.
- **WHY:** Each dependent extension requires the base `postgis` extension to be installed in its own dedicated schema (`topology` for `postgis_topology` and `tiger` for `postgis_tiger_geocoder`); because `postgis` cannot simultaneously reside in two different schemas in one database, enabling both extensions creates an unresolvable schema conflict.
- **PROOF:** supabase/postgres#1060: Confirmed on both Debian-packaged `15.1.1.79` and `15.6.1.96-nix-staged` that `postgis_topology` and `postgis_tiger_geocoder` cannot coexist in the same Supabase instance due to schema conflicts. ([source](https://github.com/supabase/postgres/issues/1060))

### `DB-238` — postgis_dependent_extension_schema (`PRIMARY`)
- **DON'T:** DO NOT install base postgis into a mismatched schema if you intend to enable postgis_topology or postgis_tiger_geocoder in that Supabase Postgres instance
- **WHEN:** Initializing extensions on supabase/postgres (15.1.1.79 or 15.6.1.96-nix-staged) before enabling `postgis_topology` or `postgis_tiger_geocoder`.
- **WHY:** Unlike standard installations where `postgis` lives in `public` or `extensions`, these dependent extensions fail to resolve or install unless `postgis` was explicitly installed into the matching `topology` or `tiger` schema beforehand.
- **PROOF:** supabase/postgres#1060: Testing on 15.1.1.79 and 15.6.1.96-nix-staged established that `postgis_topology` only installs and works when `postgis` is in the `topology` schema, and `postgis_tiger_geocoder` only works when `postgis` is in the `tiger` schema. ([source](https://github.com/supabase/postgres/issues/1060))

### `DB-239` — container_pgdata_override (`PRIMARY`)
- **DON'T:** DO NOT override PGDATA via Docker environment variables to relocate the data directory or avoid mount-point root subdirectories in supabase/postgres containers
- **WHEN:** Deploying `supabase/postgres` Docker images (observed on `17.4.1.036` and across versions) with `-e PGDATA=/custom/path` or a `/pgdata` subdirectory under `/var/lib/postgresql/data`, expecting upstream `postgres:latest` behavior.
- **WHY:** The `supabase/postgres` container entrypoint ignores user-supplied `PGDATA` environment overrides and hardcodes `/var/lib/postgresql/data` as the data directory, causing immediate `FATAL` initialization/startup failures whenever the cluster is expected at another path or nested subdirectory.
- **PROOF:** supabase/postgres#1611: Running `supabase/postgres:17.4.1.036` with `-e PGDATA=/data` fails with `FATAL: data directory "/var/lib/postgresql/data" does not exist`, and `-e PGDATA=/var/lib/postgresql/data/pgdata` fails with `FATAL: "/var/lib/postgresql/data" is not a valid data directory`. ([source](https://github.com/supabase/postgres/issues/1611))

### `DB-246` — sequential_consistency_cache_staleness (`PRIMARY`)
- **DON'T:** DO NOT assume sequential consistency or PRAM session guarantees (read-your-writes, monotonic reads/writes) prevent cross-client stale reads.
- **WHEN:** When reading from multi-layer caches or sequentially consistent databases while other clients perform concurrent updates.
- **WHY:** Sequential consistency relaxes real-time ordering to client order (PRAM), allowing operations to take effect logically outside their start-to-end window—so a client can read stale cached state even after another client's write has already returned in real time.
- **PROOF:** Couchbase engineering (Assad, CBConnect21) demonstrating how Charlie's read of 4 can logically linearize before Bob's already-returned write of 5 in sequentially consistent cache systems while still satisfying PRAM session guarantees. ([source](https://www.youtube.com/watch?v=QZsM7M9hIhY))

### `DB-249` — strong_consistency_availability_cost (`PRIMARY`)
- **DON'T:** DO NOT enable real-time linearizable consistency across every operation without budgeting for inter-node communication latency and availability loss.
- **WHEN:** When choosing consistency tiers for latency-sensitive or partition-tolerant distributed database operations.
- **WHY:** Enforcing real-time linearizability restricts valid operation interleavings across replicas, forcing synchronous cross-node communication that raises tail latency, limits throughput scaling, and reduces availability during network partitions.
- **PROOF:** Couchbase engineering (Assad, CBConnect21) explaining that enforcing the real-time constraint restricts legal interleavings and incurs communication overhead, whereas relaxing to PRAM/sequential consistency restores scalability and low latency. ([source](https://www.youtube.com/watch?v=QZsM7M9hIhY))

### `DB-250` — event_driven_protocol_spaghetti (`PRIMARY`)
- **DON'T:** DO NOT build complex event-driven distributed protocols as unstructured callbacks without explicit state-machine states and testable specifications.
- **WHEN:** When implementing asynchronous message-passing distributed systems where many event types drive state transitions.
- **WHY:** As the number of events grows, ad-hoc event handlers obscure which protocol state is active and create untestable spaghetti code; unifying explicit state machines with formal specifications (as in P/P#/Coyote) catches protocol bugs before deployment.
- **PROOF:** DistSys Reading Group (Paper #34: Compositional Programming and Testing of Dynamic Distributed Systems) explaining how raw event-driven code loses state invariants into spaghetti code unless modeled as state machines with integrated specs in P, P#, or Coyote. ([source](https://www.youtube.com/watch?v=-dzJGsyUeGo))

### `DB-263` — distributed_db_isolation_testing (`PRIMARY`)
- **DON'T:** DO NOT treat hand-picked concurrency test suites (like `isolationtester` or Hermitage) as sufficient proof that an isolation implementation is free of serializability bugs.
- **WHEN:** Validating a database engine's Serializable Snapshot Isolation or transactional concurrency control implementation.
- **WHY:** Static, hand-crafted example suites only exercise anticipated 2-transaction patterns and miss subtle multi-transaction interleavings (such as 3 concurrent transactions mixing inserts, updates, and reads) that randomized generative history testing with dependency-graph cycle detection (`Elle`) immediately uncovers.
- **PROOF:** Jepsen analysis of PostgreSQL 12.3 (Section 3.2 & 4 Discussion) by Kyle Kingsbury, showing how PostgreSQL's `isolationtester` and Martin Kleppmann's Hermitage passed while Jepsen's generative `Elle` checker immediately exposed a 9-year-old SSI bug from 2011. ([source](https://jepsen.io/analyses/postgresql-12.3))

### `DB-269` — distributed_consistency_modeling (`PRIMARY`)
- **DON'T:** DO NOT define linearizability in terms of a loosely synchronized global clock or claim sequential consistency or serializability is the strongest guarantee.
- **WHEN:** Specifying or documenting consistency guarantees for distributed datastores and consensus-backed systems like etcd.
- **WHY:** Sequential consistency is strictly weaker than linearizability and serializability is weaker than strict serializability; defining linearizability via loosely synchronized wall clocks implies causality violations where fast-clock nodes would have to read operations that have not yet begun.
- **PROOF:** Kyle Kingsbury (Jepsen) analysis of etcd 3.4.3 ('Consistency Documentation'), flagging etcd's October 2019 documentation errors on sequential consistency, serializability, and Herlihy & Wing linearizability. ([source](https://jepsen.io/analyses/etcd-3.4.3))

### `DB-270` — etcd_transaction_constraints (`PRIMARY`)
- **DON'T:** DO NOT issue multiple writes to the same key within a single etcd 3.0 conditional transaction.
- **WHEN:** Constructing atomic multi-operation updates inside etcd 3.0's predicate/true-branch/false-branch transaction API.
- **WHY:** etcd prohibits transactions from writing to the same key more than once in a single transaction, forcing workloads that append or mutate a key multiple times in one atomic unit to fail or restructure to at most one write per key.
- **PROOF:** Kyle Kingsbury (Jepsen) analysis of etcd 3.4.3 (Section 2.3 Append), noting etcd's restriction prohibiting transactions from writing the same key multiple times. ([source](https://jepsen.io/analyses/etcd-3.4.3))

### `DB-278` — redis_multi_transaction_model (`PRIMARY`)
- **DON'T:** DO NOT structure Redis MULTI blocks expecting interactive reads whose results control subsequent commands within the same transaction.
- **WHEN:** Authoring multi-command atomic transactions in Redis or Redis-Raft using MULTI/EXEC rather than optimistic WATCH retries.
- **WHY:** Redis MULTI does not support interactive transactions; all queued operations only execute and realize their results at commit time (EXEC), so any application logic assuming mid-transaction read values are available prior to commit will fail.
- **PROOF:** Kyle Kingsbury (Jepsen) analysis of Redis-Raft 1b3fbf6 (Section 1 Background), explaining that Redis MULTI executes operations as a non-interactive atomic batch whose results are only realized after commit. ([source](https://jepsen.io/analyses/redis-raft-1b3fbf6))

### `DB-289` — distributed_sql_schema_constraints (`PRIMARY`)
- **DON'T:** DO NOT rely on declared SQL FOREIGN KEY constraints in TiDB to enforce referential integrity at runtime.
- **WHEN:** When designing relational schemas or migrating MySQL applications with parent-child foreign key constraints to TiDB.
- **WHY:** Although TiDB accepts foreign key syntax in table definitions without failing, the database does not enforce foreign key constraints on writes or deletes, silently allowing orphaned or inconsistent child rows.
- **PROOF:** Kyle Kingsbury (Jepsen) analysis of TiDB 2.1.7, Section 1.1 ("Consistency": "although TiDB supports foreign key constraints, the database does not actually enforce them"). ([source](https://jepsen.io/analyses/tidb-2.1.7))

### `DB-303` — sql_isolation_standards (`PRIMARY`)
- **DON'T:** NEVER treat ANSI SQL isolation level names or vendor claims of being stronger than the standard as unambiguous protection against write-skew cycles.
- **WHEN:** When selecting or porting isolation levels across SQL databases based on documentation or ANSI SQL standard compliance claims.
- **WHY:** The ANSI SQL standard admits at least two incompatible interpretations (broad Adya/Liskov vs. strict Berenson et al.), letting vendors claim stronger-than-ANSI Repeatable Read while using the strict reading that legally allows Snapshot Isolation anomalies like G2-item.
- **PROOF:** Kyle Kingsbury (aphyr) in GOTO Conferences 'Jepsen 13 • YOW! 2020' contrasts Adya & Liskov's broad formalism with Berenson et al.'s strict interpretation to explain how PostgreSQL defensively claims Repeatable Read is stronger than ANSI SQL while permitting G2-item. ([source](https://www.youtube.com/watch?v=_TD31etxb_w))

### `DB-307` — storage_controller_raid_isolation (`PRIMARY`)
- **DON'T:** DO NOT place both halves of a RAID 1 mirror on the same disk controller or rely on hardware RAID instead of cross-controller software RAID 1 in JBOD mode.
- **WHEN:** Designing local disk redundancy for database servers using multiple HDDs and RAID 1 mirrors.
- **WHY:** If both drives of a RAID 1 mirror sit behind a single controller, a single controller failure takes down the entire mirrored array; running two separate controllers in JBOD mode and building software RAID 1 across controllers ensures one controller failure only drops half the mirror.
- **PROOF:** HN practitioner majidazimi in the GoCardless PostgreSQL HA cluster failure post-mortem discussion on Hacker News, detailing splitting HDDs across two separate controllers in JBOD mode for cross-controller software RAID 1. ([source](https://news.ycombinator.com/item?id=15861952))

### `DB-308` — storage_drive_vendor_diversity (`PRIMARY`)
- **DON'T:** DO NOT populate a cross-controller RAID 1 mirror with HDDs from the same disk vendor across both controllers.
- **WHEN:** Selecting physical HDDs to pair into cross-controller software RAID 1 mirrors for database storage.
- **WHY:** Using identical drives from the same vendor across mirror pairs exposes both halves of the RAID 1 array to correlated firmware or manufacturing-batch failures, defeating controller-level redundancy when multiple drives fail around the same time.
- **PROOF:** HN practitioner majidazimi in the GoCardless PostgreSQL HA cluster failure post-mortem thread on Hacker News, specifying that all HDDs are mixed from different vendors across the two controllers. ([source](https://news.ycombinator.com/item?id=15861952))

### `DB-309` — postgres_ha_failover_drills (`PRIMARY`)
- **DON'T:** NEVER run a PostgreSQL HA cluster (such as a Pacemaker-managed stack) in production for years without executing frequent scheduled daytime failover drills (e.g., 100+ over two years).
- **WHEN:** Operating a high-availability PostgreSQL cluster (such as Pacemaker) in production over multi-year lifespans.
- **WHY:** Untested HA orchestration accumulates latent configuration and failover bugs (such as broken Pacemaker behaviors) that only surface during an unscheduled production outage; frequent scheduled daytime drills during low-traffic windows expose and eliminate broken HA tooling before customers are impacted.
- **PROOF:** HN practitioner ncmncm responding to the GoCardless two-year PostgreSQL HA cluster outage post-mortem on Hacker News, noting 100+ scheduled daytime drills would have flushed out Pacemaker failure behaviors. ([source](https://news.ycombinator.com/item?id=15861952))

### `DB-310` — ha_testbed_traffic_mirroring (`PRIMARY`)
- **DON'T:** DO NOT skip failover drills out of fear of touching production without building a full-scale production testbed replaying mirrored production traffic.
- **WHEN:** Managing a critical database HA cluster where running live failover drills on production hardware is deemed too risky.
- **WHY:** Avoiding production drills without an equivalent production-scale testbed receiving mirrored traffic leaves failover paths completely unverified under realistic load, guaranteeing that your first real test of failover mechanics happens during an uncontrolled live outage.
- **PROOF:** HN practitioner ncmncm in the GoCardless PostgreSQL HA post-mortem thread on Hacker News, recommending a full-scale production testbed with mirrored traffic to run thousands of risk-free failovers over two years. ([source](https://news.ycombinator.com/item?id=15861952))

### `DB-311` — managed_database_vendor_evaluation (`PRIMARY`)
- **DON'T:** NEVER blindly adopt a hosted or pre-baked cloud database HA solution without understanding the underlying cluster internals well enough to verify fit.
- **WHEN:** Evaluating whether to migrate self-managed database HA infrastructure onto a hosted third-party cloud provider.
- **WHY:** Blindly outsourcing database operations locks you into an expensive third party over which you have no control, adds hidden operational complexity, and frequently restricts access to patches, features, configuration options, and upgrades you would otherwise control.
- **PROOF:** HN practitioner cookiecaper in the GoCardless PostgreSQL HA post-mortem discussion on Hacker News, warning against blindly trusting hosted cloud solutions without understanding how the underlying systems work. ([source](https://news.ycombinator.com/item?id=15861952))

### `DB-312` — distributed_gossip_propagation (`PRIMARY`)
- **DON'T:** DO NOT send cluster topology or membership updates over a gossip protocol as single-shot messages without multi-delivery redundancy.
- **WHEN:** Implementing or configuring gossip-based state and membership propagation across database cluster nodes.
- **WHY:** Because gossip protocols lack strict precision, a single-shot broadcast can miss nodes and leave the cluster with inconsistent views of leadership or membership; repeating delivery so each node receives messages multiple times is required to ensure cluster-wide visibility.
- **PROOF:** HN practitioner majidazimi in the GoCardless PostgreSQL HA post-mortem thread on Hacker News, noting there is no precise gossip protocol and each node should receive a message multiple times to ensure everyone sees changes. ([source](https://news.ycombinator.com/item?id=15861952))

### `DB-314` — network_vs_software_failover_design (`PRIMARY`)
- **DON'T:** DO NOT choose floating-IP database failover under the assumption that it is easier to deploy or operate than pure software cluster discovery.
- **WHEN:** Selecting between network-level floating IPs and software-level consensus/gossip routing for database failover architecture.
- **WHY:** Floating-IP failover does not eliminate operational difficulty; it merely trades the need for an experienced distributed-systems designer for the equally demanding need for experienced network engineers to manage routing convergence and network failure modes.
- **PROOF:** HN practitioner majidazimi in the GoCardless PostgreSQL HA post-mortem thread on Hacker News, comparing floating-IP vs. software coordination complexity and expertise requirements. ([source](https://news.ycombinator.com/item?id=15861952))

### `DB-316` — microservice_database_operations (`PRIMARY`)
- **DON'T:** DO NOT assume a single DBA or a developer who previously set up MySQL or PostgreSQL can manually tune dozens of per-microservice databases.
- **WHEN:** When a company splits a monolithic database into dozens of microservices, each running its own independent database instance.
- **WHY:** Generalist application developers draw the short straw without deep DBA expertise while focusing on feature delivery, and scarce DBAs costing $96k–$200k/year cannot manually optimize physical design, knobs, query plans, and provisioning across dozens of separate database systems.
- **PROOF:** Andy Pavlo (J On The Beach 2023, 'Why Machine Learning for Automatically Optimizing Databases Doesn't Work') describing OtterTune customers running dozens of microservice databases without dedicated DBAs. ([source](https://www.youtube.com/watch?v=-p0fX1rsoxY))

### `DB-317` — database_workload_tuning (`PRIMARY`)
- **DON'T:** DO NOT copy physical design, buffer/log knob values, query hints, or instance sizing across different applications or database engines.
- **WHEN:** When provisioning or tuning a production database for a new application workload or a different engine such as MySQL versus PostgreSQL.
- **WHY:** Optimal indexes, sharding/partitioning keys, buffer pool sizes, caching policies, log file sizes, join orders, and CPU/memory provisioning depend on each specific application and database engine, so reusing another system's configuration degrades performance.
- **PROOF:** Andy Pavlo (J On The Beach 2023, 'Why Machine Learning for Automatically Optimizing Databases Doesn't Work') detailing why database administration varies across every application and database system. ([source](https://www.youtube.com/watch?v=-p0fX1rsoxY))

### `DB-318` — ml_database_knob_tuning (`PRIMARY`)
- **DON'T:** DO NOT start an ML database knob-tuning loop without specifying the exact target objective function (P99 latency, CPU utilization, throughput, or cost) up front.
- **WHEN:** When attaching an automated closed-loop tuning service like OtterTune to optimize a production database such as Amazon RDS or Aurora.
- **WHY:** Closed-loop ML optimizers iteratively apply configuration changes and score workload metrics against a pre-declared objective function; without specifying up front whether to minimize P99 latency, improve throughput, or cut CPU/cost, the model has no valid optimization target.
- **PROOF:** Andy Pavlo (J On The Beach 2023, 'Why Machine Learning for Automatically Optimizing Databases Doesn't Work') explaining OtterTune's closed-loop optimization setup on Amazon RDS and Aurora. ([source](https://www.youtube.com/watch?v=-p0fX1rsoxY))

### `DB-319` — database_engine_configuration_design (`PRIMARY`)
- **DON'T:** DO NOT expose internal engine sizing or flush thresholds (such as hash table memory or WAL write timing) as runtime knobs instead of compile-time constants assuming users will tune them.
- **WHEN:** When building or evolving a database management system and deciding how to parameterize internal memory or storage mechanics.
- **WHY:** Operators rarely know how to tune low-level internals for their application, yet exposed knobs accumulate indefinitely—growing PostgreSQL 5x to ~400 global knobs and MySQL 7x to ~600 knobs over 23 years—leaving users with hundreds of poorly understood parameters.
- **PROOF:** Andy Pavlo (J On The Beach 2023, 'Why Machine Learning for Automatically Optimizing Databases Doesn't Work') surveying 23 years of PostgreSQL and MySQL knob growth. ([source](https://www.youtube.com/watch?v=-p0fX1rsoxY))

### `DB-320` — ml_database_knob_tuning (`PRIMARY`)
- **DON'T:** DO NOT let an ML knob optimizer mutate non-performance operational knobs such as file names, directory paths, or port numbers.
- **WHEN:** When configuring the search space of an automated ML tuner over MySQL's ~600 knobs or PostgreSQL's ~400 global knobs.
- **WHY:** Many of the 400–600 exposed database knobs have zero positive impact on query performance and instead control filesystem paths, filenames, or network ports; letting ML perturb them wastes tuning iterations and risks breaking storage paths or client connectivity.
- **PROOF:** Andy Pavlo (J On The Beach 2023, 'Why Machine Learning for Automatically Optimizing Databases Doesn't Work') describing knob filtering in OtterTune for MySQL (~600 knobs) and PostgreSQL (~400 global knobs). ([source](https://www.youtube.com/watch?v=-p0fX1rsoxY))

### `DB-321` — postgresql_autovacuum_knob_tuning (`PRIMARY`)
- **DON'T:** DO NOT model or budget PostgreSQL's tuning search space using only its ~400 global knobs while omitting per-table autovacuum settings.
- **WHEN:** When tuning PostgreSQL workloads whose schemas contain multiple individual tables requiring garbage collection tuning.
- **WHY:** PostgreSQL exposes autovacuum knobs for each individual table to control how aggressively the garbage collector runs, causing the true number of tunable configuration parameters to scale with table count well beyond the ~400 global knobs.
- **PROOF:** Andy Pavlo (J On The Beach 2023, 'Why Machine Learning for Automatically Optimizing Databases Doesn't Work') highlighting how per-table PostgreSQL autovacuum knobs expand the parameter count beyond global knobs. ([source](https://www.youtube.com/watch?v=-p0fX1rsoxY))
