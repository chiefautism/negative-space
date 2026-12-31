# Cryptographic Protocols, ZK, MPC & Attacks — Negative-Space Constraints (`46` verified)

> Bleichenbacher, CRIME/POODLE/ROBOT, Fiat-Shamir Frozen Heart, invalid-curve & RNG bugs  
> **Compressed constraints:** `46` | **Back to:** [README.md](../README.md)

## Tier S — Hard Laws, Proofs, Filings, Recalls, Exploits & Precedents (46)

### `CRYPTO-001` — block_cipher_modes
- **DON'T:** NEVER apply a raw block cipher primitive directly to payloads larger than a single fixed block.
- **WHEN (Context/Regime):** When encrypting multi-block messages under one symmetric key.
- **WHY IT BREAKS:** A block cipher only secures one fixed-length bit group; multi-block payloads require a mode of operation to preserve confidentiality across blocks.
- **PROOF:** Block cipher single-block transformation boundary ([source](https://en.wikipedia.org/wiki/Block_cipher_mode_of_operation))

### `CRYPTO-002` — block_cipher_modes
- **DON'T:** NEVER reuse an initialization vector (IV) under the same symmetric encryption key.
- **WHEN (Context/Regime):** When performing independent encryption calls in IV-based block cipher modes.
- **WHY IT BREAKS:** Reusing an IV causes identical plaintexts under the same key to yield identical ciphertexts, leaking message equality and structure.
- **PROOF:** Block cipher mode IV uniqueness requirement ([source](https://en.wikipedia.org/wiki/Block_cipher_mode_of_operation))

### `CRYPTO-003` — block_cipher_modes
- **DON'T:** DO NOT use a predictable non-repeating IV in block cipher modes that require a random IV.
- **WHEN (Context/Regime):** When operating modes whose security guarantees require IV unpredictability, not merely uniqueness.
- **WHY IT BREAKS:** Predictable IVs violate the mode's randomness assumptions and enable chosen-plaintext distinguishing or correlation attacks.
- **PROOF:** Block cipher mode random-IV requirement ([source](https://en.wikipedia.org/wiki/Block_cipher_mode_of_operation))

### `CRYPTO-004` — block_cipher_modes
- **DON'T:** DO NOT feed a truncated final data fragment into a whole-block cipher mode without padding.
- **WHEN (Context/Regime):** When encrypting messages whose byte length is not a multiple of the cipher block size in non-streaming modes.
- **WHY IT BREAKS:** Whole-block modes operate strictly on full fixed-size blocks and fail on partial trailing data unless padded or run in a stream-cipher mode.
- **PROOF:** Block cipher fixed-block padding rule ([source](https://en.wikipedia.org/wiki/Block_cipher_mode_of_operation))

### `CRYPTO-005` — block_cipher_modes
- **DON'T:** NEVER rely on encryption mode error propagation for message integrity or authenticity.
- **WHEN (Context/Regime):** When transmitting ciphertexts over channels vulnerable to active bit modification.
- **WHY IT BREAKS:** Standard confidentiality modes do not guarantee integrity; detecting tampering requires an authenticated encryption mode or separate MAC.
- **PROOF:** Authenticated encryption vs. confidentiality mode separation ([source](https://en.wikipedia.org/wiki/Block_cipher_mode_of_operation))

### `CRYPTO-006` — cluster_smc_secret_splitting
- **DON'T:** Do not allow any single peer hospital in an SMC cluster—or the central server—to receive another hospital's unsplit model weights during federated aggregation.
- **WHEN (Context/Regime):** Executing Secure Multi-Party Computation weight aggregation across federated hospital clusters after local training rounds.
- **WHY IT BREAKS:** If any single peer hospital or the central server receives unsplit weights from a participant, it can access that hospital's raw model parameters and infer private patient training samples; weights must be secret-split across multiple cluster peers and summed prior to central server aggregation.
- **PROOF:** arXiv:2208.10919v1 ('Cluster Based Secure Multi-Party Computation in Federated Learning for Histopathology Images') partitions hospitals into clusters where each hospital splits its weights across cluster peers so no single peer can retrieve another's weights, and each peer sums received shares before sending to the central server. ([source](http://arxiv.org/abs/2208.10919v1))

### `CRYPTO-007` — cross_protocol_rsa_reuse
- **DON'T:** NEVER share RSA public key credentials or certificates between modern SSLv3/TLS servers and any host still supporting SSLv2.
- **WHEN (Context/Regime):** Modern SSLv3/TLS endpoints sharing a public key certificate with any SSLv2-enabled service.
- **WHY IT BREAKS:** The obsolete SSLv2 protocol leaks key information cross-protocol that compromises traffic encrypted under otherwise secure SSLv3/TLS suites.
- **PROOF:** DROWN attack (CVE-2016-0800; ~33% of HTTPS sites affected on March 1, 2016) ([source](https://en.wikipedia.org/wiki/DROWN_attack))

### `CRYPTO-008` — cryptanalysis_models
- **DON'T:** NEVER embed predictable boilerplate or recurring plaintexts ("cribs") in ciphers susceptible to known-plaintext correlation.
- **WHEN (Context/Regime):** When adversaries can pair fixed message headers or solved passages with their corresponding ciphertexts.
- **WHY IT BREAKS:** Known plaintext-ciphertext pairs (cribs) allow attackers to mount a known-plaintext attack (KPA) and deduce secret keys or codebooks.
- **PROOF:** Bletchley Park WWII crib-based Known-Plaintext Attack (KPA) ([source](https://en.wikipedia.org/wiki/Known-plaintext_attack))

### `CRYPTO-009` — diffie_hellman_export_primes
- **DON'T:** NEVER allow 512-bit export-grade Diffie–Hellman parameters in key exchange protocols.
- **WHEN (Context/Regime):** Systems negotiating 512-bit Diffie–Hellman key exchange groups.
- **WHY IT BREAKS:** 512-bit Diffie–Hellman primes are practically breakable in real time, permitting decryption of negotiated sessions.
- **PROOF:** Logjam attack demonstration on 512-bit DH systems (May 20, 2015) ([source](https://en.wikipedia.org/wiki/Logjam_%28computer_security%29))

### `CRYPTO-010` — diffie_hellman_prime_sizing
- **DON'T:** NEVER reuse a shared 1024-bit prime number across Diffie–Hellman key exchange deployments; upgrade shared primes to at least 2048 bits.
- **WHEN (Context/Regime):** Diffie–Hellman systems sharing a common prime modulus smaller than 2048 bits across servers or traffic.
- **WHY IT BREAKS:** Sharing one 1024-bit prime across many systems allows state-level precomputation to break the group and decrypt a significant fraction of Internet traffic.
- **PROOF:** Logjam 1024-bit shared-prime DH analysis (May 20, 2015) ([source](https://en.wikipedia.org/wiki/Logjam_%28computer_security%29))

### `CRYPTO-011` — digital_signature_hashing
- **DON'T:** DO NOT deploy short-output hash digests in digital signature schemes assuming encryption-like brute-force bounds protect them.
- **WHEN (Context/Regime):** Digital signature schemes where an adversary can evaluate 2^(l/2) hash inputs.
- **WHY IT BREAKS:** Although birthday attacks do not accelerate breaking encryption schemes beyond brute force, 2^(l/2) hash collisions directly compromise digital signature integrity.
- **PROOF:** Birthday attack digital signature collision vulnerability ([source](https://en.wikipedia.org/wiki/Birthday_attack))

### `CRYPTO-012` — emsec_physical_isolation
- **DON'T:** NEVER route classified and unclassified wiring together or place unshielded sensitive hardware near perimeter walls and building pipes.
- **WHEN (Context/Regime):** Information systems handling classified or sensitive plaintext subject to RF/electrical emission interception (EMSEC/MASINT).
- **WHY IT BREAKS:** Unintentional radio and electrical emanations couple onto nearby unclassified cables, pipes, or through unshielded walls, leaking intelligence-bearing signals unless mitigated by distance, shielding, filtering, and masking noise.
- **PROOF:** TEMPEST / NSA & NATO EMSEC shielding and separation standards ([source](https://en.wikipedia.org/wiki/Tempest_%28codename%29))

### `CRYPTO-013` — entropy_and_rng
- **DON'T:** NEVER rely on upstream statistical output tests to detect a compromised random number generator.
- **WHEN (Context/Regime):** When an isolated RNG component could be altered to emit attacker-predictable pseudo-random bits.
- **WHY IT BREAKS:** Predictable subverted RNG outputs pass upstream bit tests while totally breaking key secrecy via a single-access compromise that requires no exfiltration channel.
- **PROOF:** Subverted RNG silent compromise without outbound exfiltration ([source](https://en.wikipedia.org/wiki/Random_number_generator_attack))

### `CRYPTO-014` — export_grade_rsa
- **DON'T:** NEVER permit 512-bit or smaller RSA EXPORT cipher suites on SSL/TLS endpoints.
- **WHEN (Context/Regime):** SSL/TLS servers allowing legacy export-grade RSA moduli <= 512 bits during cipher suite negotiation.
- **WHY IT BREAKS:** Because the handshake Finished hash depended only on the master secret, a MitM can downgrade cipher negotiation to 512-bit RSA and factor the modulus via the Number Field Sieve for ~$100 in cloud compute.
- **PROOF:** FREAK ("Factoring RSA Export Keys", 2015) ([source](https://en.wikipedia.org/wiki/FREAK))

### `CRYPTO-015` — finite_group_validation
- **DON'T:** NEVER accept peer group elements in Diffie–Hellman or DH-EKE over a large finite group without verifying subgroup confinement.
- **WHEN (Context/Regime):** Cryptographic key exchange operating in a large finite group where peer inputs can influence the subgroup order.
- **WHY IT BREAKS:** Unvalidated peer elements can force the derived key into an unexpectedly small subgroup, collapsing the effective key space.
- **PROOF:** Small subgroup confinement attack on Diffie–Hellman and DH-EKE ([source](https://en.wikipedia.org/wiki/Small_subgroup_confinement_attack))

### `CRYPTO-016` — hardware_fault_resistance
- **DON'T:** NEVER assume CPU instruction execution or memory integrity holds without physical protections against out-of-spec voltage, thermal, or EM stress.
- **WHEN (Context/Regime):** Memory and CPU hardware exposed to high voltages, extreme temperatures, or electromagnetic pulses beyond design operating limits.
- **WHY IT BREAKS:** Out-of-tolerance physical stress induces faults that corrupt critical data or coerce mis-executed instructions, propagating through the fault-error-failure cycle.
- **PROOF:** Physical fault injection on computer memory and CPUs ([source](https://en.wikipedia.org/wiki/Fault_injection))

### `CRYPTO-017` — hash_collision_sizing
- **DON'T:** NEVER size a cryptographic hash output of bit length l assuming collision resistance equals preimage resistance (2^(l-1)).
- **WHEN (Context/Regime):** Cryptographic schemes relying on collision resistance of an l-bit hash digest (H = 2^l).
- **WHY IT BREAKS:** The birthday problem lowers 50%-probability collision discovery to 2^(l/2) evaluations classically (and 2^(l/3) under disputed quantum bounds), halving effective bit security.
- **PROOF:** Birthday attack collision bound (2^(l/2) classical vs 2^(l-1) preimage resistance) ([source](https://en.wikipedia.org/wiki/Birthday_attack))

### `CRYPTO-018` — hash_functions
- **DON'T:** NEVER use non-cryptographic hashes such as CRC on attacker-manipulable inputs.
- **WHEN (Context/Regime):** When hashing untrusted inputs in integrity checks, hash tables, or filters.
- **WHY IT BREAKS:** Non-cryptographic hashes like CRC lack collision resistance, letting attackers trivially forge colliding inputs for integrity bypass or hash-flooding DoS.
- **PROOF:** CRC collision weakness and hash-flooding attacks ([source](https://en.wikipedia.org/wiki/Hash_collision))

### `CRYPTO-019` — hash_functions
- **DON'T:** DO NOT assume any fixed-output cryptographic hash function is collision-free.
- **WHEN (Context/Regime):** When compressing arbitrary-length inputs into a fixed-length digest.
- **WHY IT BREAKS:** Because the input domain vastly exceeds the fixed output range, collisions inevitably exist by the pigeonhole principle; security rests solely on computational infeasibility of finding them.
- **PROOF:** Pigeonhole principle on fixed-length Cryptographic Hash Functions (CHFs) ([source](https://en.wikipedia.org/wiki/Hash_collision))

### `CRYPTO-020` — http_compression_side_channel
- **DON'T:** NEVER serve HTTPS responses containing secret data with HTTP compression enabled.
- **WHEN (Context/Regime):** HTTPS connections using adaptive HTTP compression over hypertext payloads.
- **WHY IT BREAKS:** Adaptive compression leaks information about confidential hypertext content through compressed response-size variations across HTTPS traffic.
- **PROOF:** BREACH (Black Hat USA, August 2013; Angelo Prado, Neal Harris, Yoel Gluck) ([source](https://en.wikipedia.org/wiki/BREACH))

### `CRYPTO-021` — key_derivation
- **DON'T:** NEVER use raw human passwords directly as cryptographic keys without key stretching.
- **WHEN (Context/Regime):** When deriving keys from user-chosen passwords or passphrases.
- **WHY IT BREAKS:** Human passwords are short and predictable, allowing fast brute-force recovery unless each candidate test is slowed via iterated hashing, modified cipher schedules, or high memory cost.
- **PROOF:** Key stretching vs. password brute-force cracking ([source](https://en.wikipedia.org/wiki/Key_stretching))

### `CRYPTO-022` — key_exchange_and_tls
- **DON'T:** NEVER derive session keys from a static long-term server private key without forward secrecy.
- **WHEN (Context/Regime):** When negotiating TLS or transport connections over networks subject to passive traffic recording.
- **WHY IT BREAKS:** Any future leak of the long-term secret (such as via Heartbleed) enables retroactive decryption of all previously recorded sessions.
- **PROOF:** OpenSSL Heartbleed key compromise vs. TLS Forward Secrecy ([source](https://en.wikipedia.org/wiki/Forward_secrecy))

### `CRYPTO-023` — key_exchange_and_tls
- **DON'T:** DO NOT equate generating a unique key per session with forward secrecy.
- **WHEN (Context/Regime):** When session keys remain derivable from long-term secrets despite being unique per connection.
- **WHY IT BREAKS:** Per-session isolation only bounds single-session leaks; forward secrecy additionally requires that compromising long-term secrets cannot compromise past session keys.
- **PROOF:** Perfect Forward Secrecy (PFS) definition ([source](https://en.wikipedia.org/wiki/Forward_secrecy))

### `CRYPTO-024` — key_exchange_and_tls
- **DON'T:** NEVER assume forward secrecy holds if an attacker can tamper with the device's session-key RNG.
- **WHEN (Context/Regime):** When an adversary can modify ephemeral key generation rather than only reading long-term keys.
- **WHY IT BREAKS:** A backdoored generator such as Dual_EC_DRBG allows the attacker to predict ephemeral session keys directly, bypassing forward secrecy.
- **PROOF:** Backdoored Dual_EC_DRBG session-key generator compromise ([source](https://en.wikipedia.org/wiki/Forward_secrecy))

### `CRYPTO-025` — key_generation_and_ciphers
- **DON'T:** DO NOT use ciphers with weak-key classes when keys are derived non-randomly or influenced by untrusted inputs.
- **WHEN (Context/Regime):** When key material is not sampled uniformly at random from the full keyspace.
- **WHY IT BREAKS:** Weak keys trigger degraded cipher behavior; unlike uniform RNG draws, biased or attacker-influenced key selection can land inside the weak-key subset.
- **PROOF:** Cipher non-flat keyspace weak-key pathology ([source](https://en.wikipedia.org/wiki/Weak_key))

### `CRYPTO-026` — lattice_basis_reduction
- **DON'T:** DO NOT ground cryptographic hardness on finding short lattice vectors or solving integer linear programming in low or fixed lattice dimensions d.
- **WHEN (Context/Regime):** Integer lattices in Rn with dimension d <= n and maximum basis vector norm B.
- **WHY IT BREAKS:** The LLL algorithm computes a short, nearly orthogonal reduced basis in polynomial time O(d^5 n log^3 B), solving fixed-dimension ILP and rational approximation efficiently.
- **PROOF:** Lenstra–Lenstra–Lovász (LLL) lattice basis reduction algorithm (1982) ([source](https://en.wikipedia.org/wiki/Lenstra%E2%80%93Lenstra%E2%80%93Lov%C3%A1sz_lattice_basis_reduction_algorithm))

### `CRYPTO-027` — malleability_and_integrity
- **DON'T:** NEVER send structured financial or command messages over an unauthenticated malleable stream cipher.
- **WHEN (Context/Regime):** When an on-path attacker knows the plaintext field layout and can flip ciphertext bits on the wire.
- **WHY IT BREAKS:** Malleability lets an attacker transform encrypted plaintext m into a valid encryption of f(m)—altering transfer amounts or destination accounts—without decrypting m.
- **PROOF:** Stream cipher malleability on bank wire transfers ([source](https://en.wikipedia.org/wiki/Malleability_%28cryptography%29))

### `CRYPTO-028` — malleability_and_integrity
- **DON'T:** DO NOT assume CPA or non-adaptive CCA1 semantic security provides non-malleability.
- **WHEN (Context/Regime):** When selecting encryption schemes for environments exposed to active ciphertext tampering.
- **WHY IT BREAKS:** Schemes can satisfy CPA and CCA1 security while remaining malleable; non-malleability is equivalent only to adaptive chosen-ciphertext security (CCA2).
- **PROOF:** CCA1 malleability vs. CCA2 non-malleability equivalence ([source](https://en.wikipedia.org/wiki/Malleability_%28cryptography%29))

### `CRYPTO-029` — mechanical_acoustic_emanations
- **DON'T:** DO NOT disregard acoustic emissions and mechanical vibrations of input hardware as non-leaking side channels.
- **WHEN (Context/Regime):** Sensitive typing or input operations near unisolated acoustic receivers or motion sensors such as smartphones.
- **WHY IT BREAKS:** Keystrokes produce compromising mechanical vibrations and sounds that nearby motion sensors can record and analyze to reconstruct user input.
- **PROOF:** TEMPEST mechanical vibration keystroke logging via smartphone motion sensors ([source](https://en.wikipedia.org/wiki/Tempest_%28codename%29))

### `CRYPTO-030` — network_authentication
- **DON'T:** NEVER communicate over unencrypted networks or accept peers without mutually trusted endpoint authentication.
- **WHEN (Context/Regime):** When an on-path adversary can intercept, relay, and inject messages between two endpoints.
- **WHY IT BREAKS:** Without CA-backed or mutual endpoint authentication, an active MITM establishes separate connections with each victim and silently controls the entire session.
- **PROOF:** Active MITM eavesdropping on unencrypted Wi-Fi vs. TLS CA authentication ([source](https://en.wikipedia.org/wiki/Man-in-the-middle_attack))

### `CRYPTO-031` — openssl_quic_handshake_performance
- **DON'T:** Do not invoke `OSSL_DECODER_CTX_new_for_pkey` on hot QUIC or TLS handshake paths in OpenSSL 3.0 expecting OpenSSL 1.1 single-threaded throughput.
- **WHEN (Context/Regime):** When decoding keys via `OSSL_DECODER_CTX_new_for_pkey` in OpenSSL 3.0 during high-frequency QUIC handshakes, even inside a single-threaded process.
- **WHY IT BREAKS:** Unlike OpenSSL 1.1, OpenSSL 3.0's `OSSL_DECODER_CTX_new_for_pkey` unconditionally acquires and releases `pthread_rwlock` locks and performs case-insensitive string hashtable lookups against `OSSL_LIB_CTX`, turning ~26% of CPU time into lock and lookup overhead and doubling handshake test latency.
- **PROOF:** GitHub issue openssl/openssl#20286 ("3.0 performance degraded due to locking") shows `quic_lib_tests --gtest_filter=*ZeroRttDisabled*` time doubling in OpenSSL 3.0 vs 1.1 even in a single-threaded binary: `perf report` shows `__pthread_rwlock_rdlock` (8.38%) + `__pthread_rwlock_unlock` (7.65%) consuming ~16% CPU and case-insensitive hashtable lookup (`getrn` 4.98%, `ossl_tolower` 3.37%, `ossl_lh_strcasehash` 3.30%, `OPENSSL_strcasecmp` 2.72%, `ossl_lib_ctx_get_data` 2.29%) consuming ~10% CPU inside `OSSL_DECODER_CTX_new_for_pkey`. ([source](https://github.com/openssl/openssl/issues/20286))

### `CRYPTO-032` — oracle_attacks
- **DON'T:** NEVER expose a decryption oracle that returns plaintext or decryption feedback for arbitrary chosen ciphertexts.
- **WHEN (Context/Regime):** When untrusted callers can submit crafted ciphertexts to a decryption endpoint.
- **WHY IT BREAKS:** Under a chosen-ciphertext attack (CCA), adversaries probe chosen ciphertexts and use leaked decryption outputs to recover the secret key.
- **PROOF:** Chosen-ciphertext attack (CCA) model (Luby, Bellare et al.) ([source](https://en.wikipedia.org/wiki/Chosen-ciphertext_attack))

### `CRYPTO-033` — password_hash_salting
- **DON'T:** NEVER store password hashes without unique per-password salts generated via a key derivation function.
- **WHEN (Context/Regime):** Password databases storing hashed credentials susceptible to database leakage.
- **WHY IT BREAKS:** Unsalted hashes let attackers with a leaked hash database recover plaintext passwords via precomputed rainbow tables that trade storage for massive compute savings over brute force.
- **PROOF:** Rainbow table space-time tradeoff attack (Philippe Oechslin / Martin Hellman) ([source](https://en.wikipedia.org/wiki/Rainbow_table))

### `CRYPTO-034` — preboot_memory_isolation
- **DON'T:** DO NOT permit unauthenticated removable-disk booting or leave sensitive encryption keys in volatile system RAM on physically accessible hosts.
- **WHEN (Context/Regime):** Hosts reachable by physical attackers within seconds to minutes of power-off or hard reset.
- **WHY IT BREAKS:** Hardware memory remanence bypasses software disk encryption layers, allowing a lightweight removable-disk OS to read residual RAM contents directly.
- **PROOF:** Cold boot / platform reset attack memory acquisition ([source](https://en.wikipedia.org/wiki/Cold_boot_attack))

### `CRYPTO-035` — ram_key_remanence
- **DON'T:** NEVER rely on full disk encryption—even with a Trusted Platform Module (TPM)—to protect keys kept in DRAM or SRAM against physical reset access.
- **WHEN (Context/Regime):** Running or recently powered-off machines exposed to physical access while encryption keys reside in volatile RAM.
- **WHY IT BREAKS:** DRAM and SRAM data remanence keeps memory contents readable for seconds to minutes after power-off, letting a hard reset and removable-media OS boot dump pre-boot keys.
- **PROOF:** Cold boot attack against full disk encryption and TPM-equipped systems ([source](https://en.wikipedia.org/wiki/Cold_boot_attack))

### `CRYPTO-036` — rsa_fault_injection
- **DON'T:** Do NOT run unprotected RSA signing implementations (such as standard WolfSSL RSA signing) on multi-tenant FPGA-CPU hosts assuming practical Rowhammer key-faulting is too slow or rare.
- **WHEN (Context/Regime):** Executing RSA signature generation in software (e.g., WolfSSL) on shared host DRAM alongside untrusted FPGA tenants.
- **WHY IT BREAKS:** Accelerated FPGA-to-DRAM Rowhammering corrupts RSA state or intermediate values in memory within tens of signing operations (58 signatures on average), turning transient DRAM bit flips into deterministic cryptographic fault attacks.
- **PROOF:** In 'JackHammer: Efficient Rowhammer on Heterogeneous FPGA-CPU Platforms' (arXiv:1912.11523v3), FPGA-driven JackHammer reliably induces a fault in WolfSSL RSA signing after an average of 58 signatures (25% faster than CPU Rowhammer), and in some scenarios produces faulty signatures >3x more often and nearly 3x faster than conventional CPU Rowhammer. ([source](http://arxiv.org/abs/1912.11523v3))

### `CRYPTO-037` — secure_aggregation_vs_he
- **DON'T:** Do not use Homomorphic Encryption (HE) as the gradient-protection mechanism in Vertical Federated Learning when state-of-the-art Secure Aggregation modules satisfy the security requirements.
- **WHEN (Context/Regime):** Designing cross-organization Vertical Federated Learning systems (e.g., financial fraud detection or disease detection) where data points are split across participants and training throughput matters.
- **WHY IT BREAKS:** Homomorphic Encryption imposes a 910× to 38,000× runtime slowdown over Secure Aggregation without improving model training performance, creating severe computational bottlenecks in iterative VFL gradient exchange.
- **PROOF:** arXiv:2305.11236v1 ('Efficient Vertical Federated Learning with Secure Aggregation') empirically showed that VFL with Secure Aggregation matches training performance while achieving a 9.1e2 to 3.8e4 speedup compared to Homomorphic Encryption. ([source](http://arxiv.org/abs/2305.11236v1))

### `CRYPTO-038` — side_channel_hardware
- **DON'T:** DO NOT let cryptographic hardware execution timing or power draw vary across secret-dependent branches.
- **WHEN (Context/Regime):** When executing cryptographic primitives on semiconductor devices observable via power probes.
- **WHY IT BREAKS:** Semiconductor voltage transitions move electric charges proportional to instructions, allowing Simple Power Analysis (SPA) to visually extract key-dependent execution paths from power traces.
- **PROOF:** Simple Power Analysis (SPA), Kocher, Jaffe, and Jun (1998) ([source](https://en.wikipedia.org/wiki/Power_analysis))

### `CRYPTO-039` — side_channel_hardware
- **DON'T:** NEVER leave intermediate cryptographic values correlated with unmasked secret bits across repeated hardware operations.
- **WHEN (Context/Regime):** When a hardware device performs multiple operations under the same secret key with measurable current draw.
- **WHY IT BREAKS:** Differential Power Analysis (DPA) applies statistical correlation across multiple power traces to isolate tiny charge variations and recover secret intermediate states.
- **PROOF:** Differential Power Analysis (DPA), Kocher, Jaffe, and Jun (1998) ([source](https://en.wikipedia.org/wiki/Power_analysis))

### `CRYPTO-040` — ssl3_downgrade_fallback
- **DON'T:** NEVER allow TLS clients or servers to fall back to SSL 3.0 during connection negotiation.
- **WHEN (Context/Regime):** TLS deployments supporting automatic downgrade fallback to SSL 3.0.
- **WHY IT BREAKS:** Downgrading to SSL 3.0 exposes a padding oracle enabling plaintext recovery at an average rate of 256 SSL 3.0 requests per encrypted byte.
- **PROOF:** POODLE (CVE-2014-3566, Google Security Team, October 14, 2014) ([source](https://en.wikipedia.org/wiki/POODLE))

### `CRYPTO-041` — sslv2_fleet_decommissioning
- **DON'T:** DO NOT treat disabling SSLv2 on only the primary TLS server as complete remediation when the certificate is deployed elsewhere.
- **WHEN (Context/Regime):** Multi-server environments reusing a public key certificate across hosts where any secondary host retains SSLv2.
- **WHY IT BREAKS:** Even after patching OpenSSL on the TLS host, any separate SSLv2 server holding the same certificate continues leaking key material usable against the TLS server.
- **PROOF:** DROWN OpenSSL patch limitation (CVE-2016-0800) ([source](https://en.wikipedia.org/wiki/DROWN_attack))

### `CRYPTO-042` — symmetric_block_ciphers
- **DON'T:** NEVER deploy single-pass DES with its 56-bit key for confidentiality.
- **WHEN (Context/Regime):** When protecting data against modern cryptanalysis or compute hardware.
- **WHY IT BREAKS:** Exponential compute growth (Moore's law) and cryptanalysis make exhaustive search over the 56-bit keyspace practical.
- **PROOF:** DES 56-bit brute-force exhaustion ([source](https://en.wikipedia.org/wiki/Triple_DES))

### `CRYPTO-043` — symmetric_block_ciphers
- **DON'T:** NEVER use Triple DES (3DES / TDEA) for active encryption after 2023.
- **WHEN (Context/Regime):** When encrypting new data rather than decrypting legacy ciphertexts.
- **WHY IT BREAKS:** 3DES caps effective security at 112 bits and suffers from vulnerabilities exposed in CVE-2016-2183, driving NIST deprecation in 2019 and disallowance by end of 2023.
- **PROOF:** CVE-2016-2183 and NIST 3DES disallowance (2023) ([source](https://en.wikipedia.org/wiki/Triple_DES))

### `CRYPTO-044` — tls_padding_validation
- **DON'T:** DO NOT deploy TLS implementations with non-strict padding verification when disabling SSL 3.0 fallback.
- **WHEN (Context/Regime):** TLS implementations processing padded ciphertexts without strict padding validation.
- **WHY IT BREAKS:** Weak padding validation replicates the POODLE padding oracle directly over TLS without needing an SSL 3.0 downgrade.
- **PROOF:** POODLE variant against TLS (CVE-2014-8730, December 8, 2014) ([source](https://en.wikipedia.org/wiki/POODLE))

### `CRYPTO-045` — tls_spdy_compression
- **DON'T:** NEVER enable protocol-level compression on HTTPS or SPDY sessions carrying secret authentication cookies.
- **WHEN (Context/Regime):** Authenticated web sessions using HTTPS or SPDY with protocol compression enabled.
- **WHY IT BREAKS:** Compression ratio differences leak secret web cookie contents across encrypted frames, allowing authentication session hijacking.
- **PROOF:** CRIME (CVE-2012-4929) ([source](https://en.wikipedia.org/wiki/CRIME))

### `CRYPTO-046` — zero_knowledge_signatures
- **DON'T:** NEVER apply the Fiat–Shamir transformation to a private-coin interactive proof of knowledge.
- **WHEN (Context/Regime):** When converting an interactive proof of knowledge into a non-interactive digital signature scheme.
- **WHY IT BREAKS:** The transformation requires verifier random coins to be public throughout the protocol; private verifier randomness breaks soundness or zero-knowledge when replaced by a deterministic hash.
- **PROOF:** Fiat–Shamir heuristic (Fiat and Shamir, 1986) ([source](https://en.wikipedia.org/wiki/Fiat%E2%80%93Shamir_transformation))
