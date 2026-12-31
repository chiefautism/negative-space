# Cloud Infrastructure & SRE Outages (`42` constraints)

> CrowdStrike/Fastly/S3 outages, retry storms, blast radius & backpressure  
> Pillar: [Computing, Math & Security](README.md) · [Root](../../README.md)

## Tier S — Hard Laws, Proofs, Filings, Recalls, Exploits & Precedents (28)

### `SRE-004` — container_cluster_networking (`PRIMARY`)
- **DON'T:** Do NOT deploy Redis Cluster across multiple hosts inside Docker containers using default node self-advertisement without `announce-ip` and `announce-port` (or externally routable address overrides).
- **WHEN:** Running a multi-host Redis Cluster where nodes execute inside Docker containers behind internal container network interfaces.
- **WHY:** Without explicit `announce-ip` and `announce-port` configuration (analogous to Redis Sentinel), each containerized Redis node advertises its internal Docker IP/port over the cluster bus, which is unroutable from peers on separate hosts and prevents cluster communication.
- **PROOF:** Production Docker cluster issue redis/redis#2527 ("Redis cluster should support announce-ip & announce-port") documents Dockerized Redis nodes advertising their internal Docker addresses, which are unreachable from cluster nodes on other hosts. ([source](https://github.com/redis/redis/issues/2527))

### `SRE-005` — database_version_arch_migration (`PRIMARY`)
- **DON'T:** Do NOT assume an existing Redis 5.x (x86 `z1d.xlarge`) replica `bgsave` backup pipeline remains reliable after migrating a cluster to Redis 6.0.9 on ARM (`r6gd.xlarge`) without post-migration RDB restore testing.
- **WHEN:** Migrating a Redis cluster simultaneously across major version (`5.x` to `6.0.9`) and hardware architecture (x86 `z1d.xlarge` to ARM `r6gd.xlarge`) while keeping replica-side `bgsave` backups.
- **WHY:** The version and architecture transition coincided with intermittent RDB key-serialization corruption on replicas that did not occur on the prior 5.x x86 fleet, invalidating disaster-recovery backups unless RDB loadability is tested post-migration.
- **PROOF:** In redis/redis#8124, a 17-node AWS cluster (8 masters, 8 replicas, 1 spare) migrated from Redis 5.x on `z1d.xlarge` to Redis 6.0.9 on ARM `r6gd.xlarge` immediately began producing intermittently corrupt replica RDB backups. ([source](https://github.com/redis/redis/issues/8124))

### `SRE-007` — envoy_proxy_extensibility (`PRIMARY`)
- **DON'T:** Do not deploy Envoy HTTP Wasm filters (`envoy.filters.http.wasm`) in production assuming stable configuration schemas or documented ABI contracts.
- **WHEN:** When building or deploying custom HTTP filters using Envoy's `wasm_filter` in production (tested up to Envoy v1.31.0).
- **WHY:** Envoy marks the Wasm filter as experimental under active development where configuration structures are explicitly expected to change, breaking extension configurations across upgrades while the target ABI version (`v0.1.0`) is undocumented.
- **PROOF:** GitHub issue envoyproxy/envoy#35420 ("Envoy WASM extensions in the present and its future (Proxy-Wasm)") quotes Envoy v1.31.0 docs warning that the Wasm filter is experimental with changing configuration structures, and notes Envoy appears to use `v0.1.0` without clear documentation. ([source](https://github.com/envoyproxy/envoy/issues/35420))

### `SRE-009` — kubernetes_api_auth_and_service_discovery (`PRIMARY`)
- **DON'T:** Do NOT deploy Kubernetes-native service discovery (such as Hazelcast `HazelcastDiscoveryController`) without granting the workload API permission to read `/api/v1/namespaces/<namespace>/endpoints/<service>` on the Kubernetes API server.
- **WHEN:** Running and scaling in-cluster Hazelcast pods that query `https://kubernetes.default.svc.cluster.local/api/v1/namespaces/default/endpoints/hazelcast` to discover cluster peers.
- **WHY:** When the Kubernetes API server rejects the Endpoints query with HTTP 403 Forbidden, `HazelcastDiscoveryController` cannot fetch peer pod endpoints, preventing cluster formation and stalling scaling below the target member count (`Members [2]`).
- **PROOF:** Kubernetes CI failure `kubernetes/kubernetes#43193` (`ci-kubernetes-e2e-gce-examples/4198`, `test/e2e/examples.go:571`; also reproduced in `#43195`) logs `HazelcastDiscoveryController` receiving `java.io.IOException: Server returned HTTP response code: 403` for `https://kubernetes.default.svc.cluster.local/api/v1/namespaces/default/endpoints/hazelcast`, causing `Failed to find "Members [2]"`. ([source](https://github.com/kubernetes/kubernetes/issues/43193))

### `SRE-010` — kubernetes_e2e_test_packaging (`PRIMARY`)
- **DON'T:** Do NOT invoke `kubectl create -f` with unbundled relative repository manifest paths (such as `test/e2e/testing-manifests/...`) from standalone e2e or soak test binaries.
- **WHEN:** Executing Kubernetes e2e suites (`SchedulerPredicates`) in a Jenkins soak or packaged runner environment whose working directory does not contain the source tree's `test/e2e/testing-manifests` directory.
- **WHY:** Passing a relative path directly to `kubectl create -f` resolves the YAML file against the runner's current working directory; when the manifest tree is absent from the soak workspace, `kubectl` immediately exits with status 1 (`does not exist`), breaking the test independently of cluster scheduling behavior.
- **PROOF:** Kubernetes GKE soak failure `kubernetes/kubernetes#30175` (`kubernetes-soak-continuous-e2e-gke/8059`) shows `test/e2e/scheduler_predicates.go:724` failing `kubectl create -f test/e2e/testing-manifests/node-selection/pod-with-node-affinity.yaml` with `stderr: the path "test/e2e/testing-manifests/node-selection/pod-with-node-affinity.yaml" does not exist` and `exit status 1`. ([source](https://github.com/kubernetes/kubernetes/issues/30175))

### `SRE-013` — microvm_sandbox_orchestration (`PRIMARY`)
- **DON'T:** Do not optimize OCI image admission, guest filesystems, checkpoint deltas, and VM snapshots as independent, decoupled layers in stateful AI-agent MicroVM stacks.
- **WHEN:** Running high-concurrency stateful AI-agent workloads (e.g., MCTS search or GRPO RL rollouts) that repeatedly create, branch, checkpoint, and restore KVM MicroVMs.
- **WHY:** Because each sandbox environment crosses four representations (OCI layers, guest filesystem, checkpoint delta, VM snapshot), optimizing each boundary independently causes coupled state loss or repeated materialization and serialization across transitions.
- **PROOF:** arXiv:2612.33321v1 ("AgentFS: Rethinking MicroVM Sandbox Filesystems for Stateful AI Agents") shows that unifying these four representations in host userspace cuts state-management overhead by 20x (<3% of wall time) on MCTS coding-agent search and 1.9-13.1x on cluster-scale GRPO RL rollouts. ([source](http://arxiv.org/abs/2612.33321v1))

### `SRE-014` — microvm_sandbox_orchestration (`PRIMARY`)
- **DON'T:** Do not materialize layered OCI filesystems per sandbox during high-concurrency MicroVM admission for ephemeral stateful AI agents.
- **WHEN:** Admitting large batches (up to 100,000 sandboxes) of KVM MicroVMs under high concurrency with frequent small post-boot state edits.
- **WHY:** Repeatedly resolving and materializing layered OCI image trees per sandbox creates an admission I/O bottleneck instead of sharing a flattened, single-flight, content-addressed immutable base.
- **PROOF:** arXiv:2612.33321v1 ("AgentFS: Rethinking MicroVM Sandbox Filesystems for Stateful AI Agents") decouples a shared immutable image substrate (via a flattened content-addressed namespace and single-flight layer store) from a flat per-sandbox version DAG, improving 100,000-sandbox admission throughput by 1.59-1,380x. ([source](http://arxiv.org/abs/2612.33321v1))

### `SRE-015` — multi_tenant_cloud_covert_channels (`PRIMARY`)
- **DON'T:** Do NOT assume isolating or monitoring the memory subsystem prevents cross-core, cross-VM covert channels in public cloud multi-tenant environments.
- **WHEN:** Isolating co-located virtual machines across separate CPU cores on public cloud infrastructure (demonstrated on AWS) using memory/cache partitioning alone.
- **WHY:** Non-memory microarchitectural timing channels discovered via ISA fuzzing operate independently of shared caches or DRAM, sustaining 1 kbit/s cross-core, cross-VM exfiltration on live cloud instances even under background noise.
- **PROOF:** In 'Osiris: Automated Discovery of Microarchitectural Side Channels' (arXiv:2106.03470v1), the authors demonstrate a stealthy, noise-resistant cross-core, cross-VM covert channel on the AWS cloud that does not rely on the memory subsystem and transmits up to 1 kbit/s. ([source](http://arxiv.org/abs/2106.03470v1))

### `SRE-020` — virtiofs_fuse_virtualization (`PRIMARY`)
- **DON'T:** Do not execute live hot-switch MicroVM rollback over standard virtiofs without split FUSE generation semantics, selective read-only handle preservation, and immutable-base caching.
- **WHEN:** Performing live in-place rollback and space reclamation on unmodified KVM MicroVM guests connected via standard virtiofs.
- **WHY:** Without split FUSE generation semantics and selective read-only handle preservation, switching filesystem state underneath a live guest invalidates or corrupts active handles and stalls reclamation unless custom guest kernel modules are installed.
- **PROOF:** arXiv:2612.33321v1 ("AgentFS: Rethinking MicroVM Sandbox Filesystems for Stateful AI Agents") uses split FUSE generation semantics, selective read-only handle preservation, and immutable-base caching over standard virtiofs (with zero guest kernel modules) to achieve 14.8-300x faster durable rollback and stall-free reclamation. ([source](http://arxiv.org/abs/2612.33321v1))

### `SRE-031` — kubectl_cli_operations (`PRIMARY`)
- **DON'T:** NEVER pass the -r recursive flag to kubectl cp or neglect trailing slashes when copying directories into a Kubernetes pod.
- **WHEN:** When transferring a whole local directory recursively into a running Kubernetes container using kubectl cp.
- **WHY:** kubectl cp copies directories recursively by default and does not implement a -r flag, so passing -r immediately aborts with "error: unknown shorthand flag: 'r' in -r"; furthermore, kubectl cp is sensitive to trailing slashes on target paths, altering the resulting directory layout inside the container.
- **PROOF:** DevOps StackExchange report "How to copy files recursively to a Kubernetes pod?": running kubectl cp -r fails with "error: unknown shorthand flag: 'r' in -r", whereas omitting -r and specifying a trailing slash on the destination directory copies recursively. ([source](https://devops.stackexchange.com/questions/3127/how-to-copy-files-recursively-to-a-kubernetes-pod))

### `SRE-032` — kubectl_cli_operations (`PRIMARY`)
- **DON'T:** NEVER pass unexpanded shell wildcards like * in the remote pod path argument to kubectl cp when extracting multiple files.
- **WHEN:** When copying multiple pattern-matched files (such as /path/out*) from a Kubernetes pod to a local workstation with kubectl cp.
- **WHY:** kubectl cp delegates remote file archival to tar inside the container without invoking a shell to expand globs, so tar treats the literal asterisk as part of a filename and aborts with "tar: /path/out*: Cannot stat: No such file or directory"; operators must copy the enclosing directory via /. instead.
- **PROOF:** DevOps StackExchange issue "Copy multiple files using * wildcard from kubernetes container": kubectl cp pod:/path/out* . fails with "tar: /path/out*: Cannot stat: No such file or directory" and requires copying the directory with /[POD_DIRECTORY]/. instead. ([source](https://devops.stackexchange.com/questions/6669/copy-multiple-files-using-wildcard-from-kubernetes-container))

### `SRE-033` — helm_chart_packaging (`PRIMARY`)
- **DON'T:** DO NOT declare multiple dependencies on the same reusable base Helm chart in an umbrella Chart.yaml without setting a distinct alias for each.
- **WHEN:** When sharing a single base microservice or UI Helm chart across multiple services inside one parent application Chart.yaml.
- **WHY:** Without a unique alias field per dependency entry in Chart.yaml, Helm cannot instantiate and parameterize the same base subchart multiple times for separate microservices (e.g., my-microservice-1 and my-microservice-2) within one parent chart's values.yaml.
- **PROOF:** DevOps StackExchange thread "Use one Helm chart for ALL microservices?": reusing a shared base-microservice or base-ui subchart multiple times in an umbrella Chart.yaml requires setting a unique alias on each dependency entry. ([source](https://devops.stackexchange.com/questions/13379/use-one-helm-chart-for-all-microservices))

### `SRE-034` — kubernetes_rbac_inventory (`PRIMARY`)
- **DON'T:** NEVER rely on kubectl get --all-namespaces all to enumerate Kubernetes ServiceAccounts during cluster inspection or auditing.
- **WHEN:** When listing all resources across a Kubernetes cluster or namespace using the kubectl get all shorthand.
- **WHY:** Kubernetes's "all" resource category excludes ServiceAccount objects, so kubectl get --all-namespaces all silently omits every service account and creates a false inventory unless serviceAccounts is queried explicitly via kubectl get serviceAccounts.
- **PROOF:** DevOps StackExchange question "Kubernetes - How to show all service accounts": running kubectl get --all-namespaces all fails to return any service accounts, requiring an explicit kubectl get serviceAccounts query. ([source](https://devops.stackexchange.com/questions/9025/kubernetes-how-to-show-all-service-accounts))

### `SRE-036` — kubeadm_tls_pki (`PRIMARY`)
- **DON'T:** NEVER run kubeadm init phase certs apiserver to add certSANs without first moving or removing the existing apiserver.crt and apiserver.key files.
- **WHEN:** When adding an external IP address or hostname to certSANs in kubeadm.yaml and regenerating API server TLS certificates on an existing cluster.
- **WHY:** kubeadm refuses to overwrite existing PKI files in /etc/kubernetes/pki/; if apiserver.crt and apiserver.key remain in place, kubeadm init phase certs apiserver silently keeps the old certificates lacking the new SANs, and the running kube-apiserver container must also be killed to reload the new cert.
- **PROOF:** DevOps StackExchange guide "How can I add an additional IP / hostname to my Kubernetes certificate?": kubeadm will not recreate apiserver certificates unless /etc/kubernetes/pki/apiserver.{crt,key} are moved aside first and the kube-apiserver container is killed so kubelet restarts it. ([source](https://devops.stackexchange.com/questions/9483/how-can-i-add-an-additional-ip-hostname-to-my-kubernetes-certificate))

### `SRE-038` — k3s_node_lifecycle (`PRIMARY`)
- **DON'T:** NEVER rely on stopping the k3s.service systemd unit alone when trying to shut down a local k3s cluster and its workloads.
- **WHEN:** When shutting down a k3s installation on a Linux machine where pods and cluster networks should not stay running.
- **WHY:** Stopping /etc/systemd/system/k3s.service only terminates the k3s control-plane server process while leaving existing Kubernetes pods, containers, and virtual network resources alive; tearing down workloads and networks requires executing /usr/local/bin/k3s-killall.sh.
- **PROOF:** DevOps StackExchange answer "Properly shutdown k3s on local machine": systemd k3s.service stops only the server while pods and networks remain active unless /usr/local/bin/k3s-killall.sh is executed. ([source](https://devops.stackexchange.com/questions/12398/properly-shutdown-k3s-on-local-machine))

### `SRE-039` — containerd_node_debugging (`PRIMARY`)
- **DON'T:** NEVER assume a Kubernetes node has zero running containers because sudo ctr container ls returns an empty list.
- **WHEN:** When debugging or inspecting running containers directly on a Kubernetes node whose container runtime was switched from Docker to containerd.
- **WHY:** Unlike Docker's flat container listing, containerd isolates containers by namespace and places all Kubernetes workloads under the k8s.io namespace; running ctr container ls without -n k8s.io queries the empty default namespace and falsely reports no containers.
- **PROOF:** DevOps StackExchange report "how to check running containers with containerd": on a containerd k8s node with active pods, sudo ctr container ls returns nothing until scoped with ctr -n k8s.io containers list (or microk8s ctr ns ls on MicroK8s). ([source](https://devops.stackexchange.com/questions/16784/how-to-check-running-containers-with-containerd))

### `SRE-042` — linux_cfs_quota_bug (`PRIMARY`)
- **DON'T:** NEVER enforce Kubernetes CFS CPU quotas on Linux kernels missing commit torvalds/linux 512ac99 without removing CPU limits or disabling kubelet CFS quotas.
- **WHEN:** Running Kubernetes pods with CPU limits on Linux kernels affected by the CFS quota throttling bug tracked in Kubernetes #67577.
- **WHY:** An unpatched Linux kernel bug in CFS quotas causes unnecessary CPU throttling even under low CPU utilization, triggering CPUThrottlingHigh until you upgrade to a kernel with torvalds/linux 512ac99, remove container CPU limits, or set kubelet --cpu-cfs-quota=false.
- **PROOF:** Kubernetes issues #67577 and #70585 and Linux kernel fix torvalds/linux 512ac99 cited in DevOps.SE #6494. ([source](https://devops.stackexchange.com/questions/6494/prometheus-alert-cputhrottlinghigh-raised-but-monitoring-does-not-show-it))

### `SRE-001` — blast_radius_and_rollouts (`ENCYC`)
- **DON'T:** DO NOT distribute an unvalidated update across an entire fleet of hosts running endpoint security software simultaneously.
- **WHEN:** Deploying security software updates (such as Falcon Sensor) to Microsoft Windows endpoints across enterprise and critical-infrastructure fleets.
- **WHY:** A single faulty update crashes running hosts simultaneously (roughly 8.5 million Microsoft Windows systems on 19 July 2024), rendering machines unable to properly restart and cascading into global disruption across airlines, hospitals, banks, emergency services, and retail.
- **PROOF:** 2024 CrowdStrike Falcon Sensor outage (19 July 2024) crashed ~8.5 million Microsoft Windows systems worldwide, causing tens of billions of dollars in estimated financial damage. ([source](https://en.wikipedia.org/wiki/2024_CrowdStrike-related_IT_outages))

### `SRE-002` — cascading_failure (`ENCYC`)
- **DON'T:** DO NOT operate interconnected multi-node systems where healthy nodes automatically absorb a failed component's workload without overload protection.
- **WHEN:** Interconnected computer networks or power transmission systems when one or a few components fail.
- **WHY:** Remaining nodes must compensate for the failed component, pushing those compensating nodes into overload; as they fail in turn, their load shifts to fewer survivors, creating a positive-feedback loop where nodes fail one after another.
- **PROOF:** Positive-feedback overload propagation in cascading failures across power transmission grids and computer networks. ([source](https://en.wikipedia.org/wiki/Cascading_failure))

### `SRE-003` — concurrency_and_caching (`ENCYC`)
- **DON'T:** NEVER wake all sleeping processes or threads simultaneously on a single resource availability or cache-miss event
- **WHEN:** When a large pool of waiting processes or threads are blocked on a shared event or cache entry where only one process can respond to the event or access the resource
- **WHY:** Simultaneous awakening causes a thundering herd (or cache stampede): only one process succeeds in claiming the resource while all remaining awakened processes fail and go back to sleep, wasting CPU and system resources on futile wakeups that degrade overall performance and slow down the succeeding process.
- **PROOF:** Thundering herd problem and cache stampede in OS event scheduling and cache access ([source](https://en.wikipedia.org/wiki/Thundering_herd_problem))

### `SRE-006` — ddos_mitigation (`ENCYC`)
- **DON'T:** DO NOT rely on single-source IP blocking to mitigate a distributed denial-of-service (DDoS) flood
- **WHEN:** When incoming superfluous requests, invalid-data floods, or spoofed-IP traffic originate simultaneously from many distinct distributed hosts
- **WHY:** Because the attack traffic comes from many independent sources rather than one machine, blocking a single source leaves all remaining distributed hosts able to continue overloading the victim server or network resource and preventing legitimate requests from being fulfilled.
- **PROOF:** Distributed denial-of-service (DDoS) flooding attacks against banks and credit card payment gateways ([source](https://en.wikipedia.org/wiki/Denial-of-service_attack))

### `SRE-008` — incident_recovery (`ENCYC`)
- **DON'T:** DO NOT rely on automated remote patch distribution to recover from a faulty endpoint update that breaks OS restart.
- **WHEN:** Remediating an outage in which a faulty security-software update leaves Microsoft Windows hosts crashed and unable to properly restart.
- **WHY:** Because crashed hosts cannot properly restart, they cannot reconnect to fetch or apply an upstream fix; even when the vendor discovers the error and releases a fix within hours, each affected machine requires manual repair, causing outages to linger.
- **PROOF:** 2024 CrowdStrike Falcon Sensor outage: CrowdStrike released a fix within hours on 19 July 2024, yet services remained disrupted because many of the ~8.5 million affected computers had to be fixed manually. ([source](https://en.wikipedia.org/wiki/2024_CrowdStrike-related_IT_outages))

### `SRE-011` — load_shedding (`ENCYC`)
- **DON'T:** DO NOT keep all electrical demand connected during a severe supply-demand imbalance once under-frequency (UFLS) or under-voltage (UVLS) thresholds are breached.
- **WHEN:** Power grids experiencing a large supply-demand imbalance where line frequency drops too low (UFLS) or line voltage falls below specified thresholds (UVLS).
- **WHY:** Failing to intentionally disconnect excess demand prevents available electricity supply from meeting remaining demand within a safe timeframe, allowing the imbalance to trigger a cascading collapse of the power grid.
- **PROOF:** Multi-stage automatic under-frequency load shedding (UFLS) and under-voltage load shedding (UVLS) emergency power-grid protection. ([source](https://en.wikipedia.org/wiki/Load_shedding))

### `SRE-012` — load_shedding (`ENCYC`)
- **DON'T:** DO NOT select buses for emergency load shedding without factoring in bus distance from the contingency location.
- **WHEN:** Executing automatic UFLS or UVLS load disconnection during an active power-grid contingency.
- **WHY:** The physical act of disconnecting load introduces an additional disturbance into the grid; selecting buses without accounting for distance from the contingency location compounds disturbance dynamics instead of safely stabilizing supply and demand.
- **PROOF:** Contingency-distance bus selection criteria in staged UFLS/UVLS power-grid load shedding. ([source](https://en.wikipedia.org/wiki/Load_shedding))

### `SRE-016` — pki_and_tls (`ENCYC`)
- **DON'T:** DO NOT transfer Certificate Signing Requests (CSRs) over unauthenticated channels or issue X.509 certificates without verifying CSR authenticity, integrity, and authorization.
- **WHEN:** Requesting and issuing X.509 public-key certificates via PKI enrollment protocols such as CMP, EST, or ACME.
- **WHY:** Relying parties accept the subject's public key solely by trusting the issuer and validating the issuer's digital signature; skipping CSR authenticity, integrity, or authorization checks causes the CA to sign and attest an unauthorized or tampered public key.
- **PROOF:** X.509 PKI enrollment requirements for CMP, EST, and ACME assigning primary CSR verification responsibility to the certificate issuer. ([source](https://en.wikipedia.org/wiki/Public_key_certificate))

### `SRE-017` — pki_and_tls (`ENCYC`)
- **DON'T:** DO NOT leave an X.509 public-key certificate unrevoked after private-key compromise or unauthorized-use incidents.
- **WHEN:** Operating TLS, code-signing, or e-signature PKI certificates after key compromise or events enabling unauthorized use.
- **WHY:** Any examining party that trusts the issuing CA and validates its signature on the certificate will continue to treat the embedded public key as legitimately bound to the subject for secure interaction until the certificate is revoked.
- **PROOF:** X.509 certificate trust validation and key-compromise revocation requirement in PKI/TLS. ([source](https://en.wikipedia.org/wiki/Public_key_certificate))

### `SRE-018` — resilience_patterns (`ENCYC`)
- **DON'T:** DO NOT rely solely on per-request timeouts without a circuit breaker when calling downstream services in a distributed system.
- **WHEN:** Distributed services issuing repeated calls to a dependency that can become unresponsive.
- **WHY:** Timeout-only handling waits through timeout windows and continues sending repeated attempts to the unresponsive service, causing delayed error responses and premature failure of healthy requests that can escalate into cascading failures; a circuit breaker detects unresponsiveness dynamically and blocks repeated attempts.
- **PROOF:** Distributed-systems Circuit Breaker design pattern contrasting dynamic failure detection against timeout-only error handling. ([source](https://en.wikipedia.org/wiki/Circuit_breaker_design_pattern))

### `SRE-019` — traffic_shaping_and_dos_defense (`ENCYC`)
- **DON'T:** DO NOT set per-source HTTP GET rate limits above 20 requests per second or deploy rate limiting in isolation without a throttling pattern
- **WHEN:** When configuring HTTP GET rate limiting on a network interface controller to filter zombie-machine flooding from legitimate user traffic
- **WHY:** Empirical network research shows single zombie machines flood in excess of 20 HTTP GET requests per second while legitimate user rates are much lower, so permissive limits fail to separate floods from normal traffic; moreover, omitting a complementary throttling pattern increases throttling errors.
- **PROOF:** Network interface controller HTTP GET rate-limiting research (>20 req/s zombie machine flood rate) ([source](https://en.wikipedia.org/wiki/Rate_limiting))

## Tier A — Empirical Failure Modes & Postmortems (14)

### `SRE-021` — cloud_api_control_plane (`PRIMARY`)
- **DON'T:** Do not rely on pressing Ctrl+C in a local CLI/IaC terminal to abort a destructive database deletion once the cloud API request has been dispatched.
- **WHEN:** When executing a destructive cloud CLI or IaC decommission command against a managed database instance.
- **WHY:** Once the HTTP deletion request reaches the cloud provider's control plane, terminating the local client process with Ctrl+C only detaches the terminal while the provider executes the deletion anyway.
- **PROOF:** Speaker on the PGConf.EU 2026 panel "Postgres On-Call Confessions: Worst Practices 101" hit Ctrl+C immediately upon realizing the wrong database was targeted, but reported: "this is definitely too late already. API call was made, database is gone." ([source](https://www.youtube.com/watch?v=ry2g6_aHpzw))

### `SRE-022` — iac_change_review (`PRIMARY`)
- **DON'T:** Do not rely solely on peer review of an Infrastructure-as-Code pull request to catch wrong-target database decommissioning when reviewers trust the author's target selection.
- **WHEN:** When submitting or approving Infrastructure-as-Code (IaC) changes that tear down stateful database resources after a migration.
- **WHY:** Peer reviewers routinely validate syntax and assume the engineer initiating the teardown verified which instance is obsolete, allowing a single operator's misidentified target to pass code review and fire a destructive cloud API call.
- **PROOF:** Speaker on the PGConf.EU 2026 panel "Postgres On-Call Confessions: Worst Practices 101" noted that the destructive IaC change was peer-reviewed ("all of this was reviewed by someone else as well"), yet passed review because "they trusted I knew what I was decommissioning." ([source](https://www.youtube.com/watch?v=ry2g6_aHpzw))

### `SRE-023` — infrastructure_decommissioning (`PRIMARY`)
- **DON'T:** Do not decommission or delete a database or infrastructure system directly via API or Infrastructure-as-Code without first shutting it down and waiting for a "scream test".
- **WHEN:** When decommissioning a legacy or migrated database system using Infrastructure-as-Code (IaC) or cloud deletion APIs.
- **WHY:** Immediate deletion destroys the running instance before dependent teams notice traffic loss, and on managed cloud platforms removing the instance can immediately hide its backups from the console, turning a reversible misidentification into a production outage requiring cloud support intervention.
- **PROOF:** Speaker on the PGConf.EU 2026 panel "Postgres On-Call Confessions: Worst Practices 101" accidentally destroyed a live production database via IaC and adopted a mandatory shutdown-before-decommission "scream test" because shutting down first would have triggered alarms ("someone would have screamed") before deletion. ([source](https://www.youtube.com/watch?v=ry2g6_aHpzw))

### `SRE-024` — managed_database_disaster_recovery (`PRIMARY`)
- **DON'T:** Do not assume a deleted managed database's backups are permanently erased merely because they disappear from the cloud provider's web console after instance removal.
- **WHEN:** Immediately after accidentally deleting a managed cloud database instance and finding no visible backups under that deleted resource in the console.
- **WHY:** Some managed cloud providers detach or hide backup visibility in the customer console upon instance deletion while retaining the underlying snapshots for a grace period; assuming invisibility equals total loss prevents operators from escalating to cloud support for an intact backend restore.
- **PROOF:** Speaker on the PGConf.EU 2026 panel "Postgres On-Call Confessions: Worst Practices 101" saw backups "nowhere to be found" in the console after deleting the managed instance, opened a support case, and was told by the provider: "you still have the backups. We didn't delete them just yet. You cannot just see them," enabling full restoration in one hour. ([source](https://www.youtube.com/watch?v=ry2g6_aHpzw))

### `SRE-025` — patroni_high_availability (`PRIMARY`)
- **DON'T:** Do not include Patroni's heartbeat query in `pg_stat_statements` tracking when running a Patroni version that supports excluding it.
- **WHEN:** When running Patroni-managed PostgreSQL high-availability clusters (which default to a 2-second heartbeat timeout) alongside `pg_stat_statements`.
- **WHY:** If Patroni's heartbeat query participates in `pg_stat_statements` recording, a hash-table garbage-collection freeze blocks the heartbeat beyond the 2-second timeout, causing Patroni to falsely declare the primary unresponsive and trigger an unnecessary mid-day failover.
- **PROOF:** Henrietta Dombrovskaya at PGConf.EU 2026 ("Postgres On-Call Confessions: Worst Practices 101") notes that `pg_stat_statements` GC froze Patroni's 2-second heartbeat query and points out that later Patroni versions allow excluding the Patroni heartbeat from `pg_stat_statements`. ([source](https://www.youtube.com/watch?v=ry2g6_aHpzw))

### `SRE-026` — patroni_high_availability (`PRIMARY`)
- **DON'T:** Do not rule out database-internal freezes as the cause of random Patroni failovers just because OS, hardware, query-execution, and CPU metrics show no spikes or 100% saturation.
- **WHEN:** When diagnosing unexplained, intermittent mid-day Patroni failovers in production databases where infrastructure and CPU telemetry appear completely healthy.
- **WHY:** Internal Postgres synchronization stalls such as `pg_stat_statements` hash-table garbage collection pause all execution and heartbeats without saturating CPU to 100% or raising OS/hardware alerts, misleading on-call teams into weeks of fruitless infrastructure checks.
- **PROOF:** Henrietta Dombrovskaya at PGConf.EU 2026 ("Postgres On-Call Confessions: Worst Practices 101") describes a two-week incident where Patroni failed over randomly mid-day with zero OS/hardware faults and no CPU 100% or execution spikes because `pg_stat_statements` hash-table GC silently froze execution. ([source](https://www.youtube.com/watch?v=ry2g6_aHpzw))

### `SRE-029` — kubernetes_deployment_triage (`PRIMARY`)
- **DON'T:** NEVER assume a Kubernetes "Does not have minimum availability" error means insufficient CPU or memory without running kubectl describe pod.
- **WHEN:** When a newly deployed Helm chart or Kubernetes Deployment fails availability checks and surfaces "Does not have minimum availability" or CrashLoopBackOff.
- **WHY:** The "Does not have minimum availability" status is a generic Deployment condition triggered by any failure keeping pods unready, including a failing HTTP livenessProbe (connection refused on port 80) that drives pods into CrashLoopBackOff even when cluster CPU and memory are ample.
- **PROOF:** DevOps StackExchange case "What does 'Does not have minimum availability' in k8s mean?": a Helm deployment on GCP showed CrashLoopBackOff and minimum availability failure initially suspected as CPU/memory exhaustion, until kubectl describe pod revealed HTTP livenessProbe connection refused on port 80. ([source](https://devops.stackexchange.com/questions/3980/what-does-does-not-have-minimum-availability-in-k8s-mean))

### `SRE-030` — kubeadm_cluster_networking (`PRIMARY`)
- **DON'T:** DO NOT inspect /etc/kubernetes/manifests/kube-apiserver.yaml to determine the pod network CIDR on a kubeadm-initialized cluster.
- **WHEN:** When inspecting a running Kubernetes cluster that was initialized with kubeadm without explicitly passing the --pod-network-cidr flag.
- **WHY:** When --pod-network-cidr is omitted during kubeadm init, the static pod manifest for kube-apiserver does not contain the pod CIDR configuration, causing operators searching static manifests to miss the actual per-node CIDRs which must be queried from node specs via kubectl get nodes -o jsonpath='{.items[*].spec.podCIDR}'.
- **PROOF:** DevOps StackExchange thread "How to get kubernetes pod network CIDR": kubeadm clusters initialized without --pod-network-cidr omit the CIDR from /etc/kubernetes/manifests/kube-apiserver.yaml and kubeadm docs, requiring .items[*].spec.podCIDR lookup on node objects. ([source](https://devops.stackexchange.com/questions/5898/how-to-get-kubernetes-pod-network-cidr))

### `SRE-035` — kubernetes_container_security (`PRIMARY`)
- **DON'T:** DO NOT mount /var/run/docker.sock via hostPath into a Kubernetes Deployment assuming sibling containers are safe or k8s-managed.
- **WHEN:** When running a container inside a Kubernetes pod that spawns sibling Docker containers via the host's /var/run/docker.sock.
- **WHY:** Containers spawned through a hostPath-mounted /var/run/docker.sock execute directly on the host Docker daemon outside Kubernetes supervision and lifecycle control, and socket write permission failures frequently force operators to escalate the pod to securityContext: privileged: true.
- **PROOF:** DevOps StackExchange discussion "Docker In Kubernetes Deployment": mounting /var/run/docker.sock via hostPath starts brittle sibling containers outside Kubernetes supervision and triggers socket write permission errors requiring privileged: true. ([source](https://devops.stackexchange.com/questions/2506/docker-in-kubernetes-deployment))

### `SRE-037` — kubeadm_upgrade_drift (`PRIMARY`)
- **DON'T:** DO NOT regenerate kube-apiserver certificates from a locally edited kubeadm.yaml without uploading the updated config to the cluster ConfigMap.
- **WHEN:** When modifying ClusterConfiguration (such as certSANs) in an extracted kubeadm.yaml and applying it to a live kubeadm control plane.
- **WHY:** Local edits to kubeadm.yaml do not persist to the in-cluster kubeadm-config ConfigMap in kube-system; omitting kubeadm init phase upload-config kubeadm (or kubeadm config upload from-file on Kubernetes < v1.15) causes subsequent kubeadm upgrade runs to lack the custom certSANs and drop them.
- **PROOF:** DevOps StackExchange guide "How can I add an additional IP / hostname to my Kubernetes certificate?": failing to run kubeadm init phase upload-config kubeadm --config kubeadm.yaml after editing certSANs leaves the in-cluster kubeadm-config ConfigMap stale for future kubeadm upgrade runs. ([source](https://devops.stackexchange.com/questions/9483/how-can-i-add-an-additional-ip-hostname-to-my-kubernetes-certificate))

### `SRE-040` — istio_service_mesh_routing (`PRIMARY`)
- **DON'T:** NEVER omit the protocol-prefixed port name (such as http, https, or <protocol>-<suffix>) on Kubernetes Service definitions behind Istio.
- **WHEN:** When exposing a Kubernetes Service through an Istio ingress gateway or mesh proxy, especially after enabling TLS or changing load balancer settings.
- **WHY:** Istio relies on the Service port name following the <protocol>-<suffix> convention to determine traffic protocol handling; missing or improperly named ports trigger Envoy connection resets surfaced as "upstream connect error or disconnect/reset before headers. reset reason: connection termination".
- **PROOF:** DevOps StackExchange post "How to solve 'upstream connect error or disconnect/reset before headers. reset reason: connection termination' in Istio?": adding a protocol-formatted port name (e.g. name: https on port 8080) per Istio issue #19966 resolved the connection termination reset. ([source](https://devops.stackexchange.com/questions/8167/how-to-solve-upstream-connect-error-or-disconnect-reset-before-headers-reset-r))

### `SRE-041` — kubernetes_cpu_throttling (`PRIMARY`)
- **DON'T:** DO NOT rely on kubectl top pod average CPU readings to dismiss CPUThrottlingHigh alerts or set tight fractional CPU limits on bursty pods.
- **WHEN:** Kubernetes pods run spiky workloads with small fractional CPU limits such as 100m monitored by CFS throttling alerts.
- **WHY:** Spiky workloads can exhaust a low CPU limit inside individual Linux CFS quota periods and push container_cpu_cfs_throttled_periods_total above 25% over 15m (CPUThrottlingHigh), while coarse average CPU usage in kubectl top pod still reads 0m.
- **PROOF:** DevOps.SE #6494 (kubernetes-mixin #108): pod with limits.cpu 100m and requests.cpu 25m reported 0m CPU in kubectl top pod while tripping CPUThrottlingHigh. ([source](https://devops.stackexchange.com/questions/6494/prometheus-alert-cputhrottlinghigh-raised-but-monitoring-does-not-show-it))

### `SRE-027` — sla_and_maintenance_contracts (`ENCYC`)
- **DON'T:** DO NOT treat a contractual Mean Time to Recovery (MTTR) target (such as 24 hours or 7 days) as a guaranteed worst-case recovery deadline for individual outages
- **WHEN:** When procuring or enforcing vendor maintenance contracts whose SLA metric is specified as Mean Time to Recovery rather than Maximum Time to Recovery
- **WHY:** MTTR is only an arithmetic average across failures, so the supplier is not guaranteeing restoration within 24 hours (or 7 days) of a given failure notification—only that mean repair duration tends toward that figure—leaving individual outages unbounded unless Maximum Time to Recovery is contracted.
- **PROOF:** Enterprise maintenance contracts specifying 24-hour vs. 7-day MTTR instead of maximum time to recovery ([source](https://en.wikipedia.org/wiki/Mean_time_to_recovery))

### `SRE-028` — sla_and_maintenance_contracts (`ENCYC`)
- **DON'T:** NEVER execute a supplier SLA using the abbreviation "MTTR" without contractually locking down whether R means "respond" or "replace/repair/recover/resolve"
- **WHEN:** When negotiating third-party support or hardware maintenance agreements governed by an MTTR clause
- **WHY:** Suppliers interpret "MTTR" inconsistently: defining it as "mean time to respond" legally obligates the vendor only to acknowledge the incident and initiate mitigation within the timeframe, not to complete replacement, repair, or service restoration.
- **PROOF:** Vendor maintenance agreements exploiting "mean time to respond" vs. "mean time to recover/resolve" ambiguity ([source](https://en.wikipedia.org/wiki/Mean_time_to_recovery))
