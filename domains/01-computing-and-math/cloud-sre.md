# Cloud Infrastructure & SRE Outages (`176` constraints)

> CrowdStrike/Fastly/S3 outages, retry storms, blast radius & backpressure  
> Pillar: [Computing, Math & Security](README.md) · [Root](../../README.md)

## Tier S — Hard Laws, Proofs, Filings, Recalls, Exploits & Precedents (83)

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

### `SRE-043` — outbound_http_timeouts (`PRIMARY`)
- **DON'T:** NEVER issue synchronous outbound HTTP or remote API calls without an explicit finite timeout.
- **WHEN:** When a backend handler or worker thread executes blocking network I/O to external endpoints.
- **WHY:** Unresponsive or slow upstream endpoints pin the caller thread indefinitely, starving worker pools and causing total service denial of service.
- **PROOF:** CWE-1088; CVE-2024-8062 (unbounded HEAD request hangs server) and CVE-2024-8061 (blocking external AI server requests freeze all request handling). ([source](https://cwe.mitre.org/data/definitions/1088.html))

### `SRE-044` — log_pipeline_sanitization (`PRIMARY`)
- **DON'T:** NEVER write unneutralized external request strings or CRLF sequences directly into text logs.
- **WHEN:** When HTTP frameworks or services log user-controlled headers, query parameters, or paths.
- **WHY:** Encoded line breaks (%0a or CRLF) split single log records into forged entries with fabricated timestamps, corrupting audit trails and SIEM alerts.
- **PROOF:** CWE-117; CVE-2020-36567 (Go HTTP framework log injection via %0a) and CVE-2006-4624 (forged log entries and timestamps via CRLF injection). ([source](https://cwe.mitre.org/data/definitions/117.html))

### `SRE-045` — constant_time_auth_checks (`PRIMARY`)
- **DON'T:** NEVER validate HMAC signatures or secrets with early-exit string equality like String.equals().
- **WHEN:** When verifying API signatures, tokens, or passwords across network-accessible endpoints.
- **WHY:** Byte-by-byte comparison aborts on the first mismatch, leaking matching prefix length via response-time variance and enabling iterative brute-force recovery.
- **PROOF:** CWE-1254; CVE-2019-10071 (Java framework HMAC check using String.equals()) and CVE-2014-0984 (router password check timing side-channel). ([source](https://cwe.mitre.org/data/definitions/1254.html))

### `SRE-046` — speculative_isolation_boundaries (`PRIMARY`)
- **DON'T:** DO NOT co-locate untrusted multi-tenant workloads on processors lacking control-data speculative barriers.
- **WHEN:** When running shared compute nodes where local unprivileged tenants share CPU hardware with privileged contexts.
- **WHY:** Speculative execution forwards restricted data into the data cache before security checks resolve, leaking privileged memory across address spaces.
- **PROOF:** CWE-1264; CVE-2017-5754 (speculative execution and indirect branch prediction leak unauthorized data via data-cache side channels). ([source](https://cwe.mitre.org/data/definitions/1264.html))

### `SRE-047` — shared_cpu_cache_isolation (`PRIMARY`)
- **DON'T:** NEVER rely solely on architectural privilege rings or enclaves without L1D and transient-execution mitigations.
- **WHEN:** When hosting untrusted code alongside sensitive kernel memory or SGX enclaves on shared CPU cores.
- **WHY:** CPU faults and TSX aborts allow transient instructions to read restricted lines in shared L1D caches and exfiltrate them over covert timing channels.
- **PROOF:** CWE-1421; CVE-2017-5715, CVE-2018-3615 (L1D enclave data exposure), and CVE-2019-1135 (TSX Asynchronous Abort transient data leakage). ([source](https://cwe.mitre.org/data/definitions/1421.html))

### `SRE-048` — token_and_session_expiration (`PRIMARY`)
- **DON'T:** NEVER issue session tokens, JWTs, or JWEs without enforcing a bounded server-validated expiration claim.
- **WHEN:** When minting authentication sessions or SDK bearer tokens for web interfaces and control planes.
- **WHY:** Tokens without an expiration or with excessively long lifetimes remain permanently valid after credential compromise, eliminating automatic exposure windows.
- **PROOF:** CWE-1463; CVE-2026-107275 (improper JWT expiration), CVE-2025-46344 (JS SDK omits JWE expiration), and CVE-2024-8888 (non-expiring interface tokens). ([source](https://cwe.mitre.org/data/definitions/1463.html))

### `SRE-049` — server_side_logout_revocation (`PRIMARY`)
- **DON'T:** DO NOT treat client-side cookie or browser token deletion as sufficient to terminate an authenticated session.
- **WHEN:** When implementing logout or session-termination endpoints for stateless or stateful web applications.
- **WHY:** Clearing tokens only in the browser leaves the underlying server session or bearer token active, allowing any copied token to retain full access.
- **PROOF:** CWE-1465; CVE-2026-105690 and CVE-2019-12421 (logout cleared browser client-side state while failing to revoke the session on the server). ([source](https://cwe.mitre.org/data/definitions/1465.html))

### `SRE-050` — dns_resolution_cache_ttl (`PRIMARY`)
- **DON'T:** NEVER cache DNS hostname-to-IP lookups indefinitely without honoring TTL expiration or refresh intervals.
- **WHEN:** When long-lived services or search engines resolve upstream dependencies, webhooks, or cloud endpoints.
- **WHY:** Pinning DNS results forever prevents the client from tracking backend IP failovers or load-balancer rotations, causing persistent traffic blackholing.
- **PROOF:** CWE-1473; [REF-1581] (RESTful search engine caches DNS hostname lookups forever, failing to detect when hostnames resolve to new IP addresses). ([source](https://cwe.mitre.org/data/definitions/1473.html))

### `SRE-051` — integer_bounds_and_epoch_rollover (`PRIMARY`)
- **DON'T:** NEVER use unchecked arithmetic for buffer sizes or 32-bit signed timestamps that can wrap around on overflow.
- **WHEN:** When computing memory allocation lengths from external sizes or validating Unix epochs past 2038.
- **WHY:** Integer wraparound turns large positive counts or future timestamps into tiny or negative values, causing undersized heap allocations or auth protection failures.
- **PROOF:** CWE-190; CVE-2025-46687 (missing length check causes heap overflow), CVE-2025-55067 (2038 epoch rollover breaks auth), and CVE-2025-27363. ([source](https://cwe.mitre.org/data/definitions/190.html))

### `SRE-052` — asymmetric_amplification_controls (`PRIMARY`)
- **DON'T:** NEVER allow unauthenticated requests to trigger disproportionate broadcast traffic or recursive expansion work.
- **WHEN:** When handling spoofable network protocols, unauthenticated requests, or recursive input formats.
- **WHY:** A minimal input forces the system to generate orders of magnitude more packets, disk writes, or CPU work, exhausting service capacity with minimal client cost.
- **PROOF:** CWE-405; CVE-1999-0513 (spoofed ICMP broadcast amplification), CVE-2003-1564 (XML entity expansion bomb), and CVE-2004-2458. ([source](https://cwe.mitre.org/data/definitions/405.html))

### `SRE-053` — pre_auth_resource_allocation (`PRIMARY`)
- **DON'T:** DO NOT allocate disk directories, heavy state, or expensive I/O before completing caller authentication.
- **WHEN:** When designing request handlers or network tools that provision filesystem or compute resources.
- **WHY:** Executing costly operations prior to auth lets unauthenticated callers exhaust storage, inodes, or IOPS before access control rejects them.
- **PROOF:** CWE-408; CVE-2004-2458 (tool creates filesystem directories for callers prior to authenticating the user). ([source](https://cwe.mitre.org/data/definitions/408.html))

### `SRE-054` — compressed_payload_expansion_limits (`PRIMARY`)
- **DON'T:** NEVER decompress archive streams or parse nested XML entities without strict decompressed-size and depth caps.
- **WHEN:** When web servers, ingress gateways, or parsers accept compressed HTTP bodies or XML documents.
- **WHY:** High compression ratios or nested entity definitions expand tiny payloads into gigabytes of memory allocation, triggering immediate OOM crashes.
- **PROOF:** CWE-409; CVE-2009-1955 (XML bomb in web server module) and CVE-2003-1564 (XML bomb in parsing library). ([source](https://cwe.mitre.org/data/definitions/409.html))

### `SRE-055` — unauthenticated_connection_pool_caps (`PRIMARY`)
- **DON'T:** NEVER hold fixed connection slots or file-lock pools open indefinitely for unauthenticated idle clients.
- **WHEN:** When managing bounded connection pools, socket listeners, or lock tables exposed to clients.
- **WHY:** Opening connections without supplying credentials consumes every slot in a finite pool, blocking legitimate traffic or crashing the service.
- **PROOF:** CWE-410; CVE-2002-0406 (unauthenticated connection exhaustion), CVE-2001-1340 (single slot held without credentials), and CVE-1999-1363. ([source](https://cwe.mitre.org/data/definitions/410.html))

### `SRE-056` — strict_operators_in_auth_logic (`PRIMARY`)
- **DON'T:** DO NOT use loose equality operators or inverted boolean combinators in hash and authentication checks.
- **WHEN:** When evaluating credential hashes in dynamically typed languages or combining multiple auth conditions.
- **WHY:** Type-juggling operators (!=) coerce hashes unexpectedly, while wrong boolean combinators require all failure flags simultaneously, allowing auth bypass.
- **PROOF:** CWE-480; CVE-2022-3979 (PHP != instead of !== on hash validation) and CVE-2021-3116 (Python HTTP proxy boolean operator auth bypass). ([source](https://cwe.mitre.org/data/definitions/480.html))

### `SRE-057` — sensitive_response_cache_headers (`PRIMARY`)
- **DON'T:** NEVER serve authenticated or sensitive HTTP payloads without explicit Cache-Control no-cache/no-store directives.
- **WHEN:** When returning user data, tokens, or auth responses through CDNs, reverse proxies, or shared caches.
- **WHY:** Omitting restrictive Cache-Control headers allows intermediate caches outside the user's trust boundary to store and serve private data to others.
- **PROOF:** CWE-524; CVE-2024-30127 (product omits no-cache in HTTP Cache-Control header, exposing sensitive cached responses). ([source](https://cwe.mitre.org/data/definitions/524.html))

### `SRE-058` — credential_logging_hygiene (`PRIMARY`)
- **DON'T:** NEVER enable verbose or debug logging in production when log files have world-readable filesystem permissions.
- **WHEN:** Running production services or admin daemons with debug logging enabled on shared hosts.
- **WHY:** Verbose logging serializes plaintext administrative credentials into log files readable by unprivileged local users, exposing privileged access.
- **PROOF:** CWE-532; CVE-2017-9615 (verbose logging writes admin credentials to a world-readable log file). ([source](https://cwe.mitre.org/data/definitions/532.html))

### `SRE-059` — cicd_secret_exposure (`PRIMARY`)
- **DON'T:** DO NOT pass SSH private key passphrases or secrets through unmasked CI/CD runner commands captured by build logs.
- **WHEN:** Automated build and deployment pipelines executing SSH key decryption or remote transfers.
- **WHY:** Build runners persist stdout and command telemetry to shared pipeline logs, allowing anyone with build-read access to recover SSH key passwords.
- **PROOF:** CWE-532; CVE-2018-1999036 (SSH password for private key stored in build log). ([source](https://cwe.mitre.org/data/definitions/532.html))

### `SRE-060` — rpc_loop_bound_validation (`PRIMARY`)
- **DON'T:** NEVER use unvalidated fields from incoming RPC or network packets as termination bounds for service loops.
- **WHEN:** Networked daemons and protocol libraries parsing untrusted RPC packets into iterative handlers.
- **WHY:** A crafted packet specifying an invalid or non-advancing loop count traps the worker thread in an infinite loop, exhausting CPU and denying service.
- **PROOF:** CWE-606; CVE-2025-32399 (Profinet RPC library lacks loop condition validation, causing an infinite loop). ([source](https://cwe.mitre.org/data/definitions/606.html))

### `SRE-061` — windows_device_name_dos (`PRIMARY`)
- **DON'T:** DO NOT route HTTP or JSP path parameters to Windows file APIs without rejecting reserved MS-DOS device names.
- **WHEN:** Web or application servers running on Windows hosts that map URL segments to filesystem paths.
- **WHY:** Passing reserved device names such as AUX or CON to file handlers blocks worker I/O on character devices, hanging requests and causing denial of service.
- **PROOF:** CWE-67; CVE-2002-0106 and CVE-2002-0200 (HTTP/JSP requests with MS-DOS device names trigger DoS). ([source](https://cwe.mitre.org/data/definitions/67.html))

### `SRE-062` — windows_device_path_disclosure (`PRIMARY`)
- **DON'T:** NEVER return raw filesystem error messages or resolved paths when Windows HTTP handlers fail on reserved device names.
- **WHEN:** Windows web services handling user-controlled request paths before canonicalization or sanitization.
- **WHY:** Failed resolution against MS-DOS device names leaks the server's underlying physical directory path in error responses alongside availability degradation.
- **PROOF:** CWE-67; CVE-2002-1052 (MS-DOS device names in HTTP requests cause DoS or physical server path exposure). ([source](https://cwe.mitre.org/data/definitions/67.html))

### `SRE-063` — auth_failure_audit_logging (`PRIMARY`)
- **DON'T:** DO NOT ship server or administrative authentication endpoints that suppress logging on failed login attempts.
- **WHEN:** Exposed control-plane admin portals and authentication services reachable over untrusted networks.
- **WHY:** Omitting failed authentication events blinds intrusion detection and rate-limiting telemetry, enabling undetected brute-force password guessing.
- **PROOF:** CWE-778; CVE-2008-4315 and CVE-2008-1203 (server and admin interfaces omit failed auth logs). ([source](https://cwe.mitre.org/data/definitions/778.html))

### `SRE-064` — default_log_attribution_fields (`PRIMARY`)
- **DON'T:** NEVER deploy default server logging configurations that omit source IP addresses and usernames from authentication logs.
- **WHEN:** Default production deployments of mail, proxy, or edge authentication services.
- **WHY:** Without source IP and target account fields, SREs cannot correlate credential-stuffing sources, block offending hosts, or scope post-incident impact.
- **PROOF:** CWE-778; CVE-2007-3730 (default POP server configuration omits source IP and username in login logs). ([source](https://cwe.mitre.org/data/definitions/778.html))

### `SRE-065` — malformed_header_log_amplification (`PRIMARY`)
- **DON'T:** DO NOT log unbounded raw header payloads synchronously when HTTP parsers reject malformed incoming requests.
- **WHEN:** Edge proxies and web servers processing untrusted HTTP traffic with verbose parser error logging.
- **WHY:** Repeated malformed requests trigger high-volume log writes that fill disk partitions, stall log rotation, and bury genuine incident signals.
- **PROOF:** CWE-779; CVE-2007-0421 (server writes excessive data to logs upon receiving malformed headers). ([source](https://cwe.mitre.org/data/definitions/779.html))

### `SRE-066` — unauthenticated_error_log_flood (`PRIMARY`)
- **DON'T:** NEVER expose unauthenticated update or management front-end endpoints that write directly to persistent error logs.
- **WHEN:** Internet-facing administrative or update interfaces lacking pre-auth access controls and log rate limits.
- **WHY:** Unauthenticated callers can repeatedly invoke failing update paths to saturate log storage, causing cascading disk-full outages and hindering forensics.
- **PROOF:** CWE-779; CVE-2002-1154 (unrestricted front-end update access allows filling the error log). ([source](https://cwe.mitre.org/data/definitions/779.html))

### `SRE-067` — auth_assignment_precedence (`PRIMARY`)
- **DON'T:** DO NOT combine assignment and equality comparison in authentication status checks without explicit parentheses.
- **WHEN:** C-family authentication modules evaluating function return codes inline within conditional expressions.
- **WHY:** Higher equality precedence assigns the boolean comparison result rather than the status code, evaluating non-zero outcomes as true and bypassing auth.
- **PROOF:** CWE-783; CVE-2008-2516 (auth bypass due to '(x = call(args) == SUCCESS)' precedence error). ([source](https://cwe.mitre.org/data/definitions/783.html))

### `SRE-068` — memory_sizing_operator_precedence (`PRIMARY`)
- **DON'T:** NEVER write unparenthesized ternary or mixed-precedence expressions inside buffer size and bounds calculations.
- **WHEN:** Systems services, runtimes, or native agents computing allocation sizes in C-like expressions.
- **WHY:** Unexpected operator precedence miscomputes required buffer lengths, producing undersized allocations that trigger memory corruption and service crashes.
- **PROOF:** CWE-783; CVE-2026-7270 and CVE-2008-0599 (unparenthesized precedence errors miscalculate buffer sizes). ([source](https://cwe.mitre.org/data/definitions/783.html))

### `SRE-069` — nosql_auth_reset_injection (`PRIMARY`)
- **DON'T:** DO NOT pass unvalidated user request objects directly into Mongoose find queries on password-reset or auth paths.
- **WHEN:** Node.js services using Mongoose/MongoDB to look up user accounts during authentication or recovery.
- **WHY:** Unfiltered query objects allow injected query operators to alter filter logic, matching unintended accounts and permitting unauthorized password resets.
- **PROOF:** CWE-943; CVE-2024-50672 (NoSQL injection via Mongoose find function enables unauthorized password resets). ([source](https://cwe.mitre.org/data/definitions/943.html))

### `SRE-070` — paas_mongodb_operator_filtering (`PRIMARY`)
- **DON'T:** NEVER forward raw client JSON containing MongoDB query operators into PaaS control-plane database lookups.
- **WHEN:** Multi-tenant PaaS APIs accepting structured JSON filters backed by MongoDB data stores.
- **WHY:** Unneutralized operator keys rewrite query predicates at execution time, bypassing tenant isolation or altering control-plane state.
- **PROOF:** CWE-943; CVE-2020-35666 (NoSQL injection in a PaaS platform using a MongoDB operator). ([source](https://cwe.mitre.org/data/definitions/943.html))

### `SRE-122` — socket_timeout_implementation (`PRIMARY`)
- **DON'T:** DO NOT rely on Linux SO_RCVTIMEO or socket options that exclude DNS lookups and TLS handshakes as an end-to-end client timeout.
- **WHEN:** Implementing custom HTTP or RPC client timeouts in languages like Java that expose raw OS socket controls directly.
- **WHY:** SO_RCVTIMEO only bounds socket receive waits and omits DNS resolution, TCP setup, and TLS handshakes, allowing calls to hang well past the intended budget or fail unpredictably whenever new connections are opened.
- **PROOF:** Marc Brooker, "Timeouts, retries, and backoff with jitter" (AWS Builders' Library), warning against Linux SO_RCVTIMEO exposure in Java compared to Go's end-to-end timeout mechanisms. ([source](https://aws.amazon.com/builders-library/timeouts-retries-and-backoff-with-jitter/))

### `SRE-123` — deployment_connection_warmup (`PRIMARY`)
- **DON'T:** DO NOT serve live traffic behind tight (~20 ms) RPC timeouts without pre-establishing secure downstream connections at process startup.
- **WHEN:** Deploying new application instances into service with aggressive low-millisecond downstream call timeouts.
- **WHY:** If the client timeout timer covers connection setup, establishing a new secure TLS connection on the first requests to a fresh backend exceeds 20 ms, causing immediate post-deployment timeouts and spurious retries until connections are pooled.
- **PROOF:** Marc Brooker, "Timeouts, retries, and backoff with jitter" (AWS Builders' Library), recounting an Amazon production system hitting ~20 ms deployment timeouts cured by pre-establishing connections before taking traffic. ([source](https://aws.amazon.com/builders-library/timeouts-retries-and-backoff-with-jitter/))

### `SRE-124` — overload_retry_amplification (`PRIMARY`)
- **DON'T:** DO NOT keep retrying timed-out requests against an overloaded dependency without verifying health or throttling retry volume.
- **WHEN:** A downstream service begins timing out or returning errors because it is approaching or experiencing capacity saturation.
- **WHY:** Retries are selfish—each retry spends additional server capacity during overload, multiplying total offered load (up to 1+N times) and keeping the backend pinned in saturation long after the original trigger clears.
- **PROOF:** Marc Brooker, "Timeouts, retries, and backoff with jitter" (AWS Builders' Library) and "Fixing retries with token buckets and circuit breakers", showing N retries multiply work by 1+N at 100% failure. ([source](https://aws.amazon.com/builders-library/timeouts-retries-and-backoff-with-jitter/))

### `SRE-126` — multilayer_retry_storms (`PRIMARY`)
- **DON'T:** DO NOT enable independent retries at multiple layers of a distributed call stack; retry at only a single layer.
- **WHEN:** Designing multi-tier service-oriented architectures (e.g., 5 services deep) ending in a shared database or leaf dependency.
- **WHY:** Retries multiply geometrically across layers—three retries per layer across a five-deep stack amplify failing database load by 3^5 = 243x, creating a self-inflicted retry storm that prevents the database from ever recovering.
- **PROOF:** Marc Brooker, "Timeouts, retries, and backoff with jitter" (AWS Builders' Library), calculating 243x database load amplification in a 5-layer stack with 3 retries per layer. ([source](https://aws.amazon.com/builders-library/timeouts-retries-and-backoff-with-jitter/))

### `SRE-128` — idempotent_retry_safety (`PRIMARY`)
- **DON'T:** DO NOT retry resource-creation or side-effecting APIs after timeouts or failures unless the API provides explicit token-based idempotency.
- **WHEN:** Implementing client retry loops for mutating control-plane or data-plane operations such as provisioning instances.
- **WHY:** A client timeout or transport failure does not prove the server failed to execute the mutation; retrying without an idempotency token silently executes the side effect multiple times, creating duplicate resources or corrupted state.
- **PROOF:** Marc Brooker, "Timeouts, retries, and backoff with jitter" (AWS Builders' Library), citing Amazon EC2 RunInstances explicit token-based idempotency to make retries safe. ([source](https://aws.amazon.com/builders-library/timeouts-retries-and-backoff-with-jitter/))

### `SRE-130` — correlated_retry_backoff (`PRIMARY`)
- **DON'T:** DO NOT implement exponential backoff without random jitter across distributed clients.
- **WHEN:** Multiple clients experience correlated failures or timeouts against the same shared backend service.
- **WHY:** Deterministic backoff schedules wake all failed clients at the exact same future timestamps, re-synchronizing their retry bursts and slamming the backend with periodic contention waves.
- **PROOF:** Marc Brooker, "Timeouts, retries, and backoff with jitter" (AWS Builders' Library), explaining why unjittered backoff fails under correlated client failures. ([source](https://aws.amazon.com/builders-library/timeouts-retries-and-backoff-with-jitter/))

### `SRE-131` — periodic_fleet_jitter (`PRIMARY`)
- **DON'T:** NEVER schedule periodic fleet jobs or timers at unjittered wall-clock boundaries such as minute starts or midnight.
- **WHEN:** Running recurring background tasks (e.g., once-per-minute heartbeats or daily jobs) across many client hosts.
- **WHY:** Fleet hosts align on the first few seconds of each minute or after midnight, producing severe per-second traffic spikes that are hidden in aggregated metrics and force massive server over-provisioning.
- **PROOF:** Marc Brooker, "Timeouts, retries, and backoff with jitter" (AWS Builders' Library), citing operational findings on Amazon EBS and AWS Lambda where jittering periodic client jobs cut required server capacity. ([source](https://aws.amazon.com/builders-library/timeouts-retries-and-backoff-with-jitter/))

### `SRE-133` — circuit_breaker_partial_outage (`PRIMARY`)
- **DON'T:** DO NOT let client-side circuit breakers block first-attempt requests instead of breaking only retries.
- **WHEN:** Adding circuit breakers to protect a service experiencing partial failures across independent clients.
- **WHY:** Tripping a full circuit breaker drops normal first-attempt traffic, converting a partial outage where most requests could still succeed into a total self-inflicted client-side blackout.
- **PROOF:** Marc Brooker, "Fixing retries with token buckets and circuit breakers", contrasting full circuit breakers that worsen partial outages with retry-only circuit breakers. ([source](https://brooker.co.za/blog/2022/02/28/retries.html))

### `SRE-134` — serverless_retry_circuit_breaker (`PRIMARY`)
- **DON'T:** DO NOT use per-client retry circuit breakers in architectures with hundreds or thousands of short-lived, low-volume clients.
- **WHEN:** Running serverless functions or ephemeral containers that each send small request volumes to a shared backend.
- **WHY:** With few requests per client, local failure-rate estimates have high variance, causing retry circuit breakers to trip prematurely at roughly half the configured failure threshold and collapse availability down to zero-retry levels.
- **PROOF:** Marc Brooker, "Fixing retries with token buckets and circuit breakers", demonstrating via 10/100/1000-client simulations that retry circuit breakers trip early around half the expected rate as client count scales. ([source](https://brooker.co.za/blog/2022/02/28/retries.html))

### `SRE-135` — ephemeral_client_token_bucket (`PRIMARY`)
- **DON'T:** DO NOT rely on full-initialized local retry token buckets to throttle retries across thousands of short-lived clients.
- **WHEN:** Splitting aggregate traffic across numerous ephemeral serverless or container workers that each maintain independent token buckets.
- **WHY:** Because each short-lived client starts with a full token bucket and handles too few requests to drain it quickly during an outage, the fleet collectively fails to throttle and converges back to full N-retry load amplification.
- **PROOF:** Marc Brooker, "Fixing retries with token buckets and circuit breakers", showing in 10/100/1000-client simulations that per-client token buckets fail to deplete fast enough at 1000 clients and converge toward N retries. ([source](https://brooker.co.za/blog/2022/02/28/retries.html))

### `SRE-136` — metastable_queue_goodput (`PRIMARY`)
- **DON'T:** NEVER assume a system is healthy based on high server throughput or completed requests after a transient queue spike.
- **WHEN:** Evaluating system health after a brief outage, deployment, or load spike backs up internal request queues past client timeouts.
- **WHY:** When queued latency exceeds client timeouts, clients abandon results before completion while continuing to send new work; the server burns 100% capacity achieving zero useful goodput, locking into a self-sustaining metastable failure even after the trigger vanishes.
- **PROOF:** Marc Brooker, "Metastability and Distributed Systems", citing Bronson et al. ("Metastable Failures in Distributed Systems") on hyperscale outages where throughput stays high while goodput drops to zero indefinitely. ([source](https://brooker.co.za/blog/2021/05/24/metastable.html))

### `SRE-137` — metastable_efficiency_features (`PRIMARY`)
- **DON'T:** DO NOT assume bug-free code, valid configs, and healthy hardware prevent hours-long outages from efficiency features in open systems.
- **WHEN:** Operating open distributed systems under uncontrolled load that use retries, caching, slow error paths, or adaptive load balancing.
- **WHY:** Reliability and efficiency mechanisms create hidden positive-feedback loops under transient perturbations, allowing a temporary spike to push the system into a stable bad state that persists for minutes or hours without any hardware fault or software bug.
- **PROOF:** Marc Brooker, "Metastability and Distributed Systems", quoting Bronson et al.'s decade-long hyperscale postmortem finding that retries, caching, slow error paths, and load-balancing algorithms trigger metastable outages. ([source](https://brooker.co.za/blog/2021/05/24/metastable.html))

### `SRE-138` — distributed_systems_retry_storms (`PRIMARY`)
- **DON'T:** NEVER add or increase client/service retries solely because weekly day-to-day error rate metrics drop during normal traffic.
- **WHEN:** When tuning retry policies on distributed RPC or service calls and evaluating changes via aggregate day-to-day error-rate metrics.
- **WHY:** Retries mask transient failures during normal load while amplifying request volume under degradation, converting small outages into sudden, self-sustaining metastable internal retry storms that hold the system down after the initial fault clears.
- **PROOF:** Marc Brooker ("Metastability and Distributed Systems", drawing on AWS experience) explaining how optimizing weekly error-rate metrics with additional retries converts small outages into sudden, metastable internal retry storms. ([source](https://brooker.co.za/blog/2021/05/24/metastable.html))

### `SRE-146` — error_handling_verification (`PRIMARY`)
- **DON'T:** NEVER leave non-fatal error-handling paths, exception catches, or error-path TODOs untested by statement coverage and static analysis.
- **WHEN:** When building, testing, and reviewing distributed data-intensive systems where an error handler runs after an initial fault.
- **WHY:** Buggy error handlers turn single faults into sequential cascading failures; Ding Yuan et al. found 92% of critical cluster outages or corruptions stemmed from mishandled errors (25% ignored, 8% wrong exception, 2% incomplete TODOs, and 23% trivially catchable via statement coverage).
- **PROOF:** Dan Luu ("Reading postmortems") citing Google/Microsoft postmortems and Ding Yuan et al. ("Simple Testing Can Prevent Most Critical Failures") analyzing 48 critical bugs across Cassandra, HBase, HDFS, MapReduce, and Redis. ([source](https://danluu.com/postmortem-lessons/))

### `SRE-147` — distributed_fault_reproduction (`PRIMARY`)
- **DON'T:** DO NOT skip small-cluster fault-injection testing (such as 3-node Jepsen runs) on the assumption that production bugs only manifest at full cluster scale.
- **WHEN:** When designing fault-injection and integration test suites for distributed storage, consensus, or cluster-computing systems.
- **WHY:** Deferring distributed failure testing to large-scale environments leaves catastrophic data-corruption and cluster-down bugs unexposed, even though 98% of critical failures can already be reproduced deterministically on a 3-node cluster.
- **PROOF:** Dan Luu ("Reading postmortems") highlighting "the unreasonable effectiveness of Jepsen" backed by Ding Yuan et al.'s finding that 98% of critical distributed failures reproduce in a 3-node cluster. ([source](https://danluu.com/postmortem-lessons/))

### `SRE-148` — production_config_rollout (`PRIMARY`)
- **DON'T:** NEVER deploy seemingly benign configuration changes directly to production without validating them in a staging/QA environment that mirrors production.
- **WHEN:** When rolling out service, routing, or infrastructure configuration updates across production cloud environments, especially in startups lacking prod-like QA.
- **WHY:** Configuration changes—not code bugs—are the leading driver of global outages (~50% of public global outage postmortems) because an untested, seemingly benign config edit bypasses code checks and propagates company-wide immediately.
- **PROOF:** Dan Luu ("Reading postmortems") citing the November 2014 global Azure outage, Jim Gray (1985: 42% operator/config failures), Rabkin & Katz (2013), and ~50% of public global outage postmortems caused by config changes. ([source](https://danluu.com/postmortem-lessons/))

### `SRE-149` — hardware_silent_corruption (`PRIMARY`)
- **DON'T:** NEVER rely on non-ECC DRAM, advertised hardware reliability specs, or link-layer Ethernet checksums alone to prevent silent data corruption at scale.
- **WHEN:** When architecting large-scale storage, compute, or high-volume networking fleets that depend on end-to-end data integrity.
- **WHY:** Real-world DRAM error rates exceed vendor specifications by over an order of magnitude, and Ethernet checksums pass malformed packets as valid, causing silent data corruption to accumulate across fleets when end-to-end application/ECC checks are omitted.
- **PROOF:** Dan Luu ("Reading postmortems") citing Schroeder, Pinheiro, & Weber's DRAM study (>10x worse than advertised), Google's pre-ECC RAM corruption issues, and Dan Luu's own observation of malformed packets passing Ethernet checksums. ([source](https://danluu.com/postmortem-lessons/))

### `SRE-150` — failover_load_testing (`PRIMARY`)
- **DON'T:** DO NOT assume periodic routine failover tests prove backup power or failover systems will hold when subjected to real production load.
- **WHEN:** When validating datacenter backup generators, disaster-recovery power paths, or secondary failover capacity in cloud regions.
- **WHY:** Routine unloaded or synthetic failover drills miss failure modes that only emerge under real-world emergency load, causing the backup power or failover path itself to collapse when primary power is actually lost.
- **PROOF:** Dan Luu ("Reading postmortems") citing the AWS US-East outage postmortem where backup generators failed to properly supply power under storm load despite regular failover testing. ([source](https://danluu.com/postmortem-lessons/))

### `SRE-152` — oncall_escalation_alerting (`PRIMARY`)
- **DON'T:** NEVER run a production system without a clearly routed escalation path for every failure class and a backup on-call rotation.
- **WHEN:** When operating 24/7 production services or critical infrastructure where delayed human response allows data corruption or cascading failure.
- **WHY:** Unclear escalation paths cause the wrong team to debug an incident for half a day, and missing backup on-call coverage lets silent data loss or missed alerts go unnoticed for hours until a minor degradation escalates into a major catastrophe.
- **PROOF:** Dan Luu ("Reading postmortems") citing industry near-disaster interviews and the 2003 Northeast blackout, where missed alerts turned a minor degradation into one of the worst power outages in history. ([source](https://danluu.com/postmortem-lessons/))

### `SRE-154` — cpu_speculative_execution_mitigation (`PRIMARY`)
- **DON'T:** DO NOT assume a CPU microcode update alone is sufficient to mitigate speculative-execution processor vulnerabilities like Meltdown and Spectre.
- **WHEN:** When patching and remediating production Linux hosts and hardware against speculative-execution vulnerabilities such as Meltdown and Spectre.
- **WHY:** Speculative-execution vulnerabilities stem from low-level processor architecture details that cannot be fully closed by a simple CPU microcode update alone; shipping only microcode leaves workloads exposed because both hardware and every layer of the software stack had to be modified to achieve mitigation.
- **PROOF:** Brendan Gregg at Percona Live 2018 ('#Linux Performance 2018', part 1): calls Meltdown and Spectre the worst issue of his career and notes that Intel could not simply release a microcode update to fix everything, forcing changes across every piece of software and hardware to mitigate them. ([source](https://www.youtube.com/watch?v=3jhl0v8MuDg))

### `SRE-155` — waf_regex_engine_deployment (`PRIMARY`)
- **DON'T:** NEVER deploy an unguarded regular expression with exponential backtracking potential globally to inline HTTP/HTTPS WAF rule engines.
- **WHEN:** When rapidly pushing managed WAF rules across edge PoPs to mitigate emerging application vulnerabilities.
- **WHY:** Catastrophic regex backtracking pins every CPU core handling HTTP/HTTPS serving near 100% simultaneously across all PoPs, starving core proxying, CDN, and WAF processes so front-line web servers return global 502 errors.
- **PROOF:** John Graham-Cumming (Cloudflare July 2, 2019 outage postmortem) detailing a WAF Managed Rules update whose backtracking regex exhausted HTTP/HTTPS serving CPU cores worldwide and caused global 502 errors. ([source](https://blog.cloudflare.com/details-of-the-cloudflare-outage-on-july-2-2019/))

### `SRE-156` — bgp_routing_policy_configuration (`PRIMARY`)
- **DON'T:** NEVER insert or reorder BGP prefix advertisement terms after a catch-all explicit reject term (such as REJECT-THE-REST) in sequentially evaluated policy statements.
- **WHEN:** When modifying BGP policy-statement configurations to attach communities to site-local prefixes on spine or edge routers.
- **WHY:** Because BGP policy terms evaluate sequentially top-to-bottom, any advertisement term placed after an explicit reject term is unreachable, immediately withdrawing critical site-local prefixes and severing both customer origin connectivity and engineer access.
- **PROOF:** Tom Strickx and Jeremy Hartman (Cloudflare June 21, 2022 outage postmortem) showing AGGREGATES-OUT terms 4-ADV-SITE-LOCALS and 6-ADV-SITE-LOCALS placed after REJECT-THE-REST withdrew site-local prefixes across 19 data centers. ([source](https://blog.cloudflare.com/cloudflare-outage-on-june-21-2022/))

### `SRE-157` — network_change_rollout_staggering (`PRIMARY`)
- **DON'T:** NEVER exclude high-traffic core architectural tiers (such as Multi-Colo PoP spine topologies) from early canary stages of a staggered network rollout.
- **WHEN:** When deploying network configuration changes across heterogeneous data centers where a small fraction of sites carries disproportionate global traffic.
- **WHY:** Omitting the core topology until the final rollout step prevents early canaries from catching spine-specific regressions; when the change finally hits all spines together, 4% of locations can knock out 50% of global HTTP requests.
- **PROOF:** Tom Strickx and Jeremy Hartman (Cloudflare June 21, 2022 outage postmortem) noting the stagger policy omitted Multi-Colo PoP (MCP) data centers until the final step, impacting 19 sites carrying 50% of global HTTP requests. ([source](https://blog.cloudflare.com/cloudflare-outage-on-june-21-2022/))

### `SRE-158` — clos_network_internal_load_balancing (`PRIMARY`)
- **DON'T:** DO NOT assume internal PoP load balancers will maintain cluster-proportional traffic distribution if BGP site-local prefix advertisements are withdrawn.
- **WHEN:** When operating Multi-Colo PoP Clos networks with unequally sized compute clusters behind BGP-dependent internal load balancers.
- **WHY:** Withdrawing site-local prefixes prevents the internal load balancer (e.g., Multimog) from forwarding requests between servers inside the PoP, forcing small compute clusters to absorb the same request volume as the largest clusters and overload.
- **PROOF:** Tom Strickx and Jeremy Hartman (Cloudflare June 21, 2022 outage postmortem) explaining how site-local prefix withdrawal disabled Multimog inter-server forwarding in MCPs and overloaded smaller compute clusters. ([source](https://blog.cloudflare.com/cloudflare-outage-on-june-21-2022/))

### `SRE-162` — clock_monotonicity_and_leap_seconds (`PRIMARY`)
- **DON'T:** NEVER subtract two calls to a non-monotonic wall-clock API (such as Go's pre-monotonic time.Now()) to measure request RTT or elapsed intervals.
- **WHEN:** When timing fast sub-second operations such as internal recursive DNS lookups across leap seconds or backward NTP adjustments.
- **WHY:** If the wall clock rewinds by 1 second during a leap second while an upstream resolver answers in milliseconds, end minus start produces a negative duration, breaking any code that assumes elapsed time is at worst zero.
- **PROOF:** John Graham-Cumming (Cloudflare Jan 1, 2017 leap second postmortem) showing RRDNS computed negative rtt values from Go's time.Now() during the New Year's Day leap second. ([source](https://blog.cloudflare.com/how-and-why-the-leap-second-affected-cloudflare-dns/))

### `SRE-163` — weighted_upstream_selection_panics (`PRIMARY`)
- **DON'T:** NEVER pass unvalidated or smoothed latency metrics into selection functions that panic on negative inputs (such as Go's rand.Int63n()).
- **WHEN:** When performing weighted upstream server selection using rolling or smoothed RTT measurements in production request paths.
- **WHY:** Although smoothing absorbs a single negative sample, several consecutive negative timestamps during a clock rewind pull the smoothed value below zero, causing rand.Int63n() to panic and fail CNAME DNS resolutions before contacting upstreams.
- **PROOF:** John Graham-Cumming (Cloudflare Jan 1, 2017 leap second postmortem) detailing how smoothed negative RTTs in RRDNS were passed to Go's rand.Int63n(), causing panics across 102 data centers. ([source](https://blog.cloudflare.com/how-and-why-the-leap-second-affected-cloudflare-dns/))

### `SRE-164` — non_monotonic_clock_defensive_guards (`PRIMARY`)
- **DON'T:** DO NOT record or retain negative timestamp deltas in performance-tracking state when forced to measure intervals with a non-monotonic clock.
- **WHEN:** When maintaining rolling server latency or health statistics in runtimes without a guaranteed monotonic clock source.
- **WHY:** Once a negative interval poisons smoothed state, the corrupted negative value persists across subsequent requests until the clock finishes rewinding or processes are restarted, continuously triggering selection errors.
- **PROOF:** John Graham-Cumming (Cloudflare Jan 1, 2017 leap second postmortem) explaining the patch where RRDNS checks for negative deltas and forgets current upstream performance until the clock stops rewinding. ([source](https://blog.cloudflare.com/how-and-why-the-leap-second-affected-cloudflare-dns/))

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

## Tier A — Empirical Failure Modes & Postmortems (88)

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

### `SRE-071` — service_mesh_sidecar_traffic (`PRIMARY`)
- **DON'T:** NEVER allow an application container behind an iptables-redirected sidecar proxy (like Istio istio-proxy/Envoy) to accept traffic before the proxy finishes fetching its initial Pilot configuration.
- **WHEN:** Running Kubernetes Pods in an Istio-style service mesh where iptables redirects all inbound and outbound pod traffic through a concurrently started Envoy sidecar.
- **WHY:** Kubernetes starts the application and istio-proxy containers simultaneously and routes traffic as soon as the app passes health checks; if Envoy has not yet received its initial configuration from Pilot, all redirected pod traffic is dropped until configuration converges.
- **PROOF:** kubernetes/kubernetes#65502: Istio pods using istio-proxy experience temporary traffic loss on startup when the app container becomes healthy before Envoy receives its initial config from Pilot. ([source](https://github.com/kubernetes/kubernetes/issues/65502))

### `SRE-072` — pod_container_startup_ordering (`PRIMARY`)
- **DON'T:** DO NOT rely on Kubernetes Pod scheduling or container ordering to delay an application container until a sibling sidecar container reports healthy.
- **WHEN:** Deploying multi-container Kubernetes Pods in which an application container requires an auxiliary sidecar container to be initialized before the app begins executing.
- **WHY:** Kubernetes launches all regular containers in a Pod in parallel without native inter-container startup dependencies, so an unguarded application starts and serves before its sidecar dependency is ready unless explicitly delayed via a startup script.
- **PROOF:** kubernetes/kubernetes#65502: Istio had to instruct developers to embed custom startup-delay scripts in every application container because Kubernetes starts all Pod containers concurrently. ([source](https://github.com/kubernetes/kubernetes/issues/65502))

### `SRE-073` — kubelet_swap_memory_eviction (`PRIMARY`)
- **DON'T:** NEVER run kubelet on Linux nodes with swap enabled in Kubernetes 1.8+ expecting kubelet to tolerate or manage swapped application memory.
- **WHEN:** Configuring Linux worker nodes running Kubernetes 1.8+ (following commit 71e8c8eba43a0fade6e4edfc739b331ba3cc658a and PR #31996) for JVM, Node.js, or cache-heavy workloads.
- **WHY:** Kubernetes memory eviction accounting does not know how to evaluate memory pressure or select pods to evict when Linux swaps out pages, so kubelet defaults to failing when swap is enabled on the host.
- **PROOF:** kubernetes/kubernetes#53533 (citing #31676, PR #31996, and commit 71e8c8eba43a0fade6e4edfc739b331ba3cc658a): Kubelet 1.8 fails by default when Linux swap is enabled. ([source](https://github.com/kubernetes/kubernetes/issues/53533))

### `SRE-074` — pod_node_metadata_rbac (`PRIMARY`)
- **DON'T:** DO NOT design workloads to query Kubernetes Node API objects from inside Pods or read node labels via the Downward API to detect availability zones, instance types, or local SSDs.
- **WHEN:** Building topology-aware or hardware-tuning cloud-native applications deployed across hardened or multi-tenant clusters (such as OpenShift default configurations).
- **WHY:** The Downward API does not expose arbitrary node labels, and querying the Node API object directly breaks on clusters like OpenShift where default RBAC blocks Pod access to Node objects because Node specs expose excessive cluster metadata.
- **PROOF:** kubernetes/kubernetes#40610: Downward API lacks node-label exposure (failure-zones, instance-types, local SSD) and OpenShift default configuration blocks pod access to Node objects. ([source](https://github.com/kubernetes/kubernetes/issues/40610))

### `SRE-075` — kubelet_http_probe_churn (`PRIMARY`)
- **DON'T:** NEVER treat intermittent HTTP readiness or liveness probe Client.Timeout failures as proof that the target container process is unresponsive in high-churn clusters.
- **WHEN:** Operating clusters with a high volume of short-lived Pods alongside DaemonSets or services checked via kubelet httpGet probes.
- **WHY:** Under heavy short-lived pod churn, kubelet prober.go HTTP requests intermittently stall with "net/http: request canceled while waiting for connection (Client.Timeout exceeded while awaiting headers)" on ~50% of DaemonSet pods on affected nodes even while the underlying nginx container serves traffic normally.
- **PROOF:** kubernetes/kubernetes#89898: Readiness probes on a default-nginx-daemonset failed with Client.Timeout exceeded while awaiting headers on ~50% of pods only on nodes in a cluster with many short-lived pods, despite nginx working fine. ([source](https://github.com/kubernetes/kubernetes/issues/89898))

### `SRE-076` — probe_load_test_fidelity (`PRIMARY`)
- **DON'T:** DO NOT sign off on kubelet httpGet probe timeouts and thresholds using staging clusters that have identical Kubernetes configurations but steady, long-lived workloads.
- **WHEN:** Validating DaemonSet or Pod readiness/liveness probe configurations prior to deploying into production clusters that churn large numbers of short-lived Pods.
- **WHY:** Connection and header-await latency in kubelet's prober.go depends on node-level pod lifecycle churn rather than just static cluster config, so identical configurations on low-churn clusters fail to reproduce the intermittent Client.Timeout probe failures seen in high-churn production clusters.
- **PROOF:** kubernetes/kubernetes#89898: Operators could not reproduce the Client.Timeout readiness probe failures on other clusters with the exact same configuration because only the cluster with a large number of short-lived pods triggered it. ([source](https://github.com/kubernetes/kubernetes/issues/89898))

### `SRE-077` — kubectl_cp_large_transfers (`PRIMARY`)
- **DON'T:** NEVER use kubectl cp to extract large files or directories (>= 1.7 GB, such as database tarballs) from a running container in Kubernetes.
- **WHEN:** Pulling backups, dumps, or multi-gigabyte artifacts from a Pod's PersistentVolume or container filesystem via kubectl cp (observed on Kubernetes v1.8.6 server / v1.8.5 client).
- **WHY:** The kubectl cp stream aborts mid-transfer after 10 to 14 seconds with "error: unexpected EOF" and writes no output file regardless of whether the source file resides on a PersistentVolume or the container's local image filesystem.
- **PROOF:** kubernetes/kubernetes#60140: Running "kubectl cp infra-cassandra-global-0:cassandra.tar.gz ..." on a 1.7 GB archive failed reproducibly after 10-14s with "error: unexpected EOF" on both PVs and image filesystems. ([source](https://github.com/kubernetes/kubernetes/issues/60140))

### `SRE-078` — nonroot_volume_permissions (`PRIMARY`)
- **DON'T:** DO NOT mount default emptyDir or hostDir volumes into containers running as a non-root USER without explicitly handling root ownership and restrictive directory modes.
- **WHEN:** Running containers with a non-root USER directive in the image while mounting Kubernetes emptyDir or hostDir volumes.
- **WHY:** Kubernetes/Docker creates emptyDir mount points owned by root:root with mode 750 (blocking all non-root read/write/traverse access) and hostDir mount points owned by root:root with mode 755 (blocking non-root writes), causing immediate permission failures inside the container.
- **PROOF:** kubernetes/kubernetes#2630: emptyDir volumeMounts are created as root:root with 750 permissions and hostDir with 755 permissions, preventing non-root USER containers from accessing them. ([source](https://github.com/kubernetes/kubernetes/issues/2630))

### `SRE-079` — kubelet_pleg_node_flapping (`PRIMARY`)
- **DON'T:** NEVER ignore recurring KubeletNotReady events citing PLEG inactivity as transient network noise when worker nodes flap between Ready and NotReady.
- **WHEN:** Observing worker nodes (such as CoreOS 1353.7.0 / kernel 4.9.24 running Kubernetes 1.6.2) repeatedly dropping from Ready to NotReady in kubelet logs.
- **WHY:** Kubelet's Pod Lifecycle Event Generator (PLEG) enforces a hard 3m0s health threshold; once PLEG goes unseen for longer than 3m0s (e.g., 3m7.6s), kubelet transitions the node status to Ready=False (Reason: KubeletNotReady), causing multi-node Ready/NotReady flapping.
- **PROOF:** kubernetes/kubernetes#45419: 2-3 worker nodes in a 3-worker cluster repeatedly flapped to NotReady with "PLEG is not healthy: pleg was last seen active 3m7.629592089s ago; threshold is 3m0s". ([source](https://github.com/kubernetes/kubernetes/issues/45419))

### `SRE-080` — pod_disruption_budget_immutability (`PRIMARY`)
- **DON'T:** NEVER attempt to update spec.minAvailable in-place via kubectl apply on an existing policy/v1beta1 PodDisruptionBudget when scaling a StatefulSet.
- **WHEN:** Growing StatefulSet replica counts (e.g., elasticsearch-master on Kubernetes 1.5/1.6) and mutating the matching PodDisruptionBudget manifest in-place.
- **WHY:** The policy/v1beta1 PodDisruptionBudget spec field is immutable in the Kubernetes API server, so re-applying a changed minAvailable (e.g., from 2 to 3) is rejected with "spec: Forbidden: updates to poddisruptionbudget spec are forbidden", halting declarative rollout pipelines.
- **PROOF:** kubernetes/kubernetes#45398: Running "kubectl apply" to change spec.minAvailable from 2 to 3 on PodDisruptionBudget "elasticsearch-master" failed with "Forbidden: updates to poddisruptionbudget spec are forbidden". ([source](https://github.com/kubernetes/kubernetes/issues/45398))

### `SRE-081` — apiserver_tls_handshake_outage (`PRIMARY`)
- **DON'T:** DO NOT dismiss intermittent kubectl "TLS handshake timeout" errors that succeed on retry as benign client flakiness without checking apiserver TLS EOF and loopback reflector logs.
- **WHEN:** Debugging clusters where kubectl sporadically fails with "net/http: TLS handshake timeout" while occasional retries still succeed.
- **WHY:** Occasional retry success can mask severe control-plane distress where thousands of minion requests fail with "http: TLS handshake error ... EOF" in kube-apiserver.log and internal reflector.go watches fail with "dial tcp 127.0.0.1:8080: connection refused" on ResourceQuota, Secret (service-account-token), ServiceAccount, LimitRange, and Namespace.
- **PROOF:** kubernetes/kubernetes#13382: Over 4,000 TLS handshake errors/EOF from minions and reflector.go "dial tcp 127.0.0.1:8080: connection refused" failures occurred simultaneously with intermittent kubectl TLS handshake timeouts. ([source](https://github.com/kubernetes/kubernetes/issues/13382))

### `SRE-082` — cgroup_kernel_memory_leak (`PRIMARY`)
- **DON'T:** NEVER run Kubernetes 1.9.x or enable container kernel memory accounting on Linux kernels older than 4.0 (such as RHEL/CentOS 3.10.0-514.16.1.el7.x86_64)
- **WHEN:** Upgrading or running Kubernetes 1.9.x (runc/libcontainer) or specifying --kernel-memory limits on Linux < 4.0 nodes experiencing pod create/delete churn
- **WHY:** Kubernetes 1.9.0 removed the 'if d.config.KernelMemory != 0' guard in runc/libcontainer/cgroups/fs/memory.go, unconditionally calling EnableKernelMemoryAccounting(path). On unstable < 4.0 kernels like 3.10.0-514.16.1.el7.x86_64, kernel memory accounting leaks cgroup css_ids on container teardown; after > 65535/3 pod create/delete cycles, css_id exceeds 65535, kubelet reports 'cgroup no space left on device', containers/JVMs crash randomly, and the node hangs until restarted.
- **PROOF:** kubernetes/kubernetes#61937: upgrading from k8s 1.6.4 to 1.9.0 on kernel 3.10.0-514.16.1.el7.x86_64 leaked cgroup css_ids past 65535 after >65535/3 pod cycles, triggering 'cgroup no space left on device', random JVM crashes, and node hangs requiring reboot. ([source](https://github.com/kubernetes/kubernetes/issues/61937))

### `SRE-083` — pvc_node_affinity_autoscaler_deadlock (`PRIMARY`)
- **DON'T:** DO NOT leave stale volume.kubernetes.io/selected-node annotations on unbound Pending WaitForFirstConsumer PVCs after Cluster Autoscaler deletes the target node
- **WHEN:** Using a WaitForFirstConsumer StorageClass (e.g., ebs.csi.aws.com) with Cluster Autoscaler (v1.20 on k8s v1.19 EKS) when a node is scaled down before PV provisioning and attachment finish
- **WHY:** persistent-volume-binder annotates the unbound Pending PVC with volume.kubernetes.io/selected-node pointing to the scheduled node, and that annotation is never cleared if Cluster Autoscaler deletes the node before the PV is provisioned and attached. Cluster Autoscaler then treats the Pod/PVC as bound to a non-existent node, refuses to scale up a replacement node, and leaves the Pod permanently Pending until the annotation is manually deleted.
- **PROOF:** kubernetes/kubernetes#100485: on AWS EKS v1.19.6 with ebs.csi.aws.com and cluster-autoscaler v1.20, deleting node ip-10-0-92-212.ec2.internal before PV provisioning completed left volume.kubernetes.io/selected-node intact on the Pending PVC, deadlocking scale-up until manual annotation removal. ([source](https://github.com/kubernetes/kubernetes/issues/100485))

### `SRE-084` — deployment_revision_history_unbounded (`PRIMARY`)
- **DON'T:** DO NOT omit spec.revisionHistoryLimit in Kubernetes Deployment manifests when cluster defaults retain all historical ReplicaSets
- **WHEN:** Creating or managing Kubernetes Deployments with recurring rollouts in clusters where an unset spec.revisionHistoryLimit keeps unlimited revisions
- **WHY:** When spec.revisionHistoryLimit is left unspecified and defaults to keeping all revisions, every Deployment rollout leaves behind its prior ReplicaSet with no automatic garbage-collection mechanism, resulting in unbounded creation and accumulation of dozens of stale ReplicaSets.
- **PROOF:** kubernetes/kubernetes#23597: omitting deployment.spec.revisionHistoryLimit defaulted to keeping all ReplicaSets across normal rollouts, accumulating dozens of uncleaned ReplicaSets. ([source](https://github.com/kubernetes/kubernetes/issues/23597))

### `SRE-085` — container_kernel_networking (`PRIMARY`)
- **DON'T:** NEVER run Docker 0.10.0 container workloads on Ubuntu 12.04 with Linux kernel 3.8.0-25-generic without upgrading the kernel or runtime.
- **WHEN:** When attaching to or logging into containers on Ubuntu 12.04 running kernel 3.8.0-25-generic with Docker 0.10.0, even when check-config.sh reports all checks passing.
- **WHY:** Container network namespace teardown leaks loopback references, causing kernel logs "unregister_netdevice: waiting for lo to become free. Usage count = 3", unkillable Ctrl-C sessions, and task "docker" hanging >120s in D-state inside __mutex_lock_slowpath / copy_net_ns before crashing the kernel.
- **PROOF:** moby/moby#5618 (Docker 0.10.0 / go1.2.1 on Ubuntu 12.04 kernel 3.8.0-25-generic: task docker:1024 blocked >120s with lo usage count = 3). ([source](https://github.com/moby/moby/issues/5618))

### `SRE-086` — dockerfile_syntax_parsing (`PRIMARY`)
- **DON'T:** NEVER paste raw multi-line shell scripts with inline comments, empty lines, or Windows backslashes directly into a backslash-continued Dockerfile RUN instruction.
- **WHEN:** When authoring multi-line RUN commands in Dockerfiles without heredoc notation, especially when combining commands into one layer or targeting Windows containers.
- **WHY:** The Dockerfile parser handles empty lines, comment lines, and backslash escapes before the shell sees the command, so comment lines do not behave like regular shell comments, empty lines must be avoided, and default backslash escaping breaks Windows scripts unless the escape= directive is overridden.
- **PROOF:** moby/moby#34423 (citing PR #33719 on empty lines, PR #34333 on Dockerfile comment parsing vs shell behavior, and PR #22268 on Windows escape handling). ([source](https://github.com/moby/moby/issues/34423))

### `SRE-087` — docker_build_caching (`PRIMARY`)
- **DON'T:** NEVER pass only the final target image to --cache-from when running a multi-stage docker build expecting intermediate builder stages to use cache.
- **WHEN:** When building a multi-stage Dockerfile (such as FROM busybox as builder followed by COPY --from=builder) with docker build --cache-from <final_image>.
- **WHY:** Passing --cache-from disables local build cache lookup, and because the final image lacks the intermediate pre-stage layers, every pre-stage instruction misses cache and rebuilds from scratch unless each pre-stage is separately tagged and explicitly added to --cache-from.
- **PROOF:** moby/moby#34715 (multi-stage busybox builder reproduces Step 2/5 cache miss and re-execution when --cache-from test:latest is passed, citing #32612). ([source](https://github.com/moby/moby/issues/34715))

### `SRE-088` — container_build_capabilities (`PRIMARY`)
- **DON'T:** NEVER put installation or setup steps requiring mknod, FUSE (e.g., encfs), or privileged kernel capabilities inside a standard Dockerfile RUN instruction.
- **WHEN:** When building a container image with docker build that requires creating device nodes or mounting FUSE filesystems during image creation.
- **WHY:** Unlike docker run --privileged, docker build has no privileged flag or capability-removal override, causing mknod and privileged filesystem setup to fail inside RUN steps and forcing manual docker run --privileged commits into a separate base image.
- **PROOF:** moby/moby#1916 (installing FUSE for encfs fails during Dockerfile build because mknod is unsupported without privileged execution). ([source](https://github.com/moby/moby/issues/1916))

### `SRE-089` — docker_swarm_security_capabilities (`PRIMARY`)
- **DON'T:** NEVER migrate hardware-accessing containers (such as ARM GPIO workloads writing to /dev/mem) from standalone docker run or classic Swarm to Swarm mode expecting --cap-add support.
- **WHEN:** When deploying IoT or hardware-interfacing services via docker service create in Docker Swarm mode on ARM or Linux nodes.
- **WHY:** Swarm mode omits the --cap-add flag and elevated privilege mechanism present in regular/classic Swarm, blocking service tasks from acquiring the capabilities needed to write to /dev/mem or access GPIO pins.
- **PROOF:** moby/moby#25885 (Swarm mode lacks --cap-add required to write to /dev/mem for GPIO pin access on ARM devices). ([source](https://github.com/moby/moby/issues/25885))

### `SRE-090` — docker_swarm_scheduling_ha (`PRIMARY`)
- **DON'T:** NEVER assume a single docker service create with multiple replicas provides high availability across Swarm nodes without explicit per-node anti-affinity constraints.
- **WHEN:** When deploying replicated services via docker service create in Docker Swarm to survive single-server failures or planned node shutdowns.
- **WHY:** Swarm mode lacks a --max-replicas-per-node constraint on docker service create, so the scheduler can place multiple replicas onto the same node and a single server outage takes the service offline unless split into separate constrained services.
- **PROOF:** moby/moby#26259 (operator forced to split one service into 3 separate services with per-node allocation constraints because docker service create cannot cap replicas per node). ([source](https://github.com/moby/moby/issues/26259))

### `SRE-091` — dockerfile_copy_semantics (`PRIMARY`)
- **DON'T:** NEVER use wildcard globs like COPY files/* /dest/ in a Dockerfile if you expect subdirectories inside the source directory to retain their folder structure.
- **WHEN:** When copying a source directory containing both top-level files and nested subdirectories using a glob pattern in a Dockerfile COPY instruction.
- **WHY:** Dockerfile COPY glob expansion descends into matched subdirectories and flattens their files directly into the destination directory (placing files/dir/dirfile1 at /test/dirfile1), silently destroying the expected directory hierarchy inside the image.
- **PROOF:** moby/moby#15858 (COPY files/* /test/ on Docker 1.8.0/1.8.1 copied files/dir/dirfile1..3 directly into /test/ alongside file1..3). ([source](https://github.com/moby/moby/issues/15858))

### `SRE-092` — container_dns_resolution (`PRIMARY`)
- **DON'T:** NEVER rely on default Docker DNS auto-detection on Ubuntu hosts running dnsmasq inside networks that block external DNS, nor leave manual daemon config fixes unmanaged across Docker updates.
- **WHEN:** When running Docker on Linux hosts using local loopback DNS stubs (127.0.0.1 or 127.0.1.1 in /etc/resolv.conf, such as Ubuntu 12.04–16.04 with dnsmasq) in networks blocking 8.8.8.8.
- **WHY:** Docker discards loopback nameservers in /etc/resolv.conf and silently hardcodes Google's 8.8.8.8 inside containers instead of discovering the host's real upstream DNS (e.g., 10.1.1.3 via nmcli), breaking all container DNS resolution; additionally, Docker package updates overwrite manual daemon config workarounds.
- **PROOF:** moby/moby#23910 (Ubuntu 16.04 with /etc/resolv.conf 127.0.1.1 and nmcli IP4.DNS 10.1.1.3 causes docker run busybox nslookup google.com to query 8.8.8.8 and fail; Docker updates overwrite daemon config). ([source](https://github.com/moby/moby/issues/23910))

### `SRE-093` — docker_build_context_filtering (`PRIMARY`)
- **DON'T:** NEVER use directory wildcard exception patterns like !*/*.txt in a .dockerignore allowlist after a broad * exclusion rule.
- **WHEN:** When writing an allowlist-style .dockerignore (starting with * followed by ! negation patterns) to include files inside wildcarded subdirectories.
- **WHY:** The .dockerignore parser does not support wildcard directory globs in exception rules, so !*/*.txt silently fails to re-include nested files such as ./recipes/cake.txt while explicit directory rules like !photos/*.jpeg succeed, omitting required files from the build context.
- **PROOF:** moby/moby#30018 (with * and !*/*.txt in .dockerignore, ./recipes/cake.txt is missing from the COPY . ./ image while !hi.txt and !photos/*.jpeg are preserved). ([source](https://github.com/moby/moby/issues/30018))

### `SRE-094` — docker_desktop_networking (`PRIMARY`)
- **DON'T:** NEVER assume containers running on Docker for Mac can reach non-containerized host services via a docker0 bridge gateway IP as on Linux.
- **WHEN:** When running Docker 1.11.1+ on macOS (darwin/amd64 client with the 4.4.9-moby Linux VM server) and attempting container-to-host connections to local services like Redis.
- **WHY:** Docker for Mac executes the daemon inside a Linux VM rather than directly on the macOS host kernel, so no docker0 bridge exists between containers and macOS host processes and bridge-gateway routing patterns that work on Ubuntu fail completely.
- **PROOF:** moby/moby#22753 (Docker 1.11.1 darwin/amd64 client against 4.4.9-moby Alpine Linux VM has no docker0 interface and cannot connect to local Redis on the Mac host). ([source](https://github.com/moby/moby/issues/22753))

### `SRE-095` — docker_build_concurrency (`PRIMARY`)
- **DON'T:** NEVER run parallel docker build invocations concurrently against a single dockerd daemon on CI build servers instead of serializing them.
- **WHEN:** Running multiple docker build steps concurrently against a shared dockerd daemon on Docker 1.1.2 through 1.4.0 build servers.
- **WHY:** Concurrent docker build jobs contend on the single daemon so total elapsed completion time scales super-linearly beyond n * single_build_time (321.406s for 20 concurrent builds vs ~168s sequential at 8.411s each), turning 20-minute CI builds into multi-hour runs.
- **PROOF:** moby/moby#9656 and dnephin/dockerd-load-test benchmarks on Docker 1.3.3/1.4.0: 1 build takes 8.411s, 2 builds 19.825s, 3 builds 30.438s, 4 builds 41.650s, 5 builds 54.865s, 10 builds 115.551s, and 20 concurrent builds take 321.406s. ([source](https://github.com/moby/moby/issues/9656))

### `SRE-096` — docker_swarm_kernel_tuning (`PRIMARY`)
- **DON'T:** DO NOT migrate or deploy workloads requiring custom ulimits, sysctls, or seccomp profiles onto Docker Swarm via docker service create.
- **WHEN:** Deploying stateful or high-descriptor workloads such as ELK 5 onto Docker Swarm mode where container startup requires custom --ulimit, --sysctl, or --security-opt flags.
- **WHY:** docker service create omits the kernel and container runtime flags available in standalone docker run (--security-opt, --sysctl, --ulimit, and --container-args), leaving no Swarm service mechanism to raise file-descriptor or memlock limits or relax seccomp and blocking service deployment.
- **PROOF:** moby/moby#25209 documenting ELK 5 deployment blocked on Swarm mode because docker service create lacks --security-opt seccomp=unconfined, --ulimit memlock=-1, --ulimit nofile=102400, and --sysctl. ([source](https://github.com/moby/moby/issues/25209))

### `SRE-097` — dockerfile_copy_chown_interpolation (`PRIMARY`)
- **DON'T:** NEVER pass Dockerfile ARG or ENV variables (such as $owner) into COPY --chown or ADD --chown flags.
- **WHEN:** Building Docker images on Docker 17.09.0-ce (API 1.32) where a Dockerfile attempts to parameterize file ownership via ARG owner and COPY --chown=$owner or ADD --chown=$owner.
- **WHY:** The Dockerfile builder does not interpolate ARG or ENV variables inside the --chown flag and instead performs UID/GID lookup on the literal "$owner" string, immediately failing docker build with a missing-user error.
- **PROOF:** moby/moby#35018 on Docker 17.09.0-ce (API 1.32): ADD --chown=$owner . /tmp/build/platform3 fails with "unable to convert uid/gid chown string to host mapping: can't find uid for user $owner: no such user: $owner". ([source](https://github.com/moby/moby/issues/35018))

### `SRE-098` — docker_volume_uid_portability (`PRIMARY`)
- **DON'T:** DO NOT hardcode a fixed numeric UID in COPY --chown (e.g., --chown=1000) for build containers that write artifacts back to a host-mounted Docker volume.
- **WHEN:** Running non-root build containers (such as dropping privileges via gosu in ENTRYPOINT) that share generated artifacts with heterogeneous host machines via a mounted Docker volume.
- **WHY:** Files created on the mounted volume inherit the container's hardcoded numeric UID (such as 1000) on the host filesystem, making artifacts inaccessible on any host lacking a matching UID 1000 user, while Dockerfile COPY --chown cannot dynamically accept host UIDs through ARG.
- **PROOF:** moby/moby#35018: pairing a gosu non-root base image and COPY --chown=1000 with a host-mapped Docker volume forces host machines to have UID 1000 to access generated build files, while dynamic ARG owner parameterization is rejected by docker build. ([source](https://github.com/moby/moby/issues/35018))

### `SRE-099` — systemd_resolved_dhcp_churn (`PRIMARY`)
- **DON'T:** DO NOT rely on systemd-resolved to auto-recover DNS after WAN DHCP lease drops or IP/route flaps without restarting the service.
- **WHEN:** Running systemd-resolved (v242+) with static upstream DNS= servers and empty FallbackDNS= on a host whose WAN interface loses its DHCP lease or changes IPs/routes.
- **WHY:** Following WAN IP/route changes, systemd-resolved logs 'Using degraded feature set (UDP)' and 'Using degraded feature set (TCP)' for configured upstream servers and remains wedged on stale network state, breaking all DNS resolution (observed for 10 hours) until systemctl restart systemd-resolved clears it.
- **PROOF:** systemd/systemd#13432 (Debian testing, systemd 242: WAN DHCP lease loss caused 'Using degraded feature set (UDP)' and '(TCP)' for 1.1.1.1 and 1.0.0.1, wedging DNS for 10 hours until systemctl restart systemd-resolved). ([source](https://github.com/systemd/systemd/issues/13432))

### `SRE-100` — dns_stub_lan_proxying (`PRIMARY`)
- **DON'T:** NEVER forward LAN DNS traffic into systemd-resolved's 127.0.0.53 stub listener with an empty FallbackDNS= and no daemon health-restart hook.
- **WHEN:** Exposing systemd-resolved's local stub 127.0.0.53:53 to a LAN via a socat forwarder bound only to a LAN device unit while FallbackDNS= is cleared in resolved.conf.
- **WHY:** A single local systemd-resolved degraded-feature-set wedge after a WAN route/DHCP glitch turns into a silent, multi-hour LAN-wide DNS blackout because the proxy service stays alive (bound only to the LAN interface) and keeps forwarding client queries into a dead 127.0.0.53:53 stub with no fallback resolvers.
- **PROOF:** systemd/systemd#13432 (home-dns-proxy.service using socat to forward UDP port 53 to 127.0.0.53:53 with FallbackDNS= empty suffered a 10-hour DNS outage until systemd-resolved was manually restarted). ([source](https://github.com/systemd/systemd/issues/13432))

### `SRE-101` — vpn_dns_leak_resolved (`PRIMARY`)
- **DON'T:** DO NOT assume configuring a VPN as the default IP gateway and pushing DNS via VPN DHCP prevents ISP DNS leaks under systemd-resolved.
- **WHEN:** Connecting a Linux host where systemd-resolved (e.g., systemd 232) controls /etc/resolv.conf to a VPN configured as the default gateway that pushes DNS servers via DHCP.
- **WHY:** Even though all IP packet traffic routes over the VPN tunnel, systemd-resolved continues sending DNS queries to the underlying ISP DNS server rather than the VPN-pushed DNS server, causing polluted, censored, or leaked resolution while operators assume full VPN isolation.
- **PROOF:** systemd/systemd#6076 (Ubuntu 17.04, systemd 232: setting VPN as default gateway with DHCP-pushed DNS still routed domain name resolution to the ISP's polluted DNS server via systemd-resolved). ([source](https://github.com/systemd/systemd/issues/6076))

### `SRE-102` — remote_filesystem_mount_units (`PRIMARY`)
- **DON'T:** DO NOT replace retry-capable mount scripts with bare systemd .mount units for transient-error-prone remote filesystems like Lustre.
- **WHEN:** Migrating custom SysV init mount retry scripts to native systemd .mount units (systemd <= 231) for clustered/remote filesystems such as Lustre that fail sporadically on initial mount attempts.
- **WHY:** Systemd .mount units provide TimeoutSec= to bound blocking mounts rather than a retry loop; when a transient remote filesystem glitch causes the mount command to return an error immediately, systemd marks the unit failed without retrying even though a retry would succeed.
- **PROOF:** systemd/systemd#4468 (Lustre remote filesystem mounts failing immediately on transient errors under systemd <= 231 .mount units where TimeoutSec cannot replace SysV init retry loops). ([source](https://github.com/systemd/systemd/issues/4468))

### `SRE-103` — systemd_mount_unit_synchronization (`PRIMARY`)
- **DON'T:** DO NOT trust a zero exit status from manual mount(8) when a stale or failed systemd .mount unit exists for that mountpoint.
- **WHEN:** Running mount manually on a systemd host after hardware/power transitions (such as hibernation, undocking/redocking USB storage, or fstab device-timeout failures) left a .mount unit bound to an inactive .device unit.
- **WHY:** The kernel mounts the filesystem and mount(8) exits 0, but systemd sees the mountpoint's generated .mount unit is BindsTo an inactive .device unit and silently unmounts the filesystem immediately afterward, leaving the mountpoint empty until systemctl daemon-reload is run.
- **PROOF:** systemd/systemd#1741 (sudo mount /mnt/attorney/ succeeded in kernel EXT4-fs logs at 20:28:20, then systemd[1] logged 'Unit is bound to inactive unit dev-disk-by\\x2dlabel-attorney.device. Stopping, too.' and unmounted it until systemctl daemon-reload). ([source](https://github.com/systemd/systemd/issues/1741))

### `SRE-104` — luks_crypttab_shutdown_unmount (`PRIMARY`)
- **DON'T:** DO NOT upgrade cryptsetup to 2.0.0–2.0.2 alongside systemd 237–238 without validating clean LUKS deactivation during shutdown.
- **WHEN:** Building or deploying systemd 237.0 or 238.0 linked against cryptsetup 2.0.0–2.0.2 on systems with LUKS1 encrypted volumes configured in /etc/crypttab (e.g., luks,timeout=180).
- **WHY:** During system shutdown, systemd-cryptsetup@<name>.service fails with 'Failed to deactivate: Device or resource busy' and exits with code 1 for every mounted /etc/crypttab LUKS device, preventing clean cryptographic teardown of encrypted block devices.
- **PROOF:** systemd/systemd#8472 (Manjaro/Arch with systemd 237.0/238.0 built against cryptsetup 2.0.0–2.0.2 logged 'Failed to deactivate: Device or resource busy' and exit status 1 for every /etc/crypttab LUKS device on shutdown, whereas cryptsetup 1.7.5 succeeded cleanly). ([source](https://github.com/systemd/systemd/issues/8472))

### `SRE-105` — power_management_hibernation (`PRIMARY`)
- **DON'T:** NEVER set HibernateDelaySec= in systemd 253+ assuming low-battery emergency hibernation remains active as a safety net.
- **WHEN:** Configuring suspend-then-hibernate with any explicit HibernateDelaySec= timeout on hosts running systemd v253 or later.
- **WHY:** Setting HibernateDelaySec= to any value disables systemd's automated battery-drain estimate and low-battery hibernation trigger; if the configured delay exceeds remaining battery capacity during suspend, the system drains completely to power-off and loses state instead of hibernating.
- **PROOF:** systemd/systemd#26498 (citing systemd v253 release notes: setting HibernateDelaySec= to any value disables automated battery-drain estimation and automated low-battery hibernation). ([source](https://github.com/systemd/systemd/issues/26498))

### `SRE-106` — ifupdown_systemd_resolved_interop (`PRIMARY`)
- **DON'T:** DO NOT revert an Ubuntu 18.04+ server from Netplan to /etc/network/interfaces static dns-nameservers while leaving resolvconf pointing at systemd-resolved's 127.0.0.53 stub.
- **WHEN:** Configuring static IPv4 networking via legacy ifupdown (/etc/network/interfaces with dns-nameservers) instead of Netplan on a host where resolvconf points /etc/resolv.conf at 127.0.0.53.
- **WHY:** By bypassing Netplan/systemd-networkd, ifupdown's dns-nameservers entries are not registered as active per-link resolvers in systemd-resolved, so queries hitting the 127.0.0.53 stub fail globally with SERVFAIL and 'No appropriate name servers or networks for name found'.
- **PROOF:** systemd/systemd#10298 (Ubuntu 18.04 server, systemd 237-3ubuntu10.3: replacing Netplan with /etc/network/interfaces dns-nameservers 1.0.0.1 left /etc/resolv.conf on 127.0.0.53, breaking ping, nslookup with SERVFAIL, and systemd-resolve with 'No appropriate name servers or networks for name found'). ([source](https://github.com/systemd/systemd/issues/10298))

### `SRE-107` — systemd_live_reexec_regressions (`PRIMARY`)
- **DON'T:** DO NOT assume an in-place systemd package upgrade without a reboot leaves sleep/suspend behavior intact until the next reboot.
- **WHEN:** Upgrading systemd in place (e.g., 255 to 256 on Linux 6.9.x/6.10-rc6) on a live host without rebooting, where package upgrades re-execute PID 1 immediately.
- **WHY:** Because systemd restarts itself in place on package upgrade without a system reboot, new PID 1 behavior takes effect immediately against running user tasks and can keep runnable processes in TASK_ON_RQ_QUEUED (p->on_rq == TASK_ON_RQ_QUEUED), causing >50% of suspend transitions to abort after the 20s kernel freezer timeout.
- **PROOF:** systemd/systemd#33626 (Arch Linux, kernel 6.9.x/6.10.0-rc6: upgrading systemd 255 -> 256 without rebooting caused 2/4 systemctl suspend attempts to fail after 20.009s with 'Freezing user space processes failed' on task 'jay' stuck in TASK_ON_RQ_QUEUED, while downgrading to 255 succeeded 4/4 times). ([source](https://github.com/systemd/systemd/issues/33626))

### `SRE-108` — coredump_compression_resource_exhaustion (`PRIMARY`)
- **DON'T:** NEVER configure systemd-coredump to use high-level XZ (xz -9) compression on memory-constrained or crash-looping production hosts.
- **WHEN:** Capturing multi-gigabyte process coredumps (~2 GB) via systemd-coredump on production hosts with bounded RAM or strict crash-recovery SLAs.
- **WHY:** Compressing a ~2.07 GB coredump with xz -9 takes 182.56 seconds (~85x slower than zstd's 2.14s and ~118x slower than lz4's 1.55s) and spikes to 691,460 kB (~691 MB) max RSS (>160x zstd's 4.26 MB RSS), saturating CPU and risking secondary OOM kills during crash storms for only marginal size savings over zstd (33 MB vs 55 MB).
- **PROOF:** systemd/systemd#8097 (Empirical benchmark on 2,066,980 kB coredumps: xz -9 took 182.56s and 691,460 kB max RSS vs zstd default at 2.14s and 4,260 kB max RSS, and lz4 at 1.55s and 7,084 kB max RSS). ([source](https://github.com/systemd/systemd/issues/8097))

### `SRE-109` — coredump_decompression_overhead (`PRIMARY`)
- **DON'T:** DO NOT default to XZ-compressed coredumps when incident responders must decompress multi-gigabyte dumps rapidly inside constrained triage containers.
- **WHEN:** Decompressing multi-gigabyte systemd-coredump artifacts during live incident triage under tight container memory limits or MTTR constraints.
- **WHY:** Decompressing an xz -9 ~2.07 GB coredump takes 5.67 seconds and 67,696 kB max RSS (while gzip takes 8.36s), whereas zstd decompresses in 1.16s using only 3,256 kB RSS (~20x less memory than xz -9 and less than half lz4's 7,012 kB RSS), slowing post-mortem pipelines and inflating triage worker memory footprints.
- **PROOF:** systemd/systemd#8097 (Decompression benchmark on ~2.07 GB coredumps: xz -9 took 5.67s and 67,696 kB max RSS, gzip took 8.36s, lz4 took 1.03s and 7,012 kB RSS, while zstd took 1.16s and 3,256 kB RSS). ([source](https://github.com/systemd/systemd/issues/8097))

### `SRE-110` — uki_secureboot_boot_debugging (`PRIMARY`)
- **DON'T:** DO NOT rely on disabling SecureBoot to pass ad-hoc kernel debug cmdline flags when booting Unified Kernel Images (UKIs) in production.
- **WHEN:** Debugging a failing kernel boot on a UEFI host configured with Type-2 EFI Unified Kernel Images (UKIs) whose signed .cmdline suppresses verbose logs (e.g., quiet rhgb).
- **WHY:** UKIs bind vmlinuz, initrd, and .cmdline under one SecureBoot cryptographic signature, preventing bootloaders from safely accepting arbitrary user-entered cmdline flags like debug; disabling SecureBoot to inject debug flags breaks the trust boundary and leaves OS integrity questionable even after SecureBoot is re-enabled.
- **PROOF:** systemd/systemd#24539 (Type-2 EFI UKI SecureBoot limitation: embedded .cmdline such as 'console=ttyS0 console=tty0 quiet rhgb' cannot be replaced with 'debug' without breaking SecureBoot signature coverage or disabling SecureBoot and compromising OS integrity). ([source](https://github.com/systemd/systemd/issues/24539))

### `SRE-111` — journald_audit_activation (`PRIMARY`)
- **DON'T:** NEVER allow systemd-journald (via server_open_audit()) to enable the Linux kernel audit subsystem implicitly when auditd is disabled.
- **WHEN:** When running systemd-journald on Linux hosts where kernel auditing is intentionally disabled for performance or managed strictly by auditd.
- **WHY:** Calling server_open_audit() activates kernel-level auditing even if the operator never enabled auditd, imposing syscall and audit overhead across the host; journald should only attach to the audit multicast group and listen when audit is already enabled.
- **PROOF:** systemd/systemd#959 and Red Hat Bugzilla #1227379#c25 (Steve Grubb): journald's server_open_audit() forcibly enabled kernel auditing even when admins left audit off, rather than passively listening on the audit multicast group. ([source](https://github.com/systemd/systemd/issues/959))

### `SRE-112` — kernel_audit_performance (`PRIMARY`)
- **DON'T:** DO NOT enable Linux kernel auditing even temporarily after boot on peak-performance or latency-critical production servers.
- **WHEN:** When operating high-throughput or latency-sensitive Linux nodes that require minimal kernel syscall overhead.
- **WHY:** Enabling the Linux kernel audit subsystem at runtime degrades system performance globally, and peak kernel performance cannot be guaranteed unless auditing remains disabled since boot and is never turned on.
- **PROOF:** systemd/systemd#959 citing Red Hat Bugzilla #1227379#c25: "enabling audit will slow the system down. If you want the highest performance of your system, audit must be disabled since boot and never turned on." ([source](https://github.com/systemd/systemd/issues/959))

### `SRE-113` — audit_log_classification (`PRIMARY`)
- **DON'T:** NEVER ingest kernel audit events into systemd-journald or forward them to syslog without explicit provenance-aware filtering controls.
- **WHEN:** When running multi-classification or regulated Linux systems where kernel audit logs carry higher sensitivity than general application logs.
- **WHY:** Because journald is the only component tracking log stream provenance, unconditionally pulling audit records into journald or relaying them to syslog mixes Top Secret audit data with unclassified logs and causes unintended data reclassification.
- **PROOF:** systemd/systemd#959 (Bugzilla #1227379#c25): journald lacked separate opt-in toggles for audit ingestion and syslog forwarding, risking mixing Top Secret audit data with unclassified logs. ([source](https://github.com/systemd/systemd/issues/959))

### `SRE-114` — audit_syslog_forwarding (`PRIMARY`)
- **DON'T:** DO NOT override the audit subsystem's default-off syslog forwarding behavior by having a downstream log daemon unconditionally relay audit events.
- **WHEN:** When aggregating host logs into external SIEM or search pipelines such as Splunk via syslog or systemd-journald.
- **WHY:** The Linux audit subsystem intentionally defaults syslog forwarding to off to prevent unintended log exposure and volume spikes; forcing audit events into syslog by default violates operator security boundaries and leaks sensitive audit data to broad log consumers.
- **PROOF:** systemd/systemd#959: "The audit subsystem leaves sending event to syslog as a configuration option. It defaults to off because that is what the majority of the people wanted." ([source](https://github.com/systemd/systemd/issues/959))

### `SRE-115` — networkd_netlink_timeouts (`PRIMARY`)
- **DON'T:** NEVER assume systemd-networkd (v249–v252) recovers automatically from an RTM_NEWROUTE netlink acknowledgement timeout during Router Advertisement processing.
- **WHEN:** When running systemd-networkd 249 or 252 on Linux hosts receiving periodic Router Advertisements (e.g., every 30s) under heavy CPU load.
- **WHY:** Each Router Advertisement causes systemd-networkd to send an RTM_NEWROUTE request to the kernel; if CPU starvation prevents processing the acknowledgement within 25 seconds, networkd treats the timeout as fatal and transitions the link into a failed state requiring manual recovery.
- **PROOF:** systemd/systemd#25441 observed in production on Debian testing and Google Container-Optimized OS (Linux 5.15.65+ / 6.0.0-4-cloud-amd64) and reproduced via sd-netlink.c RTM_NEWROUTE timeout injection. ([source](https://github.com/systemd/systemd/issues/25441))

### `SRE-116` — networkd_foreign_route_purge (`PRIMARY`)
- **DON'T:** NEVER enable ManageForeignRoutes=true in systemd-networkd (v249–v252) on hosts exposed to periodic Router Advertisements and CPU starvation.
- **WHEN:** When systemd-networkd is configured with ManageForeignRoutes=true on cloud or container hosts experiencing OOM kills, CPU contention, and periodic RAs.
- **WHY:** Once a 25-second RTM_NEWROUTE timeout forces the network interface into a failed state, ManageForeignRoutes=true promptly deletes all existing routes configured through Router Advertisements, completely severing host network reachability.
- **PROOF:** systemd/systemd#25441: when RTM_NEWROUTE times out at 25 seconds and puts the link in a failed state, combining it with ManageForeignRoutes=true causes all RA-configured routes to be deleted, breaking networking. ([source](https://github.com/systemd/systemd/issues/25441))

### `SRE-117` — systemd_watchdog_timeout_gap (`PRIMARY`)
- **DON'T:** DO NOT rely on systemd's 3-minute service watchdog to prevent or auto-remediate systemd-networkd netlink timeout outages under CPU pressure.
- **WHEN:** When a heavily utilized node experiences 25-to-180-second CPU scheduling blackouts while systemd-networkd has netlink requests in flight.
- **WHY:** The sd-netlink RTM_NEWROUTE request times out at 25 seconds, putting the link into a permanent failed state long before the 180-second systemd watchdog fires to restart the daemon, leaving networkd alive with a broken link.
- **PROOF:** systemd/systemd#25441: systemd-networkd was starved of CPU cycles for >30 seconds—short enough to miss the 3-minute watchdog, yet long enough to exceed the 25-second RTM_NEWROUTE timeout and fail the link. ([source](https://github.com/systemd/systemd/issues/25441))

### `SRE-118` — control_plane_cpu_starvation (`PRIMARY`)
- **DON'T:** NEVER co-locate unthrottled OOM/CPU-saturating workloads with unisolated systemd-networkd on networks emitting frequent (e.g., 30s) Router Advertisements.
- **WHEN:** When running dense container or batch workloads on Linux cloud VMs where systemd-networkd competes for CPU without scheduling protection.
- **WHY:** Periodic 30-second Router Advertisements ensure RTM_NEWROUTE requests are frequently in-flight; any >30-second CPU starvation window during OOM storms hits the 25-second netlink timeout and turns transient compute contention into a permanent network outage.
- **PROOF:** systemd/systemd#25441 on Google Container-Optimized OS (5.15.65+) and Debian testing: 30-second RAs kept RTM_NEWROUTE requests constantly cycling so >30s CPU starvation during OOM kills guaranteed a fatal netlink timeout. ([source](https://github.com/systemd/systemd/issues/25441))

### `SRE-119` — systemd_tmpfiles_purge_scope (`PRIMARY`)
- **DON'T:** NEVER invoke sudo systemd-tmpfiles --purge without explicitly passing a target tmpfiles.d configuration file on the command line.
- **WHEN:** When running systemd-tmpfiles (version 256+) as root to reclaim disk space or clean up temporary directories.
- **WHY:** Invoking --purge without a specific config file runs across all tmpfiles.d/ definitions on the system; because tmpfiles.d also autocreates persistent data directories such as /home, unscoped --purge deletes user configs and data under /home instead of only temp files.
- **PROOF:** systemd/systemd#33349 on systemd 256 (Debian Unstable, Linux 6.8.12-amd64): running "sudo systemd-tmpfiles --purge" to clean /var/tmp deleted a large portion of the user's /home directory. ([source](https://github.com/systemd/systemd/issues/33349))

### `SRE-120` — systemd_tmpfiles_flag_semantics (`PRIMARY`)
- **DON'T:** DO NOT substitute systemd-tmpfiles --purge for --clean or --remove when attempting to prune stale files in /tmp or /var/tmp.
- **WHEN:** When manually cleaning /var/tmp or /tmp directories on systemd 256+ hosts using systemd-tmpfiles(8) CLI flags.
- **WHY:** Unlike --clean (which enforces configured age limits) and --remove (which only clears D/R/r-marked paths lacking flock(2) locks), --purge unconditionally deletes every file and directory created by any tmpfiles.d/ entry, wiping persistent autocreated trees like /home.
- **PROOF:** systemd/systemd#33349: user skimmed systemd-tmpfiles(8) in systemd 256 and ran --purge instead of --clean or --remove to clear /var/tmp, triggering deletion of /home configuration and data directories. ([source](https://github.com/systemd/systemd/issues/33349))

### `SRE-121` — distributed_rpc_timeouts (`PRIMARY`)
- **DON'T:** DO NOT set RPC timeouts directly to downstream p99.9 latency when p99.9 sits close to p50 or clients span the internet.
- **WHEN:** Choosing client timeout thresholds for intra-region or internet-facing service calls using downstream percentile metrics.
- **WHY:** When a service has tight latency bounds (p99.9 close to p50) or variable internet latency, any minor backend slowdown or network jitter pushes large request volumes past the timeout simultaneously, triggering retry waves that escalate into a complete outage.
- **PROOF:** Marc Brooker, "Timeouts, retries, and backoff with jitter" (AWS Builders' Library), analyzing timeout pitfalls for tight-bound AWS services and global internet clients. ([source](https://aws.amazon.com/builders-library/timeouts-retries-and-backoff-with-jitter/))

### `SRE-125` — backoff_retry_bounding (`PRIMARY`)
- **DON'T:** DO NOT deploy capped exponential backoff without also enforcing a strict maximum retry count per request.
- **WHEN:** Configuring client retry policies on calls that already sit under an outer caller timeout.
- **WHY:** Once exponential delays hit the configured backoff cap, all failing clients stop backing off and hammer the downstream service continuously at the capped rate while wasting work after the caller's own timeout is likely to expire.
- **PROOF:** Marc Brooker, "Timeouts, retries, and backoff with jitter" (AWS Builders' Library), explaining how capped exponential backoff causes sustained steady-rate pounding unless bounded by retry limits. ([source](https://aws.amazon.com/builders-library/timeouts-retries-and-backoff-with-jitter/))

### `SRE-127` — circuit_breaker_recovery (`PRIMARY`)
- **DON'T:** DO NOT rely on coarse client-side circuit breakers that add hard modal cutoffs when local token-bucket retry throttling can be used.
- **WHEN:** Protecting downstream services from retry amplification during partial or transient error spikes.
- **WHY:** Traditional circuit breakers introduce hard-to-test modal state transitions and significantly prolong outage recovery times, whereas a local retry token bucket smoothly throttles retries down to a fixed rate once tokens deplete.
- **PROOF:** Marc Brooker, "Timeouts, retries, and backoff with jitter" (AWS Builders' Library), noting AWS adopted local token-bucket retry throttling in the AWS SDK in 2016 to avoid circuit-breaker modal recovery delays. ([source](https://aws.amazon.com/builders-library/timeouts-retries-and-backoff-with-jitter/))

### `SRE-129` — eventual_consistency_error_classification (`PRIMARY`)
- **DON'T:** NEVER assume every HTTP 4xx client error is permanently non-retryable in eventually consistent distributed systems.
- **WHEN:** Building retry classification logic around HTTP status codes for APIs backed by asynchronously propagating state.
- **WHY:** Eventual consistency blurs the boundary between client and server errors—a request rejected as a 4xx client error before state finishes propagating can succeed moments later on retry once the state converges.
- **PROOF:** Marc Brooker, "Timeouts, retries, and backoff with jitter" (AWS Builders' Library), noting eventual consistency causes apparent 4xx client errors to become valid successes after state propagation. ([source](https://aws.amazon.com/builders-library/timeouts-retries-and-backoff-with-jitter/))

### `SRE-132` — deterministic_scheduled_jitter (`PRIMARY`)
- **DON'T:** DO NOT use purely random per-run jitter on scheduled periodic host tasks when consistent host-keyed jitter is possible.
- **WHEN:** Adding jitter to recurring host-level cron or timer workloads to smooth downstream load spikes.
- **WHY:** Fresh random offsets on every run make overload events and race conditions appear at random times, destroying the repeatable temporal patterns engineers rely on to diagnose and isolate root causes.
- **PROOF:** Marc Brooker, "Timeouts, retries, and backoff with jitter" (AWS Builders' Library), explaining Amazon's practice of using consistent per-host jitter on scheduled work so overload patterns remain debuggable. ([source](https://aws.amazon.com/builders-library/timeouts-retries-and-backoff-with-jitter/))

### `SRE-139` — overload_policy_stability (`PRIMARY`)
- **DON'T:** DO NOT switch to a different request-handling or scheduling policy dynamically only when a distributed system enters overload.
- **WHEN:** When designing overload mitigation and backpressure policies for distributed services handling complex interdependent request graphs.
- **WHY:** Changing policy only under overload introduces modal behavior whose state transitions are hard to reason about, creating abrupt regime shifts rather than predictable, smooth degradation.
- **PROOF:** Marc Brooker ("Metastability and Distributed Systems") warning against changing policy during overload because "modes are bad" and introduce modal behavior that is hard to reason about. ([source](https://brooker.co.za/blog/2021/05/24/metastable.html))

### `SRE-141` — metastable_failure_observability (`PRIMARY`)
- **DON'T:** DO NOT rely exclusively on aggregate throughput or error-rate dashboards without tracking a characteristic metric of the internal feedback loop.
- **WHEN:** When building observability and alerting to predict or detect impending metastable failures in production distributed systems.
- **WHY:** Aggregate metrics conceal the internal feedback loop holding a degraded system down until the stability boundary is already crossed, leaving operators able only to explain the last metastable failure instead of predicting the next one.
- **PROOF:** Marc Brooker ("Metastability and Distributed Systems") recommending a characteristic metric that exposes the feedback loop holding the system down, applying control theory and dynamical systems thinking. ([source](https://brooker.co.za/blog/2021/05/24/metastable.html))

### `SRE-142` — formal_verification_scope (`PRIMARY`)
- **DON'T:** NEVER treat passing TLA+ or P model-checking of safety and liveness properties as sufficient validation of a distributed system design.
- **WHEN:** When validating distributed protocols, storage nodes, and database architectures prior to production commitment.
- **WHY:** Safety and liveness verification catches data corruption and deadlocks but cannot predict average or tail latency, operational cost scaling across load dimensions, sensitivity to packet loss, or system behavior under overload.
- **PROOF:** Marc Brooker ("Formal Methods Only Solve Half My Problems", HPTS'22 submission drawing on AWS S3, EBS, and database design) detailing how TLA+ and P leave latency, cost scaling, packet loss, and overload unanswered. ([source](https://brooker.co.za/blog/2022/06/02/formal.html))

### `SRE-143` — architecture_design_exploration (`PRIMARY`)
- **DON'T:** DO NOT build and benchmark full working prototypes during early distributed-system design-space exploration.
- **WHEN:** When exploring and comparing candidate distributed-system architectures before locking down the core design.
- **WHY:** Developing and benchmarking full prototypes is slow and expensive, and prototypes inevitably conflate core architectural design decisions with less-critical implementation choices that distort early comparisons.
- **PROOF:** Marc Brooker ("Formal Methods Only Solve Half My Problems") explaining why prototyping and benchmarking are poorly suited to the design exploration stage compared to modeling and simulation. ([source](https://brooker.co.za/blog/2022/06/02/formal.html))

### `SRE-144` — simulation_sensitivity_analysis (`PRIMARY`)
- **DON'T:** NEVER trust closed-form performance models or Monte Carlo / MCMC simulations without running sensitivity analyses across varying inputs and modeling assumptions.
- **WHEN:** When predicting distributed-system latency, durability, or scalability from analytical equations or stochastic simulations.
- **WHY:** Complex systems force simplifying assumptions in closed-form models that undermine validity, and Monte Carlo or MCMC simulation results shift sharply with modeling assumptions, hiding workloads that perform surprisingly poorly.
- **PROOF:** Marc Brooker ("Formal Methods Only Solve Half My Problems") noting that closed-form assumptions reduce validity on complex systems and simulation outputs are sensitive to modeling assumptions without sensitivity analysis. ([source](https://brooker.co.za/blog/2022/06/02/formal.html))

### `SRE-151` — manual_runbook_automation (`PRIMARY`)
- **DON'T:** NEVER leave humans responsible for flawlessly executing multi-step operational runbooks or repetitive manual error checks in production.
- **WHEN:** When operating production datacenters or cloud services that rely on manual procedures for deployments, failovers, or verification checks.
- **WHY:** Humans are far more error-prone than software at executing ordered instructions; repeatedly placing operators in a position where one mistake triggers catastrophe is a process bug that guarantees an eventual outage.
- **PROOF:** Dan Luu ("Reading postmortems") analyzing Google and Microsoft postmortem patterns alongside an IDC survey ranking human error as the most troublesome datacenter failure cause. ([source](https://danluu.com/postmortem-lessons/))

### `SRE-153` — linux_kernel_engineering_workflow (`PRIMARY`)
- **DON'T:** DO NOT subscribe to and attempt to read the full Linux Kernel Mailing List (LKML) unfiltered (~400 emails/day) unless you are doing kernel engineering.
- **WHEN:** When tracking Linux kernel and performance updates as a systems, SRE, or performance engineer without needing raw upstream kernel-maintainer traffic.
- **WHY:** LKML averages around 400 emails per day across all subsystems, so attempting to read the unfiltered feed consumes your entire day and prevents getting actual engineering work done; practitioners instead filter strictly by relevant subsystem (e.g., performance or BPF) or read curated summaries like LWN and Kernel Newbies.
- **PROOF:** Brendan Gregg at Percona Live 2018 ('#Linux Performance 2018', part 1): explicitly warns against subscribing to LKML unless doing kernel engineering, noting its ~400 emails/day volume leaves you unable to get anything else done unless you filter by subsystem (such as performance or BPF updates). ([source](https://www.youtube.com/watch?v=3jhl0v8MuDg))

### `SRE-159` — router_automation_and_recovery (`PRIMARY`)
- **DON'T:** NEVER deploy reachability-critical BGP or spine router configuration changes remotely without an automated commit-confirm rollback mechanism.
- **WHEN:** When automating policy updates on routers that govern management-plane reachability or site-local prefix announcements.
- **WHY:** A faulty policy withdraws the exact routes engineers need to reach the affected locations, locking out normal revert paths and forcing slow backup access procedures that substantially extend Time-to-Resolve.
- **PROOF:** Tom Strickx and Jeremy Hartman (Cloudflare June 21, 2022 outage postmortem) reporting engineers had difficulty reaching impacted MCPs after prefix withdrawal and prioritizing automated commit-confirm rollback to cut Time-to-Resolve. ([source](https://blog.cloudflare.com/cloudflare-outage-on-june-21-2022/))

### `SRE-160` — incident_response_change_coordination (`PRIMARY`)
- **DON'T:** DO NOT allow multiple engineers to execute uncoordinated reverts concurrently during a multi-location network outage.
- **WHEN:** When rolling back a broken configuration change across multiple spine routers or data centers under active incident pressure.
- **WHY:** Engineers walk over each other's commits and inadvertently revert already-applied reverts, causing outage symptoms to reappear sporadically and delaying full restoration (stretching Cloudflare's revert phase to 44 minutes).
- **PROOF:** Tom Strickx and Jeremy Hartman (Cloudflare June 21, 2022 outage postmortem) documenting that revert completion from 06:58 to 07:42 UTC was delayed as engineers walked over each other's changes and re-triggered the outage. ([source](https://blog.cloudflare.com/cloudflare-outage-on-june-21-2022/))

### `SRE-161` — network_config_change_review (`PRIMARY`)
- **DON'T:** DO NOT rely solely on router dry-runs and visual diff peer reviews to detect semantic regressions in sequentially ordered policy statements.
- **WHEN:** When reviewing infrastructure-standardization changes that appear to make harmless attribute edits such as adding BGP community tags.
- **WHY:** Standardized config changes can silently reorder terms while presenting an innocent-looking diff of community additions, passing dry-run checks and multiple human peer reviews before triggering a widespread routing outage.
- **PROOF:** Tom Strickx and Jeremy Hartman (Cloudflare June 21, 2022 outage postmortem) noting the Change Request included a dry-run and multiple peer reviews yet missed the fatal term reordering in AGGREGATES-OUT. ([source](https://blog.cloudflare.com/cloudflare-outage-on-june-21-2022/))

### `SRE-165` — incident_mitigation_rollout_ordering (`PRIMARY`)
- **DON'T:** DO NOT roll out a validated emergency mitigation uniformly across all locations when error telemetry shows concentrated impact in specific PoPs.
- **WHEN:** When deploying a production hotfix across globally distributed data centers that exhibit uneven error rates.
- **WHY:** Uniform or arbitrary rollout order leaves the highest-volume failing data centers broken longer, whereas canary-verifying first and immediately targeting the highest-error PoPs sharply cuts peak customer errors.
- **PROOF:** John Graham-Cumming (Cloudflare Jan 1, 2017 leap second postmortem) documenting canary verification followed by prioritized rollout to the most impacted data centers first, patching worst-hit machines in 90 minutes. ([source](https://blog.cloudflare.com/how-and-why-the-leap-second-affected-cloudflare-dns/))

### `SRE-166` — consumer_reliability_latency_churn (`PRIMARY`)
- **DON'T:** DO NOT allow API orchestration latency to exceed a few seconds or treat reliability as secondary to product complexity in low-switching-cost consumer apps.
- **WHEN:** When operating user-facing mobile or consumer applications where competing alternatives sit on the same device with near-zero switching cost.
- **WHY:** Users conditioned for instant matching refresh only a couple of times before swiping to a competitor app (such as leaving Uber for Grab), rendering backend feature complexity irrelevant and causing immediate brand and revenue loss.
- **PROOF:** Usher (co-founder and CEO of Blameless) at USENIX SREcon19 Asia/Pacific ("Getting More out of Postmortems and Making Them Less Painful to Do"), illustrating with the Uber vs. Grab rider-matching example. ([source](https://www.youtube.com/watch?v=MZEmdZHj2_I))

### `SRE-167` — release_env_parity_fallacy (`PRIMARY`)
- **DON'T:** DO NOT greenlight production deployments solely because a change passed testing in a development environment assumed to be identical to production.
- **WHEN:** When promoting application or infrastructure changes from development or staging environments into live production.
- **WHY:** Development environments fail to mirror real production conditions and interactions, so assuming dev-pass equals prod-ready pushes breaking changes straight to live users and fuels recurring deployment failures.
- **PROOF:** Usher (co-founder and CEO of Blameless) at USENIX SREcon19 Asia/Pacific ("Getting More out of Postmortems and Making Them Less Painful to Do"), citing recurring IT operations patterns across 300+ companies. ([source](https://www.youtube.com/watch?v=MZEmdZHj2_I))

### `SRE-169` — incident_postmortem_velocity_tradeoff (`PRIMARY`)
- **DON'T:** DO NOT skip incident postmortems after outages in order to keep engineers on feature delivery and protect short-term shipping velocity.
- **WHEN:** When teams face roadmap pressure to move straight back to new feature work immediately after resolving a production incident.
- **WHY:** Skipping postmortems leaves root causes unresolved so the exact same issue recurs, forcing the same engineering and product resources out of future feature velocity to repeatedly fix identical failures.
- **PROOF:** Usher (co-founder and CEO of Blameless) at USENIX SREcon19 Asia/Pacific ("Getting More out of Postmortems and Making Them Less Painful to Do"), explaining why postmortems actually increase shipping speed. ([source](https://www.youtube.com/watch?v=MZEmdZHj2_I))

### `SRE-171` — unexamined_deployment_erosion (`PRIMARY`)
- **DON'T:** DO NOT leave deployment failures or quiet recurring background fires unexamined without systematic postmortem learning into what is breaking and why.
- **WHEN:** When deployments fail intermittently or latent operational fires keep popping up without yet triggering a full customer-facing outage.
- **WHY:** Without understanding what is breaking and why, deployments become unreliable and slow down while hidden fires compound until they cross a critical threshold and erupt into an all-hands CodeRed P0 outage.
- **PROOF:** Usher (co-founder and CEO of Blameless) at USENIX SREcon19 Asia/Pacific ("Getting More out of Postmortems and Making Them Less Painful to Do"), describing the failure cascade when postmortems are omitted or done poorly. ([source](https://www.youtube.com/watch?v=MZEmdZHj2_I))

### `SRE-172` — incident_cost_quantification (`PRIMARY`)
- **DON'T:** DO NOT ignore seemingly small repeat incidents or omit per-minute responder dollar-cost quantification when presenting reliability waste to leadership.
- **WHEN:** When communicating the business impact of recurring incidents or justifying postmortem remediation budgets to C-suite executives.
- **WHY:** Unquantified small incidents appear harmless and keep recurring like repeated parking tickets, whereas calculating total engineering/responder burn (such as $10,000 per minute) exposes severe financial waste that executives otherwise miss.
- **PROOF:** Usher (co-founder and CEO of Blameless) at USENIX SREcon19 Asia/Pacific ("Getting More out of Postmortems and Making Them Less Painful to Do"), comparing repeat incidents to paying parking tickets and citing $10,000/minute resource costs. ([source](https://www.youtube.com/watch?v=MZEmdZHj2_I))

### `SRE-173` — postmortem_toil_burnout (`PRIMARY`)
- **DON'T:** DO NOT force responders through a high-toil, manually burdensome postmortem workflow immediately after emotionally draining outages.
- **WHEN:** When designing and operating an enterprise postmortem workflow across mid-sized to Fortune 500 engineering organizations.
- **WHY:** Heavy manual toil (assembling timelines, context, and meetings by hand) stacked onto emotionally charged incidents triggers frustration and anger, causing engineers to despise and avoid the postmortem process.
- **PROOF:** Usher (co-founder and CEO of Blameless) at USENIX SREcon19 Asia/Pacific ("Getting More out of Postmortems and Making Them Less Painful to Do"), supported by a live room poll where 100% ran postmortems but only 1 person liked their process. ([source](https://www.youtube.com/watch?v=MZEmdZHj2_I))

### `SRE-175` — postmortem_one_hour_timebox (`PRIMARY`)
- **DON'T:** DO NOT cap complex-system incident postmortem analysis to a single one-hour synchronous review meeting without deeper asynchronous investigation.
- **WHEN:** When investigating incidents in complex production environments with many interacting services and deep causal chains.
- **WHY:** Complex multi-system interactions contain far too much depth for a 60-minute live meeting, so relying on a one-hour sync review leaves root-cause analysis shallow and misses contributing factors.
- **PROOF:** Usher (co-founder and CEO of Blameless) at USENIX SREcon19 Asia/Pacific ("Getting More out of Postmortems and Making Them Less Painful to Do"), polling SRE practitioners on whether 1-hour sync reviews are sufficient. ([source](https://www.youtube.com/watch?v=MZEmdZHj2_I))

### `SRE-176` — postmortem_action_item_closure (`PRIMARY`)
- **DON'T:** DO NOT mark or consider a postmortem complete when the initial draft is written and follow-up action items are merely created rather than executed.
- **WHEN:** When tracking postmortem lifecycle completion after the review meeting and action-item creation phase.
- **WHY:** Treating action-item creation as completion leaves underlying system flaws unfixed in production, turning the postmortem into pure documentation toil while guaranteeing the same failure will recur.
- **PROOF:** Usher (co-founder and CEO of Blameless) at USENIX SREcon19 Asia/Pacific ("Getting More out of Postmortems and Making Them Less Painful to Do"), analyzing step-by-step postmortem completion criteria across 300+ companies. ([source](https://www.youtube.com/watch?v=MZEmdZHj2_I))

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

## Tier B — Behavioral, Cognitive & Social Mechanics (5)

### `SRE-140` — capacity_headroom_economics (`PRIMARY`)
- **DON'T:** NEVER optimize a system solely for the common/happy case or strip excess capacity down to the minimum required for steady-state traffic.
- **WHEN:** When tuning resource utilization, cost efficiency, and capacity margins in large-scale distributed services or operational systems.
- **WHY:** Common-case optimizations shrink the error margin and push the system to operate at a larger multiple of the threshold between stable and vulnerable states, exacerbating feedback loops when even minor load spikes or efficiency drops occur.
- **PROOF:** Marc Brooker ("Metastability and Distributed Systems") citing AWS experience, Jens Rasmussen's "error margin" in "Risk Management in a Dynamic Society", and pandemic supply-side mask shortages. ([source](https://brooker.co.za/blog/2021/05/24/metastable.html))

### `SRE-145` — quantitative_architecture_decisions (`PRIMARY`)
- **DON'T:** DO NOT make distributed-system latency or scalability design decisions based on practitioner intuition, trendy "best practices", or 1970s dogma.
- **WHEN:** When evaluating latency, scalability, and infrastructure investment tradeoffs (such as network latency vs. customer-perceived latency) in distributed systems.
- **WHY:** Opinion-driven and fashionable design choices prevent teams from crisply specifying requirements or quantitatively evaluating the design space, masking infrastructure bottlenecks until systems fail to meet latency or cost targets in production.
- **PROOF:** Marc Brooker ("Formal Methods Only Solve Half My Problems") critiquing industry reliance on "experience and opinion", à la mode best-practices, or "that's how it was in the 70s" curmudgeonliness instead of quantitative design. ([source](https://brooker.co.za/blog/2022/06/02/formal.html))

### `SRE-168` — devops_incident_ownership_silos (`PRIMARY`)
- **DON'T:** DO NOT allow separate development and operations silos where developers claim credit for working pushes and treat production breakages as operations' problem.
- **WHEN:** When defining deployment accountability and production incident ownership across development and IT operations teams.
- **WHY:** Splitting credit for successful releases from accountability for broken ones creates a culture of contention, blocks shared learning across teams, and prevents systemic fixes to recurring release failures.
- **PROOF:** Usher (co-founder and CEO of Blameless) at USENIX SREcon19 Asia/Pacific ("Getting More out of Postmortems and Making Them Less Painful to Do"), analyzing dev-vs-ops contention patterns in industry. ([source](https://www.youtube.com/watch?v=MZEmdZHj2_I))

### `SRE-170` — postmortem_psychological_safety (`PRIMARY`)
- **DON'T:** DO NOT run blameful or punitive incident reviews that erode psychological safety instead of enforcing genuinely blameless postmortems.
- **WHEN:** When facilitating post-incident reviews and evaluating human actions following production failures across engineering organizations.
- **WHY:** Undermining psychological safety suppresses cross-team collaboration, prevents the best diagnostic ideas and unseen system insights from surfacing, and hurts the company's ability to hire and retain top engineering talent.
- **PROOF:** Usher (co-founder and CEO of Blameless) at USENIX SREcon19 Asia/Pacific ("Getting More out of Postmortems and Making Them Less Painful to Do"), citing Google's psychological safety study and Blameless's field experience across 300+ companies. ([source](https://www.youtube.com/watch?v=MZEmdZHj2_I))

### `SRE-174` — postmortem_meeting_invite_bloat (`PRIMARY`)
- **DON'T:** DO NOT indiscriminately invite everyone to synchronous postmortem review meetings simply because an incident was large or responder ownership is unclear.
- **WHEN:** When organizing synchronous postmortem review meetings after large or cross-service production incidents.
- **WHY:** Inviting everyone by default instead of identifying the right participants wastes engineering hours across unrelated teams, derails focused analysis, and compounds resentment toward postmortem meetings.
- **PROOF:** Usher (co-founder and CEO of Blameless) at USENIX SREcon19 Asia/Pacific ("Getting More out of Postmortems and Making Them Less Painful to Do"), detailing typical broken postmortem steps across 300+ company interviews. ([source](https://www.youtube.com/watch?v=MZEmdZHj2_I))
