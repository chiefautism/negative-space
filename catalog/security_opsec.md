# Cybersecurity, Applied Crypto Breaks & OpSec — Negative-Space Constraints (`137` verified)

> OWASP hard walls, padding oracles, nonce reuse, side-channels, auth/SQLi/SSRF & supply-chain  
> **Compressed constraints:** `137` | **Back to:** [README.md](../README.md)

## Tier S — Hard Laws, Proofs, Filings, Recalls, Exploits & Precedents (125)

### `SEC-001` — access_control
- **DON'T:** Do not conflate authentication with authorization or assume an authenticated user is permitted to invoke every reachable resource or action.
- **WHEN (Context/Regime):** Serving protected application actions or user-owned resources to logged-in users across different roles (regular vs. admin) or tenants.
- **WHY IT BREAKS:** Authentication only proves identity; omitting explicit per-action and per-resource authorization checks lets authenticated attackers perform horizontal privilege escalation to read, create, modify, or delete another user's resources or execute admin-only functions.
- **PROOF:** OWASP Authorization Cheat Sheet defines authorization as distinct from authentication, notes Broken Access Control (A01) ranks first in OWASP Top 10:2025, and warns that authenticated users can exploit missing authorization checks for horizontal privilege escalation or unauthorized admin actions. ([source](https://github.com/OWASP/CheatSheetSeries/blob/master/cheatsheets/Authorization_Cheat_Sheet.md))

### `SEC-002` — aead_modes
- **DON'T:** DO NOT treat AES-GCM GHASH tags as equivalent in forgery resistance to HMAC-SHA-256 across long messages or truncated tags.
- **WHEN (Context/Regime):** Authenticating very large ciphertexts/AAD or requiring >128-bit authentication security margins with AES-GCM.
- **WHY IT BREAKS:** Algebraic polynomial evaluation over GF(2^128) allows an adversary to increase tag-guessing success linearly with message block count, unlike HMAC's hash-based margin.
- **PROOF:** GHASH tags max out at 128 bits and allow forgery probabilities exceeding 1/2^t proportionally to total ciphertext and AAD length (per NIST SP 800-38D). ([source](https://crypto.stackexchange.com/a/10808))

### `SEC-003` — aead_nonces
- **DON'T:** DO NOT rely on random 96-bit AES-GCM IVs for high-volume encryption or assume non-96-bit IVs provide larger collision margins.
- **WHEN (Context/Regime):** Generating IVs/nonces in stateless or high-throughput AES-GCM deployments without monotonic counters.
- **WHY IT BREAKS:** Birthday collisions on 96-bit random nonces occur far sooner than 128-bit random IVs, and hashing longer nonces through GHASH introduces internal collision risk equivalent to random nonces.
- **PROOF:** Random 96-bit IVs suffer earlier collision probabilities than 128-bit CBC IVs, and non-96-bit GCM IVs undergo GHASH compression, dropping safe message limits to random-nonce bounds. ([source](https://crypto.stackexchange.com/a/10808))

### `SEC-004` — aead_nonces
- **DON'T:** DO NOT reuse an IV/nonce even once under the same AES-GCM key.
- **WHEN (Context/Regime):** Operating AES-GCM across packet streams, file transfers, or keepalives sharing a single encryption key.
- **WHY IT BREAKS:** Reusing the keystream exposes plaintext differences directly (two-time pad) while exposing two authenticators with the same secret mask s, allowing polynomial root-finding to recover the authentication key.
- **PROOF:** A single nonce reuse leaks the XOR of plaintexts and lets an adversary narrow the GHASH authentication key r to at most l roots of m(r)-m'(r)+a'-a=0, forging messages with probability >= 1/l. ([source](https://crypto.stackexchange.com/a/68525))

### `SEC-005` — api_security_graphql
- **DON'T:** Do not deploy GraphQL APIs in production with default development configurations enabled, such as introspection, GraphiQL, or excessive error messages.
- **WHEN (Context/Regime):** Exposing a GraphQL API server in production environments.
- **WHY IT BREAKS:** Leaving introspection, GraphiQL, and verbose error reporting enabled leaks the full API schema, field structure, and internal error details, allowing attackers to map attack surfaces and craft targeted injection, IDOR, or DoS queries.
- **PROOF:** OWASP GraphQL Cheat Sheet explicitly directs developers to 'Disable insecure default configurations (e.g. excessive errors, introspection, GraphiQL, etc.)' and lists abuse of insecure default configurations under Common Attacks. ([source](https://github.com/OWASP/CheatSheetSeries/blob/master/cheatsheets/GraphQL_Cheat_Sheet.md))

### `SEC-006` — api_security_graphql
- **DON'T:** Do not expose GraphQL endpoints without query cost/expense limits and protections against query batching attacks.
- **WHEN (Context/Regime):** Serving arbitrary client-constructed queries on a public or authenticated GraphQL endpoint.
- **WHY IT BREAKS:** GraphQL's flexible query syntax lets attackers submit deeply nested or computationally expensive queries to trigger Denial of Service (DoS) and bundle multiple operations into batched requests to execute brute-force attacks.
- **PROOF:** OWASP GraphQL Cheat Sheet warns that 'Expensive queries will lead to Denial of Service (DoS), so add checks to limit or prevent queries that are too expensive' and identifies 'Batching Attacks, a GraphQL-specific method of brute force attack' under Common Attacks. ([source](https://github.com/OWASP/CheatSheetSeries/blob/master/cheatsheets/GraphQL_Cheat_Sheet.md))

### `SEC-007` — api_security_graphql
- **DON'T:** Do not omit object-level and object-property-level authorization checks across GraphQL resolvers.
- **WHEN (Context/Regime):** Resolving GraphQL objects and their individual fields/properties in response to client queries.
- **WHY IT BREAKS:** Without granular authorization on both object IDs and exposed object properties, attackers can exploit IDOR (broken object-level authorization) or query restricted attributes (broken object-property-level authorization) for improper or excessive data access.
- **PROOF:** OWASP GraphQL Cheat Sheet highlights 'Abuse of broken authorization: either improper or excessive access, including IDOR' (citing OWASP API Security BOLA and BOPLA) and requires enforcing proper access control checks. ([source](https://github.com/OWASP/CheatSheetSeries/blob/master/cheatsheets/GraphQL_Cheat_Sheet.md))

### `SEC-008` — applied_crypto_padding
- **DON'T:** DO NOT expose distinguishable padding-validation feedback (explicit errors or side-channel differences) when decrypting unauthenticated ciphertext.
- **WHEN (Context/Regime):** Symmetric CBC-mode decryption or RSA PKCS #1 v1.5 decryption endpoints that process attacker-submitted ciphertexts.
- **WHY IT BREAKS:** An oracle confirming whether modified ciphertexts have valid padding leaks plaintext structure iteratively, letting an attacker decrypt arbitrary ciphertexts without the key.
- **PROOF:** Bleichenbacher's RSA attack and Vaudenay's CBC padding oracle attack both recover plaintext by querying padding validation responses. ([source](https://en.wikipedia.org/wiki/Padding_oracle_attack))

### `SEC-009` — applied_cryptography
- **DON'T:** NEVER roll home-brew password hashing pipelines by chaining fast hashes (MD5/SHA-1) or slicing and shuffling hash substrings.
- **WHEN (Context/Regime):** When implementing application-layer password storage instead of an established slow KDF such as bcrypt.
- **WHY IT BREAKS:** Code obfuscation adds zero cryptographic hardness: splitting an MD5 digest into 8-character chunks and reordering them before hashing with SHA-1 adds no work factor or entropy, reducing to fast sha1(md5(pass) + salt) that offers no resistance against brute-force attacks.
- **PROOF:** "Is my developer's home-brew password security right or wrong, and why?" dissects code slicing substr($pass, 0, 8) and reordering chunks into sha1(...), demonstrating it brings zero extra security beyond sha1(md5(pass) + salt). ([source](https://security.stackexchange.com/a/25588))

### `SEC-010` — applied_cryptography
- **DON'T:** NEVER generate cryptographic salts from calendar timestamps (such as date('mdYHis')) or non-cryptographic PRNGs (such as a single 31-bit PHP mt_rand() call).
- **WHEN (Context/Regime):** When deriving salts or random tokens for password hashing.
- **WHY IT BREAKS:** Timestamps are predictable and known to attackers—and if not persisted, change across seconds/days and break password verification—while mt_rand() is not a cryptographically secure PRNG and a single 31-bit output provides minimal entropy.
- **PROOF:** "Is my developer's home-brew password security right or wrong, and why?" flags $time = date('mdYHis') as attacker-known and daily-changing, and flags $rand = mt_rand() as an insecure PRNG yielding only a single 31-bit number. ([source](https://security.stackexchange.com/a/25588))

### `SEC-011` — assembler_miscompilation_backdoors
- **DON'T:** Do not assume clean, valid assembly source code using high-level-like constructs or records in mature assemblers such as Microsoft Macro Assembler (ml) compiles into backdoor-free machine code without binary auditing.
- **WHEN (Context/Regime):** Developing or auditing time-critical assembly software written with high-level-like constructs and records in mature toolchains like Microsoft Macro Assembler (ml).
- **WHY IT BREAKS:** Developers attribute runtime anomalies to source code rather than mature compilers, allowing assembler bugs in high-level construct handling to silently emit unexpected or maliciously exploitable instructions from benign-looking source.
- **PROOF:** In "How a simple bug in ML compiler could be exploited for backdoors?", an analysis of Microsoft Macro Assembler (ml, developed since 1981) demonstrated a bug in managing high-level-like constructs that silently miscompiles officially non-bogus source code, allowing stealth backdoors to be hidden even in open-source assembly software. ([source](http://arxiv.org/abs/1811.10851v1))

### `SEC-012` — authenticated_encryption
- **DON'T:** DO NOT reuse the same secret key k for both CBC encryption and CBC-MAC authentication.
- **WHEN (Context/Regime):** Constructing Encrypt-then-MAC or combined confidentiality/integrity schemes using block-cipher modes with a single shared secret.
- **WHY IT BREAKS:** Shared algebraic structure lets an attacker collect valid input-output block transformations from encryption ciphertexts and use them to forge MAC tags under the same key.
- **PROOF:** CBC-MAC is structurally identical to CBC encryption's final block, so encrypting data under the same key gives attackers (p, c) block pairs under k that break CBC-MAC security. ([source](https://crypto.stackexchange.com/a/8086))

### `SEC-013` — authentication
- **DON'T:** Do not generate predictable or sequential User IDs.
- **WHEN (Context/Regime):** When User IDs are exposed in APIs, URLs, or client responses or can be inferred from external sources.
- **WHY IT BREAKS:** Predictable or sequential identifiers enable enumeration and unauthorized cross-account inference.
- **PROOF:** OWASP Authentication Cheat Sheet (User IDs section) warns that sequential or predictable IDs create security risks when exposed or inferred externally. ([source](https://github.com/OWASP/CheatSheetSeries/blob/master/cheatsheets/Authentication_Cheat_Sheet.md))

### `SEC-014` — authentication
- **DON'T:** Do not permit unverified email addresses to serve as login usernames.
- **WHEN (Context/Regime):** During user registration when allowing email-based authentication.
- **WHY IT BREAKS:** Accepting unverified emails binds an account identity to an unconfirmed address, enabling account takeover or impersonation.
- **PROOF:** OWASP Authentication Cheat Sheet (Usernames section) allows email addresses as usernames only when verified during sign-up. ([source](https://github.com/OWASP/CheatSheetSeries/blob/master/cheatsheets/Authentication_Cheat_Sheet.md))

### `SEC-015` — authentication
- **DON'T:** Do not allow interactive application login with internal or sensitive service accounts.
- **WHEN (Context/Regime):** In authentication flows for applications backed by internal middleware or backend service accounts.
- **WHY IT BREAKS:** Exposing internal privileged accounts to external login surfaces extends compromise directly to backend infrastructure.
- **PROOF:** OWASP Authentication Cheat Sheet explicitly states: "Do NOT allow login with sensitive accounts (i.e. accounts that can be used internally within the solution such as to a backend / middle[ware])". ([source](https://github.com/OWASP/CheatSheetSeries/blob/master/cheatsheets/Authentication_Cheat_Sheet.md))

### `SEC-016` — authentication_protocols
- **DON'T:** DO NOT authenticate sessions with static password proofs (even hashed or salted) without per-session freshness such as nonces or cryptographic challenges.
- **WHEN (Context/Regime):** Network authentication exchanges observable by passive eavesdroppers or intermediary relays.
- **WHY IT BREAKS:** Without session-bound freshness, an adversary who captures the transmitted proof can re-send it verbatim in a later session to impersonate the user.
- **PROOF:** Replay attacks defeat static hashed or salted password exchanges by re-transmitting captured proofs from prior runs. ([source](https://en.wikipedia.org/wiki/Replay_attack))

### `SEC-017` — backdoor_evaluation_methodology
- **DON'T:** Do not evaluate federated learning backdoor robustness solely by tracking main-task accuracy or testing only simple, low-complexity targeted tasks.
- **WHEN (Context/Regime):** Auditing or benchmarking backdoor defenses in non-IID federated learning systems.
- **WHY IT BREAKS:** Backdoor attacks intentionally preserve main-task accuracy while attacking targeted tasks, and their success depends heavily on adversary fraction and targeted-task complexity—so main-task monitoring or simple target benchmarks yield false confidence.
- **PROOF:** arXiv:1911.07963v2 ('Can You Really Backdoor Federated Learning?') showed on EMNIST that backdoors maintain high main-task performance while selectively degrading targeted tasks, with attack effectiveness governed by adversary fraction and targeted-task complexity. ([source](http://arxiv.org/abs/1911.07963v2))

### `SEC-018` — bgp_routing_security
- **DON'T:** Do not assume deploying S-BGP eliminates traffic attraction or traffic interception attacks between Autonomous Systems.
- **WHEN (Context/Regime):** Securing inter-domain routing against malicious traffic attraction or interception between Autonomous Systems (ASes) by migrating from BGP to S-BGP.
- **WHY IT BREAKS:** S-BGP raises the computational complexity of finding an optimal attack strategy to NP-hard rather than making traffic attraction impossible, so malicious ASes can still construct viable hijacking and interception paths.
- **PROOF:** "Computational Complexity of Traffic Hijacking under BGP and S-BGP" (arXiv:1205.4564v1) proves that while computing a hijacking or interception strategy increases from polynomial time in standard BGP to NP-hard in S-BGP, S-BGP still cannot fully blunt traffic attraction attacks and specifies regimes where S-BGP hijacking remains equivalent to interception. ([source](http://arxiv.org/abs/1205.4564v1))

### `SEC-019` — bgp_rov_evasion
- **DON'T:** Do not rely on victim-side routing-table visibility or partial Route Origin Validation (ROV) deployment alone to detect or prevent BGP prefix hijacks.
- **WHEN (Context/Regime):** Monitoring and protecting IP prefixes under partial Internet-wide ROV deployment where defensive visibility depends on malicious announcements reaching the victim AS.
- **WHY IT BREAKS:** Partial ROV filtering can block malicious routes along paths toward the victim AS—preventing victim-side routing tables from observing or alerting on the hijack—while leaving unfiltered propagation paths intact to divert traffic from other networks.
- **PROOF:** "Understanding the Stealthy BGP Hijacking Risk in the ROV Era" (arXiv:2606.23071v1) models 8.3 billion routes with SHAMAN under real-world ROV deployment (validated at up to 95.9% incident-level accuracy), demonstrating stealthy hijacks succeed with 14.1% overall probability and up to 99.5% targeted success without ever reaching the victim. ([source](http://arxiv.org/abs/2606.23071v1))

### `SEC-020` — cache_side_channel_verification
- **DON'T:** Do NOT certify cryptographic binaries as cache-side-channel free using static analysis tools built on abstract cache models.
- **WHEN (Context/Regime):** Performing static binary auditing of cryptographic libraries (e.g., OpenSSL) for cache-based information leaks.
- **WHY IT BREAKS:** Abstract cache models simplify away fine-grained microarchitectural parameters—specifically concrete cache configurations and replacement policies—causing static tools to produce false negatives on real leakage paths that manifest on concrete hardware geometries.
- **PROOF:** In 'CMACS: Concrete Microarchitecture-Aware Cache Side-Channel Analysis Framework' (arXiv:2612.38109v1), evaluating seven OpenSSL cryptographic implementations across 12 microarchitectural configurations showed that concrete microarchitecture-aware binary analysis uncovers nuanced leakage patterns missed by prior abstract static methods. ([source](http://arxiv.org/abs/2612.38109v1))

### `SEC-021` — compiler_side_channels
- **DON'T:** DO NOT assume source-level constant-time cryptographic code remains constant-time after compiler optimization without inspecting the compiled output.
- **WHEN (Context/Regime):** Compiling cryptographic implementations under optimizing compilers across target CPU architectures.
- **WHY IT BREAKS:** Compiler optimizations can silently rewrite branchless or uniform logic into data-dependent branches or shortcuts, reintroducing timing side-channels.
- **PROOF:** Timing-attack literature documents that compiler optimizations unintentionally introduce data-dependent timing variations into cryptographic implementations. ([source](https://en.wikipedia.org/wiki/Timing_attack))

### `SEC-022` — critical_infrastructure_hardening
- **DON'T:** Do not use Deterministic Load-Based (DLB) station hardening in place of a minimax defense when protecting a power grid against an adaptive adversary.
- **WHEN (Context/Regime):** When allocating limited cyber or physical hardening budgets across substations and generation sources against an attacker capable of computing a best-response targeting strategy.
- **WHY IT BREAKS:** Real-world power grids contain low-load yet high-payoff nodes that DLB leaves unhardened because it prioritizes high-load stations; an adaptive attacker playing a best response to DLB exploits those unprotected low-load/high-payoff nodes to disconnect far more consumers.
- **PROOF:** arXiv:1401.1086v1 ('Power Grid Defense Against Malicious Cascading Failure') evaluated the cascading-failure game on a real-world power grid network and proved empirically that while DLB matches minimax payoff against a minimax attack, DLB performs significantly worse than minimax defense against the attacker's best response to DLB due to low-load yet high-payoff nodes. ([source](http://arxiv.org/abs/1401.1086v1))

### `SEC-023` — cross_app_dns_poisoning
- **DON'T:** Do not assume randomized UDP source ports in DNS stub resolvers (even behind port-preserving NAT-integrated routers) prevent off-path DNS cache poisoning when an unprivileged malicious app can run on the same host.
- **WHEN (Context/Regime):** Client devices running stub resolvers (Windows, Android, Linux systemd-resolved) alongside untrusted unprivileged local applications reachable by a remote off-path adversary.
- **WHY IT BREAKS:** Standard socket API calls (such as bind()) and OS inspection mechanisms (cBPF, procfs) allow a local unprivileged app to leak the ephemeral UDP source port used by the stub resolver, stripping the port-randomization defense against off-path DNS spoofing.
- **PROOF:** In "Cross User/App Network Attacks - Hijacking TCP Connections and DNS Cache Poisoning via a Malicious User/App (Extended Version)", local-remote collaboration inferred active DNS stub-resolver UDP source ports to execute DNS cache poisoning against Windows, Android, and Linux systemd-resolved. ([source](http://arxiv.org/abs/2609.09345v2))

### `SEC-024` — cross_app_tcp_hijacking
- **DON'T:** Do not assume randomized TCP initial sequence numbers (ISNs) render off-path TCP hijacking impractical when an unprivileged local application shares the host with other users or apps.
- **WHEN (Context/Regime):** Multi-user or multi-app client OS environments (including behind port-preserving NAT-integrated routers) where an untrusted unprivileged app can execute locally alongside a remote off-path adversary.
- **WHY IT BREAKS:** A local unprivileged app can query standard socket APIs, IP options, OS cBPF/procfs interfaces, and OS ISN-generation artifacts to infer active TCP ISNs and relay them to a remote off-path attacker.
- **PROOF:** In "Cross User/App Network Attacks - Hijacking TCP Connections and DNS Cache Poisoning via a Malicious User/App (Extended Version)", local-remote collaboration abused bind(), IP options, cBPF, procfs, and OS ISN-generation properties to hijack TCP connections across Linux, Android, Windows, macOS, and iOS, prompting vendor patches from Microsoft, Apple, Linux, and Google. ([source](http://arxiv.org/abs/2609.09345v2))

### `SEC-025` — cryptanalysis_triage
- **DON'T:** DO NOT declare RSA broken based on unverified theoretical factoring claims that lack empirical challenge factorizations.
- **WHEN (Context/Regime):** Evaluating novel cryptanalytic preprints claiming polynomial or low-operation breaks of RSA via lattice reduction (SVP/CVP).
- **WHY IT BREAKS:** Theoretical bounds often miscount the fraction of short vectors producing usable factoring relations, hiding exponential dimension growth that makes the attack slower than state-of-the-art NFS.
- **PROOF:** Schnorr's 2021 SVP factoring claim lacked 800-bit challenge solutions, and Ducas's implementation showed not all short vectors yield factoring relations, requiring infeasible lattice dimensions. ([source](https://crypto.stackexchange.com/a/88590))

### `SEC-026` — cryptographic_prng_entropy
- **DON'T:** NEVER patch cryptographic random number generators (such as OpenSSL's PRNG) solely to silence memory-analysis warnings (such as Valgrind) without verifying entropy and cryptographic behavior.
- **WHEN (Context/Regime):** When packaging or maintaining cryptographic libraries and resolving Valgrind or similar dynamic/static-analysis warnings in PRNG code paths.
- **WHY IT BREAKS:** Removing or altering flagged PRNG code to appease the analyzer breaks randomness generation, making outputs predictable and compromising every cryptographic key produced by that version.
- **PROOF:** Debian OpenSSL bug (September 2006 – April 2008): a Debian maintainer patched OpenSSL to fix a Valgrind warning, breaking the random number generator so that every key generated with the broken release was compromised. ([source](https://en.wikipedia.org/wiki/List_of_software_bugs))

### `SEC-027` — cryptographic_storage
- **DON'T:** Do not store user passwords using reversible encryption.
- **WHEN (Context/Regime):** When persisting user authentication secrets at rest.
- **WHY IT BREAKS:** Reversible encryption allows plaintext password recovery if decryption keys or storage are compromised.
- **PROOF:** OWASP Cryptographic Storage Cheat Sheet states passwords must not use reversible encryption and must use secure password hashing algorithms instead. ([source](https://github.com/OWASP/CheatSheetSeries/blob/master/cheatsheets/Cryptographic_Storage_Cheat_Sheet.md))

### `SEC-028` — cryptographic_storage
- **DON'T:** Do not rely on hardware-level encryption to protect data against remote server compromise.
- **WHEN (Context/Regime):** When the threat model includes remote compromise of an active server host.
- **WHY IT BREAKS:** Hardware storage layers transparently decrypt data for the running OS, leaving data readable to remote attackers.
- **PROOF:** OWASP Cryptographic Storage Cheat Sheet notes hardware-level encryption protects against physical theft but provides no protection against remote server compromise. ([source](https://github.com/OWASP/CheatSheetSeries/blob/master/cheatsheets/Cryptographic_Storage_Cheat_Sheet.md))

### `SEC-029` — cryptographic_storage
- **DON'T:** Do not store sensitive data such as credit card details unless strictly required.
- **WHEN (Context/Regime):** When handling high-value regulated records like payment card details.
- **WHY IT BREAKS:** Retaining unnecessary sensitive data expands breach blast radius and compliance exposure.
- **PROOF:** OWASP Cryptographic Storage Cheat Sheet instructs minimizing storage of sensitive information, especially credit card data under PCI DSS. ([source](https://github.com/OWASP/CheatSheetSeries/blob/master/cheatsheets/Cryptographic_Storage_Cheat_Sheet.md))

### `SEC-030` — cryptographic_storage
- **DON'T:** Do not use symmetric encryption keys shorter than 128 bits or non-AES/insecure cipher modes.
- **WHEN (Context/Regime):** When implementing symmetric encryption for data at rest.
- **WHY IT BREAKS:** Short keys or weak cipher modes weaken confidentiality guarantees against cryptanalysis.
- **PROOF:** OWASP Cryptographic Storage Cheat Sheet specifies AES with at least a 128-bit key (ideally 256-bit) and a secure cipher mode. ([source](https://github.com/OWASP/CheatSheetSeries/blob/master/cheatsheets/Cryptographic_Storage_Cheat_Sheet.md))

### `SEC-031` — csprng_standards
- **DON'T:** DO NOT deploy pseudorandom number generators with opaque or suspect algebraic parameters (such as Dual_EC_DRBG) merely because they carry standards-body endorsement.
- **WHEN (Context/Regime):** Selecting cryptographic random bit generators for key generation or protocol security.
- **WHY IT BREAKS:** An algebraic relationship hidden in elliptic-curve constants can embed a kleptographic backdoor that lets the constant creator predict future PRNG outputs.
- **PROOF:** Dual_EC_DRBG was standardized in NIST SP 800-90A for seven years before withdrawal due to structural weaknesses enabling a potential NSA backdoor. ([source](https://en.wikipedia.org/wiki/Dual_EC_DRBG))

### `SEC-032` — database_authentication
- **DON'T:** NEVER configure trust authentication over TCP/IP methods (host or hostssl)—especially host all all 0.0.0.0/0 trust—in pg_hba.conf in any production PostgreSQL environment.
- **WHEN (Context/Regime):** When configuring remote or network-accessible PostgreSQL client authentication in pg_hba.conf outside isolated localhost development or trusted CI/CD test networks.
- **WHY IT BREAKS:** With trust authentication, PostgreSQL accepts any client's asserted username without credential verification, enabling any user on an allowed IP range (or anyone on the Internet with 0.0.0.0/0) to claim the postgres superuser role and gain full cluster access; scram-sha-256 (PostgreSQL 10+) should be used instead.
- **PROOF:** PostgreSQL wiki "Don't Do This" warns that 'host all all 0.0.0.0/0 trust' in pg_hba.conf allows anyone on the Internet to authenticate as the postgres superuser without a password. ([source](https://wiki.postgresql.org/wiki/Don%27t_Do_This))

### `SEC-033` — database_authentication
- **DON'T:** DO NOT enable trust authentication on local UNIX domain socket connections in pg_hba.conf on production PostgreSQL hosts.
- **WHEN (Context/Regime):** When configuring local authentication rules in pg_hba.conf on any production server where untrusted OS users, services, or compromised processes share access to the PostgreSQL instance.
- **WHY IT BREAKS:** Because trust authentication performs zero identity verification and trusts the client's claimed role name, any user or process with local instance access can connect via the UNIX socket and impersonate any PostgreSQL role, including the postgres superuser; peer authentication on UNIX systems should be used instead where appropriate.
- **PROOF:** PostgreSQL wiki "Don't Do This" warns against allowing trust authentication on local UNIX socket connections in production because anyone with access to the instance running PostgreSQL can log in as any user. ([source](https://wiki.postgresql.org/wiki/Don%27t_Do_This))

### `SEC-034` — deserialization
- **DON'T:** Do not pass external or untrusted input to PHP unserialize().
- **WHEN (Context/Regime):** When reconstructing structured data from user-controlled or external inputs in PHP.
- **WHY IT BREAKS:** Native PHP object deserialization triggers magic methods and object instantiation chains, enabling DoS, access control bypass, or RCE.
- **PROOF:** OWASP Deserialization Cheat Sheet advises checking unserialize() against external parameters and using JSON (json_decode/json_encode) instead. ([source](https://github.com/OWASP/CheatSheetSeries/blob/master/cheatsheets/Deserialization_Cheat_Sheet.md))

### `SEC-035` — deserialization
- **DON'T:** Do not deserialize untrusted data with Python pickle or PyYAML unsafe loaders.
- **WHEN (Context/Regime):** When parsing serialized payloads or YAML documents from untrusted sources in Python.
- **WHY IT BREAKS:** Python pickle and unsafe YAML loaders instantiate arbitrary objects and execute arbitrary code during deserialization.
- **PROOF:** OWASP Deserialization Cheat Sheet states "never unpickle untrusted data" via pickle.load()/pickle.loads() and flags yaml.unsafe_load() and unsafe yaml.load() loaders. ([source](https://github.com/OWASP/CheatSheetSeries/blob/master/cheatsheets/Deserialization_Cheat_Sheet.md))

### `SEC-036` — encrypted_databases_inference_leakage
- **DON'T:** Do NOT use deterministic or order-preserving property-preserving encryption (PPE) in outsourced encrypted SQL databases to protect query or data confidentiality.
- **WHEN (Context/Regime):** Outsourced relational SQL databases (such as CryptDB-style deployments) executing queries on an untrusted server over property-preserving ciphertexts.
- **WHY IT BREAKS:** Deterministic and order-preserving ciphertexts preserve equality, ordering, and value-frequency distributions in plaintext-observable metadata, allowing an untrusted database server to reconstruct underlying query predicates and data values via frequency, order, and equality-pattern inference attacks.
- **PROOF:** "FHE-SQL: Fully Homomorphic Encrypted SQL Database" contrasts FHE-SQL against property-preserving encryption systems such as CryptDB, showing that deterministic and order-preserving schemes remain vulnerable to frequency, order, and equality-pattern inference attacks unless computations run entirely under FHE (e.g., oblivious selection via homomorphic boolean masks). ([source](http://arxiv.org/abs/2510.15413v1))

### `SEC-037` — enterprise_authentication
- **DON'T:** DO NOT use authentication protocols (such as NTLM or LM) where static password hashes serve directly as valid session authentication tokens.
- **WHEN (Context/Regime):** Enterprise networks and services accepting NTLM/LM challenge-response authentication across multiple hosts.
- **WHY IT BREAKS:** Because the underlying password hash stays static until password rotation, stealing the hash from memory or storage grants full remote authentication without cracking the plaintext.
- **PROOF:** Pass-the-hash attacks authenticate directly to remote Windows or Unix services using captured LM/NT hashes instead of plaintext passwords. ([source](https://en.wikipedia.org/wiki/Pass_the_hash))

### `SEC-038` — federated_poisoning_detection
- **DON'T:** Do not omit anonymization and formal client-drift detection in federated learning workflows on sensitive tabular data under the assumption that data decentralization alone guarantees privacy and integrity.
- **WHEN (Context/Regime):** Training federated learning models on decentralized sensitive tabular data (e.g., medical records) subject to privacy legislation and potential poisoning attacks.
- **WHY IT BREAKS:** Preventing raw data centralization does not stop poisoning or re-identification; without anonymization, differential privacy, and formal client-drift detection, poisoned updates corrupt model integrity and sensitive records remain vulnerable to privacy leakage.
- **PROOF:** arXiv:2605.02372v1 ('Privacy Preserving Machine Learning Workflow: from Anonymization to Personalized Differential Privacy Budgets in Federated Learning') introduces a formal definition and detection method for client drift alongside anonymization and differential privacy to mitigate poisoning and privacy risks on medical records. ([source](http://arxiv.org/abs/2605.02372v1))

### `SEC-039` — fhe_cryptanalysis
- **DON'T:** Do NOT deploy the [DGHV10] Fully Homomorphic Encryption over the integers scheme under unhardened parameter settings without defending against lattice reduction.
- **WHEN (Context/Regime):** Integer-based Fully Homomorphic Encryption ([DGHV10]) instantiated with vulnerable parameter choices.
- **WHY IT BREAKS:** Lattice reduction algorithms heuristically exploit the algebraic structure of integer FHE ciphertexts under weak parameter regimes to recover secret information and compromise scheme security.
- **PROOF:** "Attack on Fully Homomorphic Encryption over the Integers" demonstrates a heuristic attack using lattice reduction algorithms proving that [DGHV10] FHE is insecure for specific parameter settings, and provides an improved scheme to resist the attack. ([source](http://arxiv.org/abs/1202.3321v1))

### `SEC-040` — file_upload_security
- **DON'T:** Do not trust the HTTP Content-Type header to validate the true type of an uploaded file.
- **WHEN (Context/Regime):** Accepting user-submitted files (images, CVs, videos, documents) on an upload endpoint.
- **WHY IT BREAKS:** The Content-Type header is controlled by the HTTP client and can be trivially forged by an attacker to disguise executable scripts or parser-exploit payloads as benign MIME types.
- **PROOF:** OWASP File Upload Cheat Sheet explicitly warns: 'Validate the file type, don't trust the Content-Type header as it can be spoofed'. ([source](https://github.com/OWASP/CheatSheetSeries/blob/master/cheatsheets/File_Upload_Cheat_Sheet.md))

### `SEC-041` — file_upload_security
- **DON'T:** Do not validate uploaded file extensions before applying input validation, and do not permit file extensions outside an explicit allowlist of safe business-critical types.
- **WHEN (Context/Regime):** Checking filenames and file extensions on a file upload endpoint.
- **WHY IT BREAKS:** Evaluating extensions before input validation exposes extension checks to malformed filename bypasses, while failing to enforce a strict business-critical allowlist allows dangerous active or server-interpreted file types to be uploaded.
- **PROOF:** OWASP File Upload Cheat Sheet requires listing allowed extensions strictly for safe business-critical functionality and states: 'Ensure that input validation is applied before validating the extensions.' ([source](https://github.com/OWASP/CheatSheetSeries/blob/master/cheatsheets/File_Upload_Cheat_Sheet.md))

### `SEC-042` — file_upload_security
- **DON'T:** Do not store uploaded files under user-supplied filenames or directly inside the webroot without an indirect ID-to-filename handler.
- **WHEN (Context/Regime):** Writing uploaded files to storage and serving them back to users.
- **WHY IT BREAKS:** Preserving client-supplied filenames allows attackers to overwrite existing system files or abuse unsafe characters/lengths, and placing files inside the webroot enables direct serving or execution of client-side active content (XSS, CSRF) or server-side files.
- **PROOF:** OWASP File Upload Cheat Sheet mandates replacing filenames with application-generated names, enforcing filename length/character limits, storing files on a separate server or outside the webroot, and mapping public access via an internal handler (someid -> file.ext). ([source](https://github.com/OWASP/CheatSheetSeries/blob/master/cheatsheets/File_Upload_Cheat_Sheet.md))

### `SEC-043` — file_upload_security
- **DON'T:** Do not ingest or process uploaded files without file size limits, up-to-date parsing libraries, and malware/CDR sanitization (antivirus/sandbox, Content Disarm & Reconstruct for PDF/DOCX).
- **WHEN (Context/Regime):** Accepting archive, image, XML, PDF, or Office document uploads processed by server-side parsers or stored on server disks.
- **WHY IT BREAKS:** Unbounded files, decompression bombs (ZIP bombs), and entity-expansion payloads (XML billion laughs) exhaust disk/memory and cause DoS, while unpatched or unsanitized parsers execute arbitrary code or XXE attacks such as ImageTragick.
- **PROOF:** OWASP File Upload Cheat Sheet ('Malicious Files') documents ImageTragick parser exploits, XXE, ZIP bombs, and XML billion laughs bombs exhausting storage/availability, and requires size limits, updated libraries, antivirus/sandbox checks, and CDR for PDF/DOCX. ([source](https://github.com/OWASP/CheatSheetSeries/blob/master/cheatsheets/File_Upload_Cheat_Sheet.md))

### `SEC-044` — fpga_cpu_cache_isolation
- **DON'T:** Do NOT assume CPU Last-Level Cache (LLC) isolation holds against co-resident tenant FPGAs on integrated heterogeneous FPGA-CPU platforms.
- **WHEN (Context/Regime):** Deploying multi-tenant cloud workloads on integrated FPGA-CPU architectures (e.g., Intel Arria 10 GX integrated platform) rather than discrete PCIe-attached FPGA cards.
- **WHY IT BREAKS:** Because the integrated FPGA and CPU share underlying cache and memory subsystem hardware, a malicious FPGA tenant can directly probe and monitor CPU LLC sets via Prime+Probe, breaking the memory/cache isolation boundary assumed for CPU processes.
- **PROOF:** In 'JackHammer: Efficient Rowhammer on Heterogeneous FPGA-CPU Platforms' (arXiv:1912.11523v3), the authors show that while PCIe-attached Intel Arria 10 GX PAC cards are immune to FPGA-to-CPU cache attacks, the integrated Intel Arria 10 GX FPGA-CPU platform is vulnerable to Prime+Probe attacks from the FPGA targeting the CPU's LLC. ([source](http://arxiv.org/abs/1912.11523v3))

### `SEC-045` — gpu_fuzzing_memory_safety
- **DON'T:** Do NOT fuzz or test CUDA programs for exploitable memory-safety vulnerabilities by translating GPU kernels to run on CPUs.
- **WHEN (Context/Regime):** Auditing or fuzzing heterogeneous CPU-GPU CUDA software stacks for memory-safety bugs.
- **WHY IT BREAKS:** Translating CUDA code to CPU execution strips away GPU-specific architectural semantics and memory behavior, creating unfaithful test executions that miss real GPU-side vulnerabilities.
- **PROOF:** arXiv:2603.05725v1 ("Challenges and Design Considerations for Finding CUDA Bugs Through GPU-Native Fuzzing") showed that current GPU bug-finding approaches relying on CPU translation perform unfaithful program execution that fails to capture CPU-GPU architectural differences, motivating GPU-native fuzzing. ([source](http://arxiv.org/abs/2603.05725v1))

### `SEC-046` — gpu_timing_side_channels
- **DON'T:** Do NOT run key-dependent memory-accessing cryptographic kernels on GPUs with deterministic memory coalescing and unpermuted data structures.
- **WHEN (Context/Regime):** Accelerating encryption or decryption kernels on GPUs where concurrent thread memory requests share cache blocks.
- **WHY IT BREAKS:** The GPU coalescing unit collapses concurrent memory requests to the same cache block into a single transaction, making kernel execution time proportional to the number of coalesced transactions; correlating guessed key values against timing samples directly leaks the encryption key.
- **PROOF:** In 'Hardware/Software Obfuscation against Timing Side-channel Attack on a GPU' (arXiv:2007.16175v1), an adversary exploits the GPU coalescing unit's timing dependence on transaction counts to recover secret encryption keys, whereas permuting critical data structures alongside hardware coalescing obfuscation increases attack effort up to 1433x / 178x. ([source](http://arxiv.org/abs/2007.16175v1))

### `SEC-047` — gradient_compression_privacy
- **DON'T:** Do not rely on gradient compression in communication-efficient FL protocols or unverified FL hyperparameters as a privacy barrier without evaluating leakage across compression ratios.
- **WHEN (Context/Regime):** Using communication-efficient federated learning protocols with gradient compression under different FL hyperparameter settings.
- **WHY IT BREAKS:** Attack effectiveness and attack cost shift non-trivially across FL hyperparameters and gradient compression ratios, so naive gradient compression does not guarantee immunity against training data reconstruction.
- **PROOF:** arXiv:2004.10397v2 ('A Framework for Evaluating Gradient Leakage Attacks in Federated Learning') systematically evaluates client privacy leakage attacks across varying FL hyperparameter configurations, attack algorithm settings, and gradient compression ratios in communication-efficient FL protocols. ([source](http://arxiv.org/abs/2004.10397v2))

### `SEC-048` — gradient_obfuscation_decoy_synthesis
- **DON'T:** Do not synthesize gradient-obfuscation decoy samples that either fail to mimic sensitive samples in gradient space or remain visually similar to the actual sensitive samples.
- **WHEN (Context/Regime):** Defending federated learning against model inversion by mixing synthesized concealed samples into batches to obfuscate sensitive sample gradients.
- **WHY IT BREAKS:** Decoy samples that do not match sensitive data at the gradient level fail to entangle and mask the sensitive gradients against inversion, while decoy samples that stay visually similar to the sensitive data leak private visual content even when the attack recovers the decoy.
- **PROOF:** arXiv:2209.05724v2 ('Concealing Sensitive Samples against Gradient Leakage in Federated Learning') requires synthesized concealed samples to mimic sensitive data at the gradient level while maintaining visual dissimilarity from the actual sensitive data to protect privacy without degrading FL performance. ([source](http://arxiv.org/abs/2209.05724v2))

### `SEC-049` — hardware_memory_isolation
- **DON'T:** DO NOT rely solely on logical memory isolation to protect adjacent data in high-density DRAM when untrusted code can rapidly trigger repeated row activations.
- **WHEN (Context/Regime):** High-density DRAM modules exposed to unprivileged processes performing rapid, targeted memory access patterns.
- **WHY IT BREAKS:** Electrical charge leakage between densely packed DRAM cells allows repeated row activations to flip bits in neighboring unaddressed rows, bypassing OS memory boundaries.
- **PROOF:** Rowhammer exploits induce cross-row bit flips in DRAM to achieve privilege escalation. ([source](https://en.wikipedia.org/wiki/Row_hammer))

### `SEC-050` — hardware_microarchitecture
- **DON'T:** DO NOT share CPU data caches across trust boundaries alongside secret-dependent speculative execution paths without hardware or software speculation barriers.
- **WHEN (Context/Regime):** Multi-tenant CPUs or browser JavaScript JIT engines executing untrusted code alongside sensitive memory.
- **WHY IT BREAKS:** Branch mispredictions execute transient memory accesses whose cache footprint persists after rollback, creating a timing side-channel that leaks private data.
- **PROOF:** Spectre variants (bounds check bypass and branch target injection) allow untrusted apps or browser scripts to read cross-origin or browser memory via cache timing. ([source](https://en.wikipedia.org/wiki/Spectre_%28security_vulnerability%29))

### `SEC-051` — input_validation
- **DON'T:** Do not treat input validation as a substitute for parameterized SQL queries, context-aware output encoding, or authorization checks.
- **WHEN (Context/Regime):** Handling user-supplied strings or identifiers that enter SQL queries, browser output, or account-scoped operations.
- **WHY IT BREAKS:** Inputs that pass syntax and format validation (such as an authentic-looking account ID or valid text) can still trigger SQL injection, XSS, or broken access control if downstream query parameterization, output encoding, and authorization enforcement are skipped.
- **PROOF:** OWASP Input Validation Cheat Sheet cites OWASP Proactive Control C3, explicitly requiring parameterized queries for SQL, context-aware output encoding for XSS, and separate authorization checks because 'a valid account identifier does not mean the caller may access that account.' ([source](https://github.com/OWASP/CheatSheetSeries/blob/master/cheatsheets/Input_Validation_Cheat_Sheet.md))

### `SEC-052` — input_validation
- **DON'T:** Do not use denylist validation (such as blocking apostrophes or enumerating malicious strings) in place of allowlist validation.
- **WHEN (Context/Regime):** Validating user-provided text fields such as names or free-form comments at application boundaries.
- **WHY IT BREAKS:** Denylists fail to anticipate every evasion encoding and therefore do not make database queries or sinks safe, while simultaneously rejecting legitimate user input such as names containing apostrophes.
- **PROOF:** OWASP Input Validation Cheat Sheet ('Allowlist vs Denylist') explicitly instructs: 'Do not try to recognize every malicious string. Blocking apostrophes, for example, rejects legitimate names without making a database query safe.' ([source](https://github.com/OWASP/CheatSheetSeries/blob/master/cheatsheets/Input_Validation_Cheat_Sheet.md))

### `SEC-053` — input_validation
- **DON'T:** Do not validate only input syntax (type and format) while omitting semantic consistency checks, fixed-set membership checks, object field/null rules, and per-element array validation.
- **WHEN (Context/Regime):** Validating multi-field business payloads, dropdown selections, JSON objects, or arrays of nested objects.
- **WHY IT BREAKS:** Individually well-typed values can violate cross-field business invariants (e.g., booking end date preceding start date), inject unexpected object fields, or smuggle unvalidated values via drop-down parameters or nested array elements.
- **PROOF:** OWASP Input Validation Cheat Sheet (citing CWE-20) requires validating both syntax and semantics (e.g., end date after start date), exact membership for fixed choices including dropdowns, object allowed/required/null rules, and array min/max counts plus validation of every nested item. ([source](https://github.com/OWASP/CheatSheetSeries/blob/master/cheatsheets/Input_Validation_Cheat_Sheet.md))

### `SEC-054` — isa_side_channel_fuzzing
- **DON'T:** Do NOT rely solely on manual expert auditing to enumerate microarchitectural timing side channels on Intel and AMD CPUs.
- **WHEN (Context/Regime):** Auditing x86-64 processors (Intel and AMD) for novel timing side channels and Spectre-compatible transient covert encodings.
- **WHY IT BREAKS:** Manual analysis cannot exhaustively reason over combinatorial interactions across large CPU ISAs, leaving multi-instruction timing anomalies (such as non-temporal load conflicts and non-memory covert channels) hidden until exposed by automated instruction-sequence triple fuzzing.
- **PROOF:** In 'Osiris: Automated Discovery of Microarchitectural Side Channels' (arXiv:2106.03470v1), automated fuzzing of instruction-sequence triples derived from a machine-readable CPU ISA specification uncovered four novel timing-based side channels on Intel and AMD CPUs that manual discovery had missed. ([source](http://arxiv.org/abs/2106.03470v1))

### `SEC-055` — kaslr_microarchitectural_bypass
- **DON'T:** Do NOT assume Kernel Address Space Layout Randomization (KASLR) on Intel Ice Lake and Comet Lake CPUs is immune to microarchitectural timing breaks.
- **WHEN (Context/Regime):** Relying on KASLR as an address-space confidentiality barrier against local unprivileged timing probes on Intel Ice Lake or Comet Lake processors.
- **WHY IT BREAKS:** Non-temporal load instructions interact with microarchitectural state in a way that creates detectable timing conflicts (FlushConflict), allowing unprivileged code to derandomize kernel memory layout despite newer Intel hardware mitigations.
- **PROOF:** In 'Osiris: Automated Discovery of Microarchitectural Side Channels' (arXiv:2106.03470v1), the authors demonstrate FlushConflict, a microarchitectural KASLR break exploiting non-temporal loads that succeeds even on Intel Ice Lake and Comet Lake microarchitectures. ([source](http://arxiv.org/abs/2106.03470v1))

### `SEC-056` — mac_constructions
- **DON'T:** DO NOT build a message authentication code as Hash(secret || message) using Merkle–Damgård hash functions (such as MD5, SHA-1, or non-truncated SHA-2).
- **WHEN (Context/Regime):** Authenticating messages where the attacker knows the message content, the MAC tag, and the secret length.
- **WHY IT BREAKS:** Merkle–Damgård hashes expose their internal state via the digest, enabling an attacker to append arbitrary data and compute a valid tag without knowing the secret.
- **PROOF:** Length extension attacks forge Hash(message1 || message2) from Hash(message1) and its length; HMAC, SHA-3, and truncated SHA-2 prevent this. ([source](https://en.wikipedia.org/wiki/Length_extension_attack))

### `SEC-057` — mac_constructions
- **DON'T:** DO NOT replace a vulnerable prefix MAC with a secret-suffix construction Hash(message || secret) using Merkle–Damgård hashes.
- **WHEN (Context/Regime):** Attempting to remediate length extension attacks in MACs built on collision-susceptible or standard iterative hash primitives.
- **WHY IT BREAKS:** Although secret-suffix MACs block length extension, any collision in the underlying hash lets an attacker substitute colliding messages with identical tags.
- **PROOF:** Secret-suffix MACs remain vulnerable to hash-collision attacks despite resisting length extension. ([source](https://en.wikipedia.org/wiki/Length_extension_attack))

### `SEC-058` — mass_assignment_autobinding
- **DON'T:** Do not automatically bind raw HTTP request parameters directly onto internal application objects or nested objects without restricting writable attributes.
- **WHEN (Context/Regime):** Using framework autobinding, mass assignment, or object injection (e.g., Spring MVC, ASP.NET MVC, Ruby on Rails, NodeJS, PHP) to map HTTP parameters onto model classes.
- **WHY IT BREAKS:** Attackers do not need source-code access to guess or discover privileged field names (such as `isAdmin`, role, or account owner) and supply them in the HTTP request, causing constructor or setter autobinding to initialize or overwrite unauthorized fields on the target or nested objects.
- **PROOF:** OWASP Mass Assignment Cheat Sheet (CWE-915) demonstrates `POST /addUser?...&isAdmin=true` overwriting `User.isAdmin` via Spring MVC autobinding and warns that an empty constructor is not required because frameworks like Spring support both constructor and setter binding, including nested objects. ([source](https://github.com/OWASP/CheatSheetSeries/blob/master/cheatsheets/Mass_Assignment_Cheat_Sheet.md))

### `SEC-059` — memory_safety_tls
- **DON'T:** DO NOT trust client- or server-supplied payload length fields in protocol extensions without enforcing strict bounds checks against actual received buffer sizes.
- **WHEN (Context/Regime):** Parsing length-prefixed TLS extensions (such as the heartbeat extension) in memory-unsafe languages.
- **WHY IT BREAKS:** Allocating and copying response data based on an unvalidated declared length causes a buffer over-read that exposes adjacent process memory.
- **PROOF:** OpenSSL's Heartbleed defect (CVE-2014-0160) omitted bounds checking in the TLS heartbeat extension, exposing server and client memory. ([source](https://en.wikipedia.org/wiki/Heartbleed))

### `SEC-060` — nodejs_memory_disclosure
- **DON'T:** Do not pass untyped or unvalidated user-controlled variables to Node.js's polymorphic `new Buffer(x)` constructor.
- **WHEN (Context/Regime):** When converting external or dynamically typed inputs into a Node.js `Buffer` (e.g., `new Buffer(input).toString('hex')`).
- **WHY IT BREAKS:** Because `new Buffer(x)` is overloaded for `String`, `Array`, `Object`, `TypedArrayView`, `ArrayBuffer`, and `Number`, an attacker who supplies a `Number` triggers the `Buffer(size)` overload, which returns an uninitialized slice of process heap memory of that byte length that can leak secrets if serialized back to the caller.
- **PROOF:** GitHub issue nodejs/node#4660 ("Buffer(number) is unsafe") explains that `new Buffer(str)` in helpers like `toHex(str)` allocates uninitialized process memory when an attacker supplies a `Number` instead of a `String`, disclosing TLS private keys, user data, or database passwords—the exact vulnerability pattern that affected `ws` and `bittorrent-dht`—prompting the replacement APIs `Buffer.from(value)` and `Buffer.alloc(size)`. ([source](https://github.com/nodejs/node/issues/4660))

### `SEC-061` — os_memory_opsec
- **DON'T:** DO NOT assume plaintext passwords stored in process RAM are safe on single-user OSes without page zeroing or against privileged processes on multi-user OSes.
- **WHEN (Context/Regime):** When holding plaintext credentials in memory variables across process lifetimes or on multi-process hosts.
- **WHY IT BREAKS:** Legacy single-user OSes (Windows 95/98/Millennium) did not zero-fill freed 4–8 kB RAM pages before reallocating them to other processes, directly leaking prior memory contents; even on modern Unix/NT kernels that enforce page isolation and zeroing, processes with elevated privileges possess kernel doorways to read another process's memory.
- **PROOF:** "Are passwords stored in memory safe?" explains that Windows 95/98/Millennium leaked data across processes by failing to blank freed pages, and that applications with sufficient privilege can bypass kernel page isolation. ([source](https://security.stackexchange.com/a/29023))

### `SEC-062` — os_privilege_portability
- **DON'T:** Do not hardcode `uid == 0` as the root user privilege check in C/OpenSSL system code ported to HPE NonStop NSX/NSE.
- **WHEN (Context/Regime):** When writing or porting privilege-check or root-ownership logic in C/OpenSSL targeting HPE NonStop NSX and NSE platforms.
- **WHY IT BREAKS:** NonStop assigns UID `65535` to the root user instead of the POSIX-standard `0`, so any guard assuming `uid == 0` is root misidentifies privileged execution or fails to recognize root.
- **PROOF:** GitHub issue openssl/openssl#5087 ("Assistance request: setting up for NonStop platform support") documents that the NonStop NSX and NSE OpenSSL port (`Configurations/x-nonstop.conf`) must alter root ID handling because root on NonStop is `65535` rather than `0`. ([source](https://github.com/openssl/openssl/issues/5087))

### `SEC-063` — padding_oracle
- **DON'T:** DO NOT return distinguishable error messages or timing behaviors indicating whether CBC-decrypted plaintext padding is valid versus invalid.
- **WHEN (Context/Regime):** Decrypting unauthenticated CBC ciphertexts in web applications or APIs that validate padding before returning responses.
- **WHY IT BREAKS:** Malleability of c_{i-1} XORed with the intermediate block dec(c_i) lets an attacker probe byte values and deduce intermediate decryption states from single-bit padding validity feedback.
- **PROOF:** In CBC decryption (m_i = dec(c_i) XOR c_{i-1}), a padding oracle distinguishing invalid padding from other failures allows attackers to modify c_{i-1} and recover plaintext bytes without the key. ([source](https://crypto.stackexchange.com/a/3772))

### `SEC-064` — page_table_rowhammer
- **DON'T:** Do NOT assume CPU caches and the Translation Lookaside Buffer (TLB) prevent user-space processes from hammering inaccessible kernel Level-1 page-table entries (L1PTEs) in DRAM.
- **WHEN (Context/Regime):** Running untrusted user-space workloads on processors with hardware-managed page-table walks and user-triggerable TLB/cache eviction.
- **WHY IT BREAKS:** When the TLB and cache lines holding an L1PTE are systematically flushed, a normal user-space memory access forces the CPU's address-translation hardware to reload the inaccessible L1PTE directly from DRAM at a hammering rate sufficient to flip bits within 15 minutes.
- **PROOF:** In 'TeleHammer: A Formal Model of Implicit Rowhammer' (arXiv:1912.03076v3), double-sided PThammer flushes relevant TLB entries and caches to force repeated implicit DRAM loads of L1PTEs from user-space memory accesses, inducing the first L1PTE bit flips within 15 minutes across three test machines. ([source](http://arxiv.org/abs/1912.03076v3))

### `SEC-065` — parser_dos_prevention
- **DON'T:** Do not run schema validation only after buffering and parsing unbounded request payloads without enforcing pre-parse size, nesting depth, and number limits.
- **WHEN (Context/Regime):** Deserializing structured HTTP inputs such as JSON payloads, nested objects, or arrays.
- **WHY IT BREAKS:** Post-parse schema checks run too late: an attacker can exhaust server memory or CPU during buffering and recursive parsing before the schema validator ever inspects the parsed structure.
- **PROOF:** OWASP Input Validation Cheat Sheet ('Parse Safely, Then Validate') mandates request size limits before buffering/parsing and parser limits per RFC 8259 Section 9 (size, depth, numbers), noting: 'A schema check after parsing cannot protect a parser that has already exhausted resources.' ([source](https://github.com/OWASP/CheatSheetSeries/blob/master/cheatsheets/Input_Validation_Cheat_Sheet.md))

### `SEC-066` — password_hashing
- **DON'T:** DO NOT use legacy DES-based crypt or password hashers that silently truncate passwords to 8 characters and 7 bits per character.
- **WHEN (Context/Regime):** When implementing or maintaining password verification systems (especially legacy Unix-derived authentication).
- **WHY IT BREAKS:** DES-based crypt hashes only the first 8 characters and only the low 7 bits of each character, silently discarding all remaining characters and high bits—meaning long, high-entropy passwords (such as 22-character random password-manager strings) are silently reduced to 8-character, 7-bit keys.
- **PROOF:** "What technical reasons are there to have low maximum password lengths?" explains that old DES-based Unix crypt uses only the first eight characters and only the low 7 bits of each character, ignoring subsequent characters. ([source](https://security.stackexchange.com/a/33471))

### `SEC-067` — password_hashing
- **DON'T:** DO NOT treat database password hashing as sufficient protection against credential compromise from read-only leaks, client keyloggers, or online login brute-forcing.
- **WHEN (Context/Regime):** When threat-modeling authentication systems that store password hashes on a server.
- **WHY IT BREAKS:** Any server able to validate passwords necessarily holds data sufficient for verification; consequently, any read-only snapshot (misplaced backup tape, unwiped decommissioned disk, SQL injection dump) unavoidably enables an attacker to run offline dictionary attacks, while client keyloggers, login-form brute-forcing, and coercion operate before or around the database hash.
- **PROOF:** "How to securely hash passwords?" shows that read-only breaches via unwiped disks, backup tapes, or SQLi necessarily allow offline dictionary attacks, and hashes cannot stop client keyloggers, online brute-forcing, or rubberhose cryptanalysis. ([source](https://security.stackexchange.com/a/31846))

### `SEC-068` — password_hashing
- **DON'T:** DO NOT store unsalted password hashes (or share a single fixed salt across passwords).
- **WHEN (Context/Regime):** When persisting password digests (e.g., SHA-1 hashes) in an authentication database.
- **WHY IT BREAKS:** Without a random, unique salt per password, attackers can match leaked digests against precomputed rainbow tables of common passwords and character combinations, reversing hashes into plaintext instantaneously rather than computing guesses per target.
- **PROOF:** "How to store salt?" shows an unsalted SHA-1 hash (9272d183efd235a6803f595e19616c348c275055 -> bacon4) being reversed instantly via precomputed rainbow-table lookup, whereas a unique random salt makes precomputing tables across all salts computationally infeasible. ([source](https://security.stackexchange.com/a/17435))

### `SEC-069` — password_hashing
- **DON'T:** DO NOT use fast general-purpose hashes built on 32-bit logic and arithmetic (such as salted SHA-256) for password storage.
- **WHEN (Context/Regime):** When tuning password-hashing slowness for CPU-based servers against attackers who can deploy GPUs or FPGAs.
- **WHY IT BREAKS:** SHA-256 uses only 32-bit logic and arithmetic operations that GPUs execute with massive efficiency; a $500 GPU can test 10x to 20x more passwords per hour than a $500 PC, letting attackers bypass the defender's latency budget.
- **PROOF:** "Do any security experts recommend bcrypt for password storage?" contrasts bcrypt against salted SHA-256, noting GPUs achieve a typical 10x–20x guessing speedup per dollar over PCs on SHA-256's 32-bit operations. ([source](https://security.stackexchange.com/a/6415))

### `SEC-070` — password_hashing
- **DON'T:** DO NOT apply a slow password-hashing function (crypt) to username/salt metadata while hashing the actual password with a fast digest (MD5).
- **WHEN (Context/Regime):** When composing multi-step password hashing routines in custom authentication code.
- **WHY IT BREAKS:** Running crypt() on $user.$time.$rand only computes a one-time salt string independent of the user's secret; an offline attacker cracking the stored hash only needs to evaluate the fast MD5 and SHA-1 operations on candidate passwords, completely bypassing crypt()'s slowdown.
- **PROOF:** "Is my developer's home-brew password security right or wrong, and why?" shows $crypt = crypt($user.$time.$rand) passed as $string2 while $password is hashed via md5($string1) and sha1($string2.$ps.$ur.$nt.$th). ([source](https://security.stackexchange.com/a/25588))

### `SEC-071` — password_hashing
- **DON'T:** DO NOT deploy Argon2d for password hashing or password-based key derivation in environments exposed to timing side channels.
- **WHEN (Context/Regime):** Hashing user passwords or deriving keys on shared or observable hosts (as opposed to isolated proof-of-work systems).
- **WHY IT BREAKS:** Data-dependent memory indexing creates secret-correlated cache and timing variations that leak password-derived state to co-resident or timing observers.
- **PROOF:** Argon2d uses data-dependent memory accesses that expose it to side-channel timing attacks, unlike Argon2i and Argon2id's initial data-independent pass. ([source](https://crypto.stackexchange.com/a/49969))

### `SEC-072` — password_hashing
- **DON'T:** DO NOT use 1-pass or 2-pass Argon2i when defending against GPU/ASIC time-memory tradeoff (TMTO) brute-force attacks.
- **WHEN (Context/Regime):** Choosing Argon2 variants and iteration counts for memory-hard password storage against offline cracking hardware.
- **WHY IT BREAKS:** Data-independent access schedules in low-pass Argon2i allow attackers to discard intermediate memory and recompute values cheaply, slashing memory-hardness cost by 5x.
- **PROOF:** Low-storage TMTO attacks reduce the time-area product of 1-pass and 2-pass Argon2i by a factor of 5, whereas Argon2id limits TMTO reduction to 1.33 while retaining side-channel defense. ([source](https://crypto.stackexchange.com/a/49969))

### `SEC-073` — password_hashing
- **DON'T:** Do not store user authentication passwords in plaintext or hash them using fast cryptographic hash functions such as SHA-256.
- **WHEN (Context/Regime):** Persisting user passwords for authentication validation where an attacker could compromise the database or application.
- **WHY IT BREAKS:** Fast hash functions execute with negligible CPU and memory cost, enabling an attacker who obtains the password database to run massive numbers of brute-force guesses per second and recover plaintext passwords quickly.
- **PROOF:** OWASP Password Storage Cheat Sheet explicitly states that fast hashing algorithms such as SHA-256 are unsuitable for password storage and mandates slow, memory-hard algorithms (Argon2id with >= 19 MiB memory, 2 iterations, 1 parallelism; scrypt with >= 2^17 cost, block size 8, p=1; or PBKDF2-HMAC-SHA-256 with >= 600,000 iterations for FIPS-140). ([source](https://github.com/OWASP/CheatSheetSeries/blob/master/cheatsheets/Password_Storage_Cheat_Sheet.md))

### `SEC-074` — password_hashing
- **DON'T:** Do not hash passwords across user accounts without adding a unique salt to each individual password.
- **WHEN (Context/Regime):** Storing hashed credentials for multiple user accounts in an authentication store.
- **WHY IT BREAKS:** Without a unique per-password salt, identical passwords map to identical hash digests and attackers can crack stored hashes rapidly using precomputed lookup tables (rainbow tables) rather than per-target brute force.
- **PROOF:** OWASP Password Storage Cheat Sheet mandates that a unique salt must be added to each password specifically to prevent precomputed lookup table attacks such as rainbow tables. ([source](https://github.com/OWASP/CheatSheetSeries/blob/master/cheatsheets/Password_Storage_Cheat_Sheet.md))

### `SEC-075` — password_hashing
- **DON'T:** Do not store user authentication passwords using two-way encryption instead of a one-way adaptive hashing function.
- **WHEN (Context/Regime):** Designing credential storage for user login verification (unlike displayable profile fields such as a postal address).
- **WHY IT BREAKS:** Because encryption is reversible, an attacker who obtains the ciphertext and key material can decrypt the stored passwords back into plaintext and authenticate directly as the victim.
- **PROOF:** OWASP Password Storage Cheat Sheet ('Hashing vs Encryption') states that hashing is one-way while encryption is two-way, warning that attackers can retrieve the original plaintext from encrypted data whereas hashed passwords cannot be decrypted to log in as the victim. ([source](https://github.com/OWASP/CheatSheetSeries/blob/master/cheatsheets/Password_Storage_Cheat_Sheet.md))

### `SEC-076` — password_hashing
- **DON'T:** Do not deploy legacy bcrypt password hashing with a work factor below 10 or pass passwords exceeding 72 bytes to bcrypt without accounting for the 72-byte limit.
- **WHEN (Context/Regime):** Operating legacy authentication systems that rely on bcrypt instead of Argon2id or scrypt.
- **WHY IT BREAKS:** A work factor under 10 lowers the computational cost of offline guessing attacks, and bcrypt enforces a 72-byte password limit beyond which additional password bytes are not incorporated.
- **PROOF:** OWASP Password Storage Cheat Sheet specifies that legacy systems using bcrypt must 'use a work factor of 10 or more and with a password limit of 72 bytes.' ([source](https://github.com/OWASP/CheatSheetSeries/blob/master/cheatsheets/Password_Storage_Cheat_Sheet.md))

### `SEC-077` — password_hashing
- **DON'T:** Do not rely on a pepper alone to secure stored passwords without slow, salted, adaptive hashing.
- **WHEN (Context/Regime):** Adding defense-in-depth secrets to an authentication password storage pipeline.
- **WHY IT BREAKS:** A pepper by itself adds no intrinsic resistance to brute-force or lookup-table attacks if the underlying password transformation is not a slow, uniquely salted adaptive hash.
- **PROOF:** OWASP Password Storage Cheat Sheet notes that a pepper provides additional defense in depth, 'though alone, it provides no additional secure characteristics.' ([source](https://github.com/OWASP/CheatSheetSeries/blob/master/cheatsheets/Password_Storage_Cheat_Sheet.md))

### `SEC-078` — post_quantum_cryptography
- **DON'T:** Do NOT build post-quantum-intended homomorphic encryption systems on prime factorization or discrete logarithm hardness assumptions (including RSA and ECC).
- **WHEN (Context/Regime):** Homomorphic encryption protocols operating against adversaries equipped with quantum computers capable of running Shor's algorithm.
- **WHY IT BREAKS:** Shor's algorithm reduces integer prime factorization and discrete logarithm problems from sub-exponential/exponential classical complexity to polynomial time on a quantum computer, completely invalidating the security of schemes built on those assumptions.
- **PROOF:** "Homomorphic Encryption Based on Post-Quantum Cryptography" establishes that Shor's algorithm solves prime factorization and discrete logarithm problems in polynomial time, breaking factorization-based HE as well as RSA and ECC, and proposes a code-based / non-negative matrix factorization (NP-problem) alternative with faster encryption and decryption. ([source](http://arxiv.org/abs/2402.14193v1))

### `SEC-079` — post_quantum_cryptography
- **DON'T:** Do NOT deploy or build IND-CPA-secure cryptosystems, CCA2 constructions, or MPC protocols atop abelian group homomorphic encryption expecting post-quantum security.
- **WHEN (Context/Regime):** Cryptographic protocols (e.g., CCA2-secure encryption or secure multiparty computation) relying on abelian group homomorphic encryption with IND-CPA security in the presence of quantum adversaries.
- **WHY IT BREAKS:** Quantum adversaries break abelian group homomorphic encryption generally—beyond specific number-theoretic Shor targets—by sampling generating sets of finite subgroups efficiently enough to defeat IND-CPA security.
- **PROOF:** "General Impossibility of Group Homomorphic Encryption in the Quantum World" (arXiv:1401.2417v2) proves the general impossibility of abelian group homomorphic encryption under the minimal IND-CPA security notion against quantum adversaries. ([source](http://arxiv.org/abs/1401.2417v2))

### `SEC-080` — post_quantum_homomorphic_encryption
- **DON'T:** Do NOT rely on classical number-theoretic homomorphic encryption schemes (RSA, ElGamal, or Paillier) when post-quantum confidentiality is required, such as in long-lived federated learning pipelines.
- **WHEN (Context/Regime):** Homomorphic encryption deployments (including federated learning systems) operating under a threat model that includes quantum computing adversaries.
- **WHY IT BREAKS:** Classical HE schemes (RSA, ElGamal, Paillier) derive security from classical number-theoretic hardness assumptions that quantum algorithms can break, stripping confidentiality guarantees from encrypted model updates or payloads.
- **PROOF:** "Homomorphic Encryption Based on Lattice Post-Quantum Cryptography" identifies existing homomorphic encryption schemes including RSA, ElGamal, and Paillier as vulnerable to quantum computing attacks and proposes a lattice-based post-quantum HE scheme for applications such as federated learning. ([source](http://arxiv.org/abs/2501.03249v1))

### `SEC-081` — protocol_design
- **DON'T:** DO NOT send more than 2^32 packets with a 32-bit counter nonce under a single AES-GCM key without rekeying.
- **WHEN (Context/Regime):** Designing long-lived UDP or packet protocols using compact 32-bit sequence counters as AES-GCM IVs.
- **WHY IT BREAKS:** Once packet counts exceed 2^32, counter wraparound repeats prior nonces under the active key, breaking both confidentiality and GHASH integrity.
- **PROOF:** Long-lived UDP file transfers or keepalives exceeding 2^32 packets wrap a 32-bit counter and cause catastrophic nonce reuse unless padded to 64/96 bits or periodically rekeyed per epoch (e.g., via HMAC-SHA256_k(i)). ([source](https://crypto.stackexchange.com/a/68525))

### `SEC-082` — protocol_negotiation
- **DON'T:** DO NOT rely on opportunistic encryption protocols (such as STARTTLS) that silently fall back to cleartext for backward compatibility.
- **WHEN (Context/Regime):** Network transport negotiations traversing untrusted paths where an active man-in-the-middle can intercept handshake messages.
- **WHY IT BREAKS:** An active attacker can strip or sabotage the encryption upgrade signal, forcing both endpoints into unencrypted cleartext mode.
- **PROOF:** Opportunistic protocols like STARTTLS are structurally vulnerable to downgrade attacks because they permit fallback to unencrypted communication. ([source](https://en.wikipedia.org/wiki/Downgrade_attack))

### `SEC-083` — quantum_homomorphic_encryption
- **DON'T:** Do NOT delegate quantum circuits with large non-Clifford T-gate (pi/8 gate) counts to quadratic-decryption quantum homomorphic encryption (QHE) schemes assuming decryption overhead depends only on total circuit size or scales linearly.
- **WHEN (Context/Regime):** Evaluating quantum circuits containing non-Clifford pi/8 (T) gates under QHE constructions built atop classical FHE without exponential evaluation keys.
- **WHY IT BREAKS:** Although Clifford gates add negligible homomorphic overhead, decryption complexity grows quadratically with the total count of non-Clifford T-gates, making decryption intractable as T-gate count grows.
- **PROOF:** "Quantum homomorphic encryption for circuits of low $T$-gate complexity" (arXiv:1412.8766v2) establishes that while arbitrary Clifford group gates are supported, its first QHE scheme incurs decryption complexity scaling with the square of the number of T-gates. ([source](http://arxiv.org/abs/1412.8766v2))

### `SEC-084` — quantum_homomorphic_encryption
- **DON'T:** Do NOT evaluate quantum circuits of non-constant T-gate depth using evaluation-key-based quantum homomorphic encryption (QHE) schemes.
- **WHEN (Context/Regime):** Delegating quantum computation with super-constant T-gate depth using QHE schemes that offload non-Clifford overhead into a quantum evaluation key built over classical FHE.
- **WHY IT BREAKS:** The quantum evaluation key length scales as a polynomial whose degree is exponential in the T-gate depth, causing intractable key-size blowup whenever T-depth is not bounded by a constant.
- **PROOF:** "Quantum homomorphic encryption for circuits of low $T$-gate complexity" (arXiv:1412.8766v2) shows that its second QHE scheme requires a quantum evaluation key whose length is a polynomial of degree exponential in the circuit's T-gate depth, restricting viability to constant T-depth circuits. ([source](http://arxiv.org/abs/1412.8766v2))

### `SEC-085` — rowhammer_software_defenses
- **DON'T:** Do NOT rely on software-only permission isolation (making exploitable hammer rows inaccessible to unprivileged attackers, i.e., PeriHammer defenses) to stop Rowhammer privilege escalation.
- **WHEN (Context/Regime):** Protecting kernel structures or isolated memory domains against Rowhammer solely by stripping user-space access permissions to adjacent DRAM rows.
- **WHY IT BREAKS:** Software permission boundaries only stop explicit (PeriHammer) accesses; unprivileged code can still trigger implicit DRAM reads across privilege boundaries by abusing hardware address-translation walks (TeleHammer), hammering inaccessible rows indirectly.
- **PROOF:** In 'TeleHammer: A Formal Model of Implicit Rowhammer' (arXiv:1912.03076v3), the authors introduce TeleHammer and demonstrate PThammer on three test machines in default system settings, defeating advanced software-only Rowhammer defenses by crossing the user-kernel boundary without direct access to target hammer rows. ([source](http://arxiv.org/abs/1912.03076v3))

### `SEC-086` — rsa_implementation
- **DON'T:** DO NOT assume corrupting or altering the private exponent d, modulus n, or public exponent e in an ASN.1 RSA private key disables authentication when CRT parameters remain intact.
- **WHEN (Context/Regime):** Editing, revoking, or sanitizing ASN.1-encoded RSA private keys used by OpenSSH or CRT-accelerated cryptographic libraries.
- **WHY IT BREAKS:** Implementations bypass n, e, and d entirely and compute modular exponentiation from p, q, d_p, d_q, and q_inv, allowing key operations and logins to continue succeeding despite corruption of d.
- **PROOF:** Typical SSH/RSA implementations use Chinese Remainder Theorem optimization (p, q, d_p, d_q, q_inv) for a ~4x speedup and ignore n, e, and d whenever the CRT integers are present. ([source](https://crypto.stackexchange.com/a/31810))

### `SEC-087` — rsa_key_generation
- **DON'T:** DO NOT use deterministic AKS primality testing instead of sieving plus randomized Fermat and Miller-Rabin tests for RSA prime generation.
- **WHEN (Context/Regime):** Generating large RSA primes p and q in software or on constrained smart-card coprocessors.
- **WHY IT BREAKS:** Deterministic primality incurs high latency for negligible mathematical gain because hardware fault rates dominate false-prime probabilities below 2^-100.
- **PROOF:** AKS is significantly slower than Fermat + Miller-Rabin tuned to a 2^-100 error rate, which is already far below the probability of a hardware calculation error. ([source](https://crypto.stackexchange.com/a/79))

### `SEC-088` — rsa_key_generation
- **DON'T:** DO NOT select RSA primes p and q from a pre-generated list of prime numbers.
- **WHEN (Context/Regime):** Implementing RSA key generation on systems tempted to avoid runtime primality testing overhead.
- **WHY IT BREAKS:** Replacing random prime sampling with a fixed table collapses entropy to the list size, enabling trivial factorization by trial division or lookup.
- **PROOF:** Pre-generated prime lists make keys trivial to crack compared to generating random odd integers and testing candidates via primality checks (e.g., ~177 candidates for 512-bit primes). ([source](https://crypto.stackexchange.com/a/1971))

### `SEC-089` — rsa_parameters
- **DON'T:** DO NOT choose a small RSA public exponent such as e=3 (or non-standard e != 65537) when padding may be imperfect or non-standard.
- **WHEN (Context/Regime):** Selecting RSA public exponent values in protocols, certificates, or legacy systems where padding hygiene is uncertain.
- **WHY IT BREAKS:** Small e lowers the algebraic degree of encryption/verification and weakens resistance to padding-flaw exploits while breaking compatibility with hardware and standards expecting 65537.
- **PROOF:** Low exponents like e=3 amplify attacks against weak or naive padding (e.g., unpadded plaintext^e mod n), whereas e=65537=2^16+1 is prime, standard, and mitigates small-exponent weaknesses. ([source](https://crypto.stackexchange.com/a/3113))

### `SEC-090` — rsa_signatures
- **DON'T:** DO NOT sign raw messages directly with RSA without first hashing and padding the message.
- **WHEN (Context/Regime):** Designing or implementing RSA digital signature schemes for arbitrary-length messages.
- **WHY IT BREAKS:** Messages exceeding the modulus cannot be processed by modular exponentiation, and omitting cryptographic hashing and padding breaks message-size generality and signature security.
- **PROOF:** RSA operations cannot process messages longer than the modulus (e.g., >256 bytes for a 2048-bit key), and direct signing without padding exposes mathematical structure. ([source](https://crypto.stackexchange.com/a/9897))

### `SEC-091` — sandboxing_and_isolation
- **DON'T:** Do NOT deploy an unverified Software Fault Isolation (SFI) machine-code verifier as a sandbox boundary for untrusted native code.
- **WHEN (Context/Regime):** When isolating untrusted machine-language software using an SFI verifier such as Lightweight Fault Isolation (LFI).
- **WHY IT BREAKS:** The SFI verifier is the sole enforcement check ensuring accepted machine code stays in the safe instruction subset; a single soundness bug in the verifier permits untrusted code to read or write memory outside the dedicated sandbox region.
- **PROOF:** "Automated Formal Verification of a Software Fault Isolation System" notes that soundness bugs in an SFI verifier completely break the SFI security model and let sandboxed code read protected memory, motivating automated formal verification of the Lightweight Fault Isolation (LFI) verifier to prove accepted programs never read or write outside the designated sandbox region. ([source](http://arxiv.org/abs/2508.15898v1))

### `SEC-092` — security_logging
- **DON'T:** Do not rely solely on network, OS, web server, mail, or database logs for application security monitoring, and do not assume logs alone provide cryptographic non-repudiation.
- **WHEN (Context/Regime):** Operating web applications or services that require attack detection, incident investigation, or forensic/non-repudiation evidence.
- **WHY IT BREAKS:** Infrastructure logs lack application-layer event context required to detect or investigate application exploits, and standard application logs without cryptographic integrity controls depend on trust in the audited logging system rather than verifiable digital signatures.
- **PROOF:** OWASP Logging Cheat Sheet warns that infrastructure/web server logs (e.g., Extended Log File Format) lack application-specific data needed for incident investigation and attack detection, and notes non-repudiation is hard to achieve because log trustworthiness typically relies on auditing the logging party rather than digital signatures. ([source](https://github.com/OWASP/CheatSheetSeries/blob/master/cheatsheets/Logging_Cheat_Sheet.md))

### `SEC-093` — session_management
- **DON'T:** Do not protect session IDs or tokens less strictly than primary authentication factors.
- **WHEN (Context/Regime):** Throughout the lifecycle of an authenticated user session.
- **WHY IT BREAKS:** Possession of a valid session token grants equivalent authenticated authority regardless of how strong initial login factors were.
- **PROOF:** OWASP Session Management Cheat Sheet states an authenticated session ID is temporarily equivalent to the strongest authentication method (passwords, OTP, certificates, biometrics). ([source](https://github.com/OWASP/CheatSheetSeries/blob/master/cheatsheets/Session_Management_Cheat_Sheet.md))

### `SEC-094` — session_management
- **DON'T:** Do not assume web frameworks automatically bind session state to access control checks.
- **WHEN (Context/Regime):** When implementing authorization over stateful HTTP sessions in web frameworks.
- **WHY IT BREAKS:** Gaps in developer-implemented binding between session identity and authorization enforcement allow unauthorized privilege or data access.
- **PROOF:** OWASP Session Management Cheat Sheet warns frameworks do not enforce strict relationships between authentication, session management, and access control modules. ([source](https://github.com/OWASP/CheatSheetSeries/blob/master/cheatsheets/Session_Management_Cheat_Sheet.md))

### `SEC-095` — side_channel_compression
- **DON'T:** DO NOT compress secret data (such as HTTP cookies) together with attacker-influenced input before encrypting over a network.
- **WHEN (Context/Regime):** Serving encrypted HTTP/TLS responses or requests containing both sensitive tokens/cookies and user-supplied or attacker-reflected strings.
- **WHY IT BREAKS:** Lossless compression shrinks payloads more when attacker-controlled input matches secret substrings, leaking secret contents through encrypted packet length alone.
- **PROOF:** CRIME and BREACH exploit compression ratios as a side channel when secrets are compressed alongside browser-triggered requests observable by a network eavesdropper. ([source](https://crypto.stackexchange.com/a/75372))

### `SEC-096` — side_channel_crypto
- **DON'T:** DO NOT implement secret-dependent cryptographic routines using variable-time operations or non-constant-time branching.
- **WHEN (Context/Regime):** Any cryptographic algorithm handling private keys or secret inputs where execution duration can be observed locally or remotely.
- **WHY IT BREAKS:** Data-dependent timing differences correlate directly with secret bit values, allowing an attacker to reconstruct secret inputs via statistical timing measurements.
- **PROOF:** Timing attacks recover cryptographic inputs from execution-time variations unless mitigated by constant-time functions or blinding. ([source](https://en.wikipedia.org/wiki/Timing_attack))

### `SEC-097` — side_channel_timing
- **DON'T:** DO NOT compare passwords, tokens, or authentication values byte-by-byte with an early return on mismatch.
- **WHEN (Context/Regime):** Implementing any secret comparison routine (passwords, MACs, API keys) accessible to local or network timing measurements.
- **WHY IT BREAKS:** Execution time scales linearly with matching prefix length, collapsing an exponential secret search space into sequential linear character guesses.
- **PROOF:** Early-exit loops (if password[i] != input[i] return EFAIL) take longer for inputs sharing a longer correct prefix, allowing statistical or page-fault-amplified timing recovery byte by byte. ([source](https://crypto.stackexchange.com/a/75372))

### `SEC-098` — sql_injection
- **DON'T:** DO NOT embed untrusted user-supplied data directly into flat SQL command strings.
- **WHEN (Context/Regime):** When constructing database queries from external or user-provided input.
- **WHY IT BREAKS:** Because the SQL interpreter cannot distinguish executable instructions from passive data values inside a single command string, an attacker can include SQL syntax and comment/termination instructions that execute arbitrary actions and cause the parser to ignore the trailing intended query template.
- **PROOF:** "How can I explain SQL injection without technical jargon?" demonstrates via the warehouse-robot form analogy that mixing instructions and data in one stream lets input override the command and discard the remainder of the template. ([source](https://security.stackexchange.com/a/25710))

### `SEC-099` — sql_injection
- **DON'T:** Do not concatenate untrusted string data directly into SQL queries.
- **WHEN (Context/Regime):** When constructing database queries incorporating dynamic data values.
- **WHY IT BREAKS:** Untrusted strings merge into SQL syntax, allowing modification of query logic and unauthorized data access or commands.
- **PROOF:** OWASP SQL Injection Prevention Cheat Sheet marks string-concatenated Statement.executeQuery calls as unsafe and mandates parameterized PreparedStatement bindings. ([source](https://github.com/OWASP/CheatSheetSeries/blob/master/cheatsheets/SQL_Injection_Prevention_Cheat_Sheet.md))

### `SEC-100` — sql_injection
- **DON'T:** Do not omit SQL injection controls for internal or secondary data sources.
- **WHEN (Context/Regime):** When building queries from LDAP entries, emails, external REST APIs, or stored database rows.
- **WHY IT BREAKS:** Second-order or indirect untrusted inputs alter SQL syntax just like direct HTTP parameters when interpolated.
- **PROOF:** OWASP SQL Injection Prevention Cheat Sheet states controls apply equally to HTTP requests, LDAP, email, third-party APIs, and previously stored database values. ([source](https://github.com/OWASP/CheatSheetSeries/blob/master/cheatsheets/SQL_Injection_Prevention_Cheat_Sheet.md))

### `SEC-101` — sql_injection
- **DON'T:** Do not interpolate user-controlled values for SQL table names, column names, or sort directions.
- **WHEN (Context/Regime):** When queries require dynamic identifiers or ordering that bind parameters cannot represent.
- **WHY IT BREAKS:** Database placeholders only bind data values, so unvalidated structural identifiers can inject arbitrary SQL syntax.
- **PROOF:** OWASP SQL Injection Prevention Cheat Sheet requires fixed application-owned choices for dynamic table names, column names, and sort orders (ASC/DESC). ([source](https://github.com/OWASP/CheatSheetSeries/blob/master/cheatsheets/SQL_Injection_Prevention_Cheat_Sheet.md))

### `SEC-102` — sql_injection
- **DON'T:** Do not concatenate untrusted input into ORM query languages like JPQL or HQL.
- **WHEN (Context/Regime):** When writing dynamic queries in ORM frameworks such as JPA or Hibernate.
- **WHY IT BREAKS:** ORM query parsers interpret concatenated strings as query syntax, enabling query manipulation despite abstracting raw SQL.
- **PROOF:** OWASP SQL Injection Prevention Cheat Sheet warns JPA and Hibernate remain vulnerable to JPQL and HQL injection. ([source](https://github.com/OWASP/CheatSheetSeries/blob/master/cheatsheets/SQL_Injection_Prevention_Cheat_Sheet.md))

### `SEC-103` — ssrf
- **DON'T:** Do not allow non-HTTP protocols or dangerous URI schemes in server-side URL fetchers.
- **WHEN (Context/Regime):** When an application fetches external resources, webhooks, or avatars from user-supplied URLs.
- **WHY IT BREAKS:** Alternative protocols and URI schemes let attackers interact with local filesystems or internal non-HTTP services.
- **PROOF:** OWASP Server-Side Request Forgery Prevention Cheat Sheet warns SSRF extends beyond HTTP to FTP, SMB, SMTP, file://, phar://, gopher://, data://, and dict://. ([source](https://github.com/OWASP/CheatSheetSeries/blob/master/cheatsheets/Server_Side_Request_Forgery_Prevention_Cheat_Sheet.md))

### `SEC-104` — ssrf
- **DON'T:** Do not pass unvalidated URLs or user-influenced markup to server-side rendering engines or webhooks.
- **WHEN (Context/Regime):** When rendering user-influenced HTML to PDF/images/video or invoking user-configured webhook callbacks.
- **WHY IT BREAKS:** Server-side rendering engines and HTTP clients automatically resolve embedded URLs from inside the trusted internal network.
- **PROOF:** OWASP Server-Side Request Forgery Prevention Cheat Sheet identifies avatar URLs, HTML-to-PDF/media conversion, and custom webhooks as primary SSRF enablers. ([source](https://github.com/OWASP/CheatSheetSeries/blob/master/cheatsheets/Server_Side_Request_Forgery_Prevention_Cheat_Sheet.md))

### `SEC-105` — ssrf
- **DON'T:** Do not leave XML External Entity (XXE) processing enabled on XML parsers.
- **WHEN (Context/Regime):** When parsing untrusted XML inputs on the server.
- **WHY IT BREAKS:** External entity resolution forces the server to issue outbound network requests to attacker-specified destinations.
- **PROOF:** OWASP Server-Side Request Forgery Prevention Cheat Sheet states XXE vulnerabilities can be exploited to execute SSRF attacks. ([source](https://github.com/OWASP/CheatSheetSeries/blob/master/cheatsheets/Server_Side_Request_Forgery_Prevention_Cheat_Sheet.md))

### `SEC-106` — sybil_attacks_on_dp_fl
- **DON'T:** Do not rely on update-based Byzantine-robust aggregators such as Krum or Trimmed Mean alone to stop Sybil model poisoning in user-level Differential Privacy FL.
- **WHEN (Context/Regime):** Operating user-level differential privacy federated learning (tested on MNIST and CIFAR-10) where Sybil adversaries control fake or colluding clients and tune local DP noise budgets (ε).
- **WHY IT BREAKS:** Differential privacy perturbation masks individual client model updates, blinding update-inspection defenses like Krum and Trimmed Mean so Sybil attackers can manipulate local ε noise levels to bypass aggregation filters and slow convergence or induce divergence.
- **PROOF:** arXiv:2010.10572v1 ('Mitigating Sybil Attacks on Differential Privacy based Federated Learning') implemented Sybil attacks manipulating local DP privacy budget ε noise levels against Krum and Trimmed Mean on MNIST and CIFAR-10, successfully slowing global model convergence or causing divergence. ([source](http://arxiv.org/abs/2010.10572v1))

### `SEC-107` — symmetric_key_management
- **DON'T:** DO NOT rely on cipher speed differences (such as AES vs HMAC-SHA1) as a defense against brute-force attacks on symmetric keys.
- **WHEN (Context/Regime):** Evaluating key-reuse or algorithm-selection threats in symmetric encryption and MAC systems.
- **WHY IT BREAKS:** Algorithmic throughput differences cannot rescue low-entropy keys, while full-entropy 128-bit+ spaces already block brute force; focusing on primitive speed masks broken PRNGs or KDFs.
- **PROOF:** Properly generated 128-bit and 256-bit keys are infeasible to brute force regardless of primitive speed; if brute force is viable, the failure lies in upstream key generation, PRNG, or KDF. ([source](https://crypto.stackexchange.com/a/8086))

### `SEC-108` — tls_protocol_downgrade
- **DON'T:** Do not leave TLS version/cipher negotiation or application-layer TLS activation (such as SMTP STARTTLS) unprotected against in-band manipulation.
- **WHEN (Context/Regime):** Deploying TLS or application-layer protocols (e.g., SMTP) that dynamically negotiate TLS usage, protocol versions, or cryptographic algorithms over an untrusted network.
- **WHY IT BREAKS:** Attackers exploit vulnerabilities in the negotiation handshake to downgrade the session to weaker protocol versions or cryptographic algorithms, or strip TLS altogether when TLS activation itself is negotiated over an insecure application channel.
- **PROOF:** "What's in a Downgrade? A Taxonomy of Downgrade Attacks in the TLS Protocol and Application Protocols Using TLS" (arXiv:1809.05681v2) classifies 15 notable published downgrade attacks targeting TLS version/cryptographic algorithm negotiation and application-layer protocols like SMTP that negotiate TLS on top of an insecure channel. ([source](http://arxiv.org/abs/1809.05681v2))

### `SEC-109` — transient_execution_detection
- **DON'T:** Do NOT rely on detecting explicit EFLAGS-reset instruction sequences to catch or mitigate condition-flag timing channels on Intel CPUs.
- **WHEN (Context/Regime):** Designing hardware or software heuristics to detect EFLAGS-based transient covert channels on Intel x86 CPUs.
- **WHY IT BREAKS:** Because the attacker encodes secret data directly into the transient EFLAGS state change and measures the resulting Jcc timing slowdown without issuing manual EFLAGS initialization/reset instructions, reset-pattern signatures never fire.
- **PROOF:** In 'Timing the Transient Execution: A New Side-Channel Attack on Intel CPUs' (arXiv:2304.10877v1), the proposed transient EFLAGS-to-Jcc timing channel explicitly does not need to reset the EFLAGS register manually to an initial state prior to the attack, making it harder to detect or mitigate. ([source](http://arxiv.org/abs/2304.10877v1))

### `SEC-110` — transient_execution_non_cache_channels
- **DON'T:** Do NOT rely on cache-partitioning, cache-flushing, or cache-monitoring defenses to block Meltdown-style transient-execution exfiltration on Intel CPUs.
- **WHEN (Context/Regime):** Defending Intel x86 processors (demonstrated on Core i7-6700, i7-7700, and i9-10980XE) against transient-execution data leakage using cache-centric mitigations.
- **WHY IT BREAKS:** Transient execution alters the EFLAGS register, creating a measurable execution-time slowdown on subsequent Jcc (jump on condition code) instructions that encodes and leaks secret data entirely inside the execution core without utilizing the cache hierarchy.
- **PROOF:** In 'Timing the Transient Execution: A New Side-Channel Attack on Intel CPUs' (arXiv:2304.10877v1), the authors demonstrate an EFLAGS-to-Jcc timing side channel on Intel Core i7-6700, i7-7700, and i9-10980XE CPUs and pair it with Meltdown on the i7-6700 and i7-7700 to achieve a 100% leaking success rate without touching the cache system. ([source](http://arxiv.org/abs/2304.10877v1))

### `SEC-111` — transient_window_bandwidth
- **DON'T:** Do NOT bound transient-execution leakage threat models or speculation-window budgets at <= 3 bytes per transient window.
- **WHEN (Context/Regime):** Assessing the maximum secret extraction capacity of Spectre-like transient-execution windows when designing speculative execution defenses.
- **WHY IT BREAKS:** Higher-density microarchitectural encodings such as Stream+Reload extract 7.83 bytes on average inside a single transient window, invalidating risk estimates or mitigations predicated on a ~3-byte per-window ceiling.
- **PROOF:** In 'Osiris: Automated Discovery of Microarchitectural Side Channels' (arXiv:2106.03470v1), the Stream+Reload covert channel for transient-execution attacks leaks an average of 7.83 bytes within a single transient window, more than doubling the prior state-of-the-art limit of up to 3 bytes. ([source](http://arxiv.org/abs/2106.03470v1))

### `SEC-112` — transport_security
- **DON'T:** DO NOT rely solely on unencrypted HTTP-to-HTTPS redirects as the primary enforcement mechanism for transport encryption.
- **WHEN (Context/Regime):** Initial browser or client connections initiated over plain HTTP before TLS is established.
- **WHY IT BREAKS:** Because the initial HTTP request and redirect are unauthenticated and unencrypted, an active intermediary can intercept the redirect and keep the session in cleartext.
- **PROOF:** HTTP-to-HTTPS redirects enable SSL-stripping downgrade attacks during the unprotected initial connection. ([source](https://en.wikipedia.org/wiki/Downgrade_attack))

### `SEC-113` — trusted_execution_side_channels
- **DON'T:** Do NOT treat hardware security modules (HSMs) or trusted execution environments (TEEs) as side-channel-free or trust-free privacy guarantees for outsourced SQL databases.
- **WHEN (Context/Regime):** Outsourced encrypted SQL database architectures (such as TrustedDB) that delegate query processing over sensitive records to an HSM or TEE on an untrusted host.
- **WHY IT BREAKS:** Because query execution occurs in plaintext inside the hardware enclave/module rather than purely under encryption, the database inherits the hardware vendor trust assumptions and remains exposed to physical and microarchitectural side-channel leakage.
- **PROOF:** "FHE-SQL: Fully Homomorphic Encrypted SQL Database" explicitly distinguishes end-to-end FHE execution from trusted-hardware databases such as TrustedDB, noting that TrustedDB depends on an HSM and therefore inherits its trust assumptions and side-channel vulnerabilities. ([source](http://arxiv.org/abs/2510.15413v1))

### `SEC-114` — uninitialized_heap_exposure
- **DON'T:** Do not return or expose a `Buffer` created via an uninitialized allocation (such as `new Buffer(number)`) to callers without overwriting its entire byte range first.
- **WHEN (Context/Regime):** When allocating fixed-size Node.js buffers via uninitialized `Buffer` APIs in request/response or protocol handlers.
- **WHY IT BREAKS:** Uninitialized `Buffer` memory is not zero-filled on allocation and preserves arbitrary prior process heap contents (including keys, credentials, or other users' data), leaking them directly over the wire if partially written or read before full overwrite.
- **PROOF:** GitHub issue nodejs/node#4660 explicitly warns that passing a `Number` to `Buffer` returns an uninitialized block of memory of the requested `size` and that you must overwrite its contents before returning it to the user, or use safe zeroed allocation (`Buffer.alloc(size)`). ([source](https://github.com/nodejs/node/issues/4660))

### `SEC-115` — verifiable_homomorphic_encryption
- **DON'T:** Do NOT deploy the vADDG Verifiable Oblivious PRF scheme (Albrecht et al., Eurocrypt) with its proposed 80-bit security parameters assuming 80-bit forgery resistance.
- **WHEN (Context/Regime):** Verifiable Oblivious PRF deployments using vADDG (which embeds secret verification metadata inside HE ciphertexts) configured with the paper's 80-bit parameter set.
- **WHY IT BREAKS:** An attacker exploits the underlying homomorphic operations and the secret-embedding structure in ciphertexts to forge valid verification outputs with far less work than the claimed 2^80 bound, collapsing effective security below 10 bits.
- **PROOF:** "Cryptanalysis on Lightweight Verifiable Homomorphic Encryption" presents a concrete forgery attack against the Eurocrypt vADDG scheme showing that its proposed 80-bit security parameters yield less than 10 bits of concrete security. ([source](http://arxiv.org/abs/2502.12628v3))

### `SEC-116` — verifiable_homomorphic_encryption
- **DON'T:** Do NOT use Replication Encoding (REP) or Polynomial Encoding (PE) lightweight Verifiable Homomorphic Encryption (Chatel et al., CCS) to verify outsourced Fully Homomorphic Encryption (FHE) evaluations.
- **WHEN (Context/Regime):** Outsourced FHE computation where a client embeds secret verification information into input ciphertexts `ct` via REP or PE and checks the server-returned `f(ct)`.
- **WHY IT BREAKS:** A malicious server can exploit the encryption scheme's homomorphic properties to retrieve the embedded secret verification information in encrypted form from the input ciphertexts and use it to modify the output ciphertext undetectably in linear time with probability 1.
- **PROOF:** "Cryptanalysis on Lightweight Verifiable Homomorphic Encryption" demonstrates an attack on both REP and PE schemes that succeeds with probability 1 in linear time complexity when instantiated with FHE. ([source](http://arxiv.org/abs/2502.12628v3))

### `SEC-117` — verifiable_homomorphic_encryption
- **DON'T:** Do NOT assume that embedding secret verification values inside HE input ciphertexts prevents an untrusted server from substituting an unauthorized evaluation function `f'`.
- **WHEN (Context/Regime):** Outsourced VHE protocols whose integrity check relies on secret values embedded within ciphertexts to authenticate that the server evaluated function `f`.
- **WHY IT BREAKS:** Because the verification relies on algebraic properties of the secret embedding, an adversary can craft an altered function `f'` whose output remains consistent on the secret verification components while altering the actual computed payload without triggering rejection.
- **PROOF:** "Cryptanalysis on Lightweight Verifiable Homomorphic Encryption" demonstrates a second attack vector against secret-embedding VHE schemes (REP, PE, vADDG) that exploits the embedding structure to replace `f` with a tampered `f'` that still satisfies verification on the input values. ([source](http://arxiv.org/abs/2502.12628v3))

### `SEC-118` — vfl_cross_org_gradient_exchange
- **DON'T:** Do not deploy standard Vertical Federated Learning pipelines across organizations with raw inter-participant gradient exchange and no explicit cryptographic privacy layer.
- **WHEN (Context/Regime):** Sharing gradients across separate organizations in Vertical Federated Learning where individual records are partitioned across parties.
- **WHY IT BREAKS:** Standard VFL protocols exchange raw gradients between organizations without privacy safeguards, directly exposing sensitive partitioned record attributes to privacy leakage across participants.
- **PROOF:** arXiv:2305.11236v1 ('Efficient Vertical Federated Learning with Secure Aggregation') highlights that existing VFL solutions for cross-organization problems (like financial fraud and disease detection) exchange gradients while rarely considering privacy/security, exposing participants to privacy leakage unless secured via Secure Aggregation. ([source](http://arxiv.org/abs/2305.11236v1))

### `SEC-119` — vulnerability_discovery
- **DON'T:** Do NOT rely solely on blackbox seed-mutating fuzzing to uncover vulnerabilities behind deep, tightly constrained branch predicates.
- **WHEN (Context/Regime):** When generating test cases or hunting vulnerabilities in large programs whose functions are guarded by specific conditional input checks.
- **WHY IT BREAKS:** Blackbox seed mutation struggles to stumble upon diverse, exact values needed to satisfy complex branch predicates, leaving deep functions and their vulnerabilities unreached without directed symbolic execution.
- **PROOF:** Across nine large open-source programs in "Improving Function Coverage with Munch: A Hybrid Fuzzing and Directed Symbolic Execution Approach", blackbox fuzzing alone achieved lower in-depth function coverage than hybridizing fuzzing with directed symbolic execution. ([source](http://arxiv.org/abs/1711.09362v2))

### `SEC-120` — web3_frontend_xss_metadata
- **DON'T:** NEVER render ERC-20 token name or metadata strings as unsanitized HTML or JavaScript in a dApp frontend.
- **WHEN (Context/Regime):** Displaying user-supplied or arbitrary on-chain ERC-20 token metadata in web wallets or DEX frontends.
- **WHY IT BREAKS:** Attackers embed executable JavaScript inside a token's name attribute; rendering it unescaped triggers code injection in the browser context and enables private key exfiltration.
- **PROOF:** Malicious tokens injected JavaScript in the token name attribute to steal private keys from EtherDelta users in the wild. ([source](https://github.com/d-xo/weird-erc20))

### `SEC-121` — web_authentication
- **DON'T:** DO NOT rely on HTTPS to protect HTTP Basic Auth passwords past TLS termination or across repeated API calls.
- **WHEN (Context/Regime):** When exposing APIs over TLS behind webservers, internal routing layers, or request logging.
- **WHY IT BREAKS:** Basic Auth transmits the password in trivially reversible base64 on every single request (maximizing the exposure window), and TLS encryption terminates at the edge webserver—leaving the plaintext password visible to internal routing hops and server logs on every request.
- **PROOF:** "Is BASIC-Auth secure if done over HTTPS?" states that Basic Auth sends base64 passwords repeatedly on every request and that SSL only protects traffic until the webserver, exposing plaintext passwords to internal routing and server logging. ([source](https://security.stackexchange.com/a/990))

### `SEC-122` — wifi_frame_size_side_channel
- **DON'T:** Do not rely on WEP, WPA2, or WPA3 Wi-Fi link-layer encryption to prevent off-path attackers from detecting and hijacking victim TCP connections unless frame sizes are mitigated.
- **WHEN (Context/Regime):** Clients communicate over encrypted Wi-Fi networks (WEP/WPA2/WPA3) where an off-path attacker can observe wireless frame sizes.
- **WHY IT BREAKS:** TCP receivers emit response packets (such as ACK and RST) of varying lengths, and Wi-Fi encryption preserves consistent, distinguishable encrypted frame sizes, leaking connection state to off-path observers for TCP hijacking.
- **PROOF:** In "Off-Path TCP Hijacking in Wi-Fi Networks: A Packet-Size Side Channel Attack", none of 30 tested wireless routers from 9 vendors prevented the attack, which terminated an SSH session in 19 seconds, injected malicious web traffic in 28 seconds, and succeeded in 75 of 80 (93.75%) real-world Wi-Fi networks. ([source](http://arxiv.org/abs/2402.12716v5))

### `SEC-123` — xss
- **DON'T:** Do not pass unsanitized data to web framework DOM escape hatches.
- **WHEN (Context/Regime):** When bypassing framework auto-escaping to render raw HTML or manipulate the DOM directly.
- **WHY IT BREAKS:** Escape hatches disable framework auto-escaping, causing browsers to interpret untrusted content as executable script or markup.
- **PROOF:** OWASP Cross Site Scripting Prevention Cheat Sheet flags React dangerouslySetInnerHTML, Angular bypassSecurityTrustAs*, Lit unsafeHTML, and Polymer inner-h-t-m-l/htmlLiteral as XSS risks without sanitization. ([source](https://github.com/OWASP/CheatSheetSeries/blob/master/cheatsheets/Cross_Site_Scripting_Prevention_Cheat_Sheet.md))

### `SEC-124` — xss
- **DON'T:** Do not rely solely on framework URL blocking instead of application-specific URL validation.
- **WHEN (Context/Regime):** When rendering user-supplied URLs in links or media attributes within modern frameworks.
- **WHY IT BREAKS:** Framework defaults do not cover all dangerous schemes or application-specific URI contexts, leaving injection gaps.
- **PROOF:** OWASP Cross Site Scripting Prevention Cheat Sheet notes React 19 blocking javascript: URLs in src/href does not replace application-specific URL validation. ([source](https://github.com/OWASP/CheatSheetSeries/blob/master/cheatsheets/Cross_Site_Scripting_Prevention_Cheat_Sheet.md))

### `SEC-125` — xss
- **DON'T:** Do not rely on a single XSS defense or skip protection for stored and third-party data.
- **WHEN (Context/Regime):** When rendering form inputs, URL parameters, stored user content, or third-party service responses.
- **WHY IT BREAKS:** Context-specific browser parsing bypasses single-layer defenses, allowing unencoded untrusted inputs to execute in client contexts.
- **PROOF:** OWASP Cross Site Scripting Prevention Cheat Sheet states no single technique solves XSS and defines stored user data and external service responses as untrusted. ([source](https://github.com/OWASP/CheatSheetSeries/blob/master/cheatsheets/Cross_Site_Scripting_Prevention_Cheat_Sheet.md))

## Tier A — Repeated Empirical Failure Modes & Postmortems (11)

### `SEC-126` — application_security
- **DON'T:** DO NOT deploy security-by-design abstractions (such as parameter binding frameworks) to teams without developer comprehension and dedicated testing budgets.
- **WHEN (Context/Regime):** When building applications under cost-driven delivery schedules where security complexity increases engineering and QA cost.
- **WHY IT BREAKS:** Because secure programming demands extra expertise and testing cost that market incentives penalize, developers who do not understand protective abstractions perceive them as obstacles and actively work around them, reintroducing SQLi, XSS, CSRF, certificate-check failures, and buffer overflows.
- **PROOF:** "SQL injection is 17 years old. Why is it still around?" explains that developers routinely work around security-by-design mechanisms they do not understand when those controls feel in the way under cost and testing pressure. ([source](https://security.stackexchange.com/a/128413))

### `SEC-127` — backup_opsec
- **DON'T:** DO NOT guard historical system backups less strictly than live shadow password files.
- **WHEN (Context/Regime):** When large organizations archive and retain older backup media (such as 6-month-old tapes) alongside production authentication systems.
- **WHY IT BREAKS:** Older backups retain snapshots of the shadow password file; because organizations are routinely more lax with aged backups, misplaced or misfiled tapes give attackers offline password hashes to brute-force and use to plant backdoors unless passwords were already rotated before cracking finished.
- **PROOF:** "How does changing your password every 90 days increase security?" notes that organizations are laxer with older backup tapes that inevitably get misplaced or lost, exposing historical shadow password hashes to offline brute-forcing. ([source](https://security.stackexchange.com/a/4706))

### `SEC-128` — hardware_security
- **DON'T:** DO NOT leave PIN or secret comparison results in uncleared RAM buffers across hardware resets on smart cards or embedded security chips.
- **WHEN (Context/Regime):** Designing smart-card or secure-element firmware handling PIN verification, retry counters, and reset recovery.
- **WHY IT BREAKS:** If an attacker inhibits non-volatile retry-counter writes via reset or power manipulation, residual RAM state lets them read verification outcomes repeatedly without exhausting attempt limits.
- **PROOF:** Deployed smart cards leaked previous PIN comparison state via standard Get Response commands after reset/EPROM voltage inhibition, allowing 4-digit PIN recovery in ~5000 attempts. ([source](https://crypto.stackexchange.com/a/3778))

### `SEC-129` — hardware_security
- **DON'T:** DO NOT leave reachable or fault-triggerable transitions back to manufacturer test mode in production hardware.
- **WHEN (Context/Regime):** Shipping smart cards or embedded devices from factory provisioning into untrusted field environments.
- **WHY IT BREAKS:** Test modes expose raw non-volatile memory interfaces intended for diagnostics, bypassing normal software access controls once triggered by faults or glitches.
- **PROOF:** Deployed devices forced back into manufacturer test mode via software exploits, hardware modification, or upsets allowed direct extraction of permanent memory secrets. ([source](https://crypto.stackexchange.com/a/3778))

### `SEC-130` — hardware_side_channels
- **DON'T:** DO NOT allow execution timing or power draw to depend on PIN validity or RSA exponent bits prior to committing permanent retry-counter updates.
- **WHEN (Context/Regime):** Implementing cryptographic exponentiation or PIN checks in physical hardware exposed to power-rail or timing probes.
- **WHY IT BREAKS:** Physical side channels reveal secret bits or verification success before non-volatile lockout counters increment, enabling fault-assisted secret extraction.
- **PROOF:** Simple Power Analysis and timing measurements on smart cards leaked RSA exponent bits and PIN validity before permanent memory programming occurred. ([source](https://crypto.stackexchange.com/a/3778))

### `SEC-131` — input_handling_logging
- **DON'T:** DO NOT evaluate untrusted log strings as dynamic directory or naming lookups (such as JNDI/LDAP) inside logging frameworks.
- **WHEN (Context/Regime):** Application logging pipelines that record user-controlled strings using frameworks with active lookup interpolation.
- **WHY IT BREAKS:** Allowing logged input to trigger outbound JNDI/LDAP resolution lets attackers redirect the server to malicious endpoints to load remote code or exfiltrate secrets.
- **PROOF:** Log4Shell enabled arbitrary Java code execution and data leakage across Log4j deployments via attacker-controlled JNDI/LDAP lookups. ([source](https://en.wikipedia.org/wiki/Log4Shell))

### `SEC-132` — password_policy
- **DON'T:** DO NOT enforce low maximum password length limits (such as 8 characters) inherited from legacy systems without verifying a current technical necessity.
- **WHEN (Context/Regime):** When setting password length policies on modern banking or web authentication systems.
- **WHY IT BREAKS:** Like the five-chimpanzees-and-stepladder cargo cult, organizations blindly perpetuate 8-character caps long after replacing DES-based crypt, blocking users with password managers from using long randomly generated strings while delivering zero modern technical benefit.
- **PROOF:** "What technical reasons are there to have low maximum password lengths?" cites banks enforcing strict 8-character password maximums via the five-chimpanzees analogy after the original DES crypt 8-character limitation became obsolete. ([source](https://security.stackexchange.com/a/33471))

### `SEC-133` — rsa_key_sizing
- **DON'T:** DO NOT size production RSA keys by extrapolating the linear academic factoring curve ((year - 2000) * 32 + 512 bits).
- **WHEN (Context/Regime):** Selecting RSA modulus bit lengths for long-term signatures or data encryption against state or well-resourced adversaries.
- **WHY IT BREAKS:** Academic demos use spare compute and lag behind state-level CPU/dedicated hardware (e.g., Batch NFS) and key-generator flaws, leaving linearly extrapolated keys vulnerable prematurely.
- **PROOF:** Academic factoring reached 862-bit RSA-260 in 10 days on spare GPU time, while well-funded agencies, dedicated Batch NFS hardware, and flawed Smart Card RNGs exceed academic benchmarks. ([source](https://crypto.stackexchange.com/a/1982))

### `SEC-134` — server_trust_boundaries
- **DON'T:** DO NOT let server-side fetch utilities issue outbound requests to arbitrary user-supplied URLs or unrestricted URI schemes.
- **WHEN (Context/Regime):** Backend services that fetch remote resources on behalf of users from environments hosting internal services, localhost APIs, or cloud metadata endpoints.
- **WHY IT BREAKS:** The server's internal network position bypasses external firewalls, allowing attackers to probe localhost, internal hosts, or cloud metadata via HTTP or alternate schemes.
- **PROOF:** SSRF vulnerabilities abuse server-side request execution across HTTP and non-HTTP schemes to access restricted internal and cloud metadata assets. ([source](https://en.wikipedia.org/wiki/Server-side_request_forgery))

### `SEC-135` — web_auth_session
- **DON'T:** DO NOT authorize state-changing web requests solely via browser-attached ambient credentials (such as cookies) without explicit request-origin or token verification.
- **WHEN (Context/Regime):** State-changing HTTP endpoints accessed by authenticated browser sessions when third-party pages can trigger cross-origin requests.
- **WHY IT BREAKS:** Browsers automatically attach session cookies to cross-origin requests from hidden forms, image tags, or scripts, allowing a malicious site to abuse the server's trust in the user's browser.
- **PROOF:** CSRF exploits force authenticated users' browsers to submit unintended state-changing or data-leaking requests without user knowledge. ([source](https://en.wikipedia.org/wiki/Cross-site_request_forgery))

### `SEC-136` — web_authentication
- **DON'T:** DO NOT use HTTP Basic Auth—even over HTTPS—for interactive browser authentication.
- **WHEN (Context/Regime):** When authenticating web browser sessions against a web app or REST API.
- **WHY IT BREAKS:** Web browsers cache Basic Auth credentials for at least the window/process lifetime (and permanently if saved by the user) and automatically attach them to every subsequent request to the server, enabling silent Cross-Site Request Forgery (CSRF) and credential theft by other users on shared machines—neither of which HTTPS prevents.
- **PROOF:** "Is BASIC-Auth secure if done over HTTPS?" details how browser caching and optional permanent storage of Basic Auth credentials allow silent reuse via CSRF and theft on shared machines despite TLS. ([source](https://security.stackexchange.com/a/990))

## Tier B — Behavioral, Cognitive & Social Failure Mechanics (1)

### `SEC-137` — password_policy
- **DON'T:** DO NOT enforce rigid password complexity and expiration policies that sacrifice human memorability for theoretical guessing resistance.
- **WHEN (Context/Regime):** When designing password policies for average human users who must remember credentials.
- **WHY IT BREAKS:** By AviD's Rule of Usability ("security at the expense of usability comes at the expense of security"), forcing unmemorizable complexity drives users to physically bypass the control by writing their passwords down and taping them to their screens.
- **PROOF:** "XKCD #936: Short complex password, or long dictionary passphrase?" notes that strict IT password complexity policies frequently result in users writing down passwords and taping them to their monitors. ([source](https://security.stackexchange.com/a/6116))
