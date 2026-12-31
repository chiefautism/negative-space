# Cryptographic Protocols, ZK & MPC (`98` constraints)

> Bleichenbacher, CRIME/POODLE/ROBOT, Fiat-Shamir, invalid-curve & RNG bugs  
> Pillar: [Computing, Math & Security](README.md) · [Root](../../README.md)

## Tier S — Hard Laws, Proofs, Filings, Recalls, Exploits & Precedents (81)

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

## Tier A — Empirical Failure Modes & Postmortems (17)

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
