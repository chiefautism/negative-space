# Cybersecurity, AppSec & OpSec (`411` walls · `252` code-provable [61.3%] · `159` informal-only · `94` Diamond S3)

> OWASP hard walls, padding oracles, side-channels, auth/SQLi/SSRF & supply chain  
> Pillar: [Computing, Math & Security](README.md) · [Epistemic Audit](../../EPISTEMIC_AUDIT.md) · [Root](../../README.md)

## Tier S — Hard Laws, Proofs, Filings, Recalls, Exploits & Precedents (297)

### `SEC-002` — aead_modes (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:crypto_poc_script`)
- **DON'T:** DO NOT treat AES-GCM GHASH tags as equivalent in forgery resistance to HMAC-SHA-256 across long messages or truncated tags.
- **WHEN:** Authenticating very large ciphertexts/AAD or requiring >128-bit authentication security margins with AES-GCM.
- **WHY:** Algebraic polynomial evaluation over GF(2^128) allows an adversary to increase tag-guessing success linearly with message block count, unlike HMAC's hash-based margin.
- **PROOF:** GHASH tags max out at 128 bits and allow forgery probabilities exceeding 1/2^t proportionally to total ciphertext and AAD length (per NIST SP 800-38D). ([source](https://crypto.stackexchange.com/a/10808))

### `SEC-003` — aead_nonces (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:crypto_poc_script`)
- **DON'T:** DO NOT rely on random 96-bit AES-GCM IVs for high-volume encryption or assume non-96-bit IVs provide larger collision margins.
- **WHEN:** Generating IVs/nonces in stateless or high-throughput AES-GCM deployments without monotonic counters.
- **WHY:** Birthday collisions on 96-bit random nonces occur far sooner than 128-bit random IVs, and hashing longer nonces through GHASH introduces internal collision risk equivalent to random nonces.
- **PROOF:** Random 96-bit IVs suffer earlier collision probabilities than 128-bit CBC IVs, and non-96-bit GCM IVs undergo GHASH compression, dropping safe message limits to random-nonce bounds. ([source](https://crypto.stackexchange.com/a/10808))

### `SEC-012` — authenticated_encryption (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:crypto_poc_script`)
- **DON'T:** DO NOT reuse the same secret key k for both CBC encryption and CBC-MAC authentication.
- **WHEN:** Constructing Encrypt-then-MAC or combined confidentiality/integrity schemes using block-cipher modes with a single shared secret.
- **WHY:** Shared algebraic structure lets an attacker collect valid input-output block transformations from encryption ciphertexts and use them to forge MAC tags under the same key.
- **PROOF:** CBC-MAC is structurally identical to CBC encryption's final block, so encrypting data under the same key gives attackers (p, c) block pairs under k that break CBC-MAC security. ([source](https://crypto.stackexchange.com/a/8086))

### `SEC-018` — bgp_routing_security (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:python_math_sim`)
- **DON'T:** Do not assume deploying S-BGP eliminates traffic attraction or traffic interception attacks between Autonomous Systems.
- **WHEN:** Securing inter-domain routing against malicious traffic attraction or interception between Autonomous Systems (ASes) by migrating from BGP to S-BGP.
- **WHY:** S-BGP raises the computational complexity of finding an optimal attack strategy to NP-hard rather than making traffic attraction impossible, so malicious ASes can still construct viable hijacking and interception paths.
- **PROOF:** "Computational Complexity of Traffic Hijacking under BGP and S-BGP" (arXiv:1205.4564v1) proves that while computing a hijacking or interception strategy increases from polynomial time in standard BGP to NP-hard in S-BGP, S-BGP still cannot fully blunt traffic attraction attacks and specifies regimes where S-BGP hijacking remains equivalent to interception. ([source](http://arxiv.org/abs/1205.4564v1))

### `SEC-023` — cross_app_dns_poisoning (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** Do not assume randomized UDP source ports in DNS stub resolvers (even behind port-preserving NAT-integrated routers) prevent off-path DNS cache poisoning when an unprivileged malicious app can run on the same host.
- **WHEN:** Client devices running stub resolvers (Windows, Android, Linux systemd-resolved) alongside untrusted unprivileged local applications reachable by a remote off-path adversary.
- **WHY:** Standard socket API calls (such as bind()) and OS inspection mechanisms (cBPF, procfs) allow a local unprivileged app to leak the ephemeral UDP source port used by the stub resolver, stripping the port-randomization defense against off-path DNS spoofing.
- **PROOF:** In "Cross User/App Network Attacks - Hijacking TCP Connections and DNS Cache Poisoning via a Malicious User/App (Extended Version)", local-remote collaboration inferred active DNS stub-resolver UDP source ports to execute DNS cache poisoning against Windows, Android, and Linux systemd-resolved. ([source](http://arxiv.org/abs/2609.09345v2))

### `SEC-024` — cross_app_tcp_hijacking (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** Do not assume randomized TCP initial sequence numbers (ISNs) render off-path TCP hijacking impractical when an unprivileged local application shares the host with other users or apps.
- **WHEN:** Multi-user or multi-app client OS environments (including behind port-preserving NAT-integrated routers) where an untrusted unprivileged app can execute locally alongside a remote off-path adversary.
- **WHY:** A local unprivileged app can query standard socket APIs, IP options, OS cBPF/procfs interfaces, and OS ISN-generation artifacts to infer active TCP ISNs and relay them to a remote off-path attacker.
- **PROOF:** In "Cross User/App Network Attacks - Hijacking TCP Connections and DNS Cache Poisoning via a Malicious User/App (Extended Version)", local-remote collaboration abused bind(), IP options, cBPF, procfs, and OS ISN-generation properties to hijack TCP connections across Linux, Android, Windows, macOS, and iOS, prompting vendor patches from Microsoft, Apple, Linux, and Google. ([source](http://arxiv.org/abs/2609.09345v2))

### `SEC-036` — encrypted_databases_inference_leakage (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:crypto_poc_script`)
- **DON'T:** Do NOT use deterministic or order-preserving property-preserving encryption (PPE) in outsourced encrypted SQL databases to protect query or data confidentiality.
- **WHEN:** Outsourced relational SQL databases (such as CryptDB-style deployments) executing queries on an untrusted server over property-preserving ciphertexts.
- **WHY:** Deterministic and order-preserving ciphertexts preserve equality, ordering, and value-frequency distributions in plaintext-observable metadata, allowing an untrusted database server to reconstruct underlying query predicates and data values via frequency, order, and equality-pattern inference attacks.
- **PROOF:** "FHE-SQL: Fully Homomorphic Encrypted SQL Database" contrasts FHE-SQL against property-preserving encryption systems such as CryptDB, showing that deterministic and order-preserving schemes remain vulnerable to frequency, order, and equality-pattern inference attacks unless computations run entirely under FHE (e.g., oblivious selection via homomorphic boolean masks). ([source](http://arxiv.org/abs/2510.15413v1))

### `SEC-044` — fpga_cpu_cache_isolation (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** Do NOT assume CPU Last-Level Cache (LLC) isolation holds against co-resident tenant FPGAs on integrated heterogeneous FPGA-CPU platforms.
- **WHEN:** Deploying multi-tenant cloud workloads on integrated FPGA-CPU architectures (e.g., Intel Arria 10 GX integrated platform) rather than discrete PCIe-attached FPGA cards.
- **WHY:** Because the integrated FPGA and CPU share underlying cache and memory subsystem hardware, a malicious FPGA tenant can directly probe and monitor CPU LLC sets via Prime+Probe, breaking the memory/cache isolation boundary assumed for CPU processes.
- **PROOF:** In 'JackHammer: Efficient Rowhammer on Heterogeneous FPGA-CPU Platforms' (arXiv:1912.11523v3), the authors show that while PCIe-attached Intel Arria 10 GX PAC cards are immune to FPGA-to-CPU cache attacks, the integrated Intel Arria 10 GX FPGA-CPU platform is vulnerable to Prime+Probe attacks from the FPGA targeting the CPU's LLC. ([source](http://arxiv.org/abs/1912.11523v3))

### `SEC-046` — gpu_timing_side_channels (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** Do NOT run key-dependent memory-accessing cryptographic kernels on GPUs with deterministic memory coalescing and unpermuted data structures.
- **WHEN:** Accelerating encryption or decryption kernels on GPUs where concurrent thread memory requests share cache blocks.
- **WHY:** The GPU coalescing unit collapses concurrent memory requests to the same cache block into a single transaction, making kernel execution time proportional to the number of coalesced transactions; correlating guessed key values against timing samples directly leaks the encryption key.
- **PROOF:** In 'Hardware/Software Obfuscation against Timing Side-channel Attack on a GPU' (arXiv:2007.16175v1), an adversary exploits the GPU coalescing unit's timing dependence on transaction counts to recover secret encryption keys, whereas permuting critical data structures alongside hardware coalescing obfuscation increases attack effort up to 1433x / 178x. ([source](http://arxiv.org/abs/2007.16175v1))

### `SEC-064` — page_table_rowhammer (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** Do NOT assume CPU caches and the Translation Lookaside Buffer (TLB) prevent user-space processes from hammering inaccessible kernel Level-1 page-table entries (L1PTEs) in DRAM.
- **WHEN:** Running untrusted user-space workloads on processors with hardware-managed page-table walks and user-triggerable TLB/cache eviction.
- **WHY:** When the TLB and cache lines holding an L1PTE are systematically flushed, a normal user-space memory access forces the CPU's address-translation hardware to reload the inaccessible L1PTE directly from DRAM at a hammering rate sufficient to flip bits within 15 minutes.
- **PROOF:** In 'TeleHammer: A Formal Model of Implicit Rowhammer' (arXiv:1912.03076v3), double-sided PThammer flushes relevant TLB entries and caches to force repeated implicit DRAM loads of L1PTEs from user-space memory accesses, inducing the first L1PTE bit flips within 15 minutes across three test machines. ([source](http://arxiv.org/abs/1912.03076v3))

### `SEC-072` — password_hashing (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:crypto_poc_script`)
- **DON'T:** DO NOT use 1-pass or 2-pass Argon2i when defending against GPU/ASIC time-memory tradeoff (TMTO) brute-force attacks.
- **WHEN:** Choosing Argon2 variants and iteration counts for memory-hard password storage against offline cracking hardware.
- **WHY:** Data-independent access schedules in low-pass Argon2i allow attackers to discard intermediate memory and recompute values cheaply, slashing memory-hardness cost by 5x.
- **PROOF:** Low-storage TMTO attacks reduce the time-area product of 1-pass and 2-pass Argon2i by a factor of 5, whereas Argon2id limits TMTO reduction to 1.33 while retaining side-channel defense. ([source](https://crypto.stackexchange.com/a/49969))

### `SEC-083` — quantum_homomorphic_encryption (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:crypto_poc_script`)
- **DON'T:** Do NOT delegate quantum circuits with large non-Clifford T-gate (pi/8 gate) counts to quadratic-decryption quantum homomorphic encryption (QHE) schemes assuming decryption overhead depends only on total circuit size or scales linearly.
- **WHEN:** Evaluating quantum circuits containing non-Clifford pi/8 (T) gates under QHE constructions built atop classical FHE without exponential evaluation keys.
- **WHY:** Although Clifford gates add negligible homomorphic overhead, decryption complexity grows quadratically with the total count of non-Clifford T-gates, making decryption intractable as T-gate count grows.
- **PROOF:** "Quantum homomorphic encryption for circuits of low $T$-gate complexity" (arXiv:1412.8766v2) establishes that while arbitrary Clifford group gates are supported, its first QHE scheme incurs decryption complexity scaling with the square of the number of T-gates. ([source](http://arxiv.org/abs/1412.8766v2))

### `SEC-084` — quantum_homomorphic_encryption (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:crypto_poc_script`)
- **DON'T:** Do NOT evaluate quantum circuits of non-constant T-gate depth using evaluation-key-based quantum homomorphic encryption (QHE) schemes.
- **WHEN:** Delegating quantum computation with super-constant T-gate depth using QHE schemes that offload non-Clifford overhead into a quantum evaluation key built over classical FHE.
- **WHY:** The quantum evaluation key length scales as a polynomial whose degree is exponential in the T-gate depth, causing intractable key-size blowup whenever T-depth is not bounded by a constant.
- **PROOF:** "Quantum homomorphic encryption for circuits of low $T$-gate complexity" (arXiv:1412.8766v2) shows that its second QHE scheme requires a quantum evaluation key whose length is a polynomial of degree exponential in the circuit's T-gate depth, restricting viability to constant T-depth circuits. ([source](http://arxiv.org/abs/1412.8766v2))

### `SEC-085` — rowhammer_software_defenses (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** Do NOT rely on software-only permission isolation (making exploitable hammer rows inaccessible to unprivileged attackers, i.e., PeriHammer defenses) to stop Rowhammer privilege escalation.
- **WHEN:** Protecting kernel structures or isolated memory domains against Rowhammer solely by stripping user-space access permissions to adjacent DRAM rows.
- **WHY:** Software permission boundaries only stop explicit (PeriHammer) accesses; unprivileged code can still trigger implicit DRAM reads across privilege boundaries by abusing hardware address-translation walks (TeleHammer), hammering inaccessible rows indirectly.
- **PROOF:** In 'TeleHammer: A Formal Model of Implicit Rowhammer' (arXiv:1912.03076v3), the authors introduce TeleHammer and demonstrate PThammer on three test machines in default system settings, defeating advanced software-only Rowhammer defenses by crossing the user-kernel boundary without direct access to target hammer rows. ([source](http://arxiv.org/abs/1912.03076v3))

### `SEC-086` — rsa_implementation (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:crypto_poc_script`)
- **DON'T:** DO NOT assume corrupting or altering the private exponent d, modulus n, or public exponent e in an ASN.1 RSA private key disables authentication when CRT parameters remain intact.
- **WHEN:** Editing, revoking, or sanitizing ASN.1-encoded RSA private keys used by OpenSSH or CRT-accelerated cryptographic libraries.
- **WHY:** Implementations bypass n, e, and d entirely and compute modular exponentiation from p, q, d_p, d_q, and q_inv, allowing key operations and logins to continue succeeding despite corruption of d.
- **PROOF:** Typical SSH/RSA implementations use Chinese Remainder Theorem optimization (p, q, d_p, d_q, q_inv) for a ~4x speedup and ignore n, e, and d whenever the CRT integers are present. ([source](https://crypto.stackexchange.com/a/31810))

### `SEC-106` — sybil_attacks_on_dp_fl (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:ml_eval_repro`)
- **DON'T:** Do not rely on update-based Byzantine-robust aggregators such as Krum or Trimmed Mean alone to stop Sybil model poisoning in user-level Differential Privacy FL.
- **WHEN:** Operating user-level differential privacy federated learning (tested on MNIST and CIFAR-10) where Sybil adversaries control fake or colluding clients and tune local DP noise budgets (ε).
- **WHY:** Differential privacy perturbation masks individual client model updates, blinding update-inspection defenses like Krum and Trimmed Mean so Sybil attackers can manipulate local ε noise levels to bypass aggregation filters and slow convergence or induce divergence.
- **PROOF:** arXiv:2010.10572v1 ('Mitigating Sybil Attacks on Differential Privacy based Federated Learning') implemented Sybil attacks manipulating local DP privacy budget ε noise levels against Krum and Trimmed Mean on MNIST and CIFAR-10, successfully slowing global model convergence or causing divergence. ([source](http://arxiv.org/abs/2010.10572v1))

### `SEC-109` — transient_execution_detection (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** Do NOT rely on detecting explicit EFLAGS-reset instruction sequences to catch or mitigate condition-flag timing channels on Intel CPUs.
- **WHEN:** Designing hardware or software heuristics to detect EFLAGS-based transient covert channels on Intel x86 CPUs.
- **WHY:** Because the attacker encodes secret data directly into the transient EFLAGS state change and measures the resulting Jcc timing slowdown without issuing manual EFLAGS initialization/reset instructions, reset-pattern signatures never fire.
- **PROOF:** In 'Timing the Transient Execution: A New Side-Channel Attack on Intel CPUs' (arXiv:2304.10877v1), the proposed transient EFLAGS-to-Jcc timing channel explicitly does not need to reset the EFLAGS register manually to an initial state prior to the attack, making it harder to detect or mitigate. ([source](http://arxiv.org/abs/2304.10877v1))

### `SEC-110` — transient_execution_non_cache_channels (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** Do NOT rely on cache-partitioning, cache-flushing, or cache-monitoring defenses to block Meltdown-style transient-execution exfiltration on Intel CPUs.
- **WHEN:** Defending Intel x86 processors (demonstrated on Core i7-6700, i7-7700, and i9-10980XE) against transient-execution data leakage using cache-centric mitigations.
- **WHY:** Transient execution alters the EFLAGS register, creating a measurable execution-time slowdown on subsequent Jcc (jump on condition code) instructions that encodes and leaks secret data entirely inside the execution core without utilizing the cache hierarchy.
- **PROOF:** In 'Timing the Transient Execution: A New Side-Channel Attack on Intel CPUs' (arXiv:2304.10877v1), the authors demonstrate an EFLAGS-to-Jcc timing side channel on Intel Core i7-6700, i7-7700, and i9-10980XE CPUs and pair it with Meltdown on the i7-6700 and i7-7700 to achieve a 100% leaking success rate without touching the cache system. ([source](http://arxiv.org/abs/2304.10877v1))

### `SEC-111` — transient_window_bandwidth (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** Do NOT bound transient-execution leakage threat models or speculation-window budgets at <= 3 bytes per transient window.
- **WHEN:** Assessing the maximum secret extraction capacity of Spectre-like transient-execution windows when designing speculative execution defenses.
- **WHY:** Higher-density microarchitectural encodings such as Stream+Reload extract 7.83 bytes on average inside a single transient window, invalidating risk estimates or mitigations predicated on a ~3-byte per-window ceiling.
- **PROOF:** In 'Osiris: Automated Discovery of Microarchitectural Side Channels' (arXiv:2106.03470v1), the Stream+Reload covert channel for transient-execution attacks leaks an average of 7.83 bytes within a single transient window, more than doubling the prior state-of-the-art limit of up to 3 bytes. ([source](http://arxiv.org/abs/2106.03470v1))

### `SEC-115` — verifiable_homomorphic_encryption (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:crypto_poc_script`)
- **DON'T:** Do NOT deploy the vADDG Verifiable Oblivious PRF scheme (Albrecht et al., Eurocrypt) with its proposed 80-bit security parameters assuming 80-bit forgery resistance.
- **WHEN:** Verifiable Oblivious PRF deployments using vADDG (which embeds secret verification metadata inside HE ciphertexts) configured with the paper's 80-bit parameter set.
- **WHY:** An attacker exploits the underlying homomorphic operations and the secret-embedding structure in ciphertexts to forge valid verification outputs with far less work than the claimed 2^80 bound, collapsing effective security below 10 bits.
- **PROOF:** "Cryptanalysis on Lightweight Verifiable Homomorphic Encryption" presents a concrete forgery attack against the Eurocrypt vADDG scheme showing that its proposed 80-bit security parameters yield less than 10 bits of concrete security. ([source](http://arxiv.org/abs/2502.12628v3))

### `SEC-116` — verifiable_homomorphic_encryption (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:crypto_poc_script`)
- **DON'T:** Do NOT use Replication Encoding (REP) or Polynomial Encoding (PE) lightweight Verifiable Homomorphic Encryption (Chatel et al., CCS) to verify outsourced Fully Homomorphic Encryption (FHE) evaluations.
- **WHEN:** Outsourced FHE computation where a client embeds secret verification information into input ciphertexts `ct` via REP or PE and checks the server-returned `f(ct)`.
- **WHY:** A malicious server can exploit the encryption scheme's homomorphic properties to retrieve the embedded secret verification information in encrypted form from the input ciphertexts and use it to modify the output ciphertext undetectably in linear time with probability 1.
- **PROOF:** "Cryptanalysis on Lightweight Verifiable Homomorphic Encryption" demonstrates an attack on both REP and PE schemes that succeeds with probability 1 in linear time complexity when instantiated with FHE. ([source](http://arxiv.org/abs/2502.12628v3))

### `SEC-117` — verifiable_homomorphic_encryption (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:crypto_poc_script`)
- **DON'T:** Do NOT assume that embedding secret verification values inside HE input ciphertexts prevents an untrusted server from substituting an unauthorized evaluation function `f'`.
- **WHEN:** Outsourced VHE protocols whose integrity check relies on secret values embedded within ciphertexts to authenticate that the server evaluated function `f`.
- **WHY:** Because the verification relies on algebraic properties of the secret embedding, an adversary can craft an altered function `f'` whose output remains consistent on the secret verification components while altering the actual computed payload without triggering rejection.
- **PROOF:** "Cryptanalysis on Lightweight Verifiable Homomorphic Encryption" demonstrates a second attack vector against secret-embedding VHE schemes (REP, PE, vADDG) that exploits the embedding structure to replace `f` with a tampered `f'` that still satisfies verification on the input values. ([source](http://arxiv.org/abs/2502.12628v3))

### `SEC-122` — wifi_frame_size_side_channel (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** Do not rely on WEP, WPA2, or WPA3 Wi-Fi link-layer encryption to prevent off-path attackers from detecting and hijacking victim TCP connections unless frame sizes are mitigated.
- **WHEN:** Clients communicate over encrypted Wi-Fi networks (WEP/WPA2/WPA3) where an off-path attacker can observe wireless frame sizes.
- **WHY:** TCP receivers emit response packets (such as ACK and RST) of varying lengths, and Wi-Fi encryption preserves consistent, distinguishable encrypted frame sizes, leaking connection state to off-path observers for TCP hijacking.
- **PROOF:** In "Off-Path TCP Hijacking in Wi-Fi Networks: A Packet-Size Side Channel Attack", none of 30 tested wireless routers from 9 vendors prevented the attack, which terminated an SSH session in 19 seconds, injected malicious web traffic in 28 seconds, and succeeded in 75 of 80 (93.75%) real-world Wi-Fi networks. ([source](http://arxiv.org/abs/2402.12716v5))

### `SEC-158` — reentrant_destructor_callback_uaf (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** NEVER allow user-controlled callbacks, destructors, or error handlers to re-enter reference-counted or stateful objects mid-operation.
- **WHEN:** When executing untrusted scripts in engines or parsers that invoke destructors, property setters, or DOM event handlers during object mutation.
- **WHY:** Nested re-entrant calls can mutate assumptions held by the outer frame or trigger duplicate reference-release calls, causing premature deallocation and use-after-free.
- **PROOF:** CWE-1265 / CVE-2018-8174 ("Double Kill" in VBScript via Class_Terminate/setter re-entrance causing spurious Release and UAF) and CVE-2014-1772 (onerror CDOMRange re-entrance). ([source](https://cwe.mitre.org/data/definitions/1265.html))

### `SEC-162` — ip_syntax_ssrf_parser_differential (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** NEVER validate IP addresses using partial syntax checks that accept non-canonical octal or hexadecimal notations.
- **WHEN:** When enforcing SSRF allowlists or blocklists on user-supplied hostnames or IP strings before network requests.
- **WHY:** If the validator assumes decimal syntax while the downstream resolver accepts alternate radix encodings, attackers can smuggle restricted addresses past SSRF filters.
- **PROOF:** CWE-1286 / CVE-2016-4029: Improper decimal IP syntax validation permits octal or hexadecimal IP parsing, bypassing SSRF protection. ([source](https://cwe.mitre.org/data/definitions/1286.html))

### `SEC-169` — hardware_physical_side_channels (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** NEVER vary power draw, EM emissions, or display pixel counts in proportion to secret values on hardware devices.
- **WHEN:** Implementing cryptographic operations or secret PIN/password UI on hardware wallets and microcontrollers.
- **WHY:** Observable variations in USB current or electromagnetic radiation leak private keys and displayed secrets to physical measurement.
- **PROOF:** CWE-1300; CVE-2019-14353 (USB power vs pixel count leaks wallet PIN), CVE-2021-3011 (EM private key extraction), CVE-2022-35888 ([source](https://cwe.mitre.org/data/definitions/1300.html))

### `SEC-173` — fault_injection_instruction_skip (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** NEVER guard security-critical SoC boot or verification modes with single unredundant checks lacking fault-detection sensors.
- **WHEN:** Designing or implementing verification states and secure boot branches on System-on-Chip hardware.
- **WHY:** Physical fault injection can skip single verification instructions, bypassing security checks and enabling arbitrary code execution.
- **PROOF:** CWE-1332; CVE-2019-15894 (fault injection bypasses verification mode enabling arbitrary code execution) ([source](https://cwe.mitre.org/data/definitions/1332.html))

### `SEC-182` — mixed_radix_ip_parsing (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** NEVER validate IPv4 addresses or numeric ACLs with decimal-only parsers when downstream stacks accept leading-zero octal notation.
- **WHEN:** Enforcing SSRF blocklists, IP allowlists, or CIDR checks across standard libraries or network filters.
- **WHY:** Validator and socket library disagreement over zero-padded octets lets attackers bypass private-IP filters into internal targets.
- **PROOF:** CWE-1389; CVE-2021-29921 (Python stdlib zero-prepended IP SSRF), CVE-2021-28918 (IP block SSRF), CVE-2021-29662 (Perl ACL bypass) ([source](https://cwe.mitre.org/data/definitions/1389.html))

### `SEC-187` — soc_flash_protection_init_glitch (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** NEVER initialize hardware memory-bus protection solely from unprotected flash reads without fault-injection hardening.
- **WHEN:** Bootstrapping microcontroller SoC memory protection states from non-volatile flash registers.
- **WHY:** Without fault-injection protection (CWE-1319), glitching the flash-to-register initialization leaves the memory bus in an unprotected state on boot.
- **PROOF:** CWE-1419 CVE-2020-27211 (microcontroller SoC flash register memory-bus protection init bypassed via missing CWE-1319 fault-injection defense) ([source](https://cwe.mitre.org/data/definitions/1419.html))

### `SEC-188` — implicit_init_writable_search_path (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** NEVER implicitly initialize localization or library resources using hardcoded paths under user-writable root drives.
- **WHEN:** Loading gettext catalogs or library dependencies via implicit initialization on Windows hosts.
- **WHY:** Implicitly resolving a hardcoded path on user-writable C:\ introduces an untrusted search path (CWE-427), enabling local actors to spoof messages or assets.
- **PROOF:** CWE-1419 CVE-2023-25815 (gettext implicit initialization with hardcoded C:\ path enables CWE-427 untrusted search path message spoofing) ([source](https://cwe.mitre.org/data/definitions/1419.html))

### `SEC-189` — transient_branch_speculation_leak (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** NEVER guard secret-dependent memory accesses solely with conditional or indirect branches across trust boundaries.
- **WHEN:** Executing privileged, sandboxed, or multi-tenant code on processors with speculative branch prediction or machine clears.
- **WHY:** Mispredicted conditional/indirect branches or self-modifying code machine clears execute unauthorized paths transiently, leaking memory over covert channels.
- **PROOF:** CWE-1420 CVE-2017-5753 (conditional branch predictor), CVE-2022-0002 (indirect branch predictor), CVE-2021-0089 (self-modifying code machine clear) ([source](https://cwe.mitre.org/data/definitions/1420.html))

### `SEC-190` — transient_store_forwarding_leak (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** NEVER assume hardware store-to-load forwarding or fault recovery isolates stale secrets from transient dependent loads.
- **WHEN:** Running cross-domain workloads on CPUs with fast store-forwarding predictors or microcode-assist fault paths.
- **WHY:** Faults, aborts, or fast store-forwarding mispredictions forward stale or wrong store data to transient loads, causing victims to leak secrets covertly.
- **PROOF:** CWE-1422 CVE-2020-0551 (fault/abort transient load forwards stale data), CVE-2020-8698 (fast store forwarding predictor leaks data) ([source](https://cwe.mitre.org/data/definitions/1422.html))

### `SEC-198` — dom_parser_differential (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** NEVER rely on a separate sanitizer or validator whose tag-parsing grammar diverges from the consuming DOM parser.
- **WHEN:** When HTML or markup passes through security inspection before rendering in a permissive browser or JS DOM parser.
- **WHY:** A permissive downstream parser can silently accept malformed closing tags that the upstream validator ignores or misclassifies, bypassing inspection.
- **PROOF:** CWE-1471 / CVE-2026-83611 (JavaScript DOM parser silently accepts malformed end tags with trailing residue due to parser differential) ([source](https://cwe.mitre.org/data/definitions/1471.html))

### `SEC-202` — archive_motw_ads_propagation (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** NEVER extract untrusted archives on Windows without propagating the archive Zone.Identifier ADS to every extracted file.
- **WHEN:** When an archive utility or download handler extracts files from an internet-originated container on Windows NTFS.
- **WHY:** Dropping or mismatching the Mark-of-the-Web alternate data stream during extraction strips OS origin tracking, letting extracted payloads bypass SmartScreen or trust prompts.
- **PROOF:** CWE-1475 / CVE-2025-50328 & CVE-2026-58052 (Windows archive extractors fail to propagate Zone.Identifier MOTW due to incomplete state propagation and canonicalization errors) ([source](https://cwe.mitre.org/data/definitions/1475.html))

### `SEC-207` — noninteractive_mail_escape_execution (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** NEVER invoke legacy mail utilities from privileged or non-interactive contexts without disabling or filtering tilde escape sequences.
- **WHEN:** When setuid binaries or automated scripts pipe untrusted input into mail clients in non-interactive mode.
- **WHY:** If the mail program interprets inline escape sequences outside interactive TTY sessions, untrusted body lines can trigger unauthorized command execution.
- **PROOF:** CWE-150 / CVE-2002-0542 (mail program processes tilde escape sequences in non-interactive mode) & CVE-2000-0703 (setuid caller fails to filter escapes) ([source](https://cwe.mitre.org/data/definitions/150.html))

### `SEC-223` — microarchitectural_state_cleanup (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** NEVER assume microcode assists or speculative loads leave CPU buffers clean
- **WHEN:** Running multi-tenant or privilege-separated workloads on speculative CPUs
- **WHY:** Residual microarchitectural state from speculative load value injection persists across execution boundaries and leaks sensitive data through timing side-channels.
- **PROOF:** CWE-1342 / CVE-2020-0551 (Load Value Injection speculative execution side-channel) ([source](https://cwe.mitre.org/data/definitions/1342.html))

### `SEC-229` — mixed_radix_ip_parsing (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** DO NOT assume decimal-only parsing when validating zero-prefixed numeric inputs
- **WHEN:** Validating IPv4 strings or numeric identifiers before ACL checks or outbound fetches
- **WHY:** Parser mismatches between decimal validators and octal-interpreting network stacks allow zero-prepended addresses to evade access controls and trigger SSRF.
- **PROOF:** CWE-1389 / CVE-2021-29921 (Python stdlib SSRF), CVE-2021-28918, CVE-2021-29662 ([source](https://cwe.mitre.org/data/definitions/1389.html))

### `SEC-236` — transient_execution_covert_channels (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** NEVER rely on architectural branch checks alone to guard secrets during speculation
- **WHEN:** Executing sensitive memory reads near conditional branches or self-modifying code
- **WHY:** Branch mispredictions and machine clears transiently execute forbidden operations on sensitive data, leaving observable covert-channel footprints before rollback.
- **PROOF:** CWE-1420 / CVE-2017-5753 (conditional branch), CVE-2021-0089 (machine clear), CVE-2022-0002 ([source](https://cwe.mitre.org/data/definitions/1420.html))

### `SEC-237` — microarchitectural_transient_execution (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** NEVER assume faults or aborts block transient loads from forwarding stale data
- **WHEN:** When CPU microcode assists, faults, or fast store forwarding occur across security domains
- **WHY:** Faulting or predicted transient loads can forward stale or wrong store data to dependent instructions, leaking victim secrets via covert channels.
- **PROOF:** CWE-1422, CVE-2020-0551, CVE-2020-8698 ([source](https://cwe.mitre.org/data/definitions/1422.html))

### `SEC-243` — hardware_synthesis_verification (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** NEVER rely solely on RTL simulation to certify security invariants of synthesized hardware
- **WHEN:** When HDL designs implement address calculation, program-counter updates, or debug-load paths
- **WHY:** Synthesis tools can interpret HDL constructs differently from simulators, producing netlists with incomplete loads, bad addresses, or broken control flow.
- **PROOF:** CWE-1461, CVE-2025-51677, CVE-2025-51678, CVE-2025-51679 ([source](https://cwe.mitre.org/data/definitions/1461.html))

### `SEC-248` — parser_differential_control (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** NEVER validate security-sensitive formats with a parser whose grammar differs from the consumer
- **WHEN:** When multiple components parse a shared specification like HTML/DOM or structured messages
- **WHY:** A permissive downstream parser can accept malformed tags or syntax that an upstream validator ignores or rejects, bypassing content inspection.
- **PROOF:** CWE-1471, CVE-2026-83611 ([source](https://cwe.mitre.org/data/definitions/1471.html))

### `SEC-250` — security_data_transformation (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** NEVER deploy WAFs or URL normalizers whose transformations alter downstream semantics
- **WHEN:** When parsing HTTP multipart bodies or normalizing URLs before routing or inspection
- **WHY:** Non-equivalent parsing of edge cases like leading whitespace or multipart boundaries makes security filters inspect different data than backends run.
- **PROOF:** CWE-1474, CVE-2022-48279, CVE-2022-24723 ([source](https://cwe.mitre.org/data/definitions/1474.html))

### `SEC-252` — bus_interconnect_write_protocol (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** NEVER speculatively propagate bus write requests without enforcing timely manager completion
- **WHEN:** When designing multi-manager shared on-chip interconnects such as AXI bus fabrics
- **WHY:** Propagating a write request before data arrives without timeout or completion enforcement lets a stalled or malicious manager lock the shared bus.
- **PROOF:** CWE-1476, REF-1586 ([source](https://cwe.mitre.org/data/definitions/1476.html))

### `SEC-254` — escape_sequence_sanitization (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** DO NOT strip ANSI escape sequences only for UI display while passing the raw string downstream
- **WHEN:** Rendering untrusted filenames or messages in approval dialogs or invoking CLI tools like mail from privileged wrappers
- **WHY:** Display-only sanitization hides control characters from the user while downstream terminals or non-interactive programs execute the retained escape sequences.
- **PROOF:** CWE-150; CVE-2024-27936 (dialog strips ANSI escapes from filename display while preserving raw escapes in target path); CVE-2002-0542; CVE-2000-0703. ([source](https://cwe.mitre.org/data/definitions/150.html))

### `SEC-279` — overly_restrictive_extension_regex (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** DO NOT enforce security policies using end-of-string extension regexes when the server evaluates multi-extension filenames.
- **WHEN:** When an upstream filter checks trailing file extensions while a web server like Apache resolves earlier extensions.
- **WHY:** A regex anchored strictly to the final extension ignores filenames with an extra trailing suffix, allowing uploaded or requested files to bypass the filter while still being executed by the server's handler equivalence rules.
- **PROOF:** CWE-186; CVE-2005-1604 (multi-extension filename bypassing strict trailing PHP regex while still parsed as PHP by Apache). ([source](https://cwe.mitre.org/data/definitions/186.html))

### `SEC-313` — x86_isa_doc_guided_fuzzing (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** DO NOT guide x86 hardware instruction fuzzing or search heuristics using the manufacturer's reference documentation.
- **WHEN:** When auditing an x86 processor specifically to uncover hidden, proprietary, or unacknowledged instructions outside the published ISA.
- **WHY:** Manufacturer specifications intentionally exclude secret functionality and leave gaps in opcode tables; anchoring a fuzzer's search space to documented encodings guarantees you lose from the start by skipping the exact undocumented instructions you are trying to find.
- **PROOF:** Christopher Domas (Black Hat, "Breaking the x86 Instruction Set") warns that documentation-guided fuzzing fails immediately because Intel SDM and Intel Appendix H withhold secret processor behavior. ([source](https://www.youtube.com/watch?v=KrksBdWcZgQ))

### `SEC-315` — x86_isa_dfs_length_tunneling (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** DO NOT exhaustively iterate trailing operand or immediate bytes once an x86 candidate instruction's length and exception behavior stop changing.
- **WHEN:** When enumerating the x86 instruction set via live execution (e.g., Sandsifter) to collapse the 15-byte search space into a tractable scan.
- **WHY:** Bytes that do not alter instruction length or exception behavior are merely register or immediate operands rather than structural decoding bytes; failing to roll over after 256 values and backtrack via depth-first tunneling leaves you trapped in 1.3 × 10^36 combinations instead of compressing the search to ~100 million structural encodings (~1 day).
- **PROOF:** Christopher Domas (Black Hat, "Breaking the x86 Instruction Set") shows Sandsifter's DFS byte-tunneling reduces 1.3 × 10^36 15-byte combinations to ~100 million instructions scannable in about a day. ([source](https://www.youtube.com/watch?v=KrksBdWcZgQ))

### `SEC-333` — remote_access_protocol_security (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** DO NOT rely on SSH over unauthenticated TCP for session resilience against active network attackers when single-packet connection termination is unacceptable.
- **WHEN:** Maintaining remote administrative sessions across untrusted or adversarial network paths where availability matters.
- **WHY:** Because SSH carries its encrypted stream over unauthenticated TCP rather than authenticating every datagram like Mosh, an attacker can terminate an entire SSH session by injecting a single forged TCP RST packet.
- **PROOF:** HN veteran acct1771 quoting Mosh's protocol comparison in the Matrix.org security breach post-mortem thread explaining TCP RST attacks against SSH versus Mosh's per-datagram authentication. ([source](https://news.ycombinator.com/item?id=19857744))

### `SEC-430` — rsa_bleichenbacher_oracles (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:crypto_poc_script`)
- **DON'T:** DO NOT share an RSA private key or wildcard certificate between TLS endpoints and legacy SSLv2 services
- **WHEN:** Provisioning TLS certificates and RSA key pairs across multi-service or legacy enterprise fleets
- **WHY:** Bleichenbacher padding oracles are key-bound rather than protocol-bound, allowing an attacker to capture modern TLS traffic and query an isolated legacy SSLv2 port on another host using the same RSA modulus to recover session keys.
- **PROOF:** DROWN (CVE-2016-0800) decrypted modern TLS handshakes in ~40,000 queries (or under 1 minute with OpenSSL CVE-2016-0703) across 33% of HTTPS servers by querying co-hosted SSLv2 mail/legacy services sharing RSA keys. ([source](https://drownattack.com/drown-attack-paper.pdf))

### `SEC-436` — kleptography_drbg (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:crypto_poc_script`)
- **DON'T:** DO NOT rely on swapping hardcoded Dual_EC constants to neutralize kleptography without removing the algebraic trapdoor mechanism entirely.
- **WHEN:** Auditing legacy VPN appliances or firmware builds containing parameterized elliptic-curve RNG constants.
- **WHY:** A build-pipeline compromise can overwrite the hardcoded point Q with an attacker-chosen constant, transferring passive decryption capability with zero observable runtime anomalies.
- **PROOF:** CVE-2015-7756 in Juniper ScreenOS silently substituted the Dual_EC Q constant in unauthorized code; Checkoway et al. showed it enabled passive decryption of IKE/VPN traffic. ([source](https://hovav.net/ucsd/dist/juniper.pdf))

### `SEC-439` — hardware_tee_fault_injection (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** NEVER rely on SGX memory encryption and authentication without locking out untrusted OS access to CPU voltage and frequency interfaces.
- **WHEN:** When running cryptographic primitives or memory-safe logic inside enclaves under a privileged untrusted host OS.
- **WHY:** Privileged DVFS interfaces permit software undervolting that induces silent hardware computation errors, breaking enclave integrity and leaking keys.
- **PROOF:** Plundervolt (IEEE S&P 2020) demonstrated fault-induced AES-NI key recovery and memory corruption inside SGX despite memory encryption. ([source](https://plundervolt.com/doc/plundervolt.pdf))

### `SEC-458` — hardware_attestation_relay (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:proverif_tamarin`)
- **DON'T:** NEVER treat a valid TPM Endorsement Certificate and signed PCR Quote as proof that the TPM physically resides on the attested host.
- **WHEN:** Designing remote or local hardware attestation workflows using TPM 2.0 quotes, Endorsement Keys, or device attestation certificates.
- **WHY:** An Endorsement Certificate proves only that a key belongs to a genuine manufacturer TPM—not which physical motherboard or enclosure houses it. Compromised host software or an interposer can wormhole attestation challenges to a remote clean TPM and return a valid signed quote for an untrusted platform.
- **PROOF:** Bryan Parno (USENIX HotSec 2008, 'Bootstrapping Trust in a Trusted Platform') formalized the 'cuckoo attack', proving local malware can relay TPM_Quote challenges over a network link to an attacker-controlled genuine TPM unless timing/proximity bounds are verified. ([source](https://www.usenix.org/legacyurl/bootstrapping-trust-trusted-platform))

### `SEC-462` — sandbox_resource_metering (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** NEVER meter guest-to-host list or array marshaling fuel solely by byte payload size when elements can be zero-sized types (ZSTs).
- **WHEN:** Enforcing deterministic fuel or gas limits across FFI, ABI, or component-model boundaries that accept typed lists.
- **WHY:** A list of ZSTs has zero total byte stride even at huge element counts, so byte-based fuel accounting charges zero fuel while the host still spends O(N) CPU time validating, iterating, or lowering elements, allowing the guest to stall the host.
- **PROOF:** RUSTSEC-2026-0648 (GHSA-fc7q-w4mv-833p) in wasmtime ([source](https://github.com/rustsec/advisory-db/blob/main/crates/wasmtime/RUSTSEC-2026-0648.md))

### `SEC-467` — parser_differential (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** NEVER inspect an untrusted ZIP archive via its Central Directory and extract it via a streaming Local File Header reader without enforcing cross-header consistency.
- **WHEN:** Validating or filtering ZIP entries before extraction when different pipeline stages use random-access (`ZipArchive`) vs streaming (`ZipStreamReader`) APIs.
- **WHY:** ZIP stores filenames, sizes, and metadata redundantly in both Local File Headers and the Central Directory; attackers craft mismatched entries so security scanners see benign Central Directory names while streaming extractors write arbitrary files under Local Header names.
- **PROOF:** RUSTSEC-2026-0548 (CVE-2026-115905 / GHSA-m665-v7pm-7grj) in zip::ZipStreamReader vs ZipArchive. ([source](https://github.com/rustsec/advisory-db/blob/main/crates/zip/RUSTSEC-2026-0548.md))

### `SEC-474` — cpu_microarchitectural_leaks (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** NEVER assume speculative rollback of register-zeroing instructions such as VZEROUPPER preserves cross-tenant register-file isolation on shared physical CPU cores.
- **WHEN:** Co-scheduling mutually untrusted processes, hyperthreads, or VM guests on AMD Zen 2 cores without microcode mitigation
- **WHY:** On AMD Zen 2, rolling back a speculatively executed VZEROUPPER after an XMM/YMM merge dependency leaves the upper YMM bits in an undefined state mapped to stale physical register-file entries from other processes, threads, or guests, leaking data architecturally without a timing side channel.
- **PROOF:** ZenBleed (CVE-2023-20593) in google/security-research pocs/cpus/zenbleed/README.md ([source](https://github.com/google/security-research/blob/master/pocs/cpus/zenbleed/README.md))

### `SEC-475` — speculative_execution_mitigations (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** NEVER design return-address speculation mitigations assuming CPUs always consult the RSB/RAS before the BTB and ignore speculative stack-slot writes.
- **WHEN:** Architecting retpolines, RSB stuffing, or compiler indirect-branch defenses across Intel Skylake/Cascade Lake and AMD Zen 1/Zen 2 microarchitectures
- **WHY:** Certain microarchitectures deviate from strict RSB-then-BTB fallback ordering or forward speculative overwrites to the return address via the store buffer, causing ret instructions to mispredict to attacker-controlled targets despite RSB-based defenses.
- **PROOF:** google/security-research pocs/cpus/top-of-stack/README.md (Unexpected Speculation Control of RETs on Skylake, Cascade Lake, Zen 1, and Zen 2) ([source](https://github.com/google/security-research/blob/master/pocs/cpus/top-of-stack/README.md))

### `SEC-479` — aslr_and_branch_predictor_isolation (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** NEVER flush Branch Target Buffer (BTB) state only on untrusted-to-trusted context transitions while omitting flushes on trusted-to-untrusted switches.
- **WHEN:** Implementing Spectre-BTI mitigations across user-to-user or kernel-to-user boundaries to preserve victim ASLR
- **WHY:** Flushing only attacker-to-victim prevents forward BTI injection but leaves BTB entries populated by the victim's own return instructions intact when switching back to the attacker, enabling RET2ASLR to leak victim code pointers and defeat ASLR.
- **PROOF:** RET2ASLR in google/security-research pocs/cpus/ret2aslr/README.md ([source](https://github.com/google/security-research/blob/master/pocs/cpus/ret2aslr/README.md))

### `SEC-484` — branch_history_injection (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** NEVER assume disabling unprivileged eBPF and deploying cross-mode BHB untraining fully mitigates Branch History Injection against kernel indirect branches.
- **WHEN:** Relying on eBPF restrictions and user-to-kernel BHB clearing on Intel Skylake and Cascade Lake systems to prevent arbitrary kernel memory disclosure
- **WHY:** Generic native kernel constructs such as standard loop paths leading to indirect jumps allow intra-mode branch history training inside the kernel itself, bypassing cross-mode untraining to reach native disclosure gadgets.
- **PROOF:** Intra-mode BHI in google/security-research pocs/cpus/intra-mode-bhi/README.md ([source](https://github.com/google/security-research/blob/master/pocs/cpus/intra-mode-bhi/README.md))

### `SEC-485` — speculative_return_stack_overflow (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** NEVER assume dispatch-serializing instructions such as lfence, cpuid, or rdtscp purge or block PhantomJMP/PhantomCALL RAS poisoning on AMD Zen 3 or Zen 4.
- **WHEN:** Mitigating Inception/SRSO across KVM guests and hosts on AMD Zen 3/Zen 4 by relying on call-stack depth or dispatch-serializing barriers
- **WHY:** Injecting a colliding PhantomJMP after a dispatch-serializing instruction (cpuid, lfence, rdtscp, wrmsr, invlpga) preserves all PhantomCALL-injected RAS entries across subsequent returns, making even shallow-stack code on Zen 3 and Zen 4 directly exploitable.
- **PROOF:** Novel Inception/SRSO exploitation method in google/security-research pocs/cpus/inception/README.md ([source](https://github.com/google/security-research/blob/master/pocs/cpus/inception/README.md))

### `SEC-486` — x86_context_switch_errata (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** NEVER rely on user-space vector-zeroing instructions alone to guarantee secret erasure or XMM/YMM persistence across syscalls on unpatched AMD Zen 2 CPUs.
- **WHEN:** Wiping sensitive XMM/YMM state (e.g., via vpxor or vzeroall) or saving extended state across context switches on Zen 2 prior to microcode patch 0x08301055
- **WHY:** Specific SSE instructions such as UCOMISS xmm, m32 corrupt XSAVES state tracking during syscall context switches, causing recent vector-register modifications or zeroization to be discarded and previously saved secret values to reappear.
- **PROOF:** AMD Errata 1386 in google/security-research pocs/cpus/errata/amd/1386/README.md (Zen 2 pre-patch 0x08301055 XSAVES + UCOMISS register corruption) ([source](https://github.com/google/security-research/blob/master/pocs/cpus/errata/amd/1386/README.md))

### `SEC-488` — microcode_integrity_and_threat_modeling (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** NEVER assume an untrusted host OS or ring-0 VMM is cryptographically prevented from forging and loading custom CPU microcode patches in confidential computing threat models.
- **WHEN:** Designing confidential VM attestation or root-of-trust threat models against a compromised ring-0 host on AMD Zen processors
- **WHY:** Bypassable microcode signature verification allows a root-privileged attacker to modify microcode headers, re-sign custom patches with zentool, and load arbitrary instruction behavior onto cores via MSR writes.
- **PROOF:** EntrySign and Zentool in google/security-research pocs/cpus/entrysign/zentool/README.md ([source](https://github.com/google/security-research/blob/master/pocs/cpus/entrysign/zentool/README.md))

### `SEC-490` — sandbox_host_resource_exhaustion (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** NEVER pass an untrusted-guest-populated hash map bounded only by byte size directly to a downstream library that mutates it via infallible panicking inserts.
- **WHEN:** Forwarding guest-constructed HTTP HeaderMap instances from a sandboxed runtime (e.g., WASI-HTTP) into a host HTTP stack like hyper that appends its own headers.
- **WHY:** Even when total byte size is capped, an attacker can craft ~6553 header names with colliding FNV-1a hashes or contiguous runs to exhaust the map's slot headroom, causing hyper's subsequent infallible insert to panic and crash the host.
- **PROOF:** bytecodealliance/wasmtime GHSA-gwgc-gc57-mv5f ([source](https://github.com/bytecodealliance/wasmtime/security/advisories/GHSA-gwgc-gc57-mv5f))

### `SEC-492` — metering_and_dos_amplification (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** NEVER meter FFI or hostcall deserialization cost solely by multiplying element count by sizeof(host_type) when zero-sized types (ZSTs) can appear in nested lists.
- **WHEN:** Lifting guest-controlled lists or nested structures (e.g., WIT list<list<T>> where T is a single-case no-payload variant) across an execution-metered boundary.
- **WHY:** ZST elements charge zero fuel while still forcing per-element validation, and multiple outer elements can alias the same inner guest memory slice, amplifying 1 MiB of fuel into 2^31 validation steps that stall the host thread uninterruptibly.
- **PROOF:** bytecodealliance/wasmtime GHSA-fc7q-w4mv-833p ([source](https://github.com/bytecodealliance/wasmtime/security/advisories/GHSA-fc7q-w4mv-833p))

### `SEC-494` — url_parser_differential (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** NEVER approximate RFC 3986 per-segment path parameters (`;param`) by truncating everything after the first semicolon in the URL path when fronting servlet backends.
- **WHEN:** Enforcing path-based routing or RBAC in a reverse proxy ahead of backends like Apache Tomcat that strip `;matrix` parameters per individual path segment.
- **WHY:** First-semicolon truncation (RFC 1808 style) and raw matching both disagree with per-segment stripping on paths with intermediate parameters, letting attackers dodge protected route prefixes at the proxy while reaching restricted endpoints upstream.
- **PROOF:** envoyproxy/envoy GHSA-m745-gh6x-349x (CVE-2026-73511) ([source](https://github.com/envoyproxy/envoy/security/advisories/GHSA-m745-gh6x-349x))

### `SEC-497` — policy_evaluation_semantics (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** NEVER collapse regex encoding or domain errors (such as invalid UTF-8 in RE2's default UTF-8 mode) into a boolean non-match when evaluating security DENY policies over RFC-valid binary HTTP headers.
- **WHEN:** Applying UTF-8-mode regex matchers (e.g., Envoy safe_regex) to HTTP header values where RFC 9110 permits raw `obs-text` octets (`0x80`-`0xff`), such as `If-Match` entity tags.
- **WHY:** Appending a single `0xff` byte to an otherwise prohibited ASCII header causes `RE2::FullMatch` to abort UTF-8 consumption and return false, turning positive RBAC DENY rules fail-open while byte-oriented upstream consumers still match the intact ASCII tag.
- **PROOF:** envoyproxy/envoy GHSA-23xh-2qxr-3xv8 (CVE-2026-73552) ([source](https://github.com/envoyproxy/envoy/security/advisories/GHSA-23xh-2qxr-3xv8))

### `SEC-506` — cross_origin_read_blocking (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** DO NOT deliver unrequested cross-site HTML, XML, or JSON payloads into a renderer process memory space even if the DOM blocks script access
- **WHEN:** fetching subresources (e.g., via img or script tags) from cross-origin servers into an isolated renderer
- **WHY:** Once cross-origin bytes enter the renderer's virtual memory, Spectre-class attacks leak the raw response body regardless of MIME-type parse errors or DOM-level Same-Origin Policy restrictions.
- **PROOF:** Google's Site Isolation architecture (Reis et al., USENIX Security) pairs process isolation with Cross-Origin Read Blocking (CORB) in the browser/network process to drop cross-site data before renderer delivery. ([source](https://security.googleblog.com/2018/07/mitigating-spectre-with-site-isolation.html))

### `SEC-574` — adcs_pki_hardening (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** NEVER leave Active Directory Certificate Services HTTP web enrollment enabled without Extended Protection for Authentication
- **WHEN:** Deploying or auditing internal Windows PKI web-enrollment endpoints alongside default domain coercion-capable RPC services
- **WHY:** Without channel binding and EPA enforcement, coerced NTLM machine authentications relayed to ADCS web enrollment yield valid domain-trusted certificates that bypass password policies and MFA via Kerberos certificate authentication.
- **PROOF:** NSA and CISA's October 2023 joint advisory AA23-278A identified ADCS web-enrollment servers as a top systemic misconfiguration enabling unauthenticated NTLM authentication coercion and relay to forge trusted machine or Domain Controller certificates for Kerberos TGT issuance. ([source](https://www.cisa.gov/news-events/cybersecurity-advisories/aa23-278a))

### `SEC-317` — x86_trap_flag_length_detection (`DIAMOND-S3` · `CRAFT` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** DO NOT rely solely on the x86 Trap Flag (subtracting old IP from new IP in a single-step handler) to measure instruction length during CPU fuzzing.
- **WHEN:** When executing arbitrary 15-byte byte sequences on an x86 processor to observe each instruction's decoded byte length.
- **WHY:** The Trap Flag only delivers the post-instruction pointer after an instruction executes without faulting; any instruction that triggers a fault jumps to the fault handler without advancing IP/EIP/RIP, causing Trap-Flag-only measurement to fail on every faulting encoding.
- **PROOF:** Christopher Domas (Black Hat, "Breaking the x86 Instruction Set") highlights the Trap Flag catch in Sandsifter: subtracting new vs. old instruction pointer fails whenever an executed instruction faults. ([source](https://www.youtube.com/watch?v=KrksBdWcZgQ))

### `SEC-437` — key_zeroization_compiler (`DIAMOND-S3` · `CRAFT` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** DO NOT assume C23 memset_explicit() or explicit_bzero() wipes all copies of a secret when register pressure spills values to the stack.
- **WHEN:** Compiling cryptographic primitives holding key material across high-register-pressure loops or inlined functions.
- **WHY:** Compilers promote secrets into CPU registers and spill them to hidden temporary stack slots outside the declared buffer; wiping only the source buffer leaves shadow stack copies and register state intact.
- **PROOF:** C23 memset_explicit design records and compiler hardening analyses show explicit buffer wipes miss spilled stack slots and caller-saved registers without -fzero-call-used-regs or stack scrubbing. ([source](https://abstractmachine.dev/writing/zeroization-blogpost/))

### `SEC-045` — gpu_fuzzing_memory_safety (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** Do NOT fuzz or test CUDA programs for exploitable memory-safety vulnerabilities by translating GPU kernels to run on CPUs.
- **WHEN:** Auditing or fuzzing heterogeneous CPU-GPU CUDA software stacks for memory-safety bugs.
- **WHY:** Translating CUDA code to CPU execution strips away GPU-specific architectural semantics and memory behavior, creating unfaithful test executions that miss real GPU-side vulnerabilities.
- **PROOF:** arXiv:2603.05725v1 ("Challenges and Design Considerations for Finding CUDA Bugs Through GPU-Native Fuzzing") showed that current GPU bug-finding approaches relying on CPU translation perform unfaithful program execution that fails to capture CPU-GPU architectural differences, motivating GPU-native fuzzing. ([source](http://arxiv.org/abs/2603.05725v1))

### `SEC-423` — credential_vault_breach_liability (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER store unencrypted vault metadata alongside encrypted customer secrets or treat password-manager breach damages as capped at credit-monitoring costs.
- **WHEN:** When architecting zero-knowledge credential managers, secrets vaults, or KMS products whose customers hold bearer digital assets.
- **WHY:** Exfiltrated encrypted vaults paired with unencrypted metadata enable attackers to run offline brute-force cracking indefinitely on weaker master passwords. Plaintiffs can survive motions to dismiss and force asset-specific restitution pools—such as dedicated cryptocurrency reimbursement funds—far exceeding standard consumer PII monitoring settlements.
- **PROOF:** In re LastPass Security Incident Litigation (D. Mass., motion to dismiss partly denied July 2024) produced a $24.45M class-action settlement over the 2022 vault backup breach, including an $8.2M cash fund plus a first-of-its-kind $16.25M cryptocurrency theft reimbursement pool. ([source](https://www.lastpasssettlement.com/Home/FAQ))

### `SEC-442` — tee_memory_aliasing (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER trust hardware memory-encryption integrity or remote attestation if the memory controller relies on unauthenticated DIMM SPD sizing.
- **WHEN:** When deploying AMD SEV-SNP confidential VMs in cloud or edge environments exposed to physical hardware tampering.
- **WHY:** Altering SPD geometry tricks the memory controller into physical address aliasing, bypassing CPU access controls to enable ciphertext replay and attestation bypass.
- **PROOF:** BadRAM (IEEE S&P); used $10-$159 SPD manipulation hardware to break DDR4/DDR5 address isolation and bypass AMD SEV-SNP attestation. ([source](https://luca-wilke.com/publication/ieeesp25-badram/))

### `SEC-524` — yara_nlp_negation (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER implement naive negative-keyword suppression ('don\'t', 'do not', 'never') on ransomware or extortion rules without distinguishing true prohibitions from negated-hesitation imperatives.
- **WHEN:** When filtering defensive security advice out of YARA or static-analysis rules that detect ransomware extortion and cryptocurrency payment demands.
- **WHY:** Blanket negation filtering silently misses real extortion demands phrased as 'Don't forget to send 0.5 BTC' or 'Do not hesitate to pay 1 bitcoin', while omitting negation context triggers false positives on incident-response docs like 'Your data has been encrypted. Never pay the ransom in Bitcoin; report it.'
- **PROOF:** tests/integration/test_ransomware_rule.py tests the full graph + YARA rule across JSON, Markdown, SARIF, and terminal outputs, confirming 'Never pay the ransom in Bitcoin' returns False even after 'Your data has been encrypted.', whereas 'Don't forget to send 0.5 BTC...' and 'Do not hesitate to pay 1 bitcoin...' and multiline imperatives return True. ([source](https://github.com/NVIDIA/SkillSpector/blob/main/tests/integration/test_ransomware_rule.py))

### `SEC-533` — permission_model_coupling (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER toggle or patch a composite superuser permission flag on existing profiles without snapshotting per-object CRUD permissions first, as enabling and later revoking it mutates dependent object flags irreversibly.
- **WHEN:** When administering or scripting changes to role-based access systems where high-level system flags implicitly auto-enable lower-level object permissions.
- **WHY:** Enabling a composite flag like Modify All Data automatically flips Read, Create, Edit, and Delete across all standard and custom objects; simply unchecking the top-level flag later cannot infer the prior per-object baseline, leaving profiles either over-privileged or stripped blank.
- **PROOF:** Salesforce KB 000384401 & May 17, 2019 Pardot incident: Toggling Modify All Data cascades across dependent object-level CRUD permissions, so rolling back the errant DML script left customer orgs stripped of baseline object permissions requiring manual profile reconstruction. ([source](https://help.salesforce.com/s/articleView?id=000384401&language=en_US&type=1))

### `SEC-542` — supply_chain_release_integrity (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER restrict upstream supply-chain audits to version-controlled Git history while trusting maintainer-generated release tarballs without bit-for-bit source equivalence verification
- **WHEN:** When packaging or ingesting upstream open-source C/C++ release tarballs into Linux distributions and build pipelines
- **WHY:** Autotools/M4 scripts and generated configure files inside distribution tarballs often differ substantially from Git HEAD, giving attackers a stealth channel to assemble binary payloads only at tarball-build time while keeping Git diffs clean.
- **PROOF:** Rapid7 Apr 1, 2024 CVE-2024-3094 advisory: in XZ Utils 5.6.0 and 5.6.1, the Git repository held only obfuscated second-stage test-file artifacts while the activating M4 build macro was injected exclusively into the signed release tarballs, hijacking liblzma to interfere with sshd authentication via systemd. ([source](https://www.rapid7.com/blog/post/2024/04/01/etr-backdoored-xz-utils-cve-2024-3094/))

### `SEC-550` — build_release_integrity (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT treat Git source-control audits plus release-tarball SHA-256 verification as proof that distributed builds match reviewed repository code.
- **WHEN:** Downstream packagers build from maintainer-uploaded release tarballs containing generated autotools or packaging scripts absent from Git tags.
- **WHY:** Generated release scripts excluded from version control create an unreviewed gap between Git and distribution archives; SHA-256 verification on the tarball only confirms faithful download of a release artifact that may diverge from audited Git history.
- **PROOF:** wal.sh (2026) documents CVE-2024-3094 in xz-5.6.0.tar.gz (Feb 24, 2024) and 5.6.1 (Mar 9, 2024), where a modified build-to-host.m4 absent from Git injected the backdoor during dpkg/rpm builds, proving asset hashes verify only what was uploaded, not source control. ([source](https://wal.sh/research/dependency-management-history/))

### `SEC-559` — tor_hidden_service_isolation (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER expose a Tor hidden service login, CAPTCHA, or PHP error path without kernel-level egress isolation blocking all non-Tor outbound packets and suppressed server state dumps.
- **WHEN:** Deploying web application widgets, CAPTCHAs, or error-prone dynamic scripts behind an onion service endpoint
- **WHY:** Fuzzing malformed requests against unisolated web widgets or PHP error handlers can coerce the server into leaking its public IPv4 address or initiating clearnet connections, bypassing Tor's three-hop rendezvous anonymity completely.
- **PROOF:** United States v. Ross Ulbricht (Tarbell Declaration, 2013/2014): FBI CY-2 Special Agent Christopher Tarbell fuzzed the Silk Road login/CAPTCHA page, obtained a reply containing a non-Tor public IP address in Reykjavik, Iceland, and imaged the primary Silk Road server there in July 2013. ([source](https://pld.cs.luc.edu/darkweb_draft.pdf))

### `SEC-568` — endpoint_audit_blindspots (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER allow hybrid "thin-on-thick" workstation transitions without equivalent endpoint auditing, or leave bulk scraping tools unalerted for admins.
- **WHEN:** When classified enclaves transition from thick-client desktops to virtual thin clients while SharePoint admins legitimately move large file volumes.
- **WHY:** Reusing surplus thick-client hardware to host virtual thin clients without approval bypasses thick-client audit hooks, while bulk scraping of sequentially numbered intranet pages blends into an admin's normal file-migration baseline.
- **PROOF:** HPSCI Snowden Review (Sept 2016, pp. 10-13, 15, 21): Beginning July 2012, Snowden used wget and DownThemAll! to scrape >1.5M NSANet/JWICS files (plus 374,000 Army DAIIS files) without traffic alerts, exploiting an Aug 2012 "thin-on-thick" Hawaii workstation lacking thick-client auditing even after moving to NTOC. ([source](https://intelligence.house.gov/uploadedfiles/hpsci_snowden_review_declassified.pdf))

### `SEC-572` — build_pipeline_integrity (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT trust clean Git commit histories or valid code-signing certificates when build servers run unmonitored interactive processes
- **WHEN:** Operating persistent, non-ephemeral build hosts that retain broad privilege and unattested process execution between source checkout and binary signing
- **WHY:** Build-time injection alters temporary source files or compiler inputs strictly during compilation and restores originals afterward, defeating repository code review while inheriting trusted cryptographic signatures onto backdoored release binaries.
- **PROOF:** In the 2020 SolarWinds Orion supply chain compromise, the SUNSPOT implant monitored MsBuild.exe compilation processes on internal build servers, swapped source files mid-build without dirtying source repositories, and shipped the trojanized SUNBURST DLL signed with a valid SolarWinds certificate. ([source](https://www.crowdstrike.com/en-us/blog/sunspot-malware-technical-analysis/))

### `SEC-573` — egress_and_supply_chain_detection (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER exempt signed internal plugins or product-telemetry protocols from behavioral egress inspection and delayed-activation checks
- **WHEN:** Whitelisting vendor-signed libraries or outbound telemetry channels from sandbox detonation and long-horizon network anomaly monitoring
- **WHY:** Extended post-deployment dormancy outlasts standard CI/sandbox observation windows, and mimicking legitimate product telemetry over HTTPS/DNS lets compromised signed components blend into baseline enterprise traffic.
- **PROOF:** Mandiant's December 2020 analysis of SolarWinds SUNBURST (CISA AA20-352A, impacting builds from March 2020 onward) documented up to a two-week initial dormancy window, anti-analysis process/timestamp blocklists, and C2 traffic disguised as the Orion Improvement Program protocol inside a signed DLL. ([source](https://cloud.google.com/blog/topics/threat-intelligence/sunburst-additional-technical-details))

### `SEC-062` — os_privilege_portability (`DIAMOND-S3` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** Do not hardcode `uid == 0` as the root user privilege check in C/OpenSSL system code ported to HPE NonStop NSX/NSE.
- **WHEN:** When writing or porting privilege-check or root-ownership logic in C/OpenSSL targeting HPE NonStop NSX and NSE platforms.
- **WHY:** NonStop assigns UID `65535` to the root user instead of the POSIX-standard `0`, so any guard assuming `uid == 0` is root misidentifies privileged execution or fails to recognize root.
- **PROOF:** GitHub issue openssl/openssl#5087 ("Assistance request: setting up for NonStop platform support") documents that the NonStop NSX and NSE OpenSSL port (`Configurations/x-nonstop.conf`) must alter root ID handling because root on NonStop is `65535` rather than `0`. ([source](https://github.com/openssl/openssl/issues/5087))

### `SEC-528` — supply_chain_urls (`DIAMOND-S3` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** NEVER rely on GitHub repository transfer redirects in dependency references or documentation without updating to the canonical OWNER/REPO URL.
- **WHEN:** When referencing, pinning, or curating GitHub repositories whose ownership or organization namespace has changed.
- **WHY:** Once a repository transfers, the former OWNER/REPO namespace can be reclaimed by anyone, breaking the redirect and silently routing links or fetches to unrelated or attacker-controlled content.
- **PROOF:** .github/contributing.zh.md (URL section): explicitly warns that after a GitHub repo transfers to a new owner, relying on redirects fails because anyone can reclaim the old OWNER/REPO namespace and make links point to unrelated content. ([source](https://github.com/kdeldycke/awesome-falsehood/blob/main/.github/contributing.zh.md))

### `SEC-562` — financial_opsec_blockchain (`DIAMOND-S3` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** NEVER co-spend even a dust-sized change UTXO received from a KYC exchange transaction as an input alongside isolated cold-storage cryptocurrency addresses.
- **WHEN:** Consolidating UTXOs, batching transfers, or spending from multi-address wallets after years of cold-storage isolation
- **WHY:** Under the Common-Input-Ownership heuristic, a single transaction consuming both a KYC exchange change UTXO (0.0775 BTC) and an illicit cold address mathematically fuses both clusters to the verified exchange subscriber.
- **PROOF:** United States v. Ross Ulbricht / James Zhong (SDNY 1:14-cr-00068-LGS Doc 394-5 / 22 Cr. 606, 2019–2022): Zhong isolated ~50,000 stolen Silk Road BTC from Sept 2012 until 2019, when he sold 118 BTC on a prime broker from IP 45.20.67.1 and received 0.07750842 BTC change at bc1qeg2...v5h; on Nov 24, 2020, bc1qeg2...v5h co-spent as an input with his 1,000-BTC '10K-IN' address (bc1q95h6...kw8), leading IRS-CI on Nov 9, 2021 to seize 50,491.06 BTC ($3.35B) from a floor safe and popcorn tin. ([source](https://www.justice.gov/usao-sdny/media/1257976/dl))

### `SEC-006` — api_security_graphql (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** Do not expose GraphQL endpoints without query cost/expense limits and protections against query batching attacks.
- **WHEN:** Serving arbitrary client-constructed queries on a public or authenticated GraphQL endpoint.
- **WHY:** GraphQL's flexible query syntax lets attackers submit deeply nested or computationally expensive queries to trigger Denial of Service (DoS) and bundle multiple operations into batched requests to execute brute-force attacks.
- **PROOF:** OWASP GraphQL Cheat Sheet warns that 'Expensive queries will lead to Denial of Service (DoS), so add checks to limit or prevent queries that are too expensive' and identifies 'Batching Attacks, a GraphQL-specific method of brute force attack' under Common Attacks. ([source](https://github.com/OWASP/CheatSheetSeries/blob/master/cheatsheets/GraphQL_Cheat_Sheet.md))

### `SEC-007` — api_security_graphql (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** Do not omit object-level and object-property-level authorization checks across GraphQL resolvers.
- **WHEN:** Resolving GraphQL objects and their individual fields/properties in response to client queries.
- **WHY:** Without granular authorization on both object IDs and exposed object properties, attackers can exploit IDOR (broken object-level authorization) or query restricted attributes (broken object-property-level authorization) for improper or excessive data access.
- **PROOF:** OWASP GraphQL Cheat Sheet highlights 'Abuse of broken authorization: either improper or excessive access, including IDOR' (citing OWASP API Security BOLA and BOPLA) and requires enforcing proper access control checks. ([source](https://github.com/OWASP/CheatSheetSeries/blob/master/cheatsheets/GraphQL_Cheat_Sheet.md))

### `SEC-014` — authentication (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** Do not permit unverified email addresses to serve as login usernames.
- **WHEN:** During user registration when allowing email-based authentication.
- **WHY:** Accepting unverified emails binds an account identity to an unconfirmed address, enabling account takeover or impersonation.
- **PROOF:** OWASP Authentication Cheat Sheet (Usernames section) allows email addresses as usernames only when verified during sign-up. ([source](https://github.com/OWASP/CheatSheetSeries/blob/master/cheatsheets/Authentication_Cheat_Sheet.md))

### `SEC-017` — backdoor_evaluation_methodology (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:ml_eval_repro`)
- **DON'T:** Do not evaluate federated learning backdoor robustness solely by tracking main-task accuracy or testing only simple, low-complexity targeted tasks.
- **WHEN:** Auditing or benchmarking backdoor defenses in non-IID federated learning systems.
- **WHY:** Backdoor attacks intentionally preserve main-task accuracy while attacking targeted tasks, and their success depends heavily on adversary fraction and targeted-task complexity—so main-task monitoring or simple target benchmarks yield false confidence.
- **PROOF:** arXiv:1911.07963v2 ('Can You Really Backdoor Federated Learning?') showed on EMNIST that backdoors maintain high main-task performance while selectively degrading targeted tasks, with attack effectiveness governed by adversary fraction and targeted-task complexity. ([source](http://arxiv.org/abs/1911.07963v2))

### `SEC-019` — bgp_rov_evasion (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:python_math_sim`)
- **DON'T:** Do not rely on victim-side routing-table visibility or partial Route Origin Validation (ROV) deployment alone to detect or prevent BGP prefix hijacks.
- **WHEN:** Monitoring and protecting IP prefixes under partial Internet-wide ROV deployment where defensive visibility depends on malicious announcements reaching the victim AS.
- **WHY:** Partial ROV filtering can block malicious routes along paths toward the victim AS—preventing victim-side routing tables from observing or alerting on the hijack—while leaving unfiltered propagation paths intact to divert traffic from other networks.
- **PROOF:** "Understanding the Stealthy BGP Hijacking Risk in the ROV Era" (arXiv:2606.23071v1) models 8.3 billion routes with SHAMAN under real-world ROV deployment (validated at up to 95.9% incident-level accuracy), demonstrating stealthy hijacks succeed with 14.1% overall probability and up to 99.5% targeted success without ever reaching the victim. ([source](http://arxiv.org/abs/2606.23071v1))

### `SEC-022` — critical_infrastructure_hardening (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:z3_smt`)
- **DON'T:** Do not use Deterministic Load-Based (DLB) station hardening in place of a minimax defense when protecting a power grid against an adaptive adversary.
- **WHEN:** When allocating limited cyber or physical hardening budgets across substations and generation sources against an attacker capable of computing a best-response targeting strategy.
- **WHY:** Real-world power grids contain low-load yet high-payoff nodes that DLB leaves unhardened because it prioritizes high-load stations; an adaptive attacker playing a best response to DLB exploits those unprotected low-load/high-payoff nodes to disconnect far more consumers.
- **PROOF:** arXiv:1401.1086v1 ('Power Grid Defense Against Malicious Cascading Failure') evaluated the cascading-failure game on a real-world power grid network and proved empirically that while DLB matches minimax payoff against a minimax attack, DLB performs significantly worse than minimax defense against the attacker's best response to DLB due to low-load yet high-payoff nodes. ([source](http://arxiv.org/abs/1401.1086v1))

### `SEC-033` — database_authentication (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** DO NOT enable trust authentication on local UNIX domain socket connections in pg_hba.conf on production PostgreSQL hosts.
- **WHEN:** When configuring local authentication rules in pg_hba.conf on any production server where untrusted OS users, services, or compromised processes share access to the PostgreSQL instance.
- **WHY:** Because trust authentication performs zero identity verification and trusts the client's claimed role name, any user or process with local instance access can connect via the UNIX socket and impersonate any PostgreSQL role, including the postgres superuser; peer authentication on UNIX systems should be used instead where appropriate.
- **PROOF:** PostgreSQL wiki "Don't Do This" warns against allowing trust authentication on local UNIX socket connections in production because anyone with access to the instance running PostgreSQL can log in as any user. ([source](https://wiki.postgresql.org/wiki/Don%27t_Do_This))

### `SEC-038` — federated_poisoning_detection (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:ml_eval_repro`)
- **DON'T:** Do not omit anonymization and formal client-drift detection in federated learning workflows on sensitive tabular data under the assumption that data decentralization alone guarantees privacy and integrity.
- **WHEN:** Training federated learning models on decentralized sensitive tabular data (e.g., medical records) subject to privacy legislation and potential poisoning attacks.
- **WHY:** Preventing raw data centralization does not stop poisoning or re-identification; without anonymization, differential privacy, and formal client-drift detection, poisoned updates corrupt model integrity and sensitive records remain vulnerable to privacy leakage.
- **PROOF:** arXiv:2605.02372v1 ('Privacy Preserving Machine Learning Workflow: from Anonymization to Personalized Differential Privacy Budgets in Federated Learning') introduces a formal definition and detection method for client drift alongside anonymization and differential privacy to mitigate poisoning and privacy risks on medical records. ([source](http://arxiv.org/abs/2605.02372v1))

### `SEC-039` — fhe_cryptanalysis (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:crypto_poc_script`)
- **DON'T:** Do NOT deploy the [DGHV10] Fully Homomorphic Encryption over the integers scheme under unhardened parameter settings without defending against lattice reduction.
- **WHEN:** Integer-based Fully Homomorphic Encryption ([DGHV10]) instantiated with vulnerable parameter choices.
- **WHY:** Lattice reduction algorithms heuristically exploit the algebraic structure of integer FHE ciphertexts under weak parameter regimes to recover secret information and compromise scheme security.
- **PROOF:** "Attack on Fully Homomorphic Encryption over the Integers" demonstrates a heuristic attack using lattice reduction algorithms proving that [DGHV10] FHE is insecure for specific parameter settings, and provides an improved scheme to resist the attack. ([source](http://arxiv.org/abs/1202.3321v1))

### `SEC-047` — gradient_compression_privacy (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:ml_eval_repro`)
- **DON'T:** Do not rely on gradient compression in communication-efficient FL protocols or unverified FL hyperparameters as a privacy barrier without evaluating leakage across compression ratios.
- **WHEN:** Using communication-efficient federated learning protocols with gradient compression under different FL hyperparameter settings.
- **WHY:** Attack effectiveness and attack cost shift non-trivially across FL hyperparameters and gradient compression ratios, so naive gradient compression does not guarantee immunity against training data reconstruction.
- **PROOF:** arXiv:2004.10397v2 ('A Framework for Evaluating Gradient Leakage Attacks in Federated Learning') systematically evaluates client privacy leakage attacks across varying FL hyperparameter configurations, attack algorithm settings, and gradient compression ratios in communication-efficient FL protocols. ([source](http://arxiv.org/abs/2004.10397v2))

### `SEC-048` — gradient_obfuscation_decoy_synthesis (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:ml_eval_repro`)
- **DON'T:** Do not synthesize gradient-obfuscation decoy samples that either fail to mimic sensitive samples in gradient space or remain visually similar to the actual sensitive samples.
- **WHEN:** Defending federated learning against model inversion by mixing synthesized concealed samples into batches to obfuscate sensitive sample gradients.
- **WHY:** Decoy samples that do not match sensitive data at the gradient level fail to entangle and mask the sensitive gradients against inversion, while decoy samples that stay visually similar to the sensitive data leak private visual content even when the attack recovers the decoy.
- **PROOF:** arXiv:2209.05724v2 ('Concealing Sensitive Samples against Gradient Leakage in Federated Learning') requires synthesized concealed samples to mimic sensitive data at the gradient level while maintaining visual dissimilarity from the actual sensitive data to protect privacy without degrading FL performance. ([source](http://arxiv.org/abs/2209.05724v2))

### `SEC-055` — kaslr_microarchitectural_bypass (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** Do NOT assume Kernel Address Space Layout Randomization (KASLR) on Intel Ice Lake and Comet Lake CPUs is immune to microarchitectural timing breaks.
- **WHEN:** Relying on KASLR as an address-space confidentiality barrier against local unprivileged timing probes on Intel Ice Lake or Comet Lake processors.
- **WHY:** Non-temporal load instructions interact with microarchitectural state in a way that creates detectable timing conflicts (FlushConflict), allowing unprivileged code to derandomize kernel memory layout despite newer Intel hardware mitigations.
- **PROOF:** In 'Osiris: Automated Discovery of Microarchitectural Side Channels' (arXiv:2106.03470v1), the authors demonstrate FlushConflict, a microarchitectural KASLR break exploiting non-temporal loads that succeeds even on Intel Ice Lake and Comet Lake microarchitectures. ([source](http://arxiv.org/abs/2106.03470v1))

### `SEC-058` — mass_assignment_autobinding (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** Do not automatically bind raw HTTP request parameters directly onto internal application objects or nested objects without restricting writable attributes.
- **WHEN:** Using framework autobinding, mass assignment, or object injection (e.g., Spring MVC, ASP.NET MVC, Ruby on Rails, NodeJS, PHP) to map HTTP parameters onto model classes.
- **WHY:** Attackers do not need source-code access to guess or discover privileged field names (such as `isAdmin`, role, or account owner) and supply them in the HTTP request, causing constructor or setter autobinding to initialize or overwrite unauthorized fields on the target or nested objects.
- **PROOF:** OWASP Mass Assignment Cheat Sheet (CWE-915) demonstrates `POST /addUser?...&isAdmin=true` overwriting `User.isAdmin` via Spring MVC autobinding and warns that an empty constructor is not required because frameworks like Spring support both constructor and setter binding, including nested objects. ([source](https://github.com/OWASP/CheatSheetSeries/blob/master/cheatsheets/Mass_Assignment_Cheat_Sheet.md))

### `SEC-061` — os_memory_opsec (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** DO NOT assume plaintext passwords stored in process RAM are safe on single-user OSes without page zeroing or against privileged processes on multi-user OSes.
- **WHEN:** When holding plaintext credentials in memory variables across process lifetimes or on multi-process hosts.
- **WHY:** Legacy single-user OSes (Windows 95/98/Millennium) did not zero-fill freed 4–8 kB RAM pages before reallocating them to other processes, directly leaking prior memory contents; even on modern Unix/NT kernels that enforce page isolation and zeroing, processes with elevated privileges possess kernel doorways to read another process's memory.
- **PROOF:** "Are passwords stored in memory safe?" explains that Windows 95/98/Millennium leaked data across processes by failing to blank freed pages, and that applications with sufficient privilege can bypass kernel page isolation. ([source](https://security.stackexchange.com/a/29023))

### `SEC-063` — padding_oracle (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:crypto_poc_script`)
- **DON'T:** DO NOT return distinguishable error messages or timing behaviors indicating whether CBC-decrypted plaintext padding is valid versus invalid.
- **WHEN:** Decrypting unauthenticated CBC ciphertexts in web applications or APIs that validate padding before returning responses.
- **WHY:** Malleability of c_{i-1} XORed with the intermediate block dec(c_i) lets an attacker probe byte values and deduce intermediate decryption states from single-bit padding validity feedback.
- **PROOF:** In CBC decryption (m_i = dec(c_i) XOR c_{i-1}), a padding oracle distinguishing invalid padding from other failures allows attackers to modify c_{i-1} and recover plaintext bytes without the key. ([source](https://crypto.stackexchange.com/a/3772))

### `SEC-065` — parser_dos_prevention (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** Do not run schema validation only after buffering and parsing unbounded request payloads without enforcing pre-parse size, nesting depth, and number limits.
- **WHEN:** Deserializing structured HTTP inputs such as JSON payloads, nested objects, or arrays.
- **WHY:** Post-parse schema checks run too late: an attacker can exhaust server memory or CPU during buffering and recursive parsing before the schema validator ever inspects the parsed structure.
- **PROOF:** OWASP Input Validation Cheat Sheet ('Parse Safely, Then Validate') mandates request size limits before buffering/parsing and parser limits per RFC 8259 Section 9 (size, depth, numbers), noting: 'A schema check after parsing cannot protect a parser that has already exhausted resources.' ([source](https://github.com/OWASP/CheatSheetSeries/blob/master/cheatsheets/Input_Validation_Cheat_Sheet.md))

### `SEC-071` — password_hashing (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** DO NOT deploy Argon2d for password hashing or password-based key derivation in environments exposed to timing side channels.
- **WHEN:** Hashing user passwords or deriving keys on shared or observable hosts (as opposed to isolated proof-of-work systems).
- **WHY:** Data-dependent memory indexing creates secret-correlated cache and timing variations that leak password-derived state to co-resident or timing observers.
- **PROOF:** Argon2d uses data-dependent memory accesses that expose it to side-channel timing attacks, unlike Argon2i and Argon2id's initial data-independent pass. ([source](https://crypto.stackexchange.com/a/49969))

### `SEC-076` — password_hashing (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:crypto_poc_script`)
- **DON'T:** Do not deploy legacy bcrypt password hashing with a work factor below 10 or pass passwords exceeding 72 bytes to bcrypt without accounting for the 72-byte limit.
- **WHEN:** Operating legacy authentication systems that rely on bcrypt instead of Argon2id or scrypt.
- **WHY:** A work factor under 10 lowers the computational cost of offline guessing attacks, and bcrypt enforces a 72-byte password limit beyond which additional password bytes are not incorporated.
- **PROOF:** OWASP Password Storage Cheat Sheet specifies that legacy systems using bcrypt must 'use a work factor of 10 or more and with a password limit of 72 bytes.' ([source](https://github.com/OWASP/CheatSheetSeries/blob/master/cheatsheets/Password_Storage_Cheat_Sheet.md))

### `SEC-079` — post_quantum_cryptography (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:crypto_poc_script`)
- **DON'T:** Do NOT deploy or build IND-CPA-secure cryptosystems, CCA2 constructions, or MPC protocols atop abelian group homomorphic encryption expecting post-quantum security.
- **WHEN:** Cryptographic protocols (e.g., CCA2-secure encryption or secure multiparty computation) relying on abelian group homomorphic encryption with IND-CPA security in the presence of quantum adversaries.
- **WHY:** Quantum adversaries break abelian group homomorphic encryption generally—beyond specific number-theoretic Shor targets—by sampling generating sets of finite subgroups efficiently enough to defeat IND-CPA security.
- **PROOF:** "General Impossibility of Group Homomorphic Encryption in the Quantum World" (arXiv:1401.2417v2) proves the general impossibility of abelian group homomorphic encryption under the minimal IND-CPA security notion against quantum adversaries. ([source](http://arxiv.org/abs/1401.2417v2))

### `SEC-081` — protocol_design (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:crypto_poc_script`)
- **DON'T:** DO NOT send more than 2^32 packets with a 32-bit counter nonce under a single AES-GCM key without rekeying.
- **WHEN:** Designing long-lived UDP or packet protocols using compact 32-bit sequence counters as AES-GCM IVs.
- **WHY:** Once packet counts exceed 2^32, counter wraparound repeats prior nonces under the active key, breaking both confidentiality and GHASH integrity.
- **PROOF:** Long-lived UDP file transfers or keepalives exceeding 2^32 packets wrap a 32-bit counter and cause catastrophic nonce reuse unless padded to 64/96 bits or periodically rekeyed per epoch (e.g., via HMAC-SHA256_k(i)). ([source](https://crypto.stackexchange.com/a/68525))

### `SEC-087` — rsa_key_generation (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:crypto_poc_script`)
- **DON'T:** DO NOT use deterministic AKS primality testing instead of sieving plus randomized Fermat and Miller-Rabin tests for RSA prime generation.
- **WHEN:** Generating large RSA primes p and q in software or on constrained smart-card coprocessors.
- **WHY:** Deterministic primality incurs high latency for negligible mathematical gain because hardware fault rates dominate false-prime probabilities below 2^-100.
- **PROOF:** AKS is significantly slower than Fermat + Miller-Rabin tuned to a 2^-100 error rate, which is already far below the probability of a hardware calculation error. ([source](https://crypto.stackexchange.com/a/79))

### `SEC-089` — rsa_parameters (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:crypto_poc_script`)
- **DON'T:** DO NOT choose a small RSA public exponent such as e=3 (or non-standard e != 65537) when padding may be imperfect or non-standard.
- **WHEN:** Selecting RSA public exponent values in protocols, certificates, or legacy systems where padding hygiene is uncertain.
- **WHY:** Small e lowers the algebraic degree of encryption/verification and weakens resistance to padding-flaw exploits while breaking compatibility with hardware and standards expecting 65537.
- **PROOF:** Low exponents like e=3 amplify attacks against weak or naive padding (e.g., unpadded plaintext^e mod n), whereas e=65537=2^16+1 is prime, standard, and mitigates small-exponent weaknesses. ([source](https://crypto.stackexchange.com/a/3113))

### `SEC-091` — sandboxing_and_isolation (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** Do NOT deploy an unverified Software Fault Isolation (SFI) machine-code verifier as a sandbox boundary for untrusted native code.
- **WHEN:** When isolating untrusted machine-language software using an SFI verifier such as Lightweight Fault Isolation (LFI).
- **WHY:** The SFI verifier is the sole enforcement check ensuring accepted machine code stays in the safe instruction subset; a single soundness bug in the verifier permits untrusted code to read or write memory outside the dedicated sandbox region.
- **PROOF:** "Automated Formal Verification of a Software Fault Isolation System" notes that soundness bugs in an SFI verifier completely break the SFI security model and let sandboxed code read protected memory, motivating automated formal verification of the Lightweight Fault Isolation (LFI) verifier to prove accepted programs never read or write outside the designated sandbox region. ([source](http://arxiv.org/abs/2508.15898v1))

### `SEC-095` — side_channel_compression (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:crypto_poc_script`)
- **DON'T:** DO NOT compress secret data (such as HTTP cookies) together with attacker-influenced input before encrypting over a network.
- **WHEN:** Serving encrypted HTTP/TLS responses or requests containing both sensitive tokens/cookies and user-supplied or attacker-reflected strings.
- **WHY:** Lossless compression shrinks payloads more when attacker-controlled input matches secret substrings, leaking secret contents through encrypted packet length alone.
- **PROOF:** CRIME and BREACH exploit compression ratios as a side channel when secrets are compressed alongside browser-triggered requests observable by a network eavesdropper. ([source](https://crypto.stackexchange.com/a/75372))

### `SEC-104` — ssrf (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** Do not pass unvalidated URLs or user-influenced markup to server-side rendering engines or webhooks.
- **WHEN:** When rendering user-influenced HTML to PDF/images/video or invoking user-configured webhook callbacks.
- **WHY:** Server-side rendering engines and HTTP clients automatically resolve embedded URLs from inside the trusted internal network.
- **PROOF:** OWASP Server-Side Request Forgery Prevention Cheat Sheet identifies avatar URLs, HTML-to-PDF/media conversion, and custom webhooks as primary SSRF enablers. ([source](https://github.com/OWASP/CheatSheetSeries/blob/master/cheatsheets/Server_Side_Request_Forgery_Prevention_Cheat_Sheet.md))

### `SEC-108` — tls_protocol_downgrade (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:proverif_tamarin`)
- **DON'T:** Do not leave TLS version/cipher negotiation or application-layer TLS activation (such as SMTP STARTTLS) unprotected against in-band manipulation.
- **WHEN:** Deploying TLS or application-layer protocols (e.g., SMTP) that dynamically negotiate TLS usage, protocol versions, or cryptographic algorithms over an untrusted network.
- **WHY:** Attackers exploit vulnerabilities in the negotiation handshake to downgrade the session to weaker protocol versions or cryptographic algorithms, or strip TLS altogether when TLS activation itself is negotiated over an insecure application channel.
- **PROOF:** "What's in a Downgrade? A Taxonomy of Downgrade Attacks in the TLS Protocol and Application Protocols Using TLS" (arXiv:1809.05681v2) classifies 15 notable published downgrade attacks targeting TLS version/cryptographic algorithm negotiation and application-layer protocols like SMTP that negotiate TLS on top of an insecure channel. ([source](http://arxiv.org/abs/1809.05681v2))

### `SEC-113` — trusted_execution_side_channels (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** Do NOT treat hardware security modules (HSMs) or trusted execution environments (TEEs) as side-channel-free or trust-free privacy guarantees for outsourced SQL databases.
- **WHEN:** Outsourced encrypted SQL database architectures (such as TrustedDB) that delegate query processing over sensitive records to an HSM or TEE on an untrusted host.
- **WHY:** Because query execution occurs in plaintext inside the hardware enclave/module rather than purely under encryption, the database inherits the hardware vendor trust assumptions and remains exposed to physical and microarchitectural side-channel leakage.
- **PROOF:** "FHE-SQL: Fully Homomorphic Encrypted SQL Database" explicitly distinguishes end-to-end FHE execution from trusted-hardware databases such as TrustedDB, noting that TrustedDB depends on an HSM and therefore inherits its trust assumptions and side-channel vulnerabilities. ([source](http://arxiv.org/abs/2510.15413v1))

### `SEC-118` — vfl_cross_org_gradient_exchange (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:ml_eval_repro`)
- **DON'T:** Do not deploy standard Vertical Federated Learning pipelines across organizations with raw inter-participant gradient exchange and no explicit cryptographic privacy layer.
- **WHEN:** Sharing gradients across separate organizations in Vertical Federated Learning where individual records are partitioned across parties.
- **WHY:** Standard VFL protocols exchange raw gradients between organizations without privacy safeguards, directly exposing sensitive partitioned record attributes to privacy leakage across participants.
- **PROOF:** arXiv:2305.11236v1 ('Efficient Vertical Federated Learning with Secure Aggregation') highlights that existing VFL solutions for cross-organization problems (like financial fraud and disease detection) exchange gradients while rarely considering privacy/security, exposing participants to privacy leakage unless secured via Secure Aggregation. ([source](http://arxiv.org/abs/2305.11236v1))

### `SEC-119` — vulnerability_discovery (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** Do NOT rely solely on blackbox seed-mutating fuzzing to uncover vulnerabilities behind deep, tightly constrained branch predicates.
- **WHEN:** When generating test cases or hunting vulnerabilities in large programs whose functions are guarded by specific conditional input checks.
- **WHY:** Blackbox seed mutation struggles to stumble upon diverse, exact values needed to satisfy complex branch predicates, leaving deep functions and their vulnerabilities unreached without directed symbolic execution.
- **PROOF:** Across nine large open-source programs in "Improving Function Coverage with Munch: A Hybrid Fuzzing and Directed Symbolic Execution Approach", blackbox fuzzing alone achieved lower in-depth function coverage than hybridizing fuzzing with directed symbolic execution. ([source](http://arxiv.org/abs/1711.09362v2))

### `SEC-124` — xss (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** Do not rely solely on framework URL blocking instead of application-specific URL validation.
- **WHEN:** When rendering user-supplied URLs in links or media attributes within modern frameworks.
- **WHY:** Framework defaults do not cover all dangerous schemes or application-specific URI contexts, leaving injection gaps.
- **PROOF:** OWASP Cross Site Scripting Prevention Cheat Sheet notes React 19 blocking javascript: URLs in src/href does not replace application-specific URL validation. ([source](https://github.com/OWASP/CheatSheetSeries/blob/master/cheatsheets/Cross_Site_Scripting_Prevention_Cheat_Sheet.md))

### `SEC-139` — homoglyph_identifier_spoofing (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** DO NOT display unnormalized usernames or URLs containing homoglyphs or rely on ASCII-only denylists for delimiter characters.
- **WHEN:** Rendering user-controlled domains, URLs, or account names in UIs/logs or filtering path/query delimiters in URLs.
- **WHY:** Visually indistinguishable glyphs deceive users into trusting lookalike domains, obscure attacker identities in audit logs, and bypass ASCII delimiter denylists.
- **PROOF:** CWE-1007; CVE-2013-7236 (web forum username impersonation), CVE-2012-0584 (browser URL character restriction), CVE-2009-0652 (missing homoglyphs for "/" and "?") ([source](https://cwe.mitre.org/data/definitions/1007.html))

### `SEC-142` — incomplete_security_comparison (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** NEVER implement access-control or URL-scheme filters using partial string prefixes or incomplete protocol denylists.
- **WHEN:** Validating file paths against restricted directories or filtering remote-inclusion URLs by scheme or prefix.
- **WHY:** Omitting sibling comparison factors lets unlisted protocols or lookalike directory prefixes satisfy the partial check and bypass authorization boundaries.
- **PROOF:** CWE-1023; CVE-2005-2782 (PHP RFI filtering http/https but omitting ftp), CVE-2014-6394 (partial string comparison with public directory) ([source](https://cwe.mitre.org/data/definitions/1023.html))

### `SEC-143` — compiler_speculative_optimization_elision (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** NEVER rely on undefined-behavior-dependent integer overflow checks or unguarded branches across optimizing compilers and speculative CPUs.
- **WHEN:** Writing security bounds/overflow checks in C/C++ or guarding secret memory reads behind conditional access checks on speculative processors.
- **WHY:** Optimizing compilers lawfully elide checks predicated on signed overflow UB, while speculative CPU execution bypasses branch-predicted guards to leak secrets via cache state.
- **PROOF:** CWE-1038; CVE-2017-5715 (Spectre speculative execution cache side-channel), CVE-2008-1685 (C compiler removing signed integer overflow checks) ([source](https://cwe.mitre.org/data/definitions/1038.html))

### `SEC-144` — ml_adversarial_auth_bypass (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:ml_eval_repro`)
- **DON'T:** NEVER use unhardened machine-learning classifiers as sole security gates without adversarial input detection or fallback verification.
- **WHEN:** Deploying ML recognition models for biometric authentication, content moderation, or automated security-decision pipelines.
- **WHY:** Small adversarial input perturbations flip model classifications to grant unauthorized access, while classification outputs can also leak training data properties.
- **PROOF:** CWE-1039; CVE-2025-26644 (biometric authentication bypassed via adversarial input perturbations) ([source](https://cwe.mitre.org/data/definitions/1039.html))

### `SEC-146` — abi_type_size_mismatch (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** DO NOT share binary interfaces or compile-time struct layouts across units with inconsistent machine-dependent type sizes such as off_t.
- **WHEN:** Building cross-platform C/C++ runtimes or linking translation units with differing feature macros or architecture word sizes.
- **WHY:** Inconsistent sizes for machine-dependent types like off_t desynchronize struct offsets across compiled objects, causing out-of-bounds memory reads/writes and crashes.
- **PROOF:** CWE-1102; CVE-2025-47153 (JavaScript runtime build mismatch on off_t sizes causing out-of-bounds access and segfault) ([source](https://cwe.mitre.org/data/definitions/1102.html))

### `SEC-147` — multi_purpose_variable_aliasing (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** DO NOT reuse the same variable for distinct state-tracking or control-flow roles within a security-sensitive function.
- **WHEN:** Managing object lifetimes, return statuses, or authorization decisions inside complex low-level or protocol-handling functions.
- **WHY:** Overloading one variable across unrelated tasks couples their lifecycles and hides state transitions, causing stale values to trigger wrong access decisions or expired pointer dereferences.
- **PROOF:** CWE-1109; CVE-2023-26463 (IPSec VPN multi-purpose variable reuse leading to CWE-284 access control failure and CWE-825 expired pointer dereference) ([source](https://cwe.mitre.org/data/definitions/1109.html))

### `SEC-149` — http_crlf_header_splitting (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** NEVER pass unneutralized CR/LF sequences into HTTP headers or match Transfer-Encoding via naive substring checks.
- **WHEN:** Constructing outgoing HTTP header names, header values, status reasons, or URIs from external input or proxying framing headers.
- **WHY:** Raw CR/LF bytes terminate the header section prematurely and inject attacker-controlled headers, bodies, or second messages, enabling request/response splitting and cache poisoning.
- **PROOF:** CWE-113; CVE-2020-15811 (proxy substring check on Transfer-Encoding enabling request splitting and cache poisoning), CVE-2021-41084, CVE-2018-12116 ([source](https://cwe.mitre.org/data/definitions/113.html))

### `SEC-152` — graphql_lexer_token_limit (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** NEVER defer maximum token count enforcement until after lexical analysis in a query parser.
- **WHEN:** When parsing untrusted client queries in GraphQL or structured-query servers before execution.
- **WHY:** Allowing the lexer to tokenize an unbounded input stream before enforcing limits lets attackers trigger worst-case CPU consumption and denial of service.
- **PROOF:** CWE-1176 / CVE-2022-37734: Java-based GraphQL server lexer fails to enforce maximum token count early enough, enabling excessive CPU consumption. ([source](https://cwe.mitre.org/data/definitions/1176.html))

### `SEC-153` — soc_bmc_ahb_bridge_isolation (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** NEVER expose unauthenticated SoC bus bridges between untrusted host domains and BMC physical memory.
- **WHEN:** When designing System-on-a-Chip interconnects linking host processors or network interfaces to a Baseboard Management Controller.
- **WHY:** Shared AHB bridges lacking access isolation permit untrusted host agents to read or modify the BMC's physical address space and bypass protection boundaries.
- **PROOF:** CWE-1189 / CVE-2019-6260: BMC exposes unauthenticated AHB bridges allowing arbitrary physical address space read/write from the host; CVE-2020-8698. ([source](https://cwe.mitre.org/data/definitions/1189.html))

### `SEC-154` — multi_object_session_auth_granularity (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** NEVER validate session authorization on only a single resource when a request or workflow spans multiple resources.
- **WHEN:** When implementing access control checks across multi-form applications or multi-object OS resource sets.
- **WHY:** Coarse authorization that verifies only one object's state leaves sibling objects or files with overly permissive access, enabling authentication bypass or unauthorized reads.
- **PROOF:** CWE-1220 / CVE-2022-24985 (form hosting site checks session auth for one form only) and CVE-2021-36934 (overly permissive OS ACLs on password-related system files). ([source](https://cwe.mitre.org/data/definitions/1220.html))

### `SEC-155` — csv_export_formula_neutralization (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** NEVER export unescaped user-supplied text fields directly into CSV cells consumed by spreadsheet software.
- **WHEN:** When persisting form submissions, contact details, or user names into downloadable CSV reports.
- **WHY:** Spreadsheet applications interpret unneutralized leading formula syntax as executable commands, leading to application data exfiltration or unauthorized command execution.
- **PROOF:** CWE-1236 / CVE-2019-12134 (contact form CSV injection), CVE-2019-4521 (cloud management command execution via CSV), and CVE-2019-17661 (CMS name field CSV injection). ([source](https://cwe.mitre.org/data/definitions/1236.html))

### `SEC-156` — boot_lifecycle_jtag_lockdown (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** NEVER rely on post-ROM firmware initialization to disable physical debug interfaces such as JTAG.
- **WHEN:** During early SoC power-on and pre-ROM boot stages before secure-boot verification completes.
- **WHY:** If JTAG remains accessible prior to ROM execution, an attacker with debug access can inspect or alter internal state and modify the boot flow to bypass secure boot.
- **PROOF:** CWE-1244 / CVE-2019-18827: JTAG is disabled only after ROM code execution, leaving a pre-ROM window that permits full system access and secure-boot bypass. ([source](https://cwe.mitre.org/data/definitions/1244.html))

### `SEC-163` — unvalidated_digest_path_traversal (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** NEVER interpolate untrusted cryptographic digest or identifier strings into filesystem paths without strict format-type verification.
- **WHEN:** When ingesting artifact digests or record IDs from untrusted registries, external APIs, or client parameters.
- **WHY:** Failing to enforce the expected digest or numeric type allows path-traversal segments or query syntax to be interpreted by the underlying filesystem or database.
- **PROOF:** CWE-1287 / CVE-2024-37032 (Probllama: LLM management tool fails to validate digest format from untrusted registry, enabling relative path traversal) and CVE-2008-2223. ([source](https://cwe.mitre.org/data/definitions/1287.html))

### `SEC-165` — equivalence_canonicalization_bypass (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** NEVER perform case-sensitive or uncanonicalized security comparisons on identifiers interpreted permissively downstream.
- **WHEN:** When validating HTTP Host headers, redirect URLs, HTML tags, or file extensions before downstream routing or browser rendering.
- **WHY:** Downstream parsers normalize case or encoded whitespace, so naive pre-normalization checks can be bypassed to defeat host authorization, upload filters, or redirect guards.
- **PROOF:** CWE-1289 / CVE-2021-39155 (case-sensitive HTTP Host header auth bypass), CVE-2020-11053 (HTML-encoded whitespace open redirect), and CVE-2005-0269 (lowercase-only extension check). ([source](https://cwe.mitre.org/data/definitions/1289.html))

### `SEC-167` — debug_log_memory_address_leak (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** NEVER emit raw memory pointers, transaction addresses, or internal cryptographic state in accessible debug messages.
- **WHEN:** When logging diagnostics in kernels, processors, DRM modules, or TLS SDKs reachable by untrusted users.
- **WHY:** Exposing memory addresses in debug output defeats address space layout randomization (ASLR) and leaks sensitive system layout to local or unprivileged attackers.
- **PROOF:** CWE-1295 / CVE-2021-25476 (mobile DRM leaks pointer info simplifying ASLR bypass), CVE-2020-24491 (processor debug message leaks memory transaction addresses), and CVE-2022-34364. ([source](https://cwe.mitre.org/data/definitions/1295.html))

### `SEC-177` — float_precision_bounds_math (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** NEVER derive integer buffer sizes, loop limits, or memory offsets from floating-point rounding or low-precision real arithmetic.
- **WHEN:** Calculating tensor allocations, image dimensions, or browser layout bounds using float floor/ceil operations.
- **WHY:** Fractional precision loss and rounding errors cause undersized heap allocations, infinite loops, or out-of-bounds memory access.
- **PROOF:** CWE-1339; CVE-2021-29529 (ML heap overflow via ceiling/floor), CVE-2018-16069 (browser OOB read), CVE-2017-7619 (infinite loop) ([source](https://cwe.mitre.org/data/definitions/1339.html))

### `SEC-179` — downstream_control_marker_filtering (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** NEVER forward unneutralized control characters, MIME headers, or terminal escape sequences into downstream parsers or logs.
- **WHEN:** Passing external strings to mail handlers, terminal-viewed log files, or command pipelines.
- **WHY:** Downstream consumers interpret embedded syntactic markers as directives, enabling file reads or unintended command execution.
- **PROOF:** CWE-138; CVE-2003-0020 (terminal escapes in logs), CVE-2001-0677 (MIME header arbitrary file read), CVE-2000-0703 ([source](https://cwe.mitre.org/data/definitions/138.html))

### `SEC-180` — websocket_origin_validation (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** NEVER accept WebSocket handshakes without exact-match validation of the Origin header against an allowlist.
- **WHEN:** Exposing browser-reachable WebSocket endpoints on web consoles, developer tools, or localhost daemons.
- **WHY:** Browsers attach session credentials across origins, so missing or substring Origin checks allow Cross-Site WebSocket Hijacking.
- **PROOF:** CWE-1385; CVE-2020-25095 (SIEM CSWH), CVE-2018-6651 (substring Origin bypass), CVE-2018-14730 (localhost ws:// code theft) ([source](https://cwe.mitre.org/data/definitions/1385.html))

### `SEC-181` — windows_junction_mount_traversal (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** NEVER perform privileged Windows file operations in user-writable or temp paths without blocking junctions, mount points, and hard links.
- **WHEN:** Running SYSTEM or admin services, installers, or AV cleanup routines on non-admin-owned directories.
- **WHY:** Attackers swap directories for NTFS junctions or hard links during races, redirecting privileged reads, overwrites, or deletes.
- **PROOF:** CWE-1386; CVE-2021-26426 (SYSTEM file delete via junction), CVE-2020-0863 (mount point file read), CVE-2019-1161 (AV race) ([source](https://cwe.mitre.org/data/definitions/1386.html))

### `SEC-184` — parameter_delimiter_injection (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** NEVER forward upstream user fields to downstream parameter parsers without neutralizing field separators.
- **WHEN:** Passing structured or delimited parameters across component boundaries where downstream parses separators.
- **WHY:** Unneutralized separator characters in an upstream value split into extra downstream parameters, letting callers inject privileged flags or admin attributes.
- **PROOF:** CWE-141 CVE-2003-0307 (inserting field separator into input specifies admin privileges) ([source](https://cwe.mitre.org/data/definitions/141.html))

### `SEC-185` — value_delimiter_unquoted_whitespace (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** NEVER emit unquoted multi-word values into whitespace-delimited downstream parser inputs.
- **WHEN:** Serializing multi-token strings for downstream parsers that split values on spaces.
- **WHY:** Internal spaces without quoting or explicit value delimiters cause the downstream parser to misread one value as multiple distinct tokens, corrupting state.
- **PROOF:** CWE-142 CVE-2000-0293 (multiple internal spaces with insufficient quoting lacks proper value delimiter) ([source](https://cwe.mitre.org/data/definitions/142.html))

### `SEC-186` — flatfile_record_delimiter_injection (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** NEVER write inputs containing unescaped carriage returns, newlines, or pipe separators into flat-file stores.
- **WHEN:** Appending user-controlled fields such as email subjects or form values to line- or pipe-delimited data files.
- **WHY:** Injected record and field delimiters terminate the current entry and forge whole new lines with elevated privilege columns in the backing data file.
- **PROOF:** CWE-143 CVE-2004-1982 (CR in subject adds records to data file); CVE-2001-0527 (CR and '|' add user/privileges) ([source](https://cwe.mitre.org/data/definitions/143.html))

### `SEC-191` — genai_output_unsanitized_sink (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** NEVER render or execute generative AI outputs directly in client sinks just because user prompts passed input validation.
- **WHEN:** Passing LLM or generative model responses into HTML UIs, DOM renderers, or command interpreters.
- **WHY:** Model outputs are non-deterministic and cannot be constrained by input filtering alone; unsanitized output rendered in a browser triggers XSS (CWE-79).
- **PROOF:** CWE-1426 CVE-2024-3402 (ChatGPT API GUI validates input but fails to sanitize model output, causing CWE-79 XSS) ([source](https://cwe.mitre.org/data/definitions/1426.html))

### `SEC-195` — client_only_logout_unrevoked (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** NEVER implement user logout by deleting client-side cookies or tokens without revoking the session server-side.
- **WHEN:** Handling logout requests in client-server web applications or SPAs backed by server session stores or tokens.
- **WHY:** Clearing browser state alone (CWE-602) leaves the server-side session valid, letting any previously captured token continue impersonating the user.
- **PROOF:** CWE-1465 CVE-2026-105690 (auth-token cleared in browser via CWE-602 without server revocation); CVE-2019-12421 (client-side-only logout) ([source](https://cwe.mitre.org/data/definitions/1465.html))

### `SEC-196` — credential_change_session_persistence (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** NEVER allow pre-existing authenticated sessions to survive a user password or credential change.
- **WHEN:** Processing password resets, password updates, or username changes on accounts with active sessions.
- **WHY:** An attacker who already authenticated with the compromised old password retains an active session after rotation, defeating the credential change.
- **PROOF:** CWE-1466 CVE-2022-21652 and CVE-2025-24859 (authenticated sessions not invalidated on password change) ([source](https://cwe.mitre.org/data/definitions/1466.html))

### `SEC-197` — smtp_input_terminator_neutralization (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** NEVER forward unescaped message bodies to line-oriented protocols without quoting embedded end-of-input terminators.
- **WHEN:** When relaying or storing multi-line text payloads processed by downstream line-delimited parsers.
- **WHY:** Downstream parsers treat an unquoted mid-stream terminator sequence as the end of transmission, truncating payloads or corrupting protocol state.
- **PROOF:** CWE-147 / CVE-2001-0996 (mail server fails to quote mid-message end-of-input terminators); CVE-2000-0319 ([source](https://cwe.mitre.org/data/definitions/147.html))

### `SEC-199` — dns_cache_infinite_ttl (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** NEVER cache DNS hostname-to-IP resolutions indefinitely as a static defense against DNS spoofing.
- **WHEN:** When caching external service endpoints or hostname lookups inside network clients or search engines.
- **WHY:** Infinite caching prevents the client from observing legitimate DNS IP rotations, causing persistent routing failures or stale trust bindings.
- **PROOF:** CWE-1473 / REF-1581 (RESTful search engine caches DNS lookups forever to stop spoofing and fails to detect IP changes) ([source](https://cwe.mitre.org/data/definitions/1473.html))

### `SEC-200` — waf_multipart_transformation_mismatch (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** NEVER allow a WAF or edge proxy to normalize HTTP multipart boundaries differently from the backend parser.
- **WHEN:** When inspecting multipart/form-data requests at a reverse proxy before forwarding raw bytes to an application server.
- **WHY:** Non-equivalent parsing between the inspection layer and backend lets crafted multipart structures pass validation while executing differently downstream.
- **PROOF:** CWE-1474 / CVE-2022-48279 (Web Application Firewall fails to parse HTTP multipart requests equivalently, enabling bypass) ([source](https://cwe.mitre.org/data/definitions/1474.html))

### `SEC-201` — url_leading_whitespace_normalization (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** DO NOT perform URL allowlist or origin checks before stripping and canonicalizing leading whitespace consistently.
- **WHEN:** When parsing or routing untrusted URLs in JavaScript libraries or access-control middleware.
- **WHY:** URL parsers that transform leading whitespace inconsistently produce non-equivalent parsed URLs, allowing policy checks to evaluate a different target than the fetcher.
- **PROOF:** CWE-1474 / CVE-2022-24723 (JavaScript URL library misparses URLs containing leading whitespace during transformation) ([source](https://cwe.mitre.org/data/definitions/1474.html))

### `SEC-203` — identity_token_expiry_propagation (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** NEVER issue or exchange federated tokens across identity components without propagating the upstream expiration timestamp.
- **WHEN:** When an identity service delegates control or mints downstream session credentials from an upstream token.
- **WHY:** Omitting the original expiry metadata during state propagation severs lifetime enforcement, allowing expired authorizations to remain valid beyond policy limits.
- **PROOF:** CWE-1475 / CVE-2026-44394 (identity service fails to propagate token expiry across components, bypassing lifetime restrictions) ([source](https://cwe.mitre.org/data/definitions/1475.html))

### `SEC-204` — unbalanced_quote_parser_crash (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** NEVER pass raw search expressions with unbalanced quotation marks directly into full-text query parsers.
- **WHEN:** When accepting user-supplied full-text search terms for database operators like MATCH AGAINST.
- **WHY:** An unmatched opening quote without a closing delimiter can violate parser state assumptions and trigger unhandled exceptions or service crashes.
- **PROOF:** CWE-149 / CVE-2004-0956 (database crashes on MATCH AGAINST query containing an opening double quote without a closing quote) ([source](https://cwe.mitre.org/data/definitions/149.html))

### `SEC-205` — malformed_quoting_scanner_bypass (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** DO NOT assume security scanners and downstream parsers handle duplicate, missing, or misplaced field quotes identically.
- **WHEN:** When parsing structured headers or delimited fields inspected by antivirus or content-filtering engines.
- **WHY:** Malformed quoting causes security filters to misidentify field boundaries while tolerant parsers still interpret the underlying payload, bypassing inspection.
- **PROOF:** CWE-149 / CVE-2003-1016 (AV and security checks bypassed using unexpected, duplicate, or missing leading/trailing field quotes) ([source](https://cwe.mitre.org/data/definitions/149.html))

### `SEC-206` — ansi_escape_ui_vs_payload_desync (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** NEVER strip ANSI escape sequences only from the confirmation UI text while retaining them in the approved target value.
- **WHEN:** When displaying untrusted filenames or paths in interactive CLI or JS permission prompts before execution.
- **WHY:** Sanitizing only the rendered prompt creates a visual-to-payload mismatch where users approve a benign-looking label while granting access to a different control-laden target.
- **PROOF:** CWE-150 / CVE-2024-27936 (JS app strips ANSI sequences in permission dialog display while preserving them in the underlying filename) ([source](https://cwe.mitre.org/data/definitions/150.html))

### `SEC-208` — rfc822_comment_delimiter_handling (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** NEVER trust upstream email or header parsers to neutralize comment delimiters before passing fields to downstream interpreters.
- **WHEN:** When routing RFC822 address lists or header metadata across mail clients and warning or policy filters.
- **WHY:** Unterminated or strategically placed comment delimiters cause downstream clients to misparse comments as active fields or commands, bypassing warnings or executing unintended actions.
- **PROOF:** CWE-151 / CVE-2002-0001 (command execution from unterminated address-list comment), CVE-2004-0162, & CVE-2004-1686 ([source](https://cwe.mitre.org/data/definitions/151.html))

### `SEC-225` — downstream_control_neutralization (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** NEVER forward unescaped terminal escapes or protocol markers to downstream sinks
- **WHEN:** Logging untrusted input or passing upstream fields to mail or shell interpreters
- **WHY:** Downstream parsers and terminals treat unneutralized control sequences, MIME headers, or redirection symbols as active commands rather than inert text data.
- **PROOF:** CWE-138 / CVE-2003-0020 (terminal escape sequences in logs), CVE-2001-0677, CVE-2000-0703 ([source](https://cwe.mitre.org/data/definitions/138.html))

### `SEC-226` — physical_fault_injection_hardening (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** NEVER rely on software checks alone for secure boot without anti-glitch hardware
- **WHEN:** Enforcing boot integrity or protecting eFuse secrets on physically accessible hardware
- **WHY:** Artificially induced voltage or clock faults disrupt instruction execution flow, allowing physical attackers to skip verification branches and read protected secrets.
- **PROOF:** CWE-1384 / CVE-2019-17391 (secure boot bypass and eFuse read via missing anti-glitch protection) ([source](https://cwe.mitre.org/data/definitions/1384.html))

### `SEC-227` — websocket_origin_validation (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** NEVER omit strict Origin validation or use substring checks on WebSockets
- **WHEN:** Exposing authenticated WebSocket endpoints including localhost developer services
- **WHY:** Browsers attach ambient credentials to cross-site WebSocket handshakes; missing or substring-based Origin checks permit Cross-Site WebSocket Hijacking.
- **PROOF:** CWE-1385 / CVE-2018-6651 (substring Origin bypass), CVE-2020-25095, CVE-2018-14730 ([source](https://cwe.mitre.org/data/definitions/1385.html))

### `SEC-228` — windows_junction_toctou (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** NEVER let privileged Windows services follow unverified junctions or mount points
- **WHEN:** Performing file reads, writes, or deletions as SYSTEM in user-accessible directories
- **WHY:** Low-privilege users can interpose directory junctions or hard links during temporary-file races, redirecting privileged file operations outside the intended sphere.
- **PROOF:** CWE-1386 / CVE-2021-26426 (SYSTEM deletion via junction), CVE-2020-0863, CVE-2019-1161 ([source](https://cwe.mitre.org/data/definitions/1386.html))

### `SEC-230` — authentication_bypass_logic (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** NEVER validate login identities with unanchored regexes or skip MFA under SSO
- **WHEN:** Integrating OAuth/CAS identity providers or custom token authentication flows
- **WHY:** Unanchored email regexes allow unintended identity matches, while skipping second-factor checks for federated logins or using predictable timestamps collapses auth guarantees.
- **PROOF:** CWE-1390 / CVE-2022-30034 (unanchored OAuth email regex), CVE-2022-35248, CVE-2024-48445 ([source](https://cwe.mitre.org/data/definitions/1390.html))

### `SEC-235` — insecure_resource_initialization (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** DO NOT initialize security registers or library paths from writable locations
- **WHEN:** Initializing hardware protection buses or loading runtime localization assets
- **WHY:** Fault injection during flash-backed register initialization or hard-coded user-writable paths leaves memory buses unprotected or exposes lookups to untrusted search-path spoofing.
- **PROOF:** CWE-1419 / CVE-2020-27211 (memory bus protection init), CVE-2023-25815 (C:\ search path) ([source](https://cwe.mitre.org/data/definitions/1419.html))

### `SEC-238` — microarchitectural_predictor_isolation (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** NEVER share branch or return predictor state across privilege or VM boundaries
- **WHEN:** When executing across process, kernel, or VM boundaries on CPUs with shared BTB, BHB, or RSB
- **WHY:** Untrusted code can train shared indirect branch history or cause RSB underflows to steer victim transient execution past barriers and leak secrets.
- **PROOF:** CWE-1423, CVE-2017-5754, CVE-2022-0001, CVE-2022-29901 ([source](https://cwe.mitre.org/data/definitions/1423.html))

### `SEC-245` — credential_rotation_session_revocation (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** NEVER keep pre-existing authenticated sessions active after a password or credential change
- **WHEN:** When a user updates their password, username, or primary authentication credentials
- **WHY:** Leaving prior session tokens valid after credential rotation defeats account-recovery containment and lets an attacker retain persistent access.
- **PROOF:** CWE-1466, CVE-2022-21652, CVE-2025-24859 ([source](https://cwe.mitre.org/data/definitions/1466.html))

### `SEC-247` — stream_terminator_neutralization (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** NEVER forward unquoted body data containing protocol end-of-message terminators
- **WHEN:** When transmitting user-supplied payloads across delimited streaming or mail protocols
- **WHY:** Unescaped terminator sequences mid-payload cause downstream parsers to truncate messages early or misalign framing, enabling corruption or injection.
- **PROOF:** CWE-147, CVE-2000-0319, CVE-2000-0320, CVE-2001-0996 ([source](https://cwe.mitre.org/data/definitions/147.html))

### `SEC-251` — security_metadata_propagation (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** NEVER transfer files or delegate tokens without propagating origin marks and expiry state
- **WHEN:** When extracting archives on Windows or forwarding identity tokens across service boundaries
- **WHY:** Dropping Zone.Identifier streams or token expiry metadata strips trust boundaries, letting untrusted files or expired tokens run unchecked downstream.
- **PROOF:** CWE-1475, CVE-2026-58052, CVE-2025-50328, CVE-2026-44394 ([source](https://cwe.mitre.org/data/definitions/1475.html))

### `SEC-255` — comment_delimiter_parsing (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** NEVER allow unvalidated comment delimiters to pass between upstream validators and downstream parsers
- **WHEN:** Forwarding RFC822 headers, address lists, or structured inputs across multi-stage parsers
- **WHY:** Improperly terminated or misaligned comment markers cause downstream parsers to reinterpret comment payloads as active directives or suppress security warnings.
- **PROOF:** CWE-151; CVE-2002-0001 (unterminated address-list comment triggers mail client command execution); CVE-2004-0162; CVE-2004-1686. ([source](https://cwe.mitre.org/data/definitions/151.html))

### `SEC-256` — macro_expansion_boundary (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** NEVER trust clients to expand macros or evaluate macro tokens embedded inside untrusted comments
- **WHEN:** Processing templates, comments, or protocol messages in systems supporting macro evaluation
- **WHY:** Server-side expansion of user-supplied macros or trusting client-side expansion lets attackers inject tokens that leak sensitive internal or database state.
- **PROOF:** CWE-152; CVE-2002-0770 (server trusts client macro expansion, exposing data); CVE-2008-2018 (comment containing macro extracts sensitive database records). ([source](https://cwe.mitre.org/data/definitions/152.html))

### `SEC-258` — wildcard_expansion_safety (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** DO NOT allow unescaped wildcard characters in file lookup paths or authorization filters
- **WHEN:** Resolving filenames, enforcing path allowlists/denylists, or passing arguments to glob-expanding APIs
- **WHY:** Downstream globbing expands wildcards into unauthorized file listings, bypasses exact-match access checks, or generates oversized strings causing DoS.
- **PROOF:** CWE-155; CVE-2002-0433 (web server enumerates files via *.ext); CVE-2002-1010 (wildcard bypasses file restrictions); CVE-2001-0334 (wildcard expansion DoS). ([source](https://cwe.mitre.org/data/definitions/155.html))

### `SEC-259` — whitespace_canonicalization (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** NEVER assume security scanners and downstream parsers normalize anomalous whitespace identically
- **WHEN:** Inspecting MIME headers, email envelopes, or protocol tokens ahead of heterogeneous clients
- **WHY:** RFC-violating extra or missing spaces create parser differentials that evade inspection or trigger superlinear CPU consumption in header parsers.
- **PROOF:** CWE-156; CVE-2002-0637 (extra/missing whitespace bypasses virus protection); CVE-2004-0942 (space-laden MIME lines cause CPU exhaustion); CVE-2003-1015. ([source](https://cwe.mitre.org/data/definitions/156.html))

### `SEC-260` — paired_delimiter_bounds (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** DO NOT allocate or copy delimited tokens without verifying the closing paired delimiter exists
- **WHEN:** Parsing bracketed, parenthesized, or quoted fields into fixed-size memory buffers or ASTs
- **WHY:** A missing closing delimiter causes length scans or copy loops to overrun intended field boundaries, resulting in memory corruption or crashes.
- **PROOF:** CWE-157; CVE-2005-2933 (mailbox name with opening quote and no closing quote causes buffer overflow); CVE-2000-1165; CVE-2004-0956. ([source](https://cwe.mitre.org/data/definitions/157.html))

### `SEC-261` — null_byte_truncation (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** NEVER pass strings containing NUL bytes across high-level runtime to C-string API boundaries
- **WHEN:** Validating file paths, extensions, or themes in length-prefixed languages before native filesystem calls
- **WHY:** Upstream validators check the full string suffix while downstream C APIs stop at the embedded NUL byte, bypassing extension checks and exposing source files.
- **PROOF:** CWE-158; CVE-2008-1284 (NUL byte in theme name worsens directory traversal); CVE-2005-2008 and CVE-2005-3293 (trailing NUL leaks source code). ([source](https://cwe.mitre.org/data/definitions/158.html))

### `SEC-262` — leading_path_root_neutralization (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** DO NOT accept server-supplied filenames without stripping leading path roots or drive indicators
- **WHEN:** Client applications downloading files or writing outputs using names returned by untrusted servers
- **WHY:** A leading slash or root prefix overrides the intended download directory, causing the client to overwrite arbitrary filesystem locations.
- **PROOF:** CWE-160; CVE-2002-1345 (multiple FTP clients write arbitrary files when server responses supply leading absolute paths). ([source](https://cwe.mitre.org/data/definitions/160.html))

### `SEC-263` — repeated_leading_slash_bypass (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** NEVER enforce URL path access controls without collapsing repeated leading slash characters first
- **WHEN:** Evaluating prefix-based authorization rules on HTTP request paths before server normalization
- **WHY:** Literal prefix checks fail to match paths with extra leading slashes while the downstream server normalizes them to the restricted target resource.
- **PROOF:** CWE-161; CVE-2002-1238 (HTTP requests with multiple leading slashes such as ///file/ bypass server access restrictions). ([source](https://cwe.mitre.org/data/definitions/161.html))

### `SEC-264` — trailing_delimiter_bypass (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** NEVER match file extensions or protected route suffixes without stripping trailing slashes, backslashes, and spaces
- **WHEN:** Routing requests to handlers or enforcing authentication by exact file extension or path suffix
- **WHY:** Trailing special characters defeat exact suffix matching in auth/handler dispatchers while the underlying filesystem still resolves and serves the raw file.
- **PROOF:** CWE-162; CVE-2004-0847 (trailing backslash or %5C bypasses .NET .aspx auth); CVE-2002-1451 (trailing +); CVE-2001-0446 (trailing / leaks .jsp source). ([source](https://cwe.mitre.org/data/definitions/162.html))

### `SEC-265` — multiple_trailing_element_bypass (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** DO NOT block directory listings or file handlers using single-character trailing trims when multiple trailing slashes or dots work
- **WHEN:** Canonicalizing request URIs or filesystem paths with single-pass suffix checks
- **WHY:** Removing or checking only one trailing slash or dot leaves residual delimiters that bypass handler rules and expose directory listings.
- **PROOF:** CWE-163; CVE-2002-1078 (multiple trailing slashes trigger web server directory listing); CVE-2004-0281 (multiple trailing dots expose listing). ([source](https://cwe.mitre.org/data/definitions/163.html))

### `SEC-268` — null_termination_invariants (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** NEVER assume string or argument arrays remain null-terminated after truncation, fault paths, or untrusted exec calls
- **WHEN:** Handling C strings, argv[] arrays, or partial I/O across interrupted operations and error-recovery branches
- **WHY:** Error paths or untrusted callers that skip writing the terminating NUL cause subsequent reads or copies to overrun buffer bounds.
- **PROOF:** CWE-170; CVE-2000-0312 (unterminated argv[] passed to invoked program); CVE-2003-0777 and CVE-2004-1072 (interrupted/faulted step omits NUL, expanding buffer). ([source](https://cwe.mitre.org/data/definitions/170.html))

### `SEC-269` — double_decoding (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** NEVER decode user-supplied URL or parameter strings more than once across parsing and sanitization layers.
- **WHEN:** When input passes through a security filter or router before a downstream handler applies another decoding pass.
- **WHY:** The validation pass inspects still-encoded tokens and sees benign data, while the second decode reconstructs restricted delimiters or code syntax after all checks have passed.
- **PROOF:** CWE-174; CVE-2004-1315 (double-decoded highlight parameter enabling PHP execution), CVE-2004-1939 (XSS filter bypass), CVE-2001-0333 (double-encoded directory traversal). ([source](https://cwe.mitre.org/data/definitions/174.html))

### `SEC-270` — unicode_url_normalization (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** DO NOT evaluate path-confinement or handler-dispatch rules on raw URLs before normalizing all Unicode encodings.
- **WHEN:** When a web server or router accepts non-ASCII or malformed Unicode-encoded characters in request URIs.
- **WHY:** Security checks matching ASCII path separators or extensions miss equivalent Unicode-encoded forms, allowing downstream OS or runtime decoders to resolve paths outside the web root or expose server-side source files.
- **PROOF:** CWE-176; CVE-2000-0884 (arbitrary file read outside web root via malformed Unicode URLs), CVE-2001-0709 (ASP source code disclosure via Unicode-encoded URLs). ([source](https://cwe.mitre.org/data/definitions/176.html))

### `SEC-272` — case_sensitive_handler_dispatch (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** DO NOT dispatch executable server-side file handlers using case-sensitive extension matching on case-insensitive filesystems.
- **WHEN:** When an application server maps filetype handlers by exact extension case while the underlying filesystem resolves mixed-case filenames.
- **WHY:** Requesting an uppercase variant of a dynamic extension misses the execution handler and falls back to the default static text handler, serving uncompiled server-side source code directly to the client.
- **PROOF:** CWE-178; CVE-2000-0499, CVE-2000-0497, and CVE-2000-0498 (uppercase JSP extension bypassing execution handler and exposing source code as text). ([source](https://cwe.mitre.org/data/definitions/178.html))

### `SEC-273` — validate_before_canonicalize (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** NEVER run authentication, path, or SQL security checks before all canonicalization and charset conversions complete.
- **WHEN:** When inputs undergo filename transformation, path canonicalization, or database character-set conversion after ingestion.
- **WHY:** Post-validation mutations alter extensions or consume escape characters during charset conversion, turning a previously validated input into an unescaped query or unauthorized file reference.
- **PROOF:** CWE-180; CVE-2003-0332 (filename extension modified after security check to bypass auth), CVE-2002-0802 (database charset conversion consuming escape character for SQL injection), CVE-2002-0433. ([source](https://cwe.mitre.org/data/definitions/180.html))

### `SEC-274` — validate_before_filtering (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** DO NOT validate input invariants prior to executing character-stripping or sanitization filters.
- **WHEN:** When an application removes disallowed or invalid characters from path or command inputs during processing.
- **WHY:** Validating before stripping allows attackers to separate dangerous tokens with invalid filler characters; once the filter removes the filler, adjacent characters fuse into valid traversal sequences.
- **PROOF:** CWE-181; CVE-2002-0934 and CVE-2003-0282 (invalid characters placed between dots are stripped post-validation, assembling directory traversal sequences). ([source](https://cwe.mitre.org/data/definitions/181.html))

### `SEC-276` — permissive_security_allowlist (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** DO NOT populate deserialization, sandbox, or pipeline allowlists with broad default or convenience classes and methods.
- **WHEN:** When enforcing trust boundaries via explicit allowlists for object deserialization, CI/CD scripting, or sandboxed execution.
- **WHY:** Including even one assumed-safe gadget class or reflection helper in a permissive allowlist gives untrusted callers a reachable execution path to bypass the entire sandbox or deserialization boundary.
- **PROOF:** CWE-183; CVE-2019-12799 (deserialization bypass via assumed-trusted class), CVE-2019-10458 (CI/CD script restriction bypass via allowlist), CVE-2017-1000095 (sandbox bypass via default allowlisted methods). ([source](https://cwe.mitre.org/data/definitions/183.html))

### `SEC-309` — cpu_hardware_trust_boundaries (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** DO NOT blindly trust x86 processor hardware to reliably enforce OS or sandbox security boundaries without independent hardware auditing.
- **WHEN:** When designing high-assurance software sandboxes, OS kernels, or threat models that treat the underlying CPU as an infallible root of trust.
- **WHY:** Modern x86 CPUs exhibit the same flaw classes as software—silicon bugs causing data corruption or lockups (Haswell disabled transactional memory, Skylake hyper-threading bugs, Ryzen heavy-mode crashes), kernel privilege escalation, and cache-poisoning/memory-sinkhole attacks escalating into System Management Mode (SMM)—allowing attackers to bypass software-level isolation from below.
- **PROOF:** Christopher Domas (Battelle Memorial Institute, Black Hat "Breaking the x86 Instruction Set") cites Intel Appendix H secret docs, Haswell TSX disablement, Skylake hyper-threading data corruption, Ryzen lockups, and SMM memory-sinkhole privilege escalation. ([source](https://www.youtube.com/watch?v=KrksBdWcZgQ))

### `SEC-310` — x86_opcode_map_completeness (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** NEVER treat Intel Software Developer Manual (SDM Vol 2) opcode maps or vendor reference specifications as an exhaustive list of executable x86 instructions.
- **WHEN:** When auditing x86 binaries, emulators, or hardware security boundaries where unrecognized byte sequences are assumed to be inert or unimplemented.
- **WHY:** Vendor opcode maps intentionally omit proprietary functionality (leaving visible gaps in the SDM Vol 2 tables) and vendors/emulators have shipped undocumented privileged or backdoored instructions—such as x86's undocumented ICE breakpoint and loadall instructions or Microsoft's x86 emulator redefining ud0—leaving unmapped opcodes executable behind the specification's back.
- **PROOF:** Christopher Domas (Black Hat, "Breaking the x86 Instruction Set") shows visible gaps in Intel SDM Vol 2 opcode maps alongside undocumented ICE breakpoint, loadall, and Microsoft x86 emulator ud0 redefinition examples. ([source](https://www.youtube.com/watch?v=KrksBdWcZgQ))

### `SEC-312` — x86_isa_random_fuzzing (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** DO NOT rely on purely random instruction generation to fuzz the x86 instruction set for undocumented hardware instructions.
- **WHEN:** When testing live x86 silicon to achieve coverage over complex multi-byte prefixes, overrides, and opcode combinations.
- **WHY:** Random byte generation across a 1.3 × 10^36 instruction space spends virtually its entire budget mutating non-structural register and immediate operand bytes, producing extremely poor opcode coverage and missing multi-byte hidden instructions.
- **PROOF:** Christopher Domas (Black Hat, "Breaking the x86 Instruction Set") demonstrates why random instruction fuzzing fails to cover variable-length x86 encodings before introducing Sandsifter's length-driven search. ([source](https://www.youtube.com/watch?v=KrksBdWcZgQ))

### `SEC-314` — x86_opcode_gap_naive_fuzzing (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** DO NOT limit hidden-instruction fuzzing to naive probing around the single-byte gaps visible in Intel SDM opcode map tables.
- **WHEN:** When investigating unmapped entries in x86 opcode tables to uncover complex multi-byte undocumented instructions.
- **WHY:** Opcode map gaps only indicate the first byte of an instruction encoding; any complex multi-byte instruction hidden inside a gap still spans up to 14 additional prefix, addressing, or immediate bytes that naive gap-targeted brute force cannot cover.
- **PROOF:** Christopher Domas (Black Hat, "Breaking the x86 Instruction Set") notes that opcode map gaps only reveal the leading byte, making naive gap-focused fuzzing ineffective for complex multi-byte instructions. ([source](https://www.youtube.com/watch?v=KrksBdWcZgQ))

### `SEC-316` — x86_undocumented_disassembler_oracle (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** DO NOT use a software disassembler as the oracle for determining candidate instruction byte lengths during x86 ISA fuzzing.
- **WHEN:** When implementing length-feedback tunneling to detect structural opcode boundaries across arbitrary 15-byte x86 instruction buffers.
- **WHY:** Disassemblers are built strictly from published instruction specifications and cannot decode undocumented instructions, so they fail or misclassify the exact hidden opcodes the hardware fuzzer is trying to measure and isolate.
- **PROOF:** Christopher Domas (Black Hat, "Breaking the x86 Instruction Set") explains that Sandsifter cannot use a disassembler to measure x86 instruction length because undocumented instructions are unknown to disassemblers. ([source](https://www.youtube.com/watch?v=KrksBdWcZgQ))

### `SEC-406` — java_privileged_block_scoping (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** NEVER wrap broad or unvalidated operations inside Java doPrivileged blocks accessible to untrusted callers.
- **WHEN:** When implementing privileged Java library or runtime methods callable from sandboxed contexts.
- **WHY:** Callers trigger least-privilege violations inside doPrivileged blocks to inherit elevated permissions and escape sandbox isolation.
- **PROOF:** Black Hat USA 2013 ('Java Every-Days: Exploiting Software Running on 3 Billion Devices'): ZDI classified least-privilege violations in doPrivileged blocks as ~25% of Java sandbox bypasses. ([source](https://www.youtube.com/watch?v=HO0CkhndCQQ))

### `SEC-428` — fhe_single_trace_side_channel (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** NEVER run unmasked FHE Gaussian sampling or NTT routines on devices observable by power or EM probes
- **WHEN:** Deploying FHE client keygen, encryption, or decryption (e.g., SEAL, OpenFHE) on edge hardware or shared CPUs without masking
- **WHY:** Secret sparse ternary coefficients and Gaussian sampler branches create distinct instruction-by-instruction power/EM signatures that ML profilers classify from a single trace despite timing jitter.
- **PROOF:** Aydin et al. (RevEAL, DATE 2022 / IACR ePrint 2022/204) recovered secret and plaintext coefficients from Microsoft SEAL BFV on ARM Cortex-M4F using a single power/EM trace, defeating random delays. ([source](https://dblp.org/rec/journals/iacr/AydinKPAA22))

### `SEC-435` — hardware_rng_faults (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** NEVER feed CPU RDRAND output directly into key generation or UUID seeding without kernel-level mixing and fault validation.
- **WHEN:** Bootstrapping early-boot CSPRNG state or cryptographic identifiers on commodity x86 hardware across varied BIOS/microcode.
- **WHY:** Faulty AMD microcode/BIOS caused RDRAND to emit constant all-ones (-1) or hang; trusting raw RDRAND output silently replaces cryptographic entropy with a known constant.
- **PROOF:** Linux kernel and systemd AMD RDRAND incident reports documented firmware bugs returning constant 0xffffffffffffffff (-1), motivating kernel-side validation and nordrand boot overrides. ([source](https://github.com/systemd/systemd/issues/18184))

### `SEC-438` — hardware_tee_speculative_execution (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** NEVER assume hardware DRAM encryption in Intel SGX isolates enclave secrets from speculative L1 data cache reads.
- **WHEN:** When deploying SGX enclaves on multi-tenant or untrusted-OS hosts for key storage or remote attestation.
- **WHY:** Out-of-order terminal faults allow speculative loads to read plaintext enclave lines resident in L1D cache before hardware access checks abort.
- **PROOF:** Foreshadow / L1 Terminal Fault (CVE-2018-3615), USENIX Security 2018; bypassed SGX encryption to read attestation secrets from L1D cache. ([source](https://www.usenix.org/conference/usenixsecurity18/presentation/bulck))

### `SEC-440` — hardware_tee_architectural_bugs (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** DO NOT treat speculative microarchitectural flush mitigations as sufficient protection against architectural MMIO stale-data leaks.
- **WHEN:** When operating Intel SGX enclaves on affected CPU architectures sharing APIC MMIO and internal microarchitectural buffers.
- **WHY:** Reading undefined APIC MMIO ranges returns uninitialized internal buffer contents via standard loads, exposing enclave pages without timing channels.
- **PROOF:** ÆPIC Leak (CVE-2022-2111), USENIX Security 2022; leaked registers, in-flight cache, and SGX enclave pages on Ice Lake and Alder Lake CPUs. ([source](https://www.usenix.org/system/files/sec22-borrello.pdf))

### `SEC-441` — hardware_tee_speculative_execution (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** NEVER trust SGX isolation boundaries when vector gather instructions execute speculatively across shared internal data buffers.
- **WHEN:** When running confidential workloads alongside untrusted processes on CPUs lacking Gather Data Sampling microcode mitigations.
- **WHY:** Speculative execution of hardware gather optimizations exposes stale values from shared internal sampling buffers across user, VM, and enclave boundaries.
- **PROOF:** Downfall / Gather Data Sampling (CVE-2022-40982), USENIX Security 2023; extracted secrets including SGX sealing keys across boundaries. ([source](https://www.usenix.org/conference/usenixsecurity23/presentation/moghimi))

### `SEC-444` — anonymity_network_traffic_analysis (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** NEVER assume Tor transport encryption prevents a local network observer from identifying visited web pages or onion services.
- **WHEN:** When clients access sensitive applications or PIR/anonymous-credential endpoints over Tor without traffic padding.
- **WHY:** Packet lengths, inter-packet timings, and directional burst volumes remain observable to local adversaries, enabling accurate ML website fingerprinting.
- **PROOF:** USENIX Security Tor traffic analysis research shows passive and active observers classify pages and hidden services from burst metadata. ([source](https://files.usenix.org/s3fs-public/cdn/sec15-paper-kwon.pdf))

### `SEC-446` — oidc_cicd_federation (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** NEVER place user-controllable CI claims at the start of custom OIDC sub templates or trust them for authorization
- **WHEN:** Configuring GitHub Actions custom OIDC sub claims or cloud IAM and Sigstore Fulcio trust policies
- **WHY:** Although signed by the CI IdP, claims like workflow filename, ref, or environment are chosen by repository contributors; placing them first lets an attacker craft delimited names that collide with privileged sub patterns.
- **PROOF:** Palo Alto Unit 42 (OH-MY-DC, Apr 2025) demonstrated custom sub ordering attacks (`workflow:my_workflow:repo:org/repo`) where an attacker creates a matching workflow filename to forge another repo's identity claim. ([source](https://unit42.paloaltonetworks.com/oidc-misconfigurations-in-ci-cd/))

### `SEC-448` — sigstore_fulcio_identity (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** NEVER verify GitHub-originating Sigstore Fulcio certificates without pinning the exact job_workflow_ref SAN URI and ref
- **WHEN:** Enforcing keyless Cosign/Sigstore verification policies for artifacts signed in GitHub Actions workflows
- **WHY:** Validating only the OIDC issuer or repository name lets any non-release workflow or unprivileged branch in that repository obtain a valid Fulcio signing certificate accepted by downstream verifiers.
- **PROOF:** Sigstore Fulcio OIDC documentation (`oidc-in-fulcio.md`) maps `job_workflow_ref` (`org/repo/.github/workflows/file.yml@ref`) into the primary certificate SAN URI while placing `repository`, `workflow`, `sha`, and `ref` into custom OIDs. ([source](https://github.com/sigstore/docs/blob/main/content/en/certificate_authority/oidc-in-fulcio.md))

### `SEC-449` — saml_xml_dsig (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** DO NOT evaluate XMLDSig canonicalization or element lookup via relative XPath selectors decoupled from the verified assertion root.
- **WHEN:** Implementing or maintaining SAML signature verification libraries using XPath over libxml2/Nokogiri DOMs.
- **WHY:** Incorrect XPath expressions resolve digest or signature targets against unintended nodes in the document rather than the exact assertion element consumed by the application, letting any holder of one valid IdP-signed document forge arbitrary user claims.
- **PROOF:** CVE-2024-45409 (CVSS 10.0, GHSA-jw9c-mfg7-9rx2) affected ruby-saml (<= 1.12.2 and 1.13.0–1.16.0, patched in 1.12.3 and 1.17.0 via commit 1ec5392bc506), allowing full SAML authentication bypass from any valid signed SAML document. ([source](https://github.com/rubysec/ruby-advisory-db/blob/master/gems/ruby-saml/CVE-2024-45409.yml))

### `SEC-450` — saml_xml_dsig (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** NEVER accept XMLDSig SignedInfo blocks containing multiple Reference elements or unvalidated comment-injected DigestValue nodes.
- **WHEN:** Using Node.js SAML toolkits built atop xml-crypto to validate federated SSO responses.
- **WHY:** Processing multiple SignedInfo Reference entries without enforcing single-target binding lets verification pass on a benign decoy subtree while downstream code trusts a tampered sibling node, and comment manipulation inside digest elements desynchronizes canonicalized verification from parsed values.
- **PROOF:** SAMLStorm CVE-2025-29774 and CVE-2025-29775 in Node.js xml-crypto (fixed in 6.0.1, 3.2.1, and 2.1.6) allowed remote unauthenticated SAML assertion forgery via multiple SignedInfo references and digest canonicalization flaws. ([source](https://nvd.nist.gov/vuln/detail/CVE-2025-29775))

### `SEC-451` — oauth2_formal_security (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** NEVER validate OAuth2 redirect_uri values with regexes or RFC 3986 parsers that disagree with WHATWG browser URL normalization.
- **WHEN:** Validating redirect_uri hosts or paths across reverse proxies, API gateways, and client browsers.
- **WHY:** Backslashes, encoded userinfo delimiters, or double-encoded sequences are treated as benign path characters by legacy backend validators while WHATWG-compliant browsers normalize them into authority separators, routing authorization codes or fragments to attacker domains.
- **PROOF:** URL parser differential research (Orange Tsai; CISA/PortSwigger OAuth advisories) demonstrates host-confusion bypasses via backslash authority splitting and double URL-decoding against mismatched backend vs. browser parsers. ([source](https://www.cisa.gov/news-events/bulletins/sb26-215))

### `SEC-453` — x509_certificate_parsing (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** NEVER decode untrusted explicit curve parameters or perform point decompression before validating trust-chain membership.
- **WHEN:** When designing X.509 certificate, CSR, or TLS handshake parsers that accept arbitrary elliptic curve structures.
- **WHY:** Executing expensive group arithmetic on unauthenticated curve parameters exposes pre-auth parsing paths to algorithmic complexity and non-termination traps.
- **PROOF:** OpenSSL CVE-2022-0778 triggered BN_mod_sqrt() during X.509 certificate or CSR parsing prior to signature verification. ([source](https://security.paloaltonetworks.com/CVE-2022-0778))

### `SEC-456` — c2pa_provenance (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:crypto_poc_script`)
- **DON'T:** NEVER place security-relevant metadata like GPS coordinates or camera parameters inside C2PA exclusion ranges.
- **WHEN:** Implementing C2PA claim generators or validators that hash media containers with byte-range exclusions.
- **WHY:** C2PA hard-binding hashes explicitly skip byte offsets listed in exclusion ranges to tolerate container rewrites. Any metadata stored inside an excluded range—such as EXIF/GPS blocks—can be arbitrarily forged post-signing while the C2PA signature continues to validate cleanly.
- **PROOF:** Golaszewski, Krawetz, Sherman et al. (arXiv:2604.24890v1, 2026) proved this against Google's conforming Pixel 10 Pro C2PA captures: modifying GPS data inside the exclusion range went completely undetected by the conforming Proofmode Verify validator. ([source](https://arxiv.org/html/2604.24890v1))

### `SEC-457` — drm_tee_key_ladder (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** NEVER deploy TrustZone trustlets at fixed physical/virtual base addresses or rely on OS-uncoupled trustlet revocation counters.
- **WHEN:** Architecting Trusted Execution Environments (ARM TrustZone TEEs) that protect DRM keys, biometrics, or Keymaster secrets.
- **WHY:** Loading trustlets at predictable low addresses (e.g., 0x1000) without ASLR turns minor pointer bugs into deterministic ROP chains via shared shim libraries ('mcLib'), while missing hardware-backed anti-rollback binding allows Normal-World attackers to downgrade and exploit previously patched trustlet binaries indefinitely.
- **PROOF:** Gal Beniamini (Google Project Zero, 2017) documented that Trustonic Kinibi (<400) loaded all trustlets at fixed address 0x1000 without ASLR alongside gadget-rich 'mcLib', and both QSEE and Kinibi failed to enforce anti-rollback revocation for old vulnerable trustlets. ([source](https://projectzero.google/2017/07/trust-issues-exploiting-trustzone-tees.html))

### `SEC-459` — hardware_attestation_relay (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:proverif_tamarin`)
- **DON'T:** NEVER assume FIDO2/WebAuthn origin binding prevents cross-device relay attacks across NFC, BLE, or compromised local platform handlers.
- **WHEN:** Deploying FIDO2/WebAuthn passkeys, cross-device authentication (caBLE/hybrid), or NFC hardware tokens as sole anti-phishing controls.
- **WHY:** Origin-bound signatures verify the relying party string seen by the client, not physical co-location or uncompromised local IPC. Without strict cryptographic channel binding and physical distance-bounding/proximity verification, an adversary can relay QR/BLE/NFC assertions or abuse local CTAP handlers/extensions to authorize a remote attacker session.
- **PROOF:** Drimer and Murdoch (USENIX Security 2007) demonstrated smartcard relay/wormhole bypasses without breaking cryptography (requiring RF distance-bounding), and Mitra et al. (arXiv:2609.03789v1, 2026) and IETF Cross-Device Security (draft-ietf-oauth-cross-device-security-11) show hybrid QR/BLE/NFC flows and CTAP/extension boundaries remain vulnerable to channel-relay and consent-phishing exploits. ([source](https://arxiv.org/html/2609.03789v1))

### `SEC-463` — speculative_execution_sandboxing (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** NEVER omit Spectre bounds-check speculation guards on bulk memory intrinsics like memory.copy and memory.fill while guarding only scalar loads and stores.
- **WHEN:** Implementing software fault isolation (SFI) or Spectre-mitigated linear memory sandboxes for untrusted guests.
- **WHY:** Bulk memory operations inspect length and offset bounds before copying or filling; without speculation barriers or branchless clamping on those bounds, speculative execution can read out-of-bounds host memory across the sandbox boundary.
- **PROOF:** RUSTSEC-2026-0639 (GHSA-2w65-gj86-pqc2) in wasmtime ([source](https://github.com/rustsec/advisory-db/blob/main/crates/wasmtime/RUSTSEC-2026-0639.md))

### `SEC-468` — path_traversal_symlinks (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** NEVER confine archive symlink extraction by comparing lexically normalized paths or stripping root prefixes from symlink targets before comparing against the destination directory.
- **WHEN:** Extracting untrusted archives that permit symbolic links on Unix or Windows filesystems.
- **WHY:** Chained archive symlinks (a first symlink pointing outside, then a second symlink whose lexical path stays inside but traverses the first) or Windows cross-drive/share targets bypass text-based containment checks and let later entries overwrite arbitrary host files.
- **PROOF:** RUSTSEC-2026-0546 (CVE-2026-115908 / GHSA-hjqx-j4rw-g7xv) in zip::ZipArchive::extract. ([source](https://github.com/rustsec/advisory-db/blob/main/crates/zip/RUSTSEC-2026-0546.md))

### `SEC-470` — ipc_type_confusion_auth_bypass (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** NEVER pass D-Bus variant dictionary security attributes (such as polkit's `unix-process` `uid`) without exact wire-type parity (`i32` `'i'` vs `u32` `'u'`).
- **WHEN:** Constructing `org.freedesktop.PolicyKit1.Authority` subjects or typed D-Bus `a{sv}` dictionaries from `SO_PEERCRED` peer credentials.
- **WHY:** Encoding `uid` as unsigned `'u'` instead of polkit's specified signed `'i'` causes `polkitd` to silently discard the caller-supplied UID and fall back to `/proc/<pid>` lookup, nullifying PID-reuse TOCTOU defenses and letting local attackers hijack terminated PIDs' authorizations.
- **PROOF:** RUSTSEC-2026-0278 (CVE-2026-78422 / zbus_polkit#101) in zbus_polkit::Subject::new_for_owner. ([source](https://github.com/rustsec/advisory-db/blob/main/crates/zbus_polkit/RUSTSEC-2026-0278.md))

### `SEC-471` — ipc_shared_bus_dos (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** NEVER abort or close a shared multiplexed IPC/bus connection on unknown protocol header fields or flags when the specification mandates ignoring unknown extensions.
- **WHEN:** Implementing D-Bus or brokered message-bus clients and services that share one persistent socket behind `dbus-daemon` or `dbus-broker`.
- **WHY:** Because the bus daemon forwards unknown header field codes and flags to peers, terminating the read loop on an unrecognized header lets any unprivileged local user permanently sever a root service's bus connection with a single message while its bus name stays stuck unresponsive.
- **PROOF:** RUSTSEC-2026-0724 (GHSA-pw6x-mf6v-82h4 / zbus#2251) in zbus D-Bus header parsing. ([source](https://github.com/rustsec/advisory-db/blob/main/crates/zbus/RUSTSEC-2026-0724.md))

### `SEC-472` — parser_differentials_and_ssrf (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** NEVER validate a JNDI or URL host against an allowlist like localhost with one URI parser and pass the raw un-normalized string containing fragment delimiters to the resolver.
- **WHEN:** Enforcing host allowlists (such as localhost-only resolution) before invoking JNDI, LDAP, or external URI lookups
- **WHY:** A host validator may parse localhost#attacker.com:1389 as targeting localhost with a URL fragment, whereas the downstream JNDI/LDAP provider resolves the hostname after the delimiter, enabling arbitrary remote deserialization or TOCTOU bypasses.
- **PROOF:** google/security-research pocs/log4j/README.md (Log4j 2.15.0 localhost#... bypass and o=toctou PoC) ([source](https://github.com/google/security-research/blob/master/pocs/log4j/README.md))

### `SEC-476` — confidential_computing_tee_isolation (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** NEVER allow resumable multi-step TEE state-import APIs to leave initialization entrypoints callable after an interrupted import returns a resumable status.
- **WHEN:** Designing live-migration state-import state machines in confidential VM modules (such as Intel TDX) exposed to an untrusted host VMM
- **WHY:** An untrusted destination VMM can flood the importing logical processor with interrupts so tdh_import_state_immutable returns TDX_INTERRUPTED_RESUMABLE, then invoke tdh_mng_init via TOCTOU to flip the TD attributes from migratable to debug and decrypt confidential guest state.
- **PROOF:** digby (CVE-2025-30513) in google/security-research pocs/cpus/tdxploits/README.md ([source](https://github.com/google/security-research/blob/master/pocs/cpus/tdxploits/README.md))

### `SEC-477` — confidential_computing_tee_isolation (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** NEVER trust encrypted or authenticated migration bundles in a TEE module against parser integer underflows when the untrusted VMM can bind a malicious migration peer.
- **WHEN:** Parsing migration bundle metadata sequences inside a trusted confidential-computing module using a Migration Session Key (MSK) provisioned via host-bound template TDs
- **WHY:** A compromised host VMM can bind a malicious migration TD to a template TD, obtain the MSK, craft encrypted metadata sequences that trigger an integer underflow during import, and read up to 8 KB out-of-bounds from the trusted module's stack.
- **PROOF:** mellver (CVE-2025-32007) in google/security-research pocs/cpus/tdxploits/README.md ([source](https://github.com/google/security-research/blob/master/pocs/cpus/tdxploits/README.md))

### `SEC-480` — x86_instruction_decoding_errata (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** NEVER pad x86 machine code to alignment boundaries using redundant rep or rex instruction prefixes instead of explicit NOP encodings.
- **WHEN:** Writing assemblers, JIT compilers, or compiler code-alignment passes targeting x86-64 CPUs including Intel Ice Lake
- **WHY:** Redundant prefix sequences such as repeated rep prefixes combined with rex and movsb (especially spanning 16-byte instruction decoder windows) are not always benignly ignored and can corrupt microarchitectural state across privilege and VM boundaries.
- **PROOF:** Reptar (CVE-2023-23583) in google/security-research pocs/cpus/reptar/README.md and pocs/cpus/reptar/minimized/README.md ([source](https://github.com/google/security-research/blob/master/pocs/cpus/reptar/README.md))

### `SEC-482` — microarchitectural_cross_process_state (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** NEVER assume process termination or spawning a fresh process clears hardware prefetcher state on modern ARM processors.
- **WHEN:** Running microarchitectural side-channel benchmarks, timing isolation tests, or sequential untrusted workloads on modern ARM cores
- **WHY:** Advanced prefetchers on modern ARM CPUs retain learned state for many seconds across process exits and fresh invocations, introducing cross-process timing artifacts and potential cross-tenant leakage across sequential executions.
- **PROOF:** google/security-research pocs/cpus/pt_side_channel/README.md (ARM prefetcher state persisting across new processes for many seconds) ([source](https://github.com/google/security-research/blob/master/pocs/cpus/pt_side_channel/README.md))

### `SEC-498` — p2p_rpc_lifecycle_accounting (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** NEVER tie the cleanup of in-flight RPC request state solely to response transmission while scoping per-peer concurrency limits to the active connection lifetime.
- **WHEN:** Tracking pending P2P RPC requests (e.g., `BlobsByRoot`) in memory alongside per-peer max-active-request rate limits.
- **WHY:** A peer can send maximum-size requests and immediately disconnect before the response; disconnecting clears its active-request quota so it can reconnect endlessly, while orphaned request records accumulate 30-46 KiB per cycle until OOM.
- **PROOF:** sigp/lighthouse GHSA-8rp4-6f4x-5j4p ([source](https://github.com/sigp/lighthouse/security/advisories/GHSA-8rp4-6f4x-5j4p))

### `SEC-503` — wasm_linear_memory (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** NEVER cache WebAssembly linear-memory base pointers or size bounds in JIT registers across calls that can execute memory.grow or reallocate the backing store
- **WHEN:** generating native machine code for WebAssembly memory loads and stores across function calls
- **WHY:** If memory.grow reallocates and unmaps/moves the underlying WebAssembly.Memory backing store while caller JIT frames retain a stale base pointer or bound, subsequent accesses read or write freed or host memory.
- **PROOF:** Chromium security architecture documentation and Wasm runtime analyses detail how WebAssembly.Memory resizing invalidates cached JIT base/bounds references unless explicitly reloaded. ([source](https://issues.chromium.org/issues/447032777))

### `SEC-504` — wasm_guard_pages (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** DO NOT rely solely on 4GB virtual guard pages for Wasm bounds enforcement if instruction lowering allows signed or 64-bit offset wraparound past the guard region
- **WHEN:** lowering Wasm load/store immediate offsets and dynamic indices in TurboFan or Cranelift
- **WHY:** Miscalculated effective-address arithmetic or unmasked 32-bit index extension lets an attacker-controlled offset leap completely over the unmapped guard pages, reaching adjacent host process memory without trapping.
- **PROOF:** WebAssembly sandbox escape analyses (arXiv Cage & USENIX binary security studies) show guard-page elision requires zero-extended 32-bit effective addresses bounded strictly within the reserved guard span. ([source](https://arxiv.org/html/2408.11456v1))

### `SEC-505` — browser_site_isolation (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** NEVER co-locate mutually untrusted cross-site documents in the same renderer process address space when untrusted JS or Wasm can execute
- **WHEN:** architecting browser renderer process allocation and Same-Origin Policy enforcement
- **WHY:** Speculative execution side channels (Spectre) let JS read arbitrary bytes within its own process address space via cache timing, bypassing all in-process language and SOP checks.
- **PROOF:** Google's USENIX Security Site Isolation paper (Reis, Moshchuk, Oskov) and Spectre disclosure proved in-process isolation fails against speculative memory reads, requiring per-site OS processes. ([source](https://www.usenix.org/conference/usenixsecurity19/presentation/reis))

### `SEC-509` — ebpf_pointer_typing (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** DO NOT permit pointer arithmetic on *_OR_NULL tagged pointer types prior to verified null-check narrowing
- **WHEN:** Validating scalar-to-pointer arithmetic or offset adjustments in kernel/bpf/verifier.c
- **WHY:** Applying pointer offsets to nullable pointer variants confuses scalar bounds and type-state tracking, bypassing runtime bounds checks and allowing invalid kernel pointer manipulation.
- **PROOF:** CVE-2022-23222 in Linux kernel/bpf/verifier.c involving unsafe arithmetic on *_OR_NULL pointer states ([source](https://nvd.nist.gov/vuln/detail/cve-2022-23222))

### `SEC-510` — io_uring_buffer_rings (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** DO NOT map kernel-allocated pages to userspace via VM_PFNMAP without binding page lifetimes to active VMAs
- **WHEN:** Implementing IORING_REGISTER_PBUF_RING or any mmap-able kernel ring buffer using VM_PFNMAP
- **WHY:** VM_PFNMAP bypasses standard struct page reference counting, so unregistering the buffer ring frees physical pages back to the allocator while userspace retains a live writable VMA mapping.
- **PROOF:** CVE-2024-0582 (Project Zero 42451653), introduced in Linux 6.4 commit c56e022c0a27 and fixed in c392cbecd8eca4c53f2bf508731257d9d0a21c2d ([source](https://bugs.chromium.org/p/project-zero/issues/detail?id=2504))

### `SEC-511` — io_uring_file_table (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** NEVER unregister or replace io_uring fixed file-table slots without draining or refcounting concurrent async SQE references
- **WHEN:** Handling IORING_REGISTER_FILES_UPDATE concurrently with multi-threaded submission or request cancellation
- **WHY:** In-flight asynchronous requests and worker threads can dereference a fixed file entry after the update path drops its table reference, producing a cross-thread file-table use-after-free.
- **PROOF:** CVE-2022-29582, race condition between IORING_REGISTER_FILES_UPDATE and asynchronous request teardown ([source](https://kernel-internals.org/io-uring/war-stories/))

### `SEC-513` — direct_map_isolation (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** DO NOT treat ret2dir or linear-map exposure as purely a code-execution (RIP) threat mitigated by NX or SMEP.
- **WHEN:** Evaluating or designing kernel defenses against userspace-controlled memory accessed via the kernel direct mapping.
- **WHY:** Linear-map access lets the kernel read forged structures or pivot RSP to anonymous user memory, bypassing SMAP for data exposure (read2dir) without executing user pages directly.
- **PROOF:** Issue #11 in linux-kernel-defence-map/blob/master/issues.md (discussion by Torvalds, Kees Cook, and Andy Lutomirski distinguishing ret2dir execution from read2dir data exposure and SMAP-bypassing linear-map access). ([source](https://github.com/a13xp0p0v/linux-kernel-defence-map/blob/master/issues.md))

### `SEC-514` — control_flow_integrity (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** NEVER rely on in-kernel CFI alone to block all direct-map (ret2dir and read2dir) attack primitives.
- **WHEN:** Assessing whether Clang CFI can replace direct-map isolation mechanisms such as CONFIG_XPFO.
- **WHY:** CFI constrains control-flow transfers (RIP) and ROP pivots, but it does not prevent the kernel from dereferencing malicious data structures in userspace via the direct mapping.
- **PROOF:** Issue #11 in linux-kernel-defence-map/blob/master/issues.md (proposal to split read2dir from ret2dir because CFI does not stop SMAP-bypassing data structure reads via linear mapping). ([source](https://github.com/a13xp0p0v/linux-kernel-defence-map/blob/master/issues.md))

### `SEC-519` — supply_chain_parsing (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** NEVER parse untrusted TOML or JSON lockfiles (such as Pipfile or Pipfile.lock) without guarding against CPython's 4300-digit integer string conversion limit.
- **WHEN:** When extracting package dependencies from untrusted Pipfile or Pipfile.lock manifests using Python's standard json or TOML integer parsers.
- **WHY:** An attacker can embed a 5000-digit integer in non-dependency metadata (such as _meta.oversized or [pipenv]), causing Python's default int_max_str_digits guard to raise ValueError and crash dependency extraction, silently blinding supply-chain vulnerability checks.
- **PROOF:** tests/nodes/analyzers/test_static_patterns_supply_chain_pipenv.py (oversized_pipenv_metadata) explicitly resets sys.set_int_max_str_digits(sys.int_info.default_max_str_digits) and feeds a 5000-digit integer ('9' * 5000) into Pipfile [pipenv] and Pipfile.lock _meta to verify parser survival and ledger coverage. ([source](https://github.com/NVIDIA/SkillSpector/blob/main/tests/nodes/analyzers/test_static_patterns_supply_chain_pipenv.py))

### `SEC-520` — shell_command_allowlisting (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** NEVER waive shell mkdir or install commands using naive path-prefix or single-line checks that ignore extra positional arguments, '..' traversal, or backslash line continuations.
- **WHEN:** When exempting standard agent skill installation commands (such as mkdir -p ~/.claude/skills) from rogue-persistence or snooping rules.
- **WHY:** A benign prefix waiver is trivially bypassed via sibling names (~/.claude/skills-other), dot-dot traversal (~/.claude/skills/../../.hidden-agent), extra mkdir operands (~/.claude/skills /tmp/.hidden-agent), && chaining (&& crontab -e), or \\\n and \\\r\n line continuations.
- **PROOF:** tests/nodes/analyzers/test_skill_installation_patterns.py (test_hidden_writes_and_composed_persistence_remain_reported) exercises all six bypass variants—skills-other, ../../.hidden-agent, /.hidden-agent, dual-arg /tmp/.hidden-agent, && crontab -e, and \\\n or \\\r\n line continuations—confirming RA2 still fires. ([source](https://github.com/NVIDIA/SkillSpector/blob/main/tests/nodes/analyzers/test_skill_installation_patterns.py))

### `SEC-529` — ip_parsing_ssrf (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** NEVER validate or filter IP addresses assuming four dotted decimal octets without normalizing omitted parts, octal/integer forms, and IPv6.
- **WHEN:** When implementing IP allowlists, SSRF filters, or network address parsers across system libraries.
- **WHY:** IP addresses can omit octets and be expressed in decimal or octal notations as well as IPv6 forms, creating parser differentials between validation regexes and underlying network stacks.
- **PROOF:** readme.zh.md (网络 section): cites 'IP地址不止一种写法' warning that parts of an IP address are optional, decimal and octal representations exist, and IPv6 must not be forgotten. ([source](https://github.com/kdeldycke/awesome-falsehood/blob/main/readme.zh.md))

### `SEC-530` — dns_idn_spoofing (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** NEVER treat Internationalized Domain Names (IDNs) as visually or lexically unambiguous without handling homographs and heterographs.
- **WHEN:** When displaying domain names to users, matching domain identities, or enforcing host-based trust policies.
- **WHY:** Supporting international characters in domain names introduces cross-script homographs and heterographs that appear identical or confusable to users while resolving to different underlying hosts.
- **PROOF:** readme.zh.md (网络 section): cites 'IDN 很疯狂' noting that international characters in domain names mean supporting homographs (同形异义词) and heterographs (异形异义词). ([source](https://github.com/kdeldycke/awesome-falsehood/blob/main/readme.zh.md))

### `SEC-552` — package_registry_supply_chain (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** DO NOT configure package managers to query private and public registries concurrently without explicit scope isolation, index priority, and public name reservation.
- **WHEN:** Builds combine private registries with public fallbacks (`--extra-index-url` or dual upstreams) while internal package names leak via public bundles or CI output.
- **WHY:** Standard resolvers compare versions across configured sources and select the highest version number or public match; registering a leaked internal name on a public index with a higher version lets external actors execute install scripts inside private CI pipelines.
- **PROOF:** Endor Labs (2026) documents Alex Birsan's 2021 dependency confusion campaign compromising >35 enterprises including Apple, Microsoft, and PayPal (>$130,000 bounties), and the Dec 2022 PyTorch nightly compromise where a malicious PyPI torchtriton package stole SSH keys for 5 days. ([source](https://www.endorlabs.com/learn/dependency-confusion-how-attackers-poison-your-build))

### `SEC-575` — adcs_template_access_control (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** DO NOT grant low-privileged domain groups enrollment rights on ADCS templates that allow enrollee-supplied Subject Alternative Names
- **WHEN:** Publishing custom ADCS certificate templates for client authentication or smart-card logon without restricting requester permissions and SAN flags
- **WHY:** Combining broad enrollment ACLs with enrollee-supplied SANs lets any standard domain user mint a cryptographically valid authentication certificate naming a Tier-0 administrator UPN, directly escalating to domain dominance.
- **PROOF:** NSA and CISA AA23-278A (2023) documented widespread enterprise ADCS templates allowing low-privileged users to specify arbitrary subjectAltName values without authorized CSR signatures or manager approval, enabling immediate impersonation of privileged UPNs. ([source](https://www.cisa.gov/news-events/cybersecurity-advisories/aa23-278a))

### `SEC-275` — single_pass_sanitization_collapse (`SCAR-S2` · `CRAFT` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** NEVER rely on a single non-recursive string-removal pass to neutralize multi-character dangerous sequences.
- **WHEN:** When sanitizing paths or inputs by deleting traversal tokens or redundant separators in one pass.
- **WHY:** Removing an inner disallowed substring causes surrounding characters to collapse together into a new instance of the forbidden sequence or an unintended absolute path.
- **PROOF:** CWE-182; CVE-2004-0815 (path collapse into absolute path), CVE-2005-3123 (removal of parent/duplicate tokens collapsing into traversal path), CVE-2002-0325. ([source](https://cwe.mitre.org/data/definitions/182.html))

### `SEC-280` — partial_string_comparison (`SCAR-S2` · `CRAFT` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** NEVER use prefix-only, bounded-length, or partial-token string comparisons for access control, parsing, or TLS validation.
- **WHEN:** When comparing directory paths, protocol command arguments, or non-FQDN URIs against TLS certificate hostnames.
- **WHY:** Examining only a prefix or partial segment causes restricted directories sharing a public prefix, truncated commands, or partial hostnames to falsely match trusted values, causing auth bypass, OOB corruption, or cert spoofing.
- **PROOF:** CWE-187; CVE-2014-6394 (restricted directory access via partial prefix match), CVE-2004-1012 (IMAP parser partial command match causing OOB corruption), CVE-2004-0765 (non-FQDN hostname TLS certificate spoofing). ([source](https://cwe.mitre.org/data/definitions/187.html))

### `SEC-281` — integer_underflow_length_math (`SCAR-S2` · `CRAFT` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** NEVER subtract header sizes or offsets from untrusted packet lengths without first verifying the minuend is greater or equal.
- **WHEN:** When computing remaining payload or buffer lengths from network packets or user-controlled length fields.
- **WHY:** An untrusted length smaller than the subtracted constant underflows below zero, wrapping unsigned counters to near-maximum values or producing negative signed lengths that corrupt downstream bounds checks.
- **PROOF:** CWE-191; CVE-2004-0816 (firewall integer underflow via malformed packet), CVE-2004-1002 (packet with invalid length), CVE-2005-0199 (long input causing incorrect length calculation). ([source](https://cwe.mitre.org/data/definitions/191.html))

### `SEC-011` — assembler_miscompilation_backdoors (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** Do not assume clean, valid assembly source code using high-level-like constructs or records in mature assemblers such as Microsoft Macro Assembler (ml) compiles into backdoor-free machine code without binary auditing.
- **WHEN:** Developing or auditing time-critical assembly software written with high-level-like constructs and records in mature toolchains like Microsoft Macro Assembler (ml).
- **WHY:** Developers attribute runtime anomalies to source code rather than mature compilers, allowing assembler bugs in high-level construct handling to silently emit unexpected or maliciously exploitable instructions from benign-looking source.
- **PROOF:** In "How a simple bug in ML compiler could be exploited for backdoors?", an analysis of Microsoft Macro Assembler (ml, developed since 1981) demonstrated a bug in managing high-level-like constructs that silently miscompiles officially non-bogus source code, allowing stealth backdoors to be hidden even in open-source assembly software. ([source](http://arxiv.org/abs/1811.10851v1))

### `SEC-020` — cache_side_channel_verification (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** Do NOT certify cryptographic binaries as cache-side-channel free using static analysis tools built on abstract cache models.
- **WHEN:** Performing static binary auditing of cryptographic libraries (e.g., OpenSSL) for cache-based information leaks.
- **WHY:** Abstract cache models simplify away fine-grained microarchitectural parameters—specifically concrete cache configurations and replacement policies—causing static tools to produce false negatives on real leakage paths that manifest on concrete hardware geometries.
- **PROOF:** In 'CMACS: Concrete Microarchitecture-Aware Cache Side-Channel Analysis Framework' (arXiv:2612.38109v1), evaluating seven OpenSSL cryptographic implementations across 12 microarchitectural configurations showed that concrete microarchitecture-aware binary analysis uncovers nuanced leakage patterns missed by prior abstract static methods. ([source](http://arxiv.org/abs/2612.38109v1))

### `SEC-053` — input_validation (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** Do not validate only input syntax (type and format) while omitting semantic consistency checks, fixed-set membership checks, object field/null rules, and per-element array validation.
- **WHEN:** Validating multi-field business payloads, dropdown selections, JSON objects, or arrays of nested objects.
- **WHY:** Individually well-typed values can violate cross-field business invariants (e.g., booking end date preceding start date), inject unexpected object fields, or smuggle unvalidated values via drop-down parameters or nested array elements.
- **PROOF:** OWASP Input Validation Cheat Sheet (citing CWE-20) requires validating both syntax and semantics (e.g., end date after start date), exact membership for fixed choices including dropdowns, object allowed/required/null rules, and array min/max counts plus validation of every nested item. ([source](https://github.com/OWASP/CheatSheetSeries/blob/master/cheatsheets/Input_Validation_Cheat_Sheet.md))

### `SEC-054` — isa_side_channel_fuzzing (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** Do NOT rely solely on manual expert auditing to enumerate microarchitectural timing side channels on Intel and AMD CPUs.
- **WHEN:** Auditing x86-64 processors (Intel and AMD) for novel timing side channels and Spectre-compatible transient covert encodings.
- **WHY:** Manual analysis cannot exhaustively reason over combinatorial interactions across large CPU ISAs, leaving multi-instruction timing anomalies (such as non-temporal load conflicts and non-memory covert channels) hidden until exposed by automated instruction-sequence triple fuzzing.
- **PROOF:** In 'Osiris: Automated Discovery of Microarchitectural Side Channels' (arXiv:2106.03470v1), automated fuzzing of instruction-sequence triples derived from a machine-readable CPU ISA specification uncovered four novel timing-based side channels on Intel and AMD CPUs that manual discovery had missed. ([source](http://arxiv.org/abs/2106.03470v1))

### `SEC-284` — vulnerability_disclosure_opsec (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER store details of unpatched or undisclosed product vulnerabilities on the same engineering knowledge management platform as general source development.
- **WHEN:** When engineering teams track pre-disclosure vulnerability research, patches, or security advisories alongside internal product development environments.
- **WHY:** A threat actor maintaining long-term persistent access to the product development network and engineering wiki exfiltrates both source code and pre-patch vulnerability documentation simultaneously, handing adversaries ready-made exploit targets before fixes ship.
- **PROOF:** F5, Inc. (FFIV) Form 8-K (filed 2025-10-15): a nation-state actor maintained long-term persistent access to the BIG-IP product development environment and engineering knowledge management platform, exfiltrating BIG-IP source code and information about undisclosed vulnerabilities under active work. ([source](https://www.sec.gov/Archives/edgar/data/1048695/000104869525000149/ffiv-20251015.htm))

### `SEC-285` — engineering_data_segregation (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER store customer-specific production configurations or implementation architectures inside internal engineering wikis or knowledge management systems.
- **WHEN:** When support, field engineering, or R&D teams document customer deployments for troubleshooting outside hardened CRM or support-case vaults.
- **WHY:** Even when CRM, financial, and support-case systems remain completely uncompromised, persistent access to lower-tier engineering knowledge platforms exposes bespoke customer topologies and implementation details to external adversaries.
- **PROOF:** F5, Inc. (FFIV) Form 8-K (filed 2025-10-15): despite zero evidence of compromise to CRM, financial, support case management, or iHealth systems, files exfiltrated from F5's engineering knowledge management platform exposed configuration or implementation details for a subset of customers. ([source](https://www.sec.gov/Archives/edgar/data/1048695/000104869525000149/ffiv-20251015.htm))

### `SEC-286` — persistent_apt_containment (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT treat uncompromised CI/CD build pipelines or absence of source-code tampering as evidence that an APT intrusion caused no downstream customer exposure.
- **WHEN:** When investigating long-term persistent access inside software-vendor development networks and triaging customer notification obligations.
- **WHY:** Nation-state actors can conduct silent read-only espionage over months without modifying a single commit or build artifact, harvesting proprietary source code, undisclosed vulnerability records, and customer configurations while supply-chain integrity checks remain clean.
- **PROOF:** F5, Inc. (FFIV) Form 8-K (filed 2025-10-15): independent cybersecurity reviews validated no modification to F5's source code or build and release pipelines, yet persistent read access still exfiltrated BIG-IP source code, undisclosed bug data, and customer implementation files. ([source](https://www.sec.gov/Archives/edgar/data/1048695/000104869525000149/ffiv-20251015.htm))

### `SEC-288` — third_party_saas_resilience (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT assume third-party SaaS incident recovery is complete when primary DMS/CRM login access returns while downstream integrations remain unverified.
- **WHEN:** When enterprise revenue workflows depend on a core multi-module SaaS platform (DMS, CRM, inventory, leads) and third-party API integrations.
- **WHY:** Even after primary portal access is restored, broken lead-management modules, inventory feeds, and third-party application integrations prolong operational degradation for weeks, compounding revenue loss and manual transaction overhead across locations.
- **PROOF:** Sonic Automotive, Inc. (SAH) Form 8-K/A (filed 2024-08-05): following the June 19, 2024 CDK Global cyberattack, even after DMS and CRM access returned, broken customer-lead apps, inventory management apps, and third-party integrations disrupted operations throughout July and cut Q2 GAAP diluted EPS by ~$0.64 (vs. $1.18 reported). ([source](https://www.sec.gov/Archives/edgar/data/1043509/000104350924000063/sah-20240705.htm))

### `SEC-289` — it_ot_segmentation (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER couple global manufacturing, sterilization, and distribution-center fulfillment to a shared corporate IT network plane without locally autonomous fallback.
- **WHEN:** When operating multi-site physical manufacturing, medical sterilization, and high-volume order fulfillment dependent on centralized operating applications.
- **WHY:** A single corporate IT intrusion or containment network outage simultaneously blinds factory scheduling, sterilization operations, and order-shipping workflows worldwide, causing multi-week supply disruptions severe enough to break quarterly and full-year financial guidance.
- **PROOF:** Boston Scientific Corp (BSX) Form 8-K (filed 2026-09-08): the August 25, 2026 IT network outage blocked operating systems and business applications, halting manufacturing, sterilization, and customer order shipping globally and forcing BSX to warn it is unlikely to meet Q3 and full-year 2026 net sales growth and adjusted EPS guidance. ([source](https://www.sec.gov/Archives/edgar/data/885725/000088572526000059/bsx-20260907.htm))

### `SEC-291` — containment_business_continuity (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER rely on ad-hoc offline workarounds and emergency Internet isolation as a non-material containment posture for reporting-dependent business applications.
- **WHEN:** When incident response requires severing Internet connectivity and shutting down internal servers to evict an unauthorized third party.
- **WHY:** Even when manual offline workarounds sustain certain physical operations, prolonged loss of interconnected business applications and financial/operating reporting systems accumulates operational friction that crosses into material business disruption within weeks.
- **PROOF:** Crimson Wine Group, Ltd (CWGL) Form 8-K/A (filed 2024-07-25): after initially being unable to assess materiality on July 5, CWGL determined on July 25 that shutting down systems to isolate operations from the Internet and losing access to financial/operating reporting apps likely had a material impact despite offline workarounds. ([source](https://www.sec.gov/Archives/edgar/data/1562151/000156215124000032/cwgl-20240725.htm))

### `SEC-292` — recovery_time_objective (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT assume restricting a breached IT environment to "essential business operations" ensures rapid restoration of financial and operating reporting systems.
- **WHEN:** When recovering from file-encryption ransomware where forensic containment restricts IT access while systems are rebuilt.
- **WHY:** Forensic investigation, credential hardening, and clean restoration create a multi-week recovery tail where secondary corporate applications—especially financial close and operating reporting pipelines—remain inaccessible long after initial triage.
- **PROOF:** ENGlobal Corp (ENGC) Form 8-K/A (filed 2025-01-27): after detecting data-file encryption on November 25, 2024 and restricting IT access to contain the breach, ENGlobal lost access to business applications supporting corporate functions and financial/operating reporting for approximately six weeks. ([source](https://www.sec.gov/Archives/edgar/data/933738/000165495425000798/eng_8ka.htm))

### `SEC-294` — logistics_peripheral_resilience (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT omit auxiliary fulfillment workflows like billing and shipping-label generation from isolated immutable backup and continuity drills.
- **WHEN:** When designing ransomware recovery plans focused primarily on core ERP databases or manufacturing floor uptime.
- **WHY:** Modern intrusions steal and destroy data rather than merely encrypting it, and losing auxiliary billing or label-making systems stalls customer deliveries and creates prolonged forensic PII-triage liability even when core operations continue.
- **PROOF:** UFP Technologies, Inc. (UFPT) Form 8-K (filed 2026-02-24): the Feb 14, 2026 cyber incident stole or destroyed company data and impaired billing and label making for customer deliveries across many IT systems, requiring contingency plan execution even though overall operations continued. ([source](https://www.sec.gov/Archives/edgar/data/914156/000162828026011152/ufpt-20260219.htm))

### `SEC-300` — sec_materiality_and_cost_accounting (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER classify a contained ransomware outage as financially immaterial solely because zero customer revenue was lost during downtime.
- **WHEN:** Evaluating SEC Form 8-K Item 1.05 financial materiality for an issuer after external incident response and system restoration complete.
- **WHY:** Third-party forensic investigation, remediation, and IT restoration expenses hit operating expenses immediately in the quarter incurred and can independently create a material impact on financial condition and results of operations even with zero lost sales.
- **PROOF:** Data I/O Corporation Form 8-K (2025-09-10): despite reporting that no revenue appeared lost from its August 16, 2025 ransomware incident, Data I/O estimated $388,000 in Q3 2025 remediation, restoration, and investigation expenses likely to materially impact financial condition and results of operations. ([source](https://www.sec.gov/Archives/edgar/data/351998/000165495425010613/daio_8k.htm))

### `SEC-302` — cyber_liquidity_and_debt_covenants (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER size cyber incident working-capital reserves assuming cash inflows resume on the same schedule as front-line product production and delivery.
- **WHEN:** Recovering from a network-wide ransomware encryption event in a leveraged enterprise reliant on automated back-office billing and collections.
- **WHY:** Even after primary production and distribution restart, multi-week delays in restoring automated client billing, collections, and vendor payments starve short-term liquidity while insurance reimbursements lag retainers, forcing emergency lender and landlord payment waivers to fund remediation.
- **PROOF:** Lee Enterprises, Inc. Form 8-K (2025-03-06): over a month after its February 3, 2025 attack, production had resumed while client billing, collections, and vendor payments remained delayed, forcing Lee to obtain March 2025 interest and lease waivers from sole lender BH Finance LLC and BH Media Group. ([source](https://www.sec.gov/Archives/edgar/data/58361/000162828025010944/lee-20250212.htm))

### `SEC-303` — forensic_pii_discovery_latency (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT promise customers, regulators, or investors a definitive PII exposure determination on the same timeline as core application recovery.
- **WHEN:** Responding to a combined encryption-and-exfiltration attack where threat actors removed files prior to containment.
- **WHY:** Restoring encrypted production systems takes priority to resume operations, whereas file-level forensic inspection to determine whether exfiltrated archives contain personally identifiable information requires weeks of analysis after operational recovery.
- **PROOF:** Lee Enterprises, Inc. Form 8-K (2025-03-06): by March 6, 2025—over four weeks after the February 3, 2025 encryption and exfiltration attack—all products were being produced and distributed, yet forensic analysis of whether PII was taken still required several additional weeks. ([source](https://www.sec.gov/Archives/edgar/data/58361/000162828025010944/lee-20250212.htm))

### `SEC-307` — regulatory_disclosure_and_materiality (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT treat an initial expectation of immateriality for the current quarter as a permanent safe harbor while exfiltrated files remain unreviewed.
- **WHEN:** Filing an initial SEC Form 8-K Item 1.05 within days of a ransomware incident where preliminary forensics indicate files were taken.
- **WHY:** Prior closed-quarter results remain insulated and near-term disruption may look contained, yet unreviewed exfiltrated files can trigger statutory individual and regulatory notifications and reverse the company's materiality determination later.
- **PROOF:** Sensata Technologies Holding plc Form 8-K (2025-04-09): despite expecting Q1 2025 results within or above guidance and initially not expecting material Q2 2025 impact, Sensata disclosed that ongoing review of taken files could trigger individual/regulatory notifications and a future materiality determination. ([source](https://www.sec.gov/Archives/edgar/data/1477294/000147729425000047/st-20250406.htm))

### `SEC-308` — regulatory_notification_timing (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER delay notifying federal, state, and consumer-protection regulators until forensic investigators produce conclusive root-cause evidence.
- **WHEN:** Experiencing a material operational cyber outage affecting manufacturing, shipping, and back-office systems under statutory notice regimes.
- **WHY:** Initial forensic triage frequently yields no conclusive evidence during the first week of an outage, whereas statutory law-enforcement and consumer-protection notification clocks run independently and expose the company to compliance penalties if delayed.
- **PROOF:** National Presto Industries, Inc. Form 8-K (2025-03-06): five days after its March 1, 2025 cyber outage, despite identifying no conclusive forensic evidence yet, the company had already notified law enforcement and initiated federal, state, and consumer-protection regulatory notices. ([source](https://www.sec.gov/Archives/edgar/data/80172/000143774925006475/npk20250306_8k.htm))

### `SEC-324` — engineer_home_network_attack_surface (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER run unpatched, internet-facing consumer or hobby services (such as a personal Plex server) on a home network used by privileged engineers.
- **WHEN:** When an engineer with production cloud credentials works remotely or shares a home LAN with personal self-hosted servers.
- **WHY:** An unpatched self-hosted server exposes a direct initial entry point into the home LAN, allowing attackers to pivot laterally onto the engineer's workstation and harvest or hijack production access.
- **PROOF:** HN practitioner dogman144 in "Show HN: Tracecat – Open-source security alert automation / SOAR alternative" detailing how the LastPass threat actor entered via a DevOps engineer's unpatched personal Plex server and pivoted to production. ([source](https://news.ycombinator.com/item?id=39819458))

### `SEC-341` — elevator_independent_service_override (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER assume locked-out or badge-restricted elevator floors protect sensitive zones like data centers if Independent Service mode can be activated in the cab without restriction.
- **WHEN:** When securing restricted building floors (e.g., data centers) served by shared passenger elevators with Independent Service switches.
- **WHY:** Activating Independent Service pulls the cab out of group dispatch, stops it from answering hall calls, and commonly overrides floor lockouts—allowing an intruder to stage inside the cab for hours and drive straight to restricted floors.
- **PROOF:** Deviant Ollam (SecTor 2014, "Elevator Hacking") recounts wheeling an office chair into an elevator on Independent Service, charging his phone for four hours until staff left, and riding straight to the data center floor. ([source](https://www.youtube.com/watch?v=QM13-o1Fcxc))

### `SEC-344` — under_door_and_rex_bypass (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER rely on interior-only Request-to-Exit (REX) sensors or unblocked door bottom gaps to secure locked office or bank-style doors against physical entry.
- **WHEN:** When securing interior offices, glass-front commercial doors, or access-controlled suites with motion-triggered REX egress.
- **WHY:** An attacker can slide an under-door tool beneath a locked office door to pop the interior latch in seconds, or trigger an exposed interior REX sensor from outside the door to unlock the electronic strike immediately.
- **PROOF:** Deviant Ollam (SANS ICS Summit 2018, "You’re Probably Not Red Teaming") shows live video of popping a locked office door via an under-door tool and unlocking a bank door from outside by triggering its interior REX sensor. ([source](https://www.youtube.com/watch?v=S75Fti-7Y9Q))

### `SEC-347` — door_latch_anti_thrust_hardware (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER install standard spring-latch doors without properly engaging anti-thrust (anti-loid / deadlatch) hardware on server rooms, pumping facilities, or secure perimeters.
- **WHEN:** When specifying, installing, or inspecting door hardware on critical utility buildings and server rooms.
- **WHY:** Without a functioning anti-thrust plunger blocked against the strike plate, an attacker does not even need lockpicks—a scrap piece of plastic trash or shim slips the latch open silently in seconds.
- **PROOF:** Deviant Ollam (SANS ICS Summit 2018, "You’re Probably Not Red Teaming") shows slipping an outside perimeter latch at a water pumping facility and breaching a server room door using a piece of plastic trash. ([source](https://www.youtube.com/watch?v=S75Fti-7Y9Q))

### `SEC-348` — pacs_reader_tamper_monitoring (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER leave tamper switches unwired or unmonitored on access-control badge readers protecting server rooms or other critical doors.
- **WHEN:** When installing or commissioning electronic badge credential readers on sensitive interior or perimeter doors.
- **WHY:** Because reader tamper circuits are almost never hooked up, an attacker can remove the reader silently, wire in a Wi-Fi sniffer readable from ~50 yards away, and later dump and replay captured badge credentials.
- **PROOF:** Deviant Ollam (SANS ICS Summit 2018, "You’re Probably Not Red Teaming") shows dismounting a server room credential reader with no alarm triggered to attach a Wi-Fi badge sniffer operable from 50 yards away. ([source](https://www.youtube.com/watch?v=S75Fti-7Y9Q))

### `SEC-366` — outward_swinging_door_hinge_security (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER deploy outward-swinging secured doors with removable hinge pins unless security hinges or stud-pin screws anchor the door leaf to the frame.
- **WHEN:** Securing exterior or restricted doors whose hinge barrels sit on the unsecure attack side of the closed door.
- **WHY:** No matter how many deadbolts or high-security locks protect the latch edge, an attacker can tap out exposed non-captive hinge pins with a nail or punch and lift the entire door out of the frame unless interlocking hinge studs hold the leaf captive.
- **PROOF:** DeviantOllam on freeCodeCamp Talks ("Tactics of Physical Pen Testers"), describing knocking hinge pins out to walk locked doors out of their frames and demonstrating how an interlocking security hinge peg or a $2 replacement security screw blocks that attack without rehanging the door. ([source](https://www.youtube.com/watch?v=VJ4FDOw9NcI))

### `SEC-367` — latch_guard_and_deadlatch_installation (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT rely on an exterior latch-guard plate to stop latch-slipping if the door uses a plain spring latch or an improperly fitted deadlatch.
- **WHEN:** Hardening critical utility or facility doors against hook, shim, and wire latch-retraction attacks.
- **WHY:** A guard plate only blocks direct straight-line hook access; an attacker can bend and snake a rigid piece of wire around the cover plate to catch and retract any latch that is not properly deadlocked.
- **PROOF:** DeviantOllam on freeCodeCamp Talks ("Tactics of Physical Pen Testers"), showing footage of slipping a locked water-treatment chlorination prep room door and bypassing a large latch-guard plate by snaking a stiff wire around the plate to retract the un-deadlocked latch. ([source](https://www.youtube.com/watch?v=VJ4FDOw9NcI))

### `SEC-368` — deadlatch_plunger_door_fitment (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER allow the deadlatch plunger (guard bolt) to fall into the strike plate cutout alongside the main latch bolt.
- **WHEN:** Hanging doors, installing strike plates, or auditing commercial doors equipped with deadlatch hardware.
- **WHY:** A deadlatch only locks the main bolt against shimming, hooking, or slipping when the strike plate holds the secondary guard-bolt plunger depressed into the door edge; if door misfit or an oversized strike hole lets the plunger pop out, the deadlock fails completely.
- **PROOF:** DeviantOllam on freeCodeCamp Talks ("Tactics of Physical Pen Testers"), explaining how poor door fitment and improper strike-plate alignment prevent the guard bolt from depressing, allowing a $5 hook or wire to slip supposedly deadlatched commercial doors. ([source](https://www.youtube.com/watch?v=VJ4FDOw9NcI))

### `SEC-369` — electric_strike_deadlatch_integration (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER install universal oversized electric strike plates (such as the JP41) with large cutouts on access-controlled latched doors.
- **WHEN:** When retrofitting card-reader access control with solenoid-powered electric strikes onto existing commercial doors.
- **WHY:** A standard latch only deadlocks when its secondary deadlatch plunger stays compressed against the strike plate face; an oversized strike cutout lets the plunger fall into the hole alongside the latch, leaving the latch live so a $4 traveler hook or piece of plastic pops the door open.
- **PROOF:** Deviant Ollam (freeCodeCamp Talks / SANS Offensive Operations) describes integrators recommending the "JP41" oversized electric strike plate for universal fitment, and demonstrates bypassing such access-controlled doors in seconds using a $4–$5 hook or small piece of plastic. ([source](https://www.youtube.com/watch?v=VJ4FDOw9NcI))

### `SEC-370` — door_fitment_deadlatch_alignment (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER sign off on a locked door installation without verifying that closing the door depresses the small deadlatch plunger against the strike plate.
- **WHEN:** When hanging commercial doors, adjusting frame tolerances, or auditing high-value facility perimeter and mechanical-room locks.
- **WHY:** If poor door fitment or frame alignment prevents the strike plate from holding the deadlatch plunger recessed, the main latch never deadlocks regardless of cylinder quality, allowing an intruder to push or pull the latch clear with a traveler hook, shrum tool, or chopped-down slim jim.
- **PROOF:** Deviant Ollam (SANS Offensive Operations webcast) demonstrates slipping the latch on a locked water-company facility door with a quality lock using a $4 Carolina roller / traveler hook because improper door fitment left the deadlatch unengaged. ([source](https://www.youtube.com/watch?v=raBMFqZRB0s))

### `SEC-371` — door_latch_guard_plate_hardening (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT rely on an exterior metal latch-guard plate to prevent latch-slipping attacks when the underlying deadlatch fails to engage.
- **WHEN:** When attempting to harden outward-swinging commercial doors that suffer from loose jamb clearances or misaligned strike plates.
- **WHY:** A protective cover plate only blocks straight-on tool entry at the door gap; an attacker can still snake a heavy bent wire behind the plate to grab or push an un-deadlocked latch out of the strike, popping the door open.
- **PROOF:** Deviant Ollam (SANS Offensive Operations webcast) demonstrates feeding a heavy piece of wire behind a large protective door plate and popping the locked door open because the latch itself was never deadlocked. ([source](https://www.youtube.com/watch?v=raBMFqZRB0s))

### `SEC-372` — egress_crash_bar_astragal_hardening (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER treat rubber or brush weather stripping as a security barrier on doors equipped with interior crash bars or exit paddles.
- **WHEN:** When securing double doors or storefront egress doors where meeting stiles or jambs rely solely on flexible weather seals.
- **WHY:** Flexible rubber or brush weather stripping yields effortlessly to a bent rod or reinforced reach-through tool—unlike a solid metal plate or movable metal astragal—allowing an attacker outside to strike the crash bar or exit paddle and open the door immediately.
- **PROOF:** Deviant Ollam and Core Group teammate Robert (freeCodeCamp Talks / SANS Offensive Operations) demonstrate slipping reinforced bent rods past flexible weather stripping on double doors to hit interior crash bars and pop the doors open. ([source](https://www.youtube.com/watch?v=VJ4FDOw9NcI))

### `SEC-373` — glass_door_exit_paddle_sightlines (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER pair clear glass doors with unshielded interior exit paddles when exterior gaps permit reach-through tools to enter.
- **WHEN:** When configuring storefront or commercial glass egress doors that have exit paddles instead of full-width crash bars and unsealed perimeter gaps.
- **WHY:** Although exit paddles present a much smaller target than crash bars and are difficult to hit blindly in the dark on opaque doors, transparent glass gives an attacker outside a clear visual sightline to steer a bent rod directly onto the paddle.
- **PROOF:** Deviant Ollam (freeCodeCamp Talks) contrasts low-light blind reach-through attempts with glass-door targets, showing that glass doors make hitting small interior exit paddles trivial because the operator can see exactly what the tool is touching. ([source](https://www.youtube.com/watch?v=VJ4FDOw9NcI))

### `SEC-374` — frameless_glass_door_deadbolt_security (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT rely on an interior thumb-turn deadbolt to secure frameless glass doors or any door assembly with a half-inch perimeter gap.
- **WHEN:** When securing office or retail frameless glass doors where fire and egress codes mandate an interior thumb-turn deadbolt rather than a double-cylinder keyway.
- **WHY:** Open gaps between frameless glass panels allow a braided-cable thumb-turn flipper tool to be threaded from outside, slipped over the interior thumb-turn knob, and twisted to retract the deadbolt cleanly without touching the keyway.
- **PROOF:** Deviant Ollam (freeCodeCamp Talks / SANS Offensive Operations) demonstrates bypassing a classic California frameless glass office door with a half-inch gap by feeding a braided-cable thumb-turn flipper through the gap and rotating the interior deadbolt knob. ([source](https://www.youtube.com/watch?v=VJ4FDOw9NcI))

### `SEC-375` — outswing_door_hinge_hardening (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER install outward-swinging secured doors with exposed exterior hinge pins unless interlocking security hinges or jam-pin screws (such as JP12) are installed.
- **WHEN:** When securing outward-opening perimeter, server-room, or facility doors whose hinges sit on the external attack side.
- **WHY:** Regardless of how many heavy-duty locks secure the latch side, an attacker can tap out the exposed hinge pins with a nail or pin tool and walk the hinge side of the door straight out of its frame; only interlocking peg-and-hole hinges or jam-pin screws lock the door leaf to the jamb.
- **PROOF:** Deviant Ollam (SANS Offensive Operations / Wild West Hackin' Fest) shows knocking exposed hinge pins out with a nail or finger-guard tool to walk doors out of frames, and specifies interlocking security hinges or Major Manufacturing JP12 jam-pin screws as the fix. ([source](https://www.youtube.com/watch?v=raBMFqZRB0s))

### `SEC-376` — electronic_access_rex_sensor_hardening (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER mount an unshielded passive thermal or PIR request-to-exit (REX) sensor where door gaps allow cold gas or warm vapor from outside to reach its field of view.
- **WHEN:** When deploying badge-in, free-exit electronic strikes or magnetic locks controlled by an overhead interior passive infrared REX sensor.
- **WHY:** Standard PIR REX sensors trip on sudden temperature changes rather than true human presence, so inverting a compressed-air duster (boiling off cold R134A or isobutane) or blowing an e-cigarette vapor cloud through the door gap triggers the sensor and drops the electric strike or mag lock from outside.
- **PROOF:** Deviant Ollam, Babak Javadi, and Dave (freeCodeCamp Talks / SANS Offensive Operations) demonstrate unlocking badge-controlled doors from the outside by spraying inverted duster cans (R134A/isobutane) or blowing sub-ohm vape clouds through door gaps to trip overhead PIR REX sensors. ([source](https://www.youtube.com/watch?v=raBMFqZRB0s))

### `SEC-382` — dead_latch_engagement (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT allow a door's dead latch plunger (guard bolt) to pop into the strike plate cutout instead of remaining depressed against the strike plate face.
- **WHEN:** Installing or inspecting spring-latch doors in secured rooms such as water treatment chlorination facilities.
- **WHY:** When the guard bolt is not held depressed by the strike plate, the internal deadlocking mechanism never engages, allowing an attacker to slip the unlocked latch in seconds with a $5 hook tool without picking the lock.
- **PROOF:** Wild West Hackin' Fest ("I'll Let Myself In: Tactics of Physical Pen Testers", part 2): live footage of a locked water treatment chlorination room bypassed with a $5 latch-slipping hook because the dead latch plunger was not held back by the strike plate. ([source](https://www.youtube.com/watch?v=rnmcRTnTNC8))

### `SEC-383` — latch_guard_plate_bypass (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT rely on an exterior bolt-on latch guard plate to stop latch-slipping attacks when the underlying door latch lacks a properly seated dead latch.
- **WHEN:** Securing a commercial door where a metal cover plate blocks straight-line hook access to the latch.
- **WHY:** A latch guard plate only blocks direct frontal contact with a short hook; if the latch is not deadlocked by a depressed guard bolt, an attacker simply routes a long stiff piece of wire around the plate to retract the spring latch.
- **PROOF:** Wild West Hackin' Fest ("I'll Let Myself In: Tactics of Physical Pen Testers", part 2): demonstration showing a door with a large latch cover plate blocking a standard hook still being opened using a long piece of wire routed around the plate. ([source](https://www.youtube.com/watch?v=rnmcRTnTNC8))

### `SEC-384` — electric_strike_plate_sizing (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT allow access-control integrators to retrofit card-reader doors with oversized universal electric strike plates such as the JP 41 that feature an extra-wide cutout.
- **WHEN:** Installing solenoid-powered electric strikes onto existing badge-access doors across varied frame tolerances.
- **WHY:** Integrators pick oversized strikes like the JP 41 so any door latches without adjustment, but the huge cutout lets the dead latch plunger drop into the hole alongside the latch, defeating deadlocking and exposing the door to a $5 hook.
- **PROOF:** Wild West Hackin' Fest ("I'll Let Myself In: Tactics of Physical Pen Testers", part 3): practitioner calls out integrators who standardize on the JP 41 electric strike for easy universal fitment, showing it undermines door security. ([source](https://www.youtube.com/watch?v=rnmcRTnTNC8))

### `SEC-385` — lock_cylinder_vs_door_fitment (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT spend security budget on high-security lock cylinders while leaving poor door fitment and un-deadlocked latch gaps unresolved.
- **WHEN:** Protecting critical infrastructure rooms such as municipal water treatment and chlorination areas with upgraded keyways.
- **WHY:** Even a skilled lockpicker will skip picking a difficult cylinder entirely if bad door fitment leaves enough gap and latch play to pop the door open in seconds using a $5 latch-slipping hook.
- **PROOF:** Wild West Hackin' Fest ("I'll Let Myself In: Tactics of Physical Pen Testers", part 3): footage at a second water facility where a capable lockpicker skips picking a high-quality lock cylinder and enters with a $5 hook due to bad door fitment. ([source](https://www.youtube.com/watch?v=rnmcRTnTNC8))

### `SEC-386` — weatherstripping_security_illusion (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT treat rubber or brush weatherstripping in a door gap as a security barrier instead of installing a solid plate or movable metal astragal.
- **WHEN:** Securing commercial double doors or single doors that have interior panic hardware adjacent to perimeter gaps.
- **WHY:** Soft rubber and brush sweeps deform immediately under light tool pressure, allowing an attacker to slip a bent rod straight through the gap and strike the interior crash bar to unlock the door.
- **PROOF:** Wild West Hackin' Fest ("I'll Let Myself In: Tactics of Physical Pen Testers", part 3): live reach-through bypass showing a bent rod slipped straight past rubber/brush weatherstripping to smack an interior crash bar. ([source](https://www.youtube.com/watch?v=rnmcRTnTNC8))

### `SEC-387` — crash_bar_and_exit_paddle_gaps (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT leave interior crash bars or compact exit paddles unprotected behind glass doors or unshielded door gaps without a rigid astragal or reach shield.
- **WHEN:** Securing exterior commercial doors—especially glass entry doors—equipped with interior push bars or smaller exit paddles.
- **WHY:** Glass doors give attackers a clear line of sight to align a reinforced reach tool through the unshielded gap and deliver enough impact force to actuate even small exit paddles or full crash bars.
- **PROOF:** Wild West Hackin' Fest ("I'll Let Myself In: Tactics of Physical Pen Testers", part 3): video of team member Robert reaching through a door gap with a reinforced tool to actuate even a smaller exit paddle target behind glass. ([source](https://www.youtube.com/watch?v=rnmcRTnTNC8))

### `SEC-389` — frameless_glass_thumb_turns (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT rely on an interior deadbolt thumb turn as the sole perimeter lock on frameless glass doors that have wide unsealed gaps such as 0.5-inch seams.
- **WHEN:** Securing California-style commercial offices built with frameless glass entry doors at night when no staff are present.
- **WHY:** A 0.5-inch gap between frameless glass panels lets an attacker insert a specialized thumb-turn flipper tool from outside, visually align it through the glass, and rotate even tiny interior thumb-turn knobs open.
- **PROOF:** Wild West Hackin' Fest ("I'll Let Myself In: Tactics of Physical Pen Testers", parts 3 & 4): live bypass on a California office building with frameless glass doors and a half-inch gap using a thumb-turn flipper tool to rotate a tiny knob. ([source](https://www.youtube.com/watch?v=rnmcRTnTNC8))

### `SEC-390` — rex_sensor_thermal_exposure (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT install passive thermal Request-to-Exit (REX) sensors on badge-in, free-exit electronic doors without sealing door gaps against externally injected thermal plumes.
- **WHEN:** Configuring electronic access-control doors with electromagnetic or solenoid locks that automatically unlock upon interior motion or heat detection.
- **WHY:** Passive infrared REX sensors detect rapid temperature changes rather than human identity, so blowing cold R-134a duster gas, warm sub-ohm vape clouds, or even warm liquid through the door gap trips the sensor and releases the lock.
- **PROOF:** Wild West Hackin' Fest ("I'll Let Myself In: Tactics of Physical Pen Testers", part 4): live demonstrations unlocking badge-access doors using inverted R-134a duster gas, Dave and Ben Tenn's sub-ohm vape cloud, and warm spit from a bar drink. ([source](https://www.youtube.com/watch?v=rnmcRTnTNC8))

### `SEC-455` — c2pa_provenance (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER evaluate C2PA cryptographic manifest signatures independently of pixel-level AI watermark detection results.
- **WHEN:** Designing media verification pipelines that combine C2PA content credentials with invisible generative AI watermarks.
- **WHY:** C2PA permits a subsequent 'c2pa.edited' manifest to omit the 'digitalSourceType' assertion ('trainedAlgorithmicMedia') without invalidating the signature chain. Because C2PA and watermark detectors verify independently without cross-layer conditioning, an asset can carry a valid 'human-edited' credential over AI-generated pixels.
- **PROOF:** Nemecek et al. (arXiv:2603.02378v2, 2026) demonstrated this 'Integrity Clash' via metadata washing across 3,500 test images, showing a single permitted field omission produces cryptographically valid human-authored manifests on AI-watermarked pixels. ([source](https://arxiv.org/html/2603.02378v2))

### `SEC-516` — static_analysis_coverage (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER mark an uninspected binary image file as completely analyzed in the inspection ledger merely because its markdown reference was waived as passive documentation.
- **WHEN:** When waiving reference findings on passive documentation images such as PNG, JPEG, or BMP assets referenced via captions or Markdown image links.
- **WHY:** Conflating reference-role admission with payload inspection falsely reports full scan completeness (is_complete=True) over opaque binary blobs that were never parsed, hiding trailing payloads, chmod +x executable bits, or uninspected bytes behind a green report.
- **PROOF:** tests/nodes/test_passive_documentation_images.py (test_native_graph_keeps_image_coverage_separate_from_reference_findings) asserts that even when passive caption or rendered roles suppress AE1 and yield empty issues, analysis_completeness.status remains 'partial' with is_complete=False, and trailing payloads or 0o755 permissions still trigger AE1. ([source](https://github.com/NVIDIA/SkillSpector/blob/main/tests/nodes/test_passive_documentation_images.py))

### `SEC-517` — markdown_reference_validation (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER treat generic quoted paths, code blocks, HTML comments, or lines with trailing shell operators as passive documentation image waivers.
- **WHEN:** When resolving passive documentation asset captions in Markdown skill files to exempt benign image references from active-execution findings.
- **WHY:** Loose caption matching lets attackers smuggle executable commands via trailing chaining ('Asset: `a.png` && sh a.png'), hide references inside fenced/indented code blocks, HTML comments, or unclosed backtick spans, or pair mismatched/doubled backticks to spoof passive provenance.
- **PROOF:** tests/test_documentation_image_references.py rejects 'Run `assets/diagram.png`.', 'Asset: `assets/diagram.png` && sh assets/diagram.png', 'sh -c \'Asset: `assets/diagram.png`.\'', fenced/indented code blocks, HTML comments/tags, and unclosed backticks, requiring exact line, column, and source_sha256 provenance. ([source](https://github.com/NVIDIA/SkillSpector/blob/main/tests/test_documentation_image_references.py))

### `SEC-518` — python_ast_taint_ownership (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER unconditionally exempt Python docstrings from shell or injection scanning, nor require a whole-module no-reflection proof when a docstring is provably unread.
- **WHEN:** When analyzing Python modules whose docstrings or discarded bare-string statements contain backticks that could cross into raw shell-operand scans.
- **WHY:** Requiring a module-wide proof against reflection/shell sinks breaks completeness on ordinary modules using re.compile, getattr(re, 'I'), re.__name__, or super().__init__(), while blindly skipping all docstrings misses payloads smuggled via runtime __doc__ readbacks (direct, decorated, formatted, or cross-module).
- **PROOF:** tests/nodes/analyzers/test_python_docstring_backtick_ownership.py (#1396, #1270) verifies discarded bare-string statements and provably unread docstrings (via python_nonvalue_string_spans) complete cleanly even alongside re.compile/tarfile, while every direct, indirect, formatted, decorated, escaped, and cross-module docstring readback path stays partial. ([source](https://github.com/NVIDIA/SkillSpector/blob/main/tests/nodes/analyzers/test_python_docstring_backtick_ownership.py))

### `SEC-522` — yaml_policy_scanning (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER scan YAML detection rules (such as Semgrep rules) as flat shell or markdown text without assigning distinct scalar ownership to pattern selectors versus explanatory message prose.
- **WHEN:** When a static security scanner inspects repositories containing Semgrep or similar YAML rule files alongside Markdown skills and shell scripts.
- **WHY:** Pattern keys (pattern-regex, pattern-sources, pattern-sinks) legitimately contain unmatched quotes, backticks, '$(cat | jq ...)', and 'eval $...SINK' as query data, causing flat shell-operand scanners to hit static_parse_limit or false-positive on rule definitions while conflating taint queries with markdown advice.
- **PROOF:** tests/nodes/analyzers/test_semgrep_rule_ownership.py verifies via semgrep_rule_scalar_roles and yaml_source_spans that plain, JSON-quoted, and block (|-) pattern-regex scalars with quotes/backticks, UTF-8 comments ('# café'), and CRLF newlines map to 'pattern' vs 'message' owners and complete cleanly. ([source](https://github.com/NVIDIA/SkillSpector/blob/main/tests/nodes/analyzers/test_semgrep_rule_ownership.py))

### `SEC-523` — shell_make_disambiguation (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER strip markdown backticks by deleting characters or blindly equate Make '$(var)'/'$(func ...)' macros with POSIX shell command substitution.
- **WHEN:** When projecting Markdown documentation into shell-scannable text to distinguish documented Make variables and functions from executable shell command substitutions.
- **WHY:** Deleting backticks shifts character offsets and corrupts line/column spans of subsequent tokens, while treating benign Make expressions ($(CC), $(error), $(strip), $(if), $(foreach)) identically to shell $(...) triggers false positives or hides nested runtime-selected command substitutions like '$($(resolve_tool)/printf %s rm) -rf /'.
- **PROOF:** tests/nodes/analyzers/test_make_documentation_reconstruction.py asserts _markdown_shell_text replaces backticks 1-for-1 with spaces (content.replace('`', ' ')) preserving exact offsets of '$(error)' and '--extra-jflags', while distinguishing benign Make expressions from '$($(resolve_tool)/printf %s rm) -rf /'. ([source](https://github.com/NVIDIA/SkillSpector/blob/main/tests/nodes/analyzers/test_make_documentation_reconstruction.py))

### `SEC-532` — endpoint_recovery_coupling (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER deploy early-boot kernel-loaded files to full-disk-encrypted enterprise fleets without verified out-of-band escrow of BitLocker recovery keys and automated pre-boot fallback.
- **WHEN:** When operating kernel agents or boot-critical drivers across enterprise endpoints protected by TPM-bound full-disk encryption.
- **WHY:** Booting into WinPE or Safe Mode to remove a corrupted early-boot file invalidates TPM PCR measurements and triggers BitLocker recovery prompts; without centrally synced keys, remote recovery fails and every endpoint requires physical hands-on intervention.
- **PROOF:** CrowdStrike Channel File 291 RCA (July 19, 2024): Deleting C-00000291*.sys required booting into Safe Mode or WinPE, triggering BitLocker recovery key prompts across enterprise hosts whose keys were not cleanly synced to AD or Entra ID. ([source](https://www.crowdstrike.com/wp-content/uploads/2024/08/Channel-File-291-Incident-Root-Cause-Analysis-08.06.2024.pdf))

### `SEC-534` — credential_and_artifact_hygiene (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT ingest raw customer HTTP Archive (HAR) diagnostic files into support portals without mandatory automated secret/session-token scrubbing, nor permit personal browser profile sync on corporate endpoints.
- **WHEN:** When running customer support portals that collect browser network traces while support agents authenticate to privileged internal tooling.
- **WHY:** Customer-uploaded HAR files preserve live cookies and bearer tokens in plaintext, so a single service-account credential leaked via personal browser sync lets an attacker harvest active customer session tokens and hijack downstream tenants—especially if direct file-URL views bypass case audit logs.
- **PROOF:** Okta Oct 2023 Support Case Management Root Cause (Nov 2023): An employee saved a privileged service-account password into a personal Chrome profile on a work laptop; attackers accessed customer-uploaded HAR files containing live session tokens and hijacked sessions. ([source](https://sec.okta.com/articles/2023/11/unauthorized-access-oktas-support-case-management-system-root-cause/))

### `SEC-536` — endpoint_identity_isolation (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER permit employees to sign into personal browser profiles on corporate-managed endpoints that access production or support systems
- **WHEN:** When enforcing MDM and browser security policies on corporate-managed workstations
- **WHY:** Browser cloud sync silently replicates corporate passwords and session state out of MDM-controlled laptops onto unmanaged personal devices and consumer accounts, bypassing enterprise endpoint controls entirely.
- **PROOF:** Okta Nov 3, 2023 Root Cause postmortem: an employee signed into a personal Google profile in Chrome on an Okta-managed laptop, syncing a support-system service-account username and password to their personal Google account; its subsequent compromise enabled unauthorized access to files of 134 Okta customers from Sep 28 to Oct 17, 2023. ([source](https://sec.okta.com/articles/2023/11/unauthorized-access-oktas-support-case-management-system-root-cause/))

### `SEC-537` — session_token_hygiene (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER leave administrative IdP session tokens unbound to network location or accept unredacted HAR troubleshooting files into support queues
- **WHEN:** When designing IdP administrator session lifetimes, binding controls, and customer support diagnostic workflows
- **WHY:** HAR captures serialize raw Cookie and Authorization headers containing bearer tokens that already cleared FIDO/hardware MFA; without network/device token binding, replaying the cookie grants full admin sessions without re-authentication.
- **PROOF:** Cloudflare Oct 20, 2023 and Okta Nov 3, 2023 postmortems: attackers downloaded unredacted customer HTTP Archive (HAR) files from Okta's support portal and replayed embedded live session cookies to hijack 5 customer Okta tenants (including Cloudflare, 1Password, and BeyondTrust) despite hardware MFA being enforced at login. ([source](https://blog.cloudflare.com/how-cloudflare-mitigated-yet-another-okta-compromise/))

### `SEC-538` — ci_cd_secret_isolation (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER rely on login-time 2FA and at-rest encryption alone to protect CI/CD secrets on hosts where engineers hold standing token-minting privileges
- **WHEN:** When architecting production access controls and secret-store encryption for multi-tenant CI/CD platforms
- **WHY:** Session-cookie theft bypasses login 2FA, and at-rest database encryption offers zero protection once an attacker with standing production privileges can dump live decryption keys from running service memory.
- **PROOF:** CircleCI Jan 12, 2023 incident report (for Jan 4 disclosure): malware on an engineer's macOS laptop (Dec 16, 2022) evaded AV and stole a 2FA-backed SSO session cookie, letting attackers impersonate the engineer on Dec 19, mint prod access, and extract decryption keys from running process memory on Dec 22 to compromise encrypted customer env vars and OAuth/AWS tokens. ([source](https://circleci.com/blog/jan-4-2023-incident-report/))

### `SEC-544` — ci_cd_build_pipeline (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER trust source-repository commit integrity or compiler-warning cleanliness as proof that a CI/CD build server produced an untampered signed binary
- **WHEN:** When designing code-signing pipelines and verifying binary integrity for distributed enterprise software updates
- **WHY:** Transient pre-compile source swapping inside the build host's filesystem injects backdoors purely in memory/disk during compilation, yielding legitimately signed binaries whose Git commits and post-build working trees appear completely clean.
- **PROOF:** CrowdStrike Jan 11, 2021 SUNSPOT technical analysis: running on SolarWinds' build server as taskhostsvc.exe, SUNSPOT polled MsBuild.exe every second, verified target source MD5 (5f40b59ee2a9ac94ddb6ab9e3bd776ca), backed up InventoryManager.cs to .bk, atomically swapped in #pragma warning disable-wrapped SUNBURST code via MoveFileEx during compilation, and restored the clean source upon MsBuild exit, leaving zero Git trace or compiler warnings. ([source](https://www.crowdstrike.com/en-us/blog/sunspot-malware-technical-analysis/))

### `SEC-545` — federated_identity_trust (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER allow on-premises identity-signing keys (such as AD FS token-signing certificates) to be managed or reached from general enterprise network-management appliances without isolated hardware boundaries
- **WHEN:** When federating on-premises Active Directory / AD FS identity providers with cloud SaaS tenants
- **WHY:** Under SAML federation, cloud providers implicitly trust any assertion signed by the on-prem IdP certificate; compromising the on-prem signing key via a third-party network monitor lets attackers mint arbitrary cloud admin sessions with zero cloud-side vulnerability.
- **PROOF:** Microsoft Jan 20, 2021 Solorigate deep dive: the trojanized SolarWinds.Orion.Core.BusinessLayer.dll update activated TEARDROP/RAINDROP in customer networks, enabling attackers to compromise on-premises AD FS signing certificates and forge Golden SAML tokens to impersonate any user into cloud SaaS services while bypassing MFA. ([source](https://www.microsoft.com/en-us/security/blog/2021/01/20/deep-dive-into-the-solorigate-second-stage-activation-from-sunburst-to-teardrop-and-raindrop/))

### `SEC-548` — vulnerability_management (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT deploy high-noise automated security scanners or CI-less private advisory forks onto resource-strapped OSS maintainers without impact triage.
- **WHEN:** Volunteer maintainers without security backgrounds manage upstream dependency alerts and private vulnerability disclosures under severe time constraints.
- **WHY:** False-positive alert floods and private security forks without CI runners break tests and induce triage fatigue, pushing overwhelmed maintainers to disable security features, blindly auto-merge untested fixes, or abandon maintenance.
- **PROOF:** Ayala et al. (arXiv:2409.07669v2, 2025) surveyed n=80 and interviewed n=22 GitHub Advisory Database maintainers (11 lone maintainers): scanner false-positive noise (L=24, I=10) and private forks lacking CI/CD drove PSF disabling, untested security PR merges, and maintainer departure. ([source](https://arxiv.org/html/2409.07669v2))

### `SEC-549` — maintainer_burnout_succession (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT grant commit, release-signing, or domain-DNS authority to a helpful contributor simply because third-party accounts pressure a burned-out sole maintainer.
- **WHEN:** An unpaid solo maintainer discloses health or bandwidth exhaustion on a mailing list while unfamiliar accounts agitate to elevate one active patch author.
- **WHY:** Patient adversaries pair multi-year benign contributions with coordinated sock-puppet harassment that weaponizes maintainer guilt over slow releases, coercing unvetted handover of release keys, fuzzing notifications, and project domains.
- **PROOF:** Russ Cox's XZ timeline (2024): between Oct 2021 and Mar 2024, "Jia Tan" built trust via clean patches while sock puppets "Jigar Kumar" and "Dennis Ens" pressured Lasse Collin after his June 8, 2022 mental-health note, gaining commit access (Dec 2022), release control (Mar 2023), and DNS control (Jan 2024). ([source](https://research.swtch.com/xz-timeline))

### `SEC-553` — package_registry_supply_chain (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT auto-install newly published dependency versions without a release-age cooldown or retain maintainer recovery tied to unmonitored email domains.
- **WHEN:** CI pipelines immediately resolve semver ranges upon registry publish or depend on dormant packages registered to personal maintainer domains.
- **WHY:** Zero-cooldown resolution lets stolen maintainer tokens propagate self-replicating worms faster than registry takedowns can react, while expired maintainer email domains allow attackers to re-register the domain and reset passwords on long-dormant packages.
- **PROOF:** wal.sh (2026) documents the May 2022 PyPI ctx takeover via an expired maintainer email domain (prompting PyPI domain-expiry unverification Aug 18, 2025) and the Sep 2025 Shai-Hulud npm worm via stolen tokens, driving release cooldowns in pnpm 10.16.0 (Sep 2025), npm 11.10.0 (Feb 2026), and Bundler 4.0.13 (Jun 2026). ([source](https://wal.sh/research/dependency-management-history/))

### `SEC-555` — idp_incident_containment (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT keep Okta or directory Sync servers online for operational continuity once an identity provider shows signs of Super Admin compromise.
- **WHEN:** Immediately after anomalous admin activity, unauthorized SSO sessions, or credential-sniffing indicators appear on IdP or directory sync hosts.
- **WHY:** When attackers already hold Super Admin access on IdP sync agents, they capture credentials and password changes live in transit; leaving sync infrastructure running to avoid customer disruption feeds newly rotated passwords straight to the adversary and delays the inevitable cold severance until after hypervisor encryption begins.
- **PROOF:** MGM Resorts SEC Form 8-K (Oct 5, 2023) & ALPHV statement via Univ. of Hawaii West Oahu (Nov 2023): ALPHV admitted sniffing passwords on MGM Okta servers; MGM's subsequent emergency shutdown of Okta Sync servers halted hotel/casino operations in September 2023, cutting occupancy from 93% to 88% and causing ~$100M Adjusted Property EBITDAR impact plus <$10M Q3 advisory fees. ([source](https://www.sec.gov/Archives/edgar/data/789570/000119312523251667/d461062d8k.htm))

### `SEC-557` — brandjacking_and_cross_registry_factory (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER rely on Levenshtein typosquatting filters or npm-only monitoring to detect state-sponsored malicious open-source packages.
- **WHEN:** When screening unfamiliar utility dependencies or relying on package-registry scanners across polyglot engineering environments.
- **WHY:** State-backed campaigns replaced crude misspellings with plausible ecosystem-adjacent "brandjacking" (suffix additions, version mimicry), maintainer account takeovers on mega-packages, and simultaneous "factory model" deployment into less-monitored registries like Go Modules, crates.io, and Packagist.
- **PROOF:** Sonatype Research (Jun 3, 2026) & CSA Research Note (Apr 9, 2026): only 9% of brandjacking packages rely on misspellings (favoring suffix addition like buffer-utilities and express-denv); UNC1069 ported >1,700 malicious packages across 5 registries (npm, PyPI, Go, crates.io, Packagist) and hijacked an axios maintainer on Mar 31, 2026 (~100M weekly downloads) to inject plain-crypto-js. ([source](https://www.sonatype.com/blog/lazarus-groups-latest-brandjacking-campaign-on-npm))

### `SEC-561` — financial_opsec_blockchain (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER rely on an internal darknet marketplace tumbler for long-term blockchain plausible deniability against post-seizure forensic database reconstruction.
- **WHEN:** Routing illicit cryptocurrency through centralized darknet escrow markets or custodial mixers to break on-chain provenance
- **WHY:** Custodial tumblers obscure only the public ledger while retaining internal SQL deposit-to-withdrawal mappings; once law enforcement images the marketplace servers years later, every tumbled hop collapses deterministically.
- **PROOF:** United States v. Ilya Lichtenstein & Heather Morgan / Bitfinex (D.D.C. 1:22-mj-00022, Feb 2022): Despite AlphaBay advertising in April 2016 that its internal tumbler provided 'ironclad plausible deniability,' investigators used records preserved from AlphaBay's July 2017 takedown alongside blockchain peel-chain tracing to connect Wallet 1CGA4s (119,754 BTC stolen Aug 2016) through AlphaBay to seven frozen VCE 1 accounts and Lichtenstein's VCE 5 account. ([source](https://www.justice.gov/d9/press-releases/attachments/2022/02/08/statement_of_facts.pdf))

### `SEC-566` — audit_trail_monitoring (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER rely on case-agent-triggered or retroactive audit reviews instead of automated real-time alerts on self-name searches and sensitive case overrides.
- **WHEN:** When deploying classified case-management databases where headquarters personnel or administrators hold division-wide read or override privileges.
- **WHY:** Without automated real-time alerting, insiders under counterintelligence pressure query their own names, addresses, and dead-drop locations to test whether they are suspects, and bypass restriction codes with zero detection.
- **PROOF:** DOJ OIG Hanssen Report (Aug 2003) & Criminal Affidavit (2001): FBI's Automated Case Support (ACS, deployed 1995) logged retrievals, yet Hanssen repeatedly searched his own name, home address, and signal sites and overrode case restrictions undetected until Feb 2001 because FBI only reviewed audit logs after an allegation. ([source](https://oig.justice.gov/sites/default/files/archive/special/0308/index.htm))

### `SEC-567` — privileged_access_vetting (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER exempt headquarters counterintelligence or budget-liaison personnel from periodic polygraphs, financial disclosures, and timely reinvestigations.
- **WHEN:** When veteran officers rotate through headquarters analytical, budget-justification, or technical surveillance oversight billets with cross-agency visibility.
- **WHY:** Division-wide database access paired with zero polygraphs, zero financial disclosures, and skipped five-year reinvestigations lets an insider deposit espionage cash into personal accounts and exfiltrate multi-agency secrets without structural friction.
- **PROOF:** DOJ OIG Hanssen Report (Aug 2003): During 25 years at the FBI (1976-2001), Hanssen was never polygraphed, never filed a financial disclosure form, and received only 1 background reinvestigation, letting him deposit KGB cash into personal passbook savings and pass thousands of pages from 1979 to Feb 2001. ([source](https://oig.justice.gov/sites/default/files/archive/special/0308/index.htm))

### `SEC-569` — post_breach_remediation (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER declare insider-threat remediation complete on policy directives alone or exclude non-public exfiltrated files from damage assessments.
- **WHEN:** When intelligence agencies track post-leak security action plans or scope damage assessments after mass document exfiltration.
- **WHY:** Scoping damage assessments only to press-published disclosures hides adversarial military-capability exposure, while unverified remediation checklists leave high-risk users without physical MFA tokens or two-person controls years later.
- **PROOF:** HPSCI Snowden Review (Sept 2016, pp. 20, 23-24, 29-30): As of May 2016, NCSC assessed only Tier 1 (<0.1% published) of Snowden's 1.5M files with no plans for Tiers 2-3; DOD IG Report 2016-129 (Aug 2016) found NSA lacked full privileged-user monitoring/two-stage auth, and CIA OIG 2016-0022-AS found CIA lacked physical-token MFA. ([source](https://intelligence.house.gov/uploadedfiles/hpsci_snowden_review_declassified.pdf))

### `SEC-570` — compartmentation_and_need_to_know (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER issue standing facility-wide courier cards or omit adverse performance records during internal transfers of analysts working off-hours flextime.
- **WHEN:** When analysts hold odd-hours flextime schedules and cross-facility courier privileges unrelated to their narrow geographic assignment.
- **WHY:** Unrestricted courier cards bypass routine exit challenges while omitted transfer records blind gaining supervisors to past unsuitability, enabling an analyst to haul suitcases of out-of-scope Middle East and SIGINT manuals out of secure buildings.
- **PROOF:** ISCAP Declassified Pollard Damage Assessment (Oct 1987, pp. 2, III-7–III-8, IV-2): Naval component TF-168's adverse record was omitted when Pollard transferred; using flextime and an unrestricted DoD courier card during June 1984-Nov 1985, he removed >800 classified documents (including five suitcases on Jan 23 and NSA's RASIN catalog) outside his Caribbean/North America desk. ([source](https://www.archives.gov/files/declassification/iscap/pdf/2007-010-doc1.pdf))

### `SEC-571` — investigative_opsec (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER withhold prior espionage postmortems from sister-agency IG reviewers or discuss live counterespionage operations over standard classified email.
- **WHEN:** When counterintelligence units coordinate active mole investigations across agencies or conduct post-arrest Inspector General lessons-learned autopsies.
- **WHY:** Refusing sister IGs access to espionage autopsies forces agencies to repeat identical structural blind spots, while emailing close-hold investigative traffic over standard classified Outlook exposes live surveillance to outside technicians.
- **PROOF:** DOD OIG Report 05-INTEL-18 on Ana Montes (June 16, 2005, Part I & Finding 11): DOJ and HPSCI refused DOD OIG's repeated requests to read the 2003 Hanssen report despite HPSCI ordering DOD OIG to model its Montes review on Hanssen/Ames; meanwhile DIA officials compromised OPSEC late in the Montes probe via JWICS Outlook emails visible to separate sysadmins. ([source](https://nsarchive.gwu.edu/media/15951/ocr))

### `SEC-578` — cicd_session_token_security (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT allow long-lived 2FA-authenticated SSO session cookies on developer endpoints to mint production CI/CD secrets without re-authentication
- **WHEN:** Granting CI/CD engineers persistent browser SSO sessions that carry authority to issue production environment tokens or secrets
- **WHY:** Post-authentication session token theft completely bypasses hardware or app-based MFA challenges, letting remote adversaries replay the authenticated session without triggering new factor prompts.
- **PROOF:** In January 2023, CircleCI confirmed an undetected infostealer placed on an engineer's laptop on December 16, 2022 stole a valid 2FA-backed SSO session cookie, enabling attackers on January 4, 2023 to impersonate the engineer remotely and generate production tokens. ([source](https://www.infosecurity-magazine.com/news/circleci-breach-caused-by/))

### `SEC-391` — rex_duster_inversion_and_aiming (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT hold a compressed-air spray duster upright or blast blindly against the door without adjusting gap offset when using R-134a vapor to trip an interior passive thermal REX sensor.
- **WHEN:** Testing or exploiting an electronically locked door equipped with an interior passive infrared REX sensor using standard canned duster.
- **WHY:** Upright spraying only emits room-temperature gas that fails to create a sharp thermal delta; inverting the can boils off liquid R-134a into a dense cold cloud, and stepping the nozzle slightly out ensures the vapor plume enters the gap into the sensor's view.
- **PROOF:** Wild West Hackin' Fest ("I'll Let Myself In: Tactics of Physical Pen Testers", part 4): Babak coaches Ross to reposition the inverted duster slightly outward from the glass/door gap so the boiling R-134a cold cloud reaches and trips the REX sensor. ([source](https://www.youtube.com/watch?v=rnmcRTnTNC8))

### `SEC-535` — incident_response_telemetry (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** NEVER limit incident-response log queries to case-linked attachment event types when investigating a multi-tenant SaaS support breach
- **WHEN:** When auditing or querying third-party SaaS audit logs during an active intrusion investigation
- **WHY:** SaaS UI paths (e.g., opening a case attachment vs. browsing a global Files view) frequently emit disjoint event schemas and unlinked record IDs, creating total forensic blind spots if analysts filter solely by parent-object workflows.
- **PROOF:** Okta Nov 3, 2023 Root Cause postmortem: for 14 days (Oct 2 to Oct 16, 2023), Okta Security failed to detect suspicious file downloads because viewing an attachment inside a case logged one event type/ID, whereas downloading directly from the vendor's Files tab logged a completely different event type and unlinked record ID; detection only happened after BeyondTrust supplied an attacker IP IOC on Oct 13. ([source](https://sec.okta.com/articles/2023/11/unauthorized-access-oktas-support-case-management-system-root-cause/))

### `SEC-543` — cloud_forensics_auditability (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** NEVER rely solely on inspecting persistent cloud storage stages or buckets during data-warehouse breach triage without querying session-scoped query history logs
- **WHEN:** When building incident-response detection rules and forensic playbooks for cloud SQL data warehouses
- **WHY:** Session-scoped temporary stages auto-destruct on disconnect, erasing exfiltrated GZIP artifacts from storage inventories while the attacker masks client identity and exfiltrates via standard database GET commands.
- **PROOF:** Mandiant June 10, 2024 UNC5537 Snowflake investigation: attackers staged massive table dumps using CREATE TEMPORARY STAGE, COPY INTO @stage (COMPRESSION=GZIP), and GET @stage via SnowSQL, DBeaverUltimate, or FROSTBITE (rapeflake) over Mullvad/PIA VPNs; because Snowflake automatically deletes temporary stages upon session termination, zero staged objects remain post-disconnect, leaving only 365-day query/login views for forensics. ([source](https://cloud.google.com/blog/topics/threat-intelligence/unc5537-snowflake-data-theft-extortion))

### `SEC-547` — incident_triage_correlation (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** NEVER close or down-prioritize an identity-compromise report as customer-side phishing without correlating across multiple tenants for shared support-plane IOCs
- **WHEN:** When a multi-tenant SaaS or IdP provider triages customer reports of unexplained administrative session hijacking
- **WHY:** Defaulting to customer-fault attribution during early isolated reports allows an attacker operating inside the provider's own support or control plane weeks of undetected dwell time across additional tenants.
- **PROOF:** Okta Nov 3, 2023 Root Cause timeline: Okta Security initially attributed 1Password's Sep 29, 2023 alert to customer malware/phishing, did not correlate BeyondTrust's Oct 2 report across multi-meeting triage (Oct 2-11), and only uncovered the compromised support-system service account on Oct 16—19 days after first alert—after a third customer reported on Oct 12 and BeyondTrust shared an IP IOC on Oct 13. ([source](https://sec.okta.com/articles/2023/11/unauthorized-access-oktas-support-case-management-system-root-cause/))

### `SEC-556` — ide_and_githook_autoexec (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT clone or open an untrusted interview repository in a host IDE or run local git commands outside an isolated, credential-free container.
- **WHEN:** Before opening a candidate-assessment folder in VS Code or running git commit/checkout on cloned third-party repositories.
- **WHY:** Even if a developer avoids running npm install or starting the application, weaponized .vscode/tasks.json workspace configs and .githooks/pre-commit or .husky scripts trigger silently on IDE folder trust or routine git commands, immediately pulling host-specific RATs (InvisibleFerret/BeaverTail).
- **PROOF:** SOC Prime / OpenSourceMalware & Kudelski Security (2026): Lazarus Contagious Interview and TaskJacker repos embedded .githooks/pre-commit scripts fetching OS-specific payloads from precommit.vercel.app/settings/{mac,linux,windows}?flag=5 on git commit, alongside .vscode/tasks.json auto-triggers and npm prepare backdoors. ([source](https://socprime.com/active-threats/lazarus-group-uses-git-hooks-to-hide-malware-dprks-contagious-interview-and-taskjacker-campaign-is-now-hiding-its-second-stage-loader-inside-git-hooks-that-download-invisibleferret-and-beave/))

### `SEC-558` — identity_compartmentalization (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT rely on rapid account renaming or email editing on public Q&A forums to erase an accidental real-name registration tied to hidden-service tooling queries.
- **WHEN:** Debugging hidden-service code or Tor networking libraries on public developer Q&A sites or issue trackers
- **WHY:** Forum audit logs, edit histories, and third-party scrapers capture initial registration fields in sub-minute windows, turning a hasty rename into a deterministic alias-to-real-name pivot ('rossulbricht' -> 'frosty') that matches server-side SSH key comments.
- **PROOF:** United States v. Ross Ulbricht (SDNY, 2012/2015): In March 2012, Ross Ulbricht registered on Stack Overflow under his real name and Gmail to ask about connecting to a Tor hidden service via PHP cURL, changed the profile within a minute to 'frosty' (frosty@frosty), and was matched when the July 2013 Reykjavik server image revealed a root SSH key labeled 'frosty@frosty'. ([source](https://www.proofmarkdocs.com/cases/silk-road-takedown/))

### `SEC-560` — server_application_opsec (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** NEVER deploy automated forum welcome or password-reset mailers without stripping or overriding developer personal email addresses in SMTP From and Return-Path headers.
- **WHEN:** Configuring automated registration, welcome, or password-recovery SMTP workflows on an anonymous forum or marketplace
- **WHY:** Early deployment defaults embed the operator's personal address in outbound user-visible mail headers, creating an indelible link between the root admin alias ('Alpha02') and historical clearnet forum posts carrying a legal name and birth year.
- **PROOF:** United States v. Alexandre Cazes / AlphaBay (E.D. Cal. 1:17-at-00557, 2017): AlphaBay's early forum welcome emails and late-Dec 2014 password-recovery emails carried 'Pimp_Alex_91@hotmail.com' in the email header, matching Cazes' Oct 19, 1991 birthdate and a Dec 2008 www.commentcamarche.com post by 'Alpha02' signed 'Alexandre Cazes' with the same Hotmail address. ([source](https://www.justice.gov/d9/press-releases/attachments/2017/07/20/alphabay-cazes_forfeiture_complaint.pdf))

### `SEC-564` — network_anonymity_correlation (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT access real-name cloud accounts and pseudonymous forum or Zoom accounts through the same commercial VPN provider exit nodes or cellular data connections.
- **WHEN:** Operating multiple online personas behind commercial VPNs alongside personal Gmail, e-commerce, or mobile devices
- **WHY:** VPN exit IPs act as cross-service correlation beacons when subpoenaed platform logs (Google, Zoom, Purse.io) are intersected with seized SQL forum logs, while a single cellular IPv6 or residential drop resolves straight to an IMSI/IMEI and home address.
- **PROOF:** United States v. Conor Brian Fitzpatrick / BreachForums (E.D. Va. 1:23-mj-67, 2023): 12 of 31 VPN exit IPs (IVPN/Datacamp/M247) accessing conorfitzpatrick2002@gmail.com also logged into 'pompompurin' in the seized RaidForums SQL database (IP 89.187.181.117 hit Gmail March 7, 2022 and pompompurin@riseup.net on Zoom March 8, 2022), alongside 9 Verizon cellular IPv6 logins (iPhone 11 Pro Max IMEI 353888106005342) and one June 27, 2022 residential Optimum IP (69.115.201.194). ([source](https://www.justice.gov/usao-edva/file/1300536/dl?inline))

### `SEC-565` — endpoint_network_isolation (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** NEVER run operational Jabber/messaging handles on a device or network sharing dynamic ISP IP leases with background consumer cloud services like Apple iCloud or Google Drive.
- **WHEN:** Using pseudonymous messaging handles from workstations, phones, or residential NATs with active OS cloud-sync daemons
- **WHY:** Even rotating dynamic IP addresses provide deterministic attribution when consumer cloud daemons generate authentication logs within minutes of pseudonymous chat logins from the identical egress IP.
- **PROOF:** United States v. Rostislav Panev / LockBit (D.N.J. 2:24-mj-12254-JBC, Sept 2024): LockBit developer Handle-1 (shared by Moniker-2 on Forum-1) logged in from the exact same three IP addresses within 3 to 14 minutes of Panev's true-name Apple iCloud account (Aug 29, 2021 8:30 vs 8:36 UTC; Sept 8, 2021 8:20 vs 8:23 UTC; Oct 13, 2021 7:10 vs 6:56 UTC). ([source](https://www.justice.gov/archives/opa/media/1381806/dl))

## Tier A — Empirical Failure Modes & Postmortems (106)

### `SEC-211` — oauth_open_redirect_exfiltration (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:proverif_tamarin`)
- **DON'T:** NEVER host an open redirect endpoint on an OAuth client domain that forwards arbitrary destination URLs while copying incoming query or fragment parameters.
- **WHEN:** Serving post-login or utility redirect routes on the same domain registered as an authorized OAuth/OpenID redirect_uri.
- **WHY:** An attacker can initiate a valid OAuth request pointing redirect_uri at the trusted client domain's open-redirect endpoint; the IdP delivers the victim's auth code or token to the whitelisted domain, which blindly copies those URL parameters onto the outgoing redirect to evil.com, allowing the attacker to extract user data or hijack the victim's account on the client site.
- **PROOF:** "Covert Redirect" vulnerability technical analysis (Danny Thorpe, 2014) demonstrating parameter-copying open redirects leaking OAuth codes/tokens. ([source](https://security.stackexchange.com/questions/57143/can-someone-explain-the-covert-redirect-vulnerability-in-oauth-and-openid))

### `SEC-431` — csprng_vm_snapshots (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** DO NOT rely on madvise(MADV_WIPEONFORK) alone to prevent CSPRNG state cloning in virtualized environments.
- **WHEN:** Protecting long-lived userspace CSPRNG state in applications running inside cloud VMs subject to live snapshots.
- **WHY:** MADV_WIPEONFORK zeroes tagged copy-on-write pages only during fork() or clone() syscalls; VM snapshot rollback resumes guest memory without invoking fork, silently duplicating RNG state.
- **PROOF:** Linux 4.14 MADV_WIPEONFORK behavior and Everspaugh et al. (IEEE S&P 2014, "Not-So-Random Numbers in Virtualized Linux") establish that VM snapshot restores bypass process-fork memory hooks. ([source](https://wisdom.cs.wisc.edu/workshops/spring-14/talks/Adam.pdf))

### `SEC-481` — cache_and_page_walk_side_channels (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** NEVER allow secret-dependent pointer dereferences even in constant-time control flow when the pointer value itself must remain hidden from local observers.
- **WHEN:** Implementing ASLR-hardened runtimes or cryptographic routines that mask secret indices within a single data cache line while still dereferencing secret-derived pointers
- **WHY:** Even before data is returned or used, the hardware page-table walk across page-directory levels leaves address-dependent footprints in shared caches that Evict+Time and Prime+Probe recover to guess the secret pointer on x86 and ARM CPUs.
- **PROOF:** Page table side channels (Evict+Time and Prime+Probe) in google/security-research pocs/cpus/pt_side_channel/README.md ([source](https://github.com/google/security-research/blob/master/pocs/cpus/pt_side_channel/README.md))

### `SEC-489` — os_ipc_access_control (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** NEVER overwrite an entire OS-handle bitmask or mode field inside a fluent builder setter when orthogonal security flags share that underlying parameter.
- **WHEN:** Implementing or configuring builder APIs wrapping Win32 CreateNamedPipe or OS IPC descriptors where default security flags like reject_remote_clients coexist with mode options.
- **WHY:** Calling an unrelated mode setter later (e.g., pipe_mode) re-initializes the shared flag word and silently resets reject_remote_clients from true back to false, exposing local pipes over SMB shares.
- **PROOF:** tokio-rs/tokio GHSA-7rrj-xr53-82p7 (CVE-2023-22466) ([source](https://github.com/tokio-rs/tokio/security/advisories/GHSA-7rrj-xr53-82p7))

### `SEC-493` — http_proxy_filter_safety (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** NEVER assume every valid HTTP request carries a `:path` pseudo-header or rely on debug-only ASSERTs to guard `:path` dereferences in HTTP filter chains.
- **WHEN:** Writing L7 proxy filters (e.g., OAuth2, credential stripping, routing) that inspect request paths on listeners accepting HTTP/1.1 or HTTP/2 CONNECT requests.
- **WHY:** Authority-form CONNECT requests legitimately omit `:path`, and release builds strip debug ASSERTs, letting a single unauthenticated CONNECT request dereference null and segfault the entire multi-worker proxy process.
- **PROOF:** envoyproxy/envoy GHSA-8vc2-jrm4-835w ([source](https://github.com/envoyproxy/envoy/security/advisories/GHSA-8vc2-jrm4-835w))

### `SEC-495` — url_canonicalization (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** NEVER match `.` and `..` traversal segments via literal string equality alone during URL path normalization without accounting for RFC 3986 `;param` suffixes.
- **WHEN:** Canonicalizing HTTP request paths in proxies or WAFs before evaluating path-based access control or routing rules.
- **WHY:** Paths such as `/user/..;foo=bar/admin` evade literal `..` segment collapsing at the proxy while parameter-aware upstreams resolve them to `/admin`, causing path confusion and RBAC bypass.
- **PROOF:** envoyproxy/envoy GHSA-2w8w-rfw7-8gg4 (CVE-2026-73551) ([source](https://github.com/envoyproxy/envoy/security/advisories/GHSA-2w8w-rfw7-8gg4))

### `SEC-526` — insecure_deserialization (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** NEVER assume Ruby's Oj.load is a safe JSON-only parser equivalent to JSON.parse or YAML.safe_load when scanning or writing untrusted-input deserializers.
- **WHEN:** When deserializing untrusted strings or blobs in Ruby services using Oj, YAML, or Marshal.
- **WHY:** In its default :object mode, Oj.load instantiates arbitrary Ruby classes/objects from specially crafted JSON payloads just like Marshal.load/restore or YAML.load, enabling remote code execution despite developers treating Oj purely as a fast JSON library.
- **PROOF:** tests/nodes/analyzers/test_static_patterns_deserialization.py (TestRuby) explicitly classifies Oj.load(input_str) under DS3 alongside YAML.load(params[:payload]), contrasting both against YAML.safe_load. ([source](https://github.com/NVIDIA/SkillSpector/blob/main/tests/nodes/analyzers/test_static_patterns_deserialization.py))

### `SEC-416` — vuln_exploit_timeline_sla (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT use the ~55-day aggregate median time-to-exploit as a uniform patching SLA or assumed safe grace period across all CVEs.
- **WHEN:** When defining enterprise remediation deadlines and patch-window SLAs measured from CVE publication dates.
- **WHY:** Aggregate time-to-first-exploit hides extreme spread across vulnerabilities: real-world exploitation events routinely occur on the day of publication or even before public release, leaving SLA-bound defenders exposed well before 55 days elapse.
- **PROOF:** Black Hat talk 'Those Don't Matter! Effective Prioritization Through Exploit Prediction' (Kenna Security, part 3), showing that release-to-first-exploitation spans from pre-disclosure and release day around a ~55-day overall median. ([source](https://www.youtube.com/watch?v=dtexyHPSbkU))

### `SEC-422` — vuln_remediation_retrospective_window (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT evaluate whether a vulnerability prioritization strategy selected the right fixes before a ~6-month retroactive observation window.
- **WHEN:** When conducting post-patch reviews to measure coverage and lead-time adequacy of a vulnerability prioritization model.
- **WHY:** Exploitation events and patching lead-time outcomes surface asynchronously after release; premature short-term audits misjudge model coverage because you can only verify retroactively ~6 months out whether prioritized flaws became active threats.
- **PROOF:** Black Hat talk 'Those Don't Matter! Effective Prioritization Through Exploit Prediction' (Kenna Security, part 4), explaining that whether patched vulnerabilities matched actual threats with enough lead time is only known retroactively ~6 months later. ([source](https://www.youtube.com/watch?v=dtexyHPSbkU))

### `SEC-425` — guarantee_false_positive_bias (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT assume an indemnified fraud or identity-guarantee API optimizes for your legitimate-user approval rate unless SLA penalties explicitly price false-positive declines.
- **WHEN:** Evaluating guaranteed-approval vs. score-only SaaS risk APIs for high-LTV consumer onboarding or e-commerce checkout.
- **WHY:** Indemnification creates asymmetric payout incentives: every false negative costs the vendor 100% of principal while each false positive only forfeits a tiny basis-point fee, driving silent conversion destruction that pushes enterprise merchants to churn or in-house.
- **PROOF:** Riskified and Accertify analyses document the structural false-positive trade-off of the Chargeback Guarantee model: because the vendor reimburses missed fraud out of its Cost of Revenue while earning a small percentage of GMV, over-declining borderline legitimate orders protects vendor gross margin at the expense of merchant LTV. ([source](https://www.riskified.com/chargeback-guarantee/))

### `SEC-563` — financial_opsec_blockchain (`DIAMOND-S3` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** NEVER sweep or liquidate hard-forked airdrop coins generated from tainted cold-storage keys through external exchanges without expecting independent cross-chain provenance linkage.
- **WHEN:** Claiming forked ledger assets spawned passively at dormant pre-fork public addresses
- **WHY:** Hard forks duplicate tainted UTXO sets onto new chains with distinct exchange liquidity and compliance logs; moving or swapping forked coins exposes active control over dormant keys and generates forfeitable derivative proceeds.
- **PROOF:** United States v. Ross Ulbricht / James Zhong (SDNY 1:14-cr-00068-LGS Doc 394-5, 2017/2022): In the August 2017 Bitcoin Cash (BCH) hard fork, Zhong's 50,000 stolen Silk Road BTC automatically yielded 50,000 BCH at identical addresses; exchanging all 50,000 BCH at an overseas exchange for ~3,500 BTC created a separate traceable proceeds trail totaling ~53,500 Silk Road Crime Proceeds. ([source](https://www.justice.gov/usao-sdny/media/1257976/dl))

### `SEC-128` — hardware_security (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** DO NOT leave PIN or secret comparison results in uncleared RAM buffers across hardware resets on smart cards or embedded security chips.
- **WHEN:** Designing smart-card or secure-element firmware handling PIN verification, retry counters, and reset recovery.
- **WHY:** If an attacker inhibits non-volatile retry-counter writes via reset or power manipulation, residual RAM state lets them read verification outcomes repeatedly without exhausting attempt limits.
- **PROOF:** Deployed smart cards leaked previous PIN comparison state via standard Get Response commands after reset/EPROM voltage inhibition, allowing 4-digit PIN recovery in ~5000 attempts. ([source](https://crypto.stackexchange.com/a/3778))

### `SEC-129` — hardware_security (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** DO NOT leave reachable or fault-triggerable transitions back to manufacturer test mode in production hardware.
- **WHEN:** Shipping smart cards or embedded devices from factory provisioning into untrusted field environments.
- **WHY:** Test modes expose raw non-volatile memory interfaces intended for diagnostics, bypassing normal software access controls once triggered by faults or glitches.
- **PROOF:** Deployed devices forced back into manufacturer test mode via software exploits, hardware modification, or upsets allowed direct extraction of permanent memory secrets. ([source](https://crypto.stackexchange.com/a/3778))

### `SEC-130` — hardware_side_channels (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** DO NOT allow execution timing or power draw to depend on PIN validity or RSA exponent bits prior to committing permanent retry-counter updates.
- **WHEN:** Implementing cryptographic exponentiation or PIN checks in physical hardware exposed to power-rail or timing probes.
- **WHY:** Physical side channels reveal secret bits or verification success before non-volatile lockout counters increment, enabling fault-assisted secret extraction.
- **PROOF:** Simple Power Analysis and timing measurements on smart cards leaked RSA exponent bits and PIN validity before permanent memory programming occurred. ([source](https://crypto.stackexchange.com/a/3778))

### `SEC-209` — oauth2_authentication_misuse (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:proverif_tamarin`)
- **DON'T:** NEVER use plain OAuth 2.0 authorization codes or access tokens plus a user-profile API lookup as proof of user authentication instead of OpenID Connect.
- **WHEN:** Building a "Login with Site B" authentication flow on Relying Party A using Site B's OAuth 2.0 API.
- **WHY:** An OAuth 2.0 authorization_code or access_token only proves delegated authorization to read Site B's resources, not that the presenter authenticated to Site A; any malicious app previously granted OAuth access by the victim on Site B can mint a valid authorization_code or token for that victim and replay it to Site A, causing A to query B for user_id and log the attacker in as the victim.
- **PROOF:** OAuth 2.0 Confused Deputy / Access-Token Replay Impersonation (Security StackExchange practitioner dissection of cross-client authorization_code replay on Login-with-Provider flows). ([source](https://security.stackexchange.com/questions/133065/why-is-it-a-bad-idea-to-use-plain-oauth2-for-authentication))

### `SEC-210` — oauth2_csrf_state_binding (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:proverif_tamarin`)
- **DON'T:** DO NOT process an OAuth 2.0 redirection callback without verifying a unique, session-bound state parameter generated for the initiating user agent.
- **WHEN:** Implementing an OAuth 2.0 client redirection URI endpoint that exchanges an authorization code for an access token.
- **WHY:** Without a state token tied to private initiating-session material (such as a hash of the user's session key), an attacker can start an OAuth flow, trap the provider redirect, obtain an authorization URL or code tied to the attacker's own resource account, and lure a logged-in victim into loading that callback, binding the attacker's external resource token to the victim's client session.
- **PROOF:** draft-ietf-oauth-v2-30 Section 10.12 (OAuth 2.0 CSRF against client redirection URI binding attacker resources to victim sessions). ([source](https://security.stackexchange.com/questions/20187/oauth2-cross-site-request-forgery-and-state-parameter))

### `SEC-213` — spa_pkce_enforcement (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:proverif_tamarin`)
- **DON'T:** NEVER deploy Single-Page Applications using the OAuth 2.0 Implicit flow or a bare Authorization Code flow without the PKCE extension.
- **WHEN:** Authorizing users in public browser-based apps or native apps that cannot safely hold a static client_secret.
- **WHY:** Implicit flow leaks access tokens directly into redirect URLs, browser history, and web server logs, while plain Authorization Code flow without PKCE (RFC 7636) lets any malicious client that intercepts the authorization_code exchange it for an access token because the authorization server cannot cryptographically verify that the redeeming instance initiated the flow.
- **PROOF:** OAuth 2.0 for Browser-Based Apps Best Current Practice (Jan 2019, Section 7.1) and PKCE specification RFC 7636. ([source](https://security.stackexchange.com/questions/182873/why-isnt-pkce-encouraged-for-single-page-apps))

### `SEC-221` — client_key_silent_assertion_xss (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** NEVER allow client-side browser identity keys or JavaScript cryptographic shims to sign login assertions without an explicit, consistent user consent prompt.
- **WHEN:** Deploying browser-resident private-key authentication or JS-shimmed client signing schemes on web applications.
- **WHY:** If client-side private keys can execute signing operations silently on script invocation, any XSS flaw, malicious ad, or third-party widget can induce the browser to sign and submit a valid logon ticket without user awareness, while inconsistent cross-browser signing prompts condition users into approving spoofed login dialogs.
- **PROOF:** BrowserID/Persona private-key signing and XSS/rogue-widget silent logon-ticket forgery analysis (Security StackExchange). ([source](https://security.stackexchange.com/questions/5323/what-are-the-downsides-of-browserid-persona-compared-to-openid-oauth-facebook))

### `SEC-318` — mainframe_zseries_research_blindspot (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** DO NOT assume IBM System z (zSeries) mainframes are immune to buffer overflows or exploit development just because they are legacy platforms or fully patched.
- **WHEN:** When assessing enterprise threat models or red-team attack surfaces around modern, updated IBM System z mainframe deployments.
- **WHY:** Because public security research on mainframes is nearly nonexistent (around two active independent researchers doing binary fuzzing and exploit work compared to Linux/Windows), core memory-corruption and binary vulnerability classes remain unexamined even on the newest, fully patched System z systems.
- **PROOF:** Young and Rikansrud (DEF CON 23, "Security Necromancy: Further Adventures in Mainframe Hacking") conduct binary fuzzing and vulnerability research on newest-generation, fully updated and patched IBM System z mainframes after finding virtually zero public mainframe exploit research. ([source](https://www.youtube.com/watch?v=LgmqiugpVyU))

### `SEC-429` — aead_implementation_side_channels (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** DO NOT allocate large precomputed GHASH H-multiplication tables in generic multi-key cryptographic libraries
- **WHEN:** Implementing software GHASH/AES-GCM in multi-tenant servers or libraries managing thousands of concurrent session keys
- **WHY:** Precomputing kilobytes of H-multiples per key balloons secret state that cannot safely reside in swap files and triggers cache-eviction or memory-thrashing latency cliffs (or adaptive-table timing side-channels) when concurrent key counts spike under load.
- **PROOF:** Niels Ferguson (2005-05-20), Sec. 2.3: Large precomputed tables of multiples of H duplicate secret key material into swappable host memory (violating key-isolation rules) and cause memory exhaustion / throughput collapse under high concurrent key counts compared to 256-byte tables or hardware carryless multipliers. ([source](https://csrc.nist.gov/csrc/media/projects/block-cipher-techniques/documents/bcm/comments/cwc-gcm/ferguson2.pdf))

### `SEC-443` — tee_platform_hardening (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** DO NOT attest or provision secrets to AMD SEV-SNP guests without verifying firmware microcode enforcing DRAM alias checks.
- **WHEN:** When establishing remote attestation policies for confidential compute clusters running SEV-SNP.
- **WHY:** Unpatched firmware omits boot-time aliasing detection and VMSA randomization, leaving attested guests exposed to memory replay and register leaks.
- **PROOF:** AMD and Linux SEV-SNP countermeasures introducing boot-time ALIAS_CHECK and VMSA randomization documented alongside BadRAM findings. ([source](https://arxiv.org/html/2608.04039v1))

### `SEC-452` — webauthn_fido2 (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** NEVER trust WebAuthn userVerification: "preferred" or check only UP without asserting backend UV == 1 and BE == 0 where policy demands hardware MFA.
- **WHEN:** Enforcing phishing-resistant hardware MFA or biometric/PIN step-up verification in WebAuthn ceremonies.
- **WHY:** Under userVerification: "preferred", an authenticator without a configured PIN/biometric silently completes authentication with UP=1 and UV=0 (physical touch only), and omitting Backup Eligible (BE=0) checks allows cloud-exportable passkeys in hardware-restricted roles.
- **PROOF:** WebAuthn authenticatorData flag analyses document that userVerification: "preferred" permits UV=0 touch-only assertions and unverified BE (Backup Eligible) flags allow synced passkeys to satisfy hardware-only policies. ([source](https://startwithidentity.com/standards/webauthn-fido2/))

### `SEC-454` — cryptographic_identifiers (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:crypto_poc_script`)
- **DON'T:** NEVER key certificate blocklists, replay tables, or nullifiers on raw unnormalized signature byte strings.
- **WHEN:** When indexing signed artifacts, TLS certificates, or authenticated tokens by cryptographic digest.
- **WHY:** Any parser laxity in ASN.1 framing or scalar normalization lets a third party mutate signature bytes and alter the digest while verification still passes.
- **PROOF:** Security advisories on certificate fingerprint pinning and signature malleability show non-canonical encodings bypass raw-byte blocklists. ([source](https://github.com/advisories/ghsa-69x3-g4r3-p962))

### `SEC-461` — dependency_trust_stores (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** NEVER assume bumping a compatibility shim crate marks a bundled root CA store as clean when it re-exports roots from a separately resolved major version.
- **WHEN:** Auditing or patching distrusted root certificates across semver compatibility wrapper packages.
- **WHY:** Compatibility packages like webpki-roots 0.26.11 contain no independent trust store and merely re-export TLS_SERVER_ROOT_CERTS from a separately resolved 1.x dependency; if the 1.x crate resolves to an unpatched version, distrusted CAs with leaked intermediate keys remain trusted.
- **PROOF:** RUSTSEC-2026-0381 (CVE-2026-111943) in webpki-roots ([source](https://github.com/rustsec/advisory-db/blob/main/crates/webpki-roots/RUSTSEC-2026-0381.md))

### `SEC-464` — backpressure_memory_exhaustion (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** NEVER enqueue empty (zero-byte) write chunks into an async stream or HTTP/2 body sink without charging per-item queue capacity or coalescing them.
- **WHEN:** Implementing byte-bounded backpressure on async write streams or HTTP/2 body forwarders fed by untrusted code.
- **WHY:** Byte-counter backpressure treats 0-byte writes as free, while each write still allocates queue entries, frame metadata, or buffer nodes on the host heap, enabling unbounded heap exhaustion from repeated empty writes.
- **PROOF:** RUSTSEC-2026-0571 (GHSA-f8mm-ggr3-89wh) in wasmtime-wasi-http ([source](https://github.com/rustsec/advisory-db/blob/main/crates/wasmtime/RUSTSEC-2026-0571.md))

### `SEC-465` — component_resource_accounting (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** NEVER cap component handle tables solely with a per-instance limit without charging allocations against a shared store-wide memory budget.
- **WHEN:** Enforcing memory limits in multi-instance component runtimes where untrusted guests can spawn sub-instances.
- **WHY:** If handle tables are bounded only per instance and exempt from the global store limiter, a guest can multiply instances or fill uncharged tables to exhaust host memory without triggering store-level OOM enforcement.
- **PROOF:** RUSTSEC-2026-0363 (CVE-2026-119134, GHSA-q554-3cjc-rx7p) in wasmtime ([source](https://github.com/rustsec/advisory-db/blob/main/crates/wasmtime/RUSTSEC-2026-0363.md))

### `SEC-466` — context_reuse_isolation (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** NEVER reuse a pooled stateful FFI compression or decompression context across independent streams without unconditionally resetting its session state at acquisition.
- **WHEN:** Pooling codec contexts across user requests or security boundaries where streams may error out and drop before `finish()`.
- **WHY:** An attacker can supply invalid input to force an early drop of the previous stream, leaving up to 128 KiB of buffered plaintext or undelivered decoded output inside the context that silently prepends to the next tenant's stream.
- **PROOF:** RUSTSEC-2026-0391 (zstd-rs commit 74ace2dc / PR #384) in zstd::stream::raw::{Encoder,Decoder}::with_context. ([source](https://github.com/rustsec/advisory-db/blob/main/crates/zstd/RUSTSEC-2026-0391.md))

### `SEC-469` — privilege_escalation_extraction (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** NEVER forward raw Unix mode bits from archive `external_attributes` to filesystem permission APIs without masking off special bits (`0o7000`: SUID, SGID, sticky).
- **WHEN:** Extracting untrusted archives in installers, container builds, CI/CD runners, or services running with elevated privileges.
- **WHY:** Preserving unmasked `external_attributes` allows a malicious archive extracted by `root` or a privileged daemon to materialize setuid-root or setgid executables on disk, creating an immediate local privilege escalation vector.
- **PROOF:** RUSTSEC-2026-0367 (GHSA-vv5m-jxxh-4627) in zip::ZipArchive::extract and stream extraction. ([source](https://github.com/rustsec/advisory-db/blob/main/crates/zip/RUSTSEC-2026-0367.md))

### `SEC-473` — java_jndi_deserialization (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** NEVER assume disabling remote codebase classloading neutralizes JNDI injection when untrusted lookup strings can reach LDAP reference resolution.
- **WHEN:** Hardening Java applications on JDK 8u191+ by relying on trustURLCodebase=false while allowing untrusted JNDI lookup names
- **WHY:** Attackers bypass remote classloading restrictions by returning LDAP references that instantiate local ObjectFactory gadgets already on the classpath (such as Tomcat BeanFactory, GroovyShell, or WebSphere ServiceFactory) to achieve RCE or OOB XXE.
- **PROOF:** google/security-research pocs/log4j/rogue-jndi/README.md (Rogue JNDI ObjectFactory RCE/XXE payloads bypassing jdk8u191 remote classloading block) ([source](https://github.com/google/security-research/blob/master/pocs/log4j/rogue-jndi/README.md))

### `SEC-478` — kernel_speculative_gadgets (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** NEVER assume hardware MDS=full mitigations neutralize kernel Spectre-v1 gadgets when untrusted threads can co-locate on sibling SMT threads.
- **WHEN:** Hardening OS kernels against transient memory disclosure while keeping SMT/hyperthreading enabled with default mds=full mitigations
- **WHY:** Branch-guarded user-controlled values used in pointer arithmetic or array offsets followed by speculative dereferences still populate microarchitectural fill/load buffers that a co-located sibling thread can sample via MDS even under mds=full.
- **PROOF:** CVE-2023-0458 (do_prlimit) and CVE-2023-0459 (copy_from_user) in google/security-research pocs/cpus/spectre-gadgets/README.md ([source](https://github.com/google/security-research/blob/master/pocs/cpus/spectre-gadgets/README.md))

### `SEC-483` — cryptographic_implementation_isolation (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** NEVER rely solely on constant-time, branch-free cryptographic implementations like X25519 to defend private keys against co-scheduled sibling hyperthreads.
- **WHEN:** Running BoringSSL or other constant-time elliptic-curve operations on SMT-enabled x86 CPUs susceptible to MDS/RIDL/MLPDS without core isolation
- **WHY:** Constant-time control flow and memory-access patterns still transfer intermediate key bytes through CPU load and line-fill buffers, allowing a sibling hyperthread with TSX/MDS to recover the full private key over iterative runs.
- **PROOF:** MDS/MLPDS X25519 exploit in google/security-research pocs/cpus/mds-x25519/README.md ([source](https://github.com/google/security-research/blob/master/pocs/cpus/mds-x25519/README.md))

### `SEC-487` — hardware_rng_consumption (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** NEVER consume the register output of x86 RDRAND without checking that the Carry Flag (CF == 1) confirms valid hardware entropy generation.
- **WHEN:** Consuming hardware randomness from RDRAND in bootloaders, kernels, cryptographic libraries, or confidential computing workloads
- **WHY:** When hardware RNG fails or is subverted to fail safely by microcode patches, RDRAND returns a deterministic constant (such as 4) with CF=0; callers that omit the CF==1 check silently ingest predictable zero-entropy constants as cryptographic randomness.
- **PROOF:** google/security-research pocs/cpus/entrysign/README.md (EntrySign RDRAND constant-4 with CF=0 PoC) ([source](https://github.com/google/security-research/blob/master/pocs/cpus/entrysign/README.md))

### `SEC-491` — http_request_smuggling (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** NEVER validate streaming HTTP body byte counts against Content-Length concurrently with or after forwarding the chunk to the underlying transport sink.
- **WHEN:** Implementing proxy or WASI-HTTP body streams that enforce Content-Length framing on untrusted guest or client writes.
- **WHY:** Even when the parallel length check detects an overflow and returns an error to the caller, the overflowing final chunk has already been handed to the transport and emitted on the wire, enabling HTTP request/response smuggling.
- **PROOF:** bytecodealliance/wasmtime GHSA-w2v8-7333-jx5p ([source](https://github.com/bytecodealliance/wasmtime/security/advisories/GHSA-w2v8-7333-jx5p))

### `SEC-496` — observability_ui_xss (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** NEVER treat metric or stat names as trusted constants in HTML admin renderers when telemetry plugins derive dynamic stat keys from request headers or paths.
- **WHEN:** Rendering internal counters, gauges, or histograms in an admin web interface alongside features like per-method gRPC stats that embed `:path` segments into stat names.
- **WHY:** Sanitizing only string values while emitting stat names raw allows unauthenticated traffic to poison cached telemetry keys with JavaScript payloads, yielding stored XSS on the privileged same-origin admin interface.
- **PROOF:** envoyproxy/envoy GHSA-pv9h-4fxf-7vrg (CVE-2026-73546) ([source](https://github.com/envoyproxy/envoy/security/advisories/GHSA-pv9h-4fxf-7vrg))

### `SEC-499` — backpressure_and_rate_limiting (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** NEVER enforce peer RPC rate limits only at response-egress time after reading from storage and materializing full payloads in memory.
- **WHEN:** Serving bulk P2P data requests (e.g., `DataColumnsByRange` or `DataColumnsByRoot`) where database generation vastly outpaces throttled network egress.
- **WHY:** Responses are produced far faster than the egress rate limiter drains them, queuing gigabytes of un-sent sidecars per peer in unbounded memory until the node OOMs.
- **PROOF:** sigp/lighthouse GHSA-rvxr-393q-q925 ([source](https://github.com/sigp/lighthouse/security/advisories/GHSA-rvxr-393q-q925))

### `SEC-502` — v8_heap_oob_escalation (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** NEVER place raw unboxed double array backing stores inline or adjacently accessible to tagged object metadata without pointer-cage or abort guards
- **WHEN:** designing JS engine heap layouts for unboxed floating-point arrays alongside tagged object headers
- **WHY:** An off-by-one OOB write or read on an adjacent unboxed double array directly corrupts length or elements fields of neighboring JS objects, trivially yielding addrof/fakeobj arbitrary heap R/W.
- **PROOF:** V8 TurboFan CheckBounds elimination research notes OOB access on unboxed double arrays overwrites adjacent object length/elements pointers to construct addrof/fakeobj heap R/W. ([source](https://doar-e.github.io/blog/2019/05/09/circumventing-chromes-hardening-of-typer-bugs/))

### `SEC-507` — site_isolation_granularity (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** NEVER treat eTLD+1 site grouping as origin-equivalent security isolation for mutually untrusted subdomains sharing hosting infrastructure
- **WHEN:** deploying multi-tenant user content on subdomains under a shared eTLD+1 with Site Isolation
- **WHY:** Browsers historically group subdomains under the same eTLD+1 renderer process for web compatibility, letting one compromised subdomain use Spectre-v1 to leak credentials from sibling subdomains.
- **PROOF:** IEEE S&P research on browser process-isolation granularity demonstrated that eTLD+1 process sharing exposes sibling subdomains to in-process Spectre-v1 cross-origin memory disclosure. ([source](https://www.computer.org/csdl/proceedings-article/sp/2026/606500b780/2bojwp9PZba))

### `SEC-508` — site_isolation_side_effects (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** DO NOT spawn unbounded per-site renderer processes or expose unpartitioned OS/DNS caches across isolated sites without per-site quotas and partitioning
- **WHEN:** translating web origin boundaries into OS-level processes in a Site-Isolated browser
- **WHY:** Moving isolation to OS processes lets malicious pages force cross-site process proliferation to exhaust OS limits or infer/poison shared host DNS caches across supposedly isolated sites.
- **PROOF:** USENIX Security research on Site Isolation side-effects demonstrated malicious origins can trigger OS-level resource exhaustion and DNS cache poisoning through shared host infrastructure. ([source](https://www.youtube.com/watch?v=ZYoyh5R4Dn8))

### `SEC-512` — io_uring_cross_ring (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** DO NOT transfer fixed file descriptors across io_uring instances via io_msg_ring with ad-hoc reference counting
- **WHEN:** Sending messages or passing fixed-file slots between separate io_uring contexts via io_msg_ring
- **WHY:** Divergent ownership rules between cross-ring message targets and local fixed-file tables cause premature reference drops when the source or target ring closes asynchronously.
- **PROOF:** CVE-2022-3910, reference-counting flaw in io_msg_ring handling of fixed files causing UAF ([source](https://vulnerabilityresearchweekly.com/posts/kernel-privilege-escalation-via-io-uring))

### `SEC-515` — stack_pivot_mitigations (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** DO NOT assume SMEP or NX blocks ROP payloads stored in regular anonymous userspace memory.
- **WHEN:** Modeling kernel ROP and stack-pivot risks when user pages remain aliased in the kernel linear mapping.
- **WHY:** NX and SMEP block setting RIP to non-executable user mappings, whereas redirecting RSP to the linear-mapped alias of anonymous user memory can supply ROP frames without executing user pages.
- **PROOF:** Issue #11 in linux-kernel-defence-map/blob/master/issues.md (Andy Lutomirski and Kees Cook exchange on setting RSP rather than RIP to point at anonymous user memory). ([source](https://github.com/a13xp0p0v/linux-kernel-defence-map/blob/master/issues.md))

### `SEC-521` — command_detection (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** DO NOT match directory-enumeration commands solely on bare names like 'ls' or 'find' without normalizing GNU prefixes and absolute binary paths.
- **WHEN:** When detecting agent snooping (AS3) against peer skill directories such as ~/.claude/skills across macOS and Linux environments.
- **WHY:** Invoking GNU-prefixed Homebrew binaries ('gls', 'gfind') or absolute paths ('/usr/local/bin/gls') bypasses bare-command regexes while enumerating the exact same sensitive skill directories.
- **PROOF:** tests/nodes/analyzers/test_skill_installation_patterns.py (test_actual_skill_enumeration_is_still_reported) parametrizes ['ls', 'find', 'dir', 'gls', 'gfind', '/usr/local/bin/gls'] against ~/.claude/skills and asserts AS3 is reported for every variant. ([source](https://github.com/NVIDIA/SkillSpector/blob/main/tests/nodes/analyzers/test_skill_installation_patterns.py))

### `SEC-525` — ssrf_imds_detection (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** NEVER restrict SSRF metadata and loopback blocklists or detectors solely to RFC1918 ranges, 127.0.0.1, and 169.254.169.254 while omitting 0.0.0.0, IPv6 IMDS, and CGNAT metadata IPs.
- **WHEN:** When detecting or blocking Server-Side Request Forgery against cloud instance metadata services (IMDS) and local host services.
- **WHY:** Alibaba Cloud IMDS runs on 100.100.100.200 (CGNAT 100.64.0.0/10, outside RFC1918), AWS IMDS over IPv6 listens on fd00:ec2::254, and 0.0.0.0 routes to the local host on Linux/macOS—meaning standard RFC1918 + 169.254.169.254 checks miss live credential-theft paths.
- **PROOF:** src/skillspector/nodes/analyzers/static_patterns_ssrf.py explicitly includes 100.100.100.200 (Alibaba Cloud) and fd00:ec2::254 (AWS IMDS over IPv6) in SSRF1_ENDPOINT_PATTERNS and 0.0.0.0 plus [::1] in SSRF2_PATTERNS. ([source](https://github.com/NVIDIA/SkillSpector/blob/main/src/skillspector/nodes/analyzers/static_patterns_ssrf.py))

### `SEC-576` — kerberos_service_accounts (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** DO NOT assign static human-managed passwords to Active Directory service accounts configured with Service Principal Names
- **WHEN:** Provisioning SQL, IIS, or third-party enterprise application service accounts in Active Directory without Group Managed Service Accounts (gMSA)
- **WHY:** Any authenticated domain account can legitimately request TGS tickets for any SPN without triggering privilege alerts, exposing weak or infrequently rotated service passwords to silent offline brute-force recovery.
- **PROOF:** NSA and CISA AA23-278A (2023) highlighted service accounts with SPNs as prime Kerberoasting targets because any valid domain user can request service tickets encrypted with the service account's credential for offline cracking. ([source](https://www.cisa.gov/news-events/cybersecurity-advisories/aa23-278a))

### `SEC-432` — csprng_fork_safety (`SCAR-S2` · `CRAFT` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** DO NOT replace MADV_WIPEONFORK page zeroing with userspace getpid() checks or enable fork-unsafe RNG buffering in forking workers.
- **WHEN:** Optimizing userspace CSPRNG throughput in C/C++ services that may spawn child processes or run in containers.
- **WHY:** Libc implementations can cache getpid() or encounter recycled PIDs, while RAND_enable_fork_unsafe_buffering silently shares buffered entropy across parent and child processes.
- **PROOF:** BoringSSL rand documentation flags RAND_enable_fork_unsafe_buffering as hazardous across forks and relies on MADV_WIPEONFORK on Linux 4.14+ kernels to avoid getpid() overhead and caching traps. ([source](https://boringssl.googlesource.com/boringssl/+/HEAD/include/openssl/rand.h))

### `SEC-433` — early_boot_entropy (`SCAR-S2` · `CRAFT` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** DO NOT fall back to non-blocking /dev/urandom when getrandom(2) blocks during early boot in entropy-starved containers.
- **WHEN:** Handling startup stalls of cryptographic daemons inside minimal cloud VMs or headless containers without hardware RNGs.
- **WHY:** getrandom(2) blocks specifically because the kernel CRNG lacks entropy; bypassing it reads predictable pre-seed state and reintroduces factorable keys and guessable session tokens.
- **PROOF:** Linux getrandom(2) man7 specification and Debian/LWN early-boot hang reports establish that blocking occurs strictly until the kernel CRNG finishes initialization. ([source](https://man7.org/linux/man-pages/man2/getrandom.2.html))

### `SEC-434` — csprng_vm_snapshots (`SCAR-S2` · `CRAFT` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** NEVER seal a VM golden image or container template while /var/lib/systemd/random-seed remains populated on disk.
- **WHEN:** Preparing base OS images in cloud or hypervisor pipelines (sysprep or cloud-init) for multi-instance cloning.
- **WHY:** systemd-random-seed restores the saved seed into the kernel entropy pool at early boot, forcing every cloned instance to share identical initial CRNG state until external entropy diverges.
- **PROOF:** Arch Linux and systemd-random-seed operational documentation confirm saved seed files feed the kernel entropy pool on early boot, colliding cloned VM RNG states unless cleared during templating. ([source](https://bbs.archlinux.org/viewtopic.php?id=272440))

### `SEC-447` — transparency_log_ops (`SCAR-S2` · `CRAFT` · `CODE-PROVABLE:tla_dst_chaos`)
- **DON'T:** NEVER run concurrent transparency log writers on S3-compatible stores lacking atomic operations or without claimant filters
- **WHEN:** Operating multi-instance CT or Rekor-style tile-based transparency logs over cloud object storage
- **WHY:** Object stores without strict atomic compare-and-swap let simultaneous writers corrupt or fork Merkle tree state, while unfiltered public append endpoints allow unbounded log-bloat spam.
- **PROOF:** Boneff and Ng (Google TrustFabric, Tessera, Transparency.dev Summit 2025) warned "not all S3 compliant storage systems are equal" for tree atomicity and noted Tessera performs no payload filtering—servers must enforce root and age limits. ([source](https://transparency.dev/pdfs/summit2025/tessera.pdf))

### `SEC-126` — application_security (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT deploy security-by-design abstractions (such as parameter binding frameworks) to teams without developer comprehension and dedicated testing budgets.
- **WHEN:** When building applications under cost-driven delivery schedules where security complexity increases engineering and QA cost.
- **WHY:** Because secure programming demands extra expertise and testing cost that market incentives penalize, developers who do not understand protective abstractions perceive them as obstacles and actively work around them, reintroducing SQLi, XSS, CSRF, certificate-check failures, and buffer overflows.
- **PROOF:** "SQL injection is 17 years old. Why is it still around?" explains that developers routinely work around security-by-design mechanisms they do not understand when those controls feel in the way under cost and testing pressure. ([source](https://security.stackexchange.com/a/128413))

### `SEC-133` — rsa_key_sizing (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT size production RSA keys by extrapolating the linear academic factoring curve ((year - 2000) * 32 + 512 bits).
- **WHEN:** Selecting RSA modulus bit lengths for long-term signatures or data encryption against state or well-resourced adversaries.
- **WHY:** Academic demos use spare compute and lag behind state-level CPU/dedicated hardware (e.g., Batch NFS) and key-generator flaws, leaving linearly extrapolated keys vulnerable prematurely.
- **PROOF:** Academic factoring reached 862-bit RSA-260 in 10 days on spare GPU time, while well-funded agencies, dedicated Batch NFS hardware, and flawed Smart Card RNGs exceed academic benchmarks. ([source](https://crypto.stackexchange.com/a/1982))

### `SEC-212` — oauth_provider_redirect_misconfiguration (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT leave the domain-specific redirect URI field blank in third-party OAuth application settings such as Facebook Login app configurations.
- **WHEN:** Configuring an OAuth relying-party application on an identity provider portal where the redirect URI setting is optional.
- **WHY:** When the application's domain-specific redirect field is left empty in Facebook's app configuration, Facebook itself acts as an open redirect during user login processing, enabling third parties to abuse the trusted provider's authorization URL to bounce victims and exfiltrate authorization flows to attacker domains.
- **PROOF:** Facebook OAuth blank-redirect-field open redirect behavior documented in the Covert Redirect practitioner analysis. ([source](https://security.stackexchange.com/questions/57143/can-someone-explain-the-covert-redirect-vulnerability-in-oauth-and-openid))

### `SEC-215` — access_token_lifetime_bounds (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT issue non-expiring ("good-till-revoked") access tokens without refresh tokens to clients interacting with distributed resource servers.
- **WHEN:** Designing OAuth 2.0 token lifecycles for web, mobile, or multi-service API consumers.
- **WHY:** A single good-till-revoked access_token sent across every API endpoint turns any incidental disclosure—such as a logged query string on an insecure resource server or a cleartext HTTP hop—into permanent, unrevoked account compromise, whereas short-lived access tokens force expiration before leaked tokens can be exploited long-term.
- **PROOF:** OAuth 2.0 expiring-token and refresh-token threat dissection comparing 1-hour access + refresh tokens against indefinite access tokens. ([source](https://security.stackexchange.com/questions/87119/how-secure-are-expiring-tokens-and-refresh-tokens))

### `SEC-216` — refresh_token_breach_detection (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT allow old access tokens to remain valid after refresh or ignore refresh-token calls arriving before the current access token expires.
- **WHEN:** Operating an API backend that issues short-lived access tokens and long-lived refresh tokens to mobile or client apps.
- **WHY:** Without invalidating previously minted access tokens upon refresh, a compromised refresh token lets an attacker silently mint parallel sessions undetected; invalidating prior access tokens forces the attacker and legitimate client to repeatedly kick each other out via pre-expiration refreshes, giving the API a clear breach signal to revoke the refresh token immediately.
- **PROOF:** Refresh-token compromise detection mechanism via single-active-chain invalidation and pre-expiry refresh collision detection (Security StackExchange). ([source](https://security.stackexchange.com/questions/113273/how-does-a-refresh-token-help))

### `SEC-217` — oauth_token_database_rehydration (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT persist third-party OAuth access tokens in your application database solely to re-inject them into user cookies after cookies are cleared.
- **WHEN:** Implementing third-party OAuth logins where users may clear browser cookies and return to the application.
- **WHY:** Re-hydrating a stored privileged OAuth token into a returning user's cookies requires proving the returning visitor's identity first, forcing you to build and secure a redundant local password layer just to hand back an access token they already granted while turning your database and disk-backed session storage into a high-value plaintext token target.
- **PROOF:** OAuth 2.0 database token-storage and cookie-rehydration anti-pattern dissection (Security StackExchange practitioner analysis). ([source](https://security.stackexchange.com/questions/72475/should-we-store-accesstoken-in-our-database-for-oauth2))

### `SEC-219` — email_recovery_takeover_chain (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT rely on automated email-based password resets when users sign up with disposable or aging third-party email accounts without secondary protections.
- **WHEN:** Operating account-recovery workflows for web applications where users reuse passwords or abandon old email addresses.
- **WHY:** Automated email password resets reduce every downstream account's security to the lifecycle of its recovery inbox; an attacker can re-register an expired email account (as occurred in the Twitter executive breach via an expired Hotmail address) to reset passwords and exploit password reuse across linked services.
- **PROOF:** Twitter upper-management compromise via expired Hotmail account takeover and password reuse (Security StackExchange practitioner case citation). ([source](https://security.stackexchange.com/questions/4032/isnt-oauth-openid-facebook-connect-and-others-crazy-from-a-security-standpoi))

### `SEC-325` — b2b_security_vendor_supply_chain (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER assume a Seed or Series A security, SOAR, or identity vendor is too small to attract targeted compromise attempts.
- **WHEN:** When defining the threat model and security budget for an early-stage startup building security automation, SOAR, or identity infrastructure.
- **WHY:** Adversaries do not target early-stage security or identity vendors for the startup's own data; they compromise the vendor specifically to pivot into downstream client companies' security infrastructure, as happened in the JumpCloud breach and across crypto.
- **PROOF:** HN practitioner dogman144 in "Show HN: Tracecat – Open-source security alert automation / SOAR alternative" citing the JumpCloud identity breach and heavy 24-month targeting of security, SOAR, and identity vendors to pivot into client companies. ([source](https://news.ycombinator.com/item?id=39819458))

### `SEC-326` — soc2_compliance_security_theatre (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT treat passing a SOC 2 audit as proof of endpoint security without verifying strict MDM and EDR enforcement.
- **WHEN:** When implementing compliance checklists and corporate endpoint security programs at a growing software or security startup.
- **WHY:** Much of SOC 2's language is suggestive rather than strictly mandatory, allowing organizations to obtain a compliance certificate as security theatre while weak MDM and EDR implementation still leaves endpoints vulnerable to takeover.
- **PROOF:** HN practitioner neochris in "Show HN: Tracecat – Open-source security alert automation / SOAR alternative" noting that SOC 2 can be security theatre because its language is largely suggestive and security depends on how MDM and EDR are actually implemented. ([source](https://news.ycombinator.com/item?id=39819458))

### `SEC-327` — startup_siem_overengineering (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT deploy a full enterprise SIEM platform (such as Panther) at a small startup when lightweight API alert scripts suffice.
- **WHEN:** When standing up initial detection and response (D&R) monitoring for a small startup with limited security engineering capacity.
- **WHY:** Heavy SIEM platforms add high operational and maintenance overhead before a small team needs them, whereas simple Python scripts polling native GSuite, SSO, and CloudTrail boilerplate alerts via API deliver essential visibility with minimal burden.
- **PROOF:** HN practitioner dogman144 in "Show HN: Tracecat – Open-source security alert automation / SOAR alternative" advising small startups against Panther or a full SIEM in favor of Python scripts piping GSuite, SSO, and CloudTrail API alerts. ([source](https://news.ycombinator.com/item?id=39819458))

### `SEC-328` — linux_patch_management (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT apply OS security package upgrades without automatically restarting dependent services (via needrestart or distro hooks) and handling kernel updates via reboot or live patching.
- **WHEN:** Operating Debian or RHEL production servers where security patches and kernel updates are deployed continuously.
- **WHY:** Updating packages on disk leaves already-running daemons and kernels executing unpatched code in memory, keeping patched vulnerabilities exploitable until dependent processes are restarted or the kernel is rebooted or live-patched.
- **PROOF:** HN veterans marcobarco and gnufx in the Matrix.org security breach post-mortem thread discussing needrestart, unattendedupgrades, Debian dependent-process restarts, and kernel reboots versus RHEL live kernel patching. ([source](https://news.ycombinator.com/item?id=19857744))

### `SEC-329` — linux_package_management (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT layer a second package manager like Guix or Nix onto an RPM or dpkg base system solely for minor dependency differences when standard package backporting suffices.
- **WHEN:** Managing production Linux hosts whose software requirements are not radically different from the base distribution.
- **WHY:** Running two independent packaging systems forces security teams to track advisories, patching workflows, and undocumented interactions across both ecosystems simultaneously, creating blind spots where vulnerabilities go unpatched.
- **PROOF:** HN veteran gnufx in the Matrix.org security breach post-mortem thread comparing Guix/Nix package definitions against backporting dpkg/rpm packages and warning about tracking two packaging systems. ([source](https://news.ycombinator.com/item?id=19857744))

### `SEC-330` — backport_maintenance_opsec (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT maintain custom backported dpkg or rpm packages in production without automated checks alerting on new upstream releases.
- **WHEN:** Backporting specific packages on Debian or RHEL servers instead of relying solely on default distribution repositories.
- **WHY:** Custom backports sit outside standard distribution security update streams, so without automated new-release monitoring, patched upstream fixes are silently missed while operators assume the host is covered by base OS updates.
- **PROOF:** HN veteran gnufx in the Matrix.org security breach post-mortem thread noting that Debian package backports require automated checking for new upstream releases. ([source](https://news.ycombinator.com/item?id=19857744))

### `SEC-331` — cicd_infrastructure_ops (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT add self-hosted CI/CD infrastructure (such as a self-hosted GitLab CI instance) or churn through CI platforms when your team already operates a familiar, working runner setup.
- **WHEN:** Evaluating build and deployment tooling for security-sensitive production services with a small operations team.
- **WHY:** Each additional self-hosted CI service becomes another critical function and attack surface that must be hardened and patched, while frequent CI migrations trade deep team familiarity for misconfiguration risk.
- **PROOF:** HN veteran Arathorn in the Matrix.org security breach post-mortem thread explaining why Matrix stayed on Buildkite rather than migrating Jenkins->Travis->Circle->Buildkite->GitLab and self-hosting gitlab.matrix.org for CI. ([source](https://news.ycombinator.com/item?id=19857744))

### `SEC-332` — cryptographic_protocol_selection (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT equate a lower historical CVE count in a newer, less prevalent protocol or tool like Mosh with freedom from latent or future severe vulnerabilities compared to OpenSSH and OpenSSL.
- **WHEN:** Selecting remote-access or cryptographic tooling based on historical vulnerability counts and perceived attack-surface simplicity.
- **WHY:** Older, ubiquitous tools like OpenSSH and OpenSSL accumulate more disclosed CVEs primarily due to longer exposure and heavier scrutiny; newer tools can still harbor undiscovered flaws or introduce serious bugs during future development.
- **PROOF:** HN veteran acct1771 quoting Mosh's own security assessment in the Matrix.org security breach post-mortem thread comparing Mosh's track record to OpenSSH and OpenSSL. ([source](https://news.ycombinator.com/item?id=19857744))

### `SEC-340` — elevator_machine_room_controller_security (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER leave elevator motor/machine rooms weakly secured while trusting cab or hallway fixtures to enforce access controls, because the controller cabinet houses all motion and door logic.
- **WHEN:** When designing or auditing physical security boundaries around multi-floor traction or hydraulic elevator systems.
- **WHY:** Cab buttons, hall lanterns, and fixtures contain virtually no independent decision-making circuitry; every motor command, door-operator signal, and safety/routing circuit wires back to the machine-room controller cabinet.
- **PROOF:** Howard Payne and Deviant Ollam (SecTor 2014, "Elevator Hacking") dissect a Dover hydraulic controller cabinet to demonstrate that all motion, door, and fixture logic is centralized in the machine-room box. ([source](https://www.youtube.com/watch?v=QM13-o1Fcxc))

### `SEC-343` — red_team_engagement_scoping (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER scope, sell, or evaluate standalone physical covert entry (such as latch slipping or under-door tools) or standard penetration tests as "red teaming" or "purple teaming."
- **WHEN:** When procurement, security leadership, or consulting teams define rules of engagement and deliverables for offensive assessments.
- **WHY:** Because offensive security lacks binding terminology standards, rebranding a basic pentest or covert break-in as "red" or "purple" teaming lets vendors charge double without delivering true full-scope adversarial emulation or defensive integration.
- **PROOF:** Deviant Ollam (SANS ICS Summit 2018, "You’re Probably Not Red Teaming") cites Chris Gates, Nickerson, Dave Kennedy, and Carlos Perez to call out relabeled covert entry demos and double-billed "purple team" pentests. ([source](https://www.youtube.com/watch?v=S75Fti-7Y9Q))

### `SEC-345` — pacs_ownership_governance (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER allow Physical Access Control Systems (badge readers and electronic door controllers) to sit in an unowned boundary between physical facilities and IT/infosec teams.
- **WHEN:** When assigning operational ownership, monitoring, and hardening responsibility across physical, digital, and human security domains.
- **WHY:** Attackers specifically target crossover systems where physical locks meet network/electronic infrastructure because ambiguous ownership leaves tamper alerts unwired, firmware unpatched, and logs unmonitored by both teams.
- **PROOF:** Deviant Ollam (SANS ICS Summit 2018, "You’re Probably Not Red Teaming") credits Nickerson on attacking the "juicy overlap spots" like physical access control systems where nobody clearly owns or manages the system. ([source](https://www.youtube.com/watch?v=S75Fti-7Y9Q))

### `SEC-350` — pacs_cloning_visual_detection (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT rely on spotting overt electronic cloning hardware like a Proxmark at badge readers to detect cloned-credential intrusions.
- **WHEN:** When monitoring physical security cameras or reception checkpoints for RFID/NFC badge replay and credential cloning attacks.
- **WHY:** Once an attacker captures badge data, they can clone the credential onto ordinary-looking key fobs or subdermal RFID implants in their hands, presenting a completely natural gesture at the reader.
- **PROOF:** Deviant Ollam (SANS ICS Summit 2018, "You’re Probably Not Red Teaming") demonstrates his wife opening a controlled door using a cloned credential stored in a subdermal hand implant rather than visibly holding a Proxmark. ([source](https://www.youtube.com/watch?v=S75Fti-7Y9Q))

### `SEC-365` — covert_entry_attack_prioritization (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT treat single-pin lockpicking as a primary entry method in physical penetration tests or threat models.
- **WHEN:** Planning covert building entry tactics or prioritizing physical security defenses for commercial sites.
- **WHY:** Real covert entry teams almost never waste time single-pin picking door cylinders when exposed hinge pins, un-deadlocked latches, and sensor bypasses grant entry in seconds without cylinder manipulation.
- **PROOF:** DeviantOllam on freeCodeCamp Talks ("Tactics of Physical Pen Testers"), stating that pin manipulation with lockpicks is roughly the ninth item on his covert entry team's list of tactics and debunking the myth that physical pentesters rely on picking doors at 2 AM. ([source](https://www.youtube.com/watch?v=VJ4FDOw9NcI))

### `SEC-380` — network_closet_physical_perimeter (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT house routers, switches, or core network gear with accessible console ports behind standard drywall and unhardened interior doors.
- **WHEN:** When designing or auditing physical security boundaries for data closets, IDF/MDF rooms, and enterprise network infrastructure.
- **WHY:** Careful network segmentation and logical access controls become meaningless if a physical intruder can defeat cheap drywall or Home Depot-grade doors and plug console cables directly into the underlying network hardware.
- **PROOF:** Deviant Ollam (SANS Offensive Operations webcast) emphasizes from his sysadmin background that physical access allowing an attacker to plug console cables into network gear compromises the entire environment regardless of logical security, undermining network defenses via cheap walls and doors. ([source](https://www.youtube.com/watch?v=raBMFqZRB0s))

### `SEC-388` — after_hours_deadbolt_usage (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT leave an installed interior thumb-turn deadbolt unlocked overnight in a closed, low-occupancy building out of misplaced fear of violating fire egress rules.
- **WHEN:** Locking up a low-occupancy commercial or office facility at night (such as 3:00 AM after hours) when a deadbolt is already mounted on the exit door.
- **WHY:** Leaving the deadbolt unthrown leaves only the panic latch holding the door, letting an attacker trip the interior crash bar or exit paddle through the door gap when throwing the thumb-turn deadbolt is code-compliant in a low-occupancy building.
- **PROOF:** Wild West Hackin' Fest ("I'll Let Myself In: Tactics of Physical Pen Testers", part 3): nighttime 3:00 AM penetration of a low-occupancy structure where the facility failed to set an existing thumb-turn deadbolt right on the door. ([source](https://www.youtube.com/watch?v=rnmcRTnTNC8))

### `SEC-402` — vulnerability_audit_prioritization (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT allocate Java security auditing or hardening effort evenly across all fifty-plus architectural subcomponents
- **WHEN:** When prioritizing a large multi-component runtime architecture for security auditing or attack-surface reduction.
- **WHY:** Half of all remotely exploitable vulnerabilities cluster in five components—Deployment, 2D, Libraries, JavaFX, and AWT—wasting uniform effort.
- **PROOF:** Brian Gorenc and Jasiel Spelman (Black Hat USA 2013) analyzing 120+ Java bugs (2011-2013) and finding five components produced 50% of remotely exploitable flaws. ([source](https://www.youtube.com/watch?v=HO0CkhndCQQ))

### `SEC-403` — patch_regression_assumption (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER assume a single vendor patch release eliminates future vulnerabilities in historically defect-heavy components
- **WHEN:** When evaluating residual risk in Java Deployment or 2D subsystems immediately after a quarterly patch.
- **WHY:** Deployment and 2D required fixes in every single release from 2011 to 2013, including double-digit flaws in one patch, proving persistent fragility.
- **PROOF:** Brian Gorenc and Jasiel Spelman (Black Hat USA 2013) showing Java Deployment and 2D had patched bugs in every single release, with double-digit flaws in February 2013. ([source](https://www.youtube.com/watch?v=HO0CkhndCQQ))

### `SEC-404` — cvss_privilege_calibration (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT accept vendor CVSS severity scores for client-side applets without checking the assumed user privilege level
- **WHEN:** When triaging remediation or comparing vulnerability severity using vendor-published risk matrices.
- **WHY:** Scoring applets assuming administrative privileges inflates severity ratings compared to standard least-privilege desktop deployments.
- **PROOF:** Brian Gorenc (Black Hat USA 2013) noting Oracle's risk matrix assumes administrative privileges for applet/Web Start CVSS scoring even though most users do not run as admin. ([source](https://www.youtube.com/watch?v=HO0CkhndCQQ))

### `SEC-408` — java_component_attack_surface_triage (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT deprioritize Java 2D, Sound, JavaFX, or Deployment components during security audits and patching.
- **WHEN:** When triaging attack surface and vulnerability backlogs across Java runtime installations.
- **WHY:** Zero-day submissions heavily cluster in these components, yielding 36% of ZDI Java bugs with CVSS >= 9 (9.28 average) and active exploitation in the wild.
- **PROOF:** Black Hat USA 2013 ('Java Every-Days: Exploiting Software Running on 3 Billion Devices'): ZDI zero-day submissions clustered in 2D, Sound, JavaFX, Deployment, and libraries, with 36% scoring CVSS >= 9 (9.28 avg). ([source](https://www.youtube.com/watch?v=HO0CkhndCQQ))

### `SEC-410` — vulnerability_management_cvss_triage (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER drive vulnerability remediation SLAs solely off CVSS High or Critical severity scores.
- **WHEN:** When prioritizing patch backlogs across enterprise servers and software stacks with limited engineering capacity.
- **WHY:** Roughly 88% of NVD vulnerabilities that are never attacked are scored High or Critical, wasting scarce remediation bandwidth while active threats remain unpatched.
- **PROOF:** Black Hat ('Those Don't Matter! Effective Prioritization Through Exploit Prediction'): Kenna/Cyentia NVD analysis found ~88% of vulnerabilities that are never attacked carry High or Critical CVSS scores. ([source](https://www.youtube.com/watch?v=dtexyHPSbkU))

### `SEC-412` — cve_volume_exhaustion_triage (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER attempt uniform remediation across every newly issued CVE after MITRE's CNA expansion.
- **WHEN:** When managing enterprise vulnerability intake following distributed CNA CVE numbering spikes.
- **WHY:** Distributed CNAs sharply inflate total CVE volume, yet only ~2% of vulnerabilities face real exploitation, causing remediation queues to stall on irrelevant noise.
- **PROOF:** Black Hat ('Those Don't Matter! Effective Prioritization Through Exploit Prediction'): Kenna/Cyentia research showed distributed CNAs spiked CVE counts while only ~2% of named vulnerabilities actually matter. ([source](https://www.youtube.com/watch?v=dtexyHPSbkU))

### `SEC-413` — microcode_sidechannel_blanket_patching (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT mandate blanket microcode and full-stack patching for side-channel flaws without risk triage.
- **WHEN:** When responding to multi-layer CPU/hardware vulnerabilities like Meltdown and Spectre across heterogeneous servers.
- **WHY:** Microcode and multi-layer updates impose heavy operational complexity across the stack, consuming engineering time needed to remediate actively exploited threats.
- **PROOF:** Black Hat ('Those Don't Matter! Effective Prioritization Through Exploit Prediction'): Speakers cited Meltdown and Spectre microcode/stack patching as infeasible to fix universally across modern servers under real time constraints. ([source](https://www.youtube.com/watch?v=dtexyHPSbkU))

### `SEC-414` — vulnerability_signal_filtering (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER route raw vulnerability scanner telemetry straight into remediation queues without exploit-prediction filtering.
- **WHEN:** When operating enterprise vulnerability sensor networks with constrained security analyst headcount.
- **WHY:** Raw sensor output mirrors high-noise IDS false positives, drowning scarce analysts in non-actionable alerts and delaying fixes for genuine exposures.
- **PROOF:** Black Hat ('Those Don't Matter! Effective Prioritization Through Exploit Prediction'): Speakers equated unfiltered vulnerability sensor data to un-tuned IDS alert floods overwhelming limited security teams. ([source](https://www.youtube.com/watch?v=dtexyHPSbkU))

### `SEC-415` — vuln_prioritization_recency_trap (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT prioritize vulnerability remediation solely by CVE publication recency or focus exclusively on newly released patches.
- **WHEN:** When triaging enterprise vulnerability backlogs and allocating limited patching capacity across production assets.
- **WHY:** Focusing only on newly disclosed vulnerabilities misses the large body of older, actively exploited CVEs (such as 2014–2015 flaws still exploited years later and 2017 CVEs topping 2018 exploitation counts), leaving core attack paths unpatched.
- **PROOF:** Black Hat talk 'Those Don't Matter! Effective Prioritization Through Exploit Prediction' (Kenna Security, part 3), reporting 2018 exploitation data where the most exploited vulnerability was from 2017 while 2014–2015 vulnerabilities continued driving daily threats. ([source](https://www.youtube.com/watch?v=dtexyHPSbkU))

### `SEC-417` — vuln_vendor_stratification (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT apply a single coarse vendor-level release-to-exploit policy to Microsoft vulnerabilities the way you might for Apple or Mozilla.
- **WHEN:** When stratifying vulnerability remediation policies and exploit timelines by software vendor or product family.
- **WHY:** While Apple and Mozilla vulnerabilities exhibit slower release-to-exploitation timelines in the wild, Microsoft vulnerabilities span the entire timeline spectrum and fail to separate exploited from benign CVEs without deeper vulnerability-level data.
- **PROOF:** Black Hat talk 'Those Don't Matter! Effective Prioritization Through Exploit Prediction' (Kenna Security, part 3), contrasting clear release-to-exploit separation in Apple and Mozilla against wide, unseparated spread across Microsoft vulnerabilities. ([source](https://www.youtube.com/watch?v=dtexyHPSbkU))

### `SEC-418` — vuln_severity_slice_granularity (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT rely on coarse 'Critical'-only severity slicing—even with real-time dynamic feeds—as a sufficient vulnerability remediation policy.
- **WHEN:** When automating dynamic vulnerability queues to decide which findings enter immediate remediation workflows.
- **WHY:** Real-time feeds filtered merely by broad severity buckets like 'Critical' lack the per-vulnerability feature granularity required to distinguish actively exploited flaws from unexploited ones, misallocating scarce remediation time.
- **PROOF:** Black Hat talk 'Those Don't Matter! Effective Prioritization Through Exploit Prediction' (Kenna Security, part 3), explaining why dynamic real-time 'Critical' slicing still lacks per-vulnerability granularity to target exploited threats efficiently. ([source](https://www.youtube.com/watch?v=dtexyHPSbkU))

### `SEC-419` — vuln_scoring_empirical_validation (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT deploy intuition-driven internal vulnerability scoring rubrics into production without validating them against exploitation telemetry.
- **WHEN:** When building custom risk-scoring formulas based on assumed attacker payoff or box-level reachability.
- **WHY:** Human intuitions about the exploitation process frequently diverge from real-world attacker behavior; unvalidated scoring rules prioritize theoretical risk over vulnerabilities that actually trigger exploitation events in production environments.
- **PROOF:** Black Hat talk 'Those Don't Matter! Effective Prioritization Through Exploit Prediction' (Kenna Security, part 4), noting that internal heuristics around attacker gain and host reachability are intuition-based and must be confirmed against 13M-asset / ~3B-vulnerability and exploit-event datasets. ([source](https://www.youtube.com/watch?v=dtexyHPSbkU))

### `SEC-420` — vuln_detection_telemetry_feedback (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT evaluate vulnerability remediation programs using scanner inventories alone without joining detection-and-response attack telemetry.
- **WHEN:** When assessing whether a prevention or patch-prioritization strategy is actually stopping real-world compromises.
- **WHY:** Vulnerability scan datasets cannot tell you which flaws attackers actively exploit; siloing detection-and-response signals (IDS triggers, reversed malware, emerging-threat attacks) away from vulnerability management leaves remediation efficacy unmeasurable.
- **PROOF:** Black Hat talk 'Those Don't Matter! Effective Prioritization Through Exploit Prediction' (Kenna Security, part 4), pairing 13M-asset / ~3B-vulnerability data with ReversingLabs malware submissions, AlienVault/IDS triggers, and Proofpoint Emerging Threats attack events. ([source](https://www.youtube.com/watch?v=dtexyHPSbkU))

### `SEC-421` — vuln_coverage_efficiency_tradeoff (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT optimize vulnerability prioritization for coverage alone without simultaneously measuring remediation efficiency.
- **WHEN:** When tuning prioritization thresholds under finite operational patch windows across large asset fleets.
- **WHY:** Chasing high coverage of exploited CVEs without tracking efficiency causes teams to waste scarce patch windows remediating unexploited vulnerabilities, exhausting engineering capacity while still risking gaps in true threat coverage.
- **PROOF:** Black Hat talk 'Those Don't Matter! Effective Prioritization Through Exploit Prediction' (Kenna Security, part 4), using Jay's robot-lawnmower analogy where mowing your neighbor's yard represents wasted remediation effort alongside missing parts of your own lawn. ([source](https://www.youtube.com/watch?v=dtexyHPSbkU))

### `SEC-445` — tuf_supply_chain (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER distribute flat full-repository snapshot metadata on every check in high-churn community package registries
- **WHEN:** Deploying TUF rollback and mix-and-match defenses across large registries like PyPI, RubyGems, or Docker Hub
- **WHY:** Continuous package uploads across tens of thousands of projects inflate snapshot downloads beyond payload sizes, causing bandwidth collapse or forcing clients to disable freshness verification.
- **PROOF:** Kuppusamy, Diaz, and Cappos (Mercury, USENIX ATC 2017) measured naive TUF rollback protection at 2-3x the size of an average package per user per month in metadata overhead, necessitating delta-compressed version tracking. ([source](https://www.usenix.org/conference/atc17/technical-sessions/presentation/kuppusamy))

### `SEC-500` — protocol_composition_leaks (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER attach username discovery or auxiliary status subsystems to metadata-private messaging without server-correlation audits.
- **WHEN:** Adding identity lookup or UX convenience layers to end-to-end encrypted communication protocols.
- **WHY:** Distributed auxiliary services create cross-component timing and state side-channels that erode core metadata protections.
- **PROOF:** USENIX Security audits of Signal Protocol extensions showed username resolution and Sealed Sender components leaked correlation metadata to malicious servers. ([source](https://www.usenix.org/conference/usenixsecurity26/presentation/truong))

### `SEC-531` — vulnerability_management (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER equate a CVE identifier 1:1 with a distinct software vulnerability or treat raw CVE counts as security posture.
- **WHEN:** When building vulnerability scanners, risk-scoring pipelines, or security triage metrics around CVE databases.
- **WHY:** A CVE is an administrative tracking identifier rather than a synonym for a vulnerability, leading to 36+ distinct semantic confusions in deduplication, severity, and exposure measurement.
- **PROOF:** readme.zh.md (软件工程 section): cites '关于 CVE 的谬论' ('CVE ≠漏洞（以及其他 36 种混淆）') detailing 36+ distinct confusions around CVEs. ([source](https://github.com/kdeldycke/awesome-falsehood/blob/main/readme.zh.md))

### `SEC-540` — cryptographic_vault_architecture (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER leave routing metadata unencrypted or permit legacy low-iteration KDF parameters to persist in zero-knowledge vault backups
- **WHEN:** When designing zero-knowledge password/secret vault schemas and upgrading legacy key-derivation iteration counts
- **WHY:** Unencrypted URLs and usernames reveal high-value targets (such as crypto exchanges) inside stolen backups, and un-migrated legacy PBKDF2 iteration counts turn encrypted vaults into offline cracking targets with zero online rate-limiting.
- **PROOF:** RingSafe analysis of LastPass 2022-2023 disclosures: attackers exfiltrated cloud backups containing encrypted vaults for ~25M users alongside unencrypted website URLs, usernames, and legacy low-iteration PBKDF2 accounts, enabling offline zero-rate-limit brute-forcing linked to multi-million-dollar cryptocurrency thefts in 2023-2024. ([source](https://ringsafe.in/lastpass-breach-2022-vault-compromise-analysis/))

### `SEC-546` — oauth_app_governance (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER leave legacy non-production test tenants exempt from MFA or retaining cross-tenant OAuth application permissions into production corporate directories
- **WHEN:** When provisioning sandbox/test cloud tenants and auditing legacy OAuth application consents across enterprise directories
- **WHY:** Forgotten proof-of-concept OAuth apps often keep broad production scopes (like full Exchange access) while living in unmonitored, MFA-exempt test tenants that attackers can reach with basic password spraying.
- **PROOF:** Analysis of Microsoft's Jan 2024 Midnight Blizzard breach disclosure: SVR-linked actors ran a low-volume password spray against a forgotten, MFA-less legacy non-production test tenant account, found a legacy test OAuth application retaining elevated permissions to corporate Microsoft 365, and abused that OAuth trust to read senior leadership and security-team emails. ([source](https://d0tslash.dev/posts/midnight-blizzard-and-the-solarwinds-lesson-we-forgot))

### `SEC-551` — build_release_integrity (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT exempt binary test fixtures or autoconf compile-probe scripts from strict review and deterministic generation checks.
- **WHEN:** Projects accept opaque hex-edited test vectors without readable generators or run inline C compile tests inside configure scripts to gate OS sandboxing.
- **WHY:** Opaque test directories normalize unreviewable binary blobs that can store fragmented payload stages, while syntax typos in autoconf feature probes silently fail open—shipping builds with kernel sandboxing disabled without failing compilation.
- **PROOF:** Russ Cox's XZ timeline (2024) shows Jia Tan merged hidden backdoor payloads inside binary test files on Feb 23 and Mar 9, 2024 under an existing "created by hand with a hex editor" convention, and broke Landlock sandbox detection on Feb 28, 2024 via a subtle C typo in configure. ([source](https://research.swtch.com/xz-timeline))

### `SEC-554` — sbom_dependency_identity (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT track CVE exposure or OSI license compliance using bare legacy package names and versions after a relicensing fork splits an upstream codebase.
- **WHEN:** Organizations consume foundation forks alongside legacy-named artifacts sharing common pre-fork version baselines in SBOM pipelines.
- **WHY:** Identical legacy names and version strings silently conflate diverging security-patch backports and incompatible OSI versus source-available licenses, invalidating vulnerability matching and legal compliance gates unless PURLs disambiguate fork lineage.
- **PROOF:** Safeguard (2026) documents post-fork CVE backport gaps between Elasticsearch and OpenSearch, diverging fixes between Redis and Valkey, and SBOM inventory drift where ambiguous identifiers like "redis 7.2" fail to distinguish forked codebases unless PURLs are updated. ([source](https://safeguard.sh/resources/blog/commercial-open-source-license-shift-analysis))

### `SEC-577` — gpo_security_governance (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT permit unreviewed Group Policy Object edits to push scheduled tasks or security-tool exclusions across domain OUs
- **WHEN:** Relying on domain-joined endpoint EDR/AV agents whose tamper protection or policy state can be overridden by central GPO updates
- **WHY:** Active Directory Group Policy functions as an authenticated software and configuration distribution plane; once Tier-0 is lost, a single GPO modification simultaneously blinds endpoint defenses and deploys payloads enterprise-wide.
- **PROOF:** In a March 2021 DFIR Report REvil/Sodinokibi incident, attackers escalated to domain control and pushed a single domain-wide GPO named "new" to disable Windows Defender across all organizational units immediately before mass encryption. ([source](https://thedfirreport.com/2021/03/29/sodinokibi-aka-revil-ransomware/))

### `SEC-342` — elevator_attendant_vs_independent_mode (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT confuse Attendant mode with Independent Service mode when attempting to isolate an elevator cab from public floor traffic or hall calls.
- **WHEN:** When operating an elevator in a special service mode during a physical assessment or controlled cab movement.
- **WHY:** Unlike Independent Service, Attendant mode continues servicing up and down hallway demand and stopping at occupied floors unless the operator explicitly presses the cab bypass or non-stop button.
- **PROOF:** Howard Payne and Deviant Ollam (SecTor 2014, "Elevator Hacking") contrast Attendant mode controls (up/down/bypass/non-stop) against Independent Service to warn against assuming Attendant mode isolates the cab. ([source](https://www.youtube.com/watch?v=QM13-o1Fcxc))

### `SEC-355` — non_destructive_latch_bypass (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT use metal latch-slipping tools like a mini jim or rescue jim on a walkthrough when plastic shims will open the door.
- **WHEN:** Demonstrating latch-slipping vulnerabilities on client doors in front of skeptical executives during a site visit.
- **WHY:** Even non-destructive metal bypass tools leave visible scratches, marks, and scuffs on door frames and hardware, which alienates nervous or skeptical executives who judge consultants on property care.
- **PROOF:** DeviantOllam ("What You Do and Don't Need in a Physical Security Consulting Toolkit"), explaining why he reaches for plastic door shims instead of a metal mini jim or rescue jim on consultation jobs so demonstrations remain free of cosmetic scratches and scuffs. ([source](https://www.youtube.com/watch?v=SzzEn0s8JA4))

### `SEC-359` — lock_bumping_surface_preservation (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT bump a pin-tumbler cylinder during a client walkthrough without rubber bump softening rings installed on the key.
- **WHEN:** Demonstrating lock-bumping exposure on installed client door cylinders during a site assessment.
- **WHY:** Striking an unpadded metal bump key repeatedly slams the key shoulder against the plug and leaves visible dents or scars on the lock's front face plate, turning an assessment demo into cosmetic hardware damage.
- **PROOF:** DeviantOllam ("What You Do and Don't Need in a Physical Security Consulting Toolkit"), warning that any bumping on a client walkthrough with Schlage or Kwikset bump keys requires bump softening bands to prevent front face plate damage. ([source](https://www.youtube.com/watch?v=SzzEn0s8JA4))

### `SEC-360` — padlock_shimming_finish_damage (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT insert steel padlock shims into anodized aluminum or nicely finished padlocks during a corporate site assessment.
- **WHEN:** Shimming padlocks in situ during a corporate physical security walkthrough or audit.
- **WHY:** Hard steel shims scrape deep gashes into anodized aluminum and finished padlock bodies, triggering disproportionate pushback from corporate clients over visible cosmetic scarring; softer aluminum shims avoid marring the finish.
- **PROOF:** DeviantOllam ("What You Do and Don't Need in a Physical Security Consulting Toolkit"), advising aluminum shims or scored soda-can metal cut with TSA-legal folding scissors instead of steel shims because "Corporate America can be twitchy about how things look." ([source](https://www.youtube.com/watch?v=SzzEn0s8JA4))

### `SEC-362` — door_alarm_sensor_bypass_demos (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT haul RFID cloning gear into a lightweight survey folder when a search pole and taped magnets handle door-sensor demos.
- **WHEN:** Touring alarmed badge-controlled doors with executives during a physical security site survey.
- **WHY:** Packing bulky electronic cloning rigs weighs down a survey binder, whereas locating the magnetic door sensor with a search pole and masking it with a taped magnet lets you open an alarmed door unnoticed and peel the tape to sound the alarm immediately.
- **PROOF:** DeviantOllam ("What You Do and Don't Need in a Physical Security Consulting Toolkit"), keeping Proxmark electronics in his laptop kit while carrying only a magnetic search pole and white/black taped magnets to silently mask door reed sensors and trigger alarms on cue during tours. ([source](https://www.youtube.com/watch?v=SzzEn0s8JA4))

### `SEC-364` — physical_forensics_documentation (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT shoot in-situ physical security defect or forensic evidence photos without placing an evidence ruler in the frame.
- **WHEN:** Photographing physical hardware gaps, key profiles, or forensic evidence on site for assessment reports.
- **WHY:** Close-up photographs without an in-frame scale reference cannot be accurately measured after leaving the building, rendering key decoding, clearance checks, and forensic measurements unusable.
- **PROOF:** DeviantOllam ("What You Do and Don't Need in a Physical Security Consulting Toolkit"), emphasizing that he always carries a small straight-edge evidence ruler specifically for in-situ photographs and forensic documentation. ([source](https://www.youtube.com/watch?v=SzzEn0s8JA4))

### `SEC-377` — physical_pentest_entry_triage (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** NEVER start a covert physical entry attempt by picking pin-tumbler locks before checking hinges, latch fitment, door gaps, and REX sensors for faster bypasses.
- **WHEN:** When conducting authorized physical penetration tests or red-team entries against locked commercial buildings.
- **WHY:** Picking pins at a threshold consumes minutes of exposed dwell time and fails against well-pinned cylinders, whereas latch slipping, hinge-pin removal, crash-bar reach-through, and REX triggers routinely defeat the surrounding door hardware in seconds.
- **PROOF:** Deviant Ollam (Wild West Hackin' Fest / SANS Offensive Operations) notes that pin-tumbler lockpicking is roughly "the ninth thing on the list" used on real covert entry ops and cites career locksmith Keith's daily field kit, which relied on latch-slipping tools like a Carolina roller rather than picks. ([source](https://www.youtube.com/watch?v=rnmcRTnTNC8))

### `SEC-378` — covert_entry_electronic_lock_timing (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT push or pull on a mag-locked or electric-strike door during a REX bypass until you hear the solenoid or electromagnet audibly release.
- **WHEN:** When triggering an interior REX sensor from outside a locked badge-controlled door using cold duster gas or warm vapor clouds.
- **WHY:** Prematurely pulling or rattling an energized mag lock or solenoid strike creates loud mechanical noise that alerts nearby staff without opening the door, whereas waiting for the distinct release click confirms the vapor has reached the sensor and enables a clean, silent entry.
- **PROOF:** Deviant Ollam (freeCodeCamp Talks) describes Dave and Ben Ten's REX bypass technique where Dave blows a sub-ohm vape cloud through the door gap and specifically listens to hear the solenoid/electromagnet trigger before touching the door. ([source](https://www.youtube.com/watch?v=VJ4FDOw9NcI))

### `SEC-381` — door_hinge_retrofits (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT leave conventional door hinges with standard screws during a security retrofit on the assumption that upgrading hinges requires buying new hardware and rehanging every door.
- **WHEN:** Retrofitting physical security onto existing doors that have conventional hinges without security studs or non-removable pins.
- **WHY:** Standard hinges can be defeated by removing hinge pins or screws, whereas swapping two existing screws per hinge for ~$2 jamb pins converts a conventional hinge into a security hinge without rehanging the door.
- **PROOF:** Wild West Hackin' Fest ("I'll Let Myself In: Tactics of Physical Pen Testers", part 2): practitioner recommends replacing two screws per conventional hinge with ~$2 jamb pins to create a security hinge without buying new hinges or rehanging doors. ([source](https://www.youtube.com/watch?v=rnmcRTnTNC8))

### `SEC-392` — rex_solenoid_audio_confirmation (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT yank or push an electromagnetically locked door immediately after injecting a vapor cloud without first listening for the solenoid or maglock to release.
- **WHEN:** Executing a covert REX-sensor thermal bypass with vape vapor or compressed gas on an electronically controlled door.
- **WHY:** Thermal clouds take a moment to drift into the REX sensor's field of view and trip the relay; pulling the door while the electromagnet is still energized creates noise and suspicion, whereas waiting for the audible solenoid release confirms entry.
- **PROOF:** Wild West Hackin' Fest ("I'll Let Myself In: Tactics of Physical Pen Testers", part 4): Dave blowing a sub-ohm e-cig cloud through a door gap while waiting and listening for the audible solenoid click before opening the unlocked door. ([source](https://www.youtube.com/watch?v=rnmcRTnTNC8))

### `SEC-424` — legacy_ipv4_bgp_hijacking (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** NEVER leave acquired or legacy ARIN IPv4 blocks unmonitored without RPKI ROAs, locked WHOIS/OrgPOC contacts, and active BGP route monitoring.
- **WHEN:** When holding unannounced or legacy fee-free IPv4 allocations awaiting customer deployment or resale.
- **WHY:** Because legacy IPv4 blocks often lack active service contracts and monitoring, attackers register lookalike domains or forge registry POC records to authorize rogue BGP announcements, saturating the subnet with spam and destroying its reputation before the owner notices.
- **PROOF:** ARIN-region dormant legacy IPv4 blocks lacking modern fee/service contracts have been hijacked via lookalike defunct domains and falsified registry contact updates to trick transit providers into routing malicious spam and proxy traffic. ([source](https://www.securityweek.com/spammers-increasingly-hijacking-ipv4-addresses/))

### `SEC-426` — injection_attack_obsolescence (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT rely on passive or blink/smile liveness checks (Presentation Attack Detection) to secure remote KYC onboarding without cryptographic virtual-camera and stream-injection defense.
- **WHEN:** Deploying web or mobile SDK biometric liveness verification against organized synthetic-identity fraud rings.
- **WHY:** Virtual camera drivers and hooked mobile SDKs inject digitally pristine deepfake video straight into the verification stream, bypassing physical camera sensors entirely and rendering pixel-level presentation attack heuristics blind.
- **PROOF:** FinCEN Alert FIN-2024-Alert004 (Nov 13, 2024) warns that GenAI deepfakes and third-party webcam/browser plugins bypass CIP/KYC, while iProov threat intelligence recorded a 1,151% year-over-year surge in digital injection attacks bypassing physical device cameras. ([source](https://www.fincen.gov/system/files/shared/FinCEN-Alert-DeepFakes-Alert508FINAL.pdf))

### `SEC-427` — synthetic_identity_decoupling (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT evaluate government-ID document OCR and selfie face-matching as decoupled pass/fail checks without correlating browser plugins, session integrity, and face-swap telemetry.
- **WHEN:** Orchestrating multi-vendor KYC API pipelines that chain separate OCR, PII database, and selfie-matching microservices.
- **WHY:** Synthetic fraud kits pair real stolen SSNs/IDs with GenAI-modified ID portraits and live face-swapped video streams; decoupled microservices each return PASS on their isolated slice while missing cross-layer environmental anomalies.
- **PROOF:** FinCEN FIN-2024-Alert004 flags third-party webcam plugins and inconsistent GenAI document lighting as core SAR indicators (`FIN-2024-DEEPFAKEFRAUD`), while iProov documented hundreds-of-percent growth in real-time DeepFaceLive/SwapFace attacks sold via crime-as-a-service kits. ([source](https://www.iproov.com/reports/threat-intelligence-report-2025-remote-identity-attack))

### `SEC-539` — privileged_admin_isolation (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** NEVER close an initial development-environment breach as harmless without auditing whether stolen source code and org charts enable targeted personal-device pivoting against prod keyholders
- **WHEN:** When triaging a development or documentation breach and securing employees who hold production backup decryption keys
- **WHY:** Stolen internal architecture docs expose exactly which few engineers hold keys to the crown jewels, allowing adversaries to bypass hardened corporate laptops and attack unmonitored home-network services with keyloggers that capture secrets post-MFA.
- **PROOF:** Uptycs March 2, 2023 timeline of LastPass's March 1, 2023 update: after an Aug 8-12, 2022 dev-environment breach yielded source code and internal technical secrets, the same actor pivoted by exploiting CVE-2020-5741 RCE in an unpatched home Plex Media Server on one of four senior DevOps engineers' home PCs, keylogging their master password after MFA to exfiltrate cloud backup vaults (Aug 12-Oct 26, 2022). ([source](https://www.uptycs.com/blog/lastpass-security-breaches-2022-what-we-know-now))

### `SEC-541` — identity_federation_containment (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** NEVER assume shutting down on-premises directory sync servers evicts an attacker who has already reached cloud IdP super-administrator privileges
- **WHEN:** When executing emergency containment playbooks for hybrid on-premises and cloud identity compromises
- **WHY:** Severing directory sync stops future on-prem propagation but cannot revoke cloud-resident privileged accounts, rogue IdP apps, or legitimate RMM remote-access agents already provisioned inside the cloud tenant.
- **PROOF:** TechTarget Oct 6, 2023 and 1Password Aug 12, 2024 MGM incident analyses: after MGM shut down its Okta sync servers linking Okta and Azure, ALPHV/Scattered Spider retained cloud-native Okta Super Admin and Azure Global Admin privileges and deployed commercial RMM tools (AnyDesk, Splashtop, TeamViewer) that blended in with legitimate admin software before encrypting 100+ ESXi hypervisors. ([source](https://www.techtarget.com/news/MGM-faces-100M-loss-from-ransomware-attack/837556/))

## Tier B — Behavioral, Cognitive & Social Mechanics (8)

### `SEC-501` — cover_traffic_limits (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:python_math_sim`)
- **DON'T:** DO NOT treat mobile transport padding as sufficient defense against multi-epoch statistical disclosure attacks.
- **WHEN:** Threat-modeling persistent mobile messaging usage against global passive network adversaries.
- **WHY:** Mobile power and latency limits prevent constant-rate dummy traffic, letting persistent observers aggregate weak timing leaks across sessions.
- **PROOF:** arXiv metadata-private messaging studies (PingPong/DenIM) note battery and latency limits force lightweight padding vulnerable to long-term traffic correlation. ([source](https://arxiv.org/html/2210.12776v3))

### `SEC-222` — unverified_account_gating (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT grant unverified accounts access to meaningful application features—and DO NOT falsely report invalid credentials when the submitted password is correct.
- **WHEN:** Handling login attempts by registered users who submit valid credentials before clicking their email verification link.
- **WHY:** Permitting unverified sessions to use sensitive features enables abuse of unowned email addresses, while lying with an "incorrect username or password" error after valid password entry breaks user trust without preventing enumeration (the caller already proved password knowledge); signing into a feature-locked state with a re-send activation prompt prevents both failures.
- **PROOF:** Unverified-account state-machine and anti-enumeration trade-off analysis (Security StackExchange practitioner consensus). ([source](https://security.stackexchange.com/questions/213715/the-most-secure-way-to-handle-someone-forgetting-to-verify-their-account))

### `SEC-349` — pacs_dos_repair_pretext (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER grant an unverified technician wearing an integrator's logo shirt access to a malfunctioning badge door immediately after an unexplained 15-20 minute access-control outage.
- **WHEN:** When security guards or staff respond to a sudden, localized badge-reader denial-of-service failure at a critical doorway.
- **WHY:** Attackers who have implanted a reader sniffer deliberately DoS the door for 15-20 minutes to frustrate guards, then walk up in a matching integrator shirt offering to "fix" the trouble while gaining escorted access.
- **PROOF:** Deviant Ollam (SANS ICS Summit 2018, "You’re Probably Not Red Teaming") describes denying service to a sniffed door for 15-20 minutes until guards are frustrated, then arriving in an integrator-logo shirt as the pretext repairman. ([source](https://www.youtube.com/watch?v=S75Fti-7Y9Q))

### `SEC-352` — physical_pentest_elevator_pretext (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT assume an elevator emergency phone routes to an external vendor like Otis when running a technician pretext.
- **WHEN:** Pressing an elevator emergency phone button during an on-site contractor pretext inside a target building.
- **WHY:** Many building e-phones terminate at an internal security desk extension rather than an off-site elevator service, often showing only generic "elevator" caller ID; expecting a third-party call center catches an unprepared operator off guard when local security answers and cannot identify your shaft.
- **PROOF:** SANS Institute talk "You’re Probably Not Red Teaming (And Usually I’m Not, Either)" (SANS ICS Summit 2018), where the speaker triggered an e-phone expecting an Otis line, reached an internal security guard named Kevin whose phone display only read "elevator", and used a three-step location check to expose that security could not tell which elevator was calling. ([source](https://www.youtube.com/watch?v=S75Fti-7Y9Q))

### `SEC-354` — physical_security_site_survey_demos (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT rely on expensive specialized gear or long written reports to prove risk during a 30-second executive walkthrough.
- **WHEN:** Walking a client facility during an announced site-survey consultation with time-constrained executives.
- **WHY:** Executives dismiss exotic equipment by arguing they do not face "million-dollar" threat actors and will not read a lengthy report in the hallway, whereas cheap bypass tools prove realistic exposure in seconds.
- **PROOF:** DeviantOllam ("What You Do and Don't Need in a Physical Security Consulting Toolkit"), explaining how a traveler hook, mini knife, and chopped-down door shims rapidly open poorly fitted strike-plate doors to deliver a 30-second executive highlight reel where high-end gear gets dismissed. ([source](https://www.youtube.com/watch?v=SzzEn0s8JA4))

### `SEC-357` — common_key_impact_demos (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT pick server racks, filing cabinets, or access control panels on a walkthrough before testing common default keys.
- **WHEN:** Demonstrating physical access risks on server cabinets, access control panels, or filing cabinets during a client consultation.
- **WHY:** Picking locks makes entry look like a specialized skill, whereas opening enclosures with standard hooligan keys bought openly on eBay or Amazon proves to clients that anyone can walk in with zero skill.
- **PROOF:** DeviantOllam ("What You Do and Don't Need in a Physical Security Consulting Toolkit"), showing his hooligan keyset sourced from eBay and Amazon alongside comb picks and wafer jigglers so clients can try opening their own server racks and access panels without lockpicks. ([source](https://www.youtube.com/watch?v=SzzEn0s8JA4))

### `SEC-361` — consulting_kit_optics_management (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT pull out duplicate lockpick sets or flashy tactical jackknife pick tools during a routine client site survey.
- **WHEN:** Conducting an announced physical security walkthrough alongside corporate executives or facility staff.
- **WHY:** Flashing tactical or specialized lockpicking gadgets reinforces the misconception that breaches require rare spycraft and unsettles cautious clients, while delivering far less convincing proof than simple bypass tools.
- **PROOF:** DeviantOllam ("What You Do and Don't Need in a Physical Security Consulting Toolkit"), noting he keeps lockpick sets out of his walkthrough binder and never uses a Kickstarter jackknife pick tool on consultations so he does not appear overly specialized or flashy. ([source](https://www.youtube.com/watch?v=SzzEn0s8JA4))

### `SEC-527` — scanner_test_corpus_hygiene (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** NEVER store malicious pattern test payloads directly inside executable .py test files or normalize their leading blank lines and whitespace.
- **WHEN:** When maintaining static-analysis regression fixtures containing suspicious Python or shell attack snippets.
- **WHY:** Embedding exploit snippets in .py test modules raises source-layout hazards and triggers endpoint antivirus quarantines, while stripping leading blank lines or whitespace silently shifts line/column spans asserted by location-sensitive analyzers; even .txt fixtures do not guarantee AV exemption.
- **PROOF:** tests/unit/data/patterns/README.md documents moving fixtures out of test_patterns.py into inert .txt files (#1088), preserving leading blank lines/whitespace for location assertions, and warning that AV software may still flag the corpus. ([source](https://github.com/NVIDIA/SkillSpector/blob/main/tests/unit/data/patterns/README.md))
