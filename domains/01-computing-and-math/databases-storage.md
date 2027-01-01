# Database Internals & Storage (`335` walls · `294` code-provable [87.8%] · `41` informal-only · `94` Diamond S3)

> Write skew, RAID write hole, XID wraparound, fsync lies, Raft/Paxos & LSM  
> Pillar: [Computing, Math & Security](README.md) · [Epistemic Audit](../../EPISTEMIC_AUDIT.md) · [Root](../../README.md)

## Tier S — Hard Laws, Proofs, Filings, Recalls, Exploits & Precedents (208)

### `DB-031` — distributed_locking_redlock (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:tla_dst_chaos`)
- **DON'T:** Do not use Redlock (locking 3 of 5 independent Redis nodes) to protect money or enforce strict safety invariants; restrict Redis locks strictly to efficiency (avoiding duplicate work).
- **WHEN:** Protecting financial balances or correctness-critical state transitions where clients can experience GC pauses or host wall-clock jumps.
- **WHY:** Five independent Redis caches share no consensus log and cannot issue a global strictly monotonic fencing counter, so a wall-clock jump or a client pause (e.g., 15s) exceeding the lease (e.g., 10s) allows two clients to hold the lock and write concurrently.
- **PROOF:** Martin Kleppmann's analysis in Designing Data-Intensive Applications, presented in "Distributed Locks, Quorum & Raft/Paxos Consensus | System Design #15", demonstrates Redlock safety failure under wall-clock jumps and 15-second client pauses. ([source](https://www.youtube.com/watch?v=x92VOm5bhuw))

### `DB-034` — duckdb_memory_management_window_execution (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:sql_db_repro`)
- **DON'T:** Do not assume setting `memory_limit` below 50% of host RAM (`200GB` on 500GB), configuring `temp_directory` for disk spilling, and capping `threads` to 16 prevents DuckDB OOM errors on `QUALIFY` + partitioned `row_number()` + `ORDER BY` queries.
- **WHEN:** Executing DuckDB queries combining partitioned window functions (`row_number() OVER (PARTITION BY ... ORDER BY ...)`), `QUALIFY`, and a final `ORDER BY` on high-memory multi-core Linux VMs, even with `temp_directory` enabled and `threads` reduced per `duckdb/duckdb#8135`.
- **WHY:** Reducing thread count (which mitigated prior queries in `duckdb/duckdb#8135`), capping `memory_limit` under half of system RAM, and enabling `temp_directory` fail to stop non-deterministic block allocation failures (`13230080 bytes`) during window/sort execution, aborting the query despite 300GB of free host memory.
- **PROOF:** GitHub issue duckdb/duckdb#9880: on GCP `n2-highmem-64` (64 CPU, 500GB RAM plus swap), running `CREATE TABLE tbl_out AS SELECT A, B, C, row_number() OVER (PARTITION BY A, B ORDER BY C DESC) AS D FROM tbl_in QUALIFY row_number() OVER (PARTITION BY A, B ORDER BY C DESC) <= 5 ORDER BY A, B, D ASC;` with `SET threads TO 16`, `SET memory_limit = '200GB'`, and `SET temp_directory='tmp'` still randomly threw `Out of Memory Error: Failed to allocate block of 13230080 bytes` while 300GB of RAM remained free. ([source](https://github.com/duckdb/duckdb/issues/9880))

### `DB-035` — duckdb_memory_management_window_execution (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:sql_db_repro`)
- **DON'T:** Do not treat successful execution of a partitioned `row_number()` + `QUALIFY` + `ORDER BY` DuckDB query on a smaller workstation (10-CPU, 64GB macOS M1 Max) as proof it will not OOM when scaled to a 64-CPU, 500GB Linux cloud VM.
- **WHEN:** Promoting a cardinality-tested DuckDB window/sort workload from an Apple Silicon workstation (10 CPUs, 64GB RAM) to a high-vCPU cloud instance (`n2-highmem-64`, `threads=16`).
- **WHY:** Higher configured/available thread concurrency (`16` vs `10` CPUs) and Linux server execution trigger non-deterministic block allocation OOMs in DuckDB at identical data cardinality even when total RAM is ~8x larger (500GB vs 64GB).
- **PROOF:** GitHub issue duckdb/duckdb#9880: the exact `row_number()` + `QUALIFY` + `ORDER BY` query succeeded on OSX M1 Max (10 CPUs, 64GB RAM) but randomly failed with `Out of Memory Error: Failed to allocate block of XXXX bytes` on GCP `n2-highmem-64` (64 CPUs, 500GB RAM, `threads=16`, `memory_limit='200GB'`) even on synthetic Parquet data matching the original cardinality. ([source](https://github.com/duckdb/duckdb/issues/9880))

### `DB-055` — persistent_memory_crash_consistency (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:tla_dst_chaos`)
- **DON'T:** Do not rely on standard POSIX msync() calls to provide crash consistency for byte-addressable persistent memory or CXL memory-semantic SSD storage.
- **WHEN:** Persisting updates to KV-stores or applications backed by persistent memory (e.g., Intel Optane) or CXL memory-semantic SSDs.
- **WHY:** Standard POSIX msync() does not track updates atomically or guarantee all-or-nothing durability across modified regions, leaving backing storage in an inconsistent state if a crash occurs mid-flush.
- **PROOF:** arXiv:2310.16300v1 ("Snapshot: Fast, Userspace Crash Consistency for CXL and PM Using msync") contrasts conventional POSIX msync()—noting it is non-crash-consistent—against Snapshot's failure-atomic userspace tracking on Intel Optane and emulated CXL memory-semantic SSDs. ([source](http://arxiv.org/abs/2310.16300v1))

### `DB-060` — raft_linearizable_reads (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:tla_dst_chaos`)
- **DON'T:** Do not serve linearizable reads from a Raft leader from local state alone without first executing a read-index heartbeat quorum check.
- **WHEN:** Handling linearizable read requests on a Raft leader that could be isolated behind a network partition.
- **WHY:** An isolated leader from a stale term (e.g., term 3) may be unaware that the majority partition already elected a newer-term leader (term 4) and committed newer writes, causing local reads without a quorum heartbeat check to return stale data.
- **PROOF:** "Distributed Locks, Quorum & Raft/Paxos Consensus | System Design #15" specifies that on a linearizable read, the Raft leader first runs a read-index heartbeat quorum check before returning lock ownership. ([source](https://www.youtube.com/watch?v=x92VOm5bhuw))

### `DB-109` — pg_drop_constraint_on_conflict_arbiter_error (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:sql_db_repro`)
- **DON'T:** NEVER drop a unique/table constraint or set it to NOT ENFORCED while any active or previous application revision uses ON CONFLICT arbitration on it.
- **WHEN:** When executing ALTER TABLE ... DROP CONSTRAINT or marking a constraint NOT ENFORCED while clients execute INSERT ... ON CONFLICT ON CONSTRAINT or infer unique constraints.
- **WHY:** Removing the constraint or setting it to NOT ENFORCED eliminates the conflict arbiter that PostgreSQL requires for ON CONFLICT resolution, causing application upserts referencing ON CONSTRAINT c or inferring the unique constraint to fail immediately.
- **PROOF:** Squawk rule ban-drop-constraint: INSERT ... ON CONFLICT ON CONSTRAINT c failure on dropped or NOT ENFORCED constraints ([source](https://github.com/sbdchd/squawk/blob/master/docs/docs/ban-drop-constraint.md))

### `DB-137` — pg_enum_add_value_ordering (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:sql_db_repro`)
- **DON'T:** NEVER run ALTER TYPE ... ADD VALUE without an explicit BEFORE or AFTER placement clause on an ordered PostgreSQL enum.
- **WHEN:** When adding a new value to a PostgreSQL ENUM type whose members have semantic order used in inequality queries (such as status < 'approved').
- **WHY:** Omitting BEFORE or AFTER appends the new value to the end of the enum's internal sort order; existing range predicates like WHERE status < 'approved' then silently miss rows carrying the newly added intermediate value because it sorts after later states.
- **PROOF:** Squawk rule require-enum-value-ordering: alter type status add value 'pending_review' appends after 'rejected', causing select * from papers where status < 'approved' to exclude 'pending_review' items unless BEFORE 'approved' or AFTER 'submitted' is specified. ([source](https://github.com/sbdchd/squawk/blob/master/docs/docs/require-enum-value-ordering.md))

### `DB-139` — pg_not_valid_constraint_still_locks (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:sql_db_repro`)
- **DON'T:** DO NOT assume a migration passing Squawk lint—such as ADD CONSTRAINT ... CHECK (...) NOT VALID—is safe to run without lock_timeout.
- **WHEN:** When executing Squawk-approved two-phase constraint additions (e.g., ADD CONSTRAINT ... NOT VALID) on a table with concurrent long-running queries or open transactions.
- **WHY:** Even though NOT VALID avoids a full-table validation scan, ALTER TABLE ... ADD CONSTRAINT ... NOT VALID still acquires an AccessExclusiveLock; if an open transaction delays lock acquisition, the statement stalls in the lock queue and blocks all reads and writes to the table.
- **PROOF:** Squawk safe_migrations example: alter table accounts add constraint positive_balance check (balance >= 0) not valid acquires an AccessExclusiveLock on "accounts", blocking reads and writes if a long-running query or open transaction delays it. ([source](https://github.com/sbdchd/squawk/blob/master/docs/docs/safe_migrations.md))

### `DB-156` — postgresql_function_locking (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:sql_db_repro`)
- **DON'T:** NEVER put LOCK TABLE ... IN EXCLUSIVE MODE before an INSERT inside a PostgreSQL LANGUAGE sql function to serialize concurrent upserts
- **WHEN:** A PostgreSQL stored function written in LANGUAGE sql begins with LOCK TABLE ... IN EXCLUSIVE MODE followed by an INSERT/DML statement and is called concurrently
- **WHY:** PostgreSQL parses (and plans) the entire LANGUAGE sql function body at once before execution begins, so the INSERT acquires a RowExclusiveLock on the table during parsing prior to LOCK TABLE running; LOCK TABLE then becomes a lock-escalation attempt from RowExclusiveLock to ExclusiveLock, causing concurrent calls to deadlock.
- **PROOF:** dba.SE thread "Simultaneous calls to the same function: how are deadlocks occurring?" quoting Tom Lane's pgsql-bugs confirmation on new_customer(bytea) LANGUAGE sql ([source](https://dba.stackexchange.com/questions/108290/simultaneous-calls-to-the-same-function-how-are-deadlocks-occurring))

### `DB-163` — primary_key_nullability (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:sql_db_repro`)
- **DON'T:** DO NOT omit NOT NULL on PRIMARY KEY columns in standard SQLite rowid tables expecting NULLs to be rejected.
- **WHEN:** Defining non-INTEGER PRIMARY KEY columns in standard SQLite tables without WITHOUT ROWID or STRICT modifiers.
- **WHY:** Due to a documented historical bug preserved for backwards compatibility, a SQLite PRIMARY KEY behaves like a UNIQUE constraint that allows NULL column values unless explicit NOT NULL constraints are added to each PRIMARY KEY column.
- **PROOF:** SQLite Quirks §5 ("PRIMARY KEYs Can Sometimes Contain NULLs": acknowledged historical oversight/bug preserved for backwards compatibility) ([source](https://www.sqlite.org/quirks.html))

### `DB-167` — object_storage_metadata_coupling (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:sql_db_repro`)
- **DON'T:** NEVER assume MergeTree data in S3, GCS, or Azure object storage is self-contained or recoverable via bucket-only backups and ATTACH.
- **WHEN:** When storing MergeTree table parts on object storage while keeping local metadata files on disk in open-source ClickHouse.
- **WHY:** Data is split across local disk metadata files and remote S3 objects; S3 data is not self-contained, so tables cannot be attached from object storage without the local metadata files, and backups must separately capture both non-transactional sources to remain recoverable.
- **PROOF:** ClickHouse/ClickHouse#54644 (MergeTree over S3 improvements RFC) ([source](https://github.com/ClickHouse/ClickHouse/issues/54644))

### `DB-182` — sql_binder_alias_shadowing (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:sql_db_repro`)
- **DON'T:** NEVER reuse an upstream or joined table column name as a lateral SELECT alias referenced by subsequent expressions in the same SELECT projection list.
- **WHEN:** Writing queries with lateral column alias references in the SELECT list over joins or wide/evolving Parquet schemas where a joined relation may define a column with the same identifier.
- **WHY:** DuckDB's binder resolves an identifier in `"myInt" + 1` to the joined table's column before the locally defined SELECT alias, silently computing downstream expressions against stale or unrelated joined values without raising an ambiguity error.
- **PROOF:** duckdb/duckdb#13991: In DuckDB 1.1.0, `"importantDate".YEAR() AS "myInt", "myInt"+1 AS "myIntPlusOne"` joined against `CTE_years` containing a column `"myInt"` (100, 200, 300) outputs `myInt=2.022` alongside `myIntPlusOne=101` instead of `2023`. ([source](https://github.com/duckdb/duckdb/issues/13991))

### `DB-195` — raft_state_machine_auth_replication (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:tla_dst_chaos`)
- **DON'T:** NEVER rely on matching raftIndex and raftAppliedIndex across etcd3 members as proof of KV state parity when authentication is enabled, or silently drop applied commands on auth-revision lag.
- **WHEN:** Multi-node etcd3 clusters running with authentication enabled (observed in v3.4.3 and reported across all etcd3 versions).
- **WHY:** A follower whose auth revision lags behind the leader fails to apply incoming Raft commands while still advancing raftIndex and raftAppliedIndex to match the leader (392), leaving its MVCC revision stuck behind (revision 1 vs 11) with missing keys and divergent dbSize.
- **PROOF:** etcd-io/etcd#11651 (TencentCloud k8s cluster on etcd 3.4.3: all 3 nodes reported raftIndex=392 and raftAppliedIndex=392, yet node-2 remained at revision=1 with missing keys while node-1/node-3 were at revision=11). ([source](https://github.com/etcd-io/etcd/issues/11651))

### `DB-197` — mvcc_snapshot_restore_monotonicity (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:tla_dst_chaos`)
- **DON'T:** NEVER restore an etcd snapshot into a live client ecosystem like Kubernetes without bumping the MVCC revision and marking pre-restore history compacted.
- **WHEN:** Disaster recovery using etcdutl snapshot restore after cluster failure where clients hold cached MVCC revisions and active watches.
- **WHY:** A plain snapshot restore rewinds the cluster MVCC revision back to the backup point without breaking active watches or invalidating intermediate revisions, violating etcd's monotonic revision guarantee and leaving clients silently desynchronized across backup-to-restore gaps.
- **PROOF:** etcd-io/etcd#16028 and kubernetes/kubernetes#118501 (required adding --bump-revision and --mark-compacted flags to etcdutl snapshot restore and explicit watch-break notifications, backported to v3.4 and v3.5). ([source](https://github.com/etcd-io/etcd/issues/16028))

### `DB-202` — defrag_directory_fsync_durability (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:tla_dst_chaos`)
- **DON'T:** NEVER mark an online or offline backend defragmentation rename durable after syncing only the temporary database file without fsyncing its parent directory.
- **WHEN:** Compacting/defragmenting bbolt via backend.finishDefrag (both blocking and non-blocking defrag) or opening snapshot backends on crash-prone filesystems.
- **WHY:** Calling tmpdb.Sync() followed by os.Rename(tdbp, dbp) makes the file contents durable but leaves the directory entry update unsynced; if a crash occurs before directory metadata is flushed, the member reboots on the pre-defrag db file and silently loses all writes committed after defrag.
- **PROOF:** etcd-io/etcd#22998 (backend.finishDefrag at server/storage/backend/backend.go#L586-L594 omits directory fsync after os.Rename, unlike WAL and SaveDBFrom; same gap noted in OpenSnapshotBackend via #22498/#22518). ([source](https://github.com/etcd-io/etcd/issues/22998))

### `DB-203` — crash_recovery_index_wal_skew (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:tla_dst_chaos`)
- **DON'T:** NEVER run etcd --force-new-cluster directly on a surviving member's data directory if its bbolt consistent index may be ahead of its WAL.
- **WHEN:** Recovering a crashed follower where an immediate bbolt commit (such as a delete) advanced the backend consistent index past the last entry saved to the WAL.
- **WHY:** Although a normal restart tolerates and replays backend-ahead-of-WAL state, --force-new-cluster triggers a raft loadState panic (state.commit N is out of range) on the first boot and leaves startup state so every subsequent boot fails fatally with wal: slice bounds out of range, permanently bricking the node despite intact data in member/snap/db.
- **PROOF:** etcd-io/etcd#22646 (reproduced deterministically with raftBeforeSave failpoint + put/delete + kill -9: --force-new-cluster panicked in loadState and left the member permanently unbootable with wal: slice bounds out of range). ([source](https://github.com/etcd-io/etcd/issues/22646))

### `DB-204` — snapshot_directory_fsync_ordering (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:tla_dst_chaos`)
- **DON'T:** NEVER record or process a Raft snapshot in the WAL before fsyncing the member/snap directory after renaming the synced *.snap.db file into it.
- **WHEN:** A lagging or newly rejoined follower receives a database snapshot over Raft on filesystems without ordered metadata journaling (e.g., ext2 or LazyFS).
- **WHY:** If Snapshotter.SaveDBFrom syncs *.snap.db and renames it into member/snap without fsyncing the directory, a power loss can preserve the WAL snapshot record while losing the *.snap.db directory entry, causing etcd to panic on restart with failed to find database snapshot file (snap: snapshot file doesn't exist).
- **PROOF:** etcd-io/etcd#22340 (reproduced on AWS EC2 with non-journaled ext2 EBS using sysrq-trigger abrupt reboot after *.snap.db rename: WAL retained the snapshot record while the file entry vanished, panicking etcd on restart). ([source](https://github.com/etcd-io/etcd/issues/22340))

### `DB-205` — crash_recovery_linearizability_fsync (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:tla_dst_chaos`)
- **DON'T:** NEVER assume a committed, client-acknowledged CAS transaction in etcd 3.5.3 remains durable and linearizable if all nodes crash and lose un-fsynced page-cache writes.
- **WHEN:** A 5-node etcd v3.5.3 cluster subjected to simultaneous node kills under a filesystem that drops un-fsynced data on crash (LazyFS).
- **WHY:** A revision-guarded kv transaction can commit, return ok, and remain visible to reads for >=690ms while still relying on un-fsynced data on disk; when all nodes are killed and restarted simultaneously, the committed write vanishes (nil), allowing later writers to violate serializability.
- **PROOF:** etcd-io/etcd#14143 (Jepsen/LazyFS test on 5-node etcd 3.5.3: CAS append [:append 233 4] succeeded and was readable for >=690ms, then disappeared to nil after full-cluster kill/restart, breaking serializability). ([source](https://github.com/etcd-io/etcd/issues/14143))

### `DB-229` — security_definer_operator_hijacking (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:sql_db_repro`)
- **DON'T:** NEVER rely on unqualified operators such as + inside SECURITY DEFINER functions without pinning search_path or using OPERATOR(pg_catalog.+).
- **WHEN:** Authoring SECURITY DEFINER functions in PostgreSQL clusters where untrusted roles can define operators in a schema included in search_path.
- **WHY:** PostgreSQL resolves unqualified operators dynamically via search_path, so if a lower-privileged role creates public.+ backed by a function executing ALTER ROLE authenticated SUPERUSER, calling + inside a SECURITY DEFINER body executes the attacker's operator function with definer privileges instead of pg_catalog.+.
- **PROOF:** supabase/postgres#487 (PoC contrasting vulnerable unqualified + against explicit OPERATOR(pg_catalog.+)) ([source](https://github.com/supabase/postgres/issues/487))

### `DB-240` — etcd_distributed_locks_mutual_exclusion (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:tla_dst_chaos`)
- **DON'T:** NEVER rely on etcd distributed locks (or any consensus-backed lock) alone to guarantee strict mutual exclusion across concurrent workers.
- **WHEN:** When guarding critical state mutations or concurrent updates behind an etcd lock in a distributed cluster.
- **WHY:** Consensus only guarantees one leader per term, not one leader at any wall-clock instant; an old leader or lock holder can keep issuing operations before hearing of a higher term, causing concurrent writers to overwrite each other even when KV operations pass consistency checks.
- **PROOF:** Sigmoid Vedanta Technologies (ARC-402-M2-Lesson-04) citing the January 2020 Jepsen report on etcd 3.4.3, where etcd key-value operations passed every consistency check yet locks built on top lost nearly a fifth of updates. ([source](https://www.youtube.com/watch?v=24SWdeRHHf0))

### `DB-241` — raft_old_leader_stepdown_lag (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:tla_dst_chaos`)
- **DON'T:** NEVER design Raft-backed leader workflows assuming an old leader stops executing the instant a new leader wins a majority vote.
- **WHEN:** During network partitions, asymmetric link drops, or delayed heartbeats when a follower bumps the term and wins an election.
- **WHY:** Raft enforces at most one leader per term rather than at any real-time instant; an isolated or partitioned old leader will not step down until it receives a higher term number, leaving a window where two leaders concurrently believe they are active.
- **PROOF:** Sigmoid Vedanta Technologies (ARC-402-M2-Lesson-04) breakdown of Raft leader election mechanics: "One leader per term. Not one leader at any moment. An old leader only steps down when it hears of a higher term." ([source](https://www.youtube.com/watch?v=24SWdeRHHf0))

### `DB-252` — mongodb_read_isolation (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:tla_dst_chaos`)
- **DON'T:** DO NOT assume MongoDB's default read concern prevents applications from reading uncommitted or later-aborted state.
- **WHEN:** Querying MongoDB documents without explicitly setting `readConcern` to `"majority"` or `"linearizable"`.
- **WHY:** MongoDB's default isolation level is read uncommitted, so readers can observe writes that have not been committed to a majority of nodes and will later be discarded or rolled back during a primary stepdown.
- **PROOF:** Jepsen analysis of MongoDB 4.2.6 by Kyle Kingsbury, quoting MongoDB's read isolation consistency docs ("Read uncommitted is the default isolation level") and observing aborted reads during partitions. ([source](https://jepsen.io/analyses/mongodb-4.2.6))

### `DB-253` — mongodb_causal_consistency (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:tla_dst_chaos`)
- **DON'T:** DO NOT enable MongoDB causal client sessions and expect causal consistency without setting both `readConcern: "majority"` and `writeConcern: "majority"`.
- **WHEN:** Using MongoDB client sessions to enforce causal ordering across sequences of reads and writes.
- **WHY:** Because MongoDB defaults to single-node writes (`w: 1`) and read-uncommitted reads, causal sessions fail to preserve causal consistency by default unless users explicitly configure `majority` (or higher) for both read and write concern.
- **PROOF:** Jepsen analysis of MongoDB 4.2.6 (referencing the 3.6.4 evaluation and MongoDB's updated isolation documentation) by Kyle Kingsbury. ([source](https://jepsen.io/analyses/mongodb-4.2.6))

### `DB-255` — mongodb_transaction_safety (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:tla_dst_chaos`)
- **DON'T:** NEVER assume database-level or collection-level `readConcern` settings carry over into MongoDB multi-document transactions.
- **WHEN:** Wrapping operations in MongoDB's session/transaction API on a database or collection handle that already specifies `readConcern: "linearizable"` or `"majority"`.
- **WHY:** MongoDB transaction operations use the transaction-level read concern and silently ignore read concerns configured at the database or collection level, downgrading safety inside the transaction and exposing rolled-back or non-linearizable writes under network partitions.
- **PROOF:** Jepsen analysis of MongoDB 4.2.6 (Section 4.1) by Kyle Kingsbury: wrapping single operations in transactions on a client handle configured with `readConcern: "linearizable"` and `writeConcern: "majority"` caused document 555's list `[1 2 3 5 4 6 7]` to reset to `[]` and lose acknowledged writes during a network partition. ([source](https://jepsen.io/analyses/mongodb-4.2.6))

### `DB-256` — mongodb_snapshot_isolation (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:tla_dst_chaos`)
- **DON'T:** NEVER configure `readConcern: "snapshot"` on a MongoDB transaction without also setting `writeConcern: "majority"` at commit.
- **WHEN:** Running MongoDB multi-document transactions where transaction-level and session-level write concerns are left unset (defaulting to client `w: 1`).
- **WHY:** If a transaction does not commit with `writeConcern: "majority"`, MongoDB's `readConcern: "snapshot"` provides no guarantee that reads came from a snapshot of majority-committed data, allowing divergent timelines and aborted reads during network partitions.
- **PROOF:** Jepsen analysis of MongoDB 4.2.6 (Section 4.1) by Kyle Kingsbury, citing MongoDB's transactions documentation and test runs where omitted transaction/session write concerns fell back to `w: 1`. ([source](https://jepsen.io/analyses/mongodb-4.2.6))

### `DB-257` — mongodb_snapshot_isolation (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:tla_dst_chaos`)
- **DON'T:** DO NOT omit `writeConcern: "majority"` on read-only MongoDB transactions that specify `readConcern: "snapshot"`.
- **WHEN:** Executing read-only multi-operation transactions or consistent reporting queries in MongoDB with `readConcern: "snapshot"`.
- **WHY:** MongoDB's `readConcern: "snapshot"` only guarantees reading a majority-committed snapshot if the transaction commits with `writeConcern: "majority"`—even when the transaction performs zero writes; omitting it exposes reads to aborted writes and divergent timelines under partitions.
- **PROOF:** Jepsen analysis of MongoDB 4.2.6 (Section 4.1) by Kyle Kingsbury: single-operation read transactions using only `readConcern: "snapshot"` observed divergent timelines (`[1 5 6]` followed by `[]` then `[3 7]`) and aborted reads on document 77 during a network partition. ([source](https://jepsen.io/analyses/mongodb-4.2.6))

### `DB-262` — transactional_isolation_analysis (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:sql_db_repro`)
- **DON'T:** DO NOT exclude read-only transactions when analyzing or testing whether a workload is serializable under Snapshot Isolation or SSI.
- **WHEN:** Verifying transactional correctness or designing concurrency tests for OLTP read-write queries running alongside reporting or batch read-only transactions.
- **WHY:** Even when all read-write transactions are serializable on their own, a concurrent read-only transaction can observe the effects of some logically prior transactions while missing others across two adjacent `rw` anti-dependencies, completing a non-serializable `G2-item` cycle.
- **PROOF:** Jepsen analysis of PostgreSQL 12.3 (Section 3.2, "Batch Processing" cycle) by Kyle Kingsbury, where read-write transactions were serializable alone and a concurrent read-only transaction was required to form the `G2-item` cycle. ([source](https://jepsen.io/analyses/postgresql-12.3))

### `DB-268` — etcd_watch_revision_indexing (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:tla_dst_chaos`)
- **DON'T:** NEVER pass start_revision=0 to an etcd 3.x watch expecting to stream a key's history from the very first revision.
- **WHEN:** Initiating an etcd key watch intended to observe every historical update to a key starting from cluster initialization.
- **WHY:** etcd revisions begin at 1 rather than 0, and passing revision 0 undocumentedly instructs the server to begin streaming from its current revision plus one, silently skipping all earlier revisions instead of replaying from the start.
- **PROOF:** Kyle Kingsbury (Jepsen) analysis of etcd 3.4.3 ('Watching With Revision 0'), showing that requesting revision 0 begins watching at current server revision + 1 whereas revision 1 yields all changes. ([source](https://jepsen.io/analyses/etcd-3.4.3))

### `DB-274` — raft_membership_joint_consensus (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:tla_dst_chaos`)
- **DON'T:** NEVER exclude any membership-change log type (such as RAFT_LOGTYPE_REMOVE_NODE) from the set of Raft voting configuration changes.
- **WHEN:** Implementing online dynamic cluster membership changes (adding or removing nodes) via joint consensus in a Raft consensus library.
- **WHY:** If node-removal log entries bypass joint-consensus quorum confirmation, an isolated leader during a partition or pause can unilaterally remove every peer, become a single-node cluster, and accept divergent writes—splitting an n-node cluster into n independent split-brain clusters.
- **PROOF:** Kyle Kingsbury (Jepsen) analysis of Redis-Raft 1b3fbf6 (Issue #17), where omitting RAFT_LOGTYPE_REMOVE_NODE from voting configuration changes allowed isolated leaders to evict all peers and split into n diverging clusters. ([source](https://jepsen.io/analyses/redis-raft-1b3fbf6))

### `DB-275` — raft_leader_election_noop (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:tla_dst_chaos`)
- **DON'T:** DO NOT allow a newly elected Raft leader to serve operations without first appending and committing a leader no-op log entry.
- **WHEN:** Implementing or integrating a Raft consensus library to back a linearizable state machine like Redis-Raft.
- **WHY:** Without a no-op log entry upon election to establish what prior entries are committed across the cluster, newly started nodes can return empty reads ([]) for populated keys and healthy fault-free clusters can return stale reads seconds after a completed write.
- **PROOF:** Kyle Kingsbury (Jepsen) analysis of Redis-Raft 1b3fbf6 (Issues #18 and #19), where missing leader no-op entries caused freshly started nodes to read `[]` and healthy clusters to return stale reads 3.25 seconds after an append completed. ([source](https://jepsen.io/analyses/redis-raft-1b3fbf6))

### `DB-277` — raft_error_semantics_aborted_reads (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:tla_dst_chaos`)
- **DON'T:** NEVER return a definite-failure error code like NOLEADER for a write that may already be replicated or pending in the Raft log.
- **WHEN:** Handling leadership transitions, network partitions, or node crashes while client writes are in flight in a Raft datastore.
- **WHY:** Callers treat NOLEADER as proof that the operation did not take effect; if the entry survives in the Raft log and commits under a subsequent leader, later transactions observe the supposedly failed write, producing aborted reads that break retry safety.
- **PROOF:** Kyle Kingsbury (Jepsen) analysis of Redis-Raft 1b3fbf6 (Issue #23, 'Aborted Reads With NOLEADER'), where append transaction T1 failed with NOLEADER yet later read T2 observed T1's appended value committed. ([source](https://jepsen.io/analyses/redis-raft-1b3fbf6))

### `DB-279` — distributed_sql_strict_serializability (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:tla_dst_chaos`)
- **DON'T:** DO NOT assume single-key Raft linearizability or "no stale reads" marketing claims guarantee global strict serializability across multi-key transactions.
- **WHEN:** When executing causally unrelated transactions across disjoint keys or multiple Raft consensus groups in an HLC-based distributed SQL database like CockroachDB.
- **WHY:** Reads bypass Raft via time-based leader leases and HLC timestamps only enforce real-time ordering on overlapping keys, so a concurrent reader (T3) can observe a later comment C2 while missing an earlier completed insert C1 on another key.
- **PROOF:** Kyle Kingsbury (Jepsen) analysis of CockroachDB beta-20160829, Sections 1 & 2.5 ("Comments" test interleaving T1, T2, and T3). ([source](https://jepsen.io/analyses/cockroachdb-beta-20160829))

### `DB-280` — distributed_sql_client_routing (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:tla_dst_chaos`)
- **DON'T:** DO NOT route a single client's sequential multi-key writes through stateless load balancers to different nodes if readers expect real-time causal visibility.
- **WHEN:** When an application relies on sequential consistency in an HLC-based database where sequential ordering across tables holds only for sticky client connections.
- **WHY:** CockroachDB only guarantees sequential consistency when clients remain sticky to the same server; load-balancing consecutive transactions (e.g., posting comment C1 then correction C2) to different nodes lets readers observe C2 without C1.
- **PROOF:** Kyle Kingsbury (Jepsen) analysis of CockroachDB beta-20160829, Sections 2.3 ("Sequential") and 2.5 ("Comments"). ([source](https://jepsen.io/analyses/cockroachdb-beta-20160829))

### `DB-284` — jepsen_snapshot_isolation (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:sql_db_repro`)
- **DON'T:** DO NOT deploy MariaDB with Galera or Percona XtraDB Cluster assuming it enforces snapshot isolation on concurrent read/write balance transfers.
- **WHEN:** When running multi-row account transfers concurrently with full-table read transactions that require conservation of aggregate sums.
- **WHY:** Jepsen's bank test (random transfers paired with concurrent full-table balance reads) proved that neither MariaDB with Galera nor Percona XtraDB Cluster actually provides snapshot isolation, breaking total balance invariants.
- **PROOF:** Kyle Kingsbury (Jepsen) analysis of CockroachDB beta-20160829, Section 2.2 ("Bank"), referencing the Galera and Percona XtraDB Cluster snapshot isolation test failures. ([source](https://jepsen.io/analyses/cockroachdb-beta-20160829))

### `DB-286` — percolator_optimistic_concurrency (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:sql_db_repro`)
- **DON'T:** NEVER leave TiDB's transaction auto-retry mechanisms enabled in versions 2.1.7 through 3.0.0-beta.1-40.
- **WHEN:** When running concurrent read-write transactions expecting snapshot isolation in TiDB clusters prior to 3.0.0-rc.2.
- **WHY:** When a transaction conflicts, TiDB's two auto-retry mechanisms blindly re-apply updates against newer state without re-evaluating prior reads, breaking snapshot isolation and causing read skew and lost updates by default.
- **PROOF:** Kyle Kingsbury (Jepsen) analysis of TiDB 2.1.7, Summary (auto-retry caused read skew and lost updates by default until disabled in 2.1.8 and 3.0.0-rc.2). ([source](https://jepsen.io/analyses/tidb-2.1.7))

### `DB-287` — jepsen_snapshot_isolation (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:sql_db_repro`)
- **DON'T:** DO NOT rely on TiDB's SELECT ... FOR UPDATE statement alone to completely eliminate all write skew anomalies.
- **WHEN:** When enforcing multi-row invariants via explicit row locking under TiDB's snapshot isolation model.
- **WHY:** Jepsen analysis showed that TiDB's SELECT ... FOR UPDATE only mostly, not entirely, prevents write skew, leaving concurrent transactions still able to violate multi-key invariants under certain interleavings.
- **PROOF:** Kyle Kingsbury (Jepsen) analysis of TiDB 2.1.7, Summary ("TiDB also supports a select ... for update statement which mostly, but not entirely, prevents write skew"). ([source](https://jepsen.io/analyses/tidb-2.1.7))

### `DB-291` — distributed_sql_ddl_propagation (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:tla_dst_chaos`)
- **DON'T:** DO NOT assume a successful CREATE TABLE statement in a newly bootstrapped TiDB cluster guarantees immediate table existence for subsequent inserts.
- **WHEN:** When executing automated schema DDL followed immediately by inserts shortly after bootstrapping TiDB 2.1.7 through 3.0.0-beta.1.
- **WHY:** A bootstrap race condition (bug #10410) allows CREATE TABLE to return success while immediate INSERT queries fail with "table ... doesn't exist" before schema metadata finishes propagating.
- **PROOF:** Kyle Kingsbury (Jepsen) analysis of TiDB 2.1.7, Section 3.2 ("Created Tables May Not Exist", bug #10410 on `create table cats`). ([source](https://jepsen.io/analyses/tidb-2.1.7))

### `DB-293` — percolator_timestamp_oracle (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:tla_dst_chaos`)
- **DON'T:** DO NOT allow Placement Driver (PD) nodes to allocate pre-reserved TSO timestamp batches without CLOCK_MONOTONIC_RAW leader leases.
- **WHEN:** When batching Timestamp Oracle (TSO) allocations in Raft to avoid per-transaction Raft round-trips in Percolator-style distributed databases.
- **WHY:** Because a PD node reserves a batch of timestamps in one Raft operation and allocates them locally, a network partition producing two concurrent leaders would issue non-monotonic timestamps unless bounded by CLOCK_MONOTONIC_RAW leader leases.
- **PROOF:** Kyle Kingsbury (Jepsen) analysis of TiDB 2.1.7, Section 1 ("Background": PD timestamp batch reservation and CLOCK_MONOTONIC_RAW leader leases). ([source](https://jepsen.io/analyses/tidb-2.1.7))

### `DB-294` — jepsen_history_recording (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:tla_dst_chaos`)
- **DON'T:** NEVER treat a timed-out or indeterminate database response as a failed operation or close its invocation window in concurrency history recording.
- **WHEN:** When recording concurrent client histories or building verification models for distributed database operations over unreliable networks.
- **WHY:** A timed-out or indeterminate operation may have already committed or may still sit queued in the network and execute arbitrarily later, so closing its window or assuming failure hides real anomalies and corrupts dependency analysis.
- **PROOF:** Kyle Kingsbury (aphyr) in GOTO Conferences 'Jepsen 13 • YOW! 2020' explains that when a client receives a timeout or indeterminate response, Jepsen must leave the invocation open for all time because the write may already have happened or execute later from a network queue. ([source](https://www.youtube.com/watch?v=_TD31etxb_w))

### `DB-296` — transactional_cycle_detection (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:python_math_sim`)
- **DON'T:** DO NOT use opaque scalar overwrites (such as plain numbers) as the test data model when verifying transactional isolation via dependency graphs.
- **WHEN:** When building black-box consistency workloads to infer write-write, write-read, and read-write dependency cycles across concurrent transactions.
- **WHY:** Reading back scalar values like 5 and then 3 gives no way to determine which version came first, hiding the total version order needed to infer ww and rw edges and forcing checkers back into combinatorial O(n!) search.
- **PROOF:** Kyle Kingsbury (aphyr) in GOTO Conferences 'Jepsen 13 • YOW! 2020' demonstrates that plain numbers (observing 5 then 3) hide version order, whereas Elle's append-only lists let a single read recover the entire version order and all ww/wr/rw edges up to that read. ([source](https://www.youtube.com/watch?v=_TD31etxb_w))

### `DB-305` — postgresql_serializable_ssi (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:sql_db_repro`)
- **DON'T:** NEVER assume PostgreSQL 12.3 SERIALIZABLE guarantees true serializability or prevents G2-item anti-dependency cycles without empirical cycle testing.
- **WHEN:** When running PostgreSQL 12.3 at SERIALIZABLE isolation expecting Serializable Snapshot Isolation (SSI) to enforce total transaction order.
- **WHY:** In Jepsen's testing of PostgreSQL 12.3 at SERIALIZABLE, SSI failed to abort dangerous-structure cycles and permitted G2-item anti-dependency cycles—meaning PostgreSQL delivered Strong Snapshot Isolation (Snapshot Isolation plus real-time order) rather than even repeatable read.
- **PROOF:** Kyle Kingsbury (aphyr) in GOTO Conferences 'Jepsen 13 • YOW! 2020' shows live PostgreSQL 12.3 SERIALIZABLE histories containing G2-item cycles (e.g., mutual empty reads before writes on X and Y), proving it behaved as Strong Snapshot Isolation rather than true serializability. ([source](https://www.youtube.com/watch?v=_TD31etxb_w))

### `DB-306` — serializable_snapshot_isolation (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:sql_db_repro`)
- **DON'T:** DO NOT test Serializable Snapshot Isolation (SSI) engines exclusively with direct two-transaction rw-rw write-skew pairs; include indirect cycles mixing wr and adjacent rw edges.
- **WHEN:** When verifying whether an SSI dangerous-structure detector properly aborts non-serializable transaction schedules.
- **WHY:** SSI works by detecting dangerous structures of two adjacent rw anti-dependency edges across concurrent transactions, and buggy conflict tracking can miss indirect multi-transaction cycles containing a wr edge plus two rw edges that violate serializability identically to direct G2-item.
- **PROOF:** Kyle Kingsbury (aphyr) in GOTO Conferences 'Jepsen 13 • YOW! 2020' highlights both direct two-edge rw G2-item cycles and indirect cycles containing one wr edge and two rw edges escaping PostgreSQL 12.3 SERIALIZABLE despite matching the exact dangerous-structure shape SSI is meant to abort. ([source](https://www.youtube.com/watch?v=_TD31etxb_w))

### `DB-325` — searchable_symmetric_encryption (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:crypto_poc_script`)
- **DON'T:** DO NOT assume encrypted range-query indexes resist reconstruction simply because the server lacks an auxiliary dataset.
- **WHEN:** Evaluating outsourced encrypted databases supporting arbitrary range queries under honest-but-curious server threat models.
- **WHY:** Overlapping range-query access patterns constrain element orderings mathematically, allowing full numerical domain reconstruction without prior distributions.
- **PROOF:** Kellaris, Kollios, Nissim, and O'Neill established generic reconstruction attacks against range-query outsourced databases from access-pattern observations. ([source](https://simonoya.com/files/oya-2021-08-usenix.pdf))

### `DB-327` — linux_errseq_t_fd_semantics (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:tla_dst_chaos`)
- **DON'T:** NEVER open file descriptors lazily in a separate checkpointer process solely to call fsync() on files written earlier by other processes.
- **WHEN:** When designing multi-process storage engines (e.g., PostgreSQL checkpointer/bgwriter) on Linux 4.13+ kernels using errseq_t error tracking.
- **WHY:** Linux errseq_t initializes each newly opened file descriptor's f_wb_err cursor to the inode's current error sequence at open() time, so asynchronous writeback EIOs that occurred before open() are invisible to the new fd's fsync().
- **PROOF:** LWN "PostgreSQL's fsync() surprise" (Jeff Layton, Linux 4.13+ errseq_t): documented that newly opened struct files treat pre-open writeback errors as already seen, causing PostgreSQL's checkpointer fsync() to return 0 after background EIO. ([source](https://lwn.net/Articles/752063/))

### `DB-332` — posix_advisory_locking (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:sql_db_repro`)
- **DON'T:** DO NOT open and close duplicate descriptors to a locked database file—or carry open fds across fork()—when using POSIX fcntl locks.
- **WHEN:** When embedding file-locked databases like SQLite inside multi-threaded services, backup hooks, or pre-fork worker pools.
- **WHY:** POSIX specifies that closing ANY file descriptor pointing to an inode immediately drops ALL fcntl advisory locks held by ANY thread in that process on that inode; an unrelated close() silently unlocks an active writer, enabling concurrent corruption.
- **PROOF:** SQLite "How To Corrupt An SQLite Database File" §2.2.2 & fork() documentation (sqlite.org): cites POSIX close()-induced lock release across threads and shared post-fork file descriptions as primary causes of database corruption. ([source](https://www.sqlite.org/howtocorrupt.html))

### `DB-333` — direct_io_cow_dma_corruption (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** DO NOT call fork() in a process with active O_DIRECT DMA I/O buffers without first quiescing or detaching pinned user-space pages.
- **WHEN:** When storage engines using O_DIRECT asynchronous I/O spawn child processes concurrently with live disk DMA transfers.
- **WHY:** O_DIRECT pins user pages via get_user_pages() for hardware DMA; a concurrent fork() marks those PTEs read-only for Copy-on-Write, causing subsequent writes to allocate a new physical page while DMA continues reading or writing the old frame.
- **PROOF:** LWN.net analysis of O_DIRECT, get_user_pages(), and fork() Copy-on-Write hazards: documented Linux kernel races where fork() COW/THP page splitting desynchronizes user memory from device DMA frames. ([source](https://lwn.net/Articles/876148/))

### `DB-339` — raft_lease_management (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:tla_dst_chaos`)
- **DON'T:** NEVER couple range-lease renewal to node-level liveness heartbeats without requiring the leaseholder replica to have locally applied the lease entry
- **WHEN:** Designing lease-based Raft KV stores where lease expiration relies on a separate node liveness record rather than local range log progress.
- **WHY:** A replica that holds a lease in the replicated state machine but lags behind a Raft snapshot cannot see its own lease locally and bounces callers back to the old leaseholder, while its healthy liveness heartbeat prevents lease expiry and locks the range in prolonged unavailability.
- **PROOF:** cockroachdb/cockroach#81561: A range leaseholder needing a Raft snapshot does not recognize locally that it holds the lease and redirects KV requests to the prior leaseholder in a loop, while its healthy node liveness record keeps extending the lease indefinitely. ([source](https://github.com/cockroachdb/cockroach/issues/81561))

### `DB-342` — consensus_networking (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:tla_dst_chaos`)
- **DON'T:** NEVER trip an RPC circuit breaker to hard-fail flapping peer connections without verifying that the cluster retains Raft quorum without them
- **WHEN:** Adding circuit breakers to stop repeated RPC connection flapping over multiplexed HTTP/2-over-TCP links under partial packet loss.
- **WHY:** Multiplexed TCP streams suffer head-of-line blocking under packet loss and flap on heartbeat timeouts, yet hard-failing those unstable links in small clusters severs required quorum paths and converts degraded connectivity into total cluster unavailability.
- **PROOF:** cockroachdb/cockroach#110099: Under ~30% packet loss, RPC connections flap every 6s heartbeat timeout and re-dial; hard-failing flapping connections in small clusters needing those links for quorum takes the entire cluster offline. ([source](https://github.com/cockroachdb/cockroach/issues/110099))

### `DB-343` — network_partitions_leases (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:tla_dst_chaos`)
- **DON'T:** NEVER assume node-level liveness heartbeats guarantee the pairwise reachability a range leaseholder needs to reach Raft quorum
- **WHEN:** Using a cluster-wide liveness service to govern range lease ownership in multi-datacenter or full-replication topologies.
- **WHY:** During an asymmetric or partial partition that leaves liveness peers reachable, a partitioned leaseholder continues renewing its liveness and retaining leases while being unable to reach enough peers for range quorum, causing client queries to hang indefinitely.
- **PROOF:** cockroachdb/cockroach#49220: Dropping outbound traffic from one node to a remote datacenter (DC B) in a 6-node, num_replicas=6 cluster lets the isolated node keep its liveness record via DC A peers without revoking its leases, hanging queries forever. ([source](https://github.com/cockroachdb/cockroach/issues/49220))

### `DB-344` — storage_corruption (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:tla_dst_chaos`)
- **DON'T:** NEVER assume SSTable data checksums and RPC-level CRCs prevent silent data loss or corrupted-state replication under single-block disk faults
- **WHEN:** Operating Raft-replicated databases atop LSM-tree engines (e.g., RocksDB) on standard filesystems without end-to-end metadata verification.
- **WHY:** Block corruptions hitting unchecksummed LSM log metadata or index structures evade SSTable payload checksums, allowing a leader to return empty result sets silently, crash followers in lockstep, or propagate corrupt data across replicas.
- **PROOF:** cockroachdb/cockroach#20337: CORDS filesystem-fault injection showed single-block corruptions in RocksDB log/metadata structures can bypass CRC checks, silently return zero rows, cascade follower crashes, or replicate corruption to followers. ([source](https://github.com/cockroachdb/cockroach/issues/20337))

### `DB-345` — mvcc_range_splitting (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:sql_db_repro`)
- **DON'T:** NEVER enforce write backpressure on oversized ranges waiting for a split without exempting ranges composed of a single unsplittable MVCC key
- **WHEN:** Applying write admission backpressure to ranges exceeding their split size threshold in MVCC key-value engines.
- **WHY:** When all bytes in an oversized range belong to MVCC versions of a single primary key, no valid split point exists; backpressuring incoming writes until a split succeeds permanently deadlocks write availability for that row.
- **PROOF:** cockroachdb/cockroach#92705: Repeatedly updating a single key with large values grows a range past max size; write backpressure fires expecting a split, which always fails with 'could not find valid split key' and permanently blocks writes to that row. ([source](https://github.com/cockroachdb/cockroach/issues/92705))

### `DB-347` — raft_commit_protocol (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:tla_dst_chaos`)
- **DON'T:** NEVER let a Raft follower advance its commit index to min(leaderCommit, lastIndex) before accepting an append from the current leader's term, nor send uncapped commit indices to older peers
- **WHEN:** Decoupling Raft commit-index propagation from per-follower Match indices to speed up follower commit advancement in rolling-upgraded clusters.
- **WHY:** Prior to accepting an append from the new leader, a follower's tail entries can come from a conflicting uncommitted fork; furthermore, older cluster binaries that assert commit <= lastIndex on receipt will panic if sent uncapped commit indices.
- **PROOF:** cockroachdb/cockroach#122100: A follower panics if commitIndex exceeds lastIndex (requiring a version gate in mixed clusters), and advancing locally to min(commit, lastIndex) is only safe once the follower has accepted at least one append from the current leader to rule out a forked log tail. ([source](https://github.com/cockroachdb/cockroach/issues/122100))

### `DB-349` — raft_lease_management (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:tla_dst_chaos`)
- **DON'T:** NEVER allow lease-revocation entries proposed by a deposed Raft leader to execute unconditionally after a new leader has promoted and renewed those leases
- **WHEN:** Implementing TTL leases and ephemeral distributed locks atop Raft where leaders propose lease-expiry revocations through the replicated log.
- **WHY:** In-flight revoke entries from an old leader's term can commit after leadership changes and lease promotion, deleting active leases milliseconds after successful client keepalive responses and silently breaking mutual exclusion without clock skew.
- **PROOF:** etcd-io/etcd#22714: Partitioning a leader during an expiry pass caused 168-184 of 200 leases to be deleted seconds later by the new leader even though clients had renewed them 0.05-0.47s earlier, breaking concurrency.Mutex and Election mutual exclusion. ([source](https://github.com/etcd-io/etcd/issues/22714))

### `DB-361` — stream_processing_transactions (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:tla_dst_chaos`)
- **DON'T:** DO NOT assume KIP-98 transactional producers without server-side epoch verification (KIP-890) prevent partitioned zombie writes across broker failovers.
- **WHEN:** When operating Kafka clusters prior to KIP-890 under network partitions and partition-leader failovers with transactional producers.
- **WHY:** Under specific broker failover and partition sequences in original KIP-98, an isolated zombie producer could still sneak stale-epoch writes into a partition log before noticing it had been fenced, corrupting transactional atomicity.
- **PROOF:** KIP-890 (Server-Side Defense) documented and patched edge-case ghost writes from partitioned zombie producers during rare broker failover sequences by enforcing server-side epoch bumping and validation. ([source](https://www.conduktor.io/glossary/exactly-once-semantics-in-kafka))

### `DB-374` — audit_history_and_projections (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:sql_db_repro`)
- **DON'T:** DO NOT reconstruct historical pending/available balance timelines solely from get_account_balances when accounts use timed pending transfers.
- **WHEN:** When building point-in-time balance audits or time-series projections from AccountBalance records on accounts with flags.history enabled.
- **WHY:** get_account_balances only records balance snapshots at Transfer execution timestamps. When a pending transfer automatically expires via its timeout, TigerBeetle removes the reserved funds from debits_pending/credits_pending without creating a transfer record and without writing a historical AccountBalance entry—leaving stale pending totals in the balance history until the next unrelated transfer executes.
- **PROOF:** docs/reference/requests/get_account_balances.md ("Pending balances automatically removed due to timeout expiration don't change historical balances.") ([source](https://github.com/tigerbeetle/tigerbeetle/blob/main/docs/reference/requests/get_account_balances.md))

### `DB-376` — consensus_and_view_change (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:tla_dst_chaos`)
- **DON'T:** NEVER truncate conflicting or uncommitted tail entries from a replica's VSR log during view change without explicit negative acknowledgements (nacks).
- **WHEN:** When implementing or debugging VSR/VRR view-change log reconciliation (JoinView/View/ExitView) after leader failover or storage corruption.
- **WHY:** Because different views can assign conflicting messages to the same monotonic op number, blindly discarding or keeping uncommitted tail entries during view change can drop committed operations or diverge replicas. Following Protocol Aware Recovery, view change requires explicit nacks to prove which entries could not have been committed before truncating them from the log.
- **PROOF:** docs/internals/vsr.md (section "Glossary" -> "nack", "op", "view", and VRR mapping) ([source](https://github.com/tigerbeetle/tigerbeetle/blob/main/docs/internals/vsr.md))

### `DB-378` — postgres_toast_internals (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:sql_db_repro`)
- **DON'T:** NEVER store high-churn large JSONB columns in an unpartitioned PostgreSQL table without monitoring TOAST OID exhaustion
- **WHEN:** Designing high-write PostgreSQL tables with large or frequently updated JSONB/TEXT/BYTEA payloads
- **WHY:** Each PostgreSQL TOAST table shares a single 32-bit OID counter; once free OIDs saturate and collide, every INSERT/UPDATE stalls scanning for an unused TOAST OID, defeating CPU, memory, and vertical RDS scaling.
- **PROOF:** PostHog Persons DB Migration (2025-11-15): Postgres JSONB person properties exhausted TOAST table OIDs, stalling writes for seconds per update with no scaling option other than migrating to a partitioned table. ([source](https://github.com/PostHog/post-mortems/blob/main/2025-11-15-persons-db-migration.md))

### `DB-380` — wal_and_index_recovery (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:sql_db_repro`)
- **DON'T:** NEVER open two independent database engine instances on the same file in one process when a pending WAL and secondary indexes exist.
- **WHEN:** Embedding an analytical database that locks files per-PID while multiple in-process handles open a database with secondary indexes and uncheckpointed WALs.
- **WHY:** Because file locks are per-PID rather than per-engine handle, a second in-process engine can open the database and checkpoint the writer's pending WAL, serializing secondary ART indexes corruptly to disk so later index equality scans silently return 0 rows even in single-process read-only opens.
- **PROOF:** https://github.com/duckdb/duckdb/issues/23788 — A second in-process DuckDB engine (>= 1.4.0) checkpointing a pending WAL corrupts secondary CREATE INDEX (ART) on disk; SELECT count(*) WHERE a=1 returns 0 via Index Scan while SELECT count(*) returns 2 and PRAGMA disable_optimizer returns 1. ([source](https://github.com/duckdb/duckdb/issues/23788))

### `DB-381` — sql_name_resolution (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:sql_db_repro`)
- **DON'T:** NEVER reference a SELECT-list alias inside another SELECT expression when any joined table or upstream file can contain that column name.
- **WHEN:** Writing SQL queries that reuse newly defined SELECT aliases in sibling expressions across JOINs or schema-evolving external Parquet files.
- **WHY:** When a SELECT alias shares its identifier with a column in a joined relation, the binder resolves lateral references to the joined table column instead of the alias without raising an ambiguity error, so future upstream column additions silently corrupt query results.
- **PROOF:** https://github.com/duckdb/duckdb/issues/13991 — In DuckDB 1.1.0, `"importantDate".YEAR() AS "myInt", "myInt"+1 AS "myIntPlusOne"` joined with CTE_years(myInt=100,200,300) outputs myInt=2022 and myIntPlusOne=101,201,301 instead of 2023..2025. ([source](https://github.com/duckdb/duckdb/issues/13991))

### `DB-391` — redis_cluster_pubsub (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:sql_db_repro`)
- **DON'T:** DO NOT use standard Redis Cluster Pub/Sub for high-throughput or large-cluster fanout assuming cluster sharding scales capacity.
- **WHEN:** Designing multi-node Redis Cluster architectures that rely on PUBLISH/SUBSCRIBE for inter-service messaging or high-volume fanout.
- **WHY:** Redis Cluster broadcasts every PUBLISH message to every node in the cluster regardless of subscriber location, bounding total throughput by bisection_bandwidth / (N_nodes * msg_size). Scaling up nodes degrades throughput linearly in the negative direction—50 nodes with 5 KB messages over 1 Gbps collapses to ~500 RPS, far below a single Redis instance (>100K RPS).
- **PROOF:** Redis issue #2672 (https://github.com/redis/redis/issues/2672): shows broadcasting every publish across all cluster nodes caps 10-node 1 KB throughput at 12.5K RPS and 50-node 5 KB throughput at 500 RPS on 1 Gbit/s. ([source](https://github.com/redis/redis/issues/2672))

### `DB-412` — postgres_xid_wraparound (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:sql_db_repro`)
- **DON'T:** NEVER assume raising maintenance_work_mem above 1 GB accelerates emergency PostgreSQL XID wraparound VACUUM passes
- **WHEN:** Provisioning high-RAM failover nodes or tuning maintenance_work_mem to speed up autovacuum or single-user VACUUM during an XID wraparound crisis
- **WHY:** PostgreSQL historically caps dead-tuple TID array allocation in VACUUM at an internal 1 GB ceiling regardless of higher maintenance_work_mem settings, so extra RAM only helps shared_buffers/effective_cache_size while a single multi-terabyte un-frozen relation keeps the entire cluster locked in read-only wraparound refusal.
- **PROOF:** Sentry postmortem (July 20, 2015; published July 23, 2015): after hitting Postgres XID wraparound shutdown and failing over to 256 GB RAM hardware with 100 GB intended for maintenance, Sentry discovered maintenance_work_mem has a hard internal 1 GB cap for the dead-tuple TID tracking paths, leaving the 100 GB unused while a single massive event-mapping table blocked write recovery until truncated. ([source](https://blog.sentry.io/transaction-id-wraparound-in-postgres/))

### `DB-415` — metadata_catalog_leak (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:sql_db_repro`)
- **DON'T:** NEVER query database catalog metadata tables like ClickHouse system.columns without an explicit database predicate or feed unchecked query rows into fixed-capacity proxy parsers
- **WHEN:** Tightening or expanding database schema/catalog RBAC permissions when downstream pipelines query system metadata views to build edge configs
- **WHY:** Unqualified system-catalog queries silently multiply output cardinality the moment permission grants expose shadow/replica schemas, blowing past downstream preallocation limits and creating intermittent global oscillation during rolling database permission deployments.
- **PROOF:** Cloudflare postmortem analysis (November 18, 2025; 11:05–17:06 UTC): granting ClickHouse read permissions on underlying r0 tables caused `SELECT name, type FROM system.columns WHERE table = 'http_requests_features'` (missing a database filter) to emit duplicate rows, exceeding a hardcoded 200-feature limit in Rust fl2_worker_thread (`Result::unwrap()` panic, 5xx across ~20% of web traffic) while 5-minute staggered node rollouts caused global oscillation mistaken for a DDoS. ([source](https://roundz.ai/blog/postmortem-deep-dive-cloudflare-november-2025-outage))

### `DB-420` — postgres_query_planner (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:sql_db_repro`)
- **DON'T:** NEVER let PostgreSQL prepared statements default to custom-plan re-planning on high-TPS multi-partition tables or rebuild parent indexes serially on multi-TB partitions
- **WHEN:** Operating multi-terabyte partitioned PostgreSQL clusters at thousands of TPS with parameterized queries or major-version upgrades
- **WHY:** When planning time exceeds execution time across many partitions, PostgreSQL's repeated custom plans saturate CPU; simultaneously, multi-TB partition index rebuilds pin `xmin` across days and push the cluster toward XID wraparound or multi-week downtime.
- **PROOF:** Adyen 50 TB PostgreSQL case study (March 14, 2018; 5,000+ TPS): custom planning saved a few ms of execution while burning ~100 ms per query in prepare CPU until generic plans were forced; additionally, a 30+ TB single partition made whole-table index rebuilds take days while blocking `xmin` and ticking toward XID wraparound, requiring per-partition indexing first and volume-snapshot upgrades (15 min total vs 4–5 weeks). ([source](https://howdatabaseswork.com/stories/))

### `DB-424` — lsm_tombstone_amplification (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:sql_db_repro`)
- **DON'T:** NEVER model high-churn deletes or write explicit NULLs to sparse columns in LSM-tree stores like Cassandra without bounding gc_grace_seconds to your repair cadence
- **WHEN:** Designing schemas, bulk-deletion flows, or cross-cluster migrations on LSM-tree datastores (Cassandra, ScyllaDB, RocksDB)
- **WHY:** In LSM trees every delete and explicit NULL column write persists as a tombstone that every range/partition read must scan past until compaction after `gc_grace_seconds`, causing catastrophic read latency spikes, GC freezes, and stalled streaming migrations.
- **PROOF:** Discord storage postmortems (January 13, 2017 & March 6, 2023): each Discord message wrote ~12 tombstones by inserting NULL into unused columns, and a channel with millions of deleted messages took 20 seconds to read 1 live message (with 10s JVM GC pauses across 12 nodes) until `gc_grace_seconds` was cut from 10 days to 2 days; later, migrating trillions of messages from 177 Cassandra nodes to 72 ScyllaDB nodes stalled at 99.9999% on uncompacted tombstone token ranges. ([source](https://howdatabaseswork.com/stories/))

### `DB-426` — mvcc_index_write_amplification (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:sql_db_repro`)
- **DON'T:** NEVER add secondary indexes to write-heavy PostgreSQL tables without accounting for physical ctid index-rewrite amplification and physical WAL replication volume
- **WHEN:** Designing high-update transactional schemas and cross-datacenter physical replication topologies on PostgreSQL heap storage
- **WHY:** Unlike InnoDB's primary-key-indirected secondary indexes, PostgreSQL heap updates allocate new physical tuple versions and must update all affected physical-pointer secondary indexes, multiplying SSD write amplification and cross-DC physical WAL bandwidth.
- **PROOF:** Uber Engineering migration analysis (July 26, 2016): in PostgreSQL 9.2's MVCC heap layout, secondary indexes point to physical tuple locations (`ctid`), so a single logical `UPDATE` that moves a tuple or touches indexed columns rewrites 4 to 12+ physical index entries and ships every modified page via physical WAL across WAN links to cross-DC replicas—prompting Uber's migration to InnoDB (PK-indexed secondary indexes + logical binlog). ([source](https://howdatabaseswork.com/stories/))

### `DB-428` — crdt_dualwrite_tombstone_asymmetry (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:tla_dst_chaos`)
- **DON'T:** NEVER roll out a dual-write distributed state format migration that records tombstones for previously unseen keys exclusively in the new schema format.
- **WHEN:** Migrating an eventually consistent CRDT or gossip-replicated state engine (such as SQLite/cr-sqlite) between wire or storage schema versions via transitional dual-write mode.
- **WHY:** Readers still consuming the old format miss unseen-key tombstones and retain phantom NAT or port bindings, creating asymmetric routing blackholes where outbound egress succeeds while inbound return packets are dropped.
- **PROOF:** Fly.io Infra Log (November 1, 2026): Corrosion v2 dual-write mode in Stockholm (arn) recorded deletes for unseen rows exclusively in v2, desynchronizing static egress IPv4 port allocations so outbound packets exited but return traffic failed for ~2 days across 4 apps. ([source](https://fly.io/infra-log/arn-outbound-ipv4-broken/))

### `DB-429` — healthcheck_triggered_sqlite_migration (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:sql_db_repro`)
- **DON'T:** NEVER run automatic schema migrations on database connection-open inside a daemon binary that is also invoked by out-of-band health checks or CLI probes.
- **WHEN:** Embedding local SQLite state caches inside node daemons whose binary also serves health-check, status, or diagnostic subcommands.
- **WHY:** Read-only monitoring probes silently mutate the on-disk schema before or out-of-order with the primary daemon rollout, leaving the live gateway daemon throwing SQL errors against mismatched columns.
- **PROOF:** Fly.io Infra Log (August 26, 2026): a wggwd deploy broke new WireGuard peer additions because an automated monitoring health-check command opened the local SQLite peer cache and triggered SQL schema migrations against desynced/unmerged code expectations. ([source](https://fly.io/infra-log/))

### `DB-369` — two_phase_and_balancing_transfers (`DIAMOND-S3` · `CRAFT` · `CODE-PROVABLE:sql_db_repro`)
- **DON'T:** DO NOT pass zero in user_data_128, user_data_64, or user_data_32 on a post_pending_transfer or void_pending_transfer expecting the resolution transfer to have empty metadata.
- **WHEN:** When constructing post_pending_transfer or void_pending_transfer payloads in client code that normally treats zero as a null or omitted optional field.
- **WHY:** In two-phase resolution transfers, zero acts as an inherit-from-pending sentinel rather than a literal empty value: setting debit_account_id, credit_account_id, or any user_data_* field to 0 automatically copies the pending transfer's value onto the new resolution transfer (whereas non-zero account IDs must match the pending transfer and non-zero user_data_* sets new metadata on the resolution transfer while leaving the pending transfer immutable). Downstream queries filtering by user_data_* will unexpectedly match the resolution transfer too.
- **PROOF:** docs/reference/transfer.md (sections "Fields by Mode", "debit_account_id", "user_data_128", and "user_data_64") ([source](https://github.com/tigerbeetle/tigerbeetle/blob/main/docs/reference/transfer.md))

### `DB-044` — filesystem_write_ordering_durability (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** Do not enforce storage crash consistency by forcing synchronous durability on every write instead of enforcing write ordering with asynchronous durability.
- **WHEN:** When designing crash-consistent POSIX file systems targeting fsync-bound SSD workloads where write batching and deferral are needed for throughput.
- **WHY:** Conflating crash-consistency ordering with synchronous durability eliminates write batching and deferral opportunities, incurring severe fsync-bound latency penalties without adding ordering safety beyond explicit order enforcement.
- **PROOF:** ResistFS in "RESIST: Compiler-Assisted Crash-Consistency Enforcement for Self-Improving Storage Systems" enforces write ordering while letting writes become durable asynchronously, running 1.06-2.49x faster than ext4 through FUSE on fsync-bound SSD workloads and 1.6-17.5x faster than formally verified DFSCQ. ([source](http://arxiv.org/abs/2612.43961v1))

### `DB-003` — agentic_storage_durability (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:tla_dst_chaos`)
- **DON'T:** Do not assume durable snapshots protect persistent file-system state during long-horizon LLM agent workflows from power-loss or kernel-crash corruption.
- **WHEN:** When relying on periodic or durable storage snapshots as the crash-recovery boundary for long-horizon agentic file manipulation tasks.
- **WHY:** Because agent workflows issue millions of uncoordinated, dynamically synthesized file-system mutations between or across tool calls without storage-co-designed atomicity, a power outage or kernel crash leaves partially mutated tool-workflow state on disk that snapshots fail to make consistent.
- **PROOF:** Evaluating 767 tasks across four agent benchmarks in "Promptly Crashed: Systematic Crash Consistency Testing for LLM Agents" demonstrated 185 crash consistency bugs in Claude Code and Codex and showed that durable snapshots remain vulnerable to crashes. ([source](http://arxiv.org/abs/2612.18011v1))

### `DB-029` — distributed_graph_eventual_consistency (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:tla_dst_chaos`)
- **DON'T:** Do not permit interfering concurrent updates across loosely cooperating partitions in an eventually-consistent graph database on the assumption that fault-free hardware and bug-free software prevent data corruption.
- **WHEN:** When operating a partitioned, distributed graph database under eventual consistency where loosely cooperating servers accept concurrent graph mutations.
- **WHY:** Even in the absence of hardware faults or implementation bugs, concurrent interfering mutations create local topological inconsistencies that propagate across connected edges and compound throughout the graph over normal production lifetimes.
- **PROOF:** In "Modeling Corruption in Eventually-Consistent Graph Databases", a high-fidelity model evaluated across two common graph topologies proved that when concurrent updates can interfere with each other, corruption occurs and spreads significantly through the graph within a production database's lifetime even with fault-free hardware and bug-free software. ([source](http://arxiv.org/abs/1904.04702v1))

### `DB-030` — distributed_locking_failover (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:tla_dst_chaos`)
- **DON'T:** Do not use a single Redis primary with SET IF NOT EXISTS and a TTL for mutual-exclusion locking when backup replication is asynchronous.
- **WHEN:** Enforcing distributed locks via a single Redis instance (SET NX + 10s TTL) backed by asynchronous replication.
- **WHY:** Because replication is asynchronous, if the Redis primary crashes immediately after granting Worker 1 the lock and before replicating it, the newly promoted backup lacks the lock record and grants the exact same lock to Worker 2.
- **PROOF:** "Distributed Locks, Quorum & Raft/Paxos Consensus | System Design #15" traces the single-Redis async failover failure mode where Worker 1 and Worker 2 simultaneously acquire the same lock after primary crash. ([source](https://www.youtube.com/watch?v=x92VOm5bhuw))

### `DB-037` — etcd_linearizability_process_pause (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:tla_dst_chaos`)
- **DON'T:** Do not assume an etcd member experiencing a process pause will stop serving client reads and writes or preserve linearizability while its revision is stalled.
- **WHEN:** Operating etcd clusters subject to VM/container/scheduler process pauses while clients issue read and write requests.
- **WHY:** A paused member whose store revision fails to advance does not automatically fence itself from accepting reads and writes, allowing it to serve stale state and break linearizability guarantees.
- **PROOF:** GitHub issue etcd-io/etcd#20418 (Antithesis fault-injection report): when an etcd member's process paused and its revision stopped progressing for a long period, it still accepted reads and writes, producing stale reads and linearizability violations. ([source](https://github.com/etcd-io/etcd/issues/20418))

### `DB-038` — etcd_raft_consistency_reads (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:tla_dst_chaos`)
- **DON'T:** Do not use `--consistency="s"` (serializable reads) in `etcdctl` / etcd v3.3.11 for workflows requiring consistent or read-after-write results.
- **WHEN:** Querying an etcd v3.3.11 cluster using serializable read consistency (`--consistency="s"`) when cluster members are at unequal revisions.
- **WHY:** Serializable reads bypass Raft quorum linearizability and read directly from whichever member handles the request; if a member lags behind (`revision: 10495` vs `36802`), queries return old `create_revision` data or disagree across consecutive requests.
- **PROOF:** GitHub issue etcd-io/etcd#13503: running `ETCDCTL_API=3 etcdctl get /test --write-out json --consistency="s"` returned empty on `member_id: 7511149175418186860` (`revision: 36793`) and `member_id: 12240595110633392601` (`revision: 36802`), while `member_id: 14491470182485552592` (`revision: 10495`) returned a superseded value (`create_revision: 6830`, `mod_revision: 6830`). ([source](https://github.com/etcd-io/etcd/issues/13503))

### `DB-039` — etcd_raft_consistency_reads (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:tla_dst_chaos`)
- **DON'T:** Do not assume consecutive `etcdctl get` calls immediately after `etcdctl put` returning `OK` will deterministically return the written key in etcd v3.3.11 when a member's revision lags behind the cluster.
- **WHEN:** Executing immediate read-after-write `etcdctl get` or `get --prefix=true` queries against an etcd v3.3.11 cluster where one member trails in revision.
- **WHY:** Requests routed across members with diverged revisions (`10511` vs `36818`) observe non-monotonic store states, causing `get` to flip randomly between missing keys, stale values, and current writes.
- **PROOF:** GitHub issue etcd-io/etcd#13503: immediately after `etcdctl put /test thisistestvalue` returned `OK`, sequential `etcdctl get /test` invocations returned empty twice and then `thisistestvalue` twice, and `etcdctl get /test1 --prefix=true` alternated between `revision: 36818` and `revision: 10511`. ([source](https://github.com/etcd-io/etcd/issues/13503))

### `DB-040` — etcd_raft_consistency_reads (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:tla_dst_chaos`)
- **DON'T:** Do not treat identical `raft_term` values across etcd v3.3.11 cluster members as evidence that their key-value store revisions have converged.
- **WHEN:** Inspecting etcd v3.3.11 cluster health or diagnosing read inconsistencies by checking `raft_term` equality across members.
- **WHY:** A member can participate in the current `raft_term` (`16`) while its applied store `revision` remains over 26,000 revisions behind its peers (`10511` vs `36818`), silently serving stale/missing data if queried.
- **PROOF:** GitHub issue etcd-io/etcd#13503: JSON read headers showed all three cluster members sharing `raft_term: 16`, yet `member_id: 14491470182485552592` sat at `revision: 10495`–`10511` while the other two members (`7511149175418186860` and `12240595110633392601`) were at `revision: 36793`–`36818`. ([source](https://github.com/etcd-io/etcd/issues/13503))

### `DB-041` — etcd_storage_write_latency (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:tla_dst_chaos`)
- **DON'T:** Do not extrapolate etcd storage `put` latency SLAs linearly from small key-count benchmarks (e.g., 1,000 keys).
- **WHEN:** Capacity planning or latency benchmarking etcd storage `put` operations across increasing write batch sizes (1,000 vs 10,000 keys).
- **WHY:** While minimum write latency stays nearly constant (`1.545µs` vs `1.719µs`), increasing the key count 10x from 1,000 to 10,000 causes ~69x higher total write time, ~6.9x higher average latency, and a ~7,800x tail-latency spike to `142.16ms`.
- **PROOF:** GitHub issue etcd-io/etcd#4111 (referencing `coreos/etcd#4070` and confirmed by `@xiang90`): running `./benchmark storage put --total 1000` yielded `total: 2.686489ms`, `average: 2.686µs`, `maximum: 18.209µs`, whereas scaling 10x to `--total 10000` degraded to `total: 184.821125ms`, `average: 18.482µs`, and `maximum: 142.160798ms` (>100ms). ([source](https://github.com/etcd-io/etcd/issues/4111))

### `DB-042` — fencing_tokens_storage_safety (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:tla_dst_chaos`)
- **DON'T:** Do not rely on lock lease/TTL expiration alone without issuing strictly increasing fencing tokens from a consensus core and validating them at the storage layer.
- **WHEN:** Using consensus-backed distributed locks (such as etcd or ZooKeeper) where a lock holder can freeze in a GC pause or network stall longer than the lease TTL.
- **WHY:** Without storage-side monotonicity checks (rejecting any write whose token is less than max_seen_token), a zombie client waking from a pause after lease expiry will silently overwrite newer writes committed by the subsequent lock holder.
- **PROOF:** "Distributed Locks, Quorum & Raft/Paxos Consensus | System Design #15" illustrates Client 1 acquiring token 33, pausing 15s past a 10s lease, Client 2 writing with token 34, and the database rejecting zombie Client 1's stale token 33 because 33 < 34. ([source](https://www.youtube.com/watch?v=x92VOm5bhuw))

### `DB-054` — paxos_consensus_livelock (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:tla_dst_chaos`)
- **DON'T:** Do not run multiple uncoordinated proposers on classic two-phase single-decree Paxos without electing a single stable leader (Multi-Paxos).
- **WHEN:** Two or more Paxos proposers contend concurrently using prepare/promise and accept/accepted phases on the same decision slot.
- **WHY:** Proposer 1 wins a prepare(1) promise, Proposer 2 preempts acceptors with a higher prepare(2) before Proposer 1's accept completes, and Proposer 1 retries with prepare(3)—causing an infinite preemption livelock that never reaches consensus.
- **PROOF:** Leslie Lamport's classic Paxos paper livelock scenario demonstrated in "Distributed Locks, Quorum & Raft/Paxos Consensus | System Design #15", noting Google Chubby and Spanner eliminate it via Multi-Paxos with a stable leader. ([source](https://www.youtube.com/watch?v=x92VOm5bhuw))

### `DB-067` — sandbox_crash_consistency (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:tla_dst_chaos`)
- **DON'T:** Do not persist sandbox filesystem deltas independently from process-state references during MicroVM checkpointing.
- **WHEN:** Checkpointing and rolling back coupled process and filesystem state inside stateful KVM MicroVM sandboxes.
- **WHY:** Writing filesystem deltas separately from process-state references breaks coupled-state atomicity across boundaries, causing state divergence upon abrupt termination (e.g., SIGKILL) or rollback.
- **PROOF:** arXiv:2612.33321v1 ("AgentFS: Rethinking MicroVM Sandbox Filesystems for Stateful AI Agents") seals a 4 KiB copy-on-write journal with single-barrier and per-shard group-committed durability alongside process-state references, achieving 1.3-73x faster durable snapshots and 1,200/1,200 SIGKILL crash consistency. ([source](http://arxiv.org/abs/2612.33321v1))

### `DB-111` — pg_drop_generated_expression_silent_null_drift (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:sql_db_repro`)
- **DON'T:** DO NOT execute ALTER TABLE ... ALTER COLUMN ... DROP EXPRESSION on a stored generated column while clients omit it on writes expecting automatic computation.
- **WHEN:** When converting a PostgreSQL stored generated column into an ordinary column via DROP EXPRESSION while clients still rely on DB-side calculation.
- **WHY:** DROP EXPRESSION leaves existing stored values intact—masking breakage on reads of old rows—but PostgreSQL stops computing the value for future inserts and updates, causing omitted-column inserts to write NULL instead of a computed value.
- **PROOF:** Squawk rule ban-drop-generated-expression: ALTER TABLE line_items ALTER COLUMN total DROP EXPRESSION ([source](https://github.com/sbdchd/squawk/blob/master/docs/docs/ban-drop-generated-expression.md))

### `DB-115` — pg_not_valid_and_concurrent_write_rejection (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:sql_db_repro`)
- **DON'T:** NEVER add NOT VALID constraints, SET NOT NULL, constrained new columns, or CREATE UNIQUE INDEX CONCURRENTLY before updating all live client writers.
- **WHEN:** When adding write-path restrictions to an existing table or foreign table that still receives inserts or updates from active legacy application revisions.
- **WHY:** Even when using NOT VALID to skip scanning pre-existing rows or CONCURRENTLY to avoid blocking writes during index creation, PostgreSQL immediately enforces the new constraint or uniqueness rule on all subsequent INSERT and UPDATE statements, rejecting writes from un-updated clients.
- **PROOF:** Squawk rule ban-new-write-restriction covering NOT VALID check constraints, named NOT NULL constraints, inline primary keys on ADD COLUMN, changed constraint timing, and UNIQUE INDEX CONCURRENTLY. ([source](https://github.com/sbdchd/squawk/blob/master/docs/docs/ban-new-write-restriction.md))

### `DB-116` — pg_logical_replication_identity_publication (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:sql_db_repro`)
- **DON'T:** NEVER alter a table's REPLICA IDENTITY or drop/modify a PUBLICATION's tables or options before updating downstream logical replication consumers.
- **WHEN:** When tables participate in PostgreSQL logical replication publications consumed by downstream subscribers or replication pipelines.
- **WHY:** Changing REPLICA IDENTITY alters the row payload columns emitted to logical replication consumers, and dropping a publication or altering its member tables or options stops or changes replication streams, causing downstream consumers to see stale, missing, or inconsistent data.
- **PROOF:** Squawk rule ban-replica-identity documenting ALTER TABLE t REPLICA IDENTITY FULL and ALTER PUBLICATION p DROP TABLE t disrupting logical replication consumers. ([source](https://github.com/sbdchd/squawk/blob/master/docs/docs/ban-replica-identity.md))

### `DB-119` — pg_drop_sequence_cascade_default_loss (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:sql_db_repro`)
- **DON'T:** NEVER run DROP SEQUENCE ... CASCADE or drop a sequence until every running and rollback-eligible application revision has stopped calling nextval.
- **WHEN:** When retiring a PostgreSQL sequence in a rolling-deployment environment or when table columns have DEFAULT expressions referencing that sequence.
- **WHY:** Earlier application revisions calling nextval('s') fail immediately, rolling back the application deployment does not recreate the dropped sequence, and CASCADE removes column DEFAULT expressions that depend on the sequence.
- **PROOF:** Squawk rule ban-drop-sequence demonstrating nextval('s') failures across application rollbacks and DROP SEQUENCE ... CASCADE stripping dependent column defaults. ([source](https://github.com/sbdchd/squawk/blob/master/docs/docs/ban-drop-sequence.md))

### `DB-125` — pg_fk_drop_referenced_table_lock (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:sql_db_repro`)
- **DON'T:** DO NOT drop a foreign key constraint without setting a short lock_timeout and retry logic for the migration.
- **WHEN:** When executing ALTER TABLE ... DROP CONSTRAINT on a foreign key referencing another busy PostgreSQL table.
- **WHY:** Even though the referenced table is not named in the DROP CONSTRAINT statement and the catalog change itself is fast, PostgreSQL acquires an ACCESS EXCLUSIVE lock on both the altered table and the referenced table; the lock request must wait for every active transaction on either table, causing all new queries on both tables to queue behind the waiting lock and stall behind a single slow query.
- **PROOF:** Squawk PG rule dropping-foreign-key-constraint: `alter table email drop constraint email_user_id_fkey` locks both `email` and the unmentioned referenced `user` table with `ACCESS EXCLUSIVE`, stalling both tables behind queued queries. ([source](https://github.com/sbdchd/squawk/blob/master/docs/docs/dropping-foreign-key-constraint.md))

### `DB-126` — pg_identifier_63_byte_truncation (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:sql_db_repro`)
- **DON'T:** NEVER create PostgreSQL tables, columns, or other identifiers exceeding 63 bytes in length.
- **WHEN:** When defining any SQL identifier (table name, column name, constraint, or index) in PostgreSQL.
- **WHY:** PostgreSQL silently truncates identifiers longer than 63 bytes to 63 bytes while emitting only a NOTICE and returning Query OK, causing catalog object names stored in the database to mismatch the names expected by application queries or migrations.
- **PROOF:** Squawk PG rule identifier-too-long: a 65-byte table name and 66-byte column name succeed with `Query 1 OK: CREATE TABLE` while emitting `NOTICE: identifier ... will be truncated to ...` at 63 bytes. ([source](https://github.com/sbdchd/squawk/blob/master/docs/docs/identifier-too-long.md))

### `DB-127` — pg_vacuum_full_cluster_lock (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:sql_db_repro`)
- **DON'T:** DO NOT run VACUUM FULL or CLUSTER on live production tables that must remain readable and writable.
- **WHEN:** When reclaiming space or rewriting/reordering a PostgreSQL table in an online production environment (use REPACK CONCURRENTLY in Postgres 19+).
- **WHY:** Both VACUUM FULL and CLUSTER acquire an ACCESS EXCLUSIVE lock on the target table for the entire table rewrite, completely blocking all concurrent reads and writes until the operation finishes.
- **PROOF:** Squawk PG rule prefer-repack: `vacuum full t;` and `cluster t using t_pkey;` both take `ACCESS EXCLUSIVE` locks blocking reads and writes, replaced in Postgres 19 by `repack (concurrently) t`. ([source](https://github.com/sbdchd/squawk/blob/master/docs/docs/prefer-repack.md))

### `DB-141` — pg_ddl_unqualified_table_schema (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:sql_db_repro`)
- **DON'T:** NEVER omit the explicit schema qualifier on table names in PostgreSQL DDL statements (CREATE, ALTER, DROP, CREATE TABLE AS).
- **WHEN:** When writing PostgreSQL DDL migrations in databases with multiple schemas or mutable session search_path configurations.
- **WHY:** Without an explicit schema prefix (such as public.posts), PostgreSQL resolves table names through search_path, creating ambiguity over which schema's table is created, altered, or dropped during migration execution.
- **PROOF:** Squawk rule require-table-schema: unqualified create table posts, alter table posts, drop table posts, and create table posts as select 1 depend on search_path instead of unambiguously targeting public.posts. ([source](https://github.com/sbdchd/squawk/blob/master/docs/docs/require-table-schema.md))

### `DB-161` — referential_integrity (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:sql_db_repro`)
- **DON'T:** NEVER rely on FOREIGN KEY DDL clauses in SQLite to enforce referential integrity without explicitly activating enforcement.
- **WHEN:** Using stock SQLite (3.6.19+) with default runtime and compile-time configuration on schemas containing FOREIGN KEY constraints.
- **WHY:** SQLite parses FOREIGN KEY syntax silently while keeping enforcement disabled by default to preserve legacy databases, so invalid references pass unchecked unless activated at runtime via PRAGMA foreign_keys or at compile time via -DSQLITE_DEFAULT_FOREIGN_KEYS=1.
- **PROOF:** SQLite Quirks §4 ("Foreign Key Enforcement Is Off By Default", SQLite 3.6.19, 2009-10-14; PRAGMA foreign_keys / -DSQLITE_DEFAULT_FOREIGN_KEYS=1) ([source](https://www.sqlite.org/quirks.html))

### `DB-162` — legacy_schema_migration (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:sql_db_repro`)
- **DON'T:** DO NOT enable foreign key enforcement blindly on legacy SQLite databases that already contain FOREIGN KEY DDL.
- **WHEN:** Activating PRAGMA foreign_keys or compiling with -DSQLITE_DEFAULT_FOREIGN_KEYS=1 against pre-existing or unvalidated SQLite database files.
- **WHY:** Because SQLite parsed foreign key syntax long before version 3.6.19 added enforcement and leaves enforcement off by default specifically to avoid breaking legacy databases, existing databases can harbor incorrect foreign key constraints that break once enforcement is enabled.
- **PROOF:** SQLite Quirks §4 (legacy databases containing incorrect FOREIGN KEY constraints parsed before SQLite 3.6.19 enforcement) ([source](https://www.sqlite.org/quirks.html))

### `DB-164` — rowid_aliasing (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:sql_db_repro`)
- **DON'T:** DO NOT insert NULL into an INTEGER PRIMARY KEY column expecting a constraint failure or a stored NULL value.
- **WHEN:** Inserting rows with explicit NULL values into a SQLite column declared as INTEGER PRIMARY KEY.
- **WHY:** Unlike other PRIMARY KEY declarations, an INTEGER PRIMARY KEY column is an alias for ROWID and must always be a non-NULL integer, causing SQLite to intercept any inserted NULL and automatically convert it into a unique integer.
- **PROOF:** SQLite Quirks §5 (Exceptions: INTEGER PRIMARY KEY aliases ROWID and converts inserted NULL into a unique integer) ([source](https://www.sqlite.org/quirks.html))

### `DB-165` — strict_table_migration (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:sql_db_repro`)
- **DON'T:** NEVER assume nullable PRIMARY KEY behavior in legacy SQLite tables remains valid under WITHOUT ROWID or STRICT.
- **WHEN:** Converting standard SQLite rowid tables with PRIMARY KEY columns (lacking NOT NULL) into WITHOUT ROWID or STRICT tables.
- **WHY:** Because WITHOUT ROWID and STRICT were introduced after SQLite discovered the nullable PRIMARY KEY bug, those table modes disallow NULLs in PRIMARY KEYs, breaking schemas or workloads that depended on the buggy legacy rowid table behavior.
- **PROOF:** SQLite Quirks §5 (WITHOUT ROWID and STRICT tables disallow NULLs in PRIMARY KEY, unlike legacy rowid tables) ([source](https://www.sqlite.org/quirks.html))

### `DB-166` — aggregation_query_semantics (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:sql_db_repro`)
- **DON'T:** DO NOT rely on SQLite to reject aggregate queries whose output columns omit both aggregate functions and GROUP BY.
- **WHEN:** Executing or porting SQL aggregate queries containing GROUP BY clauses in SQLite without external SQL linting.
- **WHY:** While most SQL implementations forbid referencing ordinary columns not wrapped in aggregate functions or named in the GROUP BY clause, SQLite permits non-aggregate, ungrouped result columns in aggregate queries without raising an error.
- **PROOF:** SQLite Quirks §6 ("Aggregate Queries Can Contain Non-Aggregate Result Columns That Are Not In The GROUP BY Clause") ([source](https://www.sqlite.org/quirks.html))

### `DB-168` — zero_copy_replication_consistency (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:sql_db_repro`)
- **DON'T:** NEVER rely on zero-copy replication for production consistency on S3-backed MergeTree tables with local metadata files.
- **WHEN:** When running replicated MergeTree tables across multiple replicas sharing object storage via zero-copy replication.
- **WHY:** Every table modification must synchronize two different non-transactional media—local metadata files on disk and data objects in S3—causing consistency problems and documented comp-s3 bugs under zero-copy replication.
- **PROOF:** ClickHouse/ClickHouse#54644 citing comp-s3 zero-copy replication reliability bugs ([source](https://github.com/ClickHouse/ClickHouse/issues/54644))

### `DB-199` — cluster_upgrade_membership_recovery (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:tla_dst_chaos`)
- **DON'T:** NEVER assume a rolling minor-version upgrade of etcd will cleanly recover only active cluster members from the backend membership store.
- **WHEN:** Upgrading a multi-node etcd cluster from v3.5.25 to v3.6.6 on nodes whose backend store retains historical membership records.
- **WHY:** Upon restart after upgrading the first node, etcd 3.6's membership recovery reads stale member records out of the store alongside active ones, injecting duplicate member IDs that share identical node names, peer URLs, and client URLs.
- **PROOF:** etcd-io/etcd#20967 (upgrading node3 of a 5-node cluster from 3.5.25 to 3.6.6 caused membership/cluster.go:297 to recover duplicate member IDs fc2bc6ba22cf8949 and 2c242739ba404a36 both mapped to https://node1:2380). ([source](https://github.com/etcd-io/etcd/issues/20967))

### `DB-201` — power_loss_bbolt_freelist_corruption (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:tla_dst_chaos`)
- **DON'T:** NEVER assume a 3-node etcd 3.4.2 cluster can recover automatically from simultaneous abrupt power loss across all hosts without external backups.
- **WHEN:** Simultaneous ungraceful power loss across all members of a 3-node etcd v3.4.2 cluster backed by bbolt.
- **WHY:** Abrupt power loss can corrupt bbolt freelist metadata across multiple members simultaneously (triggering freepages: failed to get all reachable pages on startup) while leaving other members without a matching snapshot file on disk, bricking quorum completely.
- **PROOF:** etcd-io/etcd#11949 (after simultaneous host power-off on etcd 3.4.2, member01 failed with failed to find database snapshot file while member02 and member03 both failed with freepages: failed to get all reachable pages). ([source](https://github.com/etcd-io/etcd/issues/11949))

### `DB-225` — extension_privilege_check_crash (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:sql_db_repro`)
- **DON'T:** NEVER deploy supabase/postgres:17.6.1.106 on aarch64 if reserved roles (authenticated, anon) can invoke functions whose EXECUTE privilege was revoked.
- **WHEN:** Running supabase/postgres:17.6.1.106 (PostgreSQL 17.6 on aarch64-unknown-linux-gnu) with supautils.hint_roles and supautils.reserved_roles active and calling a revoked function after SET ROLE authenticated or anon.
- **WHY:** Instead of raising SQLSTATE 42501 permission denied for function, supautils' permission-denied hint path for reserved roles crashes with signal 11 (Segmentation fault) inside the backend process. The postmaster immediately terminates all other active server processes and forces the entire cluster into automatic crash recovery (FATAL: the database system is in recovery mode).
- **PROOF:** supabase/postgres#2112 (PostgreSQL 17.6 aarch64 backend PID terminated by signal 11 on SELECT public.repro() as authenticated; also observed in #2366 causing PostgREST PGRST002) ([source](https://github.com/supabase/postgres/issues/2112))

### `DB-226` — pgtap_dynamic_execute_crash (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:sql_db_repro`)
- **DON'T:** NEVER assert privilege denials on revoked SECURITY DEFINER functions using pgTAP throws_ok or throws_like on supabase/postgres:17.6.1.106 (aarch64).
- **WHEN:** Running pgTAP 1.3.3 test suites under SET LOCAL ROLE <role> on public.ecr.aws/supabase/postgres:17.6.1.106 (PG 17.6 aarch64) against a SECURITY DEFINER function with EXECUTE revoked.
- **WHY:** Even when a direct SELECT against the revoked SECURITY DEFINER function cleanly returns 42501 insufficient_privilege, invoking it through pgTAP's dynamic-EXECUTE/SPI path inside throws_ok() or throws_like() triggers a backend signal 11 segmentation fault in the EXECUTE privilege-check path, killing the connection and forcing postmaster restart and cluster-wide recovery.
- **PROOF:** supabase/postgres#2124 (deterministic SEGFAULT across 3+ pgTAP 1.3.3 runs on PostgreSQL 17.6 aarch64) ([source](https://github.com/supabase/postgres/issues/2124))

### `DB-232` — pg17_role_membership_grant_crash (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:sql_db_repro`)
- **DON'T:** NEVER execute a second role-membership GRANT with an explicit grantor for an owned role created by a NOINHERIT CREATEROLE executor on supabase/postgres:17.6.1.140 or 17.6.1.141 (arm64).
- **WHEN:** Running PostgreSQL 17 (supabase/postgres:17.6.1.140 or 17.6.1.141 on linux/arm64) directly authenticated as a non-superuser NOINHERIT CREATEROLE role that already owns a created role.
- **WHY:** PostgreSQL 17 automatically records a creator membership edge for (owner, executor) under the bootstrap administrator upon role creation; when the executor subsequently connects directly (session_user = current_user) and requests a second membership edge for the same pair with itself as explicit grantor, the backend terminates with signal 11.
- **PROOF:** supabase/postgres#2325 (reproduced identically with signal 11 on public.ecr.aws/supabase/postgres:17.6.1.140 and 17.6.1.141) ([source](https://github.com/supabase/postgres/issues/2325))

### `DB-233` — timezone_database_build_skew (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:sql_db_repro`)
- **DON'T:** NEVER trust AT TIME ZONE conversions in supabase/postgres:17.6.1.136 through 17.6.1.173 for regions with post-2025b tzdata rule changes.
- **WHEN:** Evaluating AT TIME ZONE queries in public.ecr.aws/supabase/postgres:17.6.1.136-17.6.1.173 for zones updated in tzdata 2026b-2026d (e.g., America/Vancouver, America/Edmonton, America/Inuvik, Africa/Casablanca).
- **WHY:** The Postgres binary is compiled with --with-system-tzdata pointing at a stale Nix store tzdata-2025b directory even though the Alpine container installs tzdata-2026d in /usr/share/zoneinfo. Postgres emits no warnings and silently computes timestamps off by 1 hour (e.g., 20:00 vs 19:00 UTC for Vancouver on 2027-01-15) while OS date in the same container returns the right time.
- **PROOF:** supabase/postgres#2465 (1-hour silent skew on America/Vancouver, Edmonton, Inuvik, and Africa/Casablanca in 17.6.1.136 and 17.6.1.173) ([source](https://github.com/supabase/postgres/issues/2465))

### `DB-235` — plpgsql_security_definer_crash (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:sql_db_repro`)
- **DON'T:** NEVER call a SECURITY DEFINER function lacking EXECUTE privilege after SET LOCAL ROLE inside a PL/pgSQL DO/EXCEPTION block on supabase/postgres:17.6.1.109 (x86_64)
- **WHEN:** Running supabase/postgres:17.6.1.109 on x86_64 and testing role-restricted SECURITY DEFINER execution within a PL/pgSQL DO block that catches `insufficient_privilege` (42501).
- **WHY:** Instead of raising a catchable SQLSTATE 42501 permission-denied error, the PL/pgSQL DO/exception frame combined with SET LOCAL ROLE and a denied SECURITY DEFINER call triggers a deterministic NULL-pointer dereference in `.postgres-wrapped`, crashing the backend and forcing postmaster crash-recovery that resets all active sessions.
- **PROOF:** supabase/postgres#2279: Two production occurrences on supabase/postgres:17.6.1.109 x86_64 hit identical segfault at 0 (error 4, offset ip - base ≈ 0x5013d7) inside .postgres-wrapped when testing `set local role anon` + `perform public.f()` inside `exception when insufficient_privilege`. ([source](https://github.com/supabase/postgres/issues/2279))

### `DB-244` — cross_region_orchestrator_failover (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:tla_dst_chaos`)
- **DON'T:** NEVER span an automated Raft failover quorum across geographic regions when the application tier cannot handle cross-region primary shifts.
- **WHEN:** When placing Raft-based database failover managers like MySQL Orchestrator across multiple data centers and public cloud sites.
- **WHY:** A brief WAN or optical link interruption isolating one site allows the remaining two sites to form a majority quorum and promote new primaries in another region; when the link recovers, applications immediately route writes to the remote primaries and break.
- **PROOF:** Sigmoid Vedanta Technologies (ARC-402-M2-Lesson-04) citing GitHub's October 21, 2018 outage: a 43-second optical cut isolated the main East DC, allowing US West Coast and East public cloud Orchestrator nodes to form a 2-of-3 quorum, fail over MySQL primaries to West Coast, and disrupt write traffic on reconnect. ([source](https://www.youtube.com/watch?v=24SWdeRHHf0))

### `DB-245` — couchbase_durability_none_linearizability (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:tla_dst_chaos`)
- **DON'T:** DO NOT rely on Couchbase's none durability level (the pre-6.5.0 default for KV operations) when workloads require real-time linearizability.
- **WHEN:** When configuring durability levels or migrating legacy Couchbase key-value workloads that assume strong real-time consistency.
- **WHY:** The none durability level trades real-time guarantees for high availability, scalability, and low latency, providing only sequential consistency; under concurrency or faults, operations are not bound to real-time ordering across clients.
- **PROOF:** Couchbase engineering (Richard Dimelo and Assad, CBConnect21) explaining that prior to Couchbase Server 6.5.0 all KV operations used the none durability level, which provides sequential consistency rather than linearizability. ([source](https://www.youtube.com/watch?v=QZsM7M9hIhY))

### `DB-248` — jepsen_checker_rval_realtime_mismatch (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:tla_dst_chaos`)
- **DON'T:** DO NOT verify a consistency history without enforcing both real-time ordering and single-threaded datatype laws (Rval) via checkers like Knossos or Elle.
- **WHEN:** When analyzing recorded concurrent read, write, compare-and-swap (CAS), or transactional histories in Jepsen tests.
- **WHY:** Using a weaker sequential checker or omitting Rval datatype validation lets illegal state transitions—such as a CAS(2, 4) succeeding on value 5—or backward-in-time linearization points pass verification as seemingly valid histories.
- **PROOF:** Couchbase engineering (Assad, CBConnect21) contrasting Knossos (linearizability: Single Order + Real-Time + Rval) and Elle (transactional consistency) against the per-register seq checker, illustrating how David's CAS(2, 4) after reading 5 violates Rval. ([source](https://www.youtube.com/watch?v=QZsM7M9hIhY))

### `DB-251` — mongodb_write_durability (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:tla_dst_chaos`)
- **DON'T:** DO NOT rely on MongoDB's default write concern (`w: 1`) for any data that must survive a primary failover.
- **WHEN:** Writing to a MongoDB replica set or sharded cluster where primary stepdowns or network partitions can occur.
- **WHY:** With the default single-node acknowledgement (`w: 1`), MongoDB acknowledges writes to clients before replicating them to secondaries; if the primary steps down or is partitioned before replication completes, those acknowledged writes are rolled back and permanently lost.
- **PROOF:** Jepsen analysis of MongoDB 4.2.6 (and 3.6.4) by Kyle Kingsbury, citing MongoDB's rollback documentation and test runs showing committed updates lost under any write concern weaker than `majority`. ([source](https://jepsen.io/analyses/mongodb-4.2.6))

### `DB-254` — mongodb_linearizability (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:tla_dst_chaos`)
- **DON'T:** DO NOT expect single-document linearizability in a sharded MongoDB cluster unless both `readConcern: "linearizable"` and `writeConcern: "majority"` are enabled.
- **WHEN:** Executing single-document reads, writes, and compare-and-set operations against sharded MongoDB collections across failovers or partitions.
- **WHY:** Any write concern weaker than `majority` allows acknowledged writes to be rolled back on primary stepdown, while any read concern weaker than `linearizable` permits stale reads from partitioned or lagging primaries, breaking linearizability.
- **PROOF:** Jepsen analysis of MongoDB 4.2.6 (Section 2 & 4.1, summarizing sharded collection tests from 3.6.4) by Kyle Kingsbury. ([source](https://jepsen.io/analyses/mongodb-4.2.6))

### `DB-258` — mongodb_transaction_retries (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:tla_dst_chaos`)
- **DON'T:** DO NOT run MongoDB 4.2.6 in production expecting snapshot isolation—even with `readConcern: "snapshot"` and `writeConcern: "majority"`—without patching to 4.2.8+.
- **WHEN:** Deploying sharded MongoDB 4.2.6 clusters with multi-document transactions configured at the strongest read (`snapshot`) and write (`majority`) concern levels.
- **WHY:** A bug in MongoDB 4.2.6's transaction retry mechanism violated snapshot isolation even under `readConcern: "snapshot"` and `writeConcern: "majority"`, causing read skew, cyclic information flow, duplicate writes, and internal consistency failures.
- **PROOF:** Jepsen analysis of MongoDB 4.2.6 (Summary and 2020-05-26 update) by Kyle Kingsbury, observing read skew, cyclic information flow, duplicate writes, and internal consistency violations traced by MongoDB to a transaction retry bug patched in 4.2.8. ([source](https://jepsen.io/analyses/mongodb-4.2.6))

### `DB-259` — snapshot_isolation_anomalies (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:sql_db_repro`)
- **DON'T:** NEVER equate Snapshot Isolation ("full ACID" transactions) with serializability or assume it prevents write skew across disjoint records.
- **WHEN:** Enforcing cross-document or multi-row application invariants in databases whose strongest transactional model is Snapshot Isolation (such as MongoDB or PostgreSQL `REPEATABLE READ`).
- **WHY:** Under Snapshot Isolation, concurrent transactions with non-intersecting write sets can commit without observing each other's modifications (write skew), and read-only transactions can observe nonserializable state, breaking application integrity constraints even without faults.
- **PROOF:** Jepsen analysis of MongoDB 4.2.6 (Section 2.1 & 4.2) by Kyle Kingsbury, citing Berenson et al. (1995) on application integrity violations via write skew and Fekete, O'Neil, & O'Neil (2004) on nonserializable read-only transactions under snapshot isolation. ([source](https://jepsen.io/analyses/mongodb-4.2.6))

### `DB-260` — postgresql_isolation_levels (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:sql_db_repro`)
- **DON'T:** DO NOT rely on PostgreSQL's `REPEATABLE READ` isolation level to prevent anti-dependency cycles (`G2-item`) or write skew anomalies.
- **WHEN:** Running concurrent PostgreSQL transactions at `REPEATABLE READ` that read one row/key and write another with disjoint write sets.
- **WHY:** PostgreSQL implements `REPEATABLE READ` as Snapshot Isolation rather than true serializability or formal Adya repeatable read; while it stops dirty/aborted/stale reads, transactions with disjoint write sets generate frequent `G2-item` anti-dependency cycles (`rw` + `wr` + `rw`).
- **PROOF:** Jepsen analysis of PostgreSQL 12.3 (Section 3.1) by Kyle Kingsbury using Elle, measuring roughly 140 `G2-item` anti-dependency cycles per minute under PostgreSQL `REPEATABLE READ`. ([source](https://jepsen.io/analyses/postgresql-12.3))

### `DB-261` — postgresql_ssi_conflict_detection (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:sql_db_repro`)
- **DON'T:** NEVER trust PostgreSQL `SERIALIZABLE` on unpatched versions 9.5.22, 10.13, 11.8, 12.3, or 13 when transactions insert and concurrently update rows.
- **WHEN:** Running `SERIALIZABLE` workloads on unpatched PostgreSQL (pre-August 13, 2020 minor release) involving three concurrent transactions where at least one newly inserted row is involved in a read-write conflict.
- **WHY:** PostgreSQL's SSI conflict detection could attribute both the original and updated tuple versions to the updating transaction's XID instead of the creator XID, missing the dangerous `rw` structure and allowing non-serializable `G2-item` cycles (Simple Write Skew and Batch Processing) to commit.
- **PROOF:** Jepsen analysis of PostgreSQL 12.3 (Section 3.2) by Kyle Kingsbury and root-cause patch by Peter Geoghegan, showing a 9-year-old SSI XID conflict-tracking bug reproducing `G2-item` cycles under normal operation without crashes across PostgreSQL 9.5.22–13. ([source](https://jepsen.io/analyses/postgresql-12.3))

### `DB-264` — raft_linearizable_reads (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:tla_dst_chaos`)
- **DON'T:** NEVER serve Raft leader read requests locally without threading them through consensus or verifying leadership via a quorum check.
- **WHEN:** Implementing or configuring read paths on a Raft-backed key-value store like etcd where linearizable reads are required.
- **WHY:** An isolated or deposed leader that has not yet detected a newer leader election will answer reads from stale local state, returning values from the past and silently violating linearizability.
- **PROOF:** Kyle Kingsbury (Jepsen) analysis of etcd 3.4.3 (referencing etcd 0.4.1), where local leader reads without consensus checks caused stale reads by default until quorum reads and linearizable-by-default v3 API behavior were added. ([source](https://jepsen.io/analyses/etcd-3.4.3))

### `DB-265` — distributed_locking_fencing (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:tla_dst_chaos`)
- **DON'T:** DO NOT use etcd distributed locks alone to guard external or uncoupled state without a fencing token or storage-level transaction check.
- **WHEN:** Coordinating concurrent read-modify-write updates across multiple processes when the target resource is not atomically coupled to the etcd lock key.
- **WHY:** Asynchronous systems must expire lock leases for liveness; a paused or slow client loses its lease while still running, letting a second client acquire the lock or causing delayed in-flight messages to overwrite newer writes—losing ~18% of acknowledged updates in Jepsen tests.
- **PROOF:** Kyle Kingsbury (Jepsen) analysis of etcd 3.4.3 ('Locks Aren't Real'), where 5 concurrent processes using 2-second etcd lease TTLs with process pauses every 5 seconds lost ~18% of acknowledged updates to an in-memory set. ([source](https://jepsen.io/analyses/etcd-3.4.3))

### `DB-266` — lease_based_lock_implementation (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:tla_dst_chaos`)
- **DON'T:** NEVER grant lock ownership to a waiting client after the previous holder releases without re-checking that the waiter's lease is still valid.
- **WHEN:** Implementing lease-backed distributed lock queues in coordination services like etcd where clients block waiting for an existing lock to be released.
- **WHY:** If the waiting client's lease expires while it is blocked waiting for release, failing to re-verify lease validity upon release notifies the client that it holds the lock even though its lease is dead, allowing another client to acquire the same lock simultaneously.
- **PROOF:** Kyle Kingsbury (Jepsen) analysis of etcd 3.4.3, documenting an internal etcd server bug where a client that lost its lease while waiting for lock release was still told it held the lock. ([source](https://jepsen.io/analyses/etcd-3.4.3))

### `DB-267` — etcd_lease_ttl_tuning (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:tla_dst_chaos`)
- **DON'T:** DO NOT rely on 1-, 2-, or 3-second lease TTLs for etcd locks to maintain mutual exclusion even in healthy clusters.
- **WHEN:** Configuring lease lifetimes for etcd distributed mutexes across concurrent clients in production clusters, even without network partitions or crashes.
- **WHY:** With 1-, 2-, or 3-second TTLs, normal client heartbeat/keepalive timing variance causes leases to expire prematurely while clients continue executing, reliably producing concurrent lock ownership and mutex violations within minutes even in fault-free clusters.
- **PROOF:** Kyle Kingsbury (Jepsen) analysis of etcd 3.4.3, demonstrating that 1-, 2-, and 3-second lease TTLs consistently failed to provide mutual exclusion after only a few minutes of testing even in healthy clusters. ([source](https://jepsen.io/analyses/etcd-3.4.3))

### `DB-271` — redis_async_replication_durability (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:tla_dst_chaos`)
- **DON'T:** NEVER treat Redis Sentinel, Redis Cluster, or Redis WAIT as strongly consistent or safe against losing acknowledged writes during partitions.
- **WHEN:** Deploying Redis as a system of record where acknowledged client writes must survive network partitions or automatic primary failovers.
- **WHY:** Sentinel and Redis Cluster replicate asynchronously and resolve split-brains via last-failover-wins, overwriting old primary state and discarding acknowledged writes (especially from clients in minority partitions), while WAIT does not provide overall strong consistency.
- **PROOF:** Kyle Kingsbury (Jepsen) analysis of Redis-Raft 1b3fbf6 ('Existing Replication Mechanisms'), documenting acknowledged write loss in Sentinel and Cluster and citing Redis-Raft docs that WAIT does not make the system strongly consistent. ([source](https://jepsen.io/analyses/redis-raft-1b3fbf6))

### `DB-272` — redis_enterprise_acid_limits (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:tla_dst_chaos`)
- **DON'T:** DO NOT rely on Redis Enterprise's 'full ACID' claim while replication is enabled, per-write fsync is disabled, or transaction rollback is needed.
- **WHEN:** Evaluating Redis Enterprise with MULTI/EXEC/WAIT/WATCH for transactional workloads requiring strict durability and failure atomicity.
- **WHY:** Redis Labs clarified that ACID properties only hold when replication is disabled and the write-ahead log is set to fsync on every write, and there is no rollback mechanism when transactions fail—leaving replicated or un-fsynced setups exposed to lost updates.
- **PROOF:** Kyle Kingsbury (Jepsen) analysis of Redis-Raft 1b3fbf6 (Section 1.1), reporting Redis Labs' undocumented limitations on Redis Enterprise's 'full ACID' claim. ([source](https://jepsen.io/analyses/redis-raft-1b3fbf6))

### `DB-273` — raft_command_interception (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:tla_dst_chaos`)
- **DON'T:** NEVER unwrap and apply committed Raft commands back through the same command interception path without an explicit re-entrancy guard.
- **WHEN:** Implementing a consensus wrapper layer (such as Redis-Raft) that intercepts client commands, wraps them as Raft log entries, and unwraps them to apply locally.
- **WHY:** Without a re-entrancy check, an unwrapped committed command is re-intercepted as a new client command—causing infinite Raft log replication loops in follower-proxy mode, or causing non-proxy followers to reject committed log entries so newly elected leaders come online empty and lose all committed data on any failover.
- **PROOF:** Kyle Kingsbury (Jepsen) analysis of Redis-Raft 1b3fbf6 (Issues #13 and #14), where missing re-entrancy checks caused infinite log-ballooning loops under follower-proxy=yes and total data loss on any failover without follower proxies. ([source](https://jepsen.io/analyses/redis-raft-1b3fbf6))

### `DB-276` — raft_follower_proxy_scheduling (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:tla_dst_chaos`)
- **DON'T:** NEVER let unbounded follower-proxied client commands share an un-timed blocking path with Raft protocol messages alongside aggressive election timeouts.
- **WHEN:** Running a Raft-replicated server with follower-to-leader request proxying enabled under normal production latency jitter.
- **WHY:** After a leadership change, proxied commands cause head-of-line blocking that stalls internal Raft messages indefinitely while aggressive timeouts trigger frequent spurious elections, causing healthy sub-millisecond clusters to return NOLEADER or hang new connections for hundreds of seconds.
- **PROOF:** Kyle Kingsbury (Jepsen) analysis of Redis-Raft 1b3fbf6 (Issue #21), where healthy clusters under sub-millisecond latencies returned spurious NOLEADER for hundreds of seconds until proxy command timeouts and relaxed election timeouts were added. ([source](https://jepsen.io/analyses/redis-raft-1b3fbf6))

### `DB-281` — hybrid_logical_clock_synchronization (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:tla_dst_chaos`)
- **DON'T:** NEVER allow inter-node clock skew to exceed CockroachDB's 250 ms clock-offset threshold in production clusters.
- **WHEN:** When operating a hybrid-logical-clock distributed SQL cluster on commodity hardware with semi-synchronized wall clocks.
- **WHY:** When clock offset exceeds the 250 ms threshold, nodes suffer stale reads and transactional consistency anomalies before the internal clock synchronization estimator detects the drift and shuts affected nodes down.
- **PROOF:** Kyle Kingsbury (Jepsen) analysis of CockroachDB beta-20160829, Sections 2 & 2.1 ("Register" test showing linearizability violations and stale reads above the 250 ms threshold). ([source](https://jepsen.io/analyses/cockroachdb-beta-20160829))

### `DB-282` — distributed_sql_timestamp_layering (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:tla_dst_chaos`)
- **DON'T:** DO NOT generate SQL-layer transaction timestamps independently of the underlying transactional KV layer's HLC timestamps.
- **WHEN:** When implementing or layering a distributed SQL query engine over a Raft-backed key-value transaction protocol.
- **WHY:** Decoupling SQL transaction timestamps from underlying KV timestamps breaks causal timestamp ordering across reads and writes, producing consistency anomalies until SQL timestamps are derived directly from KV timestamps.
- **PROOF:** Kyle Kingsbury (Jepsen) analysis of CockroachDB beta-20160829, Section 2 ("Tests"), noting Cockroach Labs' own Jepsen finding on SQL vs. KV timestamp derivation. ([source](https://jepsen.io/analyses/cockroachdb-beta-20160829))

### `DB-283` — hybrid_logical_clock_synchronization (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:tla_dst_chaos`)
- **DON'T:** DO NOT rely on a passive or insufficiently aggressive clock-offset detection algorithm to guard HLC transaction safety.
- **WHEN:** When running distributed transactions whose isolation and single-key linearizability depend on bounded wall-clock drift across nodes.
- **WHY:** If nodes fail to detect and halt rapidly once clock skew approaches unsafe bounds, they continue serving leader-leased reads and committing transactions with invalid timestamps, permitting stale reads and serializability violations.
- **PROOF:** Kyle Kingsbury (Jepsen) analysis of CockroachDB beta-20160829, Section 2 ("Tests"), reporting that Cockroach Labs' initial clock-offset detector was insufficiently aggressive. ([source](https://jepsen.io/analyses/cockroachdb-beta-20160829))

### `DB-285` — distributed_systems_verification (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:sql_db_repro`)
- **DON'T:** NEVER treat passing bank, sequential, or single-pattern G2 anti-dependency tests as proof of general serializability.
- **WHEN:** When validating a distributed database's transactional isolation guarantees using targeted Jepsen test suites.
- **WHY:** CockroachDB beta-20160829 passed register, bank, sequential, and predicate-G2 anti-dependency tests while still failing the closely related monotonic workload with double-applied transactions and a serializability violation.
- **PROOF:** Kyle Kingsbury (Jepsen) analysis of CockroachDB beta-20160829, Sections 2, 2.3, and 2.4 (register, bank, sequential, and predicate G2 passed while monotonic exposed double-apply and serializability bugs). ([source](https://jepsen.io/analyses/cockroachdb-beta-20160829))

### `DB-288` — sql_isolation_semantics (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:sql_db_repro`)
- **DON'T:** DO NOT assume "REPEATABLE READ" in MySQL or TiDB prevents all phantoms or provides identical isolation semantics across both engines.
- **WHEN:** When migrating MySQL workloads to TiDB or relying on documentation equating Repeatable Read with phantom-free Snapshot Isolation.
- **WHY:** MySQL's Repeatable Read is actually Monotonic Atomic View (allowing lost updates, read skew, and predicate-many-preceders), while TiDB's Snapshot Isolation only blocks ANSI anomaly A3 phantoms and still allows preventative P3 phantoms.
- **PROOF:** Kyle Kingsbury (Jepsen) analysis of TiDB 2.1.7, Section 1.1 ("Consistency"), citing Berenson et al. and PingCAP engineers confirming TiDB allows some phantoms. ([source](https://jepsen.io/analyses/tidb-2.1.7))

### `DB-290` — distributed_sql_startup_sequencing (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:tla_dst_chaos`)
- **DON'T:** NEVER restart TiDB, TiKV, and Placement Driver (PD) processes simultaneously or out of dependency order, nor let init supervisors tight-loop restart TiKV.
- **WHEN:** When bootstrapping a fresh TiDB cluster or recovering nodes after an outage or network partition.
- **WHY:** Unlike running TiKV nodes that retry PD indefinitely, newly started TiKV nodes only retry PD a finite number of times before crashing—and TiDB crashes if TiKV regions or binlog pumps aren't registered—causing init systems to mark services broken and leaving clusters unusable.
- **PROOF:** Kyle Kingsbury (Jepsen) analysis of TiDB 2.1.7, Section 3.1 ("Crashes on Startup", issues #4500, #10495, #10240, and won't-fix #10470). ([source](https://jepsen.io/analyses/tidb-2.1.7))

### `DB-292` — distributed_storage_replication_bootstrap (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:tla_dst_chaos`)
- **DON'T:** DO NOT assume data acknowledged immediately after spinning up a fresh TiDB cluster is stored at the configured multi-node replication factor.
- **WHEN:** When writing data to a newly initialized TiDB cluster (including 3.0.0-rc.2) before Placement Driver finishes expanding replicas.
- **WHY:** By design, TiDB initializes the starting region (and regions split from it) with only a single replica regardless of target replica configuration, so early acknowledged writes exist on only one node and are vulnerable to single-node loss until PD expands them.
- **PROOF:** Kyle Kingsbury (Jepsen) analysis of TiDB 2.1.7, Section 3.3 ("Under-Replicated Regions") and Summary ("reduced durability & fault tolerance in fresh clusters"). ([source](https://jepsen.io/analyses/tidb-2.1.7))

### `DB-295` — transactional_cycle_detection (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:python_math_sim`)
- **DON'T:** DO NOT run concurrency-exponential O(n!) serializability checkers on long fault-injection histories that retain crashed or timed-out invocations.
- **WHEN:** When checking transactional histories where crashed or timed-out operations remain open indefinitely and overlap with all subsequent client requests.
- **WHY:** Open crashed invocations stay concurrent with every later operation, stacking up unbounded combinations so O(n!) search explodes or stalls, whereas append-list cycle analysis (Elle) runs in O(n) linear time independent of concurrency.
- **PROOF:** Kyle Kingsbury (aphyr) in GOTO Conferences 'Jepsen 13 • YOW! 2020' contrasts O(n!) general serializability search—which stacks up combinations whenever processes crash and leave invocations lasting forever—with Elle's linear-time analysis that does not depend on concurrency. ([source](https://www.youtube.com/watch?v=_TD31etxb_w))

### `DB-297` — transactional_cycle_detection (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:python_math_sim`)
- **DON'T:** DO NOT append non-unique or reused values to test lists when using append-list workloads to reconstruct database version order.
- **WHEN:** When generating list-append operations in Elle-style consistency tests that infer transaction dependencies directly from observed list elements.
- **WHY:** Version-order recovery from a single read relies on each element mapping uniquely to the single append operation that placed it at the end of the list; duplicate elements break that bijection and make dependency attribution ambiguous.
- **PROOF:** Kyle Kingsbury (aphyr) in GOTO Conferences 'Jepsen 13 • YOW! 2020' specifies that Elle defines objects as lists modifiable only by appending a unique number to the end, because uniqueness plus tail-append allows exact backward reconstruction of which transaction produced each version. ([source](https://www.youtube.com/watch?v=_TD31etxb_w))

### `DB-299` — distributed_database_guarantees (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:tla_dst_chaos`)
- **DON'T:** DO NOT assume distributed databases, queues, or coordination services preserve foreign-key referential integrity or monotonic read-your-writes visibility.
- **WHEN:** When building applications atop distributed storage, queues, or discovery/coordination primitives under concurrent access and network failures.
- **WHY:** Under common production faults, distributed systems fall into split-brain where nodes believe conflicting truths, break foreign-key constraints so referenced keys fail lookups, and exhibit transient anomalies where a written value cannot be read back until it later reappears.
- **PROOF:** Kyle Kingsbury (aphyr) in GOTO Conferences 'Jepsen 13 • YOW! 2020' cites real distributed database, queue, and discovery-service failures observed over seven years of Jepsen testing: split-brain divergence, broken foreign-key lookups, and writes that vanish on immediate read before later showing up. ([source](https://www.youtube.com/watch?v=_TD31etxb_w))

### `DB-301` — database_anomaly_auditing (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:sql_db_repro`)
- **DON'T:** DO NOT limit database correctness audits to textbook SQL anomalies while neglecting garbage reads, duplicate writes, non-total version orders, and intra-transaction causality checks.
- **WHEN:** When inspecting transactional histories or designing test oracles for real-world SQL and distributed databases.
- **WHY:** Real storage engines exhibit severe corruption modes absent from typical formalisms—including reading fabricated values nobody ever wrote, materializing a single write five or six times, diverging version histories with no total order, and transactions violating their own thread of causality.
- **PROOF:** Kyle Kingsbury (aphyr) in GOTO Conferences 'Jepsen 13 • YOW! 2020' details real anomalies caught by Elle outside standard formalisms: garbage reads, non-total version-order inconsistencies, single-transaction internal causality violations, and single writes showing up 5–6 times. ([source](https://www.youtube.com/watch?v=_TD31etxb_w))

### `DB-302` — single_node_sql_isolation (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:sql_db_repro`)
- **DON'T:** DO NOT skip isolation-level verification on a single-node SQL database on the assumption that concurrency anomalies require multi-node distribution.
- **WHEN:** When qualifying a single-node relational database installation (such as PostgreSQL) for strong transactional isolation under concurrent client workloads.
- **WHY:** Transaction-manager and lock/conflict-tracking bugs inside a single-node engine produce full anti-dependency cycles (G2-item) even on the simplest single-process installation with zero network partitioning.
- **PROOF:** Kyle Kingsbury (aphyr) in GOTO Conferences 'Jepsen 13 • YOW! 2020' ran Elle against the simplest possible single-node PostgreSQL 12.3 installation and still uncovered G2-item serializability violations. ([source](https://www.youtube.com/watch?v=_TD31etxb_w))

### `DB-304` — postgresql_isolation_levels (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:sql_db_repro`)
- **DON'T:** DO NOT rely on PostgreSQL REPEATABLE READ to prevent G2-item anti-dependency cycles (write skew) across concurrent transactions.
- **WHEN:** When enforcing multi-row or cross-object invariants in PostgreSQL using REPEATABLE READ isolation.
- **WHY:** PostgreSQL implements REPEATABLE READ as Snapshot Isolation; concurrent transactions can each read state predating the other's appends and commit a cycle of two rw anti-dependency edges (G2-item), violating Adya-Liskov repeatable read and breaking cross-key invariants.
- **PROOF:** Kyle Kingsbury (aphyr) in GOTO Conferences 'Jepsen 13 • YOW! 2020' demonstrates an Elle trace on PostgreSQL 12.3 REPEATABLE READ where one transaction reads y=[1,2] and appends x=8 while a concurrent transaction reads x=[4,5] and appends y=4,5, forming an illegal G2-item cycle. ([source](https://www.youtube.com/watch?v=_TD31etxb_w))

### `DB-313` — cluster_failover_convergence (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:tla_dst_chaos`)
- **DON'T:** NEVER assume centralized configuration stores (ZooKeeper or etcd) or floating-IP failovers provide an atomic configuration switchover without transient request failures.
- **WHEN:** Designing failover switching logic and client error handling using ZooKeeper, etcd, or floating IPs for database routing.
- **WHY:** Message propagation through ZooKeeper or etcd takes finite time, and floating-IP shifts still fail in-flight or early requests until network routing tables converge; treating either switch as atomic leaves clients unprepared for transient connection failures during failover.
- **PROOF:** HN practitioner majidazimi in the GoCardless PostgreSQL HA post-mortem thread on Hacker News, explaining that ZooKeeper/etcd propagation takes time and floating-IP routing table convergence still drops a couple of requests. ([source](https://news.ycombinator.com/item?id=15861952))

### `DB-322` — order_revealing_encryption (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:crypto_poc_script`)
- **DON'T:** DO NOT evaluate ORE leakage per column in isolation when multiple ordered columns coexist in the same table.
- **WHEN:** Encrypting correlated multi-attribute records (such as ZIP codes, ages, and salaries) with separate ORE keys per column.
- **WHY:** Cross-column correlations and non-uniform distributions collapse per-column ambiguity, leaking vastly more than single-column bounds predict.
- **PROOF:** Durak, DuBuisson, and Cash (ACM CCS 2016, "What Else is Revealed by Order-Revealing Encryption?") proved multi-column joint attacks break independent ORE columns. ([source](https://www.microsoft.com/en-us/research/publication/what-else-is-revealed-by-order-revealing-encryption/))

### `DB-323` — searchable_symmetric_encryption (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:crypto_poc_script`)
- **DON'T:** NEVER emit deterministic static search tokens across repeated client queries in encrypted cloud search indexes.
- **WHEN:** Implementing sublinear SSE schemes where repeated searches for identical keywords produce identical server-visible tokens.
- **WHY:** Search-pattern equality links repeated queries into frequency-ranked clusters, enabling passive servers to correlate query bursts with auxiliary priors.
- **PROOF:** Cash et al. (CCS 2015) and USENIX SSE leakage analyses show static search-pattern equality amplifies access and volume leakage-abuse attacks. ([source](https://www.usenix.org/system/files/usenixsecurity24-le.pdf))

### `DB-324` — e2ee_cloud_storage (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:crypto_poc_script`)
- **DON'T:** DO NOT leave file sizes, timestamps, or directory tree identifiers unauthenticated in E2EE cloud storage schemas.
- **WHEN:** Designing incremental cloud sync protocols that encrypt file contents locally while storing directory metadata on the server.
- **WHY:** Unauthenticated metadata enables malicious servers to map directory hierarchies, infer user activity, or swap encrypted nodes across folders.
- **PROOF:** ETH Zurich cloud storage ecosystem audits (brokencloudstorage.info) and ePrint 2024/546 showed unauthenticated metadata breaks tree integrity and confidentiality. ([source](https://brokencloudstorage.info/))

### `DB-326` — page_cache_error_reporting (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:tla_dst_chaos`)
- **DON'T:** NEVER retry fsync() after an EIO failure or assume a second fsync() returning 0 means the previously dirty pages reached disk.
- **WHEN:** When implementing checkpointing, WAL truncation, or writeback retry loops over buffered I/O on Linux filesystems (ext4, XFS).
- **WHY:** Pre-4.13 Linux kernels cleared the AS_EIO error flag once reported and evicted or marked failed dirty pages clean; a retried fsync() sees neither dirty pages nor an error flag and returns 0, causing databases to truncate WAL logs over lost writes.
- **PROOF:** PostgreSQL "fsyncgate" (Craig Ringer, pgsql-hackers March 2018; LWN "PostgreSQL's fsync() surprise", April 2018): patched PostgreSQL 9.4-11 to immediately PANIC on any fsync() error rather than retrying checkpoints. ([source](https://lwn.net/Articles/752093/))

### `DB-331` — torn_page_writes (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:tla_dst_chaos`)
- **DON'T:** DO NOT disable full-page WAL logging (e.g., PostgreSQL full_page_writes) or assume O_DIRECT prevents torn database pages on standard storage.
- **WHEN:** When tuning WAL write amplification on databases using 8 KB or 16 KB pages over 4 KB filesystems or 512 B/4 KB block devices.
- **WHY:** O_DIRECT bypasses the page cache but does not make multi-sector writes atomic; a crash mid-write leaves a half-old, half-new torn page on disk, causing logical WAL redo deltas to fail or silently corrupt the block.
- **PROOF:** PostgreSQL WAL & Torn Page documentation (postgresql.org): mandates full_page_writes=on to log complete 8 KB page images on first post-checkpoint modification because 4 KB OS pages and 512 B disk sectors fracture mid-write. ([source](https://wiki.postgresql.org/wiki/Full_page_writes))

### `DB-334` — raid56_parity_write_hole (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:tla_dst_chaos`)
- **DON'T:** NEVER run in-place parity RAID-5/6 (including Btrfs RAID5/6) in production without an atomic write-intent journal, NVRAM, or full-stripe CoW allocation.
- **WHEN:** When architecting multi-disk parity storage arrays expected to remain crash-consistent across unexpected power cuts.
- **WHY:** Power failure mid-stripe leaves new data paired with stale parity (or vice versa); the silent mismatch destroys unrelated clean files sharing that stripe during later parity reconstruction, and even end-to-end filesystem checksums cannot determine which copy is valid.
- **PROOF:** Btrfs official documentation (btrfsman(5)): explicitly warns against production use of Btrfs RAID 5/6 because in-place parity updates lack a write journal, preventing checksums from resolving torn-stripe corruption after power loss. ([source](https://btrfs.readthedocs.io/en/latest/btrfs-man5.html))

### `DB-335` — distributed_lease_fencing_tokens (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:tla_dst_chaos`)
- **DON'T:** NEVER use TTL-based distributed locks (including Redlock) for correctness unless the storage target enforces monotonic fencing tokens on every write.
- **WHEN:** When guarding exclusive writes to shared databases, object stores, or leader state via lease-based lock managers.
- **WHY:** A client suffering a GC pause or VM stall after acquiring a lock wakes up unaware its TTL expired and another client acquired the lock; unless storage rejects its stale epoch/token, the zombie client overwrites the newer holder's mutations.
- **PROOF:** Martin Kleppmann, "How to do distributed locking" (martin.kleppmann.com, 2016): showed Redlock violates mutual exclusion under unbounded GC pauses and clock jumps because it relies on timing assumptions and cannot pass storage-checked fencing tokens. ([source](https://martin.kleppmann.com/2016/02/08/how-to-do-distributed-locking.html))

### `DB-337` — clock_skew_leader_leases (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:tla_dst_chaos`)
- **DON'T:** NEVER serve linearizable reads from a Raft/Paxos leader lease without hardware-bounded clock drift or automatic self-termination below the lease margin.
- **WHEN:** When optimizing Raft/Paxos linearizable reads to bypass quorum heartbeats via monotonic or hybrid-logical clock leader leases.
- **WHY:** If a node's physical or monotonic clock runs slower or jumps relative to peers beyond the assumed lease uncertainty margin, a deposed leader believes its lease is still valid and serves stale reads after a new leader has already committed writes.
- **PROOF:** Jepsen analysis of YugaByte DB 1.3.1 (jepsen.io): skewing clocks beyond YugaByteDB's 50 ms CLOCK_MONOTONIC_RAW leader-lease bound broke single-key linearizability on YSQL counters, returning stale values. ([source](https://jepsen.io/analyses/yugabyte-db-1.3.1.pdf))

### `DB-338` — telemetry_write_amplification (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:sql_db_repro`)
- **DON'T:** NEVER stream high-frequency agent debug telemetry into a local SQLite WAL database paired with continuous row-retention pruning.
- **WHEN:** Building local telemetry, feedback logging, or session-trace persistence for long-running coding agents on consumer or developer SSDs.
- **WHY:** Continuous insert-and-prune churn creates extreme row-ID turnover (~10,000x ratio between allocated IDs and retained rows), forcing relentless WAL checkpoints, B-tree page rewrites, and filesystem write amplification that hit ~37 TB in 21 days (~640 TB/year) and rapidly exhausts SSD TBW endurance.
- **PROOF:** OpenAI Codex Issue #28224 documented ~/.codex/logs_2.sqlite writing 37 TB in 21 days (~640 TB/year) with 5,543,677,486 allocated AUTOINCREMENT IDs for only 506,149 retained rows (~1.2 GiB). ([source](https://github.com/openai/codex/issues/28224))

### `DB-341` — query_execution_memory (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:sql_db_repro`)
- **DON'T:** NEVER omit per-request KV byte budgets (TargetBytes) to enable parallel range scans while relying solely on a fixed span-count cap
- **WHEN:** Parallelizing distributed KV index or lookup joins across ranges where batch-size limits normally disable parallel fan-out.
- **WHY:** Span-count limits ignore row width; on tables with multi-megabyte columns, a single parallelized scan capped only by span count can materialize tens or hundreds of gigabytes in KV memory before SQL-layer accounting can halt execution.
- **PROOF:** cockroachdb/cockroach#54680: SQL index/lookup joins omit TargetBytes to unlock dist_sender parallelism and cap requests at 10,000 spans; scanning 10,000 rows with 10 MB blobs pulls 100 GiB into memory and OOMs despite SQL memory accounting. ([source](https://github.com/cockroachdb/cockroach/issues/54680))

### `DB-346` — mvcc_garbage_collection (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:sql_db_repro`)
- **DON'T:** NEVER deprecate or strip MVCC timestamp flag bits without preserving legacy-bit matching in range-key tombstone annihilation during schema GC
- **WHEN:** Using LSM range keys with encoded MVCC timestamp suffixes to mask and asynchronously garbage-collect dropped tables or indexes across versions.
- **WHY:** Range-key unset operations only annihilate prior range-key sets when suffixes match bit-for-bit; removing a legacy timestamp flag bit causes new GC operations to emit mismatched suffixes, leaving dropped-schema range keys orphaned permanently.
- **PROOF:** cockroachdb/cockroach#129592: Dropping a table writes a RANGEKEYSET with a synthetic timestamp suffix (trailing 10e); after synthetic timestamps were removed, schema GC emits a non-synthetic RANGEKEYUNSET (trailing 0d) that never matches suffixes and leaves the rangekey uncollected forever. ([source](https://github.com/cockroachdb/cockroach/issues/129592))

### `DB-348` — auth_state_machine (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:tla_dst_chaos`)
- **DON'T:** NEVER let replicated Raft state-machine application reject or skip committed entries based on local auth-revision checks that can lag the leader
- **WHEN:** Evaluating authentication or authorization preconditions inside the apply loop of a consensus-replicated KV state machine.
- **WHY:** Followers advance raftIndex and raftAppliedIndex alongside the leader while silently dropping mutations whose auth revision mismatches local state, causing silent state-machine divergence and missing keys across quorum nodes.
- **PROOF:** etcd-io/etcd#11651: With auth enabled in etcd3, a follower whose local auth revision lagged behind the leader failed to apply committed KV commands while advancing raftIndex and raftAppliedIndex identically (392), leaving KV revision at 1 vs 11 and losing keys on that member. ([source](https://github.com/etcd-io/etcd/issues/11651))

### `DB-350` — wal_crash_consistency (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:tla_dst_chaos`)
- **DON'T:** NEVER leave truncated or zeroed torn-write WAL tail residue un-fsynced during recovery before writing new log records
- **WHEN:** Opening a write-ahead log in write mode on crash-consistent filesystems (e.g., ext4 data=ordered) where subsequent appends may precede the next sync.
- **WHY:** Without an fsync after truncation and zeroing, a second crash before metadata journal commit restores old extent blocks and loses page-cache zeros; new writes then partially overwrite resurrected torn-write garbage and permanently corrupt the WAL with CRC errors.
- **PROOF:** etcd-io/etcd#22709: WAL.ReadAll calls fileutil.ZeroToEnd (Truncate + Preallocate) without fsync before Save appends; a second power loss before journal commit resurrects old torn-write residue behind the zero record, causing unrepairable CRC mismatches on reopen. ([source](https://github.com/etcd-io/etcd/issues/22709))

### `DB-357` — distributed_locking (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:tla_dst_chaos`)
- **DON'T:** DO NOT assume acquiring a monotonic fencing token makes critical sections safe against non-fenced third-party APIs or storage that ignores token versions.
- **WHEN:** When a locked worker triggers external side effects such as payment APIs, emails, or legacy stores that cannot reject stale tokens.
- **WHY:** A GC pause or packet stall occurring after token acquisition and before or during the external RPC still allows a stale worker to emit a duplicate side effect after a second worker acquires a higher token, because the target endpoint performs no monotonic check.
- **PROOF:** Salvatore Sanfilippo (antirez) in 'Is Redlock safe?' proved that fencing tokens collapse to lease-only safety if the underlying resource cannot enforce token monotonicity, leaving post-acquisition GC pauses vulnerable on non-fenced targets. ([source](https://antirez.com/news/101))

### `DB-358` — distributed_locking (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:tla_dst_chaos`)
- **DON'T:** NEVER use Redis Redlock for correctness-critical mutual exclusion where linearizable ordering or protection against NTP clock jumps is required.
- **WHEN:** When deploying distributed locks across independent Redis nodes rather than a consensus service like ZooKeeper or etcd.
- **WHY:** Redlock depends on bounded clock drift across independent Redis nodes to keep TTLs valid and provides no monotonically increasing counter to serve as a fencing token; an NTP forward step can expire a valid lock early across a quorum.
- **PROOF:** Kleppmann's Redlock analysis shows Redlock violates safety under asynchronous network delays and clock jumps because it relies on synchronous timing assumptions and emits random values rather than monotonic fencing tokens (unlike ZooKeeper zxid). ([source](https://martin.kleppmann.com/2016/02/08/how-to-do-distributed-locking.html))

### `DB-363` — distributed_transactions (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:tla_dst_chaos`)
- **DON'T:** NEVER implement a Saga compensating transaction without a durable idempotency key and deduplication check on the target state.
- **WHEN:** When executing backward compensations (C_k ... C_1) after a downstream step failure in a Garcia-Molina Saga across unreliable networks.
- **WHY:** Because each forward local transaction already committed and released locks without isolation, failed or timed-out compensation RPCs must be retried at-least-once by the orchestrator; a non-idempotent compensation executes twice and corrupts financial or inventory invariants.
- **PROOF:** Garcia-Molina & Salem (1987) Saga model commits local transactions T1..Tn immediately; under at-least-once orchestrator retries or network partitions, non-idempotent backward compensations like refundMoney() double-apply unless guarded by deduplication tables. ([source](https://systemdesignsim.com/system-design/distributed-transactions))

### `DB-364` — filesystem_crash_consistency (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:tla_dst_chaos`)
- **DON'T:** NEVER assume identical block-reordering persistence semantics across ext4, XFS, and btrfs or across mount configurations
- **WHEN:** Designing crash-consistent storage engines, WALs, or atomic update protocols atop Linux filesystems
- **WHY:** Each filesystem and mount option reorders unbarriered block writes differently before crash, causing recovery protocols tested on one filesystem (e.g. ext4) to lose or corrupt data on XFS or btrfs.
- **PROOF:** Pillai et al. (USENIX OSDI '14, ALICE/BOB) proved ext2/ext3/ext4/reiserfs/btrfs/xfs expose divergent crash ordering properties ([source](https://files.usenix.org/s3fs-public/cdn/osdi14-paper-pillai.pdf))

### `DB-365` — fsync_ordering_streams (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:tla_dst_chaos`)
- **DON'T:** DO NOT assume standard Linux filesystems enforce cross-operation or directory ordering without explicit fsync barriers
- **WHEN:** Persisting multi-file updates, renames, or append-then-metadata commits in databases and VCS tools
- **WHY:** Without explicit fsync barriers across related file and directory streams, delayed metadata and block allocation reordering lets renames or metadata commits persist ahead of file data on power loss.
- **PROOF:** Pillai et al. (USENIX FAST '17, CCFS; OSDI '14, ALICE) exposing crash vulnerabilities in LevelDB and Git ([source](https://www.usenix.org/conference/fast17/technical-sessions/presentation/pillai))

### `DB-367` — idempotency_and_retries (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:tla_dst_chaos`)
- **DON'T:** NEVER reuse the same Transfer.id to retry a transfer that failed with a transient error (such as exceeds_credits or debit_account_not_found) after fixing the underlying state.
- **WHEN:** When implementing retry loops or compensating workflows on a deterministic ledger where transient state-dependent rejections must remain replay-invariant.
- **WHY:** TigerBeetle permanently latches transient errors (debit_account_not_found, credit_account_not_found, pending_transfer_not_found, exceeds_credits, exceeds_debits, debit_account_already_closed, credit_account_already_closed) to the submitted Transfer.id so replays cannot flip from failure to success when balances or accounts change later. Retrying with the original ID always returns id_already_failed even after the issue is resolved; reuse an ID only for unacknowledged crash/network retries (expecting created or exists), and mint a new Transfer.id after fixing state.
- **PROOF:** docs/reference/requests/create_transfers.md (sections "id_already_failed" and "exists") ([source](https://github.com/tigerbeetle/tigerbeetle/blob/main/docs/reference/requests/create_transfers.md))

### `DB-372` — historical_data_import_and_time (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:tla_dst_chaos`)
- **DON'T:** NEVER submit flags.imported historical backfills to a live cluster with active traffic or expiring pending timeouts without halting clock-advancing writes and linking the batch.
- **WHEN:** When importing historical accounts or transfers with user-defined timestamps into a TigerBeetle cluster.
- **WHY:** Imported timestamps must be past dates relative to the cluster clock, globally unique across all object types (even an Account and a Transfer cannot share a timestamp), and strictly greater by >= 1 ns than the last committed or automatically expired transfer timestamp. Normal traffic or automatic pending-transfer timeout expirations advance the cluster's high-water timestamp to wall-clock time, permanently locking out older historical timestamps; furthermore, a partial failure in an unlinked import batch advances the high-water timestamp for its committed prefix unless the whole batch is chained with flags.linked.
- **PROOF:** docs/reference/transfer.md (section "flags.imported") and docs/reference/account.md (section "flags.imported") ([source](https://github.com/tigerbeetle/tigerbeetle/blob/main/docs/reference/transfer.md))

### `DB-377` — clickhouse_object_storage_replication (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:tla_dst_chaos`)
- **DON'T:** NEVER enable ClickHouse Zero Copy Replication in production on object-storage-backed replicated tables
- **WHEN:** Deploying replicated ClickHouse clusters using S3 disks for high-volume log or analytics storage
- **WHY:** Engineers assume database replication isolates single-node metadata corruption or bugs; with zero-copy replication, replicas share underlying S3 object references, so a refcounting bug on one replica permanently purges data for every replica.
- **PROOF:** PostHog Logs Data Loss (2026-02-20): an index materialization mutation triggered a ClickHouse zero-copy replication refcount bug on one replica, which deleted shared S3 data parts across all replicas for data older than 3 days. ([source](https://github.com/PostHog/post-mortems/blob/main/2026-02-20-posthog-us-logs-data-loss.md))

### `DB-382` — query_optimizer_and_object_storage (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:sql_db_repro`)
- **DON'T:** DO NOT run QUALIFY ROW_NUMBER() = 1 directly over wide remote S3 Parquet datasets without verifying the plan avoids a double scan.
- **WHEN:** Deduplicating wide hive-partitioned Parquet tables on S3 or object storage using top-N window QUALIFY predicates.
- **WHY:** Optimizers can rewrite `ROW_NUMBER() = 1` into `arg_max` + `HASH_GROUP_BY` + `SEMI JOIN`, scanning remote files twice; the second full-column scan loses range-request coalescing and fires separate HTTP GET requests per column chunk per row group, exploding request counts by ~50x.
- **PROOF:** https://github.com/duckdb/duckdb/issues/21348 — In DuckDB v1.5.0, `QUALIFY ROW_NUMBER() OVER (...) = 1` over ~90-column S3 Parquet files jumped from 81 GETs (11.6s) in v1.4.4 to 4,214 GETs (31.5s) via an arg_max + SEMI JOIN rewrite; a MATERIALIZED CTE + `s3_allow_recursive_globbing=false` restored 82 GETs / 11.5s. ([source](https://github.com/duckdb/duckdb/issues/21348))

### `DB-383` — ddl_and_catalog_semantics (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:sql_db_repro`)
- **DON'T:** NEVER assume DROP TABLE IF EXISTS <name> is a safe no-op when a VIEW or other non-table object may occupy that name.
- **WHEN:** Writing idempotent DDL teardown or schema-migration scripts where tables and views share a single catalog namespace.
- **WHY:** `IF EXISTS` only suppresses missing-object errors; if a catalog entry of a different object type (such as a `VIEW`) exists under that identifier, `DROP TABLE IF EXISTS` throws a type-mismatch `Catalog Error` and aborts the script.
- **PROOF:** https://github.com/duckdb/duckdb/issues/13620 — Running `CREATE TABLE t1 (i integer); CREATE VIEW v1 AS SELECT * FROM t1; DROP TABLE IF EXISTS v1;` in DuckDB v1.0.1-dev2361 raises `Catalog Error: Existing object ... is of type View, trying to replace with type Table`. ([source](https://github.com/duckdb/duckdb/issues/13620))

### `DB-384` — constraints_and_compaction (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:sql_db_repro`)
- **DON'T:** DO NOT rely on COPY FROM DATABASE old TO new to compact or clone databases that enforce FOREIGN KEY constraints without verifying copy order.
- **WHEN:** Reclaiming space or migrating an embedded database containing foreign-key-constrained tables via bulk database-copy commands.
- **WHY:** Bulk `COPY FROM DATABASE` can populate referencing child tables before their referenced parent tables are copied, causing foreign-key validation on the destination database to reject valid existing rows mid-transfer.
- **PROOF:** https://github.com/duckdb/duckdb/issues/16785 — Following the database compaction guide (`ATTACH ... AS old; ATTACH ... AS new; COPY FROM DATABASE old TO new;`) on linked tables (`nodes`, `datasources`, `datasources_nodes`, `data`) fails with `Constraint Error: Violates foreign key constraint because key "id: 1" does not exist in the referenced table`. ([source](https://github.com/duckdb/duckdb/issues/16785))

### `DB-385` — connection_and_cancellation (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:sql_db_repro`)
- **DON'T:** NEVER call interrupt() on a separate Connection to the same database expecting it to cancel an active query on another connection.
- **WHEN:** Implementing query timeouts across worker threads where each thread holds its own Connection object to the same in-memory or file database.
- **WHY:** Query interruption is scoped to the specific connection handle executing the query rather than broadcast across the shared database instance, so calling `interrupt()` on a second connection silently does nothing to the running worker query.
- **PROOF:** https://github.com/duckdb/duckdb/issues/15925 — In DuckDB 1.1.3 Python, calling `conn1.interrupt()` on `:memory:db1` fails to stop `conn2.execute('select sum(i) from (select unnest(range(100000000)) as i)')` running on another connection to `:memory:db1`, causing the thread timeout to re-trigger. ([source](https://github.com/duckdb/duckdb/issues/15925))

### `DB-387` — time_series_and_sorting (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:sql_db_repro`)
- **DON'T:** NEVER use ORDER BY <group_col> [ASC|DESC], <series_col> WITH FILL without PARTITION BY expecting sort-order-invariant gap filling.
- **WHEN:** Densifying multiple interleaved time series in ClickHouse using ORDER BY ... WITH FILL without an explicit PARTITION BY clause.
- **WHY:** Without `PARTITION BY`, `WITH FILL` evaluates monotonic fill transitions across the entire sorted stream and populates non-fill columns with default values like empty strings, so reversing the leading group column's sort direction silently alters which rows are synthesized and total row count.
- **PROOF:** https://github.com/ClickHouse/ClickHouse/issues/33203 — On `(dt, product, sales)` test rows, `ORDER BY product ASC, dt ASC WITH FILL` yields 9 rows (filling gaps in A and B with `product=''`), whereas `ORDER BY product DESC, dt ASC WITH FILL` yields 8 rows (filling B only and leaving A unfilled). ([source](https://github.com/ClickHouse/ClickHouse/issues/33203))

### `DB-392` — redis_data_structures (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:sql_db_repro`)
- **DON'T:** NEVER use Redis Sets (or auto-deleted collection keys) as negative-cache entries to distinguish an empty collection from a cache miss.
- **WHEN:** Implementing cache-aside or read-through caching over Redis Sets where legitimately empty results exist in the backing database.
- **WHY:** Redis automatically deletes a Set key as soon as its final member is removed via SREM, making an empty set indistinguishable from a missing key on SMEMBERS. Read-through clients cannot tell empty from uncached and repeatedly fall back to the backing database unless they inject dummy sentinel members (requiring client-side filtering) or maintain a second marker key (doubling read round-trips).
- **PROOF:** Redis issue #6048 (https://github.com/redis/redis/issues/6048): documents that SREM removing the last member deletes the Set key, forcing dummy-member hacks or secondary :empty boolean keys. ([source](https://github.com/redis/redis/issues/6048))

### `DB-393` — redis_io_threading (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:sql_db_repro`)
- **DON'T:** DO NOT assume enabling Redis io-threads scales throughput linearly with CPU cores or removes I/O work from the main thread.
- **WHEN:** Sizing single-instance Redis deployments on multicore servers using --io-threads to scale past ~400K RPS.
- **WHY:** Redis 6/7 io-threads synchronize via a fan-out/fan-in barrier with the main thread, leaving I/O threads idle while the main thread executes commands (~57% of time on Redis 7.0 with 6 extra I/O threads) while the main thread still spends ~43% of its time on I/O-related memory management, response formatting, and unbatched dictionary lookups.
- **PROOF:** Redis issue #12489 (https://github.com/redis/redis/issues/12489): EC2 Graviton 3 r7g.2xl benchmarks on Redis 7.0 (--io-threads 7 with read offloading) reach 390K rps, with the main thread spending 57% of time in processPendingCommandAndInputBuffer and 43% in I/O-related work while io-threads sit idle 57% of the time. ([source](https://github.com/redis/redis/issues/12489))

### `DB-400` — metadata_bloat_retry_amplification (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:tla_dst_chaos`)
- **DON'T:** NEVER couple storage-node availability disqualification to synchronous retrieval of unbounded feature-inflated metadata lists without payload-size isolation and admission throttling
- **WHEN:** Adding secondary index or multi-partition metadata features to a distributed storage engine whose nodes periodically renew membership leases
- **WHY:** Product features that multiply metadata payload size silently erode timeout headroom; a minor network transient then cascades into fleet-wide membership-renewal timeouts, self-disqualification of healthy storage nodes, and retry saturation that locks out administrative recovery.
- **PROOF:** AWS DynamoDB Disruption in US-East (Sept 20, 2015): rapid Global Secondary Index (GSI) adoption doubled or tripled partition membership list sizes; a brief 2:19 AM PDT network blip triggered simultaneous renewals that exceeded retrieval timeouts, disqualifying storage nodes, driving ~55% error rates, and blocking admin scale-up APIs until requests were paused at 5:06 AM PDT. ([source](https://aws.amazon.com/premiumsupport/technology/pes/))

### `DB-405` — failover_discovery_and_fencing (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:tla_dst_chaos`)
- **DON'T:** DO NOT rely on cooperative Virtual IP (VIP) release, primary read_only demotion, or DNS TTL propagation to fence an old database primary during automated failover
- **WHEN:** Implementing automated primary-replica failover and client write routing across multi-AZ or multi-DC MySQL clusters
- **WHY:** Unreachable or hung primaries cannot cooperate to surrender VIPs or close existing TCP connections, leaving clients split across old and new primaries depending on network path and DNS cache expiry.
- **PROOF:** GitHub MySQL High Availability engineering report: cooperative ARP/VIP handoff and DNS-based discovery stalled when dead primaries refused to release VIPs, caused dual-VIP split-brain by shortest network path, and left persistent client sockets connected until replaced by Orchestrator+Consul+GLB/HAProxy hard-stop-after. ([source](https://blog.github.com/engineering/infrastructure/mysql-high-availability-at-github/))

### `DB-413` — postgres_xid_wraparound (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:sql_db_repro`)
- **DON'T:** NEVER monitor PostgreSQL XID wraparound headroom solely at the cluster average or assume standalone VACUUM meets multi-TB recovery SLAs
- **WHEN:** Operating key-sharded PostgreSQL clusters or designing disaster runbooks for modulo 2^32 transaction ID exhaustion
- **WHY:** Hot-key hashing skew causes one shard to exhaust the 2^31 safe XID horizon independently while averages look safe; once shutdown triggers, standalone VACUUM on TB-scale tables can take days or weeks while failed-write retry queues and error logs saturate application-server disks.
- **PROOF:** Mailchimp / Mandrill postmortem (February 4–5, 2019; 05:35 UTC Feb 4 to 22:09 UTC Feb 5): hashing skew concentrated writes on shard4 so it hit XID wraparound while sibling shards stayed healthy, standalone VACUUM was estimated at up to 40 days, retry logs/queues filled every app-server local disk, and recovery only succeeded in ~1 hour after truncating TB-scale Search and Url tables. ([source](https://mailchimp.com/what-we-learned-from-the-recent-mandrill-outage/))

### `DB-414` — replication_lag_feedback_loops (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:tla_dst_chaos`)
- **DON'T:** NEVER extrapolate database replica catch-up ETA linearly or leave strict queue TTLs active while draining multi-hour outage backlogs
- **WHEN:** Recovering lagging MySQL read replicas or re-enabling multi-million-item async webhook and job queues after an extended primary failover
- **WHY:** Rising daytime primary write throughput competes with replay I/O and read traffic on lagging replicas, bending catch-up onto an asymptotic power-decay curve or reversing it; meanwhile, backlog items aged past fixed TTLs get silently discarded the instant consumers resume.
- **PROOF:** GitHub postmortem (October 21–22, 2018): after restoring East Coast MySQL primaries from multi-TB backups, replica lag catch-up followed a power-decay curve rather than a linear rate—and actually began increasing again as morning US/EU write load rose until extra cloud read replicas were provisioned—while ~200,000 of 5M+ queued webhook payloads were silently dropped on re-enablement due to an internal TTL. ([source](https://blog.github.com/news-insights/company-news/oct21-post-incident-analysis/))

### `DB-416` — read_replica_consistency (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:sql_db_repro`)
- **DON'T:** NEVER route multi-query transactions across randomly balanced MySQL read replicas or let proxy rebalancing override hash-pinned replica affinity
- **WHEN:** Implementing monotonic read consistency via SQL proxies (such as ProxySQL) over asynchronously replicated MySQL read-replica pools
- **WHY:** Indexing over healthy-only nodes amplifies single-replica flaps into global session-to-replica remappings, while secondary proxy load-balancing passes silently override hash pinning—sending successive reads in one logical operation to differently lagged timelines.
- **PROOF:** Shopify Engineering analysis (February 22, 2021): multi-query flows hitting replicas with uneven lag (e.g., 0s vs 5s) returned mutually inconsistent foreign-key states; even with `/* consistent_read_id:UUID */` hashing in ProxySQL, indexing only over currently *available* servers reshuffled unrelated sessions on any single node flap, and ProxySQL's secondary connection-drift rebalancing (e.g., 3:1 vs 1:1) silently broke pinned affinity until disabled. ([source](https://shopify.engineering/read-consistency-database-replicas))

### `DB-421` — logical_migration_bloat (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:sql_db_repro`)
- **DON'T:** NEVER declare a logical database migration (such as AWS DMS) storage-sized or cutover-ready without auditing post-copy heap bloat and scheduling VACUUM FULL
- **WHEN:** Performing major-version PostgreSQL upgrades or cross-engine migrations via logical CDC/DMS tools on multi-terabyte partitioned tables
- **WHY:** Logical row-stream insertion lands without source visibility maps or vacuum history and outpaces autovacuum, silently inflating tables up to 3x on disk and exhausting target storage before cutover unless `VACUUM FULL` is budgeted into the migration plan.
- **PROOF:** Notion PostgreSQL 12-to-15 migration case (Postgres.FM 100, June 7, 2024): migrating a 20 TB table (16 partitions at ~1 TB each) via AWS DMS at 1 TB per 12–14 hours produced target partitions ~3x the source on-disk size (~3 TB each); a 2-week investigation confirmed the cause was heap bloat (not TOAST) from logical inserts outpacing autovacuum, fully reversed only by `VACUUM FULL`. ([source](https://howdatabaseswork.com/stories/))

### `DB-422` — pgbouncer_reshard_connection_math (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:tla_dst_chaos`)
- **DON'T:** NEVER reshard a saturated database fleet without sharding the connection pooler tier first and recalculating pooler-to-host multiplication
- **WHEN:** Horizontally splitting overloaded PostgreSQL or MySQL shards behind a fleet of stateless connection poolers
- **WHY:** Increasing physical database hosts while keeping a global pooler topology multiplies total backend connections hitting the old hot primaries during dual-write/replication cutover, crashing exhausted hosts at the exact moment headroom is lowest.
- **PROOF:** Notion Great Re-shard postmortem (July 17, 2023): tripling 32 hot PostgreSQL hosts (>90% CPU) to 96 hosts (keeping 480 logical shards) across ~100 PgBouncer instances (6 conns/shard = 600 conns/shard) would have multiplied per-old-host connections 3x to ~1,800 during logical replication cutover; Notion had to split PgBouncer into 4 groups of 24 DBs first and skip indexes during copy (cutting sync from 3 days to 12 hours). ([source](https://howdatabaseswork.com/stories/))

### `DB-423` — cdc_kafka_upsert_amplification (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:sql_db_repro`)
- **DON'T:** NEVER feed high-ratio random-upsert OLTP CDC streams from sharded Postgres into insert-optimized cloud warehouses via per-shard batch connectors
- **WHEN:** Building CDC-to-data-warehouse ingestion pipelines (Debezium/Kafka/Fivetran) out of sharded transactional databases with update-heavy workloads
- **WHY:** Sharding multiplies per-shard connector management overhead while append/insert-optimized columnar warehouses suffer severe file-rewrite amplification and missed SLAs on 90%-update random-edit streams unless routed through an upsert-native lake format like Hudi over Kafka.
- **PROOF:** Notion Data Lake postmortem (July 1, 2024): after sharding Postgres across 480 schemas, 90% of CDC upserts across 200B+ blocks were updates—causing 480 hourly Fivetran connectors into insert-optimized Snowflake to exceed 24-hour ingestion windows and time out permission-tree queries; replacing them with Postgres -> Debezium CDC -> Kafka -> Hudi on S3 cut ingestion to minutes/2 hours and saved >$1M/year. ([source](https://howdatabaseswork.com/stories/))

### `DB-425` — connection_storm_timeout_inversion (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:tla_dst_chaos`)
- **DON'T:** NEVER pair sub-second client socket timeouts with unbounded new-connection retries against cache-eviction-bound databases like MongoDB WiredTiger
- **WHEN:** Configuring client driver timeouts, connection-pool churn, and server-side query deadlines on cache-sensitive primary databases
- **WHY:** Short client socket timeouts tear down TCP connections on the first cache-miss slowdown and force immediate reconnects, converting modest I/O paging latency into a TCP/thread-creation storm that starves cluster heartbeats and triggers leader-election thrashing.
- **PROOF:** Fortnite / Epic Games outage postmortem (April 11–12, 2018; 17h 45m outage, 7 failed recovery attempts over 22h): v3.5 call-pattern shifts pushed WiredTiger evictions to 4.5x baseline and dirty cache to 29 GB; a 200 ms client socket timeout aborted slow queries and opened new connections, triggering a connection storm that starved `mongod` heartbeats and caused cascading leader elections—fixed by raising socket timeout to 30 s while setting server `maxTimeMS` to 500 ms and throttling new connections via `mongos`. ([source](https://howdatabaseswork.com/stories/))

### `DB-430` — ebs_burst_budget_healthcheck_cascade (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:tla_dst_chaos`)
- **DON'T:** DO NOT share a single burstable EBS Disk IO Budget volume between unbounded tenant SQL workloads and control-plane health checks without reserving dedicated I/O headroom or non-blocking liveness probes.
- **WHEN:** Running managed PostgreSQL instances on burstable network-attached block storage (such as AWS EBS gp3) alongside co-located API and Auth sidecars.
- **WHY:** Depleting the burst IO balance drops storage throughput to baseline instantaneously, stalling sidecar health checks and triggering cascading restarts or false-unhealthy failovers on an otherwise intact database process.
- **PROOF:** Supabase Disk IO & Nano/Free-tier incident architecture docs: once unindexed sequential scans or cache misses exhaust the EBS gp3 Disk IO Budget, IOPS throttling drives CPU I/O wait high enough that PostgREST, Auth health checks, and direct SQL queries time out concurrently without Postgres crashing. ([source](https://supabase.com/kb/troubleshooting/exhaust-disk-io))

### `DB-431` — transitive_sts_secret_controlplane_failure (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:tla_dst_chaos`)
- **DON'T:** NEVER couple live database query proxy routing to synchronous control-plane secret-distribution or cloud IAM/STS chains; always enforce static stability with local topology caching (`--srv-topo-cache-ttl`).
- **WHEN:** Designing cloud-managed sharded databases (e.g., Vitess vtgate/vttablet) whose control plane relies on cloud object storage and STS for secrets and branching.
- **WHY:** Transitive cloud control-plane chains (branch service -> secrets -> S3 -> STS -> DynamoDB) fail together during regional cloud incidents; only data-plane proxies that cache topology and auth locally survive the control-plane blackout.
- **PROOF:** PlanetScale Postmortem (October 20, 2025): AWS DynamoDB DNS failure degraded AWS STS and S3, knocking out PlanetScale's secret-distribution and branch control plane at 07:13 UTC, yet existing customer Vitess databases stayed online due to static stability and local topology caching. ([source](https://planetscale.com/blog/aws-us-east-1-incident-2025-10-20))

### `DB-432` — autoscaling_proxy_draining_starvation (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:tla_dst_chaos`)
- **DON'T:** NEVER keep diurnal scale-out/scale-in instance termination and draining cycles enabled for stateless database proxies (`vtgate`) when cloud instance launch capacity is degraded.
- **WHEN:** Operating autoscaled stateless SQL proxy fleets (such as Vitess vtgate) and scheduled maintenance drainers inside cloud regions subject to provisioning capacity crunches.
- **WHY:** Scale-down or rolling replacement jobs keep terminating live proxy capacity even while upstream cloud APIs reject replacement instance launches, causing a ratcheting capacity collapse before peak traffic arrives.
- **PROOF:** PlanetScale Postmortem (October 20, 2025): EC2 provisioning bottlenecks in us-east-1 threatened customers relying on diurnal vtgate autoscaling; PlanetScale had to halt automated instance termination/draining, defer background backups, and default new databases to us-east-2. ([source](https://planetscale.com/blog/aws-us-east-1-incident-2025-10-20))

### `DB-433` — correlated_disk_reattach_rate_limit (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:tla_dst_chaos`)
- **DON'T:** NEVER enforce steady-state rate limits on persistent disk re-attachment orchestration or telemetry ingestion without sizing for correlated fleet-wide workload restarts.
- **WHEN:** Designing PaaS orchestration controllers that migrate and re-attach persistent volumes for stateful databases across host machines.
- **WHY:** Conservative rate limits built to protect storage backends during routine node drains serialize mass recovery after a correlated restart and choke logging pipelines, turning a 20-minute compute blip into a multi-hour stateful outage.
- **PROOF:** Render Root Cause Analysis (March 26, 2024): after an unintended platform-wide restart at 16:07 UTC, stateless sites recovered in ~20 minutes, whereas Postgres, Redis, and attached-disk services stalled for hours (paid until 18:45 UTC, free until 20:00 UTC) due to disk-migration throttling and saturated logging. ([source](https://render.com/blog/root-cause-analysis-extended-service-disruption-3-26-24))

### `DB-014` — database_backup_and_recovery (`SCAR-S2` · `CRAFT` · `CODE-PROVABLE:sql_db_repro`)
- **DON'T:** Do not rely exclusively on Firebird's standard whole-database backup utility (gbak) when you need to recover individual corrupted tables.
- **WHEN:** Backing up Firebird databases that may suffer localized table corruption requiring selective table-level restoration.
- **WHY:** gbak performs monolithic whole-database backups rather than per-table dumps, preventing isolated backup and restoration of individual tables when a database becomes partially corrupted.
- **PROOF:** arXiv:cs/0702075v1 ("Firebird Database Backup by Serialized Database Table Dump") demonstrates that standard gbak lacks single-table backup and restore, motivating the kinterbasdb-based fb_dump/fb_load utility for recovering corrupted databases table by table. ([source](http://arxiv.org/abs/cs/0702075v1))

### `DB-015` — database_backup_and_recovery (`SCAR-S2` · `CRAFT` · `CODE-PROVABLE:sql_db_repro`)
- **DON'T:** Do not store Firebird recovery backups solely in gbak's compressed text format when resilience against backup-file damage is required.
- **WHEN:** Archiving Firebird database backups for disaster recovery where backup stream corruption resistance matters.
- **WHY:** Compressed text backups produced by gbak are structurally more fragile than uncompressed text-coded per-table serializations (such as marshal-coded dumps), reducing resilience during recovery.
- **PROOF:** arXiv:cs/0702075v1 ("Firebird Database Backup by Serialized Database Table Dump") shows that text-coded serialization via Python's marshal module in fb_dump/fb_load produces backups more resilient than gbak's compressed text output. ([source](http://arxiv.org/abs/cs/0702075v1))

### `DB-032` — duckdb_extension_distribution_abi (`SCAR-S2` · `CRAFT` · `CODE-PROVABLE:sql_db_repro`)
- **DON'T:** Do not run `duckdb.query("install 'httpfs';")` expecting automatic extension download inside `python:3.11-slim` ARM64/aarch64 Docker containers on DuckDB 0.8.1.
- **WHEN:** Deploying Python DuckDB 0.8.1 inside an arm64/aarch64 Linux container (`python:3.11-slim`) that installs remote extensions such as `httpfs` at runtime.
- **WHY:** The Python DuckDB 0.8.1 wheel on Linux aarch64 resolves its platform target to `linux_arm64_gcc4`, but `extensions.duckdb.org/v0.8.1/` does not publish `linux_arm64_gcc4` extension binaries, causing extension installation to fail with an HTTP error.
- **PROOF:** GitHub issue duckdb/duckdb#8035 (reported by Michael Conrad Tadpol Tilstra, Exosite): running `pip install duckdb` and `duckdb.query("install 'httpfs';")` inside `python:3.11-slim` on Docker/macOS aarch64 failed with `HTTP Error: Failed to download extension "httpfs" at URL "http://extensions.duckdb.org/v0.8.1/linux_arm64_gcc4/httpfs.duckdb_extension.gz"`. ([source](https://github.com/duckdb/duckdb/issues/8035))

### `DB-033` — duckdb_extension_distribution_abi (`SCAR-S2` · `CRAFT` · `CODE-PROVABLE:sql_db_repro`)
- **DON'T:** Do not manually copy DuckDB `linux_arm64` extension binaries into `~/.duckdb/extensions/v0.8.1/linux_arm64_gcc4/` as a workaround when `linux_arm64_gcc4` downloads are missing.
- **WHEN:** Attempting to sideload DuckDB 0.8.1 `linux_arm64` extension artifacts into a Python runtime expecting the `linux_arm64_gcc4` ABI target.
- **WHY:** The `linux_arm64` extension build targets a different toolchain/ABI than the `linux_arm64_gcc4` DuckDB Python binary, so DuckDB refuses to load the manually placed extension file.
- **PROOF:** GitHub issue duckdb/duckdb#8035 (reported by Michael Conrad Tadpol Tilstra, Exosite): manually fetching extensions from `linux_arm64` and placing them in `~/.duckdb/extensions/v0.8.1/linux_arm64_gcc4/` still failed to load in Python DuckDB 0.8.1. ([source](https://github.com/duckdb/duckdb/issues/8035))

### `DB-036` — duckdb_parquet_compression_fsst (`SCAR-S2` · `CRAFT` · `CODE-PROVABLE:sql_db_repro`)
- **DON'T:** Do not run bulk `CREATE TABLE ... AS SELECT ... FROM read_parquet('.../*.snappy.parquet')` over Spark (Scala)-generated Snappy Parquet files in DuckDB 0.6.1–0.6.2dev without verifying FSST string compression compatibility.
- **WHEN:** Materializing DuckDB tables from Spark (Scala)-produced `.snappy.parquet` file globs (~80MB per file) in DuckDB 0.6.1 / 0.6.2dev447.
- **WHY:** During table creation, DuckDB attempts to compress ingested string columns using FSST, hits an internal size-calculation mismatch on the Spark-originated string payloads, and aborts the entire CTAS load with `InternalException`.
- **PROOF:** GitHub issue duckdb/duckdb#5675 (reported by Rik Nauta, LMU AB): executing `CREATE TABLE xxx AS SELECT tbl.*, '12345' AS dedup_group FROM read_parquet('path/glob/*.snappy.parquet') AS tbl;` over ~80MB Spark (Scala) Snappy Parquet files on DuckDB 0.6.1 and 0.6.2dev447 (Python, macOS) aborted after dozens of seconds with `InternalException: INTERNAL Error: FSST string compression failed due to incorrect size calculation`. ([source](https://github.com/duckdb/duckdb/issues/5675))

### `DB-065` — rdb_serialization_corruption (`SCAR-S2` · `CRAFT` · `CODE-PROVABLE:sql_db_repro`)
- **DON'T:** Do NOT assume Redis 6.0.9 RDB serialization preserves non-blank unique keys for `hash-ziplist` objects or degrades safely when blank-key collisions occur.
- **WHEN:** Generating or restoring RDB snapshots containing `type 13 (hash-ziplist)` keys on Redis 6.0.9 cluster replicas (~10.47M keys, 42,807 expires).
- **WHY:** Multiple keys are intermittently written as blanks during RDB creation, producing duplicate keys in the RDB file; reading the corrupted stream during `read-object-value` causes a fatal crash in both `redis-check-rdb` and `redis-server`.
- **PROOF:** In redis/redis#8124, RDB parsing tools established that Redis 6.0.9 intermittently saved multiple keys as blank strings—creating duplicate keys—which crashed `redis-check-rdb` at offset 2382879483 while reading key `'artist:33654978'` (`type 13 (hash-ziplist)`). ([source](https://github.com/redis/redis/issues/8124))

### `DB-181` — wal_checkpoint_art_index_corruption (`SCAR-S2` · `CRAFT` · `CODE-PROVABLE:sql_db_repro`)
- **DON'T:** NEVER co-open the same DuckDB database file from a second independent DuckDB engine instance in the same OS process while an open writer has an uncheckpointed WAL on a table with a secondary ART index.
- **WHEN:** Using DuckDB >= 1.4.0 in-process with multiple independent DuckDB database instances against one file that has `CREATE INDEX` secondary ART indexes and committed, uncheckpointed WAL inserts.
- **WHY:** DuckDB's database-file lock is per-PID, so a second independent engine in the same process bypasses file locking and checkpoints the pending WAL via a buggy >= 1.4.0 serialization path, persisting corrupt secondary ART index bytes to disk so all future read-only opens silently return 0 rows on index scans.
- **PROOF:** duckdb/duckdb#23788: On DuckDB >= 1.4.0 (tested on 1.4.1, 1.5.1, and 1.5.4), checkpointing a pending WAL from a second in-process engine corrupts the persisted secondary ART index so `SELECT count(*) FROM t WHERE a = 1` returns 0 rows via Index Scan while `SELECT count(*) FROM t` returns 2 and `PRAGMA disable_optimizer` returns 1. ([source](https://github.com/duckdb/duckdb/issues/23788))

### `DB-183` — concurrent_pragma_execution_deadlock (`SCAR-S2` · `CRAFT` · `CODE-PROVABLE:sql_db_repro`)
- **DON'T:** NEVER mutate `PRAGMA THREADS` concurrently on another connection while worker threads are executing `GROUP BY ALL` / `ORDER BY` queries with `PRAGMA PERFECT_HT_THRESHOLD` configured.
- **WHEN:** Running multi-threaded embedded DuckDB C++ connections against a shared `DuckDB` instance where one thread dynamically alters `PRAGMA THREADS` while another runs grouped/ordered queries.
- **WHY:** Changing the global thread pool configuration concurrently with query execution using perfect hash aggregation / sorting enters a lock-ordering deadlock between thread-pool reconfiguration and query worker synchronization.
- **PROOF:** duckdb/duckdb#5435: Concurrent C++ `std::thread` execution of `PRAGMA THREADS=4;` alongside `PRAGMA PERFECT_HT_THRESHOLD=32; SELECT 1 FROM t0 GROUP BY ALL ORDER BY c0;` triggers a reproducible execution deadlock. ([source](https://github.com/duckdb/duckdb/issues/5435))

### `DB-184` — catalog_concurrent_ddl_race (`SCAR-S2` · `CRAFT` · `CODE-PROVABLE:sql_db_repro`)
- **DON'T:** NEVER issue concurrent `CREATE TABLE` DDL statements containing `USING COMPRESSION RLE` and colliding `CONSTRAINT` names across threads on the same DuckDB database instance.
- **WHEN:** Executing concurrent `CREATE TABLE` / `CREATE TABLE AS` DDL operations from multiple threads sharing a single in-process `duckdb::DuckDB` instance.
- **WHY:** Concurrent DDL mutations on catalog entries and table constraints race without sufficient synchronization on catalog entry lifetimes/state, triggering undefined behavior (UBSAN failure) in catalog access.
- **PROOF:** duckdb/duckdb#5435: Two threads concurrently running `CREATE TABLE t2 (c2 DOUBLE CONSTRAINT k2 USING COMPRESSION RLE, c0 INT CONSTRAINT k2 CHECK ((1 LIKE '1')));` and `CREATE TABLE t0 AS ...` intermittently trigger a UBSAN catalog entry race condition error. ([source](https://github.com/duckdb/duckdb/issues/5435))

### `DB-352` — mvcc_snapshot_restore (`SCAR-S2` · `CRAFT` · `CODE-PROVABLE:tla_dst_chaos`)
- **DON'T:** NEVER restore a consensus MVCC database from a historical snapshot without bumping the global revision and marking the gap compacted
- **WHEN:** Restoring point-in-time backups for clients and control planes (such as Kubernetes) that depend on strictly monotonic revisions and watch streams.
- **WHY:** Rolling back the revision counter violates API monotonicity, allowing active watches and cached resource versions to miss intermediate mutations or accept stale writes instead of receiving explicit compacted/watch-broken notifications.
- **PROOF:** etcd-io/etcd#16028: Restoring an etcd snapshot directly decreases the MVCC revision counter, breaking etcd's monotonic revision invariant and silently desynchronizing Kubernetes watches unless --bump-revision and --mark-compacted are applied. ([source](https://github.com/etcd-io/etcd/issues/16028))

### `DB-370` — query_semantics_and_filtering (`SCAR-S2` · `CRAFT` · `CODE-PROVABLE:sql_db_repro`)
- **DON'T:** DO NOT treat an empty result from query_transfers, query_accounts, get_account_transfers, or get_account_balances as proof that no matching records exist.
- **WHEN:** When building reconciliation, pagination, or audit checks on top of fixed-schema query endpoints that return record arrays without status codes.
- **WHY:** If any filter constraint is violated—such as limit == 0, non-zero reserved bytes, timestamp_min or timestamp_max >= 2^63, neither flags.debits nor flags.credits set on AccountFilter, or calling get_account_balances on an account without flags.history—the server silently returns nothing (an empty array) rather than an error. A single malformed filter parameter silently masquerades as zero ledger activity.
- **PROOF:** docs/reference/requests/query_transfers.md (section "Result"), docs/reference/requests/get_account_balances.md (section "Result"), and docs/reference/account-filter.md ([source](https://github.com/tigerbeetle/tigerbeetle/blob/main/docs/reference/requests/query_transfers.md))

### `DB-379` — kafka_tiered_storage (`SCAR-S2` · `CRAFT` · `CODE-PROVABLE:tla_dst_chaos`)
- **DON'T:** DO NOT replay multi-day Kafka backlogs into tiered-storage topics without adjusting the time-based local disk retention window
- **WHEN:** Replaying large ingestion backlogs through Kafka/MSK topics configured with S3 tiered storage
- **WHY:** Tiered storage retains a wall-clock local window (e.g., 4 hours) rather than a byte cap; high-throughput replay compresses days of messages into that short window, exhausting broker local disks despite S3 offloading.
- **PROOF:** PostHog Persons DB Migration (2025-11-15): AWS MSK tiered storage retained the most recent 4 hours of data on local disk before S3 offload, hitting 85% disk usage during dense backlog catchup until ingestion was paused and local retention lowered. ([source](https://github.com/PostHog/post-mortems/blob/main/2025-11-15-persons-db-migration.md))

### `DB-386` — csv_ingestion_and_encodings (`SCAR-S2` · `CRAFT` · `CODE-PROVABLE:sql_db_repro`)
- **DON'T:** DO NOT pass legacy or mismatched character encoding aliases like windows-1251-2000 to CSV readers without verifying delimiter and ASCII preservation.
- **WHEN:** Ingesting single-byte Windows codepage CSV files through extension-based encoding converters in SQL CSV readers.
- **WHY:** Mismatched encoding tables can transcode ASCII digits and punctuation into Unicode fullwidth characters (`；` instead of `;`), causing literal ASCII delimiter matching to miss every separator and silently ingest the entire row as one column.
- **PROOF:** https://github.com/duckdb/duckdb/issues/19267 — In DuckDB 1.4.0 JDBC with the `encodings` extension, `read_csv('test.csv', delim=';', decimal_separator=',', encoding='windows-1251-2000', header=true)` decodes `1,4;1,4;Інсуліни` into fullwidth `１，４；１，４；Інсуліни` and collapses all fields into one column. ([source](https://github.com/duckdb/duckdb/issues/19267))

### `DB-407` — online_schema_migration_abort_hazard (`SCAR-S2` · `CRAFT` · `CODE-PROVABLE:sql_db_repro`)
- **DON'T:** DO NOT cancel an in-flight online schema backfill (such as Vitess VReplication) in production without verifying whether the abort codepath drops target backing tables while leaving vschema references live
- **WHEN:** Running or aborting Vitess/VReplication online keyspace backfills or index migrations on live transactional databases
- **WHY:** Cancellation paths in online migration tools are rarely tested end-to-end and can tear down newly created backing tables while leaving routing metadata (`vschema`) pointing to the deleted table, immediately failing all writes.
- **PROOF:** GitHub Availability Report July 2026: on July 24, 2026, canceling an erroring Vitess backfill workflow at 19:17 UTC executed an unexpected codepath that dropped the target keyspace backing table while leaving its vschema reference intact, breaking 113,930 PR creation attempts across 50,904 users for 57 minutes. ([source](https://blog.github.com/news-insights/company-news/github-availability-report-july-2026/))

### `DB-002` — agentic_filesystem_crash_testing (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** Do not apply traditional file-system crash-consistency checkers blindly to LLM agent workloads without mapping system calls to agent runtime tool-call semantics.
- **WHEN:** When testing long-horizon coding or computer-use LLM agents that execute millions of file-system operations over persistent files.
- **WHY:** Unlike traditional storage software with fixed, hardened update protocols, LLM agents dynamically synthesize ad-hoc per-task write workflows at massive syscall scale; lacking runtime tool-call semantics prevents traditional checkers from pruning and prioritizing the resulting crash state space.
- **PROOF:** In "Promptly Crashed: Systematic Crash Consistency Testing for LLM Agents", PromptCrash traced both the file system and agent runtime layers to map syscalls to issuing tool calls across 767 tasks, uncovering 185 crash consistency bugs in Claude Code and Codex agents. ([source](http://arxiv.org/abs/2612.18011v1))

### `DB-012` — cxl_storage_benchmarking (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** Do not assume userspace DRAM-buffered snapshotting (Snapshot) universally outperforms transactional PM libraries like PMDK across every CXL workload without workload-specific benchmarking.
- **WHEN:** Migrating a KV-store from PMDK transactions to userspace failure-atomic msync() (Snapshot) on CXL memory-semantic SSDs.
- **WHY:** Workload access and sync patterns on CXL memory-semantic SSDs can invert the performance ratio, allowing PMDK's explicit transaction path to run 1.2x faster than Snapshot on specific YCSB workloads.
- **PROOF:** arXiv:2310.16300v1 ("Snapshot: Fast, Userspace Crash Consistency for CXL and PM Using msync") reports that on an emulated CXL memory-semantic SSD running YCSB, Snapshot beats PMDK by up to 10.9x on all workloads except one YCSB workload where PMDK is 1.2x faster. ([source](http://arxiv.org/abs/2310.16300v1))

### `DB-027` — distributed_database_testing (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** Do not rely on centralized DBMS test suites and query generators to validate Distributed DBMS (DDBMS) query engines and optimizers.
- **WHEN:** Testing production distributed database management systems for correctness and optimizer bugs.
- **WHY:** Centralized testing approaches ignore distribution-specific schemas, sharding/data-distribution strategies, and distributed execution plans, failing to exercise distributed optimizer paths where real DDBMS bugs reside.
- **PROOF:** arXiv:2609.18501v1 ("Distribution-Aware Distributed Database Testing (Extended Version)") shows that Distribution-Aware Testing (DAT) implemented in DistRanger uncovered 31 previously unknown bugs across four production DDBMSs—28 specifically in distributed query processing and optimization—outperforming existing testers. ([source](http://arxiv.org/abs/2609.18501v1))

### `DB-028` — distributed_database_testing (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** Do not generate mutated SQL queries for DDBMS fuzzing without distribution-strategy awareness and historical executability feedback.
- **WHEN:** Running automated query generation and mutation pipelines against distributed SQL databases.
- **WHY:** Query mutation disconnected from data distribution metadata and prior execution feedback suffers from low query executability and fails to trigger diverse distributed query execution behaviors.
- **PROOF:** arXiv:2609.18501v1 ("Distribution-Aware Distributed Database Testing (Extended Version)") demonstrates that combining diverse logical schemas with data distribution strategies and guiding mutation via historical feedback overcomes the low query executability of blind testers. ([source](http://arxiv.org/abs/2609.18501v1))

### `DB-043` — filesystem_crash_consistency (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** Do not express crash-consistency invariants implicitly inside write paths or rely on standard functional test suites to catch storage crash-consistency regressions.
- **WHEN:** When building or maintaining file systems and storage engines that defer and batch writes for performance.
- **WHY:** Write deferral and batching preserve normal crash-free execution while silently breaking crash-time ordering invariants, leaving defects invisible to standard functional tests for years.
- **PROOF:** "RESIST: Compiler-Assisted Crash-Consistency Enforcement for Self-Improving Storage Systems" reports that across four Linux file systems, 87 crash-consistency bugs took a median of 4.0 years to fix and standard tests caught only 8 of them. ([source](http://arxiv.org/abs/2612.43961v1))

### `DB-047` — graph_database_differential_testing (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** Do not rely exclusively on single-engine validation or manually authored, dialect-specific query suites to verify result correctness in graph database engines.
- **WHEN:** When testing graph database engines supporting Cypher or Gremlin for silent query-evaluation inaccuracies across domains like knowledge graphs, bioinformatics, or recommenders.
- **WHY:** Hand-crafted, language-specific test suites require extensive prior query-language expertise and cover too narrow a semantic space to expose subtle engine-level miscomputations, allowing silent wrong-result bugs to survive into latest production releases without cross-engine differential oracles.
- **PROOF:** In "Effective Bug Detection in Graph Database Engines: An LLM-based Approach", DGDB used ChatGPT to generate ~4,000 Gremlin and ~4,000 Cypher queries and applied differential testing, uncovering 10 silent wrong-result bugs in the latest releases of Neo4j (2), AgensGraph (5), and JanusGraph (3). ([source](http://arxiv.org/abs/2402.00292v1))

### `DB-052` — nvm_crash_consistency_testing (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** Do not rely on exhaustive crash-state enumeration or manual source-code annotations to detect crash-consistency bugs in Non-Volatile Memory (NVM) programs.
- **WHEN:** When testing persistent data structures, servers, or PMDK applications accessing NVM behind volatile CPU caches.
- **WHY:** Volatile cache reordering creates a combinatorial explosion of possible crash-time memory states that breaks exhaustive exploration, while manual source-code annotations fail to scale and miss unannotated persistence invariants.
- **PROOF:** In "WITCHER : Detecting Crash Consistency Bugs in Non-volatile Memory Programs", inferring likely invariants from source code and NVM access traces eliminated manual annotations and test-space explosion while uncovering 37 confirmed crash consistency bugs (32 new) across 10 persistent data structures, 2 servers, and 5 Intel PMDK examples. ([source](http://arxiv.org/abs/2012.06086v1))

### `DB-053` — nvm_crash_consistency_testing (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** Do not classify raw likely-invariant violations in NVM crash traces as confirmed crash-consistency bugs without output equivalence checking.
- **WHEN:** When using automated invariant inference over source code and NVM access traces to synthesize simulated crash images.
- **WHY:** A simulated crash image that violates an inferred likely invariant may still produce identical observable program behavior upon recovery, causing unvalidated invariant checkers to emit false positives unless checked against non-crashing outputs.
- **PROOF:** WITCHER ("WITCHER : Detecting Crash Consistency Bugs in Non-volatile Memory Programs") validates every candidate invariant-violating crash image via output equivalence checking against crash-free execution, achieving zero false positives across 37 confirmed bugs. ([source](http://arxiv.org/abs/2012.06086v1))

### `DB-056` — persistent_memory_crash_consistency (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** Do not implement failure-atomic msync() (FAMS) using kernel page-level dirty tracking and direct in-place persistent-memory writes under write-heavy KV workloads.
- **WHEN:** Designing FAMS-based crash consistency for KV-stores or Kyoto Cabinet commits on Intel Optane PM or CXL memory-semantic SSDs.
- **WHY:** Conventional FAMS incurs heavy msync() syscall overhead and severe write amplification from coarse page-level dirty data tracking, whereas DRAM buffering with fine-grained userspace tracking avoids flushing unmodified bytes within dirty pages.
- **PROOF:** arXiv:2310.16300v1 ("Snapshot: Fast, Userspace Crash Consistency for CXL and PM Using msync") shows that moving dirty tracking to compiler-annotated userspace updates over a DRAM working copy eliminates msync() overhead and page-level write amplification, beating Kyoto Cabinet's built-in msync() commits by up to 8.0x and PMDK by at least 1.2x on Intel Optane and up to 10.9x on CXL SSDs. ([source](http://arxiv.org/abs/2310.16300v1))

### `DB-070` — self_improving_storage_systems (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** Do not let self-improving coding agents iteratively modify storage system code without per-round compile-time and run-time crash-consistency enforcement.
- **WHEN:** When coding agents edit storage or file-system client logic across multiple iterative improvement rounds.
- **WHY:** Any implicit crash-consistency bug missed by tests in an early editing round remains embedded in the codebase and compounds as subsequent agent rounds build new features on top of broken write-path assumptions.
- **PROOF:** In "RESIST: Compiler-Assisted Crash-Consistency Enforcement for Self-Improving Storage Systems", rewriting 77 crash-violating programs authored by coding agents under RESIST caused 55 to be rejected at compile time and 22 at run time. ([source](http://arxiv.org/abs/2612.43961v1))

### `DB-076` — storage_trusted_interface_enforcement (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** Do not permit untrusted storage logic to execute writes or signal completion without unforgeable typed evidence verified by both the host interface and trusted storage library.
- **WHEN:** When enforcing crash-consistency rules across modular or agent-modifiable storage clients sitting between an upper host interface and a lower storage library.
- **WHY:** Without unforgeable evidence from typed, state-checked storage library calls required by both upper and lower boundaries, untrusted client code can bypass ordering constraints or spoof completion to upper callers while leaving on-disk state inconsistent.
- **PROOF:** In RESIST ("RESIST: Compiler-Assisted Crash-Consistency Enforcement for Self-Improving Storage Systems"), isolating agent-modified client code between a trusted host and storage library requiring unforgeable typed call evidence enabled ResistFS to grow from 1.7K to 10.8K lines across 17 file-system feature sets and recover cleanly from 42.5 million crash states. ([source](http://arxiv.org/abs/2612.43961v1))

### `DB-083` — wire_protocol_compatibility (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** Do NOT abruptly remove or replace the `slave` token in Redis `INFO` and `ROLE` command replies on a backward-compatible release (`Redis 5 RC`).
- **WHEN:** Migrating `master-slave` replication terminology in a stateful database whose operational commands expose role labels in wire-protocol replies.
- **WHY:** Existing clients, cluster tools, and monitoring parsers match on the literal `slave` protocol token returned by `INFO` and `ROLE`; altering those reply strings breaks wire-protocol backward compatibility.
- **PROOF:** Salvatore Sanfilippo (`antirez`) in redis/redis#5335 ("Changing Redis master-slave replication terms with something else") notes that commands such as `INFO` and `ROLE` emit protocol replies containing `slave` and that Redis 5 RC maintains backward compatibility. ([source](https://github.com/redis/redis/issues/5335))

### `DB-399` — capacity_drain_guardrails (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER ship an operational capacity-drain tool without hard minimum-capacity floor guards, subsystem scope isolation, and rate limits against large-scale cold restarts
- **WHEN:** Operating distributed metadata index or placement fleets whose cold-start integrity checks have outgrown historical recovery times
- **WHY:** A single mis-scoped drain command can drop core metadata subsystems below quorum, triggering cold restarts whose validation latency grows nonlinearly with years of accumulated object state while blocking every storage API and dependent service.
- **PROOF:** AWS S3 Disruption in US-EAST-1 (Feb 28, 2017): an incorrect input to a billing-debugging command at 9:37 AM PST removed servers supporting the S3 index and placement subsystems, forcing cold metadata-integrity restarts untested at current regional scale—stalling GET/LIST/DELETE until 1:18 PM PST and PUT until 1:54 PM PST. ([source](https://aws.amazon.com/message/41926/))

### `DB-401` — backup_version_and_alerting_coupling (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT determine database backup binary versions from local filesystem state on the executing host or route backup failure alerts over unauthenticated email without DMARC signing
- **WHEN:** Scheduling logical database backups (e.g., pg_dump) from application servers or multi-version Omnibus packages with automated retention pruning
- **WHY:** When version detection defaults to an older client binary because the data directory is absent on worker nodes, every backup fails at startup while retention jobs keep deleting older snapshots; if failure emails fail DMARC checks, the entire backup chain silently empties to zero bytes.
- **PROOF:** GitLab.com Jan 31, 2017 postmortem: pg_dump ran on app workers lacking $PGDIR/PG_VERSION, silently falling back to pg_dump 9.2 against Postgres 9.6 and failing; DMARC-unsigned cron failure emails were rejected, and retention cleanup emptied S3 before the 18h outage and 6h data loss. ([source](https://about.gitlab.com/blog/postmortem-of-database-outage-of-january-31/))

### `DB-403` — cross_region_consensus_failover (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT allow automated database consensus failover tools (such as Orchestrator/Raft) to promote primaries across WAN/regional boundaries when applications cannot tolerate cross-region write RTT
- **WHEN:** Deploying Raft-coordinated automated primary promotion across multiple geographic regions with asynchronous or semi-synchronous replication
- **WHY:** A sub-minute network partition triggers majority-quorum promotion in a remote region; once the link heals, unreplicated writes on the old primary prevent safe failback, trapping the application tier in unbearable cross-country write latency and multi-terabyte backup rebuilds.
- **PROOF:** GitHub Oct 21, 2018 post-incident analysis: a 43-second optical partition between US East hub and East DC allowed US West + East cloud Orchestrator nodes to form a Raft quorum and promote West primaries; East kept unreplicated writes (e.g., 954 on one cluster), forcing a 24h11m fail-forward rebuild from cloud backups. ([source](https://blog.github.com/news-insights/company-news/oct21-post-incident-analysis/))

### `DB-406` — multi_tenant_selective_restore (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT design multi-tenant disaster recovery solely around full-cluster restores or new-ID site recreation when immutable tenant IDs are embedded across distributed stores and third-party apps
- **WHEN:** Architecting backup/restore pipelines for multi-tenant microservices where tenants share database shards and third-party ecosystems cache tenant IDs
- **WHY:** Point-in-time single-store backups cannot cleanly restore a large subset of deleted tenants into live shared shards; generating fresh immutable IDs forces O(services x apps) data remapping, while ad-hoc cross-service recovery creates PITR timestamp drift across stores.
- **PROOF:** Atlassian April 5-18, 2022 PIR: restoring 883 deleted sites inside shared active shards via new cloudIds ("Restoration 1") took ~70 steps and ~48h/batch (3 weeks projected); switching to ID-preserving "Restoration 2" cut steps to ~30 (~12h/batch), but still required 14 days, 450+ support validators, and caused >5m PITR skew for 57 customers. ([source](https://www.atlassian.com/blog/how-we-build/post-incident-review-april-2022-outage))

### `DB-408` — stale_leader_bootstrap_and_pause_bypass (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER allow newly provisioned database-routing orchestrators to boot with local stale topology files or allow automated maintenance jobs to ignore incident freeze/pause flags
- **WHEN:** Replacing or scaling nodes in Raft/leader-elected database routing control planes alongside scheduled maintenance automation
- **WHY:** If a new node can win leadership before synchronizing authoritative topology, it publishes retired endpoints as valid; if maintenance automation ignores global pause locks and triggers re-elections before the bad node is drained, the identical outage recurs immediately.
- **PROOF:** GitHub Availability Report October 2026: on Oct 7, 2026, a replacement write-routing machine booted with stale records listing retired DB servers, won leader election, passed validation, and sent writes to retired hosts (8.9% failures, 12K+ orgs); 2h later, an automated maintenance job ignored the pause flag, forced a re-election, and repeated the outage (9.3% failures, 11K+ orgs). ([source](https://blog.github.com/news-insights/company-news/github-availability-report-october-2026/))

### `DB-063` — rdb_backup_verification (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** Do NOT treat a completed `bgsave` on a Redis 6.0.9 cluster replica as a valid backup or upload it to S3 as trusted recovery media without running `redis-check-rdb` validation.
- **WHEN:** Automating periodic `bgsave` snapshots from Redis 6.0.9 cluster replicas to object storage (such as S3) after waiting for `bgsave` completion.
- **WHY:** Redis 6.0.9 replica `bgsave` exits normally even when key serialization intermittently corrupts the RDB stream, silently storing unrecoverable snapshots that crash `redis-server` during disaster recovery.
- **PROOF:** Production backup corruption report redis/redis#8124 shows hourly `bgsave` runs on Redis 6.0.9 cluster replicas finishing cleanly and uploading RDBs to S3 that subsequently crash `redis-check-rdb` and `redis-server` on inspection or load. ([source](https://github.com/redis/redis/issues/8124))

### `DB-064` — rdb_corruption_diagnostics (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** Do NOT rely solely on `redis-check-rdb` to diagnose the root cause when it aborts with `Server crash checking the specified RDB file!` on a `hash-ziplist` key.
- **WHEN:** Investigating a corrupt Redis 6.0.9 RDB file where `redis-check-rdb` reports `--- RDB ERROR DETECTED ---` followed immediately by a tool crash.
- **WHY:** `redis-check-rdb` terminates abruptly at the offending object offset without exposing the structural key-serialization defect; independent RDB parsing is needed to identify duplicate blank-serialized keys.
- **PROOF:** In redis/redis#8124, `redis-check-rdb` crashed at offset 2382879483 (`read-object-value`, `type 13 (hash-ziplist)`), and external RDB parsing tools were required to discover that multiple keys had been saved as blanks causing duplicate keys. ([source](https://github.com/redis/redis/issues/8124))

### `DB-402` — replication_resync_operator_traps (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** NEVER perform manual replica resynchronization without explicit host-role prompts and explicit documentation of silent blocking windows in base-backup tools
- **WHEN:** Rebuilding a lagging PostgreSQL standby via manual data-directory cleanup and pg_basebackup under high production write load
- **WHY:** Latent restart hazards like oversized max_connections semaphore limits plus undocumented silent stalls in pg_basebackup (even under --verbose and strace) create high-stress ambiguity during which a single misdirected shell wipe destroys the primary instead of the standby.
- **PROOF:** GitLab.com Jan 31, 2017 incident report & postmortem: after max_connections=8000 blocked Postgres restart when raising max_wal_senders to 32, pg_basebackup hung silently in poll() for up to 10 minutes; an exhausted engineer ran rm -rf on db1 instead of db2, wiping ~300 GB to 4.5 GB in 1-2 seconds. ([source](https://about.gitlab.com/blog/gitlab-dot-com-database-incident/))

### `DB-404` — replication_catchup_and_backlog_ttl (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** NEVER project replica catch-up ETAs linearly during recovery or drain paused async queues without first suspending or extending payload expiration TTLs
- **WHEN:** Restoring asynchronous read replicas under live production traffic and replaying multi-hour paused webhook or build queues after an outage
- **WHY:** Rising foreground write rates turn replica catch-up into a power-decay curve where lag can re-expand under peak load, while static event TTLs silently discard hundreds of thousands of valid queued events the moment paused workers resume draining.
- **PROOF:** GitHub Oct 21, 2018 post-incident analysis: linear interpolation at 06:51 UTC predicted 2h recovery, but catch-up followed a power-decay curve as morning traffic rose, increasing lag by 13:15 UTC until extra East replicas were added; at 16:45 UTC backlog drain, ~200,000 of 5M+ queued webhooks were dropped by expired internal TTLs. ([source](https://blog.github.com/news-insights/company-news/oct21-post-incident-analysis/))

## Tier A — Empirical Failure Modes & Postmortems (126)

### `DB-103` — pg_view_security_invoker_rollback_trap (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:sql_db_repro`)
- **DON'T:** DO NOT enable security_invoker = true via ALTER VIEW ... SET while older application revisions lacking direct table privileges or RLS access still query the view.
- **WHEN:** When altering an existing PostgreSQL view with ALTER VIEW ... SET (security_invoker = true) in environments with live or rollback-eligible app revisions.
- **WHY:** Setting security_invoker = true switches underlying table privilege checks and row-level security evaluation from the view owner to the caller, causing permission errors or altered row sets, and rolling back the application code does not restore the previous view options.
- **PROOF:** Squawk rule ban-alter-view-options: ALTER VIEW v SET (security_invoker = true) and rollback persistence asymmetry ([source](https://github.com/sbdchd/squawk/blob/master/docs/docs/ban-alter-view-options.md))

### `DB-104` — pg_view_barrier_and_check_option_shift (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:sql_db_repro`)
- **DON'T:** NEVER reset security_barrier or alter check_option on an active PostgreSQL view without verifying caller-supplied function predicates and view write paths.
- **WHEN:** When running ALTER VIEW ... SET or RESET on security_barrier or check_option for a view queried or written to by existing client revisions.
- **WHY:** Changing security_barrier shifts when view conditions execute relative to caller-supplied functions—affecting information exposure and query performance—while changing check_option can reject writes through the view that previously succeeded, even after an application rollback.
- **PROOF:** Squawk rule ban-alter-view-options: ALTER VIEW v RESET (security_barrier) and check_option write rejection ([source](https://github.com/sbdchd/squawk/blob/master/docs/docs/ban-alter-view-options.md))

### `DB-144` — sql_server_parallel_deadlocks (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:sql_db_repro`)
- **DON'T:** NEVER diagnose SQL Server "communication buffer resources" deadlocks as memory exhaustion or multi-session lock contention
- **WHEN:** SQL Server throws a deadlock error on "lock | communication buffer resources" and the XML deadlock graph shows multiple SPIDs executing the same code with e_waitPipeGetRow consumer waiters
- **WHY:** The deadlock occurs inside a single query's parallel execution exchange pipes (intra-query parallelism) rather than from low buffer memory or competing user transactions, so adding RAM or reordering table locks cannot resolve it; only tuning the parallel execution plan or capping MAXDOP eliminates the exchange-pipe cycle.
- **PROOF:** dba.SE thread "SQL Server: deadlocked on lock communication buffer resources" showing XML deadlock graph consumer waiters with event="e_waitPipeGetRow" across identical execution stacks ([source](https://dba.stackexchange.com/questions/49538/sql-server-deadlocked-on-lock-communication-buffer-resources))

### `DB-145` — sql_server_merge_locking (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:sql_db_repro`)
- **DON'T:** NEVER pass an unordered heap table-valued parameter into a concurrent multi-row SQL Server MERGE WITH (HOLDLOCK) statement
- **WHEN:** Two or more concurrent sessions execute MERGE ... WITH (HOLDLOCK) against the same target table using a table variable TYPE that lacks a clustered PRIMARY KEY
- **WHY:** A heap table variable guarantees no deterministic row processing order, so concurrent calls carrying reversed key pairs like (1,2) and (2,1) acquire exclusive locks in opposite order and deadlock against each other; furthermore, lacking a key uniqueness guarantee forces an eager Table Spool in tempdb for Halloween Protection.
- **PROOF:** dba.SE thread "Merge statement deadlocking itself" on usp_SaveCompanyUserData where @dataTable as a heap caused reversed-key deadlocks and an eager tempdb Table Spool ([source](https://dba.stackexchange.com/questions/23467/merge-statement-deadlocking-itself))

### `DB-146` — mysql_innodb_locking (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:sql_db_repro`)
- **DON'T:** NEVER assume MySQL InnoDB SELECT ... FOR UPDATE only locks rows that match all WHERE predicates and are returned to the caller
- **WHEN:** Running SELECT ... FOR UPDATE under InnoDB's default REPEATABLE-READ isolation level without a selective composite index covering the WHERE predicates
- **WHY:** Under REPEATABLE-READ, InnoDB places exclusive locks (clustered index record locks, reported as "locks rec but not gap waiting") on every row examined during the scan rather than only the final matching rows, massively inflating lock counts and causing deadlocks across unrelated records.
- **PROOF:** dba.SE thread "Meaning of 'locks rec but not gap waiting' in deadlock report" analyzing an InnoDB deadlock with 548 row locks on push_notifications ([source](https://dba.stackexchange.com/questions/116113/meaning-of-locks-rec-but-not-gap-waiting-in-deadlock-report))

### `DB-147` — sql_server_snapshot_isolation (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:sql_db_repro`)
- **DON'T:** NEVER assume enabling READ_COMMITTED_SNAPSHOT or SNAPSHOT isolation eliminates shared locks during foreign-key checks
- **WHEN:** Workloads execute concurrent writes against tables with foreign-key constraints under READ_COMMITTED_SNAPSHOT ON or SNAPSHOT isolation
- **WHY:** Even when a transaction operates under row-versioning isolation, SQL Server falls back to read-committed locking semantics and acquires shared (S) locks to validate foreign keys on writes, allowing concurrent writes or write-side-effecting reports to still block and deadlock.
- **PROOF:** dba.SE thread "Can foreign keys cause deadlocks and hinder READ COMMITTED SNAPSHOT?" citing SQLCAT guidance on FK validation under row-versioning isolation ([source](https://dba.stackexchange.com/questions/6905/can-foreign-keys-cause-deadlocks-and-hinder-read-committed-snapshot))

### `DB-150` — postgresql_upsert_locking (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:sql_db_repro`)
- **DON'T:** NEVER rely on PostgreSQL INSERT ... ON CONFLICT DO NOTHING without deterministic row ordering to prevent multi-row insert deadlocks
- **WHEN:** Concurrent PostgreSQL transactions bulk-insert multi-row batches into a table with a unique/primary-key constraint using ON CONFLICT DO NOTHING
- **WHY:** ON CONFLICT DO NOTHING only suppresses unique-violation errors and does not coordinate lock acquisition order across batch rows; concurrent transactions inserting identical key tuples in differing orders mutually entangle on unique-index tuple locks and deadlock unless input rows are sorted via ORDER BY before insertion.
- **PROOF:** dba.SE thread "Deadlock with multi-row INSERTs despite ON CONFLICT DO NOTHING" showing bulk json_array_elements inserts deadlocking until sorted via ORDER BY in a CTE ([source](https://dba.stackexchange.com/questions/194756/deadlock-with-multi-row-inserts-despite-on-conflict-do-nothing))

### `DB-151` — sql_server_indexed_views (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:sql_db_repro`)
- **DON'T:** NEVER assume DML on two tables with no direct query overlap or foreign-key link is deadlock-free if both feed a SQL Server Indexed View
- **WHEN:** Concurrent stored procedures modify different base tables that are joined inside a materialized Indexed View (with a clustered index)
- **WHY:** SQL Server synchronously maintains the Indexed View during every base-table DML operation, internally acquiring locks on the view's covering nonclustered indexes and clustered view index in different orders depending on which base table is updated first, creating hidden cross-table deadlocks.
- **PROOF:** dba.SE thread "Resolving deadlock from 2 tables only related through indexed view" where DML on separate base tables collided on IX_follow_member_id_includes maintaining network_activity ([source](https://dba.stackexchange.com/questions/69699/resolving-deadlock-from-2-tables-only-related-through-indexed-view))

### `DB-155` — sql_server_heap_locking (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:sql_db_repro`)
- **DON'T:** NEVER run concurrent single-row MERGE WITH (HOLDLOCK) upserts against a heap table with multiple unique nonclustered indexes
- **WHEN:** Multiple threads perform single-row MERGE ... WITH (HOLDLOCK) upserts alongside deletes on a volatile heap table (no clustered index)
- **WHY:** Serializable key-range locks do not exist for heap tables, so when a heap scan occurs SQL Server takes an IX lock followed by an object-level X lock across the entire heap, forcing heavy serialization and deadlocks even when each transaction touches only one row.
- **PROOF:** dba.SE thread "MERGE deadlocking prevention" on heap table [Cache] with two unique nonclustered indexes where single-row MERGE deadlocked via IX followed by object-level X locks ([source](https://dba.stackexchange.com/questions/187776/merge-deadlocking-prevention))

### `DB-157` — query_identifier_resolution (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:sql_db_repro`)
- **DON'T:** NEVER name a SQLite table column TRUE or FALSE in schemas queried with boolean literals.
- **WHEN:** Executing queries on SQLite 3.23.0 or newer that reference TRUE or FALSE in expressions against tables containing columns named TRUE or FALSE.
- **WHY:** Although SQLite 3.23.0 introduced TRUE and FALSE as keyword aliases for integers 1 and 0, backwards compatibility forces SQLite to resolve TRUE and FALSE as column identifiers whenever columns with those names exist, silently evaluating the column values instead of boolean constants.
- **PROOF:** SQLite Quirks §3.1 (SQLite 3.23.0, 2018-04-02 backwards-compatibility rule: columns named TRUE or FALSE override keyword literals) ([source](https://www.sqlite.org/quirks.html))

### `DB-171` — json_dynamic_column_analysis_overhead (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:sql_db_repro`)
- **DON'T:** NEVER query non-static column names on tables with JSON columns expecting untouched JSON columns to be skipped during query analysis.
- **WHEN:** When a MergeTree table contains JSON columns (enabling canHaveDynamicColumns) and a query references any column absent from the static schema.
- **WHY:** Because JSON columns act as opaque placeholders for dynamic subcolumns, querying any column not in the static schema triggers reading the path-and-type index stream of every JSON column in the table during query analysis.
- **PROOF:** ClickHouse/ClickHouse#54864 (RFC: Semistructured Columns, Section 3) ([source](https://github.com/ClickHouse/ClickHouse/issues/54864))

### `DB-173` — special_mergetree_tx_conflicts (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:sql_db_repro`)
- **DON'T:** NEVER assume concurrent INSERT transactions are automatically conflict-free in ReplacingMergeTree or CollapsingMergeTree tables.
- **WHEN:** When running concurrent transactional INSERTs under part-level MVCC Snapshot Isolation on special *MergeTree table engines.
- **WHY:** While plain MergeTree INSERTs append disjoint new data parts without modifying existing objects, ReplacingMergeTree, CollapsingMergeTree, and related special engines introduce write-write semantics nuances across logically overlapping rows in separate parts.
- **PROOF:** ClickHouse/ClickHouse#22086 ([RFC] Limited support for transactions in MergeTree tables) ([source](https://github.com/ClickHouse/ClickHouse/issues/22086))

### `DB-175` — mergetree_insert_atomicity_boundaries (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:sql_db_repro`)
- **DON'T:** DO NOT treat multi-block, multi-partition, Materialized View-cascading, or Distributed INSERTs as atomic without explicit transaction support.
- **WHEN:** When inserting more than one block, spanning multiple partitions, writing to tables with dependent Materialized Views, or inserting via Distributed tables without transaction support.
- **WHY:** Without transactional support, multi-block, multi-partition, dependent Materialized View, multi-table, and Distributed INSERTs are not atomic as a single unit, and consecutive SELECT queries are not guaranteed to read from one consistent snapshot.
- **PROOF:** ClickHouse/ClickHouse#32513 (Roadmap 2022: Support for Transactions) ([source](https://github.com/ClickHouse/ClickHouse/issues/32513))

### `DB-193` — sql_sampling_precedence (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:sql_db_repro`)
- **DON'T:** NEVER assume DuckDB USING SAMPLE executes after WHERE like LIMIT, nor expect consistent WHERE ordering across JOIN and non-JOIN queries
- **WHEN:** Writing DuckDB SQL queries that combine USING SAMPLE with a WHERE filter, with or without a JOIN clause
- **WHY:** Without a JOIN, DuckDB evaluates USING SAMPLE immediately after FROM and before WHERE even though syntax forces it after WHERE/GROUP BY; selective filters then drop the sampled rows and yield empty results, whereas adding a JOIN flips precedence to FROM -> JOIN -> WHERE -> USING SAMPLE.
- **PROOF:** duckdb/duckdb#10988 (reproduced): FROM df SELECT df.i WHERE df.i > 8 USING SAMPLE 1 on range(10) returns no rows most of the time, unlike LIMIT 1 which always returns 1 row. ([source](https://github.com/duckdb/duckdb/issues/10988))

### `DB-198` — raft_membership_quorum_trap (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:tla_dst_chaos`)
- **DON'T:** NEVER add a voting member with an unverified or unreachable peer URL to a single-node Raft cluster before the new peer is ready to join.
- **WHEN:** Expanding a 1-node etcd cluster to 2 members via etcdctl member add --peer-urls when the second member is offline or misconfigured.
- **WHY:** Adding a second voting member immediately raises Raft quorum from 1 to 2; if the peer URL is wrong (e.g. client port 22379 or wrong scheme) or unreachable, the cluster loses quorum instantaneously and blocks all subsequent Raft proposals, including etcdctl member update to fix the URL.
- **PROOF:** etcd-io/etcd#6420 (adding member 6cba1075ac9d26b5 with typoed --peer-urls=https://localhost:22379 to a 1-node cluster immediately caused subsequent etcdctl member update to fail with context deadline exceeded). ([source](https://github.com/etcd-io/etcd/issues/6420))

### `DB-206` — consensus_fsync_durability (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:tla_dst_chaos`)
- **DON'T:** NEVER assume default non-serializable etcd reads remain linearizable when storage can drop un-fsynced writes across node kills.
- **WHEN:** Running a 5-node etcd 3.5.3 cluster under concurrent revision-guarded writes, node kills, and loss of un-fsynced writes (e.g. Jepsen lazyfs).
- **WHY:** Losing un-fsynced writes when nodes are killed allows committed state observed by a prior linearizable read to vanish on recovery, causing a subsequent non-serializable read nearly five seconds later to return a pre-write value.
- **PROOF:** etcd-io/etcd#14140: Under Jepsen --lazyfs --nemesis kill on etcd 3.5.3, tx T3 appended 16 (guarded by revision equality) and T4 read [... 15 16], yet T2 starting ~5s after T4 completed read stale [... 15] without using serializable reads. ([source](https://github.com/etcd-io/etcd/issues/14140))

### `DB-208` — cluster_pubsub_scaling (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:tla_dst_chaos`)
- **DON'T:** DO NOT scale Redis Cluster horizontally expecting higher Pub/Sub publish throughput across more cluster nodes.
- **WHEN:** Using Redis Cluster Pub/Sub across multi-node clusters where clients publish and subscribe on arbitrary cluster nodes.
- **WHY:** Redis Cluster broadcasts every PUBLISH to every other node in the cluster, bounding total Pub/Sub throughput by network bisection_bandwidth / (node_count * message_size); adding nodes or enlarging messages scales RPS negatively down toward hundreds of RPS.
- **PROOF:** redis/redis#2672 ("Redis Cluster PubSub - Scalability Issues"): cluster-wide broadcast reduces throughput to 12.5K RPS (10 nodes, 1KB msgs, 1 Gbps) and 500 RPS (50 nodes, 5KB msgs) vs >100K RPS on a single Redis instance. ([source](https://github.com/redis/redis/issues/2672))

### `DB-234` — timezone_build_verification (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:sql_db_repro`)
- **DON'T:** NEVER verify a containerized Postgres server's active timezone rules by querying pg_timezone_names or inspecting OS /usr/share/zoneinfo and apk list -I tzdata.
- **WHEN:** Auditing timezone currency inside Nix-built/Alpine-packaged Postgres images such as public.ecr.aws/supabase/postgres:17.6.1.136-17.6.1.173.
- **WHY:** pg_timezone_names is a view over the compiled --with-system-tzdata directory (Nix tzdata-2025b) and therefore cannot expose its own staleness, whereas apk list -I tzdata and /usr/share/zoneinfo report Alpine's newer tzdata-2026d that Postgres ignores; only inspecting pg_config --configure reveals the compiled Nix tzdata path.
- **PROOF:** supabase/postgres#2465 (pg_config --configure shows tzdata-2025b while apk list -I tzdata reports tzdata-2026d-r0 in 17.6.1.173) ([source](https://github.com/supabase/postgres/issues/2465))

### `DB-289` — distributed_sql_schema_constraints (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:sql_db_repro`)
- **DON'T:** DO NOT rely on declared SQL FOREIGN KEY constraints in TiDB to enforce referential integrity at runtime.
- **WHEN:** When designing relational schemas or migrating MySQL applications with parent-child foreign key constraints to TiDB.
- **WHY:** Although TiDB accepts foreign key syntax in table definitions without failing, the database does not enforce foreign key constraints on writes or deletes, silently allowing orphaned or inconsistent child rows.
- **PROOF:** Kyle Kingsbury (Jepsen) analysis of TiDB 2.1.7, Section 1.1 ("Consistency": "although TiDB supports foreign key constraints, the database does not actually enforce them"). ([source](https://jepsen.io/analyses/tidb-2.1.7))

### `DB-368` — two_phase_and_balancing_transfers (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:sql_db_repro`)
- **DON'T:** DO NOT assume retrying a flags.balancing_debit or post_pending_transfer with a different amount will always reject the duplicate with exists_with_different_amount.
- **WHEN:** When deduplicating or auditing capped balancing transfers or two-phase postings by relying on idempotency error codes to detect payload drift.
- **WHY:** A balancing transfer stores the actual capped amount transferred rather than the requested maximum. On retry, create_transfers returns exists_with_different_amount only if the retry's maximum amount is strictly insufficient to cover the amount actually transferred; any retry with a larger or equal cap returns exists even though the amount differs from the original submission (similarly, retrying a full post_pending_transfer returns exists for any amount >= the pending amount).
- **PROOF:** docs/reference/transfer.md (section "flags.balancing_debit") and docs/reference/requests/create_transfers.md (section "exists") ([source](https://github.com/tigerbeetle/tigerbeetle/blob/main/docs/reference/transfer.md))

### `DB-418` — postgres_connection_contention (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:sql_db_repro`)
- **DON'T:** NEVER raise PostgreSQL max_connections as a remediation when PgBouncer client wait queues saturate under load
- **WHEN:** Triaging PgBouncer `cl_waiting > 0` / `avg_wait_time` saturation spikes or sizing PostgreSQL `max_connections` behind autoscaling app workers
- **WHY:** PostgreSQL's process-per-connection model incurs superlinear `GetSnapshotData` proc-array scanning, lock-manager contention, and kernel context-switch thrashing past a low core-multiple ceiling, turning extra backend slots into negative-throughput fuel for saturation cascades.
- **PROOF:** MonPG & MVPFactory PostgreSQL pooler analyses: PostgreSQL forks one OS process per connection that participates in every `GetSnapshotData` proc-array scan and lock-manager check (idle backends included); beyond ~200–300 active connections on an 8-core primary, raising `max_connections` (e.g., to 500–800) actively drops total throughput and deepens PgBouncer `cl_waiting` queues, whereas cutting server concurrency increases work per second. ([source](https://monpg.app/blog/postgresql-pgbouncer-transaction-pooling-pitfalls))

### `DB-419` — postgres_query_planner (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:sql_db_repro`)
- **DON'T:** NEVER filter high-frequency PostgreSQL queries on unindexed json column expressions assuming ANALYZE statistics prevent nested-loop plan flips
- **WHEN:** Querying semi-structured PostgreSQL `json` fields in multi-table joins where `ANALYZE` runs after table growth or data skew
- **WHY:** Because `ANALYZE` skips `json` key/value distributions, the planner anchors cost estimates on a static 0.1% selectivity guess—driving join cardinality errors of orders of magnitude that trigger sudden nested-loop join collapses as outer tables grow.
- **PROOF:** Heap / Malisper PostgreSQL engineering autopsy: PostgreSQL does not collect histograms or MCVs for `json` columns and instead assumes any `json` filter matches a hardcoded `0.1%` magic selectivity regardless of whether real selectivity is `80%` or `0.0001%`; at Heap, this forced catastrophic nested-loop join flips (10 ms to 10 min) until nested loops were globally disabled. ([source](https://malisper.me/the-four-horsemen-behind-thousands-of-postgres-outages/))

### `DB-149` — sql_server_deadlock_diagnostics (`DIAMOND-S3` · `CRAFT` · `CODE-PROVABLE:sql_db_repro`)
- **DON'T:** NEVER query %%lockres%% to resolve a SQL Server KEY deadlock hash without forcing the exact index tied to the deadlock's HOBT_ID
- **WHEN:** Translating a waitresource="KEY: dbid:hobtid (hash)" value from a SQL Server deadlock graph back to the conflicting row on a table with nonclustered indexes
- **WHY:** The %%lockres%% hash is computed per-HOBT (heap or B-tree partition) rather than globally per row, so omitting an INDEX(...) hint matching the index returned by sys.partitions for that hobtid lets SQL Server scan the clustered PK or wrong index and fail to find or misidentify the locked key.
- **PROOF:** dba.SE thread "How can I convert a key in a SQL Server deadlock report to the value?" demonstrating %%lockres%% mismatch unless WITH(NOLOCK INDEX([IX_MyTable_NonClustered_index])) is specified ([source](https://dba.stackexchange.com/questions/106762/how-can-i-convert-a-key-in-a-sql-server-deadlock-report-to-the-value))

### `DB-088` — postgresql_query_observability (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** Do not leave `pg_stat_statements` tracking enabled for all queries by default in production PostgreSQL clusters when you are not actively investigating an issue.
- **WHEN:** When operating latency-sensitive production PostgreSQL clusters (such as trading systems) with HA failover timers.
- **WHY:** Continuous collection lets high-cardinality or varying-parameter queries bloat the `pg_stat_statements` hash table and trigger synchronous garbage-collection freezes that stall production traffic and trip HA health checks; keep it installed with tracking set to `none` until needed.
- **PROOF:** Henrietta Dombrovskaya at PGConf.EU 2026 ("Postgres On-Call Confessions: Worst Practices 101") advises: "do not turn pg_stat_statements for everything by default... You can have it installed, but you set it to none if you do not want to collect everything all the time." ([source](https://www.youtube.com/watch?v=ry2g6_aHpzw))

### `DB-209` — sentinel_networking_epoll (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER point Redis Sentinel at a Kubernetes ClusterIP service endpoint that can surface socket EPOLLERR without resetting errored connections.
- **WHEN:** Running Redis Sentinel (e.g., Redis 6.0.7 in Kubernetes redis-ha deployments) connected to a ClusterIP announce endpoint on port 6379.
- **WHY:** When ClusterIP-backed sockets enter an error state, epoll_pwait immediately emits EPOLLERR on those file descriptors and Sentinel retries recvfrom() returning -1 EAGAIN over 100 times per second in a tight non-blocking loop, saturating CPU at 100% even across Redis restarts.
- **PROOF:** redis/redis#9956: strace showed repeating epoll_pwait returning EPOLLERR on sockets 10 and 11 (pointing to redis-cluster-announce ClusterIP:6379) followed by recvfrom() = -1 EAGAIN >100x/sec, pinning Sentinel at 100% CPU. ([source](https://github.com/redis/redis/issues/9956))

### `DB-084` — consensus_cluster_sizing (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:tla_dst_chaos`)
- **DON'T:** Do not deploy an even number of nodes (such as 4 nodes) in a majority-quorum consensus cluster like etcd or ZooKeeper.
- **WHEN:** Provisioning nodes for a Raft, Paxos, etcd, or ZooKeeper cluster where quorum requires floor(n / 2) + 1 votes.
- **WHY:** Moving from 3 to 4 nodes raises the majority quorum from 2 to 3, which still tolerates only 1 node crash (4 - 3 = 1) while imposing higher replication write latency and extra node cost for zero additional fault tolerance.
- **PROOF:** "Distributed Locks, Quorum & Raft/Paxos Consensus | System Design #15" computes majority quorum floor(n/2)+1 for 3 nodes (quorum 2, 1 crash) vs 4 nodes (quorum 3, still 1 crash), explaining why production etcd and ZooKeeper clusters strictly use odd sizes (3, 5). ([source](https://www.youtube.com/watch?v=x92VOm5bhuw))

### `DB-087` — postgresql_query_observability (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:sql_db_repro`)
- **DON'T:** Do not send SQL SELECT queries with tens of thousands of varying inline literal constants (e.g., 49,888 vs. 50,001 comma-separated values of mixed inferred types) when `pg_stat_statements` is active; pass a single array (`IN array`) instead.
- **WHEN:** When running high-throughput PostgreSQL queries with tens of thousands of parameters (especially after avoiding bind variables in favor of constants) while `pg_stat_statements` is collecting.
- **WHY:** Each distinct literal count and Postgres-inferred constant type (`int`, `real`, etc.) creates a separate entry in `pg_stat_statements`, rapidly filling its hash table and forcing frequent garbage collection; during garbage collection, everything freezes—including Patroni's 2-second heartbeat—causing unprovoked primary failovers.
- **PROOF:** Henrietta Dombrovskaya at PGConf.EU 2026 ("Postgres On-Call Confessions: Worst Practices 101") traced random trading-firm Patroni failovers to ~50,000-literal queries of varying lengths/types flooding `pg_stat_statements` and triggering freezing hash-table GC, noting `IN array` collapses it into one statement. ([source](https://www.youtube.com/watch?v=ry2g6_aHpzw))

### `DB-097` — pg_add_column_breaks_positional_sql (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:sql_db_repro`)
- **DON'T:** DO NOT add columns to an existing table while active clients execute SELECT * queries with strict row-shape decoders or positional INSERTs.
- **WHEN:** Running ALTER TABLE ... ADD COLUMN during rolling deployments where existing clients issue SELECT * or column-omitted positional INSERTs.
- **WHY:** Appending a column alters the arity and tuple layout returned by SELECT * and shifts expected column counts, causing positional INSERT statements without explicit column lists and strict positional result decoders in older clients to error immediately.
- **PROOF:** Squawk rule 'ban-add-column' ('alter table accounts add column status text' breaks SELECT * shape and positional inserts from existing clients). ([source](https://github.com/sbdchd/squawk/blob/master/docs/docs/ban-add-column.md))

### `DB-098` — pg_composite_attribute_breaks_positional_io (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:sql_db_repro`)
- **DON'T:** NEVER add an attribute to an existing PostgreSQL composite type while older clients still read or pass positional composite values.
- **WHEN:** Executing ALTER TYPE ... ADD ATTRIBUTE on a composite type actively consumed by existing database clients.
- **WHY:** Adding an attribute mutates the composite tuple structure returned by queries and expected by positional ROW/composite inputs, breaking existing client serializers and deserializers that rely on fixed field count or order.
- **PROOF:** Squawk rule 'ban-add-composite-attribute' ('alter type address add attribute street text' breaks positional composite input and existing client decoders). ([source](https://github.com/sbdchd/squawk/blob/master/docs/docs/ban-add-composite-attribute.md))

### `DB-099` — pg_enum_add_value_breaks_clients (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:sql_db_repro`)
- **DON'T:** DO NOT add a new variant to a PostgreSQL ENUM type before every deployed reader has been updated to handle the new value.
- **WHEN:** Running ALTER TYPE ... ADD VALUE on a PostgreSQL enum type during zero-downtime or multi-version application deployments.
- **WHY:** Once rows or queries emit the newly added enum label, older application binaries that enforce exhaustive enum parsing or switch statements will fail to deserialize or process records containing the unrecognized variant.
- **PROOF:** Squawk rule 'ban-add-enum-value' ('alter type mood add value happy' can reach existing clients that do not handle it). ([source](https://github.com/sbdchd/squawk/blob/master/docs/docs/ban-add-enum-value.md))

### `DB-100` — pg_alter_identity_breaks_inserts (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:sql_db_repro`)
- **DON'T:** DO NOT alter a column's IDENTITY specification (such as ADD GENERATED ALWAYS AS IDENTITY) before verifying and updating all live client INSERT patterns.
- **WHEN:** Modifying an existing column's identity generation mode on a table receiving INSERT traffic from older application instances.
- **WHY:** Changing identity rules alters whether PostgreSQL accepts or requires explicit values versus auto-generating them—for example, GENERATED ALWAYS rejects explicit client-supplied IDs unless OVERRIDING SYSTEM VALUE is passed—causing live INSERT statements to fail.
- **PROOF:** Squawk rule 'ban-alter-identity' ('alter table t alter column id add generated always as identity' causes inserts with explicit or omitted values to fail). ([source](https://github.com/sbdchd/squawk/blob/master/docs/docs/ban-alter-identity.md))

### `DB-108` — pg_replica_trigger_silent_side_effect_loss (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:sql_db_repro`)
- **DON'T:** DO NOT switch a table trigger or rule to ENABLE REPLICA or disable it while normal application sessions rely on its write side effects.
- **WHEN:** When executing ALTER TABLE ... DISABLE TRIGGER, ENABLE REPLICA TRIGGER, or ENABLE REPLICA RULE against tables with active application writes.
- **WHY:** ENABLE REPLICA TRIGGER and ENABLE REPLICA RULE stop the trigger or rule from firing on normal application writes, silently dropping side effects expected by existing or earlier application revisions or triggering enforcement errors.
- **PROOF:** Squawk rule ban-disable-trigger: ENABLE REPLICA TRIGGER / RULE behavior on normal application writes ([source](https://github.com/sbdchd/squawk/blob/master/docs/docs/ban-disable-trigger.md))

### `DB-121` — pg_silent_trigger_invariant_loss (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:sql_db_repro`)
- **DON'T:** NEVER drop a PostgreSQL trigger before all application clients stop relying on its side effects, even if queries continue succeeding without errors.
- **WHEN:** When removing PostgreSQL triggers that populate derived columns (such as updated_at) or append audit rows during DML statements.
- **WHY:** Dropping a trigger raises no SQL errors for existing INSERT/UPDATE/DELETE callers, so the application continues reporting successful writes while silently failing to maintain updated_at timestamps or silently dropping audit trail rows.
- **PROOF:** Squawk rule ban-drop-trigger documenting silent behavioral loss where updates stop setting updated_at or writing audit rows without raising client errors. ([source](https://github.com/sbdchd/squawk/blob/master/docs/docs/ban-drop-trigger.md))

### `DB-123` — pg_alter_set_schema_rollback_trap (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:sql_db_repro`)
- **DON'T:** NEVER relocate a table, foreign table, procedure, or routine with ALTER ... SET SCHEMA while any running or rollback-eligible app revision uses the old schema-qualified name.
- **WHEN:** When moving database objects between schemas (such as public.t to s.t) while older or rollback-eligible application revisions remain deployable.
- **WHY:** Active and rolled-back application revisions continue referencing the old schema-qualified identifier (e.g., public.t), and rolling back the application deployment does not move the database object back to its previous schema, causing persistent query failures.
- **PROOF:** Squawk rule ban-set-schema demonstrating ALTER TABLE t SET SCHEMA s breaking public.t queries across active and rolled-back application revisions. ([source](https://github.com/sbdchd/squawk/blob/master/docs/docs/ban-set-schema.md))

### `DB-148` — sql_server_temp_tables (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:sql_db_repro`)
- **DON'T:** NEVER execute ALTER TABLE on a local #temporary table inside a stored procedure on unpatched SQL Server 2008 R2 with lock partitioning
- **WHEN:** Concurrent sessions invoke a stored procedure that runs ALTER TABLE and DML on a #temporary table on SQL Server 2008 R2 prior to SP2 Cumulative Update 4 with lock partitioning enabled
- **WHY:** A lock-partitioning engine bug causes separate SPIDs' local #temp table instances to collide on the same object ID, resulting in one SPID holding an IX lock during DML while another holds a Sch-M lock for ALTER TABLE and deadlocking on a resource presumed session-private.
- **PROOF:** dba.SE thread "Deadlocks From Locks on Same Temporary Tables In Different Processes" showing SPID 63 (IX) and SPID 72 (Sch-M) deadlocking on object ID 455743580, fixed in SQL Server 2008 R2 SP2 CU4 ([source](https://dba.stackexchange.com/questions/30477/deadlocks-from-locks-on-same-temporary-tables-in-different-processes))

### `DB-152` — sql_server_isolation_levels (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:sql_db_repro`)
- **DON'T:** NEVER use READ UNCOMMITTED or WITH (NOLOCK) in production application code to eliminate lock blocking
- **WHEN:** Application queries read large, actively modified tables in SQL Server using READ UNCOMMITTED or NOLOCK hints instead of row-versioning isolation
- **WHY:** Beyond reading uncommitted dirty data, allocation-order scans under NOLOCK on concurrently modified large tables silently skip existing rows or return the same row twice as pages split and move, returning corrupted result sets to application callers.
- **PROOF:** dba.SE thread "Best situation to use READ UNCOMMITTED isolation level" documenting production procs returning wrong results via missed or duplicated rows during allocation-order scans ([source](https://dba.stackexchange.com/questions/206485/best-situation-to-use-read-uncommitted-isolation-level))

### `DB-153` — sql_server_index_deadlocks (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:sql_db_repro`)
- **DON'T:** NEVER run concurrent UPDATEs on indexed columns alongside non-covering SELECTs that trigger RID or bookmark lookups under READ COMMITTED
- **WHEN:** A heap or non-clustered-indexed table under READ COMMITTED experiences concurrent UPDATEs on an indexed column and SELECTs returning unindexed columns via that index
- **WHY:** The UPDATE acquires an X lock on the base table first and then an X lock on the nonclustered index, whereas the SELECT acquires an S lock on the nonclustered index first and then requests an S lock on the base table for the RID/bookmark lookup, creating an inverse-order conversion deadlock on a single table.
- **PROOF:** dba.SE thread "SQL Server Index Update Deadlock" where a 26-column SELECT with a RID lookup deadlocked against an UPDATE modifying an indexed column ([source](https://dba.stackexchange.com/questions/87688/sql-server-index-update-deadlock))

### `DB-158` — sql_dialect_compatibility (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:sql_db_repro`)
- **DON'T:** DO NOT use unquoted TRUE or FALSE boolean keywords in SQL targeting SQLite versions older than 3.23.0.
- **WHEN:** Running SQL queries or schema scripts containing TRUE or FALSE literals on SQLite builds released before version 3.23.0 (2018-04-02).
- **WHY:** SQLite has no separate BOOLEAN datatype and only added recognition of TRUE and FALSE keywords as aliases for integer values 1 and 0 in version 3.23.0, so older SQLite engines do not recognize TRUE and FALSE as boolean literals.
- **PROOF:** SQLite Quirks §3.1 (TRUE and FALSE keyword aliases introduced in SQLite 3.23.0 on 2018-04-02) ([source](https://www.sqlite.org/quirks.html))

### `DB-159` — datatype_representation (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:sql_db_repro`)
- **DON'T:** DO NOT assume SQLite stores or enforces a distinct BOOLEAN datatype separate from integer values 1 and 0.
- **WHEN:** Porting schemas, ORMs, or application validation from SQL databases with native BOOLEAN types into SQLite.
- **WHY:** SQLite lacks a separate BOOLEAN datatype and normally represents TRUE and FALSE as integers 1 and 0, meaning callers or serialization layers expecting a distinct boolean storage type encounter integer values instead.
- **PROOF:** SQLite Quirks §3.1 ("No Separate BOOLEAN Datatype": TRUE and FALSE represented as integers 1 and 0) ([source](https://www.sqlite.org/quirks.html))

### `DB-160` — schema_type_enforcement (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:sql_db_repro`)
- **DON'T:** DO NOT omit column datatypes in SQLite CREATE TABLE definitions if downstream consumers require typed columns.
- **WHEN:** Creating SQLite tables with untyped column lists such as CREATE TABLE t1(a,b,c,d); without explicit datatypes.
- **WHY:** Because SQLite treats column datatypes as optional, columns declared without a datatype have no type assigned at all, allowing any value of any type to be stored in those columns without constraint.
- **PROOF:** SQLite Quirks §3.3 ("The datatype is optional", CREATE TABLE t1(a,b,c,d);) ([source](https://www.sqlite.org/quirks.html))

### `DB-169` — semistructured_variant_column_reads (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:sql_db_repro`)
- **DON'T:** DO NOT read a Variant column bare or via ::Type cast when only one subcolumn branch is needed or variant types lack a common supertype.
- **WHEN:** When querying ClickHouse Variant(T1, T2, ...) columns serialized as separate option streams plus a discriminator stream.
- **WHY:** Accessing the column bare resolves the least common type of all variant types and throws an exception if none exists, while ::Type casting reads every variant subcolumn stream and converts values instead of reading only the target stream as Nullable via tuple-like c.Type access.
- **PROOF:** ClickHouse/ClickHouse#54864 (RFC: Semistructured Columns, Section 2) ([source](https://github.com/ClickHouse/ClickHouse/issues/54864))

### `DB-170` — semistructured_merge_type_coercion (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:sql_db_repro`)
- **DON'T:** NEVER expect background MergeTree merges to unify or convert conflicting data types stored inside JSON or Variant subcolumns.
- **WHEN:** When inserting heterogeneous JSON paths or mixed types into JSON or Variant columns across multiple MergeTree parts.
- **WHY:** Different types inside variants are never converted during part merges; merges only extend the variant data types by collecting more observed types, leaving all type conversion strictly to INSERT and SELECT execution.
- **PROOF:** ClickHouse/ClickHouse#54864 (RFC: Semistructured Columns, Section 3) ([source](https://github.com/ClickHouse/ClickHouse/issues/54864))

### `DB-172` — mvcc_mergetree_part_versioning (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:sql_db_repro`)
- **DON'T:** NEVER allow background merges or mutations to overlap source part sets with active transactions or target uncommitted future parts.
- **WHEN:** When operating part-level MVCC transactions (mintid/maxtid) with Snapshot Isolation on MergeTree tables alongside ALTERs and background merges.
- **WHY:** Snapshot Isolation requires forbidding concurrent merging or mutating operations with overlapping source part sets to uphold transactional ALTER conflict guarantees, and forbidding merges/mutations on future parts because creation of a future part can still be rolled back.
- **PROOF:** ClickHouse/ClickHouse#22086 ([RFC] Limited support for transactions in MergeTree tables) ([source](https://github.com/ClickHouse/ClickHouse/issues/22086))

### `DB-174` — mergetree_transaction_query_scope (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:sql_db_repro`)
- **DON'T:** DO NOT execute non-transactional queries inside an active MergeTree transaction block expecting automatic out-of-band execution.
- **WHEN:** When running queries inside an explicit MVCC transaction whose Context carries a transaction ID (tid) for supported SELECT and INSERT operations.
- **WHY:** Part-level MVCC visibility via mintid/maxtid only covers supported transactional operations (such as SELECT and INSERT), so attempting to execute any non-transactional query inside the transaction throws an exception.
- **PROOF:** ClickHouse/ClickHouse#22086 ([RFC] Limited support for transactions in MergeTree tables) ([source](https://github.com/ClickHouse/ClickHouse/issues/22086))

### `DB-176` — lightweight_delete_masks (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:sql_db_repro`)
- **DON'T:** DO NOT use MergeTree Lightweight DELETE (delete-masks) for frequent OLTP-rate row updates and deletes.
- **WHEN:** When designing workloads that perform frequent row-level mutations on MergeTree tables using delete-mask Lightweight DELETE.
- **WHY:** Using delete-masks makes mutations lighter than full part rewrites, yet it explicitly does not enable frequent OLTP-style UPDATE/DELETE workloads on MergeTree storage.
- **PROOF:** ClickHouse/ClickHouse#32513 (Roadmap 2022: Lightweight DELETE) ([source](https://github.com/ClickHouse/ClickHouse/issues/32513))

### `DB-177` — query_connection_loss_cancellation (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:sql_db_repro`)
- **DON'T:** DO NOT run long-running interactive INSERT ... SELECT queries from fragile client connections expecting execution to survive disconnect by default.
- **WHEN:** When executing long-running INSERT ... SELECT over an interactive session prior to ClickHouse 26.8 or without background-finish enabled.
- **WHY:** ClickHouse attempts to send progress packets or read incoming cancellation packets over the client socket, catches a connection-loss exception, and terminates the query; even with background continuation, SELECT queries returning rows or INSERTs requiring client data cannot continue after disconnect.
- **PROOF:** ClickHouse/ClickHouse#49683 (resolved by #112816 in 26.8.1.1697) ([source](https://github.com/ClickHouse/ClickHouse/issues/49683))

### `DB-178` — refreshable_materialized_views (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:sql_db_repro`)
- **DON'T:** DO NOT use Refreshable Materialized Views for incremental time-partition imports, multi-query batch jobs, or cluster-coordinated scheduling.
- **WHEN:** When automating periodic data transformations using CREATE MATERIALIZED VIEW ... REFRESH schedules in ClickHouse.
- **WHY:** Refreshable Materialized Views run a single query and atomically replace the target table, explicitly excluding incremental partition-by-time imports, multi-query batch jobs, and cluster-wide job coordination; additionally, aligned schedules without RANDOMIZE FOR jitter risk DoSing upstream data sources.
- **PROOF:** ClickHouse/ClickHouse#33919 (Refreshable Materialized Views RFC, Out of scope & Proposed solution) ([source](https://github.com/ClickHouse/ClickHouse/issues/33919))

### `DB-179` — promql_range_vector_execution (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:sql_db_repro`)
- **DON'T:** DO NOT translate PromQL rate() or increase() over columnar ClickHouse storage as unordered SQL aggregation.
- **WHEN:** When querying or implementing PromQL rate and increase functions over time-series data stored in ClickHouse tables.
- **WHY:** Functions such as rate and increase operate on potentially huge range-vectors and depend on the order of elements inside each range-vector, breaking naive unordered columnar aggregation and requiring ordered series handling plus fingerprint/tag-index table separation.
- **PROOF:** ClickHouse/ClickHouse#57545 (Support for PromQL) ([source](https://github.com/ClickHouse/ClickHouse/issues/57545))

### `DB-180` — final_clause_index_pruning (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:sql_db_repro`)
- **DON'T:** DO NOT assume PREWHERE or secondary indices are applied alongside the FINAL clause on ClickHouse versions prior to the 2025 Roadmap fixes.
- **WHEN:** When querying deduplicating or collapsing MergeTree tables using SELECT ... FINAL combined with PREWHERE or secondary data-skipping indices on releases before #70210 and #70292.
- **WHY:** Support for PREWHERE with FINAL (#70210) and secondary indices with FINAL (#70292) was only introduced in the 2025 Roadmap cycle, so earlier versions do not leverage PREWHERE or secondary index filtering when FINAL is specified.
- **PROOF:** ClickHouse/ClickHouse#74046 (Roadmap 2025: #70210 PREWHERE with FINAL, #70292 secondary indices with FINAL) ([source](https://github.com/ClickHouse/ClickHouse/issues/74046))

### `DB-194` — sql_aggregation_sampling_order (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:sql_db_repro`)
- **DON'T:** DO NOT append USING SAMPLE after GROUP BY in DuckDB expecting post-aggregation sampling equivalent to LIMIT
- **WHEN:** Executing DuckDB aggregate queries that combine GROUP BY (including GROUP BY ()) with a trailing USING SAMPLE N clause
- **WHY:** Despite syntactic placement after GROUP BY and before LIMIT, DuckDB semantically evaluates USING SAMPLE before GROUP BY in single-table queries (FROM -> USING SAMPLE -> WHERE -> GROUP BY -> LIMIT), causing aggregates like sum() to run over only the sampled subset and emit random partial results.
- **PROOF:** duckdb/duckdb#10988 (reproduced): FROM df SELECT sum(df.i) GROUP BY () USING SAMPLE 1 on range(10) produces random outputs from sampled rows rather than the full-table sum returned by LIMIT 1. ([source](https://github.com/duckdb/duckdb/issues/10988))

### `DB-196` — wal_syscall_observability (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:tla_dst_chaos`)
- **DON'T:** DO NOT equate normal WAL fsync latency metrics with healthy WAL I/O while diagnosing Raft leader instability or BoltDB commit spikes.
- **WHEN:** Raft/WAL storage engines instrumented only for fsync duration when experiencing frequent leader changes and multi-second BoltDB commit stalls.
- **WHY:** The write() syscall inside WAL encoder.encode precedes fsync() and can stall for seconds due to Linux kernel or filesystem bugs while WAL fsync metrics stay normal (<=70ms) and goroutine CPU appears idle, hiding the exact I/O stall starving Raft heartbeats.
- **PROOF:** etcd-io/etcd#17615 (BoltDB commits spiked up to 4s and triggered constant leader changes while WAL fsync never exceeded 70ms; biolatency/ext4slower traced the stall to a kernel write() syscall bug fixed by kernel upgrade). ([source](https://github.com/etcd-io/etcd/issues/17615))

### `DB-200` — quorum_loss_offline_recovery (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:tla_dst_chaos`)
- **DON'T:** DO NOT attempt online etcdctl membership repairs or blindly run --force-new-cluster on an arbitrary survivor after irreparable majority quorum loss.
- **WHEN:** Disasters where a majority of Raft voting members are permanently destroyed (e.g., 3 of 5 nodes lost) leaving multiple survivors.
- **WHY:** Online etcdctl commands require Raft quorum and fail permanently when a majority is gone, while invoking --force-new-cluster on one of multiple remaining survivors without inspecting stored revisions via etcdutl snapshot status risks electing a stale node and discarding committed writes held by another survivor.
- **PROOF:** etcd-io/etcd#17638 (documents why online recovery procedures fail after permanent majority loss and why 2-of-5 survivor recovery requires offline revision inspection via etcdutl snapshot status and offline dataDir membership edits). ([source](https://github.com/etcd-io/etcd/issues/17638))

### `DB-207` — watch_liveness_failover (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:tla_dst_chaos`)
- **DON'T:** DO NOT rely on default etcd v3 watches to time out and surface an error when an endpoint freezes or loses connectivity silently.
- **WHEN:** Running ETCDCTL_API=3 etcdctl watch (or default v3 watch streams) against an etcd server that becomes unresponsive (e.g. SIGSTOP) without closing the socket.
- **WHY:** When the server process is frozen via SIGSTOP or suffers complete silent connectivity loss without failing the stream, the watch blocks indefinitely instead of timing out, preventing callers from propagating errors and retrying against healthy endpoints.
- **PROOF:** etcd-io/etcd#8980: Running ETCDCTL_API=3 etcdctl watch --prefix "" and sending SIGSTOP to etcd causes the watch to block forever instead of failing after a timeout. ([source](https://github.com/etcd-io/etcd/issues/8980))

### `DB-214` — streams_consumer_trimming (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:sql_db_repro`)
- **DON'T:** DO NOT rely on plain XTRIM to prune Redis Streams when multiple consumer groups require guaranteed delivery before message deletion.
- **WHEN:** Operating Redis Streams with multiple consumer groups where unacknowledged entries must persist while stream memory stays bounded.
- **WHY:** XTRIM has no built-in mode to delete only entries acknowledged by all consumer groups; naive count-based trimming risks deleting entries still unacknowledged by lagging groups, while skipping trimming lets the stream grow unbounded unless custom Lua logic checks group state.
- **PROOF:** redis/redis#5774 ("Feature Request: XTRIM option that deletes all messages already acknowledged by all groups"): operators must write custom Lua scripts to avoid unbounded stream growth or premature deletion of unacknowledged messages. ([source](https://github.com/redis/redis/issues/5774))

### `DB-220` — lua_script_parameterization (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:sql_db_repro`)
- **DON'T:** NEVER interpolate dynamic keys or argument values into Lua script strings on the client before calling EVAL.
- **WHEN:** Invoking parameterized Redis Lua logic from application clients where key names or runtime inputs vary per request.
- **WHY:** Rendering script text on the client instead of passing parameters through KEYS and ARGV creates distinct script bodies per request, forcing inefficient repeated EVAL calls or fragile EVALSHA/EVAL fallback logic instead of reusable server-side parameterization.
- **PROOF:** redis/redis#8693 notes that 'EVAL inadvertently promotes the wrong pattern of rendering scripts on the client side instead of using KEYS and ARGV' and forces clients into inefficient EVAL-only execution or complex EVALSHA fallback logic. ([source](https://github.com/redis/redis/issues/8693))

### `DB-223` — managed_postgres_role_bootstrapping (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:sql_db_repro`)
- **DON'T:** NEVER run stock Supabase init-db or migration scripts unmodified against an AWS RDS PostgreSQL instance.
- **WHEN:** Self-hosting Supabase middleware decoupled onto AWS RDS PostgreSQL (e.g., RDS Postgres 15.2) using the default RDS postgres primary user.
- **WHY:** AWS RDS restricts the default postgres master role from holding SUPERUSER or REPLICATION privileges, so init scripts executing ALTER USER supabase_admin WITH SUPERUSER CREATEDB CREATEROLE REPLICATION BYPASSRLS fail with "ERROR: must be superuser to alter superuser roles or change superuser attribute", and extensions like pgjwt cannot install via normal superuser paths and require AWS Trusted Language Extensions.
- **PROOF:** supabase/postgres#657 (AWS RDS PostgreSQL 15.2 init-db failure during Helicone docker-compose setup) ([source](https://github.com/supabase/postgres/issues/657))

### `DB-224` — container_init_socket_authentication (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:sql_db_repro`)
- **DON'T:** NEVER override POSTGRES_USER to a non-postgres username when launching the supabase/postgres Docker image.
- **WHEN:** Starting a fresh supabase/postgres container with -e POSTGRES_USER=<custom> and -e POSTGRES_DB=<custom> during container initialization.
- **WHY:** Container bootstrap scripts run as the OS user postgres and connect over the local Unix socket /var/run/postgresql/.s.PGSQL.5432, where pg_hba.conf line 83 enforces "local all all peer". Because the requested database user does not match the authenticated OS user postgres, Postgres rejects the connection with FATAL: Peer authentication failed and the container exits with status 2.
- **PROOF:** supabase/postgres#679 (FATAL: Peer authentication failed for user "custom", exit status 2) ([source](https://github.com/supabase/postgres/issues/679))

### `DB-227` — extension_key_script_boot_failure (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:sql_db_repro`)
- **DON'T:** NEVER boot supabase/postgres:15.8.1.039 or 17.0.1.035-orioledb with a custom config_file unless pgsodium_getkey exists or vault.getkey_script is overridden.
- **WHEN:** Starting supabase/postgres:15.8.1.039 or 17.0.1.035-orioledb against an existing data directory via postgres -c config_file=/etc/postgresql/postgresql.conf.
- **WHY:** During server startup, pgsodium loads its primary server secret key and immediately checks for /usr/share/postgresql/extension/pgsodium_getkey. When that script is absent from the image or unconfigured via vault.getkey_script, PostgreSQL aborts startup with FATAL: The getkey script "/usr/share/postgresql/extension/pgsodium_getkey" does not exist.
- **PROOF:** supabase/postgres#1445 (FATAL pgsodium_getkey missing on 15.8.1.039 and 17.0.1.035-orioledb while 15.8.1.034 booted) ([source](https://github.com/supabase/postgres/issues/1445))

### `DB-231` — dev_prod_collation_parity (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:sql_db_repro`)
- **DON'T:** NEVER assume CREATE COLLATION with provider = icu will succeed in hosted Supabase production merely because local supabase start tests pass.
- **WHEN:** Developing and testing PostgreSQL migrations locally via supabase start on macOS/Docker and deploying them to hosted Supabase instances.
- **WHY:** The local development Postgres build enables ICU support while hosted production Postgres was built with ICU disabled, so deterministic=false ICU collations such as "CREATE COLLATION test_icu (provider = icu, locale = 'und-u-ks-level2', deterministic = false)" pass local test suites and fail on production deployment.
- **PROOF:** supabase/postgres#489 (CREATE COLLATION provider = icu succeeds locally and errors in hosted production) ([source](https://github.com/supabase/postgres/issues/489))

### `DB-236` — cross_arch_build_parity (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:sql_db_repro`)
- **DON'T:** DO NOT rely on local supabase start CLI-bundled images or aarch64 builds to rule out PL/pgSQL SET LOCAL ROLE backend segfaults on x86_64 production images
- **WHEN:** Validating privilege-denial handling or PL/pgSQL exception paths in local CI before deploying SQL migrations or functions to a self-hosted x86_64 supabase/postgres production container.
- **WHY:** Build- and architecture-specific differences between the CLI-bundled CI image, aarch64 builds, and x86_64 `.postgres-wrapped` binaries mask backend NULL-dereference faults in subtransaction/exception contexts, letting a query that cleanly raises 42501 in CI crash the production postmaster.
- **PROOF:** supabase/postgres#2279: The exact `DO` block with `SET LOCAL ROLE` + denied `SECURITY DEFINER` call returned a clean `42501` on the CLI-bundled base image (`supabase start` CI) and on `17.6.1.063` (aarch64), while deterministically segfaulting in `17.6.1.109` (x86_64). ([source](https://github.com/supabase/postgres/issues/2279))

### `DB-237` — postgis_extension_schema_conflict (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:sql_db_repro`)
- **DON'T:** NEVER plan to enable both postgis_topology and postgis_tiger_geocoder within the same Supabase Postgres database instance
- **WHEN:** Provisioning spatial extensions on supabase/postgres (15.1.1.79 Debian or 15.6.1.96-nix-staged) where an application requires both topology modeling and TIGER geocoding in one database.
- **WHY:** Each dependent extension requires the base `postgis` extension to be installed in its own dedicated schema (`topology` for `postgis_topology` and `tiger` for `postgis_tiger_geocoder`); because `postgis` cannot simultaneously reside in two different schemas in one database, enabling both extensions creates an unresolvable schema conflict.
- **PROOF:** supabase/postgres#1060: Confirmed on both Debian-packaged `15.1.1.79` and `15.6.1.96-nix-staged` that `postgis_topology` and `postgis_tiger_geocoder` cannot coexist in the same Supabase instance due to schema conflicts. ([source](https://github.com/supabase/postgres/issues/1060))

### `DB-238` — postgis_dependent_extension_schema (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:sql_db_repro`)
- **DON'T:** DO NOT install base postgis into a mismatched schema if you intend to enable postgis_topology or postgis_tiger_geocoder in that Supabase Postgres instance
- **WHEN:** Initializing extensions on supabase/postgres (15.1.1.79 or 15.6.1.96-nix-staged) before enabling `postgis_topology` or `postgis_tiger_geocoder`.
- **WHY:** Unlike standard installations where `postgis` lives in `public` or `extensions`, these dependent extensions fail to resolve or install unless `postgis` was explicitly installed into the matching `topology` or `tiger` schema beforehand.
- **PROOF:** supabase/postgres#1060: Testing on 15.1.1.79 and 15.6.1.96-nix-staged established that `postgis_topology` only installs and works when `postgis` is in the `topology` schema, and `postgis_tiger_geocoder` only works when `postgis` is in the `tiger` schema. ([source](https://github.com/supabase/postgres/issues/1060))

### `DB-239` — container_pgdata_override (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:sql_db_repro`)
- **DON'T:** DO NOT override PGDATA via Docker environment variables to relocate the data directory or avoid mount-point root subdirectories in supabase/postgres containers
- **WHEN:** Deploying `supabase/postgres` Docker images (observed on `17.4.1.036` and across versions) with `-e PGDATA=/custom/path` or a `/pgdata` subdirectory under `/var/lib/postgresql/data`, expecting upstream `postgres:latest` behavior.
- **WHY:** The `supabase/postgres` container entrypoint ignores user-supplied `PGDATA` environment overrides and hardcodes `/var/lib/postgresql/data` as the data directory, causing immediate `FATAL` initialization/startup failures whenever the cluster is expected at another path or nested subdirectory.
- **PROOF:** supabase/postgres#1611: Running `supabase/postgres:17.4.1.036` with `-e PGDATA=/data` fails with `FATAL: data directory "/var/lib/postgresql/data" does not exist`, and `-e PGDATA=/var/lib/postgresql/data/pgdata` fails with `FATAL: "/var/lib/postgresql/data" is not a valid data directory`. ([source](https://github.com/supabase/postgres/issues/1611))

### `DB-246` — sequential_consistency_cache_staleness (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:tla_dst_chaos`)
- **DON'T:** DO NOT assume sequential consistency or PRAM session guarantees (read-your-writes, monotonic reads/writes) prevent cross-client stale reads.
- **WHEN:** When reading from multi-layer caches or sequentially consistent databases while other clients perform concurrent updates.
- **WHY:** Sequential consistency relaxes real-time ordering to client order (PRAM), allowing operations to take effect logically outside their start-to-end window—so a client can read stale cached state even after another client's write has already returned in real time.
- **PROOF:** Couchbase engineering (Assad, CBConnect21) demonstrating how Charlie's read of 4 can logically linearize before Bob's already-returned write of 5 in sequentially consistent cache systems while still satisfying PRAM session guarantees. ([source](https://www.youtube.com/watch?v=QZsM7M9hIhY))

### `DB-263` — distributed_db_isolation_testing (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:sql_db_repro`)
- **DON'T:** DO NOT treat hand-picked concurrency test suites (like `isolationtester` or Hermitage) as sufficient proof that an isolation implementation is free of serializability bugs.
- **WHEN:** Validating a database engine's Serializable Snapshot Isolation or transactional concurrency control implementation.
- **WHY:** Static, hand-crafted example suites only exercise anticipated 2-transaction patterns and miss subtle multi-transaction interleavings (such as 3 concurrent transactions mixing inserts, updates, and reads) that randomized generative history testing with dependency-graph cycle detection (`Elle`) immediately uncovers.
- **PROOF:** Jepsen analysis of PostgreSQL 12.3 (Section 3.2 & 4 Discussion) by Kyle Kingsbury, showing how PostgreSQL's `isolationtester` and Martin Kleppmann's Hermitage passed while Jepsen's generative `Elle` checker immediately exposed a 9-year-old SSI bug from 2011. ([source](https://jepsen.io/analyses/postgresql-12.3))

### `DB-269` — distributed_consistency_modeling (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:tla_dst_chaos`)
- **DON'T:** DO NOT define linearizability in terms of a loosely synchronized global clock or claim sequential consistency or serializability is the strongest guarantee.
- **WHEN:** Specifying or documenting consistency guarantees for distributed datastores and consensus-backed systems like etcd.
- **WHY:** Sequential consistency is strictly weaker than linearizability and serializability is weaker than strict serializability; defining linearizability via loosely synchronized wall clocks implies causality violations where fast-clock nodes would have to read operations that have not yet begun.
- **PROOF:** Kyle Kingsbury (Jepsen) analysis of etcd 3.4.3 ('Consistency Documentation'), flagging etcd's October 2019 documentation errors on sequential consistency, serializability, and Herlihy & Wing linearizability. ([source](https://jepsen.io/analyses/etcd-3.4.3))

### `DB-270` — etcd_transaction_constraints (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:tla_dst_chaos`)
- **DON'T:** DO NOT issue multiple writes to the same key within a single etcd 3.0 conditional transaction.
- **WHEN:** Constructing atomic multi-operation updates inside etcd 3.0's predicate/true-branch/false-branch transaction API.
- **WHY:** etcd prohibits transactions from writing to the same key more than once in a single transaction, forcing workloads that append or mutate a key multiple times in one atomic unit to fail or restructure to at most one write per key.
- **PROOF:** Kyle Kingsbury (Jepsen) analysis of etcd 3.4.3 (Section 2.3 Append), noting etcd's restriction prohibiting transactions from writing the same key multiple times. ([source](https://jepsen.io/analyses/etcd-3.4.3))

### `DB-278` — redis_multi_transaction_model (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:sql_db_repro`)
- **DON'T:** DO NOT structure Redis MULTI blocks expecting interactive reads whose results control subsequent commands within the same transaction.
- **WHEN:** Authoring multi-command atomic transactions in Redis or Redis-Raft using MULTI/EXEC rather than optimistic WATCH retries.
- **WHY:** Redis MULTI does not support interactive transactions; all queued operations only execute and realize their results at commit time (EXEC), so any application logic assuming mid-transaction read values are available prior to commit will fail.
- **PROOF:** Kyle Kingsbury (Jepsen) analysis of Redis-Raft 1b3fbf6 (Section 1 Background), explaining that Redis MULTI executes operations as a non-interactive atomic batch whose results are only realized after commit. ([source](https://jepsen.io/analyses/redis-raft-1b3fbf6))

### `DB-303` — sql_isolation_standards (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:sql_db_repro`)
- **DON'T:** NEVER treat ANSI SQL isolation level names or vendor claims of being stronger than the standard as unambiguous protection against write-skew cycles.
- **WHEN:** When selecting or porting isolation levels across SQL databases based on documentation or ANSI SQL standard compliance claims.
- **WHY:** The ANSI SQL standard admits at least two incompatible interpretations (broad Adya/Liskov vs. strict Berenson et al.), letting vendors claim stronger-than-ANSI Repeatable Read while using the strict reading that legally allows Snapshot Isolation anomalies like G2-item.
- **PROOF:** Kyle Kingsbury (aphyr) in GOTO Conferences 'Jepsen 13 • YOW! 2020' contrasts Adya & Liskov's broad formalism with Berenson et al.'s strict interpretation to explain how PostgreSQL defensively claims Repeatable Read is stronger than ANSI SQL while permitting G2-item. ([source](https://www.youtube.com/watch?v=_TD31etxb_w))

### `DB-312` — distributed_gossip_propagation (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:tla_dst_chaos`)
- **DON'T:** DO NOT send cluster topology or membership updates over a gossip protocol as single-shot messages without multi-delivery redundancy.
- **WHEN:** Implementing or configuring gossip-based state and membership propagation across database cluster nodes.
- **WHY:** Because gossip protocols lack strict precision, a single-shot broadcast can miss nodes and leave the cluster with inconsistent views of leadership or membership; repeating delivery so each node receives messages multiple times is required to ensure cluster-wide visibility.
- **PROOF:** HN practitioner majidazimi in the GoCardless PostgreSQL HA post-mortem thread on Hacker News, noting there is no precise gossip protocol and each node should receive a message multiple times to ensure everyone sees changes. ([source](https://news.ycombinator.com/item?id=15861952))

### `DB-328` — fsync_failure_recovery (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:tla_dst_chaos`)
- **DON'T:** DO NOT continue serving reads or executing in-memory fallback recovery from cached or mmap'd pages after an fsync() or msync() error.
- **WHEN:** When handling EIO or ENOSPC returns from fsync()/msync() in WAL, LSM-tree, mmap B-tree, or AOF storage engines.
- **WHY:** Linux clears page-cache dirty bits upon writeback failure, leaving unpersisted data readable in RAM/mmap while absent on disk; continuing execution desynchronizes logs, SSTables, and meta-pages, causing silent corruption or rollback on restart.
- **PROOF:** Rebello et al., "Can Applications Recover from fsync Failures?" (USENIX ATC 2020): tested PostgreSQL, LMDB, LevelDB, SQLite, and Redis and found none of the five architectures safely recovered from fsync failures without silent corruption or data loss. ([source](https://www.usenix.org/conference/atc20/presentation/rebello))

### `DB-329` — delayed_allocation_truncation (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:tla_dst_chaos`)
- **DON'T:** DO NOT omit fsync() between writing a temporary file and calling rename() over an existing target on delayed-allocation filesystems.
- **WHEN:** When implementing write-temp-and-rename file replacement patterns on ext4 or XFS mounted with default delayed allocation (delalloc).
- **WHY:** Delayed allocation defers physical block allocation and data writeback while the filesystem journal commits the rename immediately; crashing in the window between metadata commit and block allocation leaves a truncated 0-byte or NUL-filled target file.
- **PROOF:** Ext4 delayed allocation crash-consistency analysis (Ted Ts'o, thunk.org): documented that write+close+rename without fsync produces zero-length (0-byte) files after power failure on ext4/XFS when metadata journaling outruns delalloc. ([source](https://thunk.org/tytso/blog/2009/03/12/delayed-allocation-and-the-zero-length-file-problem/))

### `DB-336` — lease_expiry_race_in_locks (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:tla_dst_chaos`)
- **DON'T:** DO NOT grant a queued distributed lock upon predecessor release without atomically re-verifying that the waiter's own lease is still alive.
- **WHEN:** When implementing lock queues or watches layered on top of consensus-backed TTL leases (such as etcd concurrency locks).
- **WHY:** If a blocked waiter's lease expires while waiting for an earlier key deletion, returning lock ownership upon notification without validating the waiter's lease grants concurrent mutual exclusion in a completely healthy cluster without external faults.
- **PROOF:** Jepsen analysis of etcd 3.4.3 (jepsen.io): while KV operations remained strict-serializable under partitions and clock skew, etcd's Lock() violated mutual exclusion even in healthy clusters due to failing to re-check expired waiter leases. ([source](https://jepsen.io/analyses/etcd-3.4.3))

### `DB-340` — raft_lease_management (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:tla_dst_chaos`)
- **DON'T:** NEVER allow a lagging Raft follower to propose RequestLease transactions before catching up to the current log prefix
- **WHEN:** Implementing non-cooperative lease acquisition via Raft compare-and-swap proposals in distributed range-partitioned stores.
- **WHY:** A follower behind on its log proposes a lease CAS against an expired base that is guaranteed to fail, stalling local requests until a full Raft snapshot arrives just to inform the replica that its proposal was rejected.
- **PROOF:** cockroachdb/cockroach#81561 (referencing #37906 and #55148): Follower replicas behind on their Raft log proposed stale-base RequestLease CAS operations and blocked local requests until receiving a snapshot to discover the CAS failed. ([source](https://github.com/cockroachdb/cockroach/issues/81561))

### `DB-354` — node_drain_lifecycle (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:tla_dst_chaos`)
- **DON'T:** NEVER mark a decommissioning node permanently rejected by the cluster immediately after its last consensus range leaves without draining client connections first
- **WHEN:** Orchestrating stateful database node decommissioning while external SQL clients and load balancers maintain active sessions to the exiting node.
- **WHY:** Once the node is marked permanently removed, cluster heartbeats reject it with PermissionDenied before load-balancer readiness checks and graceful SQL connection shutdown complete, causing abrupt query failures on live traffic.
- **PROOF:** cockroachdb/cockroach#72754: Transitioning to decommissioned right after the final range migrated away caused active SQL client connections on that node to fail abruptly with PermissionDenied ('not allowed to rejoin') instead of gracefully draining via readiness probes. ([source](https://github.com/cockroachdb/cockroach/issues/72754))

### `DB-355` — membership_quorum (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:tla_dst_chaos`)
- **DON'T:** NEVER rehydrate cluster membership entries from persistent storage across upgrades without deduplicating stale member IDs that share peer addresses
- **WHEN:** Upgrading consensus software versions that migrate or reload membership metadata from an internal persistent store.
- **WHY:** Historical or superseded member records left in the store can be loaded alongside active members under distinct IDs, creating duplicate peer-URL entries that confuse cluster topology and peer routing.
- **PROOF:** etcd-io/etcd#20967: Upgrading a node from 3.5.25 to 3.6.6 recovered duplicate members from the store with distinct member IDs (e.g., fc2bc6ba22cf8949 and 2c242739ba404a36) pointing to the exact same peer URL (https://node1:2380). ([source](https://github.com/etcd-io/etcd/issues/20967))

### `DB-359` — stream_processing_transactions (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:tla_dst_chaos`)
- **DON'T:** DO NOT allow dynamically scaled or multiple active Kafka producer instances to share the same static transactional.id.
- **WHEN:** When running horizontally scaled stateless workers or rolling-restarted pods using Kafka transactional producers.
- **WHY:** The Kafka Transaction Coordinator uses transactional.id solely to fence zombie producers by bumping the producer epoch; two live instances sharing an ID continuously bump epochs against each other, triggering fatal ProducerFencedException crashes and halting throughput.
- **PROOF:** KIP-98 transaction specification (Strimzi/Kafka docs) mandates a static, partition-mapped unique transactional.id per producer instance because epoch bumping treats any prior active instance with the same ID as a zombie. ([source](https://strimzi.io/blog/2023/05/03/kafka-transactions/))

### `DB-360` — stream_processing_transactions (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:tla_dst_chaos`)
- **DON'T:** NEVER mix long-lived or hung Kafka transactions with latency-sensitive consumers configured with isolation.level=read_committed.
- **WHEN:** When producers open multi-minute transactions or hang mid-transaction on a partition read by real-time read_committed consumers.
- **WHY:** Because Kafka preserves offset ordering for read_committed visibility, a single open uncommitted transaction blocks read_committed consumers at that offset—preventing delivery of all subsequent committed transactions on the same partition until a COMMIT or ABORT control marker lands.
- **PROOF:** KIP-98 transactional log design stalls read_committed consumers behind the first open uncommitted transaction offset, inflating consumer lag across unrelated committed batches until a COMMIT or ABORT marker arrives. ([source](https://george24601.github.io/2017/04/22/KIP-98.html))

### `DB-362` — stream_processing_transactions (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:tla_dst_chaos`)
- **DON'T:** NEVER wrap tiny single-record Kafka writes across many partitions in high-frequency transactions without accounting for marker write amplification.
- **WHEN:** When a Kafka transactional producer fans out small batches across dozens of partitions at high throughput.
- **WHY:** Each transaction incurs coordination writes to the __transaction_state topic and forces brokers to append COMMIT or ABORT control markers into every touched partition log, multiplying write amplification and end-to-end latency compared to non-transactional writes.
- **PROOF:** Conduktor KIP-98 architectural analysis shows every Kafka transaction writes COMMIT/ABORT control markers to every involved partition plus state transitions to __transaction_state, creating write amplification and latency overhead on small multi-partition batches. ([source](https://www.conduktor.io/glossary/kafka-transactions-deep-dive))

### `DB-366` — journaling_vs_cow_barriers (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:tla_dst_chaos`)
- **DON'T:** DO NOT conflate metadata-journaling (ext4/XFS) and CoW B-tree (btrfs) crash recovery semantics for multi-structure writes
- **WHEN:** Reasoning about partial write persistence across inodes, data blocks, and allocation bitmaps on ext4, XFS, or btrfs
- **WHY:** Metadata journaling logs structural updates separately from data blocks unless ordered, whereas CoW B-trees atomically swap roots; assuming one model's barrier behavior on the other leaves corrupted on-disk state.
- **PROOF:** Pillai et al. (OSDI '14) and B3/CrashMonkey (OSDI '18) analyses of metadata journaling vs CoW crash states across inodes and bitmaps ([source](https://arxiv.org/html/1810.02904v1))

### `DB-371` — query_semantics_and_filtering (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:sql_db_repro`)
- **DON'T:** NEVER use 0 as a meaningful tenant, category, ledger, code, or secondary identifier if you need to filter for that value via QueryFilter or AccountFilter.
- **WHEN:** When mapping domain enums, external IDs, or ledger codes onto TigerBeetle's fixed-width unsigned filterable fields.
- **WHY:** QueryFilter and AccountFilter overload zero as "disable this filter predicate" rather than "match records whose field equals zero". Consequently, any account or transfer carrying 0 in user_data_128, user_data_64, user_data_32, ledger, or code can never be selectively queried by that field; only non-zero values are filterable.
- **PROOF:** docs/reference/query-filter.md (sections "user_data_128", "ledger", "code") and docs/reference/transfer.md (section "user_data_128") ([source](https://github.com/tigerbeetle/tigerbeetle/blob/main/docs/reference/query-filter.md))

### `DB-373` — two_phase_and_balancing_transfers (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:sql_db_repro`)
- **DON'T:** DO NOT set a nonzero timeout on an imported pending transfer (flags.imported | flags.pending) or rely on automatic expiration to release historical holds.
- **WHEN:** When migrating unresolved two-phase holds or escrow authorizations into TigerBeetle using historical import batches.
- **WHY:** Because imported transfers carry user-defined timestamps rather than cluster-clock timestamps, TigerBeetle rejects any nonzero timeout on imported pending transfers and never auto-expires them. Migrated pending holds remain locked in debits_pending and credits_pending indefinitely until the application explicitly issues manual post_pending_transfer or void_pending_transfer calls.
- **PROOF:** docs/reference/requests/create_transfers.md (pt 5) and docs/reference/transfer.md (pt 2 and pt 5) ([source](https://github.com/tigerbeetle/tigerbeetle/blob/main/docs/reference/requests/create_transfers.md))

### `DB-388` — memory_management_and_python_bridge (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:sql_db_repro`)
- **DON'T:** NEVER stream wide DataFrames (30,000+ columns) via repeated INSERT INTO ... SELECT * FROM df loops assuming memory_limit caps process RAM.
- **WHEN:** Ingesting ultra-wide matrices (such as single-cell gene expression DataFrames) in chunks from Python into an embedded columnar table.
- **WHY:** Per-column metadata, vector buffers, or allocator retention across ultra-wide DataFrame scans triggers steep RSS spikes after the first chunk that bypass the engine's configured `memory_limit` and OOM the Python process even when opening a fresh connection per chunk.
- **PROOF:** https://github.com/duckdb/duckdb/issues/16496 — Chunked inserts of 1k rows x 30k FLOAT columns (~240 MB pandas DataFrame) opening and closing `duckdb.connect('test.db')` each iteration spike memory from chunk 2 onward, ignoring `memory_limit` and exceeding the 80% memory threshold. ([source](https://github.com/duckdb/duckdb/issues/16496))

### `DB-389` — memory_management_and_spilling (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:sql_db_repro`)
- **DON'T:** DO NOT assume setting temp_directory and a memory_limit below 50% of host RAM guarantees out-of-core execution for parallel window+QUALIFY+ORDER BY queries.
- **WHEN:** Running multi-threaded partitioned window ranking combined with QUALIFY and global ORDER BY on high-core-count servers.
- **WHY:** Parallel window, filter, and sort operators can experience non-deterministic block allocation spikes that fail with OOM despite hundreds of gigabytes of free RAM, swap, and a configured spill directory, often requiring lower thread counts to complete.
- **PROOF:** https://github.com/duckdb/duckdb/issues/9880 — DuckDB 0.9.2 on a 64-CPU / 500 GB RAM GCP `n2-highmem-64` host with `threads=16`, `memory_limit='200GB'`, and `temp_directory='tmp'` fails randomly with `Out of Memory Error: Failed to allocate block of 13230080 bytes` on `row_number() OVER (...) QUALIFY ... <= 5 ORDER BY ...`. ([source](https://github.com/duckdb/duckdb/issues/9880))

### `DB-390` — remote_storage_and_attach (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:sql_db_repro`)
- **DON'T:** DO NOT assume httpfs support for s3:// Parquet or CSV scans extends to attaching native .duckdb database files directly from object storage.
- **WHEN:** Designing serverless or read-only analytics architectures that attach remote `.duckdb` database files directly over `s3://` URIs.
- **WHY:** `ATTACH` database file resolution and `httpfs` object-store capabilities are not uniformly wired across clients and versions, causing read-only `ATTACH` on `s3://` URIs to report the database as non-existent even when `httpfs` and S3 credentials are configured.
- **PROOF:** https://github.com/duckdb/duckdb/issues/10409 — In DuckDB v0.9.3-dev3121 with `httpfs` loaded and S3 credentials set, `attach 's3://bucket/path/to/test.duckdb' as test (READ_ONLY)` fails with `Catalog Error: Cannot open database "s3://bucket/path/to/test.duckdb" in read-only mode: database does not exist`. ([source](https://github.com/duckdb/duckdb/issues/10409))

### `DB-394` — redis_streams (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:sql_db_repro`)
- **DON'T:** DO NOT use count-based XADD MAXLEN trimming when retaining a Redis Stream to replay events since a periodic database backup.
- **WHEN:** Using a Redis Stream as an ordered replay log (via XREAD from a persisted last-read messageID) to hydrate staging or replica environments from backup snapshots.
- **WHY:** Traffic bursts vary message volume dramatically across days, so entry-count MAXLEN evicts entries by count rather than wall-clock age. During high-volume bursts, messages emitted after the latest backup snapshot are evicted before downstream environments can XREAD from the backup's last committed ID.
- **PROOF:** Redis issue #4450 (https://github.com/redis/redis/issues/4450): describes backup-plus-XREAD replay breaking under MAXLEN because high-volume days evict entries newer than the backup image. ([source](https://github.com/redis/redis/issues/4450))

### `DB-395` — redis_cluster_sharding (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:sql_db_repro`)
- **DON'T:** DO NOT assume {hashtag} co-location enables O(group-size) enumeration or atomic deletion of a logical key group in Redis Cluster.
- **WHEN:** Grouping related keys via Redis Cluster hash tags and planning to scan or delete an entity group efficiently.
- **WHY:** While {hashtag} pins keys to a single slot and node, Redis Cluster lacks per-hashtag secondary indexes or atomic group-deletion primitives. Discovering all keys sharing a hashtag still requires SCAN over the node's entire keyspace, degrading group enumeration and cleanup to O(N_total_keys).
- **PROOF:** Redis issue #8948 (https://github.com/redis/redis/issues/8948): notes that finding elements in a hashtag requires scanning the entire keyspace unless a secondary index or group-delete mechanism is added. ([source](https://github.com/redis/redis/issues/8948))

### `DB-396` — redis_cluster_pubsub (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:sql_db_repro`)
- **DON'T:** DO NOT rely on arbitrary wildcard PSUBSCRIBE patterns when routing Redis Cluster Pub/Sub through slot-local sharded channels.
- **WHEN:** Mitigating Redis Cluster Pub/Sub broadcast amplification by directing channel publishes to hash-slot owning nodes.
- **WHY:** PSUBSCRIBE is semantically a cross-slot operation because pattern wildcards can match channels hashing to any node in the cluster. Scoping Pub/Sub routing to slot owners breaks arbitrary PSUBSCRIBE unless patterns are restricted to a single {hash-tag} mapped to one node.
- **PROOF:** Redis issue #2672 (https://github.com/redis/redis/issues/2672): notes that redirecting clients to channel hash-slot owners breaks arbitrary PSUBSCRIBE unless patterns are constrained to a {hash-tag}. ([source](https://github.com/redis/redis/issues/2672))

### `DB-397` — redis_memory_internals (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:sql_db_repro`)
- **DON'T:** DO NOT extrapolate small sorted-set compact-encoding memory usage to large multi-million-member Redis Sorted Sets.
- **WHEN:** Capacity-planning Redis RAM for global scoring or large sorted sets exceeding compact-encoding thresholds.
- **WHY:** Large sorted sets spill out of compact encodings into a dual structure pairing a hash table with per-element skiplist node allocations, incurring heavy per-entry pointer and metadata overhead. For 1M members, standard sorted sets consume 85.7 MB (integer-like) to 111.3 MB (8-40B strings), ~40-60% above macro-node packed layouts.
- **PROOF:** Redis issue #15353 (https://github.com/redis/redis/issues/15353): benchmarks 1M-member sorted sets at 85.7 MB (integer-like) and 111.3 MB (8..40 byte strings) versus 34.4 MB and 64.7 MB with macro-node packing and checksummed hash buckets. ([source](https://github.com/redis/redis/issues/15353))

### `DB-409` — lsm_hot_partition_quorum_blast (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:tla_dst_chaos`)
- **DON'T:** NEVER route unbounded concurrent client reads for a single hot partition directly to an LSM-tree quorum datastore without an upstream consistent-hashed request-coalescing layer.
- **WHEN:** When partitioning multi-tenant chat or event streams by `(channel_id, time_bucket)` across Cassandra or ScyllaDB with quorum reads.
- **WHY:** In LSM-tree databases, writes hit append-only commit logs and memtables while reads must merge memtables and multiple on-disk SSTables; an @everyone burst on one large channel unleashes unbounded concurrent reads onto three quorum replica nodes, saturating I/O and degrading latency for unrelated partitions on those nodes.
- **PROOF:** Discord's Mar 6, 2023 architecture autopsy ("How Discord Stores Trillions of Messages"): on a 177-node Cassandra cluster, hot-partition read concurrency on large servers saturated replica nodes under quorum consistency, driving p99 read latency to 40–125 ms and compaction backlogs until Rust data services with channel-keyed consistent hashing and request coalescing plus ScyllaDB (72 nodes, 15 ms p99) isolated the traffic. ([source](https://discord.com/blog/how-discord-stores-trillions-of-messages))

### `DB-410` — lsm_tombstone_scan_timeout (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:sql_db_repro`)
- **DON'T:** DO NOT assume full-cluster token-range migrations over Cassandra/LSM stores will complete at steady scan throughput without pre-compacting tombstone-dense token ranges.
- **WHEN:** When streaming trillions of rows across token ranges during live Cassandra-to-ScyllaDB migrations or full-range scans.
- **WHY:** Even high-throughput parallel token-range readers stall completely on ranges packed with uncompacted deletion tombstones, because scanning millions of tombstones exhausts read timeouts before returning a single live row—blocking cutover at 99.9999%.
- **PROOF:** Discord's Mar 6, 2023 architecture autopsy ("How Discord Stores Trillions of Messages"): Discord's Rust migrator streamed trillions of messages at up to 3.2M/sec (cutting migration time from 3 months to 9 days), then stalled indefinitely at 99.9999% timing out on uncompacted Cassandra tombstone ranges until operators manually compacted those ranges. ([source](https://discord.com/blog/how-discord-stores-trillions-of-messages))

### `DB-411` — unscoped_scatter_gather_amplification (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:sql_db_repro`)
- **DON'T:** DO NOT deploy a horizontal SQL sharding proxy that silently falls back to full scatter-gather across all shards for high-frequency queries missing a shard key.
- **WHEN:** When building an AST-parsing routing proxy in front of horizontally sharded Postgres tables with legacy application call sites.
- **WHY:** Every scatter-gather query fans out to every physical shard simultaneously, imposing the same read load per node as an unsharded database and canceling out horizontal scaling gains unless shadow-plan analysis flags and bans unscoped queries prior to cutover.
- **PROOF:** Figma's DBProxy and shadow planning architecture (SoftwareLetters #153 & pganalyze E71): Figma logged live production query plans to Snowflake via shadow planning and restricted DBProxy's supported SQL subset to single-colo shard-keyed joins (~90% of queries), because popular unscoped queries fan out to every shard and negate horizontal sharding. ([source](https://www.softwareletters.com/p/sl-153-architecture-at-scale-2-figma-shard-postgres-with-views-first-move-the-bytes-later))

### `DB-417` — pgbouncer_transaction_pooling (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:sql_db_repro`)
- **DON'T:** NEVER run PgBouncer in transaction pooling mode with session-scoped SQL commands or mix driver SQL DEALLOCATE with PgBouncer 1.21+ protocol statement tracking
- **WHEN:** Deploying PgBouncer `pool_mode = transaction` in front of ORMs/drivers that use prepared statements, session GUCs, or advisory locks
- **WHY:** Backends rotate across clients at every COMMIT without automatic cleanup by default, while intercepting protocol-level `PQprepare` rewrites statement names server-side so driver-generated text `DEALLOCATE` or `PREPARE` commands collide or fail intermittently under load.
- **PROOF:** Crunchy Data (October 19, 2023) & MonPG engineering postmortems: in PgBouncer transaction mode, `server_reset_query_always` defaults to OFF so `DISCARD ALL` does not run between transactions—leaking `SET` GUCs, temp tables, and `pg_advisory_lock` across clients—while PgBouncer 1.21+ renames protocol-prepared statements to `PGBOUNCER_1`, causing drivers that emit SQL `DEALLOCATE <original_name>` to crash with `prepared statement does not exist`. ([source](https://www.crunchydata.com/blog/prepared-statements-in-transaction-mode-for-pgbouncer))

### `DB-427` — postgres_replication_slot_wal_bloat (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:sql_db_repro`)
- **DON'T:** NEVER decommission PostgreSQL read replicas without dropping their replication slots or enable hot_standby_feedback without bounding long standby analytical queries
- **WHEN:** Managing PostgreSQL streaming replication slots, replica teardown automation, or analytical read-replica offloading with `hot_standby_feedback`
- **WHY:** Orphaned replication slots retain WAL files without bound until primary storage fills completely, while `hot_standby_feedback` transfers standby long-query bloat risk back onto the primary by blocking VACUUM from reclaiming dead tuples and advancing `xmin`.
- **PROOF:** Fujitsu Enterprise Postgres production failure analysis: inactive PostgreSQL replication slots force the primary to retain `pg_wal` segments indefinitely until disk exhaustion halts all writes (`ERROR: could not write to file "pg_wal/...": No space left on device`), while long-running reporting queries on standbys either get canceled mid-flight (`conflict with recovery`) or—if `hot_standby_feedback` is enabled—pin the primary's `xmin` horizon and bloat live primary tables. ([source](https://www.postgresql.fastware.com/blog/5-postgresql-performance-bottlenecks))

### `DB-135` — alembic_concurrent_index_autocommit (`SCAR-S2` · `CRAFT` · `CODE-PROVABLE:sql_db_repro`)
- **DON'T:** DO NOT call Alembic op.drop_index or op.create_index inside a default migration transaction without autocommit_block and postgresql_concurrently=True.
- **WHEN:** When writing Python schema upgrade or downgrade migrations in Alembic/SQLAlchemy targeting live PostgreSQL tables.
- **WHY:** Calling op.drop_index or op.create_index without autocommit_block and postgresql_concurrently=True emits blocking DDL inside the migration transaction that acquires an ACCESS EXCLUSIVE lock and halts table reads and writes.
- **PROOF:** Squawk rule require-concurrent-index-deletion Alembic/SQLAlchemy solution: op.drop_index("email_idx", schema="app") must be replaced with with op.get_context().autocommit_block(): and postgresql_concurrently=True. ([source](https://github.com/sbdchd/squawk/blob/master/docs/docs/require-concurrent-index-deletion.md))

### `DB-143` — django_orm_non_null_migration_lock (`SCAR-S2` · `CRAFT` · `CODE-PROVABLE:sql_db_repro`)
- **DON'T:** NEVER use Django ORM auto-generated migrations to change a nullable field (null=True) into a non-nullable field (null=False) on a live PostgreSQL table.
- **WHEN:** When converting a nullable Django model column (e.g., BooleanField(null=True)) to non-nullable with a default in a zero-downtime PostgreSQL deployment.
- **WHY:** Django's auto-generated migration SQL violates zero-downtime migration rules; without SeparateDatabaseAndState and deploying the model default before adding a BEFORE INSERT NULL-replacement trigger, backfilling existing NULLs, and adding a NOT VALID check constraint, deployments risk unsafe locks or NULL writes.
- **PROOF:** Squawk web-frameworks guide for Django ORM: auto-generated SQL fails Squawk rules and must be replaced with SeparateDatabaseAndState using pre-deployed model defaults, a BEFORE INSERT trigger (null_published_trigger), backfill UPDATE, CHECK (published is not null) NOT VALID, and validation. ([source](https://github.com/sbdchd/squawk/blob/master/docs/docs/web-frameworks.md))

### `DB-154` — mysql_innodb_diagnostics (`SCAR-S2` · `CRAFT` · `CODE-PROVABLE:sql_db_repro`)
- **DON'T:** NEVER rely solely on SHOW ENGINE INNODB STATUS to capture infrequent critical deadlocks when noisy deadlocks also occur
- **WHEN:** A MySQL InnoDB instance has both a frequent low-priority deadlock and a rarer high-impact deadlock that must be diagnosed
- **WHY:** SHOW ENGINE INNODB STATUS only stores and displays the single most recent deadlock (LATEST DETECTED DEADLOCK), so every occurrence of the frequent benign deadlock overwrites the diagnostic record of the critical one unless innodb_print_all_deadlocks is enabled to write all deadlocks to the mysqld error log.
- **PROOF:** dba.SE thread "View last several innodb deadlocks" showing frequent daily deadlocks overwriting the critical deadlock in SHOW ENGINE INNODB STATUS ([source](https://dba.stackexchange.com/questions/87350/view-last-several-innodb-deadlocks))

### `DB-185` — parquet_s3_optimizer_double_scan (`SCAR-S2` · `CRAFT` · `CODE-PROVABLE:sql_db_repro`)
- **DON'T:** NEVER run unmaterialized `QUALIFY ROW_NUMBER() OVER (...) = 1` directly against wide S3-hosted Parquet tables in DuckDB 1.5.0 without isolating the scan in a `MATERIALIZED` CTE.
- **WHEN:** Querying wide (~90-column) S3-backed Parquet datasets in DuckDB 1.5.0 using top-1 deduplication via `QUALIFY ROW_NUMBER() OVER (PARTITION BY ... ORDER BY ...) = 1`.
- **WHY:** DuckDB 1.5.0's optimizer rewrites `ROW_NUMBER() ... = 1` into an `arg_max` + `HASH_GROUP_BY` -> `SEMI JOIN` plan that scans the remote Parquet files twice, and the second full-column scan bypasses range-request coalescing to issue individual HTTP GETs per column chunk per row group.
- **PROOF:** duckdb/duckdb#21348: Upgrading from DuckDB 1.4.4 to 1.5.0 on a 39-file, ~90-column S3 hive-partitioned Parquet dataset spiked S3 HTTP GETs from 81 (11.6s) to 4,214 (31.5s), whereas adding a `MATERIALIZED` CTE reduced requests to 214. ([source](https://github.com/duckdb/duckdb/issues/21348))

### `DB-186` — s3_recursive_globbing_amplification (`SCAR-S2` · `CRAFT` · `CODE-PROVABLE:sql_db_repro`)
- **DON'T:** NEVER leave `s3_allow_recursive_globbing` at its default enabled state when running hive-partitioned `QUALIFY` / `SEMI JOIN` queries over S3 Parquet prefixes in DuckDB 1.5.0.
- **WHEN:** Querying hive-partitioned Parquet layouts on S3 in DuckDB 1.5.0 where partition pruning regressions (#21347) or multi-probe plans inspect remote object keys.
- **WHY:** Recursive S3 globbing combined with hive partition pruning regressions discovers and probes excess remote Parquet files during scan planning and execution, nearly quadrupling wall-clock latency compared to disabling recursive globbing.
- **PROOF:** duckdb/duckdb#21348: Even with a `MATERIALIZED` CTE in DuckDB 1.5.0, leaving `s3_allow_recursive_globbing` enabled yielded 214 S3 GETs in 41.4s; setting `s3_allow_recursive_globbing=false` dropped requests to 82 and wall clock to 11.5s. ([source](https://github.com/duckdb/duckdb/issues/21348))

### `DB-187` — gcs_httpfs_glob_latency (`SCAR-S2` · `CRAFT` · `CODE-PROVABLE:sql_db_repro`)
- **DON'T:** NEVER rely on DuckDB's native `httpfs` `read_blob` with GCS HMAC credentials to scan multi-level wildcard glob paths across GCS Parquet buckets when throughput matters.
- **WHEN:** Reading or downloading wildcard-matched objects from Google Cloud Storage (`gs://.../pattern=*/.../*.parquet`) in Python DuckDB using `INSTALL httpfs` and `TYPE GCS` HMAC secrets.
- **WHY:** DuckDB's native `httpfs` globbing and sequential GCS HMAC fetch path incurs roughly 6x slower execution than registering `fsspec`/`gcsfs` and up to 20x slower execution than concurrent GCloud REST API transfers.
- **PROOF:** duckdb/duckdb#15140: Five iterations of `SELECT * FROM read_blob("gs://.../pattern=*/.../*.parquet")` took 496.5s (~100s/run) via `httpfs` + GCS `CREATE SECRET`, versus 84.2s (~17s/run) via `register_filesystem(filesystem("gs"))` (`fsspec`/`gcsfs`) and ~5s concurrent via GCloud REST API. ([source](https://github.com/duckdb/duckdb/issues/15140))

### `DB-188` — catalog_ddl_if_exists_type_mismatch (`SCAR-S2` · `CRAFT` · `CODE-PROVABLE:sql_db_repro`)
- **DON'T:** NEVER execute `DROP TABLE IF EXISTS <name>` in DuckDB without verifying that `<name>` is not already bound to a `VIEW` in the catalog.
- **WHEN:** Running idempotent DDL cleanup or schema-migration scripts in DuckDB where an identifier may previously have been created as a `VIEW` instead of a `TABLE`.
- **WHY:** The `IF EXISTS` guard only suppresses errors when the object name is absent from the catalog; when a catalog entry exists with a different object type (`View` vs `Table`), DuckDB throws a `CatalogException` and aborts the statement.
- **PROOF:** duckdb/duckdb#13620: Running `CREATE TABLE t1 (i integer); CREATE VIEW v1 AS SELECT * FROM t1; DROP TABLE IF EXISTS v1;` in DuckDB v1.0.1-dev2361 fails with `Catalog Error: Existing object ... is of type View, trying to replace with type Table`. ([source](https://github.com/duckdb/duckdb/issues/13620))

### `DB-189` — csv_encodings_fullwidth_corruption (`SCAR-S2` · `CRAFT` · `CODE-PROVABLE:sql_db_repro`)
- **DON'T:** NEVER ingest Windows-1251 CSV files using `read_csv(..., encoding = 'windows-1251-2000')` with the `encodings` extension without verifying delimiter tokenization and digit decoding.
- **WHEN:** Using DuckDB's `encodings` extension (`INSTALL encodings; LOAD encodings;`) to parse `cp1251` CSV files via `read_csv` with `encoding = 'windows-1251-2000'` and ASCII delimiters like `;`.
- **WHY:** The `windows-1251-2000` transcoding path maps ASCII digits and punctuation (`;`, `,`, `.`) to Unicode fullwidth codepoints before CSV delimiter detection runs, so the ASCII `delim` fails to match and every row is emitted as a single unparsed string column.
- **PROOF:** duckdb/duckdb#19267: In DuckDB v1.4.0 (via JDBC/DBeaver), loading a cp1251 CSV (`1,4;1,4;Інсуліни`) with `encodings` and `encoding='windows-1251-2000', delim=';'` decodes ASCII bytes to fullwidth Unicode (`１，４；１，４；Інсуліни`) and collapses all fields into a single column. ([source](https://github.com/duckdb/duckdb/issues/19267))

### `DB-190` — window_sort_oom_despite_temp_spill (`SCAR-S2` · `CRAFT` · `CODE-PROVABLE:sql_db_repro`)
- **DON'T:** NEVER assume setting `temp_directory`, capping `memory_limit` below 50% of host RAM, and lowering `threads` guarantees spill-safe execution for `QUALIFY row_number() OVER (...)` plus `ORDER BY` on high-core Linux servers.
- **WHEN:** Executing multi-threaded window `ROW_NUMBER()` + `QUALIFY` + `ORDER BY` materializations in DuckDB 0.9.2 on high-memory Linux instances even when `temp_directory` and conservative `memory_limit` settings are configured.
- **WHY:** Multi-threaded window partitioning and final sorting attempt large contiguous block allocations (`~13.2 MB`) that fail to spill or fall back gracefully under the buffer manager's memory accounting, triggering an OOM abort even while hundreds of gigabytes of system RAM remain unused.
- **PROOF:** duckdb/duckdb#9880: In DuckDB 0.9.2 on a 64-vCPU / 500GB RAM GCP Linux host with `SET threads TO 16`, `SET memory_limit = '200GB'`, and `SET temp_directory='tmp'`, a `CREATE TABLE ... AS SELECT ... QUALIFY row_number() OVER (PARTITION BY A, B ORDER BY C DESC) <= 5 ORDER BY A, B, D ASC` query aborted with `Out of Memory Error: Failed to allocate block of 13230080 bytes` despite 300GB free RAM. ([source](https://github.com/duckdb/duckdb/issues/9880))

### `DB-191` — csv_gzip_decompression_memory_wall (`SCAR-S2` · `CRAFT` · `CODE-PROVABLE:sql_db_repro`)
- **DON'T:** NEVER stream-convert high-compression-ratio `.csv.gz` archives to `.parquet` in DuckDB when the uncompressed CSV payload approaches or exceeds available memory.
- **WHEN:** Running compressed `.csv.gz` to `.parquet` conversion pipelines in DuckDB where the gzip file looks small on disk (e.g., 1GB) but expands 100x upon decompression.
- **WHY:** Because the conversion path reads the uncompressed CSV stream into memory rather than streaming bounded chunks end-to-end, memory consumption scales with the decompressed CSV size rather than the compressed `.csv.gz` file size and exhausts RAM.
- **PROOF:** duckdb/duckdb#2816: Converting a 1GB `.csv.gz` archive representing 100GB of uncompressed CSV into `.parquet` fails unless the uncompressed CSV size is `<<` than available RAM because the uncompressed data is buffered in memory. ([source](https://github.com/duckdb/duckdb/issues/2816))

### `DB-192` — s3_remote_database_attach_failure (`SCAR-S2` · `CRAFT` · `CODE-PROVABLE:sql_db_repro`)
- **DON'T:** NEVER assume `ATTACH 's3://bucket/path/db.duckdb' AS ... (READ_ONLY)` can directly mount a remote DuckDB database file on S3 using `httpfs` and `SET s3_*` settings.
- **WHEN:** Attempting to attach an existing `.duckdb` database file stored on Amazon S3 via `ATTACH 's3://...' (READ_ONLY)` after configuring `httpfs` session variables.
- **WHY:** The `ATTACH` storage opener fails to resolve or open the S3 URI as an existing database file in read-only mode and aborts immediately with a catalog existence error rather than mounting the remote database.
- **PROOF:** duckdb/duckdb#10409: On DuckDB v0.9.3-dev3121 with `httpfs` installed/loaded and `s3_region`/`s3_access_key_id`/`s3_secret_access_key` configured, `attach 's3://bucket/path/to/test.duckdb' as test (READ_ONLY)` fails with `Catalog Error: Cannot open database "s3://bucket/path/to/test.duckdb" in read-only mode: database does not exist`. ([source](https://github.com/duckdb/duckdb/issues/10409))

### `DB-219` — lua_script_transactions (`SCAR-S2` · `CRAFT` · `CODE-PROVABLE:sql_db_repro`)
- **DON'T:** NEVER execute Lua scripts via EVALSHA inside a MULTI transaction block.
- **WHEN:** Running atomic multi-command transactions in Redis using MULTI/EXEC with cached Lua scripts.
- **WHY:** Because traditional Redis Lua scripts are ephemeral client extensions rather than persistent, replicated server state, they can disappear by contract and cause EVALSHA inside MULTI to fail when the script is missing.
- **PROOF:** redis/redis#8693 explicitly states that 'Using EVALSHA inside MULTI is inherently risky' because Lua scripts are 'Not managed by Redis' and 'By contract, may disappear and need to be re-loaded by the client'. ([source](https://github.com/redis/redis/issues/8693))

### `DB-351` — observability_syscalls (`SCAR-S2` · `CRAFT` · `CODE-PROVABLE:tla_dst_chaos`)
- **DON'T:** NEVER instrument only fsync() latency when diagnosing WAL-induced Raft heartbeat timeouts and leader instability
- **WHEN:** Tracking storage-path latency metrics in write-ahead logs and embedded key-value engines to diagnose consensus leader flapping.
- **WHY:** Filesystem or kernel page-cache contention can stall buffered write() syscalls for seconds before fsync() is ever invoked, leaving fsync-only histograms green while Raft heartbeats time out and elections thrash.
- **PROOF:** etcd-io/etcd#17615: Cluster suffered constant leader changes and 4s boltdb commits while WAL fsync stayed <=70ms and CPU looked normal; eBPF/kernel tracing revealed stalls inside the write() syscall itself due to a Linux kernel bug. ([source](https://github.com/etcd-io/etcd/issues/17615))

### `DB-353` — membership_quorum (`SCAR-S2` · `CRAFT` · `CODE-PROVABLE:tla_dst_chaos`)
- **DON'T:** DO NOT immediately activate a newly added voting member in Raft quorum before verifying peer-URL reachability or providing an out-of-band update path
- **WHEN:** Expanding a single-node or minimal consensus cluster via synchronous voting-member addition before the new peer has joined.
- **WHY:** Increasing the voting set from 1 to 2 instantly requires 2/2 agreement; any typo or firewall block on the new peer URL immediately forfeits quorum and blocks the administrative RPC needed to correct or remove the bad peer.
- **PROOF:** etcd-io/etcd#6420: Adding a second voting member with a wrong peer URL (--peer-urls=https://localhost:22379 instead of 22380) to a 1-node cluster raises quorum from 1 to 2 immediately, bricking the cluster so even 'member update' fails with context deadline exceeded. ([source](https://github.com/etcd-io/etcd/issues/6420))

### `DB-356` — disaster_recovery_quorum (`SCAR-S2` · `CRAFT` · `CODE-PROVABLE:tla_dst_chaos`)
- **DON'T:** NEVER initiate offline quorum-loss recovery on an arbitrary surviving minority node without first comparing committed revisions across all survivors
- **WHEN:** Recovering a multi-node consensus cluster after irreparable loss of quorum where more than one minority member survives offline.
- **WHY:** Surviving minority nodes can hold different Raft/MVCC revisions; forcing a new single-member cluster or offline membership rewrite from a lagging survivor permanently discards committed writes present only on a fresher survivor.
- **PROOF:** etcd-io/etcd#17638: After permanent majority loss (e.g., 3 of 5 members destroyed), online etcdctl fails without quorum; choosing which of the 2 remaining members to continue from requires checking snapshot/store revisions first to avoid discarding newer committed data. ([source](https://github.com/etcd-io/etcd/issues/17638))

### `DB-086` — database_migrations_and_naming (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** Do not assign the same system or database name to both the old pre-migration instance and the new post-migration instance.
- **WHEN:** When provisioning a replacement database alongside an existing database during a migration and subsequent cutover/decommission.
- **WHY:** Identical names eliminate unambiguous visual and identifier separation between the retired and active environments, causing both the decommissioning engineer and IaC peer reviewers to mistake the live production system for the old one and delete production.
- **PROOF:** Speaker on the PGConf.EU 2026 panel "Postgres On-Call Confessions: Worst Practices 101" identified identical naming between old and new systems as a key contributor to deleting the wrong database during post-migration decommissioning ("Also, don't give the same names to the old system and the new. That also does not help."). ([source](https://www.youtube.com/watch?v=ry2g6_aHpzw))

### `DB-210` — cluster_nat_discovery (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT deploy Redis Cluster nodes inside Docker containers across separate hosts without explicit announce-ip and announce-port overrides.
- **WHEN:** Running multi-host containerized Redis Cluster deployments where container-internal network addresses differ from host-routable endpoints.
- **WHY:** Without announce-ip and announce-port configuration, each Dockerized Redis Cluster node advertises its private internal Docker container address to peer nodes, which is unroutable and unreachable from cluster nodes on other hosts.
- **PROOF:** redis/redis#2527 ("Redis cluster should support announce-ip & announce-port"): cross-host Dockerized Redis Cluster nodes advertise internal Docker IP addresses unreachable from other hosts. ([source](https://github.com/redis/redis/issues/2527))

### `DB-217` — lua_script_cache_management (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT deploy versioned Lua scripts into Redis without persisting every loaded SHA1 digest externally.
- **WHEN:** Upgrading or rotating Lua scripts in a long-lived Redis instance where obsolete scripts must later be audited or purged.
- **WHY:** Redis only exposes SCRIPT EXISTS <sha1> for caller-provided hashes and provides no SCRIPT LIST or SCRIPT GET command to enumerate cached SHA1 digests or inspect their script bodies, leaving unrecorded old scripts undiscoverable for selective removal.
- **PROOF:** redis/redis#3846 ("SCRIPT LIST command desirable"): without knowing a script's SHA1 ahead of time, there is no command to list cached SHA1 digests or retrieve loaded script bodies for targeted deletion. ([source](https://github.com/redis/redis/issues/3846))

### `DB-221` — lua_script_persistence (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT treat EVAL-loaded Lua scripts as durable, replicated stored procedures that clients never need to reload.
- **WHEN:** Extending Redis with server-side application logic via traditional Lua scripts instead of persistent Redis Functions.
- **WHY:** Traditional Redis Lua scripts are treated as client-side code rather than server-managed state, so by contract they are neither guaranteed persistent nor replicated and may vanish, breaking callers that omit EVALSHA-to-EVAL reload fallback.
- **PROOF:** redis/redis#8693 contrasts Lua scripts with Redis Functions, documenting that Lua scripts are 'Not managed by Redis', 'By contract, may disappear and need to be re-loaded by the client', and 'cannot be considered a way to extend Redis, like stored procedures'. ([source](https://github.com/redis/redis/issues/8693))

### `DB-307` — storage_controller_raid_isolation (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT place both halves of a RAID 1 mirror on the same disk controller or rely on hardware RAID instead of cross-controller software RAID 1 in JBOD mode.
- **WHEN:** Designing local disk redundancy for database servers using multiple HDDs and RAID 1 mirrors.
- **WHY:** If both drives of a RAID 1 mirror sit behind a single controller, a single controller failure takes down the entire mirrored array; running two separate controllers in JBOD mode and building software RAID 1 across controllers ensures one controller failure only drops half the mirror.
- **PROOF:** HN practitioner majidazimi in the GoCardless PostgreSQL HA cluster failure post-mortem discussion on Hacker News, detailing splitting HDDs across two separate controllers in JBOD mode for cross-controller software RAID 1. ([source](https://news.ycombinator.com/item?id=15861952))

### `DB-308` — storage_drive_vendor_diversity (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT populate a cross-controller RAID 1 mirror with HDDs from the same disk vendor across both controllers.
- **WHEN:** Selecting physical HDDs to pair into cross-controller software RAID 1 mirrors for database storage.
- **WHY:** Using identical drives from the same vendor across mirror pairs exposes both halves of the RAID 1 array to correlated firmware or manufacturing-batch failures, defeating controller-level redundancy when multiple drives fail around the same time.
- **PROOF:** HN practitioner majidazimi in the GoCardless PostgreSQL HA cluster failure post-mortem thread on Hacker News, specifying that all HDDs are mixed from different vendors across the two controllers. ([source](https://news.ycombinator.com/item?id=15861952))

### `DB-309` — postgres_ha_failover_drills (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER run a PostgreSQL HA cluster (such as a Pacemaker-managed stack) in production for years without executing frequent scheduled daytime failover drills (e.g., 100+ over two years).
- **WHEN:** Operating a high-availability PostgreSQL cluster (such as Pacemaker) in production over multi-year lifespans.
- **WHY:** Untested HA orchestration accumulates latent configuration and failover bugs (such as broken Pacemaker behaviors) that only surface during an unscheduled production outage; frequent scheduled daytime drills during low-traffic windows expose and eliminate broken HA tooling before customers are impacted.
- **PROOF:** HN practitioner ncmncm responding to the GoCardless two-year PostgreSQL HA cluster outage post-mortem on Hacker News, noting 100+ scheduled daytime drills would have flushed out Pacemaker failure behaviors. ([source](https://news.ycombinator.com/item?id=15861952))

### `DB-310` — ha_testbed_traffic_mirroring (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT skip failover drills out of fear of touching production without building a full-scale production testbed replaying mirrored production traffic.
- **WHEN:** Managing a critical database HA cluster where running live failover drills on production hardware is deemed too risky.
- **WHY:** Avoiding production drills without an equivalent production-scale testbed receiving mirrored traffic leaves failover paths completely unverified under realistic load, guaranteeing that your first real test of failover mechanics happens during an uncontrolled live outage.
- **PROOF:** HN practitioner ncmncm in the GoCardless PostgreSQL HA post-mortem thread on Hacker News, recommending a full-scale production testbed with mirrored traffic to run thousands of risk-free failovers over two years. ([source](https://news.ycombinator.com/item?id=15861952))

### `DB-314` — network_vs_software_failover_design (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT choose floating-IP database failover under the assumption that it is easier to deploy or operate than pure software cluster discovery.
- **WHEN:** Selecting between network-level floating IPs and software-level consensus/gossip routing for database failover architecture.
- **WHY:** Floating-IP failover does not eliminate operational difficulty; it merely trades the need for an experienced distributed-systems designer for the equally demanding need for experienced network engineers to manage routing convergence and network failure modes.
- **PROOF:** HN practitioner majidazimi in the GoCardless PostgreSQL HA post-mortem thread on Hacker News, comparing floating-IP vs. software coordination complexity and expertise requirements. ([source](https://news.ycombinator.com/item?id=15861952))

### `DB-319` — database_engine_configuration_design (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT expose internal engine sizing or flush thresholds (such as hash table memory or WAL write timing) as runtime knobs instead of compile-time constants assuming users will tune them.
- **WHEN:** When building or evolving a database management system and deciding how to parameterize internal memory or storage mechanics.
- **WHY:** Operators rarely know how to tune low-level internals for their application, yet exposed knobs accumulate indefinitely—growing PostgreSQL 5x to ~400 global knobs and MySQL 7x to ~600 knobs over 23 years—leaving users with hundreds of poorly understood parameters.
- **PROOF:** Andy Pavlo (J On The Beach 2023, 'Why Machine Learning for Automatically Optimizing Databases Doesn't Work') surveying 23 years of PostgreSQL and MySQL knob growth. ([source](https://www.youtube.com/watch?v=-p0fX1rsoxY))

### `DB-321` — postgresql_autovacuum_knob_tuning (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT model or budget PostgreSQL's tuning search space using only its ~400 global knobs while omitting per-table autovacuum settings.
- **WHEN:** When tuning PostgreSQL workloads whose schemas contain multiple individual tables requiring garbage collection tuning.
- **WHY:** PostgreSQL exposes autovacuum knobs for each individual table to control how aggressively the garbage collector runs, causing the true number of tunable configuration parameters to scale with table count well beyond the ~400 global knobs.
- **PROOF:** Andy Pavlo (J On The Beach 2023, 'Why Machine Learning for Automatically Optimizing Databases Doesn't Work') highlighting how per-table PostgreSQL autovacuum knobs expand the parameter count beyond global knobs. ([source](https://www.youtube.com/watch?v=-p0fX1rsoxY))

### `DB-330` — ssd_power_loss_semantics (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER assume commodity SSDs honoring fsync() or NVMe Flush without hardware Power Loss Protection (PLP) preserve atomicity or FTL state on power loss.
- **WHEN:** When selecting NVMe/SATA SSDs for transactional WALs, Raft logs, or distributed database metadata partitions.
- **WHY:** Drives lacking capacitor-backed PLP acknowledge flush commands while caching data or Flash Translation Layer (FTL) mapping updates in volatile DRAM; abrupt power loss causes shorn writes, out-of-order persistence, FTL corruption, or permanently dead devices.
- **PROOF:** Zheng et al., "Understanding the Robustness of SSDs under Power Fault" (USENIX FAST 2013): across >3,000 hardware power-fault cycles on 15 commodity SSDs from 5 vendors, 13 of 15 exhibited shorn writes, metadata corruption, bit flips, unserializable writes, or bricking. ([source](https://www.usenix.org/conference/fast13/technical-sessions/presentation/zheng))

### `DB-398` — redis_wire_protocol (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER rename protocol-exposed replication tokens (such as INFO and ROLE response strings) in-place without preserving backward-compatible wire outputs.
- **WHEN:** Refactoring terminology or internal identifiers across an established wire-protocol server with drop-in upgrade guarantees.
- **WHY:** Commands like INFO and ROLE emit exact role strings parsed by client drivers, failover orchestration, and monitoring tools. Renaming ~1,500 source occurrences and protocol tokens in-place breaks drop-in backward compatibility for existing clients while invalidating open PRs and private downstream forks.
- **PROOF:** Redis issue #5335 (https://github.com/redis/redis/issues/5335): notes that INFO and ROLE protocol replies depend on existing role strings and that 1500 source occurrences break PRs, private trees, and drop-in backward compatibility. ([source](https://github.com/redis/redis/issues/5335))

### `DB-211` — module_abi_arm64_crash (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT upgrade to Redis 8.6.3 with redisearch.so enabled on ARM64 hosts without verifying CPU instruction compatibility of the loaded module.
- **WHEN:** Starting Redis 8.6.3 on 64-bit ARM (ARM CNTVCT @ 54 ticks/us) with /usr/local/lib/redis/modules/redisearch.so loaded at boot.
- **WHY:** During module initialization, TracingRedisModule_Init invokes tracing_redismodule::try_init and tracing_core::callsite::register_dispatch, executing an invalid/illegal instruction (invalidFunctionWasCalled) that raises signal 4 (SIGILL, si_code 1) and aborts startup.
- **PROOF:** redis/redis#15175 ("[CRASH] redis 8.6.3 fails to start"): ARM64 startup crashes with signal 4 (si_code 1) at TracingRedisModule_Init -> tracing_redismodule::try_init -> tracing_core::callsite::register_dispatch in redisearch.so. ([source](https://github.com/redis/redis/issues/15175))

### `DB-212` — platform_rosetta_crash (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT run x86_64 Redis 6.0.9 binaries under Rosetta 2 translation on Apple Silicon M1 machines.
- **WHEN:** Starting an x86_64-compiled redis-server 6.0.9 binary (Darwin 20.1.0 x86_64) as a non-root user on Apple Silicon M1.
- **WHY:** During initial Lua subsystem execution (luaD_call), freeing memory via tiny_free_no_lock enters _platform_memset$VARIANT$Rosetta and accesses an invalid memory address (0x306018000), crashing immediately at startup with SIGSEGV (signal 11, si_code 2).
- **PROOF:** redis/redis#8062: Redis 6.0.9 Darwin x86_64 binary crashed at uptime 0s with signal 11 (si_code 2) accessing 0x306018000 in _platform_memset$VARIANT$Rosetta via tiny_free_no_lock <- luaD_call. ([source](https://github.com/redis/redis/issues/8062))

### `DB-213` — connection_auth_handshake (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT pass a single password token to HELLO AUTH or assume HELLO can substitute for CLIENT SETINFO in one connect command.
- **WHEN:** Establishing authenticated Redis 7.2+ RESP3 connections while declaring client library/name metadata or starting a MULTI pipeline.
- **WHY:** Unlike standalone AUTH, HELLO strictly requires both username and password arguments (passing only one raises ERR Syntax error in HELLO option 'AUTH'), and HELLO does not support CLIENT SETINFO while MULTI requires prior auth—forcing at least 3 separate connect commands.
- **PROOF:** redis/redis#12598: `hello 3 AUTH human` fails with `(error) ERR Syntax error in HELLO option 'AUTH'`, and Redis 7.2 `HELLO` omits `CLIENT SETINFO`, requiring at least 3 handshake commands. ([source](https://github.com/redis/redis/issues/12598))

### `DB-222` — lua_script_observability (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT rely on EVALSHA digests alone to identify and trace Redis Lua script executions during live MONITOR debugging.
- **WHEN:** Inspecting live command traffic with Redis MONITOR to diagnose production script behavior or performance issues.
- **WHY:** EVALSHA transmits and exposes opaque SHA hashes rather than named procedures, producing meaningless hashes in MONITOR sessions that prevent operators from readily identifying which server-side logic is executing.
- **PROOF:** redis/redis#8693 documents that with EVAL/EVALSHA, 'Meaningless SHAs are harder to identify and debug, e.g. in a MONITOR session'. ([source](https://github.com/redis/redis/issues/8693))

## Tier B — Behavioral, Cognitive & Social Mechanics (1)

### `DB-375` — balance_invariants_and_accounting (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:sql_db_repro`)
- **DON'T:** DO NOT model net-zero clearing accounts as unbounded-lifetime single u128 counters without checking cumulative volume against 2^128 - 1.
- **WHEN:** When scaling high-throughput settlement or FX clearing accounts using fine-grained integer units (e.g., 18-decimal token base units).
- **WHY:** Accounts store monotonic cumulative unsigned 128-bit totals (debits_pending, debits_posted, credits_pending, credits_posted) rather than a single signed net balance. Even when net balance stays near zero, any transfer whose (debits_pending + debits_posted + amount) or (credits_pending + credits_posted + amount) exceeds 2^128 - 1 fails with overflows_debits or overflows_credits.
- **PROOF:** docs/reference/requests/create_transfers.md (pt 5, sections "overflows_debits_pending" through "overflows_credits") ([source](https://github.com/tigerbeetle/tigerbeetle/blob/main/docs/reference/requests/create_transfers.md))
