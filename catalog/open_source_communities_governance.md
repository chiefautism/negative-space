# Open Source, Communities & Platform Governance — Negative-Space Constraints (`46` verified)

> Maintainer burnout, XZ-style social engineering, license wars, bus factor & platform decay  
> **Compressed constraints:** `46` | **Back to:** [README.md](../README.md)

## Tier S — Hard Laws, Proofs, Filings, Recalls, Exploits & Precedents (12)

### `OSS-001` — build_systems_and_bootstrapping
- **DON'T:** NEVER introduce circular build-time dependencies between fundamental bootstrap/configuration tools and the low-level utilities they configure.
- **WHEN (Context/Regime):** Designing OS bootstrap toolchains, build-configuration generators, and core package dependency graphs.
- **WHY IT BREAKS:** Circular build loops prevent clean from-source bootstrapping of minimal environments, forcing downstream packagers to rely on pre-generated opaque tarballs and prebuilt binaries where supply-chain implants hide.
- **PROOF:** The xz/autoconf circular dependency exposed in 'NixOS and reproducible builds could have detected the xz backdoor', where autoconf depended on xz while xz required autoconf to build configure. ([source](https://news.ycombinator.com/item?id=43448075))

### `OSS-002` — licensing_and_legal
- **DON'T:** DO NOT fork or independently modify proprietary software codebases outside the original repository without explicit copyright permission.
- **WHEN (Context/Regime):** When copying a proprietary codebase (such as historical proprietary Unix) into a separate repository rather than free and open-source software.
- **WHY IT BREAKS:** While FOSS by definition grants permission to fork without consent, copyright law prohibits forking proprietary software without explicit authorization from the rights holder.
- **PROOF:** Copyright prohibition on unauthorized forking of proprietary Unix software. ([source](https://en.wikipedia.org/wiki/Fork_%28software_development%29))

### `OSS-003` — licensing_and_legal
- **DON'T:** DO NOT adopt source-available software under a noncompete license assuming source-code visibility grants open-source freedom.
- **WHEN (Context/Regime):** When evaluating software whose license permits viewing or modifying source code but modifies an open-source template to prohibit competing with the developer.
- **WHY IT BREAKS:** Anti-competitive restrictions convert the license into closed-source software that blocks competitive deployment and creates vendor lock-in, steering commercial users into negotiating a separate proprietary agreement with the developer.
- **PROOF:** Vendor lock-in mechanics of closed-source noncompete source-available licenses. ([source](https://en.wikipedia.org/wiki/Source-available_software))

### `OSS-004` — specification_governance_bus_factor
- **DON'T:** Do not rely on the `proxy-wasm` GitHub organization (`proxy-wasm/spec`) as an actively maintained upstream specification for cross-proxy Wasm ABI compatibility.
- **WHEN (Context/Regime):** When selecting a Proxy-Wasm SDK or verifying ABI spec compliance (`v0.1.0` vs `v0.2.1`) for Envoy Wasm extensions.
- **WHY IT BREAKS:** The `proxy-wasm` org has collapsed to a single member with an empty `abi-versions` directory and stalled spec PRs, forcing extension authors to depend on third-party SDKs (such as Tetrate's Go SDK) whose ABI assumptions are not backed by an authoritative upstream spec.
- **PROOF:** GitHub issue envoyproxy/envoy#35420 documents that `proxy-wasm/spec/tree/main/abi-versions` is empty, `proxy-wasm/spec` PR #42 for `v0.2.1` sat unmerged for nearly a year, `proxy-wasm` has only one org member (`lizan`), and working implementations rely on external SDKs like `tetratelabs/proxy-wasm-go-sdk`. ([source](https://github.com/envoyproxy/envoy/issues/35420))

### `OSS-005` — supply_chain_security
- **DON'T:** DO NOT treat multi-year contributor tenure in a foundational system utility as assurance against deliberate, obfuscated backdoor insertion.
- **WHEN (Context/Regime):** When integrating upstream releases of core compression or system libraries (such as XZ Utils) linked into network-facing utilities like OpenSSH.
- **WHY IT BREAKS:** A patient adversary running a multi-year campaign ('Jia Tan') can embed a highly obfuscated exploit into routine releases, giving anyone holding a specific private key remote code execution through OpenSSH (CVSS 10.0).
- **PROOF:** CVE-2024-3094 XZ Utils backdoor in versions 5.6.0 and 5.6.1 introduced in February 2024 by 'Jia Tan' and discovered on 29 March 2024 by Andres Freund. ([source](https://en.wikipedia.org/wiki/XZ_Utils_backdoor))

### `OSS-006` — supply_chain_security
- **DON'T:** NEVER tolerate prebuilt binary blobs, runtime IFUNC call rewriting, disabled sanitizers, or incomprehensible build scripts in critical system libraries.
- **WHEN (Context/Regime):** Maintaining or auditing foundational C/system libraries (compression, crypto, auth) packaged by Linux distributions.
- **WHY IT BREAKS:** Binary blobs evade source diff inspection, IFUNC rewriting hijacks control flow into arbitrary code during dynamic linking, disabled sanitizers silence memory/UB checks, and opaque build scripts conceal payload assembly.
- **PROOF:** The XZ Utils (liblzma) sshd RCE backdoor, which combined opaque binary test blobs, runtime IFUNC symbol hijacking, disabled sanitizers, and obfuscated build scripts. ([source](https://news.ycombinator.com/item?id=39877267))

### `OSS-007` — supply_chain_security
- **DON'T:** DO NOT allow dynamically linked libraries to share writable cross-boundary GOT/IFUNC tables or execute arbitrary imperative code in IFUNC resolvers.
- **WHEN (Context/Regime):** Designing dynamic-linker relocation mechanisms (ELF GOT / IFUNC) and shared-library isolation boundaries.
- **WHY IT BREAKS:** Imperative IFUNC resolvers with cross-library write access let a transitive, never-explicitly-called dependency execute arbitrary code at load time and overwrite function pointers belonging to unrelated security-critical targets like sshd.
- **PROOF:** Analysis of the XZ Utils backdoor using IFUNC resolvers to patch OpenSSH's RSA_public_decrypt GOT entry across library boundaries, prompting proposals for per-library read-only GOTs and declarative IFUNC. ([source](https://news.ycombinator.com/item?id=40017310))

### `OSS-008` — supply_chain_security
- **DON'T:** DO NOT assume a privileged daemon is insulated from a compromised library solely because it omits direct links or drops libsystemd.
- **WHEN (Context/Regime):** Evaluating blast radius or claiming immunity for critical services (such as OpenSSH) during a shared-library supply-chain compromise.
- **WHY IT BREAKS:** Distribution patches, PAM authentication modules, SELinux libraries, and core build toolchains (GNU binutils) transitively pull compromised libraries into privileged processes and compilation pipelines even when upstream source avoids them.
- **PROOF:** XZ Utils dependency audits showing sshd still pulled liblzma via PAM/SELinux (libpam/pam_selinux -> libselinux) on non-systemd setups, while GNU binutils linked liblzma during OS and OpenSSH compilation. ([source](https://news.ycombinator.com/item?id=39877267))

### `OSS-009` — supply_chain_security
- **DON'T:** DO NOT treat corrupted or fuzzed binary 'bad data' test fixtures in repositories as benign, non-executable files exempt from binary auditing.
- **WHEN (Context/Regime):** Reviewing commits or maintaining repositories that store compressed or deliberately malformed binary files for fuzzing/regression tests.
- **WHY IT BREAKS:** Structured malicious payloads disguised as corrupted test archives bypass human diff review and provide attackers with a repeatable channel to ship or extend backdoor stages without modifying readable source code.
- **PROOF:** The XZ Utils ('Jia Tan' / xzbot) backdoor, which hid encrypted payload stages inside structured 'bad data' .xz test files and supported adding Stage 2 patches via additional test files. ([source](https://news.ycombinator.com/item?id=39895344))

### `OSS-010` — supply_chain_security
- **DON'T:** NEVER assume a host running a compromised shared library is unexploited merely because the targeted network daemon was not exposed to the internet.
- **WHEN (Context/Regime):** Triaging host compromise exposure after a backdoored shared system library executes at dynamic-link or process-startup time.
- **WHY IT BREAKS:** Dynamic-linker-invoked payloads run regardless of external network reachability and can inspect local environment variables or trigger non-SSH side effects whenever local binaries execute.
- **PROOF:** Decoded strings from the XZ backdoor (q3k gist) containing 'DISPLAY' and 'WAYLAND_DISPLAY', showing payload paths unrelated to inbound external SSH connections. ([source](https://news.ycombinator.com/item?id=39895344))

### `OSS-011` — supply_chain_security
- **DON'T:** NEVER distribute release source tarballs or package archives containing code or build files absent from the canonical Git repository.
- **WHEN (Context/Regime):** Cutting upstream release archives (e.g., autotools 'make dist' tarballs) or ingesting upstream packages in OS/language distributions.
- **WHY IT BREAKS:** Auditors inspect public Git commits while downstream packagers compile the separate release tarball, allowing attackers to inject backdoor build hooks solely into the unreviewed distribution archive.
- **PROOF:** Both the XZ Utils backdoor (malicious build-macro injection inside release tarballs omitted from Git) and the event-stream npm supply-chain attack. ([source](https://news.ycombinator.com/item?id=39891607))

### `OSS-012` — supply_chain_security
- **DON'T:** NEVER commit autogenerated build artifacts into a repository without an automated CI check verifying byte-for-byte regeneration from clean source.
- **WHEN (Context/Regime):** Repositories that check in generated files (such as configure scripts or compiled assets) to simplify downstream builds.
- **WHY IT BREAKS:** Human reviewers routinely scroll past massive autogenerated diffs without inspecting them, creating an unmonitored surface for silent tampering or stale build logic unless CI proves exact reproducibility from source.
- **PROOF:** Post-mortem of the XZ Utils backdoor ('What we know about the xz Utils backdoor') highlighting review fatigue where engineers page past large generated diffs. ([source](https://news.ycombinator.com/item?id=39891607))

## Tier A — Repeated Empirical Failure Modes & Postmortems (26)

### `OSS-013` — adoption_vs_maintainer_friction
- **DON'T:** Do NOT either dismiss workplace-blocking terminology changes solely on a maintainer's personal view or force non-functional breaking renames without accounting for veteran contributor friction.
- **WHEN (Context/Regime):** Governing contested legacy terminology in a widely adopted OSS infrastructure project where enterprise compliance collides with contributor stability.
- **WHY IT BREAKS:** Refusing accommodation blocks engineers from using the tool in workplaces with terminology restrictions, while imposing unmitigated breaking renames alienates core long-term contributors and breaks compatibility.
- **PROOF:** In redis/redis#5335, `antirez` documents both engineers being blocked from adopting Redis in certain workplaces due to `master-slave` terms and private complaints from multi-year contributors annoyed by costly, compatibility-breaking work that does not change system behavior. ([source](https://github.com/redis/redis/issues/5335))

### `OSS-014` — community_moderation
- **DON'T:** DO NOT expose a norm-governed community to continuous, unthrottled mass onboarding via commercial gateways while relying solely on informal peer self-moderation.
- **WHEN (Context/Regime):** When transitioning a forum previously adapted to periodic, bounded cohorts (such as annual September university student intakes) to continuous mass-market access.
- **WHY IT BREAKS:** Periodic cohorts leave time to acculturate newcomers, whereas a constant flood of inexperienced users swamps existing forum culture and overwhelms the community's capacity to self-moderate and enforce norms.
- **PROOF:** 1993–1994 Usenet 'Eternal September' triggered by commercial ISP access and AOL's March 1994 Usenet gateway. ([source](https://en.wikipedia.org/wiki/Eternal_September))

### `OSS-015` — contributor_coordination
- **DON'T:** Do NOT start implementing a PyTorch MPS operator PR that is already tracked in the "In progress" pool on the PyTorch MPS Ops Project board.
- **WHEN (Context/Regime):** Selecting an unimplemented MPS operator from the PyTorch MPS Ops Project board to contribute a pull request.
- **WHY IT BREAKS:** Operators in the "In progress" pool already have active contributor work underway; starting parallel work without assignment creates duplicate, conflicting PRs and wasted engineering effort.
- **PROOF:** PyTorch MPS operator coverage tracking issue (pytorch/pytorch#141287) instructs contributors to comment to be assigned an op and explicitly warns against picking up ops already tracked in the "In progress" pool. ([source](https://github.com/pytorch/pytorch/issues/141287))

### `OSS-016` — developer_adoption_and_docs
- **DON'T:** NEVER use a 'Don't README' or 'download and run it first' onboarding flow on end-to-end encrypted or security-critical developer tools.
- **WHEN (Context/Regime):** Landing pages and documentation entry points for secrets-management, encryption, or infrastructure software where visitors arrive without prior context.
- **WHY IT BREAKS:** Security-conscious engineers refuse to execute opaque binaries or scripts when they cannot first verify the cryptographic model and threat boundaries in docs, interpreting missing explanations as malware red flags.
- **PROOF:** EnvKey 2.0's HN launch feedback, where visitors encountering a 'Don't README' header without upfront architectural context suspected malware and doubted the E2EE claims. ([source](https://news.ycombinator.com/item?id=30855879))

### `OSS-017` — developer_adoption_and_docs
- **DON'T:** DO NOT list customer-operated infrastructure tasks (DDoS protection, backups, OS patching) as vendor-delivered features on an 'Enterprise Self-Hosted' pricing tier.
- **WHEN (Context/Regime):** Drafting enterprise self-hosted pricing tables and competitive positioning against established infrastructure incumbents.
- **WHY IT BREAKS:** Infrastructure buyers running software on their own hardware know they bear full responsibility for backups, patching, and DDoS mitigation; claiming credit for them signals buzzword padding and undermines technical credibility.
- **PROOF:** EnvKey 2.0's HN launch critique exposing buzzword-heavy 'Enterprise Self Hosted' pricing that claimed protection features the customer runs on their own hardware while failing to clarify differences from HashiCorp Vault. ([source](https://news.ycombinator.com/item?id=30855879))

### `OSS-018` — issue_triage_prioritization
- **DON'T:** Do NOT file a PyTorch MPS operator request without first verifying nightly coverage in the matrix and providing the target network or use-case link.
- **WHEN (Context/Regime):** Requesting a new operator implementation on the centralized PyTorch MPS tracking issue.
- **WHY IT BREAKS:** Requests enter "To Triage" and only advance to "To be implemented" after 3+ requests weighted by complexity and concrete use-case need; skipping the nightly check or omitting network context produces duplicate requests and stalls prioritization.
- **PROOF:** PyTorch MPS Ops Project triage workflow in pytorch/pytorch#77764 (@kulinseth, @malfet, @DenisVieriu97, @jhavukainen) mandates checking nightly status in the coverage matrix, linking the network/use-case, and gating promotion from "To Triage" to "To be implemented" on 3+ requests plus complexity/need. ([source](https://github.com/pytorch/pytorch/issues/77764))

### `OSS-019` — large_scale_refactoring_forks
- **DON'T:** Do NOT execute a sweeping repository-wide rename of ubiquitous internal identifiers (~1,500 occurrences of `slave` in Redis) without a merge/compatibility plan for open PRs and private forks.
- **WHEN (Context/Regime):** Planning a bulk terminology refactor across an active open-source codebase with pending pull requests and downstream private forks.
- **WHY IT BREAKS:** Modifying ~1,500 occurrences across the tree without changing runtime semantics invalidates open PR patches and causes widespread merge conflicts for downstream fork maintainers syncing with upstream.
- **PROOF:** Salvatore Sanfilippo (`antirez`) in redis/redis#5335 reports 1,500 source-code occurrences of `slave`, warning that renaming them causes open PRs to no longer apply and creates severe problems for people maintaining private trees and merging upstream changes. ([source](https://github.com/redis/redis/issues/5335))

### `OSS-020` — licensing_and_business_models
- **DON'T:** DO NOT market an open-core product—combining a feature-limited FOSS core with paid proprietary add-ons—as pure open-source software.
- **WHEN (Context/Regime):** When a for-profit company supports an open-source core while gating full capabilities behind commercial proprietary versions or add-ons.
- **WHY IT BREAKS:** Many developers reject the open-core model as failing to qualify as true open-source software, triggering community controversy and credibility friction over proprietary gating.
- **PROOF:** Sustained developer community controversy over the open-core monetization model (coined by Andrew Lampitt in 2008). ([source](https://en.wikipedia.org/wiki/Open-core_model))

### `OSS-021` — licensing_and_interoperability
- **DON'T:** DO NOT engineer proprietary switching costs and lock-in barriers that prevent customers from migrating to competing vendors.
- **WHEN (Context/Regime):** Designing commercial software APIs, data formats, or dominant platform ecosystems.
- **WHY IT BREAKS:** Proprietary lock-in destroys the system's ability to defer decisions or adapt to unforeseen events via open standards, and switching costs that create barriers to market entry invite antitrust enforcement against a monopoly.
- **PROOF:** Economic and legal pattern documented in 'Vendor lock-in' (Wikipedia), where excessive switching costs erode system adaptability and trigger monopoly antitrust enforcement. ([source](https://en.wikipedia.org/wiki/Vendor_lock-in))

### `OSS-022` — licensing_and_interoperability
- **DON'T:** NEVER invent custom 'open-source' licenses that restrict building API-compatible software to block cloud competitors when AGPL already exists.
- **WHEN (Context/Regime):** Open-source infrastructure vendors facing large cloud providers offering hosted versions of their software without contributing code upstream.
- **WHY IT BREAKS:** Banning API-compatible reimplementations violates the core freedom enabling ecosystem innovation and still fails to solve brutal commercial competition from hyperscalers like Amazon, while alienating contributors.
- **PROOF:** Redis Labs' repeated custom license changes restricting cloud/API usage, which drew open-source community pushback in 'Redis Labs Changes Its Open-Source License Again' without stopping cloud competition. ([source](https://news.ycombinator.com/item?id=19221754))

### `OSS-023` — licensing_and_interoperability
- **DON'T:** DO NOT enact broad anti-circumvention or anti-reverse-engineering legal shields that block third-party adversarial interoperability and repair on dominant platforms.
- **WHEN (Context/Regime):** Drafting digital copyright, anti-circumvention, or platform-security statutes governing software ecosystems.
- **WHY IT BREAKS:** Statutory bans on reverse-engineering strip engineers of the attacker's advantage to build interoperable clients and repairs, entrenching platform monopolies that then require slow antitrust litigation or piecemeal exemptions to undo.
- **PROOF:** Critiques of Cory Doctorow's 'The Internet Con' and enshittification talk noting government-enacted anti-circumvention laws criminalized reverse-engineering until Right to Repair and the EU DMA were needed to counter Big Tech lock-in. ([source](https://news.ycombinator.com/item?id=36974082))

### `OSS-024` — maintainer_sustainability
- **DON'T:** DO NOT merge poorly-tested pull requests, accept ad-hoc ungeneralized feature requests, or treat unpaid issues as urgent SLAs on a solo OSS project.
- **WHEN (Context/Regime):** Maintaining an unfunded open-source project alongside a full-time job without reliable co-maintainers.
- **WHY IT BREAKS:** Unvetted PRs introduce regressions for existing users while poorly generalized features multiply ongoing maintenance debt; treating unpaid demands as urgent alongside day-job screen fatigue leads directly to abandonment.
- **PROOF:** Dheera's post-mortem of github.com/dheera/rosboard, where poorly-tested PRs broke users, ungeneralized feature requests piled up, no co-maintainers stepped in, and day-job politics exhaustion ended maintenance. ([source](https://news.ycombinator.com/item?id=48620462))

### `OSS-025` — open_source_maintenance
- **DON'T:** DO NOT allow any single engineer to maintain critical system components in an undocumented, unshared, encrypted, obfuscated, or unpublished state.
- **WHEN (Context/Regime):** In software projects where specific technical contributors build or control components essential to ongoing advancement.
- **WHY IT BREAKS:** Unlike financial or managerial executives who are replaceable at an insurable cost, losing a key and irreplaceable technical expert effectively destroys access to unshared or undocumented critical components, stalling the project.
- **PROOF:** Software engineering bus factor (lottery/truck/circus factor) project stalls caused by key-person code that was never shared or documented. ([source](https://en.wikipedia.org/wiki/Bus_factor))

### `OSS-026` — open_source_maintenance
- **DON'T:** DO NOT maintain an external software fork while assuming long-term behavioral compatibility with the original upstream codebase.
- **WHEN (Context/Regime):** When copying a codebase into a separate repository outside the original project and applying independent modifications.
- **WHY IT BREAKS:** Software built from a fork initially behaves identically to the original, but cumulative independent source-code edits stored separately cause steadily increasing behavioral divergence over time.
- **PROOF:** Software development fork divergence mechanics in detached external repositories. ([source](https://en.wikipedia.org/wiki/Fork_%28software_development%29))

### `OSS-027` — open_standards_and_platforms
- **DON'T:** DO NOT depend on a dominant incumbent's proprietary extensions layered atop a widely used open standard.
- **WHEN (Context/Regime):** When a large commercial vendor enters an open-standard product category and ships implementations containing proprietary capabilities.
- **WHY IT BREAKS:** The vendor embraces the open standard for market entry, extends it with proprietary deviations, and exploits the resulting incompatibilities to strongly disadvantage and extinguish standard-compliant competitors.
- **PROOF:** U.S. Department of Justice findings on Microsoft's internal 'Embrace, extend, and extinguish' (EEE) strategy. ([source](https://en.wikipedia.org/wiki/Embrace%2C_extend%2C_and_extinguish))

### `OSS-028` — package_registry_governance
- **DON'T:** NEVER allow package authors to unpublish public registry packages once 24 hours have elapsed after publication and at least one other project depends on them.
- **WHEN (Context/Regime):** When operating a shared modular package registry (such as npm) where downstream frameworks and production builds resolve transitive dependencies.
- **WHY IT BREAKS:** Unilateral removal of even a tiny upstream leaf package immediately breaks builds and installs across thousands of downstream projects, enabling protest self-sabotage and supply-chain disruption until operators manually intervene.
- **PROOF:** March 22, 2016 npm left-pad incident (Azer Koçulu's deletion broke builds for Babel, React, Facebook, PayPal, Netflix, and Spotify, forcing manual restoration and npm's >24-hour / dependent-check unpublish lock). ([source](https://en.wikipedia.org/wiki/Npm_left-pad_incident))

### `OSS-029` — package_registry_governance
- **DON'T:** DO NOT transfer a contested package name to a corporate claimant without mitigating the blast radius of retaliatory unpublishing across the original maintainer's other packages.
- **WHEN (Context/Regime):** When package registry operators arbitrate a naming or trademark dispute between an individual maintainer and a company over an existing package.
- **WHY IT BREAKS:** Stripping a maintainer's package namespace in favor of a corporation can provoke the author into deleting all unrelated packages they maintain in protest, cascading breakage into major frameworks and corporate builds.
- **PROOF:** 2016 npm, Inc. grant of the 'kik' package name to Kik Messenger, triggering Azer Koçulu's deletion of all his packages including left-pad. ([source](https://en.wikipedia.org/wiki/Npm_left-pad_incident))

### `OSS-030` — platform_economics
- **DON'T:** DO NOT conflate supply-side economies of scale with demand-side network effects when modeling platform competitiveness or pricing.
- **WHEN (Context/Regime):** In information, communication, and two-sided ecosystems where user utility depends on compatible users or interdependent groups (e.g., hardware and compatible software).
- **WHY IT BREAKS:** Economies of scale merely lower average unit production cost, whereas direct and cross-group network effects raise user utility and willingness to pay via total and marginal adoption—causing incompatible entrants to lose value even with lower production costs.
- **PROOF:** Economic distinction between manufacturing economies of scale and direct/indirect network externalities (Twitter, Wikipedia, MSN/AIM/QQ, and hardware-software ecosystems). ([source](https://en.wikipedia.org/wiki/Network_effect))

### `OSS-031` — platform_economics
- **DON'T:** NEVER build a dependent business or irreversible workflow atop an investor-backed platform's subsidized 'free goodies and open bridges' growth phase.
- **WHEN (Context/Regime):** Integrating deeply with or building distribution reliance on a venture-funded or publicly traded platform during customer acquisition.
- **WHY IT BREAKS:** Quarterly growth pressure forces investor-backed platforms to transition from burning cash for user goodwill into rent-seeking exploitation—raising prices, flooding ads, and closing API/interop bridges to trap value inside.
- **PROOF:** Platform lifecycle analyses in 'Platform Capitalism and the Curse of Enshittification' documenting two-stage VC growth-then-rent-extraction shifts across tech platforms. ([source](https://news.ycombinator.com/item?id=36611245))

### `OSS-032` — platform_governance
- **DON'T:** DO NOT lock critical workflows or customer relationships into a two-sided online platform based on its launch-phase user quality.
- **WHEN (Context/Regime):** In two-sided online platforms operated for shareholder profit once both end-users and business customers are captured.
- **WHY IT BREAKS:** Platforms initially offer high quality to attract users, then degrade user offerings to favor business customers, and ultimately degrade service to both users and business customers to maximize short-term shareholder profits.
- **PROOF:** Cory Doctorow's enshittification / platform decay progression (2022; American Dialect Society 2023 Word of the Year, Macquarie Dictionary 2024). ([source](https://en.wikipedia.org/wiki/Enshittification))

### `OSS-033` — platform_governance
- **DON'T:** DO NOT rely on uncurated algorithmic feed volume or automated web traffic as signals of genuine human community demand.
- **WHEN (Context/Regime):** In post-2020s online platforms exposed to public LLM chatbots, generative image tools, and automated personal AI agents.
- **WHY IT BREAKS:** Generative tools flood algorithmic feeds with low-quality AI slop while personal AI agents outsource human browsing, creating a 'zombie internet' loop where automated agents both produce and consume content, drowning out human-authored contributions.
- **PROOF:** 2020s generative AI bot surge and 'zombie internet' automated-creation/consumption cycle documented under Dead Internet Theory. ([source](https://en.wikipedia.org/wiki/Dead_internet_theory))

### `OSS-034` — platform_governance
- **DON'T:** NEVER weight algorithmic feed promotion or trust signals on flat-fee paid verification while ignoring lack of organic audience traction.
- **WHEN (Context/Regime):** Designing feed ranking, anti-spam, and verification tiers for user-generated content platforms.
- **WHY IT BREAKS:** Typical heavy users post infrequently (<3 times/week) and do not pay for badges; high-volume accounts willing to pay $8/month despite failing to earn organic followers disproportionately produce low-quality content that pollutes feeds when boosted.
- **PROOF:** Analysis of Twitter's $8/month blue-tick boost in 'Platform Capitalism and the Curse of Enshittification', explaining why non-organic heavy posters degraded feed quality. ([source](https://news.ycombinator.com/item?id=36611245))

### `OSS-035` — platform_governance
- **DON'T:** DO NOT cross-post media carrying visible watermarks, templates, or creation-tool signatures from a competing social platform.
- **WHEN (Context/Regime):** Distributing video or technical outreach across competing short-form social platforms.
- **WHY IT BREAKS:** Competing platforms programmatically detect rival creation-tool signatures on cross-posted uploads and algorithmically de-emphasize them in recommendation feeds, cutting off organic discovery.
- **PROOF:** Creator report in 'The Enshittification of TikTok: Or how, platforms die' noting social networks suppress obviously cross-posted rival-platform media, prompting adoption of platform-neutral tools. ([source](https://news.ycombinator.com/item?id=35863876))

### `OSS-036` — project_governance
- **DON'T:** NEVER grant co-maintainer or release-signing privileges under sustained social pressure or prolonged 'helpful contributor' campaigns against an isolated maintainer.
- **WHEN (Context/Regime):** Making commit-access or release-handoff decisions on critical OSS infrastructure maintained by a single overloaded volunteer.
- **WHY IT BREAKS:** Patient attackers or coordinated sockpuppet personas exploit maintainer guilt and burnout over months to capture trusted release keys, bypassing atomic-patch code review defenses entirely.
- **PROOF:** The year-long 'Jia Tan' psychological operation against the xz-utils maintainer, which secured full project takeover and release control prior to backdoor insertion. ([source](https://news.ycombinator.com/item?id=40017310))

### `OSS-037` — release_branch_cherry_picks
- **DON'T:** Do NOT cherry-pick non-low-risk changes from `main` onto a cut PyTorch release branch (`release/2.9`) during Phase 1 stabilization without explicit "Special Dispensation" from the release managers.
- **WHEN (Context/Regime):** Between cutting a PyTorch release branch and starting Phase 2 extended integration, stability, and performance testing on Release Candidate builds.
- **WHY IT BREAKS:** Phase 2 RC testing relies on a stabilized release branch; merging unapproved `main` commits outside the 7 low-risk criteria injects unvetted regressions and destabilizes RC validation builds.
- **PROOF:** PyTorch [v.2.9.0] Release Tracker (pytorch/pytorch#162497) restricts Phase 1 cherry-picks to 7 bounded low-risk criteria and requires explicit "Special Dispensation" from release managers (@Camyll, @atalman, @malfet) for any other change. ([source](https://github.com/pytorch/pytorch/issues/162497))

### `OSS-038` — supply_chain_security
- **DON'T:** DO NOT ship unvetted upstream utility releases straight into production Linux distributions, bypassing development-branch staging and rebuild readiness.
- **WHEN (Context/Regime):** When packaging ubiquitous userland dependencies across Linux distributions ahead of production rollout.
- **WHY IT BREAKS:** Extreme-severity obfuscated backdoors (CVSS 10.0) land in upstream release tarballs first; staging them in development versions provides the window needed to detect the implant and rebuild distribution packages before production exposure.
- **PROOF:** 2024 XZ Utils CVE-2024-3094 containment: versions 5.6.0–5.6.1 hit major distribution development branches prior to widespread production deployment, allowing maintainers to rebuild packages and ship 5.6.2 on 29 May 2024. ([source](https://en.wikipedia.org/wiki/XZ_Utils_backdoor))

## Tier B — Behavioral, Cognitive & Social Failure Mechanics (8)

### `OSS-039` — community_governance
- **DON'T:** DO NOT allow technical design reviews to allocate unbudgeted discussion time to low-complexity peripheral details alongside complex core architecture.
- **WHEN (Context/Regime):** In engineering committees, BSD/OSS mailing lists, or design reviews evaluating both complex high-stakes architecture and trivial, easy-to-grasp items.
- **WHY IT BREAKS:** Participants avoid difficult core designs they struggle to evaluate and spend disproportionate time debating trivial issues everyone understands (such as bicycle shed materials), leaving the far more important core design neglected.
- **PROOF:** C. Northcote Parkinson's 1957 Law of Triviality (nuclear power plant vs. staff bicycle shed) and Poul-Henning Kamp's 1999 BSD 'bike-shedding' observation. ([source](https://en.wikipedia.org/wiki/Law_of_triviality))

### `OSS-040` — community_moderation
- **DON'T:** DO NOT create or operate undisclosed false accounts posing as independent users to praise yourself, sway public opinion, or evade community blocks.
- **WHEN (Context/Regime):** In online communities, forums, or governance discussions where consensus and moderation sanctions rely on distinct participant identities.
- **WHY IT BREAKS:** Unlike disclosed 'alt' pseudonyms, sock puppets dishonestly pretend to be independent from the primary account to manufacture support, manipulate perceptions, and bypass bans, undermining community integrity.
- **PROOF:** Deceptive sock puppet manipulation and restriction-evasion documented across online forums and communities. ([source](https://en.wikipedia.org/wiki/Sock_puppet_account))

### `OSS-041` — community_moderation
- **DON'T:** DO NOT engage emotionally or treat insincere, inflammatory, off-topic provocation as good-faith discourse in public community threads.
- **WHEN (Context/Regime):** In online forums, chat rooms, or comment threads targeted by deliberately offensive, digressive, or insincere messages.
- **WHY IT BREAKS:** Trolling uses tactical aggression specifically to incite emotional responses, disrupt rival activities, manipulate perceptions, and inflict psychological harm rather than resolve substantive issues.
- **PROOF:** Documented online trolling and harassment mechanics (including Courier-Mail / Today Show tribute-site defacement cases). ([source](https://en.wikipedia.org/wiki/Trolling))

### `OSS-042` — maintainer_sustainability
- **DON'T:** DO NOT dismiss concrete institutional exploitation or abusive user conduct toward maintainers as generic 'FOSS burnout.'
- **WHEN (Context/Regime):** Addressing maintainer distress, public callouts, or project abandonment caused by demanding users or corporate free-riders.
- **WHY IT BREAKS:** Labeling external mistreatment as personal 'burnout' depersonalizes unethical behavior by specific actors, diffuses responsibility to no one, reframes rational objections as emotional fragility, and halts corrective action.
- **PROOF:** Maintainer critique in 'Burnout is real for open source maintainers' detailing how 'FOSS burnout' rhetoric shuts down structural reform and invalidates logical callouts. ([source](https://news.ycombinator.com/item?id=48620462))

### `OSS-043` — platform_critique_and_advocacy
- **DON'T:** NEVER publish a technical platform critique claiming missing features or mandatory app installs without verifying web-app parity and filter menus.
- **WHEN (Context/Regime):** Writing public essays, bug critiques, or policy arguments analyzing software UX degradation in consumer or civic apps.
- **WHY IT BREAKS:** Getting basic verifiable product facts wrong—such as missing a web client or an advanced-filter toggle—instantly discredits the author with knowledgeable readers and sinks any valid structural critique underneath.
- **PROOF:** HN critique of 'The Coming Enshittification of Public Libraries', where false claims that Libby lacked a web app and 'deep search'/'notify me' controls destroyed the author's credibility. ([source](https://news.ycombinator.com/item?id=36998643))

### `OSS-044` — platform_critique_and_advocacy
- **DON'T:** DO NOT wage loud, repetitive public FUD campaigns against a fast-growing consumer app while it remains freely downloadable in major app stores.
- **WHEN (Context/Regime):** Incumbents or critics running high-visibility fear/uncertainty/doubt campaigns against a rising consumer platform without distribution bans.
- **WHY IT BREAKS:** Relentless negative publicity acts as free awareness marketing that introduces unexposed users to the app, driving curiosity installs and lifting its app-store chart rankings.
- **PROOF:** Sensor Tower rankings cited in 'The Enshittification of TikTok: Or how, platforms die' showing TikTok reaching #2 most downloaded on Android and #2 top grossing on iOS amid intense establishment FUD. ([source](https://news.ycombinator.com/item?id=35863876))

### `OSS-045` — platform_governance
- **DON'T:** DO NOT force philosophically pure, DRM-free alternatives onto general-public services when those alternatives lack UX parity and require users to troubleshoot licensing.
- **WHEN (Context/Regime):** Selecting or advocating software platforms for broad-public institutions such as public libraries.
- **WHY IT BREAKS:** Non-technical patrons judge services solely on reliable multi-device access and cannot be educated into tolerating broken workflows; deploying inferior alternatives alienates users and triggers immediate rollback pressure.
- **PROOF:** Librarian testimony in 'The Coming Enshittification of Public Libraries' explaining why libraries keep Libby/OverDrive despite philosophical critiques: patrons expect seamless multi-device reading without navigating inferior alternatives. ([source](https://news.ycombinator.com/item?id=36998643))

### `OSS-046` — platform_governance
- **DON'T:** DO NOT continually ship disruptive features out of fear of 'becoming stale' once a platform has reached its mature core feature set.
- **WHEN (Context/Regime):** Managing a niche-leading platform after high-value low-hanging features are complete and the product has become the status quo.
- **WHY IT BREAKS:** Overcompensating against perceived stagnation pushes bloated or vision-breaking changes that alienate loyal users who valued stability, accelerating defection to simpler clones.
- **PROOF:** Platform lifecycle model in 'The Enshittification of TikTok: Or how, platforms die', tracing user alienation to post-maturity feature overcompensation. ([source](https://news.ycombinator.com/item?id=35863876))
