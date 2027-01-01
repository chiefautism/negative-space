# Cryptographic Protocols, ZK Circuits, FHE & Implementation Security — Experience Tree (`460` walls · `130` Diamond S3)

> **Regime A — Code-Provable Dominant (95% Provable via PoC / ZK Witness / ProVerif / SageMath)**  
> **Backbone:** `Entropy & Keys → Symmetric/AEAD/Hash → Curves & Signatures → Protocols/TLS/MPC → ZK Circuits & Fiat-Shamir → FHE/Lattice/PQC → Side-Channels & Impl`  
> [← All Trees](README.md) · [Thesis](../THESIS.md) · [Epistemic Audit](../EPISTEMIC_AUDIT.md) · [Root](../README.md)

## Coverage & Bottleneck Map (Spot Thin Nodes Immediately)

| Stage / Node | Metric or Minimal Criterion | Walls | Diamond S3 | Code-Provable | Informal-Only |
| :--- | :--- | ---: | ---: | ---: | ---: |
| **1. Entropy, CSPRNG, Nonces & Key Lifecycle** | Indistinguishability, Zero Nonce Collision, Forward Secrecy | **24** | 6 | 24 | 0 |
| **2. Symmetric Ciphers, AEAD, Hashing, MACs & KDFs** | IND-CCA2 / Key Commitment, Forgery Bound | **44** | 14 | 44 | 0 |
| **3. RSA, Elliptic Curves, Pairings & Signatures** | EUF-CMA Security, Subgroup Validity, Zero Malleability | **68** | 18 | 65 | 3 |
| **4. Network Protocols, TLS/QUIC, X.509, MPC & TSS** | Session Binding, Replay Immunity, Malicious-Majority Safety | **90** | 28 | 83 | 7 |
| **5. ZK Arithmetic Circuits, Soundness & Fiat-Shamir** | Zero Under-Constrained Witnesses, Transcript Completeness | **101** | 22 | 101 | 0 |
| **6. FHE (CKKS/BFV/TFHE), Lattices & Post-Quantum Crypto** | IND-CPA-D Noise Budget, Lattice Reduction Margin | **67** | 19 | 59 | 8 |
| **7. Constant-Time Impl, Fault Injection, Hardware & Libs** | Zero Secret-Dependent Timing/Cache/Power Leakage | **66** | 23 | 61 | 5 |

**STPA Failure Distribution:** `OMITTED`=240 · `WRONG-REGIME`=171 · `BAD-TIMING`=24 · `OVERDONE`=25

---

## 1. Entropy, CSPRNG, Nonces & Key Lifecycle (`24` walls · `6` Diamond S3)
> **Target / Criterion:** Indistinguishability, Zero Nonce Collision, Forward Secrecy

### `CRYPTO-300` — hsm_pkcs11_api_policy (`DIAMOND-S3` · `CODE-PROVABLE:proverif_tamarin` · `STPA:WRONG-REGIME`)
- **DON'T:** NEVER allow a PKCS#11 wrapping key to simultaneously hold CKA_WRAP and CKA_DECRYPT on an HSM protecting unextractable keys.
- **WHEN:** When configuring PKCS#11 key templates, token policies, or HSM role permissions for keys marked CKA_EXTRACTABLE=FALSE.
- **WHY:** A key marked unextractable can still be exported encrypted via C_WrapKey under a wrapping key with CKA_DECRYPT, after which C_Decrypt returns the raw key plaintext outside the hardware boundary.
- **PROOF:** Bortolozzo, Centenaro, Focardi, and Steel ("Attacking and Fixing PKCS#11 Security Tokens", ACM CCS 2010) uncovered C_WrapKey/C_Decrypt attribute-conflict key exfiltration on real HSMs using Tookan. ([source](https://secgroup.dais.unive.it/projects/tookan/))

### `CRYPTO-307` — csprng_vm_snapshots (`DIAMOND-S3` · `CODE-PROVABLE:exploit_poc_repro` · `STPA:WRONG-REGIME`)
- **DON'T:** NEVER assume kernel vmgenid reseeding protects userspace CSPRNG buffers after VM snapshot restoration or cloning.
- **WHEN:** Deploying TLS, AEAD, or signing services with userspace RNG state inside snapshotted or cloned VMs.
- **WHY:** Hypervisor snapshot restores update ACPI vmgenid so the guest kernel reseeds crng, but userspace RNG pools retain pre-snapshot memory state and emit identical nonces across clones.
- **PROOF:** Ristenpart & Yilek (NDSS 2010) and Everspaugh et al. (IEEE S&P 2014) demonstrated VM rollback replays RNG streams; vmgenid analyses confirm it only forces a kernel crng reseed, leaving userspace PRNG caches stale. ([source](https://dev.to/max_quimby/why-snapshot-restore-beats-booting-and-what-it-costs-10ih))

### `CRYPTO-310` — prng_seeding_catastrophe (`DIAMOND-S3` · `CODE-PROVABLE:crypto_poc_script` · `STPA:WRONG-REGIME`)
- **DON'T:** NEVER patch out uninitialized-buffer reads in cryptographic PRNG entropy accumulators to silence Valgrind or sanitizer warnings.
- **WHEN:** Auditing or packaging C cryptographic libraries against memory-safety linters and dynamic analysis tools.
- **WHY:** Removing uninitialized-buffer mixing in OpenSSL left only the 15-bit Unix PID as seed material, shrinking the total keyspace to 32,768 trivially precomputable keys.
- **PROOF:** Debian OpenSSL PRNG flaw CVE-2008-0166 collapsed generated SSH and SSL keyspaces to roughly 32,768 precomputable keys per type after stripping /dev/urandom and buffer-mixing lines. ([source](https://www.cve.org/CVERecord?id=CVE-2008-0166))

### `CRYPTO-358` — e2ee_key_wrapping (`DIAMOND-S3` · `CODE-PROVABLE:crypto_poc_script` · `STPA:WRONG-REGIME`)
- **DON'T:** DO NOT patch malleable key storage solely with RSA key sanity checks that expose distinct validation error states.
- **WHEN:** Validating unwrapped RSA-CRT key components (p, q, u = q^-1 mod p) on client login prior to key usage.
- **WHY:** Distinct sanity-check failure conditions create an error oracle that combines with partial ciphertext overwrites to leak private key bits.
- **PROOF:** ETH Zurich ("Caveat Implementor! Key Recovery Attacks on MEGA") bypassed MEGA's 2022 sanity-check patches using u = q^-1 mod p error oracles. ([source](https://www.research-collection.ethz.ch/bitstreams/822c16bd-4fd5-41ea-8d44-e6ac7c7e9d5e/download))

### `CRYPTO-487` — ecdsa_nonce_cryptanalysis (`DIAMOND-S3` · `CODE-PROVABLE:crypto_poc_script` · `STPA:WRONG-REGIME`)
- **DON'T:** DO NOT generate ECDSA nonces with any polynomial recurrence or partial-bit bias across signatures even when no single nonce ever repeats
- **WHEN:** Designing custom PRNGs or deterministic nonce derivations for ECDSA signing on secp256k1
- **WHY:** Global nonce uniqueness does not protect secp256k1 keys; if consecutive nonces satisfy a deterministic polynomial relation or share biased half-words, Coppersmith/LLL attacks recover the key from public signatures.
- **PROOF:** Kudelski Security "Polynonce" and Half-Half Nonce research on secp256k1 proved lattice reduction recovers full private keys from consecutive nonces obeying low-degree polynomial relations. ([source](https://kudelskisecurity.com/research/lattice-free-half-half-attack-on-bitcoin-and-ethereum))

### `CRYPTO-506` — secret_sharing (`DIAMOND-S3` · `CODE-PROVABLE:crypto_poc_script` · `STPA:OMITTED`)
- **DON'T:** NEVER deploy Shamir Secret Sharing without integrity commitments when a shareholder knows the quorum x-coordinates
- **WHEN:** Implementing threshold secret recovery or quorum key reconstruction where participants choose or submit raw Shamir shares
- **WHY:** Lagrange interpolation at x=0 is strictly linear in each share y_i; knowing the other participants' public x-coordinates lets a single shareholder scale a chosen delta by the inverse Lagrange coefficient and steer the reconstructed secret to any target s' without knowing other shares.
- **PROOF:** attacks/shamir_secret_sharing/share_forgery.py computes forged share ((s_ - s) * pow(const, -1, p) + y) % p using only one share (x, y) and the other participants' x-coordinates xs via Lagrange basis inversion. ([source](https://github.com/jvdsn/crypto-attacks/blob/master/attacks/shamir_secret_sharing/share_forgery.py))

### `CRYPTO-070` — token_expiry_type_confusion_bypass (`SCAR-S2` · `CODE-PROVABLE:exploit_poc_repro` · `STPA:OMITTED`)
- **DON'T:** NEVER skip credential expiration checks or evaluate expiry timestamps using loose scalar-vs-array comparisons.
- **WHEN:** When validating incoming tokens, confirmation codes, or pending invitations on authenticated endpoints.
- **WHY:** Omitting expiry verification or comparing mismatched types (such as an array against a scalar) causes the expiration guard to evaluate falsely as valid, letting stale credentials persist.
- **PROOF:** CWE-1469; CVE-2026-66400 (array-to-scalar comparison bypassing token expiry check), CVE-2024-8642, CVE-2023-48220 ([source](https://cwe.mitre.org/data/definitions/1469.html))

### `CRYPTO-086` — nonblocking_low_entropy_precision_loss (`SCAR-S2` · `CODE-PROVABLE:crypto_poc_script` · `STPA:WRONG-REGIME`)
- **DON'T:** NEVER generate cryptographic keys from non-blocking low-entropy sources or precision-truncated RNGs.
- **WHEN:** Generating long-term keys, certificates, or session tokens under constrained entropy or fixed-width arithmetic.
- **WHY:** Non-blocking pools emit predictable outputs before gathering sufficient randomness, while insufficient numerical precision forces deterministic zero bits, clustering outputs into a small guessable subset.
- **PROOF:** CWE-331; CVE-2001-0950 (non-blocking low-entropy keygen with C rand()), CVE-2008-2108 (insufficient precision causing reliable zero bits) ([source](https://cwe.mitre.org/data/definitions/331.html))

### `CRYPTO-088` — unseeded_prng_session_tokens (`SCAR-S2` · `CODE-PROVABLE:crypto_poc_script` · `STPA:OMITTED`)
- **DON'T:** NEVER invoke a stateful PRNG for session IDs or secrets without verifying explicit CSPRNG seeding.
- **WHEN:** Initializing token or session generators across process restarts or worker spawns.
- **WHY:** An unseeded PRNG starts from a default internal state, yielding deterministic or trivially enumerable sequences that allow attackers to predict active session identifiers.
- **PROOF:** CWE-335; CVE-2018-12520 (unseeded PRNG for session ID generation) ([source](https://cwe.mitre.org/data/definitions/335.html))

### `CRYPTO-253` — ecdsa_nonce_prng (`SCAR-S2` · `CODE-PROVABLE:crypto_poc_script` · `STPA:OMITTED`)
- **DON'T:** DO NOT trust PRNG-backed ECDSA nonces solely because consecutive r-values never repeat and have no bit bias
- **WHEN:** Auditing ECDSA signatures produced by custom, linear-congruential, or legacy PRNGs
- **WHY:** Any algebraic recurrence across sequential nonces lets an attacker eliminate PRNG state variables across a handful of signatures and isolate the long-term private key directly as a polynomial root.
- **PROOF:** Polynonce (IACR ePrint 2023/305) recovered historical Bitcoin and Ethereum ECDSA private keys from weak PRNGs whose nonces obeyed linear or polynomial recurrence relations without reuse or MSB bias. ([source](https://kudelskisecurity.com/research/polynonce-a-tale-of-a-novel-ecdsa-attack-and-bitcoin-tears))

### `CRYPTO-282` — matrix_key_backup_aead (`SCAR-S2` · `CODE-PROVABLE:proverif_tamarin` · `STPA:OMITTED`)
- **DON'T:** NEVER leave backup key-recovery setup unpinned or use AES-CTR without authenticating initialization vectors in encrypted key storage.
- **WHEN:** Implementing server-side zero-knowledge encrypted room-key backups and cross-device history restoration.
- **WHY:** Server-side device-list manipulation can redirect clients to an attacker-controlled backup key for full history escrow, while unauthenticated AES-CTR IVs break IND-CCA security.
- **PROOF:** Albrecht et al. (IEEE S&P 2023 / ePrint 2023/485) chained impersonation into Matrix backup recovery escrow and identified unauthenticated IVs in AES-CTR storage flows. ([source](https://pure.royalholloway.ac.uk/files/69654010/dan-jones-phd-thesis.pdf))

### `CRYPTO-301` — hsm_pkcs11_unwrap_policy (`SCAR-S2` · `CODE-PROVABLE:proverif_tamarin` · `STPA:OMITTED`)
- **DON'T:** NEVER permit C_UnwrapKey to assign permissive usage or extractability attributes that weaken the original key's wrap-time security policy.
- **WHEN:** When designing or auditing PKCS#11 key lifecycle policies across backup, migration, or multi-application HSM partitions.
- **WHY:** Without atomic sticky-attribute enforcement across wrap/unwrap boundaries, a wrapped key can be re-imported via C_UnwrapKey with CKA_EXTRACTABLE or CKA_DECRYPT enabled, defeating non-extractability.
- **PROOF:** Tookan formal PKCS#11 API analysis (Bortolozzo et al., ACM CCS 2010 / SSTIC) identified multi-step C_WrapKey and C_UnwrapKey attribute-escalation chains bypassing CKA_EXTRACTABLE=FALSE. ([source](https://www.sstic.org/media/SSTIC2011/SSTIC-actes/Tookan/SSTIC2011-Slides-Tookan-steel.pdf))

### `CRYPTO-308` — csprng_fork_safety (`SCAR-S2` · `CODE-PROVABLE:exploit_poc_repro` · `STPA:WRONG-REGIME`)
- **DON'T:** NEVER assume a cryptographic library's userspace DRBG enables fork-safe state reseeding by default across process splits.
- **WHEN:** Integrating or embedding OpenSSL-class userspace DRBGs in pre-fork worker architectures or multi-process daemons.
- **WHY:** If at-fork handlers are opt-in or omitted during library initialization, child processes inherit identical DRBG state and generate duplicate nonces and session keys.
- **PROOF:** CVE-2019-1549 affected OpenSSL 1.1.1 through 1.1.1c because RAND_DRBG fork protection remained disabled unless OPENSSL_INIT_ATFORK was explicitly passed until OpenSSL 1.1.1d patched it. ([source](https://www.cve.org/CVERecord?id=CVE-2019-1549))

### `CRYPTO-309` — early_boot_entropy (`SCAR-S2` · `CODE-PROVABLE:exploit_poc_repro` · `STPA:BAD-TIMING`)
- **DON'T:** NEVER generate long-term RSA or DSA host keys from non-blocking /dev/urandom during early boot on headless or embedded devices.
- **WHEN:** Provisioning SSH, TLS, or device identity keys immediately on first boot in routers, IoT hardware, or headless VMs.
- **WHY:** Early-boot /dev/urandom emits predictable bytes before hardware interrupt noise accumulates, causing distinct devices to choose overlapping primes p or q so pairwise GCD factors N.
- **PROOF:** Heninger et al. ("Mining Your Ps and Qs", USENIX Security 2012) factored thousands of public IPv4 TLS/SSH RSA moduli using fast binary GCD trees due to early-boot /dev/urandom entropy starvation. ([source](https://jacobsschool.ucsd.edu/news/release/1248))

### `CRYPTO-311` — ecdsa_nonce_reuse (`SCAR-S2` · `CODE-PROVABLE:crypto_poc_script` · `STPA:OMITTED`)
- **DON'T:** NEVER call unseeded JCA SecureRandom (SHA1PRNG) for ECDSA nonces without explicit OS /dev/urandom seeding or deterministic RFC 6979.
- **WHEN:** Signing ECDSA transactions or tokens on mobile or embedded runtimes with custom or legacy PRNG providers.
- **WHY:** PRNG state defects repeat ephemeral nonce k across two signatures sharing r, allowing direct algebraic recovery of k and extraction of the private signing key d_A mod n.
- **PROOF:** CVE-2013-7372 (Apache Harmony SHA1PRNG engineNextBytes offset bug on pre-4.4 Android) caused repeated ECDSA nonces and real-world theft from Android Bitcoin wallets. ([source](https://www.cve.org/CVERecord?id=CVE-2013-7372))

### `CRYPTO-312` — hedged_cryptography (`SCAR-S2` · `CODE-PROVABLE:crypto_poc_script` · `STPA:OMITTED`)
- **DON'T:** DO NOT derive ECDSA nonces or ephemeral randomness solely from CSPRNG state without hedging against message and secret key.
- **WHEN:** Designing signing or encryption protocols executed in snapshotted VMs, containers, or unreliable entropy environments.
- **WHY:** Unhedged schemes suffer full private-key or authentication-key compromise on a single RNG rollback, whereas mixing a secret-keyed PRF of the message degrades gracefully on repetition.
- **PROOF:** Ristenpart & Yilek ("When Good Randomness Goes Bad", NDSS 2010) proved cryptographic hedging prevents catastrophic key recovery under total VM-reset CSPRNG repetition. ([source](https://rist.tech.cornell.edu/papers/sslhedge.html))

### `CRYPTO-361` — e2ee_cloud_storage (`SCAR-S2` · `CODE-PROVABLE:proverif_tamarin` · `STPA:OMITTED`)
- **DON'T:** NEVER accept server-initiated key rotations or shared-folder re-keying updates without an owner-signed key-history proof.
- **WHEN:** Handling collaborative folder revocation, key rotation, or multi-device recovery in E2EE storage clients.
- **WHY:** Without cryptographic owner signatures binding key transitions, a malicious server can swap public keys to intercept future encrypted uploads.
- **PROOF:** ETH Zurich cloud storage audits (brokencloudstorage.info) and Nextcloud E2EE breaks (EuroS&P 2024) showed unsigned updates allow key-replacement attacks. ([source](https://search.usi.ch/en/publications/68348))

### `CRYPTO-390` — ai_watermarking (`SCAR-S2` · `CODE-PROVABLE:ml_eval_repro` · `STPA:WRONG-REGIME`)
- **DON'T:** NEVER assume secret green/red-list LLM watermark keys stay hidden when exposed to public generation APIs.
- **WHEN:** Exposing watermarked LLM text-generation endpoints where adversaries can query token distributions repeatedly.
- **WHY:** Watermark rules bias next-token log-probabilities conditioned on short n-gram context prefixes. By querying ordinary prompts and measuring empirical token-frequency shifts relative to a base model, an adversary estimates the secret green-list partition cheaply enough to both scrub watermarks and forge toxic spoofed text.
- **PROOF:** Jovanovic, Staab, and Vechev (ICML 2024, PMLR 235:22570-22593) showed 'Watermark Stealing' queries public LLM APIs for under $50 to approximate watermarking rules, achieving over 80% average success rate on both spoofing and scrubbing attacks. ([source](https://proceedings.mlr.press/v235/jovanovic24a.html))

### `CRYPTO-394` — drm_tee_key_ladder (`SCAR-S2` · `CODE-PROVABLE:exploit_poc_repro` · `STPA:BAD-TIMING`)
- **DON'T:** NEVER persist phase-1 session key derivations in a DRM Content Decryption Module before phase-2 license HMAC verification passes.
- **WHEN:** Implementing stateful DRM license loading and renewal state machines (e.g., Widevine / W3C EME CDMs).
- **WHY:** If the CDM computes and stores derived session/MAC keys in internal state during phase 1 before verifying the license's HMAC in phase 2—and fails to roll back state on rejection—an attacker can submit a license with a valid RSA-encrypted session key and invalid HMAC to poison CDM memory, then forge subsequent renewal responses.
- **PROOF:** Delaune et al. (USENIX Security 2024, pp. 6401–6418) formally modeled Widevine EME (Android CDMs 3.1.0–16.1.0 and Desktop 4.10.2557.0) in TAMARIN and discovered a key-derivation attack breaking Goal 5, enabling forged renewal responses and unlimited media playback. ([source](https://www.usenix.org/system/files/usenixsecurity24-delaune.pdf))

### `CRYPTO-395` — drm_tee_key_ladder (`SCAR-S2` · `CODE-PROVABLE:crypto_poc_script` · `STPA:WRONG-REGIME`)
- **DON'T:** NEVER expose custom-IV AES-GCM modes or unauthenticated legacy key-blob downgrades inside a hardware-backed Keystore TEE.
- **WHEN:** Designing TrustZone Keymaster / Keystore key-wrapping formats and maintaining backward compatibility across OS generations.
- **WHY:** Allowing Normal-World callers to supply a custom AES-GCM IV leaks the GHASH authentication key and plaintexts upon IV collision; retaining unauthenticated legacy key-blob parsing lets an attacker force newer devices (S10–S21) to downgrade modern blobs to legacy format, re-exposing the IV-reuse oracle.
- **PROOF:** Shakevsky, Ronen, and Wool (USENIX Security 2022, pp. 251–268) disclosed AES-GCM IV reuse (CVE-2021-25444) and key-blob downgrade (CVE-2021-25490) across ~100 million Samsung Galaxy S8–S21 devices, extracting hardware-protected keys and bypassing FIDO2 WebAuthn and Google Secure Key Import. ([source](https://www.usenix.org/conference/usenixsecurity22/presentation/shakevsky))

### `CRYPTO-396` — drm_tee_key_ladder (`SCAR-S2` · `CODE-PROVABLE:crypto_poc_script` · `STPA:WRONG-REGIME`)
- **DON'T:** NEVER build a device-authentication key-ladder using linear subsets of a shared global secret matrix like HDCP 1.x.
- **WHEN:** Designing broadcast/display link-protection schemes (e.g., HDMI/DVI DRM) where device keys are derived by summing rows of a master matrix.
- **WHY:** In HDCP 1.x, each device's 40 private keys are linear combinations (mod 2^56) of rows selected by its 40-bit Key Selection Vector (KSV). Once 40 linearly independent device key sets are compromised, Gaussian elimination yields the entire global master matrix—allowing anyone to forge arbitrary valid KSVs outside any Key Revocation List.
- **PROOF:** Johnson, Song, Wagner, and Crosby (10th USENIX Security Symposium, 2001) proved that recovering just 40 spanning device key pairs from HDCP's 40x40 matrix of 56-bit secrets allows reconstructing the global master key in seconds and minting unrevocable keys. ([source](https://www.usenix.org/conference/10th-usenix-security-symposium/cryptanalysis-high-bandwidth-digital-content-protection))

### `CRYPTO-431` — rsa_key_generation (`SCAR-S2` · `CODE-PROVABLE:crypto_poc_script` · `STPA:WRONG-REGIME`)
- **DON'T:** NEVER constrain RSA prime generation to structured arithmetic forms that reduce prime entropy in order to accelerate key generation.
- **WHEN:** When building or auditing fast RSA key generators on hardware tokens, smartcards, or embedded firmware.
- **WHY:** Structured prime constructions leave algebraic signatures detectable from the public key alone and enable efficient lattice factorization of 2048-bit moduli.
- **PROOF:** badkeys tests/test_roca.py (rsa-roca.key 2048-bit ROCA check) ([source](https://github.com/badkeys/badkeys/blob/main/tests/test_roca.py))

### `CRYPTO-306` — hsm_policy_formal_verification (`SCAR-S2` · `CODE-PROVABLE:proverif_tamarin` · `STPA:OMITTED`)
- **DON'T:** NEVER certify an HSM PKCS#11 deployment by testing individual API functions without formally model-checking multi-step attribute interactions.
- **WHEN:** When provisioning commercial HSMs or PKCS#11 tokens with mixed wrapping, decryption, and derivation roles across key hierarchies.
- **WHY:** Vendor PKCS#11 implementations combine hundreds of mechanism flags and default attributes whose individually valid API calls compose into unforeseen multi-step key-extraction sequences.
- **PROOF:** Bortolozzo et al. (ACM CCS 2010 / Safeguard) built Tookan to reverse-engineer live HSM configurations and formally model-check multi-step key-exfiltration paths missed by manual review. ([source](https://safeguard.sh/resources/blog/pkcs-11-explained-the-cryptoki-api-for-hsms-and-tokens-slots-sessions-mechanisms-and-key-attribute-pitfalls))

### `CRYPTO-497` — rsa_keygen (`SCAR-S2` · `CODE-PROVABLE:crypto_poc_script` · `STPA:WRONG-REGIME`)
- **DON'T:** NEVER assume RSA private exponents computed mod phi(n) satisfy FIPS 186-4 or ignore small lcm(p-1, q-1) bounds during key validation.
- **WHEN:** Generating or validating RSA private keys for interoperability across RFC 8017 and FIPS-PUB-186-4 implementations.
- **WHY:** RFC 8017 permits d = e^-1 mod phi(n) up to n-1, whereas FIPS-PUB-186-4 Appendix B.3.1 strictly requires 2^(nlen/2) < d < lcm(p-1, q-1), rejecting phi(n)-derived keys when gcd(p-1, q-1) > 1; moreover, moduli where p-1 and q-1 share a large common factor (shrinking lcm(p-1, q-1)) are typically easy to factor.
- **PROOF:** Private exponent analysis in doc/rsa.md contrasting RFC 8017 Section 3.2 (1 <= d <= n-1) with FIPS-PUB-186-4 Appendix B.3.1 (2^(nlen/2) < d < lcm(p-1, q-1)). ([source](https://github.com/C2SP/wycheproof/blob/main/doc/rsa.md))

## 2. Symmetric Ciphers, AEAD, Hashing, MACs & KDFs (`44` walls · `14` Diamond S3)
> **Target / Criterion:** IND-CCA2 / Key Commitment, Forgery Bound

### `CRYPTO-080` — clone_resets_rng_nonce_reuse (`DIAMOND-S3` · `CODE-PROVABLE:crypto_poc_script` · `STPA:WRONG-REGIME`)
- **DON'T:** NEVER clone cryptographic or RNG state objects in a way that resets nonce generation under the same encryption key.
- **WHEN:** When encrypting messages across cloned objects or multi-message sessions sharing a single symmetric key.
- **WHY:** Resetting RNG state upon object cloning causes identical nonce/key pairs across distinct plaintexts, enabling replay and message manipulation by an active intermediary.
- **PROOF:** CWE-323; CVE-2024-21530 (Rust package resetting RNG on clone), CVE-2024-36289 (MITM direct message manipulation) ([source](https://cwe.mitre.org/data/definitions/323.html))

### `CRYPTO-238` — gcm_short_tag_forgery (`DIAMOND-S3` · `CODE-PROVABLE:crypto_poc_script` · `STPA:WRONG-REGIME`)
- **DON'T:** NEVER deploy AES-GCM with short authentication tags (<96 bits) on multi-block messages assuming 2^-t security
- **WHEN:** Truncating AES-GCM tags to 32 or 64 bits for IoT, 5G radio links, or low-latency media streams
- **WHY:** Because squaring and constant multiplication in GF(2^128) are GF(2)-linear and GCM XORs keystream K0 onto GHASH rather than encrypting GHASH with the block cipher (unlike CWC), an attacker can solve linear equations over ciphertext blocks at power-of-two offsets to force leading tag bits to zero, halving effective tag strength on megabyte payloads.
- **PROOF:** Niels Ferguson (2005-05-20), Sec. 3-4 & 10: On a 2^17-block (~2 MB) message with a 32-bit tag, flipping 17 power-of-two blocks D1..D17 zeroes 16 leading tag bits over GF(2), reducing forgery probability from 2^-32 to 2^-16 (n - k effective bits for 2^k blocks). ([source](https://csrc.nist.gov/csrc/media/projects/block-cipher-techniques/documents/bcm/comments/cwc-gcm/ferguson2.pdf))

### `CRYPTO-239` — gcm_short_tag_forgery (`DIAMOND-S3` · `CODE-PROVABLE:crypto_poc_script` · `STPA:WRONG-REGIME`)
- **DON'T:** NEVER assume an occasional forged short-tag GCM packet is benign even in ephemeral media streams
- **WHEN:** Evaluating tag truncation in real-time voice, video, or telemetry protocols using AES-GCM
- **WHY:** Unlike ideal MACs where forged packets stay independent, a single accepted GCM forgery reveals n - (k-1) linear constraints on the static GHASH key H, shrinking the unknown bit-vector subspace so the attacker can force more tag bits to zero on the next query and completely extract H for 100% arbitrary forgery.
- **PROOF:** Niels Ferguson (2005-05-20), Sec. 5-5.1: Each successful forgery leaks linear equations on H in GF(2), accelerating subsequent attempts; on an 8-bit tag 48-byte voice stream at 5 forgeries/sec, <1,000 attempts (~3 minutes) recover all 128 bits of H. ([source](https://csrc.nist.gov/csrc/media/projects/block-cipher-techniques/documents/bcm/comments/cwc-gcm/ferguson2.pdf))

### `CRYPTO-245` — key_committing_aead (`DIAMOND-S3` · `CODE-PROVABLE:crypto_poc_script` · `STPA:WRONG-REGIME`)
- **DON'T:** NEVER assume AES-GCM, ChaCha20-Poly1305, or AES-GCM-SIV ciphertexts uniquely commit to a single key or plaintext
- **WHEN:** Using AEAD in multi-recipient encryption, abuse-reporting/message franking, envelope encryption (e.g., AWS SDK), or sender-chosen key protocols
- **WHY:** Standard AEADs use algebraic polynomial MACs (GHASH, Poly1305, POLYVAL) and XOR stream encryption rather than collision-resistant commitments; an adversary holding two or more keys can solve a linear system for sacrificial ciphertext blocks so the same tag verifies under every key while decrypting to completely different valid files.
- **PROOF:** Paul Grubbs (Black Hat USA 2020, 'Hunting Invisible Salamanders', summarizing Dodis/Grubbs/Ristenpart/Woodage CRYPTO '18 ePrint 2019/016): Using Vandermonde linear interpolation over GF(2^128) in O(k^2) time for m >= k blocks, an attacker crafts one AES-GCM ciphertext that decrypts as valid JPEG under K1 and innocuous BMP under K2, bypassing Facebook Messenger message franking. ([source](https://i.blackhat.com/USA-20/Thursday/us-20-Grubbs-Hunting-Invisible-Salamanders-Cryptographic-Insecurity-With-Attacker-Controlled-Keys.pdf))

### `CRYPTO-246` — key_committing_aead (`DIAMOND-S3` · `CODE-PROVABLE:crypto_poc_script` · `STPA:WRONG-REGIME`)
- **DON'T:** NEVER decrypt untrusted ciphertexts with password-derived or low-entropy keys using non-committing AEADs like AES-GCM or ChaCha20-Poly1305
- **WHEN:** Building password-authenticated key exchange (PAKE/OPAQUE), encrypted backups, or proxy authentication (Shadowsocks) where an adversary can probe decryption success/failure
- **WHY:** Because polynomial-MAC AEADs allow multi-key collisions, an attacker sends one ciphertext crafted to authenticate under thousands of candidate keys simultaneously, turning a binary accept/reject decryption oracle into a set-membership binary search that compresses online brute-force from linear to logarithmic queries.
- **PROOF:** Sanketh Menda (RWC 2023 slides) & Paul Grubbs (BH USA 2020), citing Len, Grubbs, Ristenpart ('Partitioning Oracle Attacks', ePrint 2020/1491): A single AES-GCM ciphertext collides across up to k=4,096 keys, yielding ~6x faster password recovery on Shadowsocks UDP and breaking early non-compliant OPAQUE implementations (worst-case 2^20 passwords in 20 queries). ([source](https://snkth.com/talks/rwc2023/slides.pdf))

### `CRYPTO-247` — context_committing_aead (`DIAMOND-S3` · `CODE-PROVABLE:crypto_poc_script` · `STPA:WRONG-REGIME`)
- **DON'T:** NEVER rely on zero-padding plaintext redundancy (0^2λ || M) or appending H(K) alone to stop multi-context AEAD equivocation
- **WHEN:** Retrofitting existing AEADs for commitment in protocols where nonce N or associated data A can vary across recipients or verifiers
- **WHY:** Key-only commitment fails to bind the nonce N and associated data A to the ciphertext; an adversary reusing the same key K with distinct (N1, A1) and (N2, A2) can still induce divergent plaintexts or context-discovery attacks unless full context commitment over (K, N, A, M) such as CTX H(K, N, A, T) || C or OCH is enforced.
- **PROOF:** Sanketh Menda (RWC 2023 slides 12, 15-19), citing Bellare & Hoang (ePrint 2022/268) and Menda/Len/Grubbs/Ristenpart (2023): Even when K1 = K2 and key commitment holds, varying (N1, A1) != (N2, A2) breaks AES-GCM, ChaCha20-Poly1305, AES-GCM-SIV, AES-OCB3, AES-SIV, zero-padding, and H(K)||C. ([source](https://snkth.com/talks/rwc2023/slides.pdf))

### `CRYPTO-248` — tweakable_block_cipher_modes (`DIAMOND-S3` · `CODE-PROVABLE:crypto_poc_script` · `STPA:WRONG-REGIME`)
- **DON'T:** NEVER deploy OCB2 (ISO/IEC 19772) in any legacy or compatibility cryptographic profile despite its published security proof
- **WHEN:** Selecting or auditing ISO/IEC 19772 blockcipher AEAD modes or custom XEX* tweakable blockcipher compositions
- **WHY:** OCB2 invokes its internal XEX* tweakable blockcipher outside the input-domain preconditions assumed by its provable-security reduction during final-block checksum processing, creating algebraic collisions between encryption and authentication tweaks that break both authenticity and confidentiality against active attackers.
- **PROOF:** Inoue, Iwata, Minematsu, & Poettering, 'Cryptanalysis of OCB2: Attacks on Authenticity and Confidentiality' (IACR ePrint 2019/311, CRYPTO 2019; building on 2018/1040): OCB2's checksum/tag step violates XEX* tweakable blockcipher domain restrictions, yielding single-query forgeries, universal forgeries, and full active plaintext recovery, forcing ISO removal (OCB1/OCB3 unaffected). ([source](https://eprint.iacr.org/2019/311))

### `CRYPTO-264` — merkle_trees (`DIAMOND-S3` · `CODE-PROVABLE:crypto_poc_script` · `STPA:OMITTED`)
- **DON'T:** DO NOT balance odd-sized Merkle tree layers by duplicating the trailing node hash without rejecting duplicate adjacent leaves.
- **WHEN:** Constructing or verifying Merkle roots over variable-count lists (such as blockchain transactions) that handle odd layer counts.
- **WHY:** Odd-node duplication makes [A, B, C] and [A, B, C, C] yield the exact same Merkle root; an attacker mutates a valid batch into an invalid one with the same root hash, poisoning validity caches keyed by root or block hash.
- **PROOF:** CVE-2012-2459 in bitcoind (<0.6.1/0.6.2), found by Forrest Voight, allowed appending duplicate trailing transactions to preserve the hash(x || x) Merkle root while invalidating the block, poisoning peers' invalidity caches into consensus DoS. ([source](https://bitcoinops.org/en/topics/cve/))

### `CRYPTO-266` — hash_constructions (`DIAMOND-S3` · `CODE-PROVABLE:crypto_poc_script` · `STPA:WRONG-REGIME`)
- **DON'T:** DO NOT assume concatenating two independent n-bit Merkle-Damgard hashes H1(m) || H2(m) yields n-bit collision resistance.
- **WHEN:** Combining two n-bit iterated hash functions by concatenation to hedge against single-primitive collision breaks or raise collision strength.
- **WHY:** Joux multicollisions generate 2^{n/2} distinct inputs colliding in H1 in only (n/2) * 2^{n/2} work; a birthday search over those 2^{n/2} colliding inputs then finds a simultaneous collision in H2 in O(n * 2^{n/2}) total work instead of 2^n.
- **PROOF:** Antoine Joux (2004, NIST hash literature) proved finding a 2^t-multicollision in an n-bit iterated Merkle-Damgard hash takes t * 2^{n/2} evaluations, dropping concatenated H1 || H2 collision security from 2^n down to O(n * 2^{n/2}). ([source](https://csrc.nist.gov/pubs/journal/2015/06/new-secondpreimage-attacks-on-hash-functions/final))

### `CRYPTO-267` — hash_constructions (`DIAMOND-S3` · `CODE-PROVABLE:crypto_poc_script` · `STPA:WRONG-REGIME`)
- **DON'T:** NEVER assume an n-bit Merkle-Damgard hash retains 2^n second-preimage resistance over long messages of 2^k blocks.
- **WHEN:** Relying on second-preimage resistance of SHA-256/SHA-512 over massive multi-gigabyte blobs or long unframed Merkle-Damgard inputs.
- **WHY:** Expandable messages let an attacker match any chosen prefix length while landing on a fixed chaining state, then bridge into one of the target message's 2^k intermediate states to satisfy the final length-strengthened block at sub-2^n cost.
- **PROOF:** Kelsey and Schneier (2005) proved that building a Joux-based expandable message (cost t * 2^{n/2}) plus a bridge block into a 2^k-block target cuts Merkle-Damgard second-preimage complexity to 2^{n-k} + t * 2^{n/2}. ([source](https://www.aumasson.jp/blake/book/blake-book-chap2.pdf))

### `CRYPTO-314` — aead_key_commitment (`DIAMOND-S3` · `CODE-PROVABLE:crypto_poc_script` · `STPA:WRONG-REGIME`)
- **DON'T:** NEVER assume valid AES-GCM or ChaCha20-Poly1305 tag verification binds a ciphertext to a single unique encryption key.
- **WHEN:** Building multi-recipient encryption, message franking, key-rotation decryption trials, or partitioning-sensitive protocols.
- **WHY:** Standard AEADs lack key commitment; an adversary knowing two keys K1 and K2 can craft one ciphertext that authenticates validly under both keys for different plaintexts.
- **PROOF:** Dodis, Grubbs, Ristenpart & Woodage ("Invisible Salamanders") constructed multi-key colliding AEAD ciphertexts enabling message-franking bypasses and partitioning oracles. ([source](https://keymaterial.net/2020/09/07/invisible-salamanders-in-aes-gcm-siv/))

### `CRYPTO-324` — iavl_merkle_proof_verification (`DIAMOND-S3` · `CODE-PROVABLE:crypto_poc_script` · `STPA:OMITTED`)
- **DON'T:** NEVER verify IAVL or ICS-23 Merkle proofs without enforcing strict prefix/suffix byte-length bounds and child-slot structural invariants on every InnerOp.
- **WHEN:** When verifying cross-chain state inclusion or range proofs over Cosmos IAVL trees inside EVM contracts or IBC light clients.
- **WHY:** Unconstrained InnerOp prefix/suffix slicing lets an adversary append arbitrary forged leaves beneath a valid historical root while matching the commitment hash.
- **PROOF:** BNB Bridge October 2022 ($566M-$600M / 2M BNB minted) and Cosmos ICS-23 Dragonberry advisory (Cosmos SDK v0.45.9 patch). ([source](https://immunefi.com/blog/bug-fix-reviews/hack-analysis-binance-bridge-october-2022/))

### `CRYPTO-357` — searchable_symmetric_encryption (`DIAMOND-S3` · `CODE-PROVABLE:crypto_poc_script` · `STPA:WRONG-REGIME`)
- **DON'T:** DO NOT rely on Oblivious RAM (ORAM) alone to secure range queries if response counts or byte volumes remain visible.
- **WHEN:** Deploying access-pattern-hiding encrypted databases or ORAM range indexes without constant-size response padding.
- **WHY:** Exact result cardinalities across overlapping range queries encode multiset intersections that mathematically reconstruct database contents even with hidden access patterns.
- **PROOF:** Grubbs, Minaud, and Paterson ("Pump up the volume", CCS 2018 / IEEE S&P 2019) proved pure volume leakage across range queries enables full database reconstruction. ([source](https://www.usenix.org/system/files/usenixsecurity24-hoover.pdf))

### `CRYPTO-438` — hash_functions_and_type_identity (`DIAMOND-S3` · `CODE-PROVABLE:crypto_poc_script` · `STPA:WRONG-REGIME`)
- **DON'T:** NEVER use a keyed PRF such as SipHash (especially reduced-round SipHash-1-3) with a hardcoded all-zero key where collision resistance is required for type or security soundness.
- **WHEN:** Choosing a hash construction for `TypeId` or content-addressed identifiers whose soundness assumes distinct inputs never collide.
- **WHY:** SipHash is a pseudo-random function designed around a secret key and explicitly provides no collision resistance when the key is public or all-zero, making practical collision generation feasible and breaking `Any::downcast` type safety.
- **PROOF:** rust-lang/rust/issues/129014 (`TypeId` computed via 128-bit SipHash-1-3 with an all-zero key fails the bar of a full cryptographic hash and is weaker than MD5 for collision attacks against `Any::downcast`) ([source](https://github.com/rust-lang/rust/issues/129014))

### `CRYPTO-097` — client_hash_equivalent_auth (`SCAR-S2` · `CODE-PROVABLE:exploit_poc_repro` · `STPA:WRONG-REGIME`)
- **DON'T:** DO NOT authenticate users by comparing a client-submitted password hash directly against the stored database hash.
- **WHEN:** Designing client-server login protocols where clients pre-hash passwords before transmission.
- **WHY:** If the transmitted hash matches the stored verifier directly, the hash itself becomes a plaintext-equivalent bearer credential; leaking the hash table via SQLi allows immediate replay without cracking.
- **PROOF:** CWE-836; CVE-2009-1283 / CVE-2009-1282 (client-submitted hashes replayed after SQLi dump), CVE-2005-3435 (hash replay in pwd parameter) ([source](https://cwe.mitre.org/data/definitions/836.html))

### `CRYPTO-236` — gcm_iv_derivation (`SCAR-S2` · `CODE-PROVABLE:crypto_poc_script` · `STPA:OMITTED`)
- **DON'T:** NEVER use GHASH without IV-length padding or allow unpadded variable-length IVs in GCM
- **WHEN:** Implementing or configuring GCM with IV lengths other than 96 bits or custom GHASH IV-compression variants
- **WHY:** Without encoding bit-lengths into the IV hash, distinct IVs right-padded with zeros map to the identical internal counter J0, triggering Joux's Forbidden Attack without external IV reuse; an all-zero IV forces J0 = 0^128 so Enc_K(J0) directly equals H = Enc_K(0^128), letting a low-degree polynomial solve for H in one query.
- **PROOF:** Antoine Joux (2006), Sec. 4: In NIST's draft GCM using GHASHcore_H({}, IV_padded), any non-block-aligned IV and IV||0 collide on J0, and an all-zero IV 0^(w-32) sets J0 = 0^128 so the tag mask Enc_K(J0) literally equals the secret GHASH key H. ([source](https://csrc.nist.gov/csrc/media/projects/block-cipher-techniques/documents/bcm/comments/800-38-series-drafts/gcm/joux_comments.pdf))

### `CRYPTO-237` — gcm_iv_derivation (`SCAR-S2` · `CODE-PROVABLE:crypto_poc_script` · `STPA:WRONG-REGIME`)
- **DON'T:** NEVER rely on non-96-bit IVs in AES-GCM for high-volume keys above the 2^64-block birthday bound
- **WHEN:** Choosing IV lengths other than 96 bits for AES-GCM under a shared long-lived key
- **WHY:** Non-96-bit IVs are compressed through GHASH into a 128-bit initial counter J0 instead of deterministic IV||0^31||1; if any CTR keystream block Enc_K(i) from a known-plaintext message collides with the tag-mask block Enc_K(J0) of another message, the attacker unmasks GHASH and solves a polynomial equation for H, losing all authentication.
- **PROOF:** Niels Ferguson, 'Authentication weaknesses in GCM' (2005-05-20), Sec. 2.4: Non-96-bit IVs derive J0 via GHASH, introducing a ~2^64-block birthday collision risk between CTR keystream Enc_K(i) and tag mask Enc_K(J0), where a single collision exposes H. ([source](https://csrc.nist.gov/csrc/media/projects/block-cipher-techniques/documents/bcm/comments/cwc-gcm/ferguson2.pdf))

### `CRYPTO-240` — gcm_short_tag_forgery (`SCAR-S2` · `CODE-PROVABLE:crypto_poc_script` · `STPA:WRONG-REGIME`)
- **DON'T:** NEVER permit multiple or caller-selectable GCM authentication tag lengths under the same encryption key
- **WHEN:** Designing an AEAD decryption API or protocol header that passes tag length or accepts truncated tags dynamically
- **WHY:** Because GHASH uses the same key-derived subkey H regardless of tag truncation length, allowing an attacker to submit ciphertexts verified against a shorter tag length t lets them exploit linear bit-forcing to leak equations on H and then forge full 128-bit tags under that same key.
- **PROOF:** Niels Ferguson (2005-05-20), Sec. 2.5 and NIST SP 800-38D Sec. 5.2.1.2: 'A single, fixed value for t from among the supported choices shall be associated with each key.' ([source](https://nvlpubs.nist.gov/nistpubs/legacy/sp/nistspecialpublication800-38d.pdf))

### `CRYPTO-241` — gcm_short_tag_forgery (`SCAR-S2` · `CODE-PROVABLE:crypto_poc_script` · `STPA:WRONG-REGIME`)
- **DON'T:** NEVER rely on NIST SP 800-38D Appendix C 'silent drop' assumptions to justify short AES-GCM tags in live protocols
- **WHEN:** Using 32-bit or 64-bit authentication tags in constrained radio, IoT, or media protocols
- **WHY:** Appendix C assumes receivers never expose ACK/NACK, timing, or error-counter feedback on failed packets and caps 32-bit-tag 1 KiB packets at just 2,048 decrypts per key; real link/transport layers leak drop status, requiring per-nonce subkeys (H, Q), POLYVAL, and non-zero injective padding as in GCM-SST.
- **PROOF:** Campagna, Maximov, Mattsson, IETF draft-mattsson-cfrg-aes-gcm-sst-08 (2024), Sec. 1 & NIST SP 800-38D Appendix C Table 1 (32-bit tags capped at 2^11 decrypts for 2^10-byte packets): Mattsson et al. showed attackers almost always observe forgery feedback via retransmissions/ARQ/logs, prompting NIST plans to remove tags <96 bits. ([source](https://datatracker.ietf.org/doc/html/draft-mattsson-cfrg-aes-gcm-sst-08))

### `CRYPTO-242` — gcm_block_limits (`SCAR-S2` · `CODE-PROVABLE:crypto_poc_script` · `STPA:OVERDONE`)
- **DON'T:** NEVER encrypt more than 2^32 - 2 blocks (2^39 - 256 bits) in a single AES-GCM invocation
- **WHEN:** Streaming large files, VM disk images, or database backups through a single AES-GCM ciphertext stream
- **WHY:** Because inc_32 wraps only the low 32 bits of the counter block modulo 2^32, exceeding 2^32 - 2 plaintext blocks wraps the counter back onto J0 (which masks the GHASH authentication tag!) and earlier keystream blocks, immediately leaking plaintext XOR and unmasking GHASH to allow H recovery.
- **PROOF:** NIST SP 800-38D Sec. 5.2.1.1 & Böck et al. (USENIX WOOT '16) Sec. 2.1: len(P) <= 2^39 - 256 bits (64 GiB - 32 bytes) because inc_32 increments the counter modulo 2^32 starting from J0 = IV||0^31||1. ([source](https://nvlpubs.nist.gov/nistpubs/legacy/sp/nistspecialpublication800-38d.pdf))

### `CRYPTO-243` — gcm_block_limits (`SCAR-S2` · `CODE-PROVABLE:crypto_poc_script` · `STPA:WRONG-REGIME`)
- **DON'T:** NEVER track the 2^32 random 96-bit AES-GCM IV invocation limit per-process instead of globally across all writers sharing a key
- **WHEN:** Distributing a shared AES-GCM data-encryption key across horizontally scaled stateless microservices or IoT fleets using random IVs
- **WHY:** The 2^-32 birthday collision threshold applies to the combined ciphertext volume under a key across every node, replica, and restart; scaling to thousands of stateless producers without deterministic 32-bit fixed-field partitioning or key rotation triggers catastrophic Joux nonce reuse far below 2^32 messages per node.
- **PROOF:** NIST SP 800-38D Sec. 8 & 8.2.2: Total invocations across ALL instances sharing a key must not exceed 2^32 for RBG-based 96-bit IVs (collision prob <= 2^-32); e.g., 2^10 devices sharing a key must each stay under ~2^21-2^22 invocations. ([source](https://nvlpubs.nist.gov/nistpubs/legacy/sp/nistspecialpublication800-38d.pdf))

### `CRYPTO-244` — aead_nonce_reuse (`SCAR-S2` · `CODE-PROVABLE:crypto_poc_script` · `STPA:WRONG-REGIME`)
- **DON'T:** NEVER generate TLS 1.2 AES-GCM 64-bit explicit nonces randomly on long-lived or high-throughput connections
- **WHEN:** Implementing TLS 1.2 or custom framing that splits a 96-bit GCM IV into a 32-bit static salt and a 64-bit explicit nonce
- **WHY:** With only 64 varying bits per session, random nonce generation hits the birthday bound around 2^32 records (~4 billion messages, reachable over Keep-Alive or VPN tunnels), causing a nonce collision that leaks H via Joux's attack; explicit nonces must be monotonic counters or maximal-period LFSRs.
- **PROOF:** Böck et al., 'Nonce-Disrespecting Adversaries: Practical Forgery Attacks on GCM in TLS' (USENIX WOOT '16), Sec. 3.4, Table 1, Sec. 5.2: 64-bit random nonces hit 39.35% collision probability at 2^32 records and 86.47% at 2^33 records; >70,000 scanned HTTPS servers (incl. ~19,120 Sangfor, ~7,700 Lotus Domino, ~9,633 IIS/offloaders, A10 AX1030) were affected. ([source](https://files.usenix.org/s3fs-public/cdn/woot16-paper-bock.pdf))

### `CRYPTO-249` — misuse_resistant_aead (`SCAR-S2` · `CODE-PROVABLE:crypto_poc_script` · `STPA:OMITTED`)
- **DON'T:** NEVER build a nonce-misuse-resistant mode by merely swapping GHASH for POLYVAL without encrypting the hash and deriving per-nonce keys
- **WHEN:** Designing or modifying SIV/misuse-resistant AEAD constructions around hardware GHASH/POLYVAL instructions
- **WHY:** If the polynomial hash output is merely XOR-masked with a nonce-derived keystream block instead of passed through the block cipher (PRF) and isolated via per-nonce key derivation, repeated nonces still cancel the mask algebraically, collapsing to Joux-style authentication key recovery and keystream reuse.
- **PROOF:** Shay Gueron, Yehuda Lindell, & Adam Langley, IETF 97 CFRG 'AES-GCM-SIV' slides: AES-GCM masks GHASH by XORing Enc(K, N), which cancels on reuse; AES-GCM-SIV resists reuse by cascading record-auth-key = AES(K, N) and record-enc-key = AES(K, record-auth-key) and encrypting POLYVAL's output to seed CTR. ([source](https://datatracker.ietf.org/meeting/97/materials/slides-97-cfrg-aes-gcm-siv-status-update-00))

### `CRYPTO-263` — merkle_trees (`SCAR-S2` · `CODE-PROVABLE:crypto_poc_script` · `STPA:OMITTED`)
- **DON'T:** NEVER hash Merkle tree leaf payloads and internal child-pair nodes with an identical unprefixed hash function.
- **WHEN:** Designing or auditing any Merkle tree whose leaves can match the byte length of two concatenated child digests (e.g., 64 bytes for 256-bit hashes).
- **WHY:** An internal node preimage (Left || Right) equals two digest widths; if a leaf can share that byte size without domain separation, an internal node's preimage can be presented as a valid leaf to forge inclusion proofs.
- **PROOF:** Bitcoin's unprefixed SHA256d Merkle tree allows 64-byte transactions to collide structurally with two concatenated 32-byte child hashes, causing CVE-2017-12842 SPV leaf-node forgery and motivating RFC 6962 0x00/0x01 prefixing and BIP 54 64-byte tx bans. ([source](https://bitcoinops.org/en/topics/merkle-tree-vulnerabilities/))

### `CRYPTO-268` — domain_separation (`SCAR-S2` · `CODE-PROVABLE:crypto_poc_script` · `STPA:OMITTED`)
- **DON'T:** DO NOT instantiate NIST SP 800-185 cSHAKE with empty N and S strings when domain separation from FIPS 202 SHAKE is required.
- **WHEN:** Calling cSHAKE128 or cSHAKE256 in libraries where function-name N or customization S defaults to an empty string.
- **WHY:** When both N and S are empty, cSHAKE omits its bytepad domain-separation block and executes exact FIPS 202 SHAKE padding, creating silent cross-protocol collisions between customized and uncustomized SHAKE invocations.
- **PROOF:** NIST SP 800-185 explicitly defines cSHAKE(X, L, "", "") as identical to SHAKE(X, L), skipping bytepad framing whenever both N and S are empty. ([source](https://nvlpubs.nist.gov/nistpubs/specialpublications/nist.sp.800-185.pdf))

### `CRYPTO-269` — sponge_xof_constructions (`SCAR-S2` · `CODE-PROVABLE:crypto_poc_script` · `STPA:WRONG-REGIME`)
- **DON'T:** NEVER treat a sponge XOF's requested output length L as providing L/2-bit collision security or domain separation between differing lengths L1 and L2.
- **WHEN:** Using SHAKE128/SHAKE256 or custom sponges with variable output lengths L1 != L2 or expecting >c/2 collision resistance by extending L.
- **WHY:** An inner-part collision in the c-bit capacity creates identical outputs of any squeezed length at 2^{c/2} cost, and squeezing L1 < L2 bytes returns a strict prefix of the L2 output, breaking independence across output lengths unless L is encoded into the input.
- **PROOF:** Keccak/SHAKE sponge security is bounded by half the inner capacity (c/2, e.g., 128-bit collision resistance for SHAKE128 at c=256 regardless of L), and SHAKE(m, L1) is an exact prefix of SHAKE(m, L2). ([source](https://keccak.team/2016/sp_800_185.html))

### `CRYPTO-270` — hash_to_curve (`SCAR-S2` · `CODE-PROVABLE:crypto_poc_script` · `STPA:OMITTED`)
- **DON'T:** NEVER invoke hash-to-curve without a unique, non-empty DST (>=16 bytes recommended) or truncate a >255-octet DST instead of hashing it with H2C-OVERSIZE-DST-.
- **WHEN:** Configuring or implementing RFC 9380 hash-to-curve / hash-to-field suites (BLS signatures, OPAQUE, VOPRFs, or custom protocols).
- **WHY:** Reusing or omitting DSTs enables cross-protocol point replay between distinct curve schemes, while truncating a >255-byte DST instead of applying H2C-OVERSIZE-DST- breaks its 1-byte length prefix and creates DST collisions.
- **PROOF:** RFC 9380 Sections 3.1 and 5.3.3 require unique non-zero DSTs (recommending >=16 bytes with app/version/suite ID) and mandate hashing DSTs exceeding 255 octets with the "H2C-OVERSIZE-DST-" prefix to avoid truncation collisions. ([source](https://www.rfc-editor.org/rfc/rfc9380.html))

### `CRYPTO-271` — hash_to_curve (`SCAR-S2` · `CODE-PROVABLE:crypto_poc_script` · `STPA:OMITTED`)
- **DON'T:** NEVER map a hash digest into a prime field F_p via raw H(msg) mod p without >=128 bits of extra uniform expansion slack.
- **WHEN:** Deriving finite field elements, curve scalars, or nonces from hash outputs over a prime p near a power of two.
- **WHY:** Reducing a 256-bit digest modulo a ~255-bit prime p makes residues below 2^256 mod p occur twice as often as larger residues, breaking random-oracle uniformity and leaking bias into signatures or algebraic proofs.
- **PROOF:** RFC 9380 hash_to_field enforces expand_message to generate ceil((ceil(log2(p)) + k) / 8) bytes with security parameter k >= 128 specifically to bound modular reduction bias below 2^{-k}. ([source](https://datatracker.ietf.org/doc/rfc9380/))

### `CRYPTO-272` — key_derivation_functions (`SCAR-S2` · `CODE-PROVABLE:crypto_poc_script` · `STPA:OMITTED`)
- **DON'T:** NEVER skip HKDF-Extract and feed a raw Diffie-Hellman or ECDH shared secret directly into HKDF-Expand or use it as a raw HMAC/PRF key.
- **WHEN:** Designing key schedules after DH, ECDH, or KEM shared-secret exchange using HKDF.
- **WHY:** A DH value g^{xy} or ECDH x-coordinate lies in a proper subgroup or quadratic-residue subset (~50% of [0, p)), violating the uniform-PRK security assumption of HKDF-Expand and leaking statistical bias into subkeys.
- **PROOF:** RFC 5869 Section 2.2 mandates running HKDF-Extract on Diffie-Hellman shared secrets before HKDF-Expand because DH/ECDH outputs are algebraically structured and non-uniformly distributed over bitstrings. ([source](https://www.rfc-editor.org/info/rfc5869/))

### `CRYPTO-313` — aead_nonce_misuse (`SCAR-S2` · `CODE-PROVABLE:crypto_poc_script` · `STPA:WRONG-REGIME`)
- **DON'T:** DO NOT select standard AES-GCM or ChaCha20-Poly1305 where monotonic nonce state can roll back across distributed nodes or snapshots.
- **WHEN:** Encrypting stateless tokens, cloud storage, or replicated services without atomic cross-restart nonce persistence.
- **WHY:** Standard AEADs fail completely on one duplicate nonce, whereas misuse-resistant AES-GCM-SIV (RFC 8452) derives per-message keys from nonce and plaintext so repeats only leak equality.
- **PROOF:** IETF CFRG RFC 8452 standardizes AES-GCM-SIV with POLYVAL SIV key derivation to bound nonce-reuse damage in stateless or distributed systems. ([source](https://www.rfc-editor.org/rfc/rfc8452.html))

### `CRYPTO-354` — order_preserving_encryption (`SCAR-S2` · `CODE-PROVABLE:crypto_poc_script` · `STPA:WRONG-REGIME`)
- **DON'T:** DO NOT rely on Order-Preserving Encryption (OPE) to protect dense numerical columns such as age or clinical measurements.
- **WHEN:** Supporting server-side SQL range predicates or ORDER BY sorting directly over encrypted numerical columns.
- **WHY:** Dense domains expose exact rank order; sorting and cumulative attacks align ciphertext ranks directly to empirical CDFs to recover plaintexts.
- **PROOF:** Naveed, Kamara, and Wright (IACR ePrint 2015/668) showed sorting and cumulative attacks reconstruct dense OPE-encrypted columns. ([source](http://eprint.iacr.org/2015/668))

### `CRYPTO-355` — order_revealing_encryption (`SCAR-S2` · `CODE-PROVABLE:crypto_poc_script` · `STPA:WRONG-REGIME`)
- **DON'T:** NEVER deploy Order-Revealing Encryption (ORE) on names, birthdates, or identifiers assuming partial-order leakage is safe.
- **WHEN:** Replacing legacy OPE with newer ORE constructions for indexed string or date range queries in outsourced databases.
- **WHY:** Order and differing-bit leakage reduce plaintext recovery to minimum-cost non-crossing bipartite matching against auxiliary frequency distributions.
- **PROOF:** Grubbs, Sekniqi, Bindschaedler, Naveed, and Ristenpart (IEEE S&P 2017) recovered 99% of first names, 97% of last names, and 90% of birthdates via bipartite matching. ([source](https://eprint.iacr.org/2016/895))

### `CRYPTO-356` — searchable_symmetric_encryption (`SCAR-S2` · `CODE-PROVABLE:crypto_poc_script` · `STPA:WRONG-REGIME`)
- **DON'T:** NEVER assume Searchable Symmetric Encryption (SSE) hides queried keywords merely because search trapdoors are pseudorandom.
- **WHEN:** Allowing an untrusted server to observe per-query document identifiers (access pattern) and query repetition.
- **WHY:** Co-occurrence structures and result-set sizes from access patterns align with known corpus frequencies to reveal underlying query terms.
- **PROOF:** Cash, Grubbs, Perry, and Ristenpart (ACM CCS 2015) demonstrated leakage-abuse attacks recovering queried keywords from index-based SSE using auxiliary distributions. ([source](https://simonoya.com/files/oya-2021-08-usenix.pdf))

### `CRYPTO-359` — e2ee_cloud_storage (`SCAR-S2` · `CODE-PROVABLE:crypto_poc_script` · `STPA:WRONG-REGIME`)
- **DON'T:** NEVER compress plaintext files or sync payloads prior to AEAD encryption when any content can be attacker-influenced.
- **WHEN:** Applying DEFLATE or LZ compression to reduce bandwidth before encrypting shared files or synced storage blocks.
- **WHY:** Shared-prefix compression alters ciphertext byte lengths based on secret-to-injected-byte matches, creating CRIME/BREACH plaintext-recovery oracles.
- **PROOF:** ETH Zurich's "End-to-End Encrypted Cloud Storage in the Wild: A Broken Ecosystem" identified CRIME/BREACH-style compression oracles in E2EE storage. ([source](https://brokencloudstorage.info/))

### `CRYPTO-360` — password_manager_zero_knowledge (`SCAR-S2` · `CODE-PROVABLE:crypto_poc_script` · `STPA:OMITTED`)
- **DON'T:** DO NOT permit server-pushed account settings to silently downgrade client KDF parameters or legacy vault crypto modes.
- **WHEN:** Supporting backward-compatible vault formats or server-configurable KDF iterations during client login and sync.
- **WHY:** Malicious servers can force clients onto weak legacy KDF settings or unauthenticated paths, enabling accelerated offline brute-force attacks.
- **PROOF:** Scarlata et al. (IACR ePrint 2026/058, USENIX Security 2026) uncovered dozens of practical attacks across Bitwarden, Dashlane, and LastPass via legacy conduits. ([source](https://ethz.ch/en/news-and-events/eth-news/news/2026/02/password-managers-less-secure-than-promised.html))

### `CRYPTO-362` — e2ee_cloud_storage (`SCAR-S2` · `CODE-PROVABLE:crypto_poc_script` · `STPA:OMITTED`)
- **DON'T:** NEVER encrypt E2EE files, chunks, or vault entries without binding object ID and path into AEAD Associated Authenticated Data.
- **WHEN:** Storing independently encrypted objects, chunks, or credential records inside untrusted cloud storage backends.
- **WHY:** Without context-bound AAD, a malicious server can transplant valid ciphertexts across paths, offsets, or accounts to cause silent misuse or leaks.
- **PROOF:** Albrecht et al. (EuroS&P 2024) and Scarlata et al. (USENIX Security 2026) identified ciphertext-transplantation flaws from missing AAD context binding. ([source](https://mirohaller.com/files/2024_10_formalizing-e2ee-cloud-storage-Amazon.pdf))

### `CRYPTO-388` — c2pa_provenance (`SCAR-S2` · `CODE-PROVABLE:ml_eval_repro` · `STPA:WRONG-REGIME`)
- **DON'T:** NEVER rely on uncertified perceptual hashes like PhotoDNA, PDQ, or NeuralHash as tamper-resistant C2PA soft bindings.
- **WHEN:** Recovering stripped C2PA container manifests (e.g., after JUMBF removal or re-encoding) via perceptual-hash cloud lookup.
- **WHY:** Container-level C2PA metadata (JUMBF/UUID boxes) can be trivially stripped without touching pixels; falling back to uncertified perceptual hashes exposes a continuous optimization surface where imperceptible pixel perturbations either evade lookup or collide with an authentic asset's manifest to hijack provenance.
- **PROOF:** Yang et al. (USENIX Security 2025, CertPHash) showed standard PHash systems (PhotoDNA, PDQ, NeuralHash) lack provable lower/upper distance bounds against adversarial evasion and collision attacks, unlike C2PA's hard cryptographic hashes (C2PA Spec 2.0). ([source](https://www.usenix.org/system/files/usenixsecurity25-yang-yuchen.pdf))

### `CRYPTO-437` — aead_truncation_auth_bypass (`SCAR-S2` · `CODE-PROVABLE:crypto_poc_script` · `STPA:WRONG-REGIME`)
- **DON'T:** NEVER gate streaming AEAD or HMAC authentication-tag verification solely on having consumed the container's declared compressed byte count.
- **WHEN:** Implementing streaming decryption for authenticated-encryption archive formats (such as WinZip AES-CTR + HMAC) where encrypted payload length is declared in headers.
- **WHY:** Truncating the archive before the declared size (or supplying an empty entry) causes the reader to return EOF without checking the 10-byte HMAC tag, letting attackers flip bits in malleable AES-CTR ciphertext (especially AE-2 without CRC-32) with zero error reported.
- **PROOF:** RUSTSEC-2026-0545 (CVE-2026-115906 / GHSA-8hxf-qr8p-62x4) in zip WinZip AE-1/AE-2 decryption. ([source](https://github.com/rustsec/advisory-db/blob/main/crates/zip/RUSTSEC-2026-0545.md))

### `CRYPTO-498` — jca_aead_buffers (`SCAR-S2` · `CODE-PROVABLE:crypto_poc_script` · `STPA:WRONG-REGIME`)
- **DON'T:** NEVER pass overlapping or shifted-aliased input and output ByteBuffers to JCA Cipher.update or doFinal even though JCA docs permit it.
- **WHEN:** Performing in-place or zero-copy AES-GCM encryption or decryption with Java NIO ByteBuffers.
- **WHY:** Although JCA documentation claims overlapping ByteBuffers are allowed, Oracle's Java implementation and SpongyCastle fail on shifted or aliased buffers and silently corrupt output (only select providers such as Conscrypt patched this).
- **PROOF:** AES-GCM section in doc/spongycastle.md documenting failures of Wycheproof tests testByteBufferShiftedAlias and testLargeArrayAlias despite JCA documentation claiming support. ([source](https://github.com/C2SP/wycheproof/blob/main/doc/spongycastle.md))

### `CRYPTO-500` — aes_key_wrap (`SCAR-S2` · `CODE-PROVABLE:crypto_poc_script` · `STPA:WRONG-REGIME`)
- **DON'T:** NEVER assume NIST SP 800-38F KWP and RFC 3394 KW agree on 64-bit keys or apply the 6-round W permutation to single-block inputs unchecked.
- **WHEN:** Wrapping or unwrapping 64-bit keys across implementations claiming NIST SP 800-38F, RFC 3394, or XML-ENC compatibility.
- **WHY:** NIST SP 800-38F does not define KWP for 64-bit wrapped keys, whereas RFC 3394 Section 2 restricts the 6-round W permutation to inputs of at least two blocks and encrypts a single 64-bit key plus constant IV using single-block ECB, causing silent incompatibility or unintended ECB wrapping.
- **PROOF:** Ambiguities section in doc/key_wrap.md contrasting NIST SP 800-38F, RFC 3394 Section 2 (single-block ECB encryption of constant IV and 64-bit key), and W3C xmlenc-core-20021210. ([source](https://github.com/C2SP/wycheproof/blob/main/doc/key_wrap.md))

### `CRYPTO-501` — aes_key_wrap_padding (`SCAR-S2` · `CODE-PROVABLE:crypto_poc_script` · `STPA:WRONG-REGIME`)
- **DON'T:** NEVER treat AES-KWP unwrapping as providing 128-bit AEAD integrity against forged or random wrapped-key inputs.
- **WHEN:** Threat-modeling or exposing AES-KWP (NIST SP 800-38F / RFC 5649) unwrapping endpoints to attacker-controlled ciphertexts.
- **WHY:** KWP unwrapping relies solely on validating the 4-byte constant IV (0xA65959A6), 4-byte big-endian length, and zero-padding bytes for integrity; a random string passes this padding check with probability ~1.004 * 2^-64, providing only ~64 bits of integrity rather than 128-bit MAC security.
- **PROOF:** Padding oracles (KWP) section in doc/key_wrap.md deriving the ~1.004 * 2^-64 random-input match probability for IV (0xA65959A6) || length || Key || pad. ([source](https://github.com/C2SP/wycheproof/blob/main/doc/key_wrap.md))

### `CRYPTO-503` — aead_tag_verification (`SCAR-S2` · `CODE-PROVABLE:crypto_poc_script` · `STPA:OMITTED`)
- **DON'T:** NEVER derive the expected AEAD authentication tag length from the incoming ciphertext instead of the cipher's configured tagSize.
- **WHEN:** Implementing or testing AEAD decryption wrappers where the tag is appended to or parsed alongside the ciphertext.
- **WHY:** Inferring expected tag length from the received payload instead of enforcing the cipher-initialized tagSize lets an attacker pass truncated or mismatched tags that evade full verification instead of being unconditionally rejected.
- **PROOF:** AeadTestGroup.tagSize specification in doc/types.md: "The actual tag in the test vector may have a different size. Such a test vector is always invalid..." ([source](https://github.com/C2SP/wycheproof/blob/main/doc/types.md))

### `CRYPTO-265` — merkle_trees (`SCAR-S2` · `CODE-PROVABLE:crypto_poc_script` · `STPA:OMITTED`)
- **DON'T:** NEVER verify Sparse Merkle Tree non-membership proofs without binding default empty-subtree constants to exact tree heights and domain-separating leaves from internal nodes.
- **WHEN:** Implementing Sparse Merkle Tree (SMT) compressed empty subtrees and non-membership proof verifiers.
- **WHY:** Unbound default subtree hashes or missing leaf-vs-node domain tags allow a malicious prover to pass an internal node hash or mismatched-depth subtree as a default empty leaf, forging non-membership for an occupied key.
- **PROOF:** Sparse Merkle Tree audits over 2^256 keyspaces document inclusion and non-inclusion proof spoofing whenever verifiers omit height-specific default constants or allow internal nodes to alias default leaf hashes. ([source](https://shattered.io/merkle-tree-types-binary-sparse-patricia-mountain-range-2026/))

### `CRYPTO-499` — aes_ccm_validation (`SCAR-S2` · `CODE-PROVABLE:crypto_poc_script` · `STPA:OMITTED`)
- **DON'T:** NEVER encrypt or decrypt with AES-CCM without strictly validating that the tag size belongs to the specification-permitted set.
- **WHEN:** Implementing or wrapping AES-CCM where tag length is supplied via caller parameters or protocol headers.
- **WHY:** Operating AES-CCM with invalid tag sizes (as permitted by SpongyCastle when validation is missing) violates CCM's security guarantees and can leak secret information usable in a variety of attacks.
- **PROOF:** AES-CCM section in doc/spongycastle.md documenting Wycheproof test testAesCcm failure due to SpongyCastle accepting invalid CCM tag sizes. ([source](https://github.com/C2SP/wycheproof/blob/main/doc/spongycastle.md))

## 3. RSA, Elliptic Curves, Pairings & Signatures (`68` walls · `18` Diamond S3)
> **Target / Criterion:** EUF-CMA Security, Subgroup Validity, Zero Malleability

### `CRYPTO-208` — ec_parameter_validation (`DIAMOND-S3` · `CODE-PROVABLE:crypto_poc_script` · `STPA:OMITTED`)
- **DON'T:** NEVER accept X.509 or TLS ECC public keys with custom or explicit curve parameters without verifying exact equality to trusted named curve parameters including generator G
- **WHEN:** Parsing ECC public keys or certificates that permit explicit curve domain parameters
- **WHY:** Allowing caller-supplied curve parameters or generator points lets an adversary substitute a known discrete-logarithm base for an existing public key, bypassing signature verification while appearing to match the trusted curve OID.
- **PROOF:** CVE-2020-0601 (CurveBall) in Windows CryptoAPI (crypt32.dll) failed to validate ECC curve parameters on NIST P-256 certificates, enabling TLS and code-signing certificate spoofing. ([source](https://is.muni.cz/th/maq0p/sbapr_final_digital.pdf))

### `CRYPTO-211` — ed25519_consensus_divergence (`DIAMOND-S3` · `CODE-PROVABLE:crypto_poc_script` · `STPA:WRONG-REGIME`)
- **DON'T:** NEVER mix cofactorless and cofactored Ed25519 verification equations across nodes in a distributed consensus protocol
- **WHEN:** Selecting or upgrading Ed25519 verification libraries for blockchain or BFT state machines
- **WHY:** Libraries differ on whether they multiply the verification equation by cofactor 8 or reject torsion components, so edge-case signatures accepted by one implementation and rejected by another trigger permanent consensus forks.
- **PROOF:** Henry de Valence ("It's 255:19AM", 2020) and Zcash ZIP-215 analyzed chain-split risks from inconsistent Ed25519 validation rules across libraries. ([source](https://hdevalence.ca/blog/2020-10-04-its-25519am/))

### `CRYPTO-220` — montgomery_twist_security (`DIAMOND-S3` · `CODE-PROVABLE:crypto_poc_script` · `STPA:WRONG-REGIME`)
- **DON'T:** NEVER deploy an x-coordinate-only Montgomery ladder on an elliptic curve whose quadratic twist is not twist-secure without explicit curve-membership checks
- **WHEN:** Designing or porting x-coordinate-only Montgomery ladder ECDH to custom or legacy curves
- **WHY:** Because x-only ladders never inspect the y-coordinate, any x-value failing to yield a square y^2 on E actually computes arithmetic on the quadratic twist E', allowing private-key recovery if E' has small subgroups.
- **PROOF:** Daniel J. Bernstein (yp.to Curve25519 specification) and ECC twist analyses establish that unvalidated x-only ladders map non-curve x values onto the quadratic twist E'. ([source](https://safecurves.cr.yp.to/twist.html))

### `CRYPTO-258` — rsa_small_exponent_forgery (`DIAMOND-S3` · `CODE-PROVABLE:crypto_poc_script` · `STPA:OMITTED`)
- **DON'T:** NEVER verify RSA PKCS#1 v1.5 signatures by prefix-matching the ASN.1 digest without checking right-alignment to modulus end
- **WHEN:** Parsing decrypted signature blocks in RSA PKCS#1 v1.5 verifiers, particularly with e=3
- **WHY:** When trailing garbage bytes are permitted in the low-order bits, an attacker can construct a valid-looking prefix followed by arbitrary suffix bits whose exact integer cube root is smaller than N^(1/3), bypassing the private key completely.
- **PROOF:** Bleichenbacher's 2006 e=3 RSA forgery demonstrated that verifiers ignoring trailing garbage bytes after the hash accept integer cube roots of crafted padded blocks that never wrap modulo N. ([source](https://csrc.nist.rip/news-highlights/RSA-statement_10-17-06_.pdf))

### `CRYPTO-326` — bls_identity_cancellation (`DIAMOND-S3` · `CODE-PROVABLE:crypto_poc_script` · `STPA:WRONG-REGIME`)
- **DON'T:** DO NOT assume rejecting individual zero or infinity public keys prevents aggregate key cancellation in FastAggregateVerify or PopVerify workflows.
- **WHEN:** When validating BLS committee key registrations and running FastAggregateVerify on pairing-friendly elliptic curves such as BLS12-381.
- **WHY:** Two non-zero secret keys summing to zero modulo group order produce non-zero public keys summing to the point at infinity, breaking aggregate verification checks.
- **PROOF:** Nguyen Thoi Minh Quan ("0: The Funniest Number in Cryptography", IACR/arXiv) exposing splitting-zero bugs across blst, py_ecc, herumi/bls, and milagro_bls. ([source](https://eprint.iacr.org/2021/323))

### `CRYPTO-334` — x509_path_validation (`DIAMOND-S3` · `CODE-PROVABLE:exploit_poc_repro` · `STPA:OMITTED`)
- **DON'T:** NEVER build X.509 certificatePolicies trees or issuer chains without strict node caps and cycle detection
- **WHEN:** Validating untrusted certificate chains in mutual-TLS servers, browsers, or PKI verifiers per RFC 5280
- **WHY:** Cartesian-product policy mappings across a chain of depth l create 2^l - 1 nodes, and mutually signed issuer cycles loop path construction indefinitely, exhausting CPU and memory from a single handshake.
- **PROOF:** Shi et al. (USENIX Security 2025, X.509DoS) discovered 18 new flaws and 12 CVEs across 7 libraries (including CVE-2024-34703, CVE-2024-29857, and CVE-2024-54538) via exponential 2^l - 1 policy trees and 3-cert issuer cycles. ([source](https://www.usenix.org/system/files/conference/usenixsecurity25/sec25cycle1-prepub-599-shi-bing.pdf))

### `CRYPTO-370` — jose_jwt_jwe (`DIAMOND-S3` · `CODE-PROVABLE:crypto_poc_script` · `STPA:OMITTED`)
- **DON'T:** NEVER run ECDSA signature verification without rejecting zero-valued (r = 0 or s = 0) signature components prior to modular arithmetic.
- **WHEN:** Implementing or auditing ECDSA verification for ES256/ES384/ES512 JWTs and SAML/WebAuthn signatures.
- **WHY:** In ECDSA verification, omitting the range check 1 <= r, s < n lets r = 0, s = 0 collapse the verification equation s^-1 * z * G + s^-1 * r * Q mod n to the identity, causing signature verification to return true for any forged JWT payload.
- **PROOF:** CVE-2022-21449 ("Psychic Signatures") in Oracle/OpenJDK Java ECDSA (ES256, ES384, ES512) accepted all-zero (r=0, s=0) JWT signatures as valid for any payload and public key. ([source](https://payloadplayground.com/blog/jwt-algorithm-confusion-attacks))

### `CRYPTO-375` — bignum_modular_arithmetic (`DIAMOND-S3` · `CODE-PROVABLE:crypto_poc_script` · `STPA:OMITTED`)
- **DON'T:** NEVER invoke Tonelli-Shanks modular square root routines on untrusted moduli without primality verification.
- **WHEN:** When parsing explicit elliptic curve parameters or compressed points from untrusted certificates or keys.
- **WHY:** Tonelli-Shanks assumes a prime field modulus; composite moduli violate termination invariants before signature checks run, trapping threads in infinite loops.
- **PROOF:** OpenSSL CVE-2022-0778 in BN_mod_sqrt() caused unauthenticated 100% CPU DoS across OpenSSL 1.0.2, 1.1.1 (<1.1.1n), and 3.0.0-3.0.1 (fixed in 1.0.2zd, 1.1.1n, 3.0.2). ([source](https://www.suse.com/security/cve/CVE-2022-0778.html))

### `CRYPTO-377` — signature_malleability (`DIAMOND-S3` · `CODE-PROVABLE:crypto_poc_script` · `STPA:WRONG-REGIME`)
- **DON'T:** NEVER accept upper-half s scalars (s > (n - 1) / 2) in ECDSA protocols where signature bytes derive identifiers.
- **WHEN:** When binding transaction IDs, anti-replay nullifiers, or cache keys to ECDSA signature values.
- **WHY:** Elliptic curve point negation makes (r, n - s) mathematically valid for the same key and message without knowing the private scalar.
- **PROOF:** Bitcoin BIP-62/BIP-146 documented how high-s ECDSA symmetry enabled third-party transaction ID malleability until strict low-s enforcement. ([source](https://bips.dev/146/))

### `CRYPTO-403` — elgamal_parameter_selection (`DIAMOND-S3` · `CODE-PROVABLE:crypto_poc_script` · `STPA:OMITTED`)
- **DON'T:** NEVER encode raw plaintexts into a finite-field ElGamal group without enforcing membership in the prime-order quadratic-residue subgroup
- **WHEN:** Mapping candidate choices onto multiplicative ElGamal groups mod p where the group order has a factor of two
- **WHY:** When plaintexts sit outside the prime-order subgroup, the Legendre symbol of the encrypted payload remains invariant under ciphertext blinding, leaking a deterministic plaintext bit on the public bulletin board without solving discrete logarithms.
- **PROOF:** Gaudry and Golovnev (arXiv:1908.05127) demonstrated that even after Moscow 2019 increased its prime modulus, failing to restrict encoded votes to quadratic residues leaked a bit that broke semantic security and enabled real-time tally tracking. ([source](https://arxiv.org/pdf/1908.05127))

### `CRYPTO-429` — ed25519_signatures (`DIAMOND-S3` · `CODE-PROVABLE:crypto_poc_script` · `STPA:OMITTED`)
- **DON'T:** NEVER expose an Ed25519 signing API that accepts a caller-supplied public key independently of the secret key without verifying their derivation.
- **WHEN:** When designing or wrapping Ed25519 signing primitives that take separate secret and public key arguments.
- **WHY:** Ed25519 binds the public key into the signature challenge hash, so signing one message with two differing caller-supplied public keys leaks the private scalar.
- **PROOF:** MystenLabs/ed25519-unsafe-libs README.md: Double Public Key Signing Function Oracle Attack across 45 impacted libraries ([source](https://github.com/MystenLabs/ed25519-unsafe-libs/blob/main/README.md))

### `CRYPTO-492` — jce_rsa_oaep (`DIAMOND-S3` · `CODE-PROVABLE:crypto_poc_script` · `STPA:OMITTED`)
- **DON'T:** NEVER instantiate JCA RSA-OAEP ciphers via compound algorithm strings like RSA/ECB/OAEPwithSHA-256andMGF1Padding without an explicit OAEPParameterSpec.
- **WHEN:** Encrypting or decrypting with RSA-OAEP across JCA providers such as OpenJDK, BouncyCastle, or Conscrypt.
- **WHY:** The compound algorithm string does not specify the MGF1 hash function, causing OpenJDK 19 to default MGF1 to SHA-1 (MGF1-SHA1) while BouncyCastle 1.71 and Conscrypt 1.0 default MGF1 to the primary hash (e.g., MGF1-SHA256), producing silent cross-provider decryption failures.
- **PROOF:** JCE algorithm names table in doc/rsa.md showing RSA/ECB/OAEPwithSHA-224/256/384/512andMGF1Padding resolving to MGF1-SHA1 on jdk19 vs MGF1-SHA224/256/384/512 on BouncyCastle 1.71 and Conscrypt 1.0. ([source](https://github.com/C2SP/wycheproof/blob/main/doc/rsa.md))

### `CRYPTO-509` — primality_testing (`DIAMOND-S3` · `CODE-PROVABLE:crypto_poc_script` · `STPA:WRONG-REGIME`)
- **DON'T:** NEVER rely on fixed deterministic Miller-Rabin bases when validating adversarially supplied primality claims
- **WHEN:** Verifying Diffie-Hellman parameters, RSA moduli, or cryptographic primes received from untrusted peers or protocols
- **WHY:** The standard 4^-k Miller-Rabin false-positive bound holds only for uniformly random candidates tested with random bases; against a fixed base set A, an attacker can systematically craft Carmichael-like 3-prime composites that pass every base in A while remaining trivially factorable.
- **PROOF:** attacks/pseudoprimes/miller_rabin.py constructs 3-prime composite pseudoprimes p1*p2*p3 via Kronecker non-residue intersections (_generate_s) and CRT backtracking (_backtrack) that pass Miller-Rabin for every base in an arbitrary fixed list A. ([source](https://github.com/jvdsn/crypto-attacks/blob/master/attacks/pseudoprimes/miller_rabin.py))

### `CRYPTO-511` — signature_verification (`DIAMOND-S3` · `CODE-PROVABLE:crypto_poc_script` · `STPA:OMITTED`)
- **DON'T:** NEVER parse RSA PKCS #1 v1.5 signature padding from the least-significant end or tolerate unverified gap bytes
- **WHEN:** Verifying PKCS #1 v1.5 RSA signatures with small public exponent e=3 in X.509, JWT, or custom ASN.1 parsers
- **WHY:** If a verifier fails to enforce exact right-alignment at the end of the modulus and full 0xFF padding fill, an attacker can lift a cube root mod 2^k bit-by-bit to place any valid ASN.1+hash suffix at the bottom of s^3 with arbitrary high-order garbage ignored.
- **PROOF:** attacks/rsa/bleichenbacher_signature_forgery.py constructs a forged signature s bit-by-bit from LSB to MSB via s |= (1 << i) such that s^3 ends with any arbitrary odd suffix (00 || ASN.1 || Hash). ([source](https://github.com/jvdsn/crypto-attacks/blob/master/attacks/rsa/bleichenbacher_signature_forgery.py))

### `CRYPTO-513` — rsa_cryptanalysis (`DIAMOND-S3` · `CODE-PROVABLE:crypto_poc_script` · `STPA:OVERDONE`)
- **DON'T:** NEVER assume CRT-RSA is safe when only one CRT exponent d_p is small while d_q and full d remain large
- **WHEN:** Optimizing RSA-CRT private key operations by picking a small d_p (or d_q) exponent rather than generating full-size CRT components from d
- **WHY:** Even a single small CRT exponent d_p <= N^delta embeds a small linear relation e*y + x = k*p modulo N that multivariate lattice reduction solves directly, factoring N completely without needing d_q to be small.
- **PROOF:** attacks/rsa/nitaj_crt_rsa.py applies Herrmann-May multivariate small roots to f(x, y) = x + e*y mod N whenever 2*delta < sqrt(2)/2 - log_N(e) to recover p = gcd(f(x0, y0), N). ([source](https://github.com/jvdsn/crypto-attacks/blob/master/attacks/rsa/nitaj_crt_rsa.py))

### `CRYPTO-517` — rsa_padding (`DIAMOND-S3` · `CODE-PROVABLE:crypto_poc_script` · `STPA:WRONG-REGIME`)
- **DON'T:** NEVER rely on modular wrap-around (m^e > N) with deterministic or low-entropy padding when using small RSA exponents e
- **WHEN:** Encrypting structured messages (headers, timestamps, tokens, or short secrets with fixed padding) under small RSA exponents such as e=3 or e=5
- **WHY:** Even though deterministic prefix/suffix padding forces m^e to wrap around N (defeating naive integer e-th root extraction), Coppersmith's method solves small modular roots of univariate polynomials whenever the unknown variable spans less than 1/e of the modulus bits.
- **PROOF:** attacks/rsa/stereotyped_message.py recovers the unknown portion x0 of partial_m via howgrave_graham.modular_univariate on (partial_m.sub([x]))^e - c mod N whenever unknown bits are below N^(1/e). ([source](https://github.com/jvdsn/crypto-attacks/blob/master/attacks/rsa/stereotyped_message.py))

### `CRYPTO-519` — signature_forgery (`DIAMOND-S3` · `CODE-PROVABLE:crypto_poc_script` · `STPA:OMITTED`)
- **DON'T:** NEVER use RSA signatures over smooth or short hashes without full-domain hashing/PSS that prevents multiplicative factor-base forgery
- **WHEN:** Designing or auditing RSA signature padding formats (such as ISO 9796-2 or compact EMV encodings) where the signed representative can be factored into small primes
- **WHY:** Textbook RSA signatures are homomorphic under multiplication; if message representatives hash into smooth integers over a small prime factor base, solving a linear system mod e lets an attacker multiply chosen-message signatures into a valid signature for a target message.
- **PROOF:** attacks/rsa/desmedt_odlyzko.py builds a sparse matrix over GF(e) from B-smooth hashes of small messages and solves b*M = Vt mod e to selectively forge a valid signature on an arbitrary target_m. ([source](https://github.com/jvdsn/crypto-attacks/blob/master/attacks/rsa/desmedt_odlyzko.py))

### `CRYPTO-104` — x509_crl_check_all_flag_semantics (`DIAMOND-S3` · `INFORMAL-ONLY` · `STPA:WRONG-REGIME`)
- **DON'T:** NEVER set X509_V_FLAG_CRL_CHECK_ALL alone assuming it is a no-op without X509_V_FLAG_CRL_CHECK in OpenSSL 3.6.0+.
- **WHEN:** When configuring X.509 certificate verification flags in C callers or language bindings (such as Ruby openssl) targeting OpenSSL 3.6.0 or newer.
- **WHY:** Commit b1b4b154fd389ac6254d49cfb11aee36c1c51b84 in OpenSSL 3.6.0 silently reversed the documented <3.6.0 behavior (and diverged from the man page) so X509_V_FLAG_CRL_CHECK_ALL enforces full-chain CRL checks even without X509_V_FLAG_CRL_CHECK, breaking bindings like Ruby (ruby/openssl#949) that relied on it being ignored.
- **PROOF:** openssl/openssl#28752 (commit b1b4b154fd389ac6254d49cfb11aee36c1c51b84; ruby/openssl#949) ([source](https://github.com/openssl/openssl/issues/28752))

### `CRYPTO-078` — x509_revocation_check_omitted (`SCAR-S2` · `CODE-PROVABLE:exploit_poc_repro` · `STPA:OMITTED`)
- **DON'T:** NEVER skip CRL or revocation-status checks when validating TLS peer certificates or signed executable certificates.
- **WHEN:** When verifying LDAP-over-SSL connections, OS trust decisions, or code-signing certificates in security software.
- **WHY:** A compromised or stolen certificate remains cryptographically valid until expiry; omitting revocation verification allows attackers holding revoked keys to spoof trusted entities.
- **PROOF:** CWE-299; CVE-2011-2014 (LDAP-over-SSL), CVE-2011-0199 (OS CRL check omission), CVE-2010-5185 (antivirus signed executable check) ([source](https://cwe.mitre.org/data/definitions/299.html))

### `CRYPTO-204` — bls_multisignature_rogue_key (`SCAR-S2` · `CODE-PROVABLE:crypto_poc_script` · `STPA:OMITTED`)
- **DON'T:** NEVER aggregate BLS public keys by unweighted point addition without verifying Proofs of Possession (PoP) or applying hash-weighted key aggregation
- **WHEN:** Aggregating BLS multi-signatures over a common message from multiple signers in the plain public-key model
- **WHY:** An attacker chooses a rogue public key equal to g^alpha minus the sum of honest public keys, algebraically cancelling every honest signer upon aggregation so the attacker can forge group signatures alone.
- **PROOF:** Boneh, Drijvers, and Neven (2018), 'BLS Multi-Signatures With Public-Key Aggregation,' established that unweighted public-key aggregation fails without PoP/KOSK unless keys are weighted by hash coefficients. ([source](https://crypto.stanford.edu/~dabo/pubs/papers/BLSmultisig.html))

### `CRYPTO-205` — bls_subgroup_validation (`SCAR-S2` · `CODE-PROVABLE:crypto_poc_script` · `STPA:OMITTED`)
- **DON'T:** NEVER accept a BLS public key or Proof-of-Possession signature on pairing curves with cofactors without performing a prime-order subgroup check
- **WHEN:** Ingesting untrusted BLS public keys or serialized PoP signatures on curves like BLS12-381
- **WHY:** Points lying in small torsion subgroups satisfy the curve equation yet leak secret scalar residues or bypass pairing verification invariants when combined with honest keys.
- **PROOF:** Pairing-based BLS deployments require explicit prime-order subgroup validation beyond curve-equation checks to prevent small-subgroup confinement and bit-leakage attacks. ([source](https://crypto.stanford.edu/~dabo/pubs/papers/BLSmultisig.html))

### `CRYPTO-209` — ec_parameter_validation (`SCAR-S2` · `CODE-PROVABLE:crypto_poc_script` · `STPA:WRONG-REGIME`)
- **DON'T:** DO NOT enable explicit elliptic curve parameter decoding paths in cryptographic APIs that are intended to enforce fixed named curves
- **WHEN:** Configuring or binding OpenSSL and similar ECC libraries for PKI or key exchange
- **WHY:** Explicit curve parameter parsers bypass optimized, verified named-curve arithmetic and expose parameter-substitution or cofactor-mismatch paths that invalidate curve security assumptions.
- **PROOF:** CVE-2019-1547 tracked improper explicit curve parameter handling in OpenSSL ECC routines, highlighting fragility in non-named curve parsing. ([source](https://access.redhat.com/security/cve/cve-2019-1547))

### `CRYPTO-210` — ed25519_cofactor_malleability (`SCAR-S2` · `CODE-PROVABLE:crypto_poc_script` · `STPA:OMITTED`)
- **DON'T:** NEVER accept Ed25519 or Curve25519 protocol points into uniqueness-critical nullifiers or key images without clearing or rejecting cofactor-8 torsion components
- **WHEN:** Designing privacy protocols, key images, or deterministic nullifiers on cofactor-8 curves
- **WHY:** Because Curve25519 has full group order 8*l, adding a small-order torsion point produces distinct byte encodings that still vanish under cofactor multiplication, letting one secret key generate multiple distinct nullifiers.
- **PROOF:** Monero 2017 CryptoNote disclosure documented how cofactor h=8 allowed creating up to 7 alternative valid key images per spent output, enabling undetected double-spending. ([source](https://www.getmonero.org/ru/2017/05/17/disclosure-of-a-major-bug-in-cryptonote-based-currencies.html))

### `CRYPTO-212` — ed25519_consensus_divergence (`SCAR-S2` · `CODE-PROVABLE:crypto_poc_script` · `STPA:WRONG-REGIME`)
- **DON'T:** DO NOT combine unscaled single-signature Ed25519 verification with cofactor-cleared batch verification in the same consensus ruleset
- **WHEN:** Using batch Ed25519 signature verification alongside single-signature verification paths
- **WHY:** Batch verification inherently checks 8[S]B = 8R + 8[k]A to remain equivalent to randomized sums, which accepts torsion-perturbed signatures that unscaled single verification rejects, causing state divergence.
- **PROOF:** Henry de Valence ("It's 255:19AM", 2020) documented that batch verification equations (scaling by cofactor 8) diverge from strict cofactorless single-verification checks. ([source](https://hdevalence.ca/blog/2020-10-04-its-25519am/))

### `CRYPTO-213` — ed25519_signature_malleability (`SCAR-S2` · `CODE-PROVABLE:crypto_poc_script` · `STPA:OMITTED`)
- **DON'T:** NEVER omit the strict scalar canonical range check S < l when verifying Ed25519 signatures under RFC 8032
- **WHEN:** Implementing or auditing Ed25519 signature verification logic for Strong Existential Unforgeability
- **WHY:** Permitting scalars S >= l lets anyone transform a valid signature (R, S) into an equivalent byte representation without the private key, breaking signature uniqueness and Strong Existential Unforgeability (SUF-CMA).
- **PROOF:** RFC 8032 Section 5.1.7 and Brendel, Cremers, Jackson, and Zhao ("The Provable Security of Ed25519: Theory and Practice") prove SUF-CMA breaks without S < l. ([source](https://github.com/mkj/dropbear/issues/406))

### `CRYPTO-214` — ed25519_signature_malleability (`SCAR-S2` · `CODE-PROVABLE:crypto_poc_script` · `STPA:OMITTED`)
- **DON'T:** NEVER accept non-canonical Ed25519 coordinate encodings where decoded y >= p in public keys or R commitments
- **WHEN:** Deserializing Ed25519 public keys and commitment points in authentication or ledger protocols
- **WHY:** Values y >= 2^255 - 19 reduce to identical field elements as canonical coordinates, creating multiple distinct 32-byte key encodings for one mathematical point and breaking key-uniqueness invariants.
- **PROOF:** RFC 8032 Section 5.1.3 requires strict canonical reduction mod p = 2^255 - 19; non-canonical aliases break public-key uniqueness. ([source](https://github.com/mkj/dropbear/issues/408))

### `CRYPTO-215` — ed25519_provable_security (`SCAR-S2` · `CODE-PROVABLE:crypto_poc_script` · `STPA:OMITTED`)
- **DON'T:** DO NOT assume Ed25519 inherits multi-user EUF-CMA or SUF-CMA proofs without verifying library compliance with strict canonical and cofactor rules
- **WHEN:** Composing Ed25519 signatures into multi-user protocols, threshold schemes, or signed message deduplication systems
- **WHY:** Formal reductions for Ed25519 depend explicitly on canonical checks and cofactor handling; deviations between theoretical spec and library behavior invalidate multi-user unforgeability guarantees.
- **PROOF:** Brendel, Cremers, Jackson, and Zhao (CISPA) established that Ed25519 formal security reductions collapse under minor verification deviations. ([source](https://publications.cispa.de/articles/conference_contribution/The_Provable_Security_of_Ed25519_Theory_and_Practice/24613524))

### `CRYPTO-216` — pairing_subgroup_checks (`SCAR-S2` · `CODE-PROVABLE:crypto_poc_script` · `STPA:OMITTED`)
- **DON'T:** NEVER omit prime-order subgroup membership checks on untrusted G1, G2, or GT elements before computing pairings on BLS12-381 or BN254
- **WHEN:** Verifying BLS signatures, aggregate keys, or zk-SNARK proofs over pairing-friendly curves
- **WHY:** The extension-field twist E'(F_p2) and F_p12 carry massive cofactors, so points satisfying only the curve equation can inhabit small subgroups that cancel honest keys or forge pairing identities without knowing a discrete log.
- **PROOF:** Pairing security analyses (mpcsec.org; Michael Scott, IACR ePrint 2021/1130) document key cancellation and trivial pairing forgery when subgroup checks are omitted. ([source](https://mpcsec.org/bugs/))

### `CRYPTO-217` — pairing_subgroup_checks (`SCAR-S2` · `CODE-PROVABLE:crypto_poc_script` · `STPA:OMITTED`)
- **DON'T:** DO NOT skip G2 or GT subgroup verification for performance in EVM smart contracts or pairing verifiers when fast endomorphism checks apply
- **WHEN:** Optimizing gas or latency in BN254/BLS12-381 pairing verifiers where full scalar multiplication by r is costly
- **WHY:** Developers frequently drop subgroup checks to avoid 254-bit or 381-bit scalar multiplications, exposing the verifier to small-order element injection despite cheap endomorphism-based exact membership tests existing.
- **PROOF:** Michael Scott (IACR ePrint 2021/1130) and ethresear.ch analyses provide endomorphism-accelerated subgroup membership tests to replace omitted full [r]P checks. ([source](https://eprint.iacr.org/2021/1130))

### `CRYPTO-218` — pairing_subgroup_checks (`SCAR-S2` · `CODE-PROVABLE:crypto_poc_script` · `STPA:OMITTED`)
- **DON'T:** NEVER assume G2 curve-equation validation guarantees prime-order r membership in BLS12-381 without verifying endomorphism or Tate-pairing invariants
- **WHEN:** Validating deserialized G2 points in BLS12-381 libraries or multi-pairing batch verifiers
- **WHY:** Curve-equation checks only confirm membership in the full twisted curve group E'(F_p2), leaving points outside the prime-order subgroup indistinguishable from valid keys unless endomorphism or Tate-pairing checks are executed.
- **PROOF:** Sean Bowe (BLS12-381 subgroup checks), Dmitrii Koshelev (Tate pairing), and Koshelev, El Housni, and Fotiadis (batch subgroup testing) formalized exact membership tests beyond curve equations. ([source](https://inria.hal.science/hal-03608264v3/document))

### `CRYPTO-259` — ecdsa_signature_malleability (`SCAR-S2` · `CODE-PROVABLE:crypto_poc_script` · `STPA:OMITTED`)
- **DON'T:** DO NOT hash raw ECDSA signatures into unique transaction IDs or deduplication keys without canonical low-S enforcement
- **WHEN:** Designing consensus protocols, replay caches, or signed-payload identifiers using ECDSA
- **WHY:** Because both (r, s) and (r, n - s mod n) satisfy the ECDSA verification equation for the exact same key and digest, any intermediary can flip s to n - s without the private key, mutating signature bytes and invalidating hash-based references.
- **PROOF:** Bitcoin BIP 62 documented how ECDSA (r, s) vs (r, n-s) symmetry enabled third parties to alter unconfirmed transaction IDs in flight, breaking dependent transactions until low-S and SegWit fixes. ([source](https://bitcoin.org/bip/62/))

### `CRYPTO-260` — eddsa_clamping_malleability (`SCAR-S2` · `CODE-PROVABLE:crypto_poc_script` · `STPA:OMITTED`)
- **DON'T:** NEVER accept non-canonical scalars (s >= L) or inconsistent cofactor handling across Ed25519 verifiers
- **WHEN:** Building multi-implementation consensus, threshold protocols, or replay-protected Ed25519 verifiers
- **WHY:** Omission of strict 0 <= s < L checks permits signature malleability via multiples of L, while mismatched cofactored vs cofactorless verification equations create consensus splits where one library accepts a signature another rejects.
- **PROOF:** Taming the Many EdDSAs (IACR ePrint 2020/1244) showed major libraries diverge on canonical scalar checks, cofactorless vs cofactored equations, and signature malleability when validating Ed25519 signatures. ([source](https://csrc.nist.gov/csrc/media/Presentations/2023/crclub-2023-03-08/images-media/20230308-crypto-club-slides--taming-the-many-EdDSAs.pdf))

### `CRYPTO-261` — eddsa_clamping_malleability (`SCAR-S2` · `CODE-PROVABLE:crypto_poc_script` · `STPA:OMITTED`)
- **DON'T:** DO NOT skip rejecting small-order torsion points as Ed25519 public keys or commitment points
- **WHEN:** Validating Ed25519 public keys A or commitment points R in signature verification or certificate chains
- **WHY:** Because Ed25519 operates on a curve of cofactor 8, low-order torsion points annihilate under cofactor multiplication or cycle in tiny subgroups, allowing attackers to satisfy verification equations for arbitrary messages without possessing a discrete-log secret.
- **PROOF:** Taming the Many EdDSAs and subsequent identity-chain analyses showed small-order or unclamped Ed25519 points let attackers forge valid signatures across arbitrary messages and bypass authentication chains. ([source](https://www.chainguard.dev/unchained/no-not-rsa-2048-the-small-order-ed25519-bug-that-made-sigstore-certificates-last-forever))

### `CRYPTO-262` — eddsa_clamping_malleability (`SCAR-S2` · `CODE-PROVABLE:crypto_poc_script` · `STPA:WRONG-REGIME`)
- **DON'T:** NEVER port secp256k1 BIP32 scalar addition or re-clamp derived keys in Ed25519 hierarchical wallets
- **WHEN:** Designing HD key derivation schemes (BIP32-Ed25519) for Curve25519/Ed25519 wallets
- **WHY:** Ed25519 scalar clamping clears the lowest 3 bits and fixes the top two bits, destroying standard BIP32 homomorphic scalar addition unless extended k_L||k_R split-key derivation rules are strictly enforced without re-clamping child keys.
- **PROOF:** BIP32-Ed25519 implementation analyses (Khovratovich-Law standard used by Cardano/Tezos) show naive re-clamping or unadapted BIP32 soft derivation breaks algebraic homomorphisms and risks full key recovery. ([source](https://docs.oasis.io/adrs/0008-standard-account-key-generation))

### `CRYPTO-325` — bls_rogue_key_aggregation (`SCAR-S2` · `CODE-PROVABLE:crypto_poc_script` · `STPA:OMITTED`)
- **DON'T:** NEVER sum BLS public keys linearly for multi-signature verification without enforcing Proof of Possession, message augmentation, or randomized key weights.
- **WHEN:** When verifying aggregated BLS signatures over a shared message or overlapping message sets in consensus or bridge committees.
- **WHY:** An adversary can register a rogue public key equal to target minus honest keys, cancelling honest terms in the aggregate pairing check without knowing their secrets.
- **PROOF:** IETF CFRG BLS Signature specification (draft-irtf-cfrg-bls-signature) rogue-key threat model requiring PoP, message augmentation, or BDN weights. ([source](https://datatracker.ietf.org/doc/draft-irtf-cfrg-bls-signature/))

### `CRYPTO-327` — bls_aggregate_uniqueness (`SCAR-S2` · `CODE-PROVABLE:crypto_poc_script` · `STPA:OMITTED`)
- **DON'T:** NEVER invoke basic BLS AggregateVerify without strict message distinctness or FastAggregateVerify without deduplicated signer bitfields and PoP-checked keys.
- **WHEN:** When verifying multi-signer BLS consensus attestations or cross-chain sync-committee quorum certificates.
- **WHY:** Repeated messages in AggregateVerify or duplicate key indices in FastAggregateVerify let a minority signer amplify voting weight or forge aggregate equations.
- **PROOF:** IETF draft-irtf-cfrg-bls-signature (ErrDuplicateMessage in AggregateVerify; mandatory PopVerify and unique signer sets in FastAggregateVerify). ([source](https://www.ietf.org/archive/id/draft-irtf-cfrg-bls-signature-06.html))

### `CRYPTO-328` — bls_subgroup_torsion_check (`SCAR-S2` · `CODE-PROVABLE:crypto_poc_script` · `STPA:OMITTED`)
- **DON'T:** DO NOT deserialize or aggregate BLS12-381 G1/G2 points without full prime-order subgroup membership validation and cofactor clearing.
- **WHEN:** When parsing untrusted public keys, signatures, or VRF curve points across heterogeneous consensus or light-client verifier implementations.
- **WHY:** Curves with cofactor h > 1 admit small-order torsion components that cancel in pairings or diverge across verifier libraries, causing consensus splits or key leakage.
- **PROOF:** IACR/CFRG BLS12-381 and RFC 9381 cofactor subgroup-check requirements across eth2, blst, py_ecc, and herumi/bls. ([source](https://eprint.iacr.org/2021/323))

### `CRYPTO-329` — ecvrf_uniqueness_and_cofactor (`SCAR-S2` · `CODE-PROVABLE:crypto_poc_script` · `STPA:OMITTED`)
- **DON'T:** NEVER accept non-canonical point encodings, un-cleared cofactor components, or out-of-range challenge scalars when verifying ECVRF proofs.
- **WHEN:** When verifying RFC 9381 ECVRF sortition proofs for PoS block leadership, committee selection, or randomness beacons.
- **WHY:** Lax decoding or missing cofactor multiplication in ECVRF_decode_proof allows distinct valid proofs or malleable outputs for one key-input pair, breaking uniqueness.
- **PROOF:** RFC 9381 ECVRF uniqueness specification requiring strict canonical point decoding, cofactor clearing, and exact challenge scalar bounds. ([source](https://common-ground-atlas.com/))

### `CRYPTO-331` — vrf_epoch_seed_grinding (`SCAR-S2` · `CODE-PROVABLE:crypto_poc_script` · `STPA:BAD-TIMING`)
- **DON'T:** DO NOT bind PoS VRF leader-sortition inputs to mutable intra-epoch headers, transaction roots, or non-committed current-epoch randomness.
- **WHEN:** When constructing VRF-based slot leader election or epoch-nonce evolution rules in Proof-of-Stake consensus protocols.
- **WHY:** If an adversary can perturb header fields or selectively abort blocks while evaluating VRF outputs, they can grind local parameters to win extra slots.
- **PROOF:** Ouroboros Praos and Algorand VRF sortition architectures isolating pre-committed epoch seeds from mutable block payloads to prevent stake grinding. ([source](https://arxiv.org/html/2109.02012))

### `CRYPTO-332` — bls_ciphersuite_domain_separation (`SCAR-S2` · `CODE-PROVABLE:crypto_poc_script` · `STPA:WRONG-REGIME`)
- **DON'T:** DO NOT mix keys or domain separation tags across BLS Basic, Message-Augmentation, and Proof-of-Possession ciphersuites in the same verifier.
- **WHEN:** When sharing validator BLS keys across consensus signing, light-client sync committees, and cross-chain bridge attestation protocols.
- **WHY:** Cross-protocol signature or PoP reuse without distinct domain separation tags lets an attacker replay a PoP or basic signature as a valid multi-sig contribution.
- **PROOF:** IETF draft-irtf-cfrg-bls-signature mandates distinct ciphersuite Domain Separation Tags (DSTs) across Basic, Augmentation, and PoP schemes. ([source](https://www.nethermind.io/blog/bls-signatures-withdrawals))

### `CRYPTO-333` — x509_path_validation (`SCAR-S2` · `CODE-PROVABLE:crypto_poc_script` · `STPA:OMITTED`)
- **DON'T:** NEVER treat an X.509 v1 certificate or a v3 certificate lacking BasicConstraints as a valid intermediate CA
- **WHEN:** Implementing or configuring X.509 certificate chain building and validation in TLS clients or PKI verifiers
- **WHY:** Permissive legacy defaults allow any leaf holding a v1 certificate or omitted BasicConstraints extension to act as an unauthorized CA and mint trusted certificates for arbitrary domains.
- **PROOF:** Brubaker et al. (IEEE S&P 2014, Frankencerts) uncovered 208 cross-library discrepancies, including GnuTLS (CVE-2014-1959) and MatrixSSL accepting X.509 v1 end-entity certificates as intermediate CAs to sign arbitrary domain certs. ([source](https://www.ieee-security.org/TC/SP2014/papers/UsingFrankencertsforAutomatedAdversarialTestingofCertificateValidationinSSL_s_TLSImplementations.pdf))

### `CRYPTO-335` — x509_ecc_validation (`SCAR-S2` · `CODE-PROVABLE:crypto_poc_script` · `STPA:BAD-TIMING`)
- **DON'T:** NEVER execute explicit-parameter EC math or ASN.1 length parsing before checking primality, degree bounds, and Value bounds
- **WHEN:** Parsing untrusted SubjectPublicKeyInfo curve parameters or DER-encoded X.509 fields in cryptographic libraries
- **WHY:** Unbounded F_2^m degrees, misordered reduction polynomials, non-prime moduli in compressed-point square-root checks, or unverified DER Length fields cause algorithmic stalls, hangs, or crashes during parsing.
- **PROOF:** Shi et al. (USENIX Security 2025, X.509DoS) triggered 100% CPU/memory DoS in Botan, Bouncy Castle, Crypto++, and Apple trustd via oversized F_2^m degrees, inverted reduction indices (m < t), composite p square roots, and mismatched DER lengths. ([source](https://www.usenix.org/system/files/conference/usenixsecurity25/sec25cycle1-prepub-599-shi-bing.pdf))

### `CRYPTO-336` — x509_parser_differentials (`SCAR-S2` · `CODE-PROVABLE:exploit_poc_repro` · `STPA:WRONG-REGIME`)
- **DON'T:** DO NOT assume two RFC 5280 parsers reject the same invalid X.509 versions, ECDSA parameters, or NameConstraints subtrees
- **WHEN:** Building multi-stage PKI architectures where one library pre-validates certificates before another enforces policy
- **WHY:** Cross-library parsing differentials let malformed version numbers, non-standard RSA/EC parameters, or NameConstraints structures slip past outer filters or trigger memory errors in downstream validators.
- **PROOF:** Tatschner et al. (ParsEval, ARES 2024) found wolfSSL and Go stdlib rejected 264 RSA-exponent and 17 ECDSA-parameter certs accepted by OpenSSL/GnuTLS, while wolfSSL regressed from 17 to 3 rejections across versions; OpenSSL CVE-2022-4203 caused NameConstraints OOB reads. ([source](https://arxiv.org/html/2405.18993v1))

### `CRYPTO-371` — jose_jwt_jwe (`SCAR-S2` · `CODE-PROVABLE:crypto_poc_script` · `STPA:OMITTED`)
- **DON'T:** NEVER compute JWE ECDH-ES key agreement using an ephemeral peer public key without validating that the point lies on the specified curve.
- **WHEN:** Decrypting JWE tokens using ECDH-ES with a static receiver private key and attacker-supplied epk header coordinates.
- **WHY:** If the receiver omits on-curve validation for the ephemeral public key (epk), an attacker supplies points from weak low-order curves and observes key-derivation/GCM tag failures to recover the receiver's static private key modulo small primes via the Chinese Remainder Theorem.
- **PROOF:** Nguyen and Sanso (2017) demonstrated private-key recovery across JOSE libraries via invalid-curve attacks, tracked in go-jose as CVE-2016-9121 and patched across node-jose, Nimbus JOSE+JWT, jose2go, and jose4j. ([source](https://vulnerability.circl.lu/vuln/cve-2016-9121))

### `CRYPTO-374` — ecdsa_verification (`SCAR-S2` · `CODE-PROVABLE:crypto_poc_script` · `STPA:OMITTED`)
- **DON'T:** NEVER omit strict lower-bound validation (1 <= r, s < n) when rewriting ECDSA signature verification logic.
- **WHEN:** When implementing or porting elliptic curve signature verification in managed-memory runtimes.
- **WHY:** Without nonzero scalar bounds, degenerate signature components collapse both sides of the curve verification identity to zero, bypassing authentication.
- **PROOF:** Oracle Java 15-18 CVE-2022-21449 (bug ID 8277233), discovered by Neil Madden after C++-to-Java rewrite, bypassed ECDSA across TLS, JWT, SAML, and WebAuthn. ([source](https://neilmadden.blog/2022/04/19/psychic-signatures-in-java/))

### `CRYPTO-376` — asn1_der_parsing (`SCAR-S2` · `CODE-PROVABLE:crypto_poc_script` · `STPA:WRONG-REGIME`)
- **DON'T:** NEVER use permissive BER decoders or tolerate non-minimal ASN.1 integer encodings for ECDSA signature verification.
- **WHEN:** When decoding DER-wrapped (r, s) signature sequences or hashing raw signature encodings as unique identifiers.
- **WHY:** Permitting redundant length octets, extra leading zeros, or trailing bytes creates multiple valid byte encodings for one signature, breaking fingerprint uniqueness.
- **PROOF:** JS elliptic library CVE-2024-42460 and CVE-2024-42461 stemmed from permissive BER parsing and missing sign-bit/zero-padding length checks. ([source](https://app.opencve.io/cve/?vendor=elliptic_project&product=elliptic))

### `CRYPTO-402` — elgamal_parameter_selection (`SCAR-S2` · `CODE-PROVABLE:crypto_poc_script` · `STPA:WRONG-REGIME`)
- **DON'T:** NEVER size finite-field multiplicative ElGamal moduli to 256-bit EVM word widths or split them into concatenated 256-bit subkeys
- **WHEN:** Selecting finite-field ElGamal group parameters for blockchain-anchored or smart-contract e-voting systems
- **WHY:** Finite-field discrete logarithms succumb to sub-exponential Number Field Sieve index calculus rather than elliptic-curve square-root bounds, and combining multiple 256-bit keys does not yield multiplicative security against independent subkey recovery.
- **PROOF:** Gaudry and Golovnev (arXiv:1908.05127, "Breaking the Encryption Scheme of the Moscow Internet Voting System") solved 256-bit finite-field ElGamal discrete logs in ~20 minutes using CADO-NFS on commodity hardware, exposing cast votes. ([source](https://arxiv.org/abs/1908.05127))

### `CRYPTO-409` — elgamal_parameter_selection (`SCAR-S2` · `CODE-PROVABLE:crypto_poc_script` · `STPA:OMITTED`)
- **DON'T:** NEVER process incoming ciphertexts or public keys in discrete-log mixnets without explicit prime-order subgroup membership validation
- **WHEN:** Implementing mixnet verifiers, re-encryption mixers, and partial decryption nodes over Z_p* or composite-cofactor curves
- **WHY:** If elements are not confined to the prime-order subgroup, an adversary injecting small-order elements during mixing or decryption can extract bits of trustees' secret-key shares or bypass re-encryption soundness invariants.
- **PROOF:** Cryptographic parameter evaluations of verifiable mixnets show that omitting order-q subgroup checks during shuffle and partial-decryption verification exposes secret-key shares to small-subgroup confinement leakage. ([source](https://www.computer.org/csdl/journal/tq/2026/03/11320803/2cTQPwNvM9W))

### `CRYPTO-430` — ed25519_signatures (`SCAR-S2` · `CODE-PROVABLE:crypto_poc_script` · `STPA:OMITTED`)
- **DON'T:** DO NOT pass untrusted public keys alongside a signing key into legacy Ed25519 keypair signing calls without deriving the public key internally.
- **WHEN:** When integrating Ed25519 libraries whose signing methods accept a precomputed keypair struct or separate public key input.
- **WHY:** Vulnerable versions such as ed25519-dalek 1.0.1 omit keypair consistency checks, letting two signatures over the same message with different public keys expose the private key.
- **PROOF:** MystenLabs/ed25519-unsafe-libs ed25519-chalkias-exploit/README.md (ed25519-dalek 1.0.1 vulnerability exploit) ([source](https://github.com/MystenLabs/ed25519-unsafe-libs/blob/main/ed25519-chalkias-exploit/README.md))

### `CRYPTO-433` — x509_asn1_parsing (`SCAR-S2` · `CODE-PROVABLE:exploit_poc_repro` · `STPA:WRONG-REGIME`)
- **DON'T:** NEVER treat a single strict X.509 parser's success or failure as an atomic guarantee that the inner public key is standards-compliant and extractable.
- **WHEN:** When parsing real-world X.509 certificates with invalid version fields, explicit NULL ECDSA parameters, or unusual SubjectPublicKeyInfo blocks.
- **WHY:** Strict ASN.1 libraries reject malformed version fields or ECDSA NULL parameters while lenient ones accept them, and some certificates load cleanly yet fail when extracting the public key.
- **PROOF:** badkeys tests/test_fallback.py (invalidver.crt, rsa-fido.crt ECDSA NULL param, rootagency.crt pubkey extraction failure) ([source](https://github.com/badkeys/badkeys/blob/main/tests/test_fallback.py))

### `CRYPTO-485` — pairing_blind_signatures (`SCAR-S2` · `CODE-PROVABLE:crypto_poc_script` · `STPA:OMITTED`)
- **DON'T:** DO NOT aggregate partial Pointcheval-Sanders or Coconut signatures without validating every share and rejecting identity or malformed curve elements
- **WHEN:** Implementing threshold blind credentials or offline eCash using Coconut and Pointcheval-Sanders pairings
- **WHY:** Skipping per-share verification or identity-point checks before pairing aggregation lets malicious signers or users forge valid aggregated eCash credentials without threshold quorum authorization.
- **PROOF:** Cure53 Nym audit (July 2024) reported Critical findings NYM-01-009, NYM-01-014, NYM-01-033, and NYM-01-042 for Coconut EC signature bypasses and Pointcheval-Sanders aggregation forgery. ([source](https://cure53.de/audit-report_nym.pdf))

### `CRYPTO-486` — pgp_armor_parsing (`SCAR-S2` · `CODE-PROVABLE:crypto_poc_script` · `STPA:OMITTED`)
- **DON'T:** NEVER trust cleartext PGP ASCII armor headers or ignore signature verification error states when framing signed payload boundaries
- **WHEN:** Parsing OpenPGP ASCII-armored cleartext signed messages and RSA PKCS#1 v1.5 padding wrappers
- **WHY:** Ambiguous armor header framing lets attackers prepend or inject unverified cleartext inside the displayed message body while the underlying cryptographic check validates only a subset.
- **PROOF:** Cure53 OpenPGP.js audit documented Critical flaws including cleartext spoofing via armor header parsing, missing signature/error checks, and Math.random() in EME-PKCS1-v1_5 padding. ([source](https://github.com/openpgpjs/openpgpjs/wiki/Cure53-security-audit))

### `CRYPTO-493` — jce_rsa_pss (`SCAR-S2` · `CODE-PROVABLE:crypto_poc_script` · `STPA:OMITTED`)
- **DON'T:** NEVER rely on implicit compound RSA-PSS algorithm names like SHA512withRSA/PSS instead of RSASSA-PSS with an explicit PSSParameterSpec.
- **WHEN:** Configuring RSASSA-PSS signing or verification in Java JCA across OpenJDK and third-party security providers.
- **WHY:** OpenJDK rejects compound PSS names entirely, while providers that support them bind implicit parameters inconsistently—for example BouncyCastle 1.71 maps SHA512withRSA/PSS to SHA384 with MGF1-SHA512 and salt length 64 instead of SHA512, breaking interoperability and altering security parameters.
- **PROOF:** RSASSA-PSS compatibility table and OpenJDK PSSParameterSpec guidance in doc/rsa.md showing BouncyCastle 1.71 mapping SHA512withRSA/PSS to SHA384, MGF1-SHA512, 64 vs Conscrypt SHA512, MGF1-SHA512, 64. ([source](https://github.com/C2SP/wycheproof/blob/main/doc/rsa.md))

### `CRYPTO-494` — rsa_signature_verification (`SCAR-S2` · `CODE-PROVABLE:crypto_poc_script` · `STPA:WRONG-REGIME`)
- **DON'T:** NEVER verify RSA PKCS #1 v1.5 or RSA-PSS signatures by parsing and stripping decoded padding from s^e mod n.
- **WHEN:** Implementing RSA signature verification, particularly when public keys may use small public exponents such as e = 3.
- **WHY:** Parser-based verification frequently omits strict structural or trailing-byte checks (such as RFC 8017 Section 9.1.2 step 10 in PSS or exact padding validation in PKCS #1 v1.5), allowing attackers to craft forged signatures whose s^e mod n value contains valid-looking prefixes and trailing garbage.
- **PROOF:** Countermeasures and Potential problems sections in doc/rsa.md recommending PKCS#1 v2.2 Section 8.2.2 padding reconstruction and citing RFC 8017 Section 9.1.2 step 10 omissions enabling e=3 signature forgeries. ([source](https://github.com/C2SP/wycheproof/blob/main/doc/rsa.md))

### `CRYPTO-495` — rsa_signature_verification (`SCAR-S2` · `CODE-PROVABLE:crypto_poc_script` · `STPA:OMITTED`)
- **DON'T:** NEVER allow an RSA signature verifier to select or trust the hash algorithm solely from unauthenticated bytes inside the signature payload.
- **WHEN:** Verifying RSA PKCS #1 v1.5 or parameterized signatures where an ASN.1 DigestInfo or parameter block names a hash OID.
- **WHY:** If the verifier does not determine the hash algorithm in an authentic manner (pinned by key or protocol policy), an attacker can substitute a weak hash OID such as MD5 or SHA-1 inside the signature and mount preimage attacks against that weak hash even though the signer never used it.
- **PROOF:** RSA signature verification warning in doc/rsa.md: "If the hash algorithm is not determined by in an authentic manner then preimage attacks against weak hashes are possible, even if the hashes are not used by the signer." ([source](https://github.com/C2SP/wycheproof/blob/main/doc/rsa.md))

### `CRYPTO-512` — rsa_cryptanalysis (`SCAR-S2` · `CODE-PROVABLE:crypto_poc_script` · `STPA:OVERDONE`)
- **DON'T:** NEVER shrink an RSA private exponent d below N^0.292 (nor rely only on Wiener's N^0.25 bound) for faster signing
- **WHEN:** Tuning RSA key generation parameters for low-power embedded devices by choosing small d and deriving e = d^-1 mod phi(N)
- **WHY:** Lattice-based bivariate small-roots methods break small-d RSA well beyond Wiener's continued-fraction bound of N^0.25 up to N^0.292, and any leaked least-significant bits of p immediately fix corresponding LSBs of q and further widen the vulnerable exponent range.
- **PROOF:** attacks/rsa/boneh_durfee.py applies Herrmann-May modular bivariate Coppersmith small-roots to f(x, y) = x*(A + y) + 2^(-p_lsb_bit_length) mod e to factor N for delta up to ~0.292, accelerated further if LSBs of p are known. ([source](https://github.com/jvdsn/crypto-attacks/blob/master/attacks/rsa/boneh_durfee.py))

### `CRYPTO-514` — rsa_cryptanalysis (`SCAR-S2` · `CODE-PROVABLE:crypto_poc_script` · `STPA:WRONG-REGIME`)
- **DON'T:** NEVER combine slightly close RSA primes (|p - q| <= N^beta) with a moderately reduced private exponent d <= N^delta
- **WHEN:** Auditing RSA variants where primes share MSBs or have bounded difference alongside performance-reduced private exponents
- **WHY:** Two individually non-fatal parameter weaknesses reinforce each other in modular bivariate lattice reduction: smaller |p - q| shrinks the Y bound on (p-q)^2, drastically relaxing the Boneh-Durfee smallness threshold required on d to recover p, q, and d.
- **PROOF:** attacks/rsa/cherkaoui_semmouni.py factors N via Herrmann-May modular bivariate small roots on f(x, y) = x*y - (N-1)^2*x + 1 mod e whenever delta < 2 - sqrt(2*alpha*beta), even when both Fermat and Boneh-Durfee fail individually. ([source](https://github.com/jvdsn/crypto-attacks/blob/master/attacks/rsa/cherkaoui_semmouni.py))

### `CRYPTO-518` — rsa_padding (`SCAR-S2` · `CODE-PROVABLE:crypto_poc_script` · `STPA:WRONG-REGIME`)
- **DON'T:** NEVER encrypt affinely related or low-Hamming-distance-XOR plaintexts under the same RSA key (N, e) with small e
- **WHEN:** Re-encrypting messages with predictable modifications such as incrementing counters, sequence numbers, or bit-flipped retries under small-e RSA
- **WHY:** Two RSA polynomials f1(x)^e - c1 and f2(x)^e - c2 over Z_N[x] share the linear factor (x - m); polynomial GCD over Z_N immediately cancels the unknown secret m without factoring N, even when only a few bits were XOR-flipped between encryptions.
- **PROOF:** attacks/rsa/related_message.py recovers the secret in polynomial time via -fast_polynomial_gcd(f1(x)^e - c1, f2(x)^e - c2).monic()[0] (Franklin-Reiter), and attack_xor breaks m1 = m2 ^ delta in 2^hw(delta) GCD calls. ([source](https://github.com/jvdsn/crypto-attacks/blob/master/attacks/rsa/related_message.py))

### `CRYPTO-542` — elliptic_curve_serialization (`SCAR-S2` · `CODE-PROVABLE:crypto_poc_script` · `STPA:WRONG-REGIME`)
- **DON'T:** NEVER pass standard SEC1 uncompressed elliptic-curve points prefixed with 0x04 directly into micro-ecc signing, ECDH, or verification functions.
- **WHEN:** When interfacing micro-ecc (uECC) firmware with standard X.509, TLS, or SEC1 v2.0 cryptographic tooling.
- **WHY:** Unlike SEC1 v2.0 which prepends a 0x04 uncompressed-point tag byte, micro-ecc expects and outputs raw X||Y coordinates without any 0x04 header; passing a tagged key silently shifts every byte by one and truncates the Y coordinate.
- **PROOF:** firmware/mcu/crypto/micro-ecc/README.md (Point Representation): "uncompressed points are represented in standard format, but without the 0x04 prefix. All functions except uECC_compress() only accept uncompressed points". ([source](https://github.com/newaetech/chipwhisperer/blob/develop/firmware/mcu/crypto/micro-ecc/README.md))

### `CRYPTO-101` — pkcs12_bag_attributes_cli (`SCAR-S2` · `INFORMAL-ONLY` · `STPA:WRONG-REGIME`)
- **DON'T:** DO NOT expect the openssl pkcs12 CLI tool to populate arbitrary PKCS#12 bag attributes beyond friendlyName.
- **WHEN:** When packaging keys and certificates into PKCS#12 bundles that require custom bag attributes via CLI automation.
- **WHY:** Although the PKCS#12 format supports arbitrary attributes on its bags, OpenSSL's pkcs12 command-line utility only supports setting the friendlyName attribute via -name and -caname and provides no option to attach arbitrary bag attributes.
- **PROOF:** openssl/openssl#6684 (PKCS12: allow adding arbitrary bag attributes) ([source](https://github.com/openssl/openssl/issues/6684))

### `CRYPTO-107` — x509_addext_duplicate_basic_constraints (`SCAR-S2` · `INFORMAL-ONLY` · `STPA:WRONG-REGIME`)
- **DON'T:** NEVER combine -addext 'basicConstraints = critical,CA:FALSE' with -addext 'keyUsage = ...,keyCertSign' in openssl req -x509 without inspecting the output.
- **WHEN:** When generating self-signed X.509 certificates on OpenSSL 1.1.1g using -addext CLI flags instead of an extensions config file.
- **WHY:** Using keyCertSign in -addext causes OpenSSL 1.1.1g to implicitly emit a 'Basic Constraints: critical CA:TRUE' extension while also appending the explicit 'CA:FALSE' extension rather than replacing it, yielding an invalid certificate with contradictory Basic Constraints.
- **PROOF:** openssl/openssl#12940 (-addext ends up adding both CA:TRUE and CA:FALSE) ([source](https://github.com/openssl/openssl/issues/12940))

### `CRYPTO-219` — weierstrass_addition_completeness (`SCAR-S2` · `CODE-PROVABLE:crypto_poc_script` · `STPA:OMITTED`)
- **DON'T:** DO NOT rely solely on input point validation to prevent point-at-infinity failures inside incomplete scalar multiplication or blinding routines
- **WHEN:** Implementing constant-time scalar multiplication or coordinate/scalar blinding on Weierstrass curves
- **WHY:** Even when external inputs are valid non-identity points, intermediate scalar-blinding or NAF states can reach P = -Q or identity O, triggering exception or branch leaks in incomplete arithmetic paths.
- **PROOF:** Cryptographic implementation analyses confirm intermediate states in scalar blinding or multi-scalar addition can hit P = -Q or the identity element even for valid inputs. ([source](https://crypto.stackexchange.com/questions/43869/point-at-infinity-and-error-handling))

### `CRYPTO-432` — dnssec_keys (`SCAR-S2` · `CODE-PROVABLE:exploit_poc_repro` · `STPA:WRONG-REGIME`)
- **DON'T:** NEVER assume RSA public exponents in DNSSEC DNSKEY records fit inside fixed 32-bit or 64-bit integer types.
- **WHEN:** When parsing, storing, or auditing RSA DNSKEY records in DNSSEC validators and key-inspection pipelines.
- **WHY:** Valid 4096-bit DNSSEC RSA keys can use multi-thousand-bit public exponents like (1 << 3064) | 1, overflowing fixed-width integers or causing spurious parsing failures.
- **PROOF:** badkeys tests/test_dnssec.py (dnssec-rsa-large-e.dnskey with e = (1 << 3064) | 1) ([source](https://github.com/badkeys/badkeys/blob/main/tests/test_dnssec.py))

### `CRYPTO-457` — pairing_curve_serialization (`SCAR-S2` · `CODE-PROVABLE:crypto_poc_script` · `STPA:BAD-TIMING`)
- **DON'T:** NEVER clear all leading compression/infinity/sign flag bits in a compressed BLS12-381 G1 wrapper before inspecting the point-at-infinity bit (0x40)
- **WHEN:** Writing guest wrappers around underlying BLS12-381 point decompression libraries such as amcl
- **WHY:** Shifting out all three top flag bits while saving only the sign bit (`0x20`) makes the downstream library's `INFINITY_FLAG` branch completely unreachable and misparses the identity point.
- **PROOF:** succinctlabs/sp1#2927 (bls12-381 decompress_pubkey discards 0x40 infinity flag via <<= 3; >>= 3 shift) ([source](https://github.com/succinctlabs/sp1/issues/2927))

### `CRYPTO-479` — solana_secp256k1_validation (`SCAR-S2` · `CODE-PROVABLE:exploit_poc_repro` · `STPA:OMITTED`)
- **DON'T:** DO NOT verify Solana Secp256k1 signatures without binding the signed message and signer to the exact target account and instruction authority
- **WHEN:** Implementing Secp256k1 off-chain signature verification inside Solana SVM Rust programs
- **WHY:** A valid Secp256k1 signature over an unbound payload verifies mathematically on-chain while letting an attacker redirect authority updates or token claims to attacker-controlled Solana accounts.
- **PROOF:** Zellic Audius Solana assessment and Solana Secp256k1 binding research exposed authority-hijack flaws allowing unauthorized changes to claimable token account authorities. ([source](https://github.com/gxh191/Security-Portfolio-Public))

### `CRYPTO-496` — rsa_asn1_parameters (`SCAR-S2` · `CODE-PROVABLE:crypto_poc_script` · `STPA:OMITTED`)
- **DON'T:** NEVER omit hashAlgorithm or maskGenAlgorithm fields in ASN.1 RSASSA-PSS-params or RSAES-OAEP-params assuming modern SHA-256 defaults.
- **WHEN:** Encoding or decoding ASN.1 AlgorithmIdentifier parameters for RSA-PSS or RSA-OAEP per RFC 8017.
- **WHY:** RFC 8017 ASN.1 parameter definitions default hashAlgorithm to sha1 and maskGenAlgorithm to mgf1SHA1 when omitted, which silently downgrades PSS signatures to SHA-1 collision resistance or causes silent parameter mismatches between signers and verifiers.
- **PROOF:** ASN.1 RSASSA-PSS-params and OAEP-params definitions in doc/rsa.md (RFC 8017 Appendix C and A.2: hashAlgorithm [0] DEFAULT sha1, maskGenAlgorithm [1] DEFAULT mgf1SHA1). ([source](https://github.com/C2SP/wycheproof/blob/main/doc/rsa.md))

### `CRYPTO-502` — ec_key_encoding (`SCAR-S2` · `CODE-PROVABLE:crypto_poc_script` · `STPA:OMITTED`)
- **DON'T:** NEVER accept arbitrary explicit EC curve parameters (generator, order, cofactor) from untrusted public keys when named-curve validation is possible.
- **WHEN:** Parsing X.509/ASN.1 or JSON EC public keys in signature verification or key-exchange endpoints.
- **WHY:** Explicit unnamed curve structures allow an attacker to supply custom generator, order, or cofactor values alongside a key, bypassing the algebraic security properties guaranteed only by vetted named curves.
- **PROOF:** EcPublicKey vs EcPublicKeyOnNamedCurve types in doc/types.md contrasting EcUnnamedGroup explicit parameters against EcNamedGroup-only curves. ([source](https://github.com/C2SP/wycheproof/blob/main/doc/types.md))

### `CRYPTO-515` — rsa_cryptanalysis (`SCAR-S2` · `CODE-PROVABLE:crypto_poc_script` · `STPA:WRONG-REGIME`)
- **DON'T:** NEVER deploy Common Prime RSA with reduced private exponent d assuming standard Wiener or Boneh-Durfee thresholds apply
- **WHEN:** Generating or analyzing Common Prime RSA keys (p = 2ga + 1, q = 2gb + 1) with small d or small e = N^(1 - gamma)
- **WHY:** The shared prime structure ties (p-1) and (q-1) to a common factor g, reducing the degree of freedom in ed - 1 and enabling multivariate integer lattice attacks to recover d, p, and q at much larger d bounds than general RSA.
- **PROOF:** attacks/rsa/wiener_attack_common_prime.py uses Jochemsz-May integer multivariate small roots on f(x, y, z) = e^2*x^2 + e*x*(y+z-2) - (y+z-1) - (N-1)*y*z to factor N when delta <= 1/4*(4 + 4*gamma - sqrt(13 + 20*gamma + 4*gamma^2)) for gamma = 1 - log_N(e). ([source](https://github.com/jvdsn/crypto-attacks/blob/master/attacks/rsa/wiener_attack_common_prime.py))

## 4. Network Protocols, TLS/QUIC, X.509, MPC & TSS (`90` walls · `28` Diamond S3)
> **Target / Criterion:** Session Binding, Replay Immunity, Malicious-Majority Safety

### `CRYPTO-193` — threshold_ecdsa_abort (`DIAMOND-S3` · `CODE-PROVABLE:crypto_poc_script` · `STPA:OVERDONE`)
- **DON'T:** NEVER allow a Lindell17 2PC-ECDSA signing service to continue or silently retry subsequent sessions after a signing abort or proof failure
- **WHEN:** Handling failed signature verification or protocol aborts in two-party ECDSA client-server wallets
- **WHY:** Continuing operation after an injected malformed message turns each subsequent abort or success outcome into a single-bit oracle on the counterparty's private share, reconstructing the entire key bit by bit.
- **PROOF:** Fireblocks BitForge CVE-2023-33242 (August 2023) exploited abort-ignoring Lindell17 wallet implementations to extract full ECDSA private keys in roughly 200 to 256 failed signing attempts. ([source](https://www.fireblocks.com/blog/lindell17-abort-vulnerability-technical-report))

### `CRYPTO-195` — threshold_ecdsa_zkp (`DIAMOND-S3` · `CODE-PROVABLE:crypto_poc_script` · `STPA:OMITTED`)
- **DON'T:** NEVER verify composite-order discrete-log-relation proofs (dlnproof) in TSS setups without proving the auxiliary modulus lacks small prime factors
- **WHEN:** Validating Ring-Pedersen or auxiliary composite-modulus zero-knowledge proofs in GG18, GG20, or CGGMP21
- **WHY:** Small prime factors inside the composite group order allow a malicious prover to split the challenge space across small subgroups and forge valid dlnproof transcripts for non-existent discrete logarithms.
- **PROOF:** Verichains TSSHOCK (Black Hat USA 2023) used the c-split attack against composite-order dlnproof checks to forge proofs and extract full MPC keys in 1 to 2 signatures without triggering aborts. ([source](https://hexens.io/blog/mpc-attacks-p1))

### `CRYPTO-196` — cggmp_paillier_blum_zkp (`DIAMOND-S3` · `CODE-PROVABLE:crypto_poc_script` · `STPA:OMITTED`)
- **DON'T:** NEVER implement CGGMP21 Figure 16 Paillier-Blum modulus zero-knowledge proof verification verbatim from the 2021 publication without the CGGMP24 validation fix
- **WHEN:** Verifying Paillier-Blum RSA moduli during distributed key generation or refresh in CGGMP21/CGGMP24 protocols
- **WHY:** A specification-to-proof gap in the 2021 Figure 16 verifier omits a required validation check on the Paillier-Blum proof data, enabling a single corrupt participant to bypass parameter soundness and recover the entire threshold key.
- **PROOF:** DFNS disclosure and CVE-2025-66016 (Nov 2025, CVSS ~9.3) in cggmp21 < v0.6.3 and cggmp24 < v0.7.0-alpha.2 showed a missing check in Figure 16 allowed a single malicious signer to reconstruct the full private key. ([source](https://rustsec.org/advisories/RUSTSEC-2025-0130.html))

### `CRYPTO-197` — threshold_ecdsa_presignatures (`DIAMOND-S3` · `CODE-PROVABLE:crypto_poc_script` · `STPA:WRONG-REGIME`)
- **DON'T:** NEVER apply mutable BIP32 additive key derivation paths onto already-computed threshold ECDSA presignatures without re-randomizing the presignature
- **WHEN:** Serving non-hardened BIP32 HD wallet signatures from pre-computed offline ECDSA presignatures
- **WHY:** Choosing or mutating an additive public key tweak after presignature commitments are already fixed exposes an algebraic cube-root collision surface that degrades unforgeability well below the 128-bit security target.
- **PROOF:** Groth and Shoup (Eurocrypt 2022) proved naive additive derivation with presignatures vulnerable to a cube-root attack; CVE-2025-66017 (Nov 2025) showed Presignature::set_derivation_path dropped security to roughly 85 bits. ([source](https://github.com/advisories/GHSA-8frv-q972-9rq5))

### `CRYPTO-198` — threshold_ecdsa_presignatures (`DIAMOND-S3` · `CODE-PROVABLE:crypto_poc_script` · `STPA:OMITTED`)
- **DON'T:** NEVER issue threshold ECDSA partial signatures from presignatures on raw pre-hashed digests without observing and validating the original unhashed message
- **WHEN:** Exposing a presignature online-signing interface in threshold ECDSA custody engines
- **WHY:** Signing arbitrary externally supplied 32-byte digests breaks the enhanced unforgeability proof assumptions of presignatures, letting a caller craft algebraic challenge digests against fixed R commitments to forge signatures.
- **PROOF:** CVE-2025-66017 (Nov 2025, CVSS ~8.2) in cggmp21 <= v0.6.3 and cggmp24 v0.7.0-alpha.1 revealed Presignature::issue_partial_signature on raw digests enabled signature forgery attacks until patched in cggmp24 v0.7.0-alpha.2. ([source](https://www.cve.org/CVERecord?id=CVE-2025-66017))

### `CRYPTO-199` — threshold_schnorr_concurrency (`DIAMOND-S3` · `CODE-PROVABLE:crypto_poc_script` · `STPA:WRONG-REGIME`)
- **DON'T:** NEVER deploy naive two-round Schnorr multi-signature protocols in concurrent signing environments without cross-commitment nonce binding
- **WHEN:** Allowing multiple 2-round Schnorr or MuSig signing sessions to interleave concurrently across network participants
- **WHY:** An adversary interleaving parallel sessions maps honest nonce commitments and hash challenges to the ROS problem, applying Wagner's k-sum algorithm in sub-exponential time to forge signatures for an attacker-controlled key.
- **PROOF:** Drijvers et al., 'On the Security of Two-Round Multi-Signatures' (IACR ePrint 2018/417, IEEE S&P 2019), broke BCJ, MWLD, CoSi, and original 2-round MuSig via Wagner's k-sum generalized birthday attack. ([source](https://bford.info/pub/sec/two-round-multisig.pdf))

### `CRYPTO-201` — frost_nonce_generation (`DIAMOND-S3` · `CODE-PROVABLE:crypto_poc_script` · `STPA:WRONG-REGIME`)
- **DON'T:** NEVER derive threshold Ed25519 or FROST signing nonces deterministically from the secret share and message as specified in single-party RFC 8032
- **WHEN:** Implementing FROST-Ed25519 or multi-party EdDSA signing compatible with RFC 8032 verification
- **WHY:** A malicious co-signer can initiate two sessions on the exact same message with different peer commitment lists; the honest signer deterministically reuses R_i while group challenge c shifts, immediately solving for s_i.
- **PROOF:** IETF RFC 9591 explicitly forbids RFC 8032 deterministic nonces in FROST-Ed25519 and mandates fresh randomized Round-1 nonces (D_i, E_i) to prevent co-signer share extraction. ([source](https://www.ietf.org/archive/id/draft-irtf-cfrg-frost-13.html))

### `CRYPTO-277` — ssh_binary_packet_protocol (`DIAMOND-S3` · `CODE-PROVABLE:proverif_tamarin` · `STPA:OVERDONE`)
- **DON'T:** NEVER preserve pre-key-exchange packet sequence numbers across NEWKEYS while allowing unauthenticated handshake extensions.
- **WHEN:** Designing or implementing SSH Binary Packet Protocol key exchange with ChaCha20-Poly1305 or CBC-EtM modes.
- **WHY:** Unauthenticated handshake packets such as EXT_INFO can be injected or dropped to shift sequence counters, silently truncating initial encrypted channel messages without triggering MAC failure.
- **PROOF:** Terrapin (CVE-2023-48795; Bäumer, Brinkmann, Schwenk, USENIX Security 2024) affected >70% of scanned SSH servers preferring ChaCha20-Poly1305 or -etm@openssh.com modes; mitigated by kex-strict resetting counters on NEWKEYS. ([source](https://www.usenix.org/conference/usenixsecurity24/presentation/b%C3%A4umer))

### `CRYPTO-279` — tls_cross_protocol_auth (`DIAMOND-S3` · `CODE-PROVABLE:proverif_tamarin` · `STPA:OMITTED`)
- **DON'T:** NEVER reuse TLS wildcard or multi-service certificates across distinct application protocols without strict ALPN and SNI enforcement.
- **WHEN:** Deploying HTTPS alongside non-HTTP TLS services (SMTP, IMAP, FTP) on the same domain or certificate.
- **WHY:** Without application-protocol binding in the TLS handshake, a MitM redirects HTTPS traffic to another service sharing the certificate, bypassing Same-Origin Policy to inject commands or steal cookies.
- **PROOF:** ALPACA (Brinkmann et al., USENIX Security / IACR ePrint 2019/347) demonstrated cross-protocol TLS redirection across HTTPS, SMTP, IMAP, and FTP servers sharing certificates. ([source](https://eprint.iacr.org/2019/347))

### `CRYPTO-317` — differential_privacy_composition (`DIAMOND-S3` · `CODE-PROVABLE:python_math_sim` · `STPA:WRONG-REGIME`)
- **DON'T:** NEVER apply standard Basic or Advanced DP composition theorems when analysts choose per-query epsilon/delta or stopping times adaptively.
- **WHEN:** When building interactive DP query engines or iterative ML pipelines that adjust privacy spend mid-analysis.
- **WHY:** Classical composition assumes fixed pre-committed privacy parameters; conditioning future budgets on prior noisy outputs invalidates privacy-loss bounds.
- **PROOF:** Rogers, Roth, Ullman, Vadhan (2016), "Privacy Odometers and Filters: Pay-as-you-Go Composition"; requires formal privacy filters or odometers. ([source](https://arxiv.org/abs/1605.08294))

### `CRYPTO-339` — dnssec_validation (`DIAMOND-S3` · `CODE-PROVABLE:exploit_poc_repro` · `STPA:OMITTED`)
- **DON'T:** NEVER let DNSSEC validators test all DNSKEY and RRSIG combinations without strict per-answer cryptographic work limits
- **WHEN:** Implementing or operating DNSSEC-validating recursive resolvers under RFC 4033/4034/4035/6840
- **WHY:** A single attacker-controlled zone response packed with many DNSKEY and RRSIG records triggers combinatorial signature verification loops, freezing single-threaded or unbudgeted resolvers globally.
- **PROOF:** ATHENE and ISC BIND 9 advisory (CVE-2023-50387, KeyTrap) showed a single crafted DNS response saturates resolver CPU for minutes to hours across BIND, Unbound, PowerDNS, and Knot before work-limit and thread-offload mitigations. ([source](https://www.isc.org/blogs/2024-bind-security-release/))

### `CRYPTO-341` — tuf_supply_chain (`DIAMOND-S3` · `CODE-PROVABLE:exploit_poc_repro` · `STPA:OMITTED`)
- **DON'T:** NEVER accept unbounded monotonic jumps in TUF snapshot version numbers without upper-bound or recovery policies
- **WHEN:** Designing anti-rollback version tracking in software update frameworks and package managers
- **WHY:** An attacker who compromises an online snapshot role can fast-forward metadata to max-integer so clients reject all subsequent legitimate updates as rollbacks, permanently bricking security patching.
- **PROOF:** The Update Framework (TUF) security specification documents Fast-Forward attacks where setting snapshot version numbers to the maximum representable value permanently locks clients out of all future updates. ([source](https://theupdateframework.io/docs/security/))

### `CRYPTO-344` — symbolic_aead_modeling (`DIAMOND-S3` · `CODE-PROVABLE:proverif_tamarin` · `STPA:OMITTED`)
- **DON'T:** NEVER model AEAD as a key-committing Dolev-Yao black box in Tamarin or ProVerif without multi-key collision equational rules.
- **WHEN:** Verifying message franking, abuse reporting, or key-rotation protocols using AES-GCM or ChaCha20-Poly1305.
- **WHY:** Idealized Dolev-Yao AEAD terms enforce unique key binding, hiding valid ciphertexts that decrypt cleanly to distinct plaintexts under two keys.
- **PROOF:** Cremers et al. (USENIX Security, "Automated Analysis of Protocols that use Authenticated Encryption") added leaky AEAD equational theories in Tamarin to automatically rediscover Facebook Messenger's Invisible Salamanders attack. ([source](https://inria.hal.science/hal-04126116/document))

### `CRYPTO-345` — dolev_yao_algebraic_abstraction (`DIAMOND-S3` · `CODE-PROVABLE:proverif_tamarin` · `STPA:WRONG-REGIME`)
- **DON'T:** NEVER replace XOR masking or sequence-number counters with opaque symmetric encryption or fresh nonces in symbolic protocol proofs.
- **WHEN:** Modeling stateful challenge-response authentication protocols like 5G-AKA in Tamarin or ProVerif.
- **WHY:** Abstracting XOR as black-box encryption erases algebraic cancellation and resynchronization failure branches, hiding linkability and tracking attacks.
- **PROOF:** Basin et al. (ACM CCS 2018, "A Formal Analysis of 5G Authentication") showed prior models abstracting XOR and SQN states missed critical subscriber tracking attacks exposed by faithful stateful Tamarin rules. ([source](https://inria.hal.science/hal-03155483/document))

### `CRYPTO-364` — saml_xml_dsig (`DIAMOND-S3` · `CODE-PROVABLE:exploit_poc_repro` · `STPA:BAD-TIMING`)
- **DON'T:** NEVER extract SAML NameID or attribute text using DOM APIs that halt at comment nodes without prior canonicalization.
- **WHEN:** Parsing XML element text inside signed SAML assertions where XMLDSig uses C14N without comments.
- **WHY:** Canonical XML strips comment nodes before signature verification, so inserting an XML comment inside a NameID preserves the IdP signature while DOM text-node readers truncate everything after the comment, authenticating an attacker as the prefix user.
- **PROOF:** Duo Labs (2018) disclosed CVE-2017-11427 in OneLogin python-saml (<= 2.3.0) and CVE-2018-7340 in Duo Network Gateway (< 1.2.10), enabling authentication bypass via XML comment truncation. ([source](https://duo.com/learn/psa/duo-psa-2017-003))

### `CRYPTO-365` — oauth2_formal_security (`DIAMOND-S3` · `CODE-PROVABLE:proverif_tamarin` · `STPA:OMITTED`)
- **DON'T:** NEVER omit server-side issuer binding and RFC 9207 iss verification on OAuth2 clients supporting multiple Identity Providers.
- **WHEN:** Integrating multiple OAuth2 or OIDC authorization servers where at least one IdP may be compromised or untrusted.
- **WHY:** An attacker manipulates initial session state to trick the client into sending an authorization code minted by an honest IdP to a malicious IdP's token endpoint, silently leaking the honest authorization code or tokens without breaking individual message checks.
- **PROOF:** Fett, Kuesters, and Schmitz (2016 formal OAuth 2.0 analysis) discovered the IdP Mix-Up Attack across OAuth 2.0/OIDC; IETF RFC 9207 standardized the mandatory authorization response iss parameter to mitigate it. ([source](https://arxiv.org/abs/1601.01229))

### `CRYPTO-366` — oauth2_formal_security (`DIAMOND-S3` · `CODE-PROVABLE:proverif_tamarin` · `STPA:OMITTED`)
- **DON'T:** DO NOT enable PKCE conditionally only when code_challenge is present in the OAuth2 authorization request.
- **WHEN:** Designing or configuring OAuth2 Authorization Server endpoints supporting both legacy clients and PKCE-enabled clients.
- **WHY:** An active network or browser attacker strips code_challenge and code_challenge_method from the front-channel authorization request; if the server treats PKCE as opt-in, it issues an unbound authorization code redeemable without code_verifier, completely neutralizing PKCE.
- **PROOF:** IETF RFC 9700 (OAuth 2.0 Security Best Current Practice) documents the PKCE Downgrade Attack, requiring Authorization Servers to reject token requests supplying code_verifier if no code_challenge was bound during authorization. ([source](https://datatracker.ietf.org/doc/html/draft-ietf-oauth-security-topics-25))

### `CRYPTO-391` — ai_watermarking (`DIAMOND-S3` · `CODE-PROVABLE:ml_eval_repro` · `STPA:WRONG-REGIME`)
- **DON'T:** NEVER equate statistical indistinguishability of latent diffusion watermarks with resistance to adversarial watermark removal.
- **WHEN:** Designing undetectable initial-noise latent watermarks (e.g., Gaussian Shading or PRC-based schemes) for diffusion models.
- **WHY:** Even when watermarked latents are computationally indistinguishable from standard Gaussian noise, the sign/magnitude structure of the recovered latent leaks which coordinates lie closest to codeword bit-flip boundaries; perturbing only the smallest-magnitude dimensions flips the codeword with minimal image distortion.
- **PROOF:** Lee et al. (arXiv:2509.11745, 2025) demonstrated that pseudorandom error-correcting code (PRC) watermarks leak decision-boundary geometry from latent coordinates, enabling targeted perturbations that strip watermarks with up to 15x less distortion than white-noise attacks. ([source](https://arxiv.org/abs/2509.11745))

### `CRYPTO-404` — ballot_malleability_privacy (`DIAMOND-S3` · `CODE-PROVABLE:proverif_tamarin` · `STPA:OMITTED`)
- **DON'T:** NEVER accept replayed or homomorphically derived ElGamal ciphertexts on a public bulletin board without enforcing ballot independence and duplicate weeding
- **WHEN:** Validating incoming encrypted ballots in homomorphic-tallying or mixnet-based elections using ElGamal encryption
- **WHY:** Because ElGamal is malleable and homomorphic, an adversary re-submitting a copied or transformed ciphertext under a corrupted voter identity forces the tally or mixnet output to correlate with a target voter's secret choice.
- **PROOF:** Cortier and Smyth (CSF 2011 / ePrint 2010/625, "Attacking and Fixing Helios") demonstrated ballot-replay and malleability privacy attacks against Helios 2.0 and 3.0, leaking abstentions and blank votes when duplicate or related ballots were accepted. ([source](https://publications.bensmyth.com/2012-further-ballot-secrecy-attacks-in-Helios/Smyth12a-attacking-Helios.pdf))

### `CRYPTO-405` — ballot_malleability_privacy (`DIAMOND-S3` · `CODE-PROVABLE:proverif_tamarin` · `STPA:WRONG-REGIME`)
- **DON'T:** NEVER rely on mixnet anonymization alone to protect vote privacy when voters' encrypted ballots remain malleable or lack non-malleable NIZK binding
- **WHEN:** Designing decryption-mixnet e-voting protocols where encrypted ballots are posted publicly before mixing
- **WHY:** Even when a verifiable mixnet hides permutation order, an adversary injecting malleated ciphertexts algebraically tied to a victim's ciphertext can correlate shifted decrypted outputs post-mix to infer the victim's vote.
- **PROOF:** Müller ("Breaking and Fixing Vote Privacy of the Estonian E-Voting Protocol IVXV") showed that ElGamal malleability in Estonia's Verificatum-backed IVXV protocol enabled shifting and encoding attacks violating vote privacy. ([source](https://orbilu.uni.lu/bitstream/10993/49442/1/main.pdf))

### `CRYPTO-434` — x509_name_constraints (`DIAMOND-S3` · `CODE-PROVABLE:exploit_poc_repro` · `STPA:WRONG-REGIME`)
- **DON'T:** NEVER treat an all-zero subnet mask (0.0.0.0/0 or ::/0) in X.509 excluded_subtrees as an empty/no-op mask instead of matching every IP address in that family.
- **WHEN:** Implementing or auditing RFC 5280 iPAddress Name Constraints enforcement for technically constrained sub-CAs.
- **WHY:** CA/B Forum Baseline Requirements §7.1.2.5.2 mandate 0.0.0.0/0 and ::/0 exclusions to forbid a sub-CA from issuing IP certificates; treating a zero mask as matching nothing silently disables the exclusion and lets a constrained sub-CA issue valid certs for arbitrary IPs.
- **PROOF:** RUSTSEC-2026-0312 (GHSA-39mm-4q6x-3vrx) in x509-validator commit da661f8 ([source](https://github.com/rustsec/advisory-db/blob/main/crates/x509-validator/RUSTSEC-2026-0312.md))

### `CRYPTO-435` — x509_name_constraints (`DIAMOND-S3` · `CODE-PROVABLE:exploit_poc_repro` · `STPA:WRONG-REGIME`)
- **DON'T:** NEVER assume a permitted_subtrees constraint on dNSName implicitly blocks iPAddress SANs on certificates issued by that CA.
- **WHEN:** Evaluating or designing X.509 Name Constraints policies for domain-restricted intermediate CAs.
- **WHY:** In RFC 5280, permitted_subtrees only constrain matching GeneralName forms; an issuer restricted to specific dNSName suffixes remains unconstrained for iPAddress SANs unless iPAddress is explicitly excluded.
- **PROOF:** RUSTSEC-2026-0312 (GHSA-39mm-4q6x-3vrx) in x509-validator ([source](https://github.com/rustsec/advisory-db/blob/main/crates/x509-validator/RUSTSEC-2026-0312.md))

### `CRYPTO-472` — tls_session_resumption (`DIAMOND-S3` · `CODE-PROVABLE:exploit_poc_repro` · `STPA:OMITTED`)
- **DON'T:** NEVER omit any peer-acceptance parameter—such as require_client_certificate, non-first CAs in a trust bundle, or SAN matchers—from the server TLS session-context ID digest.
- **WHEN:** Supporting TLS 1.2/1.3 stateless session ticket resumption across dynamic config reloads or across listeners sharing ticket encryption keys.
- **WHY:** Clients that obtained a session ticket under an optional-cert or broader-CA configuration can resume that ticket after the policy tightens to mandatory mTLS or narrower SANs, bypassing client authentication completely.
- **PROOF:** envoyproxy/envoy GHSA-cgpp-6xcr-2533 ([source](https://github.com/envoyproxy/envoy/security/advisories/GHSA-cgpp-6xcr-2533))

### `CRYPTO-473` — bft_fork_choice_finality (`DIAMOND-S3` · `CODE-PROVABLE:tla_dst_chaos` · `STPA:OMITTED`)
- **DON'T:** NEVER inherit a parent block's unrealized justified or finalized checkpoint into a same-epoch child block's fork-choice state without subtracting votes of validators slashed inside that child block.
- **WHEN:** Evaluating fork-choice unrealized justification near the 2/3 supermajority threshold for blocks that contain proposer or attester slashings.
- **WHY:** A proposer near the 2/3 boundary can include self-slashings that drop honest justification below 2/3 while fork choice falsely assumes the parent's pre-slashing checkpoint remains justified, temporarily splitting or stalling finality.
- **PROOF:** sigp/lighthouse GHSA-v927-8q6p-vjx2 ([source](https://github.com/sigp/lighthouse/security/advisories/GHSA-v927-8q6p-vjx2))

### `CRYPTO-051` — iot_offline_local_connectivity_compliance (`DIAMOND-S3` · `INFORMAL-ONLY` · `STPA:OMITTED`)
- **DON'T:** DO NOT omit default offline local-network control in consumer IoT protocols solely to eliminate local attack surfaces, as doing so violates ENISA and NIST safety and reliability mandates.
- **WHEN:** When architecting consumer IoT communication protocols subject to ENISA or NIST safety and availability guidelines.
- **WHY:** Removing local communication makes device operation wholly dependent on cloud reachability; when internet or cloud connectivity drops, devices fail to function, breaking ENISA and NIST reliability and safety requirements instead of properly securing the local protocol.
- **PROOF:** "Is Your Kettle Smarter Than a Hacker? A Scalable Tool for Assessing Replay Attack Vulnerabilities on Consumer IoT Devices" found 51% of surveyed commercial IoT devices lack local connectivity entirely, rendering them non-compliant with ENISA/NIST offline reliability guidelines. ([source](http://arxiv.org/abs/2401.12184v2))

### `CRYPTO-108` — tls13_post_handshake_session_tickets (`DIAMOND-S3` · `INFORMAL-ONLY` · `STPA:WRONG-REGIME`)
- **DON'T:** DO NOT implement unidirectional client-to-server protocols over OpenSSL 1.1.1 TLS 1.3 where the client never calls SSL_read.
- **WHEN:** When a TLS 1.3 client connects, writes data, and closes without ever calling SSL_read against an OpenSSL 1.1.1 server (e.g., via memory BIOs).
- **WHY:** An OpenSSL 1.1.1 server in TLS 1.3 mode automatically transmits post-handshake session tickets after the handshake even if the application never sends server data; because the client never reads these server bytes, the connection enters the unsafe TCP teardown pattern where an arbitrary amount of client-sent data can be lost.
- **PROOF:** openssl/openssl#7948 (OpenSSL 1.1.1 TLS 1.3 session tickets; python-trio/trio#819; refs #6342, #6904, #6944) ([source](https://github.com/openssl/openssl/issues/7948))

### `CRYPTO-109` — tls_sni_context_switching (`DIAMOND-S3` · `INFORMAL-ONLY` · `STPA:BAD-TIMING`)
- **DON'T:** DO NOT call SSL_set_SSL_CTX during SNI hostname negotiation if post-SNI TLS extensions (such as Certificate Transparency) must inspect ClientHello support.
- **WHEN:** When an OpenSSL server switches SSL_CTX via SSL_set_SSL_CTX inside an SNI callback (e.g., nginx virtual host selection) and later negotiates TLS extensions checked against ClientHello.
- **WHY:** SSL_set_SSL_CTX replaces ssl->cert (ssl/ssl_lib.c), which also stores the ClientHello extension list in ssl->cert->cli_ext; overwriting ssl->cert erases cli_ext so subsequent extension checks in ssl/t1_ext.c find no client support and fail to negotiate post-SNI extensions like Certificate Transparency.
- **PROOF:** openssl/openssl#2180 ("Calling SSL_set_SSL_CTX loses supported client TLS extensions"), citing nginx ngx_http_request.c SNI switching and Certificate Transparency failure in grahamedgecombe/nginx-ct#13. ([source](https://github.com/openssl/openssl/issues/2180))

### `CRYPTO-475` — paillier_threshold_ecdsa (`DIAMOND-S3` · `CODE-PROVABLE:crypto_poc_script` · `STPA:OMITTED`)
- **DON'T:** DO NOT accept peer Paillier public keys in threshold ECDSA without verifying zero-knowledge proofs of safe-prime and modulus well-formedness
- **WHEN:** Building or integrating Paillier-based multiplicative-to-additive TSS protocols such as GG18, GG20, or CGGMP21
- **WHY:** A malicious participant can supply a malformed Paillier modulus with small factors or invalid order that passes honest decryption checks while leaking bits of peers' secret signing shares during signing.
- **PROOF:** Trail of Bits GG18/GG20 Paillier research and Kudelski Security TSS audits established that missing ZK modulus/key-generation proofs let malicious peers leak secret shares or lambda across rounds. ([source](https://blog.trailofbits.com/2023/09/20/dont-overextend-your-oblivious-transfer/))

### `CRYPTO-037` — secure_aggregation_vs_he (`SCAR-S2` · `CODE-PROVABLE:ml_eval_repro` · `STPA:WRONG-REGIME`)
- **DON'T:** Do not use Homomorphic Encryption (HE) as the gradient-protection mechanism in Vertical Federated Learning when state-of-the-art Secure Aggregation modules satisfy the security requirements.
- **WHEN:** Designing cross-organization Vertical Federated Learning systems (e.g., financial fraud detection or disease detection) where data points are split across participants and training throughput matters.
- **WHY:** Homomorphic Encryption imposes a 910× to 38,000× runtime slowdown over Secure Aggregation without improving model training performance, creating severe computational bottlenecks in iterative VFL gradient exchange.
- **PROOF:** arXiv:2305.11236v1 ('Efficient Vertical Federated Learning with Secure Aggregation') empirically showed that VFL with Secure Aggregation matches training performance while achieving a 9.1e2 to 3.8e4 speedup compared to Homomorphic Encryption. ([source](http://arxiv.org/abs/2305.11236v1))

### `CRYPTO-064` — fairness_mia_disparity (`SCAR-S2` · `CODE-PROVABLE:ml_eval_repro` · `STPA:WRONG-REGIME`)
- **DON'T:** NEVER rely on algorithmic fairness constraints as a general defense against disparate membership inference vulnerability across population subgroups.
- **WHEN:** Training ML models on subgroup-partitioned data where privacy adversaries are not restricted to narrow adversary classes.
- **WHY:** Theoretical connections between disparate vulnerability and algorithmic fairness establish that fairness can only prevent disparate MIA vulnerability against limited classes of adversaries, whereas preventing MIAs on average and across subgroups requires distributional generalization conditions.
- **PROOF:** Disparate Vulnerability to Membership Inference Attacks (theoretical derivation connecting disparate MIA vulnerability to algorithmic fairness and distributional generalization) ([source](http://arxiv.org/abs/1906.00389v4))

### `CRYPTO-074` — cert_pinning_unpinned_chain_bypass (`SCAR-S2` · `CODE-PROVABLE:exploit_poc_repro` · `STPA:OMITTED`)
- **DON'T:** NEVER accept an alternate certificate chain ending in an unpinned trusted CA when certificate pinning is enforced.
- **WHEN:** When verifying pinned TLS endpoints or evaluating custom X.509 trust chains in client libraries.
- **WHY:** If pinning checks only match the leaf or fail to constrain the validated path, an attacker presenting a different trusted CA chain bypasses the pin and impersonates the host.
- **PROOF:** CWE-296; CVE-2016-2402 (certificate pinning bypass via alternate trusted CA chain) ([source](https://cwe.mitre.org/data/definitions/296.html))

### `CRYPTO-076` — tls_missing_hostname_verification (`SCAR-S2` · `CODE-PROVABLE:exploit_poc_repro` · `STPA:OMITTED`)
- **DON'T:** NEVER accept a valid CA-signed X.509 certificate without verifying that its CN or SAN matches the target hostname.
- **WHEN:** When establishing TLS connections from mobile, banking, or document-handling clients to remote servers.
- **WHY:** Chain validity alone only proves the certificate was issued to some domain; omitting hostname matching lets any holder of an unrelated valid certificate impersonate the target service.
- **PROOF:** CWE-297; CVE-2012-5810 (mobile banking app), CVE-2012-5811 (mobile printing app), CVE-2012-5807 (electronic checking software) ([source](https://cwe.mitre.org/data/definitions/297.html))

### `CRYPTO-093` — predictable_protocol_sequence_allocation (`SCAR-S2` · `CODE-PROVABLE:exploit_poc_repro` · `STPA:WRONG-REGIME`)
- **DON'T:** NEVER allocate TCP initial sequence numbers or listening ports sequentially or predictably from prior values.
- **WHEN:** Establishing network transport sessions or binding stateful firewall/socket connections.
- **WHY:** When exact next values are derivable from prior observed traffic, off-path attackers can calculate future sequence numbers or ports to spoof connections without seeing replies.
- **PROOF:** CWE-342; CVE-2002-1463 (predictable firewall ISNs), CVE-1999-0074 (sequential TCP ports), CVE-1999-0077 (predictable TCP sequence numbers) ([source](https://cwe.mitre.org/data/definitions/342.html))

### `CRYPTO-192` — threshold_ecdsa_paillier (`SCAR-S2` · `CODE-PROVABLE:crypto_poc_script` · `STPA:OMITTED`)
- **DON'T:** NEVER accept an unverified Paillier modulus N in GG18 or GG20 threshold ECDSA without zero-knowledge proofs of biprimality and absence of small prime factors
- **WHEN:** During key generation or auxiliary parameter setup in Paillier-based Multiplicative-to-Additive (MtA) threshold ECDSA protocols
- **WHY:** A malicious co-signer injecting small prime factors into their Paillier modulus N exploits arithmetic modulo those small factors during MtA decryption responses to leak bits of honest parties' secret key shares across signing rounds.
- **PROOF:** Fireblocks BitForge CVE-2023-33241 (August 2023) demonstrated full ECDSA master key extraction across GG18/GG20 implementations (including Coinbase WaaS, Binance, and ZenGo) in 16 signatures to 1 billion attempts depending on factor size. ([source](https://www.fireblocks.com/blog/gg18-and-gg20-paillier-key-vulnerability-technical-report))

### `CRYPTO-194` — threshold_ecdsa_mta (`SCAR-S2` · `CODE-PROVABLE:crypto_poc_script` · `STPA:OMITTED`)
- **DON'T:** NEVER omit zero-knowledge range proofs on Paillier-encrypted shares during GG18 or GG20 Multiplicative-to-Additive (MtA) conversion for throughput optimization
- **WHEN:** Executing MtA share conversion steps between co-signers in threshold ECDSA signing sessions
- **WHY:** Without range proofs constraining plaintext Paillier operands, an attacker supplies oversized values that overflow or bias the residue classes modulo the curve order, directly exposing honest signers' secret shares.
- **PROOF:** Tymokhanov and Shlomovits, 'Alpha-Rays: Key Extraction Attacks on Threshold ECDSA Implementations' (IACR ePrint 2021/1621), demonstrated complete key extraction against production GG18/GG20 libraries within a few signatures. ([source](https://scholar.google.com/citations?user=RuLH8tgAAAAJ&hl=en))

### `CRYPTO-200` — frost_binding_factor (`SCAR-S2` · `CODE-PROVABLE:crypto_poc_script` · `STPA:OMITTED`)
- **DON'T:** NEVER omit any signer's nonce commitment pair, the message, or the group public key when computing FROST binding factors rho_i
- **WHEN:** Deriving per-participant linear combination weights rho_i in Round 2 of FROST threshold Schnorr signing
- **WHY:** Excluding any peer's commitment or the message from rho_i lets a malicious coordinator adaptively reshape the group nonce R after observing honest Round-1 commitments, reopening concurrent ROS forgery.
- **PROOF:** Komlo & Goldberg (IACR ePrint 2020/852) and IETF RFC 9591 mandate rho_i = H_non(i, PK, m, S_com) over the complete commitment list, message, and group public key to defeat Wagner/ROS concurrency attacks. ([source](https://www.rfc-editor.org/info/rfc9591/))

### `CRYPTO-203` — dkg_vss_distribution_bias (`SCAR-S2` · `CODE-PROVABLE:crypto_poc_script` · `STPA:WRONG-REGIME`)
- **DON'T:** NEVER rely on raw Pedersen DKG (revealing Feldman commitments in Round 1) when an adversary can observe Round-1 commitments before Round-2 complaints
- **WHEN:** Executing discrete-log Distributed Key Generation with threshold t dishonest or colluding participants
- **WHY:** Inspecting honest Round-1 public key shares lets an adversary selectively trigger Round-2 complaints or aborts to disqualify specific contributions, skewing the final joint public key away from uniform randomness.
- **PROOF:** Gennaro, Jarecki, Krawczyk, and Rabin (GJKR, J. Cryptology 2007) proved Pedersen's 1991 DKG permits active adversaries to bias the generated key distribution and fixed it by deferring Feldman commitments until after qualification. ([source](https://www.semanticscholar.org/paper/Secure-Distributed-Key-Generation-for-Discrete-Log-Gennaro-Jarecki/bf9e630c13f570e2df05b6dcce3ea987015af7c3))

### `CRYPTO-207` — frost_dkg_rogue_key (`SCAR-S2` · `CODE-PROVABLE:crypto_poc_script` · `STPA:OMITTED`)
- **DON'T:** NEVER execute a FROST Round-1 distributed key generation without requiring each participant to attach a zero-knowledge PoK of their constant polynomial term a_{i0}
- **WHEN:** Collecting Round-1 Feldman polynomial commitments during FROST Distributed Key Generation
- **WHY:** Without a PoK proving knowledge of a_{i0}, an adaptive adversary observing honest commitments sets A_{i0} = PK_target - sum(A_{j0}), cancelling honest participants' key shares and seizing control of the joint key.
- **PROOF:** FROST (IACR ePrint 2020/852) and RFC 9591 PedPop DKG require a Schnorr proof of knowledge of each party's constant term a_{i0} in Round 1 specifically to prevent rogue-key cancellation. ([source](https://www.spark.money/research/frost-threshold-signatures-explained))

### `CRYPTO-278` — ssh_state_machine (`SCAR-S2` · `CODE-PROVABLE:proverif_tamarin` · `STPA:BAD-TIMING`)
- **DON'T:** NEVER allow unauthenticated state-transition messages or out-of-order extension packets before strict key-exchange completion.
- **WHEN:** Implementing SSH transport and user-authentication state machines handling optional pre-NEWKEYS or post-NEWKEYS control messages.
- **WHY:** Permissive state machines combined with sequence-number prefix truncation allow attackers to drop or reorder early channel messages, enabling authentication redirection or session hijacking.
- **PROOF:** Bäumer et al. (USENIX Security 2024, CVE-2023-48795) showed prefix truncation combined with state-machine flaws (e.g., AsyncSSH) enables login redirection and session hijacking; kex-strict enforces strict packet ordering. ([source](https://terrapin-attack.com/))

### `CRYPTO-280` — tls_channel_binding_resumption (`SCAR-S2` · `CODE-PROVABLE:proverif_tamarin` · `STPA:OMITTED`)
- **DON'T:** NEVER derive a TLS master secret or channel binding without binding the full handshake transcript including peer identities.
- **WHEN:** Supporting TLS 1.2 or earlier session resumption, renegotiation, or tls-unique channel bindings with client certificates.
- **WHY:** Chaining three handshakes lets a MitM synchronize identical master secrets across separate client-attacker and attacker-server connections, breaking tls-unique bindings and enabling impersonation.
- **PROOF:** Triple Handshake (CVE-2014-1295; Bhargavan et al., IEEE S&P) broke TLS 1.2 resumption and tls-unique channel bindings across distinct connections until mitigated by Extended Master Secret and TLS 1.3. ([source](https://www.ieee-security.org/TC/SP2014/papers/TripleHandshakesandCookieCutters_c_BreakingandFixingAuthenticationoverTLS.pdf))

### `CRYPTO-281` — matrix_olm_megolm_binding (`SCAR-S2` · `CODE-PROVABLE:proverif_tamarin` · `STPA:OMITTED`)
- **DON'T:** NEVER accept group sender-key sessions outside a cryptographically authenticated and domain-separated pairwise channel.
- **WHEN:** Designing federated E2EE group messaging where a semi-trusted server relays key-sharing messages between devices.
- **WHY:** Missing domain separation and weak channel binding let a malicious homeserver mount protocol-confusion attacks, tricking clients into accepting forged sessions without user-visible warnings.
- **PROOF:** Albrecht, Celi, Dowling, and Jones (IEEE S&P 2023 / IACR ePrint 2023/485) demonstrated practical Olm/Megolm protocol confusion breaking confidentiality and integrity despite device verification. ([source](https://nebuchadnezzar-megolm.github.io/))

### `CRYPTO-283` — signal_pqxdh_kem_binding (`SCAR-S2` · `CODE-PROVABLE:proverif_tamarin` · `STPA:OMITTED`)
- **DON'T:** NEVER reuse or re-encapsulate KEM prekey contexts across sessions without binding peer identities and ciphertexts into the key derivation.
- **WHEN:** Composing post-quantum KEM prekeys into multi-user asynchronous authenticated key exchange.
- **WHY:** Unbound KEM re-encapsulation under multi-user concurrency violates session independence and enables cross-session key-confusion attacks.
- **PROOF:** Formal CryptoVerif and ProVerif verification of PQXDH (Bhargavan, Jacomme, Kiefer, Schmidt) exposed multi-user KEM re-encapsulation vulnerabilities requiring Signal specification revisions. ([source](https://pereq.eu/blog/pqxdh/))

### `CRYPTO-284` — signal_double_ratchet_dos (`SCAR-S2` · `CODE-PROVABLE:exploit_poc_repro` · `STPA:OMITTED`)
- **DON'T:** NEVER step a symmetric Double Ratchet chain to derive skipped message keys without enforcing a strict MAX_SKIP bound before state mutation.
- **WHEN:** Processing out-of-order message sequence numbers in Signal, WhatsApp, or OMEMO Double Ratchet receivers.
- **WHY:** A forged header carrying a huge message index (such as 2^32) forces iterative KDF execution and unbounded key-cache allocation, causing immediate CPU and memory exhaustion.
- **PROOF:** Double Ratchet and OMEMO specifications mandate an upper bound MAX_SKIP (commonly ~1000) to prevent CPU/storage DoS from crafted message-number jumps up to 2^32. ([source](https://xmpp.org/extensions/xep-0384.html))

### `CRYPTO-285` — signal_double_ratchet_pcs (`SCAR-S2` · `CODE-PROVABLE:proverif_tamarin` · `STPA:WRONG-REGIME`)
- **DON'T:** NEVER assume symmetric-key KDF ratcheting alone restores Post-Compromise Security after an ephemeral state compromise.
- **WHEN:** Evaluating compromise recovery bounds in unidirectional or low-interaction Double Ratchet message streams.
- **WHY:** Symmetric KDF steps only guarantee Forward Secrecy for past ciphertexts; an adversary holding the current chain key computes all future keys until a Diffie-Hellman ratchet step occurs.
- **PROOF:** Foundational Double Ratchet proofs (Cohn-Gordon et al.; Alwen, Coretti, and Dodis, IACR) establish that Post-Compromise Security healing strictly requires fresh Diffie-Hellman ratchet steps. ([source](https://eprint.iacr.org/2022/355))

### `CRYPTO-286` — mls_treekem_concurrency (`SCAR-S2` · `CODE-PROVABLE:proverif_tamarin` · `STPA:OMITTED`)
- **DON'T:** NEVER allow unsequenced concurrent TreeKEM commits or unmerged-leaf state transitions without strict epoch-consistency checks.
- **WHEN:** Operating Continuous Group Key Agreement (CGKA) in MLS (RFC 9420) under a potentially malicious delivery service and compromised insiders.
- **WHY:** Conflicting commits or withheld path updates from a malicious insider fork the ratchet tree view and leave nodes desynchronized, breaking group state consistency and authentication.
- **PROOF:** Alwen, Jost, and Mularczyk (On the Insider Security of MLS, CRYPTO 2022 / ePrint 2020/1327) proved malicious insiders with network control can exploit concurrent TreeKEM updates to induce state forks and desynchronization. ([source](https://eprint.iacr.org/2020/1327.pdf))

### `CRYPTO-287` — mls_insider_pcs_recovery (`SCAR-S2` · `CODE-PROVABLE:proverif_tamarin` · `STPA:WRONG-REGIME`)
- **DON'T:** NEVER assume an honest member's leaf update heals group confidentiality while an active insider can manipulate commit ordering or tree splits.
- **WHEN:** Reasoning about Post-Compromise Security recovery guarantees in large asynchronous MLS groups.
- **WHY:** An active insider controlling delivery can steer tree splits or inject adversarial key material so healing updates fail to propagate across the whole ratchet tree.
- **PROOF:** On the Insider Security of MLS (Alwen, Jost, Mularczyk, CRYPTO 2022 / ePrint 2020/1327) showed active insiders can subvert or delay TreeKEM Post-Compromise Security recovery across split group states. ([source](https://datatracker.ietf.org/meeting/110/materials/slides-110-mls-cryptographic-analysis-of-mls-00))

### `CRYPTO-288` — noise_handshake_kci (`SCAR-S2` · `CODE-PROVABLE:proverif_tamarin` · `STPA:WRONG-REGIME`)
- **DON'T:** NEVER select a Noise handshake pattern relying solely on static-static (ss) Diffie-Hellman when KCI resistance is required.
- **WHEN:** Choosing Noise handshake patterns (such as KK or custom static-authenticated flows) for mutually authenticated channels.
- **WHY:** With Grade 1 ss-only authentication, compromising a recipient's long-term static private key lets an attacker compute the shared static secret and impersonate any sender to that victim.
- **PROOF:** Noise Explorer formal verification (Kobeissi, Nicolas, Bhargavan, IEEE EuroS&P) classifies ss-only patterns as Grade 1 (KCI-vulnerable), requiring ephemeral-static DH contributions for Grade 2 KCI resistance. ([source](https://inria.hal.science/hal-01948964/file/noise_eprint.pdf))

### `CRYPTO-289` — pake_srp_parameter_validation (`SCAR-S2` · `CODE-PROVABLE:crypto_poc_script` · `STPA:OMITTED`)
- **DON'T:** NEVER check only raw equality to zero on SRP public ephemerals instead of validating A mod N != 0 and B mod N != 0.
- **WHEN:** Validating client or server public values A and B during Secure Remote Password (SRP) key exchange.
- **WHY:** Any non-zero multiple of the modulus N passes a naive == 0 check yet collapses modular exponentiation to zero, forcing a zero shared secret and bypassing password authentication.
- **PROOF:** RFC 5054 explicitly mandates checking A % N == 0 and B % N == 0 and immediately aborting the TLS-SRP handshake with a fatal illegal_parameter alert because multiples of N collapse the premaster secret to zero. ([source](https://www.rfc-editor.org/info/rfc5054/))

### `CRYPTO-318` — differential_privacy_composition (`SCAR-S2` · `CODE-PROVABLE:python_math_sim` · `STPA:OMITTED`)
- **DON'T:** DO NOT substitute an interactive privacy odometer for a pre-committed privacy filter without accounting for its asymptotic overhead.
- **WHEN:** When enforcing cumulative DP budgets dynamically across exploratory sessions or Rényi DP training runs.
- **WHY:** Valid pay-as-you-go odometers tracking realized loss dynamically incur a strict asymptotic penalty relative to fixed-cap filters, risking budget overrun.
- **PROOF:** Rogers et al. (2016) proved a formal separation between privacy filters and odometers; extended to Rényi DP filters in adaptive ML accounting. ([source](https://proceedings.mlr.press/v202/whitehouse23a/whitehouse23a.pdf))

### `CRYPTO-321` — pir_psi_credential_checking (`SCAR-S2` · `CODE-PROVABLE:crypto_poc_script` · `STPA:WRONG-REGIME`)
- **DON'T:** NEVER replace full PIR with partial hash-prefix bucketing in credential-checking services under an untrusted or curious server.
- **WHEN:** When optimizing breach-alert or password checkup protocols by sending short hash prefixes to narrow server lookups.
- **WHY:** Revealing short prefixes (such as 3-byte hash prefixes) leaks bucket membership and frequency, letting servers correlate and narrow down user credentials.
- **PROOF:** USENIX Security studies of Practical Compromised Credential Checking (C3) highlight correlation attacks against short hash-prefix lookups. ([source](https://www.usenix.org/system/files/sec22-gunther.pdf))

### `CRYPTO-322` — pir_psi_volume_leakage (`SCAR-S2` · `CODE-PROVABLE:crypto_poc_script` · `STPA:WRONG-REGIME`)
- **DON'T:** DO NOT deploy encrypted multi-maps, PSI, or PIR schemes whose response payload sizes vary with query match cardinality.
- **WHEN:** When designing private database lookups or labeled PSI protocols against active or honest-but-curious servers.
- **WHY:** Non-uniform response sizes leak query volume and bucket distribution, allowing adversaries to reconstruct underlying database entries via volume inference.
- **PROOF:** Kellaris et al. and Grubbs et al. (ACM CCS) established volume-leakage reconstruction attacks; mitigated via volume-hiding multi-maps and oblivious KV stores. ([source](https://www.scilit.com/scholars/019f25ffa67d7281b5b8049f3c4781f3))

### `CRYPTO-338` — certificate_transparency (`SCAR-S2` · `CODE-PROVABLE:proverif_tamarin` · `STPA:OMITTED`)
- **DON'T:** NEVER verify transparency log inclusion without witness-countersigned checkpoints or out-of-band STH gossiping
- **WHEN:** Deploying or consuming RFC 9162 Certificate Transparency or Sigstore-style append-only Merkle logs
- **WHY:** Without gossip or witness co-signing, a malicious log executes a split-view attack by serving clean Merkle tree heads to monitors while presenting a forked tree with a rogue certificate to targeted victims.
- **PROOF:** Dahlberg et al. (arXiv:1806.08817v4) and Boneff and Ng (Tessera, 2025) detail split-view log equivocation without STH gossip; Tessera uses C2SP witness countersignatures and notes FailOpen: true weakens equivocation protection. ([source](https://arxiv.org/html/1806.08817v4))

### `CRYPTO-340` — dnssec_nsec3_denial (`SCAR-S2` · `CODE-PROVABLE:exploit_poc_repro` · `STPA:OVERDONE`)
- **DON'T:** DO NOT configure or accept high NSEC3 hash iteration counts in authoritative DNSSEC zones or validating resolvers
- **WHEN:** Signing DNSSEC zones with NSEC3 to hinder zone walking or validating NXDOMAIN responses in recursive resolvers
- **WHY:** High RFC 5155 iteration counts force resolvers to run thousands of SHA-1 hashes per closest-encloser proof on every random nonexistent subdomain query, turning anti-enumeration into an asymmetric CPU DoS.
- **PROOF:** CVE-2023-50868 (ATHENE / Shreshta, Feb 2024) demonstrated RFC 5155 NSEC3 closest-encloser proofs allow random subdomain floods to exhaust resolver CPU when RFC 9276 low/zero-iteration guidance is ignored. ([source](https://shreshtait.com/blog/2024/02/dns-keytrap-vulnerability/))

### `CRYPTO-342` — tuf_supply_chain (`SCAR-S2` · `CODE-PROVABLE:proverif_tamarin` · `STPA:WRONG-REGIME`)
- **DON'T:** NEVER use flat or unprioritized trust delegations where an online registry key can override an offline developer key
- **WHEN:** Architecting multi-tenant package registries requiring real-time project registration alongside compromise resilience
- **WHY:** Because registries must keep an online key to certify new registrations, omitting prioritized and terminating delegations allows a breached server to overwrite signatures for existing high-traffic packages.
- **PROOF:** Kuppusamy et al. (Diplomat, USENIX NSDI 2016) proved unprioritized online keys expose all packages upon server compromise, whereas prioritized and terminating delegations keep <1% of PyPI users at risk during a 1-month undetected breach. ([source](https://files.usenix.org/s3fs-public/cdn/nsdi16-paper-kuppusamy.pdf))

### `CRYPTO-343` — tuf_supply_chain (`SCAR-S2` · `CODE-PROVABLE:proverif_tamarin` · `STPA:WRONG-REGIME`)
- **DON'T:** DO NOT rely on standard TUF alone to authenticate historical repository states or prevent history rewriting
- **WHEN:** Securing archival artifact stores, legal repositories, or as-of-date verifiable build histories against server compromise
- **WHY:** TUF guarantees rollback, freeze, and mix-and-match protection only for the current repository snapshot, allowing an attacker with host control to silently alter or purge older versions.
- **PROOF:** Vaderna et al. (TAF, NDSS 2026) demonstrated that TUF protects only the latest state and cannot detect deletion, reordering, or rewriting of past states without binding TUF metadata to ordered Git commits and signed dates. ([source](https://www.ndss-symposium.org/wp-content/uploads/2026-f1002-paper.pdf))

### `CRYPTO-346` — symbolic_channel_assumptions (`SCAR-S2` · `CODE-PROVABLE:proverif_tamarin` · `STPA:OMITTED`)
- **DON'T:** NEVER assume inter-component signaling links are authenticated inside symbolic protocol models unless enforced by an explicit cryptographic channel.
- **WHEN:** Composing multi-party roaming or federated authentication protocols across core network nodes in Tamarin or ProVerif.
- **WHY:** Unverified Diameter or backhaul trust axioms allow cross-session confusion and identity spoofing whenever compromised peers forward unauthenticated messages.
- **PROOF:** Cremers and Dehnel-Wild (NDSS, "Component-Based Formal Analysis of 5G-AKA: Channel Assumptions and Session Confusion") proved 5G-AKA guarantees fail when implicit Diameter channel assumptions fail. ([source](https://mmlab.snu.ac.kr/wp-content/uploads/2025/06/Formal_Analysis_of_5G_EAP-TLS_Authentication_Protocol_Using_Proverif-20250609-073125.pdf))

### `CRYPTO-347` — symbolic_computational_gap (`SCAR-S2` · `CODE-PROVABLE:proverif_tamarin` · `STPA:WRONG-REGIME`)
- **DON'T:** DO NOT model decryption failure as a single opaque bottom term in Dolev-Yao proofs when implementations distinguish padding errors from MAC errors.
- **WHEN:** Analyzing RSA PKCS#1 v1.5 or CBC-mode protocol handshakes symbolically while deploying bit-level decryption parsers.
- **WHY:** Standard symbolic models erase partial-decryption error branches and micro-timing discrepancies, allowing padding-oracle key recovery to bypass the verified state machine.
- **PROOF:** TLS 1.3 and computational-soundness studies (INRIA / Cortier & Kremer) show standard Dolev-Yao black-box decryption misses Bleichenbacher and padding-oracle attacks unless leaky oracle channels are explicitly modeled. ([source](https://bblanche.gitlabpages.inria.fr/publications/BhargavanBlanchetKobeissiSP2017.pdf))

### `CRYPTO-363` — saml_xml_dsig (`SCAR-S2` · `CODE-PROVABLE:exploit_poc_repro` · `STPA:WRONG-REGIME`)
- **DON'T:** NEVER extract SAML assertions or identity attributes by tag name or unanchored XPath outside the exact DOM subtree bound by XMLDSig.
- **WHEN:** Building or auditing SAML Service Providers that verify XMLDSig Reference URIs before reading claims.
- **WHY:** XMLDSig signs an ID-referenced subtree regardless of its XML tree depth, while SPs often query the first matching Assertion or NameID in document order, allowing a valid signed assertion to be moved inside Extensions/Object alongside an unsigned forged assertion.
- **PROOF:** Somorovsky et al. (USENIX Security 2012, "On Breaking SAML: Be Whoever You Want to Be") broke 11 of 14 major enterprise SAML frameworks (including Shibboleth and Salesforce) via automated XSW mutations. ([source](https://www.usenix.org/system/files/conference/usenixsecurity12/sec12-final91.pdf?utm_source=chatgpt.com))

### `CRYPTO-367` — oidc_token_validation (`SCAR-S2` · `CODE-PROVABLE:proverif_tamarin` · `STPA:OMITTED`)
- **DON'T:** NEVER accept an OIDC ID Token solely because aud includes your client_id without rejecting multi-audience tokens lacking matching azp.
- **WHEN:** Validating OIDC ID Tokens in Relying Parties sharing an Identity Provider with sibling applications or multi-client SSO.
- **WHY:** OIDC allows aud to be an array of client IDs; if an RP only checks membership in aud and ignores azp, an ID Token minted for a different or compromised authorized party sharing the IdP can be replayed across client trust boundaries.
- **PROOF:** OpenID Connect Core 1.0 Section 3.1.3.7 mandates checking aud for client_id and strictly validating azp (Authorized Party) whenever multiple audiences or a distinct authorized party exist. ([source](https://openid.net/specs/openid-connect-core-1_0-17_orig.html))

### `CRYPTO-368` — oidc_token_validation (`SCAR-S2` · `CODE-PROVABLE:proverif_tamarin` · `STPA:OMITTED`)
- **DON'T:** DO NOT accept an OIDC ID Token paired with a front-channel Access Token without validating the cryptographic at_hash claim.
- **WHEN:** Consuming OIDC Hybrid or Implicit responses where both id_token and access_token arrive via the browser.
- **WHY:** Without verifying at_hash against the received access_token, the ID Token signature only attests to identity while leaving the accompanying access_token unbound, enabling an attacker to swap in a mismatched or attacker-owned access token.
- **PROOF:** OpenID Connect Core 1.0 mandates at_hash (left-most half of the hash of the ASCII Access Token octets) to bind Access Tokens to signed ID Tokens in Implicit and Hybrid flows. ([source](https://safeguard.sh/resources/blog/oidc-id-token-validation-steps-checklist))

### `CRYPTO-369` — jose_jwt_jwe (`SCAR-S2` · `CODE-PROVABLE:proverif_tamarin` · `STPA:OMITTED`)
- **DON'T:** DO NOT accept JWT access tokens signed by a shared IdP key without enforcing distinct typ headers (e.g., at+jwt) and audience separation.
- **WHEN:** Deploying Resource Server APIs that verify JWTs issued by an OIDC/OAuth2 provider also minting ID tokens or logout tokens.
- **WHY:** ID tokens, introspection JWTs, and access tokens often share the same IdP signing key and kid; APIs checking only signature and exp suffer cross-JWT confusion, accepting an identity-only ID token or non-access JWT as API authorization.
- **PROOF:** IETF RFC 9068 (JWT Profile for OAuth 2.0 Access Tokens) mandates typ: at+jwt and resource aud validation, reinforced by RFC 9700 to block cross-JWT context substitution. ([source](https://www.rfc-editor.org/info/rfc9701/))

### `CRYPTO-373` — webauthn_fido2 (`SCAR-S2` · `INFORMAL-ONLY` · `STPA:OVERDONE`)
- **DON'T:** DO NOT globally disable WebAuthn signCount monotonicity checks for synced-passkey compatibility, nor require signCount > 0 on Backup-Eligible credentials.
- **WHEN:** Supporting both device-bound hardware security keys and cloud-synced passkeys in a WebAuthn Relying Party.
- **WHY:** Enforcing signCount > 0 rejects legitimate multi-device synced passkeys that fix signCount at 0, whereas dropping counter checks entirely blinds clone detection for device-bound tokens (BE=0) whose non-increasing counters signal hardware extraction.
- **PROOF:** Formal FIDO2/WebAuthn analyses (Barbosa/Basin/Gu and passkey ecosystem studies) establish that synced passkeys emit signCount = 0 because distributed replicas cannot maintain a monotonic hardware counter, shifting clone resistance onto the sync provider. ([source](https://www.semanticscholar.org/paper/Device-Bound-vs.-Synced-Credentials%3A-A-Comparative-B%C3%BCttner-Gruschka/e1342f63f427ace817846b27717af5c789e1c200))

### `CRYPTO-387` — tls_rsa_key_exchange (`SCAR-S2` · `CODE-PROVABLE:crypto_poc_script` · `STPA:OVERDONE`)
- **DON'T:** NEVER keep legacy RSA PKCS #1 v1.5 key-transport cipher suites enabled alongside modern forward-secret handshakes.
- **WHEN:** When configuring TLS server cipher suites or maintaining long-lived TLS library defaults.
- **WHY:** Sharing the same RSA key across TLS 1.2 RSA key exchange exposes a cross-protocol timing oracle that weakens deployments even if TLS 1.3 is preferred.
- **PROOF:** Marvin disclosures tracked GnuTLS CVE-2023-0361 alongside OpenSSL CVE-2022-4304, demonstrating remote timing extraction on RSA key-transport suites. ([source](https://www.bleepingcomputer.com/news/security/new-marvin-attack-revives-25-year-old-decryption-flaw-in-rsa/))

### `CRYPTO-389` — ai_watermarking (`SCAR-S2` · `CODE-PROVABLE:ml_eval_repro` · `STPA:WRONG-REGIME`)
- **DON'T:** NEVER rely on pixel-level invisible image watermarks to survive generative denoising or diffusion regeneration pipelines.
- **WHEN:** Deploying post-hoc or pixel-space invisible watermarks for AI-generated image attribution or copyright enforcement.
- **WHY:** Pixel-level watermarks encode high-frequency perturbations outside the core semantic manifold. Adding random noise disrupts the embedded signal, and projecting back onto the natural image manifold with a pre-trained diffusion model or denoiser reconstructs the scene without the watermark.
- **PROOF:** Zhao et al. (NeurIPS 2024, 'Invisible Image Watermarks Are Provably Removable Using Generative AI') proved and empirically demonstrated across four pixel-level schemes that noise addition plus generative reconstruction strips watermarks while preserving perceptual fidelity. ([source](https://proceedings.neurips.cc/paper_files/paper/2024/file/10272bfd0371ef960ec557ed6c866058-Paper-Conference.pdf))

### `CRYPTO-392` — ai_watermarking (`SCAR-S2` · `CODE-PROVABLE:ml_eval_repro` · `STPA:WRONG-REGIME`)
- **DON'T:** NEVER expose a static secret boundary-hiding transformation in a diffusion watermark detector to batched adaptive queries.
- **WHEN:** Deploying latent diffusion watermark detectors behind APIs that return binary detection verdicts on attacker-supplied images.
- **WHY:** A static secret orthonormal transformation hides the codeword hyperplanes only if the detector acts as a sealed oracle. By calibrating perturbation variance so the expected sign-flip rate equals detector threshold tau and filtering batched evasion queries, an adversary isolates the hyperplane normals of matrix A.
- **PROOF:** Lee and Chang (arXiv:2610.39189v1, NDSS 2027 preprint) showed under the REM2 chosen-noise batched-detector model that calibrating Gaussian probes to sigma = tan(pi * tau) recovers the secret orthonormal matrix A and collapses boundary-hiding defenses. ([source](https://arxiv.org/html/2610.39189v1))

### `CRYPTO-393` — ai_watermarking (`SCAR-S2` · `CODE-PROVABLE:ml_eval_repro` · `STPA:WRONG-REGIME`)
- **DON'T:** NEVER assume key-embedded semantic diffusion watermarks like Tree-Ring are unforgeable or immune to public-VAE surrogate attacks.
- **WHEN:** Relying on Fourier-domain initial-latent watermarks (e.g., Tree-Ring) or third-party diffusion checkpoints/VAEs for high-stakes provenance.
- **WHY:** Diffusion models share public VAEs that let attackers optimize surrogate latents directly to strip Fourier patterns; worse, black-box inversion/re-prompting extracts a watermark-bearing latent pattern from one genuine image and transfers it to arbitrary forged images without ever knowing the secret key. Additionally, Liu et al. (USENIX Security 2026) showed VAE encoder backdoors evade semantic watermarks on demand.
- **PROOF:** Lin and Juarez (arXiv:2506.10502, 2025) collapsed Tree-Ring ROC/PR AUC using only the model's public VAE, while Tamim et al. (arXiv:2609.12909, 2026) reproduced black-box Reprompt forgery on SDXL with dual T4 GPUs (14.6 GB VRAM each), forging accepted images in 5/6 trials without the key. ([source](https://arxiv.org/abs/2609.12909))

### `CRYPTO-406` — verifiability_clash_attacks (`SCAR-S2` · `CODE-PROVABLE:proverif_tamarin` · `STPA:OMITTED`)
- **DON'T:** NEVER allow voter verification receipts or bulletin-board tracking codes to omit unique voter-specific commitments or serial randomness
- **WHEN:** Designing cast-as-intended and recorded-as-cast verification receipts for polling-place or remote E2E voting protocols
- **WHY:** Colluding voting terminals and bulletin-board servers can issue identical ciphertext hashes or tracking codes to distinct voters with matching choices, causing both to verify one shared board slot while silently stuffing the freed slot.
- **PROOF:** Küsters, Truderung, and Vogt (IEEE S&P 2012 / IACR ePrint 2012/116, "Clash Attacks on the Verifiability of E-Voting Systems") broke claimed verifiability across prominent E2E systems via identical-receipt ballot clashing. ([source](https://eprint.iacr.org/2012/116))

### `CRYPTO-408` — threshold_decryption_dkg (`SCAR-S2` · `CODE-PROVABLE:crypto_poc_script` · `STPA:OMITTED`)
- **DON'T:** NEVER aggregate threshold public-key shares from trustees in DKG without verifying zero-knowledge proofs of knowledge for every share
- **WHEN:** Executing distributed key generation among election trustees to establish a shared threshold decryption key
- **WHY:** A corrupt trustee observing honest public key shares first can craft a rogue contribution that algebraically cancels honest shares in the aggregate election key, gaining unilateral decryption power over all cast ballots.
- **PROOF:** Threshold DKG analyses and distributed signature specifications (e.g., FROST / Swiss Post trust architectures) establish that omitting discrete-log proofs of possession enables rogue-key cancellation attacks collapsing distributed secrecy. ([source](https://datatracker.ietf.org/doc/draft-morrison-org-alter-threshold-signing/02/))

### `CRYPTO-411` — benaloh_challenge_coercion (`SCAR-S2` · `CODE-PROVABLE:proverif_tamarin` · `STPA:WRONG-REGIME`)
- **DON'T:** NEVER allow spoiled-ballot audit transcripts or randomness disclosures from Benaloh challenges to serve as portable voter-chosen receipts
- **WHEN:** Exposing randomness openings or spoiled-ballot confirmations during Benaloh cast-or-spoil verification flows
- **WHY:** A coercer can mandate deterministic challenge-and-spoil sequences until specific cryptographic outputs appear or demand exportable audit chains, turning a cast-as-intended safeguard into a vote-buying and coercion oracle.
- **PROOF:** Coercion-resistance and game-theoretic analyses of Benaloh challenge protocols show coercer-mandated audit patterns and exportable spoiled-ballot proofs undermine receipt-freeness unless transcripts remain non-transferable. ([source](https://dl.gi.de/bitstreams/9990c050-ad3c-42ec-abe0-2a8a19fef6fa/download))

### `CRYPTO-413` — client_code_integrity (`SCAR-S2` · `CODE-PROVABLE:proverif_tamarin` · `STPA:OMITTED`)
- **DON'T:** NEVER permit a voting client or server holding session credentials to submit a final ballot without an unforgeable out-of-band voter authorization check
- **WHEN:** Building remote internet voting protocols where an untrusted client device handles both voter authentication and ballot encryption
- **WHY:** A compromised voting terminal that captures session credentials can submit a silent replacement ballot after the voter inspects an initial confirmation, bypassing cast-as-intended guarantees while remaining universally verifiable.
- **PROOF:** Formal analyses motivating Apollo and Helios-C demonstrated that compromised terminals acquiring voter credentials in Helios could cast unauthorized replacement ballots undetectably without accountability proofs. ([source](https://eprint.iacr.org/2016/1037))

### `CRYPTO-436` — x509_path_building (`SCAR-S2` · `CODE-PROVABLE:exploit_poc_repro` · `STPA:OVERDONE`)
- **DON'T:** NEVER perform X.509 certificate chain path building with unbounded backtracking over candidate intermediates per depth step.
- **WHEN:** Validating untrusted TLS server or client certificate chains that contain multiple candidate intermediates.
- **WHY:** Without path-building state memoization or strict work budgets, an attacker-supplied chain with multiple candidate certificates at each level induces exponential CPU time across validation branches, causing remote pre-auth DoS.
- **PROOF:** RUSTSEC-2023-0052 (GHSA-8qv2-5vq6-g2g7, related CVE-2018-16875) in webpki ([source](https://github.com/rustsec/advisory-db/blob/main/crates/webpki/RUSTSEC-2023-0052.md))

### `CRYPTO-474` — threshold_ecdsa_mpc (`SCAR-S2` · `CODE-PROVABLE:crypto_poc_script` · `STPA:OMITTED`)
- **DON'T:** NEVER allow selective protocol aborts in threshold signing to trigger unverified panics or unauthenticated blame attribution
- **WHEN:** Implementing identifiable abort and blame assignment in multi-party threshold signature protocols
- **WHY:** If an adversary forces an abort mid-round and the state machine assigns blame inaccurately or panics, honest parties can be evicted or tricked into desynchronized retries that destroy or expose key shares.
- **PROOF:** Trail of Bits Silence Laboratories DKLs23 audit (Oct 2023), finding TOB-SILA-12, showed mishandling selective aborts causes panics or faulty blame assignments with key destruction or key recovery risks. ([source](https://blog.trailofbits.com/2025/06/10/what-we-learned-reviewing-one-of-the-first-dkls23-libraries-from-silence-laboratories/))

### `CRYPTO-476` — move_bytecode_verification (`SCAR-S2` · `CODE-PROVABLE:exploit_poc_repro` · `STPA:OMITTED`)
- **DON'T:** DO NOT assume source-language linear typing guarantees resource safety without formally verifying control-flow graph handling in the bytecode verifier
- **WHEN:** Designing or auditing Move-based L1 virtual machines or custom bytecode verifier passes
- **WHY:** Crafted bytecode does not pass through the Move source compiler; CFG edge-case flaws in the VM verifier let attackers violate linear typing invariants to duplicate or drop protected assets.
- **PROOF:** Zellic "The Billion Dollar Bug" disclosure on Move L1 core (move-binary-format crate, affecting Sui and Aptos) bypassed locals-safety, reference-safety, and Sui ID-leak verifiers via a CFG verification flaw. ([source](https://www.zellic.io/blog/the-billion-dollar-move-bug))

### `CRYPTO-483` — l2_fault_dispute_games (`SCAR-S2` · `CODE-PROVABLE:zk_circuit_poc` · `STPA:OMITTED`)
- **DON'T:** DO NOT accept Large Preimage Proposal initialization offsets or chunk lengths in L2 fault-proof oracles without strict bounds constraints
- **WHEN:** Implementing multi-step preimage oracle submission and verification for optimistic rollup dispute games
- **WHY:** Even if the underlying Cannon/MIPS step verifier is sound, unconstrained offset parameters during preimage proposal initialization allow falsifying input commitments to win disputes.
- **PROOF:** Spearbit and OP Labs Optimism Fault Proof reviews identified PreimageOracle initLPP and unconstrained offset flaws that let dishonest challengers win FaultDisputeGame outcomes. ([source](https://github.com/code-423n4/2024-07-optimism-findings/issues/14))

### `CRYPTO-489` — solana_sysvar_spoofing (`SCAR-S2` · `CODE-PROVABLE:zk_circuit_poc` · `STPA:OMITTED`)
- **DON'T:** NEVER read Solana sysvar account data (such as Instructions) from an instruction account without verifying its exact sysvar Pubkey.
- **WHEN:** Inspecting prior instructions or precompile signatures via the Solana Instructions sysvar account.
- **WHY:** Because all accounts in a Solana instruction are caller-supplied, omitting a hardcoded sysvar Pubkey check lets an attacker pass a fake data account mimicking valid signature verification outputs, completely bypassing Guardian verification.
- **PROOF:** Wormhole Bridge exploit (February 2022, ~$325M / 120,000 wETH loss): caller passed a forged Instructions sysvar account to bypass Guardian VAA signature verification (helius.dev, substack.com). ([source](https://www.helius.dev/blog/solana-hacks))

### `CRYPTO-490` — cosmos_sdk_block_determinism (`SCAR-S2` · `CODE-PROVABLE:tla_dst_chaos` · `STPA:WRONG-REGIME`)
- **DON'T:** NEVER iterate directly over native Go map structures inside Cosmos SDK BeginBlocker, EndBlocker, or Keeper state-transition hooks.
- **WHEN:** Accumulating, sorting, or distributing validator rewards, slashing, or queue updates in CometBFT-backed Cosmos appchains.
- **WHY:** The Go runtime intentionally randomizes map iteration order across executions; writing KVStore keys or emitting balances in map order causes different validators to compute divergent AppHash state roots, triggering an immediate consensus split and chain halt.
- **PROOF:** Cosmos SDK audit benchmarks require sorting map keys (e.g., sort.Strings) before state mutation to prevent CometBFT AppHash divergence and network halts (hackerbane.com, hacken.io). ([source](https://hackerbane.com/ecosystems/cosmos))

### `CRYPTO-049` — cve_dataset_acronym_contamination (`SCAR-S2` · `INFORMAL-ONLY` · `STPA:OMITTED`)
- **DON'T:** DO NOT build MCP vulnerability datasets or automated threat feeds using unfiltered CVE keyword searches without explicit acronym disambiguation.
- **WHEN:** When curating CVE-based vulnerability benchmarks, security metrics, or advisories for protocols with overloaded acronyms such as MCP.
- **WHY:** Naive keyword retrieval conflates unrelated products sharing the same acronym—contaminating nearly 80% of raw retrieved CVE records (95 of 119)—which severely distorts severity distributions, attack-surface measurements, and benchmark training/evaluation splits.
- **PROOF:** "Tracing MCP Security Vulnerabilities: Constructing and Analyzing an MCP Security Vulnerability Dataset" retrieved 119 raw "MCP" CVE records through February 2026 and had to exclude 95 unrelated entries (retaining 24 validated cases at 96.7% inter-rater agreement) due to acronym ambiguity. ([source](http://arxiv.org/abs/2611.11104v1))

### `CRYPTO-052` — differential_privacy_vulnerability_disparity (`SCAR-S2` · `CODE-PROVABLE:ml_eval_repro` · `STPA:WRONG-REGIME`)
- **DON'T:** DO NOT assume Differential Privacy (DP) guarantees equal membership-inference protection across all demographic subgroups in trained machine learning models.
- **WHEN:** When deploying Differential Privacy as a defense against Membership Inference Attacks (MIA) on models trained over heterogeneous demographic groups.
- **WHY:** Because MIA behaves as a learned discriminator whose leakage varies across data subpopulations, global DP noise budgets shift overall and group-wise risk without equalizing per-group vulnerability, leaving marginalized or distinct demographic groups disproportionately exposed unless disparity-aware mitigations like FAIRPICK are applied.
- **PROOF:** "Privacy for All: Demystify Vulnerability Disparity of Differential Privacy against Membership Inference Attack" formalizes Vulnerability Disparity (VD) across four real-world datasets and proves that while DP alters VD significantly, it fails to eliminate demographic disparity. ([source](http://arxiv.org/abs/2001.08855v1))

### `CRYPTO-057` — network_centrality_recalculation_collapse (`SCAR-S2` · `CODE-PROVABLE:python_math_sim` · `STPA:OMITTED`)
- **DON'T:** DO NOT assess structural network robustness against targeted node-removal attacks using only static initial-graph centrality rankings or degree/betweenness metrics alone.
- **WHEN:** When modeling topological resilience of communication or infrastructure networks against sequential node-removal adversaries.
- **WHY:** Removing central nodes alters shortest paths and distance distributions across the remaining graph; static pre-attack centrality misses adaptive re-targeting, and ignoring median-based node selection underestimates how rapidly recalculated center-based removals fragment network connectivity.
- **PROOF:** "Attack Vulnerability of Complex Networks in Center-Based Strategies" shows across synthetic and real-world networks that attacks using recalculated centrality outperform initial-information attacks and that median-based node removal is highly destructive. ([source](http://arxiv.org/abs/1712.04107v2))

### `CRYPTO-060` — graph_embedding_filter_attack (`SCAR-S2` · `CODE-PROVABLE:ml_eval_repro` · `STPA:WRONG-REGIME`)
- **DON'T:** NEVER assume hiding model predictions, node labels, or layer depth protects a graph embedding model from adversarial graph perturbations.
- **WHEN:** Deploying graph embedding models in black-box settings where an attacker lacks access to node labels, model predictions, and model layer count.
- **WHY:** Graph embedding models can be formulated as a general graph signal process with a corresponding graph filter, enabling black-box attacks like GF-Attack to perturb the graph filter directly without needing labels, predictions, or the number of layers.
- **PROOF:** Adversarial Attack Framework on Graph Embedding Models with Limited Knowledge (GF-Attack validated on four graph embedding models) ([source](http://arxiv.org/abs/2105.12419v2))

### `CRYPTO-063` — nmt_embedding_gradient_injection (`SCAR-S2` · `CODE-PROVABLE:ml_eval_repro` · `STPA:OMITTED`)
- **DON'T:** NEVER rely on source-text similarity preservation alone to prevent targeted keyword injection against Neural Machine Translation models.
- **WHEN:** Serving Neural Machine Translation models on untrusted inputs exposed to embedding-space gradient projection attacks.
- **WHY:** Formulating an optimization objective with both an adversarial loss term and a source-similarity term and applying gradient projection in the embedding space inserts a predefined target keyword into >75% of translations while preserving source similarity.
- **PROOF:** Targeted Adversarial Attacks against Neural Machine Translation (>75% keyword insertion success rate while preserving source similarity, outperforming Seq2Sick) ([source](http://arxiv.org/abs/2303.01068v1))

### `CRYPTO-065` — mia_disparity_statistical_estimation (`SCAR-S2` · `CODE-PROVABLE:ml_eval_repro` · `STPA:OMITTED`)
- **DON'T:** NEVER estimate disparate membership inference vulnerability across subgroups by naively applying existing MIA attacks without suitability filtering.
- **WHEN:** Auditing trained ML models for unequal membership inference leakage across different population subgroups.
- **WHY:** Naively applying existing membership inference attacks leads to systematic overestimation of disparate vulnerability; reliable measurement requires identifying attacks suitable for disparity estimation and applying a dedicated statistical evaluation framework.
- **PROOF:** Disparate Vulnerability to Membership Inference Attacks (statistical framework and empirical demonstration of disparity overestimation across synthetic and real-world data) ([source](http://arxiv.org/abs/1906.00389v4))

### `CRYPTO-202` — frost_identifiable_abort (`SCAR-S2` · `CODE-PROVABLE:crypto_poc_script` · `STPA:OMITTED`)
- **DON'T:** NEVER skip verifying each individual Round-2 signature share z_i before aggregating the final FROST signature z = sum(z_i)
- **WHEN:** Aggregating participant signature shares z_i inside a FROST signing coordinator or verifier
- **WHY:** Checking only the combined signature equation detects invalid output without identifying which participant submitted a corrupted share, breaking identifiable abort and allowing any single signer to cause unattributable DoS.
- **PROOF:** IETF RFC 9591 and FROST (ePrint 2020/852) require individual verification of each z_i against R_i + c * lambda_i * Y_i to guarantee identifiable abort and isolate faulty signers. ([source](https://www.spark.money/glossary/signature-share))

### `CRYPTO-206` — tss_fiat_shamir_replay (`SCAR-S2` · `CODE-PROVABLE:crypto_poc_script` · `STPA:OMITTED`)
- **DON'T:** NEVER generate non-interactive Fiat-Shamir zero-knowledge challenges in MPC protocols without binding the unique session ID (SSID) and prover index
- **WHEN:** Implementing auxiliary ZK proofs (such as Schnorr PoK or Paillier proofs) across multi-session threshold signing
- **WHY:** Omitting session and prover identity from the hash transcript allows a malicious peer to copy and replay an honest party's valid proof across sessions or identities without knowing the underlying secret witness.
- **PROOF:** Kudelski Security audits of MPC/TSS implementations (including Binance tss-lib) documented replayable ZK proofs caused by omitting session IDs and party identifiers from Fiat-Shamir challenge hashes. ([source](https://808bits.com/articles/the-ecdsa-tax/))

### `CRYPTO-323` — pir_malicious_server (`SCAR-S2` · `CODE-PROVABLE:crypto_poc_script` · `STPA:OMITTED`)
- **DON'T:** NEVER deploy semi-honest PIR preprocessing or multi-server PIR without cryptographic verifiability when servers may behave maliciously.
- **WHEN:** When clients rely on retrieved PIR records for integrity-sensitive decisions such as certificate revocation or credential checks.
- **WHY:** Semi-honest PIR hides the query index but allows a malicious server to fabricate or tamper with returned records without client detection.
- **PROOF:** USENIX Security work on client-independent preprocessing PIR and verifiable volume-hiding lookups pairs response privacy with tampering detection. ([source](https://www.usenix.org/system/files/usenixsecurity23-bienstock.pdf))

### `CRYPTO-337` — certificate_transparency (`SCAR-S2` · `CODE-PROVABLE:proverif_tamarin` · `STPA:WRONG-REGIME`)
- **DON'T:** DO NOT design new transparency systems around Signed Certificate Timestamps (SCTs) instead of committed inclusion proofs
- **WHEN:** Architecting certificate, binary, or key transparency protocols and client-side verification semantics
- **WHY:** An SCT is only a signed promise to integrate a leaf within the Maximum Merge Delay; a compromised log can hand an SCT to a victim client while never publishing the entry for domain monitors to detect.
- **PROOF:** Google TrustFabric CT leads Boneff and Ng (Transparency.dev Summit 2025, Tessera) explicitly conclude that SCTs ("promises of inclusion") are an anti-pattern and advise returning only committed log indices or awaited checkpoints. ([source](https://transparency.dev/pdfs/summit2025/tessera.pdf))

### `CRYPTO-410` — benaloh_challenge_coercion (`SCAR-S2` · `INFORMAL-ONLY` · `STPA:WRONG-REGIME`)
- **DON'T:** NEVER rely on voluntary multi-step Benaloh cast-or-challenge workflows as the sole defense against compromised voting clients
- **WHEN:** Designing cast-as-intended verifiability mechanisms for voter-facing polling terminals or remote web clients
- **WHY:** Voters frequently skip burdensome challenge steps, while a compromised voting device can infer session intent or UI timing to cheat selectively on unchallenged ballots while behaving honestly whenever challenged.
- **PROOF:** Usability studies (Marky, Kulyk, Renaud, Volkamer) and game-theoretic analyses (Culnane-Teague; Jamroga arXiv:2307.03258) show high voter audit-skipping rates and selective terminal cheating when Benaloh challenges impose cognitive friction. ([source](https://arxiv.org/abs/2307.03258))

### `CRYPTO-412` — verifiability_clash_attacks (`SCAR-S2` · `CODE-PROVABLE:proverif_tamarin` · `STPA:OVERDONE`)
- **DON'T:** NEVER stop formal verification at primitive shuffle and encryption proofs while omitting revoting state machines and boundary serialization
- **WHEN:** Auditing deployed E2E verifiable voting systems after core mixnet, DKG, and ZKP primitives have passed cryptographic review
- **WHY:** Eligibility checks, revoting precedence rules, and inter-component state handshakes sit outside core NIZKPs; subtle mismatches across these boundaries can break privacy or verifiability despite mathematically sound primitives.
- **PROOF:** Haines and Rose (IACR ePrint 2025/2033, "Vestigial Vulnerabilities in Deployed Verifiable E-Voting Systems") cataloged 10 concrete residual vulnerabilities in Swiss Post and Belenios where surrounding system logic bypassed core crypto guarantees. ([source](https://eprint.iacr.org/2025/2033))

### `CRYPTO-478` — cross_chain_tss_bridges (`SCAR-S2` · `CODE-PROVABLE:exploit_poc_repro` · `STPA:OMITTED`)
- **DON'T:** NEVER validate cross-chain TSS outbound confirmations against receipts without binding the event to both the exact transaction hash and nonce
- **WHEN:** Confirming outbound threshold-signed transactions in omnichain bridges and relayer state machines
- **WHY:** Checking receipt success flags without cryptographically tying the confirmed event to the pending TSS nonce and transaction hash lets adversaries replay or substitute reverted outcomes to double-spend.
- **PROOF:** Cross-chain TSS audit findings on outTXConfirmationTransaction (Code4rena/Zellic ecosystem) showed unvalidated receipt-to-nonce/hash bindings permit spoofing reverted cross-chain executions. ([source](https://code4rena.com/reports/2023-11-zetachain))

### `CRYPTO-488` — threshold_ecdsa_proof_deviations (`SCAR-S2` · `INFORMAL-ONLY` · `STPA:OMITTED`)
- **DON'T:** NEVER modify or omit protocol steps in threshold-ECDSA implementations without re-proving simulation security against the full academic model
- **WHEN:** Optimizing or simplifying multi-round threshold signature protocols like CGGMP21 for production latency
- **WHY:** Removing auxiliary zero-knowledge proofs, echoes, or abort checks from [CGG+21] preserves normal-case signing correctness while silently invalidating the UC simulation proof against active adversaries.
- **PROOF:** Least Authority audit of Safeheron MPC-ECDSA documented security-proof risks from undocumented protocol deviations relative to the [CGG+21] academic specification. ([source](https://leastauthority.com/wp-content/uploads/2023/10/Safeheron_MPC_Algorithm_Updated_Final_Audit_Report_Least_Authority.pdf))

## 5. ZK Arithmetic Circuits, Soundness & Fiat-Shamir (`101` walls · `22` Diamond S3)
> **Target / Criterion:** Zero Under-Constrained Witnesses, Transcript Completeness

### `CRYPTO-164` — halo2_multipoint_query_collision (`DIAMOND-S3` · `CODE-PROVABLE:zk_circuit_poc` · `STPA:OMITTED`)
- **DON'T:** NEVER allow duplicate (polynomial, evaluation_point) queries to pass unmerged or unchecked in a PLONK/Halo2 multipoint opening argument
- **WHEN:** Implementing or extending KZG/IPA multipoint polynomial opening protocols across Halo2 gates, lookups, or custom verifier forks
- **WHY:** When the same polynomial is queried twice at the same evaluation point, un-reconciled duplicate queries let a prover supply conflicting claimed evaluations where one opening silently overrides or escapes consistency verification, collapsing overall protocol soundness with a single extra query.
- **PROOF:** Halo2 multipoint opening "query collision" soundness vulnerability disclosed mid-2025 affecting Zcash, PSE, and Axiom Halo2 proving system implementations. ([source](https://blog.zksecurity.xyz/posts/halo2-query-collision/))

### `CRYPTO-167` — zkvm_chip_ordering_validation (`DIAMOND-S3` · `CODE-PROVABLE:zk_circuit_poc` · `STPA:OMITTED`)
- **DON'T:** NEVER trust a prover-supplied chip-to-preprocessed-column ordering map in a multi-table STARK zkVM without verifying exact canonical index bijection
- **WHEN:** Implementing modular multi-chip AIR/STARK verifiers that bind dynamic execution chips to fixed preprocessed commitment columns
- **WHY:** If the verifier indexes preprocessed commitments through an unvalidated prover-supplied HashMap, an attacker can permute or alias chip identities to open unrelated preprocessed columns against execution traces and forge valid proofs for false VM executions.
- **PROOF:** Succinct SP1 security advisory ("Missing Validation of Chip Ordering", patched prior to SP1 v4.0.0 / SP1 Turbo) where prover-supplied chip_ordering HashMap bypassed preprocessed column checks. ([source](https://blog.succinct.xyz/sp1-security-update-1-27-25/))

### `CRYPTO-171` — circom_o2_unused_public_input (`DIAMOND-S3` · `CODE-PROVABLE:zk_circuit_poc` · `STPA:OMITTED`)
- **DON'T:** NEVER leave public inputs participating only in linear or no constraints under Circom default --O2 compilation without a non-linear binding constraint
- **WHEN:** Passing metadata public inputs (e.g., recipient address, fee, relayer, refund) into Circom Groth16/PLONK circuits compiled with --O2
- **WHY:** Circom's --O2 simplifier eliminates unused signals and substitutes out purely linear constraints, silently stripping public inputs from the R1CS matrix or shifting input indices so attackers can swap recipient or fee parameters arbitrarily on an existing valid proof.
- **PROOF:** Circom --O2 full-simplification constraint pruning documented in 0xPARC zk-bug-tracker (Tornado Cash non-linear squaring workaround) and Circom compiler reports. ([source](https://stackoverflow.com/questions/77688466/circom-compiler-removes-crucial-constraint-after-simplication))

### `CRYPTO-177` — fiat_shamir_transcripts (`DIAMOND-S3` · `CODE-PROVABLE:zk_circuit_poc` · `STPA:OMITTED`)
- **DON'T:** DO NOT implement Fiat-Shamir transcripts directly from academic Bulletproofs pseudocode without adding missing public commitments and parameters.
- **WHEN:** When translating interactive Bulletproofs range proofs into non-interactive Fiat-Shamir implementations.
- **WHY:** Omitted public commitments let a malicious prover select values after deriving challenges, breaking soundness and forging arbitrary range proofs.
- **PROOF:** Trail of Bits Frozen Heart Bulletproofs disclosure (April 2022) showed the paper's omitted Fiat-Shamir bindings enabled proof forgery in codebases such as Incognito Chain. ([source](https://zokyo-auditing-tutorials.gitbook.io/zokyo-tutorials/tutorial-16-zero-knowledge-zk/bugs-in-the-wild/bulletproofs-paper-frozen-heart))

### `CRYPTO-180` — kzg_batching (`DIAMOND-S3` · `CODE-PROVABLE:zk_circuit_poc` · `STPA:OMITTED`)
- **DON'T:** NEVER compute the final KZG batching challenge u without binding late-round evaluation claims and opening commitments into the transcript.
- **WHEN:** When batching multi-point KZG polynomial openings (e.g., at z and wz) in PlonK verifiers using a single challenge u.
- **WHY:** Decoupling opening commitments like [W_z]_1 and [W_{zw}]_1 or evaluation scalars from u gives provers degrees of freedom to pass forged state transitions.
- **PROOF:** OpenZeppelin's Linea PLONK verifier audit uncovered the Last Challenge Attack where omitted late-round elements broke final KZG batching soundness. ([source](https://www.openzeppelin.com/news/the-last-challenge-attack))

### `CRYPTO-182` — groth16_trusted_setup (`DIAMOND-S3` · `CODE-PROVABLE:zk_circuit_poc` · `STPA:OVERDONE`)
- **DON'T:** NEVER retain unverified or unused polynomial evaluation elements in a SNARK CRS/proving key outside the span required by honest provers.
- **WHEN:** When designing or auditing trusted setup ceremonies and key generation for pairing-based zk-SNARKs.
- **WHY:** Unused bypass elements in the ceremony output let any party holding the public setup transcript forge valid proofs without knowing toxic waste.
- **PROOF:** CVE-2019-7167 (Ariel Gabizon, Zcash BCTV14 Sprout) showed public MPC setup artifacts contained unused bypass elements enabling infinite counterfeiting prior to Sapling. ([source](https://github.com/MyHush/hush/issues/162))

### `CRYPTO-184` — groth16_malleability (`DIAMOND-S3` · `CODE-PROVABLE:zk_circuit_poc` · `STPA:WRONG-REGIME`)
- **DON'T:** NEVER use the hash or raw bytes of a Groth16 proof (pi_A, pi_B, pi_C) as a replay-protection nonce, receipt ID, or nullifier.
- **WHEN:** When building smart-contract claim systems, mixers, or state transitions verified by standard Groth16.
- **WHY:** Anyone can algebraically re-randomize a valid Groth16 proof into a distinct valid proof for identical public inputs without the witness, enabling double-claims.
- **PROOF:** Zcash Sapling protocol spec and snarkjs/Zellic audit guidance note Groth16 proof re-randomizability requires circuit-bound nullifiers and SIGHASH binding signatures. ([source](https://zips.z.cash/protocol/sapling.pdf))

### `CRYPTO-185` — groth16_circuit_aliasing (`DIAMOND-S3` · `CODE-PROVABLE:zk_circuit_poc` · `STPA:BAD-TIMING`)
- **DON'T:** NEVER index on-chain nullifiers or public commitments by raw uint256 before checking strict inequality x < r against the SNARK scalar field order.
- **WHEN:** When EVM smart contracts pass 256-bit uint256 public inputs into BN254 Groth16 or PLONK verifiers.
- **WHY:** Because 2^256 - 1 exceeds the BN254 scalar field order r, x and x + r alias identically inside the circuit while looking distinct to on-chain storage.
- **PROOF:** 0xPARC ZK Bug Tracker and Veridise/Zellic audits document double-spend exploits where unchecked uint256 nullifiers bypassed uniqueness via x + p aliasing. ([source](https://github.com/0xPARC/zk-bug-tracker))

### `CRYPTO-187` — fri_soundness_verification (`DIAMOND-S3` · `CODE-PROVABLE:zk_circuit_poc` · `STPA:OMITTED`)
- **DON'T:** NEVER combine or roll lower-degree reduced-opening polynomials into a FRI folding accumulator without distinct random scaling powers (beta^2).
- **WHEN:** When implementing batched FRI opening and polynomial folding inside STARK verifiers such as Plonky3.
- **WHY:** Missing random scaling powers allow a malicious prover to grind or craft high-degree components that cancel during folding, breaking low-degree soundness.
- **PROOF:** zkSecurity and Scroll/OpenVM Plonky3 FRI audits disclosed missing beta^2 scaling during polynomial roll-in, patched in Plonky3 and OpenVM v1.2.0. ([source](https://bugs.zksecurity.xyz/bugs/openvm-org%2Fopenvm%2FGHSA-4w7p-8f9q-f4g2))

### `CRYPTO-274` — algebraic_hashes (`DIAMOND-S3` · `CODE-PROVABLE:crypto_poc_script` · `STPA:OMITTED`)
- **DON'T:** DO NOT replace conservative MDS linear matrices in Poseidon/HADES hashes with sparse or non-MDS matrices solely to reduce ZK constraints without proving absence of iterative subspace trails.
- **WHEN:** Optimizing linear diffusion matrices in arithmetization-oriented hashes for R1CS, PlonK, or STARK constraint count reduction.
- **WHY:** Weak or sparse non-MDS diffusion matrices allow state vectors in specific subspaces to avoid activating S-boxes across consecutive partial rounds, collapsing full-round diffusion and lowering polynomial system solving complexity.
- **PROOF:** Algebraic cryptanalysis of Poseidon/Poseidon2 linear layers (UPC/ePrint HADES studies) shows weakening MDS matrices to save arithmetic gates introduces invariant or iterative subspace trails that enable round-skipping attacks. ([source](https://upcommons.upc.edu/bitstreams/6ee7a609-2d0d-4d36-9576-e27f23f3b723/download))

### `CRYPTO-378` — zk_circuit_constraints (`DIAMOND-S3` · `CODE-PROVABLE:zk_circuit_poc` · `STPA:OMITTED`)
- **DON'T:** NEVER omit explicit scalar field range constraints (0 <= s < order) inside zero-knowledge signature verification circuits.
- **WHEN:** When implementing EdDSA or ECDSA signature verification inside SNARK/STARK arithmetic circuits.
- **WHY:** Arithmetic circuits operate over a native field distinct from the curve scalar order; unbounded scalars permit wraparound malleability and non-unique witnesses.
- **PROOF:** Go gnark CVE-2025-57801 exposed signature malleability because the verification circuit failed to constrain s < curve order. ([source](https://safeguard.sh/resources/blog/cve-2025-57801-gnark-ecdsa-eddsa-malleability))

### `CRYPTO-401` — fiat_shamir_nizkp (`DIAMOND-S3` · `CODE-PROVABLE:zk_circuit_poc` · `STPA:OMITTED`)
- **DON'T:** NEVER apply weak Fiat-Shamir hashing only prover commitments without the proven statement in adaptive ballot validity NIZKPs
- **WHEN:** Implementing non-interactive zero-knowledge proofs of ballot well-formedness where adversaries choose ciphertexts adaptively
- **WHY:** Unlike static identification settings, voting protocols allow malicious provers to select statements adaptively; omitting the statement from the Fiat-Shamir hash destroys simulation-sound extractability and enables unauthorized votes or tally denial of service.
- **PROOF:** Bernhard, Pereira, and Warinschi ("How Not to Prove Yourself", ASIACRYPT 2012 / IACR ePrint 2016/771) proved weak Fiat-Shamir in Helios broke adaptive soundness, enabling approval-voting ballot stuffing and non-terminating tallies until fixed via strong Fiat-Shamir. ([source](https://www.semanticscholar.org/paper/How-Not-to-Prove-Yourself%3A-Pitfalls-of-the-and-to-Bernhard-Pereira/fbeba1ddf4b9dada47b9486326319c216598bc77))

### `CRYPTO-414` — zkvm_call_boundary_soundness (`DIAMOND-S3` · `CODE-PROVABLE:zk_circuit_poc` · `STPA:WRONG-REGIME`)
- **DON'T:** NEVER bind private arguments across ZK circuit call boundaries by hashing a ciphertext encrypted under a prover-supplied view key without key-committing encryption.
- **WHEN:** Passing private inputs between caller and callee circuits using a public hash of symmetric ciphertext (InputID::Private) derived from a private view key.
- **WHY:** Standard symmetric encryption is not binding across keys, so a malicious prover can choose a different view key ivk' and plaintext input' in the caller circuit that encrypt to the exact same ciphertext and input_hash as the callee's (ivk, input).
- **PROOF:** 0xPARC/zk-bug-tracker README.md Aleo snarkVM InputID::Private vulnerability (cross-call argument binding bypass via alternate ivk'). ([source](https://github.com/0xPARC/zk-bug-tracker/blob/main/README.md))

### `CRYPTO-416` — zk_range_proofs (`DIAMOND-S3` · `CODE-PROVABLE:zk_circuit_poc` · `STPA:OMITTED`)
- **DON'T:** NEVER pass unconstrained signals into Circom's LessThan(n) or RangeProof templates without independently range-checking every operand to n bits via Num2Bits.
- **WHEN:** Comparing two field elements or checking bounds in Circom using LessThan(n), which internally applies Num2Bits(n+1) only to in[0] + (1 << n) - in[1].
- **WHY:** Because Num2Bits checks only the combined difference expression mod p rather than each input, an attacker can supply an operand exceeding n bits to wrap or underflow the sum mod p and force LessThan to output 0 even when in[0] < in[1].
- **PROOF:** 0xPARC/zk-bug-tracker README.md bug '1. Dark Forest v0.3: Missing Bit Length Check' and section '4. Mismatching Bit Lengths' (LessThan underflow). ([source](https://github.com/0xPARC/zk-bug-tracker/blob/main/README.md))

### `CRYPTO-417` — zk_nullifier_design (`DIAMOND-S3` · `CODE-PROVABLE:zk_circuit_poc` · `STPA:OMITTED`)
- **DON'T:** NEVER use verification of a nondeterministic signature scheme like ECDSA as a ZK nullifier without constraining deterministic signature generation inside the circuit.
- **WHEN:** Designing privacy-preserving airdrop or double-action prevention schemes where a public nullifier must uniquely correspond to a user's key and claim.
- **WHY:** Constraining only signature validity allows the same private key and message to produce multiple distinct valid signatures, enabling a user to submit separate proofs with different nullifiers and claim the airdrop repeatedly.
- **PROOF:** 0xPARC/zk-bug-tracker README.md bug '8. 0xPARC StealthDrop: Nondeterministic Nullifier'. ([source](https://github.com/0xPARC/zk-bug-tracker/blob/main/README.md))

### `CRYPTO-441` — recursive_vk_authentication (`DIAMOND-S3` · `CODE-PROVABLE:zk_circuit_poc` · `STPA:OMITTED`)
- **DON'T:** NEVER rely solely on checking verifying-key membership in a precomputed recursion map without pinning the proof's public vk_root at every top-level verifier entry point
- **WHEN:** Verifying compressed, shrunk, or deferred recursive proofs in a native verifier when inner circuits only enforce parent-to-child vk_root propagation
- **WHY:** Recursive circuits that only assert vk_root equality across tree edges leave the root value completely unconstrained unless the outermost verifier checks the public vk_root against the canonical precomputed root, allowing forged verifying-key trees.
- **PROOF:** GHSA-6248-228x-mmvh (SP1 Rust verifier verify_compressed / verify_shrink / verify_deferred_proof missing vk_root check) ([source](https://github.com/succinctlabs/sp1/security/advisories/GHSA-6248-228x-mmvh))

### `CRYPTO-443` — recursive_execution_soundness (`DIAMOND-S3` · `CODE-PROVABLE:zk_circuit_poc` · `STPA:OMITTED`)
- **DON'T:** NEVER allow an execution-completion boolean flag (is_complete) to propagate through recursive verifier layers without constraining its base-case value at the first recursion layer
- **WHEN:** Verifying multi-shard or deferred execution proofs via a recursive tree where shards aggregate into a compressed or on-chain proof
- **WHY:** If the leaf/first-layer recursive verifier leaves `is_complete` unconstrained, a prover can assert completion for an unfinished or truncated guest execution and verify it as a complete program run.
- **PROOF:** GHSA-c873-wfhp-wx5m (SP1 recursive verifier underconstrained is_complete flag fixed by assert_complete) ([source](https://github.com/succinctlabs/sp1/security/advisories/GHSA-c873-wfhp-wx5m))

### `CRYPTO-444` — fiat_shamir_transcript (`DIAMOND-S3` · `CODE-PROVABLE:zk_circuit_poc` · `STPA:BAD-TIMING`)
- **DON'T:** NEVER sample a Fiat-Shamir random linear combination challenge for batching FRI polynomial openings before absorbing every individual evaluation claim into the challenger
- **WHEN:** Batching multiple polynomial opening claims inside a FRI-based PCS verifier via random linear combination
- **WHY:** Omitting individual evaluation claims from the transcript before drawing the batching randomness gives the prover post-challenge freedom to craft mutually cancelling forged evaluations that satisfy the combined FRI check.
- **PROOF:** GHSA-c873-wfhp-wx5m (SP1 / Plonky3 FRI batching missing challenger observation of evaluation claims) ([source](https://github.com/succinctlabs/sp1/security/advisories/GHSA-c873-wfhp-wx5m))

### `CRYPTO-526` — lookup_arguments (`DIAMOND-S3` · `CODE-PROVABLE:zk_circuit_poc` · `STPA:OVERDONE`)
- **DON'T:** NEVER allow the total number of lookups per table in a small-field LogUp argument to reach or exceed the field characteristic p
- **WHEN:** Sizing trace tables and cross-table LogUp lookups in small-field STARK zkVMs
- **WHY:** In logarithmic-derivative lookups, multiplicities are summed in the native field; if the number of lookups against a table wraps the small field characteristic p (e.g., BabyBear or Goldilocks edge configurations), malicious extra lookups cancel out modulo p and break soundness.
- **PROOF:** zkvm-auditor/references/spec-sources.md cites Haböck (ePrint 2022/1530) noting LogUp soundness requires lookups to stay below the field characteristic; zk-circuit-auditor/references/zk-checklist.md explicitly flags 'Lookup table multiplicity overflow' when multiplicity sums wrap modulo p. ([source](https://github.com/Yue-Zhou1/zkcrypto-audit/blob/main/plugins/zk-and-vm-auditors/skills/zkvm-auditor/references/spec-sources.md))

### `CRYPTO-536` — halo2_plonkish_circuits (`DIAMOND-S3` · `CODE-PROVABLE:zk_circuit_poc` · `STPA:OVERDONE`)
- **DON'T:** NEVER enable a Halo2 gate on a region row whose relative rotation reaches beyond the offsets assigned inside that same region
- **WHEN:** Laying out custom multi-row rotation gates inside Halo2 regions (PSE, Axiom, or Zcash forks)
- **WHY:** Engineers assume the layouter pads or isolates gate rotations automatically, but out-of-region rotation queries silently read unconstrained cells or unrelated data from adjacent regions laid out next to it.
- **PROOF:** references/halo2-patterns.md ('Permutation Argument Edge Cases') warns that the Halo2 layouter sizes a region from assigned/enabled offsets, not from the rotations its gates query, so boundary rotations read unassigned cells or cells from a neighboring region. ([source](https://github.com/Yue-Zhou1/zkcrypto-audit/blob/main/plugins/zk-and-vm-auditors/skills/zk-circuit-auditor/references/halo2-patterns.md))

### `CRYPTO-539` — circom_r1cs (`DIAMOND-S3` · `CODE-PROVABLE:zk_circuit_poc` · `STPA:OMITTED`)
- **DON'T:** NEVER instantiate Circom LessThan(n) without n-bit range constraints on both inputs, or use Num2Bits(254) instead of Num2Bits_strict over BN254
- **WHEN:** Using circomlib comparators or full-width bit/byte decompositions on BN254 private witnesses
- **WHY:** LessThan(n) only checks n <= 252 and trusts callers to bound operands, so an out-of-range witness wraps modulo the scalar field to invert inequalities, while 254-bit decompositions without AliasCheck allow non-canonical field aliases above p.
- **PROOF:** references/circom-patterns.md shows LessThan(n) allows in[0] + 2^n - in[1] to wrap modulo p and pass Num2Bits(n+1) while flipping the comparison when inputs exceed 2^n, and Num2Bits(254) over BN254 allows x and x + p to produce two distinct valid bit patterns. ([source](https://github.com/Yue-Zhou1/zkcrypto-audit/blob/main/plugins/zk-and-vm-auditors/skills/zk-circuit-auditor/references/circom-patterns.md))

### `CRYPTO-453` — stark_zero_knowledge (`DIAMOND-S3` · `CODE-PROVABLE:zk_circuit_poc` · `STPA:OMITTED`)
- **DON'T:** NEVER assume a STARK zkVM providing computational integrity and succinctness automatically satisfies provable zero-knowledge privacy without dedicated trace and FRI-query blinding
- **WHEN:** Deploying STARK-based zkVM proofs for applications requiring privacy of witness inputs or execution traces
- **WHY:** As shown by Habock and Al Kindi (ePrint 2024/1037), standard STARK constructions can satisfy soundness and succinctness while still leaking execution trace details through unblinded evaluations and FRI queries.
- **PROOF:** GHSA-5xgj-pmjj-gw49 (RISC Zero zkVM notes on zero-knowledge citing Habock & Al Kindi ePrint 2024/1037) ([source](https://github.com/risc0/risc0/security/advisories/GHSA-5xgj-pmjj-gw49))

### `CRYPTO-163` — halo2_advice_without_copy (`SCAR-S2` · `CODE-PROVABLE:zk_circuit_poc` · `STPA:OMITTED`)
- **DON'T:** NEVER populate Halo2 elliptic-curve or nullifier gadget base points with assign_advice() instead of copy_advice()
- **WHEN:** Writing Halo2 circuits that reference external base points, public keys, or cross-gadget signals inside ECC or commitment subcircuits
- **WHY:** assign_advice() only writes an unconstrained witness cell without emitting a permutation equality constraint, leaving the internal base point unanchored from the external point and breaking address-to-nullifier binding so a prover can forge valid spend proofs and counterfeit shielded coins.
- **PROOF:** Zcash Orchard shielded pool counterfeiting vulnerability (active May 2022, discovered May 2026 by Taylor Hornby, patched via NU6.2 on June 3, 2026) in Halo2 variable-base scalar multiplication gadget. ([source](https://blocksec.com/blog/web3-security-zcash-orchard-soundness-bug-analysis))

### `CRYPTO-165` — snark_setup_bypass_elements (`SCAR-S2` · `CODE-PROVABLE:zk_circuit_poc` · `STPA:OVERDONE`)
- **DON'T:** NEVER retain unused key-generation trapdoor or evaluation elements in zk-SNARK MPC ceremony transcripts without stripping them from the SRS specification
- **WHEN:** Designing trusted-setup zk-SNARK key generation algorithms and publishing multi-party computation ceremony transcripts
- **WHY:** Even when unused Step-3 polynomial evaluations ("bypass elements") are omitted from the distributed proving key, any attacker inspecting the published MPC transcript can combine them to circumvent linear-consistency pairing checks and transform valid proofs into undetectable counterfeit proofs.
- **PROOF:** CVE-2019-7167 (discovered March 2018 by Ariel Gabizon in BCTV14 used by Zcash Sprout; Step 3 keygen bypass elements retained in MPC transcripts, mitigated in Sapling Oct 28, 2018). ([source](https://github.com/MyHush/hush/issues/162))

### `CRYPTO-166` — zkvm_recursion_limb_rebinding (`SCAR-S2` · `CODE-PROVABLE:zk_circuit_poc` · `STPA:OMITTED`)
- **DON'T:** NEVER rebind or reassemble IOP/STARK receipt limbs inside a Groth16 recursion wrapper without enforcing canonical field and bit-width range checks on every limb
- **WHEN:** Wrapping a STARK zkVM proof inside a SNARK/Groth16 recursion verifier over a different scalar field (e.g., BabyBear/Goldilocks into BN254)
- **WHY:** Non-canonical limb representations and missing output-limb range constraints allow a malicious prover to split or wrap field elements across limb boundaries so distinct ReceiptClaim fields (image ID, journal, exit code) hash to the same control root and pass verification.
- **PROOF:** GHSA-g6qg-9j8p-7j87 in RISC Zero Groth16 verifier and recursion circuits (stark_verify.circom and BIT_AND_ELEM under-constrained output limbs allowing forged ReceiptClaim). ([source](https://github.com/risc0/risc0/security/advisories/GHSA-g6qg-9j8p-7j87))

### `CRYPTO-168` — plonky3_fri_degree_check (`SCAR-S2` · `CODE-PROVABLE:zk_circuit_poc` · `STPA:OMITTED`)
- **DON'T:** NEVER omit the final low-degree polynomial bound check in a FRI verifier when folding down to a small remainder polynomial
- **WHEN:** Configuring or auditing FRI-based polynomial commitment verifiers in STARK provers and zkVMs
- **WHY:** If the verifier fails to enforce that the final folded FRI polynomial actually has degree strictly below the configured remainder bound (or mishandles edge-case folding rounds), a prover can commit to high-degree garbage polynomials that still pass query openings, breaking STARK proximity soundness.
- **PROOF:** Plonky3 FRI verifier soundness advisories (discovered by independent researchers including Lev Soukhanov and Onur Kilic, patched across SP1/Plonky3 backends). ([source](https://bugs.zksecurity.xyz/descriptions))

### `CRYPTO-169` — zkevm_free_input_determinism (`SCAR-S2` · `CODE-PROVABLE:zk_circuit_poc` · `STPA:OMITTED`)
- **DON'T:** NEVER derive performance-optimizing "free inputs" from an unconstrained command evaluator in a zkEVM without proving every input is uniquely constrained by PIL equations
- **WHEN:** Using non-deterministic witness hints or auxiliary command evaluators to feed prover traces in zkEVM state machines
- **WHY:** Because the honest executor computes free inputs deterministically via external Rust/JS logic, missing algebraic constraints on those witness columns are invisible in honest tests yet permit a malicious prover to launch a dual execution path attack and finalize forged L2 state transitions.
- **PROOF:** FreeVer (USENIX Security) formal verification of Polygon zkEVM free inputs, demonstrating dual execution path attacks from unconstrained command-evaluator outputs. ([source](https://www.usenix.org/system/files/usenixsecurity25-peng-xinghao.pdf))

### `CRYPTO-170` — fiat_shamir_transcript_omission (`SCAR-S2` · `CODE-PROVABLE:zk_circuit_poc` · `STPA:BAD-TIMING`)
- **DON'T:** NEVER squeeze a Fiat-Shamir challenge before absorbing every public input, circuit/VK identifier, and prior prover commitment in strict domain-separated order
- **WHEN:** Converting interactive Sigma, Bulletproofs, PlonK, or custom IOP protocols into non-interactive proofs via Fiat-Shamir transcripts
- **WHY:** Any public input, generator, or commitment omitted from the hash transcript before squeezing a challenge gives a dishonest prover degrees of freedom to choose commitments or public statements after fixing or back-solving the challenge, forging valid proofs for false statements.
- **PROOF:** Trail of Bits "Frozen Heart" disclosure (April 2022) across PlonK, Bulletproofs, and Girault implementations omitting public values or commitments from the transcript hash. ([source](https://blog.trailofbits.com/2022/04/13/part-1-coordinated-disclosure-of-vulnerabilities-affecting-girault-bulletproofs-and-plonk/))

### `CRYPTO-172` — bn254_bit_decomposition_alias (`SCAR-S2` · `CODE-PROVABLE:zk_circuit_poc` · `STPA:OMITTED`)
- **DON'T:** NEVER use unconstrained Num2Bits(254) on BN254 field elements without AliasCheck (Num2Bits_strict) when downstream logic requires unique integer encoding
- **WHEN:** Decomposing arbitrary BN254 field elements (hashes, Merkle keys, signatures) into 254 bits or reconstructing values via Bits2Num
- **WHY:** Because the BN254 prime r is strictly less than 2^254, any value x < 2^254 - r has two valid 254-bit decompositions (x and x + r) that evaluate identically mod r, allowing a prover to present a distinct bit vector (e.g., flipping nullifier bits or bypassing comparisons) for the same field element.
- **PROOF:** 0xPARC zk-bug-tracker and circomlib AliasCheck (Num2Bits_strict / Bits2Num_strict) analysis for BN254 scalar prime r = 21888242871839275222246405745257275088548364400416034343698204186575808495617. ([source](https://rareskills.io/post/circom-aliascheck))

### `CRYPTO-173` — circom_comparator_input_range (`SCAR-S2` · `CODE-PROVABLE:zk_circuit_poc` · `STPA:OMITTED`)
- **DON'T:** NEVER pass un-range-checked signals into circomlib LessThan(n) or GreaterThan(n) expecting the comparator to enforce n-bit input bounds
- **WHEN:** Using circomlib LessThan(n), GreaterThan(n), or LessEqThan(n) to enforce balance, coordinate, or threshold inequalities in Circom
- **WHY:** LessThan(n) computes Num2Bits(n + 1) on (in[0] + 2^n - in[1]) and assumes in[0], in[1] < 2^n; without prior Num2Bits(n) range checks on both operands (and n <= 252 on BN254), an attacker supplies field-wrapped values >= 2^n that invert or spoof the comparison bit.
- **PROOF:** 0xPARC zk-bug-tracker Dark Forest missing bit-length check entry on circomlib LessThan(n) failing to bound inputs below 2^n (requiring n <= 252 on BN254). ([source](https://github.com/0xPARC/zk-bug-tracker))

### `CRYPTO-176` — zkvm_u32_limb_underconstrained (`SCAR-S2` · `CODE-PROVABLE:zk_circuit_poc` · `STPA:OMITTED`)
- **DON'T:** NEVER omit explicit byte/limb range constraints inside zkVM word-expansion AIR circuits such as Zirgen ExpandU32 or instruction decoders
- **WHEN:** Implementing multi-limb u32 arithmetic, bitwise accelerators, or instruction decoding in STARK/AIR zkVM DSLs
- **WHY:** Because AIR polynomial identities operate over a large prime field rather than native 8-bit or 32-bit machine words, omitting explicit byte-range checks lets oversized or non-canonical field elements satisfy limb recombination equations and forge arithmetic outputs.
- **PROOF:** Veridise Picus formal verification findings on RISC Zero Zirgen AIR circuits (including ExpandU32 and instruction decode range constraints). ([source](https://veridise.com/blog/audit-insights/risc-zeros-zk-vm-security-how-veridise-enabled-risc-zero-to-achieve-provable-continuous-zk-security/))

### `CRYPTO-178` — fiat_shamir_transcripts (`SCAR-S2` · `CODE-PROVABLE:zk_circuit_poc` · `STPA:OMITTED`)
- **DON'T:** NEVER omit public keys, moduli, or commitment elements from the Fiat-Shamir hash in Girault discrete-logarithm proofs over composite moduli.
- **WHEN:** When deploying non-interactive Girault proofs of knowledge or composite-modulus Schnorr variants.
- **WHY:** Unbound public parameters let an attacker work backward from a chosen challenge to fabricate valid transcripts without the secret exponent.
- **PROOF:** Trail of Bits Frozen Heart Girault disclosure (April 2022) demonstrated sound-proof forgery across non-interactive composite-modulus Girault implementations. ([source](https://blog.trailofbits.com/2022/04/14/the-frozen-heart-vulnerability-in-giraults-proof-of-knowledge/))

### `CRYPTO-179` — plonk_fiat_shamir (`SCAR-S2` · `CODE-PROVABLE:zk_circuit_poc` · `STPA:OMITTED`)
- **DON'T:** NEVER derive PlonK challenges without hashing every prior round's polynomial commitments, public inputs, and circuit verification key.
- **WHEN:** When implementing or optimizing PlonK-family SNARK provers and verifiers across polynomial IOP rounds.
- **WHY:** Omitting any prior commitment or public input leaves unconstrained prover degrees of freedom, allowing arbitrary constraint satisfaction forgery.
- **PROOF:** Trail of Bits Frozen Heart PlonK disclosure (April 2022) required transcript patches across Dusk Network plonk, iden3 snarkjs, and ConsenSys gnark. ([source](https://blog.trailofbits.com/2022/04/18/the-frozen-heart-vulnerability-in-plonk/))

### `CRYPTO-181` — nova_folding_ivc (`SCAR-S2` · `CODE-PROVABLE:zk_circuit_poc` · `STPA:WRONG-REGIME`)
- **DON'T:** NEVER port a single-group folding proof to a 2-cycle of elliptic curves by adding ad-hoc R1CS instance-witness pairs without re-proving soundness.
- **WHEN:** When engineering recursive IVC verifiers over a 2-cycle of elliptic curves for folding schemes like Nova.
- **WHY:** An unconstrained R1CS instance-witness pair inside the 2-cycle recursive proof decouples witness checks, enabling forgery of false IVC computations.
- **PROOF:** Nguyen, Boneh, and Setty (ePrint 2023/969, AFT 2023) forged a Nova proof for 2^75 rounds of Minroot VDF in 116 ms against microsoft/Nova before patching. ([source](https://drops.dagstuhl.de/entities/document/10.4230/LIPIcs.AFT.2023.18))

### `CRYPTO-183` — groth16_pairing_subgroups (`SCAR-S2` · `CODE-PROVABLE:zk_circuit_poc` · `STPA:OMITTED`)
- **DON'T:** NEVER pass deserialized G1 or G2 proof points into a Groth16 pairing verifier without enforcing prime-order subgroup and non-infinity checks.
- **WHEN:** When verifying Groth16 proofs on pairing curves with non-trivial cofactors or custom deserializers.
- **WHY:** Small-order torsion points or the point at infinity can collapse pairing terms to identity, allowing invalid proofs to pass verification.
- **PROOF:** Zellic audits and arkworks/gnark verifier specifications mandate explicit G1/G2 subgroup and point-at-infinity checks during deserialization and prepare_verifying_key. ([source](https://reports.zellic.io/publications/zcash-sapling/sections/verifying-keys-have-insufficient-validation-trusted-setup/))

### `CRYPTO-189` — nova_folding_ivc (`SCAR-S2` · `CODE-PROVABLE:zk_circuit_poc` · `STPA:WRONG-REGIME`)
- **DON'T:** NEVER assume a Nova-folded relaxed R1CS accumulator or proof is non-malleable across public outputs at the same recursion depth.
- **WHEN:** When protocols treat a folded Nova IVC proof or accumulator hash as bound to a unique non-malleable execution.
- **WHY:** Nova's folding structure lets an attacker transform a valid proof for z into a valid proof for a related statement z' at the same depth without a witness.
- **PROOF:** Nguyen, Boneh, and Setty (ePrint 2023/969, AFT 2023) proved core Nova folding malleability enabling witness-free statement transformation at fixed depth. ([source](https://d-nb.info/1367162467/34))

### `CRYPTO-191` — fri_soundness_verification (`SCAR-S2` · `CODE-PROVABLE:zk_circuit_poc` · `STPA:BAD-TIMING`)
- **DON'T:** NEVER sample FRI query indices from the Fiat-Shamir transcript before checking and mixing the prover's Proof-of-Work grinding nonce.
- **WHEN:** When configuring DEEP-ALI and FRI parameters that rely on grinding bits to reduce Merkle query counts.
- **WHY:** Deriving query challenges before or without mixing the verified PoW nonce removes the computational barrier against grinding favorable query openings.
- **PROOF:** ethSTARK and RISC Zero DEEP-ALI/FRI analyses confirm PoW grinding only amplifies concrete soundness when query selection depends on a verified grinding nonce. ([source](https://sites.math.rutgers.edu/~sk1233/GS-FRI.pdf))

### `CRYPTO-273` — algebraic_hashes (`SCAR-S2` · `CODE-PROVABLE:crypto_poc_script` · `STPA:OMITTED`)
- **DON'T:** NEVER size Poseidon or Poseidon2 partial round counts R_P from naive CICO degree estimates without accounting for subspace-trail linearization and zero-dimensional Grobner basis bounds.
- **WHEN:** Parameterizing custom Poseidon/Poseidon2/HADES instances for ZK circuits, Merkle trees, or Verifiable Computation over prime fields.
- **WHY:** Partial rounds apply S-boxes to only one state word; inputs constrained to invariant linear subspaces propagate across multiple partial rounds without degree growth, shrinking the Grobner basis degree of regularity d_I below naive CICO bounds.
- **PROOF:** Grassi et al. (Poseidon and Neptune: Grobner Basis Cryptanalysis Exploiting Subspace Trails) and Steiner (ePrint 2024/310) show subspace trails bypass partial rounds and refine ideal degree bounds, letting sponge preimage attacks outperform naive CICO margins. ([source](https://eprint.iacr.org/2023/537))

### `CRYPTO-275` — algebraic_hashes (`SCAR-S2` · `CODE-PROVABLE:crypto_poc_script` · `STPA:OVERDONE`)
- **DON'T:** NEVER parameterize MiMC below full algebraic degree saturation rounds ceil(log_d(p)) + margin or pick a power exponent d where gcd(d, p - 1) != 1.
- **WHEN:** Selecting field prime p, S-box exponent d, and round counts for MiMC ciphers or Miyaguchi-Preneel/sponge hashes in ZK systems.
- **WHY:** Without an MDS layer, low-degree round functions with too few rounds collapse to a recoverable univariate polynomial via interpolation or GCD root-finding, and gcd(d, p - 1) != 1 makes x^d non-bijective with immediate collisions.
- **PROOF:** Albrecht et al. (ASIACRYPT 2016) and Eichlseder et al. (ASIACRYPT 2020, Application to Full MiMC) demonstrated univariate Lagrange interpolation and polynomial GCD(X^q - X, P(X)) root-finding breaks against low-degree MiMC round structures. ([source](https://www.mdpi.com/2073-8994/15/8/1563))

### `CRYPTO-351` — flawed_formal_security_definitions (`SCAR-S2` · `CODE-PROVABLE:lean4_math` · `STPA:OMITTED`)
- **DON'T:** NEVER accept a machine-checked EasyCrypt or interactive proof without auditing the formalized soundness and zero-knowledge game definitions against adversarial attacks.
- **WHEN:** Formally verifying zero-knowledge or multi-round interactive protocols in probabilistic relational Hoare logic.
- **WHY:** Proof assistants check entailment from user-written games, so subtle flaws in the formalized model pass verification while leaking witnesses or accepting false statements.
- **PROOF:** Oechsner, Pereira, and Scholl ("Who Verifies the Verifiers? Lessons Learned From Formally Verified Line-Point Zero-Knowledge") exposed a broken soundness proof and deficient ZK model in CCS 2023 LPZK permitting witness recovery. ([source](https://research.vu.nl/en/publications/who-verifies-the-verifiers-lessons-learned-from-formally-verified/))

### `CRYPTO-352` — fiat_shamir_transcript_binding (`SCAR-S2` · `CODE-PROVABLE:zk_circuit_poc` · `STPA:OMITTED`)
- **DON'T:** NEVER compute a Fiat-Shamir challenge without hashing all public statements, circuit commitments, and domain parameters into the transcript prior to sampling.
- **WHEN:** Implementing non-interactive Bulletproofs, PlonK, or zkVM verifiers from interactive zero-knowledge specifications.
- **WHY:** Omitting public inputs or intermediate parameters lets a malicious prover forge valid-looking proofs for arbitrary statements by tuning commitments after observing inputs.
- **PROOF:** Trail of Bits (2022 "Frozen Heart" disclosures) uncovered critical Fiat-Shamir transcript omissions across Bulletproofs and PlonK implementations allowing arbitrary proof forgery. ([source](https://www.spark.money/glossary/plonk))

### `CRYPTO-353` — zk_underconstrained_circuits (`SCAR-S2` · `CODE-PROVABLE:zk_circuit_poc` · `STPA:OMITTED`)
- **DON'T:** NEVER assume witness-generation assignments constrain a zero-knowledge arithmetic circuit without proving output determinism over the polynomial constraint system.
- **WHEN:** Writing Circom, Halo2, or zkVM circuits that separate imperative witness computation from algebraic polynomial constraints.
- **WHY:** Imperative witness signals computed outside explicit polynomial equations permit multiple valid witnesses for one public input, letting provers forge state transitions.
- **PROOF:** 0xPARC's zk-bug-tracker and Veridise's Picus evaluations (including RISC Zero zkVM circuits) show most critical ZK exploits stem from under-constrained intermediate signals passing unit tests. ([source](https://veridise.com/blog/audit-insights/risc-zeros-zk-vm-security-how-veridise-enabled-risc-zero-to-achieve-provable-continuous-zk-security/))

### `CRYPTO-399` — verifiable_shuffle_commitments (`SCAR-S2` · `CODE-PROVABLE:crypto_poc_script` · `STPA:WRONG-REGIME`)
- **DON'T:** NEVER instantiate Pedersen commitment generators for Bayer-Groth shuffle proofs using authority-chosen or non-transparently derived bases
- **WHEN:** Designing or instantiating Pedersen commitment bases for Bayer-Groth or matrix-based verifiable shuffle proofs
- **WHY:** If any party knows the discrete-logarithm relation between commitment bases (h = g^x), computational binding fails via the trapdoor, allowing a malicious mixer to re-open commitments to non-permutation payloads and pass universal verification while substituting votes.
- **PROOF:** Lewis, Pereira, and Teague (2019, "Ceci n'est pas une preuve") and Haines et al. (IEEE S&P 2020, DOI 10.1109/SP40000.2020.00048) showed Swiss Post/Scytl sVote commitment parameter generation admitted a discrete-log trapdoor allowing undetectable vote replacement in Bayer-Groth shuffles. ([source](https://openprivacy.ca/research/UniversalVerifiabilitySwissPost/))

### `CRYPTO-400` — fiat_shamir_nizkp (`SCAR-S2` · `CODE-PROVABLE:zk_circuit_poc` · `STPA:OMITTED`)
- **DON'T:** NEVER omit statement, public key, or ciphertext bindings from the Fiat-Shamir challenge hash in mixnet decryption proofs
- **WHEN:** Converting interactive Chaum-Pedersen or Schnorr decryption proofs into non-interactive proofs for verifiable tallying
- **WHY:** When decryption NIZKPs hash only commitments without binding all public statement inputs and election context, a corrupt decryption authority can adaptively forge accepting proofs for altered plaintexts, breaking universal verifiability.
- **PROOF:** Haines, Lewis, Pereira, and Teague ("How Not to Prove Your Election Outcome", IEEE S&P 2020, DOI 10.1109/SP40000.2020.00048) demonstrated a Fiat-Shamir flaw in Swiss Post/Scytl sVote decryption proofs enabling valid-looking proofs for manipulated tallies. ([source](https://orbilu.uni.lu/handle/10993/54382?&locale=fr))

### `CRYPTO-407` — verifiable_shuffle_commitments (`SCAR-S2` · `CODE-PROVABLE:zk_circuit_poc` · `STPA:OMITTED`)
- **DON'T:** NEVER assume a multi-round verifiable shuffle proof proves the exact claimed permutation relation without machine-checking soundness and extractability
- **WHEN:** Formalizing or auditing multi-round zero-knowledge shuffle arguments such as Terelius-Wikstrom or Bayer-Groth for high-assurance mixnets
- **WHY:** Informal security proofs of multi-round shuffle arguments can silently prove only an argument of knowledge for a relaxed algebraic relation rather than a zero-knowledge proof of exact permutation, creating formal trust gaps under edge-case setups.
- **PROOF:** Haines, Goré, and Tiwari (USENIX Security 2023 / IACR ePrint 2025/461, "Machine-checking Multi-Round Proofs of Shuffle: Terelius-Wikstrom and Bayer-Groth") proved in Coq that TW is an argument of knowledge for a refined relation rather than the originally claimed proof. ([source](https://eprint.iacr.org/2025/461))

### `CRYPTO-415` — circom_circuit_constraints (`SCAR-S2` · `CODE-PROVABLE:zk_circuit_poc` · `STPA:OMITTED`)
- **DON'T:** NEVER instantiate predicate sub-circuits like BigLessThan or LessThan in Circom without explicitly constraining their output signals to the expected boolean.
- **WHEN:** Validating field or bigint ranges inside Circom templates by wiring inputs into comparison components such as BigLessThan(n, k).
- **WHY:** Wiring inputs into a comparison sub-circuit only constrains the relationship between inputs and its out wire; if out is never constrained with === 1, an out-of-range input simply produces out = 0 and the overall proof still verifies.
- **PROOF:** 0xPARC/zk-bug-tracker README.md bug '3. Circom-Pairing: Missing Output Check Constraint' (CoreVerifyPubkeyG1 missing lt[i].out === 1). ([source](https://github.com/0xPARC/zk-bug-tracker/blob/main/README.md))

### `CRYPTO-418` — zkevm_air_pil_constraints (`SCAR-S2` · `CODE-PROVABLE:zk_circuit_poc` · `STPA:OMITTED`)
- **DON'T:** NEVER omit an explicit binary constraint b * (1 - b) = 0 on branch-direction selector polynomials when the underlying VM branches via zero-vs-nonzero tests like JMPZ.
- **WHEN:** Proving Sparse Merkle Tree key reconstruction in PIL/AIR where a ROM jump instruction treats any non-zero selector identically to 1.
- **WHY:** A prover can supply rkeyBit values greater than 1 (such as rkeyToFake - rkey * 2) that still take the non-zero branch in JMPZ to pass the Merkle root check while algebraically forging a different key binding in the SMT.
- **PROOF:** 0xPARC/zk-bug-tracker README.md bug '21. Polygon zkEVM: Missing constraint in PIL leading to proving fake inclusion in the SMT' (Hexens audit). ([source](https://github.com/0xPARC/zk-bug-tracker/blob/main/README.md))

### `CRYPTO-420` — zk_regex_dfa_circuits (`SCAR-S2` · `CODE-PROVABLE:zk_circuit_poc` · `STPA:WRONG-REGIME`)
- **DON'T:** NEVER accept a start-of-string sentinel byte (such as 255 / 0xff) as a state-0-to-state-1 transition inside the main byte loop of a ZK-Regex DFA.
- **WHEN:** Compiling anchored regular expressions like ^a into a Circom finite-state-machine circuit that resets to state 0 on mismatched bytes.
- **WHY:** An attacker can prepend arbitrary bytes followed by the sentinel byte mid-stream (e.g., [x, y, z, 0xff, 'a']), causing the DFA to reset to state 0, re-enter state 1 on 0xff at a later index, and falsely accept an unanchored match.
- **PROOF:** 0xPARC/zk-bug-tracker README.md ZK-Regex Circom DFA anchor bypass example (part 17, 255-decimal sentinel transition inside main loop). ([source](https://github.com/0xPARC/zk-bug-tracker/blob/main/README.md))

### `CRYPTO-421` — fiat_shamir_transcripts (`SCAR-S2` · `CODE-PROVABLE:zk_circuit_poc` · `STPA:OMITTED`)
- **DON'T:** NEVER implement a non-interactive Fiat-Shamir transform directly from an interactive protocol paper without hashing every public input and prover commitment into the transcript.
- **WHEN:** Converting interactive proof protocols like Bulletproofs or PlonK into non-interactive NIZKs where paper descriptions omit explicit transcript inputs.
- **WHY:** Leaving Pedersen commitments or public inputs out of the challenge hash makes the verifier challenge independent of those values, enabling a malicious prover to grind commitments and forge valid proofs for out-of-range or false statements.
- **PROOF:** 0xPARC/zk-bug-tracker README.md bugs '11. Bulletproofs Paper: Frozen Heart' and '12. PlonK: Frozen Heart' (TrailOfBits disclosures). ([source](https://github.com/0xPARC/zk-bug-tracker/blob/main/README.md))

### `CRYPTO-426` — zk_state_transition_circuits (`SCAR-S2` · `CODE-PROVABLE:zk_circuit_poc` · `STPA:OMITTED`)
- **DON'T:** NEVER allow an untrusted prover or coordinator to supply the ordering of state leaves paired positionally with encrypted user action messages without binding each message to its target leaf.
- **WHEN:** Processing batches of state-updating messages (such as key-changing votes) in a ZK rollup or censorship-resistant voting circuit like MACI.
- **WHY:** Because the coordinator controls the ordering of currentStateLeaves[] fed into transform(currentStateLeaf[i], msgs[i]), they can shuffle state leaves to apply a targeted vote against the wrong public key, making a valid vote appear invalid and censoring it.
- **PROOF:** 0xPARC/zk-bug-tracker README.md bug '10. MACI 1.0: Under-constrained Circuit' (ProcessMessages.circom). ([source](https://github.com/0xPARC/zk-bug-tracker/blob/main/README.md))

### `CRYPTO-439` — zkvm_verifier_deserialization (`SCAR-S2` · `CODE-PROVABLE:zk_circuit_poc` · `STPA:OMITTED`)
- **DON'T:** NEVER deserialize multidimensional proof tensors or matrix commitments without asserting storage_len == product(dimensions) and re-checking physical shape in every verifier stage
- **WHEN:** Deserializing prover-supplied multi-dimensional tensors or shaped buffers inside a native STARK/zkVM verifier
- **WHY:** When declared tensor dimensions disagree with the underlying storage buffer length, different verification stages index logical vs physical bounds and read disjoint slices of the same proof tensor, letting a malicious prover pass invalid executions.
- **PROOF:** GHSA-p7v2-jjv3-8p8f (SP1 V6 Native Rust Verifier: Mismatched Tensor Lengths) ([source](https://github.com/succinctlabs/sp1/security/advisories/GHSA-p7v2-jjv3-8p8f))

### `CRYPTO-440` — recursive_pcs_circuits (`SCAR-S2` · `CODE-PROVABLE:zk_circuit_poc` · `STPA:OMITTED`)
- **DON'T:** NEVER bind trace-shape row counts into a polynomial commitment via one witness while driving polynomial evaluation with a separate unconstrained prefix-sum witness
- **WHEN:** Implementing jagged or multi-table PCS verifiers inside a recursive zkVM circuit instead of a native verifier object
- **WHY:** Without an in-circuit equality constraint linking commitment-side row counts to evaluation-side prefix sums, a prover can commit to one main or preprocessed trace geometry (including selectors and permutations) while evaluating another.
- **PROOF:** GHSA-63x8-x938-vx33 / CVE-2026-40323 (SP1 V6 Recursion Circuit Row-Count Binding Gap) ([source](https://github.com/succinctlabs/sp1/security/advisories/GHSA-63x8-x938-vx33))

### `CRYPTO-442` — stark_air_verification (`SCAR-S2` · `CODE-PROVABLE:zk_circuit_poc` · `STPA:OMITTED`)
- **DON'T:** NEVER index verifying-key preprocessed columns using a prover-supplied chip_ordering map without asserting chip-name equality against the VK at every index
- **WHEN:** Verifying multi-chip STARK proofs where the prover supplies a permutation or ordering vector to align trace tables with preprocessed columns
- **WHY:** An unvalidated prover-controlled permutation lets a malicious prover map preprocessed commitments from one chip onto another chip's columns, bypassing fixed selector and circuit-identity constraints.
- **PROOF:** GHSA-c873-wfhp-wx5m (SP1 STARK verifier missing chip_ordering validation prior to v4.0.0) ([source](https://github.com/succinctlabs/sp1/security/advisories/GHSA-c873-wfhp-wx5m))

### `CRYPTO-445` — non_native_field_arithmetic (`SCAR-S2` · `CODE-PROVABLE:zk_circuit_poc` · `STPA:OMITTED`)
- **DON'T:** NEVER consume hint-generated witnesses when emulating a smaller finite field (e.g. BabyBear) inside a larger native SNARK field (e.g. BN254) without immediately range-checking below the emulated modulus
- **WHEN:** Implementing non-native field inversions (`InvF`, `InvE`) or division hints in outer wrapper circuits (e.g. Gnark over BN254)
- **WHY:** Without strict `< p_emulated` range constraints on hint outputs, non-canonical representatives `x + k*p` satisfy modular equations inside the larger native field while corrupting canonical encodings and downstream checks.
- **PROOF:** GHSA-f77q-r5qm-w4m8 (SP1 Gnark recursion circuit InvF / InvE missing BabyBear range checks in BN254) ([source](https://github.com/succinctlabs/sp1/security/advisories/GHSA-f77q-r5qm-w4m8))

### `CRYPTO-446` — fiat_shamir_transcript (`SCAR-S2` · `CODE-PROVABLE:zk_circuit_poc` · `STPA:BAD-TIMING`)
- **DON'T:** NEVER sample the constraint-evaluation challenge zeta before absorbing the permutation argument's cumulative sum (or full permutation trace commitment) into the Fiat-Shamir challenger
- **WHEN:** Implementing permutation/lookup grand-product arguments in a STARK prover and verifier transcript
- **WHY:** Leaving the permutation cumulative sum unobserved prior to drawing `zeta` breaks the binding of the Fiat-Shamir transform and allows a prover to adapt permutation values after observing the evaluation challenge.
- **PROOF:** GHSA-8m24-3cfx-9fjw (SP1 v3.0.0 fix for unobserved cumulative sum when sampling zeta) ([source](https://github.com/succinctlabs/sp1/security/advisories/GHSA-8m24-3cfx-9fjw))

### `CRYPTO-447` — zkvm_memory_checking (`SCAR-S2` · `CODE-PROVABLE:zk_circuit_poc` · `STPA:OMITTED`)
- **DON'T:** NEVER omit mode-specific index range constraints in Merkle-backed zkVM memory paging circuits when node and leaf pages share an address space
- **WHEN:** Paging internal Merkle tree nodes and guest memory pages in and out across zkVM execution segments
- **WHY:** Checking only bit-width and monotonic order without tying the index range to the node/page mode lets a prover alias a node address as a page address, page out the same word twice into unconstrained post-page-out slots, and overwrite an internal Merkle digest to forge segment post-state.
- **PROOF:** GHSA-2hwm-f3w3-mqh4 (RISC Zero rv32im circuit paging index not tied to paging mode) ([source](https://github.com/risc0/risc0/security/advisories/GHSA-2hwm-f3w3-mqh4))

### `CRYPTO-448` — recursion_vm_constraints (`SCAR-S2` · `CODE-PROVABLE:zk_circuit_poc` · `STPA:OMITTED`)
- **DON'T:** NEVER assign memory result addresses inside nondeterministic witness blocks or leave extension-field coordinates unconstrained in a zkVM recursion circuit
- **WHEN:** Authoring recursion VM opcodes (`INV`, `IS_ZERO`, `READ_IOP_BODY`) that write results into a memory-consistency argument
- **WHY:** Because memory arguments only enforce consistency across accesses to the same address, an unconstrained write address lets the prover divert the constrained write elsewhere and read arbitrary prover-chosen values (even turning base-field elements into extension-field elements) at the expected address.
- **PROOF:** GHSA-2hwm-f3w3-mqh4 (RISC Zero recursion circuit INV / IS_ZERO / READ_IOP_BODY unconstrained result address) ([source](https://github.com/risc0/risc0/security/advisories/GHSA-2hwm-f3w3-mqh4))

### `CRYPTO-449` — groth16_wrapper_circuits (`SCAR-S2` · `CODE-PROVABLE:zk_circuit_poc` · `STPA:OMITTED`)
- **DON'T:** NEVER decompose field elements into k bits and check recomposition only modulo a prime P < 2^k (or pack output limbs without range checks) on claim-digest paths
- **WHEN:** Splitting field elements or digests into bit/limb chunks inside BabyBear recursion circuits or Circom Groth16 wrappers
- **WHY:** Every input below `2^k - P` admits a second valid decomposition `x + P` modulo `P`, and un-range-checked output limbs can wrap during packing, enabling an attacker with one valid proof to substitute an arbitrary `ReceiptClaim` digest under the same control root.
- **PROOF:** GHSA-g6qg-9j8p-7j87 (RISC Zero Groth16 wrapper stark_verify.circom and recursion BIT_AND_ELEM non-canonical limb rebinding) ([source](https://github.com/risc0/risc0/security/advisories/GHSA-g6qg-9j8p-7j87))

### `CRYPTO-451` — zkvm_instruction_decoding (`SCAR-S2` · `CODE-PROVABLE:zk_circuit_poc` · `STPA:OMITTED`)
- **DON'T:** NEVER omit decoding/binding constraints separating source register operands (rs1 vs rs2) in 3-register zkVM instruction circuits
- **WHEN:** Implementing 3-register RISC-V arithmetic instructions such as `divu` and `remu` in zkVM circuits
- **WHY:** Missing operand-binding constraints allow a malicious prover to trick the circuit into reading `rs2` in place of `rs1`, falsifying instruction outputs for arbitrary register operations.
- **PROOF:** GHSA-g3qg-6746-3mg9 / CVE-2025-52484 (RISC Zero rv32im 3-register instruction rs1/rs2 confusion) ([source](https://github.com/risc0/risc0/security/advisories/GHSA-g3qg-6746-3mg9))

### `CRYPTO-452` — zkvm_multicycle_execution (`SCAR-S2` · `CODE-PROVABLE:zk_circuit_poc` · `STPA:OMITTED`)
- **DON'T:** NEVER allow a multi-cycle zkVM instruction's continuation major mode to be selected without a cross-cycle constraint proving the previous cycle entered that mode
- **WHEN:** Splitting complex VM instructions across multiple AIR rows using a `major mode` state machine
- **WHY:** Without a backward transition constraint verifying that the prior cycle legitimately selected the continuation mode, a prover can inject arbitrary mid-instruction cycles out of execution order.
- **PROOF:** GHSA-5c79-r6x7-3jx9 (RISC Zero insufficient zkVM validation of multi-step instruction modes) ([source](https://github.com/risc0/risc0/security/advisories/GHSA-5c79-r6x7-3jx9))

### `CRYPTO-480` — zkvm_circuit_constraints (`SCAR-S2` · `CODE-PROVABLE:zk_circuit_poc` · `STPA:OMITTED`)
- **DON'T:** NEVER decompose multi-limb field elements into bytes while omitting byte-range constraints on the most significant byte limb
- **WHEN:** Splitting finite-field limbs like ValU32 into individual byte registers inside zkVM circuits
- **WHY:** Even one unconstrained high byte allows distinct non-byte field values to sum to the same limb modulo the prime, creating multiple valid decompositions that break zkVM instruction soundness.
- **PROOF:** Veridise Critical finding in RISC Zero V2 Zirgen circuits (ExpandU32) found bytes b0-b2 used NondetU8Reg range checks while b3 (b3Top7times2) lacked strict byte bounds in BabyBear. ([source](https://veridise.com/blog/audit-insights/risc-zeros-zk-vm-security-how-veridise-enabled-risc-zero-to-achieve-provable-continuous-zk-security/))

### `CRYPTO-484` — zkevm_state_machines (`SCAR-S2` · `CODE-PROVABLE:zk_circuit_poc` · `STPA:OMITTED`)
- **DON'T:** NEVER constrain Euclidean division via quotient-remainder equations alone in zkEVM state machines without explicit remainder range checks
- **WHEN:** Writing Polynomial Identity Language (PIL) state machines or zkASM free-input evaluators for zkEVMs
- **WHY:** Over a finite field, a=q*d+r has valid solutions for bogus (q, r) pairs unless 0<=r<d and non-wraparound are explicitly constrained, letting provers fabricate EVM arithmetic results.
- **PROOF:** Spearbit Polygon zkEVM PIL/zkASM reviews and USENIX FreeVer research exposed forged execution vectors from unconstrained free inputs and division remainder bounds. ([source](https://www.usenix.org/system/files/usenixsecurity25-peng-xinghao.pdf))

### `CRYPTO-491` — l2_state_diff_da_mismatch (`SCAR-S2` · `CODE-PROVABLE:zk_circuit_poc` · `STPA:OMITTED`)
- **DON'T:** NEVER commit compressed L2 state diffs to L1 without cryptographically binding every deserialized storage-slot update inside the proof.
- **WHEN:** Building validity or ZK rollups that post state diffs rather than full transaction calldata to save L1 data availability gas.
- **WHY:** If L1 state-diff parsing or decompression diverges from what the ZK circuit constrains, or if external DA layers fail to stay pinned to the L1 commitment, an operator can smuggle unproved storage-slot overwrites past the verifier.
- **PROOF:** Rollup security reviews contrast state-diff DA against full calldata rollups, flagging state-diff compression/deserialization mismatches and off-chain DA desync as critical state-corruption risks (ethereum.org, github.com). ([source](https://github.com/truenorth-lj/crypto-project-security-skill/blob/main/docs/examples/grvt-perps.md))

### `CRYPTO-521` — zkvm_precompiles (`SCAR-S2` · `CODE-PROVABLE:zk_circuit_poc` · `STPA:OMITTED`)
- **DON'T:** NEVER allow padding rows to join the instruction-to-precompile lookup or permutation in a zkVM trace
- **WHEN:** Constraining precompile chips and syscall dispatch tables in a zkVM proof system
- **WHY:** Even if a precompile chip fully constrains its arithmetic relation, letting padding rows participate in the syscall lookup or omitting timestamped memory consistency allows a prover to detach precompile outputs from the invoking instruction or inject free-witness memory words.
- **PROOF:** workflows/precompile-review.md step 4 requires instruction row and precompile row to agree on syscall id, timestamp, and argument pointers through a constrained lookup or permutation that padding rows cannot join, and every read/written word to go through the memory consistency argument at the call's timestamp. ([source](https://github.com/Yue-Zhou1/zkcrypto-audit/blob/main/plugins/zk-and-vm-auditors/skills/zkvm-auditor/workflows/precompile-review.md))

### `CRYPTO-523` — zkvm_guest_boundary (`SCAR-S2` · `CODE-PROVABLE:zk_circuit_poc` · `STPA:OMITTED`)
- **DON'T:** NEVER verify non-deterministic host advice in a zkVM guest with a predicate weaker than its full mathematical defining relation
- **WHEN:** Validating host hints or unconstrained-block outputs inside a zkVM guest program
- **WHY:** A prover controls host hints and unconstrained blocks; checking only sortedness without permutation lets the prover drop or fabricate elements, and checking point decompression without the sign rule or modular inverse without the zero case lets downstream signature or arithmetic proofs pass on forged values.
- **PROOF:** workflows/guest-boundary-review.md step 4 documents that an inverse checked by multiplication has a zero case, a sorted list must be checked for both order and permutation of the original, and a decompressed point must be checked against the compressed form including the sign rule; weaker checks are P2 bugs. ([source](https://github.com/Yue-Zhou1/zkcrypto-audit/blob/main/plugins/zk-and-vm-auditors/skills/zkvm-auditor/workflows/guest-boundary-review.md))

### `CRYPTO-527` — fiat_shamir_transcripts (`SCAR-S2` · `CODE-PROVABLE:zk_circuit_poc` · `STPA:OMITTED`)
- **DON'T:** NEVER leave a verifying-key or circuit digest unabsorbed before the first Fiat-Shamir challenge when the key is a prover-supplied input
- **WHEN:** Designing recursive proof verifiers, universal verifiers, or multi-circuit key registries
- **WHY:** Unlike fixed-VK verifiers where key provenance is constant, input-supplied keys give the prover a degree of freedom to pick or grind a verifying key tailored to already-sampled challenges, breaking soundness.
- **PROOF:** workflows/transcript-review.md step 4 states that in recursion, universal verifiers, or key registries where the verifying-key digest (domain size, input count, fixed commitments) is an input rather than a verifier constant, omitting it before the first challenge lets the prover choose the key after seeing challenges. ([source](https://github.com/Yue-Zhou1/zkcrypto-audit/blob/main/plugins/zk-and-vm-auditors/skills/zk-circuit-auditor/workflows/transcript-review.md))

### `CRYPTO-529` — polynomial_commitments (`SCAR-S2` · `CODE-PROVABLE:zk_circuit_poc` · `STPA:BAD-TIMING`)
- **DON'T:** NEVER allow a KZG/PCS evaluation point to come from the proof or be sampled before absorbing the opened commitments into the transcript
- **WHEN:** Implementing or auditing KZG, FRI, or IPA polynomial commitment verifiers and batch opening checks
- **WHY:** If the prover controls the opening point or learns it before committing to the polynomial being opened, it can construct a forged polynomial matching the claimed evaluation at that specific point without satisfying the circuit constraints globally.
- **PROOF:** workflows/setup-review.md steps 4-5 require every parsed proof element to appear in the verification equation and require each opening point to be derived by the verifier from the transcript after the opened commitments are absorbed (or be a fixed function of such a point and the domain generator). ([source](https://github.com/Yue-Zhou1/zkcrypto-audit/blob/main/plugins/zk-and-vm-auditors/skills/zk-circuit-auditor/workflows/setup-review.md))

### `CRYPTO-530` — stark_air_soundness (`SCAR-S2` · `CODE-PROVABLE:zk_circuit_poc` · `STPA:BAD-TIMING`)
- **DON'T:** NEVER sample STARK FRI query indices before absorbing the final FRI commitment and proof-of-work grinding nonce, or trust proof-supplied domain roots
- **WHEN:** Building or auditing STARK and FRI low-degree testing verifiers
- **WHY:** Drawing FRI query positions prior to the final layer commitment or PoW nonce lets a malicious prover tailor the final polynomial or grind the nonce to dodge failing queries, while proof-supplied roots let the prover verify over a trivial or mismatched evaluation domain.
- **PROOF:** workflows/stark-air-review.md steps 6 and 8 require query positions to be drawn only after the final FRI commitment and proof-of-work nonce, and mandate that every domain size, generator, field, and root come from the protocol definition rather than the proof. ([source](https://github.com/Yue-Zhou1/zkcrypto-audit/blob/main/plugins/zk-and-vm-auditors/skills/zk-circuit-auditor/workflows/stark-air-review.md))

### `CRYPTO-531` — stark_air_soundness (`SCAR-S2` · `CODE-PROVABLE:zk_circuit_poc` · `STPA:OMITTED`)
- **DON'T:** NEVER reuse a single FRI folding challenge across multiple folding layers or undercompute max constraint degree times selector factors
- **WHEN:** Configuring FRI folding schedules, blowup factors, and AIR composition polynomials
- **WHY:** Reusing folding challenges collapses multi-round proximity soundness across layers, and an underestimated degree bound causes low-degree testing with the configured blowup factor to accept high-degree non-vanishing constraint residues.
- **PROOF:** references/stark-air-patterns.md A3 and A5 warn against reusing folding challenges across FRI layers instead of drawing fresh challenges after each layer commitment, and against declaring a composition degree bound smaller than actual constraint degree times selector/periodic factors. ([source](https://github.com/Yue-Zhou1/zkcrypto-audit/blob/main/plugins/zk-and-vm-auditors/skills/zk-circuit-auditor/references/stark-air-patterns.md))

### `CRYPTO-532` — stark_air_soundness (`SCAR-S2` · `CODE-PROVABLE:zk_circuit_poc` · `STPA:OMITTED`)
- **DON'T:** NEVER pad a STARK trace with selector-gated disabled rows without constraining the selector column itself to its intended monotone shape
- **WHEN:** Padding variable-length execution traces to a power of two in custom AIR systems
- **WHY:** If the prover supplies the selector column and no transition constraint forces it to stay 1 until a single 1->0 boundary, the prover can set the selector to 0 on arbitrary execution rows and bypass transition constraints completely.
- **PROOF:** references/stark-air-patterns.md A2 ('Trace padding and selector abuse') documents that disabling constraints via padding selectors without constraining the selector column (e.g., monotone 1->0) allows the prover to turn constraints off inside the active trace region. ([source](https://github.com/Yue-Zhou1/zkcrypto-audit/blob/main/plugins/zk-and-vm-auditors/skills/zk-circuit-auditor/references/stark-air-patterns.md))

### `CRYPTO-534` — plonky2_recursion (`SCAR-S2` · `CODE-PROVABLE:zk_circuit_poc` · `STPA:OMITTED`)
- **DON'T:** NEVER wrap a 64-bit Goldilocks plonky2 proof inside a BN254 SNARK without range-checking every emulated element to the Goldilocks prime
- **WHEN:** Verifying recursive plonky2 proofs inside a larger-field outer SNARK such as BN254 Groth16/PLONK
- **WHY:** Plonky2 proves relations over the 64-bit Goldilocks prime, not BN254; without canonical Goldilocks range checks in the outer BN254 circuit, a prover injects large BN254 scalars that satisfy native arithmetic but forge wrapped Goldilocks computations.
- **PROOF:** references/plonky2-patterns.md ('Target Field Selection') explains that Ethereum wrappers emulate Goldilocks (p = 2^64 - 2^32 + 1) inside BN254, where an un-range-checked emulated element becomes an arbitrary BN254 scalar allowing relations modulo Goldilocks to be forged. ([source](https://github.com/Yue-Zhou1/zkcrypto-audit/blob/main/plugins/zk-and-vm-auditors/skills/zk-circuit-auditor/references/plonky2-patterns.md))

### `CRYPTO-535` — plonky2_recursion (`SCAR-S2` · `CODE-PROVABLE:zk_circuit_poc` · `STPA:OMITTED`)
- **DON'T:** NEVER trust custom gate degree() declarations or un-constrained plonky2 witness generators without verifying the true polynomial degree
- **WHEN:** Authoring custom gates and witness generators in plonky2 or porting circuits to plonky3
- **WHY:** Because CircuitBuilder::build only panics based on the self-reported degree() return value, an underreported custom gate degree silently violates max_quotient_degree_factor and breaks FRI soundness without any build-time error.
- **PROOF:** references/plonky2-patterns.md notes that CircuitBuilder::build trusts the value a custom gate's degree() method reports rather than measuring the polynomial degree (requiring test_low_degree), and warns that add_simple_generator / add_virtual_target assign witness values with no constraining gate. ([source](https://github.com/Yue-Zhou1/zkcrypto-audit/blob/main/plugins/zk-and-vm-auditors/skills/zk-circuit-auditor/references/plonky2-patterns.md))

### `CRYPTO-538` — verifier_soundness (`SCAR-S2` · `CODE-PROVABLE:zk_circuit_poc` · `STPA:BAD-TIMING`)
- **DON'T:** NEVER squeeze batching or aggregation challenges before absorbing every batch proof and public input, or fall back to default values on proof parse failure
- **WHEN:** Implementing proof aggregators, batch verifiers, and proof-element deserializers
- **WHY:** Early batch challenges let provers adapt remaining proofs to cancel errors, while continuing with zero or identity defaults on deserialization failure turns malformed proof inputs into trivially satisfied pairing or group checks.
- **PROOF:** zk-circuit-auditor/references/finding-patterns.md P3 and P4 document batching 'frozen heart' attacks when challenges precede fixing all proofs/inputs, and default-collapse bugs where failed commitment/point/scalar decoding continues with identity point, zero scalar, or empty vector. ([source](https://github.com/Yue-Zhou1/zkcrypto-audit/blob/main/plugins/zk-and-vm-auditors/skills/zk-circuit-auditor/references/finding-patterns.md))

### `CRYPTO-540` — arkworks_r1cs (`SCAR-S2` · `CODE-PROVABLE:zk_circuit_poc` · `STPA:OVERDONE`)
- **DON'T:** NEVER leave an earlier Groth16 verifying key deployed after modifying an arkworks circuit, or mix AllocVar variables across different ConstraintSystemRef instances
- **WHEN:** Composing arkworks gadgets and upgrading Groth16 circuits in production deployments
- **WHY:** Unlike incompatible code updates that merely fail verification, a stale on-chain Groth16 verifying key continues to accept proofs from the pre-patch proving key, silently nullifying security-critical constraint fixes, while cross-CS variables silently drop constraints at synthesis time.
- **PROOF:** references/arkworks-patterns.md warns that calling a gadget with variables allocated in a different ConstraintSystemRef silently generates wrong constraints with no compile error, and an old Groth16 verifying key still accepts proofs generated with the old proving key that bypass newly added constraints. ([source](https://github.com/Yue-Zhou1/zkcrypto-audit/blob/main/plugins/zk-and-vm-auditors/skills/zk-circuit-auditor/references/arkworks-patterns.md))

### `CRYPTO-541` — sparse_state_transitions (`SCAR-S2` · `CODE-PROVABLE:zk_circuit_poc` · `STPA:OMITTED`)
- **DON'T:** NEVER treat a sparse Merkle witness omission or aggregate iteration over witnessed entries as proof that an omitted key is absent or uninvolved in the old root
- **WHEN:** Auditing zkVM state-transition guests that reconstruct Merkle state from sparse prover-supplied witnesses
- **WHY:** A malicious prover can omit an active state entry inside an unexpanded sibling hash while still reproducing the exact old state root, causing fail-default reads (`None` -> no cap/zero balance) or aggregate accruals and solvency checks to compute wrong transitions.
- **PROOF:** workflows/sparse-witness-review.md explains that a sparse witness proves included entries are in the old root, not that it contains every entry: live keys can ride inside opaque sibling hashes so default-returning single-key reads or aggregate iter()/len() calls silently omit live balances, caps, or accruals. ([source](https://github.com/Yue-Zhou1/zkcrypto-audit/blob/main/plugins/zk-and-vm-auditors/skills/proven-state-transition-auditor/workflows/sparse-witness-review.md))

### `CRYPTO-174` — halo2_rotation_region_bleed (`SCAR-S2` · `CODE-PROVABLE:zk_circuit_poc` · `STPA:OMITTED`)
- **DON'T:** NEVER use Halo2 Rotation::next() or Rotation::prev() in a custom gate without isolating boundary rows against adjacent SimpleFloorPlanner regions
- **WHEN:** Designing multi-row custom gates in Halo2 chips that share advice columns across dynamically laid-out regions
- **WHY:** Dynamic floorplanners pack regions tightly across rows, so a selector enabled on the first or last row of a region causes Rotation::prev() or Rotation::next() to read advice cells belonging to a completely different gadget, creating silent cross-circuit witness bleed or unsatisfiable constraints.
- **PROOF:** zkSecurity Halo2 common vulnerabilities analysis on layouter region allocation (SimpleFloorPlanner) and cross-gadget rotation boundary overflows. ([source](https://zksecurity.io/learn/auditing-halo2-and-plonkish-circuits/))

### `CRYPTO-175` — halo2_ungated_lookup_zero_row (`SCAR-S2` · `CODE-PROVABLE:zk_circuit_poc` · `STPA:OMITTED`)
- **DON'T:** NEVER write a Halo2 lookup argument whose disabled selector rows or input expressions default to zero unless the all-zero tuple is explicitly valid or table-gated
- **WHEN:** Constructing custom Halo2 Plookup / LogUp tuple lookups for zkEVM opcodes, bit tables, or range tables
- **WHY:** When a lookup expression is multiplied by an inactive selector (producing zero) and empty table rows also hold zero, or when a table column is not gated by a dedicated table selector, dummy rows let provers smuggle unvalidated zeroed tuples or fabricate opcode transitions.
- **PROOF:** zkSecurity Halo2 lookup soundness guide documenting vacuous zero-row lookup passes when table or input expressions lack dedicated selector gating. ([source](https://zksecurity.io/learn/auditing-halo2-and-plonkish-circuits/))

### `CRYPTO-186` — groth16_circuit_aliasing (`SCAR-S2` · `CODE-PROVABLE:zk_circuit_poc` · `STPA:OMITTED`)
- **DON'T:** NEVER leave public input wires absent from R1CS constraints or linearly dependent with constant wires when compiling Groth16 verification keys.
- **WHEN:** When authoring Circom or custom R1CS circuits with pass-through or unused public signals.
- **WHY:** Unconstrained or linearly dependent public wires can collapse verification-key IC points to infinity or let attackers substitute public inputs arbitrarily.
- **PROOF:** 0xPARC and zkSecurity circuit audits document Groth16 R1CS linear-dependency vulnerabilities requiring dummy constraints such as 1 * 0 = 0 or signal squaring. ([source](https://zksecurity.io/learn/auditing-circom-circuits/))

### `CRYPTO-188` — fri_soundness_verification (`SCAR-S2` · `CODE-PROVABLE:zk_circuit_poc` · `STPA:OMITTED`)
- **DON'T:** NEVER accept a FRI proof without explicitly asserting that the committed final polynomial length matches the configured maximum degree bound.
- **WHEN:** When verifying the terminal step of a FRI low-degree test in native or recursive STARK verifiers.
- **WHY:** Omitting the length assertion lets a malicious prover submit an oversized higher-degree final polynomial that passes terminal evaluation checks.
- **PROOF:** zkSecurity Plonky3 FRI vulnerability disclosure documented omitted proof.final_poly.len() == config.final_poly_len() checks prior to OpenVM v1.2.0 patches. ([source](https://forum.scroll.io/t/security-council-report-scroll-mainnet-emergency-upgrade-on-2025-05-26/810))

### `CRYPTO-190` — hypernova_protostar_folding (`SCAR-S2` · `CODE-PROVABLE:zk_circuit_poc` · `STPA:OMITTED`)
- **DON'T:** NEVER allow unconstrained intermediate wires or unverified cross-term commitments during step-to-step accumulation in CCS or PLONK-ish folding.
- **WHEN:** When implementing relaxed PLONK, CCS multilinear sum-check folding (HyperNova), or high-degree gate accumulation (ProtoStar).
- **WHY:** Unbound cross-term commitments or missing accumulation error checks let a prover inject slack into relaxed accumulators that bypasses the final decider.
- **PROOF:** Analyses of HyperNova, ProtoStar, and ProtoGalaxy highlight special-soundness error bounds and strict cross-term commitment checks across accumulation steps. ([source](https://drops.dagstuhl.de/storage/00lipics/lipics-vol325-itcs2025/LIPIcs.ITCS.2025.23/LIPIcs.ITCS.2025.23.pdf))

### `CRYPTO-276` — algebraic_hashes (`SCAR-S2` · `CODE-PROVABLE:crypto_poc_script` · `STPA:OMITTED`)
- **DON'T:** NEVER permit an algebraic Poseidon sponge wrapper to absorb unpadded variable-length field arrays or bypass permutation on edge-case zero-length squeeze calls.
- **WHEN:** Wrapping Poseidon permutations in stateful sponge APIs for variable-length field-element hashing or Fiat-Shamir transcripts.
- **WHY:** Unpadded variable-length absorption allows appending zero field elements without altering the rate state (trivial collisions), while unguarded zero-squeeze or state-alignment edge cases skip permutations or desynchronize native vs. circuit digests.
- **PROOF:** FuzzingLabs' security audit of Arkworks cryptographic sponge libraries uncovered edge-case bugs in Poseidon sponge squeezing (including zero-element squeezes) alongside field encoding and ZK circuit mismatch vulnerabilities. ([source](https://fuzzinglabs.com/poseidon-sponge-bugs-arkworks-cryptography-zkp/))

### `CRYPTO-419` — zkevm_air_pil_constraints (`SCAR-S2` · `CODE-PROVABLE:zk_circuit_poc` · `STPA:OMITTED`)
- **DON'T:** NEVER leave sign-indicator polynomials like isNeg unconstrained in arithmetic intermediate representations without enforcing isNeg * (1 - isNeg) = 0.
- **WHEN:** Encoding signed arithmetic or free-input checks in zkEVM ROM and PIL constraints where a sign flag governs control-flow or address calculations.
- **WHY:** Without a quadratic boolean constraint, a malicious prover can assign non-binary field elements to isNeg alongside free ROM inputs and hijack execution flow to jump to an arbitrary ROM address.
- **PROOF:** 0xPARC/zk-bug-tracker README.md bug '23. Polygon zkEVM: Missing constraint in PIL leading to execution flow hijak' (Hexens audit). ([source](https://github.com/0xPARC/zk-bug-tracker/blob/main/README.md))

### `CRYPTO-422` — halo2_circuit_engineering (`SCAR-S2` · `CODE-PROVABLE:zk_circuit_poc` · `STPA:OMITTED`)
- **DON'T:** NEVER derive a witness cell (such as a low byte shf0) during Halo2 assign_exec_step from another cell without adding an explicit constraint in configure.
- **WHEN:** Writing Halo2 gadgets where witness synthesis in assign() is decoupled from polynomial gates in configure() and cheap derived cells are constrained downstream.
- **WHY:** Honest prover tests always pass because assign() computes consistent values, but a malicious prover can fork the witness generator to assign arbitrary values to the unconstrained cell (e.g., proving 2 << 1 == 8).
- **PROOF:** 0xPARC/zk-bug-tracker README.md bug '16. PSE & Scroll zkEVM: Missing Constraint' (zkevm-circuits issue #1124, shf0 vs shift.le_bytes[0]). ([source](https://github.com/0xPARC/zk-bug-tracker/blob/main/README.md))

### `CRYPTO-423` — halo2_circuit_engineering (`SCAR-S2` · `CODE-PROVABLE:zk_circuit_poc` · `STPA:WRONG-REGIME`)
- **DON'T:** NEVER constrain a Halo2 sub-gadget's boolean output against an advice cell populated during witness generation instead of a fixed constant or directly asserting lt == 1.
- **WHEN:** Validating solvency or threshold inequalities in Halo2 using an external LessThan chip whose output is checked via a custom gate.
- **WHY:** A custom gate checking lt - check == 0 only enforces equality with whatever the prover writes into the advice column check, allowing a malicious prover to assign check = 0 and pass verification when assets_sum < liabilities_sum.
- **PROOF:** 0xPARC/zk-bug-tracker README.md bug '19. Summa: Unconstrained Constants Assignemnt'. ([source](https://github.com/0xPARC/zk-bug-tracker/blob/main/README.md))

### `CRYPTO-424` — zk_nullifier_design (`SCAR-S2` · `CODE-PROVABLE:zk_circuit_poc` · `STPA:OMITTED`)
- **DON'T:** NEVER derive a ZK nullifier from a note commitment's Merkle tree index without explicitly constraining the index's bit length in the circuit.
- **WHEN:** Computing deterministic nullifiers in shielded-note protocols under the assumption that tree leaf indices fit within a fixed width like 32 bits.
- **WHY:** Without a 32-bit range constraint on the index signal, an attacker can feed an index exceeding 32 bits for the same note commitment and generate distinct valid nullifiers, enabling repeated double-spending.
- **PROOF:** 0xPARC/zk-bug-tracker README.md bug '6. Aztec 2.0: Missing Bit Length Check / Nondeterministic Nullifier'. ([source](https://github.com/0xPARC/zk-bug-tracker/blob/main/README.md))

### `CRYPTO-425` — zk_bigint_arithmetic (`SCAR-S2` · `CODE-PROVABLE:zk_circuit_poc` · `STPA:OMITTED`)
- **DON'T:** NEVER constrain big-integer modular reduction solely via the algebraic relation a = q * b + r without bit-length and range bounds on the remainder r.
- **WHEN:** Implementing multi-limb BigMod arithmetic in SNARK circuits for integers exceeding the native scalar field order.
- **WHY:** Omitting the output bit-length check allows a malicious prover to supply an unexpectedly large remainder value (violating canonical bounds) that still satisfies a = q * b + r and breaks downstream cryptographic assumptions.
- **PROOF:** 0xPARC/zk-bug-tracker README.md bug '2. BigInt: Missing Bit Length Check' (identified by Andrew He and Veridise). ([source](https://github.com/0xPARC/zk-bug-tracker/blob/main/README.md))

### `CRYPTO-427` — plonk_zero_knowledge (`SCAR-S2` · `CODE-PROVABLE:zk_circuit_poc` · `STPA:OMITTED`)
- **DON'T:** NEVER ship a Plonk prover that implements only the polynomial commitment and succinctness constraints without adding random blinding shifts to the prover polynomials.
- **WHEN:** Implementing Plonk from scratch for privacy-preserving applications where proof transcripts are publicly observable on-chain.
- **WHY:** Succinctness alone does not guarantee zero-knowledge; omitting the secret polynomial blinding shifts leaks linear combinations of witness evaluations in the proof, allowing attackers to extract private witness values.
- **PROOF:** 0xPARC/zk-bug-tracker README.md bug '17. Dusk Network: Missing Blinding Factors'. ([source](https://github.com/0xPARC/zk-bug-tracker/blob/main/README.md))

### `CRYPTO-428` — zkevm_rom_context_management (`SCAR-S2` · `CODE-PROVABLE:zk_circuit_poc` · `STPA:OMITTED`)
- **DON'T:** NEVER jump to a gas-accounting subroutine in zkEVM assembly without saving the caller's originCTX register, especially when L1 forced-batch fallback allows anyone to self-sequence.
- **WHEN:** Managing virtual call-context registers across subroutines in zkEVM ROM alongside permissionless L1 forced-batch sequencing timeouts.
- **WHY:** Clobbering originCTX before handleGas credits an arbitrary ether amount to the sequencer address, and when the trusted sequencer ignores state.forced_batch, any attacker can force a batch, wait out the timeout, self-sequence it, and drain the bridge.
- **PROOF:** 0xPARC/zk-bug-tracker README.md bug '22. Polygon zkEVM: Incorrect CTX assignation leading to addition of random amount of ether to the sequencer balance' (Hexens audit, identity.zkasm). ([source](https://github.com/0xPARC/zk-bug-tracker/blob/main/README.md))

### `CRYPTO-450` — zkvm_arithmetic_circuits (`SCAR-S2` · `CODE-PROVABLE:zk_circuit_poc` · `STPA:OMITTED`)
- **DON'T:** NEVER leave signed integer division edge cases or division-by-zero outputs underconstrained to admit multiple satisfying witness values in a zkVM circuit
- **WHEN:** Constraining signed division or remainder instructions in an ISA AIR circuit
- **WHY:** Any input that permits two distinct solutions under the circuit's inequalities or omits deterministic division-by-zero semantics lets a malicious prover pick a fraudulent quotient/remainder that passes verification.
- **PROOF:** GHSA-f6rc-24x4-ppxp / CVE-2025-54873 (RISC Zero underconstrained signed division and division by zero found via Picus) ([source](https://github.com/risc0/risc0/security/advisories/GHSA-f6rc-24x4-ppxp))

### `CRYPTO-455` — zkvm_syscall_air (`SCAR-S2` · `CODE-PROVABLE:zk_circuit_poc` · `STPA:OMITTED`)
- **DON'T:** NEVER reconstruct a permission bitmask from boolean columns in an AIR without also enforcing the executor's permitted-combinations polynomial whitelist
- **WHEN:** Constraining `mprotect` or page-permission flags via separate R/W/X boolean witness columns in a zkVM AIR
- **WHY:** When downstream page-access rows only check a bitmask subset (`access_perms & page_prot == access_perms`), omitting the whitelist constraint lets the AIR accept forbidden combinations like `W|X` or `RWX` that the VM executor rejects.
- **PROOF:** succinctlabs/sp1#3020 (mprotect AIR missing PERMITTED_PROTS membership constraint) ([source](https://github.com/succinctlabs/sp1/issues/3020))

### `CRYPTO-456` — zkvm_testing_harness (`SCAR-S2` · `CODE-PROVABLE:zk_circuit_poc` · `STPA:WRONG-REGIME`)
- **DON'T:** NEVER rely on zkVM execute()-stage runs as negative tests for deferred or recursive proof verification when the executor stubs verification syscalls as no-ops
- **WHEN:** Writing negative tests or CI checks for programs calling `verify_sp1_proof` by running only the fast executor stage
- **WHY:** Because the executor treats `VERIFY_SP1_PROOF` and `COMMIT_DEFERRED_PROOFS` as no-ops, forged `(vkey, pv_digest)` pairs exit cleanly with code 0 and identical metrics, masking verification bugs until full recursive proving.
- **PROOF:** succinctlabs/sp1#2922 (deferred_proof_verification documented on executor but VERIFY_SP1_PROOF is a no-op in execute()) ([source](https://github.com/succinctlabs/sp1/issues/2922))

### `CRYPTO-477` — halo2_plonkish_circuits (`SCAR-S2` · `CODE-PROVABLE:zk_circuit_poc` · `STPA:OMITTED`)
- **DON'T:** DO NOT populate advice cells in Halo2 synthesize without enforcing matching constrain_instance and selector bounds inside configure
- **WHEN:** Authoring PLONKish arithmetic circuits in Halo2 where layout assignment is decoupled from gate configuration
- **WHY:** Prover unit tests compute correct witness assignments during synthesize and pass verification, concealing that omitted copy or selector constraints allow forged proofs against arbitrary public instances.
- **PROOF:** Zellic Scroll/Nebra Halo2 audits and Kudelski Security Halo2 analyses documented proof forgery from mismatched configure/synthesize blocks omitting constrain_instance or selector guards. ([source](https://kudelskisecurity.com/research/on-the-security-of-halo2-proof-system))

### `CRYPTO-481` — zk_determinism_verification (`SCAR-S2` · `CODE-PROVABLE:zk_circuit_poc` · `STPA:OMITTED`)
- **DON'T:** DO NOT rely on honest-witness unit tests to validate ZK circuit soundness instead of checking output determinism with SMT solvers
- **WHEN:** Building CI verification suites for Circom, Zirgen, or Halo2 zero-knowledge circuits
- **WHY:** Positive tests prove only completeness on honest traces, whereas under-constrained bugs leave extra witness solutions for identical public inputs that only formal uniqueness checks expose.
- **PROOF:** Veridise Picus audit telemetry shows 96% to 97% of circuit-layer bugs are under-constrained non-determinism and ZK projects have ~2x the critical bug rate of smart contracts. ([source](https://veridise.com/blog/audit-insights/risc-zeros-zk-vm-security-how-veridise-enabled-risc-zero-to-achieve-provable-continuous-zk-security/))

### `CRYPTO-482` — zk_regex_dkim_circuits (`SCAR-S2` · `CODE-PROVABLE:zk_circuit_poc` · `STPA:OMITTED`)
- **DON'T:** NEVER leave regex DFA transitions or email header-masking selectors partially unconstrained in zero-knowledge DKIM verification circuits
- **WHEN:** Proving regex extraction over DKIM-signed email headers inside Circom or Halo2 account-recovery circuits
- **WHY:** Loose selector activations or unmasked header indices let a prover match unintended substrings outside the DKIM-signed field boundaries and forge account-recovery or guardian proofs.
- **PROOF:** Zellic security assessment of ZK Email (ether-email-auth) uncovered high-severity circuit soundness issues in regex compilation constraints, header-masking routines, and DoH DKIM key lookups. ([source](https://zk.email/changelogs))

### `CRYPTO-522` — zkvm_precompiles (`SCAR-S2` · `CODE-PROVABLE:zk_circuit_poc` · `STPA:OMITTED`)
- **DON'T:** NEVER leave elliptic-curve or field-arithmetic precompile preconditions solely to a guest wrapper crate without enforcing them in the chip or call site
- **WHEN:** Integrating or auditing accelerated curve, hash, or big-int precompiles in a zkVM
- **WHY:** Incomplete addition formulas and unreduced limb circuits silently accept forged results on identity, equal, opposite, or off-curve inputs, and guests calling syscalls directly bypass any preconditions only enforced inside higher-level wrapper crates.
- **PROOF:** workflows/precompile-review.md steps 4-5 and zkvm-auditor/references/finding-patterns.md P4 flag precompiles that omit edge-input checks (identity, equal or opposite operands under incomplete addition formulas, zero, off-curve or unreduced inputs) or delegate preconditions to a caller that does not check them. ([source](https://github.com/Yue-Zhou1/zkcrypto-audit/blob/main/plugins/zk-and-vm-auditors/skills/zkvm-auditor/workflows/precompile-review.md))

### `CRYPTO-524` — zkvm_liveness (`SCAR-S2` · `CODE-PROVABLE:zk_circuit_poc` · `STPA:OMITTED`)
- **DON'T:** NEVER omit Cargo [patch] target resolution checks or size zkVM batches solely by operation count instead of worst-case cycle cost
- **WHEN:** Deploying zkVM guest crates with patched crypto crates and batch settlement limits
- **WHY:** If a precompile patch silently fails to resolve for the guest target triple, execution falls back to unaccelerated software cycles, causing batches sized only by operation count to blow the prover's budget and halt settlement indefinitely.
- **PROOF:** references/zkvm-checklist.md ('Proving cost and liveness') notes that an unresolved precompile [patch] for the guest target causes a cost regression that can turn into a liveness failure, and requires batch sizing by measured per-operation cycle cost so worst-case legal batches fit the prover budget. ([source](https://github.com/Yue-Zhou1/zkcrypto-audit/blob/main/plugins/zk-and-vm-auditors/skills/zkvm-auditor/references/zkvm-checklist.md))

### `CRYPTO-525` — zkevm_equivalence (`SCAR-S2` · `CODE-PROVABLE:zk_circuit_poc` · `STPA:WRONG-REGIME`)
- **DON'T:** NEVER implement zkEVM memory expansion with divergent MSIZE word-rounding, quadratic cost formulas, or non-zeroed expanded bytes
- **WHEN:** Proving EVM-equivalent execution traces in a zkEVM circuit or VM
- **WHY:** An out-of-gas divergence on large memory offsets alters control flow to prove an execution mainnet rejects, while failing to zero-fill expanded memory leaks prover-chosen garbage bytes into subsequent reads.
- **PROOF:** references/zkevm-patterns.md Z3 ('Memory-expansion mismatch') identifies divergent MSIZE word-boundary rounding, quadratic cost terms on large offsets, and unzeroed expanded memory as both gas-accounting (Z2) and state-data divergence vectors. ([source](https://github.com/Yue-Zhou1/zkcrypto-audit/blob/main/plugins/zk-and-vm-auditors/skills/zkvm-auditor/references/zkevm-patterns.md))

### `CRYPTO-528` — fiat_shamir_transcripts (`SCAR-S2` · `CODE-PROVABLE:zk_circuit_poc` · `STPA:OMITTED`)
- **DON'T:** NEVER absorb unprefixed variable-length public-input lists or caller-supplied digests in place of raw public inputs in a Fiat-Shamir transcript
- **WHEN:** Serializing public inputs and statement metadata into a proof system's Fiat-Shamir transcript
- **WHY:** Ambiguous concatenation of variable-length arrays or accepting an unverified pre-hashed digest creates second-preimage or boundary-shift collisions where two different statements produce the same challenge stream.
- **PROOF:** workflows/transcript-review.md step 3 instructs auditors to break transcripts by constructing two distinct statements that absorb identical bytes via unprefixed variable-length lists, truncated hashes, or caller-supplied digests absorbed in place of the underlying inputs. ([source](https://github.com/Yue-Zhou1/zkcrypto-audit/blob/main/plugins/zk-and-vm-auditors/skills/zk-circuit-auditor/workflows/transcript-review.md))

### `CRYPTO-533` — constraint_completeness (`SCAR-S2` · `CODE-PROVABLE:zk_circuit_poc` · `STPA:OMITTED`)
- **DON'T:** NEVER rely on unreduced non-native field limbs or un-tagged default lookup rows when checking equality or gating inactive lookups
- **WHEN:** Implementing non-native field arithmetic and padded lookup arguments in ZK circuits
- **WHY:** Multiple unreduced limb representations (x and x + q) represent the same foreign field element and break equality-based constraints, while an untagged dummy row in a lookup table lets a prover satisfy active lookups with inactive padding values.
- **PROOF:** zk-circuit-auditor/references/zk-checklist.md requires every limb and carry to be range-checked without overflowing the native modulus, canonical reduction below the foreign modulus wherever equality is relied on, and ensuring a default row added for inactive lookups cannot satisfy an active one. ([source](https://github.com/Yue-Zhou1/zkcrypto-audit/blob/main/plugins/zk-and-vm-auditors/skills/zk-circuit-auditor/references/zk-checklist.md))

### `CRYPTO-537` — halo2_plonkish_circuits (`SCAR-S2` · `CODE-PROVABLE:zk_circuit_poc` · `STPA:OMITTED`)
- **DON'T:** NEVER build a PSE Halo2 lookup_any table from advice columns without tagging every row with a fixed column or selector included in the lookup
- **WHEN:** Using dynamic lookup_any tables in PSE Halo2 or migrating circuits between Halo2 forks
- **WHY:** Without a fixed selector or tag included inside the lookup tuple, a malicious prover can populate arbitrary entries in the advice-backed lookup table and prove lookups against fabricated values.
- **PROOF:** references/halo2-patterns.md ('Fork API Divergence') explains that unlike Zcash's fixed TableColumn lookup, PSE's lookup_any accepts dynamic advice expressions, making prover-filled tables unsound unless rows are tagged by a fixed column or selector and that tag is constrained in the lookup. ([source](https://github.com/Yue-Zhou1/zkcrypto-audit/blob/main/plugins/zk-and-vm-auditors/skills/zk-circuit-auditor/references/halo2-patterns.md))

### `CRYPTO-454` — zkvm_host_guest_boundary (`SCAR-S2` · `CODE-PROVABLE:zk_circuit_poc` · `STPA:WRONG-REGIME`)
- **DON'T:** NEVER enable POSIX environment or CLI argument syscalls (getenv, argc, argv) by default in zkVM guest runtimes
- **WHEN:** Building POSIX-compatible zkVM guest environments or porting standard CLI code to run inside a zkVM
- **WHY:** Unlike native OS execution where env vars and argv come from a trusted launcher, the zkVM host is an untrusted prover who can manipulate default-enabled env/args to subvert guest logic.
- **PROOF:** GHSA-349p-x622-29x6 (RISC Zero possible abuse of sys_getnv / sys_argc / sys_argv by malicious proving hosts) ([source](https://github.com/risc0/risc0/security/advisories/GHSA-349p-x622-29x6))

## 6. FHE (CKKS/BFV/TFHE), Lattices & Post-Quantum Crypto (`67` walls · `19` Diamond S3)
> **Target / Criterion:** IND-CPA-D Noise Budget, Lattice Reduction Margin

### `CRYPTO-121` — barrett_modular_reduction (`DIAMOND-S3` · `CODE-PROVABLE:z3_smt` · `STPA:WRONG-REGIME`)
- **DON'T:** NEVER assume a single conditional subtraction suffices in Barrett modular reduction when d / 2^L + 2^X / p >= 1.
- **WHEN:** Implementing or calling 32-bit Barrett modular multiplication/accumulation (such as concrete_ntt::prime32::Plan::mul_accumulate) with 31-bit primes.
- **WHY:** Barrett reduction only guarantees a quasi-reduced output c + epsilon * p in [0, 3p - 1) where epsilon is in {0, 1, 2}; with only one conditional subtraction, boundary inputs return a value off by 2 * (2^31 - p) (wrapped modulo 2^32), silently corrupting NTT outputs.
- **PROOF:** zama-ai/tfhe-rs#2037: concrete_ntt::prime32::Plan::mul_accumulate with p = 0x7fe0_1001, polynomial_size = 1024, and value = 0x6e63593a panics with 360086499 != 364272609 (difference 4186110 = 2 * (0x8000_0000 - 0x7fe0_1001)). ([source](https://github.com/zama-ai/tfhe-rs/issues/2037))

### `CRYPTO-122` — ntt_fixed_width_arithmetic (`DIAMOND-S3` · `CODE-PROVABLE:z3_smt` · `STPA:WRONG-REGIME`)
- **DON'T:** NEVER size a 32-bit Barrett intermediate product for a 31-bit prime while expecting single-subtraction reduction.
- **WHEN:** Designing fixed-width 32-bit modular arithmetic for 31-bit NTT primes where step 1 shifts by X and intermediate width is L.
- **WHY:** Ensuring one conditional subtraction suffices requires d / 2^L + 2^X / p < 1, which increases the intermediate multiplication beyond 32 bits for a 31-bit prime; staying within 32 bits leaves insufficient bits in the intermediate result to even see that two subtractions are needed.
- **PROOF:** zama-ai/tfhe-rs#2037: inequality d / 2^L + 2^X / p < 1 demonstrates that 31-bit primes push single-subtraction multiplication past 32 bits and leave too few intermediate bits to detect two subtractions. ([source](https://github.com/zama-ai/tfhe-rs/issues/2037))

### `CRYPTO-149` — ckks_approximate_decryption (`DIAMOND-S3` · `CODE-PROVABLE:crypto_poc_script` · `STPA:OMITTED`)
- **DON'T:** NEVER publish or share CKKS decrypted outputs under standard IND-CPA security assumptions without CPAD defenses
- **WHEN:** Deploying CKKS in ML inference, statistics, or multi-party pipelines where any untrusted party sees decrypted values
- **WHY:** CKKS treats RLWE error as numerical approximation noise, so raw decrypted plaintexts expose linear equations in the secret key s via the least significant noise bits, allowing full key recovery.
- **PROOF:** Li & Micciancio (EUROCRYPT 2021, IACR ePrint 2020/1533) proved CKKS is IND-CPA secure yet suffers practical passive key recovery when decryption results of evaluated ciphertexts are shared or observed. ([source](https://eprint.iacr.org/2020/1533))

### `CRYPTO-151` — exact_fhe_cpad (`DIAMOND-S3` · `CODE-PROVABLE:crypto_poc_script` · `STPA:OMITTED`)
- **DON'T:** NEVER assume exact discrete FHE schemes like BFV, BGV, or TFHE are immune to CPAD key-recovery attacks
- **WHEN:** Exposing homomorphic evaluation plus decryption results in BFV, BGV, or TFHE deployments without CPAD mitigations
- **WHY:** Adversarially engineered ciphertexts can be pushed to decryption-error boundaries across repeated queries, converting exact decryption outcomes into a side channel that reconstructs the secret key.
- **PROOF:** Checri, Sirdey, Boudguiga, and Bultel (CRYPTO 2024) recovered full secret keys on SEAL (BFV/BGV), OpenFHE (BFV/BGV), Lattigo (BFV), and TFHElib in minutes to ~1 hour using thousands of ciphertexts and up to ~1M queries. ([source](https://cea.hal.science/cea-04706832/document))

### `CRYPTO-155` — ntru_subfield_lattice (`DIAMOND-S3` · `CODE-PROVABLE:crypto_poc_script` · `STPA:OVERDONE`)
- **DON'T:** NEVER instantiate NTRU-based FHE schemes with an overstretched modulus q relative to ring dimension n
- **WHEN:** Selecting large ciphertext moduli q to accommodate multiplicative depth in NTRU-style FHE or multilinear schemes
- **WHY:** An overstretched modulus induces an unusually dense sublattice inside a cyclotomic subfield, letting an attacker solve a much lower-dimensional lattice problem and lift the short vector back to break the scheme.
- **PROOF:** Albrecht, Bai, and Ducas (CRYPTO 2016) broke overstretched NTRU FHE assumptions (LTV and YASHE) via a subfield lattice attack reducing security to sub-exponential or polynomial time. ([source](https://ir.cwi.nl/pub/24689))

### `CRYPTO-227` — falcon_fp_determinism (`DIAMOND-S3` · `CODE-PROVABLE:crypto_poc_script` · `STPA:WRONG-REGIME`)
- **DON'T:** NEVER rely on platform-native IEEE-754 floating-point rounding or non-deterministic math libraries in Falcon SamplerZ without strict cross-CPU arithmetic equivalence.
- **WHEN:** When porting FN-DSA / Falcon signers across heterogeneous CPU instruction sets, FMA units, or hardware accelerators while preserving Renyi divergence bounds.
- **WHY:** Sub-ULP rounding discrepancies or subtle precision errors across hardware platforms perturb the discrete Gaussian distribution away from its theoretical trapdoor parameters, causing observable output biases that leak the secret key under repeated signing.
- **PROOF:** "Do Not Disturb a Sleeping Falcon" (Eurocrypt 2025) showed small floating-point discrepancies in sensitive samplers leak secret keys under specific query conditions, motivating floating-point-free fixed-point samplers like FixSampZ (ePrint 2026/2731). ([source](https://artifacts.iacr.org/eurocrypt/2025/a4/))

### `CRYPTO-232` — isogeny_torsion_break (`DIAMOND-S3` · `CODE-PROVABLE:crypto_poc_script` · `STPA:WRONG-REGIME`)
- **DON'T:** NEVER design or deploy supersingular isogeny protocols that expose the image of smooth-order torsion-point bases under a secret isogeny.
- **WHEN:** When evaluating or constructing post-quantum key exchange from supersingular elliptic curve isogenies (such as SIDH or SIKE).
- **WHY:** Torsion-point evaluations provide auxiliary algebraic degree information that embeds the secret 1-dimensional isogeny into a 2-dimensional abelian surface split by Richelot isogenies, breaking the scheme in classical polynomial time.
- **PROOF:** Castryck and Decru's torsion-point algebraic attack broke SIKE/SIDH in classical polynomial time, resulting in SIKE's complete withdrawal from the NIST PQC standardization process. ([source](https://pure.ecnu.edu.cn/en/publications/rejected-signatures-challenges-pose-new-challenges-key-recovery-o/))

### `CRYPTO-235` — hybrid_kem_combiner_binding (`DIAMOND-S3` · `CODE-PROVABLE:crypto_poc_script` · `STPA:OMITTED`)
- **DON'T:** NEVER combine classical and post-quantum KEM shared secrets (e.g., X25519 + ML-KEM) using a raw XOR or KDF over secrets alone without binding ciphertexts and public keys.
- **WHEN:** When designing or implementing hybrid post-quantum KEM combiners for TLS 1.3, HPKE, or custom key-establishment protocols.
- **WHY:** Omitting component ciphertexts and public keys from the split-key PRF breaks LEAK-BIND-K-PK and LEAK-BIND-K-CT guarantees, allowing active attackers to re-encapsulate, substitute public keys, or tamper with one component ciphertext while preserving the final key.
- **PROOF:** IETF/IRTF CFRG hybrid KEM specifications (draft-irtf-cfrg-hybrid-kems) mandate multi-PRF combiners hashing both shared secrets alongside component ciphertexts and public keys to preserve IND-CCA security and binding. ([source](https://datatracker.ietf.org/doc/draft-irtf-cfrg-hybrid-kems/))

### `CRYPTO-466` — tfhe_wopbs_lut (`DIAMOND-S3` · `CODE-PROVABLE:crypto_poc_script` · `STPA:BAD-TIMING`)
- **DON'T:** NEVER generate a TFHE WoPBS lookup table from a fresh ciphertext and apply it after homomorphic operations that change ciphertext degree or carries.
- **WHEN:** Building lookup tables with generate_lut_radix(&ct, ...) before arithmetic like smart_mul and subsequently evaluating wopbs(&ct, &lut).
- **WHY:** generate_lut_radix binds the LUT layout to the input ciphertext's current degree and carry state; subsequent multiplication alters the ciphertext's degree and carries, causing wopbs evaluation to silently decrypt to incorrect values.
- **PROOF:** zama-ai/tfhe-rs#1016: Generating lut_1 and lut_2 on fresh ct before server_key.smart_mul(&mut ct, &mut ct_2) causes wopbs(&ct, &lut_1) decryption to mismatch lut_1_map[&8]. ([source](https://github.com/zama-ai/tfhe-rs/issues/1016))

### `CRYPTO-468` — ckks_decoding_precision (`DIAMOND-S3` · `CODE-PROVABLE:crypto_poc_script` · `STPA:WRONG-REGIME`)
- **DON'T:** NEVER check CKKS noise-flooding precision margins in the coefficient domain without scaling by the sqrt(N) decoding factor (and sqrt(k) for k-party threshold decryption).
- **WHEN:** Validating noiseEstimate against scalingModSize during CKKS NOISE_FLOODING_DECRYPT context generation and threshold decryption.
- **WHY:** CKKS decoding maps coefficient noise through the canonical embedding, amplifying standard deviation by ~sqrt(N) (plus sqrt(k) across k threshold shares); coefficient-domain checks accept parameters where decryption returns no error yet yields zero correct bits.
- **PROOF:** openfheorg/openfhe-development#1468: At N=2^14 with NOISE_FLOODING_DECRYPT and noiseEstimate=35, GenCryptoContext and Decrypt succeed without throwing while slot values of 0.25 have error std 0.87 (max 3.6 single-key, 8.2 with 4 threshold shares). ([source](https://github.com/openfheorg/openfhe-development/issues/1468))

### `CRYPTO-469` — ckks_threshold_noise_estimation (`DIAMOND-S3` · `CODE-PROVABLE:crypto_poc_script` · `STPA:WRONG-REGIME`)
- **DON'T:** NEVER measure threshold CKKS ciphertext noise in EXEC_NOISE_ESTIMATION through MultipartyDecryptLead/Main while fixed share-flooding noise remains active, nor substitute single-key estimates without adding log2(k)/2 bits.
- **WHEN:** Running the two-phase IND-CPA-D noise estimation workflow for k-party threshold CKKS before setting noiseEstimate in EXEC_EVALUATION.
- **WHY:** MultipartyDecryptLead and MultipartyDecryptMain still inject 2^20 Gaussian noise (NoiseFlooding::MP_SD) per share during EXEC_NOISE_ESTIMATION, pinning GetLogError to ~20.5 independent of the ciphertext; falling back to single-key estimation undercounts joint-key variance sigma^2*(1 + 4kN/3) by log2(k)/2 bits.
- **PROOF:** openfheorg/openfhe-development#1467: For k=4 threshold CKKS at N=2^14, MultipartyDecryptFusion reports GetLogError=20.49 (vs true 9.36), while single-party Decrypt reports 8.39 (underestimating by ~1 bit). ([source](https://github.com/openfheorg/openfhe-development/issues/1467))

### `CRYPTO-118` — fhe_many_lut_pbs_encoding (`DIAMOND-S3` · `CODE-PROVABLE:crypto_poc_script` · `STPA:OMITTED`)
- **DON'T:** NEVER use fill_many_lut_accumulator on non-native ciphertext moduli without encoding LUT plaintexts in the native torus
- **WHEN:** Running many-LUT PBS on non-native ciphertext moduli such as 2^63 with NTT-based blind rotation in tfhe-rs
- **WHY:** Unlike fill_accumulator_with_encoding which forces CiphertextModulus::new_native(), fill_many_lut_accumulator encodes LUT outputs under accumulator.ciphertext_modulus(), causing plaintext scaling mismatches during blind rotation and sample extraction on non-native moduli.
- **PROOF:** zama-ai/tfhe-rs#3559: On a KS32 PBS path with ciphertext modulus 2^63 and an NTT-based blind rotation backend, single-LUT PBS succeeded while many-LUT PBS failed until fill_many_lut_accumulator used CiphertextModulus::new_native(). ([source](https://github.com/zama-ai/tfhe-rs/issues/3559))

### `CRYPTO-119` — fhe_deterministic_keygen_fft (`DIAMOND-S3` · `INFORMAL-ONLY` · `STPA:WRONG-REGIME`)
- **DON'T:** NEVER assume DeterministicSeeder guarantees deterministic Fourier bootstrapping keys or reproducible noise across CPU runs in tfhe-rs
- **WHEN:** Generating ServerKey bootstrapping keys with DeterministicSeeder and ShortintEngine::replace_thread_local for debugging or accelerator verification
- **WHY:** Fft algorithm selection benchmarks candidates over a 10ms wall-clock window rather than deterministically, so timing jitter (especially on lower-clock CPUs) picks different FFT plans, changing Fourier BSK coefficients and injected noise enough to alter integer bits.
- **PROOF:** zama-ai/tfhe-rs#1765: Using DeterministicSeeder with ShortintEngine::replace_thread_local produced differing Fourier bootstrapping keys for identical seeds in ~1 in 10 runs on 2.1-2.3 GHz Intel Xeon and ~1 in 10,000 runs on AMD EPYC, occasionally flipping integer bits. ([source](https://github.com/zama-ai/tfhe-rs/issues/1765))

### `CRYPTO-123` — cryptographic_paper_implementation (`DIAMOND-S3` · `CODE-PROVABLE:z3_smt` · `STPA:OMITTED`)
- **DON'T:** DO NOT implement Barrett modular reduction from arXiv:2103.16400 without restoring the 0 <= epsilon <= 2 quasi-reduction bound.
- **WHEN:** Translating NTT and FHE modular arithmetic algorithms from modern implementation papers into low-level prime-field primitives.
- **WHY:** arXiv:2103.16400 omits the second conditional subtraction bound documented in Barrett's original paper (0 to 3M - 1) and IACR ePrint 2015/785 (c + epsilon * n with 0 <= epsilon <= 2), causing faithful implementations of its pseudocode to misreduce large 31-bit operands.
- **PROOF:** zama-ai/tfhe-rs#2037: traces the concrete_ntt single-subtraction bug to arXiv:2103.16400 omitting the [0, 3M - 1) / 0 <= epsilon <= 2 bound from Barrett's paper and IACR ePrint 2015/785. ([source](https://github.com/zama-ai/tfhe-rs/issues/2037))

### `CRYPTO-127` — rns_prime_generation (`DIAMOND-S3` · `CODE-PROVABLE:crypto_poc_script` · `STPA:OMITTED`)
- **DON'T:** DO NOT validate only the requested nBits input against MAX_MODULUS_SIZE in FirstPrime<NativeInteger> without bound-checking the generated prime's bit length.
- **WHEN:** Generating RNS primes q ≡ 1 (mod m) via FirstPrime<NativeInteger>(nBits, m) when nBits equals MAX_MODULUS_SIZE or m is large enough that no prime exists in [2^nBits, 2^MAX_MODULUS_SIZE).
- **WHY:** FirstPrime returns the first prime q ≡ 1 (mod m) with q >= 2^nBits, which has at least nBits + 1 bits and can exceed MAX_MODULUS_SIZE without error; moduli above MAX_MODULUS_SIZE fall outside the Barrett reduction domain and silently corrupt roots of unity and NTT tables.
- **PROOF:** openfheorg/openfhe-development#1453: FirstPrime<NativeInteger>(60, 512) with NATIVE_SIZE=64 and MAX_MODULUS_SIZE=60 returns without exception with q.GetMSB() == 61. ([source](https://github.com/openfheorg/openfhe-development/issues/1453))

### `CRYPTO-129` — bfv_hps_decryption (`DIAMOND-S3` · `CODE-PROVABLE:crypto_poc_script` · `STPA:WRONG-REGIME`)
- **DON'T:** DO NOT accumulate fractional and integer terms in binary64 (double) inside DCRTPoly::ScaleAndRound(t) for BFV HPS-family decryption.
- **WHEN:** Decrypting BFV ciphertexts under HPS-family techniques (including default HPSPOVERQLEVELED) at deep chains (e.g., depth 39, ScalingModSize 46), large t (2^50–2^52), or near the noise threshold.
- **WHY:** DCRTPolyImpl::ScaleAndRound(t, ...) sums scaled RNS terms in IEEE 754 binary64 with an error bound that does not hold and adds the integer part to the double, causing silent off-by-one errors on fresh encryptions and failures starting at 0.985 of the assumed noise threshold.
- **PROOF:** openfheorg/openfhe-development#1412 (OpenFHE v1.6.1): HPSPOVERQLEVELED fresh encryption at t=65537, depth=39, ScalingModSize=46 produces off-by-one decryption in ~25% of runs, and almost every encryption fails at t ≈ 2^50–2^52. ([source](https://github.com/openfheorg/openfhe-development/issues/1412))

### `CRYPTO-139` — bfv_default_parameterization (`DIAMOND-S3` · `CODE-PROVABLE:crypto_poc_script` · `STPA:OMITTED`)
- **DON'T:** DO NOT ship OpenFHE BFV with default HPSPOVERQLEVELED and BV key switching without verifying full-depth decryption for your exact (t, depth) pair.
- **WHEN:** OpenFHE BFV (v1.3.1 through v1.6.1 and dev) using default HPSPOVERQLEVELED multiplication, BV key switching, 128-bit security, and affected (t, depth) parameters.
- **WHY:** LeveledSHEBFVRNS::RelinearizeCore underestimates noise when dropping levels before relinearization, causing EvalMult at the final level to silently overflow the noise budget and decrypt wrong in every slot.
- **PROOF:** openfheorg/openfhe-development#1407: 20 of 20 runs fail on the last squaring for t=786433 at depth=6, t=7340033 at depth=3, and t=65537 at depth=2 (N=1024). ([source](https://github.com/openfheorg/openfhe-development/issues/1407))

### `CRYPTO-143` — bfv_behz_base_conversion (`DIAMOND-S3` · `CODE-PROVABLE:crypto_poc_script` · `STPA:OVERDONE`)
- **DON'T:** NEVER combine BFV BEHZ multiplication with a plaintext modulus t large enough to enlarge m_sk ~9-10 bits past the ciphertext primes q_j.
- **WHEN:** OpenFHE BFV with SetMultiplicationTechnique(BEHZ), NATIVE_SIZE=64, SetScalingModSize(40), and t >= 2^35 (deterministic at t ≈ 2^36), even under HEStd_128_classic.
- **WHY:** BEHZ precomputation enlarges auxiliary modulus m_sk beyond the q_j primes, causing FastBaseConvSK to pass unreduced m_sk into ModSubFast(m_sk, q_j) so 64-bit unsigned subtraction wraps and outputs garbage ciphertexts without error.
- **PROOF:** openfheorg/openfhe-development#1414: with 40-bit primes and t ≈ 2^36 (v1.3.1, v1.6.1, dev), Decrypt(EvalMultNoRelin(Enc(0), Enc(0))) is nonzero in every slot at both N=2048 and HEStd_128_classic. ([source](https://github.com/openfheorg/openfhe-development/issues/1414))

### `CRYPTO-146` — bfv_behz_decryption (`DIAMOND-S3` · `CODE-PROVABLE:crypto_poc_script` · `STPA:OVERDONE`)
- **DON'T:** NEVER use OpenFHE BFV with BEHZ and plaintext modulus t > 2^37, even for fresh Encrypt/Decrypt calls with zero homomorphic multiplications.
- **WHEN:** OpenFHE BFV (v1.6.1 and dev) configured with SetMultiplicationTechnique(BEHZ), NATIVE_SIZE=64, and t > 2^37 (accepted up to 2^42-2^45 depending on depth).
- **WHY:** BEHZ decryption computes and reduces modulo t * gamma (gamma = 2^26) in 64-bit signed/unsigned words; once t > 2^37, t * 2^26 exceeds 2^63 and silently overflows 64-bit arithmetic in Decrypt without raising an error.
- **PROOF:** openfheorg/openfhe-development#1413: fresh Encrypt->Decrypt fails rarely just above 2^37 and fails for every fresh encryption from ~1.01 * 2^37 onward while GenCryptoContext accepts t up to ~2^44 at depth 2. ([source](https://github.com/openfheorg/openfhe-development/issues/1413))

### `CRYPTO-150` — ckks_noise_flooding (`SCAR-S2` · `CODE-PROVABLE:crypto_poc_script` · `STPA:WRONG-REGIME`)
- **DON'T:** NEVER calibrate CKKS noise-flooding countermeasures using average-case or empirical noise variance bounds
- **WHEN:** Configuring noise flooding or smudging variance before returning CKKS decryption outputs to preserve precision
- **WHY:** Non-worst-case heuristics assume typical execution paths rather than adversarially crafted ciphertexts, leaving insufficient flooding variance to mask deterministic structural leakage in the decryption output.
- **PROOF:** Guo, Nabokov, Suvanto, and Johansson (USENIX Security 2024) demonstrated practical key recovery against OpenFHE using even a single shared decryption output when non-worst-case variance (rho^2_circ) is used. ([source](https://www.usenix.org/conference/usenixsecurity24/presentation/guo-qian))

### `CRYPTO-152` — threshold_fhe_smudging (`SCAR-S2` · `CODE-PROVABLE:crypto_poc_script` · `STPA:OMITTED`)
- **DON'T:** NEVER release threshold BFV, BGV, or CKKS partial decryption shares without lambda-dependent smudging noise
- **WHEN:** Designing multiparty or threshold FHE decryption protocols where untrusted participants observe partial decryption shares
- **WHY:** Without high-variance smudging matched to the security parameter lambda, a single rogue decrypting party can strip the plaintext contribution and solve for the global secret key from raw noise shares.
- **PROOF:** Checri et al. (CRYPTO 2024) broke threshold Lattigo BFV when smudging was omitted, and threshold FHE security proofs require lambda-dependent smudging noise to block CPAD leakage across shares. ([source](https://cea.hal.science/cea-04706832v1/document))

### `CRYPTO-153` — ckks_dp_noise_calibration (`SCAR-S2` · `CODE-PROVABLE:crypto_poc_script` · `STPA:OMITTED`)
- **DON'T:** NEVER rely on default semi-honest CKKS builds without tuning query-bounded DP noise or CKKS_M_FACTOR
- **WHEN:** Shipping OpenFHE CKKS services that permit multiple decryption queries over shared keys without rekeying
- **WHY:** Default semi-honest library builds omit IND-CPAD query-budget protections, allowing cumulative decryption queries to leak noise statistics unless noise scaling and bit-precision margins are explicitly raised.
- **PROOF:** Li, Micciancio, Schultz, and Sorrell (CRYPTO 2022) formalized DP-based IND-CPAD noise scaling across t queries, and OpenFHE requires raising CKKS_M_FACTOR (trading 0.5*(log2(M+1)-1) bits) beyond semi-honest defaults. ([source](https://openfhe-development.readthedocs.io/en/latest/sphinx_rsts/intro/security.html))

### `CRYPTO-154` — tfhe_decryption_error_oracle (`SCAR-S2` · `CODE-PROVABLE:crypto_poc_script` · `STPA:OMITTED`)
- **DON'T:** NEVER expose decryption failure booleans, verification errors, or error-dependent timing from TFHE or FHEW clients
- **WHEN:** Operating outsourced TFHE/FHEW computation where an untrusted server submits ciphertexts and observes client error reactions
- **WHY:** Observing whether a perturbed ciphertext crosses the decryption noise threshold leaks exact algebraic boundary relations on the noise and LWE secret, enabling full key extraction via Gaussian elimination.
- **PROOF:** Chaturvedi, Chakraborty, Chatterjee, and Mukhopadhyay (IACR ePrint 2022/1563) demonstrated a Ciphertext Verification Oracle (CVO) full key-recovery attack on TFHE and FHEW by perturbing ciphertexts to induce errors. ([source](https://eprint.iacr.org/2022/1563))

### `CRYPTO-156` — lwe_sparse_ternary_dual (`SCAR-S2` · `CODE-PROVABLE:crypto_poc_script` · `STPA:OMITTED`)
- **DON'T:** NEVER choose sparse ternary LWE secrets for FHE bootstrapping without pricing hybrid Dual and Meet-LWE attacks
- **WHEN:** Lowering secret Hamming weight (such as ternary secrets with few non-zero coefficients) to speed up FHE bootstrapping
- **WHY:** Sparse ternary secrets shrink the effective key entropy, allowing combinatorial Meet-in-the-Middle guessing to pair with BKZ dual lattice reduction and drop concrete bit security far below standard LWE estimates.
- **PROOF:** Bi et al. (IACR ePrint 2022/1330, Hybrid Dual and Meet-LWE Attack) and Albrecht's sparse dual attacks outperform prior estimators across sparse ternary FHE parameter sets (e.g., low Hamming weight keys). ([source](https://eprint.iacr.org/2022/1330))

### `CRYPTO-157` — tfhe_pbs_padding_overflow (`SCAR-S2` · `CODE-PROVABLE:crypto_poc_script` · `STPA:OVERDONE`)
- **DON'T:** NEVER evaluate non-negacyclic LUTs or chain TFHE additions past MSB padding-bit capacity without PBS refresh
- **WHEN:** Designing TFHE programmable bootstrapping lookup tables or chaining homomorphic integer additions before refreshing
- **WHY:** Carries consume the reserved MSB padding guard bits; once exhausted, wrapping past the negacyclic polynomial boundary inverts signs and silently corrupts plaintexts with zero error signal.
- **PROOF:** TFHE operates in Z[X]/(X^N + 1) where X^N = -1; TFHE-rs and Concrete documentation confirm exhausting MSB padding bits via carries causes silent negacyclic wrap-around corruption without runtime exceptions. ([source](https://docs.zama.org/tfhe-rs/tfhe-rs/0.5-3/getting-started/security_and_cryptography))

### `CRYPTO-158` — tfhe_bootstrapping_failure_prob (`SCAR-S2` · `CODE-PROVABLE:crypto_poc_script` · `STPA:OVERDONE`)
- **DON'T:** NEVER relax TFHE per-gate bootstrapping failure probability p_error toward 2^-40 for multi-gate circuits
- **WHEN:** Tuning TFHE LWE/RLWE noise parameters to shrink ciphertext size or accelerate PBS throughput in deep circuits
- **WHY:** Each PBS gate samples continuous noise that can cross half the message-slot spacing; in circuits with thousands of gates, a non-negligible p_error causes silent bit flips that cascade undetected.
- **PROOF:** Zama TFHE-rs parameter specifications distinguish loose 2^-40 failure profiles from production p_error <= 2^-128 bounds because probabilistic PBS rounding noise silently flips message bits. ([source](https://docs.zama.org/tfhe-rs/get-started/security-and-cryptography))

### `CRYPTO-159` — ckks_eval_sine_collapse (`SCAR-S2` · `CODE-PROVABLE:crypto_poc_script` · `STPA:WRONG-REGIME`)
- **DON'T:** NEVER run single-pass high-degree CKKS eval_sine bootstrapping outside calibrated modulus and input-range bounds
- **WHEN:** Evaluating homomorphic modular reduction via e^(i*2*pi*t/q) Taylor/Chebyshev polynomials and repeated squaring in CKKS bootstrapping
- **WHY:** If intermediate values exceed the polynomial approximation interval or real-imaginary extraction leaks residual real error into the imaginary component, repeated squaring amplifies errors like a divergent dynamical system.
- **PROOF:** Meta-BTS (IACR ePrint 2022/1167) and EvalRound+ literature show high-degree eval_sine / repeated-squaring modular reduction suffers exponential error blow-up and precision collapse when scaled inputs exceed bounds. ([source](https://github.com/openfheorg/openfhe-development/blob/main/src/pke/examples/iterative-ckks-bootstrapping-composite-scaling.cpp))

### `CRYPTO-162` — key_switching_gadget_noise (`SCAR-S2` · `CODE-PROVABLE:crypto_poc_script` · `STPA:OMITTED`)
- **DON'T:** NEVER shrink key-switching gadget decomposition digit counts or auxiliary modulus P without bounding switching noise
- **WHEN:** Tuning relinearization or rotation evaluation keys in RNS-BFV/BGV/CKKS to reduce key size or latency
- **WHY:** Coarser gadget bases scale up the evaluation key's fresh encryption-of-zero noise linearly with digit magnitude, prematurely exhausting the noise budget on rotations and relinearizations.
- **PROOF:** Key-switching error analyses show suboptimal gadget decomposition parameters (d_num, digit base, auxiliary modulus P) multiply switching-key error into noise blowup and BFV q/t overflow. ([source](https://www.sigarch.org/a-brief-guide-to-fully-homomorphic-encryption-for-computer-architects-part-ii/))

### `CRYPTO-233` — stateful_hbs_state_reuse (`SCAR-S2` · `CODE-PROVABLE:crypto_poc_script` · `STPA:WRONG-REGIME`)
- **DON'T:** NEVER store XMSS, LMS, or HSS private keys and one-time signature index states in exportable software files, virtual machine snapshots, or replicated backups.
- **WHEN:** When provisioning or operating NIST SP 800-208 stateful hash-based signature keys across servers, containers, or virtualized environments.
- **WHY:** Any VM clone, backup restoration, or crash rollback silently resets the monotone leaf index counter, causing two distinct messages to be signed with the same OTS key and enabling total cryptographic forgery.
- **PROOF:** NIST SP 800-208 mandates non-exportable execution inside FIPS 140-2/3 Level 3 HSMs because reusing a single XMSS or LMS OTS index across two messages completely collapses scheme security. ([source](https://quantumsecuritydefence.com/insights/lms-xmss-quantum-safe-firmware-signing/))

### `CRYPTO-234` — stateful_hbs_commit_order (`SCAR-S2` · `CODE-PROVABLE:tla_dst_chaos` · `STPA:BAD-TIMING`)
- **DON'T:** NEVER return an XMSS or LMS signature to the caller before the incremented monotone OTS index state is durably persisted to non-volatile hardware storage.
- **WHEN:** When implementing signing pipelines or HSM firmware for NIST SP 800-208 stateful hash-based signatures (XMSS, XMSS^MT, LMS, HSS).
- **WHY:** If power fails, a process crashes, or concurrent requests race between signature generation and asynchronous counter persistence, the next boot will reuse the same OTS leaf index and expose the secret Winternitz chains.
- **PROOF:** NIST SP 800-208 operational controls strictly require atomic, durable monotone counter updates prior to signature release inside dedicated hardware modules to prevent crash-induced OTS key reuse. ([source](https://brandefense.io/pqc/standards/lms-xmss/))

### `CRYPTO-458` — tfhe_radix_arithmetic (`SCAR-S2` · `CODE-PROVABLE:crypto_poc_script` · `STPA:OMITTED`)
- **DON'T:** NEVER run TFHE radix div_rem_parallelized on MESSAGE_1_CARRY_1 parameter sets without verifying message_modulus * carry_modulus >= 6.
- **WHEN:** Using built-in 1-bit message / 1-bit carry TFHE parameters (carry_modulus == message_modulus == 2) for integer division while other integer ops work cleanly.
- **WHY:** div_rem_parallelized requires message_modulus * carry_modulus >= 6 for its LUT/bivariate steps, so on MESSAGE_1_CARRY_1 (2 * 2 = 4) it neither rejects the key nor panics and instead silently returns wrong quotients and remainders such as (0, 1) for div_rem(11, 3).
- **PROOF:** zama-ai/tfhe-rs#4413: V1_8_PARAM_MESSAGE_1_CARRY_1_KS_PBS_GAUSSIAN_2M128 and V1_0_PARAM_MESSAGE_1_CARRY_1_KS_PBS_GAUSSIAN_2M128 compute div_rem_parallelized(11, 3) = (0, 1) instead of (3, 2) while add, sub, mul, and shifts succeed. ([source](https://github.com/zama-ai/tfhe-rs/issues/4413))

### `CRYPTO-459` — tfhe_scalar_dot_product (`SCAR-S2` · `CODE-PROVABLE:crypto_poc_script` · `STPA:WRONG-REGIME`)
- **DON'T:** NEVER accumulate or right-shift cleartext dot-product weights inside a narrow generic Clear type (u8/i8) when the encrypted output has more bits.
- **WHEN:** Implementing FHE encrypted-boolean / cleartext-scalar dot products (e.g., boolean_scalar_dot_prod_parallelized) where the output radix ciphertext width exceeds the weight type bit width.
- **WHY:** Accumulating partial products in u8/i8 wraps modulo 2^8 in release builds even when the sum fits in n_blocks, and shifting summed_clear >> shift for block_index >= 4 (shift >= 8) wraps the shift amount modulo 8 in Rust release builds, silently corrupting upper output blocks.
- **PROOF:** zama-ai/tfhe-rs#4412: boolean_scalar_dot_prod_parallelized([true, true], [200u8, 200u8], 8) decrypts to 37008 instead of 400 (and [-100i8, -100i8] decrypts to 14392 instead of -200) on 16-bit outputs. ([source](https://github.com/zama-ai/tfhe-rs/issues/4412))

### `CRYPTO-460` — tfhe_noise_testing (`SCAR-S2` · `CODE-PROVABLE:crypto_poc_script` · `STPA:WRONG-REGIME`)
- **DON'T:** NEVER pass u32/u64 integer-scaled standard deviations or variances directly into torus-unit error distribution assertions.
- **WHEN:** Validating FHE bootstrapping or external-product noise distributions against theoretical noise estimates (such as concrete-npe outputs) on the [0, 1) torus.
- **WHY:** Comparing modular torus distances bounded by +/- 0.5 against unnormalized u32/u64 integer-scaled variance bounds inflates the passing threshold by orders of magnitude, allowing completely broken bootstrapping routines with maximum torus error to pass tests.
- **PROOF:** zama-ai/tfhe-rs#423: test_tools::assert_noise_distribution checks modular torus errors against non-torus u32/u64 std/variance values from concrete-npe, so bootstrapping tests pass even when critical parts of the external product are commented out. ([source](https://github.com/zama-ai/tfhe-rs/issues/423))

### `CRYPTO-467` — ckks_noise_flooding_validation (`SCAR-S2` · `CODE-PROVABLE:crypto_poc_script` · `STPA:OMITTED`)
- **DON'T:** NEVER gate security-critical noise-flooding parameters behind a mode enum value that another branch of the same validator unconditionally forbids.
- **WHEN:** Validating CKKS IND-CPA-D NOISE_FLOODING_DECRYPT parameters (statisticalSecurity and numAdversarialQueries) alongside multiparty-mode restrictions.
- **WHY:** gen-cryptocontext-params-validation.cpp throws on any statisticalSecurity != 30 or numAdversarialQueries != 1 unless multipartyMode == NOISE_FLOODING_MULTIPARTY, while an earlier check forbids NOISE_FLOODING_MULTIPARTY in CKKS—making the guard unsatisfiable and locking users to 30-bit statistical security and 1 adversarial query.
- **PROOF:** openfheorg/openfhe-development#1465: SetStatisticalSecurity(40) or SetNumAdversarialQueries(1000) in CKKS NOISE_FLOODING_DECRYPT throws "allowed for multipartyMode == NOISE_FLOODING_MULTIPARTY only", which is itself rejected for CKKSRNS. ([source](https://github.com/openfheorg/openfhe-development/issues/1465))

### `CRYPTO-470` — ckks_parameter_override (`SCAR-S2` · `CODE-PROVABLE:crypto_poc_script` · `STPA:WRONG-REGIME`)
- **DON'T:** NEVER silently override user scalingModSize/firstModSize or ring dimension between EXEC_NOISE_ESTIMATION and EXEC_EVALUATION in CKKS NOISE_FLOODING_DECRYPT.
- **WHEN:** Running 64-bit CKKS NOISE_FLOODING_DECRYPT across estimation and evaluation contexts, or using COMPOSITESCALING* modes to widen the scaling modulus.
- **WHY:** EXEC_EVALUATION on NATIVE_SIZE=64 silently replaces user moduli with 59/60 bits (leaving only 1 integer bit above scale, silently corrupting slot magnitudes >= 1), breaks composite scaling, and uses a different ring dimension and moduli than EXEC_NOISE_ESTIMATION, invalidating the phase-1 noise estimate.
- **PROOF:** openfheorg/openfhe-development#1466: FIXEDAUTO 50/60 yields moduli 60/59 in EXEC_EVALUATION (decrypting 1.5*1.5 as 0.25 without error) and N=16384 vs N=8192 for FIXEDAUTO 45/50 in EXEC_NOISE_ESTIMATION. ([source](https://github.com/openfheorg/openfhe-development/issues/1466))

### `CRYPTO-110` — fhe_parameter_validation (`SCAR-S2` · `INFORMAL-ONLY` · `STPA:WRONG-REGIME`)
- **DON'T:** NEVER pass CarryModulus(0) to MaxNoiseLevel::from_msg_carry_modulus or MaxDegree::from_msg_carry_modulus
- **WHEN:** Constructing shortint noise or degree bounds from custom MessageModulus and CarryModulus values in tfhe-rs
- **WHY:** The helper computes carry_modulus * msg_modulus - 1 without validating carry_modulus > 0, causing an arithmetic underflow panic in debug builds and silent wraparound to u64::MAX in release builds with overflow checks disabled.
- **PROOF:** zama-ai/tfhe-rs#3831 (commit b572f61f): MessageModulus(2) with CarryModulus(0) panics with arithmetic overflow in debug builds and returns u64::MAX (18446744073709551615) in release builds. ([source](https://github.com/zama-ai/tfhe-rs/issues/3831))

### `CRYPTO-111` — fhe_parameter_validation (`SCAR-S2` · `INFORMAL-ONLY` · `STPA:WRONG-REGIME`)
- **DON'T:** NEVER pass MessageModulus(1) to MaxNoiseLevel::from_msg_carry_modulus or WOPBS-to-PBS parameter synthesis
- **WHEN:** Computing MaxNoiseLevel directly or synthesizing PBS parameters from WOPBS-only parameter sets in tfhe-rs
- **WHY:** The formula divides by (msg_modulus.0 - 1) without enforcing msg_modulus > 1, hitting an unchecked division-by-zero panic whenever MessageModulus(1) is supplied directly or via internal WOPBS parameter synthesis.
- **PROOF:** zama-ai/tfhe-rs#3814 (tfhe v1.7.0, commit 45617766): MaxNoiseLevel::from_msg_carry_modulus(MessageModulus(1), CarryModulus(2)) panics with division by zero. ([source](https://github.com/zama-ai/tfhe-rs/issues/3814))

### `CRYPTO-112` — fhe_wopbs_lut_generation (`SCAR-S2` · `CODE-PROVABLE:crypto_poc_script` · `STPA:BAD-TIMING`)
- **DON'T:** NEVER reuse a WopbsKey radix LUT generated from an input ciphertext after smart_mul alters its block degrees
- **WHEN:** Running degree-changing radix integer operations like smart_mul before keyswitch_to_wopbs_params and wopbs in tfhe-rs
- **WHY:** generate_lut_radix tailors the lookup table to the input ciphertext's current degree metadata; when smart_mul increases or mutates the ciphertext degrees afterward, the precomputed LUT no longer matches the ciphertext encoding and decrypts to wrong outputs.
- **PROOF:** zama-ai/tfhe-rs#1016: Generating lut_1 and lut_2 with generate_lut_radix(&ct, ...) before server_key.smart_mul(&mut ct, &mut ct_2) causes wopbs decryption to mismatch lut_1_map[&8] and lut_2_map[&8]. ([source](https://github.com/zama-ai/tfhe-rs/issues/1016))

### `CRYPTO-115` — fhe_radix_block_decomposition (`SCAR-S2` · `INFORMAL-ONLY` · `STPA:OVERDONE`)
- **DON'T:** NEVER configure bits_per_block >= 32 in BlockDecomposer/BlockRecomposer or message_modulus >= 2^32 in gen_keys_radix
- **WHEN:** Constructing custom ClassicPBSParameters for radix encryption or invoking block decomposition helpers in tfhe-rs
- **WHY:** Mask construction shifts a fixed u32 width via checked_shl(bits_per_block).unwrap(); passing bits_per_block == 32 or encrypting under a custom ClassicPBSParameters with message_modulus = 1_u64 << 32 overflows the 32-bit shift and panics.
- **PROOF:** zama-ai/tfhe-rs#3813 (commit 45617766): BlockDecomposer::new(..., 32), BlockRecomposer::recompose_unsigned(..., 32), and gen_keys_radix with message_modulus = 1_u64 << 32 all panic on checked_shl(...).unwrap(). ([source](https://github.com/zama-ai/tfhe-rs/issues/3813))

### `CRYPTO-117` — fhe_encrypted_strings (`SCAR-S2` · `INFORMAL-ONLY` · `STPA:WRONG-REGIME`)
- **DON'T:** NEVER pass 3-bit message modulus parameters like PARAM_MESSAGE_3_CARRY_3_KS_PBS_GAUSSIAN_2M128 to tfhe::strings::ClientKey::new
- **WHEN:** Encrypting ASCII strings with the lower-level tfhe::strings::ClientKey::encrypt_ascii API in tfhe-rs
- **WHY:** tfhe::strings::ClientKey::new omits bit-width validation, but encrypt_ascii asserts 8 % message_modulus.ilog2() == 0 to compute blocks per byte; for MessageModulus(8) (ilog2 == 3), 8 % 3 evaluates to 2 and panics at runtime.
- **PROOF:** zama-ai/tfhe-rs#3846 (tfhe v1.7.0, commit 49273355): tfhe::strings::ClientKey::new accepts PARAM_MESSAGE_3_CARRY_3_KS_PBS_GAUSSIAN_2M128 and then panics in encrypt_ascii("A", None) at assert_eq!(8 % message_modulus.ilog2(), 0). ([source](https://github.com/zama-ai/tfhe-rs/issues/3846))

### `CRYPTO-120` — fhe_parallel_compact_encryption (`SCAR-S2` · `INFORMAL-ONLY` · `STPA:WRONG-REGIME`)
- **DON'T:** NEVER execute CompactFheBool::encrypt or CompactFheBool operations inside a rayon parallel iterator
- **WHEN:** Encrypting or operating on CompactFheBool across worker threads with rayon::par_iter using CompactPublicKey in tfhe-rs
- **WHY:** CompactFheBool triggers overlapping mutable borrows on the thread-local RefCell encapsulating ShortintEngine during rayon work-stealing execution, causing runtime BorrowMutError panics in both debug and release profiles unlike FheBool or CompressedFheBool.
- **PROOF:** zama-ai/tfhe-rs#993 (tfhe 0.5.3): Executing CompactFheBool::encrypt inside v.par_iter().for_each(...) panics at shortint/engine/mod.rs:216:63 with already borrowed: BorrowMutError in both debug and release builds. ([source](https://github.com/zama-ai/tfhe-rs/issues/993))

### `CRYPTO-126` — ckks_functional_bootstrapping (`SCAR-S2` · `CODE-PROVABLE:crypto_poc_script` · `STPA:WRONG-REGIME`)
- **DON'T:** NEVER pass postScaling as a uint64_t or apply it via MultByIntegerInPlace(ct, uint64_t) in EvalFBT, EvalMVB, or EvalHomDecoding for 64-bit multiprecision sign evaluation.
- **WHEN:** Running AKP25 Algorithms 2 and 3 multiprecision sign on 64-bit inputs (B=64) with digit size d >= 2 where the scale factor exceeds 2^(d-1).
- **WHY:** In the sign loop, floor steps multiply by postScaling = scaleTHI * 2^(i*d) and the final step by scaleStepTHI * 2^(B-d); for B=64, d=2 with scaleTHI=16 gives 2^66 and d=4 with scaleTHI=32 gives 2^65, overflowing uint64_t instead of reducing a BigInteger factor modulo each remaining RNS tower.
- **PROOF:** openfheorg/openfhe-development#1463: EvalFBT and EvalMVB take uint64_t postScaling and call MultByIntegerInPlace(ciphertext, uint64_t), overflowing 2^64 on 64-bit multiprecision sign with digit size d >= 2. ([source](https://github.com/openfheorg/openfhe-development/issues/1463))

### `CRYPTO-128` — bfv_representation_format (`SCAR-S2` · `CODE-PROVABLE:crypto_poc_script` · `STPA:OMITTED`)
- **DON'T:** NEVER pass the un-relinearized output of EvalMultNoRelin directly into BFV EvalAdd or EvalSub alongside a regular ciphertext without aligning polynomial format.
- **WHEN:** Evaluating BFV leveled circuits using EvalMultNoRelin followed by EvalAdd or EvalSub with a fresh ciphertext under HYBRID or BV key switching.
- **WHY:** BFV EvalMult without a relinearization key leaves EvalMultNoRelin's output in COEFFICIENT format while fresh ciphertexts are in EVALUATION format; EvalAdd and EvalSub add elements without aligning formats, producing mixed-domain garbage that subsequent Relinearize cannot repair.
- **PROOF:** openfheorg/openfhe-development#1447: EvalAdd(EvalMultNoRelin(ct, ct), ct) on {1, 2, 3} with t=65537 decrypts silently to {-4592, 6368, 9709}, and EvalAdd(ct, ct3) decrypts to {17262, -31176, -28924}. ([source](https://github.com/openfheorg/openfhe-development/issues/1447))

### `CRYPTO-130` — bgv_modulus_chain_bounds (`SCAR-S2` · `CODE-PROVABLE:crypto_poc_script` · `STPA:OMITTED`)
- **DON'T:** NEVER run BGV FIXEDAUTO parameter generation without checking every prime emitted by the NextPrime chain against the MAX_MODULUS_SIZE (60-bit) cap.
- **WHEN:** Generating BGV contexts on 64-bit builds (MAX_MODULUS_SIZE64=60) with FIXEDAUTO, HYBRID key switching, t near 2^32, EvalAddCount(1)/KeySwitchCount(0), and multiplicative depth >= 24.
- **WHY:** An unbounded NextPrime chain combined with parameter under-estimation can step past 60 bits and emit a 61-bit ciphertext modulus outside the Barrett reduction domain, causing every coefficient of a fresh CoefPacked encryption to decrypt wrongly and MakePackedPlaintext to call std::terminate.
- **PROOF:** openfheorg/openfhe-development#1418 (OpenFHE v1.6.1): BGV FIXEDAUTO with t=4293918721 (2^32 - 2^20 + 1), HYBRID, EvalAddCount(1), KeySwitchCount(0), and depth >= 24 returns a 61-bit modulus, breaking CoefPacked decryption and terminating MakePackedPlaintext. ([source](https://github.com/openfheorg/openfhe-development/issues/1418))

### `CRYPTO-131` — bgv_parameter_generation (`SCAR-S2` · `CODE-PROVABLE:crypto_poc_script` · `STPA:WRONG-REGIME`)
- **DON'T:** NEVER store or pass a plaintext modulus t >= 2^32 in 32-bit variables inside BGV FIXEDMANUAL/FIXEDAUTO parameter generation or FindAuxPrimeStep.
- **WHEN:** Configuring BGV with FIXEDMANUAL or FIXEDAUTO scaling and plaintext modulus t >= 2^32 (and never widen only a subset of the 32-bit sites under HYBRID).
- **WHY:** Storing t in 32-bit variables truncates it to t mod 2^32, so ciphertext primes are chosen congruent to 1 mod (t mod 2^32) instead of 1 mod t; every slot of Decrypt(Encrypt(v)) fails silently, multiples of 2^32 falsely throw 'plaintextModulus cannot be zero', and partial widening hangs HYBRID at t=2^33.
- **PROOF:** openfheorg/openfhe-development#1416 (OpenFHE v1.3.1 and v1.6.1): BGV FIXEDMANUAL/FIXEDAUTO with t >= 2^32 silently decrypts every slot wrongly, and widening only two of the three 32-bit sites hangs HYBRID context generation at t=2^33. ([source](https://github.com/openfheorg/openfhe-development/issues/1416))

### `CRYPTO-132` — plaintext_encoding_decoding (`SCAR-S2` · `CODE-PROVABLE:crypto_poc_script` · `STPA:WRONG-REGIME`)
- **DON'T:** DO NOT center decoded plaintext values modulo t using signed int64_t half = int64_t(mod) / 2 in packed or coefficient-packed decoders.
- **WHEN:** Decoding packed or coefficient-packed plaintexts with uint64_t PlaintextModulus t > INT64_MAX (above 2^63 - 1), reachable under NATIVE_SIZE=128 builds.
- **WHY:** Casting an unsigned PlaintextModulus above INT64_MAX to int64_t wraps half to a negative number, causing the decoder to treat every residue as above t/2 and subtract t unconditionally, silently returning corrupted values instead of performing comparison and subtraction in unsigned arithmetic first.
- **PROOF:** openfheorg/openfhe-development#1451: packedencoding.cpp and coefpackedencoding.cpp compute int64_t half = int64_t(mod) / 2, causing {0, 1, -1, ...} with t > 2^63 and a 79-bit CRT modulus (NATIVE_SIZE=128) to decode as {95, 96, -96, ...}. ([source](https://github.com/openfheorg/openfhe-development/issues/1451))

### `CRYPTO-133` — key_switching_and_relinearization (`SCAR-S2` · `CODE-PROVABLE:crypto_poc_script` · `STPA:BAD-TIMING`)
- **DON'T:** NEVER pass a ciphertext with more than 2 elements to public KeySwitch or KeySwitchInPlace with a general KeySwitchGen(sk, sk2) key.
- **WHEN:** Switching a non-relinearized ciphertext (3+ elements, e.g., from EvalMultNoRelin) from secret key sk to sk2 in BFV, BGV, or CKKS.
- **WHY:** KeySwitchInPlace (HYBRID and BV) only switches the last ciphertext element, adds it to c0 and c1, and resizes to 2 elements (intended solely for internal ComposedEvalMult with the s^2 relinearization key); under any other key, c1 remains unswitched under sk, silently producing wrong plaintexts in BFV/BGV or failing CKKS bounds.
- **PROOF:** openfheorg/openfhe-development#1448: KeySwitch(EvalMultNoRelin(ct, ct), KeySwitchGen(sk, sk2)) on {1, 2, 3} decrypts under sk2 to {10354, -11527, -392} in BFV, {-4101, -26126, -3435} in BGV, and throws approximation error in CKKS. ([source](https://github.com/openfheorg/openfhe-development/issues/1448))

### `CRYPTO-134` — ciphertext_degree_validation (`SCAR-S2` · `CODE-PROVABLE:crypto_poc_script` · `STPA:BAD-TIMING`)
- **DON'T:** NEVER feed a 3-part non-relinearized ciphertext into EvalMult, EvalSquare, ComposedEvalMult, EvalFastRotation (BGV/BFV), or BFV EvalRotate/EvalAtIndex.
- **WHEN:** Evaluating homomorphic multiplications, squares, rotations, or hoisted rotations on un-relinearized 3-part ciphertexts (e.g., from EvalMultNoRelin) in BGV, BFV, or CKKS EvalFastRotation.
- **WHY:** Unlike Relinearize, EvalMultAndRelinearize, and BGV/CKKS EvalAutomorphism, these paths omit checking that the input has 2 parts, key-switch only one component with a single key, and drop the rest—silently emitting a valid-looking 2-part ciphertext that decrypts to unrelated values without throwing.
- **PROOF:** openfheorg/openfhe-development#1409 (OpenFHE v1.6.1 and dev 4dccf552): passing EvalMultNoRelin output with maxRelinSkDeg=3 to EvalMult, EvalSquare, ComposedEvalMult, EvalFastRotation, or BFV EvalRotate/EvalAtIndex silently returns wrong plaintexts. ([source](https://github.com/openfheorg/openfhe-development/issues/1409))

### `CRYPTO-135` — bfv_low_limb_decryption (`SCAR-S2` · `CODE-PROVABLE:crypto_poc_script` · `STPA:WRONG-REGIME`)
- **DON'T:** DO NOT route NativeIntegerT::MultiplyAndRound(t, x, q0) through binary64 (double) on low-limb BFV decryption paths.
- **WHEN:** Decrypting BFV ciphertexts with fewer limbs than the chain (e.g., after Compress) when plaintext modulus t >= 2^44 (especially t > 2^53) or near the noise threshold.
- **WHY:** The low-limb decryption path computes round(t * x / q0) via NativeIntegerT::MultiplyAndRound in 53-bit significand double arithmetic; floating-point rounding errors corrupt every slot of fresh encryptions once t > 2^53 and cause failures below the noise threshold (0.999 at t ≈ 2^44, 0.85 at t ≈ 2^50, 0.3 at t ≈ 2^52).
- **PROOF:** openfheorg/openfhe-development#1417 (extending #1406 / Discourse 2379 on OpenFHE v1.6.1): BFV Decrypt after Compress fails in every slot of a fresh encryption for t > 2^53 and fails at 0.3 of the noise threshold for t ≈ 2^52. ([source](https://github.com/openfheorg/openfhe-development/issues/1417))

### `CRYPTO-136` — ckks_bootstrapping (`SCAR-S2` · `CODE-PROVABLE:crypto_poc_script` · `STPA:WRONG-REGIME`)
- **DON'T:** DO NOT use single-iteration ModRaise-first standard CKKS bootstrapping with UNIFORM_TERNARY, FLEXIBLEAUTO, scalingModSize=50, and multiplicativeDepth >= 25 on OpenFHE v1.6.0.
- **WHEN:** Running 1-iteration standard CKKS bootstrap on OpenFHE v1.6.0 with UNIFORM_TERNARY secret key, FLEXIBLEAUTO, levelBudget={3,3}, scalingModSize=50, and multiplicativeDepth >= 25.
- **WHY:** A v1.6.0 regression in this parameter regime injects ~0.2–0.5 approximation error instead of ~1e-4, causing public cc->Decrypt/Decode() to abort with 'approximation error is too high' (while SPARSE_TERNARY, 2-iteration UNIFORM_TERNARY, scalingModSize=59, or multiplicativeDepth=20 remain unaffected).
- **PROOF:** openfheorg/openfhe-development#1364: clean build of OpenFHE v1.6.0 (6206d24f) produces ~0.2–0.5 decode error and throws in Decode() under 1-iteration UNIFORM_TERNARY, FLEXIBLEAUTO, levelBudget={3,3}, scalingModSize=50, multDepth >= 25, whereas v1.5.1 succeeds. ([source](https://github.com/openfheorg/openfhe-development/issues/1364))

### `CRYPTO-138` — bfv_plaintext_ops_and_openmp (`SCAR-S2` · `CODE-PROVABLE:crypto_poc_script` · `STPA:BAD-TIMING`)
- **DON'T:** DO NOT multiply, add, or subtract a BFV EvalMultNoRelin output with a packed plaintext before converting to EVALUATION format, especially under WITH_OPENMP=ON builds.
- **WHEN:** Combining an un-relinearized BFV product (EvalMultNoRelin) with a packed plaintext via EvalAdd, EvalSub, or EvalMult in OpenFHE v1.6.1 with default WITH_OPENMP=ON.
- **WHY:** EvalMultNoRelin outputs a COEFFICIENT-format ciphertext while plaintexts use EVALUATION format: EvalAdd/EvalSub silently corrupt 8/8 slots (even after Relinearize), and EvalMult(ct_no_relin, plaintext) throws a format-mismatch exception inside an OpenMP parallel region, causing uncatchable process termination.
- **PROOF:** openfheorg/openfhe-development#1408 (OpenFHE v1.6.1, WITH_OPENMP=ON): EvalAdd/EvalSub of EvalMultNoRelin output and plaintext corrupts 8/8 checked slots across all 4 mult techniques, and EvalMult(EvalMultNoRelin(a,b), plaintext) aborts past try/catch even with OMP_NUM_THREADS=1. ([source](https://github.com/openfheorg/openfhe-development/issues/1408))

### `CRYPTO-140` — bfv_rns_relinearization (`SCAR-S2` · `CODE-PROVABLE:crypto_poc_script` · `STPA:WRONG-REGIME`)
- **DON'T:** NEVER select RNS levels to drop in BFV relinearization using FindLevelsToDrop(..., isKeySwitch = false) instead of the key-switching criterion.
- **WHEN:** Implementing or modifying leveled RNS BFV relinearization (such as LeveledSHEBFVRNS::RelinearizeCore) paired with BV key switching.
- **WHY:** Passing isKeySwitch = false applies the multiplication-only criterion and omits the BV key-switching noise added at the lower modulus level, so the dropped modulus leaves insufficient noise margin and corrupts every slot.
- **PROOF:** openfheorg/openfhe-development#1407: LeveledSHEBFVRNS::RelinearizeCore calls FindLevelsToDrop(..., isKeySwitch = false), unlike EvalFastRotationPrecompute which already uses the key-switching criterion. ([source](https://github.com/openfheorg/openfhe-development/issues/1407))

### `CRYPTO-141` — fhe_depth_testing (`SCAR-S2` · `CODE-PROVABLE:crypto_poc_script` · `STPA:OVERDONE`)
- **DON'T:** DO NOT validate a leveled BFV configuration using only shallow or intermediate-depth EvalMult tests instead of full-depth squaring and product chains.
- **WHEN:** Testing leveled BFV schemes with level-dropping relinearization (e.g., HPSPOVERQLEVELED with BV key switching) across multiplicative depths >= 2.
- **WHY:** Omitted BV key-switching noise from premature level dropping accumulates along the chain and may only cross the decryption failure boundary at the terminal multiplication while earlier levels still decrypt accurately.
- **PROOF:** openfheorg/openfhe-development#1407: in bfv-default-relin-chain.cpp at t=786433 and depth=6, silent corruption triggers specifically on the last squaring (20/20 runs wrong). ([source](https://github.com/openfheorg/openfhe-development/issues/1407))

### `CRYPTO-142` — ckks_fhew_scheme_switching (`SCAR-S2` · `CODE-PROVABLE:crypto_poc_script` · `STPA:WRONG-REGIME`)
- **DON'T:** DO NOT run EvalCKKStoFHEW() under FIXEDAUTO or FIXEDMANUAL scaling with a 20-bit scaling modulus when exact or unbiased integer transfer is required.
- **WHEN:** OpenFHE CKKS-to-FHEW scheme switching configured with FIXEDAUTO or FIXEDMANUAL rescaling and a small (20-bit) scaling modulus.
- **WHY:** Under FIXEDAUTO or FIXEDMANUAL with a 20-bit scaling modulus, scheme switching loses precision / under-scales during the CKKS-to-FHEW transition, biasing decoded FHEW outputs ~4.7% downward in every slot.
- **PROOF:** openfheorg/openfhe-development#1404: encrypting 10, adding the ciphertext to itself, and switching via EvalCKKStoFHEW() yields 19 in every slot instead of 20 (~4.7% too small). ([source](https://github.com/openfheorg/openfhe-development/issues/1404))

### `CRYPTO-144` — rns_modular_arithmetic (`SCAR-S2` · `CODE-PROVABLE:crypto_poc_script` · `STPA:WRONG-REGIME`)
- **DON'T:** NEVER call ModSubFast(x, q_j) in RNS base-conversion routines when x is an enlarged auxiliary modulus like m_sk not guaranteed strictly below q_j.
- **WHEN:** Implementing RNS fast base conversion (such as FastBaseConvSK) in 64-bit word arithmetic where an auxiliary modulus can exceed individual ciphertext CRT primes q_j.
- **WHY:** ModSubFast skips modular reduction and assumes operands are strictly < q_j; when BEHZ enlarges m_sk past q_j, subtracting without reducing m_sk mod q_j underflows the 64-bit word and silently wraps.
- **PROOF:** openfheorg/openfhe-development#1414: reducing m_sk mod q_j and calling ModSub instead of ModSubFast(m_sk, q_j) in FastBaseConvSK eliminates the wrap while remaining bit-identical when non-wrapping. ([source](https://github.com/openfheorg/openfhe-development/issues/1414))

### `CRYPTO-145` — bfv_behz_multiplication (`SCAR-S2` · `CODE-PROVABLE:crypto_poc_script` · `STPA:WRONG-REGIME`)
- **DON'T:** DO NOT assume EvalMultNoRelin bypasses BEHZ base-conversion wraparound or that a single passing run at t ~ 2^35 rules out m_sk corruption.
- **WHEN:** Evaluating BFV BEHZ multiplication (EvalMult, EvalMultNoRelin, EvalSquare) near the m_sk enlargement boundary (e.g., 40-bit primes with t ~ 2^35).
- **WHY:** The FastBaseConvSK ModSubFast wraparound occurs inside the BEHZ tensor-product base conversion independent of relinearization, and at ~9 bits of m_sk excess it corrupts only some randomized runs intermittently.
- **PROOF:** openfheorg/openfhe-development#1414: reproducer uses EvalMultNoRelin(Enc(0), Enc(0)) and observes intermittent wrong runs at t ~ 2^35 (m_sk 9 bits longer) before deterministic failure at t ≈ 2^36. ([source](https://github.com/openfheorg/openfhe-development/issues/1414))

### `CRYPTO-148` — bfv_technique_portability (`SCAR-S2` · `CODE-PROVABLE:crypto_poc_script` · `STPA:WRONG-REGIME`)
- **DON'T:** NEVER extrapolate validated 46-bit plaintext modulus bounds from HPS or HPSPOVERQ BFV onto BEHZ configurations.
- **WHEN:** Switching BFV SetMultiplicationTechnique from HPS/HPSPOVERQ/HPSPOVERQLEVELED to BEHZ while retaining large plaintext moduli (37 to 46 bits).
- **WHY:** Unlike HPS variants tested up to 46-bit plaintext moduli, BEHZ multiplies t by gamma = 2^26 inside 64-bit decryption arithmetic, creating a silent overflow wall at t > 2^37 even though the shared parameter API accepts much larger t.
- **PROOF:** openfheorg/openfhe-development#1413: OpenFHE tests 46-bit plaintext moduli for other BFV techniques and accepts BEHZ up to 2^42-2^45, yet BEHZ Decrypt breaks immediately above t = 2^37. ([source](https://github.com/openfheorg/openfhe-development/issues/1413))

### `CRYPTO-160` — rns_base_extension_overflow (`SCAR-S2` · `CODE-PROVABLE:crypto_poc_script` · `STPA:OMITTED`)
- **DON'T:** NEVER perform unguarded 64-bit RNS lazy reductions or CRT base-extension rounding across BFV/BGV/CKKS limbs
- **WHEN:** Implementing or modifying RNS limb arithmetic, NTT conversions, or large-scale (>60-bit) rescaling in FHE backends
- **WHY:** Failing to bound intermediate sums before CRT base conversion or dropping correction terms during RNS division silently wraps coefficients modulo Q without raising any exception.
- **PROOF:** OpenFHE, SEAL, and Lattigo issue trackers document precision loss and scaling bugs during RNS base-extension, NTT domain conversions, lazy reductions, and >60-bit composite scaling in CKKS/BFV. ([source](https://github.com/t81dev/digital-archaeology/blob/main/excavations/residue-number-system.md))

### `CRYPTO-161` — bfv_bgv_noise_underestimation (`SCAR-S2` · `CODE-PROVABLE:crypto_poc_script` · `STPA:WRONG-REGIME`)
- **DON'T:** NEVER use optimistic per-level noise growth formulas or under-sized ring dimensions in multiparty BFV/BGV
- **WHEN:** Selecting ciphertext modulus chains and ring dimensions for deep or multiparty BFV/BGV circuits
- **WHY:** Optimistic average-case noise tracking misses worst-case additive and key-switching tails across levels, silently crossing the q/t invariant noise ceiling and corrupting decrypted integers.
- **PROOF:** OpenFHE bug fixes updated BFV/BGV internal noise estimates (adding ~1 extra bit per multiplicative level) and corrected multiparty ring dimension underestimation that broke decryption budgets. ([source](https://github.com/openfheorg/openfhe-development/releases))

### `CRYPTO-461` — tfhe_gpu_pbs (`SCAR-S2` · `CODE-PROVABLE:crypto_poc_script` · `STPA:OMITTED`)
- **DON'T:** NEVER unconditionally dispatch GPU TFHE programmable bootstrapping to FP64 FFT kernels without checking hardware FP64 throughput and modulus-switch centering.
- **WHEN:** Deploying CUDA TFHE PBS across both datacenter GPUs (e.g., H100) and consumer GeForce GPUs (e.g., RTX 4090/5090) or substituting integer-NTT PBS.
- **WHY:** Consumer Ada/Blackwell GPUs run FP64 at 1/64 rate so FP64 FFT PBS lags behind integer-NTT PBS by 1.48x-1.63x, whereas H100 favors FFT by ~6x; additionally, swapping to integer-NTT PBS requires centered modulus switching to preserve the HPU p-fail security bound.
- **PROOF:** zama-ai/tfhe-rs#4027: Classical integer-NTT PBS achieves 10.0k-12.0k PBS/s vs 6.15k-8.15k on RTX 4090/5090 (vs 8.3k vs 17.0k on H100) and requires centered modulus switch for the 2^-132.2 p-fail analysis. ([source](https://github.com/zama-ai/tfhe-rs/issues/4027))

### `CRYPTO-462` — tfhe_parameter_bounds (`SCAR-S2` · `CODE-PROVABLE:crypto_poc_script` · `STPA:OMITTED`)
- **DON'T:** NEVER leave CarryModulus(0) unchecked in FHE noise-level or degree bound formulas using (carry_modulus * msg_modulus - 1).
- **WHEN:** Computing MaxNoiseLevel or MaxDegree from publicly constructible shortint MessageModulus and CarryModulus parameters across debug and release builds.
- **WHY:** Evaluating 0 * msg_modulus - 1 underflows unsigned arithmetic, panicking in debug builds while silently wrapping to u64::MAX in release builds—which effectively disables noise/degree ceiling checks—and patching MaxDegree alone leaves MaxNoiseLevel exposed.
- **PROOF:** zama-ai/tfhe-rs#3831: MaxNoiseLevel::from_msg_carry_modulus(MessageModulus(2), CarryModulus(0)) panics in debug and returns u64::MAX (18446744073709551615) in release even after PR #3827 covered MaxDegree. ([source](https://github.com/zama-ai/tfhe-rs/issues/3831))

### `CRYPTO-463` — tfhe_compact_pke (`SCAR-S2` · `CODE-PROVABLE:crypto_poc_script` · `STPA:OMITTED`)
- **DON'T:** NEVER rely solely on per-element modular reduction inside an encryption iterator to reject an encryption_modulus of zero.
- **WHEN:** Encrypting a variable-length iterator with an explicit modulus (such as CompactPublicKey::encrypt_iter_with_modulus) that also derives list-level degree metadata.
- **WHY:** An empty input iterator never executes the per-element message % encryption_modulus closure, bypassing the remainder-by-zero panic and evaluating Degree::new(encryption_modulus - 1), which panics in debug but silently returns a compact list with degree == u64::MAX in release.
- **PROOF:** zama-ai/tfhe-rs#3847: CompactPublicKey::encrypt_iter_with_modulus(empty_iter, 0) skips the modulo panic and returns an empty compact list with degree == u64::MAX in release builds. ([source](https://github.com/zama-ai/tfhe-rs/issues/3847))

### `CRYPTO-464` — tfhe_block_encoding (`SCAR-S2` · `CODE-PROVABLE:crypto_poc_script` · `STPA:OMITTED`)
- **DON'T:** NEVER allow zero-width or unvalidated >=32-bit block widths in radix bit-decomposers, nor defer message_modulus width validation until encrypt().
- **WHEN:** Constructing radix BlockDecomposer/BlockRecomposer helpers or accepting custom ClassicPBSParameters with arbitrary message_modulus values into gen_keys_radix.
- **WHY:** bits_per_block == 0 causes BlockDecomposer to yield an infinite non-progressing stream of 0s and BlockRecomposer to silently discard all blocks and return 0, while bits_per_block == 32 passes keygen and later panics on u32 mask checked_shl().unwrap() during encryption.
- **PROOF:** zama-ai/tfhe-rs#3813: BlockDecomposer::new(0x1234, 0) yields endless 0s, BlockRecomposer::recompose_unsigned([1,2,3], 0) returns 0, and message_modulus = 1 << 32 passes gen_keys_radix then panics in cks.encrypt(). ([source](https://github.com/zama-ai/tfhe-rs/issues/3813))

### `CRYPTO-465` — tfhe_strings_encoding (`SCAR-S2` · `CODE-PROVABLE:crypto_poc_script` · `STPA:OMITTED`)
- **DON'T:** NEVER accept keys in a lower-level FHE module constructor that violate bit-packing divisibility assumptions enforced only later during encryption.
- **WHEN:** Wrapping integer ClientKeys into domain-specific encoders (such as tfhe::strings::ClientKey) across parameter sets whose message_modulus bit width does not divide byte width (e.g., 3-bit MESSAGE_3_CARRY_3).
- **WHY:** strings::ClientKey::new accepts MESSAGE_3_CARRY_3 without error, then encrypt_ascii panics on assert_eq!(8 % ilog2, 0) while compact-list packing in the same module uses 7u32.div_ceil(ilog2), causing divergent parameter compatibility across sibling paths.
- **PROOF:** zama-ai/tfhe-rs#3846: tfhe::strings::ClientKey::new accepts PARAM_MESSAGE_3_CARRY_3_KS_PBS_GAUSSIAN_2M128 and panics in encrypt_ascii("A", None) at assert_eq!(8 % message_modulus.ilog2(), 0). ([source](https://github.com/zama-ai/tfhe-rs/issues/3846))

### `CRYPTO-471` — ckks_128bit_ring_dim_init (`SCAR-S2` · `CODE-PROVABLE:crypto_poc_script` · `STPA:BAD-TIMING`)
- **DON'T:** NEVER read parameters.GetRingDim() into std::log2() to size FHE moduli before ParamsGen resolves an unset (0) ring dimension from the security level.
- **WHEN:** Generating a 128-bit CKKS CryptoContext in NOISE_FLOODING_DECRYPT + EXEC_EVALUATION mode with HEStd_128_classic or HEStd_192_classic and auto ring dimension.
- **WHY:** Unset GetRingDim() equals 0 until ParamsGenCKKSRNS runs later, so 0.5 * std::log2(0) evaluates to -inf and casting it to uint32_t triggers C++ undefined behavior (yielding a 0-bit scaling modulus), causing LastPrime() to throw "overflow shrinking candidate" only in EXEC_EVALUATION.
- **PROOF:** openfheorg/openfhe-development#1469: On NATIVE_SIZE=128, genCryptoContextCKKSRNSInternal computes scalingModSize=0 and firstModSize=11 when RingDim is unset, failing at nbtheory-impl.h:LastPrime() in EXEC_EVALUATION while EXEC_NOISE_ESTIMATION succeeds. ([source](https://github.com/openfheorg/openfhe-development/issues/1469))

### `CRYPTO-504` — post_quantum_mldsa (`SCAR-S2` · `INFORMAL-ONLY` · `STPA:WRONG-REGIME`)
- **DON'T:** NEVER expose or default to importing semi-expanded ML-DSA private keys when seed-based private keys satisfy your key-management needs.
- **WHEN:** Designing ML-DSA signing APIs or private key serialization formats for FIPS 204 implementations.
- **WHY:** Importing semi-expanded private keys bypasses deterministic expansion from the seed and exposes the implementation to malformed or inconsistent internal key components and a much larger edge-case surface.
- **PROOF:** Overview in doc/mldsa.md warning that sign_noseed semi-expanded private key import "is not recommended and exposes the implementation to a lot more edge cases." ([source](https://github.com/C2SP/wycheproof/blob/main/doc/mldsa.md))

### `CRYPTO-505` — post_quantum_mldsa (`SCAR-S2` · `INFORMAL-ONLY` · `STPA:OMITTED`)
- **DON'T:** NEVER skip vectors lacking rnd when testing randomized ML-DSA signing, nor attempt to recompute msg and ctx from Internal precomputed-mu vectors.
- **WHEN:** Building a verification harness for randomized or External-Mu ML-DSA signing interfaces.
- **WHY:** Deterministic ML-DSA signing is equivalent to passing 32 zero bytes for rnd in the randomized interface, so dropping non-rnd vectors misses coverage; meanwhile NIST Internal vectors supply only precomputed mu (M' values) without accompanying msg/ctx and cannot be fed to standard (msg, ctx) APIs.
- **PROOF:** Signing section in doc/mldsa.md specifying 32-zero-byte rnd substitution for deterministic vectors and noting Internal vectors provide only mu without msg and ctx. ([source](https://github.com/C2SP/wycheproof/blob/main/doc/mldsa.md))

## 7. Constant-Time Impl, Fault Injection, Hardware & Libs (`66` walls · `23` Diamond S3)
> **Target / Criterion:** Zero Secret-Dependent Timing/Cache/Power Leakage

### `CRYPTO-031` — openssl_quic_handshake_performance (`DIAMOND-S3` · `CODE-PROVABLE:crypto_poc_script` · `STPA:WRONG-REGIME`)
- **DON'T:** Do not invoke `OSSL_DECODER_CTX_new_for_pkey` on hot QUIC or TLS handshake paths in OpenSSL 3.0 expecting OpenSSL 1.1 single-threaded throughput.
- **WHEN:** When decoding keys via `OSSL_DECODER_CTX_new_for_pkey` in OpenSSL 3.0 during high-frequency QUIC handshakes, even inside a single-threaded process.
- **WHY:** Unlike OpenSSL 1.1, OpenSSL 3.0's `OSSL_DECODER_CTX_new_for_pkey` unconditionally acquires and releases `pthread_rwlock` locks and performs case-insensitive string hashtable lookups against `OSSL_LIB_CTX`, turning ~26% of CPU time into lock and lookup overhead and doubling handshake test latency.
- **PROOF:** GitHub issue openssl/openssl#20286 ("3.0 performance degraded due to locking") shows `quic_lib_tests --gtest_filter=*ZeroRttDisabled*` time doubling in OpenSSL 3.0 vs 1.1 even in a single-threaded binary: `perf report` shows `__pthread_rwlock_rdlock` (8.38%) + `__pthread_rwlock_unlock` (7.65%) consuming ~16% CPU and case-insensitive hashtable lookup (`getrn` 4.98%, `ossl_tolower` 3.37%, `ossl_lh_strcasehash` 3.30%, `OPENSSL_strcasecmp` 2.72%, `ossl_lib_ctx_get_data` 2.29%) consuming ~10% CPU inside `OSSL_DECODER_CTX_new_for_pkey`. ([source](https://github.com/openssl/openssl/issues/20286))

### `CRYPTO-036` — rsa_fault_injection (`DIAMOND-S3` · `CODE-PROVABLE:exploit_poc_repro` · `STPA:WRONG-REGIME`)
- **DON'T:** Do NOT run unprotected RSA signing implementations (such as standard WolfSSL RSA signing) on multi-tenant FPGA-CPU hosts assuming practical Rowhammer key-faulting is too slow or rare.
- **WHEN:** Executing RSA signature generation in software (e.g., WolfSSL) on shared host DRAM alongside untrusted FPGA tenants.
- **WHY:** Accelerated FPGA-to-DRAM Rowhammering corrupts RSA state or intermediate values in memory within tens of signing operations (58 signatures on average), turning transient DRAM bit flips into deterministic cryptographic fault attacks.
- **PROOF:** In 'JackHammer: Efficient Rowhammer on Heterogeneous FPGA-CPU Platforms' (arXiv:1912.11523v3), FPGA-driven JackHammer reliably induces a fault in WolfSSL RSA signing after an average of 58 signatures (25% faster than CPU Rowhammer), and in some scenarios produces faulty signatures >3x more often and nearly 3x faster than conventional CPU Rowhammer. ([source](http://arxiv.org/abs/1912.11523v3))

### `CRYPTO-222` — ecc_constant_time_arithmetic (`DIAMOND-S3` · `CODE-PROVABLE:exploit_poc_repro` · `STPA:OMITTED`)
- **DON'T:** DO NOT assume constant-time source-level masks in Curve25519 or ECC libraries survive compiler optimization passes intact
- **WHEN:** Compiling Rust or C constant-time ECC scalar multiplication routines under optimizing toolchains
- **WHY:** Optimizing compilers like LLVM can transform conditional-select masks or boolean arithmetic back into secret-dependent branches, reintroducing timing side-channels in Curve25519 implementations.
- **PROOF:** OpenCVE advisories for curve25519-dalek documented timing side-channels introduced when compiler optimizations (LLVM) stripped constant-time assurances. ([source](https://app.opencve.io/cve/?product=curve25519-dalek&vendor=dalek))

### `CRYPTO-223` — ml_kem_timing_side_channels (`DIAMOND-S3` · `CODE-PROVABLE:crypto_poc_script` · `STPA:WRONG-REGIME`)
- **DON'T:** NEVER use native integer division or modulo operators on secret-dependent numerators during ML-KEM or Kyber decryption and coefficient decompression.
- **WHEN:** When implementing polynomial coefficient compression, decompression, or modular reduction over modulus q in lattice KEMs on CPUs or microcontrollers.
- **WHY:** Hardware integer division instructions such as Arm UDIV execute in variable time based on operand magnitude, creating timing leakage on secret polynomial values that accumulates across decapsulation queries to expose the secret key.
- **PROOF:** KyberSlash1 and KyberSlash2 (Bernstein et al., kyberslash.cr.yp.to, IACR TCHES 2025) compromised Kyber reference code, liboqs, and PQClean derivatives, recovering keys in minutes (KyberSlash2) to hours (KyberSlash1) on Arm Cortex-M4 and Cortex-A7. ([source](https://kyberslash.cr.yp.to/papers.html))

### `CRYPTO-251` — ecdsa_hnp_lattice (`DIAMOND-S3` · `CODE-PROVABLE:crypto_poc_script` · `STPA:WRONG-REGIME`)
- **DON'T:** NEVER assume sub-bit probabilistic nonce side-channel leaks are too noisy to break ECDSA keys
- **WHEN:** Evaluating side-channel leakage thresholds for ECDSA Montgomery ladder implementations
- **WHY:** While standard lattice HNP reductions stall below one deterministic leaked bit per signature, Fourier-based HNP solvers accumulate tiny statistical biases in the nonce MSB across large signature sets to recover the private scalar.
- **PROOF:** LadderLeak (IACR ePrint 2020/615) broke ECDSA implementations on curves including NIST P-192 and sect163r1 using Bleichenbacher Fourier analysis when Montgomery ladder timing leaked under 1 bit of MSB nonce information. ([source](https://www.lattices.io/guides/hidden-number-problem))

### `CRYPTO-252` — ecdsa_hnp_lattice (`DIAMOND-S3` · `INFORMAL-ONLY` · `STPA:OMITTED`)
- **DON'T:** DO NOT rely on hardware or Common Criteria TPM certification as proof of constant-time ECDSA/ECSchnorr signing
- **WHEN:** Deploying hardware TPMs or firmware secure enclaves for network-exposed ECDSA/ECSchnorr signing
- **WHY:** Certified firmware and silicon TPMs frequently implement variable-time scalar arithmetic based on nonce bit-length, allowing local or remote timing observers to extract 256-bit keys through lattice reduction.
- **PROOF:** TPM-Fail demonstrated private key recovery via HNP lattice attacks against Common Criteria-certified Intel fTPM and STMicroelectronics hardware TPMs, including remote StrongSwan IPsec VPN keys. ([source](https://arxiv.org/abs/1911.05673))

### `CRYPTO-254` — rfc6979_fault_attacks (`DIAMOND-S3` · `CODE-PROVABLE:crypto_poc_script` · `STPA:WRONG-REGIME`)
- **DON'T:** NEVER deploy pure unhedged deterministic RFC 6979 ECDSA on physical or fault-exposed signing devices
- **WHEN:** Designing ECDSA signing routines for smartcards, HSMs, hardware wallets, or glitchable CPUs
- **WHY:** Pure deterministic derivation guarantees identical nonce inputs on repeated signing of the same message, allowing a single induced fault in the hash or DRBG state to yield paired signatures that expose the private key; fresh local entropy hedging is required.
- **PROOF:** Poddebniak et al. (IACR ePrint 2017/1014, IEEE EuroS&P) demonstrated full key extraction via single-fault differential/lattice analysis against deterministic RFC 6979 signatures, motivating IETF CFRG hedged ECDSA. ([source](https://datatracker.ietf.org/doc/draft-irtf-cfrg-det-sigs-with-noise/04/))

### `CRYPTO-290` — dvfs_power_side_channels (`DIAMOND-S3` · `CODE-PROVABLE:exploit_poc_repro` · `STPA:WRONG-REGIME`)
- **DON'T:** NEVER assume constant-cycle instruction execution prevents remote timing key recovery on x86 CPUs with DVFS
- **WHEN:** Exposing constant-time cryptographic endpoints over a network on modern Intel or AMD processors
- **WHY:** Dynamic voltage and frequency scaling lowers CPU clock speed in proportion to data-dependent power draw, converting Hamming-weight power leakage into wall-clock latency differences.
- **PROOF:** Wang et al. (USENIX Security 2022, hertzbleed.com) extracted full SIKE keys remotely via millisecond-scale DVFS frequency throttling driven by data-dependent power differences. ([source](https://www.hertzbleed.com))

### `CRYPTO-292` — microarchitectural_prefetchers (`DIAMOND-S3` · `CODE-PROVABLE:exploit_poc_repro` · `STPA:WRONG-REGIME`)
- **DON'T:** NEVER treat constant-time memory access patterns as safe on Apple Silicon CPUs equipped with Data Memory-Dependent Prefetchers
- **WHEN:** Running constant-time classical or post-quantum cryptography on Apple Silicon M-series or A-series processors
- **WHY:** The DMP inspects loaded data contents and speculatively dereferences values resembling virtual pointers into cache, creating value-dependent cache timing leaks without secret-dependent addresses.
- **PROOF:** GoFetch (USENIX Security 2024, gofetch.fail) broke constant-time OpenSSL DH, Go RSA, CRYSTALS-Kyber, and CRYSTALS-Dilithium on M1/M2/M3 and A14 chips via DMP pointer-value dereferencing. ([source](https://gofetch.fail/))

### `CRYPTO-295` — cache_bank_side_channels (`DIAMOND-S3` · `CODE-PROVABLE:exploit_poc_repro` · `STPA:WRONG-REGIME`)
- **DON'T:** NEVER assume cache-line-uniform scatter-gather memory layouts defeat L1 data cache timing attacks on multi-banked caches
- **WHEN:** Protecting secret lookup tables in modular exponentiation using scatter-gather layouts across cache lines
- **WHY:** L1 data caches partitioned into parallel banks stall when concurrent accesses hit the same bank, leaking sub-cache-line offset bits despite uniform cache-line occupancy.
- **PROOF:** CacheBleed (Yarom, Genkin, Heninger, CHES 2016, ePrint 2016/224) recovered 4096-bit RSA keys from constant-time OpenSSL 1.0.2f in ~16,000 decryptions via L1D cache-bank conflicts. ([source](https://eprint.iacr.org/2016/224))

### `CRYPTO-298` — fault_injection_rsa_crt (`DIAMOND-S3` · `CODE-PROVABLE:crypto_poc_script` · `STPA:OMITTED`)
- **DON'T:** NEVER output an RSA-CRT signature without verifying the recombined result or applying fault-infective CRT recombination.
- **WHEN:** When deploying RSA signing accelerated via the Chinese Remainder Theorem (CRT) on hardware exposed to voltage, clock, EM, or laser glitches.
- **WHY:** Corrupting one CRT branch (mod p) while leaving mod q intact produces a faulty signature whose e-th power still matches m mod q but not mod p, factoring n via gcd(S_hat^e - m, n) = q from one glitch.
- **PROOF:** Boneh, DeMillo, and Lipton (EUROCRYPT '97 / Journal of Cryptology) demonstrated full RSA modulus factorization from a single transient fault in RSA-CRT; mitigated via output verification or Vigilant/Coron CRT protections. ([source](https://eprint.iacr.org/2012/553))

### `CRYPTO-299` — rsa_crt_modulus_faults (`DIAMOND-S3` · `CODE-PROVABLE:crypto_poc_script` · `STPA:WRONG-REGIME`)
- **DON'T:** NEVER assume randomized padding or unknown message inputs alone prevent RSA-CRT fault key recovery without internal CRT protections.
- **WHEN:** When signing randomized or blind messages with RSA-CRT in hardware tokens or smart cards lacking infective recombination.
- **WHY:** Extended Bellcore fault models recover prime factors without full plaintext knowledge or via faults on public-modulus/CRT parameters, and multi-prime RSA breaks similarly when any single prime branch is faulted.
- **PROOF:** Joye, Lenstra, Quisquater, Blomer, Seifert, and Naccache et al. extended Bellcore RSA-CRT fault models to unknown messages, public-modulus faults, and multi-prime RSA. ([source](https://perso.telecom-paristech.fr/pacalet/HWSec/lectures/faults/l-nb.pdf))

### `CRYPTO-315` — differential_privacy_arithmetic (`DIAMOND-S3` · `CODE-PROVABLE:python_math_sim` · `STPA:WRONG-REGIME`)
- **DON'T:** NEVER sample continuous Laplace or Gaussian DP noise via naive IEEE 754 inverse-CDF floating-point arithmetic.
- **WHEN:** When implementing additive differential privacy noise mechanisms on standard finite-precision CPUs.
- **WHY:** Finite-precision rounding creates a porous output support where specific floats have zero probability, leaking true records via least significant bits.
- **PROOF:** Mironov (ACM CCS 2012), "On Significance of the Least Significant Bits For Differential Privacy"; mitigated by the Snapping Mechanism or discrete noise. ([source](https://www.microsoft.com/en-us/research/wp-content/uploads/2012/10/lsbs.pdf))

### `CRYPTO-319` — tee_ciphertext_side_channels (`DIAMOND-S3` · `CODE-PROVABLE:exploit_poc_repro` · `STPA:WRONG-REGIME`)
- **DON'T:** NEVER assume constant-time cryptography remains secure inside AMD SEV guests when hypervisors observe VMSA ciphertext changes.
- **WHEN:** When running OpenSSL RSA or ECDSA inside confidential VMs whose register save areas lack per-write randomization.
- **WHY:** Observing whether encrypted VMSA blocks change across context switches reveals register-state stability without decryption, leaking private keys.
- **PROOF:** CIPHERLEAKS (USENIX Security); broke constant-time OpenSSL RSA and ECDSA private keys on AMD SEV by monitoring VMSA ciphertext modifications. ([source](https://www.usenix.org/conference/usenixsecurity21/presentation/li-mengyuan))

### `CRYPTO-348` — microarchitectural_timing_leak (`DIAMOND-S3` · `CODE-PROVABLE:crypto_poc_script` · `STPA:WRONG-REGIME`)
- **DON'T:** NEVER permit integer division instructions on secret-derived numerators even when the divisor is a public compile-time modulus.
- **WHEN:** Implementing lattice KEM decapsulation or polynomial message decoding in ML-KEM / Kyber reference or embedded code.
- **WHY:** Hardware dividers terminate early based on operand bit-width, leaking secret coefficient magnitudes via cycle counts or EM traces despite branchless source code.
- **PROOF:** KyberSlash1 and KyberSlash2 (Bernstein, Bhargavan et al., IACR TCHES 2025) recovered full Kyber secret keys in minutes to hours on ARM Cortex-M4 and Raspberry Pi from secret-dependent division by `KYBER_Q`. ([source](https://artifacts.iacr.org/tches/2025/a9/))

### `CRYPTO-380` — tls_cbc_timing (`DIAMOND-S3` · `CODE-PROVABLE:crypto_poc_script` · `STPA:WRONG-REGIME`)
- **DON'T:** NEVER rely on naive padding-error suppression to make MAC-then-Encrypt CBC suites side-channel safe.
- **WHEN:** When verifying HMAC tags inside TLS 1.0-1.2 CBC decryption pipelines.
- **WHY:** Compression-function block counts in Merkle-Damgard HMAC vary with inferred plaintext length, leaking padding structure through timing even when MAC checks always run.
- **PROOF:** TLS CVE-2013-0169 (Lucky 13) defeated unified error handling in OpenSSL, GnuTLS, and NSS via HMAC compression-block timing differences. ([source](https://quantumsequrity.com/blog/padding-oracle-attacks))

### `CRYPTO-382` — rsa_padding_oracles (`DIAMOND-S3` · `CODE-PROVABLE:crypto_poc_script` · `STPA:BAD-TIMING`)
- **DON'T:** NEVER branch on PKCS #1 v1.5 padding validity before selecting between decrypted secrets and pseudo-random fallback keys.
- **WHEN:** When implementing implicit rejection (RFC 5246) countermeasures in TLS RSA key exchange.
- **WHY:** If fallback generation, memory access, or error paths depend on padding-check outcomes, cache and timing channels differentiate valid from invalid ciphertexts.
- **PROOF:** GnuTLS CVE-2018-16868 and CVE-2024-0553 revealed persistent Bleichenbacher/Marvin timing leakage in RSA PKCS #1 v1.5 decryption paths. ([source](https://www.cve.org/CVERecord?id=CVE-2018-16868))

### `CRYPTO-384` — go_crypto_side_channels (`DIAMOND-S3` · `CODE-PROVABLE:crypto_poc_script` · `STPA:WRONG-REGIME`)
- **DON'T:** NEVER rely on RSA blinding alone to mask variable-time big-integer arithmetic in general-purpose math libraries.
- **WHEN:** When using general-purpose big-integer packages (such as Go math/big before 1.20) for private-key operations.
- **WHY:** Blinding masks the modular exponentiation base, but post-exponentiation unpadding and variable-time limb normalization still leak padding validity via timing.
- **PROOF:** Go CVE-2023-45287 showed math/big RSA blinding failed to prevent Marvin timing leaks in crypto/tls, forcing migration to constant-time RSA. ([source](https://nvd.nist.gov/vuln/detail/cve-2023-45287))

### `CRYPTO-507` — padding_oracles (`DIAMOND-S3` · `CODE-PROVABLE:crypto_poc_script` · `STPA:WRONG-REGIME`)
- **DON'T:** NEVER treat RSA-OAEP (PKCS #1 v2.0) as immune to padding oracles that leak only the leading zero-byte check
- **WHEN:** Implementing RSA-OAEP decryption error handling, timing paths, or ASN.1/I2OSP length validation in TLS, HSMs, or API endpoints
- **WHY:** Even though OAEP defeats Bleichenbacher's 0x00 0x02 check, distinguishing a leading non-zero byte (m >= B) from a subsequent OAEP hash/MGF1 failure via error codes or timing gives a 1-bit range oracle that binary-searches the exact plaintext via multiplicative blinding.
- **PROOF:** attacks/rsa/manger.py implements Manger's chosen-ciphertext attack recovering plaintext m in ~log2(N) queries using only a boolean oracle testing whether (c * f^e mod N) < B = 2^(8*(k-1)). ([source](https://github.com/jvdsn/crypto-attacks/blob/master/attacks/rsa/manger.py))

### `CRYPTO-510` — fault_injection (`DIAMOND-S3` · `CODE-PROVABLE:crypto_poc_script` · `STPA:OMITTED`)
- **DON'T:** NEVER release an RSA-CRT signature or decryption result without verifying s^e == m mod N against transient faults
- **WHEN:** Implementing Chinese Remainder Theorem acceleration for RSA signing or decryption on hardware, embedded targets, or shared memory
- **WHY:** A single transient bit-flip or glitch in one CRT branch (mod p or mod q) leaves the other residue intact, so the difference between the faulty output and m^(1/e) is divisible by exactly one prime factor, immediately factoring N via a single GCD.
- **PROOF:** attacks/rsa/crt_fault_attack.py recovers prime factor g = gcd(m - pow(s, e, n), n) from one faulty signature with known m (attack_known_m), or gcd(sv - sf, n) from one valid and one faulty signature on an unknown m (attack_unknown_m). ([source](https://github.com/jvdsn/crypto-attacks/blob/master/attacks/rsa/crt_fault_attack.py))

### `CRYPTO-516` — side_channels (`DIAMOND-S3` · `CODE-PROVABLE:crypto_poc_script` · `STPA:OMITTED`)
- **DON'T:** NEVER ignore partial LSB or MSB side-channel leakage of RSA private exponent d as insufficient to reconstruct the full key
- **WHEN:** Evaluating the impact of cache/power side-channel leaks that reveal only a fraction of the bits of RSA private key d
- **WHY:** With small public exponents like e=3 or e=65537, knowing even a small contiguous block of LSBs or MSBs of d constrains k in ed - 1 = k*phi(N) tightly enough for Hensel lifting and Coppersmith's method to recover the exact prime factors p and q.
- **PROOF:** attacks/rsa/partial_key_exposure.py combines Hensel lifting (_bdf_3) on k*p^2 + (e*d0 - (1+k*(N+1)))*p + k*N mod 2^l and Coppersmith univariate roots (_bdf_corollary_1) for LSBs, or narrow k-search (_bdf_theorem_6) for MSBs, to factor N. ([source](https://github.com/jvdsn/crypto-attacks/blob/master/attacks/rsa/partial_key_exposure.py))

### `CRYPTO-100` — openssl3_libctx_lock_contention (`DIAMOND-S3` · `INFORMAL-ONLY` · `STPA:OMITTED`)
- **DON'T:** NEVER migrate a high-concurrency multi-threaded AES/SHA server from OpenSSL 1.0.2 to 3.0.0 without benchmarking ossl_lib_ctx lock contention.
- **WHEN:** When running parallel cryptographic operations (such as AES and SHA) across many threads on multi-core Linux or Windows hosts.
- **WHY:** OpenSSL 3.0 routes hot cryptographic lookups through ossl_lib_ctx_ge_data and CRYPTO_THREAD_read_lock/write_lock/unlock, causing threads to collide in pthread wait states and serializing parallel workloads—raising 32-core Linux CPU load from ~800% to ~3000% and triggering overload killers.
- **PROOF:** openssl/openssl#17064 (Massive performance degradation in OpenSsl 3.0 if used in a heavy multi threaded server application) ([source](https://github.com/openssl/openssl/issues/17064))

### `CRYPTO-520` — fault_injection (`DIAMOND-S3` · `CODE-PROVABLE:crypto_poc_script` · `STPA:OMITTED`)
- **DON'T:** NEVER omit verifying s_valid versus s_faulty differences when non-CRT RSA signing experiences single-bit exponent faults
- **WHEN:** Hardening standard (non-CRT) RSA square-and-multiply or modular exponentiation against physical bit-flip or laser/voltage fault injection
- **WHY:** Unlike CRT faults that factor N, a transient single-bit flip in exponent d multiplies or divides the valid signature by m^(2^i) mod N; comparing the ratio of faulty to valid signatures against precomputed powers of m^(2^i) directly exposes the secret bit values of d.
- **PROOF:** attacks/rsa/d_fault_attack.py precomputes {pow(2, 2^i, n): i} and matches (sv^-1 * sfi mod n) or (sv * sfi^-1 mod n) to recover exact 0 or 1 bits of private exponent d from single-bit faults. ([source](https://github.com/jvdsn/crypto-attacks/blob/master/attacks/rsa/d_fault_attack.py))

### `CRYPTO-047` — twofish_key_schedule_spa_side_channel (`SCAR-S2` · `CODE-PROVABLE:crypto_poc_script` · `STPA:WRONG-REGIME`)
- **DON'T:** NEVER rely on secret-dependent branching or unprotected power leakage in Twofish key scheduling on 32-bit or 64-bit CPUs assuming wider registers or noisy measurements prevent key recovery.
- **WHEN:** When implementing the Twofish block cipher key schedule in software across 8-bit, 32-bit, or 64-bit architectures exposed to power-monitoring adversaries.
- **WHY:** Threshold preprocessing combined with least mean squares and an optimized Hamming mask search filters out substantial measurement noise and recovers the secret key unequivocally from Single/Simple Power Analysis traces regardless of 8-, 32-, or 64-bit word width.
- **PROOF:** "A Simple Power Analysis Attack on the Twofish Key Schedule" demonstrates full key recovery on 8-bit Twofish under substantial error via threshold preprocessing, least mean squares, and optimized Hamming mask search, and confirms 32-bit and 64-bit implementations are similarly vulnerable. ([source](http://arxiv.org/abs/1611.07109v1))

### `CRYPTO-221` — ecc_constant_time_arithmetic (`SCAR-S2` · `CODE-PROVABLE:z3_smt` · `STPA:OMITTED`)
- **DON'T:** NEVER deploy custom prime-field modular arithmetic without verifying carry-propagation edge cases across full limb bit-widths
- **WHEN:** Writing or optimizing multi-limb modular reduction and addition for ECC curves like P-256
- **WHY:** Rare carry-propagation overflows produce wrong intermediate field elements on specific inputs, silently corrupting curve signatures or enabling invalid-result fault/lattice key recovery.
- **PROOF:** CVE-2015-8803 in Nettle's NIST P-256 implementation arose from a carry-propagation error in modular arithmetic routines. ([source](https://www.rapid7.com/db/vulnerabilities/cve-2015-8803/))

### `CRYPTO-225` — falcon_side_channel_leakage (`SCAR-S2` · `CODE-PROVABLE:exploit_poc_repro` · `STPA:WRONG-REGIME`)
- **DON'T:** NEVER execute Falcon or FN-DSA FFT, LDL tree decomposition, or discrete Gaussian signing using unmasked native floating-point multiplication on embedded targets.
- **WHEN:** When deploying Falcon (FIPS 206 / FN-DSA) signing on physically accessible microcontrollers such as Arm Cortex-M4 without fixed-point or triple-word emulation.
- **WHY:** Floating-point arithmetic exhibits strongly data-dependent power and electromagnetic profiles across exponent and mantissa transitions, allowing physical side-channel capture during FFT and trapdoor evaluation to recover the secret basis.
- **PROOF:** FALCON Down (Karabulut & Aysu, DAC 2021) demonstrated electromagnetic side-channel key extraction targeting floating-point multiplications on Arm Cortex-M4, motivating fixed-point and triple-word replacements like TW-Falcon. ([source](https://csrc.nist.gov/csrc/media/Events/2022/fourth-pqc-standardization-conference/documents/papers/falcon-down-pqc2022.pdf))

### `CRYPTO-226` — falcon_sampler_spa (`SCAR-S2` · `CODE-PROVABLE:exploit_poc_repro` · `STPA:WRONG-REGIME`)
- **DON'T:** DO NOT implement Falcon SamplerZ floor, truncation, or conditional floating-point conversion routines with data-dependent conditional logic or unmasked bit extractions.
- **WHEN:** When engineering FN-DSA discrete Gaussian sampling and floating-point-to-integer conversion routines exposed to power or EM side-channel observation.
- **WHY:** Even when main FFT loops are protected, conditional handling of signs, rounding modes, and truncation in SamplerZ creates distinguishable power signatures that directly leak sampled secret lattice coordinates.
- **PROOF:** "Secret Key Recovery of FALCON using Simple Power Analysis in Conditional Calculator" (IACR TCHES 2026) demonstrated secret key recovery from conditional logic and conversion routines tied to Falcon floating-point management. ([source](https://artifacts.iacr.org/tches/2026/a31/))

### `CRYPTO-228` — fujisaki_okamoto_sca (`SCAR-S2` · `CODE-PROVABLE:exploit_poc_repro` · `STPA:OMITTED`)
- **DON'T:** NEVER treat the Fujisaki-Okamoto re-encryption phase inside ML-KEM decapsulation as side-channel safe or leave its NTT and hashing steps unmasked.
- **WHEN:** When implementing FO-transformed IND-CCA2 lattice KEM decapsulation (Kyber / ML-KEM) on hardware or embedded devices vulnerable to power or EM monitoring.
- **WHY:** FO re-encryption processes the decrypted candidate message and derived randomness through polynomial multiplications, NTTs, and hashes; SPA/DPA leakage on those intermediates recovers the plaintext message or long-term secret key despite CCA2 theory.
- **PROOF:** IACR ePrint and hardware SCA studies on FO-transformed Kyber/ML-KEM decapsulation confirm that power/EM traces captured during the re-encryption loop bypass idealized FO security bounds unless masking covers re-encryption. ([source](https://arxiv.org/html/2606.31681v1))

### `CRYPTO-229` — dilithium_abort_leakage (`SCAR-S2` · `CODE-PROVABLE:exploit_poc_repro` · `STPA:OMITTED`)
- **DON'T:** NEVER leave aborted signing attempts unmasked or side-channel exposed in Dilithium or ML-DSA rejection-sampling loops.
- **WHEN:** When implementing Fiat-Shamir-with-aborts signing (CRYSTALS-Dilithium / ML-DSA) where intermediate NTT and response computations are observable via power or EM traces.
- **WHY:** Even though rejected signatures are discarded and never output, single-trace leakage of their challenge Hamming weights and response parameters yields linear inequality constraints that an ILP solver can invert to recover the secret key.
- **PROOF:** Side-channel analyses extending Karabulut et al. (HOST 2021) demonstrated full Dilithium private key recovery within minutes by converting single-trace NTT/response leakage from rejected signatures into Integer Linear Programming bounds. ([source](https://pure.ecnu.edu.cn/en/publications/rejected-signatures-challenges-pose-new-challenges-key-recovery-o/))

### `CRYPTO-230` — mldsa_fault_nonce_reuse (`SCAR-S2` · `CODE-PROVABLE:exploit_poc_repro` · `STPA:OMITTED`)
- **DON'T:** DO NOT leave ML-DSA hedged-mode SHAKE XOF seed-absorption and nonce-derivation steps unprotected against instruction-skip or glitch fault injection.
- **WHEN:** When deploying deterministic or hedged ML-DSA / Dilithium signing on embedded chips or smartcards exposed to voltage or electromagnetic fault injection.
- **WHY:** A single glitch skipping message or randomness absorption inside SHAKE forces identical masking polynomials across distinct messages, allowing trivial algebraic elimination of the nonce to solve for the secret signing key.
- **PROOF:** Fault-injection studies on NIST PQC standards (KU Leuven; DiVA) showed that glitching SHAKE seed expansion in ML-DSA hedged mode forces nonce reuse across signatures and yields full key recovery. ([source](https://lirias.kuleuven.be/retrieve/83c09a76-e2bf-4e5d-9cca-4a2d0e681a8b))

### `CRYPTO-231` — mldsa_rejection_fault_bypass (`SCAR-S2` · `CODE-PROVABLE:exploit_poc_repro` · `STPA:OMITTED`)
- **DON'T:** NEVER rely on a single unverified conditional branch to enforce coefficient infinity-norm bounds in Dilithium or ML-DSA rejection sampling.
- **WHEN:** When outputting candidate Fiat-Shamir-with-aborts signatures on hardware susceptible to clock, voltage, or laser fault injection.
- **WHY:** If a fault forces an out-of-bounds signature past the rejection check, the emitted signature violates the masking distribution and leaks exact linear relationships involving the secret key vectors and challenge polynomial.
- **PROOF:** Fault-attack research on Dilithium/ML-DSA (DiVA; ECNU) confirms that bypassing conditional norm checks emits malformed signatures whose algebraic structure enables direct secret key recovery. ([source](https://www.diva-portal.org/smash/get/diva2:1890088/FULLTEXT02.pdf))

### `CRYPTO-250` — ecdsa_hnp_lattice (`SCAR-S2` · `CODE-PROVABLE:crypto_poc_script` · `STPA:OMITTED`)
- **DON'T:** DO NOT accept explicit curve parameters in ECDSA signing APIs without constant-time ladder enforcement
- **WHEN:** Handling ASN.1 or caller-supplied elliptic curve parameters in cryptographic libraries
- **WHY:** Libraries often route named curves through hardened constant-time scalar multipliers while falling back to unhardened generic routines when explicit domain parameters omit cofactor or curve-ID metadata.
- **PROOF:** CVE-2019-1547 in OpenSSL showed that signing with explicit curve parameters lacking cofactor/named-curve metadata bypassed constant-time countermeasures, exposing ECDSA nonces to bit-length timing analysis. ([source](https://www.cve.org/CVERecord?id=CVE-2019-1547))

### `CRYPTO-255` — rfc6979_fault_attacks (`SCAR-S2` · `CODE-PROVABLE:crypto_poc_script` · `STPA:OMITTED`)
- **DON'T:** DO NOT omit fresh local entropy hedging in deterministic EdDSA signing on fault-susceptible hardware
- **WHEN:** Implementing Ed25519 or Ed448 signing on embedded tokens or hardware security modules
- **WHY:** Deterministic nonce computation from only the secret prefix and message allows repeated signing under transient clock or voltage glitches to leak differential nonce relations unless randomized hedging is mixed in.
- **PROOF:** IETF CFRG Hedged ECDSA and EdDSA specifications address deterministic signature schemes (including Ed25519) because single-fault attacks documented in ePrint 2017/1014 compromise unhedged deterministic nonce derivation. ([source](https://www.ietf.org/archive/id/draft-irtf-cfrg-det-sigs-with-noise-05.html))

### `CRYPTO-256` — rsa_bleichenbacher_oracles (`SCAR-S2` · `CODE-PROVABLE:crypto_poc_script` · `STPA:OMITTED`)
- **DON'T:** NEVER assume suppressing explicit TLS error alerts mitigates Bleichenbacher oracles on RSA PKCS#1 v1.5 decryption
- **WHEN:** Operating or hardening RSA PKCS#1 v1.5 key-encapsulation or decryption endpoints
- **WHY:** Even when malformed ciphertexts trigger identical TLS alert codes and fallback session keys, non-constant-time BigNum arithmetic, unpadded-length branches, or wrapper allocation paths leak padding validity over statistical network timing.
- **PROOF:** The Marvin Attack (CVE-2022-4304) exploited nanosecond-scale timing variations in OpenSSL, GnuTLS, NSS, pyca/cryptography, and M2Crypto to resurrect Bleichenbacher decryption despite suppressed padding error alerts. ([source](https://www.redhat.com/en/blog/marvin-attack))

### `CRYPTO-257` — rsa_bleichenbacher_oracles (`SCAR-S2` · `CODE-PROVABLE:crypto_poc_script` · `STPA:WRONG-REGIME`)
- **DON'T:** NEVER expose distinct connection teardown behaviors across RSA PKCS#1 v1.5 decryption failure branches
- **WHEN:** Implementing TLS record-layer state machines or load-balancer SSL termination stacks
- **WHY:** Any observable transport divergence—such as immediate connection termination, delayed handshake timeout, or distinct alert framing—acts as a valid-padding bit oracle enabling Bleichenbacher ciphertext decryption and signature forgery.
- **PROOF:** ROBOT (USENIX Security 2018) compromised major TLS appliances from vendors including Cisco, F5, and Citrix via subtle TCP RST, timeout, and error-path differences acting as Bleichenbacher oracles. ([source](https://www.usenix.org/system/files/conference/usenixsecurity18/sec18-bock.pdf))

### `CRYPTO-291` — dvfs_power_side_channels (`SCAR-S2` · `CODE-PROVABLE:exploit_poc_repro` · `STPA:OMITTED`)
- **DON'T:** DO NOT leave secret-dependent bit patterns unmasked in long-running public-key or PQC operations susceptible to power amplification
- **WHEN:** Deploying constant-time signature or KEM operations in multi-tenant or remotely queryable services
- **WHY:** Chosen inputs can amplify subtle single-bit power differentials across thousands of loop iterations until package-wide frequency throttling leaks secret state across isolation boundaries.
- **PROOF:** Hertzbleed follow-up research (IEEE S&P / NSF) extended DVFS frequency-throttling key leakage to constant-time ECDSA, Classic McEliece, and cross-domain integrated GPUs/browsers. ([source](https://par.nsf.gov/servlets/purl/10466380))

### `CRYPTO-293` — microarchitectural_prefetchers (`SCAR-S2` · `CODE-PROVABLE:exploit_poc_repro` · `STPA:WRONG-REGIME`)
- **DON'T:** DO NOT rely on macOS userland configuration or OS updates to neutralize Apple Silicon DMP hardware side channels
- **WHEN:** Shipping cryptographic libraries for unprivileged macOS userland execution on M1/M2/M3 hardware
- **WHY:** Because DMP behavior is baked into silicon and lacks userland disable controls, software must mask or encode secret intermediates so no loaded word resembles a valid memory address.
- **PROOF:** GoFetch (gofetch.fail / USENIX Security 2024) documented that disabling DMP via SYS_APL_HID11_EL1 requires kernel privileges unavailable to standard macOS applications, forcing cryptographic blinding. ([source](https://www.usenix.org/conference/usenixsecurity24/presentation/chen-boru))

### `CRYPTO-294` — microarchitectural_prefetchers (`SCAR-S2` · `CODE-PROVABLE:exploit_poc_repro` · `STPA:OMITTED`)
- **DON'T:** NEVER omit input blinding or intermediate state encoding against chosen-ciphertext DMP triggers in IND-CCA2 lattice KEMs
- **WHEN:** Implementing decapsulation in lattice KEMs such as ML-KEM/Kyber on DMP-enabled CPUs
- **WHY:** Even when decapsulation uses constant-time rejection, secret-dependent intermediate coefficients can be steered into pointer-like ranges by adversarial inputs, leaking key shares via prefetch cache state.
- **PROOF:** GoFetch (USENIX Security 2024) demonstrated end-to-end CRYSTALS-Kyber key extraction using chosen ciphertexts to induce controlled decryption-failure intermediates observed via DMP cache activations. ([source](https://pradyumnashome.com/documents/papers/2024_usenix_security_gofetch.pdf))

### `CRYPTO-296` — tls_cbc_padding_timing (`SCAR-S2` · `CODE-PROVABLE:crypto_poc_script` · `STPA:WRONG-REGIME`)
- **DON'T:** NEVER deploy MAC-then-encrypt CBC modes in network protocols or attempt to patch them with ad-hoc dummy-loop timing fixes
- **WHEN:** Designing or maintaining authenticated symmetric record encryption in TLS/DTLS-style protocols
- **WHY:** Because padding length determines how many 64-byte compression blocks HMAC processes before verification, residual microarchitectural and path differences survive superficial constant-time patches.
- **PROOF:** Lucky 13 (AlFardan & Paterson, 2013) and Lucky 13 Strikes Back proved CBC padding/HMAC-block timing leaks persist through pseudo-constant-time patches, forcing migration to AEAD. ([source](https://quantumsequrity.com/blog/lucky-13-timing))

### `CRYPTO-297` — speculative_constant_time (`SCAR-S2` · `CODE-PROVABLE:exploit_poc_repro` · `STPA:WRONG-REGIME`)
- **DON'T:** NEVER assume architectural constant-time guarantees survive transient speculative execution across conditional bounds or branches
- **WHEN:** Executing cryptographic routines with input validation branches or shared arrays on out-of-order CPUs
- **WHY:** Transient instructions executed on mispredicted paths dereference secret-dependent addresses and alter shared cache state before architectural retirement discards the speculative frame.
- **PROOF:** Spectre-v1 research (USENIX Security / ASPLOS) showed out-of-order speculative loads past mispredicted branches leave secret-dependent cache footprints despite architectural rollback. ([source](https://www.usenix.org/system/files/usenixsecurity25-zhu-yiming.pdf))

### `CRYPTO-302` — dpa_power_side_channel (`SCAR-S2` · `CODE-PROVABLE:exploit_poc_repro` · `STPA:WRONG-REGIME`)
- **DON'T:** NEVER treat constant-time software control flow as sufficient defense against differential power or EM side-channel key extraction.
- **WHEN:** When deploying AES or ECC on smart cards, microcontrollers, FPGAs, or SoCs accessible to physical power or EM probes.
- **WHY:** Even without timing variation, CMOS switching current correlates with the Hamming weight and distance of intermediate register values, letting statistical averaging isolate secret key bits above noise.
- **PROOF:** Kocher, Jaffe, and Jun (1999) introduced Differential Power Analysis (DPA), breaking constant-flow smart card implementations via statistical power-trace partitioning. ([source](https://paulkocher.com/doc/DifferentialPowerAnalysis.pdf))

### `CRYPTO-303` — cpa_aes_sbox_leakage (`SCAR-S2` · `CODE-PROVABLE:exploit_poc_repro` · `STPA:OMITTED`)
- **DON'T:** NEVER implement unmasked AES SubBytes lookups on physically observable hardware without cryptographic secret sharing or dual-rail hiding.
- **WHEN:** When executing AES encryption or decryption on embedded MCUs, IoT devices, or hardware accelerators lacking masking countermeasures.
- **WHY:** The non-linear AES S-box amplifies single-bit key-guess differences into uncorrelated Hamming weights, enabling Pearson correlation across traces to recover each subkey byte independently.
- **PROOF:** Brier et al. (CHES 2004, documented in SCA surveys) formalized Correlation Power Analysis (CPA), recovering 128-bit AES keys via Pearson correlation against Hamming-weight S-box models. ([source](https://petrsocha.cz/publications/submission-ecyps4.pdf))

### `CRYPTO-304` — spa_ecc_scalar_leakage (`SCAR-S2` · `CODE-PROVABLE:exploit_poc_repro` · `STPA:OMITTED`)
- **DON'T:** NEVER execute conditional point operations or distinguishable dummy steps in ECC scalar multiplication without unified formulas and scalar blinding.
- **WHEN:** When implementing ECDSA, ECDH, or EdDSA scalar multiplication on embedded targets inspectable via single-trace power or EM measurement.
- **WHY:** Asymmetric branches or unbalanced memory accesses between point doubling and addition create distinct per-bit amplitude patterns, revealing the entire private scalar from a single trace.
- **PROOF:** Kocher et al. SPA methodology and CHES/IACR embedded ECC studies establish single-trace scalar recovery whenever point-doubling and addition exhibit asymmetric power profiles. ([source](https://web.mit.edu/6.857/OldStuff/Fall03/ref/kocher-DPATechInfo.pdf))

### `CRYPTO-305` — dfa_aes_round_faults (`SCAR-S2` · `CODE-PROVABLE:crypto_poc_script` · `STPA:OMITTED`)
- **DON'T:** NEVER release AES ciphertexts from a fault-exposed engine without redundant round checks or error-detecting parity across late rounds.
- **WHEN:** When running AES on smart cards, secure elements, or embedded CPUs exposed to laser, EMFI, or voltage fault injection.
- **WHY:** A single-byte fault injected before the final MixColumns propagates through ShiftRows and SubBytes into four structured ciphertext bytes, letting differential comparison solve the final round subkey.
- **PROOF:** Differential Fault Analysis (DFA) literature (cryptologie.net / CHES fault-analysis studies) recovers AES round keys from minimal faulty ciphertext pairs targeting late diffusion rounds. ([source](https://cryptologie.net/posts/differential-fault-analysis/))

### `CRYPTO-316` — differential_privacy_arithmetic (`SCAR-S2` · `CODE-PROVABLE:python_math_sim` · `STPA:OMITTED`)
- **DON'T:** DO NOT scale uniform pseudo-random floats directly by the DP sensitivity parameter without snapping onto a bounded discrete grid.
- **WHEN:** When retrofitting continuous DP mechanisms into production analytics pipelines or libraries like OpenDP.
- **WHY:** Direct floating-point scaling breaks bounded probability ratios between neighboring outputs, letting repeated queries infer exact database inputs.
- **PROOF:** Mironov (ACM CCS 2012) & OpenDP finite-precision guidance; requires snapping onto power-of-two grids or discrete geometric mechanisms. ([source](https://github.com/opendifferentialprivacy/whitenoise-core/issues/242))

### `CRYPTO-320` — tee_ciphertext_side_channels (`SCAR-S2` · `CODE-PROVABLE:exploit_poc_repro` · `STPA:OVERDONE`)
- **DON'T:** DO NOT restrict ciphertext side-channel mitigations solely to CPU register save pages on statelessly encrypted TEE memory.
- **WHEN:** When designing guest kernels, stacks, and heaps for confidential VMs on AMD SEV-SNP.
- **WHY:** Stateless block-level memory encryption causes deterministic ciphertext reuse and change patterns across stack and heap structures, leaking secrets.
- **PROOF:** "A Systematic Look at Ciphertext Side Channels on AMD SEV-SNP" proved leakage generalizes beyond VMSA to generic guest memory pages. ([source](https://yinqian.org/papers/sp22b.pdf))

### `CRYPTO-330` — hash_to_curve_timing_leak (`SCAR-S2` · `CODE-PROVABLE:exploit_poc_repro` · `STPA:WRONG-REGIME`)
- **DON'T:** DO NOT implement hash-to-curve for BLS or ECVRF using variable-iteration try-and-increment loops over secret or session-sensitive inputs.
- **WHEN:** When mapping secret tokens, VRF pre-images, or private identity inputs onto elliptic curve points inside cryptographic libraries.
- **WHY:** Iteration count depends directly on whether candidate x-coordinates satisfy the curve equation, creating an input-dependent timing side channel.
- **PROOF:** IETF RFC 9380 (Hashing to Elliptic Curves) explicitly discourages try-and-increment in favor of constant-time SSWU/ELL2 mappings to stop timing leaks. ([source](https://www.rfc-editor.org/rfc/rfc9380.html))

### `CRYPTO-349` — ffi_wrapper_spec_gap (`SCAR-S2` · `CODE-PROVABLE:exploit_poc_repro` · `STPA:OMITTED`)
- **DON'T:** NEVER wrap a formally verified cryptographic core in unverified FFI or API glue without proving pre-transformation invariants across the boundary.
- **WHEN:** Exposing HACL* or Fiat-Crypto primitives through Rust, Python, or C host bindings with key-preprocessing helpers.
- **WHY:** Wrappers can redundantly apply non-idempotent operations like scalar clamping or violate disjointness preconditions, silently degrading entropy or breaking kernel axioms.
- **PROOF:** RUSTSEC-2026-0026 / CVE-2026-76234 in `libcrux-ed25519` (binding HACL*) applied Ed25519 scalar clamping twice in wrapper/translation glue outside the verified core proof. ([source](https://symbolic.software/blog/2026-02-12-ce-labs-response/))

### `CRYPTO-350` — asn1_parser_trust_gap (`SCAR-S2` · `CODE-PROVABLE:exploit_poc_repro` · `STPA:OMITTED`)
- **DON'T:** NEVER feed untrusted X.509 or ASN.1 DER/BER inputs through hand-written C parsers into verified cryptographic primitives without proved output-bound invariants.
- **WHEN:** Integrating verified curve or signature kernels inside TLS stacks such as NSS or Apple Security.framework.
- **WHY:** ASN.1 decoders miscalculate decoded output lengths before memory copy, causing heap corruption before execution ever reaches the verified math kernel.
- **PROOF:** Google Project Zero analysis of Apple iOS/macOS ASN.1 vulnerability CVE-2021-30737 (forked from Mozilla NSS) showed unverified output-buffer size assumptions triggered out-of-bounds memory corruption. ([source](https://projectzero.google/2022/04/cve-2021-30737-xerubs-2021-ios-asn1.html))

### `CRYPTO-372` — jose_jwt_jwe (`SCAR-S2` · `CODE-PROVABLE:crypto_poc_script` · `STPA:WRONG-REGIME`)
- **DON'T:** DO NOT expose distinct padding errors or variable decryption timing on JWE RSA1_5 (PKCS#1 v1.5) key unwrapping; deprecate RSA1_5 or use constant-time implicit rejection.
- **WHEN:** Operating JWE decryption endpoints supporting RSA1_5 Content Encryption Key unwrapping.
- **WHY:** Distinct exceptions or microsecond timing leaks during PKCS#1 v1.5 unpadding create a Bleichenbacher adaptive chosen-ciphertext oracle, letting an unauthenticated attacker decrypt the wrapped CEK and recover confidential JWE payloads without the private key.
- **PROOF:** Bleichenbacher (1998), ROBOT, and Marvin attacks break RSA-PKCS1v1.5 key wrapping whenever padding-failure exceptions or timing side channels leak validity; JOSE advisories enforce RSA-OAEP or constant-time implicit rejection. ([source](https://nvd.nist.gov/vuln/detail/CVE-2026-65626))

### `CRYPTO-379` — constant_time_cbc (`SCAR-S2` · `CODE-PROVABLE:crypto_poc_script` · `STPA:OVERDONE`)
- **DON'T:** NEVER introduce early-exit or length-dependent checks in hardware-accelerated CBC padding verification paths.
- **WHEN:** When optimizing symmetric decryption and MAC verification loops with SIMD or AES-NI assembly.
- **WHY:** Even identical error alerts leak padding validity through microsecond timing differences in assembly verification paths, recreating a remote padding oracle.
- **PROOF:** OpenSSL CVE-2016-2107 introduced a timing side-channel in AES-NI CBC padding validation, enabling MitM plaintext recovery. ([source](https://quantumsequrity.com/blog/padding-oracle-attacks))

### `CRYPTO-381` — rsa_padding_oracles (`SCAR-S2` · `CODE-PROVABLE:crypto_poc_script` · `STPA:WRONG-REGIME`)
- **DON'T:** NEVER expose variable-time padding inspection or conditional fallback logic during RSA PKCS #1 v1.5 decryption.
- **WHEN:** When implementing RSA key exchange or decryption in TLS stacks and cryptographic libraries.
- **WHY:** Sub-microsecond branches during padding verification or synthetic premaster secret fallback expose a Bleichenbacher timing oracle over statistical network measurements.
- **PROOF:** Hubert Kario's 2023 Marvin Attack uncovered timing oracles in OpenSSL (CVE-2022-4304) and multiple TLS stacks, reviving Bleichenbacher decryption. ([source](https://www.redhat.com/en/blog/marvin-attack))

### `CRYPTO-383` — rust_crypto_side_channels (`SCAR-S2` · `CODE-PROVABLE:crypto_poc_script` · `STPA:WRONG-REGIME`)
- **DON'T:** NEVER perform RSA private-key decryption or unpadding using variable-length or non-constant-time big-integer abstractions.
- **WHEN:** When building pure-Rust asymmetric cryptography crates for TLS, SSH, or token decryption.
- **WHY:** Arbitrary-precision integer wrappers that normalize limb counts or short-circuit zero limbs leak operand magnitude and padding structure via execution timing.
- **PROOF:** RustCrypto RSA crate advisory GHSA-c38w-74pg-36hr confirmed vulnerability to Marvin timing attacks due to non-constant-time operations. ([source](https://github.com/RustCrypto/RSA/security/advisories/GHSA-c38w-74pg-36hr))

### `CRYPTO-385` — constant_time_scalar_mult (`SCAR-S2` · `CODE-PROVABLE:crypto_poc_script` · `STPA:WRONG-REGIME`)
- **DON'T:** NEVER execute elliptic curve scalar multiplication in iterations proportional to the nonce's actual leading-zero bit length.
- **WHEN:** When implementing ECDSA signing with double-and-add or variable-bound scalar multiplication loops.
- **WHY:** Skipping leading zero bits leaks the number of leading zeros in each ephemeral nonce, enabling lattice Hidden Number Problem recovery of the long-term private key.
- **PROOF:** Minerva (2020) by Masaryk University recovered ECDSA private keys from hundreds to a few thousand signatures across smart cards and libraries. ([source](https://minerva.crocs.fi.muni.cz/))

### `CRYPTO-397` — white_box_cryptography (`SCAR-S2` · `CODE-PROVABLE:crypto_poc_script` · `STPA:WRONG-REGIME`)
- **DON'T:** NEVER rely on per-table random input/output bijections (Chow-style LUT networks) to protect white-box symmetric cipher keys.
- **WHEN:** Implementing software-only DRM or HCE payment cryptography via obfuscated AES/DES look-up table networks.
- **WHY:** While a single bijectively encoded table g o T o f^-1 hides its contents in isolation, composing adjacent tables cancels intermediate encodings (R' o T' = h o (R o T) o f^-1). Algebraic cryptanalysis (BGE) exploits linear/affine invariance across AES MixColumns and SubBytes to peel away encodings and extract the embedded round keys in seconds.
- **PROOF:** Matthieu Rivain (CARDIS 2017) summarized the structural collapse of Chow et al. (SAC 2002) white-box AES and its perturbed/dual variants: BGE (SAC 2004) and Lepoint-Rivain collision/BGE attacks (SAC 2013) recover the full AES-128 key in ~2^22 operations. ([source](https://www.matthieurivain.com/files/slides-cardis17.pdf))

### `CRYPTO-398` — white_box_cryptography (`SCAR-S2` · `CODE-PROVABLE:crypto_poc_script` · `STPA:WRONG-REGIME`)
- **DON'T:** NEVER ship unmasked white-box crypto or assume Chow external non-linear encodings stop automated side-channel/fault extraction.
- **WHEN:** Defending white-box cryptographic binaries running on untrusted hosts against Dynamic Binary Instrumentation or fault injection.
- **WHY:** Differential Computation Analysis (DCA) treats memory/register bit traces from Intel PIN/Valgrind like hardware power traces, correlating S-box outputs to recover keys without understanding the obfuscation. Moreover, even when external encodings block DCA, injecting software faults in round 9 induces differential relations solvable via BGE into the underlying round key.
- **PROOF:** Teuwen and Hubain (Quarkslab, 2016; CHES 2016 DCA) extracted keys automatically via DBI memory traces without reverse engineering, and Amadori (WhibOx 2019) proved round-9 DFA combined with BGE affine reconstruction recovers AES keys even under Chow external non-linear byte encodings. ([source](https://blog.quarkslab.com/differential-fault-analysis-on-white-box-aes-implementations.html))

### `CRYPTO-508` — side_channels (`SCAR-S2` · `CODE-PROVABLE:crypto_poc_script` · `STPA:WRONG-REGIME`)
- **DON'T:** NEVER expose even a single bit of decrypted RSA plaintext parity across adaptive or repeated decryption queries
- **WHEN:** Returning validation errors, odd/even checks, or single-bit branching side channels on raw or unverified RSA-decrypted integers
- **WHY:** Because RSA is multiplicatively homomorphic modulo an odd modulus N, multiplying ciphertext c by 2^e doubles the plaintext; whether 2m wraps past odd N flips its parity bit, turning a 1-bit LSB leak into a full binary search over [0, N).
- **PROOF:** attacks/rsa/lsb_oracle.py recovers the full plaintext m in ceil(log2(N)) iterations by querying the LSB oracle on (c * pow(2, e, N)) % N and bisecting [left, right] based on wrap-around parity. ([source](https://github.com/jvdsn/crypto-attacks/blob/master/attacks/rsa/lsb_oracle.py))

### `CRYPTO-054` — opaque_downstream_detector_surrogate_bypass (`SCAR-S2` · `CODE-PROVABLE:ml_eval_repro` · `STPA:WRONG-REGIME`)
- **DON'T:** NEVER rely on black-box non-differentiability of downstream detectors to shield upstream deep-learning predictors from gradient-based adversarial trajectory or output steering.
- **WHEN:** When an upstream neural forecasting or prediction model feeds an opaque, non-differentiable downstream detector in a safety-critical pipeline, even under severe target-event class imbalance.
- **WHY:** An adversary can approximate the non-differentiable detector with a differentiable surrogate trained via skewness-aware loss and kernel dilation to overcome extreme event rarity, then backpropagate distance-constrained perturbations through the upstream model to stealthily steer downstream decisions.
- **PROOF:** "Adversarial Attacks on Downstream Weather Forecasting Models: Application to Tropical Cyclone Trajectory Prediction" (Cyc-Attack) bypasses opaque, non-differentiable cyclone detectors using a differentiable surrogate with skewness-aware kernel-dilated loss and distance-weighted regularization. ([source](http://arxiv.org/abs/2510.10140v3))

### `CRYPTO-061` — ml_lossy_compression_backdoor (`SCAR-S2` · `CODE-PROVABLE:ml_eval_repro` · `STPA:OMITTED`)
- **DON'T:** NEVER assume clean-label image datasets or absence of custom trigger-generator algorithms precludes stealthy backdoor poisoning.
- **WHEN:** Ingesting image training data from untrusted contributors even at ~10% poisoning rates and under clean-label constraints.
- **WHY:** Standard lossy image compression tools inject natural compression artifacts without leaving noticeable traces, functioning as stealthy backdoor triggers that achieve ~100% attack success rate even with ~10% clean-label poisoning.
- **PROOF:** Everyone Can Attack: Repurpose Lossy Compression as a Natural Backdoor Attack (~100% ASR at ~10% poisoning rate in clean-label setting across MNIST, CIFAR-10, GTSRB, and CelebA) ([source](http://arxiv.org/abs/2308.16684v2))

### `CRYPTO-062` — compression_backdoor_transfer (`SCAR-S2` · `CODE-PROVABLE:ml_eval_repro` · `STPA:WRONG-REGIME`)
- **DON'T:** NEVER rely on switching to another related lossy image compression algorithm to neutralize compression-induced backdoor triggers.
- **WHEN:** Re-encoding or preprocessing untrusted image datasets using an alternative lossy compression codec to mitigate backdoor threats.
- **WHY:** A natural backdoor trigger generated using one lossy image compression algorithm is transferable across other related compression algorithms, allowing the poisoned trigger pattern to remain effective.
- **PROOF:** Everyone Can Attack: Repurpose Lossy Compression as a Natural Backdoor Attack (cross-algorithm trigger transferability across related compression tools) ([source](http://arxiv.org/abs/2308.16684v2))

### `CRYPTO-102` — openssl_x509_stdin_cli (`SCAR-S2` · `INFORMAL-ONLY` · `STPA:OMITTED`)
- **DON'T:** DO NOT pipe certificates into openssl x509 stdin without -in in automated pipelines that treat stderr warnings as failures.
- **WHEN:** When inspecting piped PEM certificates (e.g., from HashiCorp Vault) with openssl x509 -noout -dates without passing -in or -new.
- **WHY:** OpenSSL prints an unsuppressible 'Warning: Reading certificate from stdin since no -in or -new option is given' to stderr when -in is omitted (while lacking standard '-in -' support), forcing callers to either discard all stderr via /dev/null or fail strict stderr checks.
- **PROOF:** openssl/openssl#22893 (Gratuitous warnings for x509 when reading from stdin; apps/x509.c) ([source](https://github.com/openssl/openssl/issues/22893))

### `CRYPTO-103` — openssl_3_0_17_x509_store_concurrency (`SCAR-S2` · `INFORMAL-ONLY` · `STPA:WRONG-REGIME`)
- **DON'T:** DO NOT deploy OpenSSL 3.0.17 on servers handling concurrent TLS connections without reverting or patching the x509 storage regression.
- **WHEN:** When a TLS server running OpenSSL 3.0.17 accepts and processes multiple concurrent TLS connections.
- **WHY:** A regression introduced in OpenSSL 3.0.17 corrupts or mishandles concurrent access to x509 storage on the server side, causing segmentation faults under parallel TLS handshakes as observed in Debian and MariaDB.
- **PROOF:** openssl/openssl#28171 (concurrent TLS connection segfault in x509 storage; Debian bug #1110254; MariaDB MDEV-37361) ([source](https://github.com/openssl/openssl/issues/28171))

### `CRYPTO-106` — pem_footer_newline_parsing (`SCAR-S2` · `INFORMAL-ONLY` · `STPA:OMITTED`)
- **DON'T:** DO NOT omit the single newline immediately before -----END CERTIFICATE----- or treat PEM 'short header' errors as always indicating a truncated BEGIN header.
- **WHEN:** When constructing or normalizing multi-line PEM strings passed to OpenSSL 1.1.1b (e.g., via Node.js TLS/crypto APIs).
- **WHY:** OpenSSL's get_header_and_data requires exactly one '\n' character between the final line of base64 data and '-----END CERTIFICATE-----'; violating this footer boundary causes parsing to fail with the misleading error 'PEM routines:get_header_and_data:short header'.
- **PROOF:** openssl/openssl#8815 (error:0908F070:PEM routines:get_header_and_data:short header) ([source](https://github.com/openssl/openssl/issues/8815))

### `CRYPTO-137` — strassen_matrix_multiplication (`SCAR-S2` · `CODE-PROVABLE:python_math_sim` · `STPA:OMITTED`)
- **DON'T:** NEVER invoke MatrixStrassen::Mult or its operator* on non-square or mismatched-dimension matrices without enforcing squareness and dimension-equality checks first.
- **WHEN:** Multiplying compatible non-square matrices (such as 4×2 by 2×4) or unequal-dimension matrices using OpenFHE MatrixStrassen<Element>::Mult.
- **WHY:** MatrixStrassen::Mult sizes its working buffers solely from the left operand's row count while linearized matrices store rows × cols elements, causing distributeFrom1ProcRecCAPS to read past the end of the input vector and corrupt output or abort on past-the-end iterator dereference.
- **PROOF:** openfheorg/openfhe-development#1437 (dev 4d5df6b2): multiplying a 4×2 matrix by a 2×4 matrix via MatrixStrassen::Mult silently returns a 4×4 matrix with all 16 entries wrong in Release and aborts under -D_GLIBCXX_DEBUG. ([source](https://github.com/openfheorg/openfhe-development/issues/1437))

### `CRYPTO-224` — constant_time_verification (`SCAR-S2` · `CODE-PROVABLE:exploit_poc_repro` · `STPA:OMITTED`)
- **DON'T:** DO NOT rely solely on C source-code inspection to certify constant-time execution of post-quantum arithmetic primitives without binary-level dynamic taint analysis.
- **WHEN:** When shipping compiled ML-KEM or lattice cryptographic libraries across diverse compiler toolchains and embedded architectures such as Arm Cortex-M4 or Cortex-A7.
- **WHY:** Optimizing compilers can lower seemingly constant-time source expressions into variable-time hardware division instructions or conditional branches, silently reintroducing secret-dependent timing leakage into production binaries.
- **PROOF:** KyberSlash researchers uncovered variable-time pathways across reference and downstream libraries (liboqs, PQClean) using a patched Valgrind detector across over 1,000 primitives in SUPERCOP (kyberslash.cr.yp.to, IACR TCHES 2025). ([source](https://kyberslash.cr.yp.to/))

### `CRYPTO-386` — constant_time_scalar_mult (`SCAR-S2` · `CODE-PROVABLE:crypto_poc_script` · `STPA:WRONG-REGIME`)
- **DON'T:** NEVER leave ECDSA scalar multiplication loop bounds dependent on nonce magnitude instead of fixed curve-order bit-width.
- **WHEN:** When auditing or hardening elliptic curve signing backends against timing side-channels.
- **WHY:** Even tiny per-bit execution time variations correlate with nonce MSB positions, feeding lattice reduction attacks without requiring cache-line precision.
- **PROOF:** Minerva analysis showed software libraries skipping leading zero bits in k*G leaked sufficient timing bias for full lattice key recovery. ([source](https://www.feistyduck.com/newsletter/issue_58_elliptic_curve_implementations_vulnerable_to_minerva_timing_attack))
