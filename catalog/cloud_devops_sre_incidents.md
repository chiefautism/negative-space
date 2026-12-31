# Cloud Infrastructure, DevOps & SRE Outages — Negative-Space Constraints (`24` verified)

> CrowdStrike/Fastly/S3 outages, retry storms, blast radius, config drift & backpressure  
> **Compressed constraints:** `24` | **Back to:** [README.md](../README.md)

## Tier S — Hard Laws, Proofs, Filings, Recalls, Exploits & Precedents (16)

### `SRE-001` — blast_radius_and_rollouts
- **DON'T:** DO NOT distribute an unvalidated update across an entire fleet of hosts running endpoint security software simultaneously.
- **WHEN (Context/Regime):** Deploying security software updates (such as Falcon Sensor) to Microsoft Windows endpoints across enterprise and critical-infrastructure fleets.
- **WHY IT BREAKS:** A single faulty update crashes running hosts simultaneously (roughly 8.5 million Microsoft Windows systems on 19 July 2024), rendering machines unable to properly restart and cascading into global disruption across airlines, hospitals, banks, emergency services, and retail.
- **PROOF:** 2024 CrowdStrike Falcon Sensor outage (19 July 2024) crashed ~8.5 million Microsoft Windows systems worldwide, causing tens of billions of dollars in estimated financial damage. ([source](https://en.wikipedia.org/wiki/2024_CrowdStrike-related_IT_outages))

### `SRE-002` — cascading_failure
- **DON'T:** DO NOT operate interconnected multi-node systems where healthy nodes automatically absorb a failed component's workload without overload protection.
- **WHEN (Context/Regime):** Interconnected computer networks or power transmission systems when one or a few components fail.
- **WHY IT BREAKS:** Remaining nodes must compensate for the failed component, pushing those compensating nodes into overload; as they fail in turn, their load shifts to fewer survivors, creating a positive-feedback loop where nodes fail one after another.
- **PROOF:** Positive-feedback overload propagation in cascading failures across power transmission grids and computer networks. ([source](https://en.wikipedia.org/wiki/Cascading_failure))

### `SRE-003` — concurrency_and_caching
- **DON'T:** NEVER wake all sleeping processes or threads simultaneously on a single resource availability or cache-miss event
- **WHEN (Context/Regime):** When a large pool of waiting processes or threads are blocked on a shared event or cache entry where only one process can respond to the event or access the resource
- **WHY IT BREAKS:** Simultaneous awakening causes a thundering herd (or cache stampede): only one process succeeds in claiming the resource while all remaining awakened processes fail and go back to sleep, wasting CPU and system resources on futile wakeups that degrade overall performance and slow down the succeeding process.
- **PROOF:** Thundering herd problem and cache stampede in OS event scheduling and cache access ([source](https://en.wikipedia.org/wiki/Thundering_herd_problem))

### `SRE-004` — container_cluster_networking
- **DON'T:** Do NOT deploy Redis Cluster across multiple hosts inside Docker containers using default node self-advertisement without `announce-ip` and `announce-port` (or externally routable address overrides).
- **WHEN (Context/Regime):** Running a multi-host Redis Cluster where nodes execute inside Docker containers behind internal container network interfaces.
- **WHY IT BREAKS:** Without explicit `announce-ip` and `announce-port` configuration (analogous to Redis Sentinel), each containerized Redis node advertises its internal Docker IP/port over the cluster bus, which is unroutable from peers on separate hosts and prevents cluster communication.
- **PROOF:** Production Docker cluster issue redis/redis#2527 ("Redis cluster should support announce-ip & announce-port") documents Dockerized Redis nodes advertising their internal Docker addresses, which are unreachable from cluster nodes on other hosts. ([source](https://github.com/redis/redis/issues/2527))

### `SRE-005` — database_version_arch_migration
- **DON'T:** Do NOT assume an existing Redis 5.x (x86 `z1d.xlarge`) replica `bgsave` backup pipeline remains reliable after migrating a cluster to Redis 6.0.9 on ARM (`r6gd.xlarge`) without post-migration RDB restore testing.
- **WHEN (Context/Regime):** Migrating a Redis cluster simultaneously across major version (`5.x` to `6.0.9`) and hardware architecture (x86 `z1d.xlarge` to ARM `r6gd.xlarge`) while keeping replica-side `bgsave` backups.
- **WHY IT BREAKS:** The version and architecture transition coincided with intermittent RDB key-serialization corruption on replicas that did not occur on the prior 5.x x86 fleet, invalidating disaster-recovery backups unless RDB loadability is tested post-migration.
- **PROOF:** In redis/redis#8124, a 17-node AWS cluster (8 masters, 8 replicas, 1 spare) migrated from Redis 5.x on `z1d.xlarge` to Redis 6.0.9 on ARM `r6gd.xlarge` immediately began producing intermittently corrupt replica RDB backups. ([source](https://github.com/redis/redis/issues/8124))

### `SRE-006` — ddos_mitigation
- **DON'T:** DO NOT rely on single-source IP blocking to mitigate a distributed denial-of-service (DDoS) flood
- **WHEN (Context/Regime):** When incoming superfluous requests, invalid-data floods, or spoofed-IP traffic originate simultaneously from many distinct distributed hosts
- **WHY IT BREAKS:** Because the attack traffic comes from many independent sources rather than one machine, blocking a single source leaves all remaining distributed hosts able to continue overloading the victim server or network resource and preventing legitimate requests from being fulfilled.
- **PROOF:** Distributed denial-of-service (DDoS) flooding attacks against banks and credit card payment gateways ([source](https://en.wikipedia.org/wiki/Denial-of-service_attack))

### `SRE-007` — incident_recovery
- **DON'T:** DO NOT rely on automated remote patch distribution to recover from a faulty endpoint update that breaks OS restart.
- **WHEN (Context/Regime):** Remediating an outage in which a faulty security-software update leaves Microsoft Windows hosts crashed and unable to properly restart.
- **WHY IT BREAKS:** Because crashed hosts cannot properly restart, they cannot reconnect to fetch or apply an upstream fix; even when the vendor discovers the error and releases a fix within hours, each affected machine requires manual repair, causing outages to linger.
- **PROOF:** 2024 CrowdStrike Falcon Sensor outage: CrowdStrike released a fix within hours on 19 July 2024, yet services remained disrupted because many of the ~8.5 million affected computers had to be fixed manually. ([source](https://en.wikipedia.org/wiki/2024_CrowdStrike-related_IT_outages))

### `SRE-008` — load_shedding
- **DON'T:** DO NOT keep all electrical demand connected during a severe supply-demand imbalance once under-frequency (UFLS) or under-voltage (UVLS) thresholds are breached.
- **WHEN (Context/Regime):** Power grids experiencing a large supply-demand imbalance where line frequency drops too low (UFLS) or line voltage falls below specified thresholds (UVLS).
- **WHY IT BREAKS:** Failing to intentionally disconnect excess demand prevents available electricity supply from meeting remaining demand within a safe timeframe, allowing the imbalance to trigger a cascading collapse of the power grid.
- **PROOF:** Multi-stage automatic under-frequency load shedding (UFLS) and under-voltage load shedding (UVLS) emergency power-grid protection. ([source](https://en.wikipedia.org/wiki/Load_shedding))

### `SRE-009` — load_shedding
- **DON'T:** DO NOT select buses for emergency load shedding without factoring in bus distance from the contingency location.
- **WHEN (Context/Regime):** Executing automatic UFLS or UVLS load disconnection during an active power-grid contingency.
- **WHY IT BREAKS:** The physical act of disconnecting load introduces an additional disturbance into the grid; selecting buses without accounting for distance from the contingency location compounds disturbance dynamics instead of safely stabilizing supply and demand.
- **PROOF:** Contingency-distance bus selection criteria in staged UFLS/UVLS power-grid load shedding. ([source](https://en.wikipedia.org/wiki/Load_shedding))

### `SRE-010` — microvm_sandbox_orchestration
- **DON'T:** Do not optimize OCI image admission, guest filesystems, checkpoint deltas, and VM snapshots as independent, decoupled layers in stateful AI-agent MicroVM stacks.
- **WHEN (Context/Regime):** Running high-concurrency stateful AI-agent workloads (e.g., MCTS search or GRPO RL rollouts) that repeatedly create, branch, checkpoint, and restore KVM MicroVMs.
- **WHY IT BREAKS:** Because each sandbox environment crosses four representations (OCI layers, guest filesystem, checkpoint delta, VM snapshot), optimizing each boundary independently causes coupled state loss or repeated materialization and serialization across transitions.
- **PROOF:** arXiv:2612.33321v1 ("AgentFS: Rethinking MicroVM Sandbox Filesystems for Stateful AI Agents") shows that unifying these four representations in host userspace cuts state-management overhead by 20x (<3% of wall time) on MCTS coding-agent search and 1.9-13.1x on cluster-scale GRPO RL rollouts. ([source](http://arxiv.org/abs/2612.33321v1))

### `SRE-011` — microvm_sandbox_orchestration
- **DON'T:** Do not materialize layered OCI filesystems per sandbox during high-concurrency MicroVM admission for ephemeral stateful AI agents.
- **WHEN (Context/Regime):** Admitting large batches (up to 100,000 sandboxes) of KVM MicroVMs under high concurrency with frequent small post-boot state edits.
- **WHY IT BREAKS:** Repeatedly resolving and materializing layered OCI image trees per sandbox creates an admission I/O bottleneck instead of sharing a flattened, single-flight, content-addressed immutable base.
- **PROOF:** arXiv:2612.33321v1 ("AgentFS: Rethinking MicroVM Sandbox Filesystems for Stateful AI Agents") decouples a shared immutable image substrate (via a flattened content-addressed namespace and single-flight layer store) from a flat per-sandbox version DAG, improving 100,000-sandbox admission throughput by 1.59-1,380x. ([source](http://arxiv.org/abs/2612.33321v1))

### `SRE-012` — pki_and_tls
- **DON'T:** DO NOT transfer Certificate Signing Requests (CSRs) over unauthenticated channels or issue X.509 certificates without verifying CSR authenticity, integrity, and authorization.
- **WHEN (Context/Regime):** Requesting and issuing X.509 public-key certificates via PKI enrollment protocols such as CMP, EST, or ACME.
- **WHY IT BREAKS:** Relying parties accept the subject's public key solely by trusting the issuer and validating the issuer's digital signature; skipping CSR authenticity, integrity, or authorization checks causes the CA to sign and attest an unauthorized or tampered public key.
- **PROOF:** X.509 PKI enrollment requirements for CMP, EST, and ACME assigning primary CSR verification responsibility to the certificate issuer. ([source](https://en.wikipedia.org/wiki/Public_key_certificate))

### `SRE-013` — pki_and_tls
- **DON'T:** DO NOT leave an X.509 public-key certificate unrevoked after private-key compromise or unauthorized-use incidents.
- **WHEN (Context/Regime):** Operating TLS, code-signing, or e-signature PKI certificates after key compromise or events enabling unauthorized use.
- **WHY IT BREAKS:** Any examining party that trusts the issuing CA and validates its signature on the certificate will continue to treat the embedded public key as legitimately bound to the subject for secure interaction until the certificate is revoked.
- **PROOF:** X.509 certificate trust validation and key-compromise revocation requirement in PKI/TLS. ([source](https://en.wikipedia.org/wiki/Public_key_certificate))

### `SRE-014` — resilience_patterns
- **DON'T:** DO NOT rely solely on per-request timeouts without a circuit breaker when calling downstream services in a distributed system.
- **WHEN (Context/Regime):** Distributed services issuing repeated calls to a dependency that can become unresponsive.
- **WHY IT BREAKS:** Timeout-only handling waits through timeout windows and continues sending repeated attempts to the unresponsive service, causing delayed error responses and premature failure of healthy requests that can escalate into cascading failures; a circuit breaker detects unresponsiveness dynamically and blocks repeated attempts.
- **PROOF:** Distributed-systems Circuit Breaker design pattern contrasting dynamic failure detection against timeout-only error handling. ([source](https://en.wikipedia.org/wiki/Circuit_breaker_design_pattern))

### `SRE-015` — traffic_shaping_and_dos_defense
- **DON'T:** DO NOT set per-source HTTP GET rate limits above 20 requests per second or deploy rate limiting in isolation without a throttling pattern
- **WHEN (Context/Regime):** When configuring HTTP GET rate limiting on a network interface controller to filter zombie-machine flooding from legitimate user traffic
- **WHY IT BREAKS:** Empirical network research shows single zombie machines flood in excess of 20 HTTP GET requests per second while legitimate user rates are much lower, so permissive limits fail to separate floods from normal traffic; moreover, omitting a complementary throttling pattern increases throttling errors.
- **PROOF:** Network interface controller HTTP GET rate-limiting research (>20 req/s zombie machine flood rate) ([source](https://en.wikipedia.org/wiki/Rate_limiting))

### `SRE-016` — virtiofs_fuse_virtualization
- **DON'T:** Do not execute live hot-switch MicroVM rollback over standard virtiofs without split FUSE generation semantics, selective read-only handle preservation, and immutable-base caching.
- **WHEN (Context/Regime):** Performing live in-place rollback and space reclamation on unmodified KVM MicroVM guests connected via standard virtiofs.
- **WHY IT BREAKS:** Without split FUSE generation semantics and selective read-only handle preservation, switching filesystem state underneath a live guest invalidates or corrupts active handles and stalls reclamation unless custom guest kernel modules are installed.
- **PROOF:** arXiv:2612.33321v1 ("AgentFS: Rethinking MicroVM Sandbox Filesystems for Stateful AI Agents") uses split FUSE generation semantics, selective read-only handle preservation, and immutable-base caching over standard virtiofs (with zero guest kernel modules) to achieve 14.8-300x faster durable rollback and stall-free reclamation. ([source](http://arxiv.org/abs/2612.33321v1))

## Tier A — Repeated Empirical Failure Modes & Postmortems (8)

### `SRE-017` — cloud_api_control_plane
- **DON'T:** Do not rely on pressing Ctrl+C in a local CLI/IaC terminal to abort a destructive database deletion once the cloud API request has been dispatched.
- **WHEN (Context/Regime):** When executing a destructive cloud CLI or IaC decommission command against a managed database instance.
- **WHY IT BREAKS:** Once the HTTP deletion request reaches the cloud provider's control plane, terminating the local client process with Ctrl+C only detaches the terminal while the provider executes the deletion anyway.
- **PROOF:** Speaker on the PGConf.EU 2026 panel "Postgres On-Call Confessions: Worst Practices 101" hit Ctrl+C immediately upon realizing the wrong database was targeted, but reported: "this is definitely too late already. API call was made, database is gone." ([source](https://www.youtube.com/watch?v=ry2g6_aHpzw))

### `SRE-018` — iac_change_review
- **DON'T:** Do not rely solely on peer review of an Infrastructure-as-Code pull request to catch wrong-target database decommissioning when reviewers trust the author's target selection.
- **WHEN (Context/Regime):** When submitting or approving Infrastructure-as-Code (IaC) changes that tear down stateful database resources after a migration.
- **WHY IT BREAKS:** Peer reviewers routinely validate syntax and assume the engineer initiating the teardown verified which instance is obsolete, allowing a single operator's misidentified target to pass code review and fire a destructive cloud API call.
- **PROOF:** Speaker on the PGConf.EU 2026 panel "Postgres On-Call Confessions: Worst Practices 101" noted that the destructive IaC change was peer-reviewed ("all of this was reviewed by someone else as well"), yet passed review because "they trusted I knew what I was decommissioning." ([source](https://www.youtube.com/watch?v=ry2g6_aHpzw))

### `SRE-019` — infrastructure_decommissioning
- **DON'T:** Do not decommission or delete a database or infrastructure system directly via API or Infrastructure-as-Code without first shutting it down and waiting for a "scream test".
- **WHEN (Context/Regime):** When decommissioning a legacy or migrated database system using Infrastructure-as-Code (IaC) or cloud deletion APIs.
- **WHY IT BREAKS:** Immediate deletion destroys the running instance before dependent teams notice traffic loss, and on managed cloud platforms removing the instance can immediately hide its backups from the console, turning a reversible misidentification into a production outage requiring cloud support intervention.
- **PROOF:** Speaker on the PGConf.EU 2026 panel "Postgres On-Call Confessions: Worst Practices 101" accidentally destroyed a live production database via IaC and adopted a mandatory shutdown-before-decommission "scream test" because shutting down first would have triggered alarms ("someone would have screamed") before deletion. ([source](https://www.youtube.com/watch?v=ry2g6_aHpzw))

### `SRE-020` — managed_database_disaster_recovery
- **DON'T:** Do not assume a deleted managed database's backups are permanently erased merely because they disappear from the cloud provider's web console after instance removal.
- **WHEN (Context/Regime):** Immediately after accidentally deleting a managed cloud database instance and finding no visible backups under that deleted resource in the console.
- **WHY IT BREAKS:** Some managed cloud providers detach or hide backup visibility in the customer console upon instance deletion while retaining the underlying snapshots for a grace period; assuming invisibility equals total loss prevents operators from escalating to cloud support for an intact backend restore.
- **PROOF:** Speaker on the PGConf.EU 2026 panel "Postgres On-Call Confessions: Worst Practices 101" saw backups "nowhere to be found" in the console after deleting the managed instance, opened a support case, and was told by the provider: "you still have the backups. We didn't delete them just yet. You cannot just see them," enabling full restoration in one hour. ([source](https://www.youtube.com/watch?v=ry2g6_aHpzw))

### `SRE-021` — patroni_high_availability
- **DON'T:** Do not include Patroni's heartbeat query in `pg_stat_statements` tracking when running a Patroni version that supports excluding it.
- **WHEN (Context/Regime):** When running Patroni-managed PostgreSQL high-availability clusters (which default to a 2-second heartbeat timeout) alongside `pg_stat_statements`.
- **WHY IT BREAKS:** If Patroni's heartbeat query participates in `pg_stat_statements` recording, a hash-table garbage-collection freeze blocks the heartbeat beyond the 2-second timeout, causing Patroni to falsely declare the primary unresponsive and trigger an unnecessary mid-day failover.
- **PROOF:** Henrietta Dombrovskaya at PGConf.EU 2026 ("Postgres On-Call Confessions: Worst Practices 101") notes that `pg_stat_statements` GC froze Patroni's 2-second heartbeat query and points out that later Patroni versions allow excluding the Patroni heartbeat from `pg_stat_statements`. ([source](https://www.youtube.com/watch?v=ry2g6_aHpzw))

### `SRE-022` — patroni_high_availability
- **DON'T:** Do not rule out database-internal freezes as the cause of random Patroni failovers just because OS, hardware, query-execution, and CPU metrics show no spikes or 100% saturation.
- **WHEN (Context/Regime):** When diagnosing unexplained, intermittent mid-day Patroni failovers in production databases where infrastructure and CPU telemetry appear completely healthy.
- **WHY IT BREAKS:** Internal Postgres synchronization stalls such as `pg_stat_statements` hash-table garbage collection pause all execution and heartbeats without saturating CPU to 100% or raising OS/hardware alerts, misleading on-call teams into weeks of fruitless infrastructure checks.
- **PROOF:** Henrietta Dombrovskaya at PGConf.EU 2026 ("Postgres On-Call Confessions: Worst Practices 101") describes a two-week incident where Patroni failed over randomly mid-day with zero OS/hardware faults and no CPU 100% or execution spikes because `pg_stat_statements` hash-table GC silently froze execution. ([source](https://www.youtube.com/watch?v=ry2g6_aHpzw))

### `SRE-023` — sla_and_maintenance_contracts
- **DON'T:** DO NOT treat a contractual Mean Time to Recovery (MTTR) target (such as 24 hours or 7 days) as a guaranteed worst-case recovery deadline for individual outages
- **WHEN (Context/Regime):** When procuring or enforcing vendor maintenance contracts whose SLA metric is specified as Mean Time to Recovery rather than Maximum Time to Recovery
- **WHY IT BREAKS:** MTTR is only an arithmetic average across failures, so the supplier is not guaranteeing restoration within 24 hours (or 7 days) of a given failure notification—only that mean repair duration tends toward that figure—leaving individual outages unbounded unless Maximum Time to Recovery is contracted.
- **PROOF:** Enterprise maintenance contracts specifying 24-hour vs. 7-day MTTR instead of maximum time to recovery ([source](https://en.wikipedia.org/wiki/Mean_time_to_recovery))

### `SRE-024` — sla_and_maintenance_contracts
- **DON'T:** NEVER execute a supplier SLA using the abbreviation "MTTR" without contractually locking down whether R means "respond" or "replace/repair/recover/resolve"
- **WHEN (Context/Regime):** When negotiating third-party support or hardware maintenance agreements governed by an MTTR clause
- **WHY IT BREAKS:** Suppliers interpret "MTTR" inconsistently: defining it as "mean time to respond" legally obligates the vendor only to acknowledge the incident and initiate mitigation within the timeframe, not to complete replacement, repair, or service restoration.
- **PROOF:** Vendor maintenance agreements exploiting "mean time to respond" vs. "mean time to recover/resolve" ambiguity ([source](https://en.wikipedia.org/wiki/Mean_time_to_recovery))
