# Cloud Infrastructure & SRE Outages (`137` distilled walls · `30` Diamond S3)

> CrowdStrike/Fastly/S3 outages, retry storms, blast radius & backpressure  
> Pillar: [Computing, Math & Security](README.md) · [Root](../../README.md)

## Tier S — Hard Laws, Proofs, Filings, Recalls, Exploits & Precedents (54)

### `SRE-015` — multi_tenant_cloud_covert_channels (`DIAMOND-S3` · `SPEC` · `PRIMARY`)
- **DON'T:** Do NOT assume isolating or monitoring the memory subsystem prevents cross-core, cross-VM covert channels in public cloud multi-tenant environments.
- **WHEN:** Isolating co-located virtual machines across separate CPU cores on public cloud infrastructure (demonstrated on AWS) using memory/cache partitioning alone.
- **WHY:** Non-memory microarchitectural timing channels discovered via ISA fuzzing operate independently of shared caches or DRAM, sustaining 1 kbit/s cross-core, cross-VM exfiltration on live cloud instances even under background noise.
- **PROOF:** In 'Osiris: Automated Discovery of Microarchitectural Side Channels' (arXiv:2106.03470v1), the authors demonstrate a stealthy, noise-resistant cross-core, cross-VM covert channel on the AWS cloud that does not rely on the memory subsystem and transmits up to 1 kbit/s. ([source](http://arxiv.org/abs/2106.03470v1))

### `SRE-133` — circuit_breaker_partial_outage (`DIAMOND-S3` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT let client-side circuit breakers block first-attempt requests instead of breaking only retries.
- **WHEN:** Adding circuit breakers to protect a service experiencing partial failures across independent clients.
- **WHY:** Tripping a full circuit breaker drops normal first-attempt traffic, converting a partial outage where most requests could still succeed into a total self-inflicted client-side blackout.
- **PROOF:** Marc Brooker, "Fixing retries with token buckets and circuit breakers", contrasting full circuit breakers that worsen partial outages with retry-only circuit breakers. ([source](https://brooker.co.za/blog/2022/02/28/retries.html))

### `SRE-135` — ephemeral_client_token_bucket (`DIAMOND-S3` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT rely on full-initialized local retry token buckets to throttle retries across thousands of short-lived clients.
- **WHEN:** Splitting aggregate traffic across numerous ephemeral serverless or container workers that each maintain independent token buckets.
- **WHY:** Because each short-lived client starts with a full token bucket and handles too few requests to drain it quickly during an outage, the fleet collectively fails to throttle and converges back to full N-retry load amplification.
- **PROOF:** Marc Brooker, "Fixing retries with token buckets and circuit breakers", showing in 10/100/1000-client simulations that per-client token buckets fail to deplete fast enough at 1000 clients and converge toward N retries. ([source](https://brooker.co.za/blog/2022/02/28/retries.html))

### `SRE-136` — metastable_queue_goodput (`DIAMOND-S3` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER assume a system is healthy based on high server throughput or completed requests after a transient queue spike.
- **WHEN:** Evaluating system health after a brief outage, deployment, or load spike backs up internal request queues past client timeouts.
- **WHY:** When queued latency exceeds client timeouts, clients abandon results before completion while continuing to send new work; the server burns 100% capacity achieving zero useful goodput, locking into a self-sustaining metastable failure even after the trigger vanishes.
- **PROOF:** Marc Brooker, "Metastability and Distributed Systems", citing Bronson et al. ("Metastable Failures in Distributed Systems") on hyperscale outages where throughput stays high while goodput drops to zero indefinitely. ([source](https://brooker.co.za/blog/2021/05/24/metastable.html))

### `SRE-137` — metastable_efficiency_features (`DIAMOND-S3` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT assume bug-free code, valid configs, and healthy hardware prevent hours-long outages from efficiency features in open systems.
- **WHEN:** Operating open distributed systems under uncontrolled load that use retries, caching, slow error paths, or adaptive load balancing.
- **WHY:** Reliability and efficiency mechanisms create hidden positive-feedback loops under transient perturbations, allowing a temporary spike to push the system into a stable bad state that persists for minutes or hours without any hardware fault or software bug.
- **PROOF:** Marc Brooker, "Metastability and Distributed Systems", quoting Bronson et al.'s decade-long hyperscale postmortem finding that retries, caching, slow error paths, and load-balancing algorithms trigger metastable outages. ([source](https://brooker.co.za/blog/2021/05/24/metastable.html))

### `SRE-138` — distributed_systems_retry_storms (`DIAMOND-S3` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER add or increase client/service retries solely because weekly day-to-day error rate metrics drop during normal traffic.
- **WHEN:** When tuning retry policies on distributed RPC or service calls and evaluating changes via aggregate day-to-day error-rate metrics.
- **WHY:** Retries mask transient failures during normal load while amplifying request volume under degradation, converting small outages into sudden, self-sustaining metastable internal retry storms that hold the system down after the initial fault clears.
- **PROOF:** Marc Brooker ("Metastability and Distributed Systems", drawing on AWS experience) explaining how optimizing weekly error-rate metrics with additional retries converts small outages into sudden, metastable internal retry storms. ([source](https://brooker.co.za/blog/2021/05/24/metastable.html))

### `SRE-157` — network_change_rollout_staggering (`DIAMOND-S3` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER exclude high-traffic core architectural tiers (such as Multi-Colo PoP spine topologies) from early canary stages of a staggered network rollout.
- **WHEN:** When deploying network configuration changes across heterogeneous data centers where a small fraction of sites carries disproportionate global traffic.
- **WHY:** Omitting the core topology until the final rollout step prevents early canaries from catching spine-specific regressions; when the change finally hits all spines together, 4% of locations can knock out 50% of global HTTP requests.
- **PROOF:** Tom Strickx and Jeremy Hartman (Cloudflare June 21, 2022 outage postmortem) noting the stagger policy omitted Multi-Colo PoP (MCP) data centers until the final step, impacting 19 sites carrying 50% of global HTTP requests. ([source](https://blog.cloudflare.com/cloudflare-outage-on-june-21-2022/))

### `SRE-180` — dns_caching_and_resolution (`DIAMOND-S3` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER deploy an authoritative DNS zone with a multi-hour SOA MINIMUM field when services resolve newly provisioned or blue-green hostnames.
- **WHEN:** When clients or intermediate caches (like CoreDNS) query a hostname moments before its DNS record finishes provisioning.
- **WHY:** RFC 2308 specifies negative cache duration as the lower of the SOA record's own TTL and its MINIMUM field; a single premature NXDOMAIN or NODATA response is pinned in recursive caches for hours, causing persistent lookup failures long after the record is created.
- **PROOF:** RFC 2308 repurposed the SOA MINIMUM field as the negative caching ceiling (minimum of SOA TTL and SOA MINIMUM), pinning NXDOMAIN/NODATA responses for hours even a minute after the authoritative record is created. ([source](https://safeguard.sh/resources/blog/dns-negative-caching-nxdomain-delay-explained))

### `SRE-183` — dns_caching_and_resolution (`DIAMOND-S3` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT route parallel glibc A and AAAA UDP DNS lookups through iptables/IPVS ClusterIP DNAT without NodeLocal DNSCache or TCP fallback.
- **WHEN:** When glibc-based pods send simultaneous A and AAAA UDP queries over a shared source port to a Kubernetes ClusterIP DNS service.
- **WHY:** Two identical 5-tuple UDP packets hit the kernel Netfilter conntrack DNAT table simultaneously, triggering an insert race condition that silently drops one packet; glibc receives no error and blocks for its hardcoded 5.00-second retransmission timeout before retrying.
- **PROOF:** Linux Netfilter conntrack DNAT race analyses demonstrate parallel glibc A/AAAA UDP queries sharing a source port colliding on table insertion, silently dropping one packet and triggering glibc's 5.00-second timeout (mitigated by NodeLocal DNSCache over TCP). ([source](https://www.codewithkarani.com/blog/kubernetes-dns-timeouts-ndots-conntrack-race))

### `SRE-061` — windows_device_name_dos (`DIAMOND-S3` · `CRAFT` · `PRIMARY`)
- **DON'T:** DO NOT route HTTP or JSP path parameters to Windows file APIs without rejecting reserved MS-DOS device names.
- **WHEN:** Web or application servers running on Windows hosts that map URL segments to filesystem paths.
- **WHY:** Passing reserved device names such as AUX or CON to file handlers blocks worker I/O on character devices, hanging requests and causing denial of service.
- **PROOF:** CWE-67; CVE-2002-0106 and CVE-2002-0200 (HTTP/JSP requests with MS-DOS device names trigger DoS). ([source](https://cwe.mitre.org/data/definitions/67.html))

### `SRE-175` — python_wheel_distribution (`DIAMOND-S3` · `CRAFT` · `PRIMARY`)
- **DON'T:** NEVER serve a PEP 503 Python package index from S3 with s3:ListBucket disabled such that nonexistent files return HTTP 403 instead of 404
- **WHEN:** Hosting private or custom PyPI-compatible wheel repositories on object storage like AWS S3
- **WHY:** Package resolvers such as Poetry expect HTTP 404 when probing nonexistent resources or optional metadata; returning HTTP 403 because s3:ListBucket is omitted causes resolution to fail instead of treating the resource as absent.
- **PROOF:** PyTorch issue #76557 (Pip packaging and publishing improvements in pytorch wheels for better integration with poetry, item 3) ([source](https://github.com/pytorch/pytorch/issues/76557))

### `SRE-005` — database_version_arch_migration (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** Do NOT assume an existing Redis 5.x (x86 `z1d.xlarge`) replica `bgsave` backup pipeline remains reliable after migrating a cluster to Redis 6.0.9 on ARM (`r6gd.xlarge`) without post-migration RDB restore testing.
- **WHEN:** Migrating a Redis cluster simultaneously across major version (`5.x` to `6.0.9`) and hardware architecture (x86 `z1d.xlarge` to ARM `r6gd.xlarge`) while keeping replica-side `bgsave` backups.
- **WHY:** The version and architecture transition coincided with intermittent RDB key-serialization corruption on replicas that did not occur on the prior 5.x x86 fleet, invalidating disaster-recovery backups unless RDB loadability is tested post-migration.
- **PROOF:** In redis/redis#8124, a 17-node AWS cluster (8 masters, 8 replicas, 1 spare) migrated from Redis 5.x on `z1d.xlarge` to Redis 6.0.9 on ARM `r6gd.xlarge` immediately began producing intermittently corrupt replica RDB backups. ([source](https://github.com/redis/redis/issues/8124))

### `SRE-007` — envoy_proxy_extensibility (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** Do not deploy Envoy HTTP Wasm filters (`envoy.filters.http.wasm`) in production assuming stable configuration schemas or documented ABI contracts.
- **WHEN:** When building or deploying custom HTTP filters using Envoy's `wasm_filter` in production (tested up to Envoy v1.31.0).
- **WHY:** Envoy marks the Wasm filter as experimental under active development where configuration structures are explicitly expected to change, breaking extension configurations across upgrades while the target ABI version (`v0.1.0`) is undocumented.
- **PROOF:** GitHub issue envoyproxy/envoy#35420 ("Envoy WASM extensions in the present and its future (Proxy-Wasm)") quotes Envoy v1.31.0 docs warning that the Wasm filter is experimental with changing configuration structures, and notes Envoy appears to use `v0.1.0` without clear documentation. ([source](https://github.com/envoyproxy/envoy/issues/35420))

### `SRE-013` — microvm_sandbox_orchestration (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** Do not optimize OCI image admission, guest filesystems, checkpoint deltas, and VM snapshots as independent, decoupled layers in stateful AI-agent MicroVM stacks.
- **WHEN:** Running high-concurrency stateful AI-agent workloads (e.g., MCTS search or GRPO RL rollouts) that repeatedly create, branch, checkpoint, and restore KVM MicroVMs.
- **WHY:** Because each sandbox environment crosses four representations (OCI layers, guest filesystem, checkpoint delta, VM snapshot), optimizing each boundary independently causes coupled state loss or repeated materialization and serialization across transitions.
- **PROOF:** arXiv:2612.33321v1 ("AgentFS: Rethinking MicroVM Sandbox Filesystems for Stateful AI Agents") shows that unifying these four representations in host userspace cuts state-management overhead by 20x (<3% of wall time) on MCTS coding-agent search and 1.9-13.1x on cluster-scale GRPO RL rollouts. ([source](http://arxiv.org/abs/2612.33321v1))

### `SRE-014` — microvm_sandbox_orchestration (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** Do not materialize layered OCI filesystems per sandbox during high-concurrency MicroVM admission for ephemeral stateful AI agents.
- **WHEN:** Admitting large batches (up to 100,000 sandboxes) of KVM MicroVMs under high concurrency with frequent small post-boot state edits.
- **WHY:** Repeatedly resolving and materializing layered OCI image trees per sandbox creates an admission I/O bottleneck instead of sharing a flattened, single-flight, content-addressed immutable base.
- **PROOF:** arXiv:2612.33321v1 ("AgentFS: Rethinking MicroVM Sandbox Filesystems for Stateful AI Agents") decouples a shared immutable image substrate (via a flattened content-addressed namespace and single-flight layer store) from a flat per-sandbox version DAG, improving 100,000-sandbox admission throughput by 1.59-1,380x. ([source](http://arxiv.org/abs/2612.33321v1))

### `SRE-020` — virtiofs_fuse_virtualization (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** Do not execute live hot-switch MicroVM rollback over standard virtiofs without split FUSE generation semantics, selective read-only handle preservation, and immutable-base caching.
- **WHEN:** Performing live in-place rollback and space reclamation on unmodified KVM MicroVM guests connected via standard virtiofs.
- **WHY:** Without split FUSE generation semantics and selective read-only handle preservation, switching filesystem state underneath a live guest invalidates or corrupts active handles and stalls reclamation unless custom guest kernel modules are installed.
- **PROOF:** arXiv:2612.33321v1 ("AgentFS: Rethinking MicroVM Sandbox Filesystems for Stateful AI Agents") uses split FUSE generation semantics, selective read-only handle preservation, and immutable-base caching over standard virtiofs (with zero guest kernel modules) to achieve 14.8-300x faster durable rollback and stall-free reclamation. ([source](http://arxiv.org/abs/2612.33321v1))

### `SRE-033` — helm_chart_packaging (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT declare multiple dependencies on the same reusable base Helm chart in an umbrella Chart.yaml without setting a distinct alias for each.
- **WHEN:** When sharing a single base microservice or UI Helm chart across multiple services inside one parent application Chart.yaml.
- **WHY:** Without a unique alias field per dependency entry in Chart.yaml, Helm cannot instantiate and parameterize the same base subchart multiple times for separate microservices (e.g., my-microservice-1 and my-microservice-2) within one parent chart's values.yaml.
- **PROOF:** DevOps StackExchange thread "Use one Helm chart for ALL microservices?": reusing a shared base-microservice or base-ui subchart multiple times in an umbrella Chart.yaml requires setting a unique alias on each dependency entry. ([source](https://devops.stackexchange.com/questions/13379/use-one-helm-chart-for-all-microservices))

### `SRE-042` — linux_cfs_quota_bug (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER enforce Kubernetes CFS CPU quotas on Linux kernels missing commit torvalds/linux 512ac99 without removing CPU limits or disabling kubelet CFS quotas.
- **WHEN:** Running Kubernetes pods with CPU limits on Linux kernels affected by the CFS quota throttling bug tracked in Kubernetes #67577.
- **WHY:** An unpatched Linux kernel bug in CFS quotas causes unnecessary CPU throttling even under low CPU utilization, triggering CPUThrottlingHigh until you upgrade to a kernel with torvalds/linux 512ac99, remove container CPU limits, or set kubelet --cpu-cfs-quota=false.
- **PROOF:** Kubernetes issues #67577 and #70585 and Linux kernel fix torvalds/linux 512ac99 cited in DevOps.SE #6494. ([source](https://devops.stackexchange.com/questions/6494/prometheus-alert-cputhrottlinghigh-raised-but-monitoring-does-not-show-it))

### `SRE-046` — speculative_isolation_boundaries (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT co-locate untrusted multi-tenant workloads on processors lacking control-data speculative barriers.
- **WHEN:** When running shared compute nodes where local unprivileged tenants share CPU hardware with privileged contexts.
- **WHY:** Speculative execution forwards restricted data into the data cache before security checks resolve, leaking privileged memory across address spaces.
- **PROOF:** CWE-1264; CVE-2017-5754 (speculative execution and indirect branch prediction leak unauthorized data via data-cache side channels). ([source](https://cwe.mitre.org/data/definitions/1264.html))

### `SRE-047` — shared_cpu_cache_isolation (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER rely solely on architectural privilege rings or enclaves without L1D and transient-execution mitigations.
- **WHEN:** When hosting untrusted code alongside sensitive kernel memory or SGX enclaves on shared CPU cores.
- **WHY:** CPU faults and TSX aborts allow transient instructions to read restricted lines in shared L1D caches and exfiltrate them over covert timing channels.
- **PROOF:** CWE-1421; CVE-2017-5715, CVE-2018-3615 (L1D enclave data exposure), and CVE-2019-1135 (TSX Asynchronous Abort transient data leakage). ([source](https://cwe.mitre.org/data/definitions/1421.html))

### `SRE-049` — server_side_logout_revocation (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT treat client-side cookie or browser token deletion as sufficient to terminate an authenticated session.
- **WHEN:** When implementing logout or session-termination endpoints for stateless or stateful web applications.
- **WHY:** Clearing tokens only in the browser leaves the underlying server session or bearer token active, allowing any copied token to retain full access.
- **PROOF:** CWE-1465; CVE-2026-105690 and CVE-2019-12421 (logout cleared browser client-side state while failing to revoke the session on the server). ([source](https://cwe.mitre.org/data/definitions/1465.html))

### `SRE-050` — dns_resolution_cache_ttl (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER cache DNS hostname-to-IP lookups indefinitely without honoring TTL expiration or refresh intervals.
- **WHEN:** When long-lived services or search engines resolve upstream dependencies, webhooks, or cloud endpoints.
- **WHY:** Pinning DNS results forever prevents the client from tracking backend IP failovers or load-balancer rotations, causing persistent traffic blackholing.
- **PROOF:** CWE-1473; [REF-1581] (RESTful search engine caches DNS hostname lookups forever, failing to detect when hostnames resolve to new IP addresses). ([source](https://cwe.mitre.org/data/definitions/1473.html))

### `SRE-053` — pre_auth_resource_allocation (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT allocate disk directories, heavy state, or expensive I/O before completing caller authentication.
- **WHEN:** When designing request handlers or network tools that provision filesystem or compute resources.
- **WHY:** Executing costly operations prior to auth lets unauthenticated callers exhaust storage, inodes, or IOPS before access control rejects them.
- **PROOF:** CWE-408; CVE-2004-2458 (tool creates filesystem directories for callers prior to authenticating the user). ([source](https://cwe.mitre.org/data/definitions/408.html))

### `SRE-057` — sensitive_response_cache_headers (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER serve authenticated or sensitive HTTP payloads without explicit Cache-Control no-cache/no-store directives.
- **WHEN:** When returning user data, tokens, or auth responses through CDNs, reverse proxies, or shared caches.
- **WHY:** Omitting restrictive Cache-Control headers allows intermediate caches outside the user's trust boundary to store and serve private data to others.
- **PROOF:** CWE-524; CVE-2024-30127 (product omits no-cache in HTTP Cache-Control header, exposing sensitive cached responses). ([source](https://cwe.mitre.org/data/definitions/524.html))

### `SRE-065` — malformed_header_log_amplification (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT log unbounded raw header payloads synchronously when HTTP parsers reject malformed incoming requests.
- **WHEN:** Edge proxies and web servers processing untrusted HTTP traffic with verbose parser error logging.
- **WHY:** Repeated malformed requests trigger high-volume log writes that fill disk partitions, stall log rotation, and bury genuine incident signals.
- **PROOF:** CWE-779; CVE-2007-0421 (server writes excessive data to logs upon receiving malformed headers). ([source](https://cwe.mitre.org/data/definitions/779.html))

### `SRE-122` — socket_timeout_implementation (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT rely on Linux SO_RCVTIMEO or socket options that exclude DNS lookups and TLS handshakes as an end-to-end client timeout.
- **WHEN:** Implementing custom HTTP or RPC client timeouts in languages like Java that expose raw OS socket controls directly.
- **WHY:** SO_RCVTIMEO only bounds socket receive waits and omits DNS resolution, TCP setup, and TLS handshakes, allowing calls to hang well past the intended budget or fail unpredictably whenever new connections are opened.
- **PROOF:** Marc Brooker, "Timeouts, retries, and backoff with jitter" (AWS Builders' Library), warning against Linux SO_RCVTIMEO exposure in Java compared to Go's end-to-end timeout mechanisms. ([source](https://aws.amazon.com/builders-library/timeouts-retries-and-backoff-with-jitter/))

### `SRE-123` — deployment_connection_warmup (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT serve live traffic behind tight (~20 ms) RPC timeouts without pre-establishing secure downstream connections at process startup.
- **WHEN:** Deploying new application instances into service with aggressive low-millisecond downstream call timeouts.
- **WHY:** If the client timeout timer covers connection setup, establishing a new secure TLS connection on the first requests to a fresh backend exceeds 20 ms, causing immediate post-deployment timeouts and spurious retries until connections are pooled.
- **PROOF:** Marc Brooker, "Timeouts, retries, and backoff with jitter" (AWS Builders' Library), recounting an Amazon production system hitting ~20 ms deployment timeouts cured by pre-establishing connections before taking traffic. ([source](https://aws.amazon.com/builders-library/timeouts-retries-and-backoff-with-jitter/))

### `SRE-126` — multilayer_retry_storms (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT enable independent retries at multiple layers of a distributed call stack; retry at only a single layer.
- **WHEN:** Designing multi-tier service-oriented architectures (e.g., 5 services deep) ending in a shared database or leaf dependency.
- **WHY:** Retries multiply geometrically across layers—three retries per layer across a five-deep stack amplify failing database load by 3^5 = 243x, creating a self-inflicted retry storm that prevents the database from ever recovering.
- **PROOF:** Marc Brooker, "Timeouts, retries, and backoff with jitter" (AWS Builders' Library), calculating 243x database load amplification in a 5-layer stack with 3 retries per layer. ([source](https://aws.amazon.com/builders-library/timeouts-retries-and-backoff-with-jitter/))

### `SRE-134` — serverless_retry_circuit_breaker (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT use per-client retry circuit breakers in architectures with hundreds or thousands of short-lived, low-volume clients.
- **WHEN:** Running serverless functions or ephemeral containers that each send small request volumes to a shared backend.
- **WHY:** With few requests per client, local failure-rate estimates have high variance, causing retry circuit breakers to trip prematurely at roughly half the configured failure threshold and collapse availability down to zero-retry levels.
- **PROOF:** Marc Brooker, "Fixing retries with token buckets and circuit breakers", demonstrating via 10/100/1000-client simulations that retry circuit breakers trip early around half the expected rate as client count scales. ([source](https://brooker.co.za/blog/2022/02/28/retries.html))

### `SRE-146` — error_handling_verification (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER leave non-fatal error-handling paths, exception catches, or error-path TODOs untested by statement coverage and static analysis.
- **WHEN:** When building, testing, and reviewing distributed data-intensive systems where an error handler runs after an initial fault.
- **WHY:** Buggy error handlers turn single faults into sequential cascading failures; Ding Yuan et al. found 92% of critical cluster outages or corruptions stemmed from mishandled errors (25% ignored, 8% wrong exception, 2% incomplete TODOs, and 23% trivially catchable via statement coverage).
- **PROOF:** Dan Luu ("Reading postmortems") citing Google/Microsoft postmortems and Ding Yuan et al. ("Simple Testing Can Prevent Most Critical Failures") analyzing 48 critical bugs across Cassandra, HBase, HDFS, MapReduce, and Redis. ([source](https://danluu.com/postmortem-lessons/))

### `SRE-147` — distributed_fault_reproduction (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT skip small-cluster fault-injection testing (such as 3-node Jepsen runs) on the assumption that production bugs only manifest at full cluster scale.
- **WHEN:** When designing fault-injection and integration test suites for distributed storage, consensus, or cluster-computing systems.
- **WHY:** Deferring distributed failure testing to large-scale environments leaves catastrophic data-corruption and cluster-down bugs unexposed, even though 98% of critical failures can already be reproduced deterministically on a 3-node cluster.
- **PROOF:** Dan Luu ("Reading postmortems") highlighting "the unreasonable effectiveness of Jepsen" backed by Ding Yuan et al.'s finding that 98% of critical distributed failures reproduce in a 3-node cluster. ([source](https://danluu.com/postmortem-lessons/))

### `SRE-149` — hardware_silent_corruption (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER rely on non-ECC DRAM, advertised hardware reliability specs, or link-layer Ethernet checksums alone to prevent silent data corruption at scale.
- **WHEN:** When architecting large-scale storage, compute, or high-volume networking fleets that depend on end-to-end data integrity.
- **WHY:** Real-world DRAM error rates exceed vendor specifications by over an order of magnitude, and Ethernet checksums pass malformed packets as valid, causing silent data corruption to accumulate across fleets when end-to-end application/ECC checks are omitted.
- **PROOF:** Dan Luu ("Reading postmortems") citing Schroeder, Pinheiro, & Weber's DRAM study (>10x worse than advertised), Google's pre-ECC RAM corruption issues, and Dan Luu's own observation of malformed packets passing Ethernet checksums. ([source](https://danluu.com/postmortem-lessons/))

### `SRE-150` — failover_load_testing (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT assume periodic routine failover tests prove backup power or failover systems will hold when subjected to real production load.
- **WHEN:** When validating datacenter backup generators, disaster-recovery power paths, or secondary failover capacity in cloud regions.
- **WHY:** Routine unloaded or synthetic failover drills miss failure modes that only emerge under real-world emergency load, causing the backup power or failover path itself to collapse when primary power is actually lost.
- **PROOF:** Dan Luu ("Reading postmortems") citing the AWS US-East outage postmortem where backup generators failed to properly supply power under storm load despite regular failover testing. ([source](https://danluu.com/postmortem-lessons/))

### `SRE-154` — cpu_speculative_execution_mitigation (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT assume a CPU microcode update alone is sufficient to mitigate speculative-execution processor vulnerabilities like Meltdown and Spectre.
- **WHEN:** When patching and remediating production Linux hosts and hardware against speculative-execution vulnerabilities such as Meltdown and Spectre.
- **WHY:** Speculative-execution vulnerabilities stem from low-level processor architecture details that cannot be fully closed by a simple CPU microcode update alone; shipping only microcode leaves workloads exposed because both hardware and every layer of the software stack had to be modified to achieve mitigation.
- **PROOF:** Brendan Gregg at Percona Live 2018 ('#Linux Performance 2018', part 1): calls Meltdown and Spectre the worst issue of his career and notes that Intel could not simply release a microcode update to fix everything, forcing changes across every piece of software and hardware to mitigate them. ([source](https://www.youtube.com/watch?v=3jhl0v8MuDg))

### `SRE-156` — bgp_routing_policy_configuration (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER insert or reorder BGP prefix advertisement terms after a catch-all explicit reject term (such as REJECT-THE-REST) in sequentially evaluated policy statements.
- **WHEN:** When modifying BGP policy-statement configurations to attach communities to site-local prefixes on spine or edge routers.
- **WHY:** Because BGP policy terms evaluate sequentially top-to-bottom, any advertisement term placed after an explicit reject term is unreachable, immediately withdrawing critical site-local prefixes and severing both customer origin connectivity and engineer access.
- **PROOF:** Tom Strickx and Jeremy Hartman (Cloudflare June 21, 2022 outage postmortem) showing AGGREGATES-OUT terms 4-ADV-SITE-LOCALS and 6-ADV-SITE-LOCALS placed after REJECT-THE-REST withdrew site-local prefixes across 19 data centers. ([source](https://blog.cloudflare.com/cloudflare-outage-on-june-21-2022/))

### `SRE-158` — clos_network_internal_load_balancing (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT assume internal PoP load balancers will maintain cluster-proportional traffic distribution if BGP site-local prefix advertisements are withdrawn.
- **WHEN:** When operating Multi-Colo PoP Clos networks with unequally sized compute clusters behind BGP-dependent internal load balancers.
- **WHY:** Withdrawing site-local prefixes prevents the internal load balancer (e.g., Multimog) from forwarding requests between servers inside the PoP, forcing small compute clusters to absorb the same request volume as the largest clusters and overload.
- **PROOF:** Tom Strickx and Jeremy Hartman (Cloudflare June 21, 2022 outage postmortem) explaining how site-local prefix withdrawal disabled Multimog inter-server forwarding in MCPs and overloaded smaller compute clusters. ([source](https://blog.cloudflare.com/cloudflare-outage-on-june-21-2022/))

### `SRE-162` — clock_monotonicity_and_leap_seconds (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER subtract two calls to a non-monotonic wall-clock API (such as Go's pre-monotonic time.Now()) to measure request RTT or elapsed intervals.
- **WHEN:** When timing fast sub-second operations such as internal recursive DNS lookups across leap seconds or backward NTP adjustments.
- **WHY:** If the wall clock rewinds by 1 second during a leap second while an upstream resolver answers in milliseconds, end minus start produces a negative duration, breaking any code that assumes elapsed time is at worst zero.
- **PROOF:** John Graham-Cumming (Cloudflare Jan 1, 2017 leap second postmortem) showing RRDNS computed negative rtt values from Go's time.Now() during the New Year's Day leap second. ([source](https://blog.cloudflare.com/how-and-why-the-leap-second-affected-cloudflare-dns/))

### `SRE-163` — weighted_upstream_selection_panics (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER pass unvalidated or smoothed latency metrics into selection functions that panic on negative inputs (such as Go's rand.Int63n()).
- **WHEN:** When performing weighted upstream server selection using rolling or smoothed RTT measurements in production request paths.
- **WHY:** Although smoothing absorbs a single negative sample, several consecutive negative timestamps during a clock rewind pull the smoothed value below zero, causing rand.Int63n() to panic and fail CNAME DNS resolutions before contacting upstreams.
- **PROOF:** John Graham-Cumming (Cloudflare Jan 1, 2017 leap second postmortem) detailing how smoothed negative RTTs in RRDNS were passed to Go's rand.Int63n(), causing panics across 102 data centers. ([source](https://blog.cloudflare.com/how-and-why-the-leap-second-affected-cloudflare-dns/))

### `SRE-164` — non_monotonic_clock_defensive_guards (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT record or retain negative timestamp deltas in performance-tracking state when forced to measure intervals with a non-monotonic clock.
- **WHEN:** When maintaining rolling server latency or health statistics in runtimes without a guaranteed monotonic clock source.
- **WHY:** Once a negative interval poisons smoothed state, the corrupted negative value persists across subsequent requests until the clock finishes rewinding or processes are restarted, continuously triggering selection errors.
- **PROOF:** John Graham-Cumming (Cloudflare Jan 1, 2017 leap second postmortem) explaining the patch where RRDNS checks for negative deltas and forgets current upstream performance until the clock stops rewinding. ([source](https://blog.cloudflare.com/how-and-why-the-leap-second-affected-cloudflare-dns/))

### `SRE-177` — kubernetes_cpu_scheduling (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER set tight Kubernetes CPU limits on latency-sensitive multi-threaded services assuming <20% average CPU utilization prevents throttling.
- **WHEN:** When a multi-threaded runtime (Go, JVM, Node.js workers) runs inside a container with a Kubernetes CPU limit enforced by Linux CFS.
- **WHY:** Kubernetes configures cpu.cfs_period_us to 100ms and grants an aggregate quota across all cores; 8 parallel threads handling a burst exhaust the full 200ms budget in 10-15ms and the kernel parks every thread for the remaining 85-90ms of the window, spiking tail latency while average CPU looks idle.
- **PROOF:** Linux CFS quota analysis shows 8 parallel threads burning a 2-core 200ms quota in 10-15ms inside the default 100,000us cpu.cfs_period_us window, causing severe p99/p99.9 tail latency spikes even at 15-30% 1-minute average CPU. ([source](https://autonomops.ai/blog/kubernetes-cpu-throttling/))

### `SRE-178` — kubernetes_cpu_scheduling (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT enforce Kubernetes CPU limits on unpatched Linux kernels suffering CFS bursty-task-migration accounting bugs for latency-critical pods.
- **WHEN:** When deploying Kubernetes workloads with CPU limits on nodes running older Linux kernels with CFS quota accounting defects.
- **WHY:** Upstream CFS bandwidth accounting errors on bursty task migration prematurely deplete container quota and throttle runnable threads even below their configured allocation, causing random multi-hundred-millisecond freezes, liveness probe failures, and dropped TCP connections.
- **PROOF:** Omio's GKE production postmortem documented random application stalls, dropped health checks, and broken TCP connections traced to Linux kernel CFS bursty task migration tracking errors, prompting removal of CPU limits. ([source](https://engineering.omio.com/cpu-limits-and-aggressive-throttling-in-kubernetes-c5b20bd8a718))

### `SRE-184` — retry_fanout_amplification (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT layer proxy/load-balancer retries on top of services that perform concurrent downstream fan-out per request without global concurrency budgets
- **WHEN:** Operating Envoy/load-balancer automatic retries in front of services that fan out parallel cache or DB queries per request
- **WHY:** Each proxy retry multiplies total downstream fan-out and cache-fill traffic onto already CPU-starved workers and shared Redis pools, turning marginal latency degradation into catastrophic cache OOM and connection exhaustion.
- **PROOF:** PostHog Feature Flags Outages (2025-10-21): under CPU pressure, Envoy LB retries spawned new concurrent requests, each issuing multiple concurrent Redis reads and Postgres->Redis cache transfers, exhausting Redis memory and connections (38% error rate). ([source](https://github.com/PostHog/post-mortems/blob/main/2025-10-21-feature-flags-recurring-outages.md))

### `SRE-187` — redis_startup_readiness (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER treat TCP port connectivity on Redis startup as proof that the server is ready to execute commands.
- **WHEN:** Configuring microservice startup ordering, Kubernetes TCP readiness probes, or client pools against persisted Redis instances.
- **WHY:** Redis opens its listening TCP socket before finishing loading persisted datasets into memory. Clients and health checks that treat an open TCP port as service readiness immediately fail with 'LOADING Redis is loading the dataset in memory' exceptions until initialization completes.
- **PROOF:** Redis issue #4624 (https://github.com/redis/redis/issues/4624, referencing Spring Jira DATAREDIS-757): reports client crashes with 'LOADING Redis is loading the dataset in memory' because Redis opens its TCP port before dataset loading finishes. ([source](https://github.com/redis/redis/issues/4624))

### `SRE-189` — distributed_clocks (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER assume bounded-uncertainty global clock services like Spanner's TrueTime can be replicated with commodity NTP or unmanaged GPS hardware.
- **WHEN:** When architecting globally distributed transactions or linearizable storage relying on tightly bounded physical clock drift.
- **WHY:** Even Google's TrueTime required sixteen dedicated senior SREs and extraordinary operational escalations—including contacting the US Air Force about malfunctioning satellites—to maintain clock uncertainty bounds.
- **PROOF:** readme.zh.md (日期和时间 section): cites 'TrueTime 并不容易复制' noting Google's Spanner clock service required 16 senior SREs whose measures even included calling the US Air Force to tell them their satellites were malfunctioning. ([source](https://github.com/kdeldycke/awesome-falsehood/blob/main/readme.zh.md))

### `SRE-004` — container_cluster_networking (`SCAR-S2` · `CRAFT` · `PRIMARY`)
- **DON'T:** Do NOT deploy Redis Cluster across multiple hosts inside Docker containers using default node self-advertisement without `announce-ip` and `announce-port` (or externally routable address overrides).
- **WHEN:** Running a multi-host Redis Cluster where nodes execute inside Docker containers behind internal container network interfaces.
- **WHY:** Without explicit `announce-ip` and `announce-port` configuration (analogous to Redis Sentinel), each containerized Redis node advertises its internal Docker IP/port over the cluster bus, which is unroutable from peers on separate hosts and prevents cluster communication.
- **PROOF:** Production Docker cluster issue redis/redis#2527 ("Redis cluster should support announce-ip & announce-port") documents Dockerized Redis nodes advertising their internal Docker addresses, which are unreachable from cluster nodes on other hosts. ([source](https://github.com/redis/redis/issues/2527))

### `SRE-009` — kubernetes_api_auth_and_service_discovery (`SCAR-S2` · `CRAFT` · `PRIMARY`)
- **DON'T:** Do NOT deploy Kubernetes-native service discovery (such as Hazelcast `HazelcastDiscoveryController`) without granting the workload API permission to read `/api/v1/namespaces/<namespace>/endpoints/<service>` on the Kubernetes API server.
- **WHEN:** Running and scaling in-cluster Hazelcast pods that query `https://kubernetes.default.svc.cluster.local/api/v1/namespaces/default/endpoints/hazelcast` to discover cluster peers.
- **WHY:** When the Kubernetes API server rejects the Endpoints query with HTTP 403 Forbidden, `HazelcastDiscoveryController` cannot fetch peer pod endpoints, preventing cluster formation and stalling scaling below the target member count (`Members [2]`).
- **PROOF:** Kubernetes CI failure `kubernetes/kubernetes#43193` (`ci-kubernetes-e2e-gce-examples/4198`, `test/e2e/examples.go:571`; also reproduced in `#43195`) logs `HazelcastDiscoveryController` receiving `java.io.IOException: Server returned HTTP response code: 403` for `https://kubernetes.default.svc.cluster.local/api/v1/namespaces/default/endpoints/hazelcast`, causing `Failed to find "Members [2]"`. ([source](https://github.com/kubernetes/kubernetes/issues/43193))

### `SRE-010` — kubernetes_e2e_test_packaging (`SCAR-S2` · `CRAFT` · `PRIMARY`)
- **DON'T:** Do NOT invoke `kubectl create -f` with unbundled relative repository manifest paths (such as `test/e2e/testing-manifests/...`) from standalone e2e or soak test binaries.
- **WHEN:** Executing Kubernetes e2e suites (`SchedulerPredicates`) in a Jenkins soak or packaged runner environment whose working directory does not contain the source tree's `test/e2e/testing-manifests` directory.
- **WHY:** Passing a relative path directly to `kubectl create -f` resolves the YAML file against the runner's current working directory; when the manifest tree is absent from the soak workspace, `kubectl` immediately exits with status 1 (`does not exist`), breaking the test independently of cluster scheduling behavior.
- **PROOF:** Kubernetes GKE soak failure `kubernetes/kubernetes#30175` (`kubernetes-soak-continuous-e2e-gke/8059`) shows `test/e2e/scheduler_predicates.go:724` failing `kubectl create -f test/e2e/testing-manifests/node-selection/pod-with-node-affinity.yaml` with `stderr: the path "test/e2e/testing-manifests/node-selection/pod-with-node-affinity.yaml" does not exist` and `exit status 1`. ([source](https://github.com/kubernetes/kubernetes/issues/30175))

### `SRE-031` — kubectl_cli_operations (`SCAR-S2` · `CRAFT` · `PRIMARY`)
- **DON'T:** NEVER pass the -r recursive flag to kubectl cp or neglect trailing slashes when copying directories into a Kubernetes pod.
- **WHEN:** When transferring a whole local directory recursively into a running Kubernetes container using kubectl cp.
- **WHY:** kubectl cp copies directories recursively by default and does not implement a -r flag, so passing -r immediately aborts with "error: unknown shorthand flag: 'r' in -r"; furthermore, kubectl cp is sensitive to trailing slashes on target paths, altering the resulting directory layout inside the container.
- **PROOF:** DevOps StackExchange report "How to copy files recursively to a Kubernetes pod?": running kubectl cp -r fails with "error: unknown shorthand flag: 'r' in -r", whereas omitting -r and specifying a trailing slash on the destination directory copies recursively. ([source](https://devops.stackexchange.com/questions/3127/how-to-copy-files-recursively-to-a-kubernetes-pod))

### `SRE-032` — kubectl_cli_operations (`SCAR-S2` · `CRAFT` · `PRIMARY`)
- **DON'T:** NEVER pass unexpanded shell wildcards like * in the remote pod path argument to kubectl cp when extracting multiple files.
- **WHEN:** When copying multiple pattern-matched files (such as /path/out*) from a Kubernetes pod to a local workstation with kubectl cp.
- **WHY:** kubectl cp delegates remote file archival to tar inside the container without invoking a shell to expand globs, so tar treats the literal asterisk as part of a filename and aborts with "tar: /path/out*: Cannot stat: No such file or directory"; operators must copy the enclosing directory via /. instead.
- **PROOF:** DevOps StackExchange issue "Copy multiple files using * wildcard from kubernetes container": kubectl cp pod:/path/out* . fails with "tar: /path/out*: Cannot stat: No such file or directory" and requires copying the directory with /[POD_DIRECTORY]/. instead. ([source](https://devops.stackexchange.com/questions/6669/copy-multiple-files-using-wildcard-from-kubernetes-container))

### `SRE-034` — kubernetes_rbac_inventory (`SCAR-S2` · `CRAFT` · `PRIMARY`)
- **DON'T:** NEVER rely on kubectl get --all-namespaces all to enumerate Kubernetes ServiceAccounts during cluster inspection or auditing.
- **WHEN:** When listing all resources across a Kubernetes cluster or namespace using the kubectl get all shorthand.
- **WHY:** Kubernetes's "all" resource category excludes ServiceAccount objects, so kubectl get --all-namespaces all silently omits every service account and creates a false inventory unless serviceAccounts is queried explicitly via kubectl get serviceAccounts.
- **PROOF:** DevOps StackExchange question "Kubernetes - How to show all service accounts": running kubectl get --all-namespaces all fails to return any service accounts, requiring an explicit kubectl get serviceAccounts query. ([source](https://devops.stackexchange.com/questions/9025/kubernetes-how-to-show-all-service-accounts))

### `SRE-036` — kubeadm_tls_pki (`SCAR-S2` · `CRAFT` · `PRIMARY`)
- **DON'T:** NEVER run kubeadm init phase certs apiserver to add certSANs without first moving or removing the existing apiserver.crt and apiserver.key files.
- **WHEN:** When adding an external IP address or hostname to certSANs in kubeadm.yaml and regenerating API server TLS certificates on an existing cluster.
- **WHY:** kubeadm refuses to overwrite existing PKI files in /etc/kubernetes/pki/; if apiserver.crt and apiserver.key remain in place, kubeadm init phase certs apiserver silently keeps the old certificates lacking the new SANs, and the running kube-apiserver container must also be killed to reload the new cert.
- **PROOF:** DevOps StackExchange guide "How can I add an additional IP / hostname to my Kubernetes certificate?": kubeadm will not recreate apiserver certificates unless /etc/kubernetes/pki/apiserver.{crt,key} are moved aside first and the kube-apiserver container is killed so kubelet restarts it. ([source](https://devops.stackexchange.com/questions/9483/how-can-i-add-an-additional-ip-hostname-to-my-kubernetes-certificate))

### `SRE-038` — k3s_node_lifecycle (`SCAR-S2` · `CRAFT` · `PRIMARY`)
- **DON'T:** NEVER rely on stopping the k3s.service systemd unit alone when trying to shut down a local k3s cluster and its workloads.
- **WHEN:** When shutting down a k3s installation on a Linux machine where pods and cluster networks should not stay running.
- **WHY:** Stopping /etc/systemd/system/k3s.service only terminates the k3s control-plane server process while leaving existing Kubernetes pods, containers, and virtual network resources alive; tearing down workloads and networks requires executing /usr/local/bin/k3s-killall.sh.
- **PROOF:** DevOps StackExchange answer "Properly shutdown k3s on local machine": systemd k3s.service stops only the server while pods and networks remain active unless /usr/local/bin/k3s-killall.sh is executed. ([source](https://devops.stackexchange.com/questions/12398/properly-shutdown-k3s-on-local-machine))

### `SRE-039` — containerd_node_debugging (`SCAR-S2` · `CRAFT` · `PRIMARY`)
- **DON'T:** NEVER assume a Kubernetes node has zero running containers because sudo ctr container ls returns an empty list.
- **WHEN:** When debugging or inspecting running containers directly on a Kubernetes node whose container runtime was switched from Docker to containerd.
- **WHY:** Unlike Docker's flat container listing, containerd isolates containers by namespace and places all Kubernetes workloads under the k8s.io namespace; running ctr container ls without -n k8s.io queries the empty default namespace and falsely reports no containers.
- **PROOF:** DevOps StackExchange report "how to check running containers with containerd": on a containerd k8s node with active pods, sudo ctr container ls returns nothing until scoped with ctr -n k8s.io containers list (or microk8s ctr ns ls on MicroK8s). ([source](https://devops.stackexchange.com/questions/16784/how-to-check-running-containers-with-containerd))

### `SRE-068` — memory_sizing_operator_precedence (`SCAR-S2` · `CRAFT` · `PRIMARY`)
- **DON'T:** NEVER write unparenthesized ternary or mixed-precedence expressions inside buffer size and bounds calculations.
- **WHEN:** Systems services, runtimes, or native agents computing allocation sizes in C-like expressions.
- **WHY:** Unexpected operator precedence miscomputes required buffer lengths, producing undersized allocations that trigger memory corruption and service crashes.
- **PROOF:** CWE-783; CVE-2026-7270 and CVE-2008-0599 (unparenthesized precedence errors miscalculate buffer sizes). ([source](https://cwe.mitre.org/data/definitions/783.html))

## Tier A — Empirical Failure Modes & Postmortems (80)

### `SRE-024` — managed_database_disaster_recovery (`DIAMOND-S3` · `SPEC` · `PRIMARY`)
- **DON'T:** Do not assume a deleted managed database's backups are permanently erased merely because they disappear from the cloud provider's web console after instance removal.
- **WHEN:** Immediately after accidentally deleting a managed cloud database instance and finding no visible backups under that deleted resource in the console.
- **WHY:** Some managed cloud providers detach or hide backup visibility in the customer console upon instance deletion while retaining the underlying snapshots for a grace period; assuming invisibility equals total loss prevents operators from escalating to cloud support for an intact backend restore.
- **PROOF:** Speaker on the PGConf.EU 2026 panel "Postgres On-Call Confessions: Worst Practices 101" saw backups "nowhere to be found" in the console after deleting the managed instance, opened a support case, and was told by the provider: "you still have the backups. We didn't delete them just yet. You cannot just see them," enabling full restoration in one hour. ([source](https://www.youtube.com/watch?v=ry2g6_aHpzw))

### `SRE-041` — kubernetes_cpu_throttling (`DIAMOND-S3` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT rely on kubectl top pod average CPU readings to dismiss CPUThrottlingHigh alerts or set tight fractional CPU limits on bursty pods.
- **WHEN:** Kubernetes pods run spiky workloads with small fractional CPU limits such as 100m monitored by CFS throttling alerts.
- **WHY:** Spiky workloads can exhaust a low CPU limit inside individual Linux CFS quota periods and push container_cpu_cfs_throttled_periods_total above 25% over 15m (CPUThrottlingHigh), while coarse average CPU usage in kubectl top pod still reads 0m.
- **PROOF:** DevOps.SE #6494 (kubernetes-mixin #108): pod with limits.cpu 100m and requests.cpu 25m reported 0m CPU in kubectl top pod while tripping CPUThrottlingHigh. ([source](https://devops.stackexchange.com/questions/6494/prometheus-alert-cputhrottlinghigh-raised-but-monitoring-does-not-show-it))

### `SRE-082` — cgroup_kernel_memory_leak (`DIAMOND-S3` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER run Kubernetes 1.9.x or enable container kernel memory accounting on Linux kernels older than 4.0 (such as RHEL/CentOS 3.10.0-514.16.1.el7.x86_64)
- **WHEN:** Upgrading or running Kubernetes 1.9.x (runc/libcontainer) or specifying --kernel-memory limits on Linux < 4.0 nodes experiencing pod create/delete churn
- **WHY:** Kubernetes 1.9.0 removed the 'if d.config.KernelMemory != 0' guard in runc/libcontainer/cgroups/fs/memory.go, unconditionally calling EnableKernelMemoryAccounting(path). On unstable < 4.0 kernels like 3.10.0-514.16.1.el7.x86_64, kernel memory accounting leaks cgroup css_ids on container teardown; after > 65535/3 pod create/delete cycles, css_id exceeds 65535, kubelet reports 'cgroup no space left on device', containers/JVMs crash randomly, and the node hangs until restarted.
- **PROOF:** kubernetes/kubernetes#61937: upgrading from k8s 1.6.4 to 1.9.0 on kernel 3.10.0-514.16.1.el7.x86_64 leaked cgroup css_ids past 65535 after >65535/3 pod cycles, triggering 'cgroup no space left on device', random JVM crashes, and node hangs requiring reboot. ([source](https://github.com/kubernetes/kubernetes/issues/61937))

### `SRE-083` — pvc_node_affinity_autoscaler_deadlock (`DIAMOND-S3` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT leave stale volume.kubernetes.io/selected-node annotations on unbound Pending WaitForFirstConsumer PVCs after Cluster Autoscaler deletes the target node
- **WHEN:** Using a WaitForFirstConsumer StorageClass (e.g., ebs.csi.aws.com) with Cluster Autoscaler (v1.20 on k8s v1.19 EKS) when a node is scaled down before PV provisioning and attachment finish
- **WHY:** persistent-volume-binder annotates the unbound Pending PVC with volume.kubernetes.io/selected-node pointing to the scheduled node, and that annotation is never cleared if Cluster Autoscaler deletes the node before the PV is provisioned and attached. Cluster Autoscaler then treats the Pod/PVC as bound to a non-existent node, refuses to scale up a replacement node, and leaves the Pod permanently Pending until the annotation is manually deleted.
- **PROOF:** kubernetes/kubernetes#100485: on AWS EKS v1.19.6 with ebs.csi.aws.com and cluster-autoscaler v1.20, deleting node ip-10-0-92-212.ec2.internal before PV provisioning completed left volume.kubernetes.io/selected-node intact on the Pending PVC, deadlocking scale-up until manual annotation removal. ([source](https://github.com/kubernetes/kubernetes/issues/100485))

### `SRE-101` — vpn_dns_leak_resolved (`DIAMOND-S3` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT assume configuring a VPN as the default IP gateway and pushing DNS via VPN DHCP prevents ISP DNS leaks under systemd-resolved.
- **WHEN:** Connecting a Linux host where systemd-resolved (e.g., systemd 232) controls /etc/resolv.conf to a VPN configured as the default gateway that pushes DNS servers via DHCP.
- **WHY:** Even though all IP packet traffic routes over the VPN tunnel, systemd-resolved continues sending DNS queries to the underlying ISP DNS server rather than the VPN-pushed DNS server, causing polluted, censored, or leaked resolution while operators assume full VPN isolation.
- **PROOF:** systemd/systemd#6076 (Ubuntu 17.04, systemd 232: setting VPN as default gateway with DHCP-pushed DNS still routed domain name resolution to the ISP's polluted DNS server via systemd-resolved). ([source](https://github.com/systemd/systemd/issues/6076))

### `SRE-103` — systemd_mount_unit_synchronization (`DIAMOND-S3` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT trust a zero exit status from manual mount(8) when a stale or failed systemd .mount unit exists for that mountpoint.
- **WHEN:** Running mount manually on a systemd host after hardware/power transitions (such as hibernation, undocking/redocking USB storage, or fstab device-timeout failures) left a .mount unit bound to an inactive .device unit.
- **WHY:** The kernel mounts the filesystem and mount(8) exits 0, but systemd sees the mountpoint's generated .mount unit is BindsTo an inactive .device unit and silently unmounts the filesystem immediately afterward, leaving the mountpoint empty until systemctl daemon-reload is run.
- **PROOF:** systemd/systemd#1741 (sudo mount /mnt/attorney/ succeeded in kernel EXT4-fs logs at 20:28:20, then systemd[1] logged 'Unit is bound to inactive unit dev-disk-by\\x2dlabel-attorney.device. Stopping, too.' and unmounted it until systemctl daemon-reload). ([source](https://github.com/systemd/systemd/issues/1741))

### `SRE-105` — power_management_hibernation (`DIAMOND-S3` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER set HibernateDelaySec= in systemd 253+ assuming low-battery emergency hibernation remains active as a safety net.
- **WHEN:** Configuring suspend-then-hibernate with any explicit HibernateDelaySec= timeout on hosts running systemd v253 or later.
- **WHY:** Setting HibernateDelaySec= to any value disables systemd's automated battery-drain estimate and low-battery hibernation trigger; if the configured delay exceeds remaining battery capacity during suspend, the system drains completely to power-off and loses state instead of hibernating.
- **PROOF:** systemd/systemd#26498 (citing systemd v253 release notes: setting HibernateDelaySec= to any value disables automated battery-drain estimation and automated low-battery hibernation). ([source](https://github.com/systemd/systemd/issues/26498))

### `SRE-111` — journald_audit_activation (`DIAMOND-S3` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER allow systemd-journald (via server_open_audit()) to enable the Linux kernel audit subsystem implicitly when auditd is disabled.
- **WHEN:** When running systemd-journald on Linux hosts where kernel auditing is intentionally disabled for performance or managed strictly by auditd.
- **WHY:** Calling server_open_audit() activates kernel-level auditing even if the operator never enabled auditd, imposing syscall and audit overhead across the host; journald should only attach to the audit multicast group and listen when audit is already enabled.
- **PROOF:** systemd/systemd#959 and Red Hat Bugzilla #1227379#c25 (Steve Grubb): journald's server_open_audit() forcibly enabled kernel auditing even when admins left audit off, rather than passively listening on the audit multicast group. ([source](https://github.com/systemd/systemd/issues/959))

### `SRE-112` — kernel_audit_performance (`DIAMOND-S3` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT enable Linux kernel auditing even temporarily after boot on peak-performance or latency-critical production servers.
- **WHEN:** When operating high-throughput or latency-sensitive Linux nodes that require minimal kernel syscall overhead.
- **WHY:** Enabling the Linux kernel audit subsystem at runtime degrades system performance globally, and peak kernel performance cannot be guaranteed unless auditing remains disabled since boot and is never turned on.
- **PROOF:** systemd/systemd#959 citing Red Hat Bugzilla #1227379#c25: "enabling audit will slow the system down. If you want the highest performance of your system, audit must be disabled since boot and never turned on." ([source](https://github.com/systemd/systemd/issues/959))

### `SRE-127` — circuit_breaker_recovery (`DIAMOND-S3` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT rely on coarse client-side circuit breakers that add hard modal cutoffs when local token-bucket retry throttling can be used.
- **WHEN:** Protecting downstream services from retry amplification during partial or transient error spikes.
- **WHY:** Traditional circuit breakers introduce hard-to-test modal state transitions and significantly prolong outage recovery times, whereas a local retry token bucket smoothly throttles retries down to a fixed rate once tokens deplete.
- **PROOF:** Marc Brooker, "Timeouts, retries, and backoff with jitter" (AWS Builders' Library), noting AWS adopted local token-bucket retry throttling in the AWS SDK in 2016 to avoid circuit-breaker modal recovery delays. ([source](https://aws.amazon.com/builders-library/timeouts-retries-and-backoff-with-jitter/))

### `SRE-129` — eventual_consistency_error_classification (`DIAMOND-S3` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER assume every HTTP 4xx client error is permanently non-retryable in eventually consistent distributed systems.
- **WHEN:** Building retry classification logic around HTTP status codes for APIs backed by asynchronously propagating state.
- **WHY:** Eventual consistency blurs the boundary between client and server errors—a request rejected as a 4xx client error before state finishes propagating can succeed moments later on retry once the state converges.
- **PROOF:** Marc Brooker, "Timeouts, retries, and backoff with jitter" (AWS Builders' Library), noting eventual consistency causes apparent 4xx client errors to become valid successes after state propagation. ([source](https://aws.amazon.com/builders-library/timeouts-retries-and-backoff-with-jitter/))

### `SRE-132` — deterministic_scheduled_jitter (`DIAMOND-S3` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT use purely random per-run jitter on scheduled periodic host tasks when consistent host-keyed jitter is possible.
- **WHEN:** Adding jitter to recurring host-level cron or timer workloads to smooth downstream load spikes.
- **WHY:** Fresh random offsets on every run make overload events and race conditions appear at random times, destroying the repeatable temporal patterns engineers rely on to diagnose and isolate root causes.
- **PROOF:** Marc Brooker, "Timeouts, retries, and backoff with jitter" (AWS Builders' Library), explaining Amazon's practice of using consistent per-host jitter on scheduled work so overload patterns remain debuggable. ([source](https://aws.amazon.com/builders-library/timeouts-retries-and-backoff-with-jitter/))

### `SRE-139` — overload_policy_stability (`DIAMOND-S3` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT switch to a different request-handling or scheduling policy dynamically only when a distributed system enters overload.
- **WHEN:** When designing overload mitigation and backpressure policies for distributed services handling complex interdependent request graphs.
- **WHY:** Changing policy only under overload introduces modal behavior whose state transitions are hard to reason about, creating abrupt regime shifts rather than predictable, smooth degradation.
- **PROOF:** Marc Brooker ("Metastability and Distributed Systems") warning against changing policy during overload because "modes are bad" and introduce modal behavior that is hard to reason about. ([source](https://brooker.co.za/blog/2021/05/24/metastable.html))

### `SRE-185` — timeout_tuning_cascades (`DIAMOND-S3` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER tighten database connection acquisition timeouts during high-load periods without auditing downstream retry amplification and pool behavior
- **WHEN:** Adjusting database pool acquisition or RPC timeouts in production services with automated retry or restart loops
- **WHY:** Shortening acquisition timeouts reduces tolerance for transient queue spikes; once latency crosses the tighter threshold, mass failures trigger retry storms and restarts that further degrade the database beyond recovery.
- **PROOF:** PostHog Feature Flags Outage (2025-09-29): PR #38686 lowered DB connection timeout from 1s to 300ms just as writer DB load spiked from person ingestion, triggering immediate pool timeouts, crash loops, and a 108-minute outage. ([source](https://github.com/PostHog/post-mortems/blob/main/2025-09-29-flags-is-down.md))

### `SRE-025` — patroni_high_availability (`DIAMOND-S3` · `CRAFT` · `PRIMARY`)
- **DON'T:** Do not include Patroni's heartbeat query in `pg_stat_statements` tracking when running a Patroni version that supports excluding it.
- **WHEN:** When running Patroni-managed PostgreSQL high-availability clusters (which default to a 2-second heartbeat timeout) alongside `pg_stat_statements`.
- **WHY:** If Patroni's heartbeat query participates in `pg_stat_statements` recording, a hash-table garbage-collection freeze blocks the heartbeat beyond the 2-second timeout, causing Patroni to falsely declare the primary unresponsive and trigger an unnecessary mid-day failover.
- **PROOF:** Henrietta Dombrovskaya at PGConf.EU 2026 ("Postgres On-Call Confessions: Worst Practices 101") notes that `pg_stat_statements` GC froze Patroni's 2-second heartbeat query and points out that later Patroni versions allow excluding the Patroni heartbeat from `pg_stat_statements`. ([source](https://www.youtube.com/watch?v=ry2g6_aHpzw))

### `SRE-091` — dockerfile_copy_semantics (`DIAMOND-S3` · `CRAFT` · `PRIMARY`)
- **DON'T:** NEVER use wildcard globs like COPY files/* /dest/ in a Dockerfile if you expect subdirectories inside the source directory to retain their folder structure.
- **WHEN:** When copying a source directory containing both top-level files and nested subdirectories using a glob pattern in a Dockerfile COPY instruction.
- **WHY:** Dockerfile COPY glob expansion descends into matched subdirectories and flattens their files directly into the destination directory (placing files/dir/dirfile1 at /test/dirfile1), silently destroying the expected directory hierarchy inside the image.
- **PROOF:** moby/moby#15858 (COPY files/* /test/ on Docker 1.8.0/1.8.1 copied files/dir/dirfile1..3 directly into /test/ alongside file1..3). ([source](https://github.com/moby/moby/issues/15858))

### `SRE-093` — docker_build_context_filtering (`DIAMOND-S3` · `CRAFT` · `PRIMARY`)
- **DON'T:** NEVER use directory wildcard exception patterns like !*/*.txt in a .dockerignore allowlist after a broad * exclusion rule.
- **WHEN:** When writing an allowlist-style .dockerignore (starting with * followed by ! negation patterns) to include files inside wildcarded subdirectories.
- **WHY:** The .dockerignore parser does not support wildcard directory globs in exception rules, so !*/*.txt silently fails to re-include nested files such as ./recipes/cake.txt while explicit directory rules like !photos/*.jpeg succeed, omitting required files from the build context.
- **PROOF:** moby/moby#30018 (with * and !*/*.txt in .dockerignore, ./recipes/cake.txt is missing from the COPY . ./ image while !hi.txt and !photos/*.jpeg are preserved). ([source](https://github.com/moby/moby/issues/30018))

### `SRE-119` — systemd_tmpfiles_purge_scope (`DIAMOND-S3` · `CRAFT` · `PRIMARY`)
- **DON'T:** NEVER invoke sudo systemd-tmpfiles --purge without explicitly passing a target tmpfiles.d configuration file on the command line.
- **WHEN:** When running systemd-tmpfiles (version 256+) as root to reclaim disk space or clean up temporary directories.
- **WHY:** Invoking --purge without a specific config file runs across all tmpfiles.d/ definitions on the system; because tmpfiles.d also autocreates persistent data directories such as /home, unscoped --purge deletes user configs and data under /home instead of only temp files.
- **PROOF:** systemd/systemd#33349 on systemd 256 (Debian Unstable, Linux 6.8.12-amd64): running "sudo systemd-tmpfiles --purge" to clean /var/tmp deleted a large portion of the user's /home directory. ([source](https://github.com/systemd/systemd/issues/33349))

### `SRE-120` — systemd_tmpfiles_flag_semantics (`DIAMOND-S3` · `CRAFT` · `PRIMARY`)
- **DON'T:** DO NOT substitute systemd-tmpfiles --purge for --clean or --remove when attempting to prune stale files in /tmp or /var/tmp.
- **WHEN:** When manually cleaning /var/tmp or /tmp directories on systemd 256+ hosts using systemd-tmpfiles(8) CLI flags.
- **WHY:** Unlike --clean (which enforces configured age limits) and --remove (which only clears D/R/r-marked paths lacking flock(2) locks), --purge unconditionally deletes every file and directory created by any tmpfiles.d/ entry, wiping persistent autocreated trees like /home.
- **PROOF:** systemd/systemd#33349: user skimmed systemd-tmpfiles(8) in systemd 256 and ran --purge instead of --clean or --remove to clear /var/tmp, triggering deletion of /home configuration and data directories. ([source](https://github.com/systemd/systemd/issues/33349))

### `SRE-022` — iac_change_review (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** Do not rely solely on peer review of an Infrastructure-as-Code pull request to catch wrong-target database decommissioning when reviewers trust the author's target selection.
- **WHEN:** When submitting or approving Infrastructure-as-Code (IaC) changes that tear down stateful database resources after a migration.
- **WHY:** Peer reviewers routinely validate syntax and assume the engineer initiating the teardown verified which instance is obsolete, allowing a single operator's misidentified target to pass code review and fire a destructive cloud API call.
- **PROOF:** Speaker on the PGConf.EU 2026 panel "Postgres On-Call Confessions: Worst Practices 101" noted that the destructive IaC change was peer-reviewed ("all of this was reviewed by someone else as well"), yet passed review because "they trusted I knew what I was decommissioning." ([source](https://www.youtube.com/watch?v=ry2g6_aHpzw))

### `SRE-023` — infrastructure_decommissioning (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** Do not decommission or delete a database or infrastructure system directly via API or Infrastructure-as-Code without first shutting it down and waiting for a "scream test".
- **WHEN:** When decommissioning a legacy or migrated database system using Infrastructure-as-Code (IaC) or cloud deletion APIs.
- **WHY:** Immediate deletion destroys the running instance before dependent teams notice traffic loss, and on managed cloud platforms removing the instance can immediately hide its backups from the console, turning a reversible misidentification into a production outage requiring cloud support intervention.
- **PROOF:** Speaker on the PGConf.EU 2026 panel "Postgres On-Call Confessions: Worst Practices 101" accidentally destroyed a live production database via IaC and adopted a mandatory shutdown-before-decommission "scream test" because shutting down first would have triggered alarms ("someone would have screamed") before deletion. ([source](https://www.youtube.com/watch?v=ry2g6_aHpzw))

### `SRE-026` — patroni_high_availability (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** Do not rule out database-internal freezes as the cause of random Patroni failovers just because OS, hardware, query-execution, and CPU metrics show no spikes or 100% saturation.
- **WHEN:** When diagnosing unexplained, intermittent mid-day Patroni failovers in production databases where infrastructure and CPU telemetry appear completely healthy.
- **WHY:** Internal Postgres synchronization stalls such as `pg_stat_statements` hash-table garbage collection pause all execution and heartbeats without saturating CPU to 100% or raising OS/hardware alerts, misleading on-call teams into weeks of fruitless infrastructure checks.
- **PROOF:** Henrietta Dombrovskaya at PGConf.EU 2026 ("Postgres On-Call Confessions: Worst Practices 101") describes a two-week incident where Patroni failed over randomly mid-day with zero OS/hardware faults and no CPU 100% or execution spikes because `pg_stat_statements` hash-table GC silently froze execution. ([source](https://www.youtube.com/watch?v=ry2g6_aHpzw))

### `SRE-040` — istio_service_mesh_routing (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER omit the protocol-prefixed port name (such as http, https, or <protocol>-<suffix>) on Kubernetes Service definitions behind Istio.
- **WHEN:** When exposing a Kubernetes Service through an Istio ingress gateway or mesh proxy, especially after enabling TLS or changing load balancer settings.
- **WHY:** Istio relies on the Service port name following the <protocol>-<suffix> convention to determine traffic protocol handling; missing or improperly named ports trigger Envoy connection resets surfaced as "upstream connect error or disconnect/reset before headers. reset reason: connection termination".
- **PROOF:** DevOps StackExchange post "How to solve 'upstream connect error or disconnect/reset before headers. reset reason: connection termination' in Istio?": adding a protocol-formatted port name (e.g. name: https on port 8080) per Istio issue #19966 resolved the connection termination reset. ([source](https://devops.stackexchange.com/questions/8167/how-to-solve-upstream-connect-error-or-disconnect-reset-before-headers-reset-r))

### `SRE-071` — service_mesh_sidecar_traffic (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER allow an application container behind an iptables-redirected sidecar proxy (like Istio istio-proxy/Envoy) to accept traffic before the proxy finishes fetching its initial Pilot configuration.
- **WHEN:** Running Kubernetes Pods in an Istio-style service mesh where iptables redirects all inbound and outbound pod traffic through a concurrently started Envoy sidecar.
- **WHY:** Kubernetes starts the application and istio-proxy containers simultaneously and routes traffic as soon as the app passes health checks; if Envoy has not yet received its initial configuration from Pilot, all redirected pod traffic is dropped until configuration converges.
- **PROOF:** kubernetes/kubernetes#65502: Istio pods using istio-proxy experience temporary traffic loss on startup when the app container becomes healthy before Envoy receives its initial config from Pilot. ([source](https://github.com/kubernetes/kubernetes/issues/65502))

### `SRE-072` — pod_container_startup_ordering (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT rely on Kubernetes Pod scheduling or container ordering to delay an application container until a sibling sidecar container reports healthy.
- **WHEN:** Deploying multi-container Kubernetes Pods in which an application container requires an auxiliary sidecar container to be initialized before the app begins executing.
- **WHY:** Kubernetes launches all regular containers in a Pod in parallel without native inter-container startup dependencies, so an unguarded application starts and serves before its sidecar dependency is ready unless explicitly delayed via a startup script.
- **PROOF:** kubernetes/kubernetes#65502: Istio had to instruct developers to embed custom startup-delay scripts in every application container because Kubernetes starts all Pod containers concurrently. ([source](https://github.com/kubernetes/kubernetes/issues/65502))

### `SRE-074` — pod_node_metadata_rbac (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT design workloads to query Kubernetes Node API objects from inside Pods or read node labels via the Downward API to detect availability zones, instance types, or local SSDs.
- **WHEN:** Building topology-aware or hardware-tuning cloud-native applications deployed across hardened or multi-tenant clusters (such as OpenShift default configurations).
- **WHY:** The Downward API does not expose arbitrary node labels, and querying the Node API object directly breaks on clusters like OpenShift where default RBAC blocks Pod access to Node objects because Node specs expose excessive cluster metadata.
- **PROOF:** kubernetes/kubernetes#40610: Downward API lacks node-label exposure (failure-zones, instance-types, local SSD) and OpenShift default configuration blocks pod access to Node objects. ([source](https://github.com/kubernetes/kubernetes/issues/40610))

### `SRE-075` — kubelet_http_probe_churn (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER treat intermittent HTTP readiness or liveness probe Client.Timeout failures as proof that the target container process is unresponsive in high-churn clusters.
- **WHEN:** Operating clusters with a high volume of short-lived Pods alongside DaemonSets or services checked via kubelet httpGet probes.
- **WHY:** Under heavy short-lived pod churn, kubelet prober.go HTTP requests intermittently stall with "net/http: request canceled while waiting for connection (Client.Timeout exceeded while awaiting headers)" on ~50% of DaemonSet pods on affected nodes even while the underlying nginx container serves traffic normally.
- **PROOF:** kubernetes/kubernetes#89898: Readiness probes on a default-nginx-daemonset failed with Client.Timeout exceeded while awaiting headers on ~50% of pods only on nodes in a cluster with many short-lived pods, despite nginx working fine. ([source](https://github.com/kubernetes/kubernetes/issues/89898))

### `SRE-076` — probe_load_test_fidelity (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT sign off on kubelet httpGet probe timeouts and thresholds using staging clusters that have identical Kubernetes configurations but steady, long-lived workloads.
- **WHEN:** Validating DaemonSet or Pod readiness/liveness probe configurations prior to deploying into production clusters that churn large numbers of short-lived Pods.
- **WHY:** Connection and header-await latency in kubelet's prober.go depends on node-level pod lifecycle churn rather than just static cluster config, so identical configurations on low-churn clusters fail to reproduce the intermittent Client.Timeout probe failures seen in high-churn production clusters.
- **PROOF:** kubernetes/kubernetes#89898: Operators could not reproduce the Client.Timeout readiness probe failures on other clusters with the exact same configuration because only the cluster with a large number of short-lived pods triggered it. ([source](https://github.com/kubernetes/kubernetes/issues/89898))

### `SRE-078` — nonroot_volume_permissions (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT mount default emptyDir or hostDir volumes into containers running as a non-root USER without explicitly handling root ownership and restrictive directory modes.
- **WHEN:** Running containers with a non-root USER directive in the image while mounting Kubernetes emptyDir or hostDir volumes.
- **WHY:** Kubernetes/Docker creates emptyDir mount points owned by root:root with mode 750 (blocking all non-root read/write/traverse access) and hostDir mount points owned by root:root with mode 755 (blocking non-root writes), causing immediate permission failures inside the container.
- **PROOF:** kubernetes/kubernetes#2630: emptyDir volumeMounts are created as root:root with 750 permissions and hostDir with 755 permissions, preventing non-root USER containers from accessing them. ([source](https://github.com/kubernetes/kubernetes/issues/2630))

### `SRE-084` — deployment_revision_history_unbounded (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT omit spec.revisionHistoryLimit in Kubernetes Deployment manifests when cluster defaults retain all historical ReplicaSets
- **WHEN:** Creating or managing Kubernetes Deployments with recurring rollouts in clusters where an unset spec.revisionHistoryLimit keeps unlimited revisions
- **WHY:** When spec.revisionHistoryLimit is left unspecified and defaults to keeping all revisions, every Deployment rollout leaves behind its prior ReplicaSet with no automatic garbage-collection mechanism, resulting in unbounded creation and accumulation of dozens of stale ReplicaSets.
- **PROOF:** kubernetes/kubernetes#23597: omitting deployment.spec.revisionHistoryLimit defaulted to keeping all ReplicaSets across normal rollouts, accumulating dozens of uncleaned ReplicaSets. ([source](https://github.com/kubernetes/kubernetes/issues/23597))

### `SRE-085` — container_kernel_networking (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER run Docker 0.10.0 container workloads on Ubuntu 12.04 with Linux kernel 3.8.0-25-generic without upgrading the kernel or runtime.
- **WHEN:** When attaching to or logging into containers on Ubuntu 12.04 running kernel 3.8.0-25-generic with Docker 0.10.0, even when check-config.sh reports all checks passing.
- **WHY:** Container network namespace teardown leaks loopback references, causing kernel logs "unregister_netdevice: waiting for lo to become free. Usage count = 3", unkillable Ctrl-C sessions, and task "docker" hanging >120s in D-state inside __mutex_lock_slowpath / copy_net_ns before crashing the kernel.
- **PROOF:** moby/moby#5618 (Docker 0.10.0 / go1.2.1 on Ubuntu 12.04 kernel 3.8.0-25-generic: task docker:1024 blocked >120s with lo usage count = 3). ([source](https://github.com/moby/moby/issues/5618))

### `SRE-087` — docker_build_caching (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER pass only the final target image to --cache-from when running a multi-stage docker build expecting intermediate builder stages to use cache.
- **WHEN:** When building a multi-stage Dockerfile (such as FROM busybox as builder followed by COPY --from=builder) with docker build --cache-from <final_image>.
- **WHY:** Passing --cache-from disables local build cache lookup, and because the final image lacks the intermediate pre-stage layers, every pre-stage instruction misses cache and rebuilds from scratch unless each pre-stage is separately tagged and explicitly added to --cache-from.
- **PROOF:** moby/moby#34715 (multi-stage busybox builder reproduces Step 2/5 cache miss and re-execution when --cache-from test:latest is passed, citing #32612). ([source](https://github.com/moby/moby/issues/34715))

### `SRE-088` — container_build_capabilities (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER put installation or setup steps requiring mknod, FUSE (e.g., encfs), or privileged kernel capabilities inside a standard Dockerfile RUN instruction.
- **WHEN:** When building a container image with docker build that requires creating device nodes or mounting FUSE filesystems during image creation.
- **WHY:** Unlike docker run --privileged, docker build has no privileged flag or capability-removal override, causing mknod and privileged filesystem setup to fail inside RUN steps and forcing manual docker run --privileged commits into a separate base image.
- **PROOF:** moby/moby#1916 (installing FUSE for encfs fails during Dockerfile build because mknod is unsupported without privileged execution). ([source](https://github.com/moby/moby/issues/1916))

### `SRE-089` — docker_swarm_security_capabilities (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER migrate hardware-accessing containers (such as ARM GPIO workloads writing to /dev/mem) from standalone docker run or classic Swarm to Swarm mode expecting --cap-add support.
- **WHEN:** When deploying IoT or hardware-interfacing services via docker service create in Docker Swarm mode on ARM or Linux nodes.
- **WHY:** Swarm mode omits the --cap-add flag and elevated privilege mechanism present in regular/classic Swarm, blocking service tasks from acquiring the capabilities needed to write to /dev/mem or access GPIO pins.
- **PROOF:** moby/moby#25885 (Swarm mode lacks --cap-add required to write to /dev/mem for GPIO pin access on ARM devices). ([source](https://github.com/moby/moby/issues/25885))

### `SRE-090` — docker_swarm_scheduling_ha (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER assume a single docker service create with multiple replicas provides high availability across Swarm nodes without explicit per-node anti-affinity constraints.
- **WHEN:** When deploying replicated services via docker service create in Docker Swarm to survive single-server failures or planned node shutdowns.
- **WHY:** Swarm mode lacks a --max-replicas-per-node constraint on docker service create, so the scheduler can place multiple replicas onto the same node and a single server outage takes the service offline unless split into separate constrained services.
- **PROOF:** moby/moby#26259 (operator forced to split one service into 3 separate services with per-node allocation constraints because docker service create cannot cap replicas per node). ([source](https://github.com/moby/moby/issues/26259))

### `SRE-092` — container_dns_resolution (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER rely on default Docker DNS auto-detection on Ubuntu hosts running dnsmasq inside networks that block external DNS, nor leave manual daemon config fixes unmanaged across Docker updates.
- **WHEN:** When running Docker on Linux hosts using local loopback DNS stubs (127.0.0.1 or 127.0.1.1 in /etc/resolv.conf, such as Ubuntu 12.04–16.04 with dnsmasq) in networks blocking 8.8.8.8.
- **WHY:** Docker discards loopback nameservers in /etc/resolv.conf and silently hardcodes Google's 8.8.8.8 inside containers instead of discovering the host's real upstream DNS (e.g., 10.1.1.3 via nmcli), breaking all container DNS resolution; additionally, Docker package updates overwrite manual daemon config workarounds.
- **PROOF:** moby/moby#23910 (Ubuntu 16.04 with /etc/resolv.conf 127.0.1.1 and nmcli IP4.DNS 10.1.1.3 causes docker run busybox nslookup google.com to query 8.8.8.8 and fail; Docker updates overwrite daemon config). ([source](https://github.com/moby/moby/issues/23910))

### `SRE-095` — docker_build_concurrency (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER run parallel docker build invocations concurrently against a single dockerd daemon on CI build servers instead of serializing them.
- **WHEN:** Running multiple docker build steps concurrently against a shared dockerd daemon on Docker 1.1.2 through 1.4.0 build servers.
- **WHY:** Concurrent docker build jobs contend on the single daemon so total elapsed completion time scales super-linearly beyond n * single_build_time (321.406s for 20 concurrent builds vs ~168s sequential at 8.411s each), turning 20-minute CI builds into multi-hour runs.
- **PROOF:** moby/moby#9656 and dnephin/dockerd-load-test benchmarks on Docker 1.3.3/1.4.0: 1 build takes 8.411s, 2 builds 19.825s, 3 builds 30.438s, 4 builds 41.650s, 5 builds 54.865s, 10 builds 115.551s, and 20 concurrent builds take 321.406s. ([source](https://github.com/moby/moby/issues/9656))

### `SRE-096` — docker_swarm_kernel_tuning (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT migrate or deploy workloads requiring custom ulimits, sysctls, or seccomp profiles onto Docker Swarm via docker service create.
- **WHEN:** Deploying stateful or high-descriptor workloads such as ELK 5 onto Docker Swarm mode where container startup requires custom --ulimit, --sysctl, or --security-opt flags.
- **WHY:** docker service create omits the kernel and container runtime flags available in standalone docker run (--security-opt, --sysctl, --ulimit, and --container-args), leaving no Swarm service mechanism to raise file-descriptor or memlock limits or relax seccomp and blocking service deployment.
- **PROOF:** moby/moby#25209 documenting ELK 5 deployment blocked on Swarm mode because docker service create lacks --security-opt seccomp=unconfined, --ulimit memlock=-1, --ulimit nofile=102400, and --sysctl. ([source](https://github.com/moby/moby/issues/25209))

### `SRE-098` — docker_volume_uid_portability (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT hardcode a fixed numeric UID in COPY --chown (e.g., --chown=1000) for build containers that write artifacts back to a host-mounted Docker volume.
- **WHEN:** Running non-root build containers (such as dropping privileges via gosu in ENTRYPOINT) that share generated artifacts with heterogeneous host machines via a mounted Docker volume.
- **WHY:** Files created on the mounted volume inherit the container's hardcoded numeric UID (such as 1000) on the host filesystem, making artifacts inaccessible on any host lacking a matching UID 1000 user, while Dockerfile COPY --chown cannot dynamically accept host UIDs through ARG.
- **PROOF:** moby/moby#35018: pairing a gosu non-root base image and COPY --chown=1000 with a host-mapped Docker volume forces host machines to have UID 1000 to access generated build files, while dynamic ARG owner parameterization is rejected by docker build. ([source](https://github.com/moby/moby/issues/35018))

### `SRE-099` — systemd_resolved_dhcp_churn (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT rely on systemd-resolved to auto-recover DNS after WAN DHCP lease drops or IP/route flaps without restarting the service.
- **WHEN:** Running systemd-resolved (v242+) with static upstream DNS= servers and empty FallbackDNS= on a host whose WAN interface loses its DHCP lease or changes IPs/routes.
- **WHY:** Following WAN IP/route changes, systemd-resolved logs 'Using degraded feature set (UDP)' and 'Using degraded feature set (TCP)' for configured upstream servers and remains wedged on stale network state, breaking all DNS resolution (observed for 10 hours) until systemctl restart systemd-resolved clears it.
- **PROOF:** systemd/systemd#13432 (Debian testing, systemd 242: WAN DHCP lease loss caused 'Using degraded feature set (UDP)' and '(TCP)' for 1.1.1.1 and 1.0.0.1, wedging DNS for 10 hours until systemctl restart systemd-resolved). ([source](https://github.com/systemd/systemd/issues/13432))

### `SRE-100` — dns_stub_lan_proxying (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER forward LAN DNS traffic into systemd-resolved's 127.0.0.53 stub listener with an empty FallbackDNS= and no daemon health-restart hook.
- **WHEN:** Exposing systemd-resolved's local stub 127.0.0.53:53 to a LAN via a socat forwarder bound only to a LAN device unit while FallbackDNS= is cleared in resolved.conf.
- **WHY:** A single local systemd-resolved degraded-feature-set wedge after a WAN route/DHCP glitch turns into a silent, multi-hour LAN-wide DNS blackout because the proxy service stays alive (bound only to the LAN interface) and keeps forwarding client queries into a dead 127.0.0.53:53 stub with no fallback resolvers.
- **PROOF:** systemd/systemd#13432 (home-dns-proxy.service using socat to forward UDP port 53 to 127.0.0.53:53 with FallbackDNS= empty suffered a 10-hour DNS outage until systemd-resolved was manually restarted). ([source](https://github.com/systemd/systemd/issues/13432))

### `SRE-102` — remote_filesystem_mount_units (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT replace retry-capable mount scripts with bare systemd .mount units for transient-error-prone remote filesystems like Lustre.
- **WHEN:** Migrating custom SysV init mount retry scripts to native systemd .mount units (systemd <= 231) for clustered/remote filesystems such as Lustre that fail sporadically on initial mount attempts.
- **WHY:** Systemd .mount units provide TimeoutSec= to bound blocking mounts rather than a retry loop; when a transient remote filesystem glitch causes the mount command to return an error immediately, systemd marks the unit failed without retrying even though a retry would succeed.
- **PROOF:** systemd/systemd#4468 (Lustre remote filesystem mounts failing immediately on transient errors under systemd <= 231 .mount units where TimeoutSec cannot replace SysV init retry loops). ([source](https://github.com/systemd/systemd/issues/4468))

### `SRE-104` — luks_crypttab_shutdown_unmount (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT upgrade cryptsetup to 2.0.0–2.0.2 alongside systemd 237–238 without validating clean LUKS deactivation during shutdown.
- **WHEN:** Building or deploying systemd 237.0 or 238.0 linked against cryptsetup 2.0.0–2.0.2 on systems with LUKS1 encrypted volumes configured in /etc/crypttab (e.g., luks,timeout=180).
- **WHY:** During system shutdown, systemd-cryptsetup@<name>.service fails with 'Failed to deactivate: Device or resource busy' and exits with code 1 for every mounted /etc/crypttab LUKS device, preventing clean cryptographic teardown of encrypted block devices.
- **PROOF:** systemd/systemd#8472 (Manjaro/Arch with systemd 237.0/238.0 built against cryptsetup 2.0.0–2.0.2 logged 'Failed to deactivate: Device or resource busy' and exit status 1 for every /etc/crypttab LUKS device on shutdown, whereas cryptsetup 1.7.5 succeeded cleanly). ([source](https://github.com/systemd/systemd/issues/8472))

### `SRE-106` — ifupdown_systemd_resolved_interop (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT revert an Ubuntu 18.04+ server from Netplan to /etc/network/interfaces static dns-nameservers while leaving resolvconf pointing at systemd-resolved's 127.0.0.53 stub.
- **WHEN:** Configuring static IPv4 networking via legacy ifupdown (/etc/network/interfaces with dns-nameservers) instead of Netplan on a host where resolvconf points /etc/resolv.conf at 127.0.0.53.
- **WHY:** By bypassing Netplan/systemd-networkd, ifupdown's dns-nameservers entries are not registered as active per-link resolvers in systemd-resolved, so queries hitting the 127.0.0.53 stub fail globally with SERVFAIL and 'No appropriate name servers or networks for name found'.
- **PROOF:** systemd/systemd#10298 (Ubuntu 18.04 server, systemd 237-3ubuntu10.3: replacing Netplan with /etc/network/interfaces dns-nameservers 1.0.0.1 left /etc/resolv.conf on 127.0.0.53, breaking ping, nslookup with SERVFAIL, and systemd-resolve with 'No appropriate name servers or networks for name found'). ([source](https://github.com/systemd/systemd/issues/10298))

### `SRE-107` — systemd_live_reexec_regressions (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT assume an in-place systemd package upgrade without a reboot leaves sleep/suspend behavior intact until the next reboot.
- **WHEN:** Upgrading systemd in place (e.g., 255 to 256 on Linux 6.9.x/6.10-rc6) on a live host without rebooting, where package upgrades re-execute PID 1 immediately.
- **WHY:** Because systemd restarts itself in place on package upgrade without a system reboot, new PID 1 behavior takes effect immediately against running user tasks and can keep runnable processes in TASK_ON_RQ_QUEUED (p->on_rq == TASK_ON_RQ_QUEUED), causing >50% of suspend transitions to abort after the 20s kernel freezer timeout.
- **PROOF:** systemd/systemd#33626 (Arch Linux, kernel 6.9.x/6.10.0-rc6: upgrading systemd 255 -> 256 without rebooting caused 2/4 systemctl suspend attempts to fail after 20.009s with 'Freezing user space processes failed' on task 'jay' stuck in TASK_ON_RQ_QUEUED, while downgrading to 255 succeeded 4/4 times). ([source](https://github.com/systemd/systemd/issues/33626))

### `SRE-108` — coredump_compression_resource_exhaustion (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER configure systemd-coredump to use high-level XZ (xz -9) compression on memory-constrained or crash-looping production hosts.
- **WHEN:** Capturing multi-gigabyte process coredumps (~2 GB) via systemd-coredump on production hosts with bounded RAM or strict crash-recovery SLAs.
- **WHY:** Compressing a ~2.07 GB coredump with xz -9 takes 182.56 seconds (~85x slower than zstd's 2.14s and ~118x slower than lz4's 1.55s) and spikes to 691,460 kB (~691 MB) max RSS (>160x zstd's 4.26 MB RSS), saturating CPU and risking secondary OOM kills during crash storms for only marginal size savings over zstd (33 MB vs 55 MB).
- **PROOF:** systemd/systemd#8097 (Empirical benchmark on 2,066,980 kB coredumps: xz -9 took 182.56s and 691,460 kB max RSS vs zstd default at 2.14s and 4,260 kB max RSS, and lz4 at 1.55s and 7,084 kB max RSS). ([source](https://github.com/systemd/systemd/issues/8097))

### `SRE-109` — coredump_decompression_overhead (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT default to XZ-compressed coredumps when incident responders must decompress multi-gigabyte dumps rapidly inside constrained triage containers.
- **WHEN:** Decompressing multi-gigabyte systemd-coredump artifacts during live incident triage under tight container memory limits or MTTR constraints.
- **WHY:** Decompressing an xz -9 ~2.07 GB coredump takes 5.67 seconds and 67,696 kB max RSS (while gzip takes 8.36s), whereas zstd decompresses in 1.16s using only 3,256 kB RSS (~20x less memory than xz -9 and less than half lz4's 7,012 kB RSS), slowing post-mortem pipelines and inflating triage worker memory footprints.
- **PROOF:** systemd/systemd#8097 (Decompression benchmark on ~2.07 GB coredumps: xz -9 took 5.67s and 67,696 kB max RSS, gzip took 8.36s, lz4 took 1.03s and 7,012 kB RSS, while zstd took 1.16s and 3,256 kB RSS). ([source](https://github.com/systemd/systemd/issues/8097))

### `SRE-110` — uki_secureboot_boot_debugging (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT rely on disabling SecureBoot to pass ad-hoc kernel debug cmdline flags when booting Unified Kernel Images (UKIs) in production.
- **WHEN:** Debugging a failing kernel boot on a UEFI host configured with Type-2 EFI Unified Kernel Images (UKIs) whose signed .cmdline suppresses verbose logs (e.g., quiet rhgb).
- **WHY:** UKIs bind vmlinuz, initrd, and .cmdline under one SecureBoot cryptographic signature, preventing bootloaders from safely accepting arbitrary user-entered cmdline flags like debug; disabling SecureBoot to inject debug flags breaks the trust boundary and leaves OS integrity questionable even after SecureBoot is re-enabled.
- **PROOF:** systemd/systemd#24539 (Type-2 EFI UKI SecureBoot limitation: embedded .cmdline such as 'console=ttyS0 console=tty0 quiet rhgb' cannot be replaced with 'debug' without breaking SecureBoot signature coverage or disabling SecureBoot and compromising OS integrity). ([source](https://github.com/systemd/systemd/issues/24539))

### `SRE-113` — audit_log_classification (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER ingest kernel audit events into systemd-journald or forward them to syslog without explicit provenance-aware filtering controls.
- **WHEN:** When running multi-classification or regulated Linux systems where kernel audit logs carry higher sensitivity than general application logs.
- **WHY:** Because journald is the only component tracking log stream provenance, unconditionally pulling audit records into journald or relaying them to syslog mixes Top Secret audit data with unclassified logs and causes unintended data reclassification.
- **PROOF:** systemd/systemd#959 (Bugzilla #1227379#c25): journald lacked separate opt-in toggles for audit ingestion and syslog forwarding, risking mixing Top Secret audit data with unclassified logs. ([source](https://github.com/systemd/systemd/issues/959))

### `SRE-114` — audit_syslog_forwarding (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT override the audit subsystem's default-off syslog forwarding behavior by having a downstream log daemon unconditionally relay audit events.
- **WHEN:** When aggregating host logs into external SIEM or search pipelines such as Splunk via syslog or systemd-journald.
- **WHY:** The Linux audit subsystem intentionally defaults syslog forwarding to off to prevent unintended log exposure and volume spikes; forcing audit events into syslog by default violates operator security boundaries and leaks sensitive audit data to broad log consumers.
- **PROOF:** systemd/systemd#959: "The audit subsystem leaves sending event to syslog as a configuration option. It defaults to off because that is what the majority of the people wanted." ([source](https://github.com/systemd/systemd/issues/959))

### `SRE-115` — networkd_netlink_timeouts (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER assume systemd-networkd (v249–v252) recovers automatically from an RTM_NEWROUTE netlink acknowledgement timeout during Router Advertisement processing.
- **WHEN:** When running systemd-networkd 249 or 252 on Linux hosts receiving periodic Router Advertisements (e.g., every 30s) under heavy CPU load.
- **WHY:** Each Router Advertisement causes systemd-networkd to send an RTM_NEWROUTE request to the kernel; if CPU starvation prevents processing the acknowledgement within 25 seconds, networkd treats the timeout as fatal and transitions the link into a failed state requiring manual recovery.
- **PROOF:** systemd/systemd#25441 observed in production on Debian testing and Google Container-Optimized OS (Linux 5.15.65+ / 6.0.0-4-cloud-amd64) and reproduced via sd-netlink.c RTM_NEWROUTE timeout injection. ([source](https://github.com/systemd/systemd/issues/25441))

### `SRE-116` — networkd_foreign_route_purge (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER enable ManageForeignRoutes=true in systemd-networkd (v249–v252) on hosts exposed to periodic Router Advertisements and CPU starvation.
- **WHEN:** When systemd-networkd is configured with ManageForeignRoutes=true on cloud or container hosts experiencing OOM kills, CPU contention, and periodic RAs.
- **WHY:** Once a 25-second RTM_NEWROUTE timeout forces the network interface into a failed state, ManageForeignRoutes=true promptly deletes all existing routes configured through Router Advertisements, completely severing host network reachability.
- **PROOF:** systemd/systemd#25441: when RTM_NEWROUTE times out at 25 seconds and puts the link in a failed state, combining it with ManageForeignRoutes=true causes all RA-configured routes to be deleted, breaking networking. ([source](https://github.com/systemd/systemd/issues/25441))

### `SRE-117` — systemd_watchdog_timeout_gap (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT rely on systemd's 3-minute service watchdog to prevent or auto-remediate systemd-networkd netlink timeout outages under CPU pressure.
- **WHEN:** When a heavily utilized node experiences 25-to-180-second CPU scheduling blackouts while systemd-networkd has netlink requests in flight.
- **WHY:** The sd-netlink RTM_NEWROUTE request times out at 25 seconds, putting the link into a permanent failed state long before the 180-second systemd watchdog fires to restart the daemon, leaving networkd alive with a broken link.
- **PROOF:** systemd/systemd#25441: systemd-networkd was starved of CPU cycles for >30 seconds—short enough to miss the 3-minute watchdog, yet long enough to exceed the 25-second RTM_NEWROUTE timeout and fail the link. ([source](https://github.com/systemd/systemd/issues/25441))

### `SRE-118` — control_plane_cpu_starvation (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER co-locate unthrottled OOM/CPU-saturating workloads with unisolated systemd-networkd on networks emitting frequent (e.g., 30s) Router Advertisements.
- **WHEN:** When running dense container or batch workloads on Linux cloud VMs where systemd-networkd competes for CPU without scheduling protection.
- **WHY:** Periodic 30-second Router Advertisements ensure RTM_NEWROUTE requests are frequently in-flight; any >30-second CPU starvation window during OOM storms hits the 25-second netlink timeout and turns transient compute contention into a permanent network outage.
- **PROOF:** systemd/systemd#25441 on Google Container-Optimized OS (5.15.65+) and Debian testing: 30-second RAs kept RTM_NEWROUTE requests constantly cycling so >30s CPU starvation during OOM kills guaranteed a fatal netlink timeout. ([source](https://github.com/systemd/systemd/issues/25441))

### `SRE-121` — distributed_rpc_timeouts (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT set RPC timeouts directly to downstream p99.9 latency when p99.9 sits close to p50 or clients span the internet.
- **WHEN:** Choosing client timeout thresholds for intra-region or internet-facing service calls using downstream percentile metrics.
- **WHY:** When a service has tight latency bounds (p99.9 close to p50) or variable internet latency, any minor backend slowdown or network jitter pushes large request volumes past the timeout simultaneously, triggering retry waves that escalate into a complete outage.
- **PROOF:** Marc Brooker, "Timeouts, retries, and backoff with jitter" (AWS Builders' Library), analyzing timeout pitfalls for tight-bound AWS services and global internet clients. ([source](https://aws.amazon.com/builders-library/timeouts-retries-and-backoff-with-jitter/))

### `SRE-125` — backoff_retry_bounding (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT deploy capped exponential backoff without also enforcing a strict maximum retry count per request.
- **WHEN:** Configuring client retry policies on calls that already sit under an outer caller timeout.
- **WHY:** Once exponential delays hit the configured backoff cap, all failing clients stop backing off and hammer the downstream service continuously at the capped rate while wasting work after the caller's own timeout is likely to expire.
- **PROOF:** Marc Brooker, "Timeouts, retries, and backoff with jitter" (AWS Builders' Library), explaining how capped exponential backoff causes sustained steady-rate pounding unless bounded by retry limits. ([source](https://aws.amazon.com/builders-library/timeouts-retries-and-backoff-with-jitter/))

### `SRE-141` — metastable_failure_observability (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT rely exclusively on aggregate throughput or error-rate dashboards without tracking a characteristic metric of the internal feedback loop.
- **WHEN:** When building observability and alerting to predict or detect impending metastable failures in production distributed systems.
- **WHY:** Aggregate metrics conceal the internal feedback loop holding a degraded system down until the stability boundary is already crossed, leaving operators able only to explain the last metastable failure instead of predicting the next one.
- **PROOF:** Marc Brooker ("Metastability and Distributed Systems") recommending a characteristic metric that exposes the feedback loop holding the system down, applying control theory and dynamical systems thinking. ([source](https://brooker.co.za/blog/2021/05/24/metastable.html))

### `SRE-142` — formal_verification_scope (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER treat passing TLA+ or P model-checking of safety and liveness properties as sufficient validation of a distributed system design.
- **WHEN:** When validating distributed protocols, storage nodes, and database architectures prior to production commitment.
- **WHY:** Safety and liveness verification catches data corruption and deadlocks but cannot predict average or tail latency, operational cost scaling across load dimensions, sensitivity to packet loss, or system behavior under overload.
- **PROOF:** Marc Brooker ("Formal Methods Only Solve Half My Problems", HPTS'22 submission drawing on AWS S3, EBS, and database design) detailing how TLA+ and P leave latency, cost scaling, packet loss, and overload unanswered. ([source](https://brooker.co.za/blog/2022/06/02/formal.html))

### `SRE-143` — architecture_design_exploration (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT build and benchmark full working prototypes during early distributed-system design-space exploration.
- **WHEN:** When exploring and comparing candidate distributed-system architectures before locking down the core design.
- **WHY:** Developing and benchmarking full prototypes is slow and expensive, and prototypes inevitably conflate core architectural design decisions with less-critical implementation choices that distort early comparisons.
- **PROOF:** Marc Brooker ("Formal Methods Only Solve Half My Problems") explaining why prototyping and benchmarking are poorly suited to the design exploration stage compared to modeling and simulation. ([source](https://brooker.co.za/blog/2022/06/02/formal.html))

### `SRE-144` — simulation_sensitivity_analysis (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER trust closed-form performance models or Monte Carlo / MCMC simulations without running sensitivity analyses across varying inputs and modeling assumptions.
- **WHEN:** When predicting distributed-system latency, durability, or scalability from analytical equations or stochastic simulations.
- **WHY:** Complex systems force simplifying assumptions in closed-form models that undermine validity, and Monte Carlo or MCMC simulation results shift sharply with modeling assumptions, hiding workloads that perform surprisingly poorly.
- **PROOF:** Marc Brooker ("Formal Methods Only Solve Half My Problems") noting that closed-form assumptions reduce validity on complex systems and simulation outputs are sensitive to modeling assumptions without sensitivity analysis. ([source](https://brooker.co.za/blog/2022/06/02/formal.html))

### `SRE-159` — router_automation_and_recovery (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER deploy reachability-critical BGP or spine router configuration changes remotely without an automated commit-confirm rollback mechanism.
- **WHEN:** When automating policy updates on routers that govern management-plane reachability or site-local prefix announcements.
- **WHY:** A faulty policy withdraws the exact routes engineers need to reach the affected locations, locking out normal revert paths and forcing slow backup access procedures that substantially extend Time-to-Resolve.
- **PROOF:** Tom Strickx and Jeremy Hartman (Cloudflare June 21, 2022 outage postmortem) reporting engineers had difficulty reaching impacted MCPs after prefix withdrawal and prioritizing automated commit-confirm rollback to cut Time-to-Resolve. ([source](https://blog.cloudflare.com/cloudflare-outage-on-june-21-2022/))

### `SRE-160` — incident_response_change_coordination (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT allow multiple engineers to execute uncoordinated reverts concurrently during a multi-location network outage.
- **WHEN:** When rolling back a broken configuration change across multiple spine routers or data centers under active incident pressure.
- **WHY:** Engineers walk over each other's commits and inadvertently revert already-applied reverts, causing outage symptoms to reappear sporadically and delaying full restoration (stretching Cloudflare's revert phase to 44 minutes).
- **PROOF:** Tom Strickx and Jeremy Hartman (Cloudflare June 21, 2022 outage postmortem) documenting that revert completion from 06:58 to 07:42 UTC was delayed as engineers walked over each other's changes and re-triggered the outage. ([source](https://blog.cloudflare.com/cloudflare-outage-on-june-21-2022/))

### `SRE-161` — network_config_change_review (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT rely solely on router dry-runs and visual diff peer reviews to detect semantic regressions in sequentially ordered policy statements.
- **WHEN:** When reviewing infrastructure-standardization changes that appear to make harmless attribute edits such as adding BGP community tags.
- **WHY:** Standardized config changes can silently reorder terms while presenting an innocent-looking diff of community additions, passing dry-run checks and multiple human peer reviews before triggering a widespread routing outage.
- **PROOF:** Tom Strickx and Jeremy Hartman (Cloudflare June 21, 2022 outage postmortem) noting the Change Request included a dry-run and multiple peer reviews yet missed the fatal term reordering in AGGREGATES-OUT. ([source](https://blog.cloudflare.com/cloudflare-outage-on-june-21-2022/))

### `SRE-165` — incident_mitigation_rollout_ordering (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT roll out a validated emergency mitigation uniformly across all locations when error telemetry shows concentrated impact in specific PoPs.
- **WHEN:** When deploying a production hotfix across globally distributed data centers that exhibit uneven error rates.
- **WHY:** Uniform or arbitrary rollout order leaves the highest-volume failing data centers broken longer, whereas canary-verifying first and immediately targeting the highest-error PoPs sharply cuts peak customer errors.
- **PROOF:** John Graham-Cumming (Cloudflare Jan 1, 2017 leap second postmortem) documenting canary verification followed by prioritized rollout to the most impacted data centers first, patching worst-hit machines in 90 minutes. ([source](https://blog.cloudflare.com/how-and-why-the-leap-second-affected-cloudflare-dns/))

### `SRE-172` — incident_cost_quantification (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT ignore seemingly small repeat incidents or omit per-minute responder dollar-cost quantification when presenting reliability waste to leadership.
- **WHEN:** When communicating the business impact of recurring incidents or justifying postmortem remediation budgets to C-suite executives.
- **WHY:** Unquantified small incidents appear harmless and keep recurring like repeated parking tickets, whereas calculating total engineering/responder burn (such as $10,000 per minute) exposes severe financial waste that executives otherwise miss.
- **PROOF:** Usher (co-founder and CEO of Blameless) at USENIX SREcon19 Asia/Pacific ("Getting More out of Postmortems and Making Them Less Painful to Do"), comparing repeat incidents to paying parking tickets and citing $10,000/minute resource costs. ([source](https://www.youtube.com/watch?v=MZEmdZHj2_I))

### `SRE-173` — stonith_fencing_races (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT configure symmetric two-node STONITH fencing without staggered delays (pcmk_delay_base/max), isolated out-of-band management, or a 3rd tie-breaker.
- **WHEN:** When building two-node Pacemaker/Corosync/DRBD active-passive HA clusters using IPMI/iLO/iDRAC power fencing.
- **WHY:** Upon heartbeat loss, both isolated nodes retain two_node:1 quorum and fire IPMI power-off simultaneously, causing mutual cluster suicide; if IPMI shares the partitioned switch, fencing hangs or times out, risking dual-primary storage corruption.
- **PROOF:** LINBIT / SUSE / Red Hat HA fencing postmortems: documented symmetric two_node:1 clusters triggering simultaneous mutual IPMI power-off races without pcmk_delay, or deadlocking into DRBD split-brain when shared switches block IPMI. ([source](https://kb.linbit.com/pacemaker-stack/two-node-pacemaker-cluster-behavior/))

### `SRE-174` — metastable_congestive_collapse (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT expect a distributed system to recover autonomously by fixing the initial trigger when retries or cold caches sustain overload.
- **WHEN:** When designing retry policies, look-aside caches, or failover load balancers for latency-sensitive cloud services.
- **WHY:** A brief trigger pushes the system into a self-sustaining positive-feedback trough—amplified by client retries, cold cache misses hitting the DB, or link-imbalance overload—that keeps goodput near zero permanently after the trigger vanishes unless traffic is forcibly shed.
- **PROOF:** Bronson et al. "Metastable Failures in Distributed Systems" (HotOS '21) & Huang et al. "Metastable Failures in the Wild" (OSDI '22): studied 22 metastable outages across 11 organizations, finding >=4 of 15 major AWS outages over a decade were metastable. ([source](https://sigops.org/s/conferences/hotos/2021/papers/hotos21-s11-bronson.pdf))

### `SRE-179` — kubernetes_cpu_scheduling (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT blindly reduce cpu.cfs_period_us to 10ms across dense multi-tenant Kubernetes nodes without benchmarking kernel scheduler overhead.
- **WHEN:** When attempting to mitigate 100ms CFS tail-latency throttling on nodes hosting many CPU-limited containers.
- **WHY:** Reducing cpu.cfs_period_us from 100,000us to 10,000us forces the kernel CFS bandwidth timer to replenish and enforce cgroup quotas 10x more frequently across every throttled cgroup, increasing kernel scheduler CPU overhead and degrading aggregate node throughput on dense clusters.
- **PROOF:** Linux CFS tuning benchmarks and kernel 5.14+ cpu.cfs_burst_us design notes document that 10,000us periods smooth burst stalls at the cost of measurable scheduler CPU overhead on dense nodes, motivating burst-credit accumulation instead. ([source](https://zop.dev/resources/blogs/cpu-throttling-is-lying-to-you-why-your-container-limits-bleed-latency))

### `SRE-181` — dns_caching_and_resolution (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT run JVM services against dynamic cloud endpoints (ELBs, failovers, blue/green IPs) with default java.security networkaddress.cache settings.
- **WHEN:** When a Java application connects to downstream services whose IP addresses rotate or fail over while DNS records use short TTLs.
- **WHY:** Java's InetAddress maintains an internal cache independent of DNS TTLs, pinning traffic to dead IPs after failover while networkaddress.cache.negative.ttl short-circuits subsequent connection retries for 10 seconds without even hitting the network.
- **PROOF:** JVM java.net.InetAddress policy caches positive resolutions forever under a SecurityManager (or 30s depending on JDK) via networkaddress.cache.ttl and caches UnknownHostException failures for 10 seconds via networkaddress.cache.negative.ttl. ([source](https://medium.com/@jaethon96/how-is-dns-managed-in-jvm-0b1cadd08ba2))

### `SRE-182` — dns_caching_and_resolution (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER issue un-dotted external FQDN lookups without a trailing dot inside Kubernetes pods configured with the default ndots:5.
- **WHEN:** When containerized services resolve external hostnames with fewer than five dots (e.g., api.stripe.com) under Kubernetes default /etc/resolv.conf.
- **WHY:** Because 2 dots < ndots:5, glibc treats the hostname as relative and sequentially appends every cluster search domain (default.svc.cluster.local, svc.cluster.local, etc.) before querying the root FQDN—multiplying DNS QPS to CoreDNS with guaranteed NXDOMAIN responses.
- **PROOF:** Kubernetes /etc/resolv.conf ndots:5 behavior forces 2-dot external domains like api.stripe.com through sequential local cluster search-path NXDOMAIN queries before attempting absolute resolution, amplifying CoreDNS load. ([source](https://medium.com/@a.warkhade98/the-issue-159436266391))

### `SRE-021` — cloud_api_control_plane (`SCAR-S2` · `CRAFT` · `PRIMARY`)
- **DON'T:** Do not rely on pressing Ctrl+C in a local CLI/IaC terminal to abort a destructive database deletion once the cloud API request has been dispatched.
- **WHEN:** When executing a destructive cloud CLI or IaC decommission command against a managed database instance.
- **WHY:** Once the HTTP deletion request reaches the cloud provider's control plane, terminating the local client process with Ctrl+C only detaches the terminal while the provider executes the deletion anyway.
- **PROOF:** Speaker on the PGConf.EU 2026 panel "Postgres On-Call Confessions: Worst Practices 101" hit Ctrl+C immediately upon realizing the wrong database was targeted, but reported: "this is definitely too late already. API call was made, database is gone." ([source](https://www.youtube.com/watch?v=ry2g6_aHpzw))

### `SRE-030` — kubeadm_cluster_networking (`SCAR-S2` · `CRAFT` · `PRIMARY`)
- **DON'T:** DO NOT inspect /etc/kubernetes/manifests/kube-apiserver.yaml to determine the pod network CIDR on a kubeadm-initialized cluster.
- **WHEN:** When inspecting a running Kubernetes cluster that was initialized with kubeadm without explicitly passing the --pod-network-cidr flag.
- **WHY:** When --pod-network-cidr is omitted during kubeadm init, the static pod manifest for kube-apiserver does not contain the pod CIDR configuration, causing operators searching static manifests to miss the actual per-node CIDRs which must be queried from node specs via kubectl get nodes -o jsonpath='{.items[*].spec.podCIDR}'.
- **PROOF:** DevOps StackExchange thread "How to get kubernetes pod network CIDR": kubeadm clusters initialized without --pod-network-cidr omit the CIDR from /etc/kubernetes/manifests/kube-apiserver.yaml and kubeadm docs, requiring .items[*].spec.podCIDR lookup on node objects. ([source](https://devops.stackexchange.com/questions/5898/how-to-get-kubernetes-pod-network-cidr))

### `SRE-037` — kubeadm_upgrade_drift (`SCAR-S2` · `CRAFT` · `PRIMARY`)
- **DON'T:** DO NOT regenerate kube-apiserver certificates from a locally edited kubeadm.yaml without uploading the updated config to the cluster ConfigMap.
- **WHEN:** When modifying ClusterConfiguration (such as certSANs) in an extracted kubeadm.yaml and applying it to a live kubeadm control plane.
- **WHY:** Local edits to kubeadm.yaml do not persist to the in-cluster kubeadm-config ConfigMap in kube-system; omitting kubeadm init phase upload-config kubeadm (or kubeadm config upload from-file on Kubernetes < v1.15) causes subsequent kubeadm upgrade runs to lack the custom certSANs and drop them.
- **PROOF:** DevOps StackExchange guide "How can I add an additional IP / hostname to my Kubernetes certificate?": failing to run kubeadm init phase upload-config kubeadm --config kubeadm.yaml after editing certSANs leaves the in-cluster kubeadm-config ConfigMap stale for future kubeadm upgrade runs. ([source](https://devops.stackexchange.com/questions/9483/how-can-i-add-an-additional-ip-hostname-to-my-kubernetes-certificate))

### `SRE-077` — kubectl_cp_large_transfers (`SCAR-S2` · `CRAFT` · `PRIMARY`)
- **DON'T:** NEVER use kubectl cp to extract large files or directories (>= 1.7 GB, such as database tarballs) from a running container in Kubernetes.
- **WHEN:** Pulling backups, dumps, or multi-gigabyte artifacts from a Pod's PersistentVolume or container filesystem via kubectl cp (observed on Kubernetes v1.8.6 server / v1.8.5 client).
- **WHY:** The kubectl cp stream aborts mid-transfer after 10 to 14 seconds with "error: unexpected EOF" and writes no output file regardless of whether the source file resides on a PersistentVolume or the container's local image filesystem.
- **PROOF:** kubernetes/kubernetes#60140: Running "kubectl cp infra-cassandra-global-0:cassandra.tar.gz ..." on a 1.7 GB archive failed reproducibly after 10-14s with "error: unexpected EOF" on both PVs and image filesystems. ([source](https://github.com/kubernetes/kubernetes/issues/60140))

### `SRE-079` — kubelet_pleg_node_flapping (`SCAR-S2` · `CRAFT` · `PRIMARY`)
- **DON'T:** NEVER ignore recurring KubeletNotReady events citing PLEG inactivity as transient network noise when worker nodes flap between Ready and NotReady.
- **WHEN:** Observing worker nodes (such as CoreOS 1353.7.0 / kernel 4.9.24 running Kubernetes 1.6.2) repeatedly dropping from Ready to NotReady in kubelet logs.
- **WHY:** Kubelet's Pod Lifecycle Event Generator (PLEG) enforces a hard 3m0s health threshold; once PLEG goes unseen for longer than 3m0s (e.g., 3m7.6s), kubelet transitions the node status to Ready=False (Reason: KubeletNotReady), causing multi-node Ready/NotReady flapping.
- **PROOF:** kubernetes/kubernetes#45419: 2-3 worker nodes in a 3-worker cluster repeatedly flapped to NotReady with "PLEG is not healthy: pleg was last seen active 3m7.629592089s ago; threshold is 3m0s". ([source](https://github.com/kubernetes/kubernetes/issues/45419))

### `SRE-080` — pod_disruption_budget_immutability (`SCAR-S2` · `CRAFT` · `PRIMARY`)
- **DON'T:** NEVER attempt to update spec.minAvailable in-place via kubectl apply on an existing policy/v1beta1 PodDisruptionBudget when scaling a StatefulSet.
- **WHEN:** Growing StatefulSet replica counts (e.g., elasticsearch-master on Kubernetes 1.5/1.6) and mutating the matching PodDisruptionBudget manifest in-place.
- **WHY:** The policy/v1beta1 PodDisruptionBudget spec field is immutable in the Kubernetes API server, so re-applying a changed minAvailable (e.g., from 2 to 3) is rejected with "spec: Forbidden: updates to poddisruptionbudget spec are forbidden", halting declarative rollout pipelines.
- **PROOF:** kubernetes/kubernetes#45398: Running "kubectl apply" to change spec.minAvailable from 2 to 3 on PodDisruptionBudget "elasticsearch-master" failed with "Forbidden: updates to poddisruptionbudget spec are forbidden". ([source](https://github.com/kubernetes/kubernetes/issues/45398))

### `SRE-081` — apiserver_tls_handshake_outage (`SCAR-S2` · `CRAFT` · `PRIMARY`)
- **DON'T:** DO NOT dismiss intermittent kubectl "TLS handshake timeout" errors that succeed on retry as benign client flakiness without checking apiserver TLS EOF and loopback reflector logs.
- **WHEN:** Debugging clusters where kubectl sporadically fails with "net/http: TLS handshake timeout" while occasional retries still succeed.
- **WHY:** Occasional retry success can mask severe control-plane distress where thousands of minion requests fail with "http: TLS handshake error ... EOF" in kube-apiserver.log and internal reflector.go watches fail with "dial tcp 127.0.0.1:8080: connection refused" on ResourceQuota, Secret (service-account-token), ServiceAccount, LimitRange, and Namespace.
- **PROOF:** kubernetes/kubernetes#13382: Over 4,000 TLS handshake errors/EOF from minions and reflector.go "dial tcp 127.0.0.1:8080: connection refused" failures occurred simultaneously with intermittent kubectl TLS handshake timeouts. ([source](https://github.com/kubernetes/kubernetes/issues/13382))

### `SRE-097` — dockerfile_copy_chown_interpolation (`SCAR-S2` · `CRAFT` · `PRIMARY`)
- **DON'T:** NEVER pass Dockerfile ARG or ENV variables (such as $owner) into COPY --chown or ADD --chown flags.
- **WHEN:** Building Docker images on Docker 17.09.0-ce (API 1.32) where a Dockerfile attempts to parameterize file ownership via ARG owner and COPY --chown=$owner or ADD --chown=$owner.
- **WHY:** The Dockerfile builder does not interpolate ARG or ENV variables inside the --chown flag and instead performs UID/GID lookup on the literal "$owner" string, immediately failing docker build with a missing-user error.
- **PROOF:** moby/moby#35018 on Docker 17.09.0-ce (API 1.32): ADD --chown=$owner . /tmp/build/platform3 fails with "unable to convert uid/gid chown string to host mapping: can't find uid for user $owner: no such user: $owner". ([source](https://github.com/moby/moby/issues/35018))

### `SRE-186` — container_abi_and_extensions (`SCAR-S2` · `CRAFT` · `PRIMARY`)
- **DON'T:** NEVER assume generic linux_arm64 extension binaries are drop-in compatible when an engine requests a toolchain-qualified ABI path like linux_arm64_gcc4.
- **WHEN:** Deploying Python database wheels inside slim Linux ARM64 Docker containers that dynamically download native C++ extensions at runtime.
- **WHY:** The wheel's build toolchain determines the extension platform tag (such as `linux_arm64_gcc4`), which may lack prebuilt artifacts on the extension mirror and reject ABI-incompatible `linux_arm64` binaries even if cached manually.
- **PROOF:** https://github.com/duckdb/duckdb/issues/8035 — Inside `python:3.11-slim` on arm64/aarch64, DuckDB 0.8.1 fails to download `.../v0.8.1/linux_arm64_gcc4/httpfs.duckdb_extension.gz`, and manually placing `linux_arm64` binaries into `~/.duckdb/extensions/v0.8.1/linux_arm64_gcc4/` fails to load. ([source](https://github.com/duckdb/duckdb/issues/8035))

### `SRE-188` — redis_cluster_tls (`SCAR-S2` · `CRAFT` · `PRIMARY`)
- **DON'T:** DO NOT deploy Redis Cluster with TLS SNI hostname validation in Kubernetes using IP-only node topology announcements.
- **WHEN:** Operating TLS-encrypted Redis Cluster topologies in Kubernetes or service meshes enforcing SNI hostname verification.
- **WHY:** Standard Redis Cluster node discovery and MOVED/ASK redirections announce raw IP addresses rather than DNS hostnames. When TLS clients or Kubernetes policies enforce SNI hostname validation, IP-based redirections fail certificate verification unless explicit cluster hostname support is configured.
- **PROOF:** Redis issue #8948 (https://github.com/redis/redis/issues/8948): identifies missing hostname support for TLS SNI validation as a cluster management blocker in Kubernetes environments. ([source](https://github.com/redis/redis/issues/8948))

## Tier B — Behavioral, Cognitive & Social Mechanics (3)

### `SRE-140` — capacity_headroom_economics (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER optimize a system solely for the common/happy case or strip excess capacity down to the minimum required for steady-state traffic.
- **WHEN:** When tuning resource utilization, cost efficiency, and capacity margins in large-scale distributed services or operational systems.
- **WHY:** Common-case optimizations shrink the error margin and push the system to operate at a larger multiple of the threshold between stable and vulnerable states, exacerbating feedback loops when even minor load spikes or efficiency drops occur.
- **PROOF:** Marc Brooker ("Metastability and Distributed Systems") citing AWS experience, Jens Rasmussen's "error margin" in "Risk Management in a Dynamic Society", and pandemic supply-side mask shortages. ([source](https://brooker.co.za/blog/2021/05/24/metastable.html))

### `SRE-176` — python_wheel_distribution (`SCAR-S2` · `CRAFT` · `PRIMARY`)
- **DON'T:** NEVER publish large ML wheels on a PEP 503 index without appending #<hashname>=<hashvalue> file hashes and exposing PEP 658 metadata
- **WHEN:** Publishing large binary distributions (such as PyTorch CUDA wheels) to custom PEP 503 package indices
- **WHY:** Without PEP 503 URL hashes and PEP 658 metadata sidecars, dependency resolvers like Poetry cannot inspect Requires-Dist or verify artifact hashes remotely and must repeatedly download entire multi-hundred-MB wheels.
- **PROOF:** PyTorch issue #76557 (Pip packaging and publishing improvements in pytorch wheels for better integration with poetry, items 1 and 2) ([source](https://github.com/pytorch/pytorch/issues/76557))

### `SRE-190` — ci_link_checking (`SCAR-S2` · `CRAFT` · `PRIMARY`)
- **DON'T:** NEVER let automated link checkers replace live URLs returning HTTP 403 to bots with archive links when browsers still load the page.
- **WHEN:** When configuring automated CI link checkers (such as lychee) against domains with anti-bot protections.
- **WHY:** Domains like medium.com return HTTP 403 to automated crawlers while serving full content to browsers; replacing them with archive links solely to pass CI deprives readers of the live page, whereas only true 404s need replacement.
- **PROOF:** .github/contributing.zh.md (URL section): explicitly distinguishes crawler-blocking 403 responses (such as medium.com, excluded via [tool.lychee] exclude in pyproject.toml) from reader-broken 404s. ([source](https://github.com/kdeldycke/awesome-falsehood/blob/main/.github/contributing.zh.md))
