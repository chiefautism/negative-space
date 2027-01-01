# Open Source & Platform Governance (`79` walls · `4` code-provable [5.1%] · `75` informal-only · `12` Diamond S3)

> Maintainer burnout, XZ-style social engineering, license wars & bus factor  
> Pillar: [Computing, Math & Security](README.md) · [Epistemic Audit](../../EPISTEMIC_AUDIT.md) · [Root](../../README.md)

## Tier S — Hard Laws, Proofs, Filings, Recalls, Exploits & Precedents (33)

### `OSS-007` — supply_chain_security (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** DO NOT allow dynamically linked libraries to share writable cross-boundary GOT/IFUNC tables or execute arbitrary imperative code in IFUNC resolvers.
- **WHEN:** Designing dynamic-linker relocation mechanisms (ELF GOT / IFUNC) and shared-library isolation boundaries.
- **WHY:** Imperative IFUNC resolvers with cross-library write access let a transitive, never-explicitly-called dependency execute arbitrary code at load time and overwrite function pointers belonging to unrelated security-critical targets like sshd.
- **PROOF:** Analysis of the XZ Utils backdoor using IFUNC resolvers to patch OpenSSH's RSA_public_decrypt GOT entry across library boundaries, prompting proposals for per-library read-only GOTs and declarative IFUNC. ([source](https://news.ycombinator.com/item?id=40017310))

### `OSS-092` — release_artifact_provenance (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** DO NOT treat auditing a project's public Git commit history as proof that its distributed release tarballs are free of injected build-time implants.
- **WHEN:** When downstream Linux distributions or build pipelines ingest upstream release tarballs instead of building reproducibly from signed Git tags.
- **WHY:** A compromised release maintainer can commit opaque binary test fixtures into Git while injecting the activating build script (such as modified M4 macros) solely into generated release tarballs, bypassing all source-repository code review.
- **PROOF:** OffSec XZ Backdoor analysis (April 9, 2024): after making 450+ commits since June 2022, JiaT75 hid binary "test" files in Git for XZ Utils 5.6.0 and 5.6.1 while injecting the activating build-time backdoor solely into GitHub release tarballs, bypassing Git source inspection. ([source](https://www.offsec.com/blog/xz-backdoor/))

### `OSS-093` — downstream_library_coupling (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** NEVER assume a low-level utility library is isolated from network-facing daemons based only on upstream dependency manifests.
- **WHEN:** When evaluating the blast radius of downstream distribution patches or trusting upstream contributors who also alter external CI and fuzzing configs.
- **WHY:** Distribution-specific patches can silently bridge an unprivileged library into an internet-exposed daemon via transitive shared libraries, while an infiltrated maintainer simultaneously weakens external fuzzers to blind automated anomaly detection.
- **PROOF:** Safeguard XZ Utils postmortem (2024): upstream OpenSSH does not link liblzma, but Debian and Fedora downstream patches linked sshd to libsystemd, which linked liblzma; meanwhile Jia Tan disabled checks in google/oss-fuzz before Andres Freund caught a half-second SSH login delay on March 28-29, 2024. ([source](https://safeguard.sh/resources/blog/the-xz-utils-backdoor-a-timeline-and-technical-post-mortem))

### `OSS-004` — specification_governance_bus_factor (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** Do not rely on the `proxy-wasm` GitHub organization (`proxy-wasm/spec`) as an actively maintained upstream specification for cross-proxy Wasm ABI compatibility.
- **WHEN:** When selecting a Proxy-Wasm SDK or verifying ABI spec compliance (`v0.1.0` vs `v0.2.1`) for Envoy Wasm extensions.
- **WHY:** The `proxy-wasm` org has collapsed to a single member with an empty `abi-versions` directory and stalled spec PRs, forcing extension authors to depend on third-party SDKs (such as Tetrate's Go SDK) whose ABI assumptions are not backed by an authoritative upstream spec.
- **PROOF:** GitHub issue envoyproxy/envoy#35420 documents that `proxy-wasm/spec/tree/main/abi-versions` is empty, `proxy-wasm/spec` PR #42 for `v0.2.1` sat unmerged for nearly a year, `proxy-wasm` has only one org member (`lizan`), and working implementations rely on external SDKs like `tetratelabs/proxy-wasm-go-sdk`. ([source](https://github.com/envoyproxy/envoy/issues/35420))

### `OSS-009` — supply_chain_security (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT treat corrupted or fuzzed binary 'bad data' test fixtures in repositories as benign, non-executable files exempt from binary auditing.
- **WHEN:** Reviewing commits or maintaining repositories that store compressed or deliberately malformed binary files for fuzzing/regression tests.
- **WHY:** Structured malicious payloads disguised as corrupted test archives bypass human diff review and provide attackers with a repeatable channel to ship or extend backdoor stages without modifying readable source code.
- **PROOF:** The XZ Utils ('Jia Tan' / xzbot) backdoor, which hid encrypted payload stages inside structured 'bad data' .xz test files and supported adding Stage 2 patches via additional test files. ([source](https://news.ycombinator.com/item?id=39895344))

### `OSS-057` — public_domain_patent_traps (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT incorporate CC0-dedicated libraries into commercial or open-source software under the assumption that public-domain dedication grants patent safety.
- **WHEN:** When vetting third-party libraries released under Creative Commons CC0 for production integration in OSS or proprietary products.
- **WHY:** CC0 Clause 4(a) explicitly states that no patent or trademark rights held by the Affirmer are waived, abandoned, surrendered, or licensed—creating a submarine-patent trap where the original author can demand royalties or sue once the library is deeply integrated into a profitable project.
- **PROOF:** opensource.SE: "How could using code released under CC0 infringe on the author's patents?" (+26 votes), citing CC0 Clause 4(a) and OSI's refusal to approve CC0 as an OSS license ([source](https://opensource.stackexchange.com/questions/133/how-could-using-code-released-under-cc0-infringe-on-the-authors-patents))

### `OSS-079` — commons_clause_dmca_1202_trap (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER append a proprietary Commons Clause to AGPLv3 text and assume either enforceable hybrid protection or safe downstream Section 7 stripping
- **WHEN:** An open-core vendor grafts commercial non-compete add-ons onto a standard GNU copyleft license text or a competitor forks it relying on Section 7 removal rights
- **WHY:** Hybridizing copyleft text with proprietary restrictions creates severe legal ambiguity: forkers who strip the restriction and advertise the output as clean FOSS incur federal DMCA Section 1202 and false-advertising liability, while the upstream vendor faces coordinated FOSS advocacy backlash and litigation drag.
- **PROOF:** In Neo4j, Inc. v. PureThink, LLC (N.D. Cal. Case No. 5:18-cv-07182), PureThink forked Neo4j's Commons-Clause-modified AGPLv3 ("Neo4j Sweden Software License") into ONgDB and stripped the Commons Clause under AGPLv3 Section 7; the court granted summary judgment to Neo4j for DMCA Section 1202 (altering Copyright Management Information) and false advertising with $597,000 in actual damages, while provoking FSF and SFC amicus interventions condemning the hybrid mash-up. ([source](https://www.casemine.com/judgement/us/66a08394dbcfce5a03285f56))

### `OSS-081` — source_available_procurement_freeze (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT assume BSL or SSPL "competing managed service" exclusions leave non-competing enterprise buyers unaffected at legal procurement gates
- **WHEN:** An infrastructure vendor adopts BSL or SSPL to block cloud hyperscalers while expecting ordinary enterprise engineering teams to keep using the free tier
- **WHY:** Risk-averse enterprise legal and OSPO teams cannot cleanly bound vague commercial-hosting clauses against internal developer platforms or customer-facing SaaS embeddings, so procurement blacklists the source-available version outright and triggers multi-year migrations to foundation forks.
- **PROOF:** Enterprise compliance analyses of HashiCorp's BSL 1.1 and MongoDB/Elastic's SSPL transitions document legal teams halting CI/CD pipelines, auditing supply chains, and rewriting security policies to block or freeze BSL/SSPL dependencies due to ambiguity over what constitutes a "competing" or internal multi-tenant hosted service, accelerating enterprise migration toward OpenTofu and Valkey. ([source](https://safeguard.sh/resources/blog/commercial-open-source-license-shift-analysis))

### `OSS-088` — gplv2_tivoization_enforcement_gap (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER rely on GPLv2 copyleft compliance to compel OEM hardware vendors into shipping open, user-modifiable commercial firmware ecosystems
- **WHEN:** An embedded or infrastructure software vendor ships under GPLv2 expecting copyleft reciprocity to prevent OEMs from locking down commercial hardware appliances
- **WHY:** Without GPLv3's explicit "Installation Information" mandate, OEMs can legally satisfy GPLv2 by dumping raw source code while using cryptographic signing or locked bootloaders to block modified binaries—neutralizing community leverage and commercial dual-license pressure.
- **PROOF:** In Software Freedom Conservancy v. Vizio, a California state court ruled that GPLv2 requires providing complete corresponding source code but does not obligate hardware manufacturers to supply installation tools or allow users to reinstall modified firmware onto devices (unlike GPLv3's Installation Information requirement). ([source](https://todaysgeneralcounsel.com/what-the-vizio-ruling-means-for-open-source-and-general-public-license-compliance/))

### `OSS-091` — maintainer_burnout_infiltration (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER grant co-maintainer or release authority based solely on years of helpful patches combined with vocal community pressure for faster reviews.
- **WHEN:** When a lone, burned-out volunteer maintainer of critical infrastructure receives persistent public complaints alongside offers from a helpful long-term contributor.
- **WHY:** Patient threat actors manufacture urgency using coordinated sock-puppet personas that bully exhausted maintainers into delegating commit and release rights to an infiltrated alias whose multi-year patch history established false trust.
- **PROOF:** XZ Utils CVE-2024-3094 postmortem (March 2024): "Jia Tan" (JiaT75) built credibility from 2021 before apparent sockpuppets ("Jigar Kumar", "Dennis Ens") pressured sole unpaid maintainer Lasse Collin over slow responses until Collin granted commit and release authority, enabling a CVSS 10.0 backdoor in 5.6.0 and 5.6.1. ([source](https://safeguard.sh/resources/blog/the-xz-utils-backdoor-a-timeline-and-technical-post-mortem))

### `OSS-107` — governance_deliberation (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT treat high commenter counts or well-connected participant engagement on a design RFC as proof that it is converging toward acceptance.
- **WHEN:** An OSS proposal stays unresolved beyond 30 days while drawing heavy community discussion alongside elevated confusion and negative sentiment.
- **WHY:** Proposals heading into indefinite postponement ("governance debt") mimic accepted RFCs in commenter volume and network centrality while lacking core governance-team engagement (Echo Score), burning 2.5x more review time without converging.
- **PROOF:** Adejumo et al. (arXiv:2612.34876, 2026) analyzed 1,469 Rust RFCs (2014–2026, 57,108 comments): postponed RFCs matched accepted ones in median unique commenters (11 vs 11, p=0.994; rejected=8) and Influence Score (663.5 vs 775) yet had lower Echo Score (0.143 vs 0.190) and took 135.3 median days (IQR 560.3 vs 104.4). ([source](https://arxiv.org/html/2612.34876v1))

### `OSS-008` — supply_chain_security (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** DO NOT assume a privileged daemon is insulated from a compromised library solely because it omits direct links or drops libsystemd.
- **WHEN:** Evaluating blast radius or claiming immunity for critical services (such as OpenSSH) during a shared-library supply-chain compromise.
- **WHY:** Distribution patches, PAM authentication modules, SELinux libraries, and core build toolchains (GNU binutils) transitively pull compromised libraries into privileged processes and compilation pipelines even when upstream source avoids them.
- **PROOF:** XZ Utils dependency audits showing sshd still pulled liblzma via PAM/SELinux (libpam/pam_selinux -> libselinux) on non-systemd setups, while GNU binutils linked liblzma during OS and OpenSSH compilation. ([source](https://news.ycombinator.com/item?id=39877267))

### `OSS-001` — build_systems_and_bootstrapping (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER introduce circular build-time dependencies between fundamental bootstrap/configuration tools and the low-level utilities they configure.
- **WHEN:** Designing OS bootstrap toolchains, build-configuration generators, and core package dependency graphs.
- **WHY:** Circular build loops prevent clean from-source bootstrapping of minimal environments, forcing downstream packagers to rely on pre-generated opaque tarballs and prebuilt binaries where supply-chain implants hide.
- **PROOF:** The xz/autoconf circular dependency exposed in 'NixOS and reproducible builds could have detected the xz backdoor', where autoconf depended on xz while xz required autoconf to build configure. ([source](https://news.ycombinator.com/item?id=43448075))

### `OSS-006` — supply_chain_security (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER tolerate prebuilt binary blobs, runtime IFUNC call rewriting, disabled sanitizers, or incomprehensible build scripts in critical system libraries.
- **WHEN:** Maintaining or auditing foundational C/system libraries (compression, crypto, auth) packaged by Linux distributions.
- **WHY:** Binary blobs evade source diff inspection, IFUNC rewriting hijacks control flow into arbitrary code during dynamic linking, disabled sanitizers silence memory/UB checks, and opaque build scripts conceal payload assembly.
- **PROOF:** The XZ Utils (liblzma) sshd RCE backdoor, which combined opaque binary test blobs, runtime IFUNC symbol hijacking, disabled sanitizers, and obfuscated build scripts. ([source](https://news.ycombinator.com/item?id=39877267))

### `OSS-010` — supply_chain_security (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER assume a host running a compromised shared library is unexploited merely because the targeted network daemon was not exposed to the internet.
- **WHEN:** Triaging host compromise exposure after a backdoored shared system library executes at dynamic-link or process-startup time.
- **WHY:** Dynamic-linker-invoked payloads run regardless of external network reachability and can inspect local environment variables or trigger non-SSH side effects whenever local binaries execute.
- **PROOF:** Decoded strings from the XZ backdoor (q3k gist) containing 'DISPLAY' and 'WAYLAND_DISPLAY', showing payload paths unrelated to inbound external SSH connections. ([source](https://news.ycombinator.com/item?id=39895344))

### `OSS-011` — supply_chain_security (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER distribute release source tarballs or package archives containing code or build files absent from the canonical Git repository.
- **WHEN:** Cutting upstream release archives (e.g., autotools 'make dist' tarballs) or ingesting upstream packages in OS/language distributions.
- **WHY:** Auditors inspect public Git commits while downstream packagers compile the separate release tarball, allowing attackers to inject backdoor build hooks solely into the unreviewed distribution archive.
- **PROOF:** Both the XZ Utils backdoor (malicious build-macro injection inside release tarballs omitted from Git) and the event-stream npm supply-chain attack. ([source](https://news.ycombinator.com/item?id=39891607))

### `OSS-012` — supply_chain_security (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER commit autogenerated build artifacts into a repository without an automated CI check verifying byte-for-byte regeneration from clean source.
- **WHEN:** Repositories that check in generated files (such as configure scripts or compiled assets) to simplify downstream builds.
- **WHY:** Human reviewers routinely scroll past massive autogenerated diffs without inspecting them, creating an unmonitored surface for silent tampering or stale build logic unless CI proves exact reproducibility from source.
- **PROOF:** Post-mortem of the XZ Utils backdoor ('What we know about the xz Utils backdoor') highlighting review fatigue where engineers page past large generated diffs. ([source](https://news.ycombinator.com/item?id=39891607))

### `OSS-049` — content_vs_code_licensing (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT apply Creative Commons Attribution-ShareAlike (CC BY-SA) to software source code or expect it to enforce copyleft source-code sharing.
- **WHEN:** When licensing a software project or integrating substantial code snippets sourced from Q&A platforms that mandate CC BY-SA.
- **WHY:** CC BY-SA lacks terms requiring distribution of source code (its ShareAlike obligation only covers the final publicly available work, not alternate source forms), omits patent rights grants, and is incompatible with GPL and major software licenses—blocking integration into standard free software codebases.
- **PROOF:** opensource.SE: "Why is CC BY-SA discouraged for code?" (+74 votes), citing the Creative Commons official FAQ on source-code, patent, and GPL incompatibilities ([source](https://opensource.stackexchange.com/questions/1717/why-is-cc-by-sa-discouraged-for-code))

### `OSS-053` — license_header_contradictions (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER prepend "All rights reserved." above a permissive license grant such as the MIT License in source headers or LICENSE files.
- **WHEN:** When writing copyright headers or assembling LICENSE files for software released under MIT or any other affirmative license.
- **WHY:** Although "All rights reserved." is legally obsolete for establishing copyright (a holdover from the 1910 Buenos Aires Convention), those words retain active legal meaning inside a license agreement—expressing a complete refusal to grant rights that directly contradicts the immediately following permission grant.
- **PROOF:** opensource.SE: "MIT license and 'All rights reserved.'?" (+41 votes), analyzing Buenos Aires Convention obsolescence vs active licensing contradiction ([source](https://opensource.stackexchange.com/questions/2121/mit-license-and-all-rights-reserved))

### `OSS-054` — hardware_attestation_tivoization (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT rely on GPLv2 copyleft alone to prevent hardware vendors from locking down devices against running modified software binaries.
- **WHEN:** When licensing firmware, kernels, or embedded software intended to guarantee end-users can modify and run code on the shipping hardware.
- **WHY:** Under "Tivoization", hardware makers satisfy GPLv2's source-distribution terms while enforcing cryptographic digital-signature checks in bootloaders and hardware that refuse to boot user-recompiled binaries—upholding the letter of GPLv2 while defeating user modifiability.
- **PROOF:** opensource.SE: "What exactly is Tivoization and why didn't Linus Torvalds like it in GPLv3?" (+56 votes), citing TiVo device lockouts and Linus Torvalds' 2007 LKML response ([source](https://opensource.stackexchange.com/questions/7020/what-exactly-is-tivoization-and-why-didnt-linus-torvalds-like-it-in-gplv3))

### `OSS-060` — binary_attribution_compliance (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT ship compiled closed-source binaries (such as mobile .apk packages) without bundling the full copyright and permission notices of any MIT-licensed components.
- **WHEN:** When distributing compiled binaries where source-file comments containing MIT license headers are stripped away during the build process.
- **WHY:** MIT's single affirmative condition requires the copyright and permission notice in "all copies or substantial portions of the Software" (referring to the MIT-licensed component itself, not your overall app); when compilation strips source headers, failing to surface the notice via an included file or About/Legal dialog constitutes copyright infringement.
- **PROOF:** opensource.SE: "What is the point of including the MIT copyright text if you use someone's code licensed under MIT?" (+25 votes), detailing compiled-binary notice stripping and mobile About/Legal compliance ([source](https://opensource.stackexchange.com/questions/4058/what-is-the-point-of-including-the-mit-copyright-text-if-you-use-someones-code))

### `OSS-061` — license_text_url_substitution (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT replace the full bundled LICENSE file with a URL hyperlink or short license name (e.g. "GPL3") when distributing GPL, MIT, or BSD software.
- **WHEN:** When packaging source archives or binary distributions of projects governed by GPLv3, MIT, or BSD licenses.
- **WHY:** URLs break or change over a 5–20 year horizon and bare license names create ambiguity; GPLv3 Sections 4–5 and MIT/BSD explicitly require reproducing the full license text with every distributed copy, so URL-only attribution leaves you non-compliant and causes risk-averse adopters to reject the package.
- **PROOF:** opensource.SE: "Do I really need to include a licence file for common licences like GPL or MIT?" (+32 votes), citing GPLv3 Sections 4-5 and GNU FAQ #WhyMustIInclude ([source](https://opensource.stackexchange.com/questions/176/do-i-really-need-to-include-a-licence-file-for-common-licences-like-gpl-or-mit))

### `OSS-077` — managed_cloud_cogs_compression (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER project SaaS-like 80%+ gross margins when pivoting from self-hosted open core to a hyperscaler-hosted managed cloud service
- **WHEN:** An open-core infrastructure vendor launches a fully managed Cloud/DBaaS product running on AWS, GCP, or Azure to defend against hyperscaler forks
- **WHY:** Your managed cloud service sits directly atop your primary competitor's IaaS stack, forcing you to pay compute, storage, and egress COGS on every unit of customer usage while competing against hyperscaler native services that enjoy zero-markup underlying infrastructure.
- **PROOF:** Confluent FY2023 Form 10-K reported $776.9M total revenue and $349M Confluent Cloud revenue (~65% YoY growth), with total gross margin compressed to ~70.4% ($547.3M gross profit) vs. ~76% subscription gross margin due to third-party cloud compute, storage, and networking COGS; MongoDB 10-K similarly shows 71%-74% total gross margins as Atlas surpassed 70% of revenue. ([source](https://umbrex.com/resources/company-profiles/confluent/))

### `OSS-078` — marketplace_edp_double_tax (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT rely on hyperscaler marketplace cloud-commit drawdowns as frictionless enterprise distribution without modeling double margin erosion
- **WHEN:** An open-core cloud vendor closes large enterprise contracts through AWS Marketplace private offers to capture buyers' committed cloud spend
- **WHY:** Marketplace transacting stacks a 3%-20% channel take rate and buyer-demanded EDP discount matching directly onto underlying cloud hosting COGS, while creating channel concentration and volatile consumption recognition when enterprises buy multi-year blocks solely to burn expiring hyperscaler commits.
- **PROOF:** 10-K disclosures for Confluent, MongoDB, and Elastic document that routing deals through AWS Marketplace Enterprise Discount Program (EDP) drawdowns triggers hyperscaler revenue-share take rates (often 3%-20% depending on listing/channel mechanics), EDP discount matching that compresses ASPs, and artificial RPO spikes timed to expiring cloud commits rather than organic consumption. ([source](https://vendorbenchmark.com/glossary/aws-edp-enterprise-discount-program))

### `OSS-080` — cla_relicensing_fork_retaliation (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT exercise corporate Contributor License Agreement (CLA) relicensing rights to pivot permissive OSS to BSL or SSPL without pricing in a foundation-backed drop-in fork
- **WHEN:** An open-source vendor relies on perpetual, irrevocable contributor CLAs as an embedded real option to lock down licensing once hyperscalers monetize the project
- **WHY:** Springing the CLA trap alienates external contributors and proves to hyperscalers and enterprise OSPOs that upstream code is hostage to unilateral commercial pivots, instantly uniting rivals around API-compatible foundation forks governed by DCOs that cap the vendor's future TAM.
- **PROOF:** After HashiCorp used its CLA-backed control to move Terraform from MPL 2.0 to BSL 1.1 (Aug 2023), Elastic moved Elasticsearch from Apache 2.0 to SSPL/Elastic License (Jan 2021), and Redis moved from BSD to RSALv2/SSPLv1 (Mar 2024), the ecosystem launched Linux Foundation drop-in forks—OpenTofu, OpenSearch, and Valkey—using Developer Certificates of Origin (DCOs) instead of CLAs, while enterprise OSPOs began restricting engineers from signing corporate CLAs. ([source](https://safeguard.sh/resources/blog/oss-contributor-license-agreements-review))

### `OSS-094` — registry_unpublish_governance (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT rely on third-party package republishing to recover from an upstream registry deletion when downstream transitive graphs pin exact patch versions.
- **WHEN:** When a package ecosystem permits deleting published versions while builds resolve transitive dependencies live from a public registry.
- **WHY:** If even one intermediate package pins an exact version string, a community savior republishing identical code under a bumped semver version is ignored by resolvers, leaving builds returning 404 until the registry performs an emergency backup restore.
- **PROOF:** npm left-pad postmortem (March 22, 2016): Azer Koculu unpublished 273 packages including 11-line left-pad (2,486,696 prior-month downloads); Cameron Westland republished v1.0.0 within 10 minutes, but Babel and Atom kept failing at hundreds of failures per minute for 2.5 hours because line-numbers pinned exact 0.0.3 until npm restored from backup. ([source](https://dev.to/axrisi/left-pad-incident-explained-how-11-lines-of-javascript-broke-npm-54ol))

### `OSS-095` — insider_protestware_sabotage (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT treat valid package signatures, verified publisher identities, or clean CVE feeds as protection against destructive payloads in routine version bumps.
- **WHEN:** When an uncompensated solo maintainer holds legitimate publish keys for widely used transitive libraries embedded in enterprise toolchains.
- **WHY:** An exhausted maintainer with legitimate publish rights can push intentional "protestware" that passes every identity and signature check while lagging CVE advisory databases by days or weeks because no external account compromise occurred.
- **PROOF:** Sonatype & Safeguard colors.js/faker.js postmortems (January 2022): maintainer Marak Squires pushed infinite-loop "LIBERTY" Zalgo code to colors (19,000+ dependents, 3.3B lifetime downloads) and wiped faker v6.6.6 (2,500+ dependents, 272M lifetime downloads), breaking AWS CDK and Jest weeks before any CVE existed. ([source](https://www.sonatype.com/blog/npm-libraries-colors-and-faker-sabotaged-in-protest-by-their-maintainer-what-to-do-now))

### `OSS-098` — cdn_domain_ownership_transfer (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT embed third-party community CDN script URLs from a domain whose legal ownership is separate from the open-source project's maintainer or foundation.
- **WHEN:** When web applications load dynamic client-side JavaScript shims from a shared public CDN hostname without self-hosting or Subresource Integrity.
- **WHY:** An open-source author may never control the CDN domain bearing the library's name; a silent domain sale transfers arbitrary JavaScript execution across every embedding site, turning legacy compatibility tags into global malware distribution channels.
- **PROOF:** Origina Polyfill.io Security Alert (2024): Funnull acquired cdn.polyfill.io on Feb 24, 2024 (creator Andrew Betts confirmed on Feb 25 he never owned the domain), injecting header-targeted JS on 100,000+ websites that redirected mobile visitors to sportsbook and scam sites via fake Google Analytics domains. ([source](https://www.origina.com/origina-blog/security-alert-polyfill-io-supply-chain-attack))

### `OSS-100` — downstream_compatibility_contracts (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT convert a downstream bug-for-bug stable OS rebuild into an upstream rolling pre-release under the same brand while expecting enterprise fleets to remain.
- **WHEN:** When an acquiring commercial vendor restructures a free community OS distribution to serve as its paid enterprise product's upstream testbed.
- **WHY:** Inverting a distribution from a downstream stable clone to an upstream rolling feed shatters the implicit enterprise contract around predictable ABI parity and multi-year support horizons, triggering mass migration to new foundation-backed rebuilds.
- **PROOF:** OpenLogic Post-CentOS analysis (2023-2024): following Red Hat's shift to upstream CentOS Stream and CentOS EOL acceleration (with CentOS 7 hitting EOL in June 2024 alongside CentOS 6 and 8), enterprise infrastructure migrated to downstream RHEL rebuilds Rocky Linux (founded by CentOS co-founder Greg Kurtzer under RESF) and AlmaLinux. ([source](https://www.openlogic.com/webinars/exploring-post-centos-landscape-almalinux-and-rocky-linux))

### `OSS-102` — licensing_relicensing (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER adopt or build commercial tooling on a vendor-backed OSI codebase governed by an asymmetric copyright-assigning CLA without a fork-migration exit plan.
- **WHEN:** A single commercial vendor holds unilateral relicensing rights via CLAs while distributing a permissive or weak-copyleft core threatened by cloud managed-service rivals.
- **WHY:** Asymmetric CLAs convert an OSI license into a revocable promotional tier: once cloud rivals capture managed-service margin, the sponsor pivots to SSPL or BSL-1.1, driving hyperscalers and partners into an immediate foundation fork that fractures ecosystem gravity.
- **PROOF:** Safeguard (2026) documents Elastic (Jan 2021 Apache-2.0 to SSPL -> AWS OpenSearch 7.10.2 fork), HashiCorp Terraform (Aug 2023 MPL-2.0 to BSL-1.1 -> Linux Foundation OpenTofu Sep 2023), and Redis (Mar 2024 BSD-3 to SSPL/RSAL -> Valkey 7.2.5 Apr 2024). ([source](https://safeguard.sh/resources/blog/commercial-open-source-license-shift-analysis))

### `OSS-104` — trademark_ip_stewardship (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER accept a corporate sponsor's code-license or governance-board compromise while leaving the project trademark revocable at the sponsor's discretion.
- **WHEN:** An acquisition transfers open-source project trademarks to a corporate buyer that offers conditional binary naming rights instead of irrevocable foundation assignment.
- **WHY:** Even with open source code and an agreed governance board, discretionary trademark ownership lets the sponsor veto infrastructure, process, or third-party license choices under threat of revoking the brand, forcing a disruptive rename fork.
- **PROOF:** Jenkins postmortem by Andrew Bayer (Jan 11, 2011) notes Oracle held EU/US Hudson trademark filings without a perpetual naming grant despite governance agreements, triggering Kohsuke Kawaguchi's community rename to Jenkins. ([source](https://www.jenkins.io/blog/2011/01/11/hudsons-future/))

### `OSS-108` — bus_factor_metrics (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT estimate active project resilience or key maintainers from cumulative Git file-authorship metrics without weighting recent commit recency.
- **WHEN:** Evaluating mature repositories whose original creators authored core files years ago and still dominate cumulative degree-of-authorship scores.
- **WHY:** Cumulative ownership metrics mistake historical code capital for current operational capacity—producing 44% partial or full misidentification of active maintainers—and mask structural fragility where two-thirds of top repos depend on two or fewer people.
- **PROOF:** Avelino et al. (ICPC 2016, arXiv:1604.06766) found 65% of 133 top GitHub projects had Truck Factor <= 2 (34% TF=1, 31% TF=2); surveying 106 contributors across 62 systems yielded 15% outright disagreement and 29% partial disagreement due to inactive founders outranking current maintainers. ([source](https://arxiv.org/html/1604.06766v1))

### `OSS-089` — mv3_remotely_hosted_logic_ban (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** NEVER build browser extensions that execute remote JSON command trees, rule interpreters, or eval() payloads under Chrome Manifest V3
- **WHEN:** Designing dynamic scraper selectors, remote rule engines, or A/B feature-flag logic for Chrome extensions
- **WHY:** Any extension architecture that ships behavior changes via remote rule interpreters bypasses store review and triggers Blue Argon takedowns, breaking rapid-iteration SaaS workflows that rely on server-pushed logic.
- **PROOF:** Chrome Web Store violation ID Blue Argon ("Additional requirements for Manifest V3") explicitly triggers rejection or removal not only for external <script> tags and eval(), but also for "building an interpreter to run complex commands fetched from a remote source, even if those commands are fetched as data." ([source](https://developer.chrome.com/docs/webstore/troubleshooting))

## Tier A — Empirical Failure Modes & Postmortems (41)

### `OSS-052` — relicensing_contributor_rights (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT assume you can relicense a copyleft codebase to a permissive license by simply deleting or rewriting contributions from non-consenting developers.
- **WHEN:** When attempting to relicense a multi-contributor repository where past contributors added code or even pure code deletions ("negative code").
- **WHY:** Software copyright does not behave like independent "painted bricks" that can be plucked out; copyright operates like overlapping "tarpaulins" recording every contributor who modified the work, so even pure deletions shape the resulting work under the copyleft tarp and leave those contributors' consent required for relicensing.
- **PROOF:** opensource.SE: "Can there be a copyright on negative code?" (+46 votes), citing a practising copyright barrister's bricks-vs-tarpaulins legal model ([source](https://opensource.stackexchange.com/questions/10141/can-there-be-a-copyright-on-negative-code))

### `OSS-013` — adoption_vs_maintainer_friction (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** Do NOT either dismiss workplace-blocking terminology changes solely on a maintainer's personal view or force non-functional breaking renames without accounting for veteran contributor friction.
- **WHEN:** Governing contested legacy terminology in a widely adopted OSS infrastructure project where enterprise compliance collides with contributor stability.
- **WHY:** Refusing accommodation blocks engineers from using the tool in workplaces with terminology restrictions, while imposing unmitigated breaking renames alienates core long-term contributors and breaks compatibility.
- **PROOF:** In redis/redis#5335, `antirez` documents both engineers being blocked from adopting Redis in certain workplaces due to `master-slave` terms and private complaints from multi-year contributors annoyed by costly, compatibility-breaking work that does not change system behavior. ([source](https://github.com/redis/redis/issues/5335))

### `OSS-016` — developer_adoption_and_docs (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER use a 'Don't README' or 'download and run it first' onboarding flow on end-to-end encrypted or security-critical developer tools.
- **WHEN:** Landing pages and documentation entry points for secrets-management, encryption, or infrastructure software where visitors arrive without prior context.
- **WHY:** Security-conscious engineers refuse to execute opaque binaries or scripts when they cannot first verify the cryptographic model and threat boundaries in docs, interpreting missing explanations as malware red flags.
- **PROOF:** EnvKey 2.0's HN launch feedback, where visitors encountering a 'Don't README' header without upfront architectural context suspected malware and doubted the E2EE claims. ([source](https://news.ycombinator.com/item?id=30855879))

### `OSS-017` — developer_adoption_and_docs (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT list customer-operated infrastructure tasks (DDoS protection, backups, OS patching) as vendor-delivered features on an 'Enterprise Self-Hosted' pricing tier.
- **WHEN:** Drafting enterprise self-hosted pricing tables and competitive positioning against established infrastructure incumbents.
- **WHY:** Infrastructure buyers running software on their own hardware know they bear full responsibility for backups, patching, and DDoS mitigation; claiming credit for them signals buzzword padding and undermines technical credibility.
- **PROOF:** EnvKey 2.0's HN launch critique exposing buzzword-heavy 'Enterprise Self Hosted' pricing that claimed protection features the customer runs on their own hardware while failing to clarify differences from HashiCorp Vault. ([source](https://news.ycombinator.com/item?id=30855879))

### `OSS-019` — large_scale_refactoring_forks (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** Do NOT execute a sweeping repository-wide rename of ubiquitous internal identifiers (~1,500 occurrences of `slave` in Redis) without a merge/compatibility plan for open PRs and private forks.
- **WHEN:** Planning a bulk terminology refactor across an active open-source codebase with pending pull requests and downstream private forks.
- **WHY:** Modifying ~1,500 occurrences across the tree without changing runtime semantics invalidates open PR patches and causes widespread merge conflicts for downstream fork maintainers syncing with upstream.
- **PROOF:** Salvatore Sanfilippo (`antirez`) in redis/redis#5335 reports 1,500 source-code occurrences of `slave`, warning that renaming them causes open PRs to no longer apply and creates severe problems for people maintaining private trees and merging upstream changes. ([source](https://github.com/redis/redis/issues/5335))

### `OSS-022` — licensing_and_interoperability (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER invent custom 'open-source' licenses that restrict building API-compatible software to block cloud competitors when AGPL already exists.
- **WHEN:** Open-source infrastructure vendors facing large cloud providers offering hosted versions of their software without contributing code upstream.
- **WHY:** Banning API-compatible reimplementations violates the core freedom enabling ecosystem innovation and still fails to solve brutal commercial competition from hyperscalers like Amazon, while alienating contributors.
- **PROOF:** Redis Labs' repeated custom license changes restricting cloud/API usage, which drew open-source community pushback in 'Redis Labs Changes Its Open-Source License Again' without stopping cloud competition. ([source](https://news.ycombinator.com/item?id=19221754))

### `OSS-023` — licensing_and_interoperability (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT enact broad anti-circumvention or anti-reverse-engineering legal shields that block third-party adversarial interoperability and repair on dominant platforms.
- **WHEN:** Drafting digital copyright, anti-circumvention, or platform-security statutes governing software ecosystems.
- **WHY:** Statutory bans on reverse-engineering strip engineers of the attacker's advantage to build interoperable clients and repairs, entrenching platform monopolies that then require slow antitrust litigation or piecemeal exemptions to undo.
- **PROOF:** Critiques of Cory Doctorow's 'The Internet Con' and enshittification talk noting government-enacted anti-circumvention laws criminalized reverse-engineering until Right to Repair and the EU DMA were needed to counter Big Tech lock-in. ([source](https://news.ycombinator.com/item?id=36974082))

### `OSS-024` — maintainer_sustainability (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT merge poorly-tested pull requests, accept ad-hoc ungeneralized feature requests, or treat unpaid issues as urgent SLAs on a solo OSS project.
- **WHEN:** Maintaining an unfunded open-source project alongside a full-time job without reliable co-maintainers.
- **WHY:** Unvetted PRs introduce regressions for existing users while poorly generalized features multiply ongoing maintenance debt; treating unpaid demands as urgent alongside day-job screen fatigue leads directly to abandonment.
- **PROOF:** Dheera's post-mortem of github.com/dheera/rosboard, where poorly-tested PRs broke users, ungeneralized feature requests piled up, no co-maintainers stepped in, and day-job politics exhaustion ended maintenance. ([source](https://news.ycombinator.com/item?id=48620462))

### `OSS-031` — platform_economics (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER build a dependent business or irreversible workflow atop an investor-backed platform's subsidized 'free goodies and open bridges' growth phase.
- **WHEN:** Integrating deeply with or building distribution reliance on a venture-funded or publicly traded platform during customer acquisition.
- **WHY:** Quarterly growth pressure forces investor-backed platforms to transition from burning cash for user goodwill into rent-seeking exploitation—raising prices, flooding ads, and closing API/interop bridges to trap value inside.
- **PROOF:** Platform lifecycle analyses in 'Platform Capitalism and the Curse of Enshittification' documenting two-stage VC growth-then-rent-extraction shifts across tech platforms. ([source](https://news.ycombinator.com/item?id=36611245))

### `OSS-034` — platform_governance (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER weight algorithmic feed promotion or trust signals on flat-fee paid verification while ignoring lack of organic audience traction.
- **WHEN:** Designing feed ranking, anti-spam, and verification tiers for user-generated content platforms.
- **WHY:** Typical heavy users post infrequently (<3 times/week) and do not pay for badges; high-volume accounts willing to pay $8/month despite failing to earn organic followers disproportionately produce low-quality content that pollutes feeds when boosted.
- **PROOF:** Analysis of Twitter's $8/month blue-tick boost in 'Platform Capitalism and the Curse of Enshittification', explaining why non-organic heavy posters degraded feed quality. ([source](https://news.ycombinator.com/item?id=36611245))

### `OSS-036` — project_governance (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER grant co-maintainer or release-signing privileges under sustained social pressure or prolonged 'helpful contributor' campaigns against an isolated maintainer.
- **WHEN:** Making commit-access or release-handoff decisions on critical OSS infrastructure maintained by a single overloaded volunteer.
- **WHY:** Patient attackers or coordinated sockpuppet personas exploit maintainer guilt and burnout over months to capture trusted release keys, bypassing atomic-patch code review defenses entirely.
- **PROOF:** The year-long 'Jia Tan' psychological operation against the xz-utils maintainer, which secured full project takeover and release control prior to backdoor insertion. ([source](https://news.ycombinator.com/item?id=40017310))

### `OSS-048` — custom_crayon_licenses (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER draft or adopt a custom, non-legalese "crayon" software license (such as DIY prose or WTFPL-style phrasing) instead of a standard vetted license.
- **WHEN:** When choosing a license for a new software project or trying to make open-source terms simpler and friendlier for programmers.
- **WHY:** Unlike a programming language compiler that rejects ambiguous syntax, courts enforce vague legal prose by guessing intent, existing case law for standard licenses does not transfer, license proliferation forces downstream adopters to audit bespoke terms, and under contra proferentem ambiguities may be construed against the drafting author.
- **PROOF:** opensource.SE: "How can a 'crayon' license be a problem?" (+147 votes), referencing OSI co-founder Bruce Perens' crayon-license critique, WTFPL, and Artistic License 1.0 ([source](https://opensource.stackexchange.com/questions/1445/how-can-a-crayon-license-be-a-problem))

### `OSS-050` — open_core_binary_distribution (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER assume a vendor's official compiled binary is open-source licensed merely because its core repository on GitHub carries an open-source license.
- **WHEN:** When distributing, repackaging, or auditing branded products built from public OSS repos such as Visual Studio Code, Chrome, or Oracle JDK.
- **WHY:** Vendors clone the open-source codebase and overlay proprietary configuration (such as VS Code's product.json swapping telemetry, Gallery endpoints, and branding), then ship the official binary under a restrictive custom EULA reserving all other rights and enforcing technical limitations.
- **PROOF:** opensource.SE: "Is Microsoft VS Code really open source?" (+71 votes), citing Visual Studio Code FAQ and GitHub issue #60 on product.json proprietary builds ([source](https://opensource.stackexchange.com/questions/4288/is-microsoft-vs-code-really-open-source))

### `OSS-051` — source_available_commercial_restrictions (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT expect enterprise adoption or clear commercial boundaries when releasing a library under a non-commercial source-available license like the Commons Clause.
- **WHEN:** When attempting to allow closed-source or internal use while blocking commercial resale of a dynamically linked library or tool.
- **WHY:** Large corporations refuse non-OSI/non-FSF licenses to avoid contaminating commercial products with unexpected restrictions, while ambiguous thresholds (such as Commons Clause's "does not add value" and "consists in substance" language) remain legally untested in court.
- **PROOF:** opensource.SE: "Open-source license to prevent commercial use?" (+24 votes), analyzing Commons Clause FAQ ambiguities and corporate legal adoption barriers ([source](https://opensource.stackexchange.com/questions/4875/open-source-license-to-prevent-commercial-use))

### `OSS-055` — platform_tos_license_overrides (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT assume a profile-page or snippet-level license notice overrides a hosting platform's Terms of Service contribution license.
- **WHEN:** When posting code to Q&A or social coding platforms (like Stack Exchange) whose Terms of Service mandate a default license such as CC BY-SA.
- **WHY:** If the platform ToS transfers copyright or grants an exclusive license, any alternate grant is void; if the ToS grants a perpetual, irrevocable non-exclusive license (as on Stack Exchange), your alternative license merely creates dual-licensing—meaning any downstream user can legally ignore your override and still take the snippet under the platform's CC BY-SA terms.
- **PROOF:** opensource.SE: "Can I 'Override' a licensing policy?" (+33 votes), examining Stack Exchange Terms of Service irrevocable CC-BY-SA non-exclusive grant ([source](https://opensource.stackexchange.com/questions/504/can-i-override-a-licensing-policy))

### `OSS-058` — ai_training_license_clauses (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT rely on appending an explicit "no AI training" restriction to an MIT-style software license to legally block model training on public code.
- **WHEN:** When publishing code publicly and attempting to use copyright license clauses to prohibit AI companies from training models on the repository.
- **WHY:** Copyright licenses only govern acts that infringe copyright; if trained AI weights constitute derivative works, existing licenses already restrict unauthorized copying/redistribution, whereas if training is ruled fair use, an anti-AI license prohibition has no legal force to stop it.
- **PROOF:** opensource.SE: "Is there a license like MIT that explicitly forbids the use of AI?" (+39 votes), analyzing the derivative-work vs fair-use enforcement dilemma ([source](https://opensource.stackexchange.com/questions/13920/is-there-a-license-like-mit-that-explicitly-forbids-the-use-of-ai))

### `OSS-059` — anti_copyleft_license_clauses (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT add an "anti-copyleft" clause to a permissive license in an attempt to allow proprietary derivatives while banning GPL forks.
- **WHEN:** When trying to publish developer-friendly open-source software that allows closed-source commercialization while preventing copyleft forks.
- **WHY:** Wording designed to block copyleft relicensing also breaks compatibility with every other open-source license and disqualifies the text as an open-source license—isolating your codebase so it can only be combined with closed-source products or projects using that exact bespoke license.
- **PROOF:** opensource.SE: "Is there a generally accepted 'anti-copyleft' clause or license?" (+39 votes), explaining why anti-copyleft exclusions destroy MIT/Apache-2 compatibility ([source](https://opensource.stackexchange.com/questions/6234/is-there-a-generally-accepted-anti-copyleft-clause-or-license))

### `OSS-062` — mpl2_source_distribution_fees (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER charge an extra fee for source code when distributing or selling binaries licensed under MPL-2.0.
- **WHEN:** When distributing or selling compiled software binaries covered by the Mozilla Public License 2.0.
- **WHY:** MPL-2.0 permits selling binaries for money, but its terms prohibit charging extra for the corresponding source code, invalidating paid source-access tiers or separate source fees.
- **PROOF:** Open Source StackExchange discussion "Pros and Cons of using MPL-2.0 license?" on commercial binary distribution versus source-code pricing under MPL-2.0. ([source](https://opensource.stackexchange.com/questions/8831/pros-and-cons-of-using-mpl-2-0-license))

### `OSS-064` — mpl2_secondary_license_flag (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER mark your MPL-2.0 project as "Incompatible with Secondary Licenses" if GPL, LGPL, or AGPL projects must integrate it.
- **WHEN:** When selecting MPL-2.0 metadata and compatibility clauses for a library intended for downstream GPL-family consumers.
- **WHY:** GPL, LGPL, and AGPL require the entire application to be distributed under GPL terms; disabling MPL-2.0's built-in secondary-license exception destroys the GPL compatibility bridge and blocks combined distribution.
- **PROOF:** Open Source StackExchange analysis in "Pros and Cons of using MPL-2.0 license?" detailing the MPL-2.0 Secondary Licenses exception and its author opt-out flag. ([source](https://opensource.stackexchange.com/questions/8831/pros-and-cons-of-using-mpl-2-0-license))

### `OSS-065` — license_compatibility_dependencies (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER combine an upstream MPL-2.0 dependency marked "Incompatible with Secondary Licenses" with GPL, LGPL, or AGPL dependencies.
- **WHEN:** When assembling an application that depends on both MPL-2.0 code with secondary licenses disabled and GPL-family libraries.
- **WHY:** Because the upstream author explicitly disabled the MPL-2.0 exception for distribution under GPL terms, no single license can satisfy both the MPL-2.0 restriction and GPL's whole-application copyleft mandate.
- **PROOF:** Open Source StackExchange answer to "Pros and Cons of using MPL-2.0 license?" warning against combining GPL-family licenses with MPL-2.0 code marked "Incompatible with Secondary Licenses". ([source](https://opensource.stackexchange.com/questions/8831/pros-and-cons-of-using-mpl-2-0-license))

### `OSS-066` — mpl13_gpl_incompatibility (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT mix legacy MPL-1.3 licensed dependencies into an application that also depends on GPL, LGPL, or AGPL code.
- **WHEN:** When auditing or retaining legacy MPL-1.3 dependencies in a codebase that incorporates GPL, LGPL, or AGPL components.
- **WHY:** Unlike default MPL-2.0, MPL-1.3 lacks the special exception permitting distribution under GPL terms, creating an unresolvable legal conflict with GPL's requirement that the entire application be distributed under GPL.
- **PROOF:** Open Source StackExchange answer to "Pros and Cons of using MPL-2.0 license?" highlighting MPL-1.3 incompatibility with GPL-family licenses. ([source](https://opensource.stackexchange.com/questions/8831/pros-and-cons-of-using-mpl-2-0-license))

### `OSS-067` — gpl_dependency_viral_override (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER license your own application code under MPL-2.0 while assuming its weak copyleft protects you from GPL terms on GPL dependencies.
- **WHEN:** When choosing a license for a new application whose dependency graph already includes GPL-licensed libraries.
- **WHY:** GPL licenses require the entire application to be distributed under GPL terms, overriding MPL-2.0's weaker copyleft expectations and practically forcing the project's own code onto GPL terms.
- **PROOF:** Open Source StackExchange guidance in "Pros and Cons of using MPL-2.0 license?" advising developers who depend on GPL code to adopt the GPL for their own code. ([source](https://opensource.stackexchange.com/questions/8831/pros-and-cons-of-using-mpl-2-0-license))

### `OSS-068` — mpl2_relicensing_restriction (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER redistribute MPL-2.0 licensed code under different license terms unless the MPL-2.0 Secondary Licenses exception for GPL-family licenses applies.
- **WHEN:** When incorporating or redistributing MPL-2.0 source or modules inside a project released under a different license.
- **WHY:** Because MPL-2.0 is a copyleft license, redistributors are prohibited in principle from distributing MPL-2.0 code under different terms except through the explicit Secondary Licenses exception for GPL, LGPL, and AGPL.
- **PROOF:** Open Source StackExchange explanation in "Pros and Cons of using MPL-2.0 license?" on MPL-2.0 copyleft redistribution rules and the GPL-family exception. ([source](https://opensource.stackexchange.com/questions/8831/pros-and-cons-of-using-mpl-2-0-license))

### `OSS-069` — upstream_vs_edition_licensing (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER assume a vendor-branded "Community Edition" installer ships pure open-source software just because its upstream base project uses Apache 2.0.
- **WHEN:** When evaluating downstream vendor "Community Edition" packages assembled atop permissive open-source upstream cores like Moby.
- **WHY:** Vendors assemble Community Editions from open-source cores alongside non-open-source components, and product download pages may omit upstream open-source references while linking proprietary terms and conditions.
- **PROOF:** Open Source StackExchange Q&A "Is Docker still free and open source?" contrasting the Apache-2.0 Moby upstream project with Docker Community Edition distributions. ([source](https://opensource.stackexchange.com/questions/5436/is-docker-still-free-and-open-source))

### `OSS-070` — cross_platform_edition_drift (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT extrapolate an open-source compliance clearance from a Linux distro package to the macOS or Windows edition of the same product.
- **WHEN:** When approving cross-platform vendor editions across open Linux distributions (Debian, Ubuntu, Fedora) and proprietary operating systems (macOS, Windows).
- **WHY:** Vendors may let the openness of the underlying host infrastructure dictate package composition, keeping community Linux distro builds purely open source while incorporating non-open-source components on Mac and Windows.
- **PROOF:** Open Source StackExchange answer in "Is Docker still free and open source?" distinguishing fully open Docker editions on Debian, Ubuntu, and Fedora from Docker for Mac and Windows. ([source](https://opensource.stackexchange.com/questions/5436/is-docker-still-free-and-open-source))

### `OSS-076` — oss_maintainer_threat_modeling (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT assume an open-source project's threat model is limited to its intended use case when distributing via Linux distros, Maven Central, or npm.
- **WHEN:** When maintaining open-source libraries published through Linux distributions or public package registries like Maven Central and npm.
- **WHY:** Because maintainers do not control downstream distribution channels, their code gets repurposed into safety-critical or embedded hardware (e.g., medical devices and appliances), exposing the library to attack surfaces the authors never modeled.
- **PROOF:** David Nalley on ProdSec Decoded recounting how Log4Shell revealed Log4j running inside phlebotomy machines and refrigerators—hardware contexts the authors never anticipated because distribution occurred through external package ecosystems. ([source](https://www.youtube.com/watch?v=3HeYgrpKoX8))

### `OSS-082` — sso_tax_security_gating_backlash (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER gate baseline identity security (SAML/OIDC/SCIM/RBAC) behind 5x-1,000x Enterprise tier jumps as your primary open-core monetization lever
- **WHEN:** An open-core or PLG dev-tool vendor locks SSO/SAML and basic RBAC exclusively inside custom-priced enterprise tiers with steep seat minimums
- **WHY:** Buyers treat centralized auth as baseline safety hygiene rather than luxury value-add, so punitive "SSO tax" multipliers incentivize password sharing in mid-market teams, poison developer goodwill, and motivate engineers to wrap or fork the core behind open-source auth proxies.
- **PROOF:** Industry tracking on SSO.tax and SSO Wall of Shame documents 5x-1,000x price multipliers to unlock SAML/SSO from $10-$15/user/mo base tiers, driving mid-market password sharing/shadow IT, intense developer backlash, and open-source auth-proxy workarounds designed to bypass the paywall. ([source](https://sso.tax/))

### `OSS-083` — per_core_autoscaling_cost_explosion (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT monetize horizontally auto-scaling open-core runtime frameworks via strict per-core/vCPU production licensing after a BSL pivot
- **WHEN:** An open-core middleware or concurrency runtime transitions from permissive licensing to per-core/vCPU annual commercial pricing
- **WHY:** Cloud-native services auto-scale across ephemeral containers and multi-core instances on traffic spikes, turning per-core licensing into an uncapped, unpredictable financial liability that forces enterprise CTOs to re-architect away from the dependency entirely.
- **PROOF:** Lightbend relicensed Akka under BSL 1.1 with commercial production restrictions and annual per-core pricing (~$2,000 per core/vCPU above revenue thresholds), triggering severe developer alienation and enterprise migrations off Akka to avoid uncapped core-count bills during cluster scaling. ([source](https://news.ycombinator.com/item?id=32823056))

### `OSS-084` — unmetered_registry_bandwidth_shock (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT subsidize unlimited anonymous artifact/container bandwidth as a free developer acquisition wedge without metering CI/CD abuse from day one
- **WHEN:** A developer-tool vendor operates a central public package or container registry free of charge to drive bottom-up ecosystem lock-in
- **WHY:** Automated CI runners scale anonymous pulls exponentially, creating an unfunded egress and storage COGS bomb; retroactively enforcing rate limits breaks production builds and pushes locked-in teams toward local caching proxies and hyperscaler registries.
- **PROOF:** When Docker Hub abruptly imposed strict pull rate limits and HTTP 429 throttling on anonymous pulls to curb unsustainable hosting costs, automated CI/CD pipelines and Kubernetes clusters broke globally, driving engineering teams to deploy Harbor pull-through caches and migrate registries to AWS ECR and Google Artifact Registry. ([source](https://www.blacksmith.sh/blog/you-have-5-days-before-the-new-dockerhub-limits-f-ck-you-over))

### `OSS-085` — middle_market_plg_procurement_chasm (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER price or position an open-core dev tool in the "Middle Market Dead Zone" where compliance blocks PLG while ASPs cannot fund enterprise field sales
- **WHEN:** A developer tool requires corporate InfoSec/VPC approval to deploy in production but originates as a low-ticket bottom-up utility
- **WHY:** InfoSec gates kill frictionless PLG conversion, forcing an enterprise sales motion whose 9-12 month procurement cycle and solutions-engineering overhead yield negative CAC payback against developer-anchored ASPs.
- **PROOF:** Industry unit-economics postmortems on commercial open-source dev tools document startups stalling when VPC/on-prem security reviews block self-serve credit-card expansion, yet bottom-up developer-utility ASPs are too small to support 9-12 month enterprise procurement cycles and high field-sales CAC. ([source](https://softwaregrowth.io/definitions/open-core))

### `OSS-086` — self_hosted_sla_engineering_tax (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT sell binding enterprise SLAs on self-hosted open-core deployments without isolating bespoke infrastructure troubleshooting from core product engineering
- **WHEN:** An open-core company monetizes self-hosted/on-prem enterprise deployments via annual support and SLA contracts
- **WHY:** Because customers control the source code and run it across heterogeneous private environments, SLA incidents bypass frontline support and pull core R&D engineers into bespoke environment debugging, destroying both R&D velocity and support gross margins.
- **PROOF:** Open-core commercialization analyses show vendors selling self-hosted deployments earn $0 cloud infrastructure margin on free/private-VPC cores while diverting core engineering talent to debug bespoke customer network policies, legacy databases, and source-level misconfigurations under binding SLAs. ([source](https://softwaregrowth.io/definitions/open-core))

### `OSS-087` — buyer_based_feature_gating (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT gate open-core paid tiers by technical complexity instead of organizational buyer persona (IC vs. Manager vs. Executive)
- **WHEN:** An open-core vendor designs the boundary between its free community edition and paid commercial tiers
- **WHY:** Paywalling technical primitives that individual developers care about cripples community adoption and invites forks, whereas keeping IC workflows free and gating governance, portfolio reporting, and compliance features owned by directors/executives preserves both adoption and high-ACV expansion.
- **PROOF:** GitLab's "buyer-based open core" framework explicitly tiers features based on who values and holds budget for them inside an organization (individual contributors in free tiers; managers, directors, and executives in paid tiers) rather than locking away core engineering utility. ([source](https://about.gitlab.com/blog/new-features-to-core/))

### `OSS-096` — automated_dependency_update_amplification (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER configure automated dependency-update bots or ephemeral Docker/CI stages to ingest minor or patch bumps without a multi-day quarantine window.
- **WHEN:** When engineering teams pair lockfiles in main branches with automated dependency PR bots or floating installs in CI containers.
- **WHY:** Auto-updating dependency bots that immediately bump versions during an insider-sabotage or hijack window turn defensive freshness into an automatic self-injection vector, poisoning lockfiles before registries can yank the malicious release.
- **PROOF:** Safeguard colors.js/faker.js analysis (Jan 2022): lockfiles only protected builds pinned prior to Jan 8-9, 2022; teams using auto-updating dependency bots or floating npm installs inside Docker/CI stages automatically pulled sabotaged versions 1.4.1, 1.4.2, and 1.4.44-liberty-2 before npm reverted them. ([source](https://safeguard.sh/resources/blog/colorsjs-and-fakerjs-maintainer-sabotage-incident))

### `OSS-097` — fork_patch_divergence (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT treat an emergency foundation fork of a relicensed dependency as permanently interchangeable in SBOMs, state formats, or CVE backport streams.
- **WHEN:** When migrating production fleets from a vendor-relicensed tool (Terraform, Redis, Elasticsearch) to a foundation fork (OpenTofu, Valkey, OpenSearch).
- **WHY:** After a fork, security patches diverge asymmetrically while shared historical names create ambiguous SBOM/PURL inventories, and incompatible state or module formats silently break rollbacks and cross-tool automation.
- **PROOF:** Safeguard & Encore Valkey/OpenTofu analyses (2023-2026): OpenTofu (Linux Foundation, Sept 2023) diverged with a different state file format in v1.8; Amazon's OpenSearch suffered CVE backport gaps vs. Elasticsearch; and Redis 8 bundled core stack modules while Valkey 8/9 diverged, leaving "redis 7.2" SBOM names ambiguous. ([source](https://encore.dev/articles/valkey-vs-redis))

### `OSS-099` — single_vendor_governance_capture (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER retain single-company veto power over release velocity, engine upgrades, and governance once an open-source runtime reaches multi-vendor enterprise adoption.
- **WHEN:** When a founding corporate sponsor controls trademarks, commit gates, and release cadence while active maintainers work across competing enterprises.
- **WHY:** Corporate stewardship bottlenecks—such as stalling upstream dependency upgrades and closed decision-making—provoke core maintainers to execute an ecosystem-splitting fork until control is transferred to an independent multi-member foundation.
- **PROOF:** Linux Foundation Node.js press releases (June & Sept 2015): governance conflict under Joyent drove core contributors to fork io.js in late 2014; ecosystem reunification required forming the neutral Node.js Foundation (June 16, 2015) and merging io.js 3.0.0 into Node.js v4.0.0 on Sept 14, 2015. ([source](https://www.linuxfoundation.org/press/press-release/node-js-foundation-advances-community-collaboration-announces-new-members-and-ratified-technical-governance))

### `OSS-101` — cloud_monetization_asymmetry (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT base long-term enterprise infrastructure strategy on the assumption that a VC-backed vendor will sustain permissive OSS licensing while hyperscalers capture its SaaS margin.
- **WHEN:** When selecting stateful databases or search engines under Apache 2.0 or BSD whose sole primary maintainer is a venture-funded SaaS vendor.
- **WHY:** Hyperscalers can legally repackage permissive code into managed services with zero R&D reciprocity, creating structural investor pressure on the original vendor to pull the permissive license and fracture the ecosystem.
- **PROOF:** Security & Cloud 24/7 License Change postmortem (2021-2025): Elastic cited hyperscalers monetizing Apache 2.0 Elasticsearch (e.g., Amazon Elasticsearch Service) when shifting v7.11 to SSPL/Elastic License in Jan 2021, spurring AWS, SAP, and Uber to back the OpenSearch Software Foundation fork from v7.10 before Elastic added AGPL in v8.16.0 (Aug 2024). ([source](https://security-24-7.com/posts/turning-license-changes-into-opportunity/))

### `OSS-103` — licensing_relicensing (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT treat a Business Source License four-year Apache-2.0 conversion sunset as harmless for non-competing internal enterprise deployments.
- **WHEN:** An upstream infrastructure dependency moves to BSL 1.1 with a multi-year sunset while downstream enterprises enforce OSI-only compliance policies.
- **WHY:** Every active release stays non-OSI for four years, blocking legal CVE patching under enterprise OSS rules while the competing OSI fork diverges in on-disk state or wire formats long before conversion arrives.
- **PROOF:** Safeguard (2026) details HashiCorp's Aug 10, 2023 BSL 1.1 four-year sunset creating non-OSI CVE remediation blocks for enterprises and prompting OpenTofu 1.8 to diverge with an incompatible state file format. ([source](https://safeguard.sh/resources/blog/commercial-open-source-license-shift-analysis))

### `OSS-105` — trademark_ip_stewardship (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT assume retaining the legacy trademark and corporate committers preserves ecosystem dominance after a trademark-triggered community fork.
- **WHEN:** A corporate steward keeps the legacy project name while core maintainers rebrand and migrate infrastructure under neutral community governance.
- **WHY:** Plugin authors and external contributors follow active maintainer leadership and neutral governance rather than the trademark string, starving the brand-holding upstream of ecosystem extensions within two years.
- **PROOF:** Jenkins FAQ (2013 data) records that after the Jan 29, 2011 rename vote and Oracle's Hudson continuation, by Dec 2013 Jenkins reached 567 members and ~1,100 GitHub repos versus Hudson's 32 members and 17 repos. ([source](https://www.jenkinschina.com/en/post/jenkins-faq-eight))

### `OSS-106` — monetization_telemetry_trust (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT ship default network telemetry, crash reporting, or update-check calls immediately after acquiring a volunteer-built desktop OSS trademark.
- **WHEN:** A commercial buyer acquires an established open-source desktop application's IP and introduces a privacy policy covering network telemetry.
- **WHY:** Even routine crash-reporting or update-check traffic is interpreted by privacy-conscious maintainers and Linux packagers as enclosure of volunteer work, spawning telemetry-free forks that permanently fragment user trust.
- **PROOF:** DesdeLinux (2021) documents that immediately after Muse Group acquired Audacity's IP and trademarks and issued a privacy notice regulating network telemetry and crash reporting, developers launched the Audacium fork stripping all network calls. ([source](https://blog.desdelinux.net/en/audacium-the-fork-of-audacity-without-telemetry/))

### `OSS-109` — bus_factor_metrics (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT calculate team bus factor solely from version-control commit logs while omitting code reviews and synchronous design-meeting participation.
- **WHEN:** Assessing turnover risk on multi-maintainer codebases where architectural knowledge transfers through PR reviews and engineering meetings.
- **WHY:** Senior reviewers and architecture gatekeepers who distribute critical context in meetings and reviews often produce fewer raw commits; VCS-only estimators misrank key personnel and overstate true knowledge redundancy.
- **PROOF:** Jabrayilzade et al. (ICSE 2022, arXiv:2202.01523) surveyed 269 engineers and evaluated 13 JetBrains projects, showing a multimodal algorithm combining VCS, code reviews, and meetings outperformed VCS-only truck-factor estimation against developer ground truth. ([source](https://arxiv.org/abs/2202.01523))

### `OSS-035` — platform_governance (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT cross-post media carrying visible watermarks, templates, or creation-tool signatures from a competing social platform.
- **WHEN:** Distributing video or technical outreach across competing short-form social platforms.
- **WHY:** Competing platforms programmatically detect rival creation-tool signatures on cross-posted uploads and algorithmically de-emphasize them in recommendation feeds, cutting off organic discovery.
- **PROOF:** Creator report in 'The Enshittification of TikTok: Or how, platforms die' noting social networks suppress obviously cross-posted rival-platform media, prompting adoption of platform-neutral tools. ([source](https://news.ycombinator.com/item?id=35863876))

## Tier B — Behavioral, Cognitive & Social Mechanics (5)

### `OSS-042` — maintainer_sustainability (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT dismiss concrete institutional exploitation or abusive user conduct toward maintainers as generic 'FOSS burnout.'
- **WHEN:** Addressing maintainer distress, public callouts, or project abandonment caused by demanding users or corporate free-riders.
- **WHY:** Labeling external mistreatment as personal 'burnout' depersonalizes unethical behavior by specific actors, diffuses responsibility to no one, reframes rational objections as emotional fragility, and halts corrective action.
- **PROOF:** Maintainer critique in 'Burnout is real for open source maintainers' detailing how 'FOSS burnout' rhetoric shuts down structural reform and invalidates logical callouts. ([source](https://news.ycombinator.com/item?id=48620462))

### `OSS-044` — platform_critique_and_advocacy (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT wage loud, repetitive public FUD campaigns against a fast-growing consumer app while it remains freely downloadable in major app stores.
- **WHEN:** Incumbents or critics running high-visibility fear/uncertainty/doubt campaigns against a rising consumer platform without distribution bans.
- **WHY:** Relentless negative publicity acts as free awareness marketing that introduces unexposed users to the app, driving curiosity installs and lifting its app-store chart rankings.
- **PROOF:** Sensor Tower rankings cited in 'The Enshittification of TikTok: Or how, platforms die' showing TikTok reaching #2 most downloaded on Android and #2 top grossing on iOS amid intense establishment FUD. ([source](https://news.ycombinator.com/item?id=35863876))

### `OSS-045` — platform_governance (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT force philosophically pure, DRM-free alternatives onto general-public services when those alternatives lack UX parity and require users to troubleshoot licensing.
- **WHEN:** Selecting or advocating software platforms for broad-public institutions such as public libraries.
- **WHY:** Non-technical patrons judge services solely on reliable multi-device access and cannot be educated into tolerating broken workflows; deploying inferior alternatives alienates users and triggers immediate rollback pressure.
- **PROOF:** Librarian testimony in 'The Coming Enshittification of Public Libraries' explaining why libraries keep Libby/OverDrive despite philosophical critiques: patrons expect seamless multi-device reading without navigating inferior alternatives. ([source](https://news.ycombinator.com/item?id=36998643))

### `OSS-046` — platform_governance (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT continually ship disruptive features out of fear of 'becoming stale' once a platform has reached its mature core feature set.
- **WHEN:** Managing a niche-leading platform after high-value low-hanging features are complete and the product has become the status quo.
- **WHY:** Overcompensating against perceived stagnation pushes bloated or vision-breaking changes that alienate loyal users who valued stability, accelerating defection to simpler clones.
- **PROOF:** Platform lifecycle model in 'The Enshittification of TikTok: Or how, platforms die', tracing user alienation to post-maturity feature overcompensation. ([source](https://news.ycombinator.com/item?id=35863876))

### `OSS-090` — archival_links (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** NEVER link unpinned Wayback Machine year prefixes or uninspected latest snapshots when archiving vanished vendor URLs.
- **WHEN:** When replacing dead, acquired, or rebranded vendor documentation URLs with Internet Archive links.
- **WHY:** Bare year prefixes force runtime nearest-snapshot selection, and the latest Wayback snapshot frequently captures a newer redirected or rewritten version of the page that no longer contains the cited material.
- **PROOF:** .github/contributing.zh.md (URL section): mandates wrapping disappeared vendor URLs with exact 14-digit timestamps (https://web.archive.org/web/<YYYYMMDDhhmmss>/) and opening the snapshot first to verify the referenced content still exists. ([source](https://github.com/kdeldycke/awesome-falsehood/blob/main/.github/contributing.zh.md))
