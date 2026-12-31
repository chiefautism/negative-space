# Open Source & Platform Governance (`78` constraints)

> Maintainer burnout, XZ-style social engineering, license wars & bus factor  
> Pillar: [Computing, Math & Security](README.md) · [Root](../../README.md)

## Tier S — Hard Laws, Proofs, Filings, Recalls, Exploits & Precedents (20)

### `OSS-001` — build_systems_and_bootstrapping (`PRIMARY`)
- **DON'T:** NEVER introduce circular build-time dependencies between fundamental bootstrap/configuration tools and the low-level utilities they configure.
- **WHEN:** Designing OS bootstrap toolchains, build-configuration generators, and core package dependency graphs.
- **WHY:** Circular build loops prevent clean from-source bootstrapping of minimal environments, forcing downstream packagers to rely on pre-generated opaque tarballs and prebuilt binaries where supply-chain implants hide.
- **PROOF:** The xz/autoconf circular dependency exposed in 'NixOS and reproducible builds could have detected the xz backdoor', where autoconf depended on xz while xz required autoconf to build configure. ([source](https://news.ycombinator.com/item?id=43448075))

### `OSS-004` — specification_governance_bus_factor (`PRIMARY`)
- **DON'T:** Do not rely on the `proxy-wasm` GitHub organization (`proxy-wasm/spec`) as an actively maintained upstream specification for cross-proxy Wasm ABI compatibility.
- **WHEN:** When selecting a Proxy-Wasm SDK or verifying ABI spec compliance (`v0.1.0` vs `v0.2.1`) for Envoy Wasm extensions.
- **WHY:** The `proxy-wasm` org has collapsed to a single member with an empty `abi-versions` directory and stalled spec PRs, forcing extension authors to depend on third-party SDKs (such as Tetrate's Go SDK) whose ABI assumptions are not backed by an authoritative upstream spec.
- **PROOF:** GitHub issue envoyproxy/envoy#35420 documents that `proxy-wasm/spec/tree/main/abi-versions` is empty, `proxy-wasm/spec` PR #42 for `v0.2.1` sat unmerged for nearly a year, `proxy-wasm` has only one org member (`lizan`), and working implementations rely on external SDKs like `tetratelabs/proxy-wasm-go-sdk`. ([source](https://github.com/envoyproxy/envoy/issues/35420))

### `OSS-006` — supply_chain_security (`PRIMARY`)
- **DON'T:** NEVER tolerate prebuilt binary blobs, runtime IFUNC call rewriting, disabled sanitizers, or incomprehensible build scripts in critical system libraries.
- **WHEN:** Maintaining or auditing foundational C/system libraries (compression, crypto, auth) packaged by Linux distributions.
- **WHY:** Binary blobs evade source diff inspection, IFUNC rewriting hijacks control flow into arbitrary code during dynamic linking, disabled sanitizers silence memory/UB checks, and opaque build scripts conceal payload assembly.
- **PROOF:** The XZ Utils (liblzma) sshd RCE backdoor, which combined opaque binary test blobs, runtime IFUNC symbol hijacking, disabled sanitizers, and obfuscated build scripts. ([source](https://news.ycombinator.com/item?id=39877267))

### `OSS-007` — supply_chain_security (`PRIMARY`)
- **DON'T:** DO NOT allow dynamically linked libraries to share writable cross-boundary GOT/IFUNC tables or execute arbitrary imperative code in IFUNC resolvers.
- **WHEN:** Designing dynamic-linker relocation mechanisms (ELF GOT / IFUNC) and shared-library isolation boundaries.
- **WHY:** Imperative IFUNC resolvers with cross-library write access let a transitive, never-explicitly-called dependency execute arbitrary code at load time and overwrite function pointers belonging to unrelated security-critical targets like sshd.
- **PROOF:** Analysis of the XZ Utils backdoor using IFUNC resolvers to patch OpenSSH's RSA_public_decrypt GOT entry across library boundaries, prompting proposals for per-library read-only GOTs and declarative IFUNC. ([source](https://news.ycombinator.com/item?id=40017310))

### `OSS-008` — supply_chain_security (`PRIMARY`)
- **DON'T:** DO NOT assume a privileged daemon is insulated from a compromised library solely because it omits direct links or drops libsystemd.
- **WHEN:** Evaluating blast radius or claiming immunity for critical services (such as OpenSSH) during a shared-library supply-chain compromise.
- **WHY:** Distribution patches, PAM authentication modules, SELinux libraries, and core build toolchains (GNU binutils) transitively pull compromised libraries into privileged processes and compilation pipelines even when upstream source avoids them.
- **PROOF:** XZ Utils dependency audits showing sshd still pulled liblzma via PAM/SELinux (libpam/pam_selinux -> libselinux) on non-systemd setups, while GNU binutils linked liblzma during OS and OpenSSH compilation. ([source](https://news.ycombinator.com/item?id=39877267))

### `OSS-009` — supply_chain_security (`PRIMARY`)
- **DON'T:** DO NOT treat corrupted or fuzzed binary 'bad data' test fixtures in repositories as benign, non-executable files exempt from binary auditing.
- **WHEN:** Reviewing commits or maintaining repositories that store compressed or deliberately malformed binary files for fuzzing/regression tests.
- **WHY:** Structured malicious payloads disguised as corrupted test archives bypass human diff review and provide attackers with a repeatable channel to ship or extend backdoor stages without modifying readable source code.
- **PROOF:** The XZ Utils ('Jia Tan' / xzbot) backdoor, which hid encrypted payload stages inside structured 'bad data' .xz test files and supported adding Stage 2 patches via additional test files. ([source](https://news.ycombinator.com/item?id=39895344))

### `OSS-010` — supply_chain_security (`PRIMARY`)
- **DON'T:** NEVER assume a host running a compromised shared library is unexploited merely because the targeted network daemon was not exposed to the internet.
- **WHEN:** Triaging host compromise exposure after a backdoored shared system library executes at dynamic-link or process-startup time.
- **WHY:** Dynamic-linker-invoked payloads run regardless of external network reachability and can inspect local environment variables or trigger non-SSH side effects whenever local binaries execute.
- **PROOF:** Decoded strings from the XZ backdoor (q3k gist) containing 'DISPLAY' and 'WAYLAND_DISPLAY', showing payload paths unrelated to inbound external SSH connections. ([source](https://news.ycombinator.com/item?id=39895344))

### `OSS-011` — supply_chain_security (`PRIMARY`)
- **DON'T:** NEVER distribute release source tarballs or package archives containing code or build files absent from the canonical Git repository.
- **WHEN:** Cutting upstream release archives (e.g., autotools 'make dist' tarballs) or ingesting upstream packages in OS/language distributions.
- **WHY:** Auditors inspect public Git commits while downstream packagers compile the separate release tarball, allowing attackers to inject backdoor build hooks solely into the unreviewed distribution archive.
- **PROOF:** Both the XZ Utils backdoor (malicious build-macro injection inside release tarballs omitted from Git) and the event-stream npm supply-chain attack. ([source](https://news.ycombinator.com/item?id=39891607))

### `OSS-012` — supply_chain_security (`PRIMARY`)
- **DON'T:** NEVER commit autogenerated build artifacts into a repository without an automated CI check verifying byte-for-byte regeneration from clean source.
- **WHEN:** Repositories that check in generated files (such as configure scripts or compiled assets) to simplify downstream builds.
- **WHY:** Human reviewers routinely scroll past massive autogenerated diffs without inspecting them, creating an unmonitored surface for silent tampering or stale build logic unless CI proves exact reproducibility from source.
- **PROOF:** Post-mortem of the XZ Utils backdoor ('What we know about the xz Utils backdoor') highlighting review fatigue where engineers page past large generated diffs. ([source](https://news.ycombinator.com/item?id=39891607))

### `OSS-047` — unlicensed_public_repositories (`PRIMARY`)
- **DON'T:** DO NOT integrate, modify, or commercially deploy code from a public GitHub repository that lacks an explicit license file, regardless of fork count or PR activity.
- **WHEN:** When evaluating a public repository with active issues, pull requests, and hundreds of forks where no LICENSE file or explicit grant exists.
- **WHY:** Under default copyright law, all rights remain reserved by the author; GitHub Terms of Service only grant users the right to view and fork within GitHub, conferring zero rights to modify, redistribute, or use commercially—and converting the repo private later still leaves existing forks unlicensed.
- **PROOF:** opensource.SE: "What can I assume if a publicly published project has no license?" (+184 votes) citing GitHub licensing policy on default all-rights-reserved copyright ([source](https://opensource.stackexchange.com/questions/1720/what-can-i-assume-if-a-publicly-published-project-has-no-license))

### `OSS-049` — content_vs_code_licensing (`PRIMARY`)
- **DON'T:** DO NOT apply Creative Commons Attribution-ShareAlike (CC BY-SA) to software source code or expect it to enforce copyleft source-code sharing.
- **WHEN:** When licensing a software project or integrating substantial code snippets sourced from Q&A platforms that mandate CC BY-SA.
- **WHY:** CC BY-SA lacks terms requiring distribution of source code (its ShareAlike obligation only covers the final publicly available work, not alternate source forms), omits patent rights grants, and is incompatible with GPL and major software licenses—blocking integration into standard free software codebases.
- **PROOF:** opensource.SE: "Why is CC BY-SA discouraged for code?" (+74 votes), citing the Creative Commons official FAQ on source-code, patent, and GPL incompatibilities ([source](https://opensource.stackexchange.com/questions/1717/why-is-cc-by-sa-discouraged-for-code))

### `OSS-053` — license_header_contradictions (`PRIMARY`)
- **DON'T:** NEVER prepend "All rights reserved." above a permissive license grant such as the MIT License in source headers or LICENSE files.
- **WHEN:** When writing copyright headers or assembling LICENSE files for software released under MIT or any other affirmative license.
- **WHY:** Although "All rights reserved." is legally obsolete for establishing copyright (a holdover from the 1910 Buenos Aires Convention), those words retain active legal meaning inside a license agreement—expressing a complete refusal to grant rights that directly contradicts the immediately following permission grant.
- **PROOF:** opensource.SE: "MIT license and 'All rights reserved.'?" (+41 votes), analyzing Buenos Aires Convention obsolescence vs active licensing contradiction ([source](https://opensource.stackexchange.com/questions/2121/mit-license-and-all-rights-reserved))

### `OSS-054` — hardware_attestation_tivoization (`PRIMARY`)
- **DON'T:** DO NOT rely on GPLv2 copyleft alone to prevent hardware vendors from locking down devices against running modified software binaries.
- **WHEN:** When licensing firmware, kernels, or embedded software intended to guarantee end-users can modify and run code on the shipping hardware.
- **WHY:** Under "Tivoization", hardware makers satisfy GPLv2's source-distribution terms while enforcing cryptographic digital-signature checks in bootloaders and hardware that refuse to boot user-recompiled binaries—upholding the letter of GPLv2 while defeating user modifiability.
- **PROOF:** opensource.SE: "What exactly is Tivoization and why didn't Linus Torvalds like it in GPLv3?" (+56 votes), citing TiVo device lockouts and Linus Torvalds' 2007 LKML response ([source](https://opensource.stackexchange.com/questions/7020/what-exactly-is-tivoization-and-why-didnt-linus-torvalds-like-it-in-gplv3))

### `OSS-056` — copyleft_dependency_propagation (`PRIMARY`)
- **DON'T:** DO NOT license an application as a whole under MIT or another permissive license when distributing it linked against or incorporating a GPLv3 library.
- **WHEN:** When packaging or distributing software that links (including dynamic linking, under GNU's interpretation) to a GPLv3-licensed dependency.
- **WHY:** GPLv3 Section 5(c) mandates that the entire work as a whole—and all its parts regardless of packaging—be licensed under GPLv3 to any recipient; permissive MIT code can only retain MIT status if clearly separated, never for the combined distributed artifact.
- **PROOF:** opensource.SE: "If I'm using a GPL 3 library in my project, can I license my project under MIT license?" (+33 votes), citing GPLv3 Section 5(c) and SFLC mixing guidance ([source](https://opensource.stackexchange.com/questions/1640/if-im-using-a-gpl-3-library-in-my-project-can-i-license-my-project-under-mit-l))

### `OSS-057` — public_domain_patent_traps (`PRIMARY`)
- **DON'T:** DO NOT incorporate CC0-dedicated libraries into commercial or open-source software under the assumption that public-domain dedication grants patent safety.
- **WHEN:** When vetting third-party libraries released under Creative Commons CC0 for production integration in OSS or proprietary products.
- **WHY:** CC0 Clause 4(a) explicitly states that no patent or trademark rights held by the Affirmer are waived, abandoned, surrendered, or licensed—creating a submarine-patent trap where the original author can demand royalties or sue once the library is deeply integrated into a profitable project.
- **PROOF:** opensource.SE: "How could using code released under CC0 infringe on the author's patents?" (+26 votes), citing CC0 Clause 4(a) and OSI's refusal to approve CC0 as an OSS license ([source](https://opensource.stackexchange.com/questions/133/how-could-using-code-released-under-cc0-infringe-on-the-authors-patents))

### `OSS-060` — binary_attribution_compliance (`PRIMARY`)
- **DON'T:** DO NOT ship compiled closed-source binaries (such as mobile .apk packages) without bundling the full copyright and permission notices of any MIT-licensed components.
- **WHEN:** When distributing compiled binaries where source-file comments containing MIT license headers are stripped away during the build process.
- **WHY:** MIT's single affirmative condition requires the copyright and permission notice in "all copies or substantial portions of the Software" (referring to the MIT-licensed component itself, not your overall app); when compilation strips source headers, failing to surface the notice via an included file or About/Legal dialog constitutes copyright infringement.
- **PROOF:** opensource.SE: "What is the point of including the MIT copyright text if you use someone's code licensed under MIT?" (+25 votes), detailing compiled-binary notice stripping and mobile About/Legal compliance ([source](https://opensource.stackexchange.com/questions/4058/what-is-the-point-of-including-the-mit-copyright-text-if-you-use-someones-code))

### `OSS-061` — license_text_url_substitution (`PRIMARY`)
- **DON'T:** DO NOT replace the full bundled LICENSE file with a URL hyperlink or short license name (e.g. "GPL3") when distributing GPL, MIT, or BSD software.
- **WHEN:** When packaging source archives or binary distributions of projects governed by GPLv3, MIT, or BSD licenses.
- **WHY:** URLs break or change over a 5–20 year horizon and bare license names create ambiguity; GPLv3 Sections 4–5 and MIT/BSD explicitly require reproducing the full license text with every distributed copy, so URL-only attribution leaves you non-compliant and causes risk-averse adopters to reject the package.
- **PROOF:** opensource.SE: "Do I really need to include a licence file for common licences like GPL or MIT?" (+32 votes), citing GPLv3 Sections 4-5 and GNU FAQ #WhyMustIInclude ([source](https://opensource.stackexchange.com/questions/176/do-i-really-need-to-include-a-licence-file-for-common-licences-like-gpl-or-mit))

### `OSS-002` — licensing_and_legal (`ENCYC`)
- **DON'T:** DO NOT fork or independently modify proprietary software codebases outside the original repository without explicit copyright permission.
- **WHEN:** When copying a proprietary codebase (such as historical proprietary Unix) into a separate repository rather than free and open-source software.
- **WHY:** While FOSS by definition grants permission to fork without consent, copyright law prohibits forking proprietary software without explicit authorization from the rights holder.
- **PROOF:** Copyright prohibition on unauthorized forking of proprietary Unix software. ([source](https://en.wikipedia.org/wiki/Fork_%28software_development%29))

### `OSS-003` — licensing_and_legal (`ENCYC`)
- **DON'T:** DO NOT adopt source-available software under a noncompete license assuming source-code visibility grants open-source freedom.
- **WHEN:** When evaluating software whose license permits viewing or modifying source code but modifies an open-source template to prohibit competing with the developer.
- **WHY:** Anti-competitive restrictions convert the license into closed-source software that blocks competitive deployment and creates vendor lock-in, steering commercial users into negotiating a separate proprietary agreement with the developer.
- **PROOF:** Vendor lock-in mechanics of closed-source noncompete source-available licenses. ([source](https://en.wikipedia.org/wiki/Source-available_software))

### `OSS-005` — supply_chain_security (`ENCYC`)
- **DON'T:** DO NOT treat multi-year contributor tenure in a foundational system utility as assurance against deliberate, obfuscated backdoor insertion.
- **WHEN:** When integrating upstream releases of core compression or system libraries (such as XZ Utils) linked into network-facing utilities like OpenSSH.
- **WHY:** A patient adversary running a multi-year campaign ('Jia Tan') can embed a highly obfuscated exploit into routine releases, giving anyone holding a specific private key remote code execution through OpenSSH (CVSS 10.0).
- **PROOF:** CVE-2024-3094 XZ Utils backdoor in versions 5.6.0 and 5.6.1 introduced in February 2024 by 'Jia Tan' and discovered on 29 March 2024 by Andres Freund. ([source](https://en.wikipedia.org/wiki/XZ_Utils_backdoor))

## Tier A — Empirical Failure Modes & Postmortems (50)

### `OSS-013` — adoption_vs_maintainer_friction (`PRIMARY`)
- **DON'T:** Do NOT either dismiss workplace-blocking terminology changes solely on a maintainer's personal view or force non-functional breaking renames without accounting for veteran contributor friction.
- **WHEN:** Governing contested legacy terminology in a widely adopted OSS infrastructure project where enterprise compliance collides with contributor stability.
- **WHY:** Refusing accommodation blocks engineers from using the tool in workplaces with terminology restrictions, while imposing unmitigated breaking renames alienates core long-term contributors and breaks compatibility.
- **PROOF:** In redis/redis#5335, `antirez` documents both engineers being blocked from adopting Redis in certain workplaces due to `master-slave` terms and private complaints from multi-year contributors annoyed by costly, compatibility-breaking work that does not change system behavior. ([source](https://github.com/redis/redis/issues/5335))

### `OSS-015` — contributor_coordination (`PRIMARY`)
- **DON'T:** Do NOT start implementing a PyTorch MPS operator PR that is already tracked in the "In progress" pool on the PyTorch MPS Ops Project board.
- **WHEN:** Selecting an unimplemented MPS operator from the PyTorch MPS Ops Project board to contribute a pull request.
- **WHY:** Operators in the "In progress" pool already have active contributor work underway; starting parallel work without assignment creates duplicate, conflicting PRs and wasted engineering effort.
- **PROOF:** PyTorch MPS operator coverage tracking issue (pytorch/pytorch#141287) instructs contributors to comment to be assigned an op and explicitly warns against picking up ops already tracked in the "In progress" pool. ([source](https://github.com/pytorch/pytorch/issues/141287))

### `OSS-016` — developer_adoption_and_docs (`PRIMARY`)
- **DON'T:** NEVER use a 'Don't README' or 'download and run it first' onboarding flow on end-to-end encrypted or security-critical developer tools.
- **WHEN:** Landing pages and documentation entry points for secrets-management, encryption, or infrastructure software where visitors arrive without prior context.
- **WHY:** Security-conscious engineers refuse to execute opaque binaries or scripts when they cannot first verify the cryptographic model and threat boundaries in docs, interpreting missing explanations as malware red flags.
- **PROOF:** EnvKey 2.0's HN launch feedback, where visitors encountering a 'Don't README' header without upfront architectural context suspected malware and doubted the E2EE claims. ([source](https://news.ycombinator.com/item?id=30855879))

### `OSS-017` — developer_adoption_and_docs (`PRIMARY`)
- **DON'T:** DO NOT list customer-operated infrastructure tasks (DDoS protection, backups, OS patching) as vendor-delivered features on an 'Enterprise Self-Hosted' pricing tier.
- **WHEN:** Drafting enterprise self-hosted pricing tables and competitive positioning against established infrastructure incumbents.
- **WHY:** Infrastructure buyers running software on their own hardware know they bear full responsibility for backups, patching, and DDoS mitigation; claiming credit for them signals buzzword padding and undermines technical credibility.
- **PROOF:** EnvKey 2.0's HN launch critique exposing buzzword-heavy 'Enterprise Self Hosted' pricing that claimed protection features the customer runs on their own hardware while failing to clarify differences from HashiCorp Vault. ([source](https://news.ycombinator.com/item?id=30855879))

### `OSS-018` — issue_triage_prioritization (`PRIMARY`)
- **DON'T:** Do NOT file a PyTorch MPS operator request without first verifying nightly coverage in the matrix and providing the target network or use-case link.
- **WHEN:** Requesting a new operator implementation on the centralized PyTorch MPS tracking issue.
- **WHY:** Requests enter "To Triage" and only advance to "To be implemented" after 3+ requests weighted by complexity and concrete use-case need; skipping the nightly check or omitting network context produces duplicate requests and stalls prioritization.
- **PROOF:** PyTorch MPS Ops Project triage workflow in pytorch/pytorch#77764 (@kulinseth, @malfet, @DenisVieriu97, @jhavukainen) mandates checking nightly status in the coverage matrix, linking the network/use-case, and gating promotion from "To Triage" to "To be implemented" on 3+ requests plus complexity/need. ([source](https://github.com/pytorch/pytorch/issues/77764))

### `OSS-019` — large_scale_refactoring_forks (`PRIMARY`)
- **DON'T:** Do NOT execute a sweeping repository-wide rename of ubiquitous internal identifiers (~1,500 occurrences of `slave` in Redis) without a merge/compatibility plan for open PRs and private forks.
- **WHEN:** Planning a bulk terminology refactor across an active open-source codebase with pending pull requests and downstream private forks.
- **WHY:** Modifying ~1,500 occurrences across the tree without changing runtime semantics invalidates open PR patches and causes widespread merge conflicts for downstream fork maintainers syncing with upstream.
- **PROOF:** Salvatore Sanfilippo (`antirez`) in redis/redis#5335 reports 1,500 source-code occurrences of `slave`, warning that renaming them causes open PRs to no longer apply and creates severe problems for people maintaining private trees and merging upstream changes. ([source](https://github.com/redis/redis/issues/5335))

### `OSS-022` — licensing_and_interoperability (`PRIMARY`)
- **DON'T:** NEVER invent custom 'open-source' licenses that restrict building API-compatible software to block cloud competitors when AGPL already exists.
- **WHEN:** Open-source infrastructure vendors facing large cloud providers offering hosted versions of their software without contributing code upstream.
- **WHY:** Banning API-compatible reimplementations violates the core freedom enabling ecosystem innovation and still fails to solve brutal commercial competition from hyperscalers like Amazon, while alienating contributors.
- **PROOF:** Redis Labs' repeated custom license changes restricting cloud/API usage, which drew open-source community pushback in 'Redis Labs Changes Its Open-Source License Again' without stopping cloud competition. ([source](https://news.ycombinator.com/item?id=19221754))

### `OSS-023` — licensing_and_interoperability (`PRIMARY`)
- **DON'T:** DO NOT enact broad anti-circumvention or anti-reverse-engineering legal shields that block third-party adversarial interoperability and repair on dominant platforms.
- **WHEN:** Drafting digital copyright, anti-circumvention, or platform-security statutes governing software ecosystems.
- **WHY:** Statutory bans on reverse-engineering strip engineers of the attacker's advantage to build interoperable clients and repairs, entrenching platform monopolies that then require slow antitrust litigation or piecemeal exemptions to undo.
- **PROOF:** Critiques of Cory Doctorow's 'The Internet Con' and enshittification talk noting government-enacted anti-circumvention laws criminalized reverse-engineering until Right to Repair and the EU DMA were needed to counter Big Tech lock-in. ([source](https://news.ycombinator.com/item?id=36974082))

### `OSS-024` — maintainer_sustainability (`PRIMARY`)
- **DON'T:** DO NOT merge poorly-tested pull requests, accept ad-hoc ungeneralized feature requests, or treat unpaid issues as urgent SLAs on a solo OSS project.
- **WHEN:** Maintaining an unfunded open-source project alongside a full-time job without reliable co-maintainers.
- **WHY:** Unvetted PRs introduce regressions for existing users while poorly generalized features multiply ongoing maintenance debt; treating unpaid demands as urgent alongside day-job screen fatigue leads directly to abandonment.
- **PROOF:** Dheera's post-mortem of github.com/dheera/rosboard, where poorly-tested PRs broke users, ungeneralized feature requests piled up, no co-maintainers stepped in, and day-job politics exhaustion ended maintenance. ([source](https://news.ycombinator.com/item?id=48620462))

### `OSS-031` — platform_economics (`PRIMARY`)
- **DON'T:** NEVER build a dependent business or irreversible workflow atop an investor-backed platform's subsidized 'free goodies and open bridges' growth phase.
- **WHEN:** Integrating deeply with or building distribution reliance on a venture-funded or publicly traded platform during customer acquisition.
- **WHY:** Quarterly growth pressure forces investor-backed platforms to transition from burning cash for user goodwill into rent-seeking exploitation—raising prices, flooding ads, and closing API/interop bridges to trap value inside.
- **PROOF:** Platform lifecycle analyses in 'Platform Capitalism and the Curse of Enshittification' documenting two-stage VC growth-then-rent-extraction shifts across tech platforms. ([source](https://news.ycombinator.com/item?id=36611245))

### `OSS-034` — platform_governance (`PRIMARY`)
- **DON'T:** NEVER weight algorithmic feed promotion or trust signals on flat-fee paid verification while ignoring lack of organic audience traction.
- **WHEN:** Designing feed ranking, anti-spam, and verification tiers for user-generated content platforms.
- **WHY:** Typical heavy users post infrequently (<3 times/week) and do not pay for badges; high-volume accounts willing to pay $8/month despite failing to earn organic followers disproportionately produce low-quality content that pollutes feeds when boosted.
- **PROOF:** Analysis of Twitter's $8/month blue-tick boost in 'Platform Capitalism and the Curse of Enshittification', explaining why non-organic heavy posters degraded feed quality. ([source](https://news.ycombinator.com/item?id=36611245))

### `OSS-035` — platform_governance (`PRIMARY`)
- **DON'T:** DO NOT cross-post media carrying visible watermarks, templates, or creation-tool signatures from a competing social platform.
- **WHEN:** Distributing video or technical outreach across competing short-form social platforms.
- **WHY:** Competing platforms programmatically detect rival creation-tool signatures on cross-posted uploads and algorithmically de-emphasize them in recommendation feeds, cutting off organic discovery.
- **PROOF:** Creator report in 'The Enshittification of TikTok: Or how, platforms die' noting social networks suppress obviously cross-posted rival-platform media, prompting adoption of platform-neutral tools. ([source](https://news.ycombinator.com/item?id=35863876))

### `OSS-036` — project_governance (`PRIMARY`)
- **DON'T:** NEVER grant co-maintainer or release-signing privileges under sustained social pressure or prolonged 'helpful contributor' campaigns against an isolated maintainer.
- **WHEN:** Making commit-access or release-handoff decisions on critical OSS infrastructure maintained by a single overloaded volunteer.
- **WHY:** Patient attackers or coordinated sockpuppet personas exploit maintainer guilt and burnout over months to capture trusted release keys, bypassing atomic-patch code review defenses entirely.
- **PROOF:** The year-long 'Jia Tan' psychological operation against the xz-utils maintainer, which secured full project takeover and release control prior to backdoor insertion. ([source](https://news.ycombinator.com/item?id=40017310))

### `OSS-037` — release_branch_cherry_picks (`PRIMARY`)
- **DON'T:** Do NOT cherry-pick non-low-risk changes from `main` onto a cut PyTorch release branch (`release/2.9`) during Phase 1 stabilization without explicit "Special Dispensation" from the release managers.
- **WHEN:** Between cutting a PyTorch release branch and starting Phase 2 extended integration, stability, and performance testing on Release Candidate builds.
- **WHY:** Phase 2 RC testing relies on a stabilized release branch; merging unapproved `main` commits outside the 7 low-risk criteria injects unvetted regressions and destabilizes RC validation builds.
- **PROOF:** PyTorch [v.2.9.0] Release Tracker (pytorch/pytorch#162497) restricts Phase 1 cherry-picks to 7 bounded low-risk criteria and requires explicit "Special Dispensation" from release managers (@Camyll, @atalman, @malfet) for any other change. ([source](https://github.com/pytorch/pytorch/issues/162497))

### `OSS-048` — custom_crayon_licenses (`PRIMARY`)
- **DON'T:** NEVER draft or adopt a custom, non-legalese "crayon" software license (such as DIY prose or WTFPL-style phrasing) instead of a standard vetted license.
- **WHEN:** When choosing a license for a new software project or trying to make open-source terms simpler and friendlier for programmers.
- **WHY:** Unlike a programming language compiler that rejects ambiguous syntax, courts enforce vague legal prose by guessing intent, existing case law for standard licenses does not transfer, license proliferation forces downstream adopters to audit bespoke terms, and under contra proferentem ambiguities may be construed against the drafting author.
- **PROOF:** opensource.SE: "How can a 'crayon' license be a problem?" (+147 votes), referencing OSI co-founder Bruce Perens' crayon-license critique, WTFPL, and Artistic License 1.0 ([source](https://opensource.stackexchange.com/questions/1445/how-can-a-crayon-license-be-a-problem))

### `OSS-050` — open_core_binary_distribution (`PRIMARY`)
- **DON'T:** NEVER assume a vendor's official compiled binary is open-source licensed merely because its core repository on GitHub carries an open-source license.
- **WHEN:** When distributing, repackaging, or auditing branded products built from public OSS repos such as Visual Studio Code, Chrome, or Oracle JDK.
- **WHY:** Vendors clone the open-source codebase and overlay proprietary configuration (such as VS Code's product.json swapping telemetry, Gallery endpoints, and branding), then ship the official binary under a restrictive custom EULA reserving all other rights and enforcing technical limitations.
- **PROOF:** opensource.SE: "Is Microsoft VS Code really open source?" (+71 votes), citing Visual Studio Code FAQ and GitHub issue #60 on product.json proprietary builds ([source](https://opensource.stackexchange.com/questions/4288/is-microsoft-vs-code-really-open-source))

### `OSS-051` — source_available_commercial_restrictions (`PRIMARY`)
- **DON'T:** DO NOT expect enterprise adoption or clear commercial boundaries when releasing a library under a non-commercial source-available license like the Commons Clause.
- **WHEN:** When attempting to allow closed-source or internal use while blocking commercial resale of a dynamically linked library or tool.
- **WHY:** Large corporations refuse non-OSI/non-FSF licenses to avoid contaminating commercial products with unexpected restrictions, while ambiguous thresholds (such as Commons Clause's "does not add value" and "consists in substance" language) remain legally untested in court.
- **PROOF:** opensource.SE: "Open-source license to prevent commercial use?" (+24 votes), analyzing Commons Clause FAQ ambiguities and corporate legal adoption barriers ([source](https://opensource.stackexchange.com/questions/4875/open-source-license-to-prevent-commercial-use))

### `OSS-052` — relicensing_contributor_rights (`PRIMARY`)
- **DON'T:** DO NOT assume you can relicense a copyleft codebase to a permissive license by simply deleting or rewriting contributions from non-consenting developers.
- **WHEN:** When attempting to relicense a multi-contributor repository where past contributors added code or even pure code deletions ("negative code").
- **WHY:** Software copyright does not behave like independent "painted bricks" that can be plucked out; copyright operates like overlapping "tarpaulins" recording every contributor who modified the work, so even pure deletions shape the resulting work under the copyleft tarp and leave those contributors' consent required for relicensing.
- **PROOF:** opensource.SE: "Can there be a copyright on negative code?" (+46 votes), citing a practising copyright barrister's bricks-vs-tarpaulins legal model ([source](https://opensource.stackexchange.com/questions/10141/can-there-be-a-copyright-on-negative-code))

### `OSS-055` — platform_tos_license_overrides (`PRIMARY`)
- **DON'T:** DO NOT assume a profile-page or snippet-level license notice overrides a hosting platform's Terms of Service contribution license.
- **WHEN:** When posting code to Q&A or social coding platforms (like Stack Exchange) whose Terms of Service mandate a default license such as CC BY-SA.
- **WHY:** If the platform ToS transfers copyright or grants an exclusive license, any alternate grant is void; if the ToS grants a perpetual, irrevocable non-exclusive license (as on Stack Exchange), your alternative license merely creates dual-licensing—meaning any downstream user can legally ignore your override and still take the snippet under the platform's CC BY-SA terms.
- **PROOF:** opensource.SE: "Can I 'Override' a licensing policy?" (+33 votes), examining Stack Exchange Terms of Service irrevocable CC-BY-SA non-exclusive grant ([source](https://opensource.stackexchange.com/questions/504/can-i-override-a-licensing-policy))

### `OSS-058` — ai_training_license_clauses (`PRIMARY`)
- **DON'T:** DO NOT rely on appending an explicit "no AI training" restriction to an MIT-style software license to legally block model training on public code.
- **WHEN:** When publishing code publicly and attempting to use copyright license clauses to prohibit AI companies from training models on the repository.
- **WHY:** Copyright licenses only govern acts that infringe copyright; if trained AI weights constitute derivative works, existing licenses already restrict unauthorized copying/redistribution, whereas if training is ruled fair use, an anti-AI license prohibition has no legal force to stop it.
- **PROOF:** opensource.SE: "Is there a license like MIT that explicitly forbids the use of AI?" (+39 votes), analyzing the derivative-work vs fair-use enforcement dilemma ([source](https://opensource.stackexchange.com/questions/13920/is-there-a-license-like-mit-that-explicitly-forbids-the-use-of-ai))

### `OSS-059` — anti_copyleft_license_clauses (`PRIMARY`)
- **DON'T:** DO NOT add an "anti-copyleft" clause to a permissive license in an attempt to allow proprietary derivatives while banning GPL forks.
- **WHEN:** When trying to publish developer-friendly open-source software that allows closed-source commercialization while preventing copyleft forks.
- **WHY:** Wording designed to block copyleft relicensing also breaks compatibility with every other open-source license and disqualifies the text as an open-source license—isolating your codebase so it can only be combined with closed-source products or projects using that exact bespoke license.
- **PROOF:** opensource.SE: "Is there a generally accepted 'anti-copyleft' clause or license?" (+39 votes), explaining why anti-copyleft exclusions destroy MIT/Apache-2 compatibility ([source](https://opensource.stackexchange.com/questions/6234/is-there-a-generally-accepted-anti-copyleft-clause-or-license))

### `OSS-062` — mpl2_source_distribution_fees (`PRIMARY`)
- **DON'T:** NEVER charge an extra fee for source code when distributing or selling binaries licensed under MPL-2.0.
- **WHEN:** When distributing or selling compiled software binaries covered by the Mozilla Public License 2.0.
- **WHY:** MPL-2.0 permits selling binaries for money, but its terms prohibit charging extra for the corresponding source code, invalidating paid source-access tiers or separate source fees.
- **PROOF:** Open Source StackExchange discussion "Pros and Cons of using MPL-2.0 license?" on commercial binary distribution versus source-code pricing under MPL-2.0. ([source](https://opensource.stackexchange.com/questions/8831/pros-and-cons-of-using-mpl-2-0-license))

### `OSS-063` — weak_copyleft_commercial_model (`PRIMARY`)
- **DON'T:** DO NOT build a revenue model around selling standalone copies of a library released under MPL-2.0.
- **WHEN:** When commercializing a software library or project distributed under the weak-copyleft MPL-2.0 license.
- **WHY:** MPL-2.0 grants every downstream user the right to redistribute the library further, enabling third parties to legally re-share copies and collapsing paid per-copy sales economics.
- **PROOF:** Open Source StackExchange discussion "Pros and Cons of using MPL-2.0 license?" explaining why selling copies of MPL-2.0 software fails economically. ([source](https://opensource.stackexchange.com/questions/8831/pros-and-cons-of-using-mpl-2-0-license))

### `OSS-064` — mpl2_secondary_license_flag (`PRIMARY`)
- **DON'T:** NEVER mark your MPL-2.0 project as "Incompatible with Secondary Licenses" if GPL, LGPL, or AGPL projects must integrate it.
- **WHEN:** When selecting MPL-2.0 metadata and compatibility clauses for a library intended for downstream GPL-family consumers.
- **WHY:** GPL, LGPL, and AGPL require the entire application to be distributed under GPL terms; disabling MPL-2.0's built-in secondary-license exception destroys the GPL compatibility bridge and blocks combined distribution.
- **PROOF:** Open Source StackExchange analysis in "Pros and Cons of using MPL-2.0 license?" detailing the MPL-2.0 Secondary Licenses exception and its author opt-out flag. ([source](https://opensource.stackexchange.com/questions/8831/pros-and-cons-of-using-mpl-2-0-license))

### `OSS-065` — license_compatibility_dependencies (`PRIMARY`)
- **DON'T:** NEVER combine an upstream MPL-2.0 dependency marked "Incompatible with Secondary Licenses" with GPL, LGPL, or AGPL dependencies.
- **WHEN:** When assembling an application that depends on both MPL-2.0 code with secondary licenses disabled and GPL-family libraries.
- **WHY:** Because the upstream author explicitly disabled the MPL-2.0 exception for distribution under GPL terms, no single license can satisfy both the MPL-2.0 restriction and GPL's whole-application copyleft mandate.
- **PROOF:** Open Source StackExchange answer to "Pros and Cons of using MPL-2.0 license?" warning against combining GPL-family licenses with MPL-2.0 code marked "Incompatible with Secondary Licenses". ([source](https://opensource.stackexchange.com/questions/8831/pros-and-cons-of-using-mpl-2-0-license))

### `OSS-066` — mpl13_gpl_incompatibility (`PRIMARY`)
- **DON'T:** DO NOT mix legacy MPL-1.3 licensed dependencies into an application that also depends on GPL, LGPL, or AGPL code.
- **WHEN:** When auditing or retaining legacy MPL-1.3 dependencies in a codebase that incorporates GPL, LGPL, or AGPL components.
- **WHY:** Unlike default MPL-2.0, MPL-1.3 lacks the special exception permitting distribution under GPL terms, creating an unresolvable legal conflict with GPL's requirement that the entire application be distributed under GPL.
- **PROOF:** Open Source StackExchange answer to "Pros and Cons of using MPL-2.0 license?" highlighting MPL-1.3 incompatibility with GPL-family licenses. ([source](https://opensource.stackexchange.com/questions/8831/pros-and-cons-of-using-mpl-2-0-license))

### `OSS-067` — gpl_dependency_viral_override (`PRIMARY`)
- **DON'T:** NEVER license your own application code under MPL-2.0 while assuming its weak copyleft protects you from GPL terms on GPL dependencies.
- **WHEN:** When choosing a license for a new application whose dependency graph already includes GPL-licensed libraries.
- **WHY:** GPL licenses require the entire application to be distributed under GPL terms, overriding MPL-2.0's weaker copyleft expectations and practically forcing the project's own code onto GPL terms.
- **PROOF:** Open Source StackExchange guidance in "Pros and Cons of using MPL-2.0 license?" advising developers who depend on GPL code to adopt the GPL for their own code. ([source](https://opensource.stackexchange.com/questions/8831/pros-and-cons-of-using-mpl-2-0-license))

### `OSS-068` — mpl2_relicensing_restriction (`PRIMARY`)
- **DON'T:** NEVER redistribute MPL-2.0 licensed code under different license terms unless the MPL-2.0 Secondary Licenses exception for GPL-family licenses applies.
- **WHEN:** When incorporating or redistributing MPL-2.0 source or modules inside a project released under a different license.
- **WHY:** Because MPL-2.0 is a copyleft license, redistributors are prohibited in principle from distributing MPL-2.0 code under different terms except through the explicit Secondary Licenses exception for GPL, LGPL, and AGPL.
- **PROOF:** Open Source StackExchange explanation in "Pros and Cons of using MPL-2.0 license?" on MPL-2.0 copyleft redistribution rules and the GPL-family exception. ([source](https://opensource.stackexchange.com/questions/8831/pros-and-cons-of-using-mpl-2-0-license))

### `OSS-069` — upstream_vs_edition_licensing (`PRIMARY`)
- **DON'T:** NEVER assume a vendor-branded "Community Edition" installer ships pure open-source software just because its upstream base project uses Apache 2.0.
- **WHEN:** When evaluating downstream vendor "Community Edition" packages assembled atop permissive open-source upstream cores like Moby.
- **WHY:** Vendors assemble Community Editions from open-source cores alongside non-open-source components, and product download pages may omit upstream open-source references while linking proprietary terms and conditions.
- **PROOF:** Open Source StackExchange Q&A "Is Docker still free and open source?" contrasting the Apache-2.0 Moby upstream project with Docker Community Edition distributions. ([source](https://opensource.stackexchange.com/questions/5436/is-docker-still-free-and-open-source))

### `OSS-070` — cross_platform_edition_drift (`PRIMARY`)
- **DON'T:** DO NOT extrapolate an open-source compliance clearance from a Linux distro package to the macOS or Windows edition of the same product.
- **WHEN:** When approving cross-platform vendor editions across open Linux distributions (Debian, Ubuntu, Fedora) and proprietary operating systems (macOS, Windows).
- **WHY:** Vendors may let the openness of the underlying host infrastructure dictate package composition, keeping community Linux distro builds purely open source while incorporating non-open-source components on Mac and Windows.
- **PROOF:** Open Source StackExchange answer in "Is Docker still free and open source?" distinguishing fully open Docker editions on Debian, Ubuntu, and Fedora from Docker for Mac and Windows. ([source](https://opensource.stackexchange.com/questions/5436/is-docker-still-free-and-open-source))

### `OSS-071` — install_channel_compliance_trap (`PRIMARY`)
- **DON'T:** NEVER follow a vendor's default Community Edition installation guide in a strict-FOSS environment without verifying the linked license terms and target-OS bundle.
- **WHEN:** When provisioning developer workstations or infrastructure under policies requiring strictly free and open-source software.
- **WHY:** Official install guides can omit upstream FOSS project attribution and direct users under proprietary-looking Terms and Conditions to platform installers that bundle non-open-source components.
- **PROOF:** Open Source StackExchange report in "Is Docker still free and open source?" where Docker CE install instructions omitted Moby and linked proprietary-looking terms and conditions. ([source](https://opensource.stackexchange.com/questions/5436/is-docker-still-free-and-open-source))

### `OSS-072` — oss_dependency_curation (`PRIMARY`)
- **DON'T:** DO NOT adopt GitHub repositories written to "scratch an itch" into production without vetting maintenance and hygiene.
- **WHEN:** When selecting third-party open-source packages from GitHub or registries to save development time.
- **WHY:** Single-purpose repositories published without long-term maintenance or security hygiene often gain accidental adoption; downstream teams inherit unmaintained code with no security triage or lifecycle support.
- **PROOF:** David Nalley (former ASF President, AWS Open Source Strategy) on ProdSec Decoded noting developers routinely pull GitHub code built to scratch an individual itch that was never intended for widespread use, creating uncurated exposure. ([source](https://www.youtube.com/watch?v=3HeYgrpKoX8))

### `OSS-073` — oss_vulnerability_lifecycle_governance (`PRIMARY`)
- **DON'T:** NEVER assume an upstream security patch eliminates exposure without tracking and upgrading your Maven Central or npm dependency versions.
- **WHEN:** When consuming open-source libraries from public package repositories after a critical CVE patch is released.
- **WHY:** Fast upstream remediation does not update downstream build pipelines automatically; lacking dependency state governance leaves systems pulling and deploying known-vulnerable versions for months after a fix ships.
- **PROOF:** David Nalley on ProdSec Decoded citing Log4Shell: Log4j maintainers published the patch in ~10 days, yet months later 30% of all Log4j downloads from Maven Central were still for vulnerable versions. ([source](https://www.youtube.com/watch?v=3HeYgrpKoX8))

### `OSS-074` — oss_dependency_abandonment_monitoring (`PRIMARY`)
- **DON'T:** DO NOT leave third-party open-source dependencies unmonitored after integration without checking whether upstream maintainers have abandoned them.
- **WHEN:** When operating long-lived production codebases that rely on external open-source packages integrated months or years earlier.
- **WHY:** Without continuous inventory tracking, a project can silently lose active maintainers while staying embedded in production builds, leaving future vulnerabilities unpatched and forcing emergency migrations.
- **PROOF:** David Nalley on ProdSec Decoded explaining that industry dependency governance fails both on unpatched CVEs and on failing to notice when integrated dependencies have been abandoned with nobody paying attention. ([source](https://www.youtube.com/watch?v=3HeYgrpKoX8))

### `OSS-075` — oss_dependency_sprawl_attack_surface (`PRIMARY`)
- **DON'T:** DO NOT accumulate hundreds or 1,200+ open-source dependencies without governance tooling sized to manage that external attack surface.
- **WHEN:** When scaling software projects that rapidly add external libraries across transitive dependency trees.
- **WHY:** Dependency management and vulnerability remediation complexity grows faster than first-party code complexity, turning a 1,200-dependency footprint into an uncurated attack surface teams cannot track or patch.
- **PROOF:** David Nalley on ProdSec Decoded highlighting codebases carrying 1,200 open-source dependencies where managing the dependency attack surface is far more complex than the proprietary code written in-house. ([source](https://www.youtube.com/watch?v=3HeYgrpKoX8))

### `OSS-076` — oss_maintainer_threat_modeling (`PRIMARY`)
- **DON'T:** DO NOT assume an open-source project's threat model is limited to its intended use case when distributing via Linux distros, Maven Central, or npm.
- **WHEN:** When maintaining open-source libraries published through Linux distributions or public package registries like Maven Central and npm.
- **WHY:** Because maintainers do not control downstream distribution channels, their code gets repurposed into safety-critical or embedded hardware (e.g., medical devices and appliances), exposing the library to attack surfaces the authors never modeled.
- **PROOF:** David Nalley on ProdSec Decoded recounting how Log4Shell revealed Log4j running inside phlebotomy machines and refrigerators—hardware contexts the authors never anticipated because distribution occurred through external package ecosystems. ([source](https://www.youtube.com/watch?v=3HeYgrpKoX8))

### `OSS-077` — oss_downstream_consumer_responsibility (`PRIMARY`)
- **DON'T:** NEVER rely on open-source authors to know about or secure your downstream deployment when embedding libraries without a commercial contract.
- **WHEN:** When integrating uncontracted open-source components into commercial software, appliances, or critical infrastructure.
- **WHY:** Upstream authors lack any registry of downstream consumers or operational contexts; expecting them to anticipate your environment's risk profile creates an unowned security gap that only consumer-side curation can close.
- **PROOF:** David Nalley on ProdSec Decoded contrasting commercial software with open source: there is no permission step or contractual relationship, and authors have zero visibility into who consumes their package or why. ([source](https://www.youtube.com/watch?v=3HeYgrpKoX8))

### `OSS-078` — ai_vibe_coding_sdlc_governance (`PRIMARY`)
- **DON'T:** DO NOT ship "yolo mode" vibe-coded AI output past one- or two-prompt prototypes without upfront design and lifecycle controls for agentic work.
- **WHEN:** When moving AI-assisted or parallel agentic coding workflows from quick hackathon prototypes into sustained software engineering.
- **WHY:** Speedy generation of quasi-useful artifacts masks missing architecture and security design; carrying unreviewed prompt-generated code into production breaks traditional transactional code review and lifecycle trust assumptions.
- **PROOF:** David Nalley on ProdSec Decoded warning about "yolo mode" vibe coding: single-prompt generation produces quasi-useful games like Pong easily, but scaling past novel demos fails without upfront goal definition and adapted SDLC governance. ([source](https://www.youtube.com/watch?v=3HeYgrpKoX8))

### `OSS-014` — community_moderation (`ENCYC`)
- **DON'T:** DO NOT expose a norm-governed community to continuous, unthrottled mass onboarding via commercial gateways while relying solely on informal peer self-moderation.
- **WHEN:** When transitioning a forum previously adapted to periodic, bounded cohorts (such as annual September university student intakes) to continuous mass-market access.
- **WHY:** Periodic cohorts leave time to acculturate newcomers, whereas a constant flood of inexperienced users swamps existing forum culture and overwhelms the community's capacity to self-moderate and enforce norms.
- **PROOF:** 1993–1994 Usenet 'Eternal September' triggered by commercial ISP access and AOL's March 1994 Usenet gateway. ([source](https://en.wikipedia.org/wiki/Eternal_September))

### `OSS-020` — licensing_and_business_models (`ENCYC`)
- **DON'T:** DO NOT market an open-core product—combining a feature-limited FOSS core with paid proprietary add-ons—as pure open-source software.
- **WHEN:** When a for-profit company supports an open-source core while gating full capabilities behind commercial proprietary versions or add-ons.
- **WHY:** Many developers reject the open-core model as failing to qualify as true open-source software, triggering community controversy and credibility friction over proprietary gating.
- **PROOF:** Sustained developer community controversy over the open-core monetization model (coined by Andrew Lampitt in 2008). ([source](https://en.wikipedia.org/wiki/Open-core_model))

### `OSS-021` — licensing_and_interoperability (`ENCYC`)
- **DON'T:** DO NOT engineer proprietary switching costs and lock-in barriers that prevent customers from migrating to competing vendors.
- **WHEN:** Designing commercial software APIs, data formats, or dominant platform ecosystems.
- **WHY:** Proprietary lock-in destroys the system's ability to defer decisions or adapt to unforeseen events via open standards, and switching costs that create barriers to market entry invite antitrust enforcement against a monopoly.
- **PROOF:** Economic and legal pattern documented in 'Vendor lock-in' (Wikipedia), where excessive switching costs erode system adaptability and trigger monopoly antitrust enforcement. ([source](https://en.wikipedia.org/wiki/Vendor_lock-in))

### `OSS-025` — open_source_maintenance (`ENCYC`)
- **DON'T:** DO NOT allow any single engineer to maintain critical system components in an undocumented, unshared, encrypted, obfuscated, or unpublished state.
- **WHEN:** In software projects where specific technical contributors build or control components essential to ongoing advancement.
- **WHY:** Unlike financial or managerial executives who are replaceable at an insurable cost, losing a key and irreplaceable technical expert effectively destroys access to unshared or undocumented critical components, stalling the project.
- **PROOF:** Software engineering bus factor (lottery/truck/circus factor) project stalls caused by key-person code that was never shared or documented. ([source](https://en.wikipedia.org/wiki/Bus_factor))

### `OSS-026` — open_source_maintenance (`ENCYC`)
- **DON'T:** DO NOT maintain an external software fork while assuming long-term behavioral compatibility with the original upstream codebase.
- **WHEN:** When copying a codebase into a separate repository outside the original project and applying independent modifications.
- **WHY:** Software built from a fork initially behaves identically to the original, but cumulative independent source-code edits stored separately cause steadily increasing behavioral divergence over time.
- **PROOF:** Software development fork divergence mechanics in detached external repositories. ([source](https://en.wikipedia.org/wiki/Fork_%28software_development%29))

### `OSS-027` — open_standards_and_platforms (`ENCYC`)
- **DON'T:** DO NOT depend on a dominant incumbent's proprietary extensions layered atop a widely used open standard.
- **WHEN:** When a large commercial vendor enters an open-standard product category and ships implementations containing proprietary capabilities.
- **WHY:** The vendor embraces the open standard for market entry, extends it with proprietary deviations, and exploits the resulting incompatibilities to strongly disadvantage and extinguish standard-compliant competitors.
- **PROOF:** U.S. Department of Justice findings on Microsoft's internal 'Embrace, extend, and extinguish' (EEE) strategy. ([source](https://en.wikipedia.org/wiki/Embrace%2C_extend%2C_and_extinguish))

### `OSS-028` — package_registry_governance (`ENCYC`)
- **DON'T:** NEVER allow package authors to unpublish public registry packages once 24 hours have elapsed after publication and at least one other project depends on them.
- **WHEN:** When operating a shared modular package registry (such as npm) where downstream frameworks and production builds resolve transitive dependencies.
- **WHY:** Unilateral removal of even a tiny upstream leaf package immediately breaks builds and installs across thousands of downstream projects, enabling protest self-sabotage and supply-chain disruption until operators manually intervene.
- **PROOF:** March 22, 2016 npm left-pad incident (Azer Koçulu's deletion broke builds for Babel, React, Facebook, PayPal, Netflix, and Spotify, forcing manual restoration and npm's >24-hour / dependent-check unpublish lock). ([source](https://en.wikipedia.org/wiki/Npm_left-pad_incident))

### `OSS-029` — package_registry_governance (`ENCYC`)
- **DON'T:** DO NOT transfer a contested package name to a corporate claimant without mitigating the blast radius of retaliatory unpublishing across the original maintainer's other packages.
- **WHEN:** When package registry operators arbitrate a naming or trademark dispute between an individual maintainer and a company over an existing package.
- **WHY:** Stripping a maintainer's package namespace in favor of a corporation can provoke the author into deleting all unrelated packages they maintain in protest, cascading breakage into major frameworks and corporate builds.
- **PROOF:** 2016 npm, Inc. grant of the 'kik' package name to Kik Messenger, triggering Azer Koçulu's deletion of all his packages including left-pad. ([source](https://en.wikipedia.org/wiki/Npm_left-pad_incident))

### `OSS-030` — platform_economics (`ENCYC`)
- **DON'T:** DO NOT conflate supply-side economies of scale with demand-side network effects when modeling platform competitiveness or pricing.
- **WHEN:** In information, communication, and two-sided ecosystems where user utility depends on compatible users or interdependent groups (e.g., hardware and compatible software).
- **WHY:** Economies of scale merely lower average unit production cost, whereas direct and cross-group network effects raise user utility and willingness to pay via total and marginal adoption—causing incompatible entrants to lose value even with lower production costs.
- **PROOF:** Economic distinction between manufacturing economies of scale and direct/indirect network externalities (Twitter, Wikipedia, MSN/AIM/QQ, and hardware-software ecosystems). ([source](https://en.wikipedia.org/wiki/Network_effect))

### `OSS-032` — platform_governance (`ENCYC`)
- **DON'T:** DO NOT lock critical workflows or customer relationships into a two-sided online platform based on its launch-phase user quality.
- **WHEN:** In two-sided online platforms operated for shareholder profit once both end-users and business customers are captured.
- **WHY:** Platforms initially offer high quality to attract users, then degrade user offerings to favor business customers, and ultimately degrade service to both users and business customers to maximize short-term shareholder profits.
- **PROOF:** Cory Doctorow's enshittification / platform decay progression (2022; American Dialect Society 2023 Word of the Year, Macquarie Dictionary 2024). ([source](https://en.wikipedia.org/wiki/Enshittification))

### `OSS-033` — platform_governance (`ENCYC`)
- **DON'T:** DO NOT rely on uncurated algorithmic feed volume or automated web traffic as signals of genuine human community demand.
- **WHEN:** In post-2020s online platforms exposed to public LLM chatbots, generative image tools, and automated personal AI agents.
- **WHY:** Generative tools flood algorithmic feeds with low-quality AI slop while personal AI agents outsource human browsing, creating a 'zombie internet' loop where automated agents both produce and consume content, drowning out human-authored contributions.
- **PROOF:** 2020s generative AI bot surge and 'zombie internet' automated-creation/consumption cycle documented under Dead Internet Theory. ([source](https://en.wikipedia.org/wiki/Dead_internet_theory))

### `OSS-038` — supply_chain_security (`ENCYC`)
- **DON'T:** DO NOT ship unvetted upstream utility releases straight into production Linux distributions, bypassing development-branch staging and rebuild readiness.
- **WHEN:** When packaging ubiquitous userland dependencies across Linux distributions ahead of production rollout.
- **WHY:** Extreme-severity obfuscated backdoors (CVSS 10.0) land in upstream release tarballs first; staging them in development versions provides the window needed to detect the implant and rebuild distribution packages before production exposure.
- **PROOF:** 2024 XZ Utils CVE-2024-3094 containment: versions 5.6.0–5.6.1 hit major distribution development branches prior to widespread production deployment, allowing maintainers to rebuild packages and ship 5.6.2 on 29 May 2024. ([source](https://en.wikipedia.org/wiki/XZ_Utils_backdoor))

## Tier B — Behavioral, Cognitive & Social Mechanics (8)

### `OSS-042` — maintainer_sustainability (`PRIMARY`)
- **DON'T:** DO NOT dismiss concrete institutional exploitation or abusive user conduct toward maintainers as generic 'FOSS burnout.'
- **WHEN:** Addressing maintainer distress, public callouts, or project abandonment caused by demanding users or corporate free-riders.
- **WHY:** Labeling external mistreatment as personal 'burnout' depersonalizes unethical behavior by specific actors, diffuses responsibility to no one, reframes rational objections as emotional fragility, and halts corrective action.
- **PROOF:** Maintainer critique in 'Burnout is real for open source maintainers' detailing how 'FOSS burnout' rhetoric shuts down structural reform and invalidates logical callouts. ([source](https://news.ycombinator.com/item?id=48620462))

### `OSS-043` — platform_critique_and_advocacy (`PRIMARY`)
- **DON'T:** NEVER publish a technical platform critique claiming missing features or mandatory app installs without verifying web-app parity and filter menus.
- **WHEN:** Writing public essays, bug critiques, or policy arguments analyzing software UX degradation in consumer or civic apps.
- **WHY:** Getting basic verifiable product facts wrong—such as missing a web client or an advanced-filter toggle—instantly discredits the author with knowledgeable readers and sinks any valid structural critique underneath.
- **PROOF:** HN critique of 'The Coming Enshittification of Public Libraries', where false claims that Libby lacked a web app and 'deep search'/'notify me' controls destroyed the author's credibility. ([source](https://news.ycombinator.com/item?id=36998643))

### `OSS-044` — platform_critique_and_advocacy (`PRIMARY`)
- **DON'T:** DO NOT wage loud, repetitive public FUD campaigns against a fast-growing consumer app while it remains freely downloadable in major app stores.
- **WHEN:** Incumbents or critics running high-visibility fear/uncertainty/doubt campaigns against a rising consumer platform without distribution bans.
- **WHY:** Relentless negative publicity acts as free awareness marketing that introduces unexposed users to the app, driving curiosity installs and lifting its app-store chart rankings.
- **PROOF:** Sensor Tower rankings cited in 'The Enshittification of TikTok: Or how, platforms die' showing TikTok reaching #2 most downloaded on Android and #2 top grossing on iOS amid intense establishment FUD. ([source](https://news.ycombinator.com/item?id=35863876))

### `OSS-045` — platform_governance (`PRIMARY`)
- **DON'T:** DO NOT force philosophically pure, DRM-free alternatives onto general-public services when those alternatives lack UX parity and require users to troubleshoot licensing.
- **WHEN:** Selecting or advocating software platforms for broad-public institutions such as public libraries.
- **WHY:** Non-technical patrons judge services solely on reliable multi-device access and cannot be educated into tolerating broken workflows; deploying inferior alternatives alienates users and triggers immediate rollback pressure.
- **PROOF:** Librarian testimony in 'The Coming Enshittification of Public Libraries' explaining why libraries keep Libby/OverDrive despite philosophical critiques: patrons expect seamless multi-device reading without navigating inferior alternatives. ([source](https://news.ycombinator.com/item?id=36998643))

### `OSS-046` — platform_governance (`PRIMARY`)
- **DON'T:** DO NOT continually ship disruptive features out of fear of 'becoming stale' once a platform has reached its mature core feature set.
- **WHEN:** Managing a niche-leading platform after high-value low-hanging features are complete and the product has become the status quo.
- **WHY:** Overcompensating against perceived stagnation pushes bloated or vision-breaking changes that alienate loyal users who valued stability, accelerating defection to simpler clones.
- **PROOF:** Platform lifecycle model in 'The Enshittification of TikTok: Or how, platforms die', tracing user alienation to post-maturity feature overcompensation. ([source](https://news.ycombinator.com/item?id=35863876))

### `OSS-039` — community_governance (`ENCYC`)
- **DON'T:** DO NOT allow technical design reviews to allocate unbudgeted discussion time to low-complexity peripheral details alongside complex core architecture.
- **WHEN:** In engineering committees, BSD/OSS mailing lists, or design reviews evaluating both complex high-stakes architecture and trivial, easy-to-grasp items.
- **WHY:** Participants avoid difficult core designs they struggle to evaluate and spend disproportionate time debating trivial issues everyone understands (such as bicycle shed materials), leaving the far more important core design neglected.
- **PROOF:** C. Northcote Parkinson's 1957 Law of Triviality (nuclear power plant vs. staff bicycle shed) and Poul-Henning Kamp's 1999 BSD 'bike-shedding' observation. ([source](https://en.wikipedia.org/wiki/Law_of_triviality))

### `OSS-040` — community_moderation (`ENCYC`)
- **DON'T:** DO NOT create or operate undisclosed false accounts posing as independent users to praise yourself, sway public opinion, or evade community blocks.
- **WHEN:** In online communities, forums, or governance discussions where consensus and moderation sanctions rely on distinct participant identities.
- **WHY:** Unlike disclosed 'alt' pseudonyms, sock puppets dishonestly pretend to be independent from the primary account to manufacture support, manipulate perceptions, and bypass bans, undermining community integrity.
- **PROOF:** Deceptive sock puppet manipulation and restriction-evasion documented across online forums and communities. ([source](https://en.wikipedia.org/wiki/Sock_puppet_account))

### `OSS-041` — community_moderation (`ENCYC`)
- **DON'T:** DO NOT engage emotionally or treat insincere, inflammatory, off-topic provocation as good-faith discourse in public community threads.
- **WHEN:** In online forums, chat rooms, or comment threads targeted by deliberately offensive, digressive, or insincere messages.
- **WHY:** Trolling uses tactical aggression specifically to incite emotional responses, disrupt rival activities, manipulate perceptions, and inflict psychological harm rather than resolve substantive issues.
- **PROOF:** Documented online trolling and harassment mechanics (including Courier-Mail / Today Show tribute-site defacement cases). ([source](https://en.wikipedia.org/wiki/Trolling))
