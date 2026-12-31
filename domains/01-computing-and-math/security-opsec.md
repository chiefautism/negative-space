# Cybersecurity, AppSec & OpSec (`208` constraints)

> OWASP hard walls, padding oracles, side-channels, auth/SQLi/SSRF & supply chain  
> Pillar: [Computing, Math & Security](README.md) · [Root](../../README.md)

## Tier S — Hard Laws, Proofs, Filings, Recalls, Exploits & Precedents (196)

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

## Tier A — Empirical Failure Modes & Postmortems (11)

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

## Tier B — Behavioral, Cognitive & Social Mechanics (1)

### `SEC-137` — password_policy (`PRIMARY`)
- **DON'T:** DO NOT enforce rigid password complexity and expiration policies that sacrifice human memorability for theoretical guessing resistance.
- **WHEN:** When designing password policies for average human users who must remember credentials.
- **WHY:** By AviD's Rule of Usability ("security at the expense of usability comes at the expense of security"), forcing unmemorizable complexity drives users to physically bypass the control by writing their passwords down and taping them to their screens.
- **PROOF:** "XKCD #936: Short complex password, or long dictionary passphrase?" notes that strict IT password complexity policies frequently result in users writing down passwords and taping them to their monitors. ([source](https://security.stackexchange.com/a/6116))
