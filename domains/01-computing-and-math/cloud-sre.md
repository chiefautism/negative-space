# Cloud Infrastructure & SRE Outages (`224` walls · `107` code-provable [47.8%] · `117` informal-only · `58` Diamond S3)

> CrowdStrike/Fastly/S3 outages, retry storms, blast radius & backpressure  
> Pillar: [Computing, Math & Security](README.md) · [Epistemic Audit](../../EPISTEMIC_AUDIT.md) · [Root](../../README.md)

## Tier S — Hard Laws, Proofs, Filings, Recalls, Exploits & Precedents (133)

### `SRE-015` — multi_tenant_cloud_covert_channels (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** Do NOT assume isolating or monitoring the memory subsystem prevents cross-core, cross-VM covert channels in public cloud multi-tenant environments.
- **WHEN:** Isolating co-located virtual machines across separate CPU cores on public cloud infrastructure (demonstrated on AWS) using memory/cache partitioning alone.
- **WHY:** Non-memory microarchitectural timing channels discovered via ISA fuzzing operate independently of shared caches or DRAM, sustaining 1 kbit/s cross-core, cross-VM exfiltration on live cloud instances even under background noise.
- **PROOF:** In 'Osiris: Automated Discovery of Microarchitectural Side Channels' (arXiv:2106.03470v1), the authors demonstrate a stealthy, noise-resistant cross-core, cross-VM covert channel on the AWS cloud that does not rely on the memory subsystem and transmits up to 1 kbit/s. ([source](http://arxiv.org/abs/2106.03470v1))

### `SRE-133` — circuit_breaker_partial_outage (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:tla_dst_chaos`)
- **DON'T:** DO NOT let client-side circuit breakers block first-attempt requests instead of breaking only retries.
- **WHEN:** Adding circuit breakers to protect a service experiencing partial failures across independent clients.
- **WHY:** Tripping a full circuit breaker drops normal first-attempt traffic, converting a partial outage where most requests could still succeed into a total self-inflicted client-side blackout.
- **PROOF:** Marc Brooker, "Fixing retries with token buckets and circuit breakers", contrasting full circuit breakers that worsen partial outages with retry-only circuit breakers. ([source](https://brooker.co.za/blog/2022/02/28/retries.html))

### `SRE-135` — ephemeral_client_token_bucket (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:tla_dst_chaos`)
- **DON'T:** DO NOT rely on full-initialized local retry token buckets to throttle retries across thousands of short-lived clients.
- **WHEN:** Splitting aggregate traffic across numerous ephemeral serverless or container workers that each maintain independent token buckets.
- **WHY:** Because each short-lived client starts with a full token bucket and handles too few requests to drain it quickly during an outage, the fleet collectively fails to throttle and converges back to full N-retry load amplification.
- **PROOF:** Marc Brooker, "Fixing retries with token buckets and circuit breakers", showing in 10/100/1000-client simulations that per-client token buckets fail to deplete fast enough at 1000 clients and converge toward N retries. ([source](https://brooker.co.za/blog/2022/02/28/retries.html))

### `SRE-136` — metastable_queue_goodput (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:tla_dst_chaos`)
- **DON'T:** NEVER assume a system is healthy based on high server throughput or completed requests after a transient queue spike.
- **WHEN:** Evaluating system health after a brief outage, deployment, or load spike backs up internal request queues past client timeouts.
- **WHY:** When queued latency exceeds client timeouts, clients abandon results before completion while continuing to send new work; the server burns 100% capacity achieving zero useful goodput, locking into a self-sustaining metastable failure even after the trigger vanishes.
- **PROOF:** Marc Brooker, "Metastability and Distributed Systems", citing Bronson et al. ("Metastable Failures in Distributed Systems") on hyperscale outages where throughput stays high while goodput drops to zero indefinitely. ([source](https://brooker.co.za/blog/2021/05/24/metastable.html))

### `SRE-137` — metastable_efficiency_features (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:tla_dst_chaos`)
- **DON'T:** DO NOT assume bug-free code, valid configs, and healthy hardware prevent hours-long outages from efficiency features in open systems.
- **WHEN:** Operating open distributed systems under uncontrolled load that use retries, caching, slow error paths, or adaptive load balancing.
- **WHY:** Reliability and efficiency mechanisms create hidden positive-feedback loops under transient perturbations, allowing a temporary spike to push the system into a stable bad state that persists for minutes or hours without any hardware fault or software bug.
- **PROOF:** Marc Brooker, "Metastability and Distributed Systems", quoting Bronson et al.'s decade-long hyperscale postmortem finding that retries, caching, slow error paths, and load-balancing algorithms trigger metastable outages. ([source](https://brooker.co.za/blog/2021/05/24/metastable.html))

### `SRE-138` — distributed_systems_retry_storms (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:tla_dst_chaos`)
- **DON'T:** NEVER add or increase client/service retries solely because weekly day-to-day error rate metrics drop during normal traffic.
- **WHEN:** When tuning retry policies on distributed RPC or service calls and evaluating changes via aggregate day-to-day error-rate metrics.
- **WHY:** Retries mask transient failures during normal load while amplifying request volume under degradation, converting small outages into sudden, self-sustaining metastable internal retry storms that hold the system down after the initial fault clears.
- **PROOF:** Marc Brooker ("Metastability and Distributed Systems", drawing on AWS experience) explaining how optimizing weekly error-rate metrics with additional retries converts small outages into sudden, metastable internal retry storms. ([source](https://brooker.co.za/blog/2021/05/24/metastable.html))

### `SRE-180` — dns_caching_and_resolution (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:tla_dst_chaos`)
- **DON'T:** NEVER deploy an authoritative DNS zone with a multi-hour SOA MINIMUM field when services resolve newly provisioned or blue-green hostnames.
- **WHEN:** When clients or intermediate caches (like CoreDNS) query a hostname moments before its DNS record finishes provisioning.
- **WHY:** RFC 2308 specifies negative cache duration as the lower of the SOA record's own TTL and its MINIMUM field; a single premature NXDOMAIN or NODATA response is pinned in recursive caches for hours, causing persistent lookup failures long after the record is created.
- **PROOF:** RFC 2308 repurposed the SOA MINIMUM field as the negative caching ceiling (minimum of SOA TTL and SOA MINIMUM), pinning NXDOMAIN/NODATA responses for hours even a minute after the authoritative record is created. ([source](https://safeguard.sh/resources/blog/dns-negative-caching-nxdomain-delay-explained))

### `SRE-183` — dns_caching_and_resolution (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:tla_dst_chaos`)
- **DON'T:** DO NOT route parallel glibc A and AAAA UDP DNS lookups through iptables/IPVS ClusterIP DNAT without NodeLocal DNSCache or TCP fallback.
- **WHEN:** When glibc-based pods send simultaneous A and AAAA UDP queries over a shared source port to a Kubernetes ClusterIP DNS service.
- **WHY:** Two identical 5-tuple UDP packets hit the kernel Netfilter conntrack DNAT table simultaneously, triggering an insert race condition that silently drops one packet; glibc receives no error and blocks for its hardcoded 5.00-second retransmission timeout before retrying.
- **PROOF:** Linux Netfilter conntrack DNAT race analyses demonstrate parallel glibc A/AAAA UDP queries sharing a source port colliding on table insertion, silently dropping one packet and triggering glibc's 5.00-second timeout (mitigated by NodeLocal DNSCache over TCP). ([source](https://www.codewithkarani.com/blog/kubernetes-dns-timeouts-ndots-conntrack-race))

### `SRE-198` — dns_automation_race_conditions (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:tla_dst_chaos`)
- **DON'T:** NEVER decouple distributed DNS plan generation from multi-AZ plan enactors using one-time pre-flight staleness checks combined with age-based record cleanup
- **WHEN:** Building multi-AZ active-active automation that applies versioned DNS plans across hundreds of thousands of endpoints with garbage collection
- **WHY:** A check-then-act TOCTOU gap across slow multi-endpoint retries lets a lagging enactor overwrite newer DNS state with an obsolete plan at the exact instant another enactor deletes that obsolete generation, wiping active endpoint records and breaking automated recovery.
- **PROOF:** AWS DynamoDB Disruption in US-EAST-1 (Oct 19–20, 2025): a delayed DNS Enactor passed its initial freshness check, stalled retrying endpoints, then overwrote dynamodb.us-east-1.amazonaws.com with a stale plan right as a fast Enactor's cleanup deleted old plans—emptying all IP records (11:48 PM–2:40 AM PDT) and wedging automated DNS updates. ([source](https://aws.amazon.com/premiumsupport/technology/pes/))

### `SRE-215` — autoscaling_wait_state_inversion (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:tla_dst_chaos`)
- **DON'T:** NEVER allow CPU-utilization-based autoscalers to scale in a web tier while worker thread or connection occupancy is rising due to downstream network latency.
- **WHEN:** When configuring multi-signal horizontal autoscaling policies on I/O-bound web or API tiers that call remote backends over potentially degraded networks.
- **WHY:** Packet loss and backend timeouts stall worker threads in I/O wait, causing CPU usage to drop precisely as concurrency saturates; CPU-driven scale-in destroys healthy serving capacity first, then thread exhaustion triggers a violent scale-out stampede that exhausts the provisioning service's file descriptors and cloud quotas.
- **PROOF:** Slack's Jan 4, 2021 outage postmortem (Feb 1, 2021): TGW packet loss stalled Apache worker threads waiting on backends, dropping CPU utilization and triggering automated downscaling (killing responders' SSH sessions) before thread saturation forced an attempted +1,200-server scale-out (7:01–7:15 AM PST) that choked `provision-service` on Linux open-file limits and AWS quotas. ([source](https://slack.engineering/slacks-outage-on-january-4th-2021/))

### `SRE-221` — dynamic_content_validation (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** NEVER deploy dynamic rule templates whose input-field arity differs from compiled sensor-supplied inputs without exercising non-wildcard matchers on every declared field in validation.
- **WHEN:** When shipping dynamically interpreted detection or policy templates against a fixed-arity host runtime.
- **WHY:** Wildcard matchers in trailing fields short-circuit evaluation and never index into the runtime input array, masking an arity mismatch in tests and production for months until the first non-wildcard rule triggers an unhandled out-of-bounds read.
- **PROOF:** CrowdStrike Channel File 291 RCA (July 19, 2024): Falcon sensor 7.11 (Feb 2024) defined an IPC Template Type with 21 input fields while sensor integration code supplied 20 values; wildcards masked the skew until a non-wildcard 21st-field rule crashed ~8.5M Windows hosts. ([source](https://www.crowdstrike.com/wp-content/uploads/2024/08/Channel-File-291-Incident-Root-Cause-Analysis-08.06.2024.pdf))

### `SRE-226` — backpressure_and_backfill (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:tla_dst_chaos`)
- **DON'T:** NEVER couple real-time user-facing telemetry pipelines to strict sequential FIFO processing without a skip-forward real-time-first recovery bypass and graceful partial degradation.
- **WHEN:** When building high-throughput ingestion and query pipelines buffered behind queues during partial capacity loss.
- **WHY:** Strict ordering and completeness requirements turn partial node loss into a square-wave total outage for users, and upon compute restoration, choking on old buffered backlogs starves live real-time data for hours or days.
- **PROOF:** Datadog March 8, 2023 Rethinking Reliability Postmortem: Strict ordering caused a square-wave user-facing outage and forced 450–750 engineers to coordinate recovery and phased product-by-product backfills until March 10, motivating live-first skip-forward redesigns. ([source](https://www.datadoghq.com/blog/engineering/rethinking-reliability/))

### `SRE-236` — kubelet_qps_iam_starvation (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:tla_dst_chaos`)
- **DON'T:** NEVER leave kubelet's default --kube-api-qps=5 unchanged on high-churn CI or autoscaling nodes where node-local IAM proxies depend on Pod IP status propagation.
- **WHEN:** When autoscaling consolidates high-churn ephemeral pods onto fewer nodes running kube2iam or kiam metadata proxies.
- **WHY:** Kubelet's low default 5 QPS API server rate limit queues Pod status writes behind rapid pod lifecycle churn, delaying Pod IP publication in kube-apiserver for minutes; node-local IAM proxies cannot map source Pod IPs to IAM roles during that gap, failing every newly scheduled pod's cloud API authentication despite pods being healthy.
- **PROOF:** Zalando Continuous Delivery Platform June 11, 2019 incident (~1 hour build outage): cluster rescaling consolidated CI builder pods onto 1 node, where rapid pod creation/deletion saturated kubelet's default --kube-api-qps=5 limit, delaying Pod IP status updates for minutes and starving kube2iam AWS IAM credential lookups until QPS was raised to 50. ([source](https://k8s.af/))

### `SRE-238` — pod_priority_preemption_cascade (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:tla_dst_chaos`)
- **DON'T:** NEVER enable a nonzero globalDefault PriorityClass before all existing stateful production workloads have been assigned and rolled out with higher PriorityClasses.
- **WHEN:** When rolling out Kubernetes Pod Priority and Preemption into shared clusters hosting stateful quorum services.
- **WHY:** Pre-existing pods retain priority 0 while any newly scheduled pod—and every ReplicaSet replacement spawned after preemption—inherits the nonzero globalDefault priority and preempts remaining un-upgraded stateful pods, igniting a self-reinforcing preemption storm that destroys Dynamo/DHT write quorums.
- **PROOF:** Grafana Labs Hosted Prometheus (Cortex) July 19, 2019 outage (26 minutes): deploying globalDefault medium priority before production Cortex Ingesters (4 cores, 15GB RAM) received high priority caused new Ingesters to preempt production Ingesters; ReplicaSet replacements inherited medium priority and preempted the remaining Ingesters in a chain reaction, breaking 3-way DHT write quorums and driving >10x auth-proxy OOM retry traffic. ([source](https://k8s.af/))

### `SRE-240` — statefulset_orderedready_deadlock (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:tla_dst_chaos`)
- **DON'T:** NEVER deploy quorum-based distributed databases in Kubernetes StatefulSets using the default OrderedReady podManagementPolicy.
- **WHEN:** When recovering multi-pod StatefulSets after persistent-volume attachment failures or storage outages leave a lower-ordinal pod stuck.
- **WHY:** OrderedReady enforces sequential ordinal startup and blocks all higher-ordinal pods until pod N becomes Ready; a single unavailable volume on pod #2 permanently stalls recovery of pods #3..K, preventing a quorum-tolerant database from serving on K-1 healthy replicas.
- **PROOF:** Grafana Labs December 7-8, 2019 outage (6-23 hours, up to 20% query failures): after GCP SSD degradation crashed Cassandra StatefulSet pods, pod #2 could not reattach its volume; OrderedReady blocked all subsequent pods from starting until the StatefulSet was deleted and recreated with Parallel podManagementPolicy. ([source](https://grafana.com/blog/how-a-gcp-persistent-disk-incident-snowballed-into-a-23-hour-outage-and-taught-us-some-important-lessons/))

### `SRE-248` — unstripped_internal_recursion_header (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** NEVER rely on an internal HTTP recursion-guard header inside application middleware unless the framework itself cryptographically signs it or cannot be deployed without an edge proxy stripping it.
- **WHEN:** Designing web framework middleware recursion guards that pass state across subrequests via HTTP headers when applications can run both behind a managed edge and self-hosted.
- **WHY:** Assuming an upstream edge proxy always strips internal headers breaks security invariants in self-hosted topologies, letting untrusted requests forge the loop-breaker header to bypass auth middleware.
- **PROOF:** Vercel Postmortem on Next.js Middleware Bypass (CVE-2025-29927, March 25, 2025): external clients could supply the internal x-middleware-subrequest recursion-prevention header to skip middleware execution on self-hosted Next.js standalone apps, whereas Vercel's edge proxy stripped it. ([source](https://vercel.com/blog/postmortem-on-next-js-middleware-bypass))

### `SRE-255` — consensus_failover_and_split_brain (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:tla_dst_chaos`)
- **DON'T:** NEVER place automated database-failover consensus quorums across regions where a sub-minute network partition triggers promotion before the application tier can tolerate cross-region write latency
- **WHEN:** When configuring Raft-backed topology managers across multi-datacenter relational database clusters
- **WHY:** Remote quorum nodes outvote an isolated primary site within seconds and promote remote primaries; once connectivity heals, both sites hold un-replicated divergent writes, making safe failback impossible and forcing multi-terabyte restores from remote blob storage.
- **PROOF:** GitHub October 21, 2018 Post-Incident Analysis: a 43-second 100G optical outage at 22:52 UTC allowed US West and public-cloud Orchestrator nodes to form Raft quorum and fail over MySQL primaries to US West; East Coast apps could not sustain cross-country write latency and divergent writes blocked safe failback, causing 24 hours 11 minutes of degradation. ([source](https://blog.github.com/news-insights/company-news/oct21-post-incident-analysis/))

### `SRE-258` — implicit_schema_and_permission_coupling (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:sql_db_repro`)
- **DON'T:** NEVER grant read visibility on database system-catalog tables without auditing downstream config generators that query catalog metadata without explicit database or schema filters
- **WHEN:** When rolling out fine-grained permissions across sharded databases whose catalog metadata feeds downstream proxy artifacts
- **WHY:** Exposing underlying shard metadata causes unqualified system.columns queries to return duplicate rows; if a downstream proxy preallocates a fixed-size memory limit for that artifact, a benign permissions security improvement silently triggers global runtime panics.
- **PROOF:** Cloudflare Outage Postmortem (November 18, 2025, 11:20-17:06 UTC): making ClickHouse r0 shard metadata explicitly visible at 11:05 UTC caused an unqualified SELECT on system.columns to double Bot Management feature rows past FL2's 200-feature preallocation limit (~60 normal), panicking fl2_worker_thread globally with HTTP 5xx. ([source](https://blog.cloudflare.com/18-november-2025-outage/))

### `SRE-267` — bgp_dns_self_healing_loops (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:tla_dst_chaos`)
- **DON'T:** NEVER couple authoritative DNS edge BGP advertisements to full-mesh datacenter reachability without a minimum-quorum circuit breaker
- **WHEN:** When designing edge POPs that automatically withdraw BGP anycast prefixes upon losing connectivity to backend datacenters
- **WHY:** Localized health-check withdrawal logic treats a total backbone partition as isolated POP failure, causing every edge POP simultaneously to pull its DNS routes—making operational authoritative name servers unreachable worldwide and breaking all name resolution.
- **PROOF:** Facebook (Meta) Oct 4, 2021 global outage (~6 hours): after a backbone command severed inter-DC links, healthy edge DNS servers declared themselves unhealthy and withdrew BGP routes globally, vanishing facebook.com from the internet (Meta Engineering, Oct 5, 2021). ([source](https://engineering.fb.com/2021/10/05/networking-traffic/outage-details/))

### `SRE-061` — windows_device_name_dos (`DIAMOND-S3` · `CRAFT` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** DO NOT route HTTP or JSP path parameters to Windows file APIs without rejecting reserved MS-DOS device names.
- **WHEN:** Web or application servers running on Windows hosts that map URL segments to filesystem paths.
- **WHY:** Passing reserved device names such as AUX or CON to file handlers blocks worker I/O on character devices, hanging requests and causing denial of service.
- **PROOF:** CWE-67; CVE-2002-0106 and CVE-2002-0200 (HTTP/JSP requests with MS-DOS device names trigger DoS). ([source](https://cwe.mitre.org/data/definitions/67.html))

### `SRE-225` — os_daemon_cni_coupling (`DIAMOND-S3` · `CRAFT` · `CODE-PROVABLE:tla_dst_chaos`)
- **DON'T:** NEVER run CNI plugins that program kernel IP routes or policy rules alongside systemd-networkd v248+ without explicitly disabling foreign-rule management via ManageForeignRoutingPolicyRules=false.
- **WHEN:** When running Kubernetes CNI plugins such as Cilium on Linux distributions with systemd-networkd enabled.
- **WHY:** By default in systemd v248+, restarting systemd-networkd during a routine package upgrade treats CNI-installed routing policy rules and routes as foreign and flushes them, instantaneously severing pod-to-pod and node connectivity.
- **PROOF:** Datadog March 8, 2023 Multi-Region Outage Postmortem: An Ubuntu 22.04 (systemd v249) security patch restarted systemd-networkd at 06:00 UTC, flushing Cilium's IP routing rules and severing networking across ~50–60% of Datadog's Kubernetes worker nodes. ([source](https://www.datadoghq.com/blog/2023-03-08-multiregion-infrastructure-connectivity-issue/))

### `SRE-242` — etcd_mvcc_nospace_lockout (`DIAMOND-S3` · `CRAFT` · `CODE-PROVABLE:tla_dst_chaos`)
- **DON'T:** NEVER rely on physical disk-free alerts or etcd /health checks to catch MVCC quota exhaustion, nor skip defrag and alarm disarm after etcdctl compact.
- **WHEN:** When high-churn controllers, CronJobs, or OIDC AuthRequest CRDs grow etcd MVCC history toward the default 2 GiB --quota-backend-bytes cap.
- **WHY:** Deleting Kubernetes objects appends new MVCC revisions rather than reclaiming BoltDB space; reaching the 2 GiB logical quota triggers NOSPACE and locks the control plane read-only despite free OS disk and historical /health true responses, and compact alone neither shrinks the DB file nor clears the write lock without sequential defrag and explicit alarm disarm.
- **PROOF:** etcd issue #8207 (demonstrating etcd returning {"health": "true"} while rejecting writes with mvcc: database space exceeded at quota) and Fullstaq June 2019 Dex AuthRequest postmortem (0.5 GiB of Dex AuthRequests in etcd caused List/Namespace-delete reconciliation loops to spike master load to 60 and lock out authentication). ([source](https://github.com/etcd-io/etcd/issues/8207))

### `SRE-250` — systemd_networkd_foreign_route_flush (`DIAMOND-S3` · `CRAFT` · `CODE-PROVABLE:tla_dst_chaos`)
- **DON'T:** NEVER configure container or overlay routing rules solely via boot-time init scripts while permitting unattended OS updates to restart `systemd-networkd` mid-lifecycle.
- **WHEN:** Managing Linux container or dyno host networking stacks where CNI plugins or custom boot scripts install host routing rules outside systemd .network files.
- **WHY:** Newer systemd-networkd versions purge unmanaged "foreign" kernel routes upon daemon restart, silently blackholing pod-to-pod and outbound traffic on otherwise healthy running hosts until a full re-bootstrap or manual route re-injection occurs.
- **PROOF:** Heroku Global Outage (June 10, 2025, 06:00 UTC): an unintended vendor OS update restarted systemd-networkd across production hosts, causing systemd to flush "foreign" container/dyno routing rules that were only applied on boot and severing routing for up to 24 hours. ([source](https://www.heroku.com/blog/summary-of-june-10-outage/))

### `SRE-157` — network_change_rollout_staggering (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER exclude high-traffic core architectural tiers (such as Multi-Colo PoP spine topologies) from early canary stages of a staggered network rollout.
- **WHEN:** When deploying network configuration changes across heterogeneous data centers where a small fraction of sites carries disproportionate global traffic.
- **WHY:** Omitting the core topology until the final rollout step prevents early canaries from catching spine-specific regressions; when the change finally hits all spines together, 4% of locations can knock out 50% of global HTTP requests.
- **PROOF:** Tom Strickx and Jeremy Hartman (Cloudflare June 21, 2022 outage postmortem) noting the stagger policy omitted Multi-Colo PoP (MCP) data centers until the final step, impacting 19 sites carrying 50% of global HTTP requests. ([source](https://blog.cloudflare.com/cloudflare-outage-on-june-21-2022/))

### `SRE-202` — dns_drift_and_kerberos_spn (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER decommission legacy DNS records based on drift-detection checks alone or substitute a CNAME record for an A record on Kerberos-authenticated endpoints
- **WHEN:** Cleaning up interim DNS/traffic-manager topologies or migrating hybrid-identity SSO endpoints between A and CNAME records
- **WHY:** Drift detectors can misclassify active dependencies as orphaned, and Kerberos clients canonicalize CNAME targets when constructing Service Principal Names (SPNs), causing partial 403 authentication failures even after DNS resolution appears restored.
- **PROOF:** Microsoft Entra ID Incident TMS9-J_8 (Feb 25–26, 2025): IPv6 cleanup deleted an active Traffic Manager and DNS record for autologon.microsoftazuread-sso.com at 16:42 UTC after a drift-check defect marked it unused; restoring it via a CNAME at 18:35 UTC left 6% of Kerberos clients failing SPN construction with 403s/timeouts for 6.5 extra hours until an exact A-record rollback at 01:05 UTC. ([source](https://azure.status.microsoft/en-us/status/history/?trackingId=TMS9-J_8))

### `SRE-203` — non_deployment_rollout_bypass (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER exempt read-only operational or security scans from ring-based Safe Deployment Practices when they interact with host-level agents coupled to fail-safe node eviction interlocks
- **WHEN:** Running fleet-wide security assessments, telemetry probes, or diagnostic scans across storage or compute hosts guarded by fail-safe health interlocks
- **WHY:** Scans that do not mutate infrastructure can still exercise un-tested host-agent code paths simultaneously across every region; when paired with fail-safe node-isolation interlocks, an un-ringed global scan turns into a synchronous multi-region capacity outage.
- **PROOF:** Azure Storage Multi-Region Incident YG6T-SK8 (Dec 13–14, 2026): an authorized internal security scan bypassed Safe Deployment Practices because it modified no infrastructure, triggering a day-one latent Host Agent defect across 57 Azure regions at 17:20 UTC; because the platform takes storage servers offline whenever Host Agent crashes, up to 10% of storage nodes per region went offline for up to 18.5 hours until 11:55 UTC Dec 14. ([source](https://azure.status.microsoft/en-us/status/history/))

### `SRE-222` — fleet_rollout_isolation (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT exempt data-only or heuristic content updates from health-gated canary rings when the payload is parsed inside an early-boot kernel driver.
- **WHEN:** When distributing dynamic signatures, heuristics, or config tables consumed before userspace networking starts.
- **WHY:** A simultaneous global push detonates the entire fleet before telemetry or rollback signals can halt distribution, and crashing during early kernel boot traps endpoints in an offline reboot loop that prevents them from fetching the server-side revert.
- **PROOF:** CrowdStrike Channel File 291 RCA (July 19, 2024): Rapid Response Content bypassed staged ring rollouts; although CrowdStrike reverted Channel File 291 in 78 minutes (04:09 to 05:27 UTC), ~8.5M Windows machines crashed in CSAgent.sys before networking initialized. ([source](https://www.crowdstrike.com/wp-content/uploads/2024/08/Channel-File-291-Incident-Root-Cause-Analysis-08.06.2024.pdf))

### `SRE-257` — out_of_band_management_and_circular_dependencies (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER couple out-of-band recovery tooling, internal DNS, and physical facility access controls to the same global backbone or identity plane managed by automated maintenance commands
- **WHEN:** When hardening physical datacenters and designing BGP health-check withdrawals alongside automated backbone capacity tools
- **WHY:** A buggy command-audit check disconnecting the backbone causes edge DNS servers to withdraw BGP routes as unhealthy, destroying remote access and internal debug tools while anti-intrusion hardening delays onsite remediation during accidental self-inflicted outages.
- **PROOF:** Meta Engineering Outage Details (October 4, 2021): an audit-tool bug failed to block a backbone maintenance command that disconnected all global data centers; authoritative DNS servers withdrew BGP routes, breaking internal diagnostic tools and out-of-band access while physical/router security hardening slowed onsite engineers restoring tens-of-megawatt-dipping sites. ([source](https://engineering.fb.com/2021/10/05/networking-traffic/outage-details/))

### `SRE-265` — deployment_and_feature_flags (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER repurpose a production feature flag or configuration bit while dormant legacy code bound to that flag remains on any deployable binary or host.
- **WHEN:** When retiring a production execution path or introducing a new routing flag across multi-node trading or service clusters.
- **WHY:** If any host fails to receive the updated binary during rollout, requests carrying the repurposed flag silently invoke the unmaintained legacy routine whose invariants (such as cumulative share-fill termination) have rotted across intermediate refactors.
- **PROOF:** Knight Capital (2012, SEC Release No. 34-70694): Knight retired "Power Peg" in 2003 without deleting it, moved cumulative fill-tracking earlier in SMARS in 2005 without retesting Power Peg, and in July 2012 repurposed its flag for NYSE RLP; failing to deploy to 1 of 8 SMARS servers caused 212 retail orders to spawn >4M executions (397M shares, >$460M loss in 45 minutes). ([source](https://www.sec.gov/files/litigation/admin/2013/34-70694.pdf))

### `SRE-268` — out_of_band_control_plane_coupling (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER route out-of-band router management, credential portals, or physical datacenter access controls over the production DNS or backbone plane
- **WHEN:** When architecting datacenter remote recovery paths, SSO-gated tools, and physical security badge/console access systems
- **WHY:** A simultaneous BGP and DNS collapse severs remote out-of-band consoles and internal debugging tools at once; high-security physical access and router modification lockdowns then delay onsite recovery while emergency bypass protocols are activated.
- **PROOF:** Facebook (Meta) Oct 4, 2021 outage: Meta confirmed primary and out-of-band network access failed and total DNS loss broke internal diagnostic tools, forcing onsite travel where physical and router hardening delayed recovery during the ~6-hour blackout. ([source](https://engineering.fb.com/2021/10/05/networking-traffic/outage-details/))

### `SRE-270` — recovery_surge_stability (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT restore full external BGP or DNS traffic immediately after a multi-hour global blackout without staged load-shedding and throttling
- **WHEN:** When reconnecting hyperscale datacenters whose electrical load dropped by tens of megawatts during a prolonged network partition
- **WHY:** Cold caches combined with synchronized client retry storms create an instantaneous multi-megawatt electrical and compute step-load when routes return, risking power infrastructure trips and cascading server crashes.
- **PROOF:** Facebook (Meta) Oct 4, 2021 outage: individual Meta datacenters recorded power dips in the range of "tens of megawatts," requiring storm-drill traffic throttling upon BGP restoration to prevent electrical and cache crashes (Meta Engineering, 2021). ([source](https://engineering.fb.com/2021/10/05/networking-traffic/outage-details/))

### `SRE-271` — change_management_automation (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER let automated change-risk algorithms downgrade later migration phases from High to Low based on prior phases succeeding
- **WHEN:** When executing multi-phase core infrastructure upgrades or config cleanups where early deployment waves complete cleanly
- **WHY:** Success in earlier phases proves only that those specific targets lacked latent coupling, not that later steps are benign; auto-downgrading Phase 6 to Low strips mandatory lab validation right before modifying load-bearing routing filters.
- **PROOF:** Rogers Communications July 8, 2022 outage (CRTC-commissioned Xona Partners executive summary): Phases 1–5 succeeded without incident, so Rogers' risk algorithm downgraded Phase 6 to "Low" risk, bypassing lab testing and high-scrutiny approvals for the ACL deletion. ([source](https://surfingcomplexity.blog/2024/07/06/quick-takes-on-rogers-network-outage-executive-summary/))

### `SRE-277` — active_directory_disaster_recovery (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER treat synchronous multi-site Active Directory replication as disaster-recovery backup without an air-gapped golden-forest copy
- **WHEN:** Designing global Active Directory topology or assuming multi-region DC peering guarantees survivability against destructive malware
- **WHY:** Automated multi-master directory replication propagates destructive state changes across every online domain controller within minutes, turning high-availability redundancy into a single correlated failure domain unless an immutable offline copy exists.
- **PROOF:** In June 2017, NotPetya propagated across Maersk's ~150 replicating domain controllers simultaneously, wiping 45,000 PCs, 4,000 servers, and 2,500 applications; only one offline DC in Ghana spared by a local power outage enabled a 10-day manual rebuild. ([source](https://www.cyvalent.lu/en/advent/5))

### `SRE-278` — cloud_key_lifecycle_and_telemetry (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER leave deprecated signing keys unrevoked in cloud keystores or restrict critical identity audit telemetry to premium license tiers
- **WHEN:** Operating multi-tenant cloud identity planes with legacy consumer/enterprise key overlap and tiered security logging paywalls
- **WHY:** Residual trust in expired or cross-scope signing keys allows token forgery across tenant boundaries, while paywalling essential audit logs prevents defenders from detecting forged-token access across affected tenants.
- **PROOF:** The 2024 DHS/CISA CSRB review of the Summer 2023 Microsoft Exchange Online intrusion (Storm-0558) found an unrevoked legacy MSA signing key enabled forged tokens across 22 organizations (~60,000 State Department emails), detected only because an agency held Purview Audit Premium logs. ([source](https://www.cisa.gov/resources-tools/resources/CSRB-Review-Summer-2023-MEO-Intrusion))

### `SRE-175` — python_wheel_distribution (`DIAMOND-S3` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** NEVER serve a PEP 503 Python package index from S3 with s3:ListBucket disabled such that nonexistent files return HTTP 403 instead of 404
- **WHEN:** Hosting private or custom PyPI-compatible wheel repositories on object storage like AWS S3
- **WHY:** Package resolvers such as Poetry expect HTTP 404 when probing nonexistent resources or optional metadata; returning HTTP 403 because s3:ListBucket is omitted causes resolution to fail instead of treating the resource as absent.
- **PROOF:** PyTorch issue #76557 (Pip packaging and publishing improvements in pytorch wheels for better integration with poetry, item 3) ([source](https://github.com/pytorch/pytorch/issues/76557))

### `SRE-210` — network_switch_domino (`DIAMOND-S3` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** NEVER apply preparatory configuration parameters to live network-fabric switches—even with target ports disabled—without checking vendor defect advisories across the switch-pair aggregation protocol.
- **WHEN:** Pre-staging new network switches in active-active central-bank or payment backbone data centers ahead of a scheduled weekend activation.
- **WHY:** Switch pairs coupled by control-plane aggregation protocols can propagate an undocumented configuration bug even when data ports are disabled, causing coupled switches to lose peer aggregation and simultaneously knocking out both primary and secondary sites within the same region.
- **PROOF:** ECB OMG TARGET2 Postmortem (Dec 17, 2020, Slide 7) & Deloitte Review (Jul 2021, Para. 48): On Oct 23, 2020, a preparatory config parameter applied to 4CBnet-NG switches with ports logically disconnected and disabled triggered a vendor bug (known since May 2020, absent from manuals/release notes), collapsing switch aggregation across both German sites (~11h outage; intra-region failover infeasible after 4h). ([source](https://www.ecb.europa.eu/paym/groups/pdf/omg/2020/202012/2020-12-17_item_2_3_TARGET2_incident_on_23_October_2020.pdf))

### `SRE-020` — virtiofs_fuse_virtualization (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:tla_dst_chaos`)
- **DON'T:** Do not execute live hot-switch MicroVM rollback over standard virtiofs without split FUSE generation semantics, selective read-only handle preservation, and immutable-base caching.
- **WHEN:** Performing live in-place rollback and space reclamation on unmodified KVM MicroVM guests connected via standard virtiofs.
- **WHY:** Without split FUSE generation semantics and selective read-only handle preservation, switching filesystem state underneath a live guest invalidates or corrupts active handles and stalls reclamation unless custom guest kernel modules are installed.
- **PROOF:** arXiv:2612.33321v1 ("AgentFS: Rethinking MicroVM Sandbox Filesystems for Stateful AI Agents") uses split FUSE generation semantics, selective read-only handle preservation, and immutable-base caching over standard virtiofs (with zero guest kernel modules) to achieve 14.8-300x faster durable rollback and stall-free reclamation. ([source](http://arxiv.org/abs/2612.33321v1))

### `SRE-042` — linux_cfs_quota_bug (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:tla_dst_chaos`)
- **DON'T:** NEVER enforce Kubernetes CFS CPU quotas on Linux kernels missing commit torvalds/linux 512ac99 without removing CPU limits or disabling kubelet CFS quotas.
- **WHEN:** Running Kubernetes pods with CPU limits on Linux kernels affected by the CFS quota throttling bug tracked in Kubernetes #67577.
- **WHY:** An unpatched Linux kernel bug in CFS quotas causes unnecessary CPU throttling even under low CPU utilization, triggering CPUThrottlingHigh until you upgrade to a kernel with torvalds/linux 512ac99, remove container CPU limits, or set kubelet --cpu-cfs-quota=false.
- **PROOF:** Kubernetes issues #67577 and #70585 and Linux kernel fix torvalds/linux 512ac99 cited in DevOps.SE #6494. ([source](https://devops.stackexchange.com/questions/6494/prometheus-alert-cputhrottlinghigh-raised-but-monitoring-does-not-show-it))

### `SRE-046` — speculative_isolation_boundaries (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** DO NOT co-locate untrusted multi-tenant workloads on processors lacking control-data speculative barriers.
- **WHEN:** When running shared compute nodes where local unprivileged tenants share CPU hardware with privileged contexts.
- **WHY:** Speculative execution forwards restricted data into the data cache before security checks resolve, leaking privileged memory across address spaces.
- **PROOF:** CWE-1264; CVE-2017-5754 (speculative execution and indirect branch prediction leak unauthorized data via data-cache side channels). ([source](https://cwe.mitre.org/data/definitions/1264.html))

### `SRE-047` — shared_cpu_cache_isolation (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** NEVER rely solely on architectural privilege rings or enclaves without L1D and transient-execution mitigations.
- **WHEN:** When hosting untrusted code alongside sensitive kernel memory or SGX enclaves on shared CPU cores.
- **WHY:** CPU faults and TSX aborts allow transient instructions to read restricted lines in shared L1D caches and exfiltrate them over covert timing channels.
- **PROOF:** CWE-1421; CVE-2017-5715, CVE-2018-3615 (L1D enclave data exposure), and CVE-2019-1135 (TSX Asynchronous Abort transient data leakage). ([source](https://cwe.mitre.org/data/definitions/1421.html))

### `SRE-049` — server_side_logout_revocation (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** DO NOT treat client-side cookie or browser token deletion as sufficient to terminate an authenticated session.
- **WHEN:** When implementing logout or session-termination endpoints for stateless or stateful web applications.
- **WHY:** Clearing tokens only in the browser leaves the underlying server session or bearer token active, allowing any copied token to retain full access.
- **PROOF:** CWE-1465; CVE-2026-105690 and CVE-2019-12421 (logout cleared browser client-side state while failing to revoke the session on the server). ([source](https://cwe.mitre.org/data/definitions/1465.html))

### `SRE-050` — dns_resolution_cache_ttl (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:tla_dst_chaos`)
- **DON'T:** NEVER cache DNS hostname-to-IP lookups indefinitely without honoring TTL expiration or refresh intervals.
- **WHEN:** When long-lived services or search engines resolve upstream dependencies, webhooks, or cloud endpoints.
- **WHY:** Pinning DNS results forever prevents the client from tracking backend IP failovers or load-balancer rotations, causing persistent traffic blackholing.
- **PROOF:** CWE-1473; [REF-1581] (RESTful search engine caches DNS hostname lookups forever, failing to detect when hostnames resolve to new IP addresses). ([source](https://cwe.mitre.org/data/definitions/1473.html))

### `SRE-053` — pre_auth_resource_allocation (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** DO NOT allocate disk directories, heavy state, or expensive I/O before completing caller authentication.
- **WHEN:** When designing request handlers or network tools that provision filesystem or compute resources.
- **WHY:** Executing costly operations prior to auth lets unauthenticated callers exhaust storage, inodes, or IOPS before access control rejects them.
- **PROOF:** CWE-408; CVE-2004-2458 (tool creates filesystem directories for callers prior to authenticating the user). ([source](https://cwe.mitre.org/data/definitions/408.html))

### `SRE-057` — sensitive_response_cache_headers (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** NEVER serve authenticated or sensitive HTTP payloads without explicit Cache-Control no-cache/no-store directives.
- **WHEN:** When returning user data, tokens, or auth responses through CDNs, reverse proxies, or shared caches.
- **WHY:** Omitting restrictive Cache-Control headers allows intermediate caches outside the user's trust boundary to store and serve private data to others.
- **PROOF:** CWE-524; CVE-2024-30127 (product omits no-cache in HTTP Cache-Control header, exposing sensitive cached responses). ([source](https://cwe.mitre.org/data/definitions/524.html))

### `SRE-065` — malformed_header_log_amplification (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** DO NOT log unbounded raw header payloads synchronously when HTTP parsers reject malformed incoming requests.
- **WHEN:** Edge proxies and web servers processing untrusted HTTP traffic with verbose parser error logging.
- **WHY:** Repeated malformed requests trigger high-volume log writes that fill disk partitions, stall log rotation, and bury genuine incident signals.
- **PROOF:** CWE-779; CVE-2007-0421 (server writes excessive data to logs upon receiving malformed headers). ([source](https://cwe.mitre.org/data/definitions/779.html))

### `SRE-122` — socket_timeout_implementation (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:tla_dst_chaos`)
- **DON'T:** DO NOT rely on Linux SO_RCVTIMEO or socket options that exclude DNS lookups and TLS handshakes as an end-to-end client timeout.
- **WHEN:** Implementing custom HTTP or RPC client timeouts in languages like Java that expose raw OS socket controls directly.
- **WHY:** SO_RCVTIMEO only bounds socket receive waits and omits DNS resolution, TCP setup, and TLS handshakes, allowing calls to hang well past the intended budget or fail unpredictably whenever new connections are opened.
- **PROOF:** Marc Brooker, "Timeouts, retries, and backoff with jitter" (AWS Builders' Library), warning against Linux SO_RCVTIMEO exposure in Java compared to Go's end-to-end timeout mechanisms. ([source](https://aws.amazon.com/builders-library/timeouts-retries-and-backoff-with-jitter/))

### `SRE-123` — deployment_connection_warmup (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:tla_dst_chaos`)
- **DON'T:** DO NOT serve live traffic behind tight (~20 ms) RPC timeouts without pre-establishing secure downstream connections at process startup.
- **WHEN:** Deploying new application instances into service with aggressive low-millisecond downstream call timeouts.
- **WHY:** If the client timeout timer covers connection setup, establishing a new secure TLS connection on the first requests to a fresh backend exceeds 20 ms, causing immediate post-deployment timeouts and spurious retries until connections are pooled.
- **PROOF:** Marc Brooker, "Timeouts, retries, and backoff with jitter" (AWS Builders' Library), recounting an Amazon production system hitting ~20 ms deployment timeouts cured by pre-establishing connections before taking traffic. ([source](https://aws.amazon.com/builders-library/timeouts-retries-and-backoff-with-jitter/))

### `SRE-126` — multilayer_retry_storms (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:tla_dst_chaos`)
- **DON'T:** DO NOT enable independent retries at multiple layers of a distributed call stack; retry at only a single layer.
- **WHEN:** Designing multi-tier service-oriented architectures (e.g., 5 services deep) ending in a shared database or leaf dependency.
- **WHY:** Retries multiply geometrically across layers—three retries per layer across a five-deep stack amplify failing database load by 3^5 = 243x, creating a self-inflicted retry storm that prevents the database from ever recovering.
- **PROOF:** Marc Brooker, "Timeouts, retries, and backoff with jitter" (AWS Builders' Library), calculating 243x database load amplification in a 5-layer stack with 3 retries per layer. ([source](https://aws.amazon.com/builders-library/timeouts-retries-and-backoff-with-jitter/))

### `SRE-134` — serverless_retry_circuit_breaker (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:tla_dst_chaos`)
- **DON'T:** DO NOT use per-client retry circuit breakers in architectures with hundreds or thousands of short-lived, low-volume clients.
- **WHEN:** Running serverless functions or ephemeral containers that each send small request volumes to a shared backend.
- **WHY:** With few requests per client, local failure-rate estimates have high variance, causing retry circuit breakers to trip prematurely at roughly half the configured failure threshold and collapse availability down to zero-retry levels.
- **PROOF:** Marc Brooker, "Fixing retries with token buckets and circuit breakers", demonstrating via 10/100/1000-client simulations that retry circuit breakers trip early around half the expected rate as client count scales. ([source](https://brooker.co.za/blog/2022/02/28/retries.html))

### `SRE-154` — cpu_speculative_execution_mitigation (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** DO NOT assume a CPU microcode update alone is sufficient to mitigate speculative-execution processor vulnerabilities like Meltdown and Spectre.
- **WHEN:** When patching and remediating production Linux hosts and hardware against speculative-execution vulnerabilities such as Meltdown and Spectre.
- **WHY:** Speculative-execution vulnerabilities stem from low-level processor architecture details that cannot be fully closed by a simple CPU microcode update alone; shipping only microcode leaves workloads exposed because both hardware and every layer of the software stack had to be modified to achieve mitigation.
- **PROOF:** Brendan Gregg at Percona Live 2018 ('#Linux Performance 2018', part 1): calls Meltdown and Spectre the worst issue of his career and notes that Intel could not simply release a microcode update to fix everything, forcing changes across every piece of software and hardware to mitigate them. ([source](https://www.youtube.com/watch?v=3jhl0v8MuDg))

### `SRE-156` — bgp_routing_policy_configuration (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:z3_smt`)
- **DON'T:** NEVER insert or reorder BGP prefix advertisement terms after a catch-all explicit reject term (such as REJECT-THE-REST) in sequentially evaluated policy statements.
- **WHEN:** When modifying BGP policy-statement configurations to attach communities to site-local prefixes on spine or edge routers.
- **WHY:** Because BGP policy terms evaluate sequentially top-to-bottom, any advertisement term placed after an explicit reject term is unreachable, immediately withdrawing critical site-local prefixes and severing both customer origin connectivity and engineer access.
- **PROOF:** Tom Strickx and Jeremy Hartman (Cloudflare June 21, 2022 outage postmortem) showing AGGREGATES-OUT terms 4-ADV-SITE-LOCALS and 6-ADV-SITE-LOCALS placed after REJECT-THE-REST withdrew site-local prefixes across 19 data centers. ([source](https://blog.cloudflare.com/cloudflare-outage-on-june-21-2022/))

### `SRE-158` — clos_network_internal_load_balancing (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:tla_dst_chaos`)
- **DON'T:** DO NOT assume internal PoP load balancers will maintain cluster-proportional traffic distribution if BGP site-local prefix advertisements are withdrawn.
- **WHEN:** When operating Multi-Colo PoP Clos networks with unequally sized compute clusters behind BGP-dependent internal load balancers.
- **WHY:** Withdrawing site-local prefixes prevents the internal load balancer (e.g., Multimog) from forwarding requests between servers inside the PoP, forcing small compute clusters to absorb the same request volume as the largest clusters and overload.
- **PROOF:** Tom Strickx and Jeremy Hartman (Cloudflare June 21, 2022 outage postmortem) explaining how site-local prefix withdrawal disabled Multimog inter-server forwarding in MCPs and overloaded smaller compute clusters. ([source](https://blog.cloudflare.com/cloudflare-outage-on-june-21-2022/))

### `SRE-162` — clock_monotonicity_and_leap_seconds (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:tla_dst_chaos`)
- **DON'T:** NEVER subtract two calls to a non-monotonic wall-clock API (such as Go's pre-monotonic time.Now()) to measure request RTT or elapsed intervals.
- **WHEN:** When timing fast sub-second operations such as internal recursive DNS lookups across leap seconds or backward NTP adjustments.
- **WHY:** If the wall clock rewinds by 1 second during a leap second while an upstream resolver answers in milliseconds, end minus start produces a negative duration, breaking any code that assumes elapsed time is at worst zero.
- **PROOF:** John Graham-Cumming (Cloudflare Jan 1, 2017 leap second postmortem) showing RRDNS computed negative rtt values from Go's time.Now() during the New Year's Day leap second. ([source](https://blog.cloudflare.com/how-and-why-the-leap-second-affected-cloudflare-dns/))

### `SRE-163` — weighted_upstream_selection_panics (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:tla_dst_chaos`)
- **DON'T:** NEVER pass unvalidated or smoothed latency metrics into selection functions that panic on negative inputs (such as Go's rand.Int63n()).
- **WHEN:** When performing weighted upstream server selection using rolling or smoothed RTT measurements in production request paths.
- **WHY:** Although smoothing absorbs a single negative sample, several consecutive negative timestamps during a clock rewind pull the smoothed value below zero, causing rand.Int63n() to panic and fail CNAME DNS resolutions before contacting upstreams.
- **PROOF:** John Graham-Cumming (Cloudflare Jan 1, 2017 leap second postmortem) detailing how smoothed negative RTTs in RRDNS were passed to Go's rand.Int63n(), causing panics across 102 data centers. ([source](https://blog.cloudflare.com/how-and-why-the-leap-second-affected-cloudflare-dns/))

### `SRE-164` — non_monotonic_clock_defensive_guards (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:tla_dst_chaos`)
- **DON'T:** DO NOT record or retain negative timestamp deltas in performance-tracking state when forced to measure intervals with a non-monotonic clock.
- **WHEN:** When maintaining rolling server latency or health statistics in runtimes without a guaranteed monotonic clock source.
- **WHY:** Once a negative interval poisons smoothed state, the corrupted negative value persists across subsequent requests until the clock finishes rewinding or processes are restarted, continuously triggering selection errors.
- **PROOF:** John Graham-Cumming (Cloudflare Jan 1, 2017 leap second postmortem) explaining the patch where RRDNS checks for negative deltas and forgets current upstream performance until the clock stops rewinding. ([source](https://blog.cloudflare.com/how-and-why-the-leap-second-affected-cloudflare-dns/))

### `SRE-177` — kubernetes_cpu_scheduling (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:tla_dst_chaos`)
- **DON'T:** NEVER set tight Kubernetes CPU limits on latency-sensitive multi-threaded services assuming <20% average CPU utilization prevents throttling.
- **WHEN:** When a multi-threaded runtime (Go, JVM, Node.js workers) runs inside a container with a Kubernetes CPU limit enforced by Linux CFS.
- **WHY:** Kubernetes configures cpu.cfs_period_us to 100ms and grants an aggregate quota across all cores; 8 parallel threads handling a burst exhaust the full 200ms budget in 10-15ms and the kernel parks every thread for the remaining 85-90ms of the window, spiking tail latency while average CPU looks idle.
- **PROOF:** Linux CFS quota analysis shows 8 parallel threads burning a 2-core 200ms quota in 10-15ms inside the default 100,000us cpu.cfs_period_us window, causing severe p99/p99.9 tail latency spikes even at 15-30% 1-minute average CPU. ([source](https://autonomops.ai/blog/kubernetes-cpu-throttling/))

### `SRE-178` — kubernetes_cpu_scheduling (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:tla_dst_chaos`)
- **DON'T:** DO NOT enforce Kubernetes CPU limits on unpatched Linux kernels suffering CFS bursty-task-migration accounting bugs for latency-critical pods.
- **WHEN:** When deploying Kubernetes workloads with CPU limits on nodes running older Linux kernels with CFS quota accounting defects.
- **WHY:** Upstream CFS bandwidth accounting errors on bursty task migration prematurely deplete container quota and throttle runnable threads even below their configured allocation, causing random multi-hundred-millisecond freezes, liveness probe failures, and dropped TCP connections.
- **PROOF:** Omio's GKE production postmortem documented random application stalls, dropped health checks, and broken TCP connections traced to Linux kernel CFS bursty task migration tracking errors, prompting removal of CPU limits. ([source](https://engineering.omio.com/cpu-limits-and-aggressive-throttling-in-kubernetes-c5b20bd8a718))

### `SRE-184` — retry_fanout_amplification (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:tla_dst_chaos`)
- **DON'T:** DO NOT layer proxy/load-balancer retries on top of services that perform concurrent downstream fan-out per request without global concurrency budgets
- **WHEN:** Operating Envoy/load-balancer automatic retries in front of services that fan out parallel cache or DB queries per request
- **WHY:** Each proxy retry multiplies total downstream fan-out and cache-fill traffic onto already CPU-starved workers and shared Redis pools, turning marginal latency degradation into catastrophic cache OOM and connection exhaustion.
- **PROOF:** PostHog Feature Flags Outages (2025-10-21): under CPU pressure, Envoy LB retries spawned new concurrent requests, each issuing multiple concurrent Redis reads and Postgres->Redis cache transfers, exhausting Redis memory and connections (38% error rate). ([source](https://github.com/PostHog/post-mortems/blob/main/2025-10-21-feature-flags-recurring-outages.md))

### `SRE-187` — redis_startup_readiness (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:tla_dst_chaos`)
- **DON'T:** NEVER treat TCP port connectivity on Redis startup as proof that the server is ready to execute commands.
- **WHEN:** Configuring microservice startup ordering, Kubernetes TCP readiness probes, or client pools against persisted Redis instances.
- **WHY:** Redis opens its listening TCP socket before finishing loading persisted datasets into memory. Clients and health checks that treat an open TCP port as service readiness immediately fail with 'LOADING Redis is loading the dataset in memory' exceptions until initialization completes.
- **PROOF:** Redis issue #4624 (https://github.com/redis/redis/issues/4624, referencing Spring Jira DATAREDIS-757): reports client crashes with 'LOADING Redis is loading the dataset in memory' because Redis opens its TCP port before dataset loading finishes. ([source](https://github.com/redis/redis/issues/4624))

### `SRE-192` — regex_engine_complexity_and_memory_guarantees (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** NEVER rely on lazy quantifiers to make backtracking regex engines safe against super-linear worst-case inputs, and DO NOT run RE2 in thread pools without a shared regex cache.
- **WHEN:** When matching untrusted network payloads against dynamic rule sets in multi-threaded edge proxies or WAFs.
- **WHY:** Lazy quantifiers only alter match preference on succeeding paths and still explore exponential/super-linear backtracking trees on non-matching suffixes; switching to Thompson NFA/DFA (RE2) guarantees linear time per byte, but duplicating compiled DFAs per worker thread explodes memory usage.
- **PROOF:** Cloudflare July 2, 2019 postmortem showed changing .*.*=.*; to lazy .*?.*?=.*; still required 5,353 backtracking steps on 20 'x' characters when the trailing semicolon failed; Cloudflare's 'Making the WAF 40% faster' postmortem noted per-thread RE2 DFA compilation caused massive memory consumption until a cross-thread shared regex cache was added. ([source](https://blog.cloudflare.com/details-of-the-cloudflare-outage-on-july-2-2019/))

### `SRE-193` — stale_cache_dnssec_timebomb (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:tla_dst_chaos`)
- **DON'T:** NEVER allow DNS or cryptographic caches to retain stale signed zones indefinitely after ingestion/parse errors, and DO NOT rely on per-request internal override tags if intra-PoP cache forwarding strips them.
- **WHEN:** When implementing local zone preloading, stale-cache fallbacks, and request-tagged emergency overrides in distributed DNS resolvers.
- **WHY:** Indefinite stale fallback masks ingestion failures for days or weeks until cryptographic signatures expire simultaneously across non-restarted hosts, turning a silent parser bug into a delayed global outage that resists request-tag overrides when peers forward un-tagged cache lookups.
- **PROOF:** Cloudflare October 4, 2023 1.1.1.1 postmortem: long-running nodes kept the pre-September 21 root zone in memory after ZONEMD parse failures until DNSSEC signatures expired two weeks later on October 4 at 07:00 UTC, spiking SERVFAILs from 3% to 15% for 4 hours; the initial 'rec_disable_static' override rule failed because forwarded cache misses stripped internal request tags. ([source](https://blog.cloudflare.com/1-1-1-1-lookup-failures-on-october-4th-2023/))

### `SRE-197` — bootstrap_healthcheck_eviction (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:tla_dst_chaos`)
- **DON'T:** NEVER allow cold-start metadata bootstrap on request-serving hosts to share CPU/memory pools with live request handling behind health-check evictors
- **WHEN:** Recovering a stateful routing fleet after a fleet-wide restart or cold-start event under live production traffic
- **WHY:** Bootstrap cache population starves request-processing resources, driving up request latency so load balancers declare restarting nodes unhealthy and evict them—creating a restart-eviction loop that turns a brief fix into an hours-long metered crawl.
- **PROOF:** AWS Kinesis Event in US-EAST-1 (Nov 25, 2020): recovering the multi-thousand-server front-end fleet could only proceed at a few hundred servers per hour because shard-map population contended with incoming request handling, threatening slow-host health-check eviction and extending full recovery to 10:23 PM PST. ([source](https://aws.amazon.com/message/11201/))

### `SRE-199` — recovery_congestive_collapse (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:tla_dst_chaos`)
- **DON'T:** NEVER allow control-plane lease managers or load-balancer health-check failovers to operate unbounded when upstream propagation backlogs delay new instance networking
- **WHEN:** Designing multi-stage compute, VPC network-propagation, and load-balancer recovery pipelines after an upstream control-plane outage
- **WHY:** Post-outage lease reacquisition times out under queue depth and re-queues itself (congestive collapse), while premature target admission before VPC state propagates triggers oscillating health checks that auto-evict healthy capacity across AZs.
- **PROOF:** AWS DynamoDB Disruption in US-EAST-1 (Oct 19–20, 2025): after DynamoDB DNS recovered at 2:25 AM PDT, EC2 DropletWorkflow Manager entered congestive collapse re-establishing timed-out droplet leases until selective host restarts at 4:14 AM; Network Manager's propagation backlog then left new instances unroutable, causing NLB health-check thrashing and AZ failovers until 2:09 PM PDT. ([source](https://aws.amazon.com/premiumsupport/technology/pes/))

### `SRE-200` — heartbeat_payload_amplification (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:tla_dst_chaos`)
- **DON'T:** NEVER balance partitioned workloads solely by throughput or I/O while sizing per-host health-check heartbeats proportionally to partition count
- **WHEN:** Designing cluster placement and liveness-heartbeat protocols for multi-tenant streaming or sharded storage cells
- **WHY:** Skewed workloads with many idle or low-throughput shards pass I/O-based balancers but inflate heartbeat payloads past transmission deadlines, tricking the cell manager into evicting healthy hosts and triggering a cascading shard-redistribution storm.
- **PROOF:** AWS Kinesis Data Streams Event in US-EAST-1 (July 30, 2024): during a 9:09 AM PDT deploy on an internal cell with many ultra-low-throughput shards, the cell manager packed huge shard counts onto a few hosts; oversized per-shard status messages timed out, causing false-positive failure evictions and connection-provisioning overload (2:45 PM–9:37 PM PDT). ([source](https://aws.amazon.com/premiumsupport/technology/pes/))

### `SRE-201` — fail_static_expiry_and_state_loss (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:tla_dst_chaos`)
- **DON'T:** NEVER allow datacenter maintenance automation to deschedule logical cluster-manager groups across physical failure domains or rely on ephemeral unpersisted control-plane state under short fail-static windows
- **WHEN:** Automating cluster maintenance scheduling and designing fail-static network control planes across multi-region cloud fabrics
- **WHY:** Logical cluster groupings that cross physical boundaries bypass geographic fault isolation, and once a brief fail-static grace period expires, rebuilding non-persisted network-control state over an already-congested fabric multiplies recovery time by an order of magnitude.
- **PROOF:** Google Cloud Networking Incident #19009 (June 2, 2019): a maintenance event in one physical datacenter at 11:45 US/Pacific descheduled logical clusters spanning multiple physical locations; after a few minutes of fail-static operation, BGP routes withdrew across US-central/east/west2/northamerica-northeast1/southamerica-east1 for up to 4h 25m while lost non-persisted control-plane config had to be rebuilt over the congested network. ([source](https://status.cloud.google.com/incident/cloud-networking/19009))

### `SRE-208` — gray_failure_active_active (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:tla_dst_chaos`)
- **DON'T:** NEVER design active-active failover triggers solely around total link/node death without automated gray-failure isolation and backpressure circuit breakers on cross-site state sync.
- **WHEN:** Operating active-active payment authorization data centers where each site continuously synchronizes transaction state with its peer.
- **WHY:** A partial hardware failure does not trip hard-down failover detectors, yet keeps the degraded primary site alive enough to pump delayed or malformed synchronization traffic into the healthy peer, saturating the peer's message backlog and taking down 100% of processing.
- **PROOF:** Visa Europe response to UK Treasury Committee (Jun 15, 2018) & BoE Supervisory Action (Mar 2019): On Jun 1, 2018 (14:35-00:45 BST), a partial switch component failure in Visa's primary UK DC failed to trigger local failover and flooded the secondary active-active DC with sync backlog, failing 5.2M European card transactions (2.4M UK). ([source](https://www.parliament.uk/globalassets/documents/commons-committees/treasury/correspondence/2017-19/visa-response-150618.pdf))

### `SRE-209` — settlement_fallback_corruption (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:sql_db_repro`)
- **DON'T:** NEVER allow a fallback gross-settlement path to execute without enforcing its structural batch-size bounds and guaranteeing atomicity between ledger postings and balance updates.
- **WHEN:** Operating tiered financial settlement engines where a primary optimization solver hands residual unsettled batches to a simpler gross-settlement fallback.
- **WHY:** When extreme volume pushes the primary solver into a timeout loop, the fallback receives an abnormally large unsettled batch exceeding its hardcoded connection limit and aborts mid-run; if postings commit while balance updates are skipped, subsequent trades settle against stale balances.
- **PROOF:** ECB Deloitte External Review of TARGET Services (Jul 2021, Paras. 41-43): On May 25, 2020 (740k instructions vs 340k 2019 avg), an NTS job hit 53GB/50GB OOM, the MOM solver looped and timed out, and the fallback Gross algorithm breached its 250-UoR limit and aborted—leaving 22 cash balances and 1,835 securities positions un-updated while postings applied, causing invalid settlements during a 12-hour outage. ([source](https://www.ecb.europa.eu/press/pr/date/2021/html/Report_external_review_TARGET_Services_incidents_2020.en.pdf))

### `SRE-217` — cache_miss_scatter_amplification (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:tla_dst_chaos`)
- **DON'T:** DO NOT front a sharded-database scatter query (fan-out to all shards) with an in-memory cache on a high-volume boot path without a bounded fallback or matching sharding key, even if the cached data is immutable.
- **WHEN:** When rolling out cache control-plane changes or Consul/service-discovery upgrades in front of horizontally sharded SQL datastores.
- **WHY:** Near-100% cache hit rates mask superlinear O(N_shards) query amplification; when faster cache-ring repairs (like Mcrib) accelerate node churn, even moderate cache-hit drops flood every shard with scatter queries, causing DB timeouts that prevent cache refills and trap the cluster in a metastable failure state.
- **PROOF:** Slack's Feb 22, 2022 outage postmortem ("Slack's Incident on 2-22-22", Apr 26, 2022): sequential Consul agent restarts on 25% of hosts caused Mcrib to flush/replace Memcached nodes; misses on immutable Group DM lookups hit a Vitess keyspace sharded by user rather than channel, fanning scatter queries to every shard and locking the system in metastable overload until client boots were throttled. ([source](https://slack.engineering/slacks-incident-on-2-22-22/))

### `SRE-218` — proxy_slot_allocation_staleness (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:tla_dst_chaos`)
- **DON'T:** NEVER write a fixed-slot load-balancer syncer that attempts to allocate slots for newly registered backends before reclaiming slots held by terminated instances.
- **WHEN:** When maintaining fixed-capacity runtime server templates (e.g., HAProxy Runtime API slots) synced from a dynamic autoscaling service catalog.
- **WHY:** Exceeding the static N*M slot ceiling causes add-before-delete sync loops to abort early and leave stale entries pinned; hours later, routine evening scale-down (which terminates oldest hosts first) deletes the minority of legacy backends still present in the frozen proxy state, causing sudden 503 outages.
- **PROOF:** Slack's May 12, 2020 outage postmortem ("A Terrible, Horrible, No-Good, Very Bad Day at Slack", Jun 29, 2020): a morning 75% webapp scale-up exceeded HAProxy's N*M runtime slots; `haproxy-server-state-management` failed trying to seat new hosts before freeing dead ones, freezing stale host lists for 8 hours until 4:45 PM PST evening scale-down preferentially terminated the only older hosts still in HAProxy state. ([source](https://slack.engineering/a-terrible-horrible-no-good-very-bad-day-at-slack/))

### `SRE-220` — zonal_upgrade_raid_cache_quorum (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:tla_dst_chaos`)
- **DON'T:** NEVER advance an automated zonal rolling OS upgrade on a quorum-replicated database before verifying both that rebuilt nodes have warm row caches and that no earlier zone exhibited degraded disk rebuild speeds.
- **WHEN:** When executing zonal rolling OS upgrades on 3-zone ScyllaDB/Cassandra clusters using ephemeral local NVMe RAID-mirrored to persistent disks.
- **WHY:** Taking an entire zone offline removes 33% of capacity and leaves zero quorum margin for ~45 minutes while RAID copies persistent disks onto wiped local NVMe SSDs; advancing to the next zone while prior nodes have cold row caches and a subtly degraded SSD collapses quorum and amplifies retry storms.
- **PROOF:** Discord's Nov 6, 2023 authentication outage postmortem ("25% or 6 to 4", 10:52–11:43 AM PST): after upgrading zone [b] of `scylla-authentication` (where `b-2` had a subtly degraded NVMe SSD slowing its RAID sync), draining zone [c] after a 10-minute wait—with ~45-minute RAID restore lock-in and cold row caches—triggered client retry storms and collapsed HTTP 200 availability to ~25% for 50 minutes. ([source](https://discord.com/blog/25-percent-or-6-to-4-the-11-6-23-authentication-outage))

### `SRE-229` — service_discovery_cascades (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:tla_dst_chaos`)
- **DON'T:** NEVER restart service-discovery agents in-place on stateful cache nodes if agent shutdown automatically deregisters healthy cache capacity and rebalances hash rings.
- **WHEN:** When rolling upgrades across service-discovery agents such as Consul co-located with distributed memory caches shielding relational shards.
- **WHY:** Sequential agent deregistrations trigger continuous cache-routing churn and mass cache misses, unleashing scatter queries onto backend database keyspaces that lock the system into self-sustaining overload even after the upgrade is paused.
- **PROOF:** Slack Feb 22, 2022 Postmortem ("Double Trouble with Datastores"): Routine sequential Consul agent upgrades on memcached nodes deregistered cache instances, destabilizing Mcrib hash rings and flooding Vitess/MySQL keyspaces with scatter queries that persisted after pausing upgrades. ([source](https://slack.engineering/slacks-incident-on-2-22-22/))

### `SRE-230` — mysql_cross_region_failover (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:tla_dst_chaos`)
- **DON'T:** NEVER permit Raft-based database failover tools like Orchestrator to auto-promote MySQL primaries across regional WAN boundaries on brief partitions
- **WHEN:** Configuring multi-datacenter MySQL topology managers with automated leader election and asynchronous cross-region replication
- **WHY:** A sub-minute WAN partition lets remote quorum nodes promote a lagging cross-region replica, stranding recent primary writes on the isolated DC so automatic failback is impossible without data loss while trapping the app tier behind cross-continental write RTTs.
- **PROOF:** GitHub postmortem (October 21–22, 2018; 24h 11m degradation): a 43-second optical link partition in US-East allowed US-West + public-cloud Orchestrator nodes to form Raft quorum and promote US-West MySQL primaries, stranding unreplicated East writes (954 writes on one busy cluster) and forcing East app tiers into fatal cross-country write latency for 40+ minutes before multi-TB backup restores. ([source](https://blog.github.com/news-insights/company-news/oct21-post-incident-analysis/))

### `SRE-231` — metastable_cache_scatter (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:tla_dst_chaos`)
- **DON'T:** NEVER pair eager cache-node replacement/flushing with cache-miss Vitess scatter queries across all shards without overload shedding
- **WHEN:** Designing cache membership control planes or servicing high-fanout client boot queries behind sharded SQL keyspaces
- **WHY:** Faster automated cache-ring repair accelerates cache cold-churn during rolling maintenance; once cache misses force fan-out scatter queries across every database shard, DB latency timeouts prevent cache repopulation and trap the system in a self-sustaining metastable collapse.
- **PROOF:** Slack 2-22-22 postmortem (February 22, 2022): a 25% Consul agent upgrade transiently deregistered Memcached nodes; Slack's faster Mcrib control plane immediately swapped in empty spares and flushed rejoining nodes, dropping cache hit rates until Group DM client-boot queries triggered Vitess scatter queries across every user-sharded keyspace shard on any miss—locking caches and DBs in a metastable failure state even after Consul restarts paused. ([source](https://slack.engineering/slacks-incident-on-2-22-22/))

### `SRE-232` — service_mesh_discovery_cascade (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:tla_dst_chaos`)
- **DON'T:** NEVER mass-restart all service mesh proxy pods simultaneously while retaining zero-endpoint Kubernetes Services during control-plane version skew.
- **WHEN:** When a service mesh (e.g. Linkerd) stops receiving endpoint updates due to etcd or apiserver timeouts and operators attempt a fleet-wide restart.
- **WHY:** Cold-starting every mesh router wipes its last-known-good routing cache and forces all proxies to re-parse the full Kubernetes discovery snapshot simultaneously; if any Service was scaled to 0 replicas and version skew causes the proxy parser to throw on empty Endpoints, localized stale routing escalates into a 100% platform blackhole.
- **PROOF:** Monzo October 27, 2017 outage (~1.5h impacting current account payments and prepaid cards): two weeks after growing etcd from 3 to 9 nodes, an etcd/apiserver timeout stalled Linkerd endpoint updates; restarting all several hundred Linkerd instances at 14:26 triggered a NullPointerException parsing a Service scaled to 0 replicas, collapsing the entire platform at 15:13 until the empty Service was deleted at 15:31. ([source](https://community.monzo.com/t/resolved-current-account-payments-may-fail-major-outage-27-10-2017/26296?page=5))

### `SRE-233` — kubernetes_control_plane_dns_coupling (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:tla_dst_chaos`)
- **DON'T:** NEVER roll out a cluster-wide DaemonSet telemetry agent globally using only small staging clusters and short soak windows when node-local DNS caching masks control-plane collapse.
- **WHEN:** When deploying per-node observability agents that execute Kubernetes API operations whose cost scales with cluster size across heterogeneous fleet sizes.
- **WHY:** Small staging clusters never hit the O(nodes * objects) kube-apiserver saturation cliff, while on-node DNS caches serve stale-but-valid records for ~20 minutes after control-plane failure—letting a fast fleet rollout finish propagating to every large cluster before simultaneous DNS expiration triggers total service-discovery failure and locks admins out of kubectl.
- **PROOF:** OpenAI December 11, 2024 outage (3:16 PM-7:38 PM PST, 4h22m full unavailability across ChatGPT, API, and Sora): a 3:12 PM PST telemetry rollout caused thousands of nodes to run cluster-size-scaling Kubernetes API calls; node DNS caching served stale records for ~20 minutes until cache expiry broke service discovery globally while apiserver saturation blocked rollbacks. ([source](https://status.openai.com/incidents/ctrsv3lwd797))

### `SRE-234` — ingress_proxy_oom_retry_loop (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:tla_dst_chaos`)
- **DON'T:** NEVER configure an ingress proxy's internal max heap or buffer cap higher than its Kubernetes pod memory cgroup limit, nor roll filter-chain reorderings globally across regions.
- **WHEN:** When operating Envoy or edge ingress proxies in Kubernetes behind mobile/client SDKs that automatically retry dropped connections.
- **WHY:** A simultaneous global proxy crash converts normal traffic into a synchronized client-retry thundering herd on restart; any freshly booted proxy pod whose internal memory limit exceeds its Kubernetes cgroup limit accepts the retry flood, exceeds the pod memory ceiling before internal backpressure triggers, gets OOMKilled by kubelet, and stays trapped in an infinite crash loop.
- **PROOF:** Spotify April 16, 2025 global outage (12:20-15:45 UTC): reordering custom Envoy rate-limiting filters across all regions simultaneously crashed every Envoy instance at 12:18 UTC; client retry storms spiked ingress load and exposed Envoy max heap exceeding Kubernetes pod memory limits, locking EU and US Envoy pods in OOMKill CrashLoopBackOff until perimeter capacity was scaled up. ([source](https://engineering.atspotify.com/2025/5/incident-report-spotify-outage-on-april-16-2025))

### `SRE-235` — coredns_ndots_amplification_cascade (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:tla_dst_chaos`)
- **DON'T:** NEVER run uncached Node.js or short-lived HTTP client pools with default Kubernetes ndots:5 against statically low-memory CoreDNS pods while hosting cluster alerting solely inside the cluster.
- **WHEN:** When microservices repeatedly open short-lived connections to external domains (under 5 dots) without pod-local DNS caching or NodeLocal DNSCache.
- **WHY:** Default ndots:5 amplifies every single uncached external lookup into up to 10 sequential search-domain queries (A+AAAA across search paths), turning a minor downstream retry spike into a 10x CoreDNS QPS flood that OOM-kills tightly capped CoreDNS pods; simultaneously, in-cluster Prometheus/Alertmanager cannot resolve external paging endpoints, blinding incident response.
- **PROOF:** Zalando Fashion Store January 7, 2019 outage (>1 hour): downstream timeouts caused client retries on a Node.js aggregation service (no DNS cache, short HTTP connection lifetime, ndots:5 producing 10 DNS queries per external lookup), OOM-killing all 100Mi-limited CoreDNS pods in a continuous crash loop and disabling internal cluster alerting until memory limits were raised to 2000Mi. ([source](https://github.com/coredns/coredns/issues/2554))

### `SRE-239` — edge_fallback_retry_amplification (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:tla_dst_chaos`)
- **DON'T:** NEVER layer independent fallback-and-retry paths in both an edge proxy and client applications against a shared central service, nor cap aggregate node open files at 10,000 for sidecar proxies.
- **WHEN:** When edge-local caches/gateways and client edge apps both implement independent fallback routing to central microservices fronted by auth sidecars.
- **WHY:** A cache URI mismatch returning 404s silently fails over 100% of edge traffic to the central API, where latency triggers retries at both the proxy and client-bypass layers (4x traffic amplification); the surge exhausts per-node open-file limits inside sidecar proxies and oscillates backend pools in and out of load-balancer health checks.
- **PROOF:** Target June 15, 2019 Father's Day outage (~2h across ~1,800 stores plus 4:05-4:36 PM CT relapse): a June 3 SDM Proxy URI mismatch returned 404s from Autobahn store caches, silently routing all POS scans to central ILS; stacked SDM Proxy + POS bypass retries amplified load ~4x, pushing datastore reads to 1.5s p95, hitting a 10,000-FD worker cap on Go-Proxy sidecars, and flapping 50% of ILS instances unhealthy. ([source](https://tech.target.com/blog/hardening-the-registers))

### `SRE-241` — crd_conversion_webhook_deadlock (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:tla_dst_chaos`)
- **DON'T:** NEVER upgrade CRDs with a conversion webhook or deploy admission webhooks without isolating webhook pods, availability gates, and API server cacher retry load.
- **WHEN:** When upgrading operators like cert-manager across CRD schema versions (e.g., v1alpha3 to v1) in production Kubernetes clusters.
- **WHY:** When kube-apiserver cacher runs ListAndWatch across existing CRD objects, every un-migrated resource invokes synchronous conversion webhook HTTP calls; if webhook endpoints are unavailable or overwhelmed by the burst, cacher retry loops exhaust API server capacity and push every node's kubelet into NotReady.
- **PROOF:** cert-manager GitHub issue #4187 (July 2021 EKS outage): upgrading cert-manager v1.0.3 -> v1.3.1 triggered storage/cacher ListAndWatch CRD conversion webhook bursts (Post https://cert-manager-webhook.cert-manager.svc:443/convert?timeout=30s: no endpoints available), saturating kube-apiserver until all cluster nodes went NotReady and had to be terminated. ([source](https://github.com/cert-manager/cert-manager/issues/4187))

### `SRE-243` — gossip_recovery_amplification (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:tla_dst_chaos`)
- **DON'T:** NEVER allow fleet orchestration agents to queue unbounded state updates with exponential backoff against an expired control-plane mTLS CA and reconnect simultaneously into a gossip/CRDT mesh without rate-limiting or snapshot re-seeding.
- **WHEN:** Designing distributed control-plane recovery paths where edge agents buffer state mutations and sync via a peer-to-peer gossip or CRDT engine after an outage.
- **WHY:** Re-establishing control-plane trust turns queued local backlogs into a synchronized thundering herd of gossip diffs, saturating top-of-rack and upstream switch bandwidth and prolonging the outage after the initial failure is fixed.
- **PROOF:** Fly.io Infra Log (October 22, 2024): an expired long-lived Consul CA certificate broke worker connections; re-keying Consul triggered backlogged flyd state updates through Corrosion, generating ~150 GB/s of gossip traffic that saturated upstream switch links until Corrosion was re-seeded from a snapshot. ([source](https://fly.io/infra-log/2024-10-26/))

### `SRE-244` — kv_prefix_decommission_collision (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:tla_dst_chaos`)
- **DON'T:** NEVER use unanchored prefix matching on hierarchical key-value paths in host decommissioning scripts, and NEVER assign a fresh mesh IPv4 address during live WireGuard recovery.
- **WHEN:** Implementing automated node teardown or peer-pruning workflows against hierarchical KV stores (such as Consul KV) for overlay or WireGuard mesh topologies.
- **WHY:** One node ID that is a string prefix of another causes silent over-deletion of healthy peers, while minting a replacement mesh IP invalidates existing peer routing tables and breaks active private-network sessions.
- **PROOF:** Fly.io Infra Log (June 4, 2024): unexpected prefix matching on a Consul KV path during host decommissioning deleted two WireGuard mesh nodes instead of one, and manual reconfiguration assigned a host a new mesh IPv4 address, breaking 6PN private networking. ([source](https://fly.io/infra-log/2024-06-08/))

### `SRE-245` — dataplane_jit_controlplane_coupling (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:tla_dst_chaos`)
- **DON'T:** DO NOT place synchronous central control-plane API lookups inside the data-plane WireGuard INIT packet sniffing and just-in-time peer-installation path on edge gateways.
- **WHEN:** Building multi-tenant VPN or overlay gateways (e.g., WireGuard-over-WebSockets) that dynamically authenticate or install peers on incoming handshake packets.
- **WHY:** Burst connection churn from orchestration workloads turns handshake sniffing into a central-API lock contention storm, stalling the gateway event loop and blackholing even already-authorized traffic.
- **PROOF:** Fly.io Infra Log (May 23, 2025): Frankfurt (fra) WireGuard-over-Websockets gateways became unresponsive due to contention in the JIT peer-install path—which sniffs WireGuard INIT packets and queries the central API—under heavy churn from Fly Managed Postgres (MPG). ([source](https://fly.io/infra-log/2025-05-24/))

### `SRE-246` — metadata_format_false_absence_503 (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:tla_dst_chaos`)
- **DON'T:** DO NOT deploy replication metadata format changes to edge proxies without version-fenced deserialization fallbacks that distinguish parse failures from deleted backends.
- **WHEN:** Updating shared service-discovery or routing metadata schemas consumed by stateless edge L4/L7 reverse proxies across distributed nodes.
- **WHY:** Proxies that interpret incompatible or partially replicated metadata records as empty endpoint sets immediately sever traffic to healthy backends and emit 503s rather than holding last-known-good routes.
- **PROOF:** Fly.io Infra Log (September 24, 2026): a Corrosion replication metadata format change rolled out in São Paulo (gru) caused metadata inconsistency across nodes, making fly-proxy treat healthy backends as missing and serve HTTP 503s for ~2.5 hours. ([source](https://fly.io/infra-log/broken-routing-gru/))

### `SRE-262` — capacity_tooling_and_cold_restart_scaling (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:tla_dst_chaos`)
- **DON'T:** NEVER allow operational capacity-removal tools to drop a core stateful subsystem below its minimum quorum without rate-limiting, nor assume cold-restart times remain bounded after years of data growth
- **WHEN:** When running routine fleet-shrinking playbooks on long-lived foundational storage or metadata subsystems
- **WHY:** A single input typo can pull shared capacity beneath critical metadata subsystems whose cold-restart integrity checks have not been exercised across years of growth, stretching recovery to hours and breaking dependent status consoles.
- **PROOF:** AWS S3 US-EAST-1 Disruption Summary (February 28, 2017): a parameter input error in a billing-debugging playbook removed capacity supporting S3's index and placement subsystems, forcing a full cold restart never run at modern regional scale; S3 PUTs failed until 1:54 PM PST, EC2/EBS/Lambda degraded, and individual Service Health Dashboard status updates were blocked until 11:37 AM PST due to S3 dependency. ([source](https://aws.amazon.com/message/41926/))

### `SRE-263` — destructive_maintenance_safety_interlocks (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:tla_dst_chaos`)
- **DON'T:** NEVER rely solely on remote orchestration checks to confirm a host is idle before OS reinstallation without a local self-preservation lock on the target host itself
- **WHEN:** When automating OS upgrades or hardware repurposing across sharded master-replica database fleets
- **WHY:** A bug in the remote orchestrator bypasses replica redundancy by wiping both masters and replicas at once, leaving zero live copies and forcing multi-day serial binary-log replay from cold backups.
- **PROOF:** Dropbox Outage Post-Mortem (January 10-12, 2014): during a 5:30 PM PT OS upgrade, a script bug caused remote state verification to fail and reinstall active master-replica database pairs simultaneously; partial service returned in ~3 hours, but full core service recovery via binlog replay took until Sunday 4:40 PM PT (~47 hours). ([source](https://dropbox.tech/infrastructure/outage-post-mortem))

### `SRE-264` — schema_capacity_runway_and_ddl_locks (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:sql_db_repro`)
- **DON'T:** NEVER defer migrating high-velocity primary-key columns from 32-bit INT to 64-bit BIGINT until near saturation on the assumption that fixes can be applied reactively
- **WHEN:** When an append-heavy events or audit table approaches the 2,147,483,647 signed 32-bit integer ceiling in production
- **WHY:** Even when teams know the risk and diagnose overflow in minutes, executing a blocking schema migration across billions of rows takes hours of downtime during which the entire application is frozen read-only.
- **PROOF:** Basecamp 3 'Big Integer' Postmortem (November 8, 2018): Basecamp 3's events table hit 2,147,483,647 rows, locking all writes into read-only mode for nearly 5 hours—despite the issue being known beforehand and diagnosed in ~8 minutes—because altering the 2.14B-row table took ~3 hours. ([source](https://37signals.com/podcast/big-integer/))

### `SRE-004` — container_cluster_networking (`SCAR-S2` · `CRAFT` · `CODE-PROVABLE:tla_dst_chaos`)
- **DON'T:** Do NOT deploy Redis Cluster across multiple hosts inside Docker containers using default node self-advertisement without `announce-ip` and `announce-port` (or externally routable address overrides).
- **WHEN:** Running a multi-host Redis Cluster where nodes execute inside Docker containers behind internal container network interfaces.
- **WHY:** Without explicit `announce-ip` and `announce-port` configuration (analogous to Redis Sentinel), each containerized Redis node advertises its internal Docker IP/port over the cluster bus, which is unroutable from peers on separate hosts and prevents cluster communication.
- **PROOF:** Production Docker cluster issue redis/redis#2527 ("Redis cluster should support announce-ip & announce-port") documents Dockerized Redis nodes advertising their internal Docker addresses, which are unreachable from cluster nodes on other hosts. ([source](https://github.com/redis/redis/issues/2527))

### `SRE-068` — memory_sizing_operator_precedence (`SCAR-S2` · `CRAFT` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** NEVER write unparenthesized ternary or mixed-precedence expressions inside buffer size and bounds calculations.
- **WHEN:** Systems services, runtimes, or native agents computing allocation sizes in C-like expressions.
- **WHY:** Unexpected operator precedence miscomputes required buffer lengths, producing undersized allocations that trigger memory corruption and service crashes.
- **PROOF:** CWE-783; CVE-2026-7270 and CVE-2008-0599 (unparenthesized precedence errors miscalculate buffer sizes). ([source](https://cwe.mitre.org/data/definitions/783.html))

### `SRE-272` — edge_waf_regex_backtracking (`SCAR-S2` · `CRAFT` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** NEVER deploy backtracking PCRE expressions with adjacent greedy wildcards like .*.*=.* even in non-blocking simulate or dry-run mode
- **WHEN:** When pushing WAF, IDS, or HTTP payload inspection rules in simulate/log-only mode across an inline edge proxy fleet
- **WHY:** Simulate mode suppresses only the HTTP block action, not regex execution; adjacent greedy wildcards cause super-linear PCRE backtracking on ordinary request strings, saturating 100% of request-serving CPU cores and triggering global 502 Bad Gateway failures.
- **PROOF:** Cloudflare July 2, 2019 global outage (27 minutes, 13:42–14:09 UTC, ~80% traffic drop): a single simulate-mode XSS WAF rule reducing to .*.*=.* took 23 steps on "x=x" and 4,067 steps failing on 20 chars, pinning HTTP/HTTPS CPUs at ~100% and serving global 502s. ([source](https://blog.cloudflare.com/details-of-the-cloudflare-outage-on-july-2-2019/))

### `SRE-005` — database_version_arch_migration (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** Do NOT assume an existing Redis 5.x (x86 `z1d.xlarge`) replica `bgsave` backup pipeline remains reliable after migrating a cluster to Redis 6.0.9 on ARM (`r6gd.xlarge`) without post-migration RDB restore testing.
- **WHEN:** Migrating a Redis cluster simultaneously across major version (`5.x` to `6.0.9`) and hardware architecture (x86 `z1d.xlarge` to ARM `r6gd.xlarge`) while keeping replica-side `bgsave` backups.
- **WHY:** The version and architecture transition coincided with intermittent RDB key-serialization corruption on replicas that did not occur on the prior 5.x x86 fleet, invalidating disaster-recovery backups unless RDB loadability is tested post-migration.
- **PROOF:** In redis/redis#8124, a 17-node AWS cluster (8 masters, 8 replicas, 1 spare) migrated from Redis 5.x on `z1d.xlarge` to Redis 6.0.9 on ARM `r6gd.xlarge` immediately began producing intermittently corrupt replica RDB backups. ([source](https://github.com/redis/redis/issues/8124))

### `SRE-007` — envoy_proxy_extensibility (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** Do not deploy Envoy HTTP Wasm filters (`envoy.filters.http.wasm`) in production assuming stable configuration schemas or documented ABI contracts.
- **WHEN:** When building or deploying custom HTTP filters using Envoy's `wasm_filter` in production (tested up to Envoy v1.31.0).
- **WHY:** Envoy marks the Wasm filter as experimental under active development where configuration structures are explicitly expected to change, breaking extension configurations across upgrades while the target ABI version (`v0.1.0`) is undocumented.
- **PROOF:** GitHub issue envoyproxy/envoy#35420 ("Envoy WASM extensions in the present and its future (Proxy-Wasm)") quotes Envoy v1.31.0 docs warning that the Wasm filter is experimental with changing configuration structures, and notes Envoy appears to use `v0.1.0` without clear documentation. ([source](https://github.com/envoyproxy/envoy/issues/35420))

### `SRE-013` — microvm_sandbox_orchestration (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** Do not optimize OCI image admission, guest filesystems, checkpoint deltas, and VM snapshots as independent, decoupled layers in stateful AI-agent MicroVM stacks.
- **WHEN:** Running high-concurrency stateful AI-agent workloads (e.g., MCTS search or GRPO RL rollouts) that repeatedly create, branch, checkpoint, and restore KVM MicroVMs.
- **WHY:** Because each sandbox environment crosses four representations (OCI layers, guest filesystem, checkpoint delta, VM snapshot), optimizing each boundary independently causes coupled state loss or repeated materialization and serialization across transitions.
- **PROOF:** arXiv:2612.33321v1 ("AgentFS: Rethinking MicroVM Sandbox Filesystems for Stateful AI Agents") shows that unifying these four representations in host userspace cuts state-management overhead by 20x (<3% of wall time) on MCTS coding-agent search and 1.9-13.1x on cluster-scale GRPO RL rollouts. ([source](http://arxiv.org/abs/2612.33321v1))

### `SRE-014` — microvm_sandbox_orchestration (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** Do not materialize layered OCI filesystems per sandbox during high-concurrency MicroVM admission for ephemeral stateful AI agents.
- **WHEN:** Admitting large batches (up to 100,000 sandboxes) of KVM MicroVMs under high concurrency with frequent small post-boot state edits.
- **WHY:** Repeatedly resolving and materializing layered OCI image trees per sandbox creates an admission I/O bottleneck instead of sharing a flattened, single-flight, content-addressed immutable base.
- **PROOF:** arXiv:2612.33321v1 ("AgentFS: Rethinking MicroVM Sandbox Filesystems for Stateful AI Agents") decouples a shared immutable image substrate (via a flattened content-addressed namespace and single-flight layer store) from a flat per-sandbox version DAG, improving 100,000-sandbox admission throughput by 1.59-1,380x. ([source](http://arxiv.org/abs/2612.33321v1))

### `SRE-033` — helm_chart_packaging (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT declare multiple dependencies on the same reusable base Helm chart in an umbrella Chart.yaml without setting a distinct alias for each.
- **WHEN:** When sharing a single base microservice or UI Helm chart across multiple services inside one parent application Chart.yaml.
- **WHY:** Without a unique alias field per dependency entry in Chart.yaml, Helm cannot instantiate and parameterize the same base subchart multiple times for separate microservices (e.g., my-microservice-1 and my-microservice-2) within one parent chart's values.yaml.
- **PROOF:** DevOps StackExchange thread "Use one Helm chart for ALL microservices?": reusing a shared base-microservice or base-ui subchart multiple times in an umbrella Chart.yaml requires setting a unique alias on each dependency entry. ([source](https://devops.stackexchange.com/questions/13379/use-one-helm-chart-for-all-microservices))

### `SRE-146` — error_handling_verification (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER leave non-fatal error-handling paths, exception catches, or error-path TODOs untested by statement coverage and static analysis.
- **WHEN:** When building, testing, and reviewing distributed data-intensive systems where an error handler runs after an initial fault.
- **WHY:** Buggy error handlers turn single faults into sequential cascading failures; Ding Yuan et al. found 92% of critical cluster outages or corruptions stemmed from mishandled errors (25% ignored, 8% wrong exception, 2% incomplete TODOs, and 23% trivially catchable via statement coverage).
- **PROOF:** Dan Luu ("Reading postmortems") citing Google/Microsoft postmortems and Ding Yuan et al. ("Simple Testing Can Prevent Most Critical Failures") analyzing 48 critical bugs across Cassandra, HBase, HDFS, MapReduce, and Redis. ([source](https://danluu.com/postmortem-lessons/))

### `SRE-147` — distributed_fault_reproduction (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT skip small-cluster fault-injection testing (such as 3-node Jepsen runs) on the assumption that production bugs only manifest at full cluster scale.
- **WHEN:** When designing fault-injection and integration test suites for distributed storage, consensus, or cluster-computing systems.
- **WHY:** Deferring distributed failure testing to large-scale environments leaves catastrophic data-corruption and cluster-down bugs unexposed, even though 98% of critical failures can already be reproduced deterministically on a 3-node cluster.
- **PROOF:** Dan Luu ("Reading postmortems") highlighting "the unreasonable effectiveness of Jepsen" backed by Ding Yuan et al.'s finding that 98% of critical distributed failures reproduce in a 3-node cluster. ([source](https://danluu.com/postmortem-lessons/))

### `SRE-149` — hardware_silent_corruption (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER rely on non-ECC DRAM, advertised hardware reliability specs, or link-layer Ethernet checksums alone to prevent silent data corruption at scale.
- **WHEN:** When architecting large-scale storage, compute, or high-volume networking fleets that depend on end-to-end data integrity.
- **WHY:** Real-world DRAM error rates exceed vendor specifications by over an order of magnitude, and Ethernet checksums pass malformed packets as valid, causing silent data corruption to accumulate across fleets when end-to-end application/ECC checks are omitted.
- **PROOF:** Dan Luu ("Reading postmortems") citing Schroeder, Pinheiro, & Weber's DRAM study (>10x worse than advertised), Google's pre-ECC RAM corruption issues, and Dan Luu's own observation of malformed packets passing Ethernet checksums. ([source](https://danluu.com/postmortem-lessons/))

### `SRE-150` — failover_load_testing (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT assume periodic routine failover tests prove backup power or failover systems will hold when subjected to real production load.
- **WHEN:** When validating datacenter backup generators, disaster-recovery power paths, or secondary failover capacity in cloud regions.
- **WHY:** Routine unloaded or synthetic failover drills miss failure modes that only emerge under real-world emergency load, causing the backup power or failover path itself to collapse when primary power is actually lost.
- **PROOF:** Dan Luu ("Reading postmortems") citing the AWS US-East outage postmortem where backup generators failed to properly supply power under storm load despite regular failover testing. ([source](https://danluu.com/postmortem-lessons/))

### `SRE-189` — distributed_clocks (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER assume bounded-uncertainty global clock services like Spanner's TrueTime can be replicated with commodity NTP or unmanaged GPS hardware.
- **WHEN:** When architecting globally distributed transactions or linearizable storage relying on tightly bounded physical clock drift.
- **WHY:** Even Google's TrueTime required sixteen dedicated senior SREs and extraordinary operational escalations—including contacting the US Air Force about malfunctioning satellites—to maintain clock uncertainty bounds.
- **PROOF:** readme.zh.md (日期和时间 section): cites 'TrueTime 并不容易复制' noting Google's Spanner clock service required 16 senior SREs whose measures even included calling the US Air Force to tell them their satellites were malfunctioning. ([source](https://github.com/kdeldycke/awesome-falsehood/blob/main/readme.zh.md))

### `SRE-191` — shadow_mode_resource_exhaustion (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT treat simulate or shadow-mode rule rollouts as zero-blast-radius deployments without CPU complexity bounds and canary gating.
- **WHEN:** When rolling out WAF rules, feature flags, or inspection filters in log-only or simulate mode across edge proxies.
- **WHY:** Even when action execution is suppressed in simulate mode, the matching engine still pays the full evaluation cost on live traffic; catastrophic regex backtracking exhausts shared request-handling CPU cores and takes down the data plane regardless of blocking mode.
- **PROOF:** Cloudflare July 2, 2019 outage postmortem: deploying a new WAF Managed Rule in non-blocking 'simulate' mode still executed regex evaluation on every HTTP/HTTPS request, pinning edge CPUs to ~100% globally and dropping 80% of traffic with HTTP 502s for 27 minutes (13:42-14:09 UTC). ([source](https://blog.cloudflare.com/details-of-the-cloudflare-outage-on-july-2-2019/))

### `SRE-194` — asymmetric_chaos_testing_hidden_dependencies (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER certify an active-active multi-DC control plane via partial slice chaos tests without full-facility power/network pull tests, and DO NOT allow GA services to depend synchronously on non-HA single-DC analytics clusters.
- **WHEN:** When validating multi-datacenter active-active high availability topologies and gating General Availability (GA) service launches.
- **WHY:** Testing only the nominal HA subset of a facility leaves non-HA colocation services running and masks hard runtime couplings from HA control-plane components to single-facility databases or message buses until the entire building goes dark.
- **PROOF:** Cloudflare November 2, 2023 PDX-DC04 postmortem: Cloudflare had tested taking DCs 1 and 2 offline and the HA slice of PDX-DC04, but never all of PDX-DC04; when PDX-DC04 lost total power (Nov 2 11:44 UTC to Nov 4 04:25 UTC), HA control-plane services failed due to undeclared dependencies on PDX-DC04-only Kafka and ClickHouse clusters plus non-HA GA products. ([source](https://blog.cloudflare.com/post-mortem-on-cloudflare-control-plane-and-analytics-outage/))

### `SRE-195` — correlated_datacenter_power_cascade (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT assume N+1 utility feeds, parallel generators, UPS banks, and downstream switchboards fail independently; validate full-facility power loss, UPS-backed physical access, and breaker coordination settings end-to-end.
- **WHEN:** When auditing Tier-III colocation facility power redundancy, generator grid-support programs, and multi-facility disaster recovery automation.
- **WHY:** Single electrical faults, grid-intertie generator modes, mis-set breaker coordination curves, and unpowered physical access controls create common-mode failures that defeat redundant feeds and N+1 generators simultaneously, making automated control-plane failover and tested cold-boot runbooks mandatory.
- **PROOF:** Cloudflare Nov 2, 2023 & March 26, 2024 PDX-DC04/PDX01 postmortems: on Nov 2, a 12,470V ground fault while running 1 utility feed + generators simultaneously tripped all 10 generators, UPS died in 4 minutes instead of 10, un-UPS-backed door access delayed manual generator restarts, and blown breakers lacked spares (72h cold rebuild); on Mar 26, 2024, mis-calibrated overcurrent trip settings on all 4 Circuit Switch Boards (CSBs) cascaded across both primary and redundant power paths, though Cloudflare's post-Nov automated failover restored control-plane APIs in 7 minutes. ([source](https://blog.cloudflare.com/major-data-center-power-failure-again-cloudflare-code-orange-tested/))

### `SRE-196` — stale_failsafe_fallback_capacity_limit (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT rely on a static or unmaintained 'safe minimum' fallback configuration whose capacity limits have been outgrown by production customer slots, especially when missing entries cause authoritative DNS to emit SERVFAIL.
- **WHEN:** When designing automatic safe-mode fallbacks and default minimal tables for authoritative DNS and traffic-steering control planes.
- **WHY:** Fail-safe defaults that are not continuously regenerated or capacity-checked silently rot below current production scale; falling back to a truncated table strips active customer slots and converts a bounded config parse error into a global outage.
- **PROOF:** Akamai July 22, 2021 Edge DNS incident report (reproduced verbatim on APNIC): a formatting error in a weekly load-balancing config push triggered fallback to a 'safe minimum' VIP-only configuration that lacked Enhanced TLS slots > 6145; missing directives caused akamaiedge.net authoritative DNS to return global SERVFAILs for ~1 hour (15:45-16:44 UTC). ([source](https://blog.apnic.net/2021/07/27/opinion-why-is-this-unusual/))

### `SRE-204` — polymorphic_destructive_api_and_support_lockout (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER expose a destructive deletion endpoint that accepts polymorphic parent and child identifiers (such as siteId and appId) without explicit resource-type discrimination and soft-delete staging
- **WHEN:** Building administrative lifecycle APIs, bulk cleanup scripts, and support/authentication systems for multi-tenant SaaS platforms
- **WHY:** Staging tests miss mismatched production IDs, polymorphic endpoints silently escalate child-app deletions into full-tenant destruction, and deleting tenant metadata simultaneously severs the support authentication and admin contact channels needed to respond.
- **PROOF:** Atlassian April 5, 2022 PIR: passing cloud site IDs instead of Insight app IDs to an endpoint accepting both deleted 883 sites (775 customers) in 23 minutes; because Cloud URLs and System Admin contacts were deleted, customers were locked out of the support form and Atlassian lost proactive contact lists. ([source](https://www.atlassian.com/blog/how-we-build/post-incident-review-april-2022-outage))

### `SRE-206` — deployment_feature_flags (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER repurpose a legacy feature flag ID across a fleet without first purging the dormant dead-code handler and verifying binary parity on 100% of nodes.
- **WHEN:** Deploying new routing or execution logic to a multi-server fleet where older binaries retain unreferenced legacy handlers keyed by reused flag bits.
- **WHY:** If any node is missed during manual or non-atomic rollout, incoming traffic stamped with the new flag semantic invokes the obsolete handler on the stale node; if prior refactoring moved safety limits outside that dead handler, the stale node executes unbounded order loops.
- **PROOF:** SEC Release No. 34-70694 (Oct 16, 2013): On Aug 1, 2012, Knight Capital repurposed a legacy flag for NYSE RLP on SMARS while missing 1 of 8 servers; 212 parent orders triggered dormant Power Peg code (whose cumulative share cap was relocated in a 2005 refactor), firing >4 million child executions across 397 million shares and losing >$440M-$460M in 45 minutes. ([source](https://www.sec.gov/files/litigation/admin/2013/34-70694.pdf))

### `SRE-211` — failover_asymmetry_schema_drift (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER treat a passive or secondary failover site as ready without live A2A/U2A firewall parity checks, nor activate parallel message-schema upgrades ahead of synchronized business-day boundaries.
- **WHEN:** Maintaining multi-site RTGS clearing infrastructure and coordinating dual-schema release cutovers across coupled settlement platforms.
- **WHY:** Missing firewall rules or misconfigured application-to-application endpoints on a secondary site remain invisible until an emergency failover strikes, while verbal ambiguity over cutover timing splits message-schema versions across coupled systems at the end-of-day boundary.
- **PROOF:** ECB Deloitte External Review (Jul 2021, Paras. 44-46, 50-52): On Aug 11, 2020, a power maintenance error forced TARGET2 intra-region failover, where secondary-site misconfiguration and a missing subsystem firewall rule blocked A2A/U2A access (18h full recovery); on Nov 13, 2020, a verbal misunderstanding applied release 14.0's schema before business-day change, halting T2S liquidity except DKK. ([source](https://www.ecb.europa.eu/press/pr/date/2021/html/Report_external_review_TARGET_Services_incidents_2020.en.pdf))

### `SRE-212` — ecosystem_failover_reconciliation (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT assume downstream banks and ancillary payment systems can automatically reconnect or replay unacknowledged traffic after an inter-region central-rail failover.
- **WHEN:** Designing cross-region disaster recovery and cut-off extension protocols for multi-bank clearinghouses, card networks, or RTGS rails.
- **WHY:** Downstream participants often hardcode regional endpoints, lack automated message-replay buffers, or hit end-of-day batch closures during long outages, leaving settled interbank legs without corresponding ACH files and generating reconciliation breaks across participants.
- **PROOF:** ECB OMG TARGET2 Postmortem (Dec 17, 2020, Slide 6): Following TARGET2's inter-region failover to Italy at 22:30 on Oct 23, 2020, many banks and ancillary systems lacked inter-region failover procedures, could not resend traffic (incapable or closed), missed ACH SEPA files for settled clearing legs, and experienced collateral/reconciliation breaks. ([source](https://www.ecb.europa.eu/paym/groups/pdf/omg/2020/202012/2020-12-17_item_2_3_TARGET2_incident_on_23_October_2020.pdf))

### `SRE-213` — adaptive_ddos_mitigation (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT rely on static single-signature DDoS filters or assume emergency traffic offloading leaves stateful hosted checkout integrations unaffected.
- **WHEN:** Defending regional payment gateways and hosted checkout surfaces against multi-wave, globally distributed DDoS attacks.
- **WHY:** Adversaries mutate attack signatures immediately after each wave is filtered, forcing iterative rule adjustments while aggressive IP blocking and traffic offloading collaterally degrade stateful checkout components even after core transaction authorization recovers.
- **PROOF:** Adyen Incident Update (Apr 21, 2025): Starting 18:51 CEST, a 3-wave DDoS peaking at millions of requests/min from shifting global IPs hit Adyen EU datacenters; each mitigated wave spawned a new signature, and deliberate mitigation/offloading kept Session Integrations, Secured Fields, and Pay by Link degraded beyond the 18:51-19:35 CEST core outage. ([source](https://www.adyen.com/knowledge-hub/mitigating-a-ddos-april-2025))

### `SRE-214` — transit_gateway_burst_scaling (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT assume cloud-managed cross-VPC transit gateways scale fast enough for overnight cold-cache traffic step-functions without pre-warming or explicit capacity reservations.
- **WHEN:** When segmenting microservices across multi-account VPCs via managed transit hubs and serving workloads with deep holiday troughs followed by synchronized reconnect bursts.
- **WHY:** Managed transit hubs scale reactively from observed load; an overnight jump from holiday trough to cold-client-cache morning peak exceeds the gateway's elastic ramp rate, saturating packet-per-second capacity and causing widespread silent packet loss across all downstream tiers.
- **PROOF:** Slack's Jan 4, 2021 outage postmortem (Feb 1, 2021): first-Monday-after-holidays reconnects with cold client caches overloaded an AWS Transit Gateway bridging multi-account VPCs faster than AWS's transparent autoscaling reacted, dropping packets across zones until AWS engineers manually expanded TGW capacity by 10:40 AM PST. ([source](https://slack.engineering/slacks-outage-on-january-4th-2021/))

### `SRE-216` — monitoring_cross_vpc_dependency (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER place dashboarding and alerting services in a separate VPC from their metrics databases across the same transit gateway used by production traffic, or share an un-isolated provisioning pipeline.
- **WHEN:** When architecting multi-account VPC isolation for production microservices and internal SRE observability stacks.
- **WHY:** When the shared transit hub degrades, dashboards fail simultaneously with production services, blinding incident responders, while shared provisioning bottlenecks prevent spinning up replacement observability capacity during the outage.
- **PROOF:** Slack's Jan 4, 2021 outage postmortem (Feb 1, 2021): Slack's dashboarding and alerting service became unavailable early in the outage because it sat in a different VPC from its backend databases across the saturated TGW, and new dashboard instances could not be provisioned because `provision-service` was overwhelmed by the web-tier scale-up. ([source](https://slack.engineering/slacks-outage-on-january-4th-2021/))

### `SRE-223` — control_plane_validation (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER validate dynamic content payloads solely against an external template schema without verifying parity against the deployed binary's compile-time input bindings.
- **WHEN:** When maintaining a CI/CD validator that gates configuration or rule updates targeting multiple deployed agent versions.
- **WHY:** If the validator treats the declared schema specification as ground truth rather than cross-checking the actual compiled sensor bindings, it certifies payloads that are internally schema-valid yet fatal to every live agent.
- **PROOF:** CrowdStrike Channel File 291 RCA (July 19, 2024): The Content Validator checked the new IPC template instance against the 21-field Template Type definition instead of verifying that sensor 7.11+ code supplied 21 inputs, passing the defective file to production. ([source](https://www.crowdstrike.com/wp-content/uploads/2024/08/Channel-File-291-Incident-Root-Cause-Analysis-08.06.2024.pdf))

### `SRE-224` — disaster_recovery_scaling (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER assume single-customer restore runbooks scale to multi-hundred-tenant deletions, nor store incident-notification contact metadata solely inside the same deletable tenant store.
- **WHEN:** When designing disaster recovery automation and customer incident communications for multi-product SaaS platforms.
- **WHY:** Manual or semi-automated single-tenant restore workflows serialize cross-service reconstruction into a multi-week bottleneck, while wiping tenant admin records blinds incident responders as to which customers were impacted and whom to notify.
- **PROOF:** Atlassian April 2022 PIR: DR tooling built for individual customer restores lacked bulk multi-product orchestration, and wiped site contact records initially obscured the scope (~400 estimated vs. 775 actual affected customers across 883 sites). ([source](https://www.atlassian.com/blog/how-we-build/post-incident-review-april-2022-outage))

### `SRE-227` — control_plane_recursion (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER host Kubernetes cluster control planes as pods inside parent Kubernetes clusters whose nodes share the same un-isolated OS and CNI failure domain without an independent recovery path.
- **WHEN:** When using Kubernetes-in-Kubernetes parent/child topologies to manage regional application cluster control planes.
- **WHY:** A fleet-wide OS or networking regression hits both parent and child clusters simultaneously, creating a circular recovery deadlock where application clusters cannot be orchestrated or healed until every parent cluster VM and DaemonSet is manually restored first.
- **PROOF:** Datadog March 8, 2023 Platform-Level Recovery Deep Dive: Child application clusters ran control-plane pods inside parent clusters whose VMs also ran systemd-networkd and Cilium, forcing sequential bottom-up restoration of parent VMs and Cilium before child clusters could recover. ([source](https://www.datadoghq.com/blog/engineering/2023-03-08-deep-dive-into-platform-level-recovery/))

### `SRE-247` — anycast_bgp_route_hairpinning (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER announce global Anycast BGP prefixes across PoPs without strict regional prefix filters and automated RTT/asymmetry de-preferencing to catch route leaks.
- **WHEN:** Operating multi-continent Anycast BGP edge networks (e.g., via bird) where identical IP prefixes are advertised from multiple regional PoPs.
- **WHY:** Unlike unicast outages that fail fast, an Anycast BGP leak silently hairpins intercontinental traffic to distant PoPs, exhausting transoceanic round-trip budgets and breaking latency-sensitive TLS and application handshakes.
- **PROOF:** Fly.io Infra Log (March 5, 2026): a BGP route leak misdirected a large volume of North American traffic directly to Fly.io edge servers in Singapore (sin), spiking latency and causing intermittent disconnects until global routing was corrected. ([source](https://fly.io/infra-log/bgp-route-leak/))

### `SRE-249` — regional_vpc_bpa_blast_radius (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER deploy internal monitoring or auxiliary control-plane services inside the same cloud account as tenant VPCs with permissions to mutate regional AWS VPC Block Public Access controls.
- **WHEN:** Managing multi-tenant cloud accounts where auxiliary observability or compliance services share IAM/VPC boundaries with customer-facing Internet Gateways.
- **WHY:** Account- or region-scoped network compliance toggles such as AWS VPC BPA override per-VPC routing rules instantaneously, severing every tenant's public ingress and egress in one atomic API call.
- **PROOF:** Supabase Postmortem (February 12, 2026): deploying a new internal monitoring service in us-east-2 inadvertently enabled AWS VPC Block Public Access (BPA) at the regional level, blocking all Internet Gateway traffic across every tenant VPC for 3 hours 42 minutes (21:12–00:54 UTC) while VPC peering stayed up. ([source](https://supabase.com/blog/supabase-incident-on-february-12-2026))

### `SRE-252` — alert_routing_and_circuit_breakers (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT emit system-fault notifications solely to unmonitored human email lists without tying downstream order or mutation amplifiers to automated input-vs-output circuit breakers
- **WHEN:** When operating high-throughput automated execution engines that fan out single parent requests into multiple downstream actions
- **WHY:** Upstream risk checks cannot bound amplification occurring inside the router itself, and human operators ignore diagnostic email streams that were never promoted to actionable, auto-halting circuit-breaker alerts.
- **PROOF:** SEC Release No. 34-70694 (Knight Capital Americas LLC, August 1, 2012): SMARS sent 97 real-time 'BNET reject' emails citing 'Power Peg disabled' starting at 8:01 a.m. ET before market open without being acted on; lacking output-vs-parent-order checks or automated firm-wide capital halts on the '33 Account' ($2M limit), Knight hit $3.5B long / $3.15B short positions across 154 stocks. ([source](https://www.sec.gov/files/litigation/admin/2013/34-70694.pdf))

### `SRE-253` — backup_verification_and_alerting (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER run database backup tooling on an application host whose binary-version selector inspects a local data directory that only exists on database hosts
- **WHEN:** When packaging multi-version database wrappers and emailing cron failure alerts across strict DMARC domains
- **WHY:** Missing local version markers cause the wrapper to fall back to an obsolete client binary that fails against the live server, while unauthenticated cron alert emails are silently dropped by DMARC—creating silent backup failure until disaster strikes.
- **PROOF:** GitLab.com Database Outage Postmortem (January 31, 2017): pg_dump ran on application servers lacking $PGDIR/PG_VERSION, causing Omnibus to default to pg_dump 9.2 against PostgreSQL 9.6 and abort; cron failure emails lacked DMARC and were rejected by the receiver, leaving S3 backup buckets empty during a 300 GB primary wipe. ([source](https://about.gitlab.com/blog/2017/02/10/postmortem-of-database-outage-of-january-31/))

### `SRE-254` — disaster_recovery_rto_economics (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER treat staging snapshots stored on cost-optimized, bandwidth-throttled network disks as a viable disaster-recovery fallback without measuring end-to-end restore throughput
- **WHEN:** When designing backup tiers across cloud storage accounts and non-production environments to save infrastructure spend
- **WHY:** Even when a recent snapshot exists, non-premium storage tiers irreversibly throttle disk I/O (and cross-account snapshots stall for days), turning a few hundred gigabytes into an 18-hour outage while forcing sequence offsets to prevent ID reuse.
- **PROOF:** GitLab.com Database Outage Postmortem (January 31 - February 1, 2017): Azure disk snapshots were disabled on DB hosts because cross-storage-account restores (>30 TB limit) previously took over a week; restoring a 6-hour-old manual staging LVM snapshot across throttled ~60 Mbps non-premium Azure classic disks took ~18 hours and required incrementing sequences by 100,000. ([source](https://about.gitlab.com/blog/2017/02/10/postmortem-of-database-outage-of-january-31/))

### `SRE-256` — out_of_band_incident_communications (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT rely on internal publishing pipelines or build systems hosted inside your primary production platform to communicate status during severe incidents
- **WHEN:** When designing incident-response playbooks that pause non-essential background jobs to protect data integrity
- **WHY:** Defensive mitigations taken to protect production data consistency—such as halting static site builds or queued jobs—simultaneously sever the organization's own status and engineering blog publishing channels at the peak of the crisis.
- **PROOF:** GitHub October 21, 2018 Post-Incident Analysis: at 23:19 UTC responders paused GitHub Pages builds and webhook deliveries to protect database integrity; because GitHub hosted its own blog on GitHub Pages, publishing their 07:46 UTC incident update was delayed and required extra manual workarounds. ([source](https://blog.github.com/news-insights/company-news/oct21-post-incident-analysis/))

### `SRE-266` — telemetry_and_incident_alerting (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER emit disabled-subsystem or deployment-mismatch errors solely as unmonitored batch email logs instead of paging alerts and automated pre-open halts.
- **WHEN:** When pre-market or staging smoke traffic hits newly deployed routing or service code prior to full production load.
- **WHY:** Operators treat background reject emails as informational noise rather than actionable anomalies, discarding deterministic real-time proof of a broken deployment during the narrow pre-open window before full market liquidity hits.
- **PROOF:** Knight Capital (2012, SEC Release No. 34-70694): Starting at 8:01 a.m. ET on August 1, 2012—89 minutes before the 9:30 a.m. open—pre-market RLP orders hitting the misconfigured server triggered 97 "BNET reject" emails citing "Power Peg disabled," which were unmonitored and ignored, missing the only window to halt SMARS before the >$460M loss. ([source](https://www.sec.gov/files/litigation/admin/2013/34-70694.pdf))

### `SRE-273` — runtime_guardrail_regression (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT ship performance refactorings of packet or request inspection engines without CI tests asserting CPU-cap watchdogs still trip
- **WHEN:** When refactoring inline security or proxy engines to optimize baseline latency and CPU consumption
- **WHY:** Optimization rewrites can silently strip per-match CPU watchdogs while passing every functional correctness and false-positive unit test, leaving production worker threads defenseless against runaway algorithmic complexity weeks later.
- **PROOF:** Cloudflare July 2, 2019 postmortem: weeks earlier, a WAF refactoring meant to reduce CPU usage mistakenly removed an excessive-CPU protection guard for regexes, while CI tested only block/pass accuracy with no CPU profiling—allowing the global 27-minute crash. ([source](https://blog.cloudflare.com/details-of-the-cloudflare-outage-on-july-2-2019/))

### `SRE-274` — global_config_blast_radius (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER exempt rule, signature, or configuration pushes from staged canary rollouts merely because they travel over a fast key-value plane
- **WHEN:** When operating globally replicated sub-second key-value stores for firewall rules, workers, or dynamic routing configs
- **WHY:** While binary deployments crawl through dogfood and canary PoPs over hours, exempting global KV rule pushes propagates a toxic configuration to every edge server worldwide in ~2 seconds, leaving zero healthy regions to absorb traffic.
- **PROOF:** Cloudflare July 2, 2019 postmortem: Cloudflare's Quicksilver KV store propagated the toxic WAF rule across >180 cities at p99 = 2.29 seconds, bypassing the DOG/PIG/Canary PoP staging pipeline mandated for normal software releases. ([source](https://blog.cloudflare.com/details-of-the-cloudflare-outage-on-july-2-2019/))

### `SRE-009` — kubernetes_api_auth_and_service_discovery (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** Do NOT deploy Kubernetes-native service discovery (such as Hazelcast `HazelcastDiscoveryController`) without granting the workload API permission to read `/api/v1/namespaces/<namespace>/endpoints/<service>` on the Kubernetes API server.
- **WHEN:** Running and scaling in-cluster Hazelcast pods that query `https://kubernetes.default.svc.cluster.local/api/v1/namespaces/default/endpoints/hazelcast` to discover cluster peers.
- **WHY:** When the Kubernetes API server rejects the Endpoints query with HTTP 403 Forbidden, `HazelcastDiscoveryController` cannot fetch peer pod endpoints, preventing cluster formation and stalling scaling below the target member count (`Members [2]`).
- **PROOF:** Kubernetes CI failure `kubernetes/kubernetes#43193` (`ci-kubernetes-e2e-gce-examples/4198`, `test/e2e/examples.go:571`; also reproduced in `#43195`) logs `HazelcastDiscoveryController` receiving `java.io.IOException: Server returned HTTP response code: 403` for `https://kubernetes.default.svc.cluster.local/api/v1/namespaces/default/endpoints/hazelcast`, causing `Failed to find "Members [2]"`. ([source](https://github.com/kubernetes/kubernetes/issues/43193))

### `SRE-010` — kubernetes_e2e_test_packaging (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** Do NOT invoke `kubectl create -f` with unbundled relative repository manifest paths (such as `test/e2e/testing-manifests/...`) from standalone e2e or soak test binaries.
- **WHEN:** Executing Kubernetes e2e suites (`SchedulerPredicates`) in a Jenkins soak or packaged runner environment whose working directory does not contain the source tree's `test/e2e/testing-manifests` directory.
- **WHY:** Passing a relative path directly to `kubectl create -f` resolves the YAML file against the runner's current working directory; when the manifest tree is absent from the soak workspace, `kubectl` immediately exits with status 1 (`does not exist`), breaking the test independently of cluster scheduling behavior.
- **PROOF:** Kubernetes GKE soak failure `kubernetes/kubernetes#30175` (`kubernetes-soak-continuous-e2e-gke/8059`) shows `test/e2e/scheduler_predicates.go:724` failing `kubectl create -f test/e2e/testing-manifests/node-selection/pod-with-node-affinity.yaml` with `stderr: the path "test/e2e/testing-manifests/node-selection/pod-with-node-affinity.yaml" does not exist` and `exit status 1`. ([source](https://github.com/kubernetes/kubernetes/issues/30175))

### `SRE-031` — kubectl_cli_operations (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** NEVER pass the -r recursive flag to kubectl cp or neglect trailing slashes when copying directories into a Kubernetes pod.
- **WHEN:** When transferring a whole local directory recursively into a running Kubernetes container using kubectl cp.
- **WHY:** kubectl cp copies directories recursively by default and does not implement a -r flag, so passing -r immediately aborts with "error: unknown shorthand flag: 'r' in -r"; furthermore, kubectl cp is sensitive to trailing slashes on target paths, altering the resulting directory layout inside the container.
- **PROOF:** DevOps StackExchange report "How to copy files recursively to a Kubernetes pod?": running kubectl cp -r fails with "error: unknown shorthand flag: 'r' in -r", whereas omitting -r and specifying a trailing slash on the destination directory copies recursively. ([source](https://devops.stackexchange.com/questions/3127/how-to-copy-files-recursively-to-a-kubernetes-pod))

### `SRE-032` — kubectl_cli_operations (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** NEVER pass unexpanded shell wildcards like * in the remote pod path argument to kubectl cp when extracting multiple files.
- **WHEN:** When copying multiple pattern-matched files (such as /path/out*) from a Kubernetes pod to a local workstation with kubectl cp.
- **WHY:** kubectl cp delegates remote file archival to tar inside the container without invoking a shell to expand globs, so tar treats the literal asterisk as part of a filename and aborts with "tar: /path/out*: Cannot stat: No such file or directory"; operators must copy the enclosing directory via /. instead.
- **PROOF:** DevOps StackExchange issue "Copy multiple files using * wildcard from kubernetes container": kubectl cp pod:/path/out* . fails with "tar: /path/out*: Cannot stat: No such file or directory" and requires copying the directory with /[POD_DIRECTORY]/. instead. ([source](https://devops.stackexchange.com/questions/6669/copy-multiple-files-using-wildcard-from-kubernetes-container))

### `SRE-034` — kubernetes_rbac_inventory (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** NEVER rely on kubectl get --all-namespaces all to enumerate Kubernetes ServiceAccounts during cluster inspection or auditing.
- **WHEN:** When listing all resources across a Kubernetes cluster or namespace using the kubectl get all shorthand.
- **WHY:** Kubernetes's "all" resource category excludes ServiceAccount objects, so kubectl get --all-namespaces all silently omits every service account and creates a false inventory unless serviceAccounts is queried explicitly via kubectl get serviceAccounts.
- **PROOF:** DevOps StackExchange question "Kubernetes - How to show all service accounts": running kubectl get --all-namespaces all fails to return any service accounts, requiring an explicit kubectl get serviceAccounts query. ([source](https://devops.stackexchange.com/questions/9025/kubernetes-how-to-show-all-service-accounts))

### `SRE-036` — kubeadm_tls_pki (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** NEVER run kubeadm init phase certs apiserver to add certSANs without first moving or removing the existing apiserver.crt and apiserver.key files.
- **WHEN:** When adding an external IP address or hostname to certSANs in kubeadm.yaml and regenerating API server TLS certificates on an existing cluster.
- **WHY:** kubeadm refuses to overwrite existing PKI files in /etc/kubernetes/pki/; if apiserver.crt and apiserver.key remain in place, kubeadm init phase certs apiserver silently keeps the old certificates lacking the new SANs, and the running kube-apiserver container must also be killed to reload the new cert.
- **PROOF:** DevOps StackExchange guide "How can I add an additional IP / hostname to my Kubernetes certificate?": kubeadm will not recreate apiserver certificates unless /etc/kubernetes/pki/apiserver.{crt,key} are moved aside first and the kube-apiserver container is killed so kubelet restarts it. ([source](https://devops.stackexchange.com/questions/9483/how-can-i-add-an-additional-ip-hostname-to-my-kubernetes-certificate))

### `SRE-038` — k3s_node_lifecycle (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** NEVER rely on stopping the k3s.service systemd unit alone when trying to shut down a local k3s cluster and its workloads.
- **WHEN:** When shutting down a k3s installation on a Linux machine where pods and cluster networks should not stay running.
- **WHY:** Stopping /etc/systemd/system/k3s.service only terminates the k3s control-plane server process while leaving existing Kubernetes pods, containers, and virtual network resources alive; tearing down workloads and networks requires executing /usr/local/bin/k3s-killall.sh.
- **PROOF:** DevOps StackExchange answer "Properly shutdown k3s on local machine": systemd k3s.service stops only the server while pods and networks remain active unless /usr/local/bin/k3s-killall.sh is executed. ([source](https://devops.stackexchange.com/questions/12398/properly-shutdown-k3s-on-local-machine))

### `SRE-039` — containerd_node_debugging (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** NEVER assume a Kubernetes node has zero running containers because sudo ctr container ls returns an empty list.
- **WHEN:** When debugging or inspecting running containers directly on a Kubernetes node whose container runtime was switched from Docker to containerd.
- **WHY:** Unlike Docker's flat container listing, containerd isolates containers by namespace and places all Kubernetes workloads under the k8s.io namespace; running ctr container ls without -n k8s.io queries the empty default namespace and falsely reports no containers.
- **PROOF:** DevOps StackExchange report "how to check running containers with containerd": on a containerd k8s node with active pods, sudo ctr container ls returns nothing until scoped with ctr -n k8s.io containers list (or microk8s ctr ns ls on MicroK8s). ([source](https://devops.stackexchange.com/questions/16784/how-to-check-running-containers-with-containerd))

### `SRE-205` — concurrent_maintenance_and_mitigation_whiplash (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** NEVER execute concurrent traffic drains and capacity-scaling operations across regions of a shared stateful cluster, nor route mitigation traffic back into a region still actively scaling
- **WHEN:** Performing regional maintenance, traffic shifting, and capacity scaling on critical-path Redis or state-coordination clusters for CI/CD runners
- **WHY:** Unrelated operations collide on the same failover pool, and snapping traffic back to a region mid-scale triggers connection-limit cascades on surviving nodes that produce worse outage impact than the original fault.
- **PROOF:** GitHub Availability Report July 2026: on July 25, 2026, draining a Redis region into a degraded peer caused 25% Actions infra failures; returning traffic during mitigation while the first region was still mid-scaling overloaded scaling Redis nodes, spiking infra failures to 60% and >5m delays to 30%. ([source](https://blog.github.com/news-insights/company-news/github-availability-report-july-2026/))

### `SRE-259` — incident_triage_cognitive_bias (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT let an off-platform status-page failure or oscillating error pattern anchor incident responders onto an external attack hypothesis before ruling out recent internal rollouts
- **WHEN:** When diagnosing sudden global 5xx spikes that oscillate on fixed intervals alongside external monitoring anomalies
- **WHY:** Partial cluster upgrades emit alternating good and bad configs every cron tick, and a coincidental status-page failure creates false confirmation bias toward coordinated cyberattacks—delaying identification and halt of internal config generators.
- **PROOF:** Cloudflare Outage Postmortem (November 18, 2025): 5-minute feature-file generation hitting updated vs un-updated ClickHouse nodes caused oscillating failure/recovery cycles that coincided with an unrelated off-Cloudflare status-page error, leading responders to initially chase a hyper-scale Aisuru DDoS attack instead of internal ClickHouse permissions. ([source](https://blog.cloudflare.com/18-november-2025-outage/))

### `SRE-261` — incident_handoff_and_progressive_rollout (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT leave an active progressive feature rollout unpaused after stabilizing an outage via infrastructure scaling without first identifying and isolating the triggering workload
- **WHEN:** When on-call responders mitigate resource exhaustion via emergency capacity bumps while product teams continue staggered traffic ramps independently
- **WHY:** Product teams observing restored system stability resume ramping rollout percentages, exhausting even the expanded headroom within hours because the hidden per-request amplification factor scales directly with traffic.
- **PROOF:** PagerDuty Kafka Outages Postmortem (August 28, 2025): an API audit feature created a new Kafka producer per request (4.2M extra producers/hr, 84x normal), triggering a 03:53-10:10 UTC outage; after responders doubled JVM heap without finding the trigger, the unaware feature team bumped rollout from 25% to 75%, causing a second outage at 16:38 UTC within two hours. ([source](https://www.pagerduty.com/eng/august-28-kafka-outages-what-happened-and-how-were-improving/))

## Tier A — Empirical Failure Modes & Postmortems (88)

### `SRE-041` — kubernetes_cpu_throttling (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:tla_dst_chaos`)
- **DON'T:** DO NOT rely on kubectl top pod average CPU readings to dismiss CPUThrottlingHigh alerts or set tight fractional CPU limits on bursty pods.
- **WHEN:** Kubernetes pods run spiky workloads with small fractional CPU limits such as 100m monitored by CFS throttling alerts.
- **WHY:** Spiky workloads can exhaust a low CPU limit inside individual Linux CFS quota periods and push container_cpu_cfs_throttled_periods_total above 25% over 15m (CPUThrottlingHigh), while coarse average CPU usage in kubectl top pod still reads 0m.
- **PROOF:** DevOps.SE #6494 (kubernetes-mixin #108): pod with limits.cpu 100m and requests.cpu 25m reported 0m CPU in kubectl top pod while tripping CPUThrottlingHigh. ([source](https://devops.stackexchange.com/questions/6494/prometheus-alert-cputhrottlinghigh-raised-but-monitoring-does-not-show-it))

### `SRE-083` — pvc_node_affinity_autoscaler_deadlock (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:tla_dst_chaos`)
- **DON'T:** DO NOT leave stale volume.kubernetes.io/selected-node annotations on unbound Pending WaitForFirstConsumer PVCs after Cluster Autoscaler deletes the target node
- **WHEN:** Using a WaitForFirstConsumer StorageClass (e.g., ebs.csi.aws.com) with Cluster Autoscaler (v1.20 on k8s v1.19 EKS) when a node is scaled down before PV provisioning and attachment finish
- **WHY:** persistent-volume-binder annotates the unbound Pending PVC with volume.kubernetes.io/selected-node pointing to the scheduled node, and that annotation is never cleared if Cluster Autoscaler deletes the node before the PV is provisioned and attached. Cluster Autoscaler then treats the Pod/PVC as bound to a non-existent node, refuses to scale up a replacement node, and leaves the Pod permanently Pending until the annotation is manually deleted.
- **PROOF:** kubernetes/kubernetes#100485: on AWS EKS v1.19.6 with ebs.csi.aws.com and cluster-autoscaler v1.20, deleting node ip-10-0-92-212.ec2.internal before PV provisioning completed left volume.kubernetes.io/selected-node intact on the Pending PVC, deadlocking scale-up until manual annotation removal. ([source](https://github.com/kubernetes/kubernetes/issues/100485))

### `SRE-127` — circuit_breaker_recovery (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:tla_dst_chaos`)
- **DON'T:** DO NOT rely on coarse client-side circuit breakers that add hard modal cutoffs when local token-bucket retry throttling can be used.
- **WHEN:** Protecting downstream services from retry amplification during partial or transient error spikes.
- **WHY:** Traditional circuit breakers introduce hard-to-test modal state transitions and significantly prolong outage recovery times, whereas a local retry token bucket smoothly throttles retries down to a fixed rate once tokens deplete.
- **PROOF:** Marc Brooker, "Timeouts, retries, and backoff with jitter" (AWS Builders' Library), noting AWS adopted local token-bucket retry throttling in the AWS SDK in 2016 to avoid circuit-breaker modal recovery delays. ([source](https://aws.amazon.com/builders-library/timeouts-retries-and-backoff-with-jitter/))

### `SRE-129` — eventual_consistency_error_classification (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:tla_dst_chaos`)
- **DON'T:** NEVER assume every HTTP 4xx client error is permanently non-retryable in eventually consistent distributed systems.
- **WHEN:** Building retry classification logic around HTTP status codes for APIs backed by asynchronously propagating state.
- **WHY:** Eventual consistency blurs the boundary between client and server errors—a request rejected as a 4xx client error before state finishes propagating can succeed moments later on retry once the state converges.
- **PROOF:** Marc Brooker, "Timeouts, retries, and backoff with jitter" (AWS Builders' Library), noting eventual consistency causes apparent 4xx client errors to become valid successes after state propagation. ([source](https://aws.amazon.com/builders-library/timeouts-retries-and-backoff-with-jitter/))

### `SRE-132` — deterministic_scheduled_jitter (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:tla_dst_chaos`)
- **DON'T:** DO NOT use purely random per-run jitter on scheduled periodic host tasks when consistent host-keyed jitter is possible.
- **WHEN:** Adding jitter to recurring host-level cron or timer workloads to smooth downstream load spikes.
- **WHY:** Fresh random offsets on every run make overload events and race conditions appear at random times, destroying the repeatable temporal patterns engineers rely on to diagnose and isolate root causes.
- **PROOF:** Marc Brooker, "Timeouts, retries, and backoff with jitter" (AWS Builders' Library), explaining Amazon's practice of using consistent per-host jitter on scheduled work so overload patterns remain debuggable. ([source](https://aws.amazon.com/builders-library/timeouts-retries-and-backoff-with-jitter/))

### `SRE-139` — overload_policy_stability (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:tla_dst_chaos`)
- **DON'T:** DO NOT switch to a different request-handling or scheduling policy dynamically only when a distributed system enters overload.
- **WHEN:** When designing overload mitigation and backpressure policies for distributed services handling complex interdependent request graphs.
- **WHY:** Changing policy only under overload introduces modal behavior whose state transitions are hard to reason about, creating abrupt regime shifts rather than predictable, smooth degradation.
- **PROOF:** Marc Brooker ("Metastability and Distributed Systems") warning against changing policy during overload because "modes are bad" and introduce modal behavior that is hard to reason about. ([source](https://brooker.co.za/blog/2021/05/24/metastable.html))

### `SRE-185` — timeout_tuning_cascades (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:tla_dst_chaos`)
- **DON'T:** NEVER tighten database connection acquisition timeouts during high-load periods without auditing downstream retry amplification and pool behavior
- **WHEN:** Adjusting database pool acquisition or RPC timeouts in production services with automated retry or restart loops
- **WHY:** Shortening acquisition timeouts reduces tolerance for transient queue spikes; once latency crosses the tighter threshold, mass failures trigger retry storms and restarts that further degrade the database beyond recovery.
- **PROOF:** PostHog Feature Flags Outage (2025-09-29): PR #38686 lowered DB connection timeout from 1s to 300ms just as writer DB load spiked from person ingestion, triggering immediate pool timeouts, crash loops, and a 108-minute outage. ([source](https://github.com/PostHog/post-mortems/blob/main/2025-09-29-flags-is-down.md))

### `SRE-219` — go_forced_gc_heap_scan_cliff (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:python_math_sim`)
- **DON'T:** NEVER store tens of millions of heap-allocated pointer objects in an in-memory Go cache expecting low allocation rates or GOGC tuning to eliminate periodic latency spikes.
- **WHEN:** When running latency-sensitive Go services (Go 1.8–1.10+ runtimes) backed by large, long-lived in-memory LRU caches of mutable structs.
- **WHY:** Go forces a full garbage collection at least every 2 minutes regardless of heap growth (`GOGC`) and must scan the entire live pointer graph of the LRU cache to verify reachability—producing clockwork 2-minute CPU/tail-latency cliffs that force shrinking the cache and eating database-miss latency instead.
- **PROOF:** Discord's Feb 4, 2020 engineering post ("Why Discord is Switching from Go to Rust"): the Go Read States service holding tens of millions of Read States in an LRU cache hit clockwork latency and CPU spikes every ~2 minutes despite near-zero allocations and GOGC tuning, because Go's forced 2-minute GC scanned the entire live cache until rewritten in Rust (raising cache size to 8M entries with microsecond averages). ([source](https://discord.com/blog/why-discord-is-switching-from-go-to-rust))

### `SRE-237` — vpc_cni_ip_exhaustion_autoscaler (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:python_math_sim`)
- **DON'T:** NEVER size VPC-native Kubernetes Pod CIDR ranges by dividing subnet IPs by expected running pods without factoring in per-node 2x power-of-two CIDR block pre-allocation.
- **WHEN:** When provisioning GKE VPC-native (Alias IP) or VPC CNI node pools with default max-pods-per-node=110 for low-pod-density memory/CPU-heavy nodes.
- **WHY:** GKE reserves a per-node subnet mask holding at least 2x max-pods-per-node (a /24 of 256 IPs for default 110 max pods) to avoid rapid IP reuse regardless of how few pods actually run on each node; a /16 subnet exhausts at 256 nodes and freezes Cluster Autoscaler while tens of thousands of IPs sit unused.
- **PROOF:** Loveholidays February 2020 GKE outage: a /16 secondary Pod subnet (65,536 IPs) hit hard IP exhaustion at just 256 nodes (Cluster Autoscaler ScaleUpFailed: IP space of subnetwork exhausted) because GKE's default 110 max-pods-per-node pre-allocated a /24 (256 IPs) per node (65,536 / 256 = 256). ([source](https://deploy.live/blog/when-gke-ran-out-of-ip-addresses/))

### `SRE-024` — managed_database_disaster_recovery (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** Do not assume a deleted managed database's backups are permanently erased merely because they disappear from the cloud provider's web console after instance removal.
- **WHEN:** Immediately after accidentally deleting a managed cloud database instance and finding no visible backups under that deleted resource in the console.
- **WHY:** Some managed cloud providers detach or hide backup visibility in the customer console upon instance deletion while retaining the underlying snapshots for a grace period; assuming invisibility equals total loss prevents operators from escalating to cloud support for an intact backend restore.
- **PROOF:** Speaker on the PGConf.EU 2026 panel "Postgres On-Call Confessions: Worst Practices 101" saw backups "nowhere to be found" in the console after deleting the managed instance, opened a support case, and was told by the provider: "you still have the backups. We didn't delete them just yet. You cannot just see them," enabling full restoration in one hour. ([source](https://www.youtube.com/watch?v=ry2g6_aHpzw))

### `SRE-082` — cgroup_kernel_memory_leak (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER run Kubernetes 1.9.x or enable container kernel memory accounting on Linux kernels older than 4.0 (such as RHEL/CentOS 3.10.0-514.16.1.el7.x86_64)
- **WHEN:** Upgrading or running Kubernetes 1.9.x (runc/libcontainer) or specifying --kernel-memory limits on Linux < 4.0 nodes experiencing pod create/delete churn
- **WHY:** Kubernetes 1.9.0 removed the 'if d.config.KernelMemory != 0' guard in runc/libcontainer/cgroups/fs/memory.go, unconditionally calling EnableKernelMemoryAccounting(path). On unstable < 4.0 kernels like 3.10.0-514.16.1.el7.x86_64, kernel memory accounting leaks cgroup css_ids on container teardown; after > 65535/3 pod create/delete cycles, css_id exceeds 65535, kubelet reports 'cgroup no space left on device', containers/JVMs crash randomly, and the node hangs until restarted.
- **PROOF:** kubernetes/kubernetes#61937: upgrading from k8s 1.6.4 to 1.9.0 on kernel 3.10.0-514.16.1.el7.x86_64 leaked cgroup css_ids past 65535 after >65535/3 pod cycles, triggering 'cgroup no space left on device', random JVM crashes, and node hangs requiring reboot. ([source](https://github.com/kubernetes/kubernetes/issues/61937))

### `SRE-101` — vpn_dns_leak_resolved (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT assume configuring a VPN as the default IP gateway and pushing DNS via VPN DHCP prevents ISP DNS leaks under systemd-resolved.
- **WHEN:** Connecting a Linux host where systemd-resolved (e.g., systemd 232) controls /etc/resolv.conf to a VPN configured as the default gateway that pushes DNS servers via DHCP.
- **WHY:** Even though all IP packet traffic routes over the VPN tunnel, systemd-resolved continues sending DNS queries to the underlying ISP DNS server rather than the VPN-pushed DNS server, causing polluted, censored, or leaked resolution while operators assume full VPN isolation.
- **PROOF:** systemd/systemd#6076 (Ubuntu 17.04, systemd 232: setting VPN as default gateway with DHCP-pushed DNS still routed domain name resolution to the ISP's polluted DNS server via systemd-resolved). ([source](https://github.com/systemd/systemd/issues/6076))

### `SRE-103` — systemd_mount_unit_synchronization (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT trust a zero exit status from manual mount(8) when a stale or failed systemd .mount unit exists for that mountpoint.
- **WHEN:** Running mount manually on a systemd host after hardware/power transitions (such as hibernation, undocking/redocking USB storage, or fstab device-timeout failures) left a .mount unit bound to an inactive .device unit.
- **WHY:** The kernel mounts the filesystem and mount(8) exits 0, but systemd sees the mountpoint's generated .mount unit is BindsTo an inactive .device unit and silently unmounts the filesystem immediately afterward, leaving the mountpoint empty until systemctl daemon-reload is run.
- **PROOF:** systemd/systemd#1741 (sudo mount /mnt/attorney/ succeeded in kernel EXT4-fs logs at 20:28:20, then systemd[1] logged 'Unit is bound to inactive unit dev-disk-by\\x2dlabel-attorney.device. Stopping, too.' and unmounted it until systemctl daemon-reload). ([source](https://github.com/systemd/systemd/issues/1741))

### `SRE-105` — power_management_hibernation (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER set HibernateDelaySec= in systemd 253+ assuming low-battery emergency hibernation remains active as a safety net.
- **WHEN:** Configuring suspend-then-hibernate with any explicit HibernateDelaySec= timeout on hosts running systemd v253 or later.
- **WHY:** Setting HibernateDelaySec= to any value disables systemd's automated battery-drain estimate and low-battery hibernation trigger; if the configured delay exceeds remaining battery capacity during suspend, the system drains completely to power-off and loses state instead of hibernating.
- **PROOF:** systemd/systemd#26498 (citing systemd v253 release notes: setting HibernateDelaySec= to any value disables automated battery-drain estimation and automated low-battery hibernation). ([source](https://github.com/systemd/systemd/issues/26498))

### `SRE-111` — journald_audit_activation (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER allow systemd-journald (via server_open_audit()) to enable the Linux kernel audit subsystem implicitly when auditd is disabled.
- **WHEN:** When running systemd-journald on Linux hosts where kernel auditing is intentionally disabled for performance or managed strictly by auditd.
- **WHY:** Calling server_open_audit() activates kernel-level auditing even if the operator never enabled auditd, imposing syscall and audit overhead across the host; journald should only attach to the audit multicast group and listen when audit is already enabled.
- **PROOF:** systemd/systemd#959 and Red Hat Bugzilla #1227379#c25 (Steve Grubb): journald's server_open_audit() forcibly enabled kernel auditing even when admins left audit off, rather than passively listening on the audit multicast group. ([source](https://github.com/systemd/systemd/issues/959))

### `SRE-112` — kernel_audit_performance (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT enable Linux kernel auditing even temporarily after boot on peak-performance or latency-critical production servers.
- **WHEN:** When operating high-throughput or latency-sensitive Linux nodes that require minimal kernel syscall overhead.
- **WHY:** Enabling the Linux kernel audit subsystem at runtime degrades system performance globally, and peak kernel performance cannot be guaranteed unless auditing remains disabled since boot and is never turned on.
- **PROOF:** systemd/systemd#959 citing Red Hat Bugzilla #1227379#c25: "enabling audit will slow the system down. If you want the highest performance of your system, audit must be disabled since boot and never turned on." ([source](https://github.com/systemd/systemd/issues/959))

### `SRE-025` — patroni_high_availability (`DIAMOND-S3` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** Do not include Patroni's heartbeat query in `pg_stat_statements` tracking when running a Patroni version that supports excluding it.
- **WHEN:** When running Patroni-managed PostgreSQL high-availability clusters (which default to a 2-second heartbeat timeout) alongside `pg_stat_statements`.
- **WHY:** If Patroni's heartbeat query participates in `pg_stat_statements` recording, a hash-table garbage-collection freeze blocks the heartbeat beyond the 2-second timeout, causing Patroni to falsely declare the primary unresponsive and trigger an unnecessary mid-day failover.
- **PROOF:** Henrietta Dombrovskaya at PGConf.EU 2026 ("Postgres On-Call Confessions: Worst Practices 101") notes that `pg_stat_statements` GC froze Patroni's 2-second heartbeat query and points out that later Patroni versions allow excluding the Patroni heartbeat from `pg_stat_statements`. ([source](https://www.youtube.com/watch?v=ry2g6_aHpzw))

### `SRE-091` — dockerfile_copy_semantics (`DIAMOND-S3` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** NEVER use wildcard globs like COPY files/* /dest/ in a Dockerfile if you expect subdirectories inside the source directory to retain their folder structure.
- **WHEN:** When copying a source directory containing both top-level files and nested subdirectories using a glob pattern in a Dockerfile COPY instruction.
- **WHY:** Dockerfile COPY glob expansion descends into matched subdirectories and flattens their files directly into the destination directory (placing files/dir/dirfile1 at /test/dirfile1), silently destroying the expected directory hierarchy inside the image.
- **PROOF:** moby/moby#15858 (COPY files/* /test/ on Docker 1.8.0/1.8.1 copied files/dir/dirfile1..3 directly into /test/ alongside file1..3). ([source](https://github.com/moby/moby/issues/15858))

### `SRE-093` — docker_build_context_filtering (`DIAMOND-S3` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** NEVER use directory wildcard exception patterns like !*/*.txt in a .dockerignore allowlist after a broad * exclusion rule.
- **WHEN:** When writing an allowlist-style .dockerignore (starting with * followed by ! negation patterns) to include files inside wildcarded subdirectories.
- **WHY:** The .dockerignore parser does not support wildcard directory globs in exception rules, so !*/*.txt silently fails to re-include nested files such as ./recipes/cake.txt while explicit directory rules like !photos/*.jpeg succeed, omitting required files from the build context.
- **PROOF:** moby/moby#30018 (with * and !*/*.txt in .dockerignore, ./recipes/cake.txt is missing from the COPY . ./ image while !hi.txt and !photos/*.jpeg are preserved). ([source](https://github.com/moby/moby/issues/30018))

### `SRE-119` — systemd_tmpfiles_purge_scope (`DIAMOND-S3` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** NEVER invoke sudo systemd-tmpfiles --purge without explicitly passing a target tmpfiles.d configuration file on the command line.
- **WHEN:** When running systemd-tmpfiles (version 256+) as root to reclaim disk space or clean up temporary directories.
- **WHY:** Invoking --purge without a specific config file runs across all tmpfiles.d/ definitions on the system; because tmpfiles.d also autocreates persistent data directories such as /home, unscoped --purge deletes user configs and data under /home instead of only temp files.
- **PROOF:** systemd/systemd#33349 on systemd 256 (Debian Unstable, Linux 6.8.12-amd64): running "sudo systemd-tmpfiles --purge" to clean /var/tmp deleted a large portion of the user's /home directory. ([source](https://github.com/systemd/systemd/issues/33349))

### `SRE-120` — systemd_tmpfiles_flag_semantics (`DIAMOND-S3` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT substitute systemd-tmpfiles --purge for --clean or --remove when attempting to prune stale files in /tmp or /var/tmp.
- **WHEN:** When manually cleaning /var/tmp or /tmp directories on systemd 256+ hosts using systemd-tmpfiles(8) CLI flags.
- **WHY:** Unlike --clean (which enforces configured age limits) and --remove (which only clears D/R/r-marked paths lacking flock(2) locks), --purge unconditionally deletes every file and directory created by any tmpfiles.d/ entry, wiping persistent autocreated trees like /home.
- **PROOF:** systemd/systemd#33349: user skimmed systemd-tmpfiles(8) in systemd 256 and ran --purge instead of --clean or --remove to clear /var/tmp, triggering deletion of /home configuration and data directories. ([source](https://github.com/systemd/systemd/issues/33349))

### `SRE-207` — incident_remediation_rollback (`DIAMOND-S3` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** NEVER roll back healthy updated nodes to an older binary while live traffic already carries the new repurposed flags without first draining or rewriting that traffic.
- **WHEN:** Mitigating a live production failure caused by flag or protocol mismatch between newly updated servers and a subset of stale servers.
- **WHY:** Removing the new binary from the healthy majority turns a localized 1/N blast radius into an N/N fleet-wide failure, because every node now interprets live incoming new-format flags through the legacy broken code path.
- **PROOF:** SEC Release No. 34-70694 analysis (Quantt): During the Aug 1, 2012 Knight Capital outage, responders uninstalled the new RLP code from the 7 correctly updated SMARS servers, exposing all incoming flagged orders to the defective Power Peg logic across all 8 servers and compounding the >$460M loss. ([source](https://www.quantt.co.uk/resources/how-a-software-bug-destroyed-a-400m-firm-in-45-minutes))

### `SRE-071` — service_mesh_sidecar_traffic (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:tla_dst_chaos`)
- **DON'T:** NEVER allow an application container behind an iptables-redirected sidecar proxy (like Istio istio-proxy/Envoy) to accept traffic before the proxy finishes fetching its initial Pilot configuration.
- **WHEN:** Running Kubernetes Pods in an Istio-style service mesh where iptables redirects all inbound and outbound pod traffic through a concurrently started Envoy sidecar.
- **WHY:** Kubernetes starts the application and istio-proxy containers simultaneously and routes traffic as soon as the app passes health checks; if Envoy has not yet received its initial configuration from Pilot, all redirected pod traffic is dropped until configuration converges.
- **PROOF:** kubernetes/kubernetes#65502: Istio pods using istio-proxy experience temporary traffic loss on startup when the app container becomes healthy before Envoy receives its initial config from Pilot. ([source](https://github.com/kubernetes/kubernetes/issues/65502))

### `SRE-072` — pod_container_startup_ordering (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:tla_dst_chaos`)
- **DON'T:** DO NOT rely on Kubernetes Pod scheduling or container ordering to delay an application container until a sibling sidecar container reports healthy.
- **WHEN:** Deploying multi-container Kubernetes Pods in which an application container requires an auxiliary sidecar container to be initialized before the app begins executing.
- **WHY:** Kubernetes launches all regular containers in a Pod in parallel without native inter-container startup dependencies, so an unguarded application starts and serves before its sidecar dependency is ready unless explicitly delayed via a startup script.
- **PROOF:** kubernetes/kubernetes#65502: Istio had to instruct developers to embed custom startup-delay scripts in every application container because Kubernetes starts all Pod containers concurrently. ([source](https://github.com/kubernetes/kubernetes/issues/65502))

### `SRE-075` — kubelet_http_probe_churn (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:tla_dst_chaos`)
- **DON'T:** NEVER treat intermittent HTTP readiness or liveness probe Client.Timeout failures as proof that the target container process is unresponsive in high-churn clusters.
- **WHEN:** Operating clusters with a high volume of short-lived Pods alongside DaemonSets or services checked via kubelet httpGet probes.
- **WHY:** Under heavy short-lived pod churn, kubelet prober.go HTTP requests intermittently stall with "net/http: request canceled while waiting for connection (Client.Timeout exceeded while awaiting headers)" on ~50% of DaemonSet pods on affected nodes even while the underlying nginx container serves traffic normally.
- **PROOF:** kubernetes/kubernetes#89898: Readiness probes on a default-nginx-daemonset failed with Client.Timeout exceeded while awaiting headers on ~50% of pods only on nodes in a cluster with many short-lived pods, despite nginx working fine. ([source](https://github.com/kubernetes/kubernetes/issues/89898))

### `SRE-076` — probe_load_test_fidelity (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:tla_dst_chaos`)
- **DON'T:** DO NOT sign off on kubelet httpGet probe timeouts and thresholds using staging clusters that have identical Kubernetes configurations but steady, long-lived workloads.
- **WHEN:** Validating DaemonSet or Pod readiness/liveness probe configurations prior to deploying into production clusters that churn large numbers of short-lived Pods.
- **WHY:** Connection and header-await latency in kubelet's prober.go depends on node-level pod lifecycle churn rather than just static cluster config, so identical configurations on low-churn clusters fail to reproduce the intermittent Client.Timeout probe failures seen in high-churn production clusters.
- **PROOF:** kubernetes/kubernetes#89898: Operators could not reproduce the Client.Timeout readiness probe failures on other clusters with the exact same configuration because only the cluster with a large number of short-lived pods triggered it. ([source](https://github.com/kubernetes/kubernetes/issues/89898))

### `SRE-078` — nonroot_volume_permissions (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** DO NOT mount default emptyDir or hostDir volumes into containers running as a non-root USER without explicitly handling root ownership and restrictive directory modes.
- **WHEN:** Running containers with a non-root USER directive in the image while mounting Kubernetes emptyDir or hostDir volumes.
- **WHY:** Kubernetes/Docker creates emptyDir mount points owned by root:root with mode 750 (blocking all non-root read/write/traverse access) and hostDir mount points owned by root:root with mode 755 (blocking non-root writes), causing immediate permission failures inside the container.
- **PROOF:** kubernetes/kubernetes#2630: emptyDir volumeMounts are created as root:root with 750 permissions and hostDir with 755 permissions, preventing non-root USER containers from accessing them. ([source](https://github.com/kubernetes/kubernetes/issues/2630))

### `SRE-115` — networkd_netlink_timeouts (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:tla_dst_chaos`)
- **DON'T:** NEVER assume systemd-networkd (v249–v252) recovers automatically from an RTM_NEWROUTE netlink acknowledgement timeout during Router Advertisement processing.
- **WHEN:** When running systemd-networkd 249 or 252 on Linux hosts receiving periodic Router Advertisements (e.g., every 30s) under heavy CPU load.
- **WHY:** Each Router Advertisement causes systemd-networkd to send an RTM_NEWROUTE request to the kernel; if CPU starvation prevents processing the acknowledgement within 25 seconds, networkd treats the timeout as fatal and transitions the link into a failed state requiring manual recovery.
- **PROOF:** systemd/systemd#25441 observed in production on Debian testing and Google Container-Optimized OS (Linux 5.15.65+ / 6.0.0-4-cloud-amd64) and reproduced via sd-netlink.c RTM_NEWROUTE timeout injection. ([source](https://github.com/systemd/systemd/issues/25441))

### `SRE-116` — networkd_foreign_route_purge (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:tla_dst_chaos`)
- **DON'T:** NEVER enable ManageForeignRoutes=true in systemd-networkd (v249–v252) on hosts exposed to periodic Router Advertisements and CPU starvation.
- **WHEN:** When systemd-networkd is configured with ManageForeignRoutes=true on cloud or container hosts experiencing OOM kills, CPU contention, and periodic RAs.
- **WHY:** Once a 25-second RTM_NEWROUTE timeout forces the network interface into a failed state, ManageForeignRoutes=true promptly deletes all existing routes configured through Router Advertisements, completely severing host network reachability.
- **PROOF:** systemd/systemd#25441: when RTM_NEWROUTE times out at 25 seconds and puts the link in a failed state, combining it with ManageForeignRoutes=true causes all RA-configured routes to be deleted, breaking networking. ([source](https://github.com/systemd/systemd/issues/25441))

### `SRE-117` — systemd_watchdog_timeout_gap (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:tla_dst_chaos`)
- **DON'T:** DO NOT rely on systemd's 3-minute service watchdog to prevent or auto-remediate systemd-networkd netlink timeout outages under CPU pressure.
- **WHEN:** When a heavily utilized node experiences 25-to-180-second CPU scheduling blackouts while systemd-networkd has netlink requests in flight.
- **WHY:** The sd-netlink RTM_NEWROUTE request times out at 25 seconds, putting the link into a permanent failed state long before the 180-second systemd watchdog fires to restart the daemon, leaving networkd alive with a broken link.
- **PROOF:** systemd/systemd#25441: systemd-networkd was starved of CPU cycles for >30 seconds—short enough to miss the 3-minute watchdog, yet long enough to exceed the 25-second RTM_NEWROUTE timeout and fail the link. ([source](https://github.com/systemd/systemd/issues/25441))

### `SRE-118` — control_plane_cpu_starvation (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:tla_dst_chaos`)
- **DON'T:** NEVER co-locate unthrottled OOM/CPU-saturating workloads with unisolated systemd-networkd on networks emitting frequent (e.g., 30s) Router Advertisements.
- **WHEN:** When running dense container or batch workloads on Linux cloud VMs where systemd-networkd competes for CPU without scheduling protection.
- **WHY:** Periodic 30-second Router Advertisements ensure RTM_NEWROUTE requests are frequently in-flight; any >30-second CPU starvation window during OOM storms hits the 25-second netlink timeout and turns transient compute contention into a permanent network outage.
- **PROOF:** systemd/systemd#25441 on Google Container-Optimized OS (5.15.65+) and Debian testing: 30-second RAs kept RTM_NEWROUTE requests constantly cycling so >30s CPU starvation during OOM kills guaranteed a fatal netlink timeout. ([source](https://github.com/systemd/systemd/issues/25441))

### `SRE-121` — distributed_rpc_timeouts (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:tla_dst_chaos`)
- **DON'T:** DO NOT set RPC timeouts directly to downstream p99.9 latency when p99.9 sits close to p50 or clients span the internet.
- **WHEN:** Choosing client timeout thresholds for intra-region or internet-facing service calls using downstream percentile metrics.
- **WHY:** When a service has tight latency bounds (p99.9 close to p50) or variable internet latency, any minor backend slowdown or network jitter pushes large request volumes past the timeout simultaneously, triggering retry waves that escalate into a complete outage.
- **PROOF:** Marc Brooker, "Timeouts, retries, and backoff with jitter" (AWS Builders' Library), analyzing timeout pitfalls for tight-bound AWS services and global internet clients. ([source](https://aws.amazon.com/builders-library/timeouts-retries-and-backoff-with-jitter/))

### `SRE-125` — backoff_retry_bounding (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:tla_dst_chaos`)
- **DON'T:** DO NOT deploy capped exponential backoff without also enforcing a strict maximum retry count per request.
- **WHEN:** Configuring client retry policies on calls that already sit under an outer caller timeout.
- **WHY:** Once exponential delays hit the configured backoff cap, all failing clients stop backing off and hammer the downstream service continuously at the capped rate while wasting work after the caller's own timeout is likely to expire.
- **PROOF:** Marc Brooker, "Timeouts, retries, and backoff with jitter" (AWS Builders' Library), explaining how capped exponential backoff causes sustained steady-rate pounding unless bounded by retry limits. ([source](https://aws.amazon.com/builders-library/timeouts-retries-and-backoff-with-jitter/))

### `SRE-141` — metastable_failure_observability (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:tla_dst_chaos`)
- **DON'T:** DO NOT rely exclusively on aggregate throughput or error-rate dashboards without tracking a characteristic metric of the internal feedback loop.
- **WHEN:** When building observability and alerting to predict or detect impending metastable failures in production distributed systems.
- **WHY:** Aggregate metrics conceal the internal feedback loop holding a degraded system down until the stability boundary is already crossed, leaving operators able only to explain the last metastable failure instead of predicting the next one.
- **PROOF:** Marc Brooker ("Metastability and Distributed Systems") recommending a characteristic metric that exposes the feedback loop holding the system down, applying control theory and dynamical systems thinking. ([source](https://brooker.co.za/blog/2021/05/24/metastable.html))

### `SRE-173` — stonith_fencing_races (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:tla_dst_chaos`)
- **DON'T:** DO NOT configure symmetric two-node STONITH fencing without staggered delays (pcmk_delay_base/max), isolated out-of-band management, or a 3rd tie-breaker.
- **WHEN:** When building two-node Pacemaker/Corosync/DRBD active-passive HA clusters using IPMI/iLO/iDRAC power fencing.
- **WHY:** Upon heartbeat loss, both isolated nodes retain two_node:1 quorum and fire IPMI power-off simultaneously, causing mutual cluster suicide; if IPMI shares the partitioned switch, fencing hangs or times out, risking dual-primary storage corruption.
- **PROOF:** LINBIT / SUSE / Red Hat HA fencing postmortems: documented symmetric two_node:1 clusters triggering simultaneous mutual IPMI power-off races without pcmk_delay, or deadlocking into DRBD split-brain when shared switches block IPMI. ([source](https://kb.linbit.com/pacemaker-stack/two-node-pacemaker-cluster-behavior/))

### `SRE-174` — metastable_congestive_collapse (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:tla_dst_chaos`)
- **DON'T:** DO NOT expect a distributed system to recover autonomously by fixing the initial trigger when retries or cold caches sustain overload.
- **WHEN:** When designing retry policies, look-aside caches, or failover load balancers for latency-sensitive cloud services.
- **WHY:** A brief trigger pushes the system into a self-sustaining positive-feedback trough—amplified by client retries, cold cache misses hitting the DB, or link-imbalance overload—that keeps goodput near zero permanently after the trigger vanishes unless traffic is forcibly shed.
- **PROOF:** Bronson et al. "Metastable Failures in Distributed Systems" (HotOS '21) & Huang et al. "Metastable Failures in the Wild" (OSDI '22): studied 22 metastable outages across 11 organizations, finding >=4 of 15 major AWS outages over a decade were metastable. ([source](https://sigops.org/s/conferences/hotos/2021/papers/hotos21-s11-bronson.pdf))

### `SRE-179` — kubernetes_cpu_scheduling (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:tla_dst_chaos`)
- **DON'T:** DO NOT blindly reduce cpu.cfs_period_us to 10ms across dense multi-tenant Kubernetes nodes without benchmarking kernel scheduler overhead.
- **WHEN:** When attempting to mitigate 100ms CFS tail-latency throttling on nodes hosting many CPU-limited containers.
- **WHY:** Reducing cpu.cfs_period_us from 100,000us to 10,000us forces the kernel CFS bandwidth timer to replenish and enforce cgroup quotas 10x more frequently across every throttled cgroup, increasing kernel scheduler CPU overhead and degrading aggregate node throughput on dense clusters.
- **PROOF:** Linux CFS tuning benchmarks and kernel 5.14+ cpu.cfs_burst_us design notes document that 10,000us periods smooth burst stalls at the cost of measurable scheduler CPU overhead on dense nodes, motivating burst-credit accumulation instead. ([source](https://zop.dev/resources/blogs/cpu-throttling-is-lying-to-you-why-your-container-limits-bleed-latency))

### `SRE-181` — dns_caching_and_resolution (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:tla_dst_chaos`)
- **DON'T:** DO NOT run JVM services against dynamic cloud endpoints (ELBs, failovers, blue/green IPs) with default java.security networkaddress.cache settings.
- **WHEN:** When a Java application connects to downstream services whose IP addresses rotate or fail over while DNS records use short TTLs.
- **WHY:** Java's InetAddress maintains an internal cache independent of DNS TTLs, pinning traffic to dead IPs after failover while networkaddress.cache.negative.ttl short-circuits subsequent connection retries for 10 seconds without even hitting the network.
- **PROOF:** JVM java.net.InetAddress policy caches positive resolutions forever under a SecurityManager (or 30s depending on JDK) via networkaddress.cache.ttl and caches UnknownHostException failures for 10 seconds via networkaddress.cache.negative.ttl. ([source](https://medium.com/@jaethon96/how-is-dns-managed-in-jvm-0b1cadd08ba2))

### `SRE-182` — dns_caching_and_resolution (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:tla_dst_chaos`)
- **DON'T:** NEVER issue un-dotted external FQDN lookups without a trailing dot inside Kubernetes pods configured with the default ndots:5.
- **WHEN:** When containerized services resolve external hostnames with fewer than five dots (e.g., api.stripe.com) under Kubernetes default /etc/resolv.conf.
- **WHY:** Because 2 dots < ndots:5, glibc treats the hostname as relative and sequentially appends every cluster search domain (default.svc.cluster.local, svc.cluster.local, etc.) before querying the root FQDN—multiplying DNS QPS to CoreDNS with guaranteed NXDOMAIN responses.
- **PROOF:** Kubernetes /etc/resolv.conf ndots:5 behavior forces 2-dot external domains like api.stripe.com through sequential local cluster search-path NXDOMAIN queries before attempting absolute resolution, amplifying CoreDNS load. ([source](https://medium.com/@a.warkhade98/the-issue-159436266391))

### `SRE-251` — fleet_reconciliation_automation (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:tla_dst_chaos`)
- **DON'T:** NEVER allow fleet-cleanup or garbage-collection automation to interpret an empty or zero-record control-plane query response as authorization to delete live compute hosts
- **WHEN:** When writing reconciliation scripts that cross-reference running hypervisors or VMs against a master inventory database
- **WHY:** A transient query failure, replication lag, or script error returning zero records is indistinguishable from zero VMs existing unless explicitly disambiguated from an empty set, turning a read-path bug into irreversible mass host destruction.
- **PROOF:** 123-reg VPS outage (April 16, 2016): a routine audit script comparing active VMs against the master database hit a 'zero-records' error for live VPS instances and wiped 67 of ~115,000 VPS host servers, permanently deleting customer websites and emails. ([source](https://vpshosting.co.uk/123reg-vps-outage-offers-lessons-hosts/))

### `SRE-077` — kubectl_cp_large_transfers (`SCAR-S2` · `CRAFT` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** NEVER use kubectl cp to extract large files or directories (>= 1.7 GB, such as database tarballs) from a running container in Kubernetes.
- **WHEN:** Pulling backups, dumps, or multi-gigabyte artifacts from a Pod's PersistentVolume or container filesystem via kubectl cp (observed on Kubernetes v1.8.6 server / v1.8.5 client).
- **WHY:** The kubectl cp stream aborts mid-transfer after 10 to 14 seconds with "error: unexpected EOF" and writes no output file regardless of whether the source file resides on a PersistentVolume or the container's local image filesystem.
- **PROOF:** kubernetes/kubernetes#60140: Running "kubectl cp infra-cassandra-global-0:cassandra.tar.gz ..." on a 1.7 GB archive failed reproducibly after 10-14s with "error: unexpected EOF" on both PVs and image filesystems. ([source](https://github.com/kubernetes/kubernetes/issues/60140))

### `SRE-081` — apiserver_tls_handshake_outage (`SCAR-S2` · `CRAFT` · `CODE-PROVABLE:tla_dst_chaos`)
- **DON'T:** DO NOT dismiss intermittent kubectl "TLS handshake timeout" errors that succeed on retry as benign client flakiness without checking apiserver TLS EOF and loopback reflector logs.
- **WHEN:** Debugging clusters where kubectl sporadically fails with "net/http: TLS handshake timeout" while occasional retries still succeed.
- **WHY:** Occasional retry success can mask severe control-plane distress where thousands of minion requests fail with "http: TLS handshake error ... EOF" in kube-apiserver.log and internal reflector.go watches fail with "dial tcp 127.0.0.1:8080: connection refused" on ResourceQuota, Secret (service-account-token), ServiceAccount, LimitRange, and Namespace.
- **PROOF:** kubernetes/kubernetes#13382: Over 4,000 TLS handshake errors/EOF from minions and reflector.go "dial tcp 127.0.0.1:8080: connection refused" failures occurred simultaneously with intermittent kubectl TLS handshake timeouts. ([source](https://github.com/kubernetes/kubernetes/issues/13382))

### `SRE-188` — redis_cluster_tls (`SCAR-S2` · `CRAFT` · `CODE-PROVABLE:tla_dst_chaos`)
- **DON'T:** DO NOT deploy Redis Cluster with TLS SNI hostname validation in Kubernetes using IP-only node topology announcements.
- **WHEN:** Operating TLS-encrypted Redis Cluster topologies in Kubernetes or service meshes enforcing SNI hostname verification.
- **WHY:** Standard Redis Cluster node discovery and MOVED/ASK redirections announce raw IP addresses rather than DNS hostnames. When TLS clients or Kubernetes policies enforce SNI hostname validation, IP-based redirections fail certificate verification unless explicit cluster hostname support is configured.
- **PROOF:** Redis issue #8948 (https://github.com/redis/redis/issues/8948): identifies missing hostname support for TLS SNI validation as a cluster management blocker in Kubernetes environments. ([source](https://github.com/redis/redis/issues/8948))

### `SRE-022` — iac_change_review (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** Do not rely solely on peer review of an Infrastructure-as-Code pull request to catch wrong-target database decommissioning when reviewers trust the author's target selection.
- **WHEN:** When submitting or approving Infrastructure-as-Code (IaC) changes that tear down stateful database resources after a migration.
- **WHY:** Peer reviewers routinely validate syntax and assume the engineer initiating the teardown verified which instance is obsolete, allowing a single operator's misidentified target to pass code review and fire a destructive cloud API call.
- **PROOF:** Speaker on the PGConf.EU 2026 panel "Postgres On-Call Confessions: Worst Practices 101" noted that the destructive IaC change was peer-reviewed ("all of this was reviewed by someone else as well"), yet passed review because "they trusted I knew what I was decommissioning." ([source](https://www.youtube.com/watch?v=ry2g6_aHpzw))

### `SRE-023` — infrastructure_decommissioning (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** Do not decommission or delete a database or infrastructure system directly via API or Infrastructure-as-Code without first shutting it down and waiting for a "scream test".
- **WHEN:** When decommissioning a legacy or migrated database system using Infrastructure-as-Code (IaC) or cloud deletion APIs.
- **WHY:** Immediate deletion destroys the running instance before dependent teams notice traffic loss, and on managed cloud platforms removing the instance can immediately hide its backups from the console, turning a reversible misidentification into a production outage requiring cloud support intervention.
- **PROOF:** Speaker on the PGConf.EU 2026 panel "Postgres On-Call Confessions: Worst Practices 101" accidentally destroyed a live production database via IaC and adopted a mandatory shutdown-before-decommission "scream test" because shutting down first would have triggered alarms ("someone would have screamed") before deletion. ([source](https://www.youtube.com/watch?v=ry2g6_aHpzw))

### `SRE-026` — patroni_high_availability (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** Do not rule out database-internal freezes as the cause of random Patroni failovers just because OS, hardware, query-execution, and CPU metrics show no spikes or 100% saturation.
- **WHEN:** When diagnosing unexplained, intermittent mid-day Patroni failovers in production databases where infrastructure and CPU telemetry appear completely healthy.
- **WHY:** Internal Postgres synchronization stalls such as `pg_stat_statements` hash-table garbage collection pause all execution and heartbeats without saturating CPU to 100% or raising OS/hardware alerts, misleading on-call teams into weeks of fruitless infrastructure checks.
- **PROOF:** Henrietta Dombrovskaya at PGConf.EU 2026 ("Postgres On-Call Confessions: Worst Practices 101") describes a two-week incident where Patroni failed over randomly mid-day with zero OS/hardware faults and no CPU 100% or execution spikes because `pg_stat_statements` hash-table GC silently froze execution. ([source](https://www.youtube.com/watch?v=ry2g6_aHpzw))

### `SRE-074` — pod_node_metadata_rbac (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT design workloads to query Kubernetes Node API objects from inside Pods or read node labels via the Downward API to detect availability zones, instance types, or local SSDs.
- **WHEN:** Building topology-aware or hardware-tuning cloud-native applications deployed across hardened or multi-tenant clusters (such as OpenShift default configurations).
- **WHY:** The Downward API does not expose arbitrary node labels, and querying the Node API object directly breaks on clusters like OpenShift where default RBAC blocks Pod access to Node objects because Node specs expose excessive cluster metadata.
- **PROOF:** kubernetes/kubernetes#40610: Downward API lacks node-label exposure (failure-zones, instance-types, local SSD) and OpenShift default configuration blocks pod access to Node objects. ([source](https://github.com/kubernetes/kubernetes/issues/40610))

### `SRE-084` — deployment_revision_history_unbounded (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT omit spec.revisionHistoryLimit in Kubernetes Deployment manifests when cluster defaults retain all historical ReplicaSets
- **WHEN:** Creating or managing Kubernetes Deployments with recurring rollouts in clusters where an unset spec.revisionHistoryLimit keeps unlimited revisions
- **WHY:** When spec.revisionHistoryLimit is left unspecified and defaults to keeping all revisions, every Deployment rollout leaves behind its prior ReplicaSet with no automatic garbage-collection mechanism, resulting in unbounded creation and accumulation of dozens of stale ReplicaSets.
- **PROOF:** kubernetes/kubernetes#23597: omitting deployment.spec.revisionHistoryLimit defaulted to keeping all ReplicaSets across normal rollouts, accumulating dozens of uncleaned ReplicaSets. ([source](https://github.com/kubernetes/kubernetes/issues/23597))

### `SRE-085` — container_kernel_networking (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER run Docker 0.10.0 container workloads on Ubuntu 12.04 with Linux kernel 3.8.0-25-generic without upgrading the kernel or runtime.
- **WHEN:** When attaching to or logging into containers on Ubuntu 12.04 running kernel 3.8.0-25-generic with Docker 0.10.0, even when check-config.sh reports all checks passing.
- **WHY:** Container network namespace teardown leaks loopback references, causing kernel logs "unregister_netdevice: waiting for lo to become free. Usage count = 3", unkillable Ctrl-C sessions, and task "docker" hanging >120s in D-state inside __mutex_lock_slowpath / copy_net_ns before crashing the kernel.
- **PROOF:** moby/moby#5618 (Docker 0.10.0 / go1.2.1 on Ubuntu 12.04 kernel 3.8.0-25-generic: task docker:1024 blocked >120s with lo usage count = 3). ([source](https://github.com/moby/moby/issues/5618))

### `SRE-087` — docker_build_caching (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER pass only the final target image to --cache-from when running a multi-stage docker build expecting intermediate builder stages to use cache.
- **WHEN:** When building a multi-stage Dockerfile (such as FROM busybox as builder followed by COPY --from=builder) with docker build --cache-from <final_image>.
- **WHY:** Passing --cache-from disables local build cache lookup, and because the final image lacks the intermediate pre-stage layers, every pre-stage instruction misses cache and rebuilds from scratch unless each pre-stage is separately tagged and explicitly added to --cache-from.
- **PROOF:** moby/moby#34715 (multi-stage busybox builder reproduces Step 2/5 cache miss and re-execution when --cache-from test:latest is passed, citing #32612). ([source](https://github.com/moby/moby/issues/34715))

### `SRE-088` — container_build_capabilities (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER put installation or setup steps requiring mknod, FUSE (e.g., encfs), or privileged kernel capabilities inside a standard Dockerfile RUN instruction.
- **WHEN:** When building a container image with docker build that requires creating device nodes or mounting FUSE filesystems during image creation.
- **WHY:** Unlike docker run --privileged, docker build has no privileged flag or capability-removal override, causing mknod and privileged filesystem setup to fail inside RUN steps and forcing manual docker run --privileged commits into a separate base image.
- **PROOF:** moby/moby#1916 (installing FUSE for encfs fails during Dockerfile build because mknod is unsupported without privileged execution). ([source](https://github.com/moby/moby/issues/1916))

### `SRE-089` — docker_swarm_security_capabilities (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER migrate hardware-accessing containers (such as ARM GPIO workloads writing to /dev/mem) from standalone docker run or classic Swarm to Swarm mode expecting --cap-add support.
- **WHEN:** When deploying IoT or hardware-interfacing services via docker service create in Docker Swarm mode on ARM or Linux nodes.
- **WHY:** Swarm mode omits the --cap-add flag and elevated privilege mechanism present in regular/classic Swarm, blocking service tasks from acquiring the capabilities needed to write to /dev/mem or access GPIO pins.
- **PROOF:** moby/moby#25885 (Swarm mode lacks --cap-add required to write to /dev/mem for GPIO pin access on ARM devices). ([source](https://github.com/moby/moby/issues/25885))

### `SRE-090` — docker_swarm_scheduling_ha (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER assume a single docker service create with multiple replicas provides high availability across Swarm nodes without explicit per-node anti-affinity constraints.
- **WHEN:** When deploying replicated services via docker service create in Docker Swarm to survive single-server failures or planned node shutdowns.
- **WHY:** Swarm mode lacks a --max-replicas-per-node constraint on docker service create, so the scheduler can place multiple replicas onto the same node and a single server outage takes the service offline unless split into separate constrained services.
- **PROOF:** moby/moby#26259 (operator forced to split one service into 3 separate services with per-node allocation constraints because docker service create cannot cap replicas per node). ([source](https://github.com/moby/moby/issues/26259))

### `SRE-092` — container_dns_resolution (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER rely on default Docker DNS auto-detection on Ubuntu hosts running dnsmasq inside networks that block external DNS, nor leave manual daemon config fixes unmanaged across Docker updates.
- **WHEN:** When running Docker on Linux hosts using local loopback DNS stubs (127.0.0.1 or 127.0.1.1 in /etc/resolv.conf, such as Ubuntu 12.04–16.04 with dnsmasq) in networks blocking 8.8.8.8.
- **WHY:** Docker discards loopback nameservers in /etc/resolv.conf and silently hardcodes Google's 8.8.8.8 inside containers instead of discovering the host's real upstream DNS (e.g., 10.1.1.3 via nmcli), breaking all container DNS resolution; additionally, Docker package updates overwrite manual daemon config workarounds.
- **PROOF:** moby/moby#23910 (Ubuntu 16.04 with /etc/resolv.conf 127.0.1.1 and nmcli IP4.DNS 10.1.1.3 causes docker run busybox nslookup google.com to query 8.8.8.8 and fail; Docker updates overwrite daemon config). ([source](https://github.com/moby/moby/issues/23910))

### `SRE-095` — docker_build_concurrency (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER run parallel docker build invocations concurrently against a single dockerd daemon on CI build servers instead of serializing them.
- **WHEN:** Running multiple docker build steps concurrently against a shared dockerd daemon on Docker 1.1.2 through 1.4.0 build servers.
- **WHY:** Concurrent docker build jobs contend on the single daemon so total elapsed completion time scales super-linearly beyond n * single_build_time (321.406s for 20 concurrent builds vs ~168s sequential at 8.411s each), turning 20-minute CI builds into multi-hour runs.
- **PROOF:** moby/moby#9656 and dnephin/dockerd-load-test benchmarks on Docker 1.3.3/1.4.0: 1 build takes 8.411s, 2 builds 19.825s, 3 builds 30.438s, 4 builds 41.650s, 5 builds 54.865s, 10 builds 115.551s, and 20 concurrent builds take 321.406s. ([source](https://github.com/moby/moby/issues/9656))

### `SRE-096` — docker_swarm_kernel_tuning (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT migrate or deploy workloads requiring custom ulimits, sysctls, or seccomp profiles onto Docker Swarm via docker service create.
- **WHEN:** Deploying stateful or high-descriptor workloads such as ELK 5 onto Docker Swarm mode where container startup requires custom --ulimit, --sysctl, or --security-opt flags.
- **WHY:** docker service create omits the kernel and container runtime flags available in standalone docker run (--security-opt, --sysctl, --ulimit, and --container-args), leaving no Swarm service mechanism to raise file-descriptor or memlock limits or relax seccomp and blocking service deployment.
- **PROOF:** moby/moby#25209 documenting ELK 5 deployment blocked on Swarm mode because docker service create lacks --security-opt seccomp=unconfined, --ulimit memlock=-1, --ulimit nofile=102400, and --sysctl. ([source](https://github.com/moby/moby/issues/25209))

### `SRE-098` — docker_volume_uid_portability (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT hardcode a fixed numeric UID in COPY --chown (e.g., --chown=1000) for build containers that write artifacts back to a host-mounted Docker volume.
- **WHEN:** Running non-root build containers (such as dropping privileges via gosu in ENTRYPOINT) that share generated artifacts with heterogeneous host machines via a mounted Docker volume.
- **WHY:** Files created on the mounted volume inherit the container's hardcoded numeric UID (such as 1000) on the host filesystem, making artifacts inaccessible on any host lacking a matching UID 1000 user, while Dockerfile COPY --chown cannot dynamically accept host UIDs through ARG.
- **PROOF:** moby/moby#35018: pairing a gosu non-root base image and COPY --chown=1000 with a host-mapped Docker volume forces host machines to have UID 1000 to access generated build files, while dynamic ARG owner parameterization is rejected by docker build. ([source](https://github.com/moby/moby/issues/35018))

### `SRE-099` — systemd_resolved_dhcp_churn (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT rely on systemd-resolved to auto-recover DNS after WAN DHCP lease drops or IP/route flaps without restarting the service.
- **WHEN:** Running systemd-resolved (v242+) with static upstream DNS= servers and empty FallbackDNS= on a host whose WAN interface loses its DHCP lease or changes IPs/routes.
- **WHY:** Following WAN IP/route changes, systemd-resolved logs 'Using degraded feature set (UDP)' and 'Using degraded feature set (TCP)' for configured upstream servers and remains wedged on stale network state, breaking all DNS resolution (observed for 10 hours) until systemctl restart systemd-resolved clears it.
- **PROOF:** systemd/systemd#13432 (Debian testing, systemd 242: WAN DHCP lease loss caused 'Using degraded feature set (UDP)' and '(TCP)' for 1.1.1.1 and 1.0.0.1, wedging DNS for 10 hours until systemctl restart systemd-resolved). ([source](https://github.com/systemd/systemd/issues/13432))

### `SRE-100` — dns_stub_lan_proxying (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER forward LAN DNS traffic into systemd-resolved's 127.0.0.53 stub listener with an empty FallbackDNS= and no daemon health-restart hook.
- **WHEN:** Exposing systemd-resolved's local stub 127.0.0.53:53 to a LAN via a socat forwarder bound only to a LAN device unit while FallbackDNS= is cleared in resolved.conf.
- **WHY:** A single local systemd-resolved degraded-feature-set wedge after a WAN route/DHCP glitch turns into a silent, multi-hour LAN-wide DNS blackout because the proxy service stays alive (bound only to the LAN interface) and keeps forwarding client queries into a dead 127.0.0.53:53 stub with no fallback resolvers.
- **PROOF:** systemd/systemd#13432 (home-dns-proxy.service using socat to forward UDP port 53 to 127.0.0.53:53 with FallbackDNS= empty suffered a 10-hour DNS outage until systemd-resolved was manually restarted). ([source](https://github.com/systemd/systemd/issues/13432))

### `SRE-102` — remote_filesystem_mount_units (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT replace retry-capable mount scripts with bare systemd .mount units for transient-error-prone remote filesystems like Lustre.
- **WHEN:** Migrating custom SysV init mount retry scripts to native systemd .mount units (systemd <= 231) for clustered/remote filesystems such as Lustre that fail sporadically on initial mount attempts.
- **WHY:** Systemd .mount units provide TimeoutSec= to bound blocking mounts rather than a retry loop; when a transient remote filesystem glitch causes the mount command to return an error immediately, systemd marks the unit failed without retrying even though a retry would succeed.
- **PROOF:** systemd/systemd#4468 (Lustre remote filesystem mounts failing immediately on transient errors under systemd <= 231 .mount units where TimeoutSec cannot replace SysV init retry loops). ([source](https://github.com/systemd/systemd/issues/4468))

### `SRE-104` — luks_crypttab_shutdown_unmount (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT upgrade cryptsetup to 2.0.0–2.0.2 alongside systemd 237–238 without validating clean LUKS deactivation during shutdown.
- **WHEN:** Building or deploying systemd 237.0 or 238.0 linked against cryptsetup 2.0.0–2.0.2 on systems with LUKS1 encrypted volumes configured in /etc/crypttab (e.g., luks,timeout=180).
- **WHY:** During system shutdown, systemd-cryptsetup@<name>.service fails with 'Failed to deactivate: Device or resource busy' and exits with code 1 for every mounted /etc/crypttab LUKS device, preventing clean cryptographic teardown of encrypted block devices.
- **PROOF:** systemd/systemd#8472 (Manjaro/Arch with systemd 237.0/238.0 built against cryptsetup 2.0.0–2.0.2 logged 'Failed to deactivate: Device or resource busy' and exit status 1 for every /etc/crypttab LUKS device on shutdown, whereas cryptsetup 1.7.5 succeeded cleanly). ([source](https://github.com/systemd/systemd/issues/8472))

### `SRE-106` — ifupdown_systemd_resolved_interop (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT revert an Ubuntu 18.04+ server from Netplan to /etc/network/interfaces static dns-nameservers while leaving resolvconf pointing at systemd-resolved's 127.0.0.53 stub.
- **WHEN:** Configuring static IPv4 networking via legacy ifupdown (/etc/network/interfaces with dns-nameservers) instead of Netplan on a host where resolvconf points /etc/resolv.conf at 127.0.0.53.
- **WHY:** By bypassing Netplan/systemd-networkd, ifupdown's dns-nameservers entries are not registered as active per-link resolvers in systemd-resolved, so queries hitting the 127.0.0.53 stub fail globally with SERVFAIL and 'No appropriate name servers or networks for name found'.
- **PROOF:** systemd/systemd#10298 (Ubuntu 18.04 server, systemd 237-3ubuntu10.3: replacing Netplan with /etc/network/interfaces dns-nameservers 1.0.0.1 left /etc/resolv.conf on 127.0.0.53, breaking ping, nslookup with SERVFAIL, and systemd-resolve with 'No appropriate name servers or networks for name found'). ([source](https://github.com/systemd/systemd/issues/10298))

### `SRE-107` — systemd_live_reexec_regressions (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT assume an in-place systemd package upgrade without a reboot leaves sleep/suspend behavior intact until the next reboot.
- **WHEN:** Upgrading systemd in place (e.g., 255 to 256 on Linux 6.9.x/6.10-rc6) on a live host without rebooting, where package upgrades re-execute PID 1 immediately.
- **WHY:** Because systemd restarts itself in place on package upgrade without a system reboot, new PID 1 behavior takes effect immediately against running user tasks and can keep runnable processes in TASK_ON_RQ_QUEUED (p->on_rq == TASK_ON_RQ_QUEUED), causing >50% of suspend transitions to abort after the 20s kernel freezer timeout.
- **PROOF:** systemd/systemd#33626 (Arch Linux, kernel 6.9.x/6.10.0-rc6: upgrading systemd 255 -> 256 without rebooting caused 2/4 systemctl suspend attempts to fail after 20.009s with 'Freezing user space processes failed' on task 'jay' stuck in TASK_ON_RQ_QUEUED, while downgrading to 255 succeeded 4/4 times). ([source](https://github.com/systemd/systemd/issues/33626))

### `SRE-108` — coredump_compression_resource_exhaustion (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER configure systemd-coredump to use high-level XZ (xz -9) compression on memory-constrained or crash-looping production hosts.
- **WHEN:** Capturing multi-gigabyte process coredumps (~2 GB) via systemd-coredump on production hosts with bounded RAM or strict crash-recovery SLAs.
- **WHY:** Compressing a ~2.07 GB coredump with xz -9 takes 182.56 seconds (~85x slower than zstd's 2.14s and ~118x slower than lz4's 1.55s) and spikes to 691,460 kB (~691 MB) max RSS (>160x zstd's 4.26 MB RSS), saturating CPU and risking secondary OOM kills during crash storms for only marginal size savings over zstd (33 MB vs 55 MB).
- **PROOF:** systemd/systemd#8097 (Empirical benchmark on 2,066,980 kB coredumps: xz -9 took 182.56s and 691,460 kB max RSS vs zstd default at 2.14s and 4,260 kB max RSS, and lz4 at 1.55s and 7,084 kB max RSS). ([source](https://github.com/systemd/systemd/issues/8097))

### `SRE-109` — coredump_decompression_overhead (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT default to XZ-compressed coredumps when incident responders must decompress multi-gigabyte dumps rapidly inside constrained triage containers.
- **WHEN:** Decompressing multi-gigabyte systemd-coredump artifacts during live incident triage under tight container memory limits or MTTR constraints.
- **WHY:** Decompressing an xz -9 ~2.07 GB coredump takes 5.67 seconds and 67,696 kB max RSS (while gzip takes 8.36s), whereas zstd decompresses in 1.16s using only 3,256 kB RSS (~20x less memory than xz -9 and less than half lz4's 7,012 kB RSS), slowing post-mortem pipelines and inflating triage worker memory footprints.
- **PROOF:** systemd/systemd#8097 (Decompression benchmark on ~2.07 GB coredumps: xz -9 took 5.67s and 67,696 kB max RSS, gzip took 8.36s, lz4 took 1.03s and 7,012 kB RSS, while zstd took 1.16s and 3,256 kB RSS). ([source](https://github.com/systemd/systemd/issues/8097))

### `SRE-110` — uki_secureboot_boot_debugging (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT rely on disabling SecureBoot to pass ad-hoc kernel debug cmdline flags when booting Unified Kernel Images (UKIs) in production.
- **WHEN:** Debugging a failing kernel boot on a UEFI host configured with Type-2 EFI Unified Kernel Images (UKIs) whose signed .cmdline suppresses verbose logs (e.g., quiet rhgb).
- **WHY:** UKIs bind vmlinuz, initrd, and .cmdline under one SecureBoot cryptographic signature, preventing bootloaders from safely accepting arbitrary user-entered cmdline flags like debug; disabling SecureBoot to inject debug flags breaks the trust boundary and leaves OS integrity questionable even after SecureBoot is re-enabled.
- **PROOF:** systemd/systemd#24539 (Type-2 EFI UKI SecureBoot limitation: embedded .cmdline such as 'console=ttyS0 console=tty0 quiet rhgb' cannot be replaced with 'debug' without breaking SecureBoot signature coverage or disabling SecureBoot and compromising OS integrity). ([source](https://github.com/systemd/systemd/issues/24539))

### `SRE-113` — audit_log_classification (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER ingest kernel audit events into systemd-journald or forward them to syslog without explicit provenance-aware filtering controls.
- **WHEN:** When running multi-classification or regulated Linux systems where kernel audit logs carry higher sensitivity than general application logs.
- **WHY:** Because journald is the only component tracking log stream provenance, unconditionally pulling audit records into journald or relaying them to syslog mixes Top Secret audit data with unclassified logs and causes unintended data reclassification.
- **PROOF:** systemd/systemd#959 (Bugzilla #1227379#c25): journald lacked separate opt-in toggles for audit ingestion and syslog forwarding, risking mixing Top Secret audit data with unclassified logs. ([source](https://github.com/systemd/systemd/issues/959))

### `SRE-114` — audit_syslog_forwarding (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT override the audit subsystem's default-off syslog forwarding behavior by having a downstream log daemon unconditionally relay audit events.
- **WHEN:** When aggregating host logs into external SIEM or search pipelines such as Splunk via syslog or systemd-journald.
- **WHY:** The Linux audit subsystem intentionally defaults syslog forwarding to off to prevent unintended log exposure and volume spikes; forcing audit events into syslog by default violates operator security boundaries and leaks sensitive audit data to broad log consumers.
- **PROOF:** systemd/systemd#959: "The audit subsystem leaves sending event to syslog as a configuration option. It defaults to off because that is what the majority of the people wanted." ([source](https://github.com/systemd/systemd/issues/959))

### `SRE-142` — formal_verification_scope (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER treat passing TLA+ or P model-checking of safety and liveness properties as sufficient validation of a distributed system design.
- **WHEN:** When validating distributed protocols, storage nodes, and database architectures prior to production commitment.
- **WHY:** Safety and liveness verification catches data corruption and deadlocks but cannot predict average or tail latency, operational cost scaling across load dimensions, sensitivity to packet loss, or system behavior under overload.
- **PROOF:** Marc Brooker ("Formal Methods Only Solve Half My Problems", HPTS'22 submission drawing on AWS S3, EBS, and database design) detailing how TLA+ and P leave latency, cost scaling, packet loss, and overload unanswered. ([source](https://brooker.co.za/blog/2022/06/02/formal.html))

### `SRE-143` — architecture_design_exploration (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT build and benchmark full working prototypes during early distributed-system design-space exploration.
- **WHEN:** When exploring and comparing candidate distributed-system architectures before locking down the core design.
- **WHY:** Developing and benchmarking full prototypes is slow and expensive, and prototypes inevitably conflate core architectural design decisions with less-critical implementation choices that distort early comparisons.
- **PROOF:** Marc Brooker ("Formal Methods Only Solve Half My Problems") explaining why prototyping and benchmarking are poorly suited to the design exploration stage compared to modeling and simulation. ([source](https://brooker.co.za/blog/2022/06/02/formal.html))

### `SRE-144` — simulation_sensitivity_analysis (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER trust closed-form performance models or Monte Carlo / MCMC simulations without running sensitivity analyses across varying inputs and modeling assumptions.
- **WHEN:** When predicting distributed-system latency, durability, or scalability from analytical equations or stochastic simulations.
- **WHY:** Complex systems force simplifying assumptions in closed-form models that undermine validity, and Monte Carlo or MCMC simulation results shift sharply with modeling assumptions, hiding workloads that perform surprisingly poorly.
- **PROOF:** Marc Brooker ("Formal Methods Only Solve Half My Problems") noting that closed-form assumptions reduce validity on complex systems and simulation outputs are sensitive to modeling assumptions without sensitivity analysis. ([source](https://brooker.co.za/blog/2022/06/02/formal.html))

### `SRE-159` — router_automation_and_recovery (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER deploy reachability-critical BGP or spine router configuration changes remotely without an automated commit-confirm rollback mechanism.
- **WHEN:** When automating policy updates on routers that govern management-plane reachability or site-local prefix announcements.
- **WHY:** A faulty policy withdraws the exact routes engineers need to reach the affected locations, locking out normal revert paths and forcing slow backup access procedures that substantially extend Time-to-Resolve.
- **PROOF:** Tom Strickx and Jeremy Hartman (Cloudflare June 21, 2022 outage postmortem) reporting engineers had difficulty reaching impacted MCPs after prefix withdrawal and prioritizing automated commit-confirm rollback to cut Time-to-Resolve. ([source](https://blog.cloudflare.com/cloudflare-outage-on-june-21-2022/))

### `SRE-160` — incident_response_change_coordination (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT allow multiple engineers to execute uncoordinated reverts concurrently during a multi-location network outage.
- **WHEN:** When rolling back a broken configuration change across multiple spine routers or data centers under active incident pressure.
- **WHY:** Engineers walk over each other's commits and inadvertently revert already-applied reverts, causing outage symptoms to reappear sporadically and delaying full restoration (stretching Cloudflare's revert phase to 44 minutes).
- **PROOF:** Tom Strickx and Jeremy Hartman (Cloudflare June 21, 2022 outage postmortem) documenting that revert completion from 06:58 to 07:42 UTC was delayed as engineers walked over each other's changes and re-triggered the outage. ([source](https://blog.cloudflare.com/cloudflare-outage-on-june-21-2022/))

### `SRE-161` — network_config_change_review (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT rely solely on router dry-runs and visual diff peer reviews to detect semantic regressions in sequentially ordered policy statements.
- **WHEN:** When reviewing infrastructure-standardization changes that appear to make harmless attribute edits such as adding BGP community tags.
- **WHY:** Standardized config changes can silently reorder terms while presenting an innocent-looking diff of community additions, passing dry-run checks and multiple human peer reviews before triggering a widespread routing outage.
- **PROOF:** Tom Strickx and Jeremy Hartman (Cloudflare June 21, 2022 outage postmortem) noting the Change Request included a dry-run and multiple peer reviews yet missed the fatal term reordering in AGGREGATES-OUT. ([source](https://blog.cloudflare.com/cloudflare-outage-on-june-21-2022/))

### `SRE-165` — incident_mitigation_rollout_ordering (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT roll out a validated emergency mitigation uniformly across all locations when error telemetry shows concentrated impact in specific PoPs.
- **WHEN:** When deploying a production hotfix across globally distributed data centers that exhibit uneven error rates.
- **WHY:** Uniform or arbitrary rollout order leaves the highest-volume failing data centers broken longer, whereas canary-verifying first and immediately targeting the highest-error PoPs sharply cuts peak customer errors.
- **PROOF:** John Graham-Cumming (Cloudflare Jan 1, 2017 leap second postmortem) documenting canary verification followed by prioritized rollout to the most impacted data centers first, patching worst-hit machines in 90 minutes. ([source](https://blog.cloudflare.com/how-and-why-the-leap-second-affected-cloudflare-dns/))

### `SRE-172` — incident_cost_quantification (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT ignore seemingly small repeat incidents or omit per-minute responder dollar-cost quantification when presenting reliability waste to leadership.
- **WHEN:** When communicating the business impact of recurring incidents or justifying postmortem remediation budgets to C-suite executives.
- **WHY:** Unquantified small incidents appear harmless and keep recurring like repeated parking tickets, whereas calculating total engineering/responder burn (such as $10,000 per minute) exposes severe financial waste that executives otherwise miss.
- **PROOF:** Usher (co-founder and CEO of Blameless) at USENIX SREcon19 Asia/Pacific ("Getting More out of Postmortems and Making Them Less Painful to Do"), comparing repeat incidents to paying parking tickets and citing $10,000/minute resource costs. ([source](https://www.youtube.com/watch?v=MZEmdZHj2_I))

### `SRE-228` — multi_tenant_blast_radius (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT rely on coarse instance-wide lockouts or sandbox metadata snapshots as your sole containment and rollback plan in multi-tenant SaaS.
- **WHEN:** When containing a security or permission-corruption incident in a multi-tenant platform where unrelated customers share compute pods and sandboxes mirror production migrations.
- **WHY:** Shutting down shared pods to stop data exposure knocks offline thousands of unaffected non-add-on customers for hours, while running the same faulty migration on sandboxes destroys the reference snapshots admins need to reconstruct custom profiles.
- **PROOF:** Salesforce May 17, 2019 Pardot outage: Containment shut down NA (including NA14) and EU instances for ~15 hours—locking out non-Pardot orgs—and left admins manually rebuilding corrupted profiles through May 21 because sandboxes were also hit. ([source](https://www.techtarget.com/news/Salesforce-outage-exposes-Pardot-marketing-automation-data/854305/))

### `SRE-260` — configuration_deployment_blast_radius (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER exempt WAF rules, feature flags, or runtime configuration pushes from staged canary rollouts merely because they are classified as data rather than application code
- **WHEN:** When operating global fast-propagation configuration buses that push updates worldwide in seconds into inline request proxies
- **WHY:** Global config buses propagate CPU-exhausting rules across 100% of edge POPs faster than human rollback and simultaneously knock out internal control planes and issue trackers hosted behind the same edge proxy.
- **PROOF:** Cloudflare Global Outage (July 2, 2019, 13:42-14:09 UTC): a WAF Managed Rules update with a backtracking regex bypassed staged rollouts via Quicksilver, saturating edge CPUs near 100% worldwide for 27 minutes (HTTP 502) while taking down Cloudflare's own control panel and Jira and locking out SREs with timed-out credentials. ([source](https://postmortems.app/postmortem/a0e252d3-10a6-4345-84c3-f271124e2d7b))

### `SRE-269` — control_plane_safety_interlocks (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER allow global backbone capacity-audit commands to execute without an independent blast-radius cap enforced outside the audit tool
- **WHEN:** When executing automated fleet-wide maintenance or capacity-assessment commands across global backbone routers
- **WHY:** If blast-radius safeguards reside solely inside the command-dispatch auditor, a single parser or scope bug in that audit layer lets a routine maintenance assessment sever 100% of global backbone connections in seconds.
- **PROOF:** Facebook (Meta) Oct 4, 2021 outage: a routine command intended to assess global backbone capacity disconnected all links across tens of thousands of miles of fiber because a bug in the command-auditing tool failed to stop it (Meta Engineering, 2021). ([source](https://engineering.fb.com/2021/10/05/networking-traffic/outage-details/))

### `SRE-275` — control_plane_bootstrapping (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER gate emergency global kill-switches or incident dashboards behind the edge proxy or idle-expiring SSO credentials they govern
- **WHEN:** When dogfooding your own edge proxy, zero-trust Access gateway, and credential auto-expiry policies across internal SRE control tools
- **WHY:** During a global edge outage, engineers cannot authenticate to the dashboard, issue tracker, or kill-switch; security timers that revoke credentials for rarely used emergency consoles compound the delay before a global terminate can execute.
- **PROOF:** Cloudflare July 2, 2019 postmortem: Cloudflare's Access gateway, Dashboard, Jira, and build system sat behind its downed edge, and idle credentials had auto-disabled for infrequent panel users, delaying the global WAF terminate until 14:07 UTC. ([source](https://blog.cloudflare.com/details-of-the-cloudflare-outage-on-july-2-2019/))

### `SRE-276` — incident_recovery_ergonomics (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER deploy zero-trust host lockdowns, idle credential revocation, or hardware tamper defenses without break-glass drills under simulated total network loss
- **WHEN:** When layering zero-trust authentication, short-lived idle credentials, and locked hardware consoles over global network infrastructure
- **WHY:** Defenses designed to stop external intruders actively obstruct internal responders during non-malicious control-plane blackouts—locking out unused emergency consoles, breaking SSO paths, and delaying hardware intervention when remote paths are dead.
- **PROOF:** Meta Oct 4, 2021 (~6h outage) and Cloudflare July 2, 2019 (27m outage): Meta engineers were delayed by onsite physical/router hardening, while Cloudflare engineers hit broken Access SSO and auto-disabled idle credentials blocking their global kill-switch. ([source](https://engineering.fb.com/2021/10/05/networking-traffic/outage-details/))

### `SRE-021` — cloud_api_control_plane (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** Do not rely on pressing Ctrl+C in a local CLI/IaC terminal to abort a destructive database deletion once the cloud API request has been dispatched.
- **WHEN:** When executing a destructive cloud CLI or IaC decommission command against a managed database instance.
- **WHY:** Once the HTTP deletion request reaches the cloud provider's control plane, terminating the local client process with Ctrl+C only detaches the terminal while the provider executes the deletion anyway.
- **PROOF:** Speaker on the PGConf.EU 2026 panel "Postgres On-Call Confessions: Worst Practices 101" hit Ctrl+C immediately upon realizing the wrong database was targeted, but reported: "this is definitely too late already. API call was made, database is gone." ([source](https://www.youtube.com/watch?v=ry2g6_aHpzw))

### `SRE-030` — kubeadm_cluster_networking (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT inspect /etc/kubernetes/manifests/kube-apiserver.yaml to determine the pod network CIDR on a kubeadm-initialized cluster.
- **WHEN:** When inspecting a running Kubernetes cluster that was initialized with kubeadm without explicitly passing the --pod-network-cidr flag.
- **WHY:** When --pod-network-cidr is omitted during kubeadm init, the static pod manifest for kube-apiserver does not contain the pod CIDR configuration, causing operators searching static manifests to miss the actual per-node CIDRs which must be queried from node specs via kubectl get nodes -o jsonpath='{.items[*].spec.podCIDR}'.
- **PROOF:** DevOps StackExchange thread "How to get kubernetes pod network CIDR": kubeadm clusters initialized without --pod-network-cidr omit the CIDR from /etc/kubernetes/manifests/kube-apiserver.yaml and kubeadm docs, requiring .items[*].spec.podCIDR lookup on node objects. ([source](https://devops.stackexchange.com/questions/5898/how-to-get-kubernetes-pod-network-cidr))

### `SRE-037` — kubeadm_upgrade_drift (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT regenerate kube-apiserver certificates from a locally edited kubeadm.yaml without uploading the updated config to the cluster ConfigMap.
- **WHEN:** When modifying ClusterConfiguration (such as certSANs) in an extracted kubeadm.yaml and applying it to a live kubeadm control plane.
- **WHY:** Local edits to kubeadm.yaml do not persist to the in-cluster kubeadm-config ConfigMap in kube-system; omitting kubeadm init phase upload-config kubeadm (or kubeadm config upload from-file on Kubernetes < v1.15) causes subsequent kubeadm upgrade runs to lack the custom certSANs and drop them.
- **PROOF:** DevOps StackExchange guide "How can I add an additional IP / hostname to my Kubernetes certificate?": failing to run kubeadm init phase upload-config kubeadm --config kubeadm.yaml after editing certSANs leaves the in-cluster kubeadm-config ConfigMap stale for future kubeadm upgrade runs. ([source](https://devops.stackexchange.com/questions/9483/how-can-i-add-an-additional-ip-hostname-to-my-kubernetes-certificate))

### `SRE-079` — kubelet_pleg_node_flapping (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** NEVER ignore recurring KubeletNotReady events citing PLEG inactivity as transient network noise when worker nodes flap between Ready and NotReady.
- **WHEN:** Observing worker nodes (such as CoreOS 1353.7.0 / kernel 4.9.24 running Kubernetes 1.6.2) repeatedly dropping from Ready to NotReady in kubelet logs.
- **WHY:** Kubelet's Pod Lifecycle Event Generator (PLEG) enforces a hard 3m0s health threshold; once PLEG goes unseen for longer than 3m0s (e.g., 3m7.6s), kubelet transitions the node status to Ready=False (Reason: KubeletNotReady), causing multi-node Ready/NotReady flapping.
- **PROOF:** kubernetes/kubernetes#45419: 2-3 worker nodes in a 3-worker cluster repeatedly flapped to NotReady with "PLEG is not healthy: pleg was last seen active 3m7.629592089s ago; threshold is 3m0s". ([source](https://github.com/kubernetes/kubernetes/issues/45419))

### `SRE-080` — pod_disruption_budget_immutability (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** NEVER attempt to update spec.minAvailable in-place via kubectl apply on an existing policy/v1beta1 PodDisruptionBudget when scaling a StatefulSet.
- **WHEN:** Growing StatefulSet replica counts (e.g., elasticsearch-master on Kubernetes 1.5/1.6) and mutating the matching PodDisruptionBudget manifest in-place.
- **WHY:** The policy/v1beta1 PodDisruptionBudget spec field is immutable in the Kubernetes API server, so re-applying a changed minAvailable (e.g., from 2 to 3) is rejected with "spec: Forbidden: updates to poddisruptionbudget spec are forbidden", halting declarative rollout pipelines.
- **PROOF:** kubernetes/kubernetes#45398: Running "kubectl apply" to change spec.minAvailable from 2 to 3 on PodDisruptionBudget "elasticsearch-master" failed with "Forbidden: updates to poddisruptionbudget spec are forbidden". ([source](https://github.com/kubernetes/kubernetes/issues/45398))

### `SRE-097` — dockerfile_copy_chown_interpolation (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** NEVER pass Dockerfile ARG or ENV variables (such as $owner) into COPY --chown or ADD --chown flags.
- **WHEN:** Building Docker images on Docker 17.09.0-ce (API 1.32) where a Dockerfile attempts to parameterize file ownership via ARG owner and COPY --chown=$owner or ADD --chown=$owner.
- **WHY:** The Dockerfile builder does not interpolate ARG or ENV variables inside the --chown flag and instead performs UID/GID lookup on the literal "$owner" string, immediately failing docker build with a missing-user error.
- **PROOF:** moby/moby#35018 on Docker 17.09.0-ce (API 1.32): ADD --chown=$owner . /tmp/build/platform3 fails with "unable to convert uid/gid chown string to host mapping: can't find uid for user $owner: no such user: $owner". ([source](https://github.com/moby/moby/issues/35018))

### `SRE-186` — container_abi_and_extensions (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** NEVER assume generic linux_arm64 extension binaries are drop-in compatible when an engine requests a toolchain-qualified ABI path like linux_arm64_gcc4.
- **WHEN:** Deploying Python database wheels inside slim Linux ARM64 Docker containers that dynamically download native C++ extensions at runtime.
- **WHY:** The wheel's build toolchain determines the extension platform tag (such as `linux_arm64_gcc4`), which may lack prebuilt artifacts on the extension mirror and reject ABI-incompatible `linux_arm64` binaries even if cached manually.
- **PROOF:** https://github.com/duckdb/duckdb/issues/8035 — Inside `python:3.11-slim` on arm64/aarch64, DuckDB 0.8.1 fails to download `.../v0.8.1/linux_arm64_gcc4/httpfs.duckdb_extension.gz`, and manually placing `linux_arm64` binaries into `~/.duckdb/extensions/v0.8.1/linux_arm64_gcc4/` fails to load. ([source](https://github.com/duckdb/duckdb/issues/8035))

## Tier B — Behavioral, Cognitive & Social Mechanics (3)

### `SRE-140` — capacity_headroom_economics (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:tla_dst_chaos`)
- **DON'T:** NEVER optimize a system solely for the common/happy case or strip excess capacity down to the minimum required for steady-state traffic.
- **WHEN:** When tuning resource utilization, cost efficiency, and capacity margins in large-scale distributed services or operational systems.
- **WHY:** Common-case optimizations shrink the error margin and push the system to operate at a larger multiple of the threshold between stable and vulnerable states, exacerbating feedback loops when even minor load spikes or efficiency drops occur.
- **PROOF:** Marc Brooker ("Metastability and Distributed Systems") citing AWS experience, Jens Rasmussen's "error margin" in "Risk Management in a Dynamic Society", and pandemic supply-side mask shortages. ([source](https://brooker.co.za/blog/2021/05/24/metastable.html))

### `SRE-176` — python_wheel_distribution (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** NEVER publish large ML wheels on a PEP 503 index without appending #<hashname>=<hashvalue> file hashes and exposing PEP 658 metadata
- **WHEN:** Publishing large binary distributions (such as PyTorch CUDA wheels) to custom PEP 503 package indices
- **WHY:** Without PEP 503 URL hashes and PEP 658 metadata sidecars, dependency resolvers like Poetry cannot inspect Requires-Dist or verify artifact hashes remotely and must repeatedly download entire multi-hundred-MB wheels.
- **PROOF:** PyTorch issue #76557 (Pip packaging and publishing improvements in pytorch wheels for better integration with poetry, items 1 and 2) ([source](https://github.com/pytorch/pytorch/issues/76557))

### `SRE-190` — ci_link_checking (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** NEVER let automated link checkers replace live URLs returning HTTP 403 to bots with archive links when browsers still load the page.
- **WHEN:** When configuring automated CI link checkers (such as lychee) against domains with anti-bot protections.
- **WHY:** Domains like medium.com return HTTP 403 to automated crawlers while serving full content to browsers; replacing them with archive links solely to pass CI deprives readers of the live page, whereas only true 404s need replacement.
- **PROOF:** .github/contributing.zh.md (URL section): explicitly distinguishes crawler-blocking 403 responses (such as medium.com, excluded via [tool.lychee] exclude in pyproject.toml) from reader-broken 404s. ([source](https://github.com/kdeldycke/awesome-falsehood/blob/main/.github/contributing.zh.md))
