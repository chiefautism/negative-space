# Cryptographic Protocols, ZK & MPC (`148` constraints)

> Bleichenbacher, CRIME/POODLE/ROBOT, Fiat-Shamir, invalid-curve & RNG bugs  
> Pillar: [Computing, Math & Security](README.md) · [Root](../../README.md)

## Tier S — Hard Laws, Proofs, Filings, Recalls, Exploits & Precedents (85)

### `CRYPTO-006` — cluster_smc_secret_splitting (`PRIMARY`)
- **DON'T:** Do not allow any single peer hospital in an SMC cluster—or the central server—to receive another hospital's unsplit model weights during federated aggregation.
- **WHEN:** Executing Secure Multi-Party Computation weight aggregation across federated hospital clusters after local training rounds.
- **WHY:** If any single peer hospital or the central server receives unsplit weights from a participant, it can access that hospital's raw model parameters and infer private patient training samples; weights must be secret-split across multiple cluster peers and summed prior to central server aggregation.
- **PROOF:** arXiv:2208.10919v1 ('Cluster Based Secure Multi-Party Computation in Federated Learning for Histopathology Images') partitions hospitals into clusters where each hospital splits its weights across cluster peers so no single peer can retrieve another's weights, and each peer sums received shares before sending to the central server. ([source](http://arxiv.org/abs/2208.10919v1))

### `CRYPTO-031` — openssl_quic_handshake_performance (`PRIMARY`)
- **DON'T:** Do not invoke `OSSL_DECODER_CTX_new_for_pkey` on hot QUIC or TLS handshake paths in OpenSSL 3.0 expecting OpenSSL 1.1 single-threaded throughput.
- **WHEN:** When decoding keys via `OSSL_DECODER_CTX_new_for_pkey` in OpenSSL 3.0 during high-frequency QUIC handshakes, even inside a single-threaded process.
- **WHY:** Unlike OpenSSL 1.1, OpenSSL 3.0's `OSSL_DECODER_CTX_new_for_pkey` unconditionally acquires and releases `pthread_rwlock` locks and performs case-insensitive string hashtable lookups against `OSSL_LIB_CTX`, turning ~26% of CPU time into lock and lookup overhead and doubling handshake test latency.
- **PROOF:** GitHub issue openssl/openssl#20286 ("3.0 performance degraded due to locking") shows `quic_lib_tests --gtest_filter=*ZeroRttDisabled*` time doubling in OpenSSL 3.0 vs 1.1 even in a single-threaded binary: `perf report` shows `__pthread_rwlock_rdlock` (8.38%) + `__pthread_rwlock_unlock` (7.65%) consuming ~16% CPU and case-insensitive hashtable lookup (`getrn` 4.98%, `ossl_tolower` 3.37%, `ossl_lh_strcasehash` 3.30%, `OPENSSL_strcasecmp` 2.72%, `ossl_lib_ctx_get_data` 2.29%) consuming ~10% CPU inside `OSSL_DECODER_CTX_new_for_pkey`. ([source](https://github.com/openssl/openssl/issues/20286))

### `CRYPTO-036` — rsa_fault_injection (`PRIMARY`)
- **DON'T:** Do NOT run unprotected RSA signing implementations (such as standard WolfSSL RSA signing) on multi-tenant FPGA-CPU hosts assuming practical Rowhammer key-faulting is too slow or rare.
- **WHEN:** Executing RSA signature generation in software (e.g., WolfSSL) on shared host DRAM alongside untrusted FPGA tenants.
- **WHY:** Accelerated FPGA-to-DRAM Rowhammering corrupts RSA state or intermediate values in memory within tens of signing operations (58 signatures on average), turning transient DRAM bit flips into deterministic cryptographic fault attacks.
- **PROOF:** In 'JackHammer: Efficient Rowhammer on Heterogeneous FPGA-CPU Platforms' (arXiv:1912.11523v3), FPGA-driven JackHammer reliably induces a fault in WolfSSL RSA signing after an average of 58 signatures (25% faster than CPU Rowhammer), and in some scenarios produces faulty signatures >3x more often and nearly 3x faster than conventional CPU Rowhammer. ([source](http://arxiv.org/abs/1912.11523v3))

### `CRYPTO-037` — secure_aggregation_vs_he (`PRIMARY`)
- **DON'T:** Do not use Homomorphic Encryption (HE) as the gradient-protection mechanism in Vertical Federated Learning when state-of-the-art Secure Aggregation modules satisfy the security requirements.
- **WHEN:** Designing cross-organization Vertical Federated Learning systems (e.g., financial fraud detection or disease detection) where data points are split across participants and training throughput matters.
- **WHY:** Homomorphic Encryption imposes a 910× to 38,000× runtime slowdown over Secure Aggregation without improving model training performance, creating severe computational bottlenecks in iterative VFL gradient exchange.
- **PROOF:** arXiv:2305.11236v1 ('Efficient Vertical Federated Learning with Secure Aggregation') empirically showed that VFL with Secure Aggregation matches training performance while achieving a 9.1e2 to 3.8e4 speedup compared to Homomorphic Encryption. ([source](http://arxiv.org/abs/2305.11236v1))

### `CRYPTO-047` — twofish_key_schedule_spa_side_channel (`PRIMARY`)
- **DON'T:** NEVER rely on secret-dependent branching or unprotected power leakage in Twofish key scheduling on 32-bit or 64-bit CPUs assuming wider registers or noisy measurements prevent key recovery.
- **WHEN:** When implementing the Twofish block cipher key schedule in software across 8-bit, 32-bit, or 64-bit architectures exposed to power-monitoring adversaries.
- **WHY:** Threshold preprocessing combined with least mean squares and an optimized Hamming mask search filters out substantial measurement noise and recovers the secret key unequivocally from Single/Simple Power Analysis traces regardless of 8-, 32-, or 64-bit word width.
- **PROOF:** "A Simple Power Analysis Attack on the Twofish Key Schedule" demonstrates full key recovery on 8-bit Twofish under substantial error via threshold preprocessing, least mean squares, and optimized Hamming mask search, and confirms 32-bit and 64-bit implementations are similarly vulnerable. ([source](http://arxiv.org/abs/1611.07109v1))

### `CRYPTO-048` — mcp_protocol_injection_path_traversal (`PRIMARY`)
- **DON'T:** NEVER expose Model Context Protocol (MCP) tool servers or resource handlers without strict input sanitization, path canonicalization, and per-resource access controls.
- **WHEN:** When integrating LLM agents with external data sources or tools via the Model Context Protocol (MCP).
- **WHY:** Insufficient input validation, missing access control, and protocol-level security gaps allow untrusted model or prompt-derived arguments to escape intended boundaries via command/argument injection or directory traversal, yielding Critical or High severity compromise in 87.5% of validated CVEs.
- **PROOF:** "Tracing MCP Security Vulnerabilities: Constructing and Analyzing an MCP Security Vulnerability Dataset" audits 24 validated MCP CVEs through February 2026 and finds 87.5% are Critical or High severity, with 66.7% consisting of injection and path traversal flaws. ([source](http://arxiv.org/abs/2611.11104v1))

### `CRYPTO-064` — fairness_mia_disparity (`PRIMARY`)
- **DON'T:** NEVER rely on algorithmic fairness constraints as a general defense against disparate membership inference vulnerability across population subgroups.
- **WHEN:** Training ML models on subgroup-partitioned data where privacy adversaries are not restricted to narrow adversary classes.
- **WHY:** Theoretical connections between disparate vulnerability and algorithmic fairness establish that fairness can only prevent disparate MIA vulnerability against limited classes of adversaries, whereas preventing MIAs on average and across subgroups requires distributional generalization conditions.
- **PROOF:** Disparate Vulnerability to Membership Inference Attacks (theoretical derivation connecting disparate MIA vulnerability to algorithmic fairness and distributional generalization) ([source](http://arxiv.org/abs/1906.00389v4))

### `CRYPTO-067` — iv_static_or_predictable (`PRIMARY`)
- **DON'T:** NEVER initialize AES-CFB8 or CBC encryption with a static all-zero, chained, or truncated Initialization Vector.
- **WHEN:** When encrypting block-cipher streams or sessions under AES-CFB8, CBC, or legacy wireless frames.
- **WHY:** Predictable, zeroed, or reduced-entropy IVs break ciphertext indistinguishability, allowing chosen-plaintext recovery and structural leakage across encrypted messages.
- **PROOF:** CWE-1204; CVE-2020-1472 (ZeroLogon static all-zero AES-CFB8 IV), CVE-2011-3389 (BEAST chained CBC IV), CVE-2001-0161 (WEP dropping 6 of 24 IV bits) ([source](https://cwe.mitre.org/data/definitions/1204.html))

### `CRYPTO-068` — non_csprng_token_generation (`PRIMARY`)
- **DON'T:** NEVER generate authentication tokens or cryptographic secrets using Mersenne Twister (`mt_rand()`) or non-CSPRNG algorithms.
- **WHEN:** When generating session tokens, confirmation codes, or cryptographic material in application or SoC code.
- **WHY:** Deterministic general-purpose PRNGs expose internal state across observed outputs, letting an observer predict future token values and assume victim identities.
- **PROOF:** CWE-1241; CVE-2021-3692 (PHP framework using mt_rand() Mersenne Twister for token generation) ([source](https://cwe.mitre.org/data/definitions/1241.html))

### `CRYPTO-069` — shared_default_key_across_deployments (`PRIMARY`)
- **DON'T:** NEVER ship identical default private SSL/TLS keys, master encryption keys, or authorized_keys across product installations.
- **WHEN:** When provisioning appliances, cloud clusters, backup systems, or multi-tenant software images.
- **WHY:** A single extracted default key compromises authentication and passive traffic confidentiality across every independent organization running that deployment.
- **PROOF:** CWE-1394; CVE-2010-2306 (IDS sharing static private SSL keys across devices), CVE-2018-3825 (default master encryption key), CVE-2016-1561 (default SSH authorized_keys) ([source](https://cwe.mitre.org/data/definitions/1394.html))

### `CRYPTO-070` — token_expiry_type_confusion_bypass (`PRIMARY`)
- **DON'T:** NEVER skip credential expiration checks or evaluate expiry timestamps using loose scalar-vs-array comparisons.
- **WHEN:** When validating incoming tokens, confirmation codes, or pending invitations on authenticated endpoints.
- **WHY:** Omitting expiry verification or comparing mismatched types (such as an array against a scalar) causes the expiration guard to evaluate falsely as valid, letting stale credentials persist.
- **PROOF:** CWE-1469; CVE-2026-66400 (array-to-scalar comparison bypassing token expiry check), CVE-2024-8642, CVE-2023-48220 ([source](https://cwe.mitre.org/data/definitions/1469.html))

### `CRYPTO-071` — unbounded_reset_and_session_tokens (`PRIMARY`)
- **DON'T:** NEVER issue password-reset tokens without an expiration or grant authentication tokens a lifetime exceeding the session.
- **WHEN:** When generating password-recovery links, firmware web-interface sessions, or bearer authentication credentials.
- **WHY:** Non-expiring or over-lived credentials preserve attacker access long after a session ends or a link leaks, turning transient exposure into permanent account compromise.
- **PROOF:** CWE-1472; CVE-2026-33707 (LMS password-reset tokens without expiration), CVE-2026-96616, CVE-2026-26342 ([source](https://cwe.mitre.org/data/definitions/1472.html))

### `CRYPTO-072` — tls_verification_disabled_by_flag (`PRIMARY`)
- **DON'T:** NEVER disable root CA verification by default in TLS clients or invoke `curl -k` during firmware and software updates.
- **WHEN:** When fetching remote firmware images, external APIs, or telemetry over HTTPS in IoT, robotics, or router clients.
- **WHY:** Disabling certificate validation accepts arbitrary untrusted endpoints without error, enabling adversary-in-the-middle interception and malicious firmware substitution.
- **PROOF:** CWE-295; CVE-2021-22909 (router firmware update using curl -k), CVE-2019-12496 (Go robotics/IoT framework skipping root CA verification by default) ([source](https://cwe.mitre.org/data/definitions/295.html))

### `CRYPTO-073` — tls_unbraced_control_flow_bypass (`PRIMARY`)
- **DON'T:** NEVER omit explicit block braces around error-handling `goto` statements in TLS signature verification paths.
- **WHEN:** When writing C/C++ cryptographic verification routines where indentation can diverge from control flow.
- **WHY:** An unbraced duplicate `goto` turns subsequent certificate signature checks into dead code while returning an uninitialized or success status, silently allowing AITM spoofing.
- **PROOF:** CWE-295; CVE-2014-1266 (Apple SSL 'goto fail' bug) ([source](https://cwe.mitre.org/data/definitions/295.html))

### `CRYPTO-074` — cert_pinning_unpinned_chain_bypass (`PRIMARY`)
- **DON'T:** NEVER accept an alternate certificate chain ending in an unpinned trusted CA when certificate pinning is enforced.
- **WHEN:** When verifying pinned TLS endpoints or evaluating custom X.509 trust chains in client libraries.
- **WHY:** If pinning checks only match the leaf or fail to constrain the validated path, an attacker presenting a different trusted CA chain bypasses the pin and impersonates the host.
- **PROOF:** CWE-296; CVE-2016-2402 (certificate pinning bypass via alternate trusted CA chain) ([source](https://cwe.mitre.org/data/definitions/296.html))

### `CRYPTO-075` — cert_chain_self_signed_tail_trust (`PRIMARY`)
- **DON'T:** NEVER treat a certificate chain as valid merely because its terminal certificate is self-signed.
- **WHEN:** When implementing custom X.509 path-building or root-anchor verification logic.
- **WHY:** Terminating chain verification at an arbitrary self-signed certificate without anchoring it in a configured trust store allows anyone to mint trusted spoofed chains.
- **PROOF:** CWE-296; CVE-2008-4989 (verification function trusting chains ending in a self-signed certificate), CVE-2012-5821 ([source](https://cwe.mitre.org/data/definitions/296.html))

### `CRYPTO-076` — tls_missing_hostname_verification (`PRIMARY`)
- **DON'T:** NEVER accept a valid CA-signed X.509 certificate without verifying that its CN or SAN matches the target hostname.
- **WHEN:** When establishing TLS connections from mobile, banking, or document-handling clients to remote servers.
- **WHY:** Chain validity alone only proves the certificate was issued to some domain; omitting hostname matching lets any holder of an unrelated valid certificate impersonate the target service.
- **PROOF:** CWE-297; CVE-2012-5810 (mobile banking app), CVE-2012-5811 (mobile printing app), CVE-2012-5807 (electronic checking software) ([source](https://cwe.mitre.org/data/definitions/297.html))

### `CRYPTO-077` — x509_expiration_check_omitted (`PRIMARY`)
- **DON'T:** NEVER trust an X.509 certificate without verifying that the current time falls within its validity expiration window.
- **WHEN:** When validating peer TLS certificates in web libraries, IRC clients, or custom authenticators.
- **WHY:** Skipping certificate expiration checks allows retired or abandoned certificates to remain accepted indefinitely, exposing clients to spoofing with stale key material.
- **PROOF:** CWE-298; CVE-2025-4384, CVE-2007-3564 (web library), CVE-2007-6746 (IRC client) ([source](https://cwe.mitre.org/data/definitions/298.html))

### `CRYPTO-078` — x509_revocation_check_omitted (`PRIMARY`)
- **DON'T:** NEVER skip CRL or revocation-status checks when validating TLS peer certificates or signed executable certificates.
- **WHEN:** When verifying LDAP-over-SSL connections, OS trust decisions, or code-signing certificates in security software.
- **WHY:** A compromised or stolen certificate remains cryptographically valid until expiry; omitting revocation verification allows attackers holding revoked keys to spoof trusted entities.
- **PROOF:** CWE-299; CVE-2011-2014 (LDAP-over-SSL), CVE-2011-0199 (OS CRL check omission), CVE-2010-5185 (antivirus signed executable check) ([source](https://cwe.mitre.org/data/definitions/299.html))

### `CRYPTO-079` — hardcoded_immutable_crypto_key (`PRIMARY`)
- **DON'T:** NEVER embed hard-coded, unchangeable private or symmetric cryptographic keys inside firmware or application binaries.
- **WHEN:** When shipping engineering workstations, RTUs, routers, or embedded services requiring device authentication or encryption.
- **WHY:** Hard-coded keys cannot be rotated after extraction from a single binary or device, permanently enabling unauthorized filesystem decryption, SSH access, or privilege escalation.
- **PROOF:** CWE-321; CVE-2022-29960 (Engineering Workstation), CVE-2022-30271 (RTU hard-coded SSH private key), CVE-2020-10884 (WiFi router root access) ([source](https://cwe.mitre.org/data/definitions/321.html))

### `CRYPTO-080` — clone_resets_rng_nonce_reuse (`PRIMARY`)
- **DON'T:** NEVER clone cryptographic or RNG state objects in a way that resets nonce generation under the same encryption key.
- **WHEN:** When encrypting messages across cloned objects or multi-message sessions sharing a single symmetric key.
- **WHY:** Resetting RNG state upon object cloning causes identical nonce/key pairs across distinct plaintexts, enabling replay and message manipulation by an active intermediary.
- **PROOF:** CWE-323; CVE-2024-21530 (Rust package resetting RNG on clone), CVE-2024-36289 (MITM direct message manipulation) ([source](https://cwe.mitre.org/data/definitions/323.html))

### `CRYPTO-081` — pubkey_auth_missing_challenge (`PRIMARY`)
- **DON'T:** NEVER accept a client's public key as proof of identity without completing a cryptographic challenge-response step.
- **WHEN:** When implementing public-key authentication handshakes or multi-step cryptographic protocol state machines.
- **WHY:** A public key is public information rather than proof of private-key possession; omitting the challenge-response signature verification lets any presenter bypass authentication.
- **PROOF:** CWE-325; CVE-2001-1585 (missing challenge-response step in public-key authentication) ([source](https://cwe.mitre.org/data/definitions/325.html))

### `CRYPTO-082` — legacy_ecb_cipher_and_obfuscation (`PRIMARY`)
- **DON'T:** NEVER retain legacy ECB-mode block ciphers (such as TEA-ECB) or substitution obfuscation like ROT-25 for protection.
- **WHEN:** When supporting backward-compatible SCADA protocols, PLC password hashing, or stored credential protection.
- **WHY:** ECB mode encrypts identical plaintext blocks deterministically without integrity protection, leaking structural patterns and allowing silent ciphertext tampering.
- **PROOF:** CWE-327; CVE-2022-30273 (SCADA legacy TEA-ECB mode), CVE-2022-30320 (PLC weak password hash), CVE-2008-3775 (ROT-25 obfuscation) ([source](https://cwe.mitre.org/data/definitions/327.html))

### `CRYPTO-083` — collision_prone_digest_for_integrity (`PRIMARY`)
- **DON'T:** NEVER use CRC32 or SHA-1 digests to bind DNS queries, certificates, or integrity-critical messages against forgery.
- **WHEN:** When authenticating DNS query names, verifying digital signatures, or protecting against second-preimage or collision attacks.
- **WHY:** Non-cryptographic checksums and collision-broken hashes allow adversaries to craft alternate inputs sharing the exact digest, enabling forged DNS responses or collisions.
- **PROOF:** CWE-328; CVE-2020-25685 (DNS product hashing query names with CRC32 or SHA-1), CVE-2005-4900 (SHA-1 collision weakness) ([source](https://cwe.mitre.org/data/definitions/328.html))

### `CRYPTO-084` — cbc_predictable_iv (`PRIMARY`)
- **DON'T:** NEVER reuse a fixed, null, restart-static, or Math.random-derived IV in AES-CBC mode.
- **WHEN:** Encrypting multiple plaintexts or messages under the same symmetric CBC key.
- **WHY:** CBC XORs the IV into the first plaintext block before encryption; a fixed or predictable IV strips semantic security, exposing identical prefixes and enabling dictionary decryption.
- **PROOF:** CWE-329; CVE-2020-5408 (fixed null CBC IV in auth framework), CVE-2017-17704 (restart-identical door-unlock IV), CVE-2017-11133 (Math.random IV) ([source](https://cwe.mitre.org/data/definitions/329.html))

### `CRYPTO-085` — predictable_resource_identifiers (`PRIMARY`)
- **DON'T:** DO NOT derive session filenames, recovery keys, or access tokens from usernames or non-crypto RNGs.
- **WHEN:** Issuing resource identifiers, session storage paths, or authentication tokens.
- **WHY:** Predictable resource or session identifiers let unauthorized actors enumerate victim data or pre-create deterministic session files with restrictive permissions to lock out legitimate users.
- **PROOF:** CWE-330; CVE-2021-3692, CVE-2020-7010 (deployment-time password generation), CVE-2009-3278 ([source](https://cwe.mitre.org/data/definitions/330.html))

### `CRYPTO-086` — nonblocking_low_entropy_precision_loss (`PRIMARY`)
- **DON'T:** NEVER generate cryptographic keys from non-blocking low-entropy sources or precision-truncated RNGs.
- **WHEN:** Generating long-term keys, certificates, or session tokens under constrained entropy or fixed-width arithmetic.
- **WHY:** Non-blocking pools emit predictable outputs before gathering sufficient randomness, while insufficient numerical precision forces deterministic zero bits, clustering outputs into a small guessable subset.
- **PROOF:** CWE-331; CVE-2001-0950 (non-blocking low-entropy keygen with C rand()), CVE-2008-2108 (insufficient precision causing reliable zero bits) ([source](https://cwe.mitre.org/data/definitions/331.html))

### `CRYPTO-087` — prng_fail_open_fallback (`PRIMARY`)
- **DON'T:** DO NOT allow a cryptographic RNG or DRBG to fail open onto Math.random() when system entropy is unavailable.
- **WHEN:** Generating wallet private keys or authentication secrets in environments with exhausted or missing entropy.
- **WHY:** Silently falling back to a non-cryptographic generator or under-seeded DRBG hides the failure while emitting colliding, predictable outputs that expose private keys.
- **PROOF:** CWE-332; REF-1374 (JS crypto library failing open to Math.random() for Bitcoin wallets), CVE-2019-1715 (DRBG key collisions) ([source](https://cwe.mitre.org/data/definitions/332.html))

### `CRYPTO-088` — unseeded_prng_session_tokens (`PRIMARY`)
- **DON'T:** NEVER invoke a stateful PRNG for session IDs or secrets without verifying explicit CSPRNG seeding.
- **WHEN:** Initializing token or session generators across process restarts or worker spawns.
- **WHY:** An unseeded PRNG starts from a default internal state, yielding deterministic or trivially enumerable sequences that allow attackers to predict active session identifiers.
- **PROOF:** CWE-335; CVE-2018-12520 (unseeded PRNG for session ID generation) ([source](https://cwe.mitre.org/data/definitions/335.html))

### `CRYPTO-089` — static_seed_prng_reuse (`PRIMARY`)
- **DON'T:** NEVER initialize a PRNG with a constant hardcoded seed across application or serverless cold starts.
- **WHEN:** Bootstrapping stateless serverless functions, SDKs, or any multi-instance security context.
- **WHY:** Because PRNGs are deterministic, identical seeds produce the exact same output sequence in the exact same order across every startup, bypassing cryptographic unpredictability.
- **PROOF:** CWE-336; CVE-2022-39218 (JavaScript serverless app-builder SDK using a fixed PRNG seed) ([source](https://cwe.mitre.org/data/definitions/336.html))

### `CRYPTO-090` — pid_and_time_prng_seeding (`PRIMARY`)
- **DON'T:** DO NOT seed cryptographic PRNGs solely from process IDs, deployment timestamps, or erlang:now().
- **WHEN:** Seeding key, password, or random-number generators in containers, servers, or OS crypto packages.
- **WHY:** Process IDs and coarse deployment timestamps occupy a tiny observable range, collapsing the seed search space so attackers can reconstruct all generated secrets.
- **PROOF:** CWE-337; CVE-2008-0166 (Debian OpenSSL seeded only with PID), CVE-2020-7010 (Kubernetes deployment-time seed), CVE-2019-11495 (erlang:now() seed) ([source](https://cwe.mitre.org/data/definitions/337.html))

### `CRYPTO-091` — weak_noncrypto_prng_algorithms (`PRIMARY`)
- **DON'T:** NEVER use Mersenne Twister (mt_rand) or standard library rand() for tokens or recovery keys.
- **WHEN:** Generating authentication tokens, password-reset codes, or cryptographic recovery keys.
- **WHY:** Non-cryptographic PRNGs lack forward and backward secrecy, can repeat values, and expose internal state or small cycles that let attackers predict future outputs or brute-force keys.
- **PROOF:** CWE-338; CVE-2021-3692 (PHP mt_rand() tokens), CVE-2009-3278 (rand() recovery keys), CVE-2009-3238 (repeated RNG values) ([source](https://cwe.mitre.org/data/definitions/338.html))

### `CRYPTO-092` — small_prng_seed_space (`PRIMARY`)
- **DON'T:** DO NOT generate passwords or secrets with java.util.Random or any PRNG limited to a 48-bit seed.
- **WHEN:** Using convenience string utilities like Apache RandomStringUtils for security-sensitive values.
- **WHY:** Once an attacker observes a few PRNG outputs, a 48-bit or smaller seed space is small enough to test exhaustively offline and recover the seed for all past and future outputs.
- **PROOF:** CWE-339; CVE-2019-10908 (org.apache.commons.lang.RandomStringUtils backed by 48-bit java.util.Random) ([source](https://cwe.mitre.org/data/definitions/339.html))

### `CRYPTO-093` — predictable_protocol_sequence_allocation (`PRIMARY`)
- **DON'T:** NEVER allocate TCP initial sequence numbers or listening ports sequentially or predictably from prior values.
- **WHEN:** Establishing network transport sessions or binding stateful firewall/socket connections.
- **WHY:** When exact next values are derivable from prior observed traffic, off-path attackers can calculate future sequence numbers or ports to spoof connections without seeing replies.
- **PROOF:** CWE-342; CVE-2002-1463 (predictable firewall ISNs), CVE-1999-0074 (sequential TCP ports), CVE-1999-0077 (predictable TCP sequence numbers) ([source](https://cwe.mitre.org/data/definitions/342.html))

### `CRYPTO-094` — unsalted_password_hashing (`PRIMARY`)
- **DON'T:** NEVER store or verify low-entropy secrets like passwords using a bare one-way hash without a salt.
- **WHEN:** Persisting password verifiers or any non-uniform user secret against offline compromise.
- **WHY:** Without a unique random salt per secret, identical passwords yield identical digests, allowing attackers to crack all matching accounts simultaneously via precomputed lookup tables.
- **PROOF:** CWE-759; CVE-2008-1526 and CVE-2006-1058 (routers hashing passwords without salt) ([source](https://cwe.mitre.org/data/definitions/759.html))

### `CRYPTO-095` — predictable_or_constant_salt (`PRIMARY`)
- **DON'T:** DO NOT use a hardcoded constant salt or deterministic identifier like a username as a password hash salt.
- **WHEN:** Hashing user credentials or irreversible secrets in databases and web applications.
- **WHY:** A fixed or attacker-known salt such as a username lets adversaries precompute targeted dictionary or rainbow tables in advance, nullifying per-record salt protection.
- **PROOF:** CWE-760; CVE-2008-4905 (hard-coded salt), CVE-2002-1657 (username as salt), CVE-2001-0967 (constant salt) ([source](https://cwe.mitre.org/data/definitions/760.html))

### `CRYPTO-096` — hardcoded_embedded_credentials (`PRIMARY`)
- **DON'T:** NEVER embed static passwords, maintenance credentials, or private cryptographic keys inside application or firmware binaries.
- **WHEN:** Shipping client software, workstation tools, or ICS/OT firmware with authentication or encryption.
- **WHY:** Anyone with binary or firmware access can extract the shared secret and reuse it across every deployed instance for unauthorized maintenance access, data exfiltration, or privilege escalation.
- **PROOF:** CWE-798; CVE-2022-40263 (hardcoded credentials leaking PHI), CVE-2022-29953 (firmware maintenance credentials), CVE-2022-29960 (workstation hardcoded crypto keys) ([source](https://cwe.mitre.org/data/definitions/798.html))

### `CRYPTO-097` — client_hash_equivalent_auth (`PRIMARY`)
- **DON'T:** DO NOT authenticate users by comparing a client-submitted password hash directly against the stored database hash.
- **WHEN:** Designing client-server login protocols where clients pre-hash passwords before transmission.
- **WHY:** If the transmitted hash matches the stored verifier directly, the hash itself becomes a plaintext-equivalent bearer credential; leaking the hash table via SQLi allows immediate replay without cracking.
- **PROOF:** CWE-836; CVE-2009-1283 / CVE-2009-1282 (client-submitted hashes replayed after SQLi dump), CVE-2005-3435 (hash replay in pwd parameter) ([source](https://cwe.mitre.org/data/definitions/836.html))

### `CRYPTO-098` — low_work_factor_password_hash (`PRIMARY`)
- **DON'T:** NEVER hash passwords with a fast unstretched digest that lacks an adaptive computational work factor.
- **WHEN:** Deriving stored password verifiers that could be exposed in a database or firmware breach.
- **WHY:** Fast hashes without intentional memory or CPU cost allow GPUs and specialized hardware to evaluate massive candidate rates, making offline brute-force cracking practical.
- **PROOF:** CWE-916; Use of Password Hash With Insufficient Computational Effort (GPU brute-force acceleration analysis) ([source](https://cwe.mitre.org/data/definitions/916.html))

### `CRYPTO-121` — barrett_modular_reduction (`PRIMARY`)
- **DON'T:** NEVER assume a single conditional subtraction suffices in Barrett modular reduction when d / 2^L + 2^X / p >= 1.
- **WHEN:** Implementing or calling 32-bit Barrett modular multiplication/accumulation (such as concrete_ntt::prime32::Plan::mul_accumulate) with 31-bit primes.
- **WHY:** Barrett reduction only guarantees a quasi-reduced output c + epsilon * p in [0, 3p - 1) where epsilon is in {0, 1, 2}; with only one conditional subtraction, boundary inputs return a value off by 2 * (2^31 - p) (wrapped modulo 2^32), silently corrupting NTT outputs.
- **PROOF:** zama-ai/tfhe-rs#2037: concrete_ntt::prime32::Plan::mul_accumulate with p = 0x7fe0_1001, polynomial_size = 1024, and value = 0x6e63593a panics with 360086499 != 364272609 (difference 4186110 = 2 * (0x8000_0000 - 0x7fe0_1001)). ([source](https://github.com/zama-ai/tfhe-rs/issues/2037))

### `CRYPTO-122` — ntt_fixed_width_arithmetic (`PRIMARY`)
- **DON'T:** NEVER size a 32-bit Barrett intermediate product for a 31-bit prime while expecting single-subtraction reduction.
- **WHEN:** Designing fixed-width 32-bit modular arithmetic for 31-bit NTT primes where step 1 shifts by X and intermediate width is L.
- **WHY:** Ensuring one conditional subtraction suffices requires d / 2^L + 2^X / p < 1, which increases the intermediate multiplication beyond 32 bits for a 31-bit prime; staying within 32 bits leaves insufficient bits in the intermediate result to even see that two subtractions are needed.
- **PROOF:** zama-ai/tfhe-rs#2037: inequality d / 2^L + 2^X / p < 1 demonstrates that 31-bit primes push single-subtraction multiplication past 32 bits and leave too few intermediate bits to detect two subtractions. ([source](https://github.com/zama-ai/tfhe-rs/issues/2037))

### `CRYPTO-124` — c_ffi_memory_ownership (`PRIMARY`)
- **DON'T:** NEVER call config_builder_destroy and config_destroy after passing those handles to config_builder_build and generate_keys in the TFHE-rs C API.
- **WHEN:** Using the TFHE-rs C FFI lifecycle (config_builder_default -> config_builder_build -> generate_keys) and freeing handles during cleanup.
- **WHY:** TFHE-rs C API handles (Config, ConfigBuilder, DynamicBuffer, and keys) do not manage ownership atomically or safely across build/keygen calls and explicit *_destroy calls, so destroying builder and config after config_builder_build and generate_keys triggers a fatal heap double-free.
- **PROOF:** zama-ai/tfhe-rs#2708: minimal C repro calling config_builder_default, config_builder_build, generate_keys, and then *_destroy on keys, config, and builder crashes with malloc: Double free of object 0x12a605980. ([source](https://github.com/zama-ai/tfhe-rs/issues/2708))

### `CRYPTO-125` — c_ffi_key_generation (`PRIMARY`)
- **DON'T:** NEVER reuse the same Config* handle across multiple generate_keys calls in the TFHE-rs C API.
- **WHEN:** Generating multiple ClientKey/ServerKey pairs in C from a single Config* produced by config_builder_default and config_builder_build.
- **WHY:** Passing an already-used Config* to a second generate_keys call operates on a consumed or invalidated Config state rather than an immutable descriptor, causing Rust FFI key generation to panic at tfhe/src/high_level_api/keys/inner.rs:237:9 with a spurious MessageModulus parameter error.
- **PROOF:** zama-ai/tfhe-rs#2708: calling generate_keys(config, &second_client_key, &second_server_key) after an initial generate_keys(config, ...) panics at tfhe/src/high_level_api/keys/inner.rs:237:9 with MessageModulus is 2 or 4 error. ([source](https://github.com/zama-ai/tfhe-rs/issues/2708))

### `CRYPTO-001` — block_cipher_modes (`ENCYC`)
- **DON'T:** NEVER apply a raw block cipher primitive directly to payloads larger than a single fixed block.
- **WHEN:** When encrypting multi-block messages under one symmetric key.
- **WHY:** A block cipher only secures one fixed-length bit group; multi-block payloads require a mode of operation to preserve confidentiality across blocks.
- **PROOF:** Block cipher single-block transformation boundary ([source](https://en.wikipedia.org/wiki/Block_cipher_mode_of_operation))

### `CRYPTO-002` — block_cipher_modes (`ENCYC`)
- **DON'T:** NEVER reuse an initialization vector (IV) under the same symmetric encryption key.
- **WHEN:** When performing independent encryption calls in IV-based block cipher modes.
- **WHY:** Reusing an IV causes identical plaintexts under the same key to yield identical ciphertexts, leaking message equality and structure.
- **PROOF:** Block cipher mode IV uniqueness requirement ([source](https://en.wikipedia.org/wiki/Block_cipher_mode_of_operation))

### `CRYPTO-003` — block_cipher_modes (`ENCYC`)
- **DON'T:** DO NOT use a predictable non-repeating IV in block cipher modes that require a random IV.
- **WHEN:** When operating modes whose security guarantees require IV unpredictability, not merely uniqueness.
- **WHY:** Predictable IVs violate the mode's randomness assumptions and enable chosen-plaintext distinguishing or correlation attacks.
- **PROOF:** Block cipher mode random-IV requirement ([source](https://en.wikipedia.org/wiki/Block_cipher_mode_of_operation))

### `CRYPTO-004` — block_cipher_modes (`ENCYC`)
- **DON'T:** DO NOT feed a truncated final data fragment into a whole-block cipher mode without padding.
- **WHEN:** When encrypting messages whose byte length is not a multiple of the cipher block size in non-streaming modes.
- **WHY:** Whole-block modes operate strictly on full fixed-size blocks and fail on partial trailing data unless padded or run in a stream-cipher mode.
- **PROOF:** Block cipher fixed-block padding rule ([source](https://en.wikipedia.org/wiki/Block_cipher_mode_of_operation))

### `CRYPTO-005` — block_cipher_modes (`ENCYC`)
- **DON'T:** NEVER rely on encryption mode error propagation for message integrity or authenticity.
- **WHEN:** When transmitting ciphertexts over channels vulnerable to active bit modification.
- **WHY:** Standard confidentiality modes do not guarantee integrity; detecting tampering requires an authenticated encryption mode or separate MAC.
- **PROOF:** Authenticated encryption vs. confidentiality mode separation ([source](https://en.wikipedia.org/wiki/Block_cipher_mode_of_operation))

### `CRYPTO-007` — cross_protocol_rsa_reuse (`ENCYC`)
- **DON'T:** NEVER share RSA public key credentials or certificates between modern SSLv3/TLS servers and any host still supporting SSLv2.
- **WHEN:** Modern SSLv3/TLS endpoints sharing a public key certificate with any SSLv2-enabled service.
- **WHY:** The obsolete SSLv2 protocol leaks key information cross-protocol that compromises traffic encrypted under otherwise secure SSLv3/TLS suites.
- **PROOF:** DROWN attack (CVE-2016-0800; ~33% of HTTPS sites affected on March 1, 2016) ([source](https://en.wikipedia.org/wiki/DROWN_attack))

### `CRYPTO-008` — cryptanalysis_models (`ENCYC`)
- **DON'T:** NEVER embed predictable boilerplate or recurring plaintexts ("cribs") in ciphers susceptible to known-plaintext correlation.
- **WHEN:** When adversaries can pair fixed message headers or solved passages with their corresponding ciphertexts.
- **WHY:** Known plaintext-ciphertext pairs (cribs) allow attackers to mount a known-plaintext attack (KPA) and deduce secret keys or codebooks.
- **PROOF:** Bletchley Park WWII crib-based Known-Plaintext Attack (KPA) ([source](https://en.wikipedia.org/wiki/Known-plaintext_attack))

### `CRYPTO-009` — diffie_hellman_export_primes (`ENCYC`)
- **DON'T:** NEVER allow 512-bit export-grade Diffie–Hellman parameters in key exchange protocols.
- **WHEN:** Systems negotiating 512-bit Diffie–Hellman key exchange groups.
- **WHY:** 512-bit Diffie–Hellman primes are practically breakable in real time, permitting decryption of negotiated sessions.
- **PROOF:** Logjam attack demonstration on 512-bit DH systems (May 20, 2015) ([source](https://en.wikipedia.org/wiki/Logjam_%28computer_security%29))

### `CRYPTO-010` — diffie_hellman_prime_sizing (`ENCYC`)
- **DON'T:** NEVER reuse a shared 1024-bit prime number across Diffie–Hellman key exchange deployments; upgrade shared primes to at least 2048 bits.
- **WHEN:** Diffie–Hellman systems sharing a common prime modulus smaller than 2048 bits across servers or traffic.
- **WHY:** Sharing one 1024-bit prime across many systems allows state-level precomputation to break the group and decrypt a significant fraction of Internet traffic.
- **PROOF:** Logjam 1024-bit shared-prime DH analysis (May 20, 2015) ([source](https://en.wikipedia.org/wiki/Logjam_%28computer_security%29))

### `CRYPTO-011` — digital_signature_hashing (`ENCYC`)
- **DON'T:** DO NOT deploy short-output hash digests in digital signature schemes assuming encryption-like brute-force bounds protect them.
- **WHEN:** Digital signature schemes where an adversary can evaluate 2^(l/2) hash inputs.
- **WHY:** Although birthday attacks do not accelerate breaking encryption schemes beyond brute force, 2^(l/2) hash collisions directly compromise digital signature integrity.
- **PROOF:** Birthday attack digital signature collision vulnerability ([source](https://en.wikipedia.org/wiki/Birthday_attack))

### `CRYPTO-012` — emsec_physical_isolation (`ENCYC`)
- **DON'T:** NEVER route classified and unclassified wiring together or place unshielded sensitive hardware near perimeter walls and building pipes.
- **WHEN:** Information systems handling classified or sensitive plaintext subject to RF/electrical emission interception (EMSEC/MASINT).
- **WHY:** Unintentional radio and electrical emanations couple onto nearby unclassified cables, pipes, or through unshielded walls, leaking intelligence-bearing signals unless mitigated by distance, shielding, filtering, and masking noise.
- **PROOF:** TEMPEST / NSA & NATO EMSEC shielding and separation standards ([source](https://en.wikipedia.org/wiki/Tempest_%28codename%29))

### `CRYPTO-013` — entropy_and_rng (`ENCYC`)
- **DON'T:** NEVER rely on upstream statistical output tests to detect a compromised random number generator.
- **WHEN:** When an isolated RNG component could be altered to emit attacker-predictable pseudo-random bits.
- **WHY:** Predictable subverted RNG outputs pass upstream bit tests while totally breaking key secrecy via a single-access compromise that requires no exfiltration channel.
- **PROOF:** Subverted RNG silent compromise without outbound exfiltration ([source](https://en.wikipedia.org/wiki/Random_number_generator_attack))

### `CRYPTO-014` — export_grade_rsa (`ENCYC`)
- **DON'T:** NEVER permit 512-bit or smaller RSA EXPORT cipher suites on SSL/TLS endpoints.
- **WHEN:** SSL/TLS servers allowing legacy export-grade RSA moduli <= 512 bits during cipher suite negotiation.
- **WHY:** Because the handshake Finished hash depended only on the master secret, a MitM can downgrade cipher negotiation to 512-bit RSA and factor the modulus via the Number Field Sieve for ~$100 in cloud compute.
- **PROOF:** FREAK ("Factoring RSA Export Keys", 2015) ([source](https://en.wikipedia.org/wiki/FREAK))

### `CRYPTO-015` — finite_group_validation (`ENCYC`)
- **DON'T:** NEVER accept peer group elements in Diffie–Hellman or DH-EKE over a large finite group without verifying subgroup confinement.
- **WHEN:** Cryptographic key exchange operating in a large finite group where peer inputs can influence the subgroup order.
- **WHY:** Unvalidated peer elements can force the derived key into an unexpectedly small subgroup, collapsing the effective key space.
- **PROOF:** Small subgroup confinement attack on Diffie–Hellman and DH-EKE ([source](https://en.wikipedia.org/wiki/Small_subgroup_confinement_attack))

### `CRYPTO-016` — hardware_fault_resistance (`ENCYC`)
- **DON'T:** NEVER assume CPU instruction execution or memory integrity holds without physical protections against out-of-spec voltage, thermal, or EM stress.
- **WHEN:** Memory and CPU hardware exposed to high voltages, extreme temperatures, or electromagnetic pulses beyond design operating limits.
- **WHY:** Out-of-tolerance physical stress induces faults that corrupt critical data or coerce mis-executed instructions, propagating through the fault-error-failure cycle.
- **PROOF:** Physical fault injection on computer memory and CPUs ([source](https://en.wikipedia.org/wiki/Fault_injection))

### `CRYPTO-017` — hash_collision_sizing (`ENCYC`)
- **DON'T:** NEVER size a cryptographic hash output of bit length l assuming collision resistance equals preimage resistance (2^(l-1)).
- **WHEN:** Cryptographic schemes relying on collision resistance of an l-bit hash digest (H = 2^l).
- **WHY:** The birthday problem lowers 50%-probability collision discovery to 2^(l/2) evaluations classically (and 2^(l/3) under disputed quantum bounds), halving effective bit security.
- **PROOF:** Birthday attack collision bound (2^(l/2) classical vs 2^(l-1) preimage resistance) ([source](https://en.wikipedia.org/wiki/Birthday_attack))

### `CRYPTO-018` — hash_functions (`ENCYC`)
- **DON'T:** NEVER use non-cryptographic hashes such as CRC on attacker-manipulable inputs.
- **WHEN:** When hashing untrusted inputs in integrity checks, hash tables, or filters.
- **WHY:** Non-cryptographic hashes like CRC lack collision resistance, letting attackers trivially forge colliding inputs for integrity bypass or hash-flooding DoS.
- **PROOF:** CRC collision weakness and hash-flooding attacks ([source](https://en.wikipedia.org/wiki/Hash_collision))

### `CRYPTO-019` — hash_functions (`ENCYC`)
- **DON'T:** DO NOT assume any fixed-output cryptographic hash function is collision-free.
- **WHEN:** When compressing arbitrary-length inputs into a fixed-length digest.
- **WHY:** Because the input domain vastly exceeds the fixed output range, collisions inevitably exist by the pigeonhole principle; security rests solely on computational infeasibility of finding them.
- **PROOF:** Pigeonhole principle on fixed-length Cryptographic Hash Functions (CHFs) ([source](https://en.wikipedia.org/wiki/Hash_collision))

### `CRYPTO-020` — http_compression_side_channel (`ENCYC`)
- **DON'T:** NEVER serve HTTPS responses containing secret data with HTTP compression enabled.
- **WHEN:** HTTPS connections using adaptive HTTP compression over hypertext payloads.
- **WHY:** Adaptive compression leaks information about confidential hypertext content through compressed response-size variations across HTTPS traffic.
- **PROOF:** BREACH (Black Hat USA, August 2013; Angelo Prado, Neal Harris, Yoel Gluck) ([source](https://en.wikipedia.org/wiki/BREACH))

### `CRYPTO-021` — key_derivation (`ENCYC`)
- **DON'T:** NEVER use raw human passwords directly as cryptographic keys without key stretching.
- **WHEN:** When deriving keys from user-chosen passwords or passphrases.
- **WHY:** Human passwords are short and predictable, allowing fast brute-force recovery unless each candidate test is slowed via iterated hashing, modified cipher schedules, or high memory cost.
- **PROOF:** Key stretching vs. password brute-force cracking ([source](https://en.wikipedia.org/wiki/Key_stretching))

### `CRYPTO-022` — key_exchange_and_tls (`ENCYC`)
- **DON'T:** NEVER derive session keys from a static long-term server private key without forward secrecy.
- **WHEN:** When negotiating TLS or transport connections over networks subject to passive traffic recording.
- **WHY:** Any future leak of the long-term secret (such as via Heartbleed) enables retroactive decryption of all previously recorded sessions.
- **PROOF:** OpenSSL Heartbleed key compromise vs. TLS Forward Secrecy ([source](https://en.wikipedia.org/wiki/Forward_secrecy))

### `CRYPTO-023` — key_exchange_and_tls (`ENCYC`)
- **DON'T:** DO NOT equate generating a unique key per session with forward secrecy.
- **WHEN:** When session keys remain derivable from long-term secrets despite being unique per connection.
- **WHY:** Per-session isolation only bounds single-session leaks; forward secrecy additionally requires that compromising long-term secrets cannot compromise past session keys.
- **PROOF:** Perfect Forward Secrecy (PFS) definition ([source](https://en.wikipedia.org/wiki/Forward_secrecy))

### `CRYPTO-024` — key_exchange_and_tls (`ENCYC`)
- **DON'T:** NEVER assume forward secrecy holds if an attacker can tamper with the device's session-key RNG.
- **WHEN:** When an adversary can modify ephemeral key generation rather than only reading long-term keys.
- **WHY:** A backdoored generator such as Dual_EC_DRBG allows the attacker to predict ephemeral session keys directly, bypassing forward secrecy.
- **PROOF:** Backdoored Dual_EC_DRBG session-key generator compromise ([source](https://en.wikipedia.org/wiki/Forward_secrecy))

### `CRYPTO-025` — key_generation_and_ciphers (`ENCYC`)
- **DON'T:** DO NOT use ciphers with weak-key classes when keys are derived non-randomly or influenced by untrusted inputs.
- **WHEN:** When key material is not sampled uniformly at random from the full keyspace.
- **WHY:** Weak keys trigger degraded cipher behavior; unlike uniform RNG draws, biased or attacker-influenced key selection can land inside the weak-key subset.
- **PROOF:** Cipher non-flat keyspace weak-key pathology ([source](https://en.wikipedia.org/wiki/Weak_key))

### `CRYPTO-026` — lattice_basis_reduction (`ENCYC`)
- **DON'T:** DO NOT ground cryptographic hardness on finding short lattice vectors or solving integer linear programming in low or fixed lattice dimensions d.
- **WHEN:** Integer lattices in Rn with dimension d <= n and maximum basis vector norm B.
- **WHY:** The LLL algorithm computes a short, nearly orthogonal reduced basis in polynomial time O(d^5 n log^3 B), solving fixed-dimension ILP and rational approximation efficiently.
- **PROOF:** Lenstra–Lenstra–Lovász (LLL) lattice basis reduction algorithm (1982) ([source](https://en.wikipedia.org/wiki/Lenstra%E2%80%93Lenstra%E2%80%93Lov%C3%A1sz_lattice_basis_reduction_algorithm))

### `CRYPTO-027` — malleability_and_integrity (`ENCYC`)
- **DON'T:** NEVER send structured financial or command messages over an unauthenticated malleable stream cipher.
- **WHEN:** When an on-path attacker knows the plaintext field layout and can flip ciphertext bits on the wire.
- **WHY:** Malleability lets an attacker transform encrypted plaintext m into a valid encryption of f(m)—altering transfer amounts or destination accounts—without decrypting m.
- **PROOF:** Stream cipher malleability on bank wire transfers ([source](https://en.wikipedia.org/wiki/Malleability_%28cryptography%29))

### `CRYPTO-028` — malleability_and_integrity (`ENCYC`)
- **DON'T:** DO NOT assume CPA or non-adaptive CCA1 semantic security provides non-malleability.
- **WHEN:** When selecting encryption schemes for environments exposed to active ciphertext tampering.
- **WHY:** Schemes can satisfy CPA and CCA1 security while remaining malleable; non-malleability is equivalent only to adaptive chosen-ciphertext security (CCA2).
- **PROOF:** CCA1 malleability vs. CCA2 non-malleability equivalence ([source](https://en.wikipedia.org/wiki/Malleability_%28cryptography%29))

### `CRYPTO-029` — mechanical_acoustic_emanations (`ENCYC`)
- **DON'T:** DO NOT disregard acoustic emissions and mechanical vibrations of input hardware as non-leaking side channels.
- **WHEN:** Sensitive typing or input operations near unisolated acoustic receivers or motion sensors such as smartphones.
- **WHY:** Keystrokes produce compromising mechanical vibrations and sounds that nearby motion sensors can record and analyze to reconstruct user input.
- **PROOF:** TEMPEST mechanical vibration keystroke logging via smartphone motion sensors ([source](https://en.wikipedia.org/wiki/Tempest_%28codename%29))

### `CRYPTO-030` — network_authentication (`ENCYC`)
- **DON'T:** NEVER communicate over unencrypted networks or accept peers without mutually trusted endpoint authentication.
- **WHEN:** When an on-path adversary can intercept, relay, and inject messages between two endpoints.
- **WHY:** Without CA-backed or mutual endpoint authentication, an active MITM establishes separate connections with each victim and silently controls the entire session.
- **PROOF:** Active MITM eavesdropping on unencrypted Wi-Fi vs. TLS CA authentication ([source](https://en.wikipedia.org/wiki/Man-in-the-middle_attack))

### `CRYPTO-032` — oracle_attacks (`ENCYC`)
- **DON'T:** NEVER expose a decryption oracle that returns plaintext or decryption feedback for arbitrary chosen ciphertexts.
- **WHEN:** When untrusted callers can submit crafted ciphertexts to a decryption endpoint.
- **WHY:** Under a chosen-ciphertext attack (CCA), adversaries probe chosen ciphertexts and use leaked decryption outputs to recover the secret key.
- **PROOF:** Chosen-ciphertext attack (CCA) model (Luby, Bellare et al.) ([source](https://en.wikipedia.org/wiki/Chosen-ciphertext_attack))

### `CRYPTO-033` — password_hash_salting (`ENCYC`)
- **DON'T:** NEVER store password hashes without unique per-password salts generated via a key derivation function.
- **WHEN:** Password databases storing hashed credentials susceptible to database leakage.
- **WHY:** Unsalted hashes let attackers with a leaked hash database recover plaintext passwords via precomputed rainbow tables that trade storage for massive compute savings over brute force.
- **PROOF:** Rainbow table space-time tradeoff attack (Philippe Oechslin / Martin Hellman) ([source](https://en.wikipedia.org/wiki/Rainbow_table))

### `CRYPTO-034` — preboot_memory_isolation (`ENCYC`)
- **DON'T:** DO NOT permit unauthenticated removable-disk booting or leave sensitive encryption keys in volatile system RAM on physically accessible hosts.
- **WHEN:** Hosts reachable by physical attackers within seconds to minutes of power-off or hard reset.
- **WHY:** Hardware memory remanence bypasses software disk encryption layers, allowing a lightweight removable-disk OS to read residual RAM contents directly.
- **PROOF:** Cold boot / platform reset attack memory acquisition ([source](https://en.wikipedia.org/wiki/Cold_boot_attack))

### `CRYPTO-035` — ram_key_remanence (`ENCYC`)
- **DON'T:** NEVER rely on full disk encryption—even with a Trusted Platform Module (TPM)—to protect keys kept in DRAM or SRAM against physical reset access.
- **WHEN:** Running or recently powered-off machines exposed to physical access while encryption keys reside in volatile RAM.
- **WHY:** DRAM and SRAM data remanence keeps memory contents readable for seconds to minutes after power-off, letting a hard reset and removable-media OS boot dump pre-boot keys.
- **PROOF:** Cold boot attack against full disk encryption and TPM-equipped systems ([source](https://en.wikipedia.org/wiki/Cold_boot_attack))

### `CRYPTO-038` — side_channel_hardware (`ENCYC`)
- **DON'T:** DO NOT let cryptographic hardware execution timing or power draw vary across secret-dependent branches.
- **WHEN:** When executing cryptographic primitives on semiconductor devices observable via power probes.
- **WHY:** Semiconductor voltage transitions move electric charges proportional to instructions, allowing Simple Power Analysis (SPA) to visually extract key-dependent execution paths from power traces.
- **PROOF:** Simple Power Analysis (SPA), Kocher, Jaffe, and Jun (1998) ([source](https://en.wikipedia.org/wiki/Power_analysis))

### `CRYPTO-039` — side_channel_hardware (`ENCYC`)
- **DON'T:** NEVER leave intermediate cryptographic values correlated with unmasked secret bits across repeated hardware operations.
- **WHEN:** When a hardware device performs multiple operations under the same secret key with measurable current draw.
- **WHY:** Differential Power Analysis (DPA) applies statistical correlation across multiple power traces to isolate tiny charge variations and recover secret intermediate states.
- **PROOF:** Differential Power Analysis (DPA), Kocher, Jaffe, and Jun (1998) ([source](https://en.wikipedia.org/wiki/Power_analysis))

### `CRYPTO-040` — ssl3_downgrade_fallback (`ENCYC`)
- **DON'T:** NEVER allow TLS clients or servers to fall back to SSL 3.0 during connection negotiation.
- **WHEN:** TLS deployments supporting automatic downgrade fallback to SSL 3.0.
- **WHY:** Downgrading to SSL 3.0 exposes a padding oracle enabling plaintext recovery at an average rate of 256 SSL 3.0 requests per encrypted byte.
- **PROOF:** POODLE (CVE-2014-3566, Google Security Team, October 14, 2014) ([source](https://en.wikipedia.org/wiki/POODLE))

### `CRYPTO-041` — sslv2_fleet_decommissioning (`ENCYC`)
- **DON'T:** DO NOT treat disabling SSLv2 on only the primary TLS server as complete remediation when the certificate is deployed elsewhere.
- **WHEN:** Multi-server environments reusing a public key certificate across hosts where any secondary host retains SSLv2.
- **WHY:** Even after patching OpenSSL on the TLS host, any separate SSLv2 server holding the same certificate continues leaking key material usable against the TLS server.
- **PROOF:** DROWN OpenSSL patch limitation (CVE-2016-0800) ([source](https://en.wikipedia.org/wiki/DROWN_attack))

### `CRYPTO-042` — symmetric_block_ciphers (`ENCYC`)
- **DON'T:** NEVER deploy single-pass DES with its 56-bit key for confidentiality.
- **WHEN:** When protecting data against modern cryptanalysis or compute hardware.
- **WHY:** Exponential compute growth (Moore's law) and cryptanalysis make exhaustive search over the 56-bit keyspace practical.
- **PROOF:** DES 56-bit brute-force exhaustion ([source](https://en.wikipedia.org/wiki/Triple_DES))

### `CRYPTO-043` — symmetric_block_ciphers (`ENCYC`)
- **DON'T:** NEVER use Triple DES (3DES / TDEA) for active encryption after 2023.
- **WHEN:** When encrypting new data rather than decrypting legacy ciphertexts.
- **WHY:** 3DES caps effective security at 112 bits and suffers from vulnerabilities exposed in CVE-2016-2183, driving NIST deprecation in 2019 and disallowance by end of 2023.
- **PROOF:** CVE-2016-2183 and NIST 3DES disallowance (2023) ([source](https://en.wikipedia.org/wiki/Triple_DES))

### `CRYPTO-044` — tls_padding_validation (`ENCYC`)
- **DON'T:** DO NOT deploy TLS implementations with non-strict padding verification when disabling SSL 3.0 fallback.
- **WHEN:** TLS implementations processing padded ciphertexts without strict padding validation.
- **WHY:** Weak padding validation replicates the POODLE padding oracle directly over TLS without needing an SSL 3.0 downgrade.
- **PROOF:** POODLE variant against TLS (CVE-2014-8730, December 8, 2014) ([source](https://en.wikipedia.org/wiki/POODLE))

### `CRYPTO-045` — tls_spdy_compression (`ENCYC`)
- **DON'T:** NEVER enable protocol-level compression on HTTPS or SPDY sessions carrying secret authentication cookies.
- **WHEN:** Authenticated web sessions using HTTPS or SPDY with protocol compression enabled.
- **WHY:** Compression ratio differences leak secret web cookie contents across encrypted frames, allowing authentication session hijacking.
- **PROOF:** CRIME (CVE-2012-4929) ([source](https://en.wikipedia.org/wiki/CRIME))

### `CRYPTO-046` — zero_knowledge_signatures (`ENCYC`)
- **DON'T:** NEVER apply the Fiat–Shamir transformation to a private-coin interactive proof of knowledge.
- **WHEN:** When converting an interactive proof of knowledge into a non-interactive digital signature scheme.
- **WHY:** The transformation requires verifier random coins to be public throughout the protocol; private verifier randomness breaks soundness or zero-knowledge when replaced by a deterministic hash.
- **PROOF:** Fiat–Shamir heuristic (Fiat and Shamir, 1986) ([source](https://en.wikipedia.org/wiki/Fiat%E2%80%93Shamir_transformation))

## Tier A — Empirical Failure Modes & Postmortems (63)

### `CRYPTO-049` — cve_dataset_acronym_contamination (`PRIMARY`)
- **DON'T:** DO NOT build MCP vulnerability datasets or automated threat feeds using unfiltered CVE keyword searches without explicit acronym disambiguation.
- **WHEN:** When curating CVE-based vulnerability benchmarks, security metrics, or advisories for protocols with overloaded acronyms such as MCP.
- **WHY:** Naive keyword retrieval conflates unrelated products sharing the same acronym—contaminating nearly 80% of raw retrieved CVE records (95 of 119)—which severely distorts severity distributions, attack-surface measurements, and benchmark training/evaluation splits.
- **PROOF:** "Tracing MCP Security Vulnerabilities: Constructing and Analyzing an MCP Security Vulnerability Dataset" retrieved 119 raw "MCP" CVE records through February 2026 and had to exclude 95 unrelated entries (retaining 24 validated cases at 96.7% inter-rater agreement) due to acronym ambiguity. ([source](http://arxiv.org/abs/2611.11104v1))

### `CRYPTO-050` — iot_local_protocol_replay_exposure (`PRIMARY`)
- **DON'T:** NEVER secure only cloud-to-device channels while leaving local-network companion-app communications without authentication and replay protection on consumer IoT devices.
- **WHEN:** When designing or auditing consumer IoT devices that support local-network control alongside standard cloud connectivity.
- **WHY:** Vendors routinely harden cloud endpoints with standard cryptographic protocols while leaving local LAN protocols stateless or unauthenticated, allowing any local-network attacker to capture and replay valid command packets to trigger unauthorized device actions without prior knowledge of the device.
- **PROOF:** "Is Your Kettle Smarter Than a Hacker? A Scalable Tool for Assessing Replay Attack Vulnerabilities on Consumer IoT Devices" tested commercial IoT devices with REPLIOT (0.98-1.0 accuracy) and found 75% of local-connectivity-capable devices are vulnerable to replay attacks. ([source](http://arxiv.org/abs/2401.12184v2))

### `CRYPTO-051` — iot_offline_local_connectivity_compliance (`PRIMARY`)
- **DON'T:** DO NOT omit default offline local-network control in consumer IoT protocols solely to eliminate local attack surfaces, as doing so violates ENISA and NIST safety and reliability mandates.
- **WHEN:** When architecting consumer IoT communication protocols subject to ENISA or NIST safety and availability guidelines.
- **WHY:** Removing local communication makes device operation wholly dependent on cloud reachability; when internet or cloud connectivity drops, devices fail to function, breaking ENISA and NIST reliability and safety requirements instead of properly securing the local protocol.
- **PROOF:** "Is Your Kettle Smarter Than a Hacker? A Scalable Tool for Assessing Replay Attack Vulnerabilities on Consumer IoT Devices" found 51% of surveyed commercial IoT devices lack local connectivity entirely, rendering them non-compliant with ENISA/NIST offline reliability guidelines. ([source](http://arxiv.org/abs/2401.12184v2))

### `CRYPTO-052` — differential_privacy_vulnerability_disparity (`PRIMARY`)
- **DON'T:** DO NOT assume Differential Privacy (DP) guarantees equal membership-inference protection across all demographic subgroups in trained machine learning models.
- **WHEN:** When deploying Differential Privacy as a defense against Membership Inference Attacks (MIA) on models trained over heterogeneous demographic groups.
- **WHY:** Because MIA behaves as a learned discriminator whose leakage varies across data subpopulations, global DP noise budgets shift overall and group-wise risk without equalizing per-group vulnerability, leaving marginalized or distinct demographic groups disproportionately exposed unless disparity-aware mitigations like FAIRPICK are applied.
- **PROOF:** "Privacy for All: Demystify Vulnerability Disparity of Differential Privacy against Membership Inference Attack" formalizes Vulnerability Disparity (VD) across four real-world datasets and proves that while DP alters VD significantly, it fails to eliminate demographic disparity. ([source](http://arxiv.org/abs/2001.08855v1))

### `CRYPTO-053` — neurosymbolic_attack_graph_precision_gap (`PRIMARY`)
- **DON'T:** DO NOT treat the generation of a goal-reaching MulVAL/Datalog attack graph from LLM-synthesized rules and scanner output as proof of high vulnerability coverage or path precision.
- **WHEN:** When translating security scanner findings (e.g., Trivy, Semgrep, Nmap) into symbolic attack graphs using LLM-generated Datalog rules without semantic rule validation.
- **WHY:** Incomplete scanner-to-predicate mappings and unvalidated LLM-authored rules omit nearly half of real vulnerabilities (only 51.9% full-coverage tasks) while over-connecting predicates into spurious paths (83.9% noise-path rate), even though every task still emits at least one plausible goal-reaching graph.
- **PROOF:** "Automating Attack Graph Construction for Agentic Pentesting. Towards Neuro-Symbolic Vulnerability Hunting" evaluated Trivy/Semgrep/Nmap-to-MulVAL pipelines with LLM-assisted Datalog rules across 54 CyBench CTF tasks and measured only 53.7% mean vulnerability coverage alongside an 83.9% mean noise-path rate. ([source](http://arxiv.org/abs/2609.15523v1))

### `CRYPTO-054` — opaque_downstream_detector_surrogate_bypass (`PRIMARY`)
- **DON'T:** NEVER rely on black-box non-differentiability of downstream detectors to shield upstream deep-learning predictors from gradient-based adversarial trajectory or output steering.
- **WHEN:** When an upstream neural forecasting or prediction model feeds an opaque, non-differentiable downstream detector in a safety-critical pipeline, even under severe target-event class imbalance.
- **WHY:** An adversary can approximate the non-differentiable detector with a differentiable surrogate trained via skewness-aware loss and kernel dilation to overcome extreme event rarity, then backpropagate distance-constrained perturbations through the upstream model to stealthily steer downstream decisions.
- **PROOF:** "Adversarial Attacks on Downstream Weather Forecasting Models: Application to Tropical Cyclone Trajectory Prediction" (Cyc-Attack) bypasses opaque, non-differentiable cyclone detectors using a differentiable surrogate with skewness-aware kernel-dilated loss and distance-weighted regularization. ([source](http://arxiv.org/abs/2510.10140v3))

### `CRYPTO-055` — t2i_metaphor_semantic_ambiguity_jailbreak (`PRIMARY`)
- **DON'T:** DO NOT rely on literal-content safety classifiers or defense obscurity to block harmful image generation in Text-to-Image (T2I) models exposed to metaphor-based prompting.
- **WHEN:** When enforcing content-safety policies on Text-to-Image generation models using external prompt filters or internal safety alignment mechanisms.
- **WHY:** Metaphor-based prompts induce semantic ambiguity that evades safety classifiers without requiring knowledge of the deployed defense architecture, while the T2I model's probabilistic cross-modal interpretation resolves the concealed semantics back into sensitive visual output.
- **PROOF:** "Metaphor-based Jailbreak Attacks on Text-to-Image Models" (MJA) uses LLM multi-agent metaphor retrieval/context matching and surrogate-guided prompt optimization to bypass diverse unknown internal and external T2I defenses in fewer queries than six baselines. ([source](http://arxiv.org/abs/2512.10766v2))

### `CRYPTO-056` — foundation_segmentation_transfer_adversarial_masking (`PRIMARY`)
- **DON'T:** NEVER assume zero-shot foundation segmentation models like SAM resist targeted output fabrication under black-box access.
- **WHEN:** When integrating zero-shot vision foundation models such as Segment Anything Model (SAM) into security-sensitive perception or verification pipelines.
- **WHY:** Imperceptible input perturbations transfer across black-box boundaries to not only erase legitimate segmentation masks (denial of perception) but also force the model to emit attacker-specified arbitrary masks, invalidating assumptions of zero-shot adversarial robustness.
- **PROOF:** "Attack-SAM: Towards Attacking Segment Anything Model With Adversarial Examples" demonstrates both mask removal and arbitrary target-mask generation against SAM using imperceptible perturbations in white-box and transfer-based black-box settings. ([source](http://arxiv.org/abs/2305.00866v2))

### `CRYPTO-057` — network_centrality_recalculation_collapse (`PRIMARY`)
- **DON'T:** DO NOT assess structural network robustness against targeted node-removal attacks using only static initial-graph centrality rankings or degree/betweenness metrics alone.
- **WHEN:** When modeling topological resilience of communication or infrastructure networks against sequential node-removal adversaries.
- **WHY:** Removing central nodes alters shortest paths and distance distributions across the remaining graph; static pre-attack centrality misses adaptive re-targeting, and ignoring median-based node selection underestimates how rapidly recalculated center-based removals fragment network connectivity.
- **PROOF:** "Attack Vulnerability of Complex Networks in Center-Based Strategies" shows across synthetic and real-world networks that attacks using recalculated centrality outperform initial-information attacks and that median-based node removal is highly destructive. ([source](http://arxiv.org/abs/1712.04107v2))

### `CRYPTO-058` — llm_patch_similarity_metric_mismatch (`PRIMARY`)
- **DON'T:** NEVER use NLP surface or embedding similarity metrics (CodeBLEU, CodeBERTScore, BLEU, ChrF) as a proxy for functional or security validity of LLM-generated vulnerability patches.
- **WHEN:** When benchmarking or gating automated vulnerability repair pipelines powered by code-specific or general-purpose LLMs.
- **WHY:** Lexical and embedding-based similarity metrics diverge from one another and reward syntactic overlap with reference patches rather than semantic exploit elimination, allowing vulnerable or broken patches to score well while valid alternative fixes score poorly.
- **PROOF:** "LLMs in Code Vulnerability Analysis: A Proof of Concept" evaluates five LLM pairs on Big-Vul and Vul-Repair and documents discrepancies among CodeBLEU, CodeBERTScore, BLEU, and ChrF that expose their inadequacy for measuring repair quality. ([source](http://arxiv.org/abs/2601.08691v1))

### `CRYPTO-059` — llm_vulnerability_prompting_vs_finetuning (`PRIMARY`)
- **DON'T:** DO NOT deploy zero-shot or few-shot prompting in place of domain fine-tuning for automated vulnerability detection, severity scoring, or patch generation when labeled vulnerability data is available.
- **WHEN:** When building LLM pipelines for C/C++ vulnerability identification, severity/access-complexity prediction, or automated fix synthesis.
- **WHY:** Prompt-only inference underperforms fine-tuned models uniformly across both code-specialized and general-purpose open-source architectures on all security tasks, leaving systematic accuracy and remediation quality on the table.
- **PROOF:** "LLMs in Code Vulnerability Analysis: A Proof of Concept" compares five pairs of code-specialized and general-purpose open-source LLMs on Big-Vul and Vul-Repair and finds fine-tuning uniformly outperforms zero-shot and few-shot prompting across all tasks. ([source](http://arxiv.org/abs/2601.08691v1))

### `CRYPTO-060` — graph_embedding_filter_attack (`PRIMARY`)
- **DON'T:** NEVER assume hiding model predictions, node labels, or layer depth protects a graph embedding model from adversarial graph perturbations.
- **WHEN:** Deploying graph embedding models in black-box settings where an attacker lacks access to node labels, model predictions, and model layer count.
- **WHY:** Graph embedding models can be formulated as a general graph signal process with a corresponding graph filter, enabling black-box attacks like GF-Attack to perturb the graph filter directly without needing labels, predictions, or the number of layers.
- **PROOF:** Adversarial Attack Framework on Graph Embedding Models with Limited Knowledge (GF-Attack validated on four graph embedding models) ([source](http://arxiv.org/abs/2105.12419v2))

### `CRYPTO-061` — ml_lossy_compression_backdoor (`PRIMARY`)
- **DON'T:** NEVER assume clean-label image datasets or absence of custom trigger-generator algorithms precludes stealthy backdoor poisoning.
- **WHEN:** Ingesting image training data from untrusted contributors even at ~10% poisoning rates and under clean-label constraints.
- **WHY:** Standard lossy image compression tools inject natural compression artifacts without leaving noticeable traces, functioning as stealthy backdoor triggers that achieve ~100% attack success rate even with ~10% clean-label poisoning.
- **PROOF:** Everyone Can Attack: Repurpose Lossy Compression as a Natural Backdoor Attack (~100% ASR at ~10% poisoning rate in clean-label setting across MNIST, CIFAR-10, GTSRB, and CelebA) ([source](http://arxiv.org/abs/2308.16684v2))

### `CRYPTO-062` — compression_backdoor_transfer (`PRIMARY`)
- **DON'T:** NEVER rely on switching to another related lossy image compression algorithm to neutralize compression-induced backdoor triggers.
- **WHEN:** Re-encoding or preprocessing untrusted image datasets using an alternative lossy compression codec to mitigate backdoor threats.
- **WHY:** A natural backdoor trigger generated using one lossy image compression algorithm is transferable across other related compression algorithms, allowing the poisoned trigger pattern to remain effective.
- **PROOF:** Everyone Can Attack: Repurpose Lossy Compression as a Natural Backdoor Attack (cross-algorithm trigger transferability across related compression tools) ([source](http://arxiv.org/abs/2308.16684v2))

### `CRYPTO-063` — nmt_embedding_gradient_injection (`PRIMARY`)
- **DON'T:** NEVER rely on source-text similarity preservation alone to prevent targeted keyword injection against Neural Machine Translation models.
- **WHEN:** Serving Neural Machine Translation models on untrusted inputs exposed to embedding-space gradient projection attacks.
- **WHY:** Formulating an optimization objective with both an adversarial loss term and a source-similarity term and applying gradient projection in the embedding space inserts a predefined target keyword into >75% of translations while preserving source similarity.
- **PROOF:** Targeted Adversarial Attacks against Neural Machine Translation (>75% keyword insertion success rate while preserving source similarity, outperforming Seq2Sick) ([source](http://arxiv.org/abs/2303.01068v1))

### `CRYPTO-065` — mia_disparity_statistical_estimation (`PRIMARY`)
- **DON'T:** NEVER estimate disparate membership inference vulnerability across subgroups by naively applying existing MIA attacks without suitability filtering.
- **WHEN:** Auditing trained ML models for unequal membership inference leakage across different population subgroups.
- **WHY:** Naively applying existing membership inference attacks leads to systematic overestimation of disparate vulnerability; reliable measurement requires identifying attacks suitable for disparity estimation and applying a dedicated statistical evaluation framework.
- **PROOF:** Disparate Vulnerability to Membership Inference Attacks (statistical framework and empirical demonstration of disparity overestimation across synthetic and real-world data) ([source](http://arxiv.org/abs/1906.00389v4))

### `CRYPTO-066` — dp_subgroup_mia_utility_tradeoff (`PRIMARY`)
- **DON'T:** NEVER assume differential privacy bounds disparate subgroup MIA vulnerability without incurring significant model accuracy degradation.
- **WHEN:** Enforcing differential privacy guarantees to bound unequal membership inference attack success rates across population subgroups in accuracy-critical models.
- **WHY:** Although differential privacy formally bounds disparate vulnerability to membership inference attacks across subgroups, imposing those privacy bounds can significantly reduce overall model accuracy.
- **PROOF:** Disparate Vulnerability to Membership Inference Attacks (theoretical and empirical analysis of differential privacy vs. model accuracy and disparate vulnerability) ([source](http://arxiv.org/abs/1906.00389v4))

### `CRYPTO-099` — x509_subject_alt_name_cli (`PRIMARY`)
- **DON'T:** DO NOT rely on openssl req interactive Common Name prompts or -subj alone to issue browser-trusted TLS certificates.
- **WHEN:** When generating self-signed certificates or CSRs with openssl req for Firefox or Chrome TLS endpoints.
- **WHY:** Firefox and Chrome require the X.509 subjectAltName (SAN) extension and reject certificates with only a CN, while openssl req lacks an interactive SAN prompt and omits SAN unless explicitly injected via -reqexts, -extensions, and an augmented -config.
- **PROOF:** openssl/openssl#3311 (openssl req: Interactively specify subjectAltName (SAN)) ([source](https://github.com/openssl/openssl/issues/3311))

### `CRYPTO-100` — openssl3_libctx_lock_contention (`PRIMARY`)
- **DON'T:** NEVER migrate a high-concurrency multi-threaded AES/SHA server from OpenSSL 1.0.2 to 3.0.0 without benchmarking ossl_lib_ctx lock contention.
- **WHEN:** When running parallel cryptographic operations (such as AES and SHA) across many threads on multi-core Linux or Windows hosts.
- **WHY:** OpenSSL 3.0 routes hot cryptographic lookups through ossl_lib_ctx_ge_data and CRYPTO_THREAD_read_lock/write_lock/unlock, causing threads to collide in pthread wait states and serializing parallel workloads—raising 32-core Linux CPU load from ~800% to ~3000% and triggering overload killers.
- **PROOF:** openssl/openssl#17064 (Massive performance degradation in OpenSsl 3.0 if used in a heavy multi threaded server application) ([source](https://github.com/openssl/openssl/issues/17064))

### `CRYPTO-101` — pkcs12_bag_attributes_cli (`PRIMARY`)
- **DON'T:** DO NOT expect the openssl pkcs12 CLI tool to populate arbitrary PKCS#12 bag attributes beyond friendlyName.
- **WHEN:** When packaging keys and certificates into PKCS#12 bundles that require custom bag attributes via CLI automation.
- **WHY:** Although the PKCS#12 format supports arbitrary attributes on its bags, OpenSSL's pkcs12 command-line utility only supports setting the friendlyName attribute via -name and -caname and provides no option to attach arbitrary bag attributes.
- **PROOF:** openssl/openssl#6684 (PKCS12: allow adding arbitrary bag attributes) ([source](https://github.com/openssl/openssl/issues/6684))

### `CRYPTO-102` — openssl_x509_stdin_cli (`PRIMARY`)
- **DON'T:** DO NOT pipe certificates into openssl x509 stdin without -in in automated pipelines that treat stderr warnings as failures.
- **WHEN:** When inspecting piped PEM certificates (e.g., from HashiCorp Vault) with openssl x509 -noout -dates without passing -in or -new.
- **WHY:** OpenSSL prints an unsuppressible 'Warning: Reading certificate from stdin since no -in or -new option is given' to stderr when -in is omitted (while lacking standard '-in -' support), forcing callers to either discard all stderr via /dev/null or fail strict stderr checks.
- **PROOF:** openssl/openssl#22893 (Gratuitous warnings for x509 when reading from stdin; apps/x509.c) ([source](https://github.com/openssl/openssl/issues/22893))

### `CRYPTO-103` — openssl_3_0_17_x509_store_concurrency (`PRIMARY`)
- **DON'T:** DO NOT deploy OpenSSL 3.0.17 on servers handling concurrent TLS connections without reverting or patching the x509 storage regression.
- **WHEN:** When a TLS server running OpenSSL 3.0.17 accepts and processes multiple concurrent TLS connections.
- **WHY:** A regression introduced in OpenSSL 3.0.17 corrupts or mishandles concurrent access to x509 storage on the server side, causing segmentation faults under parallel TLS handshakes as observed in Debian and MariaDB.
- **PROOF:** openssl/openssl#28171 (concurrent TLS connection segfault in x509 storage; Debian bug #1110254; MariaDB MDEV-37361) ([source](https://github.com/openssl/openssl/issues/28171))

### `CRYPTO-104` — x509_crl_check_all_flag_semantics (`PRIMARY`)
- **DON'T:** NEVER set X509_V_FLAG_CRL_CHECK_ALL alone assuming it is a no-op without X509_V_FLAG_CRL_CHECK in OpenSSL 3.6.0+.
- **WHEN:** When configuring X.509 certificate verification flags in C callers or language bindings (such as Ruby openssl) targeting OpenSSL 3.6.0 or newer.
- **WHY:** Commit b1b4b154fd389ac6254d49cfb11aee36c1c51b84 in OpenSSL 3.6.0 silently reversed the documented <3.6.0 behavior (and diverged from the man page) so X509_V_FLAG_CRL_CHECK_ALL enforces full-chain CRL checks even without X509_V_FLAG_CRL_CHECK, breaking bindings like Ruby (ruby/openssl#949) that relied on it being ignored.
- **PROOF:** openssl/openssl#28752 (commit b1b4b154fd389ac6254d49cfb11aee36c1c51b84; ruby/openssl#949) ([source](https://github.com/openssl/openssl/issues/28752))

### `CRYPTO-105` — android_armv8_static_pic_relocation (`PRIMARY`)
- **DON'T:** DO NOT link a non-PIC static libcrypto.a built for Android armv8 into a shared library (.so) using ld.lld.
- **WHEN:** When cross-compiling OpenSSL 1.1.1d statically for Android-armv8 and linking libcrypto.a into a downstream .so with lld.
- **WHY:** The ARMv8 assembly objects (chacha-armv8.o, poly1305-armv8.o, sha1-armv8.o) emit non-PIC R_AARCH64_PREL64 relocations against OPENSSL_armcap_P in armcap.o, causing ld.lld to abort shared-object linking with 'recompile with -fPIC'.
- **PROOF:** openssl/openssl#10842 (Invalid relocations when linking a static libcrypto to a shared object on Android armv8) ([source](https://github.com/openssl/openssl/issues/10842))

### `CRYPTO-106` — pem_footer_newline_parsing (`PRIMARY`)
- **DON'T:** DO NOT omit the single newline immediately before -----END CERTIFICATE----- or treat PEM 'short header' errors as always indicating a truncated BEGIN header.
- **WHEN:** When constructing or normalizing multi-line PEM strings passed to OpenSSL 1.1.1b (e.g., via Node.js TLS/crypto APIs).
- **WHY:** OpenSSL's get_header_and_data requires exactly one '\n' character between the final line of base64 data and '-----END CERTIFICATE-----'; violating this footer boundary causes parsing to fail with the misleading error 'PEM routines:get_header_and_data:short header'.
- **PROOF:** openssl/openssl#8815 (error:0908F070:PEM routines:get_header_and_data:short header) ([source](https://github.com/openssl/openssl/issues/8815))

### `CRYPTO-107` — x509_addext_duplicate_basic_constraints (`PRIMARY`)
- **DON'T:** NEVER combine -addext 'basicConstraints = critical,CA:FALSE' with -addext 'keyUsage = ...,keyCertSign' in openssl req -x509 without inspecting the output.
- **WHEN:** When generating self-signed X.509 certificates on OpenSSL 1.1.1g using -addext CLI flags instead of an extensions config file.
- **WHY:** Using keyCertSign in -addext causes OpenSSL 1.1.1g to implicitly emit a 'Basic Constraints: critical CA:TRUE' extension while also appending the explicit 'CA:FALSE' extension rather than replacing it, yielding an invalid certificate with contradictory Basic Constraints.
- **PROOF:** openssl/openssl#12940 (-addext ends up adding both CA:TRUE and CA:FALSE) ([source](https://github.com/openssl/openssl/issues/12940))

### `CRYPTO-108` — tls13_post_handshake_session_tickets (`PRIMARY`)
- **DON'T:** DO NOT implement unidirectional client-to-server protocols over OpenSSL 1.1.1 TLS 1.3 where the client never calls SSL_read.
- **WHEN:** When a TLS 1.3 client connects, writes data, and closes without ever calling SSL_read against an OpenSSL 1.1.1 server (e.g., via memory BIOs).
- **WHY:** An OpenSSL 1.1.1 server in TLS 1.3 mode automatically transmits post-handshake session tickets after the handshake even if the application never sends server data; because the client never reads these server bytes, the connection enters the unsafe TCP teardown pattern where an arbitrary amount of client-sent data can be lost.
- **PROOF:** openssl/openssl#7948 (OpenSSL 1.1.1 TLS 1.3 session tickets; python-trio/trio#819; refs #6342, #6904, #6944) ([source](https://github.com/openssl/openssl/issues/7948))

### `CRYPTO-109` — tls_sni_context_switching (`PRIMARY`)
- **DON'T:** DO NOT call SSL_set_SSL_CTX during SNI hostname negotiation if post-SNI TLS extensions (such as Certificate Transparency) must inspect ClientHello support.
- **WHEN:** When an OpenSSL server switches SSL_CTX via SSL_set_SSL_CTX inside an SNI callback (e.g., nginx virtual host selection) and later negotiates TLS extensions checked against ClientHello.
- **WHY:** SSL_set_SSL_CTX replaces ssl->cert (ssl/ssl_lib.c), which also stores the ClientHello extension list in ssl->cert->cli_ext; overwriting ssl->cert erases cli_ext so subsequent extension checks in ssl/t1_ext.c find no client support and fail to negotiate post-SNI extensions like Certificate Transparency.
- **PROOF:** openssl/openssl#2180 ("Calling SSL_set_SSL_CTX loses supported client TLS extensions"), citing nginx ngx_http_request.c SNI switching and Certificate Transparency failure in grahamedgecombe/nginx-ct#13. ([source](https://github.com/openssl/openssl/issues/2180))

### `CRYPTO-110` — fhe_parameter_validation (`PRIMARY`)
- **DON'T:** NEVER pass CarryModulus(0) to MaxNoiseLevel::from_msg_carry_modulus or MaxDegree::from_msg_carry_modulus
- **WHEN:** Constructing shortint noise or degree bounds from custom MessageModulus and CarryModulus values in tfhe-rs
- **WHY:** The helper computes carry_modulus * msg_modulus - 1 without validating carry_modulus > 0, causing an arithmetic underflow panic in debug builds and silent wraparound to u64::MAX in release builds with overflow checks disabled.
- **PROOF:** zama-ai/tfhe-rs#3831 (commit b572f61f): MessageModulus(2) with CarryModulus(0) panics with arithmetic overflow in debug builds and returns u64::MAX (18446744073709551615) in release builds. ([source](https://github.com/zama-ai/tfhe-rs/issues/3831))

### `CRYPTO-111` — fhe_parameter_validation (`PRIMARY`)
- **DON'T:** NEVER pass MessageModulus(1) to MaxNoiseLevel::from_msg_carry_modulus or WOPBS-to-PBS parameter synthesis
- **WHEN:** Computing MaxNoiseLevel directly or synthesizing PBS parameters from WOPBS-only parameter sets in tfhe-rs
- **WHY:** The formula divides by (msg_modulus.0 - 1) without enforcing msg_modulus > 1, hitting an unchecked division-by-zero panic whenever MessageModulus(1) is supplied directly or via internal WOPBS parameter synthesis.
- **PROOF:** zama-ai/tfhe-rs#3814 (tfhe v1.7.0, commit 45617766): MaxNoiseLevel::from_msg_carry_modulus(MessageModulus(1), CarryModulus(2)) panics with division by zero. ([source](https://github.com/zama-ai/tfhe-rs/issues/3814))

### `CRYPTO-112` — fhe_wopbs_lut_generation (`PRIMARY`)
- **DON'T:** NEVER reuse a WopbsKey radix LUT generated from an input ciphertext after smart_mul alters its block degrees
- **WHEN:** Running degree-changing radix integer operations like smart_mul before keyswitch_to_wopbs_params and wopbs in tfhe-rs
- **WHY:** generate_lut_radix tailors the lookup table to the input ciphertext's current degree metadata; when smart_mul increases or mutates the ciphertext degrees afterward, the precomputed LUT no longer matches the ciphertext encoding and decrypts to wrong outputs.
- **PROOF:** zama-ai/tfhe-rs#1016: Generating lut_1 and lut_2 with generate_lut_radix(&ct, ...) before server_key.smart_mul(&mut ct, &mut ct_2) causes wopbs decryption to mismatch lut_1_map[&8] and lut_2_map[&8]. ([source](https://github.com/zama-ai/tfhe-rs/issues/1016))

### `CRYPTO-113` — fhe_compact_public_key_encryption (`PRIMARY`)
- **DON'T:** NEVER pass encryption_modulus == 0 to shortint::CompactPublicKey::encrypt_iter_with_modulus
- **WHEN:** Encrypting a message iterator with an explicit custom modulus via shortint::CompactPublicKey in tfhe-rs
- **WHY:** The function validates only the upper bound against message_modulus * carry_modulus and omits encryption_modulus > 0: non-empty iterators panic on message % 0, while empty iterators skip the closure and evaluate Degree::new(0 - 1), panicking in debug or wrapping to u64::MAX in release.
- **PROOF:** zama-ai/tfhe-rs#3847 (tfhe v1.7.0, commit 49273355): encrypt_iter_with_modulus(once(0), 0) panics with remainder-by-zero, whereas encrypt_iter_with_modulus(empty_iter, 0) silently sets degree == u64::MAX in release. ([source](https://github.com/zama-ai/tfhe-rs/issues/3847))

### `CRYPTO-114` — fhe_radix_block_decomposition (`PRIMARY`)
- **DON'T:** NEVER pass bits_per_block == 0 to BlockDecomposer::new or BlockRecomposer::recompose_unsigned
- **WHEN:** Decomposing plaintexts into radix blocks or recomposing decrypted blocks via tfhe::integer::block_decomposition
- **WHY:** Zero-width block sizing is not rejected on construction: size_hint() panics with division by zero, next() loops endlessly emitting 0 without consuming source bits, and recompose_unsigned silently discards all supplied blocks and returns 0.
- **PROOF:** zama-ai/tfhe-rs#3813 (commit 45617766): BlockDecomposer::new(0x1234_u64, 0) panics on size_hint() and emits infinite 0 blocks, while BlockRecomposer::<u64>::recompose_unsigned([1, 2, 3].into_iter(), 0) returns 0. ([source](https://github.com/zama-ai/tfhe-rs/issues/3813))

### `CRYPTO-115` — fhe_radix_block_decomposition (`PRIMARY`)
- **DON'T:** NEVER configure bits_per_block >= 32 in BlockDecomposer/BlockRecomposer or message_modulus >= 2^32 in gen_keys_radix
- **WHEN:** Constructing custom ClassicPBSParameters for radix encryption or invoking block decomposition helpers in tfhe-rs
- **WHY:** Mask construction shifts a fixed u32 width via checked_shl(bits_per_block).unwrap(); passing bits_per_block == 32 or encrypting under a custom ClassicPBSParameters with message_modulus = 1_u64 << 32 overflows the 32-bit shift and panics.
- **PROOF:** zama-ai/tfhe-rs#3813 (commit 45617766): BlockDecomposer::new(..., 32), BlockRecomposer::recompose_unsigned(..., 32), and gen_keys_radix with message_modulus = 1_u64 << 32 all panic on checked_shl(...).unwrap(). ([source](https://github.com/zama-ai/tfhe-rs/issues/3813))

### `CRYPTO-116` — fhe_radix_block_decomposition (`PRIMARY`)
- **DON'T:** NEVER rely on BlockDecomposer::size_hint() for exact buffer preallocation, loop bounds, or termination checks
- **WHEN:** Iterating partial-width radix blocks or using BlockDecomposer::with_early_stop_at_zero in tfhe-rs
- **WHY:** BlockDecomposer violates Rust's Iterator::size_hint contract in both directions: it understates upper bounds on partial trailing blocks (reporting Some(0) before the last block) and overstates lower bounds as 1 on already-exhausted early-stop iterators.
- **PROOF:** zama-ai/tfhe-rs#3830 (tfhe v1.7.0, commit b572f61f): BlockDecomposer::new(u64_value, 31) reports (1, Some(2)) then (0, Some(0)) before yielding a 3rd block, while with_early_stop_at_zero(0_u64, 4) reports (1, Some(16)) before returning None. ([source](https://github.com/zama-ai/tfhe-rs/issues/3830))

### `CRYPTO-117` — fhe_encrypted_strings (`PRIMARY`)
- **DON'T:** NEVER pass 3-bit message modulus parameters like PARAM_MESSAGE_3_CARRY_3_KS_PBS_GAUSSIAN_2M128 to tfhe::strings::ClientKey::new
- **WHEN:** Encrypting ASCII strings with the lower-level tfhe::strings::ClientKey::encrypt_ascii API in tfhe-rs
- **WHY:** tfhe::strings::ClientKey::new omits bit-width validation, but encrypt_ascii asserts 8 % message_modulus.ilog2() == 0 to compute blocks per byte; for MessageModulus(8) (ilog2 == 3), 8 % 3 evaluates to 2 and panics at runtime.
- **PROOF:** zama-ai/tfhe-rs#3846 (tfhe v1.7.0, commit 49273355): tfhe::strings::ClientKey::new accepts PARAM_MESSAGE_3_CARRY_3_KS_PBS_GAUSSIAN_2M128 and then panics in encrypt_ascii("A", None) at assert_eq!(8 % message_modulus.ilog2(), 0). ([source](https://github.com/zama-ai/tfhe-rs/issues/3846))

### `CRYPTO-118` — fhe_many_lut_pbs_encoding (`PRIMARY`)
- **DON'T:** NEVER use fill_many_lut_accumulator on non-native ciphertext moduli without encoding LUT plaintexts in the native torus
- **WHEN:** Running many-LUT PBS on non-native ciphertext moduli such as 2^63 with NTT-based blind rotation in tfhe-rs
- **WHY:** Unlike fill_accumulator_with_encoding which forces CiphertextModulus::new_native(), fill_many_lut_accumulator encodes LUT outputs under accumulator.ciphertext_modulus(), causing plaintext scaling mismatches during blind rotation and sample extraction on non-native moduli.
- **PROOF:** zama-ai/tfhe-rs#3559: On a KS32 PBS path with ciphertext modulus 2^63 and an NTT-based blind rotation backend, single-LUT PBS succeeded while many-LUT PBS failed until fill_many_lut_accumulator used CiphertextModulus::new_native(). ([source](https://github.com/zama-ai/tfhe-rs/issues/3559))

### `CRYPTO-119` — fhe_deterministic_keygen_fft (`PRIMARY`)
- **DON'T:** NEVER assume DeterministicSeeder guarantees deterministic Fourier bootstrapping keys or reproducible noise across CPU runs in tfhe-rs
- **WHEN:** Generating ServerKey bootstrapping keys with DeterministicSeeder and ShortintEngine::replace_thread_local for debugging or accelerator verification
- **WHY:** Fft algorithm selection benchmarks candidates over a 10ms wall-clock window rather than deterministically, so timing jitter (especially on lower-clock CPUs) picks different FFT plans, changing Fourier BSK coefficients and injected noise enough to alter integer bits.
- **PROOF:** zama-ai/tfhe-rs#1765: Using DeterministicSeeder with ShortintEngine::replace_thread_local produced differing Fourier bootstrapping keys for identical seeds in ~1 in 10 runs on 2.1-2.3 GHz Intel Xeon and ~1 in 10,000 runs on AMD EPYC, occasionally flipping integer bits. ([source](https://github.com/zama-ai/tfhe-rs/issues/1765))

### `CRYPTO-120` — fhe_parallel_compact_encryption (`PRIMARY`)
- **DON'T:** NEVER execute CompactFheBool::encrypt or CompactFheBool operations inside a rayon parallel iterator
- **WHEN:** Encrypting or operating on CompactFheBool across worker threads with rayon::par_iter using CompactPublicKey in tfhe-rs
- **WHY:** CompactFheBool triggers overlapping mutable borrows on the thread-local RefCell encapsulating ShortintEngine during rayon work-stealing execution, causing runtime BorrowMutError panics in both debug and release profiles unlike FheBool or CompressedFheBool.
- **PROOF:** zama-ai/tfhe-rs#993 (tfhe 0.5.3): Executing CompactFheBool::encrypt inside v.par_iter().for_each(...) panics at shortint/engine/mod.rs:216:63 with already borrowed: BorrowMutError in both debug and release builds. ([source](https://github.com/zama-ai/tfhe-rs/issues/993))

### `CRYPTO-123` — cryptographic_paper_implementation (`PRIMARY`)
- **DON'T:** DO NOT implement Barrett modular reduction from arXiv:2103.16400 without restoring the 0 <= epsilon <= 2 quasi-reduction bound.
- **WHEN:** Translating NTT and FHE modular arithmetic algorithms from modern implementation papers into low-level prime-field primitives.
- **WHY:** arXiv:2103.16400 omits the second conditional subtraction bound documented in Barrett's original paper (0 to 3M - 1) and IACR ePrint 2015/785 (c + epsilon * n with 0 <= epsilon <= 2), causing faithful implementations of its pseudocode to misreduce large 31-bit operands.
- **PROOF:** zama-ai/tfhe-rs#2037: traces the concrete_ntt single-subtraction bug to arXiv:2103.16400 omitting the [0, 3M - 1) / 0 <= epsilon <= 2 bound from Barrett's paper and IACR ePrint 2015/785. ([source](https://github.com/zama-ai/tfhe-rs/issues/2037))

### `CRYPTO-126` — ckks_functional_bootstrapping (`PRIMARY`)
- **DON'T:** NEVER pass postScaling as a uint64_t or apply it via MultByIntegerInPlace(ct, uint64_t) in EvalFBT, EvalMVB, or EvalHomDecoding for 64-bit multiprecision sign evaluation.
- **WHEN:** Running AKP25 Algorithms 2 and 3 multiprecision sign on 64-bit inputs (B=64) with digit size d >= 2 where the scale factor exceeds 2^(d-1).
- **WHY:** In the sign loop, floor steps multiply by postScaling = scaleTHI * 2^(i*d) and the final step by scaleStepTHI * 2^(B-d); for B=64, d=2 with scaleTHI=16 gives 2^66 and d=4 with scaleTHI=32 gives 2^65, overflowing uint64_t instead of reducing a BigInteger factor modulo each remaining RNS tower.
- **PROOF:** openfheorg/openfhe-development#1463: EvalFBT and EvalMVB take uint64_t postScaling and call MultByIntegerInPlace(ciphertext, uint64_t), overflowing 2^64 on 64-bit multiprecision sign with digit size d >= 2. ([source](https://github.com/openfheorg/openfhe-development/issues/1463))

### `CRYPTO-127` — rns_prime_generation (`PRIMARY`)
- **DON'T:** DO NOT validate only the requested nBits input against MAX_MODULUS_SIZE in FirstPrime<NativeInteger> without bound-checking the generated prime's bit length.
- **WHEN:** Generating RNS primes q ≡ 1 (mod m) via FirstPrime<NativeInteger>(nBits, m) when nBits equals MAX_MODULUS_SIZE or m is large enough that no prime exists in [2^nBits, 2^MAX_MODULUS_SIZE).
- **WHY:** FirstPrime returns the first prime q ≡ 1 (mod m) with q >= 2^nBits, which has at least nBits + 1 bits and can exceed MAX_MODULUS_SIZE without error; moduli above MAX_MODULUS_SIZE fall outside the Barrett reduction domain and silently corrupt roots of unity and NTT tables.
- **PROOF:** openfheorg/openfhe-development#1453: FirstPrime<NativeInteger>(60, 512) with NATIVE_SIZE=64 and MAX_MODULUS_SIZE=60 returns without exception with q.GetMSB() == 61. ([source](https://github.com/openfheorg/openfhe-development/issues/1453))

### `CRYPTO-128` — bfv_representation_format (`PRIMARY`)
- **DON'T:** NEVER pass the un-relinearized output of EvalMultNoRelin directly into BFV EvalAdd or EvalSub alongside a regular ciphertext without aligning polynomial format.
- **WHEN:** Evaluating BFV leveled circuits using EvalMultNoRelin followed by EvalAdd or EvalSub with a fresh ciphertext under HYBRID or BV key switching.
- **WHY:** BFV EvalMult without a relinearization key leaves EvalMultNoRelin's output in COEFFICIENT format while fresh ciphertexts are in EVALUATION format; EvalAdd and EvalSub add elements without aligning formats, producing mixed-domain garbage that subsequent Relinearize cannot repair.
- **PROOF:** openfheorg/openfhe-development#1447: EvalAdd(EvalMultNoRelin(ct, ct), ct) on {1, 2, 3} with t=65537 decrypts silently to {-4592, 6368, 9709}, and EvalAdd(ct, ct3) decrypts to {17262, -31176, -28924}. ([source](https://github.com/openfheorg/openfhe-development/issues/1447))

### `CRYPTO-129` — bfv_hps_decryption (`PRIMARY`)
- **DON'T:** DO NOT accumulate fractional and integer terms in binary64 (double) inside DCRTPoly::ScaleAndRound(t) for BFV HPS-family decryption.
- **WHEN:** Decrypting BFV ciphertexts under HPS-family techniques (including default HPSPOVERQLEVELED) at deep chains (e.g., depth 39, ScalingModSize 46), large t (2^50–2^52), or near the noise threshold.
- **WHY:** DCRTPolyImpl::ScaleAndRound(t, ...) sums scaled RNS terms in IEEE 754 binary64 with an error bound that does not hold and adds the integer part to the double, causing silent off-by-one errors on fresh encryptions and failures starting at 0.985 of the assumed noise threshold.
- **PROOF:** openfheorg/openfhe-development#1412 (OpenFHE v1.6.1): HPSPOVERQLEVELED fresh encryption at t=65537, depth=39, ScalingModSize=46 produces off-by-one decryption in ~25% of runs, and almost every encryption fails at t ≈ 2^50–2^52. ([source](https://github.com/openfheorg/openfhe-development/issues/1412))

### `CRYPTO-130` — bgv_modulus_chain_bounds (`PRIMARY`)
- **DON'T:** NEVER run BGV FIXEDAUTO parameter generation without checking every prime emitted by the NextPrime chain against the MAX_MODULUS_SIZE (60-bit) cap.
- **WHEN:** Generating BGV contexts on 64-bit builds (MAX_MODULUS_SIZE64=60) with FIXEDAUTO, HYBRID key switching, t near 2^32, EvalAddCount(1)/KeySwitchCount(0), and multiplicative depth >= 24.
- **WHY:** An unbounded NextPrime chain combined with parameter under-estimation can step past 60 bits and emit a 61-bit ciphertext modulus outside the Barrett reduction domain, causing every coefficient of a fresh CoefPacked encryption to decrypt wrongly and MakePackedPlaintext to call std::terminate.
- **PROOF:** openfheorg/openfhe-development#1418 (OpenFHE v1.6.1): BGV FIXEDAUTO with t=4293918721 (2^32 - 2^20 + 1), HYBRID, EvalAddCount(1), KeySwitchCount(0), and depth >= 24 returns a 61-bit modulus, breaking CoefPacked decryption and terminating MakePackedPlaintext. ([source](https://github.com/openfheorg/openfhe-development/issues/1418))

### `CRYPTO-131` — bgv_parameter_generation (`PRIMARY`)
- **DON'T:** NEVER store or pass a plaintext modulus t >= 2^32 in 32-bit variables inside BGV FIXEDMANUAL/FIXEDAUTO parameter generation or FindAuxPrimeStep.
- **WHEN:** Configuring BGV with FIXEDMANUAL or FIXEDAUTO scaling and plaintext modulus t >= 2^32 (and never widen only a subset of the 32-bit sites under HYBRID).
- **WHY:** Storing t in 32-bit variables truncates it to t mod 2^32, so ciphertext primes are chosen congruent to 1 mod (t mod 2^32) instead of 1 mod t; every slot of Decrypt(Encrypt(v)) fails silently, multiples of 2^32 falsely throw 'plaintextModulus cannot be zero', and partial widening hangs HYBRID at t=2^33.
- **PROOF:** openfheorg/openfhe-development#1416 (OpenFHE v1.3.1 and v1.6.1): BGV FIXEDMANUAL/FIXEDAUTO with t >= 2^32 silently decrypts every slot wrongly, and widening only two of the three 32-bit sites hangs HYBRID context generation at t=2^33. ([source](https://github.com/openfheorg/openfhe-development/issues/1416))

### `CRYPTO-132` — plaintext_encoding_decoding (`PRIMARY`)
- **DON'T:** DO NOT center decoded plaintext values modulo t using signed int64_t half = int64_t(mod) / 2 in packed or coefficient-packed decoders.
- **WHEN:** Decoding packed or coefficient-packed plaintexts with uint64_t PlaintextModulus t > INT64_MAX (above 2^63 - 1), reachable under NATIVE_SIZE=128 builds.
- **WHY:** Casting an unsigned PlaintextModulus above INT64_MAX to int64_t wraps half to a negative number, causing the decoder to treat every residue as above t/2 and subtract t unconditionally, silently returning corrupted values instead of performing comparison and subtraction in unsigned arithmetic first.
- **PROOF:** openfheorg/openfhe-development#1451: packedencoding.cpp and coefpackedencoding.cpp compute int64_t half = int64_t(mod) / 2, causing {0, 1, -1, ...} with t > 2^63 and a 79-bit CRT modulus (NATIVE_SIZE=128) to decode as {95, 96, -96, ...}. ([source](https://github.com/openfheorg/openfhe-development/issues/1451))

### `CRYPTO-133` — key_switching_and_relinearization (`PRIMARY`)
- **DON'T:** NEVER pass a ciphertext with more than 2 elements to public KeySwitch or KeySwitchInPlace with a general KeySwitchGen(sk, sk2) key.
- **WHEN:** Switching a non-relinearized ciphertext (3+ elements, e.g., from EvalMultNoRelin) from secret key sk to sk2 in BFV, BGV, or CKKS.
- **WHY:** KeySwitchInPlace (HYBRID and BV) only switches the last ciphertext element, adds it to c0 and c1, and resizes to 2 elements (intended solely for internal ComposedEvalMult with the s^2 relinearization key); under any other key, c1 remains unswitched under sk, silently producing wrong plaintexts in BFV/BGV or failing CKKS bounds.
- **PROOF:** openfheorg/openfhe-development#1448: KeySwitch(EvalMultNoRelin(ct, ct), KeySwitchGen(sk, sk2)) on {1, 2, 3} decrypts under sk2 to {10354, -11527, -392} in BFV, {-4101, -26126, -3435} in BGV, and throws approximation error in CKKS. ([source](https://github.com/openfheorg/openfhe-development/issues/1448))

### `CRYPTO-134` — ciphertext_degree_validation (`PRIMARY`)
- **DON'T:** NEVER feed a 3-part non-relinearized ciphertext into EvalMult, EvalSquare, ComposedEvalMult, EvalFastRotation (BGV/BFV), or BFV EvalRotate/EvalAtIndex.
- **WHEN:** Evaluating homomorphic multiplications, squares, rotations, or hoisted rotations on un-relinearized 3-part ciphertexts (e.g., from EvalMultNoRelin) in BGV, BFV, or CKKS EvalFastRotation.
- **WHY:** Unlike Relinearize, EvalMultAndRelinearize, and BGV/CKKS EvalAutomorphism, these paths omit checking that the input has 2 parts, key-switch only one component with a single key, and drop the rest—silently emitting a valid-looking 2-part ciphertext that decrypts to unrelated values without throwing.
- **PROOF:** openfheorg/openfhe-development#1409 (OpenFHE v1.6.1 and dev 4dccf552): passing EvalMultNoRelin output with maxRelinSkDeg=3 to EvalMult, EvalSquare, ComposedEvalMult, EvalFastRotation, or BFV EvalRotate/EvalAtIndex silently returns wrong plaintexts. ([source](https://github.com/openfheorg/openfhe-development/issues/1409))

### `CRYPTO-135` — bfv_low_limb_decryption (`PRIMARY`)
- **DON'T:** DO NOT route NativeIntegerT::MultiplyAndRound(t, x, q0) through binary64 (double) on low-limb BFV decryption paths.
- **WHEN:** Decrypting BFV ciphertexts with fewer limbs than the chain (e.g., after Compress) when plaintext modulus t >= 2^44 (especially t > 2^53) or near the noise threshold.
- **WHY:** The low-limb decryption path computes round(t * x / q0) via NativeIntegerT::MultiplyAndRound in 53-bit significand double arithmetic; floating-point rounding errors corrupt every slot of fresh encryptions once t > 2^53 and cause failures below the noise threshold (0.999 at t ≈ 2^44, 0.85 at t ≈ 2^50, 0.3 at t ≈ 2^52).
- **PROOF:** openfheorg/openfhe-development#1417 (extending #1406 / Discourse 2379 on OpenFHE v1.6.1): BFV Decrypt after Compress fails in every slot of a fresh encryption for t > 2^53 and fails at 0.3 of the noise threshold for t ≈ 2^52. ([source](https://github.com/openfheorg/openfhe-development/issues/1417))

### `CRYPTO-136` — ckks_bootstrapping (`PRIMARY`)
- **DON'T:** DO NOT use single-iteration ModRaise-first standard CKKS bootstrapping with UNIFORM_TERNARY, FLEXIBLEAUTO, scalingModSize=50, and multiplicativeDepth >= 25 on OpenFHE v1.6.0.
- **WHEN:** Running 1-iteration standard CKKS bootstrap on OpenFHE v1.6.0 with UNIFORM_TERNARY secret key, FLEXIBLEAUTO, levelBudget={3,3}, scalingModSize=50, and multiplicativeDepth >= 25.
- **WHY:** A v1.6.0 regression in this parameter regime injects ~0.2–0.5 approximation error instead of ~1e-4, causing public cc->Decrypt/Decode() to abort with 'approximation error is too high' (while SPARSE_TERNARY, 2-iteration UNIFORM_TERNARY, scalingModSize=59, or multiplicativeDepth=20 remain unaffected).
- **PROOF:** openfheorg/openfhe-development#1364: clean build of OpenFHE v1.6.0 (6206d24f) produces ~0.2–0.5 decode error and throws in Decode() under 1-iteration UNIFORM_TERNARY, FLEXIBLEAUTO, levelBudget={3,3}, scalingModSize=50, multDepth >= 25, whereas v1.5.1 succeeds. ([source](https://github.com/openfheorg/openfhe-development/issues/1364))

### `CRYPTO-137` — strassen_matrix_multiplication (`PRIMARY`)
- **DON'T:** NEVER invoke MatrixStrassen::Mult or its operator* on non-square or mismatched-dimension matrices without enforcing squareness and dimension-equality checks first.
- **WHEN:** Multiplying compatible non-square matrices (such as 4×2 by 2×4) or unequal-dimension matrices using OpenFHE MatrixStrassen<Element>::Mult.
- **WHY:** MatrixStrassen::Mult sizes its working buffers solely from the left operand's row count while linearized matrices store rows × cols elements, causing distributeFrom1ProcRecCAPS to read past the end of the input vector and corrupt output or abort on past-the-end iterator dereference.
- **PROOF:** openfheorg/openfhe-development#1437 (dev 4d5df6b2): multiplying a 4×2 matrix by a 2×4 matrix via MatrixStrassen::Mult silently returns a 4×4 matrix with all 16 entries wrong in Release and aborts under -D_GLIBCXX_DEBUG. ([source](https://github.com/openfheorg/openfhe-development/issues/1437))

### `CRYPTO-138` — bfv_plaintext_ops_and_openmp (`PRIMARY`)
- **DON'T:** DO NOT multiply, add, or subtract a BFV EvalMultNoRelin output with a packed plaintext before converting to EVALUATION format, especially under WITH_OPENMP=ON builds.
- **WHEN:** Combining an un-relinearized BFV product (EvalMultNoRelin) with a packed plaintext via EvalAdd, EvalSub, or EvalMult in OpenFHE v1.6.1 with default WITH_OPENMP=ON.
- **WHY:** EvalMultNoRelin outputs a COEFFICIENT-format ciphertext while plaintexts use EVALUATION format: EvalAdd/EvalSub silently corrupt 8/8 slots (even after Relinearize), and EvalMult(ct_no_relin, plaintext) throws a format-mismatch exception inside an OpenMP parallel region, causing uncatchable process termination.
- **PROOF:** openfheorg/openfhe-development#1408 (OpenFHE v1.6.1, WITH_OPENMP=ON): EvalAdd/EvalSub of EvalMultNoRelin output and plaintext corrupts 8/8 checked slots across all 4 mult techniques, and EvalMult(EvalMultNoRelin(a,b), plaintext) aborts past try/catch even with OMP_NUM_THREADS=1. ([source](https://github.com/openfheorg/openfhe-development/issues/1408))

### `CRYPTO-139` — bfv_default_parameterization (`PRIMARY`)
- **DON'T:** DO NOT ship OpenFHE BFV with default HPSPOVERQLEVELED and BV key switching without verifying full-depth decryption for your exact (t, depth) pair.
- **WHEN:** OpenFHE BFV (v1.3.1 through v1.6.1 and dev) using default HPSPOVERQLEVELED multiplication, BV key switching, 128-bit security, and affected (t, depth) parameters.
- **WHY:** LeveledSHEBFVRNS::RelinearizeCore underestimates noise when dropping levels before relinearization, causing EvalMult at the final level to silently overflow the noise budget and decrypt wrong in every slot.
- **PROOF:** openfheorg/openfhe-development#1407: 20 of 20 runs fail on the last squaring for t=786433 at depth=6, t=7340033 at depth=3, and t=65537 at depth=2 (N=1024). ([source](https://github.com/openfheorg/openfhe-development/issues/1407))

### `CRYPTO-140` — bfv_rns_relinearization (`PRIMARY`)
- **DON'T:** NEVER select RNS levels to drop in BFV relinearization using FindLevelsToDrop(..., isKeySwitch = false) instead of the key-switching criterion.
- **WHEN:** Implementing or modifying leveled RNS BFV relinearization (such as LeveledSHEBFVRNS::RelinearizeCore) paired with BV key switching.
- **WHY:** Passing isKeySwitch = false applies the multiplication-only criterion and omits the BV key-switching noise added at the lower modulus level, so the dropped modulus leaves insufficient noise margin and corrupts every slot.
- **PROOF:** openfheorg/openfhe-development#1407: LeveledSHEBFVRNS::RelinearizeCore calls FindLevelsToDrop(..., isKeySwitch = false), unlike EvalFastRotationPrecompute which already uses the key-switching criterion. ([source](https://github.com/openfheorg/openfhe-development/issues/1407))

### `CRYPTO-141` — fhe_depth_testing (`PRIMARY`)
- **DON'T:** DO NOT validate a leveled BFV configuration using only shallow or intermediate-depth EvalMult tests instead of full-depth squaring and product chains.
- **WHEN:** Testing leveled BFV schemes with level-dropping relinearization (e.g., HPSPOVERQLEVELED with BV key switching) across multiplicative depths >= 2.
- **WHY:** Omitted BV key-switching noise from premature level dropping accumulates along the chain and may only cross the decryption failure boundary at the terminal multiplication while earlier levels still decrypt accurately.
- **PROOF:** openfheorg/openfhe-development#1407: in bfv-default-relin-chain.cpp at t=786433 and depth=6, silent corruption triggers specifically on the last squaring (20/20 runs wrong). ([source](https://github.com/openfheorg/openfhe-development/issues/1407))

### `CRYPTO-142` — ckks_fhew_scheme_switching (`PRIMARY`)
- **DON'T:** DO NOT run EvalCKKStoFHEW() under FIXEDAUTO or FIXEDMANUAL scaling with a 20-bit scaling modulus when exact or unbiased integer transfer is required.
- **WHEN:** OpenFHE CKKS-to-FHEW scheme switching configured with FIXEDAUTO or FIXEDMANUAL rescaling and a small (20-bit) scaling modulus.
- **WHY:** Under FIXEDAUTO or FIXEDMANUAL with a 20-bit scaling modulus, scheme switching loses precision / under-scales during the CKKS-to-FHEW transition, biasing decoded FHEW outputs ~4.7% downward in every slot.
- **PROOF:** openfheorg/openfhe-development#1404: encrypting 10, adding the ciphertext to itself, and switching via EvalCKKStoFHEW() yields 19 in every slot instead of 20 (~4.7% too small). ([source](https://github.com/openfheorg/openfhe-development/issues/1404))

### `CRYPTO-143` — bfv_behz_base_conversion (`PRIMARY`)
- **DON'T:** NEVER combine BFV BEHZ multiplication with a plaintext modulus t large enough to enlarge m_sk ~9-10 bits past the ciphertext primes q_j.
- **WHEN:** OpenFHE BFV with SetMultiplicationTechnique(BEHZ), NATIVE_SIZE=64, SetScalingModSize(40), and t >= 2^35 (deterministic at t ≈ 2^36), even under HEStd_128_classic.
- **WHY:** BEHZ precomputation enlarges auxiliary modulus m_sk beyond the q_j primes, causing FastBaseConvSK to pass unreduced m_sk into ModSubFast(m_sk, q_j) so 64-bit unsigned subtraction wraps and outputs garbage ciphertexts without error.
- **PROOF:** openfheorg/openfhe-development#1414: with 40-bit primes and t ≈ 2^36 (v1.3.1, v1.6.1, dev), Decrypt(EvalMultNoRelin(Enc(0), Enc(0))) is nonzero in every slot at both N=2048 and HEStd_128_classic. ([source](https://github.com/openfheorg/openfhe-development/issues/1414))

### `CRYPTO-144` — rns_modular_arithmetic (`PRIMARY`)
- **DON'T:** NEVER call ModSubFast(x, q_j) in RNS base-conversion routines when x is an enlarged auxiliary modulus like m_sk not guaranteed strictly below q_j.
- **WHEN:** Implementing RNS fast base conversion (such as FastBaseConvSK) in 64-bit word arithmetic where an auxiliary modulus can exceed individual ciphertext CRT primes q_j.
- **WHY:** ModSubFast skips modular reduction and assumes operands are strictly < q_j; when BEHZ enlarges m_sk past q_j, subtracting without reducing m_sk mod q_j underflows the 64-bit word and silently wraps.
- **PROOF:** openfheorg/openfhe-development#1414: reducing m_sk mod q_j and calling ModSub instead of ModSubFast(m_sk, q_j) in FastBaseConvSK eliminates the wrap while remaining bit-identical when non-wrapping. ([source](https://github.com/openfheorg/openfhe-development/issues/1414))

### `CRYPTO-145` — bfv_behz_multiplication (`PRIMARY`)
- **DON'T:** DO NOT assume EvalMultNoRelin bypasses BEHZ base-conversion wraparound or that a single passing run at t ~ 2^35 rules out m_sk corruption.
- **WHEN:** Evaluating BFV BEHZ multiplication (EvalMult, EvalMultNoRelin, EvalSquare) near the m_sk enlargement boundary (e.g., 40-bit primes with t ~ 2^35).
- **WHY:** The FastBaseConvSK ModSubFast wraparound occurs inside the BEHZ tensor-product base conversion independent of relinearization, and at ~9 bits of m_sk excess it corrupts only some randomized runs intermittently.
- **PROOF:** openfheorg/openfhe-development#1414: reproducer uses EvalMultNoRelin(Enc(0), Enc(0)) and observes intermittent wrong runs at t ~ 2^35 (m_sk 9 bits longer) before deterministic failure at t ≈ 2^36. ([source](https://github.com/openfheorg/openfhe-development/issues/1414))

### `CRYPTO-146` — bfv_behz_decryption (`PRIMARY`)
- **DON'T:** NEVER use OpenFHE BFV with BEHZ and plaintext modulus t > 2^37, even for fresh Encrypt/Decrypt calls with zero homomorphic multiplications.
- **WHEN:** OpenFHE BFV (v1.6.1 and dev) configured with SetMultiplicationTechnique(BEHZ), NATIVE_SIZE=64, and t > 2^37 (accepted up to 2^42-2^45 depending on depth).
- **WHY:** BEHZ decryption computes and reduces modulo t * gamma (gamma = 2^26) in 64-bit signed/unsigned words; once t > 2^37, t * 2^26 exceeds 2^63 and silently overflows 64-bit arithmetic in Decrypt without raising an error.
- **PROOF:** openfheorg/openfhe-development#1413: fresh Encrypt->Decrypt fails rarely just above 2^37 and fails for every fresh encryption from ~1.01 * 2^37 onward while GenCryptoContext accepts t up to ~2^44 at depth 2. ([source](https://github.com/openfheorg/openfhe-development/issues/1413))

### `CRYPTO-147` — fhe_parameter_validation (`PRIMARY`)
- **DON'T:** DO NOT leave RNS arithmetic word-width preconditions like t * 2^26 < 2^58 as unchecked source comments instead of rejecting invalid parameters in GenCryptoContext.
- **WHEN:** Authoring RNS/FHE context builders that rely on fixed 64-bit integer bounds (NATIVE_SIZE=64) during encryption, evaluation, or decryption.
- **WHY:** Because BEHZ decryption silently reduces modulo t * 2^26 in 64-bit words, leaving the comment-only bound unchecked allows callers to instantiate seemingly valid contexts up to t ~ 2^44 that deterministically corrupt plaintexts.
- **PROOF:** openfheorg/openfhe-development#1413: code comments state the precondition t * 2^26 < 2^58, yet GenCryptoContext accepts t up to 2^42-2^45 with BEHZ, requiring an explicit check rejecting t >= 2^37. ([source](https://github.com/openfheorg/openfhe-development/issues/1413))

### `CRYPTO-148` — bfv_technique_portability (`PRIMARY`)
- **DON'T:** NEVER extrapolate validated 46-bit plaintext modulus bounds from HPS or HPSPOVERQ BFV onto BEHZ configurations.
- **WHEN:** Switching BFV SetMultiplicationTechnique from HPS/HPSPOVERQ/HPSPOVERQLEVELED to BEHZ while retaining large plaintext moduli (37 to 46 bits).
- **WHY:** Unlike HPS variants tested up to 46-bit plaintext moduli, BEHZ multiplies t by gamma = 2^26 inside 64-bit decryption arithmetic, creating a silent overflow wall at t > 2^37 even though the shared parameter API accepts much larger t.
- **PROOF:** openfheorg/openfhe-development#1413: OpenFHE tests 46-bit plaintext moduli for other BFV techniques and accepts BEHZ up to 2^42-2^45, yet BEHZ Decrypt breaks immediately above t = 2^37. ([source](https://github.com/openfheorg/openfhe-development/issues/1413))
