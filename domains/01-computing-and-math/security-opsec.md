# Cybersecurity, AppSec & OpSec (`422` constraints)

> OWASP hard walls, padding oracles, side-channels, auth/SQLi/SSRF & supply chain  
> Pillar: [Computing, Math & Security](README.md) · [Root](../../README.md)

## Tier S — Hard Laws, Proofs, Filings, Recalls, Exploits & Precedents (325)

### `SEC-001` — access_control (`PRIMARY`)
- **DON'T:** Do not conflate authentication with authorization or assume an authenticated user is permitted to invoke every reachable resource or action.
- **WHEN:** Serving protected application actions or user-owned resources to logged-in users across different roles (regular vs. admin) or tenants.
- **WHY:** Authentication only proves identity; omitting explicit per-action and per-resource authorization checks lets authenticated attackers perform horizontal privilege escalation to read, create, modify, or delete another user's resources or execute admin-only functions.
- **PROOF:** OWASP Authorization Cheat Sheet defines authorization as distinct from authentication, notes Broken Access Control (A01) ranks first in OWASP Top 10:2025, and warns that authenticated users can exploit missing authorization checks for horizontal privilege escalation or unauthorized admin actions. ([source](https://github.com/OWASP/CheatSheetSeries/blob/master/cheatsheets/Authorization_Cheat_Sheet.md))

### `SEC-002` — aead_modes (`PRIMARY`)
- **DON'T:** DO NOT treat AES-GCM GHASH tags as equivalent in forgery resistance to HMAC-SHA-256 across long messages or truncated tags.
- **WHEN:** Authenticating very large ciphertexts/AAD or requiring >128-bit authentication security margins with AES-GCM.
- **WHY:** Algebraic polynomial evaluation over GF(2^128) allows an adversary to increase tag-guessing success linearly with message block count, unlike HMAC's hash-based margin.
- **PROOF:** GHASH tags max out at 128 bits and allow forgery probabilities exceeding 1/2^t proportionally to total ciphertext and AAD length (per NIST SP 800-38D). ([source](https://crypto.stackexchange.com/a/10808))

### `SEC-003` — aead_nonces (`PRIMARY`)
- **DON'T:** DO NOT rely on random 96-bit AES-GCM IVs for high-volume encryption or assume non-96-bit IVs provide larger collision margins.
- **WHEN:** Generating IVs/nonces in stateless or high-throughput AES-GCM deployments without monotonic counters.
- **WHY:** Birthday collisions on 96-bit random nonces occur far sooner than 128-bit random IVs, and hashing longer nonces through GHASH introduces internal collision risk equivalent to random nonces.
- **PROOF:** Random 96-bit IVs suffer earlier collision probabilities than 128-bit CBC IVs, and non-96-bit GCM IVs undergo GHASH compression, dropping safe message limits to random-nonce bounds. ([source](https://crypto.stackexchange.com/a/10808))

### `SEC-004` — aead_nonces (`PRIMARY`)
- **DON'T:** DO NOT reuse an IV/nonce even once under the same AES-GCM key.
- **WHEN:** Operating AES-GCM across packet streams, file transfers, or keepalives sharing a single encryption key.
- **WHY:** Reusing the keystream exposes plaintext differences directly (two-time pad) while exposing two authenticators with the same secret mask s, allowing polynomial root-finding to recover the authentication key.
- **PROOF:** A single nonce reuse leaks the XOR of plaintexts and lets an adversary narrow the GHASH authentication key r to at most l roots of m(r)-m'(r)+a'-a=0, forging messages with probability >= 1/l. ([source](https://crypto.stackexchange.com/a/68525))

### `SEC-005` — api_security_graphql (`PRIMARY`)
- **DON'T:** Do not deploy GraphQL APIs in production with default development configurations enabled, such as introspection, GraphiQL, or excessive error messages.
- **WHEN:** Exposing a GraphQL API server in production environments.
- **WHY:** Leaving introspection, GraphiQL, and verbose error reporting enabled leaks the full API schema, field structure, and internal error details, allowing attackers to map attack surfaces and craft targeted injection, IDOR, or DoS queries.
- **PROOF:** OWASP GraphQL Cheat Sheet explicitly directs developers to 'Disable insecure default configurations (e.g. excessive errors, introspection, GraphiQL, etc.)' and lists abuse of insecure default configurations under Common Attacks. ([source](https://github.com/OWASP/CheatSheetSeries/blob/master/cheatsheets/GraphQL_Cheat_Sheet.md))

### `SEC-006` — api_security_graphql (`PRIMARY`)
- **DON'T:** Do not expose GraphQL endpoints without query cost/expense limits and protections against query batching attacks.
- **WHEN:** Serving arbitrary client-constructed queries on a public or authenticated GraphQL endpoint.
- **WHY:** GraphQL's flexible query syntax lets attackers submit deeply nested or computationally expensive queries to trigger Denial of Service (DoS) and bundle multiple operations into batched requests to execute brute-force attacks.
- **PROOF:** OWASP GraphQL Cheat Sheet warns that 'Expensive queries will lead to Denial of Service (DoS), so add checks to limit or prevent queries that are too expensive' and identifies 'Batching Attacks, a GraphQL-specific method of brute force attack' under Common Attacks. ([source](https://github.com/OWASP/CheatSheetSeries/blob/master/cheatsheets/GraphQL_Cheat_Sheet.md))

### `SEC-007` — api_security_graphql (`PRIMARY`)
- **DON'T:** Do not omit object-level and object-property-level authorization checks across GraphQL resolvers.
- **WHEN:** Resolving GraphQL objects and their individual fields/properties in response to client queries.
- **WHY:** Without granular authorization on both object IDs and exposed object properties, attackers can exploit IDOR (broken object-level authorization) or query restricted attributes (broken object-property-level authorization) for improper or excessive data access.
- **PROOF:** OWASP GraphQL Cheat Sheet highlights 'Abuse of broken authorization: either improper or excessive access, including IDOR' (citing OWASP API Security BOLA and BOPLA) and requires enforcing proper access control checks. ([source](https://github.com/OWASP/CheatSheetSeries/blob/master/cheatsheets/GraphQL_Cheat_Sheet.md))

### `SEC-009` — applied_cryptography (`PRIMARY`)
- **DON'T:** NEVER roll home-brew password hashing pipelines by chaining fast hashes (MD5/SHA-1) or slicing and shuffling hash substrings.
- **WHEN:** When implementing application-layer password storage instead of an established slow KDF such as bcrypt.
- **WHY:** Code obfuscation adds zero cryptographic hardness: splitting an MD5 digest into 8-character chunks and reordering them before hashing with SHA-1 adds no work factor or entropy, reducing to fast sha1(md5(pass) + salt) that offers no resistance against brute-force attacks.
- **PROOF:** "Is my developer's home-brew password security right or wrong, and why?" dissects code slicing substr($pass, 0, 8) and reordering chunks into sha1(...), demonstrating it brings zero extra security beyond sha1(md5(pass) + salt). ([source](https://security.stackexchange.com/a/25588))

### `SEC-010` — applied_cryptography (`PRIMARY`)
- **DON'T:** NEVER generate cryptographic salts from calendar timestamps (such as date('mdYHis')) or non-cryptographic PRNGs (such as a single 31-bit PHP mt_rand() call).
- **WHEN:** When deriving salts or random tokens for password hashing.
- **WHY:** Timestamps are predictable and known to attackers—and if not persisted, change across seconds/days and break password verification—while mt_rand() is not a cryptographically secure PRNG and a single 31-bit output provides minimal entropy.
- **PROOF:** "Is my developer's home-brew password security right or wrong, and why?" flags $time = date('mdYHis') as attacker-known and daily-changing, and flags $rand = mt_rand() as an insecure PRNG yielding only a single 31-bit number. ([source](https://security.stackexchange.com/a/25588))

### `SEC-011` — assembler_miscompilation_backdoors (`PRIMARY`)
- **DON'T:** Do not assume clean, valid assembly source code using high-level-like constructs or records in mature assemblers such as Microsoft Macro Assembler (ml) compiles into backdoor-free machine code without binary auditing.
- **WHEN:** Developing or auditing time-critical assembly software written with high-level-like constructs and records in mature toolchains like Microsoft Macro Assembler (ml).
- **WHY:** Developers attribute runtime anomalies to source code rather than mature compilers, allowing assembler bugs in high-level construct handling to silently emit unexpected or maliciously exploitable instructions from benign-looking source.
- **PROOF:** In "How a simple bug in ML compiler could be exploited for backdoors?", an analysis of Microsoft Macro Assembler (ml, developed since 1981) demonstrated a bug in managing high-level-like constructs that silently miscompiles officially non-bogus source code, allowing stealth backdoors to be hidden even in open-source assembly software. ([source](http://arxiv.org/abs/1811.10851v1))

### `SEC-012` — authenticated_encryption (`PRIMARY`)
- **DON'T:** DO NOT reuse the same secret key k for both CBC encryption and CBC-MAC authentication.
- **WHEN:** Constructing Encrypt-then-MAC or combined confidentiality/integrity schemes using block-cipher modes with a single shared secret.
- **WHY:** Shared algebraic structure lets an attacker collect valid input-output block transformations from encryption ciphertexts and use them to forge MAC tags under the same key.
- **PROOF:** CBC-MAC is structurally identical to CBC encryption's final block, so encrypting data under the same key gives attackers (p, c) block pairs under k that break CBC-MAC security. ([source](https://crypto.stackexchange.com/a/8086))

### `SEC-013` — authentication (`PRIMARY`)
- **DON'T:** Do not generate predictable or sequential User IDs.
- **WHEN:** When User IDs are exposed in APIs, URLs, or client responses or can be inferred from external sources.
- **WHY:** Predictable or sequential identifiers enable enumeration and unauthorized cross-account inference.
- **PROOF:** OWASP Authentication Cheat Sheet (User IDs section) warns that sequential or predictable IDs create security risks when exposed or inferred externally. ([source](https://github.com/OWASP/CheatSheetSeries/blob/master/cheatsheets/Authentication_Cheat_Sheet.md))

### `SEC-014` — authentication (`PRIMARY`)
- **DON'T:** Do not permit unverified email addresses to serve as login usernames.
- **WHEN:** During user registration when allowing email-based authentication.
- **WHY:** Accepting unverified emails binds an account identity to an unconfirmed address, enabling account takeover or impersonation.
- **PROOF:** OWASP Authentication Cheat Sheet (Usernames section) allows email addresses as usernames only when verified during sign-up. ([source](https://github.com/OWASP/CheatSheetSeries/blob/master/cheatsheets/Authentication_Cheat_Sheet.md))

### `SEC-015` — authentication (`PRIMARY`)
- **DON'T:** Do not allow interactive application login with internal or sensitive service accounts.
- **WHEN:** In authentication flows for applications backed by internal middleware or backend service accounts.
- **WHY:** Exposing internal privileged accounts to external login surfaces extends compromise directly to backend infrastructure.
- **PROOF:** OWASP Authentication Cheat Sheet explicitly states: "Do NOT allow login with sensitive accounts (i.e. accounts that can be used internally within the solution such as to a backend / middle[ware])". ([source](https://github.com/OWASP/CheatSheetSeries/blob/master/cheatsheets/Authentication_Cheat_Sheet.md))

### `SEC-017` — backdoor_evaluation_methodology (`PRIMARY`)
- **DON'T:** Do not evaluate federated learning backdoor robustness solely by tracking main-task accuracy or testing only simple, low-complexity targeted tasks.
- **WHEN:** Auditing or benchmarking backdoor defenses in non-IID federated learning systems.
- **WHY:** Backdoor attacks intentionally preserve main-task accuracy while attacking targeted tasks, and their success depends heavily on adversary fraction and targeted-task complexity—so main-task monitoring or simple target benchmarks yield false confidence.
- **PROOF:** arXiv:1911.07963v2 ('Can You Really Backdoor Federated Learning?') showed on EMNIST that backdoors maintain high main-task performance while selectively degrading targeted tasks, with attack effectiveness governed by adversary fraction and targeted-task complexity. ([source](http://arxiv.org/abs/1911.07963v2))

### `SEC-018` — bgp_routing_security (`PRIMARY`)
- **DON'T:** Do not assume deploying S-BGP eliminates traffic attraction or traffic interception attacks between Autonomous Systems.
- **WHEN:** Securing inter-domain routing against malicious traffic attraction or interception between Autonomous Systems (ASes) by migrating from BGP to S-BGP.
- **WHY:** S-BGP raises the computational complexity of finding an optimal attack strategy to NP-hard rather than making traffic attraction impossible, so malicious ASes can still construct viable hijacking and interception paths.
- **PROOF:** "Computational Complexity of Traffic Hijacking under BGP and S-BGP" (arXiv:1205.4564v1) proves that while computing a hijacking or interception strategy increases from polynomial time in standard BGP to NP-hard in S-BGP, S-BGP still cannot fully blunt traffic attraction attacks and specifies regimes where S-BGP hijacking remains equivalent to interception. ([source](http://arxiv.org/abs/1205.4564v1))

### `SEC-019` — bgp_rov_evasion (`PRIMARY`)
- **DON'T:** Do not rely on victim-side routing-table visibility or partial Route Origin Validation (ROV) deployment alone to detect or prevent BGP prefix hijacks.
- **WHEN:** Monitoring and protecting IP prefixes under partial Internet-wide ROV deployment where defensive visibility depends on malicious announcements reaching the victim AS.
- **WHY:** Partial ROV filtering can block malicious routes along paths toward the victim AS—preventing victim-side routing tables from observing or alerting on the hijack—while leaving unfiltered propagation paths intact to divert traffic from other networks.
- **PROOF:** "Understanding the Stealthy BGP Hijacking Risk in the ROV Era" (arXiv:2606.23071v1) models 8.3 billion routes with SHAMAN under real-world ROV deployment (validated at up to 95.9% incident-level accuracy), demonstrating stealthy hijacks succeed with 14.1% overall probability and up to 99.5% targeted success without ever reaching the victim. ([source](http://arxiv.org/abs/2606.23071v1))

### `SEC-020` — cache_side_channel_verification (`PRIMARY`)
- **DON'T:** Do NOT certify cryptographic binaries as cache-side-channel free using static analysis tools built on abstract cache models.
- **WHEN:** Performing static binary auditing of cryptographic libraries (e.g., OpenSSL) for cache-based information leaks.
- **WHY:** Abstract cache models simplify away fine-grained microarchitectural parameters—specifically concrete cache configurations and replacement policies—causing static tools to produce false negatives on real leakage paths that manifest on concrete hardware geometries.
- **PROOF:** In 'CMACS: Concrete Microarchitecture-Aware Cache Side-Channel Analysis Framework' (arXiv:2612.38109v1), evaluating seven OpenSSL cryptographic implementations across 12 microarchitectural configurations showed that concrete microarchitecture-aware binary analysis uncovers nuanced leakage patterns missed by prior abstract static methods. ([source](http://arxiv.org/abs/2612.38109v1))

### `SEC-022` — critical_infrastructure_hardening (`PRIMARY`)
- **DON'T:** Do not use Deterministic Load-Based (DLB) station hardening in place of a minimax defense when protecting a power grid against an adaptive adversary.
- **WHEN:** When allocating limited cyber or physical hardening budgets across substations and generation sources against an attacker capable of computing a best-response targeting strategy.
- **WHY:** Real-world power grids contain low-load yet high-payoff nodes that DLB leaves unhardened because it prioritizes high-load stations; an adaptive attacker playing a best response to DLB exploits those unprotected low-load/high-payoff nodes to disconnect far more consumers.
- **PROOF:** arXiv:1401.1086v1 ('Power Grid Defense Against Malicious Cascading Failure') evaluated the cascading-failure game on a real-world power grid network and proved empirically that while DLB matches minimax payoff against a minimax attack, DLB performs significantly worse than minimax defense against the attacker's best response to DLB due to low-load yet high-payoff nodes. ([source](http://arxiv.org/abs/1401.1086v1))

### `SEC-023` — cross_app_dns_poisoning (`PRIMARY`)
- **DON'T:** Do not assume randomized UDP source ports in DNS stub resolvers (even behind port-preserving NAT-integrated routers) prevent off-path DNS cache poisoning when an unprivileged malicious app can run on the same host.
- **WHEN:** Client devices running stub resolvers (Windows, Android, Linux systemd-resolved) alongside untrusted unprivileged local applications reachable by a remote off-path adversary.
- **WHY:** Standard socket API calls (such as bind()) and OS inspection mechanisms (cBPF, procfs) allow a local unprivileged app to leak the ephemeral UDP source port used by the stub resolver, stripping the port-randomization defense against off-path DNS spoofing.
- **PROOF:** In "Cross User/App Network Attacks - Hijacking TCP Connections and DNS Cache Poisoning via a Malicious User/App (Extended Version)", local-remote collaboration inferred active DNS stub-resolver UDP source ports to execute DNS cache poisoning against Windows, Android, and Linux systemd-resolved. ([source](http://arxiv.org/abs/2609.09345v2))

### `SEC-024` — cross_app_tcp_hijacking (`PRIMARY`)
- **DON'T:** Do not assume randomized TCP initial sequence numbers (ISNs) render off-path TCP hijacking impractical when an unprivileged local application shares the host with other users or apps.
- **WHEN:** Multi-user or multi-app client OS environments (including behind port-preserving NAT-integrated routers) where an untrusted unprivileged app can execute locally alongside a remote off-path adversary.
- **WHY:** A local unprivileged app can query standard socket APIs, IP options, OS cBPF/procfs interfaces, and OS ISN-generation artifacts to infer active TCP ISNs and relay them to a remote off-path attacker.
- **PROOF:** In "Cross User/App Network Attacks - Hijacking TCP Connections and DNS Cache Poisoning via a Malicious User/App (Extended Version)", local-remote collaboration abused bind(), IP options, cBPF, procfs, and OS ISN-generation properties to hijack TCP connections across Linux, Android, Windows, macOS, and iOS, prompting vendor patches from Microsoft, Apple, Linux, and Google. ([source](http://arxiv.org/abs/2609.09345v2))

### `SEC-025` — cryptanalysis_triage (`PRIMARY`)
- **DON'T:** DO NOT declare RSA broken based on unverified theoretical factoring claims that lack empirical challenge factorizations.
- **WHEN:** Evaluating novel cryptanalytic preprints claiming polynomial or low-operation breaks of RSA via lattice reduction (SVP/CVP).
- **WHY:** Theoretical bounds often miscount the fraction of short vectors producing usable factoring relations, hiding exponential dimension growth that makes the attack slower than state-of-the-art NFS.
- **PROOF:** Schnorr's 2021 SVP factoring claim lacked 800-bit challenge solutions, and Ducas's implementation showed not all short vectors yield factoring relations, requiring infeasible lattice dimensions. ([source](https://crypto.stackexchange.com/a/88590))

### `SEC-027` — cryptographic_storage (`PRIMARY`)
- **DON'T:** Do not store user passwords using reversible encryption.
- **WHEN:** When persisting user authentication secrets at rest.
- **WHY:** Reversible encryption allows plaintext password recovery if decryption keys or storage are compromised.
- **PROOF:** OWASP Cryptographic Storage Cheat Sheet states passwords must not use reversible encryption and must use secure password hashing algorithms instead. ([source](https://github.com/OWASP/CheatSheetSeries/blob/master/cheatsheets/Cryptographic_Storage_Cheat_Sheet.md))

### `SEC-028` — cryptographic_storage (`PRIMARY`)
- **DON'T:** Do not rely on hardware-level encryption to protect data against remote server compromise.
- **WHEN:** When the threat model includes remote compromise of an active server host.
- **WHY:** Hardware storage layers transparently decrypt data for the running OS, leaving data readable to remote attackers.
- **PROOF:** OWASP Cryptographic Storage Cheat Sheet notes hardware-level encryption protects against physical theft but provides no protection against remote server compromise. ([source](https://github.com/OWASP/CheatSheetSeries/blob/master/cheatsheets/Cryptographic_Storage_Cheat_Sheet.md))

### `SEC-029` — cryptographic_storage (`PRIMARY`)
- **DON'T:** Do not store sensitive data such as credit card details unless strictly required.
- **WHEN:** When handling high-value regulated records like payment card details.
- **WHY:** Retaining unnecessary sensitive data expands breach blast radius and compliance exposure.
- **PROOF:** OWASP Cryptographic Storage Cheat Sheet instructs minimizing storage of sensitive information, especially credit card data under PCI DSS. ([source](https://github.com/OWASP/CheatSheetSeries/blob/master/cheatsheets/Cryptographic_Storage_Cheat_Sheet.md))

### `SEC-030` — cryptographic_storage (`PRIMARY`)
- **DON'T:** Do not use symmetric encryption keys shorter than 128 bits or non-AES/insecure cipher modes.
- **WHEN:** When implementing symmetric encryption for data at rest.
- **WHY:** Short keys or weak cipher modes weaken confidentiality guarantees against cryptanalysis.
- **PROOF:** OWASP Cryptographic Storage Cheat Sheet specifies AES with at least a 128-bit key (ideally 256-bit) and a secure cipher mode. ([source](https://github.com/OWASP/CheatSheetSeries/blob/master/cheatsheets/Cryptographic_Storage_Cheat_Sheet.md))

### `SEC-032` — database_authentication (`PRIMARY`)
- **DON'T:** NEVER configure trust authentication over TCP/IP methods (host or hostssl)—especially host all all 0.0.0.0/0 trust—in pg_hba.conf in any production PostgreSQL environment.
- **WHEN:** When configuring remote or network-accessible PostgreSQL client authentication in pg_hba.conf outside isolated localhost development or trusted CI/CD test networks.
- **WHY:** With trust authentication, PostgreSQL accepts any client's asserted username without credential verification, enabling any user on an allowed IP range (or anyone on the Internet with 0.0.0.0/0) to claim the postgres superuser role and gain full cluster access; scram-sha-256 (PostgreSQL 10+) should be used instead.
- **PROOF:** PostgreSQL wiki "Don't Do This" warns that 'host all all 0.0.0.0/0 trust' in pg_hba.conf allows anyone on the Internet to authenticate as the postgres superuser without a password. ([source](https://wiki.postgresql.org/wiki/Don%27t_Do_This))

### `SEC-033` — database_authentication (`PRIMARY`)
- **DON'T:** DO NOT enable trust authentication on local UNIX domain socket connections in pg_hba.conf on production PostgreSQL hosts.
- **WHEN:** When configuring local authentication rules in pg_hba.conf on any production server where untrusted OS users, services, or compromised processes share access to the PostgreSQL instance.
- **WHY:** Because trust authentication performs zero identity verification and trusts the client's claimed role name, any user or process with local instance access can connect via the UNIX socket and impersonate any PostgreSQL role, including the postgres superuser; peer authentication on UNIX systems should be used instead where appropriate.
- **PROOF:** PostgreSQL wiki "Don't Do This" warns against allowing trust authentication on local UNIX socket connections in production because anyone with access to the instance running PostgreSQL can log in as any user. ([source](https://wiki.postgresql.org/wiki/Don%27t_Do_This))

### `SEC-034` — deserialization (`PRIMARY`)
- **DON'T:** Do not pass external or untrusted input to PHP unserialize().
- **WHEN:** When reconstructing structured data from user-controlled or external inputs in PHP.
- **WHY:** Native PHP object deserialization triggers magic methods and object instantiation chains, enabling DoS, access control bypass, or RCE.
- **PROOF:** OWASP Deserialization Cheat Sheet advises checking unserialize() against external parameters and using JSON (json_decode/json_encode) instead. ([source](https://github.com/OWASP/CheatSheetSeries/blob/master/cheatsheets/Deserialization_Cheat_Sheet.md))

### `SEC-035` — deserialization (`PRIMARY`)
- **DON'T:** Do not deserialize untrusted data with Python pickle or PyYAML unsafe loaders.
- **WHEN:** When parsing serialized payloads or YAML documents from untrusted sources in Python.
- **WHY:** Python pickle and unsafe YAML loaders instantiate arbitrary objects and execute arbitrary code during deserialization.
- **PROOF:** OWASP Deserialization Cheat Sheet states "never unpickle untrusted data" via pickle.load()/pickle.loads() and flags yaml.unsafe_load() and unsafe yaml.load() loaders. ([source](https://github.com/OWASP/CheatSheetSeries/blob/master/cheatsheets/Deserialization_Cheat_Sheet.md))

### `SEC-036` — encrypted_databases_inference_leakage (`PRIMARY`)
- **DON'T:** Do NOT use deterministic or order-preserving property-preserving encryption (PPE) in outsourced encrypted SQL databases to protect query or data confidentiality.
- **WHEN:** Outsourced relational SQL databases (such as CryptDB-style deployments) executing queries on an untrusted server over property-preserving ciphertexts.
- **WHY:** Deterministic and order-preserving ciphertexts preserve equality, ordering, and value-frequency distributions in plaintext-observable metadata, allowing an untrusted database server to reconstruct underlying query predicates and data values via frequency, order, and equality-pattern inference attacks.
- **PROOF:** "FHE-SQL: Fully Homomorphic Encrypted SQL Database" contrasts FHE-SQL against property-preserving encryption systems such as CryptDB, showing that deterministic and order-preserving schemes remain vulnerable to frequency, order, and equality-pattern inference attacks unless computations run entirely under FHE (e.g., oblivious selection via homomorphic boolean masks). ([source](http://arxiv.org/abs/2510.15413v1))

### `SEC-038` — federated_poisoning_detection (`PRIMARY`)
- **DON'T:** Do not omit anonymization and formal client-drift detection in federated learning workflows on sensitive tabular data under the assumption that data decentralization alone guarantees privacy and integrity.
- **WHEN:** Training federated learning models on decentralized sensitive tabular data (e.g., medical records) subject to privacy legislation and potential poisoning attacks.
- **WHY:** Preventing raw data centralization does not stop poisoning or re-identification; without anonymization, differential privacy, and formal client-drift detection, poisoned updates corrupt model integrity and sensitive records remain vulnerable to privacy leakage.
- **PROOF:** arXiv:2605.02372v1 ('Privacy Preserving Machine Learning Workflow: from Anonymization to Personalized Differential Privacy Budgets in Federated Learning') introduces a formal definition and detection method for client drift alongside anonymization and differential privacy to mitigate poisoning and privacy risks on medical records. ([source](http://arxiv.org/abs/2605.02372v1))

### `SEC-039` — fhe_cryptanalysis (`PRIMARY`)
- **DON'T:** Do NOT deploy the [DGHV10] Fully Homomorphic Encryption over the integers scheme under unhardened parameter settings without defending against lattice reduction.
- **WHEN:** Integer-based Fully Homomorphic Encryption ([DGHV10]) instantiated with vulnerable parameter choices.
- **WHY:** Lattice reduction algorithms heuristically exploit the algebraic structure of integer FHE ciphertexts under weak parameter regimes to recover secret information and compromise scheme security.
- **PROOF:** "Attack on Fully Homomorphic Encryption over the Integers" demonstrates a heuristic attack using lattice reduction algorithms proving that [DGHV10] FHE is insecure for specific parameter settings, and provides an improved scheme to resist the attack. ([source](http://arxiv.org/abs/1202.3321v1))

### `SEC-040` — file_upload_security (`PRIMARY`)
- **DON'T:** Do not trust the HTTP Content-Type header to validate the true type of an uploaded file.
- **WHEN:** Accepting user-submitted files (images, CVs, videos, documents) on an upload endpoint.
- **WHY:** The Content-Type header is controlled by the HTTP client and can be trivially forged by an attacker to disguise executable scripts or parser-exploit payloads as benign MIME types.
- **PROOF:** OWASP File Upload Cheat Sheet explicitly warns: 'Validate the file type, don't trust the Content-Type header as it can be spoofed'. ([source](https://github.com/OWASP/CheatSheetSeries/blob/master/cheatsheets/File_Upload_Cheat_Sheet.md))

### `SEC-041` — file_upload_security (`PRIMARY`)
- **DON'T:** Do not validate uploaded file extensions before applying input validation, and do not permit file extensions outside an explicit allowlist of safe business-critical types.
- **WHEN:** Checking filenames and file extensions on a file upload endpoint.
- **WHY:** Evaluating extensions before input validation exposes extension checks to malformed filename bypasses, while failing to enforce a strict business-critical allowlist allows dangerous active or server-interpreted file types to be uploaded.
- **PROOF:** OWASP File Upload Cheat Sheet requires listing allowed extensions strictly for safe business-critical functionality and states: 'Ensure that input validation is applied before validating the extensions.' ([source](https://github.com/OWASP/CheatSheetSeries/blob/master/cheatsheets/File_Upload_Cheat_Sheet.md))

### `SEC-042` — file_upload_security (`PRIMARY`)
- **DON'T:** Do not store uploaded files under user-supplied filenames or directly inside the webroot without an indirect ID-to-filename handler.
- **WHEN:** Writing uploaded files to storage and serving them back to users.
- **WHY:** Preserving client-supplied filenames allows attackers to overwrite existing system files or abuse unsafe characters/lengths, and placing files inside the webroot enables direct serving or execution of client-side active content (XSS, CSRF) or server-side files.
- **PROOF:** OWASP File Upload Cheat Sheet mandates replacing filenames with application-generated names, enforcing filename length/character limits, storing files on a separate server or outside the webroot, and mapping public access via an internal handler (someid -> file.ext). ([source](https://github.com/OWASP/CheatSheetSeries/blob/master/cheatsheets/File_Upload_Cheat_Sheet.md))

### `SEC-043` — file_upload_security (`PRIMARY`)
- **DON'T:** Do not ingest or process uploaded files without file size limits, up-to-date parsing libraries, and malware/CDR sanitization (antivirus/sandbox, Content Disarm & Reconstruct for PDF/DOCX).
- **WHEN:** Accepting archive, image, XML, PDF, or Office document uploads processed by server-side parsers or stored on server disks.
- **WHY:** Unbounded files, decompression bombs (ZIP bombs), and entity-expansion payloads (XML billion laughs) exhaust disk/memory and cause DoS, while unpatched or unsanitized parsers execute arbitrary code or XXE attacks such as ImageTragick.
- **PROOF:** OWASP File Upload Cheat Sheet ('Malicious Files') documents ImageTragick parser exploits, XXE, ZIP bombs, and XML billion laughs bombs exhausting storage/availability, and requires size limits, updated libraries, antivirus/sandbox checks, and CDR for PDF/DOCX. ([source](https://github.com/OWASP/CheatSheetSeries/blob/master/cheatsheets/File_Upload_Cheat_Sheet.md))

### `SEC-044` — fpga_cpu_cache_isolation (`PRIMARY`)
- **DON'T:** Do NOT assume CPU Last-Level Cache (LLC) isolation holds against co-resident tenant FPGAs on integrated heterogeneous FPGA-CPU platforms.
- **WHEN:** Deploying multi-tenant cloud workloads on integrated FPGA-CPU architectures (e.g., Intel Arria 10 GX integrated platform) rather than discrete PCIe-attached FPGA cards.
- **WHY:** Because the integrated FPGA and CPU share underlying cache and memory subsystem hardware, a malicious FPGA tenant can directly probe and monitor CPU LLC sets via Prime+Probe, breaking the memory/cache isolation boundary assumed for CPU processes.
- **PROOF:** In 'JackHammer: Efficient Rowhammer on Heterogeneous FPGA-CPU Platforms' (arXiv:1912.11523v3), the authors show that while PCIe-attached Intel Arria 10 GX PAC cards are immune to FPGA-to-CPU cache attacks, the integrated Intel Arria 10 GX FPGA-CPU platform is vulnerable to Prime+Probe attacks from the FPGA targeting the CPU's LLC. ([source](http://arxiv.org/abs/1912.11523v3))

### `SEC-045` — gpu_fuzzing_memory_safety (`PRIMARY`)
- **DON'T:** Do NOT fuzz or test CUDA programs for exploitable memory-safety vulnerabilities by translating GPU kernels to run on CPUs.
- **WHEN:** Auditing or fuzzing heterogeneous CPU-GPU CUDA software stacks for memory-safety bugs.
- **WHY:** Translating CUDA code to CPU execution strips away GPU-specific architectural semantics and memory behavior, creating unfaithful test executions that miss real GPU-side vulnerabilities.
- **PROOF:** arXiv:2603.05725v1 ("Challenges and Design Considerations for Finding CUDA Bugs Through GPU-Native Fuzzing") showed that current GPU bug-finding approaches relying on CPU translation perform unfaithful program execution that fails to capture CPU-GPU architectural differences, motivating GPU-native fuzzing. ([source](http://arxiv.org/abs/2603.05725v1))

### `SEC-046` — gpu_timing_side_channels (`PRIMARY`)
- **DON'T:** Do NOT run key-dependent memory-accessing cryptographic kernels on GPUs with deterministic memory coalescing and unpermuted data structures.
- **WHEN:** Accelerating encryption or decryption kernels on GPUs where concurrent thread memory requests share cache blocks.
- **WHY:** The GPU coalescing unit collapses concurrent memory requests to the same cache block into a single transaction, making kernel execution time proportional to the number of coalesced transactions; correlating guessed key values against timing samples directly leaks the encryption key.
- **PROOF:** In 'Hardware/Software Obfuscation against Timing Side-channel Attack on a GPU' (arXiv:2007.16175v1), an adversary exploits the GPU coalescing unit's timing dependence on transaction counts to recover secret encryption keys, whereas permuting critical data structures alongside hardware coalescing obfuscation increases attack effort up to 1433x / 178x. ([source](http://arxiv.org/abs/2007.16175v1))

### `SEC-047` — gradient_compression_privacy (`PRIMARY`)
- **DON'T:** Do not rely on gradient compression in communication-efficient FL protocols or unverified FL hyperparameters as a privacy barrier without evaluating leakage across compression ratios.
- **WHEN:** Using communication-efficient federated learning protocols with gradient compression under different FL hyperparameter settings.
- **WHY:** Attack effectiveness and attack cost shift non-trivially across FL hyperparameters and gradient compression ratios, so naive gradient compression does not guarantee immunity against training data reconstruction.
- **PROOF:** arXiv:2004.10397v2 ('A Framework for Evaluating Gradient Leakage Attacks in Federated Learning') systematically evaluates client privacy leakage attacks across varying FL hyperparameter configurations, attack algorithm settings, and gradient compression ratios in communication-efficient FL protocols. ([source](http://arxiv.org/abs/2004.10397v2))

### `SEC-048` — gradient_obfuscation_decoy_synthesis (`PRIMARY`)
- **DON'T:** Do not synthesize gradient-obfuscation decoy samples that either fail to mimic sensitive samples in gradient space or remain visually similar to the actual sensitive samples.
- **WHEN:** Defending federated learning against model inversion by mixing synthesized concealed samples into batches to obfuscate sensitive sample gradients.
- **WHY:** Decoy samples that do not match sensitive data at the gradient level fail to entangle and mask the sensitive gradients against inversion, while decoy samples that stay visually similar to the sensitive data leak private visual content even when the attack recovers the decoy.
- **PROOF:** arXiv:2209.05724v2 ('Concealing Sensitive Samples against Gradient Leakage in Federated Learning') requires synthesized concealed samples to mimic sensitive data at the gradient level while maintaining visual dissimilarity from the actual sensitive data to protect privacy without degrading FL performance. ([source](http://arxiv.org/abs/2209.05724v2))

### `SEC-051` — input_validation (`PRIMARY`)
- **DON'T:** Do not treat input validation as a substitute for parameterized SQL queries, context-aware output encoding, or authorization checks.
- **WHEN:** Handling user-supplied strings or identifiers that enter SQL queries, browser output, or account-scoped operations.
- **WHY:** Inputs that pass syntax and format validation (such as an authentic-looking account ID or valid text) can still trigger SQL injection, XSS, or broken access control if downstream query parameterization, output encoding, and authorization enforcement are skipped.
- **PROOF:** OWASP Input Validation Cheat Sheet cites OWASP Proactive Control C3, explicitly requiring parameterized queries for SQL, context-aware output encoding for XSS, and separate authorization checks because 'a valid account identifier does not mean the caller may access that account.' ([source](https://github.com/OWASP/CheatSheetSeries/blob/master/cheatsheets/Input_Validation_Cheat_Sheet.md))

### `SEC-052` — input_validation (`PRIMARY`)
- **DON'T:** Do not use denylist validation (such as blocking apostrophes or enumerating malicious strings) in place of allowlist validation.
- **WHEN:** Validating user-provided text fields such as names or free-form comments at application boundaries.
- **WHY:** Denylists fail to anticipate every evasion encoding and therefore do not make database queries or sinks safe, while simultaneously rejecting legitimate user input such as names containing apostrophes.
- **PROOF:** OWASP Input Validation Cheat Sheet ('Allowlist vs Denylist') explicitly instructs: 'Do not try to recognize every malicious string. Blocking apostrophes, for example, rejects legitimate names without making a database query safe.' ([source](https://github.com/OWASP/CheatSheetSeries/blob/master/cheatsheets/Input_Validation_Cheat_Sheet.md))

### `SEC-053` — input_validation (`PRIMARY`)
- **DON'T:** Do not validate only input syntax (type and format) while omitting semantic consistency checks, fixed-set membership checks, object field/null rules, and per-element array validation.
- **WHEN:** Validating multi-field business payloads, dropdown selections, JSON objects, or arrays of nested objects.
- **WHY:** Individually well-typed values can violate cross-field business invariants (e.g., booking end date preceding start date), inject unexpected object fields, or smuggle unvalidated values via drop-down parameters or nested array elements.
- **PROOF:** OWASP Input Validation Cheat Sheet (citing CWE-20) requires validating both syntax and semantics (e.g., end date after start date), exact membership for fixed choices including dropdowns, object allowed/required/null rules, and array min/max counts plus validation of every nested item. ([source](https://github.com/OWASP/CheatSheetSeries/blob/master/cheatsheets/Input_Validation_Cheat_Sheet.md))

### `SEC-054` — isa_side_channel_fuzzing (`PRIMARY`)
- **DON'T:** Do NOT rely solely on manual expert auditing to enumerate microarchitectural timing side channels on Intel and AMD CPUs.
- **WHEN:** Auditing x86-64 processors (Intel and AMD) for novel timing side channels and Spectre-compatible transient covert encodings.
- **WHY:** Manual analysis cannot exhaustively reason over combinatorial interactions across large CPU ISAs, leaving multi-instruction timing anomalies (such as non-temporal load conflicts and non-memory covert channels) hidden until exposed by automated instruction-sequence triple fuzzing.
- **PROOF:** In 'Osiris: Automated Discovery of Microarchitectural Side Channels' (arXiv:2106.03470v1), automated fuzzing of instruction-sequence triples derived from a machine-readable CPU ISA specification uncovered four novel timing-based side channels on Intel and AMD CPUs that manual discovery had missed. ([source](http://arxiv.org/abs/2106.03470v1))

### `SEC-055` — kaslr_microarchitectural_bypass (`PRIMARY`)
- **DON'T:** Do NOT assume Kernel Address Space Layout Randomization (KASLR) on Intel Ice Lake and Comet Lake CPUs is immune to microarchitectural timing breaks.
- **WHEN:** Relying on KASLR as an address-space confidentiality barrier against local unprivileged timing probes on Intel Ice Lake or Comet Lake processors.
- **WHY:** Non-temporal load instructions interact with microarchitectural state in a way that creates detectable timing conflicts (FlushConflict), allowing unprivileged code to derandomize kernel memory layout despite newer Intel hardware mitigations.
- **PROOF:** In 'Osiris: Automated Discovery of Microarchitectural Side Channels' (arXiv:2106.03470v1), the authors demonstrate FlushConflict, a microarchitectural KASLR break exploiting non-temporal loads that succeeds even on Intel Ice Lake and Comet Lake microarchitectures. ([source](http://arxiv.org/abs/2106.03470v1))

### `SEC-058` — mass_assignment_autobinding (`PRIMARY`)
- **DON'T:** Do not automatically bind raw HTTP request parameters directly onto internal application objects or nested objects without restricting writable attributes.
- **WHEN:** Using framework autobinding, mass assignment, or object injection (e.g., Spring MVC, ASP.NET MVC, Ruby on Rails, NodeJS, PHP) to map HTTP parameters onto model classes.
- **WHY:** Attackers do not need source-code access to guess or discover privileged field names (such as `isAdmin`, role, or account owner) and supply them in the HTTP request, causing constructor or setter autobinding to initialize or overwrite unauthorized fields on the target or nested objects.
- **PROOF:** OWASP Mass Assignment Cheat Sheet (CWE-915) demonstrates `POST /addUser?...&isAdmin=true` overwriting `User.isAdmin` via Spring MVC autobinding and warns that an empty constructor is not required because frameworks like Spring support both constructor and setter binding, including nested objects. ([source](https://github.com/OWASP/CheatSheetSeries/blob/master/cheatsheets/Mass_Assignment_Cheat_Sheet.md))

### `SEC-060` — nodejs_memory_disclosure (`PRIMARY`)
- **DON'T:** Do not pass untyped or unvalidated user-controlled variables to Node.js's polymorphic `new Buffer(x)` constructor.
- **WHEN:** When converting external or dynamically typed inputs into a Node.js `Buffer` (e.g., `new Buffer(input).toString('hex')`).
- **WHY:** Because `new Buffer(x)` is overloaded for `String`, `Array`, `Object`, `TypedArrayView`, `ArrayBuffer`, and `Number`, an attacker who supplies a `Number` triggers the `Buffer(size)` overload, which returns an uninitialized slice of process heap memory of that byte length that can leak secrets if serialized back to the caller.
- **PROOF:** GitHub issue nodejs/node#4660 ("Buffer(number) is unsafe") explains that `new Buffer(str)` in helpers like `toHex(str)` allocates uninitialized process memory when an attacker supplies a `Number` instead of a `String`, disclosing TLS private keys, user data, or database passwords—the exact vulnerability pattern that affected `ws` and `bittorrent-dht`—prompting the replacement APIs `Buffer.from(value)` and `Buffer.alloc(size)`. ([source](https://github.com/nodejs/node/issues/4660))

### `SEC-061` — os_memory_opsec (`PRIMARY`)
- **DON'T:** DO NOT assume plaintext passwords stored in process RAM are safe on single-user OSes without page zeroing or against privileged processes on multi-user OSes.
- **WHEN:** When holding plaintext credentials in memory variables across process lifetimes or on multi-process hosts.
- **WHY:** Legacy single-user OSes (Windows 95/98/Millennium) did not zero-fill freed 4–8 kB RAM pages before reallocating them to other processes, directly leaking prior memory contents; even on modern Unix/NT kernels that enforce page isolation and zeroing, processes with elevated privileges possess kernel doorways to read another process's memory.
- **PROOF:** "Are passwords stored in memory safe?" explains that Windows 95/98/Millennium leaked data across processes by failing to blank freed pages, and that applications with sufficient privilege can bypass kernel page isolation. ([source](https://security.stackexchange.com/a/29023))

### `SEC-062` — os_privilege_portability (`PRIMARY`)
- **DON'T:** Do not hardcode `uid == 0` as the root user privilege check in C/OpenSSL system code ported to HPE NonStop NSX/NSE.
- **WHEN:** When writing or porting privilege-check or root-ownership logic in C/OpenSSL targeting HPE NonStop NSX and NSE platforms.
- **WHY:** NonStop assigns UID `65535` to the root user instead of the POSIX-standard `0`, so any guard assuming `uid == 0` is root misidentifies privileged execution or fails to recognize root.
- **PROOF:** GitHub issue openssl/openssl#5087 ("Assistance request: setting up for NonStop platform support") documents that the NonStop NSX and NSE OpenSSL port (`Configurations/x-nonstop.conf`) must alter root ID handling because root on NonStop is `65535` rather than `0`. ([source](https://github.com/openssl/openssl/issues/5087))

### `SEC-063` — padding_oracle (`PRIMARY`)
- **DON'T:** DO NOT return distinguishable error messages or timing behaviors indicating whether CBC-decrypted plaintext padding is valid versus invalid.
- **WHEN:** Decrypting unauthenticated CBC ciphertexts in web applications or APIs that validate padding before returning responses.
- **WHY:** Malleability of c_{i-1} XORed with the intermediate block dec(c_i) lets an attacker probe byte values and deduce intermediate decryption states from single-bit padding validity feedback.
- **PROOF:** In CBC decryption (m_i = dec(c_i) XOR c_{i-1}), a padding oracle distinguishing invalid padding from other failures allows attackers to modify c_{i-1} and recover plaintext bytes without the key. ([source](https://crypto.stackexchange.com/a/3772))

### `SEC-064` — page_table_rowhammer (`PRIMARY`)
- **DON'T:** Do NOT assume CPU caches and the Translation Lookaside Buffer (TLB) prevent user-space processes from hammering inaccessible kernel Level-1 page-table entries (L1PTEs) in DRAM.
- **WHEN:** Running untrusted user-space workloads on processors with hardware-managed page-table walks and user-triggerable TLB/cache eviction.
- **WHY:** When the TLB and cache lines holding an L1PTE are systematically flushed, a normal user-space memory access forces the CPU's address-translation hardware to reload the inaccessible L1PTE directly from DRAM at a hammering rate sufficient to flip bits within 15 minutes.
- **PROOF:** In 'TeleHammer: A Formal Model of Implicit Rowhammer' (arXiv:1912.03076v3), double-sided PThammer flushes relevant TLB entries and caches to force repeated implicit DRAM loads of L1PTEs from user-space memory accesses, inducing the first L1PTE bit flips within 15 minutes across three test machines. ([source](http://arxiv.org/abs/1912.03076v3))

### `SEC-065` — parser_dos_prevention (`PRIMARY`)
- **DON'T:** Do not run schema validation only after buffering and parsing unbounded request payloads without enforcing pre-parse size, nesting depth, and number limits.
- **WHEN:** Deserializing structured HTTP inputs such as JSON payloads, nested objects, or arrays.
- **WHY:** Post-parse schema checks run too late: an attacker can exhaust server memory or CPU during buffering and recursive parsing before the schema validator ever inspects the parsed structure.
- **PROOF:** OWASP Input Validation Cheat Sheet ('Parse Safely, Then Validate') mandates request size limits before buffering/parsing and parser limits per RFC 8259 Section 9 (size, depth, numbers), noting: 'A schema check after parsing cannot protect a parser that has already exhausted resources.' ([source](https://github.com/OWASP/CheatSheetSeries/blob/master/cheatsheets/Input_Validation_Cheat_Sheet.md))

### `SEC-066` — password_hashing (`PRIMARY`)
- **DON'T:** DO NOT use legacy DES-based crypt or password hashers that silently truncate passwords to 8 characters and 7 bits per character.
- **WHEN:** When implementing or maintaining password verification systems (especially legacy Unix-derived authentication).
- **WHY:** DES-based crypt hashes only the first 8 characters and only the low 7 bits of each character, silently discarding all remaining characters and high bits—meaning long, high-entropy passwords (such as 22-character random password-manager strings) are silently reduced to 8-character, 7-bit keys.
- **PROOF:** "What technical reasons are there to have low maximum password lengths?" explains that old DES-based Unix crypt uses only the first eight characters and only the low 7 bits of each character, ignoring subsequent characters. ([source](https://security.stackexchange.com/a/33471))

### `SEC-067` — password_hashing (`PRIMARY`)
- **DON'T:** DO NOT treat database password hashing as sufficient protection against credential compromise from read-only leaks, client keyloggers, or online login brute-forcing.
- **WHEN:** When threat-modeling authentication systems that store password hashes on a server.
- **WHY:** Any server able to validate passwords necessarily holds data sufficient for verification; consequently, any read-only snapshot (misplaced backup tape, unwiped decommissioned disk, SQL injection dump) unavoidably enables an attacker to run offline dictionary attacks, while client keyloggers, login-form brute-forcing, and coercion operate before or around the database hash.
- **PROOF:** "How to securely hash passwords?" shows that read-only breaches via unwiped disks, backup tapes, or SQLi necessarily allow offline dictionary attacks, and hashes cannot stop client keyloggers, online brute-forcing, or rubberhose cryptanalysis. ([source](https://security.stackexchange.com/a/31846))

### `SEC-068` — password_hashing (`PRIMARY`)
- **DON'T:** DO NOT store unsalted password hashes (or share a single fixed salt across passwords).
- **WHEN:** When persisting password digests (e.g., SHA-1 hashes) in an authentication database.
- **WHY:** Without a random, unique salt per password, attackers can match leaked digests against precomputed rainbow tables of common passwords and character combinations, reversing hashes into plaintext instantaneously rather than computing guesses per target.
- **PROOF:** "How to store salt?" shows an unsalted SHA-1 hash (9272d183efd235a6803f595e19616c348c275055 -> bacon4) being reversed instantly via precomputed rainbow-table lookup, whereas a unique random salt makes precomputing tables across all salts computationally infeasible. ([source](https://security.stackexchange.com/a/17435))

### `SEC-069` — password_hashing (`PRIMARY`)
- **DON'T:** DO NOT use fast general-purpose hashes built on 32-bit logic and arithmetic (such as salted SHA-256) for password storage.
- **WHEN:** When tuning password-hashing slowness for CPU-based servers against attackers who can deploy GPUs or FPGAs.
- **WHY:** SHA-256 uses only 32-bit logic and arithmetic operations that GPUs execute with massive efficiency; a $500 GPU can test 10x to 20x more passwords per hour than a $500 PC, letting attackers bypass the defender's latency budget.
- **PROOF:** "Do any security experts recommend bcrypt for password storage?" contrasts bcrypt against salted SHA-256, noting GPUs achieve a typical 10x–20x guessing speedup per dollar over PCs on SHA-256's 32-bit operations. ([source](https://security.stackexchange.com/a/6415))

### `SEC-070` — password_hashing (`PRIMARY`)
- **DON'T:** DO NOT apply a slow password-hashing function (crypt) to username/salt metadata while hashing the actual password with a fast digest (MD5).
- **WHEN:** When composing multi-step password hashing routines in custom authentication code.
- **WHY:** Running crypt() on $user.$time.$rand only computes a one-time salt string independent of the user's secret; an offline attacker cracking the stored hash only needs to evaluate the fast MD5 and SHA-1 operations on candidate passwords, completely bypassing crypt()'s slowdown.
- **PROOF:** "Is my developer's home-brew password security right or wrong, and why?" shows $crypt = crypt($user.$time.$rand) passed as $string2 while $password is hashed via md5($string1) and sha1($string2.$ps.$ur.$nt.$th). ([source](https://security.stackexchange.com/a/25588))

### `SEC-071` — password_hashing (`PRIMARY`)
- **DON'T:** DO NOT deploy Argon2d for password hashing or password-based key derivation in environments exposed to timing side channels.
- **WHEN:** Hashing user passwords or deriving keys on shared or observable hosts (as opposed to isolated proof-of-work systems).
- **WHY:** Data-dependent memory indexing creates secret-correlated cache and timing variations that leak password-derived state to co-resident or timing observers.
- **PROOF:** Argon2d uses data-dependent memory accesses that expose it to side-channel timing attacks, unlike Argon2i and Argon2id's initial data-independent pass. ([source](https://crypto.stackexchange.com/a/49969))

### `SEC-072` — password_hashing (`PRIMARY`)
- **DON'T:** DO NOT use 1-pass or 2-pass Argon2i when defending against GPU/ASIC time-memory tradeoff (TMTO) brute-force attacks.
- **WHEN:** Choosing Argon2 variants and iteration counts for memory-hard password storage against offline cracking hardware.
- **WHY:** Data-independent access schedules in low-pass Argon2i allow attackers to discard intermediate memory and recompute values cheaply, slashing memory-hardness cost by 5x.
- **PROOF:** Low-storage TMTO attacks reduce the time-area product of 1-pass and 2-pass Argon2i by a factor of 5, whereas Argon2id limits TMTO reduction to 1.33 while retaining side-channel defense. ([source](https://crypto.stackexchange.com/a/49969))

### `SEC-073` — password_hashing (`PRIMARY`)
- **DON'T:** Do not store user authentication passwords in plaintext or hash them using fast cryptographic hash functions such as SHA-256.
- **WHEN:** Persisting user passwords for authentication validation where an attacker could compromise the database or application.
- **WHY:** Fast hash functions execute with negligible CPU and memory cost, enabling an attacker who obtains the password database to run massive numbers of brute-force guesses per second and recover plaintext passwords quickly.
- **PROOF:** OWASP Password Storage Cheat Sheet explicitly states that fast hashing algorithms such as SHA-256 are unsuitable for password storage and mandates slow, memory-hard algorithms (Argon2id with >= 19 MiB memory, 2 iterations, 1 parallelism; scrypt with >= 2^17 cost, block size 8, p=1; or PBKDF2-HMAC-SHA-256 with >= 600,000 iterations for FIPS-140). ([source](https://github.com/OWASP/CheatSheetSeries/blob/master/cheatsheets/Password_Storage_Cheat_Sheet.md))

### `SEC-074` — password_hashing (`PRIMARY`)
- **DON'T:** Do not hash passwords across user accounts without adding a unique salt to each individual password.
- **WHEN:** Storing hashed credentials for multiple user accounts in an authentication store.
- **WHY:** Without a unique per-password salt, identical passwords map to identical hash digests and attackers can crack stored hashes rapidly using precomputed lookup tables (rainbow tables) rather than per-target brute force.
- **PROOF:** OWASP Password Storage Cheat Sheet mandates that a unique salt must be added to each password specifically to prevent precomputed lookup table attacks such as rainbow tables. ([source](https://github.com/OWASP/CheatSheetSeries/blob/master/cheatsheets/Password_Storage_Cheat_Sheet.md))

### `SEC-075` — password_hashing (`PRIMARY`)
- **DON'T:** Do not store user authentication passwords using two-way encryption instead of a one-way adaptive hashing function.
- **WHEN:** Designing credential storage for user login verification (unlike displayable profile fields such as a postal address).
- **WHY:** Because encryption is reversible, an attacker who obtains the ciphertext and key material can decrypt the stored passwords back into plaintext and authenticate directly as the victim.
- **PROOF:** OWASP Password Storage Cheat Sheet ('Hashing vs Encryption') states that hashing is one-way while encryption is two-way, warning that attackers can retrieve the original plaintext from encrypted data whereas hashed passwords cannot be decrypted to log in as the victim. ([source](https://github.com/OWASP/CheatSheetSeries/blob/master/cheatsheets/Password_Storage_Cheat_Sheet.md))

### `SEC-076` — password_hashing (`PRIMARY`)
- **DON'T:** Do not deploy legacy bcrypt password hashing with a work factor below 10 or pass passwords exceeding 72 bytes to bcrypt without accounting for the 72-byte limit.
- **WHEN:** Operating legacy authentication systems that rely on bcrypt instead of Argon2id or scrypt.
- **WHY:** A work factor under 10 lowers the computational cost of offline guessing attacks, and bcrypt enforces a 72-byte password limit beyond which additional password bytes are not incorporated.
- **PROOF:** OWASP Password Storage Cheat Sheet specifies that legacy systems using bcrypt must 'use a work factor of 10 or more and with a password limit of 72 bytes.' ([source](https://github.com/OWASP/CheatSheetSeries/blob/master/cheatsheets/Password_Storage_Cheat_Sheet.md))

### `SEC-077` — password_hashing (`PRIMARY`)
- **DON'T:** Do not rely on a pepper alone to secure stored passwords without slow, salted, adaptive hashing.
- **WHEN:** Adding defense-in-depth secrets to an authentication password storage pipeline.
- **WHY:** A pepper by itself adds no intrinsic resistance to brute-force or lookup-table attacks if the underlying password transformation is not a slow, uniquely salted adaptive hash.
- **PROOF:** OWASP Password Storage Cheat Sheet notes that a pepper provides additional defense in depth, 'though alone, it provides no additional secure characteristics.' ([source](https://github.com/OWASP/CheatSheetSeries/blob/master/cheatsheets/Password_Storage_Cheat_Sheet.md))

### `SEC-078` — post_quantum_cryptography (`PRIMARY`)
- **DON'T:** Do NOT build post-quantum-intended homomorphic encryption systems on prime factorization or discrete logarithm hardness assumptions (including RSA and ECC).
- **WHEN:** Homomorphic encryption protocols operating against adversaries equipped with quantum computers capable of running Shor's algorithm.
- **WHY:** Shor's algorithm reduces integer prime factorization and discrete logarithm problems from sub-exponential/exponential classical complexity to polynomial time on a quantum computer, completely invalidating the security of schemes built on those assumptions.
- **PROOF:** "Homomorphic Encryption Based on Post-Quantum Cryptography" establishes that Shor's algorithm solves prime factorization and discrete logarithm problems in polynomial time, breaking factorization-based HE as well as RSA and ECC, and proposes a code-based / non-negative matrix factorization (NP-problem) alternative with faster encryption and decryption. ([source](http://arxiv.org/abs/2402.14193v1))

### `SEC-079` — post_quantum_cryptography (`PRIMARY`)
- **DON'T:** Do NOT deploy or build IND-CPA-secure cryptosystems, CCA2 constructions, or MPC protocols atop abelian group homomorphic encryption expecting post-quantum security.
- **WHEN:** Cryptographic protocols (e.g., CCA2-secure encryption or secure multiparty computation) relying on abelian group homomorphic encryption with IND-CPA security in the presence of quantum adversaries.
- **WHY:** Quantum adversaries break abelian group homomorphic encryption generally—beyond specific number-theoretic Shor targets—by sampling generating sets of finite subgroups efficiently enough to defeat IND-CPA security.
- **PROOF:** "General Impossibility of Group Homomorphic Encryption in the Quantum World" (arXiv:1401.2417v2) proves the general impossibility of abelian group homomorphic encryption under the minimal IND-CPA security notion against quantum adversaries. ([source](http://arxiv.org/abs/1401.2417v2))

### `SEC-080` — post_quantum_homomorphic_encryption (`PRIMARY`)
- **DON'T:** Do NOT rely on classical number-theoretic homomorphic encryption schemes (RSA, ElGamal, or Paillier) when post-quantum confidentiality is required, such as in long-lived federated learning pipelines.
- **WHEN:** Homomorphic encryption deployments (including federated learning systems) operating under a threat model that includes quantum computing adversaries.
- **WHY:** Classical HE schemes (RSA, ElGamal, Paillier) derive security from classical number-theoretic hardness assumptions that quantum algorithms can break, stripping confidentiality guarantees from encrypted model updates or payloads.
- **PROOF:** "Homomorphic Encryption Based on Lattice Post-Quantum Cryptography" identifies existing homomorphic encryption schemes including RSA, ElGamal, and Paillier as vulnerable to quantum computing attacks and proposes a lattice-based post-quantum HE scheme for applications such as federated learning. ([source](http://arxiv.org/abs/2501.03249v1))

### `SEC-081` — protocol_design (`PRIMARY`)
- **DON'T:** DO NOT send more than 2^32 packets with a 32-bit counter nonce under a single AES-GCM key without rekeying.
- **WHEN:** Designing long-lived UDP or packet protocols using compact 32-bit sequence counters as AES-GCM IVs.
- **WHY:** Once packet counts exceed 2^32, counter wraparound repeats prior nonces under the active key, breaking both confidentiality and GHASH integrity.
- **PROOF:** Long-lived UDP file transfers or keepalives exceeding 2^32 packets wrap a 32-bit counter and cause catastrophic nonce reuse unless padded to 64/96 bits or periodically rekeyed per epoch (e.g., via HMAC-SHA256_k(i)). ([source](https://crypto.stackexchange.com/a/68525))

### `SEC-083` — quantum_homomorphic_encryption (`PRIMARY`)
- **DON'T:** Do NOT delegate quantum circuits with large non-Clifford T-gate (pi/8 gate) counts to quadratic-decryption quantum homomorphic encryption (QHE) schemes assuming decryption overhead depends only on total circuit size or scales linearly.
- **WHEN:** Evaluating quantum circuits containing non-Clifford pi/8 (T) gates under QHE constructions built atop classical FHE without exponential evaluation keys.
- **WHY:** Although Clifford gates add negligible homomorphic overhead, decryption complexity grows quadratically with the total count of non-Clifford T-gates, making decryption intractable as T-gate count grows.
- **PROOF:** "Quantum homomorphic encryption for circuits of low $T$-gate complexity" (arXiv:1412.8766v2) establishes that while arbitrary Clifford group gates are supported, its first QHE scheme incurs decryption complexity scaling with the square of the number of T-gates. ([source](http://arxiv.org/abs/1412.8766v2))

### `SEC-084` — quantum_homomorphic_encryption (`PRIMARY`)
- **DON'T:** Do NOT evaluate quantum circuits of non-constant T-gate depth using evaluation-key-based quantum homomorphic encryption (QHE) schemes.
- **WHEN:** Delegating quantum computation with super-constant T-gate depth using QHE schemes that offload non-Clifford overhead into a quantum evaluation key built over classical FHE.
- **WHY:** The quantum evaluation key length scales as a polynomial whose degree is exponential in the T-gate depth, causing intractable key-size blowup whenever T-depth is not bounded by a constant.
- **PROOF:** "Quantum homomorphic encryption for circuits of low $T$-gate complexity" (arXiv:1412.8766v2) shows that its second QHE scheme requires a quantum evaluation key whose length is a polynomial of degree exponential in the circuit's T-gate depth, restricting viability to constant T-depth circuits. ([source](http://arxiv.org/abs/1412.8766v2))

### `SEC-085` — rowhammer_software_defenses (`PRIMARY`)
- **DON'T:** Do NOT rely on software-only permission isolation (making exploitable hammer rows inaccessible to unprivileged attackers, i.e., PeriHammer defenses) to stop Rowhammer privilege escalation.
- **WHEN:** Protecting kernel structures or isolated memory domains against Rowhammer solely by stripping user-space access permissions to adjacent DRAM rows.
- **WHY:** Software permission boundaries only stop explicit (PeriHammer) accesses; unprivileged code can still trigger implicit DRAM reads across privilege boundaries by abusing hardware address-translation walks (TeleHammer), hammering inaccessible rows indirectly.
- **PROOF:** In 'TeleHammer: A Formal Model of Implicit Rowhammer' (arXiv:1912.03076v3), the authors introduce TeleHammer and demonstrate PThammer on three test machines in default system settings, defeating advanced software-only Rowhammer defenses by crossing the user-kernel boundary without direct access to target hammer rows. ([source](http://arxiv.org/abs/1912.03076v3))

### `SEC-086` — rsa_implementation (`PRIMARY`)
- **DON'T:** DO NOT assume corrupting or altering the private exponent d, modulus n, or public exponent e in an ASN.1 RSA private key disables authentication when CRT parameters remain intact.
- **WHEN:** Editing, revoking, or sanitizing ASN.1-encoded RSA private keys used by OpenSSH or CRT-accelerated cryptographic libraries.
- **WHY:** Implementations bypass n, e, and d entirely and compute modular exponentiation from p, q, d_p, d_q, and q_inv, allowing key operations and logins to continue succeeding despite corruption of d.
- **PROOF:** Typical SSH/RSA implementations use Chinese Remainder Theorem optimization (p, q, d_p, d_q, q_inv) for a ~4x speedup and ignore n, e, and d whenever the CRT integers are present. ([source](https://crypto.stackexchange.com/a/31810))

### `SEC-087` — rsa_key_generation (`PRIMARY`)
- **DON'T:** DO NOT use deterministic AKS primality testing instead of sieving plus randomized Fermat and Miller-Rabin tests for RSA prime generation.
- **WHEN:** Generating large RSA primes p and q in software or on constrained smart-card coprocessors.
- **WHY:** Deterministic primality incurs high latency for negligible mathematical gain because hardware fault rates dominate false-prime probabilities below 2^-100.
- **PROOF:** AKS is significantly slower than Fermat + Miller-Rabin tuned to a 2^-100 error rate, which is already far below the probability of a hardware calculation error. ([source](https://crypto.stackexchange.com/a/79))

### `SEC-088` — rsa_key_generation (`PRIMARY`)
- **DON'T:** DO NOT select RSA primes p and q from a pre-generated list of prime numbers.
- **WHEN:** Implementing RSA key generation on systems tempted to avoid runtime primality testing overhead.
- **WHY:** Replacing random prime sampling with a fixed table collapses entropy to the list size, enabling trivial factorization by trial division or lookup.
- **PROOF:** Pre-generated prime lists make keys trivial to crack compared to generating random odd integers and testing candidates via primality checks (e.g., ~177 candidates for 512-bit primes). ([source](https://crypto.stackexchange.com/a/1971))

### `SEC-089` — rsa_parameters (`PRIMARY`)
- **DON'T:** DO NOT choose a small RSA public exponent such as e=3 (or non-standard e != 65537) when padding may be imperfect or non-standard.
- **WHEN:** Selecting RSA public exponent values in protocols, certificates, or legacy systems where padding hygiene is uncertain.
- **WHY:** Small e lowers the algebraic degree of encryption/verification and weakens resistance to padding-flaw exploits while breaking compatibility with hardware and standards expecting 65537.
- **PROOF:** Low exponents like e=3 amplify attacks against weak or naive padding (e.g., unpadded plaintext^e mod n), whereas e=65537=2^16+1 is prime, standard, and mitigates small-exponent weaknesses. ([source](https://crypto.stackexchange.com/a/3113))

### `SEC-090` — rsa_signatures (`PRIMARY`)
- **DON'T:** DO NOT sign raw messages directly with RSA without first hashing and padding the message.
- **WHEN:** Designing or implementing RSA digital signature schemes for arbitrary-length messages.
- **WHY:** Messages exceeding the modulus cannot be processed by modular exponentiation, and omitting cryptographic hashing and padding breaks message-size generality and signature security.
- **PROOF:** RSA operations cannot process messages longer than the modulus (e.g., >256 bytes for a 2048-bit key), and direct signing without padding exposes mathematical structure. ([source](https://crypto.stackexchange.com/a/9897))

### `SEC-091` — sandboxing_and_isolation (`PRIMARY`)
- **DON'T:** Do NOT deploy an unverified Software Fault Isolation (SFI) machine-code verifier as a sandbox boundary for untrusted native code.
- **WHEN:** When isolating untrusted machine-language software using an SFI verifier such as Lightweight Fault Isolation (LFI).
- **WHY:** The SFI verifier is the sole enforcement check ensuring accepted machine code stays in the safe instruction subset; a single soundness bug in the verifier permits untrusted code to read or write memory outside the dedicated sandbox region.
- **PROOF:** "Automated Formal Verification of a Software Fault Isolation System" notes that soundness bugs in an SFI verifier completely break the SFI security model and let sandboxed code read protected memory, motivating automated formal verification of the Lightweight Fault Isolation (LFI) verifier to prove accepted programs never read or write outside the designated sandbox region. ([source](http://arxiv.org/abs/2508.15898v1))

### `SEC-092` — security_logging (`PRIMARY`)
- **DON'T:** Do not rely solely on network, OS, web server, mail, or database logs for application security monitoring, and do not assume logs alone provide cryptographic non-repudiation.
- **WHEN:** Operating web applications or services that require attack detection, incident investigation, or forensic/non-repudiation evidence.
- **WHY:** Infrastructure logs lack application-layer event context required to detect or investigate application exploits, and standard application logs without cryptographic integrity controls depend on trust in the audited logging system rather than verifiable digital signatures.
- **PROOF:** OWASP Logging Cheat Sheet warns that infrastructure/web server logs (e.g., Extended Log File Format) lack application-specific data needed for incident investigation and attack detection, and notes non-repudiation is hard to achieve because log trustworthiness typically relies on auditing the logging party rather than digital signatures. ([source](https://github.com/OWASP/CheatSheetSeries/blob/master/cheatsheets/Logging_Cheat_Sheet.md))

### `SEC-093` — session_management (`PRIMARY`)
- **DON'T:** Do not protect session IDs or tokens less strictly than primary authentication factors.
- **WHEN:** Throughout the lifecycle of an authenticated user session.
- **WHY:** Possession of a valid session token grants equivalent authenticated authority regardless of how strong initial login factors were.
- **PROOF:** OWASP Session Management Cheat Sheet states an authenticated session ID is temporarily equivalent to the strongest authentication method (passwords, OTP, certificates, biometrics). ([source](https://github.com/OWASP/CheatSheetSeries/blob/master/cheatsheets/Session_Management_Cheat_Sheet.md))

### `SEC-094` — session_management (`PRIMARY`)
- **DON'T:** Do not assume web frameworks automatically bind session state to access control checks.
- **WHEN:** When implementing authorization over stateful HTTP sessions in web frameworks.
- **WHY:** Gaps in developer-implemented binding between session identity and authorization enforcement allow unauthorized privilege or data access.
- **PROOF:** OWASP Session Management Cheat Sheet warns frameworks do not enforce strict relationships between authentication, session management, and access control modules. ([source](https://github.com/OWASP/CheatSheetSeries/blob/master/cheatsheets/Session_Management_Cheat_Sheet.md))

### `SEC-095` — side_channel_compression (`PRIMARY`)
- **DON'T:** DO NOT compress secret data (such as HTTP cookies) together with attacker-influenced input before encrypting over a network.
- **WHEN:** Serving encrypted HTTP/TLS responses or requests containing both sensitive tokens/cookies and user-supplied or attacker-reflected strings.
- **WHY:** Lossless compression shrinks payloads more when attacker-controlled input matches secret substrings, leaking secret contents through encrypted packet length alone.
- **PROOF:** CRIME and BREACH exploit compression ratios as a side channel when secrets are compressed alongside browser-triggered requests observable by a network eavesdropper. ([source](https://crypto.stackexchange.com/a/75372))

### `SEC-097` — side_channel_timing (`PRIMARY`)
- **DON'T:** DO NOT compare passwords, tokens, or authentication values byte-by-byte with an early return on mismatch.
- **WHEN:** Implementing any secret comparison routine (passwords, MACs, API keys) accessible to local or network timing measurements.
- **WHY:** Execution time scales linearly with matching prefix length, collapsing an exponential secret search space into sequential linear character guesses.
- **PROOF:** Early-exit loops (if password[i] != input[i] return EFAIL) take longer for inputs sharing a longer correct prefix, allowing statistical or page-fault-amplified timing recovery byte by byte. ([source](https://crypto.stackexchange.com/a/75372))

### `SEC-098` — sql_injection (`PRIMARY`)
- **DON'T:** DO NOT embed untrusted user-supplied data directly into flat SQL command strings.
- **WHEN:** When constructing database queries from external or user-provided input.
- **WHY:** Because the SQL interpreter cannot distinguish executable instructions from passive data values inside a single command string, an attacker can include SQL syntax and comment/termination instructions that execute arbitrary actions and cause the parser to ignore the trailing intended query template.
- **PROOF:** "How can I explain SQL injection without technical jargon?" demonstrates via the warehouse-robot form analogy that mixing instructions and data in one stream lets input override the command and discard the remainder of the template. ([source](https://security.stackexchange.com/a/25710))

### `SEC-099` — sql_injection (`PRIMARY`)
- **DON'T:** Do not concatenate untrusted string data directly into SQL queries.
- **WHEN:** When constructing database queries incorporating dynamic data values.
- **WHY:** Untrusted strings merge into SQL syntax, allowing modification of query logic and unauthorized data access or commands.
- **PROOF:** OWASP SQL Injection Prevention Cheat Sheet marks string-concatenated Statement.executeQuery calls as unsafe and mandates parameterized PreparedStatement bindings. ([source](https://github.com/OWASP/CheatSheetSeries/blob/master/cheatsheets/SQL_Injection_Prevention_Cheat_Sheet.md))

### `SEC-100` — sql_injection (`PRIMARY`)
- **DON'T:** Do not omit SQL injection controls for internal or secondary data sources.
- **WHEN:** When building queries from LDAP entries, emails, external REST APIs, or stored database rows.
- **WHY:** Second-order or indirect untrusted inputs alter SQL syntax just like direct HTTP parameters when interpolated.
- **PROOF:** OWASP SQL Injection Prevention Cheat Sheet states controls apply equally to HTTP requests, LDAP, email, third-party APIs, and previously stored database values. ([source](https://github.com/OWASP/CheatSheetSeries/blob/master/cheatsheets/SQL_Injection_Prevention_Cheat_Sheet.md))

### `SEC-101` — sql_injection (`PRIMARY`)
- **DON'T:** Do not interpolate user-controlled values for SQL table names, column names, or sort directions.
- **WHEN:** When queries require dynamic identifiers or ordering that bind parameters cannot represent.
- **WHY:** Database placeholders only bind data values, so unvalidated structural identifiers can inject arbitrary SQL syntax.
- **PROOF:** OWASP SQL Injection Prevention Cheat Sheet requires fixed application-owned choices for dynamic table names, column names, and sort orders (ASC/DESC). ([source](https://github.com/OWASP/CheatSheetSeries/blob/master/cheatsheets/SQL_Injection_Prevention_Cheat_Sheet.md))

### `SEC-102` — sql_injection (`PRIMARY`)
- **DON'T:** Do not concatenate untrusted input into ORM query languages like JPQL or HQL.
- **WHEN:** When writing dynamic queries in ORM frameworks such as JPA or Hibernate.
- **WHY:** ORM query parsers interpret concatenated strings as query syntax, enabling query manipulation despite abstracting raw SQL.
- **PROOF:** OWASP SQL Injection Prevention Cheat Sheet warns JPA and Hibernate remain vulnerable to JPQL and HQL injection. ([source](https://github.com/OWASP/CheatSheetSeries/blob/master/cheatsheets/SQL_Injection_Prevention_Cheat_Sheet.md))

### `SEC-103` — ssrf (`PRIMARY`)
- **DON'T:** Do not allow non-HTTP protocols or dangerous URI schemes in server-side URL fetchers.
- **WHEN:** When an application fetches external resources, webhooks, or avatars from user-supplied URLs.
- **WHY:** Alternative protocols and URI schemes let attackers interact with local filesystems or internal non-HTTP services.
- **PROOF:** OWASP Server-Side Request Forgery Prevention Cheat Sheet warns SSRF extends beyond HTTP to FTP, SMB, SMTP, file://, phar://, gopher://, data://, and dict://. ([source](https://github.com/OWASP/CheatSheetSeries/blob/master/cheatsheets/Server_Side_Request_Forgery_Prevention_Cheat_Sheet.md))

### `SEC-104` — ssrf (`PRIMARY`)
- **DON'T:** Do not pass unvalidated URLs or user-influenced markup to server-side rendering engines or webhooks.
- **WHEN:** When rendering user-influenced HTML to PDF/images/video or invoking user-configured webhook callbacks.
- **WHY:** Server-side rendering engines and HTTP clients automatically resolve embedded URLs from inside the trusted internal network.
- **PROOF:** OWASP Server-Side Request Forgery Prevention Cheat Sheet identifies avatar URLs, HTML-to-PDF/media conversion, and custom webhooks as primary SSRF enablers. ([source](https://github.com/OWASP/CheatSheetSeries/blob/master/cheatsheets/Server_Side_Request_Forgery_Prevention_Cheat_Sheet.md))

### `SEC-105` — ssrf (`PRIMARY`)
- **DON'T:** Do not leave XML External Entity (XXE) processing enabled on XML parsers.
- **WHEN:** When parsing untrusted XML inputs on the server.
- **WHY:** External entity resolution forces the server to issue outbound network requests to attacker-specified destinations.
- **PROOF:** OWASP Server-Side Request Forgery Prevention Cheat Sheet states XXE vulnerabilities can be exploited to execute SSRF attacks. ([source](https://github.com/OWASP/CheatSheetSeries/blob/master/cheatsheets/Server_Side_Request_Forgery_Prevention_Cheat_Sheet.md))

### `SEC-106` — sybil_attacks_on_dp_fl (`PRIMARY`)
- **DON'T:** Do not rely on update-based Byzantine-robust aggregators such as Krum or Trimmed Mean alone to stop Sybil model poisoning in user-level Differential Privacy FL.
- **WHEN:** Operating user-level differential privacy federated learning (tested on MNIST and CIFAR-10) where Sybil adversaries control fake or colluding clients and tune local DP noise budgets (ε).
- **WHY:** Differential privacy perturbation masks individual client model updates, blinding update-inspection defenses like Krum and Trimmed Mean so Sybil attackers can manipulate local ε noise levels to bypass aggregation filters and slow convergence or induce divergence.
- **PROOF:** arXiv:2010.10572v1 ('Mitigating Sybil Attacks on Differential Privacy based Federated Learning') implemented Sybil attacks manipulating local DP privacy budget ε noise levels against Krum and Trimmed Mean on MNIST and CIFAR-10, successfully slowing global model convergence or causing divergence. ([source](http://arxiv.org/abs/2010.10572v1))

### `SEC-107` — symmetric_key_management (`PRIMARY`)
- **DON'T:** DO NOT rely on cipher speed differences (such as AES vs HMAC-SHA1) as a defense against brute-force attacks on symmetric keys.
- **WHEN:** Evaluating key-reuse or algorithm-selection threats in symmetric encryption and MAC systems.
- **WHY:** Algorithmic throughput differences cannot rescue low-entropy keys, while full-entropy 128-bit+ spaces already block brute force; focusing on primitive speed masks broken PRNGs or KDFs.
- **PROOF:** Properly generated 128-bit and 256-bit keys are infeasible to brute force regardless of primitive speed; if brute force is viable, the failure lies in upstream key generation, PRNG, or KDF. ([source](https://crypto.stackexchange.com/a/8086))

### `SEC-108` — tls_protocol_downgrade (`PRIMARY`)
- **DON'T:** Do not leave TLS version/cipher negotiation or application-layer TLS activation (such as SMTP STARTTLS) unprotected against in-band manipulation.
- **WHEN:** Deploying TLS or application-layer protocols (e.g., SMTP) that dynamically negotiate TLS usage, protocol versions, or cryptographic algorithms over an untrusted network.
- **WHY:** Attackers exploit vulnerabilities in the negotiation handshake to downgrade the session to weaker protocol versions or cryptographic algorithms, or strip TLS altogether when TLS activation itself is negotiated over an insecure application channel.
- **PROOF:** "What's in a Downgrade? A Taxonomy of Downgrade Attacks in the TLS Protocol and Application Protocols Using TLS" (arXiv:1809.05681v2) classifies 15 notable published downgrade attacks targeting TLS version/cryptographic algorithm negotiation and application-layer protocols like SMTP that negotiate TLS on top of an insecure channel. ([source](http://arxiv.org/abs/1809.05681v2))

### `SEC-109` — transient_execution_detection (`PRIMARY`)
- **DON'T:** Do NOT rely on detecting explicit EFLAGS-reset instruction sequences to catch or mitigate condition-flag timing channels on Intel CPUs.
- **WHEN:** Designing hardware or software heuristics to detect EFLAGS-based transient covert channels on Intel x86 CPUs.
- **WHY:** Because the attacker encodes secret data directly into the transient EFLAGS state change and measures the resulting Jcc timing slowdown without issuing manual EFLAGS initialization/reset instructions, reset-pattern signatures never fire.
- **PROOF:** In 'Timing the Transient Execution: A New Side-Channel Attack on Intel CPUs' (arXiv:2304.10877v1), the proposed transient EFLAGS-to-Jcc timing channel explicitly does not need to reset the EFLAGS register manually to an initial state prior to the attack, making it harder to detect or mitigate. ([source](http://arxiv.org/abs/2304.10877v1))

### `SEC-110` — transient_execution_non_cache_channels (`PRIMARY`)
- **DON'T:** Do NOT rely on cache-partitioning, cache-flushing, or cache-monitoring defenses to block Meltdown-style transient-execution exfiltration on Intel CPUs.
- **WHEN:** Defending Intel x86 processors (demonstrated on Core i7-6700, i7-7700, and i9-10980XE) against transient-execution data leakage using cache-centric mitigations.
- **WHY:** Transient execution alters the EFLAGS register, creating a measurable execution-time slowdown on subsequent Jcc (jump on condition code) instructions that encodes and leaks secret data entirely inside the execution core without utilizing the cache hierarchy.
- **PROOF:** In 'Timing the Transient Execution: A New Side-Channel Attack on Intel CPUs' (arXiv:2304.10877v1), the authors demonstrate an EFLAGS-to-Jcc timing side channel on Intel Core i7-6700, i7-7700, and i9-10980XE CPUs and pair it with Meltdown on the i7-6700 and i7-7700 to achieve a 100% leaking success rate without touching the cache system. ([source](http://arxiv.org/abs/2304.10877v1))

### `SEC-111` — transient_window_bandwidth (`PRIMARY`)
- **DON'T:** Do NOT bound transient-execution leakage threat models or speculation-window budgets at <= 3 bytes per transient window.
- **WHEN:** Assessing the maximum secret extraction capacity of Spectre-like transient-execution windows when designing speculative execution defenses.
- **WHY:** Higher-density microarchitectural encodings such as Stream+Reload extract 7.83 bytes on average inside a single transient window, invalidating risk estimates or mitigations predicated on a ~3-byte per-window ceiling.
- **PROOF:** In 'Osiris: Automated Discovery of Microarchitectural Side Channels' (arXiv:2106.03470v1), the Stream+Reload covert channel for transient-execution attacks leaks an average of 7.83 bytes within a single transient window, more than doubling the prior state-of-the-art limit of up to 3 bytes. ([source](http://arxiv.org/abs/2106.03470v1))

### `SEC-113` — trusted_execution_side_channels (`PRIMARY`)
- **DON'T:** Do NOT treat hardware security modules (HSMs) or trusted execution environments (TEEs) as side-channel-free or trust-free privacy guarantees for outsourced SQL databases.
- **WHEN:** Outsourced encrypted SQL database architectures (such as TrustedDB) that delegate query processing over sensitive records to an HSM or TEE on an untrusted host.
- **WHY:** Because query execution occurs in plaintext inside the hardware enclave/module rather than purely under encryption, the database inherits the hardware vendor trust assumptions and remains exposed to physical and microarchitectural side-channel leakage.
- **PROOF:** "FHE-SQL: Fully Homomorphic Encrypted SQL Database" explicitly distinguishes end-to-end FHE execution from trusted-hardware databases such as TrustedDB, noting that TrustedDB depends on an HSM and therefore inherits its trust assumptions and side-channel vulnerabilities. ([source](http://arxiv.org/abs/2510.15413v1))

### `SEC-114` — uninitialized_heap_exposure (`PRIMARY`)
- **DON'T:** Do not return or expose a `Buffer` created via an uninitialized allocation (such as `new Buffer(number)`) to callers without overwriting its entire byte range first.
- **WHEN:** When allocating fixed-size Node.js buffers via uninitialized `Buffer` APIs in request/response or protocol handlers.
- **WHY:** Uninitialized `Buffer` memory is not zero-filled on allocation and preserves arbitrary prior process heap contents (including keys, credentials, or other users' data), leaking them directly over the wire if partially written or read before full overwrite.
- **PROOF:** GitHub issue nodejs/node#4660 explicitly warns that passing a `Number` to `Buffer` returns an uninitialized block of memory of the requested `size` and that you must overwrite its contents before returning it to the user, or use safe zeroed allocation (`Buffer.alloc(size)`). ([source](https://github.com/nodejs/node/issues/4660))

### `SEC-115` — verifiable_homomorphic_encryption (`PRIMARY`)
- **DON'T:** Do NOT deploy the vADDG Verifiable Oblivious PRF scheme (Albrecht et al., Eurocrypt) with its proposed 80-bit security parameters assuming 80-bit forgery resistance.
- **WHEN:** Verifiable Oblivious PRF deployments using vADDG (which embeds secret verification metadata inside HE ciphertexts) configured with the paper's 80-bit parameter set.
- **WHY:** An attacker exploits the underlying homomorphic operations and the secret-embedding structure in ciphertexts to forge valid verification outputs with far less work than the claimed 2^80 bound, collapsing effective security below 10 bits.
- **PROOF:** "Cryptanalysis on Lightweight Verifiable Homomorphic Encryption" presents a concrete forgery attack against the Eurocrypt vADDG scheme showing that its proposed 80-bit security parameters yield less than 10 bits of concrete security. ([source](http://arxiv.org/abs/2502.12628v3))

### `SEC-116` — verifiable_homomorphic_encryption (`PRIMARY`)
- **DON'T:** Do NOT use Replication Encoding (REP) or Polynomial Encoding (PE) lightweight Verifiable Homomorphic Encryption (Chatel et al., CCS) to verify outsourced Fully Homomorphic Encryption (FHE) evaluations.
- **WHEN:** Outsourced FHE computation where a client embeds secret verification information into input ciphertexts `ct` via REP or PE and checks the server-returned `f(ct)`.
- **WHY:** A malicious server can exploit the encryption scheme's homomorphic properties to retrieve the embedded secret verification information in encrypted form from the input ciphertexts and use it to modify the output ciphertext undetectably in linear time with probability 1.
- **PROOF:** "Cryptanalysis on Lightweight Verifiable Homomorphic Encryption" demonstrates an attack on both REP and PE schemes that succeeds with probability 1 in linear time complexity when instantiated with FHE. ([source](http://arxiv.org/abs/2502.12628v3))

### `SEC-117` — verifiable_homomorphic_encryption (`PRIMARY`)
- **DON'T:** Do NOT assume that embedding secret verification values inside HE input ciphertexts prevents an untrusted server from substituting an unauthorized evaluation function `f'`.
- **WHEN:** Outsourced VHE protocols whose integrity check relies on secret values embedded within ciphertexts to authenticate that the server evaluated function `f`.
- **WHY:** Because the verification relies on algebraic properties of the secret embedding, an adversary can craft an altered function `f'` whose output remains consistent on the secret verification components while altering the actual computed payload without triggering rejection.
- **PROOF:** "Cryptanalysis on Lightweight Verifiable Homomorphic Encryption" demonstrates a second attack vector against secret-embedding VHE schemes (REP, PE, vADDG) that exploits the embedding structure to replace `f` with a tampered `f'` that still satisfies verification on the input values. ([source](http://arxiv.org/abs/2502.12628v3))

### `SEC-118` — vfl_cross_org_gradient_exchange (`PRIMARY`)
- **DON'T:** Do not deploy standard Vertical Federated Learning pipelines across organizations with raw inter-participant gradient exchange and no explicit cryptographic privacy layer.
- **WHEN:** Sharing gradients across separate organizations in Vertical Federated Learning where individual records are partitioned across parties.
- **WHY:** Standard VFL protocols exchange raw gradients between organizations without privacy safeguards, directly exposing sensitive partitioned record attributes to privacy leakage across participants.
- **PROOF:** arXiv:2305.11236v1 ('Efficient Vertical Federated Learning with Secure Aggregation') highlights that existing VFL solutions for cross-organization problems (like financial fraud and disease detection) exchange gradients while rarely considering privacy/security, exposing participants to privacy leakage unless secured via Secure Aggregation. ([source](http://arxiv.org/abs/2305.11236v1))

### `SEC-119` — vulnerability_discovery (`PRIMARY`)
- **DON'T:** Do NOT rely solely on blackbox seed-mutating fuzzing to uncover vulnerabilities behind deep, tightly constrained branch predicates.
- **WHEN:** When generating test cases or hunting vulnerabilities in large programs whose functions are guarded by specific conditional input checks.
- **WHY:** Blackbox seed mutation struggles to stumble upon diverse, exact values needed to satisfy complex branch predicates, leaving deep functions and their vulnerabilities unreached without directed symbolic execution.
- **PROOF:** Across nine large open-source programs in "Improving Function Coverage with Munch: A Hybrid Fuzzing and Directed Symbolic Execution Approach", blackbox fuzzing alone achieved lower in-depth function coverage than hybridizing fuzzing with directed symbolic execution. ([source](http://arxiv.org/abs/1711.09362v2))

### `SEC-120` — web3_frontend_xss_metadata (`PRIMARY`)
- **DON'T:** NEVER render ERC-20 token name or metadata strings as unsanitized HTML or JavaScript in a dApp frontend.
- **WHEN:** Displaying user-supplied or arbitrary on-chain ERC-20 token metadata in web wallets or DEX frontends.
- **WHY:** Attackers embed executable JavaScript inside a token's name attribute; rendering it unescaped triggers code injection in the browser context and enables private key exfiltration.
- **PROOF:** Malicious tokens injected JavaScript in the token name attribute to steal private keys from EtherDelta users in the wild. ([source](https://github.com/d-xo/weird-erc20))

### `SEC-121` — web_authentication (`PRIMARY`)
- **DON'T:** DO NOT rely on HTTPS to protect HTTP Basic Auth passwords past TLS termination or across repeated API calls.
- **WHEN:** When exposing APIs over TLS behind webservers, internal routing layers, or request logging.
- **WHY:** Basic Auth transmits the password in trivially reversible base64 on every single request (maximizing the exposure window), and TLS encryption terminates at the edge webserver—leaving the plaintext password visible to internal routing hops and server logs on every request.
- **PROOF:** "Is BASIC-Auth secure if done over HTTPS?" states that Basic Auth sends base64 passwords repeatedly on every request and that SSL only protects traffic until the webserver, exposing plaintext passwords to internal routing and server logging. ([source](https://security.stackexchange.com/a/990))

### `SEC-122` — wifi_frame_size_side_channel (`PRIMARY`)
- **DON'T:** Do not rely on WEP, WPA2, or WPA3 Wi-Fi link-layer encryption to prevent off-path attackers from detecting and hijacking victim TCP connections unless frame sizes are mitigated.
- **WHEN:** Clients communicate over encrypted Wi-Fi networks (WEP/WPA2/WPA3) where an off-path attacker can observe wireless frame sizes.
- **WHY:** TCP receivers emit response packets (such as ACK and RST) of varying lengths, and Wi-Fi encryption preserves consistent, distinguishable encrypted frame sizes, leaking connection state to off-path observers for TCP hijacking.
- **PROOF:** In "Off-Path TCP Hijacking in Wi-Fi Networks: A Packet-Size Side Channel Attack", none of 30 tested wireless routers from 9 vendors prevented the attack, which terminated an SSH session in 19 seconds, injected malicious web traffic in 28 seconds, and succeeded in 75 of 80 (93.75%) real-world Wi-Fi networks. ([source](http://arxiv.org/abs/2402.12716v5))

### `SEC-123` — xss (`PRIMARY`)
- **DON'T:** Do not pass unsanitized data to web framework DOM escape hatches.
- **WHEN:** When bypassing framework auto-escaping to render raw HTML or manipulate the DOM directly.
- **WHY:** Escape hatches disable framework auto-escaping, causing browsers to interpret untrusted content as executable script or markup.
- **PROOF:** OWASP Cross Site Scripting Prevention Cheat Sheet flags React dangerouslySetInnerHTML, Angular bypassSecurityTrustAs*, Lit unsafeHTML, and Polymer inner-h-t-m-l/htmlLiteral as XSS risks without sanitization. ([source](https://github.com/OWASP/CheatSheetSeries/blob/master/cheatsheets/Cross_Site_Scripting_Prevention_Cheat_Sheet.md))

### `SEC-124` — xss (`PRIMARY`)
- **DON'T:** Do not rely solely on framework URL blocking instead of application-specific URL validation.
- **WHEN:** When rendering user-supplied URLs in links or media attributes within modern frameworks.
- **WHY:** Framework defaults do not cover all dangerous schemes or application-specific URI contexts, leaving injection gaps.
- **PROOF:** OWASP Cross Site Scripting Prevention Cheat Sheet notes React 19 blocking javascript: URLs in src/href does not replace application-specific URL validation. ([source](https://github.com/OWASP/CheatSheetSeries/blob/master/cheatsheets/Cross_Site_Scripting_Prevention_Cheat_Sheet.md))

### `SEC-125` — xss (`PRIMARY`)
- **DON'T:** Do not rely on a single XSS defense or skip protection for stored and third-party data.
- **WHEN:** When rendering form inputs, URL parameters, stored user content, or third-party service responses.
- **WHY:** Context-specific browser parsing bypasses single-layer defenses, allowing unencoded untrusted inputs to execute in client contexts.
- **PROOF:** OWASP Cross Site Scripting Prevention Cheat Sheet states no single technique solves XSS and defines stored user data and external service responses as untrusted. ([source](https://github.com/OWASP/CheatSheetSeries/blob/master/cheatsheets/Cross_Site_Scripting_Prevention_Cheat_Sheet.md))

### `SEC-138` — http_cookie_httponly_omission (`PRIMARY`)
- **DON'T:** NEVER set authentication or session cookies via Set-Cookie headers or client-side JavaScript without the HttpOnly attribute.
- **WHEN:** Issuing or updating any browser cookie carrying session IDs or sensitive authentication state in web applications or servers.
- **WHY:** Omitting HttpOnly leaves the cookie readable from client-side scripts, letting any script execution read the session token and assume the user's identity.
- **PROOF:** CWE-1004; CVE-2024-47833 (Python ML library session cookies), CVE-2022-24045 (client-side JS room automation cookie), CVE-2014-3852 (Python CMS Set-Cookie) ([source](https://cwe.mitre.org/data/definitions/1004.html))

### `SEC-139` — homoglyph_identifier_spoofing (`PRIMARY`)
- **DON'T:** DO NOT display unnormalized usernames or URLs containing homoglyphs or rely on ASCII-only denylists for delimiter characters.
- **WHEN:** Rendering user-controlled domains, URLs, or account names in UIs/logs or filtering path/query delimiters in URLs.
- **WHY:** Visually indistinguishable glyphs deceive users into trusting lookalike domains, obscure attacker identities in audit logs, and bypass ASCII delimiter denylists.
- **PROOF:** CWE-1007; CVE-2013-7236 (web forum username impersonation), CVE-2012-0584 (browser URL character restriction), CVE-2009-0652 (missing homoglyphs for "/" and "?") ([source](https://cwe.mitre.org/data/definitions/1007.html))

### `SEC-140` — ui_frame_clickjacking (`PRIMARY`)
- **DON'T:** NEVER serve state-changing or sensitive web UIs without framing restrictions across untrusted origins or external UI layers.
- **WHEN:** Rendering authenticated web interfaces, embedded HTML previews, or administrative consoles capable of modifying user or security settings.
- **WHY:** Unrestricted cross-origin framing lets attackers overlay masked UI layers that trick users into triggering unintended privileged actions while interacting with a decoy surface.
- **PROOF:** CWE-1021; CVE-2017-7440 (desktop email preview clickjacking), CVE-2017-5697 (firmware web UI), CVE-2017-4015 (DLP product response header) ([source](https://cwe.mitre.org/data/definitions/1021.html))

### `SEC-141` — tabnabbing_window_opener (`PRIMARY`)
- **DON'T:** DO NOT render external links that open in a new browsing context without rel="noopener noreferrer" isolation.
- **WHEN:** Generating hyperlinks from a web application to untrusted third-party URLs opened in a separate window or tab.
- **WHY:** Retaining cross-origin window.opener access lets scripts on the destination page mutate the background opener's location property to silently redirect users to phishing pages.
- **PROOF:** CWE-1022; CVE-2022-4927 (library software missing rel: "noopener noreferrer" allowing tabnabbing) ([source](https://cwe.mitre.org/data/definitions/1022.html))

### `SEC-142` — incomplete_security_comparison (`PRIMARY`)
- **DON'T:** NEVER implement access-control or URL-scheme filters using partial string prefixes or incomplete protocol denylists.
- **WHEN:** Validating file paths against restricted directories or filtering remote-inclusion URLs by scheme or prefix.
- **WHY:** Omitting sibling comparison factors lets unlisted protocols or lookalike directory prefixes satisfy the partial check and bypass authorization boundaries.
- **PROOF:** CWE-1023; CVE-2005-2782 (PHP RFI filtering http/https but omitting ftp), CVE-2014-6394 (partial string comparison with public directory) ([source](https://cwe.mitre.org/data/definitions/1023.html))

### `SEC-143` — compiler_speculative_optimization_elision (`PRIMARY`)
- **DON'T:** NEVER rely on undefined-behavior-dependent integer overflow checks or unguarded branches across optimizing compilers and speculative CPUs.
- **WHEN:** Writing security bounds/overflow checks in C/C++ or guarding secret memory reads behind conditional access checks on speculative processors.
- **WHY:** Optimizing compilers lawfully elide checks predicated on signed overflow UB, while speculative CPU execution bypasses branch-predicted guards to leak secrets via cache state.
- **PROOF:** CWE-1038; CVE-2017-5715 (Spectre speculative execution cache side-channel), CVE-2008-1685 (C compiler removing signed integer overflow checks) ([source](https://cwe.mitre.org/data/definitions/1038.html))

### `SEC-144` — ml_adversarial_auth_bypass (`PRIMARY`)
- **DON'T:** NEVER use unhardened machine-learning classifiers as sole security gates without adversarial input detection or fallback verification.
- **WHEN:** Deploying ML recognition models for biometric authentication, content moderation, or automated security-decision pipelines.
- **WHY:** Small adversarial input perturbations flip model classifications to grant unauthorized access, while classification outputs can also leak training data properties.
- **PROOF:** CWE-1039; CVE-2025-26644 (biometric authentication bypassed via adversarial input perturbations) ([source](https://cwe.mitre.org/data/definitions/1039.html))

### `SEC-145` — sync_remote_call_no_timeout (`PRIMARY`)
- **DON'T:** NEVER issue synchronous outbound network requests without explicit bounded connection and read timeouts.
- **WHEN:** Calling external HTTP endpoints or remote services from request-handling paths reachable by untrusted callers.
- **WHY:** An unresponsive or attacker-controlled remote host stalls the synchronous caller indefinitely, exhausting request workers and causing denial of service.
- **PROOF:** CWE-1088; CVE-2024-8062 (API endpoint HEAD request without timeout), CVE-2024-8061 (AI dev product external requests hanging server) ([source](https://cwe.mitre.org/data/definitions/1088.html))

### `SEC-146` — abi_type_size_mismatch (`PRIMARY`)
- **DON'T:** DO NOT share binary interfaces or compile-time struct layouts across units with inconsistent machine-dependent type sizes such as off_t.
- **WHEN:** Building cross-platform C/C++ runtimes or linking translation units with differing feature macros or architecture word sizes.
- **WHY:** Inconsistent sizes for machine-dependent types like off_t desynchronize struct offsets across compiled objects, causing out-of-bounds memory reads/writes and crashes.
- **PROOF:** CWE-1102; CVE-2025-47153 (JavaScript runtime build mismatch on off_t sizes causing out-of-bounds access and segfault) ([source](https://cwe.mitre.org/data/definitions/1102.html))

### `SEC-147` — multi_purpose_variable_aliasing (`PRIMARY`)
- **DON'T:** DO NOT reuse the same variable for distinct state-tracking or control-flow roles within a security-sensitive function.
- **WHEN:** Managing object lifetimes, return statuses, or authorization decisions inside complex low-level or protocol-handling functions.
- **WHY:** Overloading one variable across unrelated tasks couples their lifecycles and hides state transitions, causing stale values to trigger wrong access decisions or expired pointer dereferences.
- **PROOF:** CWE-1109; CVE-2023-26463 (IPSec VPN multi-purpose variable reuse leading to CWE-284 access control failure and CWE-825 expired pointer dereference) ([source](https://cwe.mitre.org/data/definitions/1109.html))

### `SEC-148` — misleading_indentation_control_flow (`PRIMARY`)
- **DON'T:** NEVER write unbraced conditional statements or rely on indentation to convey control-flow scope in security checks.
- **WHEN:** Authoring C-family conditional branches around cryptographic verification, error handling, or authentication enforcement.
- **WHY:** Misleading indentation makes unconditional statements appear guarded by the preceding branch during audit, allowing unintended early jumps to skip validation while returning stale status codes.
- **PROOF:** CWE-1114; CVE-2014-1266 (Apple SSL "goto fail" unbraced duplicate goto masked by indentation, bypassing certificate validation) ([source](https://cwe.mitre.org/data/definitions/1114.html))

### `SEC-149` — http_crlf_header_splitting (`PRIMARY`)
- **DON'T:** NEVER pass unneutralized CR/LF sequences into HTTP headers or match Transfer-Encoding via naive substring checks.
- **WHEN:** Constructing outgoing HTTP header names, header values, status reasons, or URIs from external input or proxying framing headers.
- **WHY:** Raw CR/LF bytes terminate the header section prematurely and inject attacker-controlled headers, bodies, or second messages, enabling request/response splitting and cache poisoning.
- **PROOF:** CWE-113; CVE-2020-15811 (proxy substring check on Transfer-Encoding enabling request splitting and cache poisoning), CVE-2021-41084, CVE-2018-12116 ([source](https://cwe.mitre.org/data/definitions/113.html))

### `SEC-150` — context_specific_output_escaping (`PRIMARY`)
- **DON'T:** NEVER serialize untrusted data into LDAP queries, shell commands, or HTML without context-specific escaping and explicit charset headers.
- **WHEN:** Constructing structured downstream protocol messages, OS commands, or browser-rendered responses incorporating external input.
- **WHY:** Unescaped metacharacters or ambiguous character encodings let receivers reinterpret data payloads as control directives, executing injected commands or scripts across component boundaries.
- **PROOF:** CWE-116; CVE-2021-41232 (Go auth LDAP injection), CVE-2008-4636 (backup filename shell command injection), CVE-2008-0769 (missing HTML charset XSS) ([source](https://cwe.mitre.org/data/definitions/116.html))

### `SEC-151` — log_crlf_forged_entries (`PRIMARY`)
- **DON'T:** NEVER write untrusted input verbatim into log files without neutralizing raw and encoded newline/carriage-return sequences.
- **WHEN:** Logging user-supplied URLs, headers, or request parameters to line-delimited text logs or automated log-ingestion pipelines.
- **WHY:** Unescaped CRLF or encoded %0a bytes split single log lines into forged entries with spoofed timestamps or inject payloads that corrupt automated log parsers.
- **PROOF:** CWE-117; CVE-2020-36567 (Go HTTP framework log injection via %0a), CVE-2006-4624 (fake log entry and timestamp injection via CRLF) ([source](https://cwe.mitre.org/data/definitions/117.html))

### `SEC-152` — graphql_lexer_token_limit (`PRIMARY`)
- **DON'T:** NEVER defer maximum token count enforcement until after lexical analysis in a query parser.
- **WHEN:** When parsing untrusted client queries in GraphQL or structured-query servers before execution.
- **WHY:** Allowing the lexer to tokenize an unbounded input stream before enforcing limits lets attackers trigger worst-case CPU consumption and denial of service.
- **PROOF:** CWE-1176 / CVE-2022-37734: Java-based GraphQL server lexer fails to enforce maximum token count early enough, enabling excessive CPU consumption. ([source](https://cwe.mitre.org/data/definitions/1176.html))

### `SEC-153` — soc_bmc_ahb_bridge_isolation (`PRIMARY`)
- **DON'T:** NEVER expose unauthenticated SoC bus bridges between untrusted host domains and BMC physical memory.
- **WHEN:** When designing System-on-a-Chip interconnects linking host processors or network interfaces to a Baseboard Management Controller.
- **WHY:** Shared AHB bridges lacking access isolation permit untrusted host agents to read or modify the BMC's physical address space and bypass protection boundaries.
- **PROOF:** CWE-1189 / CVE-2019-6260: BMC exposes unauthenticated AHB bridges allowing arbitrary physical address space read/write from the host; CVE-2020-8698. ([source](https://cwe.mitre.org/data/definitions/1189.html))

### `SEC-154` — multi_object_session_auth_granularity (`PRIMARY`)
- **DON'T:** NEVER validate session authorization on only a single resource when a request or workflow spans multiple resources.
- **WHEN:** When implementing access control checks across multi-form applications or multi-object OS resource sets.
- **WHY:** Coarse authorization that verifies only one object's state leaves sibling objects or files with overly permissive access, enabling authentication bypass or unauthorized reads.
- **PROOF:** CWE-1220 / CVE-2022-24985 (form hosting site checks session auth for one form only) and CVE-2021-36934 (overly permissive OS ACLs on password-related system files). ([source](https://cwe.mitre.org/data/definitions/1220.html))

### `SEC-155` — csv_export_formula_neutralization (`PRIMARY`)
- **DON'T:** NEVER export unescaped user-supplied text fields directly into CSV cells consumed by spreadsheet software.
- **WHEN:** When persisting form submissions, contact details, or user names into downloadable CSV reports.
- **WHY:** Spreadsheet applications interpret unneutralized leading formula syntax as executable commands, leading to application data exfiltration or unauthorized command execution.
- **PROOF:** CWE-1236 / CVE-2019-12134 (contact form CSV injection), CVE-2019-4521 (cloud management command execution via CSV), and CVE-2019-17661 (CMS name field CSV injection). ([source](https://cwe.mitre.org/data/definitions/1236.html))

### `SEC-156` — boot_lifecycle_jtag_lockdown (`PRIMARY`)
- **DON'T:** NEVER rely on post-ROM firmware initialization to disable physical debug interfaces such as JTAG.
- **WHEN:** During early SoC power-on and pre-ROM boot stages before secure-boot verification completes.
- **WHY:** If JTAG remains accessible prior to ROM execution, an attacker with debug access can inspect or alter internal state and modify the boot flow to bypass secure boot.
- **PROOF:** CWE-1244 / CVE-2019-18827: JTAG is disabled only after ROM code execution, leaving a pre-ROM window that permits full system access and secure-boot bypass. ([source](https://cwe.mitre.org/data/definitions/1244.html))

### `SEC-157` — constant_time_secret_comparison (`PRIMARY`)
- **DON'T:** NEVER compare HMAC signatures, tokens, or passwords using short-circuiting string equality functions.
- **WHEN:** When verifying cryptographic MACs, authentication tokens, or password hashes against stored secrets.
- **WHY:** Byte-by-byte comparisons that return on the first mismatch create measurable response-time variations that enable remote timing side-channel brute-forcing.
- **PROOF:** CWE-1254 / CVE-2019-10071 (HMAC compared with Java String.equals()), CVE-2014-0984 (router password check exits on first wrong char), and CVE-2019-10482. ([source](https://cwe.mitre.org/data/definitions/1254.html))

### `SEC-158` — reentrant_destructor_callback_uaf (`PRIMARY`)
- **DON'T:** NEVER allow user-controlled callbacks, destructors, or error handlers to re-enter reference-counted or stateful objects mid-operation.
- **WHEN:** When executing untrusted scripts in engines or parsers that invoke destructors, property setters, or DOM event handlers during object mutation.
- **WHY:** Nested re-entrant calls can mutate assumptions held by the outer frame or trigger duplicate reference-release calls, causing premature deallocation and use-after-free.
- **PROOF:** CWE-1265 / CVE-2018-8174 ("Double Kill" in VBScript via Class_Terminate/setter re-entrance causing spurious Release and UAF) and CVE-2014-1772 (onerror CDOMRange re-entrance). ([source](https://cwe.mitre.org/data/definitions/1265.html))

### `SEC-159` — production_manufacturing_mode_lock (`PRIMARY`)
- **DON'T:** NEVER ship firmware or hardware platforms with factory manufacturing or diagnostic boot modes still enabled.
- **WHEN:** Before releasing embedded controllers, PLCs, or platform chipsets from manufacturing to production.
- **WHY:** Unrevoked manufacturing modes expose privileged diagnostic interfaces over physical buses such as UART during boot, bypassing production access controls.
- **PROOF:** CWE-1269 / CVE-2019-13945 (SIMATIC S7-1200/S7-200 SMART manufacturing access mode via boot UART) and CVE-2018-4251 (Intel-based laptops shipped in Manufacturing Mode). ([source](https://cwe.mitre.org/data/definitions/1269.html))

### `SEC-160` — sensitive_cookie_samesite_flag (`PRIMARY`)
- **DON'T:** NEVER set sensitive authentication or session cookies from client-side scripts without an explicit restrictive SameSite attribute.
- **WHEN:** When creating or updating security-sensitive browser cookies in web applications.
- **WHY:** Omitting or misconfiguring the SameSite attribute permits cross-site transmission or exposure of sensitive cookies, enabling cross-site data modification or leakage.
- **PROOF:** CWE-1275 / CVE-2022-24045: Room automation web application sets a sensitive cookie via client-side JavaScript without the SameSite attribute. ([source](https://cwe.mitre.org/data/definitions/1275.html))

### `SEC-161` — unbounded_quantity_integer_overflow (`PRIMARY`)
- **DON'T:** NEVER use untrusted size, length, or count inputs in allocation arithmetic without checking both sign and upper bounds.
- **WHEN:** When sizing buffers, processing financial amounts, or allocating structures from user-controlled quantities.
- **WHY:** Unchecked negative or oversized quantities can wrap integer calculations into undersized allocations or invert balance arithmetic, causing heap overflows or OOM.
- **PROOF:** CWE-1284 / CVE-2025-46687 (missing length check -> integer overflow -> heap buffer overflow), CVE-2025-4037 (negative deposit/withdrawal), and CVE-2019-19911 (excessive image bands). ([source](https://cwe.mitre.org/data/definitions/1284.html))

### `SEC-162` — ip_syntax_ssrf_parser_differential (`PRIMARY`)
- **DON'T:** NEVER validate IP addresses using partial syntax checks that accept non-canonical octal or hexadecimal notations.
- **WHEN:** When enforcing SSRF allowlists or blocklists on user-supplied hostnames or IP strings before network requests.
- **WHY:** If the validator assumes decimal syntax while the downstream resolver accepts alternate radix encodings, attackers can smuggle restricted addresses past SSRF filters.
- **PROOF:** CWE-1286 / CVE-2016-4029: Improper decimal IP syntax validation permits octal or hexadecimal IP parsing, bypassing SSRF protection. ([source](https://cwe.mitre.org/data/definitions/1286.html))

### `SEC-163` — unvalidated_digest_path_traversal (`PRIMARY`)
- **DON'T:** NEVER interpolate untrusted cryptographic digest or identifier strings into filesystem paths without strict format-type verification.
- **WHEN:** When ingesting artifact digests or record IDs from untrusted registries, external APIs, or client parameters.
- **WHY:** Failing to enforce the expected digest or numeric type allows path-traversal segments or query syntax to be interpreted by the underlying filesystem or database.
- **PROOF:** CWE-1287 / CVE-2024-37032 (Probllama: LLM management tool fails to validate digest format from untrusted registry, enabling relative path traversal) and CVE-2008-2223. ([source](https://cwe.mitre.org/data/definitions/1287.html))

### `SEC-164` — packet_header_consistency_check (`PRIMARY`)
- **DON'T:** NEVER trust internal length, offset, or range fields in composite inputs without verifying consistency against actual payload bounds.
- **WHEN:** When parsing network packets, binary containers, or structured records containing interdependent start, end, offset, or size fields.
- **WHY:** Inconsistent size or offset metadata relative to actual packet bounds causes parsers to read past buffer limits, invert ranges, or crash the process.
- **PROOF:** CWE-1288 / CVE-2006-3790 (size field inconsistent with packet size causes buffer over-read), CVE-2008-4114 (offset inconsistency crash), and CVE-2018-16733 (start/end block order). ([source](https://cwe.mitre.org/data/definitions/1288.html))

### `SEC-165` — equivalence_canonicalization_bypass (`PRIMARY`)
- **DON'T:** NEVER perform case-sensitive or uncanonicalized security comparisons on identifiers interpreted permissively downstream.
- **WHEN:** When validating HTTP Host headers, redirect URLs, HTML tags, or file extensions before downstream routing or browser rendering.
- **WHY:** Downstream parsers normalize case or encoded whitespace, so naive pre-normalization checks can be bypassed to defeat host authorization, upload filters, or redirect guards.
- **PROOF:** CWE-1289 / CVE-2021-39155 (case-sensitive HTTP Host header auth bypass), CVE-2020-11053 (HTML-encoded whitespace open redirect), and CVE-2005-0269 (lowercase-only extension check). ([source](https://cwe.mitre.org/data/definitions/1289.html))

### `SEC-166` — signed_array_index_bounds_check (`PRIMARY`)
- **DON'T:** NEVER index into an array with a signed or untrusted integer using only an upper-bound check.
- **WHEN:** When computing array offsets from network packets, protocol arguments, or signed arithmetic in C/C++ or native code.
- **WHY:** Signedness errors or missing lower-bound checks let negative indices pass upper-bound comparisons, causing out-of-bounds memory reads, writes, or crashes.
- **PROOF:** CWE-129 / CVE-2003-0721 (integer signedness error yields negative array index), CVE-2001-1009 (negative index in POP LIST), and CVE-2005-0369 (large packet ID as array index). ([source](https://cwe.mitre.org/data/definitions/129.html))

### `SEC-167` — debug_log_memory_address_leak (`PRIMARY`)
- **DON'T:** NEVER emit raw memory pointers, transaction addresses, or internal cryptographic state in accessible debug messages.
- **WHEN:** When logging diagnostics in kernels, processors, DRM modules, or TLS SDKs reachable by untrusted users.
- **WHY:** Exposing memory addresses in debug output defeats address space layout randomization (ASLR) and leaks sensitive system layout to local or unprivileged attackers.
- **PROOF:** CWE-1295 / CVE-2021-25476 (mobile DRM leaks pointer info simplifying ASLR bypass), CVE-2020-24491 (processor debug message leaks memory transaction addresses), and CVE-2022-34364. ([source](https://cwe.mitre.org/data/definitions/1295.html))

### `SEC-168` — msg_length_field_validation (`PRIMARY`)
- **DON'T:** NEVER allocate or copy using a message length field without verifying it against actual received bytes and positive bounds.
- **WHEN:** Parsing framed network messages, HTTP Content-Length headers, or binary protocol packets.
- **WHY:** Unchecked or zero/negative declared lengths bypass bounds checks or trigger out-of-bounds reads and heap exhaustion.
- **PROOF:** CWE-130; CVE-2014-0160 (Heartbleed OOB key leak), CVE-2009-2299 (WAF memory exhaustion), CVE-2001-0825 (length <= 0 overflow) ([source](https://cwe.mitre.org/data/definitions/130.html))

### `SEC-169` — hardware_physical_side_channels (`PRIMARY`)
- **DON'T:** NEVER vary power draw, EM emissions, or display pixel counts in proportion to secret values on hardware devices.
- **WHEN:** Implementing cryptographic operations or secret PIN/password UI on hardware wallets and microcontrollers.
- **WHY:** Observable variations in USB current or electromagnetic radiation leak private keys and displayed secrets to physical measurement.
- **PROOF:** CWE-1300; CVE-2019-14353 (USB power vs pixel count leaks wallet PIN), CVE-2021-3011 (EM private key extraction), CVE-2022-35888 ([source](https://cwe.mitre.org/data/definitions/1300.html))

### `SEC-170` — js_prototype_pollution (`PRIMARY`)
- **DON'T:** NEVER recursively merge or assign keys from untrusted input onto JavaScript objects without blocking prototype-chain keys.
- **WHEN:** Deep-merging JSON payloads, setting nested defaults, or copying attributes in JavaScript runtimes.
- **WHY:** Writing __proto__, constructor, or prototype mutates Object.prototype globally, altering logic or crashing type-sensitive code.
- **PROOF:** CWE-1321; CVE-2018-3721 (object merge pollution), CVE-2019-10744 (recursive default pollution), CVE-2019-11358 ([source](https://cwe.mitre.org/data/definitions/1321.html))

### `SEC-171` — unrestricted_ip_binding (`PRIMARY`)
- **DON'T:** DO NOT bind internal management APIs, databases, or local dashboards to 0.0.0.0 when only local or scoped access is intended.
- **WHEN:** Configuring socket listeners for container managers, databases, cloud instances, or local admin consoles.
- **WHY:** Binding 0.0.0.0 exposes the service on every network interface, allowing remote peers on adjacent networks to reach local APIs.
- **PROOF:** CWE-1327; CVE-2022-21947 (Kubernetes desktop manager API exposed via 0.0.0.0), CVE-2023-41742 ([source](https://cwe.mitre.org/data/definitions/1327.html))

### `SEC-172` — non_updateable_dependencies (`PRIMARY`)
- **DON'T:** DO NOT ship production firmware, SDKs, or appliances containing third-party components that lack an active update path.
- **WHEN:** Selecting embedded libraries, TLS stacks, or OEM components for long-lived IoT, OT, and enterprise devices.
- **WHY:** Any subsequently discovered vulnerability remains permanently unpatchable across the entire deployed fleet.
- **PROOF:** CWE-1329; CVE-2020-9054 (unpatchable end-of-support NAS exploited into botnet), CVE-2022-34381 (unmaintained TLS SDK component) ([source](https://cwe.mitre.org/data/definitions/1329.html))

### `SEC-173` — fault_injection_instruction_skip (`PRIMARY`)
- **DON'T:** NEVER guard security-critical SoC boot or verification modes with single unredundant checks lacking fault-detection sensors.
- **WHEN:** Designing or implementing verification states and secure boot branches on System-on-Chip hardware.
- **WHY:** Physical fault injection can skip single verification instructions, bypassing security checks and enabling arbitrary code execution.
- **PROOF:** CWE-1332; CVE-2019-15894 (fault injection bypasses verification mode enabling arbitrary code execution) ([source](https://cwe.mitre.org/data/definitions/1332.html))

### `SEC-174` — regex_backtracking_dos (`PRIMARY`)
- **DON'T:** NEVER evaluate regular expressions with overlapping capture groups or nested quantifiers against untrusted input.
- **WHEN:** Validating HTTP headers like User-Agent, parsing Markdown, or matching user-supplied strings with backtracking engines.
- **WHY:** Crafted non-matching inputs trigger exponential backtracking, pinning CPU cores and blocking request processing.
- **PROOF:** CWE-1333; CVE-2020-5243 (User-Agent ReDoS), CVE-2021-21317 (npm user-agent ReDoS), CVE-2019-16215 (Markdown parser ReDoS) ([source](https://cwe.mitre.org/data/definitions/1333.html))

### `SEC-175` — bitwise_shift_bounds (`PRIMARY`)
- **DON'T:** NEVER perform bitwise shifts without validating that the shift count is non-negative and strictly less than the operand width.
- **WHEN:** Computing bitmasks or scaling values from untrusted disk metadata, media headers, or parsed integers.
- **WHY:** Negative or oversized shift counts trigger undefined behavior, crashes, or unexpected zero values leading to divide-by-zero.
- **PROOF:** CWE-1335; CVE-2023-4720 (negative left shift crash), CVE-2009-4307 & CVE-2012-2100 (ext4 overshift divide-by-zero) ([source](https://cwe.mitre.org/data/definitions/1335.html))

### `SEC-176` — unsandboxed_template_injection (`PRIMARY`)
- **DON'T:** NEVER pass untrusted user or model-controlled strings into unsandboxed template engines for dynamic rendering.
- **WHEN:** Constructing web views, identity prompts, or LLM prompt templates with engines like Jinja2.
- **WHY:** Template parsers evaluate embedded expression syntax, turning data injection into arbitrary code execution.
- **PROOF:** CWE-1336; CVE-2024-34359 (unsandboxed Jinja2 LLM prompt SSTI), CVE-2017-16783, CVE-2020-9437 ([source](https://cwe.mitre.org/data/definitions/1336.html))

### `SEC-177` — float_precision_bounds_math (`PRIMARY`)
- **DON'T:** NEVER derive integer buffer sizes, loop limits, or memory offsets from floating-point rounding or low-precision real arithmetic.
- **WHEN:** Calculating tensor allocations, image dimensions, or browser layout bounds using float floor/ceil operations.
- **WHY:** Fractional precision loss and rounding errors cause undersized heap allocations, infinite loops, or out-of-bounds memory access.
- **PROOF:** CWE-1339; CVE-2021-29529 (ML heap overflow via ceiling/floor), CVE-2018-16069 (browser OOB read), CVE-2017-7619 (infinite loop) ([source](https://cwe.mitre.org/data/definitions/1339.html))

### `SEC-178` — handle_and_fd_double_release (`PRIMARY`)
- **DON'T:** NEVER close a file descriptor or free a handle twice, or perform resource cleanup inside non-reentrant signal handlers.
- **WHEN:** Handling error-unwind paths, concurrent teardown, or asynchronous signal handlers sharing resource handles.
- **WHY:** A second release closes a newly reassigned descriptor or corrupts allocator state via race-induced double free.
- **PROOF:** CWE-1341; CVE-2019-13351 (FD double close reassigns wrong file), CVE-2006-5051 (signal handler race double free), CVE-2004-0772 ([source](https://cwe.mitre.org/data/definitions/1341.html))

### `SEC-179` — downstream_control_marker_filtering (`PRIMARY`)
- **DON'T:** NEVER forward unneutralized control characters, MIME headers, or terminal escape sequences into downstream parsers or logs.
- **WHEN:** Passing external strings to mail handlers, terminal-viewed log files, or command pipelines.
- **WHY:** Downstream consumers interpret embedded syntactic markers as directives, enabling file reads or unintended command execution.
- **PROOF:** CWE-138; CVE-2003-0020 (terminal escapes in logs), CVE-2001-0677 (MIME header arbitrary file read), CVE-2000-0703 ([source](https://cwe.mitre.org/data/definitions/138.html))

### `SEC-180` — websocket_origin_validation (`PRIMARY`)
- **DON'T:** NEVER accept WebSocket handshakes without exact-match validation of the Origin header against an allowlist.
- **WHEN:** Exposing browser-reachable WebSocket endpoints on web consoles, developer tools, or localhost daemons.
- **WHY:** Browsers attach session credentials across origins, so missing or substring Origin checks allow Cross-Site WebSocket Hijacking.
- **PROOF:** CWE-1385; CVE-2020-25095 (SIEM CSWH), CVE-2018-6651 (substring Origin bypass), CVE-2018-14730 (localhost ws:// code theft) ([source](https://cwe.mitre.org/data/definitions/1385.html))

### `SEC-181` — windows_junction_mount_traversal (`PRIMARY`)
- **DON'T:** NEVER perform privileged Windows file operations in user-writable or temp paths without blocking junctions, mount points, and hard links.
- **WHEN:** Running SYSTEM or admin services, installers, or AV cleanup routines on non-admin-owned directories.
- **WHY:** Attackers swap directories for NTFS junctions or hard links during races, redirecting privileged reads, overwrites, or deletes.
- **PROOF:** CWE-1386; CVE-2021-26426 (SYSTEM file delete via junction), CVE-2020-0863 (mount point file read), CVE-2019-1161 (AV race) ([source](https://cwe.mitre.org/data/definitions/1386.html))

### `SEC-182` — mixed_radix_ip_parsing (`PRIMARY`)
- **DON'T:** NEVER validate IPv4 addresses or numeric ACLs with decimal-only parsers when downstream stacks accept leading-zero octal notation.
- **WHEN:** Enforcing SSRF blocklists, IP allowlists, or CIDR checks across standard libraries or network filters.
- **WHY:** Validator and socket library disagreement over zero-padded octets lets attackers bypass private-IP filters into internal targets.
- **PROOF:** CWE-1389; CVE-2021-29921 (Python stdlib zero-prepended IP SSRF), CVE-2021-28918 (IP block SSRF), CVE-2021-29662 (Perl ACL bypass) ([source](https://cwe.mitre.org/data/definitions/1389.html))

### `SEC-183` — csprng_fallback_weak_credentials (`PRIMARY`)
- **DON'T:** NEVER fall back to Math.random() or deterministic generation when CSPRNG entropy fails.
- **WHEN:** Generating cryptographic keys, wallet seeds, or installation-unique utility passwords.
- **WHY:** Swallowing CSPRNG errors (CWE-392) reduces entropy (CWE-332), producing predictable or duplicate keys that bypass authentication without brute force.
- **PROOF:** CWE-1391 REF-1374 (JS crypto library Math.random() fallback yielding duplicate Bitcoin wallet keys); CVE-2022-29965 (deterministic DCS utility passwords) ([source](https://cwe.mitre.org/data/definitions/1391.html))

### `SEC-184` — parameter_delimiter_injection (`PRIMARY`)
- **DON'T:** NEVER forward upstream user fields to downstream parameter parsers without neutralizing field separators.
- **WHEN:** Passing structured or delimited parameters across component boundaries where downstream parses separators.
- **WHY:** Unneutralized separator characters in an upstream value split into extra downstream parameters, letting callers inject privileged flags or admin attributes.
- **PROOF:** CWE-141 CVE-2003-0307 (inserting field separator into input specifies admin privileges) ([source](https://cwe.mitre.org/data/definitions/141.html))

### `SEC-185` — value_delimiter_unquoted_whitespace (`PRIMARY`)
- **DON'T:** NEVER emit unquoted multi-word values into whitespace-delimited downstream parser inputs.
- **WHEN:** Serializing multi-token strings for downstream parsers that split values on spaces.
- **WHY:** Internal spaces without quoting or explicit value delimiters cause the downstream parser to misread one value as multiple distinct tokens, corrupting state.
- **PROOF:** CWE-142 CVE-2000-0293 (multiple internal spaces with insufficient quoting lacks proper value delimiter) ([source](https://cwe.mitre.org/data/definitions/142.html))

### `SEC-186` — flatfile_record_delimiter_injection (`PRIMARY`)
- **DON'T:** NEVER write inputs containing unescaped carriage returns, newlines, or pipe separators into flat-file stores.
- **WHEN:** Appending user-controlled fields such as email subjects or form values to line- or pipe-delimited data files.
- **WHY:** Injected record and field delimiters terminate the current entry and forge whole new lines with elevated privilege columns in the backing data file.
- **PROOF:** CWE-143 CVE-2004-1982 (CR in subject adds records to data file); CVE-2001-0527 (CR and '|' add user/privileges) ([source](https://cwe.mitre.org/data/definitions/143.html))

### `SEC-187` — soc_flash_protection_init_glitch (`PRIMARY`)
- **DON'T:** NEVER initialize hardware memory-bus protection solely from unprotected flash reads without fault-injection hardening.
- **WHEN:** Bootstrapping microcontroller SoC memory protection states from non-volatile flash registers.
- **WHY:** Without fault-injection protection (CWE-1319), glitching the flash-to-register initialization leaves the memory bus in an unprotected state on boot.
- **PROOF:** CWE-1419 CVE-2020-27211 (microcontroller SoC flash register memory-bus protection init bypassed via missing CWE-1319 fault-injection defense) ([source](https://cwe.mitre.org/data/definitions/1419.html))

### `SEC-188` — implicit_init_writable_search_path (`PRIMARY`)
- **DON'T:** NEVER implicitly initialize localization or library resources using hardcoded paths under user-writable root drives.
- **WHEN:** Loading gettext catalogs or library dependencies via implicit initialization on Windows hosts.
- **WHY:** Implicitly resolving a hardcoded path on user-writable C:\ introduces an untrusted search path (CWE-427), enabling local actors to spoof messages or assets.
- **PROOF:** CWE-1419 CVE-2023-25815 (gettext implicit initialization with hardcoded C:\ path enables CWE-427 untrusted search path message spoofing) ([source](https://cwe.mitre.org/data/definitions/1419.html))

### `SEC-189` — transient_branch_speculation_leak (`PRIMARY`)
- **DON'T:** NEVER guard secret-dependent memory accesses solely with conditional or indirect branches across trust boundaries.
- **WHEN:** Executing privileged, sandboxed, or multi-tenant code on processors with speculative branch prediction or machine clears.
- **WHY:** Mispredicted conditional/indirect branches or self-modifying code machine clears execute unauthorized paths transiently, leaking memory over covert channels.
- **PROOF:** CWE-1420 CVE-2017-5753 (conditional branch predictor), CVE-2022-0002 (indirect branch predictor), CVE-2021-0089 (self-modifying code machine clear) ([source](https://cwe.mitre.org/data/definitions/1420.html))

### `SEC-190` — transient_store_forwarding_leak (`PRIMARY`)
- **DON'T:** NEVER assume hardware store-to-load forwarding or fault recovery isolates stale secrets from transient dependent loads.
- **WHEN:** Running cross-domain workloads on CPUs with fast store-forwarding predictors or microcode-assist fault paths.
- **WHY:** Faults, aborts, or fast store-forwarding mispredictions forward stale or wrong store data to transient loads, causing victims to leak secrets covertly.
- **PROOF:** CWE-1422 CVE-2020-0551 (fault/abort transient load forwards stale data), CVE-2020-8698 (fast store forwarding predictor leaks data) ([source](https://cwe.mitre.org/data/definitions/1422.html))

### `SEC-191` — genai_output_unsanitized_sink (`PRIMARY`)
- **DON'T:** NEVER render or execute generative AI outputs directly in client sinks just because user prompts passed input validation.
- **WHEN:** Passing LLM or generative model responses into HTML UIs, DOM renderers, or command interpreters.
- **WHY:** Model outputs are non-deterministic and cannot be constrained by input filtering alone; unsanitized output rendered in a browser triggers XSS (CWE-79).
- **PROOF:** CWE-1426 CVE-2024-3402 (ChatGPT API GUI validates input but fails to sanitize model output, causing CWE-79 XSS) ([source](https://cwe.mitre.org/data/definitions/1426.html))

### `SEC-192` — llm_prompt_directive_mixing (`PRIMARY`)
- **DON'T:** NEVER concatenate untrusted user or RAG data into system prompts or pass LLM outputs to unconstrained code/URL sinks.
- **WHEN:** Building LLM integrations that fetch URLs, run SQL/Python visualization code, or embed system directives.
- **WHY:** LLMs cannot separate untrusted data from system instructions, letting injected prompts hijack tool calls into SSRF (CWE-918), prompt leaks, or RCE (CWE-94).
- **PROOF:** CWE-1427 CVE-2023-32786 (prompt injection to CWE-918 SSRF); CVE-2024-5184 (system prompt/data leak); CVE-2024-5565 (RAG prompt injection to CWE-94 Python RCE) ([source](https://cwe.mitre.org/data/definitions/1427.html))

### `SEC-193` — token_missing_bounded_expiration (`PRIMARY`)
- **DON'T:** NEVER issue JWT, JWE, or session bearer tokens without an enforced, bounded expiration timestamp.
- **WHEN:** Minting authentication tokens in web SDKs, APIs, or embedded device management interfaces.
- **WHY:** Tokens lacking an expiration claim or bounded TTL remain permanently valid if intercepted, granting an attacker indefinite account impersonation.
- **PROOF:** CWE-1463 CVE-2025-46344 (JS SDK omits JWE expiration), CVE-2024-8888 (power analyzer web tokens lack expiration), CVE-2026-107275 (bad JWT expiration) ([source](https://cwe.mitre.org/data/definitions/1463.html))

### `SEC-194` — session_missing_inactivity_revocation (`PRIMARY`)
- **DON'T:** NEVER leave authenticated server sessions alive indefinitely across idle periods or security-critical account changes.
- **WHEN:** Managing long-lived authenticated web sessions across user inactivity or privilege/account state transitions.
- **WHY:** Omitting idle invalidation or post-change termination extends the hijack window of abandoned terminals and stale credentials to bypass access controls.
- **PROOF:** CWE-1464 CVE-2021-38869 (session not invalidated after inactivity); CVE-2019-5638 (session not invalidated after security-relevant account change) ([source](https://cwe.mitre.org/data/definitions/1464.html))

### `SEC-195` — client_only_logout_unrevoked (`PRIMARY`)
- **DON'T:** NEVER implement user logout by deleting client-side cookies or tokens without revoking the session server-side.
- **WHEN:** Handling logout requests in client-server web applications or SPAs backed by server session stores or tokens.
- **WHY:** Clearing browser state alone (CWE-602) leaves the server-side session valid, letting any previously captured token continue impersonating the user.
- **PROOF:** CWE-1465 CVE-2026-105690 (auth-token cleared in browser via CWE-602 without server revocation); CVE-2019-12421 (client-side-only logout) ([source](https://cwe.mitre.org/data/definitions/1465.html))

### `SEC-196` — credential_change_session_persistence (`PRIMARY`)
- **DON'T:** NEVER allow pre-existing authenticated sessions to survive a user password or credential change.
- **WHEN:** Processing password resets, password updates, or username changes on accounts with active sessions.
- **WHY:** An attacker who already authenticated with the compromised old password retains an active session after rotation, defeating the credential change.
- **PROOF:** CWE-1466 CVE-2022-21652 and CVE-2025-24859 (authenticated sessions not invalidated on password change) ([source](https://cwe.mitre.org/data/definitions/1466.html))

### `SEC-197` — smtp_input_terminator_neutralization (`PRIMARY`)
- **DON'T:** NEVER forward unescaped message bodies to line-oriented protocols without quoting embedded end-of-input terminators.
- **WHEN:** When relaying or storing multi-line text payloads processed by downstream line-delimited parsers.
- **WHY:** Downstream parsers treat an unquoted mid-stream terminator sequence as the end of transmission, truncating payloads or corrupting protocol state.
- **PROOF:** CWE-147 / CVE-2001-0996 (mail server fails to quote mid-message end-of-input terminators); CVE-2000-0319 ([source](https://cwe.mitre.org/data/definitions/147.html))

### `SEC-198` — dom_parser_differential (`PRIMARY`)
- **DON'T:** NEVER rely on a separate sanitizer or validator whose tag-parsing grammar diverges from the consuming DOM parser.
- **WHEN:** When HTML or markup passes through security inspection before rendering in a permissive browser or JS DOM parser.
- **WHY:** A permissive downstream parser can silently accept malformed closing tags that the upstream validator ignores or misclassifies, bypassing inspection.
- **PROOF:** CWE-1471 / CVE-2026-83611 (JavaScript DOM parser silently accepts malformed end tags with trailing residue due to parser differential) ([source](https://cwe.mitre.org/data/definitions/1471.html))

### `SEC-199` — dns_cache_infinite_ttl (`PRIMARY`)
- **DON'T:** NEVER cache DNS hostname-to-IP resolutions indefinitely as a static defense against DNS spoofing.
- **WHEN:** When caching external service endpoints or hostname lookups inside network clients or search engines.
- **WHY:** Infinite caching prevents the client from observing legitimate DNS IP rotations, causing persistent routing failures or stale trust bindings.
- **PROOF:** CWE-1473 / REF-1581 (RESTful search engine caches DNS lookups forever to stop spoofing and fails to detect IP changes) ([source](https://cwe.mitre.org/data/definitions/1473.html))

### `SEC-200` — waf_multipart_transformation_mismatch (`PRIMARY`)
- **DON'T:** NEVER allow a WAF or edge proxy to normalize HTTP multipart boundaries differently from the backend parser.
- **WHEN:** When inspecting multipart/form-data requests at a reverse proxy before forwarding raw bytes to an application server.
- **WHY:** Non-equivalent parsing between the inspection layer and backend lets crafted multipart structures pass validation while executing differently downstream.
- **PROOF:** CWE-1474 / CVE-2022-48279 (Web Application Firewall fails to parse HTTP multipart requests equivalently, enabling bypass) ([source](https://cwe.mitre.org/data/definitions/1474.html))

### `SEC-201` — url_leading_whitespace_normalization (`PRIMARY`)
- **DON'T:** DO NOT perform URL allowlist or origin checks before stripping and canonicalizing leading whitespace consistently.
- **WHEN:** When parsing or routing untrusted URLs in JavaScript libraries or access-control middleware.
- **WHY:** URL parsers that transform leading whitespace inconsistently produce non-equivalent parsed URLs, allowing policy checks to evaluate a different target than the fetcher.
- **PROOF:** CWE-1474 / CVE-2022-24723 (JavaScript URL library misparses URLs containing leading whitespace during transformation) ([source](https://cwe.mitre.org/data/definitions/1474.html))

### `SEC-202` — archive_motw_ads_propagation (`PRIMARY`)
- **DON'T:** NEVER extract untrusted archives on Windows without propagating the archive Zone.Identifier ADS to every extracted file.
- **WHEN:** When an archive utility or download handler extracts files from an internet-originated container on Windows NTFS.
- **WHY:** Dropping or mismatching the Mark-of-the-Web alternate data stream during extraction strips OS origin tracking, letting extracted payloads bypass SmartScreen or trust prompts.
- **PROOF:** CWE-1475 / CVE-2025-50328 & CVE-2026-58052 (Windows archive extractors fail to propagate Zone.Identifier MOTW due to incomplete state propagation and canonicalization errors) ([source](https://cwe.mitre.org/data/definitions/1475.html))

### `SEC-203` — identity_token_expiry_propagation (`PRIMARY`)
- **DON'T:** NEVER issue or exchange federated tokens across identity components without propagating the upstream expiration timestamp.
- **WHEN:** When an identity service delegates control or mints downstream session credentials from an upstream token.
- **WHY:** Omitting the original expiry metadata during state propagation severs lifetime enforcement, allowing expired authorizations to remain valid beyond policy limits.
- **PROOF:** CWE-1475 / CVE-2026-44394 (identity service fails to propagate token expiry across components, bypassing lifetime restrictions) ([source](https://cwe.mitre.org/data/definitions/1475.html))

### `SEC-204` — unbalanced_quote_parser_crash (`PRIMARY`)
- **DON'T:** NEVER pass raw search expressions with unbalanced quotation marks directly into full-text query parsers.
- **WHEN:** When accepting user-supplied full-text search terms for database operators like MATCH AGAINST.
- **WHY:** An unmatched opening quote without a closing delimiter can violate parser state assumptions and trigger unhandled exceptions or service crashes.
- **PROOF:** CWE-149 / CVE-2004-0956 (database crashes on MATCH AGAINST query containing an opening double quote without a closing quote) ([source](https://cwe.mitre.org/data/definitions/149.html))

### `SEC-205` — malformed_quoting_scanner_bypass (`PRIMARY`)
- **DON'T:** DO NOT assume security scanners and downstream parsers handle duplicate, missing, or misplaced field quotes identically.
- **WHEN:** When parsing structured headers or delimited fields inspected by antivirus or content-filtering engines.
- **WHY:** Malformed quoting causes security filters to misidentify field boundaries while tolerant parsers still interpret the underlying payload, bypassing inspection.
- **PROOF:** CWE-149 / CVE-2003-1016 (AV and security checks bypassed using unexpected, duplicate, or missing leading/trailing field quotes) ([source](https://cwe.mitre.org/data/definitions/149.html))

### `SEC-206` — ansi_escape_ui_vs_payload_desync (`PRIMARY`)
- **DON'T:** NEVER strip ANSI escape sequences only from the confirmation UI text while retaining them in the approved target value.
- **WHEN:** When displaying untrusted filenames or paths in interactive CLI or JS permission prompts before execution.
- **WHY:** Sanitizing only the rendered prompt creates a visual-to-payload mismatch where users approve a benign-looking label while granting access to a different control-laden target.
- **PROOF:** CWE-150 / CVE-2024-27936 (JS app strips ANSI sequences in permission dialog display while preserving them in the underlying filename) ([source](https://cwe.mitre.org/data/definitions/150.html))

### `SEC-207` — noninteractive_mail_escape_execution (`PRIMARY`)
- **DON'T:** NEVER invoke legacy mail utilities from privileged or non-interactive contexts without disabling or filtering tilde escape sequences.
- **WHEN:** When setuid binaries or automated scripts pipe untrusted input into mail clients in non-interactive mode.
- **WHY:** If the mail program interprets inline escape sequences outside interactive TTY sessions, untrusted body lines can trigger unauthorized command execution.
- **PROOF:** CWE-150 / CVE-2002-0542 (mail program processes tilde escape sequences in non-interactive mode) & CVE-2000-0703 (setuid caller fails to filter escapes) ([source](https://cwe.mitre.org/data/definitions/150.html))

### `SEC-208` — rfc822_comment_delimiter_handling (`PRIMARY`)
- **DON'T:** NEVER trust upstream email or header parsers to neutralize comment delimiters before passing fields to downstream interpreters.
- **WHEN:** When routing RFC822 address lists or header metadata across mail clients and warning or policy filters.
- **WHY:** Unterminated or strategically placed comment delimiters cause downstream clients to misparse comments as active fields or commands, bypassing warnings or executing unintended actions.
- **PROOF:** CWE-151 / CVE-2002-0001 (command execution from unterminated address-list comment), CVE-2004-0162, & CVE-2004-1686 ([source](https://cwe.mitre.org/data/definitions/151.html))

### `SEC-223` — microarchitectural_state_cleanup (`PRIMARY`)
- **DON'T:** NEVER assume microcode assists or speculative loads leave CPU buffers clean
- **WHEN:** Running multi-tenant or privilege-separated workloads on speculative CPUs
- **WHY:** Residual microarchitectural state from speculative load value injection persists across execution boundaries and leaks sensitive data through timing side-channels.
- **PROOF:** CWE-1342 / CVE-2020-0551 (Load Value Injection speculative execution side-channel) ([source](https://cwe.mitre.org/data/definitions/1342.html))

### `SEC-224` — supply_chain_eol_components (`PRIMARY`)
- **DON'T:** DO NOT ship products containing end-of-support third-party components
- **WHEN:** Integrating external subsystems into network-exposed appliances or IoT devices
- **WHY:** Unmaintained dependencies cannot receive security updates when downstream command-injection flaws emerge, leaving deployed fleets permanently exposed to botnet compromise.
- **PROOF:** CWE-1357 / CVE-2020-9054 (NAS OS command injection on end-of-support devices) ([source](https://cwe.mitre.org/data/definitions/1357.html))

### `SEC-225` — downstream_control_neutralization (`PRIMARY`)
- **DON'T:** NEVER forward unescaped terminal escapes or protocol markers to downstream sinks
- **WHEN:** Logging untrusted input or passing upstream fields to mail or shell interpreters
- **WHY:** Downstream parsers and terminals treat unneutralized control sequences, MIME headers, or redirection symbols as active commands rather than inert text data.
- **PROOF:** CWE-138 / CVE-2003-0020 (terminal escape sequences in logs), CVE-2001-0677, CVE-2000-0703 ([source](https://cwe.mitre.org/data/definitions/138.html))

### `SEC-226` — physical_fault_injection_hardening (`PRIMARY`)
- **DON'T:** NEVER rely on software checks alone for secure boot without anti-glitch hardware
- **WHEN:** Enforcing boot integrity or protecting eFuse secrets on physically accessible hardware
- **WHY:** Artificially induced voltage or clock faults disrupt instruction execution flow, allowing physical attackers to skip verification branches and read protected secrets.
- **PROOF:** CWE-1384 / CVE-2019-17391 (secure boot bypass and eFuse read via missing anti-glitch protection) ([source](https://cwe.mitre.org/data/definitions/1384.html))

### `SEC-227` — websocket_origin_validation (`PRIMARY`)
- **DON'T:** NEVER omit strict Origin validation or use substring checks on WebSockets
- **WHEN:** Exposing authenticated WebSocket endpoints including localhost developer services
- **WHY:** Browsers attach ambient credentials to cross-site WebSocket handshakes; missing or substring-based Origin checks permit Cross-Site WebSocket Hijacking.
- **PROOF:** CWE-1385 / CVE-2018-6651 (substring Origin bypass), CVE-2020-25095, CVE-2018-14730 ([source](https://cwe.mitre.org/data/definitions/1385.html))

### `SEC-228` — windows_junction_toctou (`PRIMARY`)
- **DON'T:** NEVER let privileged Windows services follow unverified junctions or mount points
- **WHEN:** Performing file reads, writes, or deletions as SYSTEM in user-accessible directories
- **WHY:** Low-privilege users can interpose directory junctions or hard links during temporary-file races, redirecting privileged file operations outside the intended sphere.
- **PROOF:** CWE-1386 / CVE-2021-26426 (SYSTEM deletion via junction), CVE-2020-0863, CVE-2019-1161 ([source](https://cwe.mitre.org/data/definitions/1386.html))

### `SEC-229` — mixed_radix_ip_parsing (`PRIMARY`)
- **DON'T:** DO NOT assume decimal-only parsing when validating zero-prefixed numeric inputs
- **WHEN:** Validating IPv4 strings or numeric identifiers before ACL checks or outbound fetches
- **WHY:** Parser mismatches between decimal validators and octal-interpreting network stacks allow zero-prepended addresses to evade access controls and trigger SSRF.
- **PROOF:** CWE-1389 / CVE-2021-29921 (Python stdlib SSRF), CVE-2021-28918, CVE-2021-29662 ([source](https://cwe.mitre.org/data/definitions/1389.html))

### `SEC-230` — authentication_bypass_logic (`PRIMARY`)
- **DON'T:** NEVER validate login identities with unanchored regexes or skip MFA under SSO
- **WHEN:** Integrating OAuth/CAS identity providers or custom token authentication flows
- **WHY:** Unanchored email regexes allow unintended identity matches, while skipping second-factor checks for federated logins or using predictable timestamps collapses auth guarantees.
- **PROOF:** CWE-1390 / CVE-2022-30034 (unanchored OAuth email regex), CVE-2022-35248, CVE-2024-48445 ([source](https://cwe.mitre.org/data/definitions/1390.html))

### `SEC-231` — cryptographic_prng_fallback (`PRIMARY`)
- **DON'T:** NEVER fall back silently to Math.random() or deterministic seeds for secrets
- **WHEN:** Generating cryptographic keys, wallet seeds, or utility passwords in software
- **WHY:** Replacing failed CSPRNG calls with low-entropy or deterministic generators instead of failing closed yields predictable credentials and colliding keys.
- **PROOF:** CWE-1391 / REF-1374 (JS crypto wallet Math.random() fallback), CVE-2022-29965 ([source](https://cwe.mitre.org/data/definitions/1391.html))

### `SEC-232` — default_secret_fallbacks (`PRIMARY`)
- **DON'T:** DO NOT fall back to hardcoded default secrets when environment variables are unset
- **WHEN:** Bootstrapping session cookies, signing keys, or admin interfaces from configuration
- **WHY:** Silent fallback to public default keys or cookies lets unauthenticated attackers forge valid sessions or claim admin access whenever deployment config is omitted.
- **PROOF:** CWE-1392 / CVE-2021-41192 (default secret/cookie fallback when env vars unset), CVE-2022-30270 ([source](https://cwe.mitre.org/data/definitions/1392.html))

### `SEC-233` — shared_static_crypto_keys (`PRIMARY`)
- **DON'T:** NEVER embed shared static private keys or default SSH keys across installations
- **WHEN:** Provisioning appliances, cluster managers, or TLS/SSH endpoints at build time
- **WHY:** Extracting one static master, TLS private, or authorized SSH key from a single image compromises traffic confidentiality or root access across every deployed unit.
- **PROOF:** CWE-1394 / CVE-2010-2306 (shared static SSL keys), CVE-2018-3825, CVE-2016-1561 ([source](https://cwe.mitre.org/data/definitions/1394.html))

### `SEC-234` — record_delimiter_injection (`PRIMARY`)
- **DON'T:** NEVER concatenate user fields into delimited records without neutralizing separators
- **WHEN:** Serializing structured user attributes or privilege fields into flat text records
- **WHY:** Embedded field separators, whitespace, or line breaks cause downstream parsers to split one value into extra records or elevated privilege fields.
- **PROOF:** CWE-140 / CVE-2003-0307 (field separator privilege injection), CVE-2001-0527, CVE-2000-0293 ([source](https://cwe.mitre.org/data/definitions/140.html))

### `SEC-235` — insecure_resource_initialization (`PRIMARY`)
- **DON'T:** DO NOT initialize security registers or library paths from writable locations
- **WHEN:** Initializing hardware protection buses or loading runtime localization assets
- **WHY:** Fault injection during flash-backed register initialization or hard-coded user-writable paths leaves memory buses unprotected or exposes lookups to untrusted search-path spoofing.
- **PROOF:** CWE-1419 / CVE-2020-27211 (memory bus protection init), CVE-2023-25815 (C:\ search path) ([source](https://cwe.mitre.org/data/definitions/1419.html))

### `SEC-236` — transient_execution_covert_channels (`PRIMARY`)
- **DON'T:** NEVER rely on architectural branch checks alone to guard secrets during speculation
- **WHEN:** Executing sensitive memory reads near conditional branches or self-modifying code
- **WHY:** Branch mispredictions and machine clears transiently execute forbidden operations on sensitive data, leaving observable covert-channel footprints before rollback.
- **PROOF:** CWE-1420 / CVE-2017-5753 (conditional branch), CVE-2021-0089 (machine clear), CVE-2022-0002 ([source](https://cwe.mitre.org/data/definitions/1420.html))

### `SEC-237` — microarchitectural_transient_execution (`PRIMARY`)
- **DON'T:** NEVER assume faults or aborts block transient loads from forwarding stale data
- **WHEN:** When CPU microcode assists, faults, or fast store forwarding occur across security domains
- **WHY:** Faulting or predicted transient loads can forward stale or wrong store data to dependent instructions, leaking victim secrets via covert channels.
- **PROOF:** CWE-1422, CVE-2020-0551, CVE-2020-8698 ([source](https://cwe.mitre.org/data/definitions/1422.html))

### `SEC-238` — microarchitectural_predictor_isolation (`PRIMARY`)
- **DON'T:** NEVER share branch or return predictor state across privilege or VM boundaries
- **WHEN:** When executing across process, kernel, or VM boundaries on CPUs with shared BTB, BHB, or RSB
- **WHY:** Untrusted code can train shared indirect branch history or cause RSB underflows to steer victim transient execution past barriers and leak secrets.
- **PROOF:** CWE-1423, CVE-2017-5754, CVE-2022-0001, CVE-2022-29901 ([source](https://cwe.mitre.org/data/definitions/1423.html))

### `SEC-239` — genai_output_validation (`PRIMARY`)
- **DON'T:** NEVER render or execute generative AI outputs relying solely on input validation
- **WHEN:** When integrating LLM or ML model responses into browser DOMs or privileged sinks
- **WHY:** Input checks do not constrain stochastic model outputs, allowing unescaped generated markup or commands to trigger downstream XSS or policy bypasses.
- **PROOF:** CWE-1426, CVE-2024-3402 ([source](https://cwe.mitre.org/data/definitions/1426.html))

### `SEC-240` — llm_prompt_isolation (`PRIMARY`)
- **DON'T:** NEVER concatenate untrusted external data directly into privileged LLM prompt directives
- **WHEN:** When an LLM pipeline ingests user text, emails, or RAG context alongside tool-calling or code-gen prompts
- **WHY:** Models lack native separation between system directives and data, letting untrusted input override control flow to trigger SSRF, RCE, or prompt leakage.
- **PROOF:** CWE-1427, CVE-2023-32786, CVE-2024-5184, CVE-2024-5565 ([source](https://cwe.mitre.org/data/definitions/1427.html))

### `SEC-241` — hardware_interface_error_signaling (`PRIMARY`)
- **DON'T:** NEVER silently discard failed integrity checks in hardware root-of-trust interfaces
- **WHEN:** When a silicon RoT or hardware bus interface processes memory requests with integrity verification
- **WHY:** Omitting synchronous failure feedback causes downstream logic to accept unverified memory transactions and continue processing corrupted or attacker data.
- **PROOF:** CWE-1429, REF-1468 ([source](https://cwe.mitre.org/data/definitions/1429.html))

### `SEC-242` — structured_record_delimiting (`PRIMARY`)
- **DON'T:** NEVER write unneutralized upstream input into delimiter-separated flat-file records
- **WHEN:** When serializing external fields into line- or character-delimited persistent data stores
- **WHY:** Unescaped record or field separators inside user fields are parsed as structural boundaries, allowing attackers to forge arbitrary records or privileges.
- **PROOF:** CWE-143, CVE-2004-1982, CVE-2001-0527 ([source](https://cwe.mitre.org/data/definitions/143.html))

### `SEC-243` — hardware_synthesis_verification (`PRIMARY`)
- **DON'T:** NEVER rely solely on RTL simulation to certify security invariants of synthesized hardware
- **WHEN:** When HDL designs implement address calculation, program-counter updates, or debug-load paths
- **WHY:** Synthesis tools can interpret HDL constructs differently from simulators, producing netlists with incomplete loads, bad addresses, or broken control flow.
- **PROOF:** CWE-1461, CVE-2025-51677, CVE-2025-51678, CVE-2025-51679 ([source](https://cwe.mitre.org/data/definitions/1461.html))

### `SEC-244` — session_lifecycle_management (`PRIMARY`)
- **DON'T:** NEVER treat client-side session clearing as logout or omit absolute session expiration
- **WHEN:** When issuing and terminating authenticated user sessions across web or API backends
- **WHY:** Client-only logout leaves server session tokens valid for replay, and omitting absolute or idle TTLs grants indefinite access on stolen tokens.
- **PROOF:** CWE-1462, CVE-2020-6291, CVE-2021-38869, CVE-2019-12421 ([source](https://cwe.mitre.org/data/definitions/1462.html))

### `SEC-245` — credential_rotation_session_revocation (`PRIMARY`)
- **DON'T:** NEVER keep pre-existing authenticated sessions active after a password or credential change
- **WHEN:** When a user updates their password, username, or primary authentication credentials
- **WHY:** Leaving prior session tokens valid after credential rotation defeats account-recovery containment and lets an attacker retain persistent access.
- **PROOF:** CWE-1466, CVE-2022-21652, CVE-2025-24859 ([source](https://cwe.mitre.org/data/definitions/1466.html))

### `SEC-246` — credential_expiration_validation (`PRIMARY`)
- **DON'T:** NEVER accept tokens or invitations without strictly validating expiration timestamps and types
- **WHEN:** When verifying bearer tokens, certificates, or pending invitations on inbound requests
- **WHY:** Skipping expiry checks or allowing loose type comparisons (e.g., array vs scalar) lets attackers bypass lifetime enforcement with expired credentials.
- **PROOF:** CWE-1469, CVE-2024-8642, CVE-2023-48220, CVE-2026-66400 ([source](https://cwe.mitre.org/data/definitions/1469.html))

### `SEC-247` — stream_terminator_neutralization (`PRIMARY`)
- **DON'T:** NEVER forward unquoted body data containing protocol end-of-message terminators
- **WHEN:** When transmitting user-supplied payloads across delimited streaming or mail protocols
- **WHY:** Unescaped terminator sequences mid-payload cause downstream parsers to truncate messages early or misalign framing, enabling corruption or injection.
- **PROOF:** CWE-147, CVE-2000-0319, CVE-2000-0320, CVE-2001-0996 ([source](https://cwe.mitre.org/data/definitions/147.html))

### `SEC-248` — parser_differential_control (`PRIMARY`)
- **DON'T:** NEVER validate security-sensitive formats with a parser whose grammar differs from the consumer
- **WHEN:** When multiple components parse a shared specification like HTML/DOM or structured messages
- **WHY:** A permissive downstream parser can accept malformed tags or syntax that an upstream validator ignores or rejects, bypassing content inspection.
- **PROOF:** CWE-1471, CVE-2026-83611 ([source](https://cwe.mitre.org/data/definitions/1471.html))

### `SEC-249` — credential_ttl_sizing (`PRIMARY`)
- **DON'T:** NEVER mint authentication or password-reset tokens without short, policy-bound expirations
- **WHEN:** When generating session tokens, device auth tokens, or password-reset credentials
- **WHY:** Tokens with absent or over-long lifetimes outlive intended sessions and recovery windows, expanding exposure to brute-force or token interception.
- **PROOF:** CWE-1472, CVE-2026-96616, CVE-2026-33707, CVE-2026-26342 ([source](https://cwe.mitre.org/data/definitions/1472.html))

### `SEC-250` — security_data_transformation (`PRIMARY`)
- **DON'T:** NEVER deploy WAFs or URL normalizers whose transformations alter downstream semantics
- **WHEN:** When parsing HTTP multipart bodies or normalizing URLs before routing or inspection
- **WHY:** Non-equivalent parsing of edge cases like leading whitespace or multipart boundaries makes security filters inspect different data than backends run.
- **PROOF:** CWE-1474, CVE-2022-48279, CVE-2022-24723 ([source](https://cwe.mitre.org/data/definitions/1474.html))

### `SEC-251` — security_metadata_propagation (`PRIMARY`)
- **DON'T:** NEVER transfer files or delegate tokens without propagating origin marks and expiry state
- **WHEN:** When extracting archives on Windows or forwarding identity tokens across service boundaries
- **WHY:** Dropping Zone.Identifier streams or token expiry metadata strips trust boundaries, letting untrusted files or expired tokens run unchecked downstream.
- **PROOF:** CWE-1475, CVE-2026-58052, CVE-2025-50328, CVE-2026-44394 ([source](https://cwe.mitre.org/data/definitions/1475.html))

### `SEC-252` — bus_interconnect_write_protocol (`PRIMARY`)
- **DON'T:** NEVER speculatively propagate bus write requests without enforcing timely manager completion
- **WHEN:** When designing multi-manager shared on-chip interconnects such as AXI bus fabrics
- **WHY:** Propagating a write request before data arrives without timeout or completion enforcement lets a stalled or malicious manager lock the shared bus.
- **PROOF:** CWE-1476, REF-1586 ([source](https://cwe.mitre.org/data/definitions/1476.html))

### `SEC-253` — parser_quoting_neutralization (`PRIMARY`)
- **DON'T:** NEVER pass user-supplied quoted strings to query engines without balancing and neutralizing quote delimiters
- **WHEN:** Parsing structured queries, headers, or mail fields containing user-controlled quote characters
- **WHY:** Unclosed, duplicate, or misplaced quotes desynchronize parser state between security scanners and execution engines, causing crashes or filter bypasses.
- **PROOF:** CWE-149; CVE-2004-0956 (unclosed double quote in MATCH AGAINST crashes database); CVE-2003-1016 (missing or duplicate quotes bypass AV inspection). ([source](https://cwe.mitre.org/data/definitions/149.html))

### `SEC-254` — escape_sequence_sanitization (`PRIMARY`)
- **DON'T:** DO NOT strip ANSI escape sequences only for UI display while passing the raw string downstream
- **WHEN:** Rendering untrusted filenames or messages in approval dialogs or invoking CLI tools like mail from privileged wrappers
- **WHY:** Display-only sanitization hides control characters from the user while downstream terminals or non-interactive programs execute the retained escape sequences.
- **PROOF:** CWE-150; CVE-2024-27936 (dialog strips ANSI escapes from filename display while preserving raw escapes in target path); CVE-2002-0542; CVE-2000-0703. ([source](https://cwe.mitre.org/data/definitions/150.html))

### `SEC-255` — comment_delimiter_parsing (`PRIMARY`)
- **DON'T:** NEVER allow unvalidated comment delimiters to pass between upstream validators and downstream parsers
- **WHEN:** Forwarding RFC822 headers, address lists, or structured inputs across multi-stage parsers
- **WHY:** Improperly terminated or misaligned comment markers cause downstream parsers to reinterpret comment payloads as active directives or suppress security warnings.
- **PROOF:** CWE-151; CVE-2002-0001 (unterminated address-list comment triggers mail client command execution); CVE-2004-0162; CVE-2004-1686. ([source](https://cwe.mitre.org/data/definitions/151.html))

### `SEC-256` — macro_expansion_boundary (`PRIMARY`)
- **DON'T:** NEVER trust clients to expand macros or evaluate macro tokens embedded inside untrusted comments
- **WHEN:** Processing templates, comments, or protocol messages in systems supporting macro evaluation
- **WHY:** Server-side expansion of user-supplied macros or trusting client-side expansion lets attackers inject tokens that leak sensitive internal or database state.
- **PROOF:** CWE-152; CVE-2002-0770 (server trusts client macro expansion, exposing data); CVE-2008-2018 (comment containing macro extracts sensitive database records). ([source](https://cwe.mitre.org/data/definitions/152.html))

### `SEC-257` — variable_delimiter_injection (`PRIMARY`)
- **DON'T:** NEVER pass strings containing variable delimiters like $ or % into wildcard or shell expansion functions
- **WHEN:** Forwarding user input to shells, environment-aware evaluators, or glob/wildcard routines
- **WHY:** Unneutralized variable delimiters trigger unintended environment lookups or command substitution when downstream evaluators expand variables during matching.
- **PROOF:** CWE-154; CVE-2005-0129 (% variable expanded by wildcard function into disallowed commands); CVE-2002-0770. ([source](https://cwe.mitre.org/data/definitions/154.html))

### `SEC-258` — wildcard_expansion_safety (`PRIMARY`)
- **DON'T:** DO NOT allow unescaped wildcard characters in file lookup paths or authorization filters
- **WHEN:** Resolving filenames, enforcing path allowlists/denylists, or passing arguments to glob-expanding APIs
- **WHY:** Downstream globbing expands wildcards into unauthorized file listings, bypasses exact-match access checks, or generates oversized strings causing DoS.
- **PROOF:** CWE-155; CVE-2002-0433 (web server enumerates files via *.ext); CVE-2002-1010 (wildcard bypasses file restrictions); CVE-2001-0334 (wildcard expansion DoS). ([source](https://cwe.mitre.org/data/definitions/155.html))

### `SEC-259` — whitespace_canonicalization (`PRIMARY`)
- **DON'T:** NEVER assume security scanners and downstream parsers normalize anomalous whitespace identically
- **WHEN:** Inspecting MIME headers, email envelopes, or protocol tokens ahead of heterogeneous clients
- **WHY:** RFC-violating extra or missing spaces create parser differentials that evade inspection or trigger superlinear CPU consumption in header parsers.
- **PROOF:** CWE-156; CVE-2002-0637 (extra/missing whitespace bypasses virus protection); CVE-2004-0942 (space-laden MIME lines cause CPU exhaustion); CVE-2003-1015. ([source](https://cwe.mitre.org/data/definitions/156.html))

### `SEC-260` — paired_delimiter_bounds (`PRIMARY`)
- **DON'T:** DO NOT allocate or copy delimited tokens without verifying the closing paired delimiter exists
- **WHEN:** Parsing bracketed, parenthesized, or quoted fields into fixed-size memory buffers or ASTs
- **WHY:** A missing closing delimiter causes length scans or copy loops to overrun intended field boundaries, resulting in memory corruption or crashes.
- **PROOF:** CWE-157; CVE-2005-2933 (mailbox name with opening quote and no closing quote causes buffer overflow); CVE-2000-1165; CVE-2004-0956. ([source](https://cwe.mitre.org/data/definitions/157.html))

### `SEC-261` — null_byte_truncation (`PRIMARY`)
- **DON'T:** NEVER pass strings containing NUL bytes across high-level runtime to C-string API boundaries
- **WHEN:** Validating file paths, extensions, or themes in length-prefixed languages before native filesystem calls
- **WHY:** Upstream validators check the full string suffix while downstream C APIs stop at the embedded NUL byte, bypassing extension checks and exposing source files.
- **PROOF:** CWE-158; CVE-2008-1284 (NUL byte in theme name worsens directory traversal); CVE-2005-2008 and CVE-2005-3293 (trailing NUL leaks source code). ([source](https://cwe.mitre.org/data/definitions/158.html))

### `SEC-262` — leading_path_root_neutralization (`PRIMARY`)
- **DON'T:** DO NOT accept server-supplied filenames without stripping leading path roots or drive indicators
- **WHEN:** Client applications downloading files or writing outputs using names returned by untrusted servers
- **WHY:** A leading slash or root prefix overrides the intended download directory, causing the client to overwrite arbitrary filesystem locations.
- **PROOF:** CWE-160; CVE-2002-1345 (multiple FTP clients write arbitrary files when server responses supply leading absolute paths). ([source](https://cwe.mitre.org/data/definitions/160.html))

### `SEC-263` — repeated_leading_slash_bypass (`PRIMARY`)
- **DON'T:** NEVER enforce URL path access controls without collapsing repeated leading slash characters first
- **WHEN:** Evaluating prefix-based authorization rules on HTTP request paths before server normalization
- **WHY:** Literal prefix checks fail to match paths with extra leading slashes while the downstream server normalizes them to the restricted target resource.
- **PROOF:** CWE-161; CVE-2002-1238 (HTTP requests with multiple leading slashes such as ///file/ bypass server access restrictions). ([source](https://cwe.mitre.org/data/definitions/161.html))

### `SEC-264` — trailing_delimiter_bypass (`PRIMARY`)
- **DON'T:** NEVER match file extensions or protected route suffixes without stripping trailing slashes, backslashes, and spaces
- **WHEN:** Routing requests to handlers or enforcing authentication by exact file extension or path suffix
- **WHY:** Trailing special characters defeat exact suffix matching in auth/handler dispatchers while the underlying filesystem still resolves and serves the raw file.
- **PROOF:** CWE-162; CVE-2004-0847 (trailing backslash or %5C bypasses .NET .aspx auth); CVE-2002-1451 (trailing +); CVE-2001-0446 (trailing / leaks .jsp source). ([source](https://cwe.mitre.org/data/definitions/162.html))

### `SEC-265` — multiple_trailing_element_bypass (`PRIMARY`)
- **DON'T:** DO NOT block directory listings or file handlers using single-character trailing trims when multiple trailing slashes or dots work
- **WHEN:** Canonicalizing request URIs or filesystem paths with single-pass suffix checks
- **WHY:** Removing or checking only one trailing slash or dot leaves residual delimiters that bypass handler rules and expose directory listings.
- **PROOF:** CWE-163; CVE-2002-1078 (multiple trailing slashes trigger web server directory listing); CVE-2004-0281 (multiple trailing dots expose listing). ([source](https://cwe.mitre.org/data/definitions/163.html))

### `SEC-266` — missing_delimiter_dos (`PRIMARY`)
- **DON'T:** NEVER block indefinitely waiting for protocol terminators or assume required field separators are present
- **WHEN:** Reading network requests or delimited protocol frames from untrusted peers without timeouts or separator guards
- **WHY:** Omitting expected terminators or separators either stalls connection handlers indefinitely or causes unguarded parser dereferences to crash.
- **PROOF:** CWE-166; CVE-2002-1532 (HTTP GET missing \r\n\r\n causes indefinite wait blocking other users); CVE-2002-1362 and CVE-2002-0729 (missing separator crashes). ([source](https://cwe.mitre.org/data/definitions/166.html))

### `SEC-267` — extra_delimiter_filter_bypass (`PRIMARY`)
- **DON'T:** DO NOT use single-pass tag stripping or naive regex matching that fails on doubled leading angle brackets
- **WHEN:** Filtering HTML/script tags using blocklist matching or non-recursive tag removal before browser rendering
- **WHY:** An extra leading delimiter causes the filter to miss or only partially strip the tag, leaving an intact executable <script payload for the browser.
- **PROOF:** CWE-167; CVE-2000-0116 and CVE-2001-1157 (extra < before SCRIPT tag bypasses XSS prevention); CVE-2002-2086 (cleansing error on <script). ([source](https://cwe.mitre.org/data/definitions/167.html))

### `SEC-268` — null_termination_invariants (`PRIMARY`)
- **DON'T:** NEVER assume string or argument arrays remain null-terminated after truncation, fault paths, or untrusted exec calls
- **WHEN:** Handling C strings, argv[] arrays, or partial I/O across interrupted operations and error-recovery branches
- **WHY:** Error paths or untrusted callers that skip writing the terminating NUL cause subsequent reads or copies to overrun buffer bounds.
- **PROOF:** CWE-170; CVE-2000-0312 (unterminated argv[] passed to invoked program); CVE-2003-0777 and CVE-2004-1072 (interrupted/faulted step omits NUL, expanding buffer). ([source](https://cwe.mitre.org/data/definitions/170.html))

### `SEC-269` — double_decoding (`PRIMARY`)
- **DON'T:** NEVER decode user-supplied URL or parameter strings more than once across parsing and sanitization layers.
- **WHEN:** When input passes through a security filter or router before a downstream handler applies another decoding pass.
- **WHY:** The validation pass inspects still-encoded tokens and sees benign data, while the second decode reconstructs restricted delimiters or code syntax after all checks have passed.
- **PROOF:** CWE-174; CVE-2004-1315 (double-decoded highlight parameter enabling PHP execution), CVE-2004-1939 (XSS filter bypass), CVE-2001-0333 (double-encoded directory traversal). ([source](https://cwe.mitre.org/data/definitions/174.html))

### `SEC-270` — unicode_url_normalization (`PRIMARY`)
- **DON'T:** DO NOT evaluate path-confinement or handler-dispatch rules on raw URLs before normalizing all Unicode encodings.
- **WHEN:** When a web server or router accepts non-ASCII or malformed Unicode-encoded characters in request URIs.
- **WHY:** Security checks matching ASCII path separators or extensions miss equivalent Unicode-encoded forms, allowing downstream OS or runtime decoders to resolve paths outside the web root or expose server-side source files.
- **PROOF:** CWE-176; CVE-2000-0884 (arbitrary file read outside web root via malformed Unicode URLs), CVE-2001-0709 (ASP source code disclosure via Unicode-encoded URLs). ([source](https://cwe.mitre.org/data/definitions/176.html))

### `SEC-271` — url_hex_decoding_order (`PRIMARY`)
- **DON'T:** NEVER check filesystem paths for traversal sequences before percent-hex URL decoding is fully resolved.
- **WHEN:** When request paths or file parameters may contain percent-encoded hexadecimal byte sequences.
- **WHY:** Literal string matching fails to recognize hex-encoded dot and separator characters, so traversal segments pass validation intact and are subsequently decoded by the filesystem or framework.
- **PROOF:** CWE-177; CVE-2000-0900, CVE-2005-2256, and CVE-2004-2121 (hex-encoded path traversal variants bypassing literal path checks). ([source](https://cwe.mitre.org/data/definitions/177.html))

### `SEC-272` — case_sensitive_handler_dispatch (`PRIMARY`)
- **DON'T:** DO NOT dispatch executable server-side file handlers using case-sensitive extension matching on case-insensitive filesystems.
- **WHEN:** When an application server maps filetype handlers by exact extension case while the underlying filesystem resolves mixed-case filenames.
- **WHY:** Requesting an uppercase variant of a dynamic extension misses the execution handler and falls back to the default static text handler, serving uncompiled server-side source code directly to the client.
- **PROOF:** CWE-178; CVE-2000-0499, CVE-2000-0497, and CVE-2000-0498 (uppercase JSP extension bypassing execution handler and exposing source code as text). ([source](https://cwe.mitre.org/data/definitions/178.html))

### `SEC-273` — validate_before_canonicalize (`PRIMARY`)
- **DON'T:** NEVER run authentication, path, or SQL security checks before all canonicalization and charset conversions complete.
- **WHEN:** When inputs undergo filename transformation, path canonicalization, or database character-set conversion after ingestion.
- **WHY:** Post-validation mutations alter extensions or consume escape characters during charset conversion, turning a previously validated input into an unescaped query or unauthorized file reference.
- **PROOF:** CWE-180; CVE-2003-0332 (filename extension modified after security check to bypass auth), CVE-2002-0802 (database charset conversion consuming escape character for SQL injection), CVE-2002-0433. ([source](https://cwe.mitre.org/data/definitions/180.html))

### `SEC-274` — validate_before_filtering (`PRIMARY`)
- **DON'T:** DO NOT validate input invariants prior to executing character-stripping or sanitization filters.
- **WHEN:** When an application removes disallowed or invalid characters from path or command inputs during processing.
- **WHY:** Validating before stripping allows attackers to separate dangerous tokens with invalid filler characters; once the filter removes the filler, adjacent characters fuse into valid traversal sequences.
- **PROOF:** CWE-181; CVE-2002-0934 and CVE-2003-0282 (invalid characters placed between dots are stripped post-validation, assembling directory traversal sequences). ([source](https://cwe.mitre.org/data/definitions/181.html))

### `SEC-275` — single_pass_sanitization_collapse (`PRIMARY`)
- **DON'T:** NEVER rely on a single non-recursive string-removal pass to neutralize multi-character dangerous sequences.
- **WHEN:** When sanitizing paths or inputs by deleting traversal tokens or redundant separators in one pass.
- **WHY:** Removing an inner disallowed substring causes surrounding characters to collapse together into a new instance of the forbidden sequence or an unintended absolute path.
- **PROOF:** CWE-182; CVE-2004-0815 (path collapse into absolute path), CVE-2005-3123 (removal of parent/duplicate tokens collapsing into traversal path), CVE-2002-0325. ([source](https://cwe.mitre.org/data/definitions/182.html))

### `SEC-276` — permissive_security_allowlist (`PRIMARY`)
- **DON'T:** DO NOT populate deserialization, sandbox, or pipeline allowlists with broad default or convenience classes and methods.
- **WHEN:** When enforcing trust boundaries via explicit allowlists for object deserialization, CI/CD scripting, or sandboxed execution.
- **WHY:** Including even one assumed-safe gadget class or reflection helper in a permissive allowlist gives untrusted callers a reachable execution path to bypass the entire sandbox or deserialization boundary.
- **PROOF:** CWE-183; CVE-2019-12799 (deserialization bypass via assumed-trusted class), CVE-2019-10458 (CI/CD script restriction bypass via allowlist), CVE-2017-1000095 (sandbox bypass via default allowlisted methods). ([source](https://cwe.mitre.org/data/definitions/183.html))

### `SEC-277` — incomplete_platform_denylist (`PRIMARY`)
- **DON'T:** NEVER rely on a denylist of known bad characters or path patterns as a primary defense against injection or traversal.
- **WHEN:** When filtering file paths or shell arguments across cross-platform runtimes such as Windows/POSIX or LLM agent tools.
- **WHY:** Denylists routinely omit platform-specific separators, relative segments, or unenumerated shell metacharacters, leaving direct paths to arbitrary file deletion or OS command injection.
- **PROOF:** CWE-184; CVE-2024-4315 (LLM API denylist omitting Windows backslash separator enabling LFI/file deletion), CVE-2024-6091 (AI agent platform omitting internal dot-slash leading to OS command injection), CVE-2024-44335. ([source](https://cwe.mitre.org/data/definitions/184.html))

### `SEC-278` — unanchored_validation_regex (`PRIMARY`)
- **DON'T:** NEVER omit start-of-string and end-of-string anchors in regular expressions used for input validation or routing.
- **WHEN:** When validating structured identifiers, IP addresses, or access-controlled paths with regular expressions.
- **WHY:** Unanchored patterns match any string containing a valid value as a substring or prefix, allowing attackers to append shell metacharacters, wrap trusted values, or prepend extra slashes to bypass rules.
- **PROOF:** CWE-185; CVE-2002-2109 (unanchored regex allowing spoofed values with trusted substrings), CVE-2005-1949 (IP regex missing end anchor allowing appended shell metacharacters), CVE-2001-1072 (multiple leading slashes bypassing regex). ([source](https://cwe.mitre.org/data/definitions/185.html))

### `SEC-279` — overly_restrictive_extension_regex (`PRIMARY`)
- **DON'T:** DO NOT enforce security policies using end-of-string extension regexes when the server evaluates multi-extension filenames.
- **WHEN:** When an upstream filter checks trailing file extensions while a web server like Apache resolves earlier extensions.
- **WHY:** A regex anchored strictly to the final extension ignores filenames with an extra trailing suffix, allowing uploaded or requested files to bypass the filter while still being executed by the server's handler equivalence rules.
- **PROOF:** CWE-186; CVE-2005-1604 (multi-extension filename bypassing strict trailing PHP regex while still parsed as PHP by Apache). ([source](https://cwe.mitre.org/data/definitions/186.html))

### `SEC-280` — partial_string_comparison (`PRIMARY`)
- **DON'T:** NEVER use prefix-only, bounded-length, or partial-token string comparisons for access control, parsing, or TLS validation.
- **WHEN:** When comparing directory paths, protocol command arguments, or non-FQDN URIs against TLS certificate hostnames.
- **WHY:** Examining only a prefix or partial segment causes restricted directories sharing a public prefix, truncated commands, or partial hostnames to falsely match trusted values, causing auth bypass, OOB corruption, or cert spoofing.
- **PROOF:** CWE-187; CVE-2014-6394 (restricted directory access via partial prefix match), CVE-2004-1012 (IMAP parser partial command match causing OOB corruption), CVE-2004-0765 (non-FQDN hostname TLS certificate spoofing). ([source](https://cwe.mitre.org/data/definitions/187.html))

### `SEC-281` — integer_underflow_length_math (`PRIMARY`)
- **DON'T:** NEVER subtract header sizes or offsets from untrusted packet lengths without first verifying the minuend is greater or equal.
- **WHEN:** When computing remaining payload or buffer lengths from network packets or user-controlled length fields.
- **WHY:** An untrusted length smaller than the subtracted constant underflows below zero, wrapping unsigned counters to near-maximum values or producing negative signed lengths that corrupt downstream bounds checks.
- **PROOF:** CWE-191; CVE-2004-0816 (firewall integer underflow via malformed packet), CVE-2004-1002 (packet with invalid length), CVE-2005-0199 (long input causing incorrect length calculation). ([source](https://cwe.mitre.org/data/definitions/191.html))

### `SEC-282` — integer_coercion_error_masking (`PRIMARY`)
- **DON'T:** DO NOT cast, truncate, or coerce signed error-returning integers into narrower or unsigned types before checking for errors.
- **WHEN:** When propagating return codes, sizes, or offsets across functions with mismatched signedness or integer bit-widths.
- **WHY:** Type coercion strips the sign bit or truncates sentinel values, converting a negative error code into a valid or large positive integer that bypasses error handling and triggers out-of-bounds memory writes.
- **PROOF:** CWE-192; CVE-2022-2639 (integer coercion error masking negative error return and leading to CWE-787 out-of-bounds write). ([source](https://cwe.mitre.org/data/definitions/192.html))

### `SEC-283` — helpdesk_social_engineering (`PRIMARY`)
- **DON'T:** NEVER authenticate internal employees or authorize remote-access tool sessions based on inbound caller ID matching your main corporate phone number.
- **WHEN:** When employees or helpdesk staff handle inbound phone requests for credential resets, MFA enrollment, or remote support access.
- **WHY:** Threat actors spoof the organization's main corporate telephone number and impersonate internal personnel to trick employees into granting remote access and valid credentials, enabling server-level exfiltration of patient, employee, and credentialed provider data.
- **PROOF:** Astrana Health, Inc. (ASTH) Form 8-K (filed 2026-09-23): attackers spoofed the company's main corporate telephone number and impersonated personnel to gain unauthorized system access, forcing credential resets, remote-access tool restrictions, clean-backup restores, and a material-incident determination. ([source](https://www.sec.gov/Archives/edgar/data/1083446/000110465926109813/asth-20260922x8k.htm))

### `SEC-284` — vulnerability_disclosure_opsec (`PRIMARY`)
- **DON'T:** NEVER store details of unpatched or undisclosed product vulnerabilities on the same engineering knowledge management platform as general source development.
- **WHEN:** When engineering teams track pre-disclosure vulnerability research, patches, or security advisories alongside internal product development environments.
- **WHY:** A threat actor maintaining long-term persistent access to the product development network and engineering wiki exfiltrates both source code and pre-patch vulnerability documentation simultaneously, handing adversaries ready-made exploit targets before fixes ship.
- **PROOF:** F5, Inc. (FFIV) Form 8-K (filed 2025-10-15): a nation-state actor maintained long-term persistent access to the BIG-IP product development environment and engineering knowledge management platform, exfiltrating BIG-IP source code and information about undisclosed vulnerabilities under active work. ([source](https://www.sec.gov/Archives/edgar/data/1048695/000104869525000149/ffiv-20251015.htm))

### `SEC-285` — engineering_data_segregation (`PRIMARY`)
- **DON'T:** NEVER store customer-specific production configurations or implementation architectures inside internal engineering wikis or knowledge management systems.
- **WHEN:** When support, field engineering, or R&D teams document customer deployments for troubleshooting outside hardened CRM or support-case vaults.
- **WHY:** Even when CRM, financial, and support-case systems remain completely uncompromised, persistent access to lower-tier engineering knowledge platforms exposes bespoke customer topologies and implementation details to external adversaries.
- **PROOF:** F5, Inc. (FFIV) Form 8-K (filed 2025-10-15): despite zero evidence of compromise to CRM, financial, support case management, or iHealth systems, files exfiltrated from F5's engineering knowledge management platform exposed configuration or implementation details for a subset of customers. ([source](https://www.sec.gov/Archives/edgar/data/1048695/000104869525000149/ffiv-20251015.htm))

### `SEC-286` — persistent_apt_containment (`PRIMARY`)
- **DON'T:** DO NOT treat uncompromised CI/CD build pipelines or absence of source-code tampering as evidence that an APT intrusion caused no downstream customer exposure.
- **WHEN:** When investigating long-term persistent access inside software-vendor development networks and triaging customer notification obligations.
- **WHY:** Nation-state actors can conduct silent read-only espionage over months without modifying a single commit or build artifact, harvesting proprietary source code, undisclosed vulnerability records, and customer configurations while supply-chain integrity checks remain clean.
- **PROOF:** F5, Inc. (FFIV) Form 8-K (filed 2025-10-15): independent cybersecurity reviews validated no modification to F5's source code or build and release pipelines, yet persistent read access still exfiltrated BIG-IP source code, undisclosed bug data, and customer implementation files. ([source](https://www.sec.gov/Archives/edgar/data/1048695/000104869525000149/ffiv-20251015.htm))

### `SEC-287` — vendor_incident_monitoring (`PRIMARY`)
- **DON'T:** NEVER close incident response or clear patient/customer data exposure based on a software vendor's initial "no evidence of compromise" forensic update.
- **WHEN:** When a third-party SaaS provider or multi-tenant software vendor discloses a security incident while its forensic investigation remains ongoing.
- **WHY:** Multi-tenant vendor forensic attribution often lags initial intrusion detection by half a year or more; relying on preliminary negative findings prematurely ends breach-notification readiness, credit-monitoring planning, and regulatory preservation.
- **PROOF:** The Oncology Institute, Inc. (TOI) Form 8-K (filed 2026-05-22): in a Nov 6, 2025 voluntary disclosure its software vendor could not confirm any patient PI compromise, but over six months later (May 20, 2026) Kroll notified TOI that unauthorized access to patient-data systems had occurred. ([source](https://www.sec.gov/Archives/edgar/data/1799191/000107997326000721/toi_8k.htm))

### `SEC-288` — third_party_saas_resilience (`PRIMARY`)
- **DON'T:** DO NOT assume third-party SaaS incident recovery is complete when primary DMS/CRM login access returns while downstream integrations remain unverified.
- **WHEN:** When enterprise revenue workflows depend on a core multi-module SaaS platform (DMS, CRM, inventory, leads) and third-party API integrations.
- **WHY:** Even after primary portal access is restored, broken lead-management modules, inventory feeds, and third-party application integrations prolong operational degradation for weeks, compounding revenue loss and manual transaction overhead across locations.
- **PROOF:** Sonic Automotive, Inc. (SAH) Form 8-K/A (filed 2024-08-05): following the June 19, 2024 CDK Global cyberattack, even after DMS and CRM access returned, broken customer-lead apps, inventory management apps, and third-party integrations disrupted operations throughout July and cut Q2 GAAP diluted EPS by ~$0.64 (vs. $1.18 reported). ([source](https://www.sec.gov/Archives/edgar/data/1043509/000104350924000063/sah-20240705.htm))

### `SEC-289` — it_ot_segmentation (`PRIMARY`)
- **DON'T:** NEVER couple global manufacturing, sterilization, and distribution-center fulfillment to a shared corporate IT network plane without locally autonomous fallback.
- **WHEN:** When operating multi-site physical manufacturing, medical sterilization, and high-volume order fulfillment dependent on centralized operating applications.
- **WHY:** A single corporate IT intrusion or containment network outage simultaneously blinds factory scheduling, sterilization operations, and order-shipping workflows worldwide, causing multi-week supply disruptions severe enough to break quarterly and full-year financial guidance.
- **PROOF:** Boston Scientific Corp (BSX) Form 8-K (filed 2026-09-08): the August 25, 2026 IT network outage blocked operating systems and business applications, halting manufacturing, sterilization, and customer order shipping globally and forcing BSX to warn it is unlikely to meet Q3 and full-year 2026 net sales growth and adjusted EPS guidance. ([source](https://www.sec.gov/Archives/edgar/data/885725/000088572526000059/bsx-20260907.htm))

### `SEC-290` — ot_containment_blast_radius (`PRIMARY`)
- **DON'T:** DO NOT allow industrial plant operations to share unisolated trust boundaries with corporate IT systems that require emergency offline containment during breaches.
- **WHEN:** When an enterprise operates heavy manufacturing facilities whose production applications sit on or adjacent to corporate IT networks.
- **WHY:** When a threat actor compromises corporate IT, incident responders cannot guarantee lateral containment without taking potentially affected applications offline, forcing management to proactively halt physical production across multiple industrial plants.
- **PROOF:** Nucor Corp (NUE) Form 8-K/A (filed 2025-06-20): illegal access to corporate IT systems and emergency offline containment limited access to IT applications supporting facility operations, forcing Nucor to temporarily and proactively halt production operations at various steel-making locations. ([source](https://www.sec.gov/Archives/edgar/data/73309/000119312525143135/d926586d8ka.htm))

### `SEC-291` — containment_business_continuity (`PRIMARY`)
- **DON'T:** NEVER rely on ad-hoc offline workarounds and emergency Internet isolation as a non-material containment posture for reporting-dependent business applications.
- **WHEN:** When incident response requires severing Internet connectivity and shutting down internal servers to evict an unauthorized third party.
- **WHY:** Even when manual offline workarounds sustain certain physical operations, prolonged loss of interconnected business applications and financial/operating reporting systems accumulates operational friction that crosses into material business disruption within weeks.
- **PROOF:** Crimson Wine Group, Ltd (CWGL) Form 8-K/A (filed 2024-07-25): after initially being unable to assess materiality on July 5, CWGL determined on July 25 that shutting down systems to isolate operations from the Internet and losing access to financial/operating reporting apps likely had a material impact despite offline workarounds. ([source](https://www.sec.gov/Archives/edgar/data/1562151/000156215124000032/cwgl-20240725.htm))

### `SEC-292` — recovery_time_objective (`PRIMARY`)
- **DON'T:** DO NOT assume restricting a breached IT environment to "essential business operations" ensures rapid restoration of financial and operating reporting systems.
- **WHEN:** When recovering from file-encryption ransomware where forensic containment restricts IT access while systems are rebuilt.
- **WHY:** Forensic investigation, credential hardening, and clean restoration create a multi-week recovery tail where secondary corporate applications—especially financial close and operating reporting pipelines—remain inaccessible long after initial triage.
- **PROOF:** ENGlobal Corp (ENGC) Form 8-K/A (filed 2025-01-27): after detecting data-file encryption on November 25, 2024 and restricting IT access to contain the breach, ENGlobal lost access to business applications supporting corporate functions and financial/operating reporting for approximately six weeks. ([source](https://www.sec.gov/Archives/edgar/data/933738/000165495425000798/eng_8ka.htm))

### `SEC-293` — breach_litigation_materiality (`PRIMARY`)
- **DON'T:** NEVER equate zero operational or financial-reporting downtime with low breach severity or negligible legal exposure when PII/PHI is exfiltrated.
- **WHEN:** When unauthorized actors exfiltrate patient, employee, or provider records without encrypting servers or disrupting business-system availability.
- **WHY:** Pure-exfiltration extortion threats trigger statutory breach-notification duties and immediate plaintiff-bar filings—within days of an initial Form 8-K—exposing the organization to negligence class actions even with uninterrupted system uptime.
- **PROOF:** Nutex Health Inc. (NUTX) Form 8-K (filed 2026-08-31): despite zero material impact on operations or financial reporting systems, attackers threatened to post exfiltrated PII/PHI externally, and Haley v. Nutex Health, Inc. (Case No. 4:26-cv-07197, S.D. Tex.) was filed Aug 27—three days after the Aug 24 Prior 8-K. ([source](https://www.sec.gov/Archives/edgar/data/1479681/000162828026059602/nutx-20260831.htm))

### `SEC-294` — logistics_peripheral_resilience (`PRIMARY`)
- **DON'T:** DO NOT omit auxiliary fulfillment workflows like billing and shipping-label generation from isolated immutable backup and continuity drills.
- **WHEN:** When designing ransomware recovery plans focused primarily on core ERP databases or manufacturing floor uptime.
- **WHY:** Modern intrusions steal and destroy data rather than merely encrypting it, and losing auxiliary billing or label-making systems stalls customer deliveries and creates prolonged forensic PII-triage liability even when core operations continue.
- **PROOF:** UFP Technologies, Inc. (UFPT) Form 8-K (filed 2026-02-24): the Feb 14, 2026 cyber incident stole or destroyed company data and impaired billing and label making for customer deliveries across many IT systems, requiring contingency plan execution even though overall operations continued. ([source](https://www.sec.gov/Archives/edgar/data/914156/000162828026011152/ufpt-20260219.htm))

### `SEC-295` — double_extortion_triage (`PRIMARY`)
- **DON'T:** NEVER close an encryption-ransomware incident upon verifying backup restoration and data integrity without completing full file-level exfiltration forensics.
- **WHEN:** When threat actors deploy encryption across corporate IT systems and backups successfully restore internal application availability.
- **WHY:** Actors combine encryption with silent exfiltration of files containing personal information; even after attacker eviction and full integrity verification of restored backups, unmapped PII scope inside stolen files leaves regulatory and notification liability unresolved.
- **PROOF:** Brandywine Realty Trust (BDN) Form 8-K/A (filed 2024-05-28): after detecting May 1, 2024 encryption and exfiltration, BDN removed the third party, restored access, and confirmed data completeness and integrity, yet its investigation into the scope of personal information in exfiltrated files remained ongoing weeks later. ([source](https://www.sec.gov/Archives/edgar/data/790816/000119312524147625/d774339d8ka.htm))

### `SEC-296` — incident_recovery_and_eradication (`PRIMARY`)
- **DON'T:** NEVER restore a compromised web server from backups directly onto the existing hosting infrastructure before auditing and patching the initial access vector.
- **WHEN:** After a public-facing web property suffers defacement or unauthorized file modification and clean pre-incident backups are available.
- **WHY:** Restoring data from backups leaves the underlying server, credentials, or platform vulnerability intact, allowing the attacker to immediately re-exploit the same entry point and re-deface the site, forcing an emergency full takedown and migration onto a new server and hosting platform.
- **PROOF:** Wytec International, Inc. Form 8-K (2025-08-29) and Form 8-K/A (2026-02-03): after wytecintl.com was defaced on August 25, 2025 and restored from backups, the bad actor defaced the website again, forcing a takedown and full rebuild on a new server and hosting platform. ([source](https://www.sec.gov/Archives/edgar/data/1560143/000168316826000732/wytec_8ka1.htm))

### `SEC-297` — forensic_attribution_and_remediation (`PRIMARY`)
- **DON'T:** DO NOT condition platform rebuilds, hosting migrations, or security hardening timelines on law enforcement identifying the threat actor.
- **WHEN:** Following an unattributed website compromise or extortionless defacement where the attacker makes no contact or ransom demand.
- **WHY:** External attackers frequently leave zero attribution trail and never initiate contact, causing law enforcement investigations to close without identifying a source; delaying architectural replacement until attribution arrives leaves production assets exposed or offline.
- **PROOF:** Wytec International, Inc. Form 8-K/A (2026-02-03): authorities closed the investigation into the August 25, 2025 wytecintl.com defacement without identifying the source, and the bad actor made no contact with the company. ([source](https://www.sec.gov/Archives/edgar/data/1560143/000168316826000732/wytec_8ka1.htm))

### `SEC-298` — business_continuity_blast_radius (`PRIMARY`)
- **DON'T:** NEVER assume a marketing website compromise has zero near-term commercial impact just because internal back-office IT systems remain separate.
- **WHEN:** Operating a public web domain that supports registration, communications, or credibility for time-bound live seminars or client events.
- **WHY:** Taking a defaced domain offline behind a temporary static placeholder breaks active customer-facing workflows and reputational trust right before scheduled milestones, forcing outright cancellation of commercial events and compounding financial losses.
- **PROOF:** Wytec International, Inc. Form 8-K (2025-08-29): taking wytecintl.com offline on August 25, 2025 behind a temporary page after repeated defacement forced the company to cancel a seminar scheduled for September 2, 2025. ([source](https://www.sec.gov/Archives/edgar/data/1560143/000168316825006583/wytec_8k.htm))

### `SEC-299` — perimeter_vendor_supply_chain (`PRIMARY`)
- **DON'T:** DO NOT treat commercially managed third-party firewall services as immune to untargeted exploitation or omit them from ransomware blast-radius plans.
- **WHEN:** Relying on a commercially available third-party firewall service provider to protect internal IT and manufacturing networks.
- **WHY:** Attackers opportunistically scan and exploit vulnerabilities across commercial firewall fleets without targeting the victim specifically, pivoting directly through the perimeter into internal communications, shipping, receiving, and manufacturing production.
- **PROOF:** Data I/O Corporation Form 8-K (2025-09-10): the August 16, 2025 ransomware incident was not targeted and originated from a vulnerability of a commercially available third-party firewall service provider, disrupting communications, shipping, receiving, and manufacturing. ([source](https://www.sec.gov/Archives/edgar/data/351998/000165495425010613/daio_8k.htm))

### `SEC-300` — sec_materiality_and_cost_accounting (`PRIMARY`)
- **DON'T:** NEVER classify a contained ransomware outage as financially immaterial solely because zero customer revenue was lost during downtime.
- **WHEN:** Evaluating SEC Form 8-K Item 1.05 financial materiality for an issuer after external incident response and system restoration complete.
- **WHY:** Third-party forensic investigation, remediation, and IT restoration expenses hit operating expenses immediately in the quarter incurred and can independently create a material impact on financial condition and results of operations even with zero lost sales.
- **PROOF:** Data I/O Corporation Form 8-K (2025-09-10): despite reporting that no revenue appeared lost from its August 16, 2025 ransomware incident, Data I/O estimated $388,000 in Q3 2025 remediation, restoration, and investigation expenses likely to materially impact financial condition and results of operations. ([source](https://www.sec.gov/Archives/edgar/data/351998/000165495425010613/daio_8k.htm))

### `SEC-301` — double_extortion_materiality_escalation (`PRIMARY`)
- **DON'T:** NEVER treat an initial non-material ransomware encryption assessment at a subsidiary as final before ruling out delayed data exfiltration or unauthorized disclosure.
- **WHEN:** Detecting localized file encryption at an international subsidiary where core business operations initially appear undisrupted during containment.
- **WHY:** Threat actors frequently follow initial encryption with unauthorized disclosure of exfiltrated corporate data days later; once disclosure surfaces, a previously non-material operational event escalates into a material cybersecurity incident triggering SEC Item 1.05 reporting and statutory breach notices.
- **PROOF:** Trio-Tech International Form 8-K (2026-03-20): management initially determined a March 11, 2026 Singapore subsidiary ransomware file-encryption event was not material, but reversed course after unauthorized disclosure of company data occurred on March 18, 2026. ([source](https://www.sec.gov/Archives/edgar/data/732026/000143774926009193/trt20260320_8k.htm))

### `SEC-302` — cyber_liquidity_and_debt_covenants (`PRIMARY`)
- **DON'T:** NEVER size cyber incident working-capital reserves assuming cash inflows resume on the same schedule as front-line product production and delivery.
- **WHEN:** Recovering from a network-wide ransomware encryption event in a leveraged enterprise reliant on automated back-office billing and collections.
- **WHY:** Even after primary production and distribution restart, multi-week delays in restoring automated client billing, collections, and vendor payments starve short-term liquidity while insurance reimbursements lag retainers, forcing emergency lender and landlord payment waivers to fund remediation.
- **PROOF:** Lee Enterprises, Inc. Form 8-K (2025-03-06): over a month after its February 3, 2025 attack, production had resumed while client billing, collections, and vendor payments remained delayed, forcing Lee to obtain March 2025 interest and lease waivers from sole lender BH Finance LLC and BH Media Group. ([source](https://www.sec.gov/Archives/edgar/data/58361/000162828025010944/lee-20250212.htm))

### `SEC-303` — forensic_pii_discovery_latency (`PRIMARY`)
- **DON'T:** DO NOT promise customers, regulators, or investors a definitive PII exposure determination on the same timeline as core application recovery.
- **WHEN:** Responding to a combined encryption-and-exfiltration attack where threat actors removed files prior to containment.
- **WHY:** Restoring encrypted production systems takes priority to resume operations, whereas file-level forensic inspection to determine whether exfiltrated archives contain personally identifiable information requires weeks of analysis after operational recovery.
- **PROOF:** Lee Enterprises, Inc. Form 8-K (2025-03-06): by March 6, 2025—over four weeks after the February 3, 2025 encryption and exfiltration attack—all products were being produced and distributed, yet forensic analysis of whether PII was taken still required several additional weeks. ([source](https://www.sec.gov/Archives/edgar/data/58361/000162828025010944/lee-20250212.htm))

### `SEC-304` — post_ransomware_degraded_operations (`PRIMARY`)
- **DON'T:** NEVER equate resuming product production and distribution with full operational recovery after enterprise workflow automation has been encrypted.
- **WHEN:** Operating under manual workarounds while third-party security vendors rebuild encrypted back-office and production automation.
- **WHY:** Losing automated scheduling and enterprise workflows compresses operating timelines, forcing reduced product depth while leaving multi-week backlogs across client invoicing, accounts receivable collections, and vendor disbursements.
- **PROOF:** Lee Enterprises, Inc. Form 8-K (2025-03-06): despite producing and distributing all products by March 6, 2025 following the February 3, 2025 attack, Lee suffered limited product depth due to tightened schedules alongside ongoing delays in billing, collections, and vendor payments. ([source](https://www.sec.gov/Archives/edgar/data/58361/000162828025010944/lee-20250212.htm))

### `SEC-305` — exfiltration_scope_verification (`PRIMARY`)
- **DON'T:** DO NOT conflate zero ongoing unauthorized network activity and full global operational restart with knowing the scope of exfiltrated data.
- **WHEN:** All attacker sessions have been evicted and global manufacturing and commercial sites are fully operational after a multi-day intrusion.
- **WHY:** Immediate global network isolation stops active lateral movement within hours, but reconstructing what files were staged and exfiltrated prior to containment relies on slow post-incident forensic review that persists weeks after operations normalize.
- **PROOF:** West Pharmaceutical Services, Inc. Form 8-K (2026-05-20): although no unauthorized activity was observed after May 5, 2026 and all global manufacturing and commercial sites were fully operational by May 20, the investigation into the extent of exfiltrated data remained ongoing. ([source](https://www.sec.gov/Archives/edgar/data/105770/000010577026000077/wst-20260507.htm))

### `SEC-306` — it_ot_containment_coupling (`PRIMARY`)
- **DON'T:** NEVER assume manufacturing production, shipping, and receiving can keep running independently when enterprise IT networks must be severed for containment.
- **WHEN:** Executing an emergency network-wide offline isolation protocol in a global manufacturing enterprise after ransomware device encryption.
- **WHY:** Physical plant production, shipping, and receiving rely on shared enterprise IT infrastructure; pulling the network offline immediately halts logistics and production with an indeterminate full-restoration timeline while preliminary forensics uncover taken files.
- **PROOF:** Sensata Technologies Holding plc Form 8-K (2025-04-09): proactively taking its network offline after the April 6, 2025 ransomware encryption disrupted shipping, receiving, and manufacturing production with an unknown full-restoration timeline, while preliminary forensics found files were taken. ([source](https://www.sec.gov/Archives/edgar/data/1477294/000147729425000047/st-20250406.htm))

### `SEC-307` — regulatory_disclosure_and_materiality (`PRIMARY`)
- **DON'T:** DO NOT treat an initial expectation of immateriality for the current quarter as a permanent safe harbor while exfiltrated files remain unreviewed.
- **WHEN:** Filing an initial SEC Form 8-K Item 1.05 within days of a ransomware incident where preliminary forensics indicate files were taken.
- **WHY:** Prior closed-quarter results remain insulated and near-term disruption may look contained, yet unreviewed exfiltrated files can trigger statutory individual and regulatory notifications and reverse the company's materiality determination later.
- **PROOF:** Sensata Technologies Holding plc Form 8-K (2025-04-09): despite expecting Q1 2025 results within or above guidance and initially not expecting material Q2 2025 impact, Sensata disclosed that ongoing review of taken files could trigger individual/regulatory notifications and a future materiality determination. ([source](https://www.sec.gov/Archives/edgar/data/1477294/000147729425000047/st-20250406.htm))

### `SEC-308` — regulatory_notification_timing (`PRIMARY`)
- **DON'T:** NEVER delay notifying federal, state, and consumer-protection regulators until forensic investigators produce conclusive root-cause evidence.
- **WHEN:** Experiencing a material operational cyber outage affecting manufacturing, shipping, and back-office systems under statutory notice regimes.
- **WHY:** Initial forensic triage frequently yields no conclusive evidence during the first week of an outage, whereas statutory law-enforcement and consumer-protection notification clocks run independently and expose the company to compliance penalties if delayed.
- **PROOF:** National Presto Industries, Inc. Form 8-K (2025-03-06): five days after its March 1, 2025 cyber outage, despite identifying no conclusive forensic evidence yet, the company had already notified law enforcement and initiated federal, state, and consumer-protection regulatory notices. ([source](https://www.sec.gov/Archives/edgar/data/80172/000143774925006475/npk20250306_8k.htm))

### `SEC-309` — cpu_hardware_trust_boundaries (`PRIMARY`)
- **DON'T:** DO NOT blindly trust x86 processor hardware to reliably enforce OS or sandbox security boundaries without independent hardware auditing.
- **WHEN:** When designing high-assurance software sandboxes, OS kernels, or threat models that treat the underlying CPU as an infallible root of trust.
- **WHY:** Modern x86 CPUs exhibit the same flaw classes as software—silicon bugs causing data corruption or lockups (Haswell disabled transactional memory, Skylake hyper-threading bugs, Ryzen heavy-mode crashes), kernel privilege escalation, and cache-poisoning/memory-sinkhole attacks escalating into System Management Mode (SMM)—allowing attackers to bypass software-level isolation from below.
- **PROOF:** Christopher Domas (Battelle Memorial Institute, Black Hat "Breaking the x86 Instruction Set") cites Intel Appendix H secret docs, Haswell TSX disablement, Skylake hyper-threading data corruption, Ryzen lockups, and SMM memory-sinkhole privilege escalation. ([source](https://www.youtube.com/watch?v=KrksBdWcZgQ))

### `SEC-310` — x86_opcode_map_completeness (`PRIMARY`)
- **DON'T:** NEVER treat Intel Software Developer Manual (SDM Vol 2) opcode maps or vendor reference specifications as an exhaustive list of executable x86 instructions.
- **WHEN:** When auditing x86 binaries, emulators, or hardware security boundaries where unrecognized byte sequences are assumed to be inert or unimplemented.
- **WHY:** Vendor opcode maps intentionally omit proprietary functionality (leaving visible gaps in the SDM Vol 2 tables) and vendors/emulators have shipped undocumented privileged or backdoored instructions—such as x86's undocumented ICE breakpoint and loadall instructions or Microsoft's x86 emulator redefining ud0—leaving unmapped opcodes executable behind the specification's back.
- **PROOF:** Christopher Domas (Black Hat, "Breaking the x86 Instruction Set") shows visible gaps in Intel SDM Vol 2 opcode maps alongside undocumented ICE breakpoint, loadall, and Microsoft x86 emulator ud0 redefinition examples. ([source](https://www.youtube.com/watch?v=KrksBdWcZgQ))

### `SEC-311` — x86_isa_brute_force_fuzzing (`PRIMARY`)
- **DON'T:** NEVER attempt exhaustive brute-force enumeration across the full 15-byte x86 instruction encoding space to discover undocumented opcodes.
- **WHEN:** When scanning a variable-length CISC architecture like x86 (where instructions range from 1 byte like 0x40 up to 15 bytes) rather than a fixed-width RISC ISA.
- **WHY:** Exhaustive enumeration works on small fixed-width RISC ISAs, but allowing up to 15-byte instructions creates roughly 1.3 undecillion (1.3 × 10^36) possible byte sequences, making flat brute-force execution physically impossible in any practical scan window.
- **PROOF:** Christopher Domas (Black Hat, "Breaking the x86 Instruction Set") contrasts RISC instruction scanning with x86's 1-to-15-byte variable encodings, calculating ~1.3 × 10^36 possible 15-byte instructions. ([source](https://www.youtube.com/watch?v=KrksBdWcZgQ))

### `SEC-312` — x86_isa_random_fuzzing (`PRIMARY`)
- **DON'T:** DO NOT rely on purely random instruction generation to fuzz the x86 instruction set for undocumented hardware instructions.
- **WHEN:** When testing live x86 silicon to achieve coverage over complex multi-byte prefixes, overrides, and opcode combinations.
- **WHY:** Random byte generation across a 1.3 × 10^36 instruction space spends virtually its entire budget mutating non-structural register and immediate operand bytes, producing extremely poor opcode coverage and missing multi-byte hidden instructions.
- **PROOF:** Christopher Domas (Black Hat, "Breaking the x86 Instruction Set") demonstrates why random instruction fuzzing fails to cover variable-length x86 encodings before introducing Sandsifter's length-driven search. ([source](https://www.youtube.com/watch?v=KrksBdWcZgQ))

### `SEC-313` — x86_isa_doc_guided_fuzzing (`PRIMARY`)
- **DON'T:** DO NOT guide x86 hardware instruction fuzzing or search heuristics using the manufacturer's reference documentation.
- **WHEN:** When auditing an x86 processor specifically to uncover hidden, proprietary, or unacknowledged instructions outside the published ISA.
- **WHY:** Manufacturer specifications intentionally exclude secret functionality and leave gaps in opcode tables; anchoring a fuzzer's search space to documented encodings guarantees you lose from the start by skipping the exact undocumented instructions you are trying to find.
- **PROOF:** Christopher Domas (Black Hat, "Breaking the x86 Instruction Set") warns that documentation-guided fuzzing fails immediately because Intel SDM and Intel Appendix H withhold secret processor behavior. ([source](https://www.youtube.com/watch?v=KrksBdWcZgQ))

### `SEC-314` — x86_opcode_gap_naive_fuzzing (`PRIMARY`)
- **DON'T:** DO NOT limit hidden-instruction fuzzing to naive probing around the single-byte gaps visible in Intel SDM opcode map tables.
- **WHEN:** When investigating unmapped entries in x86 opcode tables to uncover complex multi-byte undocumented instructions.
- **WHY:** Opcode map gaps only indicate the first byte of an instruction encoding; any complex multi-byte instruction hidden inside a gap still spans up to 14 additional prefix, addressing, or immediate bytes that naive gap-targeted brute force cannot cover.
- **PROOF:** Christopher Domas (Black Hat, "Breaking the x86 Instruction Set") notes that opcode map gaps only reveal the leading byte, making naive gap-focused fuzzing ineffective for complex multi-byte instructions. ([source](https://www.youtube.com/watch?v=KrksBdWcZgQ))

### `SEC-315` — x86_isa_dfs_length_tunneling (`PRIMARY`)
- **DON'T:** DO NOT exhaustively iterate trailing operand or immediate bytes once an x86 candidate instruction's length and exception behavior stop changing.
- **WHEN:** When enumerating the x86 instruction set via live execution (e.g., Sandsifter) to collapse the 15-byte search space into a tractable scan.
- **WHY:** Bytes that do not alter instruction length or exception behavior are merely register or immediate operands rather than structural decoding bytes; failing to roll over after 256 values and backtrack via depth-first tunneling leaves you trapped in 1.3 × 10^36 combinations instead of compressing the search to ~100 million structural encodings (~1 day).
- **PROOF:** Christopher Domas (Black Hat, "Breaking the x86 Instruction Set") shows Sandsifter's DFS byte-tunneling reduces 1.3 × 10^36 15-byte combinations to ~100 million instructions scannable in about a day. ([source](https://www.youtube.com/watch?v=KrksBdWcZgQ))

### `SEC-316` — x86_undocumented_disassembler_oracle (`PRIMARY`)
- **DON'T:** DO NOT use a software disassembler as the oracle for determining candidate instruction byte lengths during x86 ISA fuzzing.
- **WHEN:** When implementing length-feedback tunneling to detect structural opcode boundaries across arbitrary 15-byte x86 instruction buffers.
- **WHY:** Disassemblers are built strictly from published instruction specifications and cannot decode undocumented instructions, so they fail or misclassify the exact hidden opcodes the hardware fuzzer is trying to measure and isolate.
- **PROOF:** Christopher Domas (Black Hat, "Breaking the x86 Instruction Set") explains that Sandsifter cannot use a disassembler to measure x86 instruction length because undocumented instructions are unknown to disassemblers. ([source](https://www.youtube.com/watch?v=KrksBdWcZgQ))

### `SEC-317` — x86_trap_flag_length_detection (`PRIMARY`)
- **DON'T:** DO NOT rely solely on the x86 Trap Flag (subtracting old IP from new IP in a single-step handler) to measure instruction length during CPU fuzzing.
- **WHEN:** When executing arbitrary 15-byte byte sequences on an x86 processor to observe each instruction's decoded byte length.
- **WHY:** The Trap Flag only delivers the post-instruction pointer after an instruction executes without faulting; any instruction that triggers a fault jumps to the fault handler without advancing IP/EIP/RIP, causing Trap-Flag-only measurement to fail on every faulting encoding.
- **PROOF:** Christopher Domas (Black Hat, "Breaking the x86 Instruction Set") highlights the Trap Flag catch in Sandsifter: subtracting new vs. old instruction pointer fails whenever an executed instruction faults. ([source](https://www.youtube.com/watch?v=KrksBdWcZgQ))

### `SEC-319` — web_pii_html_exposure (`PRIMARY`)
- **DON'T:** NEVER embed unmasked PII such as Social Security Numbers directly in server-rendered HTML or client-side page source.
- **WHEN:** When serving web pages displaying or referencing user records backed by sensitive personal identifiers.
- **WHY:** Anyone with a browser can press F12 or View Source to read the raw HTML payload in plain text, exposing the entire dataset (such as every state teacher's SSN) without needing an exploit or server compromise.
- **PROOF:** HN practitioner mooreds in "Tell HN: Scribd Breached" citing the Missouri state website incident where pressing F12 in a browser exposed all teachers' SSNs in plain text in the HTML. ([source](https://news.ycombinator.com/item?id=50312756))

### `SEC-323` — byod_home_network_prod_access (`PRIMARY`)
- **DON'T:** DO NOT allow DevOps or engineering staff to access production infrastructure from personal devices or unmanaged home networks.
- **WHEN:** When provisioning administrative, SSH, VPN, or cloud console access paths to production environments.
- **WHY:** Threat actors compromise unmanaged personal machines via the home network, pivot onto the engineer's personal workstation, and ride their active production access straight into corporate cloud infrastructure, as occurred in the LastPass breach.
- **PROOF:** HN practitioner dogman144 in "Show HN: Tracecat – Open-source security alert automation / SOAR alternative" citing the LastPass compromise where a DevOps engineer's personal device was leveraged to access production. ([source](https://news.ycombinator.com/item?id=39819458))

### `SEC-324` — engineer_home_network_attack_surface (`PRIMARY`)
- **DON'T:** NEVER run unpatched, internet-facing consumer or hobby services (such as a personal Plex server) on a home network used by privileged engineers.
- **WHEN:** When an engineer with production cloud credentials works remotely or shares a home LAN with personal self-hosted servers.
- **WHY:** An unpatched self-hosted server exposes a direct initial entry point into the home LAN, allowing attackers to pivot laterally onto the engineer's workstation and harvest or hijack production access.
- **PROOF:** HN practitioner dogman144 in "Show HN: Tracecat – Open-source security alert automation / SOAR alternative" detailing how the LastPass threat actor entered via a DevOps engineer's unpatched personal Plex server and pivoted to production. ([source](https://news.ycombinator.com/item?id=39819458))

### `SEC-333` — remote_access_protocol_security (`PRIMARY`)
- **DON'T:** DO NOT rely on SSH over unauthenticated TCP for session resilience against active network attackers when single-packet connection termination is unacceptable.
- **WHEN:** Maintaining remote administrative sessions across untrusted or adversarial network paths where availability matters.
- **WHY:** Because SSH carries its encrypted stream over unauthenticated TCP rather than authenticating every datagram like Mosh, an attacker can terminate an entire SSH session by injecting a single forged TCP RST packet.
- **PROOF:** HN veteran acct1771 quoting Mosh's protocol comparison in the Matrix.org security breach post-mortem thread explaining TCP RST attacks against SSH versus Mosh's per-datagram authentication. ([source](https://news.ycombinator.com/item?id=19857744))

### `SEC-338` — elevator_mechanical_space_safety (`PRIMARY`)
- **DON'T:** NEVER enter elevator car tops, hoistways, pits, or motor/machine rooms during a physical penetration test or urban exploration without formal mechanic training and safety controls.
- **WHEN:** When conducting physical security assessments or facility exploration around traction or hydraulic elevator shafts.
- **WHY:** While automatic passenger mode completes ~30 million daily NYC trips safely, elevator fatalities overwhelmingly occur inside mechanical spaces where uncoordinated cab movement or descending counterweights fatally crush occupants.
- **PROOF:** Deviant Ollam and Howard Payne (SecTor 2014, "Elevator Hacking") cite NYC elevator fatality patterns and show documentary footage of car-top intruders struck by a moving counterweight. ([source](https://www.youtube.com/watch?v=QM13-o1Fcxc))

### `SEC-339` — conveyance_machinery_tampering_liability (`PRIMARY`)
- **DON'T:** DO NOT perform stunts or physical interference on operating escalators or elevator door/sill mechanisms under the assumption that non-lethal speeds make tampering low-risk.
- **WHEN:** When testing or fooling around on live building conveyances such as escalators or moving elevator cabs.
- **WHY:** Even a 1-inch gap between an elevator car sill and landing floor can trap and sever a limb, while damaging escalator drive machinery during stunts triggers costly restitution and felony criminal mischief charges.
- **PROOF:** Deviant Ollam and Howard Payne (SecTor 2014, "Elevator Hacking") present a real leg-entrapment injury in a 1-inch car-sill gap and the "escalator helicopter" stunt that resulted in a felony criminal mischief charge. ([source](https://www.youtube.com/watch?v=QM13-o1Fcxc))

### `SEC-341` — elevator_independent_service_override (`PRIMARY`)
- **DON'T:** NEVER assume locked-out or badge-restricted elevator floors protect sensitive zones like data centers if Independent Service mode can be activated in the cab without restriction.
- **WHEN:** When securing restricted building floors (e.g., data centers) served by shared passenger elevators with Independent Service switches.
- **WHY:** Activating Independent Service pulls the cab out of group dispatch, stops it from answering hall calls, and commonly overrides floor lockouts—allowing an intruder to stage inside the cab for hours and drive straight to restricted floors.
- **PROOF:** Deviant Ollam (SecTor 2014, "Elevator Hacking") recounts wheeling an office chair into an elevator on Independent Service, charging his phone for four hours until staff left, and riding straight to the data center floor. ([source](https://www.youtube.com/watch?v=QM13-o1Fcxc))

### `SEC-344` — under_door_and_rex_bypass (`PRIMARY`)
- **DON'T:** NEVER rely on interior-only Request-to-Exit (REX) sensors or unblocked door bottom gaps to secure locked office or bank-style doors against physical entry.
- **WHEN:** When securing interior offices, glass-front commercial doors, or access-controlled suites with motion-triggered REX egress.
- **WHY:** An attacker can slide an under-door tool beneath a locked office door to pop the interior latch in seconds, or trigger an exposed interior REX sensor from outside the door to unlock the electronic strike immediately.
- **PROOF:** Deviant Ollam (SANS ICS Summit 2018, "You’re Probably Not Red Teaming") shows live video of popping a locked office door via an under-door tool and unlocking a bank door from outside by triggering its interior REX sensor. ([source](https://www.youtube.com/watch?v=S75Fti-7Y9Q))

### `SEC-347` — door_latch_anti_thrust_hardware (`PRIMARY`)
- **DON'T:** NEVER install standard spring-latch doors without properly engaging anti-thrust (anti-loid / deadlatch) hardware on server rooms, pumping facilities, or secure perimeters.
- **WHEN:** When specifying, installing, or inspecting door hardware on critical utility buildings and server rooms.
- **WHY:** Without a functioning anti-thrust plunger blocked against the strike plate, an attacker does not even need lockpicks—a scrap piece of plastic trash or shim slips the latch open silently in seconds.
- **PROOF:** Deviant Ollam (SANS ICS Summit 2018, "You’re Probably Not Red Teaming") shows slipping an outside perimeter latch at a water pumping facility and breaching a server room door using a piece of plastic trash. ([source](https://www.youtube.com/watch?v=S75Fti-7Y9Q))

### `SEC-348` — pacs_reader_tamper_monitoring (`PRIMARY`)
- **DON'T:** NEVER leave tamper switches unwired or unmonitored on access-control badge readers protecting server rooms or other critical doors.
- **WHEN:** When installing or commissioning electronic badge credential readers on sensitive interior or perimeter doors.
- **WHY:** Because reader tamper circuits are almost never hooked up, an attacker can remove the reader silently, wire in a Wi-Fi sniffer readable from ~50 yards away, and later dump and replay captured badge credentials.
- **PROOF:** Deviant Ollam (SANS ICS Summit 2018, "You’re Probably Not Red Teaming") shows dismounting a server room credential reader with no alarm triggered to attach a Wi-Fi badge sniffer operable from 50 yards away. ([source](https://www.youtube.com/watch?v=S75Fti-7Y9Q))

### `SEC-366` — outward_swinging_door_hinge_security (`PRIMARY`)
- **DON'T:** NEVER deploy outward-swinging secured doors with removable hinge pins unless security hinges or stud-pin screws anchor the door leaf to the frame.
- **WHEN:** Securing exterior or restricted doors whose hinge barrels sit on the unsecure attack side of the closed door.
- **WHY:** No matter how many deadbolts or high-security locks protect the latch edge, an attacker can tap out exposed non-captive hinge pins with a nail or punch and lift the entire door out of the frame unless interlocking hinge studs hold the leaf captive.
- **PROOF:** DeviantOllam on freeCodeCamp Talks ("Tactics of Physical Pen Testers"), describing knocking hinge pins out to walk locked doors out of their frames and demonstrating how an interlocking security hinge peg or a $2 replacement security screw blocks that attack without rehanging the door. ([source](https://www.youtube.com/watch?v=VJ4FDOw9NcI))

### `SEC-367` — latch_guard_and_deadlatch_installation (`PRIMARY`)
- **DON'T:** DO NOT rely on an exterior latch-guard plate to stop latch-slipping if the door uses a plain spring latch or an improperly fitted deadlatch.
- **WHEN:** Hardening critical utility or facility doors against hook, shim, and wire latch-retraction attacks.
- **WHY:** A guard plate only blocks direct straight-line hook access; an attacker can bend and snake a rigid piece of wire around the cover plate to catch and retract any latch that is not properly deadlocked.
- **PROOF:** DeviantOllam on freeCodeCamp Talks ("Tactics of Physical Pen Testers"), showing footage of slipping a locked water-treatment chlorination prep room door and bypassing a large latch-guard plate by snaking a stiff wire around the plate to retract the un-deadlocked latch. ([source](https://www.youtube.com/watch?v=VJ4FDOw9NcI))

### `SEC-368` — deadlatch_plunger_door_fitment (`PRIMARY`)
- **DON'T:** NEVER allow the deadlatch plunger (guard bolt) to fall into the strike plate cutout alongside the main latch bolt.
- **WHEN:** Hanging doors, installing strike plates, or auditing commercial doors equipped with deadlatch hardware.
- **WHY:** A deadlatch only locks the main bolt against shimming, hooking, or slipping when the strike plate holds the secondary guard-bolt plunger depressed into the door edge; if door misfit or an oversized strike hole lets the plunger pop out, the deadlock fails completely.
- **PROOF:** DeviantOllam on freeCodeCamp Talks ("Tactics of Physical Pen Testers"), explaining how poor door fitment and improper strike-plate alignment prevent the guard bolt from depressing, allowing a $5 hook or wire to slip supposedly deadlatched commercial doors. ([source](https://www.youtube.com/watch?v=VJ4FDOw9NcI))

### `SEC-369` — electric_strike_deadlatch_integration (`PRIMARY`)
- **DON'T:** NEVER install universal oversized electric strike plates (such as the JP41) with large cutouts on access-controlled latched doors.
- **WHEN:** When retrofitting card-reader access control with solenoid-powered electric strikes onto existing commercial doors.
- **WHY:** A standard latch only deadlocks when its secondary deadlatch plunger stays compressed against the strike plate face; an oversized strike cutout lets the plunger fall into the hole alongside the latch, leaving the latch live so a $4 traveler hook or piece of plastic pops the door open.
- **PROOF:** Deviant Ollam (freeCodeCamp Talks / SANS Offensive Operations) describes integrators recommending the "JP41" oversized electric strike plate for universal fitment, and demonstrates bypassing such access-controlled doors in seconds using a $4–$5 hook or small piece of plastic. ([source](https://www.youtube.com/watch?v=VJ4FDOw9NcI))

### `SEC-370` — door_fitment_deadlatch_alignment (`PRIMARY`)
- **DON'T:** NEVER sign off on a locked door installation without verifying that closing the door depresses the small deadlatch plunger against the strike plate.
- **WHEN:** When hanging commercial doors, adjusting frame tolerances, or auditing high-value facility perimeter and mechanical-room locks.
- **WHY:** If poor door fitment or frame alignment prevents the strike plate from holding the deadlatch plunger recessed, the main latch never deadlocks regardless of cylinder quality, allowing an intruder to push or pull the latch clear with a traveler hook, shrum tool, or chopped-down slim jim.
- **PROOF:** Deviant Ollam (SANS Offensive Operations webcast) demonstrates slipping the latch on a locked water-company facility door with a quality lock using a $4 Carolina roller / traveler hook because improper door fitment left the deadlatch unengaged. ([source](https://www.youtube.com/watch?v=raBMFqZRB0s))

### `SEC-371` — door_latch_guard_plate_hardening (`PRIMARY`)
- **DON'T:** DO NOT rely on an exterior metal latch-guard plate to prevent latch-slipping attacks when the underlying deadlatch fails to engage.
- **WHEN:** When attempting to harden outward-swinging commercial doors that suffer from loose jamb clearances or misaligned strike plates.
- **WHY:** A protective cover plate only blocks straight-on tool entry at the door gap; an attacker can still snake a heavy bent wire behind the plate to grab or push an un-deadlocked latch out of the strike, popping the door open.
- **PROOF:** Deviant Ollam (SANS Offensive Operations webcast) demonstrates feeding a heavy piece of wire behind a large protective door plate and popping the locked door open because the latch itself was never deadlocked. ([source](https://www.youtube.com/watch?v=raBMFqZRB0s))

### `SEC-372` — egress_crash_bar_astragal_hardening (`PRIMARY`)
- **DON'T:** NEVER treat rubber or brush weather stripping as a security barrier on doors equipped with interior crash bars or exit paddles.
- **WHEN:** When securing double doors or storefront egress doors where meeting stiles or jambs rely solely on flexible weather seals.
- **WHY:** Flexible rubber or brush weather stripping yields effortlessly to a bent rod or reinforced reach-through tool—unlike a solid metal plate or movable metal astragal—allowing an attacker outside to strike the crash bar or exit paddle and open the door immediately.
- **PROOF:** Deviant Ollam and Core Group teammate Robert (freeCodeCamp Talks / SANS Offensive Operations) demonstrate slipping reinforced bent rods past flexible weather stripping on double doors to hit interior crash bars and pop the doors open. ([source](https://www.youtube.com/watch?v=VJ4FDOw9NcI))

### `SEC-373` — glass_door_exit_paddle_sightlines (`PRIMARY`)
- **DON'T:** NEVER pair clear glass doors with unshielded interior exit paddles when exterior gaps permit reach-through tools to enter.
- **WHEN:** When configuring storefront or commercial glass egress doors that have exit paddles instead of full-width crash bars and unsealed perimeter gaps.
- **WHY:** Although exit paddles present a much smaller target than crash bars and are difficult to hit blindly in the dark on opaque doors, transparent glass gives an attacker outside a clear visual sightline to steer a bent rod directly onto the paddle.
- **PROOF:** Deviant Ollam (freeCodeCamp Talks) contrasts low-light blind reach-through attempts with glass-door targets, showing that glass doors make hitting small interior exit paddles trivial because the operator can see exactly what the tool is touching. ([source](https://www.youtube.com/watch?v=VJ4FDOw9NcI))

### `SEC-374` — frameless_glass_door_deadbolt_security (`PRIMARY`)
- **DON'T:** DO NOT rely on an interior thumb-turn deadbolt to secure frameless glass doors or any door assembly with a half-inch perimeter gap.
- **WHEN:** When securing office or retail frameless glass doors where fire and egress codes mandate an interior thumb-turn deadbolt rather than a double-cylinder keyway.
- **WHY:** Open gaps between frameless glass panels allow a braided-cable thumb-turn flipper tool to be threaded from outside, slipped over the interior thumb-turn knob, and twisted to retract the deadbolt cleanly without touching the keyway.
- **PROOF:** Deviant Ollam (freeCodeCamp Talks / SANS Offensive Operations) demonstrates bypassing a classic California frameless glass office door with a half-inch gap by feeding a braided-cable thumb-turn flipper through the gap and rotating the interior deadbolt knob. ([source](https://www.youtube.com/watch?v=VJ4FDOw9NcI))

### `SEC-375` — outswing_door_hinge_hardening (`PRIMARY`)
- **DON'T:** NEVER install outward-swinging secured doors with exposed exterior hinge pins unless interlocking security hinges or jam-pin screws (such as JP12) are installed.
- **WHEN:** When securing outward-opening perimeter, server-room, or facility doors whose hinges sit on the external attack side.
- **WHY:** Regardless of how many heavy-duty locks secure the latch side, an attacker can tap out the exposed hinge pins with a nail or pin tool and walk the hinge side of the door straight out of its frame; only interlocking peg-and-hole hinges or jam-pin screws lock the door leaf to the jamb.
- **PROOF:** Deviant Ollam (SANS Offensive Operations / Wild West Hackin' Fest) shows knocking exposed hinge pins out with a nail or finger-guard tool to walk doors out of frames, and specifies interlocking security hinges or Major Manufacturing JP12 jam-pin screws as the fix. ([source](https://www.youtube.com/watch?v=raBMFqZRB0s))

### `SEC-376` — electronic_access_rex_sensor_hardening (`PRIMARY`)
- **DON'T:** NEVER mount an unshielded passive thermal or PIR request-to-exit (REX) sensor where door gaps allow cold gas or warm vapor from outside to reach its field of view.
- **WHEN:** When deploying badge-in, free-exit electronic strikes or magnetic locks controlled by an overhead interior passive infrared REX sensor.
- **WHY:** Standard PIR REX sensors trip on sudden temperature changes rather than true human presence, so inverting a compressed-air duster (boiling off cold R134A or isobutane) or blowing an e-cigarette vapor cloud through the door gap triggers the sensor and drops the electric strike or mag lock from outside.
- **PROOF:** Deviant Ollam, Babak Javadi, and Dave (freeCodeCamp Talks / SANS Offensive Operations) demonstrate unlocking badge-controlled doors from the outside by spraying inverted duster cans (R134A/isobutane) or blowing sub-ohm vape clouds through door gaps to trip overhead PIR REX sensors. ([source](https://www.youtube.com/watch?v=raBMFqZRB0s))

### `SEC-382` — dead_latch_engagement (`PRIMARY`)
- **DON'T:** DO NOT allow a door's dead latch plunger (guard bolt) to pop into the strike plate cutout instead of remaining depressed against the strike plate face.
- **WHEN:** Installing or inspecting spring-latch doors in secured rooms such as water treatment chlorination facilities.
- **WHY:** When the guard bolt is not held depressed by the strike plate, the internal deadlocking mechanism never engages, allowing an attacker to slip the unlocked latch in seconds with a $5 hook tool without picking the lock.
- **PROOF:** Wild West Hackin' Fest ("I'll Let Myself In: Tactics of Physical Pen Testers", part 2): live footage of a locked water treatment chlorination room bypassed with a $5 latch-slipping hook because the dead latch plunger was not held back by the strike plate. ([source](https://www.youtube.com/watch?v=rnmcRTnTNC8))

### `SEC-383` — latch_guard_plate_bypass (`PRIMARY`)
- **DON'T:** DO NOT rely on an exterior bolt-on latch guard plate to stop latch-slipping attacks when the underlying door latch lacks a properly seated dead latch.
- **WHEN:** Securing a commercial door where a metal cover plate blocks straight-line hook access to the latch.
- **WHY:** A latch guard plate only blocks direct frontal contact with a short hook; if the latch is not deadlocked by a depressed guard bolt, an attacker simply routes a long stiff piece of wire around the plate to retract the spring latch.
- **PROOF:** Wild West Hackin' Fest ("I'll Let Myself In: Tactics of Physical Pen Testers", part 2): demonstration showing a door with a large latch cover plate blocking a standard hook still being opened using a long piece of wire routed around the plate. ([source](https://www.youtube.com/watch?v=rnmcRTnTNC8))

### `SEC-384` — electric_strike_plate_sizing (`PRIMARY`)
- **DON'T:** DO NOT allow access-control integrators to retrofit card-reader doors with oversized universal electric strike plates such as the JP 41 that feature an extra-wide cutout.
- **WHEN:** Installing solenoid-powered electric strikes onto existing badge-access doors across varied frame tolerances.
- **WHY:** Integrators pick oversized strikes like the JP 41 so any door latches without adjustment, but the huge cutout lets the dead latch plunger drop into the hole alongside the latch, defeating deadlocking and exposing the door to a $5 hook.
- **PROOF:** Wild West Hackin' Fest ("I'll Let Myself In: Tactics of Physical Pen Testers", part 3): practitioner calls out integrators who standardize on the JP 41 electric strike for easy universal fitment, showing it undermines door security. ([source](https://www.youtube.com/watch?v=rnmcRTnTNC8))

### `SEC-385` — lock_cylinder_vs_door_fitment (`PRIMARY`)
- **DON'T:** DO NOT spend security budget on high-security lock cylinders while leaving poor door fitment and un-deadlocked latch gaps unresolved.
- **WHEN:** Protecting critical infrastructure rooms such as municipal water treatment and chlorination areas with upgraded keyways.
- **WHY:** Even a skilled lockpicker will skip picking a difficult cylinder entirely if bad door fitment leaves enough gap and latch play to pop the door open in seconds using a $5 latch-slipping hook.
- **PROOF:** Wild West Hackin' Fest ("I'll Let Myself In: Tactics of Physical Pen Testers", part 3): footage at a second water facility where a capable lockpicker skips picking a high-quality lock cylinder and enters with a $5 hook due to bad door fitment. ([source](https://www.youtube.com/watch?v=rnmcRTnTNC8))

### `SEC-386` — weatherstripping_security_illusion (`PRIMARY`)
- **DON'T:** DO NOT treat rubber or brush weatherstripping in a door gap as a security barrier instead of installing a solid plate or movable metal astragal.
- **WHEN:** Securing commercial double doors or single doors that have interior panic hardware adjacent to perimeter gaps.
- **WHY:** Soft rubber and brush sweeps deform immediately under light tool pressure, allowing an attacker to slip a bent rod straight through the gap and strike the interior crash bar to unlock the door.
- **PROOF:** Wild West Hackin' Fest ("I'll Let Myself In: Tactics of Physical Pen Testers", part 3): live reach-through bypass showing a bent rod slipped straight past rubber/brush weatherstripping to smack an interior crash bar. ([source](https://www.youtube.com/watch?v=rnmcRTnTNC8))

### `SEC-387` — crash_bar_and_exit_paddle_gaps (`PRIMARY`)
- **DON'T:** DO NOT leave interior crash bars or compact exit paddles unprotected behind glass doors or unshielded door gaps without a rigid astragal or reach shield.
- **WHEN:** Securing exterior commercial doors—especially glass entry doors—equipped with interior push bars or smaller exit paddles.
- **WHY:** Glass doors give attackers a clear line of sight to align a reinforced reach tool through the unshielded gap and deliver enough impact force to actuate even small exit paddles or full crash bars.
- **PROOF:** Wild West Hackin' Fest ("I'll Let Myself In: Tactics of Physical Pen Testers", part 3): video of team member Robert reaching through a door gap with a reinforced tool to actuate even a smaller exit paddle target behind glass. ([source](https://www.youtube.com/watch?v=rnmcRTnTNC8))

### `SEC-389` — frameless_glass_thumb_turns (`PRIMARY`)
- **DON'T:** DO NOT rely on an interior deadbolt thumb turn as the sole perimeter lock on frameless glass doors that have wide unsealed gaps such as 0.5-inch seams.
- **WHEN:** Securing California-style commercial offices built with frameless glass entry doors at night when no staff are present.
- **WHY:** A 0.5-inch gap between frameless glass panels lets an attacker insert a specialized thumb-turn flipper tool from outside, visually align it through the glass, and rotate even tiny interior thumb-turn knobs open.
- **PROOF:** Wild West Hackin' Fest ("I'll Let Myself In: Tactics of Physical Pen Testers", parts 3 & 4): live bypass on a California office building with frameless glass doors and a half-inch gap using a thumb-turn flipper tool to rotate a tiny knob. ([source](https://www.youtube.com/watch?v=rnmcRTnTNC8))

### `SEC-390` — rex_sensor_thermal_exposure (`PRIMARY`)
- **DON'T:** DO NOT install passive thermal Request-to-Exit (REX) sensors on badge-in, free-exit electronic doors without sealing door gaps against externally injected thermal plumes.
- **WHEN:** Configuring electronic access-control doors with electromagnetic or solenoid locks that automatically unlock upon interior motion or heat detection.
- **WHY:** Passive infrared REX sensors detect rapid temperature changes rather than human identity, so blowing cold R-134a duster gas, warm sub-ohm vape clouds, or even warm liquid through the door gap trips the sensor and releases the lock.
- **PROOF:** Wild West Hackin' Fest ("I'll Let Myself In: Tactics of Physical Pen Testers", part 4): live demonstrations unlocking badge-access doors using inverted R-134a duster gas, Dave and Ben Tenn's sub-ohm vape cloud, and warm spit from a bar drink. ([source](https://www.youtube.com/watch?v=rnmcRTnTNC8))

### `SEC-391` — rex_duster_inversion_and_aiming (`PRIMARY`)
- **DON'T:** DO NOT hold a compressed-air spray duster upright or blast blindly against the door without adjusting gap offset when using R-134a vapor to trip an interior passive thermal REX sensor.
- **WHEN:** Testing or exploiting an electronically locked door equipped with an interior passive infrared REX sensor using standard canned duster.
- **WHY:** Upright spraying only emits room-temperature gas that fails to create a sharp thermal delta; inverting the can boils off liquid R-134a into a dense cold cloud, and stepping the nozzle slightly out ensures the vapor plume enters the gap into the sensor's view.
- **PROOF:** Wild West Hackin' Fest ("I'll Let Myself In: Tactics of Physical Pen Testers", part 4): Babak coaches Ross to reposition the inverted duster slightly outward from the glass/door gap so the boiling R-134a cold cloud reaches and trips the REX sensor. ([source](https://www.youtube.com/watch?v=rnmcRTnTNC8))

### `SEC-400` — browser_plugin_attack_surface (`PRIMARY`)
- **DON'T:** NEVER leave the Java browser plugin enabled when not strictly required, even after applying the latest patch
- **WHEN:** When managing workstation or enterprise browser configurations where Java applets are not strictly required.
- **WHY:** New zero-day flaws continually emerge in the runtime, leaving even fully patched browser plugins exposed to remote compromise.
- **PROOF:** Brian Gorenc and Jasiel Spelman (Black Hat USA 2013, ZDI) citing US-CERT guidance to disable browser Java even on the latest version while tracking six unpatched zero-days. ([source](https://www.youtube.com/watch?v=HO0CkhndCQQ))

### `SEC-405` — java_sandbox_reflection_isolation (`PRIMARY`)
- **DON'T:** DO NOT expose Java reflection APIs to untrusted or sandboxed code without strict access controls.
- **WHEN:** When designing, auditing, or hardening JVM sandbox boundaries and security managers.
- **WHY:** Untrusted callers abuse reflection APIs to reach restricted internal code and disable the sandbox, accounting for over 50% of Java sandbox bypasses.
- **PROOF:** Black Hat USA 2013 ('Java Every-Days: Exploiting Software Running on 3 Billion Devices'): ZDI analysis of 120+ Java bugs showed unsafe reflection accounted for >50% of sandbox bypasses. ([source](https://www.youtube.com/watch?v=HO0CkhndCQQ))

### `SEC-406` — java_privileged_block_scoping (`PRIMARY`)
- **DON'T:** NEVER wrap broad or unvalidated operations inside Java doPrivileged blocks accessible to untrusted callers.
- **WHEN:** When implementing privileged Java library or runtime methods callable from sandboxed contexts.
- **WHY:** Callers trigger least-privilege violations inside doPrivileged blocks to inherit elevated permissions and escape sandbox isolation.
- **PROOF:** Black Hat USA 2013 ('Java Every-Days: Exploiting Software Running on 3 Billion Devices'): ZDI classified least-privilege violations in doPrivileged blocks as ~25% of Java sandbox bypasses. ([source](https://www.youtube.com/watch?v=HO0CkhndCQQ))

### `SEC-407` — java_deserialization_type_safety (`PRIMARY`)
- **DON'T:** DO NOT deserialize untrusted data inside sandboxed or privileged Java components without strict type validation.
- **WHEN:** When processing serialized Java objects crossing trust or sandbox boundaries.
- **WHY:** Untrusted serialized payloads induce type confusion against Java's type system, allowing attackers to subvert type safety and break sandbox isolation.
- **PROOF:** Black Hat USA 2013 ('Java Every-Days: Exploiting Software Running on 3 Billion Devices'): ZDI researchers documented type confusion via untrusted deserialization as a core Java sandbox bypass vector. ([source](https://www.youtube.com/watch?v=HO0CkhndCQQ))

### `SEC-008` — applied_crypto_padding (`ENCYC`)
- **DON'T:** DO NOT expose distinguishable padding-validation feedback (explicit errors or side-channel differences) when decrypting unauthenticated ciphertext.
- **WHEN:** Symmetric CBC-mode decryption or RSA PKCS #1 v1.5 decryption endpoints that process attacker-submitted ciphertexts.
- **WHY:** An oracle confirming whether modified ciphertexts have valid padding leaks plaintext structure iteratively, letting an attacker decrypt arbitrary ciphertexts without the key.
- **PROOF:** Bleichenbacher's RSA attack and Vaudenay's CBC padding oracle attack both recover plaintext by querying padding validation responses. ([source](https://en.wikipedia.org/wiki/Padding_oracle_attack))

### `SEC-016` — authentication_protocols (`ENCYC`)
- **DON'T:** DO NOT authenticate sessions with static password proofs (even hashed or salted) without per-session freshness such as nonces or cryptographic challenges.
- **WHEN:** Network authentication exchanges observable by passive eavesdroppers or intermediary relays.
- **WHY:** Without session-bound freshness, an adversary who captures the transmitted proof can re-send it verbatim in a later session to impersonate the user.
- **PROOF:** Replay attacks defeat static hashed or salted password exchanges by re-transmitting captured proofs from prior runs. ([source](https://en.wikipedia.org/wiki/Replay_attack))

### `SEC-021` — compiler_side_channels (`ENCYC`)
- **DON'T:** DO NOT assume source-level constant-time cryptographic code remains constant-time after compiler optimization without inspecting the compiled output.
- **WHEN:** Compiling cryptographic implementations under optimizing compilers across target CPU architectures.
- **WHY:** Compiler optimizations can silently rewrite branchless or uniform logic into data-dependent branches or shortcuts, reintroducing timing side-channels.
- **PROOF:** Timing-attack literature documents that compiler optimizations unintentionally introduce data-dependent timing variations into cryptographic implementations. ([source](https://en.wikipedia.org/wiki/Timing_attack))

### `SEC-026` — cryptographic_prng_entropy (`ENCYC`)
- **DON'T:** NEVER patch cryptographic random number generators (such as OpenSSL's PRNG) solely to silence memory-analysis warnings (such as Valgrind) without verifying entropy and cryptographic behavior.
- **WHEN:** When packaging or maintaining cryptographic libraries and resolving Valgrind or similar dynamic/static-analysis warnings in PRNG code paths.
- **WHY:** Removing or altering flagged PRNG code to appease the analyzer breaks randomness generation, making outputs predictable and compromising every cryptographic key produced by that version.
- **PROOF:** Debian OpenSSL bug (September 2006 – April 2008): a Debian maintainer patched OpenSSL to fix a Valgrind warning, breaking the random number generator so that every key generated with the broken release was compromised. ([source](https://en.wikipedia.org/wiki/List_of_software_bugs))

### `SEC-031` — csprng_standards (`ENCYC`)
- **DON'T:** DO NOT deploy pseudorandom number generators with opaque or suspect algebraic parameters (such as Dual_EC_DRBG) merely because they carry standards-body endorsement.
- **WHEN:** Selecting cryptographic random bit generators for key generation or protocol security.
- **WHY:** An algebraic relationship hidden in elliptic-curve constants can embed a kleptographic backdoor that lets the constant creator predict future PRNG outputs.
- **PROOF:** Dual_EC_DRBG was standardized in NIST SP 800-90A for seven years before withdrawal due to structural weaknesses enabling a potential NSA backdoor. ([source](https://en.wikipedia.org/wiki/Dual_EC_DRBG))

### `SEC-037` — enterprise_authentication (`ENCYC`)
- **DON'T:** DO NOT use authentication protocols (such as NTLM or LM) where static password hashes serve directly as valid session authentication tokens.
- **WHEN:** Enterprise networks and services accepting NTLM/LM challenge-response authentication across multiple hosts.
- **WHY:** Because the underlying password hash stays static until password rotation, stealing the hash from memory or storage grants full remote authentication without cracking the plaintext.
- **PROOF:** Pass-the-hash attacks authenticate directly to remote Windows or Unix services using captured LM/NT hashes instead of plaintext passwords. ([source](https://en.wikipedia.org/wiki/Pass_the_hash))

### `SEC-049` — hardware_memory_isolation (`ENCYC`)
- **DON'T:** DO NOT rely solely on logical memory isolation to protect adjacent data in high-density DRAM when untrusted code can rapidly trigger repeated row activations.
- **WHEN:** High-density DRAM modules exposed to unprivileged processes performing rapid, targeted memory access patterns.
- **WHY:** Electrical charge leakage between densely packed DRAM cells allows repeated row activations to flip bits in neighboring unaddressed rows, bypassing OS memory boundaries.
- **PROOF:** Rowhammer exploits induce cross-row bit flips in DRAM to achieve privilege escalation. ([source](https://en.wikipedia.org/wiki/Row_hammer))

### `SEC-050` — hardware_microarchitecture (`ENCYC`)
- **DON'T:** DO NOT share CPU data caches across trust boundaries alongside secret-dependent speculative execution paths without hardware or software speculation barriers.
- **WHEN:** Multi-tenant CPUs or browser JavaScript JIT engines executing untrusted code alongside sensitive memory.
- **WHY:** Branch mispredictions execute transient memory accesses whose cache footprint persists after rollback, creating a timing side-channel that leaks private data.
- **PROOF:** Spectre variants (bounds check bypass and branch target injection) allow untrusted apps or browser scripts to read cross-origin or browser memory via cache timing. ([source](https://en.wikipedia.org/wiki/Spectre_%28security_vulnerability%29))

### `SEC-056` — mac_constructions (`ENCYC`)
- **DON'T:** DO NOT build a message authentication code as Hash(secret || message) using Merkle–Damgård hash functions (such as MD5, SHA-1, or non-truncated SHA-2).
- **WHEN:** Authenticating messages where the attacker knows the message content, the MAC tag, and the secret length.
- **WHY:** Merkle–Damgård hashes expose their internal state via the digest, enabling an attacker to append arbitrary data and compute a valid tag without knowing the secret.
- **PROOF:** Length extension attacks forge Hash(message1 || message2) from Hash(message1) and its length; HMAC, SHA-3, and truncated SHA-2 prevent this. ([source](https://en.wikipedia.org/wiki/Length_extension_attack))

### `SEC-057` — mac_constructions (`ENCYC`)
- **DON'T:** DO NOT replace a vulnerable prefix MAC with a secret-suffix construction Hash(message || secret) using Merkle–Damgård hashes.
- **WHEN:** Attempting to remediate length extension attacks in MACs built on collision-susceptible or standard iterative hash primitives.
- **WHY:** Although secret-suffix MACs block length extension, any collision in the underlying hash lets an attacker substitute colliding messages with identical tags.
- **PROOF:** Secret-suffix MACs remain vulnerable to hash-collision attacks despite resisting length extension. ([source](https://en.wikipedia.org/wiki/Length_extension_attack))

### `SEC-059` — memory_safety_tls (`ENCYC`)
- **DON'T:** DO NOT trust client- or server-supplied payload length fields in protocol extensions without enforcing strict bounds checks against actual received buffer sizes.
- **WHEN:** Parsing length-prefixed TLS extensions (such as the heartbeat extension) in memory-unsafe languages.
- **WHY:** Allocating and copying response data based on an unvalidated declared length causes a buffer over-read that exposes adjacent process memory.
- **PROOF:** OpenSSL's Heartbleed defect (CVE-2014-0160) omitted bounds checking in the TLS heartbeat extension, exposing server and client memory. ([source](https://en.wikipedia.org/wiki/Heartbleed))

### `SEC-082` — protocol_negotiation (`ENCYC`)
- **DON'T:** DO NOT rely on opportunistic encryption protocols (such as STARTTLS) that silently fall back to cleartext for backward compatibility.
- **WHEN:** Network transport negotiations traversing untrusted paths where an active man-in-the-middle can intercept handshake messages.
- **WHY:** An active attacker can strip or sabotage the encryption upgrade signal, forcing both endpoints into unencrypted cleartext mode.
- **PROOF:** Opportunistic protocols like STARTTLS are structurally vulnerable to downgrade attacks because they permit fallback to unencrypted communication. ([source](https://en.wikipedia.org/wiki/Downgrade_attack))

### `SEC-096` — side_channel_crypto (`ENCYC`)
- **DON'T:** DO NOT implement secret-dependent cryptographic routines using variable-time operations or non-constant-time branching.
- **WHEN:** Any cryptographic algorithm handling private keys or secret inputs where execution duration can be observed locally or remotely.
- **WHY:** Data-dependent timing differences correlate directly with secret bit values, allowing an attacker to reconstruct secret inputs via statistical timing measurements.
- **PROOF:** Timing attacks recover cryptographic inputs from execution-time variations unless mitigated by constant-time functions or blinding. ([source](https://en.wikipedia.org/wiki/Timing_attack))

### `SEC-112` — transport_security (`ENCYC`)
- **DON'T:** DO NOT rely solely on unencrypted HTTP-to-HTTPS redirects as the primary enforcement mechanism for transport encryption.
- **WHEN:** Initial browser or client connections initiated over plain HTTP before TLS is established.
- **WHY:** Because the initial HTTP request and redirect are unauthenticated and unencrypted, an active intermediary can intercept the redirect and keep the session in cleartext.
- **PROOF:** HTTP-to-HTTPS redirects enable SSL-stripping downgrade attacks during the unprotected initial connection. ([source](https://en.wikipedia.org/wiki/Downgrade_attack))

## Tier A — Empirical Failure Modes & Postmortems (80)

### `SEC-126` — application_security (`PRIMARY`)
- **DON'T:** DO NOT deploy security-by-design abstractions (such as parameter binding frameworks) to teams without developer comprehension and dedicated testing budgets.
- **WHEN:** When building applications under cost-driven delivery schedules where security complexity increases engineering and QA cost.
- **WHY:** Because secure programming demands extra expertise and testing cost that market incentives penalize, developers who do not understand protective abstractions perceive them as obstacles and actively work around them, reintroducing SQLi, XSS, CSRF, certificate-check failures, and buffer overflows.
- **PROOF:** "SQL injection is 17 years old. Why is it still around?" explains that developers routinely work around security-by-design mechanisms they do not understand when those controls feel in the way under cost and testing pressure. ([source](https://security.stackexchange.com/a/128413))

### `SEC-127` — backup_opsec (`PRIMARY`)
- **DON'T:** DO NOT guard historical system backups less strictly than live shadow password files.
- **WHEN:** When large organizations archive and retain older backup media (such as 6-month-old tapes) alongside production authentication systems.
- **WHY:** Older backups retain snapshots of the shadow password file; because organizations are routinely more lax with aged backups, misplaced or misfiled tapes give attackers offline password hashes to brute-force and use to plant backdoors unless passwords were already rotated before cracking finished.
- **PROOF:** "How does changing your password every 90 days increase security?" notes that organizations are laxer with older backup tapes that inevitably get misplaced or lost, exposing historical shadow password hashes to offline brute-forcing. ([source](https://security.stackexchange.com/a/4706))

### `SEC-128` — hardware_security (`PRIMARY`)
- **DON'T:** DO NOT leave PIN or secret comparison results in uncleared RAM buffers across hardware resets on smart cards or embedded security chips.
- **WHEN:** Designing smart-card or secure-element firmware handling PIN verification, retry counters, and reset recovery.
- **WHY:** If an attacker inhibits non-volatile retry-counter writes via reset or power manipulation, residual RAM state lets them read verification outcomes repeatedly without exhausting attempt limits.
- **PROOF:** Deployed smart cards leaked previous PIN comparison state via standard Get Response commands after reset/EPROM voltage inhibition, allowing 4-digit PIN recovery in ~5000 attempts. ([source](https://crypto.stackexchange.com/a/3778))

### `SEC-129` — hardware_security (`PRIMARY`)
- **DON'T:** DO NOT leave reachable or fault-triggerable transitions back to manufacturer test mode in production hardware.
- **WHEN:** Shipping smart cards or embedded devices from factory provisioning into untrusted field environments.
- **WHY:** Test modes expose raw non-volatile memory interfaces intended for diagnostics, bypassing normal software access controls once triggered by faults or glitches.
- **PROOF:** Deployed devices forced back into manufacturer test mode via software exploits, hardware modification, or upsets allowed direct extraction of permanent memory secrets. ([source](https://crypto.stackexchange.com/a/3778))

### `SEC-130` — hardware_side_channels (`PRIMARY`)
- **DON'T:** DO NOT allow execution timing or power draw to depend on PIN validity or RSA exponent bits prior to committing permanent retry-counter updates.
- **WHEN:** Implementing cryptographic exponentiation or PIN checks in physical hardware exposed to power-rail or timing probes.
- **WHY:** Physical side channels reveal secret bits or verification success before non-volatile lockout counters increment, enabling fault-assisted secret extraction.
- **PROOF:** Simple Power Analysis and timing measurements on smart cards leaked RSA exponent bits and PIN validity before permanent memory programming occurred. ([source](https://crypto.stackexchange.com/a/3778))

### `SEC-132` — password_policy (`PRIMARY`)
- **DON'T:** DO NOT enforce low maximum password length limits (such as 8 characters) inherited from legacy systems without verifying a current technical necessity.
- **WHEN:** When setting password length policies on modern banking or web authentication systems.
- **WHY:** Like the five-chimpanzees-and-stepladder cargo cult, organizations blindly perpetuate 8-character caps long after replacing DES-based crypt, blocking users with password managers from using long randomly generated strings while delivering zero modern technical benefit.
- **PROOF:** "What technical reasons are there to have low maximum password lengths?" cites banks enforcing strict 8-character password maximums via the five-chimpanzees analogy after the original DES crypt 8-character limitation became obsolete. ([source](https://security.stackexchange.com/a/33471))

### `SEC-133` — rsa_key_sizing (`PRIMARY`)
- **DON'T:** DO NOT size production RSA keys by extrapolating the linear academic factoring curve ((year - 2000) * 32 + 512 bits).
- **WHEN:** Selecting RSA modulus bit lengths for long-term signatures or data encryption against state or well-resourced adversaries.
- **WHY:** Academic demos use spare compute and lag behind state-level CPU/dedicated hardware (e.g., Batch NFS) and key-generator flaws, leaving linearly extrapolated keys vulnerable prematurely.
- **PROOF:** Academic factoring reached 862-bit RSA-260 in 10 days on spare GPU time, while well-funded agencies, dedicated Batch NFS hardware, and flawed Smart Card RNGs exceed academic benchmarks. ([source](https://crypto.stackexchange.com/a/1982))

### `SEC-136` — web_authentication (`PRIMARY`)
- **DON'T:** DO NOT use HTTP Basic Auth—even over HTTPS—for interactive browser authentication.
- **WHEN:** When authenticating web browser sessions against a web app or REST API.
- **WHY:** Web browsers cache Basic Auth credentials for at least the window/process lifetime (and permanently if saved by the user) and automatically attach them to every subsequent request to the server, enabling silent Cross-Site Request Forgery (CSRF) and credential theft by other users on shared machines—neither of which HTTPS prevents.
- **PROOF:** "Is BASIC-Auth secure if done over HTTPS?" details how browser caching and optional permanent storage of Basic Auth credentials allow silent reuse via CSRF and theft on shared machines despite TLS. ([source](https://security.stackexchange.com/a/990))

### `SEC-209` — oauth2_authentication_misuse (`PRIMARY`)
- **DON'T:** NEVER use plain OAuth 2.0 authorization codes or access tokens plus a user-profile API lookup as proof of user authentication instead of OpenID Connect.
- **WHEN:** Building a "Login with Site B" authentication flow on Relying Party A using Site B's OAuth 2.0 API.
- **WHY:** An OAuth 2.0 authorization_code or access_token only proves delegated authorization to read Site B's resources, not that the presenter authenticated to Site A; any malicious app previously granted OAuth access by the victim on Site B can mint a valid authorization_code or token for that victim and replay it to Site A, causing A to query B for user_id and log the attacker in as the victim.
- **PROOF:** OAuth 2.0 Confused Deputy / Access-Token Replay Impersonation (Security StackExchange practitioner dissection of cross-client authorization_code replay on Login-with-Provider flows). ([source](https://security.stackexchange.com/questions/133065/why-is-it-a-bad-idea-to-use-plain-oauth2-for-authentication))

### `SEC-210` — oauth2_csrf_state_binding (`PRIMARY`)
- **DON'T:** DO NOT process an OAuth 2.0 redirection callback without verifying a unique, session-bound state parameter generated for the initiating user agent.
- **WHEN:** Implementing an OAuth 2.0 client redirection URI endpoint that exchanges an authorization code for an access token.
- **WHY:** Without a state token tied to private initiating-session material (such as a hash of the user's session key), an attacker can start an OAuth flow, trap the provider redirect, obtain an authorization URL or code tied to the attacker's own resource account, and lure a logged-in victim into loading that callback, binding the attacker's external resource token to the victim's client session.
- **PROOF:** draft-ietf-oauth-v2-30 Section 10.12 (OAuth 2.0 CSRF against client redirection URI binding attacker resources to victim sessions). ([source](https://security.stackexchange.com/questions/20187/oauth2-cross-site-request-forgery-and-state-parameter))

### `SEC-211` — oauth_open_redirect_exfiltration (`PRIMARY`)
- **DON'T:** NEVER host an open redirect endpoint on an OAuth client domain that forwards arbitrary destination URLs while copying incoming query or fragment parameters.
- **WHEN:** Serving post-login or utility redirect routes on the same domain registered as an authorized OAuth/OpenID redirect_uri.
- **WHY:** An attacker can initiate a valid OAuth request pointing redirect_uri at the trusted client domain's open-redirect endpoint; the IdP delivers the victim's auth code or token to the whitelisted domain, which blindly copies those URL parameters onto the outgoing redirect to evil.com, allowing the attacker to extract user data or hijack the victim's account on the client site.
- **PROOF:** "Covert Redirect" vulnerability technical analysis (Danny Thorpe, 2014) demonstrating parameter-copying open redirects leaking OAuth codes/tokens. ([source](https://security.stackexchange.com/questions/57143/can-someone-explain-the-covert-redirect-vulnerability-in-oauth-and-openid))

### `SEC-212` — oauth_provider_redirect_misconfiguration (`PRIMARY`)
- **DON'T:** DO NOT leave the domain-specific redirect URI field blank in third-party OAuth application settings such as Facebook Login app configurations.
- **WHEN:** Configuring an OAuth relying-party application on an identity provider portal where the redirect URI setting is optional.
- **WHY:** When the application's domain-specific redirect field is left empty in Facebook's app configuration, Facebook itself acts as an open redirect during user login processing, enabling third parties to abuse the trusted provider's authorization URL to bounce victims and exfiltrate authorization flows to attacker domains.
- **PROOF:** Facebook OAuth blank-redirect-field open redirect behavior documented in the Covert Redirect practitioner analysis. ([source](https://security.stackexchange.com/questions/57143/can-someone-explain-the-covert-redirect-vulnerability-in-oauth-and-openid))

### `SEC-213` — spa_pkce_enforcement (`PRIMARY`)
- **DON'T:** NEVER deploy Single-Page Applications using the OAuth 2.0 Implicit flow or a bare Authorization Code flow without the PKCE extension.
- **WHEN:** Authorizing users in public browser-based apps or native apps that cannot safely hold a static client_secret.
- **WHY:** Implicit flow leaks access tokens directly into redirect URLs, browser history, and web server logs, while plain Authorization Code flow without PKCE (RFC 7636) lets any malicious client that intercepts the authorization_code exchange it for an access token because the authorization server cannot cryptographically verify that the redeeming instance initiated the flow.
- **PROOF:** OAuth 2.0 for Browser-Based Apps Best Current Practice (Jan 2019, Section 7.1) and PKCE specification RFC 7636. ([source](https://security.stackexchange.com/questions/182873/why-isnt-pkce-encouraged-for-single-page-apps))

### `SEC-214` — refresh_token_channel_isolation (`PRIMARY`)
- **DON'T:** NEVER transmit OAuth refresh_tokens to resource servers, over plain HTTP, or inside client-accessible cookies on non-HTTPS pages.
- **WHEN:** Architecting API authentication that combines short-lived access tokens with long-lived refresh tokens across multiple services.
- **WHY:** Resource servers have a much wider, less hardened attack surface where tokens routinely leak into query-parameter log files, beta app bugs, non-HTTPS JS SDK cookies, or cleartext HTTP sniffs; confining refresh_token exchange strictly to the authorization server over enforced HTTPS prevents resource-server leaks from granting long-term account access.
- **PROOF:** OAuth 2.0 access_token vs refresh_token channel-isolation security model (Security StackExchange practitioner analysis of token exposure paths). ([source](https://security.stackexchange.com/questions/87119/how-secure-are-expiring-tokens-and-refresh-tokens))

### `SEC-215` — access_token_lifetime_bounds (`PRIMARY`)
- **DON'T:** DO NOT issue non-expiring ("good-till-revoked") access tokens without refresh tokens to clients interacting with distributed resource servers.
- **WHEN:** Designing OAuth 2.0 token lifecycles for web, mobile, or multi-service API consumers.
- **WHY:** A single good-till-revoked access_token sent across every API endpoint turns any incidental disclosure—such as a logged query string on an insecure resource server or a cleartext HTTP hop—into permanent, unrevoked account compromise, whereas short-lived access tokens force expiration before leaked tokens can be exploited long-term.
- **PROOF:** OAuth 2.0 expiring-token and refresh-token threat dissection comparing 1-hour access + refresh tokens against indefinite access tokens. ([source](https://security.stackexchange.com/questions/87119/how-secure-are-expiring-tokens-and-refresh-tokens))

### `SEC-216` — refresh_token_breach_detection (`PRIMARY`)
- **DON'T:** DO NOT allow old access tokens to remain valid after refresh or ignore refresh-token calls arriving before the current access token expires.
- **WHEN:** Operating an API backend that issues short-lived access tokens and long-lived refresh tokens to mobile or client apps.
- **WHY:** Without invalidating previously minted access tokens upon refresh, a compromised refresh token lets an attacker silently mint parallel sessions undetected; invalidating prior access tokens forces the attacker and legitimate client to repeatedly kick each other out via pre-expiration refreshes, giving the API a clear breach signal to revoke the refresh token immediately.
- **PROOF:** Refresh-token compromise detection mechanism via single-active-chain invalidation and pre-expiry refresh collision detection (Security StackExchange). ([source](https://security.stackexchange.com/questions/113273/how-does-a-refresh-token-help))

### `SEC-217` — oauth_token_database_rehydration (`PRIMARY`)
- **DON'T:** DO NOT persist third-party OAuth access tokens in your application database solely to re-inject them into user cookies after cookies are cleared.
- **WHEN:** Implementing third-party OAuth logins where users may clear browser cookies and return to the application.
- **WHY:** Re-hydrating a stored privileged OAuth token into a returning user's cookies requires proving the returning visitor's identity first, forcing you to build and secure a redundant local password layer just to hand back an access token they already granted while turning your database and disk-backed session storage into a high-value plaintext token target.
- **PROOF:** OAuth 2.0 database token-storage and cookie-rehydration anti-pattern dissection (Security StackExchange practitioner analysis). ([source](https://security.stackexchange.com/questions/72475/should-we-store-accesstoken-in-our-database-for-oauth2))

### `SEC-218` — browser_token_storage_csrf (`PRIMARY`)
- **DON'T:** NEVER store API authentication tokens in browser cookies for client-side SPAs without pairing every state-changing call with a CSRF synchronizer token.
- **WHEN:** Storing bearer authentication tokens in the browser for JavaScript-driven WebAPI calls (e.g., AngularJS or BackboneJS apps).
- **WHY:** Browsers automatically transmit cookies on every matching request regardless of initiating origin, exposing API endpoints to Cross-Site Request Forgery unless an additional synchronizer token is managed in JavaScript and verified server-side, whereas HTML5 Web Storage requires explicit JS code to attach the token header.
- **PROOF:** Browser authentication storage CSRF vulnerability comparison (Cookies vs HTML5 Web Storage in client-side-only JS frameworks). ([source](https://security.stackexchange.com/questions/80727/best-place-to-store-authentication-tokens-client-side))

### `SEC-219` — email_recovery_takeover_chain (`PRIMARY`)
- **DON'T:** DO NOT rely on automated email-based password resets when users sign up with disposable or aging third-party email accounts without secondary protections.
- **WHEN:** Operating account-recovery workflows for web applications where users reuse passwords or abandon old email addresses.
- **WHY:** Automated email password resets reduce every downstream account's security to the lifecycle of its recovery inbox; an attacker can re-register an expired email account (as occurred in the Twitter executive breach via an expired Hotmail address) to reset passwords and exploit password reuse across linked services.
- **PROOF:** Twitter upper-management compromise via expired Hotmail account takeover and password reuse (Security StackExchange practitioner case citation). ([source](https://security.stackexchange.com/questions/4032/isnt-oauth-openid-facebook-connect-and-others-crazy-from-a-security-standpoi))

### `SEC-221` — client_key_silent_assertion_xss (`PRIMARY`)
- **DON'T:** NEVER allow client-side browser identity keys or JavaScript cryptographic shims to sign login assertions without an explicit, consistent user consent prompt.
- **WHEN:** Deploying browser-resident private-key authentication or JS-shimmed client signing schemes on web applications.
- **WHY:** If client-side private keys can execute signing operations silently on script invocation, any XSS flaw, malicious ad, or third-party widget can induce the browser to sign and submit a valid logon ticket without user awareness, while inconsistent cross-browser signing prompts condition users into approving spoofed login dialogs.
- **PROOF:** BrowserID/Persona private-key signing and XSS/rogue-widget silent logon-ticket forgery analysis (Security StackExchange). ([source](https://security.stackexchange.com/questions/5323/what-are-the-downsides-of-browserid-persona-compared-to-openid-oauth-facebook))

### `SEC-318` — mainframe_zseries_research_blindspot (`PRIMARY`)
- **DON'T:** DO NOT assume IBM System z (zSeries) mainframes are immune to buffer overflows or exploit development just because they are legacy platforms or fully patched.
- **WHEN:** When assessing enterprise threat models or red-team attack surfaces around modern, updated IBM System z mainframe deployments.
- **WHY:** Because public security research on mainframes is nearly nonexistent (around two active independent researchers doing binary fuzzing and exploit work compared to Linux/Windows), core memory-corruption and binary vulnerability classes remain unexamined even on the newest, fully patched System z systems.
- **PROOF:** Young and Rikansrud (DEF CON 23, "Security Necromancy: Further Adventures in Mainframe Hacking") conduct binary fuzzing and vulnerability research on newest-generation, fully updated and patched IBM System z mainframes after finding virtually zero public mainframe exploit research. ([source](https://www.youtube.com/watch?v=LgmqiugpVyU))

### `SEC-321` — opsec_security_stack_disclosure (`PRIMARY`)
- **DON'T:** DO NOT publish or detail your internal security stack, detection tools, or defensive controls on open-access public platforms.
- **WHEN:** When discussing company infrastructure, incident tooling, or security posture in public forums, social threads, or open communities.
- **WHY:** Public reconnaissance is step zero in penetration tests and targeted attacks; exposing your exact security stack gives adversaries a free blueprint of your tooling gaps and evasion targets before they even probe your perimeter.
- **PROOF:** HN practitioner dogman144 in "Show HN: Tracecat – Open-source security alert automation / SOAR alternative" warning to obfuscate security stack details on open-access platforms because public review is step 0 in pentests. ([source](https://news.ycombinator.com/item?id=39819458))

### `SEC-322` — internal_infra_obscurity_trap (`PRIMARY`)
- **DON'T:** DO NOT rely on convoluted internal infrastructure architecture to slow down or stop an attacker via security through obscurity.
- **WHEN:** When designing internal cloud networking, service topologies, and access boundaries as a substitute for explicit access controls.
- **WHY:** Hoping your infrastructure is too confusing for an intruder to map after initial entry fails under real post-compromise enumeration; attackers systematically discover and traverse internal paths once inside.
- **PROOF:** HN practitioner dogman144 in "Show HN: Tracecat – Open-source security alert automation / SOAR alternative" rejecting security via obfuscation for internal infrastructure after an attacker finds and enters it. ([source](https://news.ycombinator.com/item?id=39819458))

### `SEC-325` — b2b_security_vendor_supply_chain (`PRIMARY`)
- **DON'T:** NEVER assume a Seed or Series A security, SOAR, or identity vendor is too small to attract targeted compromise attempts.
- **WHEN:** When defining the threat model and security budget for an early-stage startup building security automation, SOAR, or identity infrastructure.
- **WHY:** Adversaries do not target early-stage security or identity vendors for the startup's own data; they compromise the vendor specifically to pivot into downstream client companies' security infrastructure, as happened in the JumpCloud breach and across crypto.
- **PROOF:** HN practitioner dogman144 in "Show HN: Tracecat – Open-source security alert automation / SOAR alternative" citing the JumpCloud identity breach and heavy 24-month targeting of security, SOAR, and identity vendors to pivot into client companies. ([source](https://news.ycombinator.com/item?id=39819458))

### `SEC-326` — soc2_compliance_security_theatre (`PRIMARY`)
- **DON'T:** DO NOT treat passing a SOC 2 audit as proof of endpoint security without verifying strict MDM and EDR enforcement.
- **WHEN:** When implementing compliance checklists and corporate endpoint security programs at a growing software or security startup.
- **WHY:** Much of SOC 2's language is suggestive rather than strictly mandatory, allowing organizations to obtain a compliance certificate as security theatre while weak MDM and EDR implementation still leaves endpoints vulnerable to takeover.
- **PROOF:** HN practitioner neochris in "Show HN: Tracecat – Open-source security alert automation / SOAR alternative" noting that SOC 2 can be security theatre because its language is largely suggestive and security depends on how MDM and EDR are actually implemented. ([source](https://news.ycombinator.com/item?id=39819458))

### `SEC-327` — startup_siem_overengineering (`PRIMARY`)
- **DON'T:** DO NOT deploy a full enterprise SIEM platform (such as Panther) at a small startup when lightweight API alert scripts suffice.
- **WHEN:** When standing up initial detection and response (D&R) monitoring for a small startup with limited security engineering capacity.
- **WHY:** Heavy SIEM platforms add high operational and maintenance overhead before a small team needs them, whereas simple Python scripts polling native GSuite, SSO, and CloudTrail boilerplate alerts via API deliver essential visibility with minimal burden.
- **PROOF:** HN practitioner dogman144 in "Show HN: Tracecat – Open-source security alert automation / SOAR alternative" advising small startups against Panther or a full SIEM in favor of Python scripts piping GSuite, SSO, and CloudTrail API alerts. ([source](https://news.ycombinator.com/item?id=39819458))

### `SEC-328` — linux_patch_management (`PRIMARY`)
- **DON'T:** DO NOT apply OS security package upgrades without automatically restarting dependent services (via needrestart or distro hooks) and handling kernel updates via reboot or live patching.
- **WHEN:** Operating Debian or RHEL production servers where security patches and kernel updates are deployed continuously.
- **WHY:** Updating packages on disk leaves already-running daemons and kernels executing unpatched code in memory, keeping patched vulnerabilities exploitable until dependent processes are restarted or the kernel is rebooted or live-patched.
- **PROOF:** HN veterans marcobarco and gnufx in the Matrix.org security breach post-mortem thread discussing needrestart, unattendedupgrades, Debian dependent-process restarts, and kernel reboots versus RHEL live kernel patching. ([source](https://news.ycombinator.com/item?id=19857744))

### `SEC-329` — linux_package_management (`PRIMARY`)
- **DON'T:** DO NOT layer a second package manager like Guix or Nix onto an RPM or dpkg base system solely for minor dependency differences when standard package backporting suffices.
- **WHEN:** Managing production Linux hosts whose software requirements are not radically different from the base distribution.
- **WHY:** Running two independent packaging systems forces security teams to track advisories, patching workflows, and undocumented interactions across both ecosystems simultaneously, creating blind spots where vulnerabilities go unpatched.
- **PROOF:** HN veteran gnufx in the Matrix.org security breach post-mortem thread comparing Guix/Nix package definitions against backporting dpkg/rpm packages and warning about tracking two packaging systems. ([source](https://news.ycombinator.com/item?id=19857744))

### `SEC-330` — backport_maintenance_opsec (`PRIMARY`)
- **DON'T:** DO NOT maintain custom backported dpkg or rpm packages in production without automated checks alerting on new upstream releases.
- **WHEN:** Backporting specific packages on Debian or RHEL servers instead of relying solely on default distribution repositories.
- **WHY:** Custom backports sit outside standard distribution security update streams, so without automated new-release monitoring, patched upstream fixes are silently missed while operators assume the host is covered by base OS updates.
- **PROOF:** HN veteran gnufx in the Matrix.org security breach post-mortem thread noting that Debian package backports require automated checking for new upstream releases. ([source](https://news.ycombinator.com/item?id=19857744))

### `SEC-331` — cicd_infrastructure_ops (`PRIMARY`)
- **DON'T:** DO NOT add self-hosted CI/CD infrastructure (such as a self-hosted GitLab CI instance) or churn through CI platforms when your team already operates a familiar, working runner setup.
- **WHEN:** Evaluating build and deployment tooling for security-sensitive production services with a small operations team.
- **WHY:** Each additional self-hosted CI service becomes another critical function and attack surface that must be hardened and patched, while frequent CI migrations trade deep team familiarity for misconfiguration risk.
- **PROOF:** HN veteran Arathorn in the Matrix.org security breach post-mortem thread explaining why Matrix stayed on Buildkite rather than migrating Jenkins->Travis->Circle->Buildkite->GitLab and self-hosting gitlab.matrix.org for CI. ([source](https://news.ycombinator.com/item?id=19857744))

### `SEC-332` — cryptographic_protocol_selection (`PRIMARY`)
- **DON'T:** DO NOT equate a lower historical CVE count in a newer, less prevalent protocol or tool like Mosh with freedom from latent or future severe vulnerabilities compared to OpenSSH and OpenSSL.
- **WHEN:** Selecting remote-access or cryptographic tooling based on historical vulnerability counts and perceived attack-surface simplicity.
- **WHY:** Older, ubiquitous tools like OpenSSH and OpenSSL accumulate more disclosed CVEs primarily due to longer exposure and heavier scrutiny; newer tools can still harbor undiscovered flaws or introduce serious bugs during future development.
- **PROOF:** HN veteran acct1771 quoting Mosh's own security assessment in the Matrix.org security breach post-mortem thread comparing Mosh's track record to OpenSSH and OpenSSL. ([source](https://news.ycombinator.com/item?id=19857744))

### `SEC-334` — incident_response_containment (`PRIMARY`)
- **DON'T:** DO NOT treat blocking or revoking compromised credentials as complete incident containment without establishing the full effective blast radius of those credentials.
- **WHEN:** Responding to a confirmed credential compromise across production accounts, tokens, or API keys.
- **WHY:** Revoking the leaked secret only stops future direct logins; without mapping every resource, permission, and downstream system reachable by that credential, secondary persistence, lateral movement, or prior data exposure remains unknown.
- **PROOF:** HN veteran michaelscott in the Gitbook Breached thread recounting a client breach where blocking access had to be paired with determining the effective blast radius of compromised credentials. ([source](https://news.ycombinator.com/item?id=50354336))

### `SEC-335` — forensic_logging_architecture (`PRIMARY`)
- **DON'T:** DO NOT rely on logs coupled to the compromised host or credential boundary when investigating a security breach without independent logs to reconstruct activity.
- **WHEN:** Designing audit logging and performing forensic scoping after credential or infrastructure compromise.
- **WHY:** If an incident cannot be reconstructed from independent logs outside the compromised system's control, defenders cannot verify what the attacker touched, prove containment boundaries, or confirm whether logs were tampered with or incomplete.
- **PROOF:** HN veteran michaelscott in the Gitbook Breached thread emphasizing that reconstructing activity from independent logs is critical for establishing breach boundaries both during an incident and for future events. ([source](https://news.ycombinator.com/item?id=50354336))

### `SEC-337` — threat_intel_incident_tracking (`PRIMARY`)
- **DON'T:** DO NOT rely primarily on company blog posts, news articles, or vendor PR updates as your primary feed when tracking real-world security incidents and breach patterns.
- **WHEN:** Building an incident-tracking dataset or monitoring breach trends across organizations for threat intelligence or compliance benchmarking.
- **WHY:** Self-published company blogs and tech news outlets introduce high noise, selective framing, and inconsistent disclosure standards compared to mandatory regulatory filings submitted to the SEC, State Attorneys General, or HHS.
- **PROOF:** HN veteran ahoog42 in the Gitbook Breached thread explaining why their incident tracker focuses on SEC, State AG, and HHS filings because news, blogs, and company posts contain too much noise. ([source](https://news.ycombinator.com/item?id=50354336))

### `SEC-340` — elevator_machine_room_controller_security (`PRIMARY`)
- **DON'T:** NEVER leave elevator motor/machine rooms weakly secured while trusting cab or hallway fixtures to enforce access controls, because the controller cabinet houses all motion and door logic.
- **WHEN:** When designing or auditing physical security boundaries around multi-floor traction or hydraulic elevator systems.
- **WHY:** Cab buttons, hall lanterns, and fixtures contain virtually no independent decision-making circuitry; every motor command, door-operator signal, and safety/routing circuit wires back to the machine-room controller cabinet.
- **PROOF:** Howard Payne and Deviant Ollam (SecTor 2014, "Elevator Hacking") dissect a Dover hydraulic controller cabinet to demonstrate that all motion, door, and fixture logic is centralized in the machine-room box. ([source](https://www.youtube.com/watch?v=QM13-o1Fcxc))

### `SEC-342` — elevator_attendant_vs_independent_mode (`PRIMARY`)
- **DON'T:** DO NOT confuse Attendant mode with Independent Service mode when attempting to isolate an elevator cab from public floor traffic or hall calls.
- **WHEN:** When operating an elevator in a special service mode during a physical assessment or controlled cab movement.
- **WHY:** Unlike Independent Service, Attendant mode continues servicing up and down hallway demand and stopping at occupied floors unless the operator explicitly presses the cab bypass or non-stop button.
- **PROOF:** Howard Payne and Deviant Ollam (SecTor 2014, "Elevator Hacking") contrast Attendant mode controls (up/down/bypass/non-stop) against Independent Service to warn against assuming Attendant mode isolates the cab. ([source](https://www.youtube.com/watch?v=QM13-o1Fcxc))

### `SEC-343` — red_team_engagement_scoping (`PRIMARY`)
- **DON'T:** NEVER scope, sell, or evaluate standalone physical covert entry (such as latch slipping or under-door tools) or standard penetration tests as "red teaming" or "purple teaming."
- **WHEN:** When procurement, security leadership, or consulting teams define rules of engagement and deliverables for offensive assessments.
- **WHY:** Because offensive security lacks binding terminology standards, rebranding a basic pentest or covert break-in as "red" or "purple" teaming lets vendors charge double without delivering true full-scope adversarial emulation or defensive integration.
- **PROOF:** Deviant Ollam (SANS ICS Summit 2018, "You’re Probably Not Red Teaming") cites Chris Gates, Nickerson, Dave Kennedy, and Carlos Perez to call out relabeled covert entry demos and double-billed "purple team" pentests. ([source](https://www.youtube.com/watch?v=S75Fti-7Y9Q))

### `SEC-345` — pacs_ownership_governance (`PRIMARY`)
- **DON'T:** NEVER allow Physical Access Control Systems (badge readers and electronic door controllers) to sit in an unowned boundary between physical facilities and IT/infosec teams.
- **WHEN:** When assigning operational ownership, monitoring, and hardening responsibility across physical, digital, and human security domains.
- **WHY:** Attackers specifically target crossover systems where physical locks meet network/electronic infrastructure because ambiguous ownership leaves tamper alerts unwired, firmware unpatched, and logs unmonitored by both teams.
- **PROOF:** Deviant Ollam (SANS ICS Summit 2018, "You’re Probably Not Red Teaming") credits Nickerson on attacking the "juicy overlap spots" like physical access control systems where nobody clearly owns or manages the system. ([source](https://www.youtube.com/watch?v=S75Fti-7Y9Q))

### `SEC-346` — key_cabinet_lock_hygiene (`PRIMARY`)
- **DON'T:** NEVER store high-security keys, master keys, or restricted facility keys inside a key cabinet secured by a cheap low-security wafer or cam lock.
- **WHEN:** When managing physical key control for high-value facilities, server rooms, or multi-door master key systems.
- **WHY:** A trivial lock on the key cabinet becomes the single weakest link: an attacker picks or bypasses that crummy lock in seconds and walks away with the keys to every expensive high-security lock in the building.
- **PROOF:** Deviant Ollam (SANS ICS Summit 2018, "You’re Probably Not Red Teaming") demonstrates picking a low-grade key cabinet lock protecting a facility's entire set of expensive locks and keys. ([source](https://www.youtube.com/watch?v=S75Fti-7Y9Q))

### `SEC-350` — pacs_cloning_visual_detection (`PRIMARY`)
- **DON'T:** DO NOT rely on spotting overt electronic cloning hardware like a Proxmark at badge readers to detect cloned-credential intrusions.
- **WHEN:** When monitoring physical security cameras or reception checkpoints for RFID/NFC badge replay and credential cloning attacks.
- **WHY:** Once an attacker captures badge data, they can clone the credential onto ordinary-looking key fobs or subdermal RFID implants in their hands, presenting a completely natural gesture at the reader.
- **PROOF:** Deviant Ollam (SANS ICS Summit 2018, "You’re Probably Not Red Teaming") demonstrates his wife opening a controlled door using a cloned credential stored in a subdermal hand implant rather than visibly holding a Proxmark. ([source](https://www.youtube.com/watch?v=S75Fti-7Y9Q))

### `SEC-353` — covert_entry_staging_concealment (`PRIMARY`)
- **DON'T:** DO NOT loiter in hallways or lobbies while waiting for a teammate to return with a drop box or delayed gear.
- **WHEN:** Holding position inside a multi-elevator building after initial entry while waiting on a teammate or hardware.
- **WHY:** Standing idle in corridors invites scrutiny from building staff and security, whereas switching one elevator car to independent mode with elevator control keys lets an operator hold inside undisturbed for hours because occupants rarely question why one car is not arriving.
- **PROOF:** SANS Institute talk "You’re Probably Not Red Teaming (And Usually I’m Not, Either)" (SANS ICS Summit 2018), describing using elevator control keys to put an elevator on independent service while a teammate went back to the hotel to troubleshoot a drop box keyboard, noting operators have hidden inside elevators for hours unnoticed because occupants simply take other arriving cars. ([source](https://www.youtube.com/watch?v=S75Fti-7Y9Q))

### `SEC-355` — non_destructive_latch_bypass (`PRIMARY`)
- **DON'T:** DO NOT use metal latch-slipping tools like a mini jim or rescue jim on a walkthrough when plastic shims will open the door.
- **WHEN:** Demonstrating latch-slipping vulnerabilities on client doors in front of skeptical executives during a site visit.
- **WHY:** Even non-destructive metal bypass tools leave visible scratches, marks, and scuffs on door frames and hardware, which alienates nervous or skeptical executives who judge consultants on property care.
- **PROOF:** DeviantOllam ("What You Do and Don't Need in a Physical Security Consulting Toolkit"), explaining why he reaches for plastic door shims instead of a metal mini jim or rescue jim on consultation jobs so demonstrations remain free of cosmetic scratches and scuffs. ([source](https://www.youtube.com/watch?v=SzzEn0s8JA4))

### `SEC-356` — hinge_pin_vulnerability_demos (`PRIMARY`)
- **DON'T:** DO NOT pull an entire door off its frame during a physical security site visit to prove non-captive hinge pins.
- **WHEN:** Demonstrating exposed non-captive door hinges to a client during an on-site security walkthrough.
- **WHY:** Dismantling an entire door risks dropping heavy door hardware, damaging frames, and disrupting client operations; knocking out a single hinge pin delivers the exact same "non-captive hinge" proof safely.
- **PROOF:** DeviantOllam ("What You Do and Don't Need in a Physical Security Consulting Toolkit"), stating he neither expects nor advises taking a door off its frame on a site visit and instead uses a pen-sized punch to knock out a single hinge pin for visual proof. ([source](https://www.youtube.com/watch?v=SzzEn0s8JA4))

### `SEC-358` — air_travel_bypass_kit_logistics (`PRIMARY`)
- **DON'T:** NEVER pack canned air or compressed gas dusters in airline luggage when traveling to a physical security assessment.
- **WHEN:** Packing a physical pentest or site-survey toolkit for commercial flights to a client site.
- **WHY:** Compressed gas canisters cannot be carried on commercial flights and will delay or fail airport screening; instead, pack only a long extendo straw to trigger under-door REX sensors and buy canned air locally on arrival.
- **PROOF:** DeviantOllam ("What You Do and Don't Need in a Physical Security Consulting Toolkit"), explaining that he cannot fly with compressed gas so he packs only a long replacement extendo straw (straightened with a hairdryer or lighter if kinked) and buys canned air locally at Staples, Best Buy, or OfficeMax. ([source](https://www.youtube.com/watch?v=SzzEn0s8JA4))

### `SEC-359` — lock_bumping_surface_preservation (`PRIMARY`)
- **DON'T:** DO NOT bump a pin-tumbler cylinder during a client walkthrough without rubber bump softening rings installed on the key.
- **WHEN:** Demonstrating lock-bumping exposure on installed client door cylinders during a site assessment.
- **WHY:** Striking an unpadded metal bump key repeatedly slams the key shoulder against the plug and leaves visible dents or scars on the lock's front face plate, turning an assessment demo into cosmetic hardware damage.
- **PROOF:** DeviantOllam ("What You Do and Don't Need in a Physical Security Consulting Toolkit"), warning that any bumping on a client walkthrough with Schlage or Kwikset bump keys requires bump softening bands to prevent front face plate damage. ([source](https://www.youtube.com/watch?v=SzzEn0s8JA4))

### `SEC-360` — padlock_shimming_finish_damage (`PRIMARY`)
- **DON'T:** DO NOT insert steel padlock shims into anodized aluminum or nicely finished padlocks during a corporate site assessment.
- **WHEN:** Shimming padlocks in situ during a corporate physical security walkthrough or audit.
- **WHY:** Hard steel shims scrape deep gashes into anodized aluminum and finished padlock bodies, triggering disproportionate pushback from corporate clients over visible cosmetic scarring; softer aluminum shims avoid marring the finish.
- **PROOF:** DeviantOllam ("What You Do and Don't Need in a Physical Security Consulting Toolkit"), advising aluminum shims or scored soda-can metal cut with TSA-legal folding scissors instead of steel shims because "Corporate America can be twitchy about how things look." ([source](https://www.youtube.com/watch?v=SzzEn0s8JA4))

### `SEC-362` — door_alarm_sensor_bypass_demos (`PRIMARY`)
- **DON'T:** DO NOT haul RFID cloning gear into a lightweight survey folder when a search pole and taped magnets handle door-sensor demos.
- **WHEN:** Touring alarmed badge-controlled doors with executives during a physical security site survey.
- **WHY:** Packing bulky electronic cloning rigs weighs down a survey binder, whereas locating the magnetic door sensor with a search pole and masking it with a taped magnet lets you open an alarmed door unnoticed and peel the tape to sound the alarm immediately.
- **PROOF:** DeviantOllam ("What You Do and Don't Need in a Physical Security Consulting Toolkit"), keeping Proxmark electronics in his laptop kit while carrying only a magnetic search pole and white/black taped magnets to silently mask door reed sensors and trigger alarms on cue during tours. ([source](https://www.youtube.com/watch?v=SzzEn0s8JA4))

### `SEC-363` — site_survey_hand_tool_selection (`PRIMARY`)
- **DON'T:** DO NOT pack full-size hammers, large screwdrivers, or heavy mechanic bit sets into a site-survey consulting toolkit.
- **WHEN:** Assembling travel hand tools for physical security walkthroughs and card-reader mounting inspections.
- **WHY:** Full-size demolition tools bloat a travel kit for tasks you should not perform unasked; a pocket bit holder with specific tamper bits (like spanner #6) exposes loose card readers, while maintenance can supply heavy tools if the client explicitly authorizes destructive testing.
- **PROOF:** DeviantOllam ("What You Do and Don't Need in a Physical Security Consulting Toolkit"), carrying only a tiny bit holder with targeted bits like a spanner #6 for wall card readers and noting that if a client actually requests destructive testing, the client can fetch a hammer or large screwdriver from maintenance. ([source](https://www.youtube.com/watch?v=SzzEn0s8JA4))

### `SEC-364` — physical_forensics_documentation (`PRIMARY`)
- **DON'T:** DO NOT shoot in-situ physical security defect or forensic evidence photos without placing an evidence ruler in the frame.
- **WHEN:** Photographing physical hardware gaps, key profiles, or forensic evidence on site for assessment reports.
- **WHY:** Close-up photographs without an in-frame scale reference cannot be accurately measured after leaving the building, rendering key decoding, clearance checks, and forensic measurements unusable.
- **PROOF:** DeviantOllam ("What You Do and Don't Need in a Physical Security Consulting Toolkit"), emphasizing that he always carries a small straight-edge evidence ruler specifically for in-situ photographs and forensic documentation. ([source](https://www.youtube.com/watch?v=SzzEn0s8JA4))

### `SEC-365` — covert_entry_attack_prioritization (`PRIMARY`)
- **DON'T:** DO NOT treat single-pin lockpicking as a primary entry method in physical penetration tests or threat models.
- **WHEN:** Planning covert building entry tactics or prioritizing physical security defenses for commercial sites.
- **WHY:** Real covert entry teams almost never waste time single-pin picking door cylinders when exposed hinge pins, un-deadlocked latches, and sensor bypasses grant entry in seconds without cylinder manipulation.
- **PROOF:** DeviantOllam on freeCodeCamp Talks ("Tactics of Physical Pen Testers"), stating that pin manipulation with lockpicks is roughly the ninth item on his covert entry team's list of tactics and debunking the myth that physical pentesters rely on picking doors at 2 AM. ([source](https://www.youtube.com/watch?v=VJ4FDOw9NcI))

### `SEC-377` — physical_pentest_entry_triage (`PRIMARY`)
- **DON'T:** NEVER start a covert physical entry attempt by picking pin-tumbler locks before checking hinges, latch fitment, door gaps, and REX sensors for faster bypasses.
- **WHEN:** When conducting authorized physical penetration tests or red-team entries against locked commercial buildings.
- **WHY:** Picking pins at a threshold consumes minutes of exposed dwell time and fails against well-pinned cylinders, whereas latch slipping, hinge-pin removal, crash-bar reach-through, and REX triggers routinely defeat the surrounding door hardware in seconds.
- **PROOF:** Deviant Ollam (Wild West Hackin' Fest / SANS Offensive Operations) notes that pin-tumbler lockpicking is roughly "the ninth thing on the list" used on real covert entry ops and cites career locksmith Keith's daily field kit, which relied on latch-slipping tools like a Carolina roller rather than picks. ([source](https://www.youtube.com/watch?v=rnmcRTnTNC8))

### `SEC-378` — covert_entry_electronic_lock_timing (`PRIMARY`)
- **DON'T:** DO NOT push or pull on a mag-locked or electric-strike door during a REX bypass until you hear the solenoid or electromagnet audibly release.
- **WHEN:** When triggering an interior REX sensor from outside a locked badge-controlled door using cold duster gas or warm vapor clouds.
- **WHY:** Prematurely pulling or rattling an energized mag lock or solenoid strike creates loud mechanical noise that alerts nearby staff without opening the door, whereas waiting for the distinct release click confirms the vapor has reached the sensor and enables a clean, silent entry.
- **PROOF:** Deviant Ollam (freeCodeCamp Talks) describes Dave and Ben Ten's REX bypass technique where Dave blows a sub-ohm vape cloud through the door gap and specifically listens to hear the solenoid/electromagnet trigger before touching the door. ([source](https://www.youtube.com/watch?v=VJ4FDOw9NcI))

### `SEC-380` — network_closet_physical_perimeter (`PRIMARY`)
- **DON'T:** DO NOT house routers, switches, or core network gear with accessible console ports behind standard drywall and unhardened interior doors.
- **WHEN:** When designing or auditing physical security boundaries for data closets, IDF/MDF rooms, and enterprise network infrastructure.
- **WHY:** Careful network segmentation and logical access controls become meaningless if a physical intruder can defeat cheap drywall or Home Depot-grade doors and plug console cables directly into the underlying network hardware.
- **PROOF:** Deviant Ollam (SANS Offensive Operations webcast) emphasizes from his sysadmin background that physical access allowing an attacker to plug console cables into network gear compromises the entire environment regardless of logical security, undermining network defenses via cheap walls and doors. ([source](https://www.youtube.com/watch?v=raBMFqZRB0s))

### `SEC-381` — door_hinge_retrofits (`PRIMARY`)
- **DON'T:** DO NOT leave conventional door hinges with standard screws during a security retrofit on the assumption that upgrading hinges requires buying new hardware and rehanging every door.
- **WHEN:** Retrofitting physical security onto existing doors that have conventional hinges without security studs or non-removable pins.
- **WHY:** Standard hinges can be defeated by removing hinge pins or screws, whereas swapping two existing screws per hinge for ~$2 jamb pins converts a conventional hinge into a security hinge without rehanging the door.
- **PROOF:** Wild West Hackin' Fest ("I'll Let Myself In: Tactics of Physical Pen Testers", part 2): practitioner recommends replacing two screws per conventional hinge with ~$2 jamb pins to create a security hinge without buying new hinges or rehanging doors. ([source](https://www.youtube.com/watch?v=rnmcRTnTNC8))

### `SEC-388` — after_hours_deadbolt_usage (`PRIMARY`)
- **DON'T:** DO NOT leave an installed interior thumb-turn deadbolt unlocked overnight in a closed, low-occupancy building out of misplaced fear of violating fire egress rules.
- **WHEN:** Locking up a low-occupancy commercial or office facility at night (such as 3:00 AM after hours) when a deadbolt is already mounted on the exit door.
- **WHY:** Leaving the deadbolt unthrown leaves only the panic latch holding the door, letting an attacker trip the interior crash bar or exit paddle through the door gap when throwing the thumb-turn deadbolt is code-compliant in a low-occupancy building.
- **PROOF:** Wild West Hackin' Fest ("I'll Let Myself In: Tactics of Physical Pen Testers", part 3): nighttime 3:00 AM penetration of a low-occupancy structure where the facility failed to set an existing thumb-turn deadbolt right on the door. ([source](https://www.youtube.com/watch?v=rnmcRTnTNC8))

### `SEC-392` — rex_solenoid_audio_confirmation (`PRIMARY`)
- **DON'T:** DO NOT yank or push an electromagnetically locked door immediately after injecting a vapor cloud without first listening for the solenoid or maglock to release.
- **WHEN:** Executing a covert REX-sensor thermal bypass with vape vapor or compressed gas on an electronically controlled door.
- **WHY:** Thermal clouds take a moment to drift into the REX sensor's field of view and trip the relay; pulling the door while the electromagnet is still energized creates noise and suspicion, whereas waiting for the audible solenoid release confirms entry.
- **PROOF:** Wild West Hackin' Fest ("I'll Let Myself In: Tactics of Physical Pen Testers", part 4): Dave blowing a sub-ohm e-cig cloud through a door gap while waiting and listening for the audible solenoid click before opening the unlocked door. ([source](https://www.youtube.com/watch?v=rnmcRTnTNC8))

### `SEC-394` — opsec_recon_authorization (`PRIMARY`)
- **DON'T:** DO NOT run port scans or lock-checking probes against external networks or hosts without explicit authorization
- **WHEN:** When testing security controls or exploring unfamiliar external networks and hosts.
- **WHY:** Just like rattling doors and testing windows on a house, unauthorized network probing triggers defensive alarms and legal escalation.
- **PROOF:** Shatter (DEF CON 9, "FAQ The Newbies") analogizing unauthorized port scans to casing and rattling a homeowner's locks and windows, leading to police involvement. ([source](https://www.youtube.com/watch?v=Fq_ua1tmZEo))

### `SEC-395` — network_retaliation_collateral (`PRIMARY`)
- **DON'T:** NEVER launch packet floods or denial-of-service attacks across shared Internet paths over online disputes
- **WHEN:** When provoked during online arguments on chat networks like IRC or tempted to retaliate against a remote host.
- **WHY:** Floods traversing multiple hops saturate intermediate operators' routers at their expense, causing collateral outages and legal backlash.
- **PROOF:** Shatter (DEF CON 9, "FAQ The Newbies") noting that flooding a target five hops away ties up three intermediate operators' systems on their dime and brings backlash. ([source](https://www.youtube.com/watch?v=Fq_ua1tmZEo))

### `SEC-401` — enterprise_patch_adoption (`PRIMARY`)
- **DON'T:** DO NOT assume users or embedded devices apply critical runtime security patches within weeks of vendor release
- **WHEN:** When estimating fleet exposure windows or threat models after a major Java security update ships.
- **WHY:** Empirical telemetry shows 93% of users stay unpatched a month post-release—often up to a year—and Java Cards lack clear update paths.
- **PROOF:** Brian Gorenc (Black Hat USA 2013) citing a Websense study showing 93% of Java users unpatched one month post-release alongside 1.4 billion annual Java Cards with unclear patching. ([source](https://www.youtube.com/watch?v=HO0CkhndCQQ))

### `SEC-402` — vulnerability_audit_prioritization (`PRIMARY`)
- **DON'T:** DO NOT allocate Java security auditing or hardening effort evenly across all fifty-plus architectural subcomponents
- **WHEN:** When prioritizing a large multi-component runtime architecture for security auditing or attack-surface reduction.
- **WHY:** Half of all remotely exploitable vulnerabilities cluster in five components—Deployment, 2D, Libraries, JavaFX, and AWT—wasting uniform effort.
- **PROOF:** Brian Gorenc and Jasiel Spelman (Black Hat USA 2013) analyzing 120+ Java bugs (2011-2013) and finding five components produced 50% of remotely exploitable flaws. ([source](https://www.youtube.com/watch?v=HO0CkhndCQQ))

### `SEC-403` — patch_regression_assumption (`PRIMARY`)
- **DON'T:** NEVER assume a single vendor patch release eliminates future vulnerabilities in historically defect-heavy components
- **WHEN:** When evaluating residual risk in Java Deployment or 2D subsystems immediately after a quarterly patch.
- **WHY:** Deployment and 2D required fixes in every single release from 2011 to 2013, including double-digit flaws in one patch, proving persistent fragility.
- **PROOF:** Brian Gorenc and Jasiel Spelman (Black Hat USA 2013) showing Java Deployment and 2D had patched bugs in every single release, with double-digit flaws in February 2013. ([source](https://www.youtube.com/watch?v=HO0CkhndCQQ))

### `SEC-404` — cvss_privilege_calibration (`PRIMARY`)
- **DON'T:** DO NOT accept vendor CVSS severity scores for client-side applets without checking the assumed user privilege level
- **WHEN:** When triaging remediation or comparing vulnerability severity using vendor-published risk matrices.
- **WHY:** Scoring applets assuming administrative privileges inflates severity ratings compared to standard least-privilege desktop deployments.
- **PROOF:** Brian Gorenc (Black Hat USA 2013) noting Oracle's risk matrix assumes administrative privileges for applet/Web Start CVSS scoring even though most users do not run as admin. ([source](https://www.youtube.com/watch?v=HO0CkhndCQQ))

### `SEC-408` — java_component_attack_surface_triage (`PRIMARY`)
- **DON'T:** DO NOT deprioritize Java 2D, Sound, JavaFX, or Deployment components during security audits and patching.
- **WHEN:** When triaging attack surface and vulnerability backlogs across Java runtime installations.
- **WHY:** Zero-day submissions heavily cluster in these components, yielding 36% of ZDI Java bugs with CVSS >= 9 (9.28 average) and active exploitation in the wild.
- **PROOF:** Black Hat USA 2013 ('Java Every-Days: Exploiting Software Running on 3 Billion Devices'): ZDI zero-day submissions clustered in 2D, Sound, JavaFX, Deployment, and libraries, with 36% scoring CVSS >= 9 (9.28 avg). ([source](https://www.youtube.com/watch?v=HO0CkhndCQQ))

### `SEC-409` — conference_venue_compliance (`PRIMARY`)
- **DON'T:** NEVER prepare or distribute unlicensed food during a conference panel without clearing health codes and hotel contracts.
- **WHEN:** When organizing live stunts, giveaways, or audience hospitality at hotel-hosted security conferences.
- **WHY:** Serving unpermitted food violates local health regulations and breaches hotel catering exclusivity contracts, forcing last-minute cancellations or venue penalties.
- **PROOF:** DEF CON Comedy Jam Part VII (Fail Panel): Panelists had to halt a multi-year live waffle-making tradition after discovering it violated health codes and DEF CON's hotel contract. ([source](https://www.youtube.com/watch?v=KmDvrxo2SmM))

### `SEC-410` — vulnerability_management_cvss_triage (`PRIMARY`)
- **DON'T:** NEVER drive vulnerability remediation SLAs solely off CVSS High or Critical severity scores.
- **WHEN:** When prioritizing patch backlogs across enterprise servers and software stacks with limited engineering capacity.
- **WHY:** Roughly 88% of NVD vulnerabilities that are never attacked are scored High or Critical, wasting scarce remediation bandwidth while active threats remain unpatched.
- **PROOF:** Black Hat ('Those Don't Matter! Effective Prioritization Through Exploit Prediction'): Kenna/Cyentia NVD analysis found ~88% of vulnerabilities that are never attacked carry High or Critical CVSS scores. ([source](https://www.youtube.com/watch?v=dtexyHPSbkU))

### `SEC-411` — vulnerability_remediation_window_planning (`PRIMARY`)
- **DON'T:** DO NOT assume multi-month patching grace periods after a high-risk CVE is publicly disclosed.
- **WHEN:** When setting patch turnaround timelines for exposed production systems after CVE publication.
- **WHY:** Empirical telemetry shows exploits are released into the wild within an average two-week window around CVE publication, leaving minimal time before active compromise.
- **PROOF:** Black Hat ('Those Don't Matter! Effective Prioritization Through Exploit Prediction'): Kenna and Cyentia Institute telemetry showed exploits release into the wild within an average 2-week window around CVE publication. ([source](https://www.youtube.com/watch?v=dtexyHPSbkU))

### `SEC-412` — cve_volume_exhaustion_triage (`PRIMARY`)
- **DON'T:** NEVER attempt uniform remediation across every newly issued CVE after MITRE's CNA expansion.
- **WHEN:** When managing enterprise vulnerability intake following distributed CNA CVE numbering spikes.
- **WHY:** Distributed CNAs sharply inflate total CVE volume, yet only ~2% of vulnerabilities face real exploitation, causing remediation queues to stall on irrelevant noise.
- **PROOF:** Black Hat ('Those Don't Matter! Effective Prioritization Through Exploit Prediction'): Kenna/Cyentia research showed distributed CNAs spiked CVE counts while only ~2% of named vulnerabilities actually matter. ([source](https://www.youtube.com/watch?v=dtexyHPSbkU))

### `SEC-413` — microcode_sidechannel_blanket_patching (`PRIMARY`)
- **DON'T:** DO NOT mandate blanket microcode and full-stack patching for side-channel flaws without risk triage.
- **WHEN:** When responding to multi-layer CPU/hardware vulnerabilities like Meltdown and Spectre across heterogeneous servers.
- **WHY:** Microcode and multi-layer updates impose heavy operational complexity across the stack, consuming engineering time needed to remediate actively exploited threats.
- **PROOF:** Black Hat ('Those Don't Matter! Effective Prioritization Through Exploit Prediction'): Speakers cited Meltdown and Spectre microcode/stack patching as infeasible to fix universally across modern servers under real time constraints. ([source](https://www.youtube.com/watch?v=dtexyHPSbkU))

### `SEC-414` — vulnerability_signal_filtering (`PRIMARY`)
- **DON'T:** NEVER route raw vulnerability scanner telemetry straight into remediation queues without exploit-prediction filtering.
- **WHEN:** When operating enterprise vulnerability sensor networks with constrained security analyst headcount.
- **WHY:** Raw sensor output mirrors high-noise IDS false positives, drowning scarce analysts in non-actionable alerts and delaying fixes for genuine exposures.
- **PROOF:** Black Hat ('Those Don't Matter! Effective Prioritization Through Exploit Prediction'): Speakers equated unfiltered vulnerability sensor data to un-tuned IDS alert floods overwhelming limited security teams. ([source](https://www.youtube.com/watch?v=dtexyHPSbkU))

### `SEC-415` — vuln_prioritization_recency_trap (`PRIMARY`)
- **DON'T:** DO NOT prioritize vulnerability remediation solely by CVE publication recency or focus exclusively on newly released patches.
- **WHEN:** When triaging enterprise vulnerability backlogs and allocating limited patching capacity across production assets.
- **WHY:** Focusing only on newly disclosed vulnerabilities misses the large body of older, actively exploited CVEs (such as 2014–2015 flaws still exploited years later and 2017 CVEs topping 2018 exploitation counts), leaving core attack paths unpatched.
- **PROOF:** Black Hat talk 'Those Don't Matter! Effective Prioritization Through Exploit Prediction' (Kenna Security, part 3), reporting 2018 exploitation data where the most exploited vulnerability was from 2017 while 2014–2015 vulnerabilities continued driving daily threats. ([source](https://www.youtube.com/watch?v=dtexyHPSbkU))

### `SEC-416` — vuln_exploit_timeline_sla (`PRIMARY`)
- **DON'T:** DO NOT use the ~55-day aggregate median time-to-exploit as a uniform patching SLA or assumed safe grace period across all CVEs.
- **WHEN:** When defining enterprise remediation deadlines and patch-window SLAs measured from CVE publication dates.
- **WHY:** Aggregate time-to-first-exploit hides extreme spread across vulnerabilities: real-world exploitation events routinely occur on the day of publication or even before public release, leaving SLA-bound defenders exposed well before 55 days elapse.
- **PROOF:** Black Hat talk 'Those Don't Matter! Effective Prioritization Through Exploit Prediction' (Kenna Security, part 3), showing that release-to-first-exploitation spans from pre-disclosure and release day around a ~55-day overall median. ([source](https://www.youtube.com/watch?v=dtexyHPSbkU))

### `SEC-417` — vuln_vendor_stratification (`PRIMARY`)
- **DON'T:** DO NOT apply a single coarse vendor-level release-to-exploit policy to Microsoft vulnerabilities the way you might for Apple or Mozilla.
- **WHEN:** When stratifying vulnerability remediation policies and exploit timelines by software vendor or product family.
- **WHY:** While Apple and Mozilla vulnerabilities exhibit slower release-to-exploitation timelines in the wild, Microsoft vulnerabilities span the entire timeline spectrum and fail to separate exploited from benign CVEs without deeper vulnerability-level data.
- **PROOF:** Black Hat talk 'Those Don't Matter! Effective Prioritization Through Exploit Prediction' (Kenna Security, part 3), contrasting clear release-to-exploit separation in Apple and Mozilla against wide, unseparated spread across Microsoft vulnerabilities. ([source](https://www.youtube.com/watch?v=dtexyHPSbkU))

### `SEC-418` — vuln_severity_slice_granularity (`PRIMARY`)
- **DON'T:** DO NOT rely on coarse 'Critical'-only severity slicing—even with real-time dynamic feeds—as a sufficient vulnerability remediation policy.
- **WHEN:** When automating dynamic vulnerability queues to decide which findings enter immediate remediation workflows.
- **WHY:** Real-time feeds filtered merely by broad severity buckets like 'Critical' lack the per-vulnerability feature granularity required to distinguish actively exploited flaws from unexploited ones, misallocating scarce remediation time.
- **PROOF:** Black Hat talk 'Those Don't Matter! Effective Prioritization Through Exploit Prediction' (Kenna Security, part 3), explaining why dynamic real-time 'Critical' slicing still lacks per-vulnerability granularity to target exploited threats efficiently. ([source](https://www.youtube.com/watch?v=dtexyHPSbkU))

### `SEC-419` — vuln_scoring_empirical_validation (`PRIMARY`)
- **DON'T:** DO NOT deploy intuition-driven internal vulnerability scoring rubrics into production without validating them against exploitation telemetry.
- **WHEN:** When building custom risk-scoring formulas based on assumed attacker payoff or box-level reachability.
- **WHY:** Human intuitions about the exploitation process frequently diverge from real-world attacker behavior; unvalidated scoring rules prioritize theoretical risk over vulnerabilities that actually trigger exploitation events in production environments.
- **PROOF:** Black Hat talk 'Those Don't Matter! Effective Prioritization Through Exploit Prediction' (Kenna Security, part 4), noting that internal heuristics around attacker gain and host reachability are intuition-based and must be confirmed against 13M-asset / ~3B-vulnerability and exploit-event datasets. ([source](https://www.youtube.com/watch?v=dtexyHPSbkU))

### `SEC-420` — vuln_detection_telemetry_feedback (`PRIMARY`)
- **DON'T:** DO NOT evaluate vulnerability remediation programs using scanner inventories alone without joining detection-and-response attack telemetry.
- **WHEN:** When assessing whether a prevention or patch-prioritization strategy is actually stopping real-world compromises.
- **WHY:** Vulnerability scan datasets cannot tell you which flaws attackers actively exploit; siloing detection-and-response signals (IDS triggers, reversed malware, emerging-threat attacks) away from vulnerability management leaves remediation efficacy unmeasurable.
- **PROOF:** Black Hat talk 'Those Don't Matter! Effective Prioritization Through Exploit Prediction' (Kenna Security, part 4), pairing 13M-asset / ~3B-vulnerability data with ReversingLabs malware submissions, AlienVault/IDS triggers, and Proofpoint Emerging Threats attack events. ([source](https://www.youtube.com/watch?v=dtexyHPSbkU))

### `SEC-421` — vuln_coverage_efficiency_tradeoff (`PRIMARY`)
- **DON'T:** DO NOT optimize vulnerability prioritization for coverage alone without simultaneously measuring remediation efficiency.
- **WHEN:** When tuning prioritization thresholds under finite operational patch windows across large asset fleets.
- **WHY:** Chasing high coverage of exploited CVEs without tracking efficiency causes teams to waste scarce patch windows remediating unexploited vulnerabilities, exhausting engineering capacity while still risking gaps in true threat coverage.
- **PROOF:** Black Hat talk 'Those Don't Matter! Effective Prioritization Through Exploit Prediction' (Kenna Security, part 4), using Jay's robot-lawnmower analogy where mowing your neighbor's yard represents wasted remediation effort alongside missing parts of your own lawn. ([source](https://www.youtube.com/watch?v=dtexyHPSbkU))

### `SEC-422` — vuln_remediation_retrospective_window (`PRIMARY`)
- **DON'T:** DO NOT evaluate whether a vulnerability prioritization strategy selected the right fixes before a ~6-month retroactive observation window.
- **WHEN:** When conducting post-patch reviews to measure coverage and lead-time adequacy of a vulnerability prioritization model.
- **WHY:** Exploitation events and patching lead-time outcomes surface asynchronously after release; premature short-term audits misjudge model coverage because you can only verify retroactively ~6 months out whether prioritized flaws became active threats.
- **PROOF:** Black Hat talk 'Those Don't Matter! Effective Prioritization Through Exploit Prediction' (Kenna Security, part 4), explaining that whether patched vulnerabilities matched actual threats with enough lead time is only known retroactively ~6 months later. ([source](https://www.youtube.com/watch?v=dtexyHPSbkU))

### `SEC-131` — input_handling_logging (`ENCYC`)
- **DON'T:** DO NOT evaluate untrusted log strings as dynamic directory or naming lookups (such as JNDI/LDAP) inside logging frameworks.
- **WHEN:** Application logging pipelines that record user-controlled strings using frameworks with active lookup interpolation.
- **WHY:** Allowing logged input to trigger outbound JNDI/LDAP resolution lets attackers redirect the server to malicious endpoints to load remote code or exfiltrate secrets.
- **PROOF:** Log4Shell enabled arbitrary Java code execution and data leakage across Log4j deployments via attacker-controlled JNDI/LDAP lookups. ([source](https://en.wikipedia.org/wiki/Log4Shell))

### `SEC-134` — server_trust_boundaries (`ENCYC`)
- **DON'T:** DO NOT let server-side fetch utilities issue outbound requests to arbitrary user-supplied URLs or unrestricted URI schemes.
- **WHEN:** Backend services that fetch remote resources on behalf of users from environments hosting internal services, localhost APIs, or cloud metadata endpoints.
- **WHY:** The server's internal network position bypasses external firewalls, allowing attackers to probe localhost, internal hosts, or cloud metadata via HTTP or alternate schemes.
- **PROOF:** SSRF vulnerabilities abuse server-side request execution across HTTP and non-HTTP schemes to access restricted internal and cloud metadata assets. ([source](https://en.wikipedia.org/wiki/Server-side_request_forgery))

### `SEC-135` — web_auth_session (`ENCYC`)
- **DON'T:** DO NOT authorize state-changing web requests solely via browser-attached ambient credentials (such as cookies) without explicit request-origin or token verification.
- **WHEN:** State-changing HTTP endpoints accessed by authenticated browser sessions when third-party pages can trigger cross-origin requests.
- **WHY:** Browsers automatically attach session cookies to cross-origin requests from hidden forms, image tags, or scripts, allowing a malicious site to abuse the server's trust in the user's browser.
- **PROOF:** CSRF exploits force authenticated users' browsers to submit unintended state-changing or data-leaking requests without user knowledge. ([source](https://en.wikipedia.org/wiki/Cross-site_request_forgery))

## Tier B — Behavioral, Cognitive & Social Mechanics (17)

### `SEC-137` — password_policy (`PRIMARY`)
- **DON'T:** DO NOT enforce rigid password complexity and expiration policies that sacrifice human memorability for theoretical guessing resistance.
- **WHEN:** When designing password policies for average human users who must remember credentials.
- **WHY:** By AviD's Rule of Usability ("security at the expense of usability comes at the expense of security"), forcing unmemorizable complexity drives users to physically bypass the control by writing their passwords down and taping them to their screens.
- **PROOF:** "XKCD #936: Short complex password, or long dictionary passphrase?" notes that strict IT password complexity policies frequently result in users writing down passwords and taping them to their monitors. ([source](https://security.stackexchange.com/a/6116))

### `SEC-220` — sso_origin_phishing_conditioning (`PRIMARY`)
- **DON'T:** NEVER prompt users for third-party identity provider credentials (such as Facebook or Google passwords) on your own website's origin instead of redirecting.
- **WHEN:** Integrating "Login with Google/Facebook" authentication into websites or client applications.
- **WHY:** Collecting IdP credentials on a relying site's own URL breaks the core OAuth/OpenID guarantee that users can verify the IdP's authoritative origin in the browser address bar, grants the relying site direct access to raw user passwords, and trains users to ignore URL mismatches on real phishing pages.
- **PROOF:** Federated SSO origin-verification failure and phishing conditioning dissection (Security StackExchange practitioner analysis). ([source](https://security.stackexchange.com/questions/153446/is-authentication-using-facebook-google-considered-good-practice))

### `SEC-222` — unverified_account_gating (`PRIMARY`)
- **DON'T:** DO NOT grant unverified accounts access to meaningful application features—and DO NOT falsely report invalid credentials when the submitted password is correct.
- **WHEN:** Handling login attempts by registered users who submit valid credentials before clicking their email verification link.
- **WHY:** Permitting unverified sessions to use sensitive features enables abuse of unowned email addresses, while lying with an "incorrect username or password" error after valid password entry breaks user trust without preventing enumeration (the caller already proved password knowledge); signing into a feature-locked state with a re-send activation prompt prevents both failures.
- **PROOF:** Unverified-account state-machine and anti-enumeration trade-off analysis (Security StackExchange practitioner consensus). ([source](https://security.stackexchange.com/questions/213715/the-most-secure-way-to-handle-someone-forgetting-to-verify-their-account))

### `SEC-320` — physical_social_engineering_ot_access (`PRIMARY`)
- **DON'T:** NEVER allow unverified visitors claiming to be software vendors to enter sensitive facilities or connect personal laptops without out-of-band identity verification.
- **WHEN:** When securing physical access and vendor entry for critical infrastructure such as power plants or water treatment facilities.
- **WHY:** Even sites with heavily hardened cyber perimeters fall to social engineering; an operative posing as a systems software vendor with a laptop bypassed physical checks and compromised every NATO infrastructure site tested with a 100% success rate.
- **PROOF:** HN practitioner watersb in "Tell HN: Scribd Breached" recounting a NATO critical-infrastructure red teamer whose operative posing as a systems software vendor with a laptop compromised every tested power plant and water treatment site without failing. ([source](https://news.ycombinator.com/item?id=50312756))

### `SEC-336` — incident_postmortem_reporting (`PRIMARY`)
- **DON'T:** DO NOT label opportunistic exploits, random vulnerability scanning, or basic DDoS attacks as 'sophisticated, highly targeted attacks' in incident post-mortems.
- **WHEN:** Drafting external or internal post-incident disclosures and threat-model reviews after a breach or outage.
- **WHY:** Blaming routine compromises on an imaginary elite adversary masks mundane defensive failures—such as missing baseline patching or exposed services—and misleads engineers and stakeholders about the actual threat model they failed against.
- **PROOF:** HN veteran FearNotDaniel in the Gitbook Breached thread critiquing how incident reports routinely claim attacks were 'sophisticated, highly targeted' when companies are hit by script kiddies running random exploits or DDoS. ([source](https://news.ycombinator.com/item?id=50354336))

### `SEC-349` — pacs_dos_repair_pretext (`PRIMARY`)
- **DON'T:** NEVER grant an unverified technician wearing an integrator's logo shirt access to a malfunctioning badge door immediately after an unexplained 15-20 minute access-control outage.
- **WHEN:** When security guards or staff respond to a sudden, localized badge-reader denial-of-service failure at a critical doorway.
- **WHY:** Attackers who have implanted a reader sniffer deliberately DoS the door for 15-20 minutes to frustrate guards, then walk up in a matching integrator shirt offering to "fix" the trouble while gaining escorted access.
- **PROOF:** Deviant Ollam (SANS ICS Summit 2018, "You’re Probably Not Red Teaming") describes denying service to a sniffed door for 15-20 minutes until guards are frustrated, then arriving in an integrator-logo shirt as the pretext repairman. ([source](https://www.youtube.com/watch?v=S75Fti-7Y9Q))

### `SEC-351` — social_engineering_uniform_pretext (`PRIMARY`)
- **DON'T:** NEVER verify cash-in-transit couriers, delivery drivers, or infrequent maintenance vendors like elevator technicians solely by uniform, work gear, or casual "I belong here" demeanor.
- **WHEN:** When front-desk staff, retail managers, or guards handle cash pickups, vendor check-ins, or back-of-house maintenance access.
- **WHY:** Rarely seen contractors (such as semiannual elevator repair techs) and actors wearing improvised gear (like a weight belt, airsoft rig, or matching vendor hat) blend into routine background noise and bypass challenge completely.
- **PROOF:** Deviant Ollam (SANS ICS Summit 2018, "You’re Probably Not Red Teaming") cites a $75,000 Oklahoma Walmart fake-Loomis heist, an Alabama beer thief in a matching hat, and the semiannual elevator repair technician pretext. ([source](https://www.youtube.com/watch?v=S75Fti-7Y9Q))

### `SEC-352` — physical_pentest_elevator_pretext (`PRIMARY`)
- **DON'T:** DO NOT assume an elevator emergency phone routes to an external vendor like Otis when running a technician pretext.
- **WHEN:** Pressing an elevator emergency phone button during an on-site contractor pretext inside a target building.
- **WHY:** Many building e-phones terminate at an internal security desk extension rather than an off-site elevator service, often showing only generic "elevator" caller ID; expecting a third-party call center catches an unprepared operator off guard when local security answers and cannot identify your shaft.
- **PROOF:** SANS Institute talk "You’re Probably Not Red Teaming (And Usually I’m Not, Either)" (SANS ICS Summit 2018), where the speaker triggered an e-phone expecting an Otis line, reached an internal security guard named Kevin whose phone display only read "elevator", and used a three-step location check to expose that security could not tell which elevator was calling. ([source](https://www.youtube.com/watch?v=S75Fti-7Y9Q))

### `SEC-354` — physical_security_site_survey_demos (`PRIMARY`)
- **DON'T:** DO NOT rely on expensive specialized gear or long written reports to prove risk during a 30-second executive walkthrough.
- **WHEN:** Walking a client facility during an announced site-survey consultation with time-constrained executives.
- **WHY:** Executives dismiss exotic equipment by arguing they do not face "million-dollar" threat actors and will not read a lengthy report in the hallway, whereas cheap bypass tools prove realistic exposure in seconds.
- **PROOF:** DeviantOllam ("What You Do and Don't Need in a Physical Security Consulting Toolkit"), explaining how a traveler hook, mini knife, and chopped-down door shims rapidly open poorly fitted strike-plate doors to deliver a 30-second executive highlight reel where high-end gear gets dismissed. ([source](https://www.youtube.com/watch?v=SzzEn0s8JA4))

### `SEC-357` — common_key_impact_demos (`PRIMARY`)
- **DON'T:** DO NOT pick server racks, filing cabinets, or access control panels on a walkthrough before testing common default keys.
- **WHEN:** Demonstrating physical access risks on server cabinets, access control panels, or filing cabinets during a client consultation.
- **WHY:** Picking locks makes entry look like a specialized skill, whereas opening enclosures with standard hooligan keys bought openly on eBay or Amazon proves to clients that anyone can walk in with zero skill.
- **PROOF:** DeviantOllam ("What You Do and Don't Need in a Physical Security Consulting Toolkit"), showing his hooligan keyset sourced from eBay and Amazon alongside comb picks and wafer jigglers so clients can try opening their own server racks and access panels without lockpicks. ([source](https://www.youtube.com/watch?v=SzzEn0s8JA4))

### `SEC-361` — consulting_kit_optics_management (`PRIMARY`)
- **DON'T:** DO NOT pull out duplicate lockpick sets or flashy tactical jackknife pick tools during a routine client site survey.
- **WHEN:** Conducting an announced physical security walkthrough alongside corporate executives or facility staff.
- **WHY:** Flashing tactical or specialized lockpicking gadgets reinforces the misconception that breaches require rare spycraft and unsettles cautious clients, while delivering far less convincing proof than simple bypass tools.
- **PROOF:** DeviantOllam ("What You Do and Don't Need in a Physical Security Consulting Toolkit"), noting he keeps lockpick sets out of his walkthrough binder and never uses a Kickstarter jackknife pick tool on consultations so he does not appear overly specialized or flashy. ([source](https://www.youtube.com/watch?v=SzzEn0s8JA4))

### `SEC-379` — covert_entry_rex_operational_opsec (`PRIMARY`)
- **DON'T:** DO NOT discharge repeated vapor or aerosol duster clouds through a door gap into an interior space without first confirming the area behind the door is unoccupied.
- **WHEN:** When using smoke, vape, or compressed-gas REX bypasses on opaque doors or during demonstrations in active facilities.
- **WHY:** Visible plumes of vapor or smoke pouring through door gaps immediately alarm occupants inside—who perceive a fire, chemical spill, or active intrusion—destroying covert cover and provoking an immediate security response.
- **PROOF:** Deviant Ollam (freeCodeCamp Talks) recounts an incident where multiple participants kept firing REX vapor clouds through a staff-area door until staff inside saw smoke coming through the door and panicked. ([source](https://www.youtube.com/watch?v=VJ4FDOw9NcI))

### `SEC-393` — pentest_venue_smoke_opsec (`PRIMARY`)
- **DON'T:** NEVER repeatedly test visible smoke, vape, or compressed-gas REX bypasses on live doors bordering staff-occupied areas at your own training venue or active assessment site.
- **WHEN:** Running physical security training classes or live red-team exercises near occupied employee workspaces.
- **WHY:** Repeatedly blasting visible vapor clouds through doors bordering staff areas alarms employees who see unexplained smoke entering the room, causing staff panic and burning operational cover.
- **PROOF:** Wild West Hackin' Fest ("I'll Let Myself In: Tactics of Physical Pen Testers", part 4): Dirty Derby class incident where repeated vapor-cloud REX testing on a staff-area door alarmed staff ("what's the smoke coming through the door"), illustrating the "don't shit where you eat" rule. ([source](https://www.youtube.com/watch?v=rnmcRTnTNC8))

### `SEC-396` — conference_social_etiquette (`PRIMARY`)
- **DON'T:** NEVER try to prove technical credibility at security conferences by confronting, mocking, or baiting veteran attendees
- **WHEN:** When attending hacker conventions like DEF CON for the first time and wanting to impress established practitioners.
- **WHY:** Aggressive posturing alienates peers, escalates into physical altercations and venue ejection, and gets you permanently shunned.
- **PROOF:** Shatter (DEF CON 9, "FAQ The Newbies") recounting an attendee at 4 AM who mocked veterans, escalated confrontations until ejected, and had his photo posted as a warning. ([source](https://www.youtube.com/watch?v=Fq_ua1tmZEo))

### `SEC-397` — conference_listening_opsec (`PRIMARY`)
- **DON'T:** DO NOT boast or dominate conversations in practitioner circles before quietly observing who is in the room
- **WHEN:** When entering social or technical discussions with unfamiliar peers at security conventions or meetups.
- **WHY:** Speaking before listening risks offending influential researchers you have not identified, permanently burning future collaboration.
- **PROOF:** Shatter (DEF CON 9, "FAQ The Newbies") warning newbies to keep their mouths shut and observe first because offending an unrecognized peer burns valuable relationships. ([source](https://www.youtube.com/watch?v=Fq_ua1tmZEo))

### `SEC-398` — speaker_boundary_etiquette (`PRIMARY`)
- **DON'T:** DO NOT crowd, touch, or demand immediate attention from security researchers during private talks or late off-hours
- **WHEN:** When spotting well-known speakers or practitioners in convention lobbies, hallways, or social spaces at odd hours.
- **WHY:** Demanding time or violating physical boundaries during private moments causes immediate rejection, blocking future rapport.
- **PROOF:** Shatter (DEF CON 9, "FAQ The Newbies") describing two attendees harassing a speaker at 4 AM with unwanted touching and demands to talk until told to leave. ([source](https://www.youtube.com/watch?v=Fq_ua1tmZEo))

### `SEC-399` — online_conflict_escalation (`PRIMARY`)
- **DON'T:** NEVER treat insults or arguments in text chat or IRC as emergencies warranting network-level retaliation
- **WHEN:** When someone provokes or insults you inside an online chat channel, IRC network, or technical forum.
- **WHY:** Overreacting to ephemeral text banter starts prolonged online wars and motivates reckless attacks whose real-world fallout outweighs the slight.
- **PROOF:** Shatter (DEF CON 9, "FAQ The Newbies") contrasting cerebral IRC banter with destructive multi-year chat wars and impulsive packet attacks over trivial insults. ([source](https://www.youtube.com/watch?v=Fq_ua1tmZEo))
