# Localization, Unicode & Culture (`72` walls · `43` code-provable [59.7%] · `29` informal-only · `8` Diamond S3)

> Turkish İ/ı crash, mojibake, RTL/LTR bugs, MM/DD dates & face-loss norms  
> Pillar: [Media, Communication & Craft](README.md) · [Epistemic Audit](../../EPISTEMIC_AUDIT.md) · [Root](../../README.md)

## Tier S — Hard Laws, Proofs, Filings, Recalls, Exploits & Precedents (25)

### `LOC-130` — unicode_case_folding (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** NEVER assume lowercasing a string preserves UTF-16 or code-point length or that Unicode NFC normalization collapses the resulting combining dot.
- **WHEN:** When calling locale-independent .toLowerCase() or Python str.lower()/str.casefold() on Turkish uppercase 'İ' (U+0130) before length checks or equality tests.
- **WHY:** Unicode's SpecialCasing.txt unconditionally maps 'İ' (U+0130) under default rules to two code points: 'i' (U+0069) followed by U+0307 COMBINING DOT ABOVE. This expands 5-letter 'İzmir' to 6 code units, and NFC normalization does NOT recombine i+U+0307 into 'i', causing silent inequality against 'izmir'.
- **PROOF:** Tests on Node v20.15.1 (ICU 74.2) and Python 3.12.13 proved 'İ'.lower() outputs U+0069 U+0307, 'İzmir'.lower() has length 6 (vs 5 under tr-TR) even after unicodedata.normalize('NFC', ...), and 'İSTANBUL'.casefold() == 'istanbul'.casefold() evaluates to False. ([source](https://yemre.com.tr/en/blog/turkish-i-problem/))

### `LOC-135` — utf16_surrogate_encoding (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** NEVER binary-search UTF-16 string slice offsets against a UTF-8 byte budget using Node's Buffer.byteLength(str.slice(0, mid), 'utf8').
- **WHEN:** When slicing JavaScript/Node.js UTF-16 strings to fit a maximum UTF-8 byte budget in NDJSON framers or streaming transport buffers.
- **WHY:** Node's Buffer.byteLength encodes an unpaired high surrogate ('\\uD83D') as the 3-byte replacement character U+FFFD (EF BF BD) instead of failing or counting 4 bytes. Whenever exact 3 UTF-8 bytes remain in the budget for a 4-byte astral character ('😀' U+1F600), the binary search accepts the split midpoint and returns an invalid lone surrogate.
- **PROOF:** Orca GitHub issue #58418 showed boundedUtf8Prefix('😀', 3) returning '\\uD83D' and boundedUtf8Prefix('a😀b', 4) returning 'a\\uD83D' in MainProcessNdjsonFramer because Node's Buffer.byteLength counts a trailing lone surrogate as 3 bytes (U+FFFD). ([source](https://github.com/stablyai/orca/issues/58418))

### `LOC-085` — forensic_translation_audit (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT rely solely on the written English trial transcript or assume appellate counsel will preserve interpreter-error claims without reviewing the original trial audio recording.
- **WHEN:** When auditing or challenging the accuracy of courtroom interpretation of non-English (Hmong) witness testimony after a criminal jury conviction.
- **WHY:** The written trial transcript preserves only the English output of the court interpreters rather than the source-language Hmong testimony, so three bilingual Hmong experts on remand had to examine both the audio tape and the transcript to identify translation problems—and appellate counsel omitted the issue on direct appeal, forcing the defendant to raise it in a pro se supplemental brief.
- **PROOF:** State v. Her, 510 N.W.2d 218 (Minn. Ct. App. 1994) ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `LOC-132` — unicode_normalization_security (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** NEVER rely on NFC, NFD, NFKC, or NFKD Unicode normalization to neutralize invisible adversarial Unicode characters or bidirectional controls.
- **WHEN:** When sanitizing untrusted code repositories, RAG retrieval queries, or LLM context inputs against hidden-character injection or retrieval poisoning.
- **WHY:** Invisible perturbation and format characters reside in Unicode General Categories Mn (Nonspacing Mark) and Cf (Format), which lack canonical or compatibility decomposition mappings, so running NFKC leaves every injected character intact in the token stream.
- **PROOF:** In the RAG-Pull evaluation (arXiv:2510.11195v2, Table 5) across 14 embedding models from 7 providers, all 382 invisible attack characters (262 Mn and 120 Cf) survived every Unicode normalization form, leaving NFKC defense at 50.2% Top-1 attack success (mean rank 4.9) on jina-base Java VFD. ([source](https://arxiv.org/html/2510.11195v2))

### `LOC-133` — unicode_normalization_security (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** NEVER strip Unicode General Categories Mn and Cf globally across stored documents, UI outputs, or multilingual code comments.
- **WHEN:** When deploying category-based Unicode sanitization (removing Mn and Cf) on pipelines that index or display multilingual text, RTL scripts, or emoji.
- **WHY:** Category Mn carries essential linguistic marks (Vietnamese tonal vowels, Arabic harakat, Hebrew niqqud, Thai vowel signs, Devanagari matras), while Cf carries ZWJ (U+200D) and ZWNJ (U+200C) required for Arabic/Persian/Urdu letter joining, Indic conjuncts, composite emoji, and legitimate Bidi controls. Global removal silently alters words and corrupts rendering.
- **PROOF:** Appendix B.1 of arXiv:2510.11195v2 documented concrete corruption in Vietnamese, Arabic, Hebrew, Thai, Devanagari, Bengali, Tamil, and composite emoji when Mn+Cf filtering is applied globally, recommending stripping only in the retrieval embedding index after NFC normalization while preserving raw text. ([source](https://arxiv.org/html/2510.11195v2))

### `LOC-136` — utf16_surrogate_encoding (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** NEVER truncate JavaScript or TypeScript UTF-16 strings at an arbitrary maxChars code-unit index without backing off unpaired high surrogates.
- **WHEN:** When generating fixed-length previews, UI excerpts, or log truncations from UTF-16 strings containing supplementary-plane emojis or symbols.
- **WHY:** JavaScript .slice(0, maxChars) counts 16-bit code units rather than Unicode scalar values, splitting a 2-unit surrogate pair (U+D800–U+DBFF followed by U+DC00–U+DFFF) whenever the cutoff falls between them and emitting a lone high surrogate that breaks downstream UTF-8 serialization.
- **PROOF:** ScienceDiscovery GitHub issue #660 reproduced markdown, latex, and structure preview generators on 'a'.repeat(9) + '\\u{1F600}' + 'tail' with maxCharsParam='10' (Node v22.23.2), all three returning invalid UTF-16 ending in 'aaaaaaaaa\\ud83d'. ([source](https://github.com/openJiuwen-ai/sciencediscovery/issues/660))

### `LOC-137` — utf16_surrogate_encoding (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** NEVER serialize unvalidated LLM completions, binary-adjacent tool outputs, or session histories directly with Python UTF-8 json.dumps().
- **WHEN:** When forwarding LLM responses, tool output chunks, or long conversation histories in Python into strict UTF-8 JSON HTTP payloads.
- **WHY:** Python str permits lone surrogate code points (U+D800–U+DFFF) from decoded binary-adjacent text or malformed model tokens, but Python's UTF-8 encoder raises UnicodeEncodeError on surrogates, exhausting retry loops and aborting the entire agent session.
- **PROOF:** Hermes Agent GitHub issue #5059 (v0.7.0, commit 77a2aad7) documented Ollama-hosted glm-5:cloud, kimi-k2.5:cloud, and Qwen emitting lone surrogates at payload position 45559-45560, crashing json.dumps() across all 3 retries with UnicodeEncodeError: surrogates not allowed. ([source](https://github.com/NousResearch/hermes-agent/issues/5059))

### `LOC-138` — utf16_surrogate_encoding (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** NEVER write custom stateful UTF-16 decoders or surrogate-repair loops that invoke error handlers without revalidating internal buffer bounds.
- **WHEN:** When decoding or repairing untrusted UTF-16 inputs containing mismatched surrogates in C/C++, runtimes, or browser engines.
- **WHY:** If an ill-formed surrogate sequence triggers an error callback and the decoder fails to update its remaining-length bound afterward, subsequent reads overrun the input buffer, causing crashes or process memory disclosure; use audited U+FFFD-replacement primitives like simdutf or JS toWellFormed().
- **PROOF:** Clausecker and Lemire (arXiv:2601.06349, Software: Practice and Experience 56(12), 2026) cited CPython 3.1 to 3.3's UTF-16 decoder failing to update an internal bound after invoking its error handler on unpaired surrogates, enabling out-of-bounds reads and process memory disclosure. ([source](https://arxiv.org/abs/2601.06349))

### `LOC-139` — filesystem_unicode_normalization (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** NEVER compare macOS APFS readdir filenames byte-for-byte against Git index entries without honoring core.precomposeunicode.
- **WHEN:** When implementing Git status scanners, custom VCS libraries, or worktree watchers on macOS APFS/HFS+ repositories.
- **WHY:** On macOS, git init enables core.precomposeunicode = true so the Git index stores composed NFC bytes, whereas APFS returns the decomposed NFD bytes written on disk (e.g., 'e' + U+0301). Byte-exact comparison fails to match the two representations, reporting clean committed files as simultaneously deleted and untracked.
- **PROOF:** Blood issue #5820 (pkg/git on macOS 27.2 arm64, dev 49c5ff1) contrasted git 2.56.1 (clean tree) with pkg/git/status.blood on committed 'nfd-e\\314\\201', which reported the single clean file twice as both 'status D nfd-é' (NFC) and 'status ?? nfd-é' (NFD). ([source](https://github.com/anomalyco/blood/issues/5820))

### `LOC-140` — filesystem_unicode_normalization (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** NEVER key IDE file-explorer status badges, open tabs, or Quick Open lookups by unnormalized macOS filesystem path bytes.
- **WHEN:** When correlating OS directory listings with Git status output or terminal paths for Hangul or accented filenames on macOS.
- **WHY:** macOS filesystems preserve NFD decomposed filenames from Finder and apps while Git (with core.precomposeunicode) outputs NFC composed paths. Byte-exact dictionary lookups silently drop status decorations, tab indicators, and link resolution for every NFD-stored non-ASCII file.
- **PROOF:** Orca GitHub issue #48396 (main at 55d03a652) reproduced 'nfd-한글.md' showing no untracked 'U' badge or color in explorer and editor tabs on macOS while 'nfc-한글.md' worked, noting identical NFD/NFC bugs previously fixed in Quick Open (#41827) and terminal links (#13397). ([source](https://github.com/stablyai/orca/issues/48396))

### `LOC-128` — database_collation_locale (`SCAR-S2` · `CRAFT` · `CODE-PROVABLE:sql_db_repro`)
- **DON'T:** NEVER run pg_upgrade, restore pg_basebackup, or stream physical WAL replication to a standby with a different OS glibc version.
- **WHEN:** When upgrading PostgreSQL major versions, provisioning physical standbys, or restoring binary backups across different Linux OS or glibc releases.
- **WHY:** Physical page files persist B-tree sort orders built under the source host's glibc, while the target host evaluates comparisons under a different glibc version. Streaming standbys silently corrupt lookups even while the primary remains healthy, whereas logical dumps rebuild sort order cleanly.
- **PROOF:** PostgreSQL's Locale_data_changes wiki documents that glibc 2.28 (released 2018-08-01) and cross-OS pg_upgrade, pg_basebackup, or streaming replication silently corrupt B-tree indexes and range partitions on text, varchar, and char columns while the primary stays intact; only logical pg_dump or logical replication avoids the mismatch. ([source](https://wiki.postgresql.org/wiki/Locale_data_changes))

### `LOC-049` — machine_translation_invertibility (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER use round-trip back-translation as an automated fidelity check or assume machine translation is mathematically invertible.
- **WHEN:** Validating MT output quality or building automated semantic-equivalence tests across language pairs.
- **WHY:** Natural-language vocabularies lack one-to-one bijection; a narrow word like French 'allumette' maps deterministically to English 'match', but reverse translation hits polysemy ('le match', 'associer', 'assortir') and context-free ambiguity ('I saw the match'), causing irreversible drift.
- **PROOF:** Linguistics.SE question on non-invertibility of machine translation ('Why don't you get back the original text...'), demonstrating asymmetric mapping between French 'allumette'/'le match' and English 'match'. ([source](https://linguistics.stackexchange.com/questions/26845/why-dont-you-get-back-the-original-text-when-you-use-translation-software-to-tr))

### `LOC-057` — locale_code_i18n (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER use the macro-code 'no' interchangeably with 'nb' (Bokmål) or 'nn' (Nynorsk) in locale configurations, currency formatters, or dual-variant Norwegian sites.
- **WHEN:** Configuring ISO 639-1 language codes, currency/number formatters, and translation fallbacks for Norwegian web applications.
- **WHY:** ISO code 'no' is an umbrella covering both Bokmål ('nb'), Nynorsk ('nn'), and uncoded dialects; conflating 'no' and 'nb' breaks currency formatting consistency (as observed against Norges Bank), labeling Bokmål text as 'nn' is outright invalid, and serving Bokmål-only sites under 'no' creates written-standard ambiguity where no neutral written form exists.
- **PROOF:** Linguistics.SE localization report on Norges Bank vs. Norwegian web portals ('Norwegian Translation Codes (no, nn, nb) - Which to use on a website?'), highlighting currency formatting divergence between 'no' and 'nb'. ([source](https://linguistics.stackexchange.com/questions/36784/norwegian-translation-codes-no-nn-nb-which-to-use-on-a-website))

### `LOC-081` — courtroom_simultaneous_interpretation (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER have an in-court interpreter re-translate recorded foreign-language video testimony live from scratch during jury deliberations without a fixed transcript or standardized rendering.
- **WHEN:** When a foreign-language (Spanish) videotaped interview is played at trial via simultaneous oral interpretation and later replayed at the jury's request during deliberations.
- **WHY:** Simultaneous oral interpretation of recorded audio/video is not deterministic across separate playbacks; during deliberations in Moreno v. State, the interpreter shifted the victim's Spanish statement from "after what happened" to "after that," introducing an evidentiary discrepancy into jury deliberations and prompting a defense accuracy objection.
- **PROOF:** Moreno v. State, 553 S.E.2d 387, 251 Ga. App. 352 (Ga. Ct. App. 2001) ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `LOC-082` — legal_translation_harmless_error (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT expect minor lexical drift between an interpreter's trial translation and deliberation re-translation to win appellate reversal without demonstrating materiality.
- **WHEN:** When appealing a Georgia trial court's decision to allow a jury to hear a slightly altered live re-translation of a recorded Spanish interview during deliberations.
- **WHY:** Trial judges hold broad discretion over what evidence is admitted for jury review, and appellate courts affirm absent an abuse of discretion; the Georgia Court of Appeals held that changing "after what happened" to "after that" was not materially different and therefore not reversible error.
- **PROOF:** Moreno v. State, 553 S.E.2d 387, 251 Ga. App. 352 (Ga. Ct. App. 2001) ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `LOC-083` — criminal_procedure_interpreter_entitlement (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT assume higher fluency in a non-English language legally entitles a criminal defendant to an interpreter throughout an entire proceeding under Texas Art. 38.30.
- **WHEN:** When a Texas criminal defendant is more fluent in Spanish than English during a guilty-plea proceeding where the defendant demonstrates an ability to speak and understand English.
- **WHY:** Tex. Code Crim. Proc. art. 38.30 mandates a sworn interpreter only when it is determined that the accused "does not understand and speak the English language"; under Flores v. State and Cantu v. State, greater fluency in Spanish alone does not trigger continuous interpreter entitlement if English comprehension is shown.
- **PROOF:** Cantu v. State, 716 S.W.2d 688 (Tex. App. Corpus Christi 1986) ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `LOC-084` — criminal_plea_language_access (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT proceed through English plea questioning and admonishments without requesting translation if an interpreter is present on standby and full comprehension is lacking.
- **WHEN:** When a trial court provides a standby interpreter at a plea hearing, instructs the accused to ask for interpretation whenever anything is unclear, translates the indictment on request, and conducts subsequent admonishments in English.
- **WHY:** Once the court expressly invites the accused to request Spanish interpretation as needed, reads the indictment in Spanish upon request, and receives responsive answers to English plea admonishments without further translation requests, an appellate claim challenging the lack of an interpreter during the remainder of the proceedings fails.
- **PROOF:** Cantu v. State, 716 S.W.2d 688 (Tex. App. Corpus Christi 1986) ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `LOC-086` — court_and_agency_interpreters (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER rely on an inmate's native Spanish language alone to establish a right to an interpreter in a New York prison disciplinary hearing
- **WHEN:** During New York Department of Correctional Services disciplinary proceedings and subsequent CPLR article 78 judicial review under 7 NYCRR 253.2 and 254.2 when institutional records mark the inmate as bilingual and staff testify to English-only communication
- **WHY:** Under 7 NYCRR 253.2 and 254.2, an interpreter is legally mandated only when an inmate cannot understand English, not as a native-language accommodation. When a correction counselor testifies to communicating solely in English and prison records list the inmate as bilingual, the court finds sufficient English fluency to understand and knowledgeably participate, rejecting the procedural challenge and confirming the disciplinary determination.
- **PROOF:** Rodriguez v. Murphy (N.Y. App. Div. June 23, 2005), citing 7 NYCRR 253.2, 254.2, Matter of Wan Zhang v. Murphy (1 AD3d 784), and Matter of Santiago v. Goord (253 AD2d 970) ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `LOC-087` — bilingual_educational_evaluation (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT formulate an Individualized Education Program (IEP) or move for dismissal while leaving an ordered bilingual psychoeducational and speech/language evaluation unfunded or uncompleted
- **WHEN:** When a public school district under the Individuals with Disabilities Education Act (IDEA, 20 U.S.C. § 1414(a)(2)(A)) is subject to an administrative Hearing Officer's Decision (HOD) ordering bilingual psychoeducational and speech/language evaluations
- **WHY:** Failing to conduct a hearing-officer-ordered bilingual psychoeducational evaluation and subsequently failing to fund independent bilingual psychoeducational and speech/language evaluations under applicable reimbursement schedules (such as DCPS Superintendent's Directive 530.6) leaves the resulting IEP unsupported by full and appropriate evaluations under 20 U.S.C. § 1414(a)(2)(A). That evidentiary gap states a viable Free Appropriate Public Education (FAPE) denial claim under the IDEA, defeating the school district's motion to dismiss or for summary judgment.
- **PROOF:** Flores ex rel. J.F. v. District of Columbia, 437 F. Supp. 2d 22 (D.D.C. June 15, 2006), Civil Action No. 05-653(RBW) ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `LOC-109` — locale_fallback_resolution (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER default unknown or missing map/UI label locales to index 0 of an alphabetically sorted language list.
- **WHEN:** Implementing fallback language resolution in a multilingual map or UI labeling pipeline when a requested locale label is missing or unresolved.
- **WHY:** Alphabetically sorted language lists put Arabic ('ar') first, so any lookup failure silently renders random Arabic highway or UI labels worldwide—including outside Montgomery, Alabama—triggering user confusion and online conspiracy theories.
- **PROOF:** Luke Schwartz (Google i18n PM, Google TechTalks IMUG Meetup) on the Google Maps labeling bug that rendered Arabic labels at highway intersections in Montgomery, Alabama. ([source](https://www.youtube.com/watch?v=GmGOXQSFDqQ))

### `LOC-110` — crowdsourced_data_ingestion (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER ingest scraped crowdsourced data into production maps or locale datasets without an automated vandalism detector whose boolean logic is verified.
- **WHEN:** Building automated pipelines that scrape Wikipedia or similar editable public knowledge bases into production geographic or multilingual products.
- **WHY:** A transient Wikipedia vandalism edit (often live for under an hour) caught during a scrape window combined with inverted filter flags ('bits got flipped') propagates fake names across desktop, Earth, and mobile for days, causing public embarrassment in local press.
- **PROOF:** Luke Schwartz (Google TechTalks IMUG Meetup) on Google Maps/Earth/Mobile displaying 'MacGyver' for Samos, Greece for days after scraping a vandalized Wikipedia page past an inverted vandalism check. ([source](https://www.youtube.com/watch?v=GmGOXQSFDqQ))

### `LOC-120` — locale_resource_loader_design (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER architect an OS or application resource loader to permit only a single resource variant per base language/locale.
- **WHEN:** Designing platform localization resource-loading pipelines that resolve UI string tables by language tag (e.g., Hebrew, Arabic, or Japanese).
- **WHY:** A strict 1-bundle-per-language loader permanently blocks loading distinct user-selectable variants such as feminine vs. masculine UI strings in Hebrew/Arabic or simplified reading-level UI for 7–9-year-old children in Japanese.
- **PROOF:** Gilad Almosnino (Localization Academy Podcast #36) on Windows' resource loader blocking dual gender-specific Hebrew/Arabic UI bundles and blocking a child-readable Japanese UI variant. ([source](https://www.youtube.com/watch?v=K3R6W20s29M))

### `LOC-143` — medical_interpreting_false_cognates (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER rely on ad-hoc bilingual staff or surface cognate matching during emergency medical triage across dialects
- **WHEN:** Obtaining acute symptom etiology from limited-English-proficiency patients or families in emergency or ICU intake
- **WHY:** False cognates carry divergent clinical schemas across regional dialects ('intoxicado' denotes food/chemical poisoning in Cuban Spanish rather than substance abuse), locking clinicians onto an overdose protocol and suppressing diagnostic imaging for time-critical neurological events.
- **PROOF:** In the January 22, 1980 Willie Ramirez case in South Florida, hospital staff interpreted the Cuban Spanish term 'intoxicado' (sickened by bad food/toxin) as English 'intoxicated' (drug overdose), delaying neurological workup for an intracerebellar hemorrhage until permanent quadriplegia and a $71 million settlement. ([source](https://accessmultilingual.com/resources/willie-ramirez-the-cost-of-mistranslation))

### `LOC-059` — interlinear_gloss_notation (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** NEVER use hyphens in an interlinear gloss for grammatical features fused within one source morpheme, and NEVER allow mismatched hyphen counts between source and gloss lines.
- **WHEN:** Authoring, parsing, or validating linguistic interlinear morphemic glosses in documentation, corpora, or NLP datasets.
- **WHY:** Under the Leipzig Glossing Rules, hyphens strictly align 1-to-1 with segmentable source morphemes while periods join multiple target gloss elements fused into a single source morpheme; violating hyphen parity or adding trailing dots on abbreviations corrupts morphological segmentation alignment.
- **PROOF:** Leipzig Glossing Rules cited on Linguistics.SE ('Where this notation comes from and what it means'), contrasting 'am-ō' -> 'love-1P.SING.PRES' and 'çık-mak' -> 'come.out-INF' and flagging non-standard trailing periods like 'plr.'. ([source](https://linguistics.stackexchange.com/questions/28868/where-this-notation-comes-from-and-what-it-means))

### `LOC-144` — safety_critical_mitigated_speech (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** NEVER convey life-critical operational urgency using polite hedged phrasing or non-standard synonyms instead of binary emergency keywords
- **WHEN:** Subordinate or non-native operators communicate escalating resource exhaustion or safety threats to external controllers
- **WHY:** Polite deference and mitigated phrasing ('priority', 'running out') lack binding procedural trigger weight in low-context regulatory environments like US ATC, where controllers treat hedged requests as routine congestion traffic until complete system exhaustion.
- **PROOF:** NTSB Report AAR-91-04 (DCA90MA019) on Avianca Flight 052 (January 25, 1990, Cove Neck, NY; 73 fatalities) found that after 1 hour 17 minutes of holding, the crew told JFK ATC they were 'running out of fuel' and requested 'priority' without declaring an 'emergency,' resulting in four-engine fuel exhaustion 16 miles from the airport. ([source](https://www.ntsb.gov/investigations/Pages/DCA90MA019.aspx))

## Tier A — Empirical Failure Modes & Postmortems (43)

### `LOC-066` — mt_stale_preference_dpo (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:ml_eval_repro`)
- **DON'T:** NEVER run standard DPO on legacy human post-edits from an older MT model after upgrading to a stronger base model.
- **WHEN:** When aligning an upgraded MT model using historical post-edits generated from a weaker predecessor system.
- **WHY:** Under the Stale Preference problem, the newer base model may already surpass the legacy post-edits; standard sequence-level DPO increases the likelihood of inferior legacy post-edits, erodes existing model quality, and lacks the per-token control needed to fix localized translation errors.
- **PROOF:** StalePO: Anchored Token-Level Preference Optimization using Legacy Post-Edits in Machine Translation (arXiv:2609.16340v1): standard DPO degrades upgraded models on English-to-Hindi and English-to-Turkish localization data under the Stale Preference problem. ([source](http://arxiv.org/abs/2609.16340v1))

### `LOC-077` — nmt_encoder_representation_analysis (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:ml_eval_repro`)
- **DON'T:** DO NOT assume Transformer NMT encoders outperform recurrent NMT encoders on syntactic structure representation solely because they capture stronger lexical semantics.
- **WHEN:** Selecting between Transformer and recurrent NMT architectures or probing encoder hidden states for syntactic vs. lexical properties
- **WHY:** Lexical semantic clustering in Transformer encoder hidden states does not automatically translate into superior syntactic representation; relying on Transformer encoders under the assumption of uniform syntactic superiority risks mischaracterizing or under-capturing underlying syntactic structure compared to recurrent encoders.
- **PROOF:** An Intrinsic Nearest Neighbor Analysis of Neural Machine Translation Architectures (arXiv:1907.03885v1): intrinsic nearest-neighbor evaluation of encoder hidden states against word embeddings, WordNet entries, and syntactic structures showed Transformers are superior at lexical semantics but not necessarily better at capturing underlying syntax. ([source](http://arxiv.org/abs/1907.03885v1))

### `LOC-123` — database_collation_locale (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:sql_db_repro`)
- **DON'T:** NEVER assume PostgreSQL collation version tracking protects functional indexes, CHECK constraints, or ILIKE queries from OS glibc upgrades.
- **WHEN:** When upgrading glibc on a Linux host running PostgreSQL with locale-dependent functional indexes, regex character classes, or text CHECK constraints.
- **WHY:** PostgreSQL tracks version numbers for LC_COLLATE in pg_collation and pg_database, but does NOT version LC_CTYPE, which governs lower(), upper(), ILIKE, and [[:alpha:]]. When glibc reclassifies code points as letters or alters lower() mappings, functional indexes silently miss rows and stored data violates CHECK rules with zero mismatch warnings.
- **PROOF:** Percona's glibc 2.28 vs 2.34 audit (Case 4) compared the full Unicode catalog across two nodes and showed unversioned LC_CTYPE drift changing lower() outputs and alphabetic classification, breaking lower(login) functional indexes and invalidating historical CHECK constraints forbidding letters without triggering any version warning. ([source](https://www.percona.com/blog/ten-ways-a-glibc-change-can-break-your-postgresql-cluster/))

### `LOC-124` — database_collation_locale (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:sql_db_repro`)
- **DON'T:** DO NOT rely on REINDEX DATABASE to repair PostgreSQL string-keyed range-partitioned tables after a glibc collation change.
- **WHEN:** When upgrading glibc beneath PostgreSQL range-partitioned tables whose partition key is a locale-collated text, varchar, char, or citext column.
- **WHY:** Rows stay physically located in the partition selected by the old glibc sort order at INSERT time, while partition pruning uses the live OS collation to pick which partitions to scan. Because REINDEX only rebuilds indexes inside existing partitions and never moves heap tuples between partitions, pruned queries silently return missing rows and new duplicates route to another partition.
- **PROOF:** Percona's glibc 2.28-to-2.34 reproduction (Case 7) showed string 'waa000' sorted before boundary 'vz' under glibc 2.28 and after 'vz' under 2.34, causing partition pruning to skip the lower partition and hide existing rows until rows are manually deleted from old partitions and reinserted into the parent table. ([source](https://www.percona.com/blog/ten-ways-a-glibc-change-can-break-your-postgresql-cluster/))

### `LOC-121` — grammatical_gender_and_nlp_feedback (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT collapse grammatically gendered languages into a single masculine-default UI string stream when downstream MT, autocomplete, or spellcheck models train on those strings.
- **WHEN:** Localizing UI copy for grammatically gendered languages (such as Hebrew or Arabic) across platforms whose strings feed machine translation, text prediction, or spell-checking corpora.
- **WHY:** Masculine-only UI strings exclude female users in direct interaction and poison the training/reference corpora used by MT, text prediction, and spell-checking, degrading linguistic accuracy across all downstream language technologies.
- **PROOF:** Gilad Almosnino (Chairman of Hebrew Support Committee at Standards Institution of Israel, Localization Academy Podcast #36) on single-gender UI strings hurting both user inclusivity and downstream MT, text prediction, and spellcheck accuracy. ([source](https://www.youtube.com/watch?v=K3R6W20s29M))

### `LOC-069` — mt_discourse_evaluation (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:ml_eval_repro`)
- **DON'T:** DO NOT omit Rhetorical Structure Theory (RST) parse-tree nuclearity from MT evaluation metrics when targeting human correlation.
- **WHEN:** When developing or combining automatic MT evaluation metrics for segment-level and system-level alignment with human judgments.
- **WHY:** Existing lexical and sentence-level MT metrics miss sentence-level discourse structure; evaluating RST parse-tree similarity via all-subtree kernels shows discourse structure provides complementary signal, and nuclearity carries stronger quality signal than relation type alone.
- **PROOF:** Discourse Structure in Machine Translation Evaluation (arXiv:1710.01504v1): combining RST all-subtree kernels improved human judgment correlation across metrics (supporting WMT-14 winner DiscoTKparty), with nuclearity proving more useful than relation type. ([source](http://arxiv.org/abs/1710.01504v1))

### `LOC-070` — slavic_long_distance_agreement (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:ml_eval_repro`)
- **DON'T:** NEVER use pure phrase-based SMT for morphologically rich Slavic languages when long-distance agreement is required.
- **WHEN:** When translating from English into morphologically rich Slavic languages such as Croatian with sentence-level agreement dependencies.
- **WHY:** Pure phrase-based SMT only models short phrase-level dependencies and breaks down on long-distance sentence-level morphological agreement, producing more than double the errors of neural MT; additionally, evaluation requires a Slavic-tailored MQM taxonomy rather than generic error categories.
- **PROOF:** Quantitative Fine-Grained Human Evaluation of Machine Translation Systems: a Case Study on English to Croatian (arXiv:1802.01451v1): NMT reduced pure phrase-based SMT MQM errors by 54%, with phrase-based SMT specifically failing on long-distance sentence-level agreement. ([source](http://arxiv.org/abs/1802.01451v1))

### `LOC-071` — nmt_adversarial_keyword_injection (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:ml_eval_repro`)
- **DON'T:** NEVER assume preserved source-sentence semantic similarity protects NMT models from targeted output keyword injection.
- **WHEN:** When running neural machine translation models on untrusted external inputs without adversarial robustness defenses.
- **WHY:** Adversaries can solve a joint optimization combining an adversarial loss and a source-similarity loss via gradient projection in embedding space, crafting minor input perturbations that preserve source-domain similarity while forcing a predefined target keyword into the translated output.
- **PROOF:** Targeted Adversarial Attacks against Neural Machine Translation (arXiv:2303.01068v1): embedding-space gradient projection injected predefined keywords into >75% of translations while preserving source similarity, outperforming Seq2Sick. ([source](http://arxiv.org/abs/2303.01068v1))

### `LOC-075` — interactive_nmt_online_adaptation (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:ml_eval_repro`)
- **DON'T:** DO NOT deploy NMT models in static offline mode for interactive human post-editing in specialized domains like patents.
- **WHEN:** When integrating NMT into interactive computer-assisted translation workflows where post-editors repeatedly correct domain texts.
- **WHY:** A static NMT model fails to incorporate immediate user corrections across consecutive segments, forcing post-editors to repeatedly fix the same domain-specific errors and resulting in significantly higher human effort (hTER, hBLEU, KSMR) and worse alignment with professional translations.
- **PROOF:** A User-Study on Online Adaptation of Neural Machine Translation to Human Post-Edits (arXiv:1712.04853v3): 29-subject patent study (~4,500 interactions) proved online adaptation significantly reduced hTER, hBLEU, and KSMR effort and improved BLEU/TER over static NMT. ([source](http://arxiv.org/abs/1712.04853v3))

### `LOC-088` — low_resource_llm_adaptation (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:ml_eval_repro`)
- **DON'T:** DO NOT skip Turkish continual pretraining before instruction fine-tuning when adapting multilingual LLMs for Turkish question-answering.
- **WHEN:** Adapting open-source multilingual base LLMs to Turkish question-answering under cost, privacy, or regulatory constraints.
- **WHY:** Without a continual pretraining stage on Turkish corpora prior to instructional fine-tuning, multilingual representations remain misaligned with Turkish syntax and semantics, producing consistently worse automatic and human-evaluated QA accuracy across tested models.
- **PROOF:** Performance Comparison of Turkish Language Models (arXiv:2404.17010v1): empirical evaluation of 7 open-source models on Turkish QA showing continual pretraining before instruction tuning outperforms direct instruction tuning. ([source](http://arxiv.org/abs/2404.17010v1))

### `LOC-089` — llm_evaluation_transfer (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:ml_eval_repro`)
- **DON'T:** NEVER use Turkish in-context learning (ICL) scores as a proxy to rank or select open-source LLMs for Turkish question-answering.
- **WHEN:** Benchmarking multilingual or Turkish language models across both contextual learning and question-answering datasets.
- **WHY:** Empirical comparison of seven language models on Turkish contextual learning and QA tasks shows that in-context learning performance does not correlate closely with question-answering performance, so gating model selection on ICL metrics mispredicts QA quality.
- **PROOF:** Performance Comparison of Turkish Language Models (arXiv:2404.17010v1): 7-model automatic and human evaluation finding that in-context learning performances are not closely related to Turkish question-answering performances. ([source](http://arxiv.org/abs/2404.17010v1))

### `LOC-090` — turkish_asr_fine_tuning (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:ml_eval_repro`)
- **DON'T:** DO NOT deploy Wav2Vec2-XLS-R-300M fine-tuned on small Turkish corpora like Common Voice v11.0 when Whisper-Small is viable.
- **WHEN:** Fine-tuning pre-trained multilingual speech-to-text models on low-volume Turkish datasets for transcription including call center audio.
- **WHY:** Under small-dataset Turkish fine-tuning on Mozilla Common Voice v11.0, Wav2Vec2-XLS-R-300M degrades to a Word Error Rate (WER) of 0.28 versus 0.16 for Whisper-Small, imposing a 12-point absolute WER penalty before encountering out-of-domain call center acoustics.
- **PROOF:** Performance Comparison of Pre-trained Models for Speech-to-Text in Turkish: Whisper-Small and Wav2Vec2-XLS-R-300M (arXiv:2307.04765v1): fine-tuned on Mozilla Common Voice v11.0 Turkish and tested on held-out call center records, Wav2Vec2-XLS-R-300M scored 0.28 WER vs Whisper-Small's 0.16 WER. ([source](http://arxiv.org/abs/2307.04765v1))

### `LOC-091` — cross_lingual_retrieval_embeddings (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:ml_eval_repro`)
- **DON'T:** DO NOT use Turkish embedding models trained solely for NLI or Semantic Textual Similarity (STS) directly for passage retrieval.
- **WHEN:** Deploying Turkish dense retrieval encoders such as base TurkEmbed on asymmetric query-document search benchmarks like MS MARCO TR or Scifact TR.
- **WHY:** NLI and STS representations optimize symmetric sentence-pair similarity rather than asymmetric query-to-passage ranking, requiring task-specific retrieval fine-tuning with multiple negatives ranking loss and Matryoshka representation learning on MS MARCO TR to achieve SOTA retrieval.
- **PROOF:** TurkEmbed4Retrieval: Turkish Embedding Model for Retrieval Task (arXiv:2511.07595v1): base NLI/STS TurkEmbed required fine-tuning on MS MARCO TR with Matryoshka representation learning and tailored multiple negatives ranking loss to reach SOTA Turkish retrieval. ([source](http://arxiv.org/abs/2511.07595v1))

### `LOC-092` — turkish_scientific_retrieval (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:ml_eval_repro`)
- **DON'T:** DO NOT default to Turkish ColBERT over Matryoshka- and MNR-loss-tuned dense embeddings on Turkish scientific claim retrieval.
- **WHEN:** Evaluating or selecting Turkish retrieval architectures for claim-evidence retrieval workloads such as the Scifact TR dataset.
- **WHY:** Turkish colBERT underperforms retrieval-specialized TurkEmbed4Retrieval (fine-tuned on MS MARCO TR with Matryoshka representation learning and tailored multiple negatives ranking loss) by 19.26% on key Scifact TR retrieval metrics.
- **PROOF:** TurkEmbed4Retrieval: Turkish Embedding Model for Retrieval Task (arXiv:2511.07595v1): TurkEmbed4Retrieval outperforms Turkish colBERT by 19.26% on key retrieval metrics for the Scifact TR dataset. ([source](http://arxiv.org/abs/2511.07595v1))

### `LOC-093` — domain_specific_legal_nlp (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:ml_eval_repro`)
- **DON'T:** DO NOT use general-purpose Turkish encoders or single-strategy MLM on Turkish court decisions without legal WordPiece tokenization and hybrid DAPT.
- **WHEN:** Training or deploying encoder models for Turkish legal cloze prediction, court-decision structural segmentation, legal NER, or judgment prediction.
- **WHY:** General-purpose Turkish tokenizers and single-objective pre-training miss domain legal vocabulary and multi-token statutory phrases, underperforming a 48K WordPiece legal encoder trained on 19 GB of legal text with mixed Whole-Word, Token Span, Word Span, and targeted Keyword Masking (84.40% Legal Cloze Top-1, 92.8% segmentation pass rate).
- **PROOF:** HUKUKBERT: Domain-Specific Language Model for Turkish Law (arXiv:2604.04790v2): 48K WordPiece + 19 GB hybrid DAPT beats all general-purpose and existing domain-specific Turkish baselines, reaching 84.40% Top-1 on Legal Cloze and 92.8% pass rate on court-decision segmentation. ([source](http://arxiv.org/abs/2604.04790v2))

### `LOC-096` — native_language_identification (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:ml_eval_repro`)
- **DON'T:** DO NOT strip function words or rely solely on L2-English transfer heuristics when performing Native Language Identification on L2 Turkish writing.
- **WHEN:** Classifying a writer's L1 (such as Albanian, Arabic, or Persian) from non-native Turkish essays in learner corpora like the Turkish Learner Corpus.
- **WHY:** Most prior NLI assumptions target L2 English, whereas L2 Turkish exhibits distinct L1-specific transfer effects from Albanian, Arabic, and Persian; combining structural Part-of-Speech n-grams with retained function words in a hybrid model on cleaned learner data captures syntactic cues lost by function-word stripping.
- **PROOF:** Turkish Native Language Identification V2 (arXiv:2307.14850v6): comparison of structural POS n-gram vs hybrid function-word models on a cleaned Turkish Learner Corpus (Albanian, Arabic, Persian L1s) demonstrating L1-specific transfer effects. ([source](http://arxiv.org/abs/2307.14850v6))

### `LOC-104` — turkish_lexical_vs_dense_ir (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:ml_eval_repro`)
- **DON'T:** DO NOT replace BM25 with a smaller non-English dense embedding model without benchmarking lexical retrieval on the target domain.
- **WHEN:** Designing first-stage retrieval over Turkish financial legislation or terminology-heavy non-English regulatory text.
- **WHY:** Lexical exact-match signals in specialized Turkish statutory text remain stronger than smaller dense models: on TR-FinReg article-level retrieval, classical BM25 achieved 82.7 nDCG@10 and outperformed the 1B-parameter Turkish model Bilge-embedding-1B (77.2) by 5.5 points.
- **PROOF:** From general benchmarks to domain-specific retrieval: evaluating Bilge-embedding-1B and competing models on Turkish financial legislation (arXiv:2612.25729v1) reported BM25 scoring 82.7 nDCG@10 vs. 77.2 for Bilge-embedding-1B on TR-FinReg. ([source](http://arxiv.org/abs/2612.25729v1))

### `LOC-105` — multilingual_ir_evaluation (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:ml_eval_repro`)
- **DON'T:** NEVER generalize embedding model superiority from structural sub-tasks like heading-to-body matching to full question retrieval.
- **WHEN:** Evaluating Turkish or domain-specific retrievers across benchmarks that include both structural alignment and natural-language QA.
- **WHY:** A retriever can rank first on structural heading-to-body alignment while severely underperforming on user-question retrieval; Bilge-embedding-1B ranked first on heading-to-body matching yet trailed Qwen3-Embedding-8B by 10.4 nDCG@10 points on TR-FinReg article-level question retrieval.
- **PROOF:** From general benchmarks to domain-specific retrieval: evaluating Bilge-embedding-1B and competing models on Turkish financial legislation (arXiv:2612.25729v1) observed Bilge-embedding-1B ranking first in heading-to-body retrieval while scoring 77.2 vs. 87.6 on question-to-article retrieval. ([source](http://arxiv.org/abs/2612.25729v1))

### `LOC-106` — legal_document_chunk_scoring (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:ml_eval_repro`)
- **DON'T:** DO NOT omit maximum-article score aggregation when adapting article-level Turkish embeddings to document-level legal retrieval.
- **WHEN:** Retrieving full multi-article legal instruments using dense embedding models evaluated on Recall@1.
- **WHY:** Legal instruments contain many articles of which only a subset answer a query; aggregating document relevance by taking the maximum article score consistently improved document-level Recall@1 across all ten evaluated embedding models.
- **PROOF:** From general benchmarks to domain-specific retrieval: evaluating Bilge-embedding-1B and competing models on Turkish financial legislation (arXiv:2612.25729v1) showed taking the maximum article score improved document-level Recall@1 for all 10 tested embedding models. ([source](http://arxiv.org/abs/2612.25729v1))

### `LOC-107` — legal_corpus_chunking (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:ml_eval_repro`)
- **DON'T:** NEVER treat higher source-article overlap from short fixed windows (e.g., 64 words) as a proxy for complete evidence retrieval.
- **WHEN:** Choosing indexing granularity between short sliding windows and whole articles under a fixed 1024-word retrieval budget in legal QA.
- **WHY:** Across 723 uniquely aligned TR-FinReg questions, 64-word windows achieved higher partial source-article overlap within a 1024-word budget, whereas indexing whole articles more often supplied the complete supporting text for all 11 systems (rising from 88.5% to 93.5% for Qwen3-Embedding-8B).
- **PROOF:** From general benchmarks to domain-specific retrieval: evaluating Bilge-embedding-1B and competing models on Turkish financial legislation (arXiv:2612.25729v1) analyzed 723 uniquely aligned questions and found whole articles improved Qwen3-Embedding-8B complete coverage from 88.5% to 93.5%. ([source](http://arxiv.org/abs/2612.25729v1))

### `LOC-108` — cross_lingual_reranking_pipeline (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:ml_eval_repro`)
- **DON'T:** DO NOT treat first-stage retriever score gaps as fixed indicators of final end-to-end retrieval separation after reranking.
- **WHEN:** Evaluating BM25 and dense embedding models within a two-stage Turkish legal retrieval pipeline that includes a reranker.
- **WHY:** Second-stage reranking substantially compresses initial retriever differences: on a 500-question TR-FinReg evaluation subset, reranking narrowed the score range across first-stage systems from 12.5 points down to 4.9 points.
- **PROOF:** From general benchmarks to domain-specific retrieval: evaluating Bilge-embedding-1B and competing models on Turkish financial legislation (arXiv:2612.25729v1) measured reranking narrowing the first-stage score range from 12.5 to 4.9 points on 500 questions. ([source](http://arxiv.org/abs/2612.25729v1))

### `LOC-125` — database_collation_locale (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:sql_db_repro`)
- **DON'T:** NEVER assume non-B-tree PostgreSQL indexes (partial, GiST, or BRIN) are immune to or loudly fail under glibc collation upgrades.
- **WHEN:** When operating PostgreSQL partial indexes with text predicates, GiST text indexes, or BRIN min/max text indexes across an OS glibc upgrade.
- **WHY:** Partial index predicates evaluate only at write time so stale rows remain indexed after violating the predicate; GiST returns plausible non-zero partial subsets that mask corruption; and wide-range BRIN block-group min/max bounds appear healthy until entire block ranges get pruned away.
- **PROOF:** In Percona's glibc 2.28-to-2.34 benchmark (Case 5), a partial index WHERE w < 'vz' still returned 19,232 rows when nearly 10,000 violated its own predicate, GiST returned plausible partial subsets instead of zero, and BRIN silently dropped rows across 206 of 2,704 three-letter prefixes (such as 'vfx'). ([source](https://www.percona.com/blog/ten-ways-a-glibc-change-can-break-your-postgresql-cluster/))

### `LOC-126` — database_collation_locale (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:sql_db_repro`)
- **DON'T:** NEVER leave locale-dependent CHECK constraints, STORED generated columns, or materialized views unvalidated after a glibc collation upgrade.
- **WHEN:** When upgrading glibc on PostgreSQL schemas containing text comparison CHECK constraints, STORED generated columns, or materialized views.
- **WHY:** PostgreSQL evaluates CHECK constraints only on insert or validation, treats text comparison as immutable in pg_catalog so STORED generated columns persist a one-time value, and snapshots materialized views. None are re-evaluated on restarts, upgrades, or REINDEX, leaving invalid data marked valid.
- **PROOF:** Percona's glibc audit (Cases 8 and 9) demonstrated that stored rows violating text CHECK constraints stay marked valid until recreated NOT VALID and checked via VALIDATE CONSTRAINT, while STORED generated columns silently diverge from live re-evaluation of the exact same expression. ([source](https://www.percona.com/blog/ten-ways-a-glibc-change-can-break-your-postgresql-cluster/))

### `LOC-127` — database_collation_locale (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:sql_db_repro`)
- **DON'T:** NEVER allow production writes before reindexing UNIQUE or EXCLUDE text indexes after a glibc upgrade, nor assume sequential scans stay invariant.
- **WHEN:** When resuming PostgreSQL write traffic or executing text range queries after an OS or container glibc upgrade (e.g., glibc 2.28 or 2.34).
- **WHY:** UNIQUE and EXCLUDE constraints probe B-tree indexes using the new glibc rules and miss existing keys stored under old sort orders, admitting duplicates that then cause REINDEX to fail until manually deleted. Even unindexed sequential scans change row counts when collation equivalence classes shift.
- **PROOF:** Percona (Cases 2, 6, and A) documented UNIQUE and EXCLUDE constraints admitting conflicting duplicates that subsequently block REINDEX, and showed an unindexed sequential scan for w >= 'wa' AND w < 'wb' dropping from 775 rows under glibc 2.28 to 388 rows under glibc 2.34 (losing 387 'V'-prefixed rows). ([source](https://www.percona.com/blog/ten-ways-a-glibc-change-can-break-your-postgresql-cluster/))

### `LOC-131` — unicode_case_folding (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** NEVER rely on JS RegExp /i (even with /u), locale-dependent .toUpperCase(), or lossy ASCII folding for Turkish/Azerbaijani identifiers or auth checks.
- **WHEN:** When matching identifiers, regex patterns, search queries, or authentication keys across English and Turkish/Azerbaijani (tr/az) text.
- **WHY:** Turkish and Azerbaijani separate dotted i/İ from dotless ı/I, so JS /i regexes fail to equate them even under Unicode mode, tr-TR uppercasing turns ASCII 'file' into 'FİLE', and folding Turkish characters to ASCII collapses distinct lexical words in authentication lookups.
- **PROOF:** Node v20.15.1 (ICU 74.2) verification showed both /İSTANBUL/i.test('istanbul') and /istanbul/i.test('İSTANBUL') return false even with the u flag, 'file'.toLocaleUpperCase('tr-TR') outputs 'FİLE', and ASCII-folding merges distinct Turkish words 'kır' and 'kir'. ([source](https://yemre.com.tr/en/blog/turkish-i-problem/))

### `LOC-063` — nmt_beam_search_decoding (`SCAR-S2` · `CRAFT` · `CODE-PROVABLE:ml_eval_repro`)
- **DON'T:** NEVER use a fixed-width beam size in left-to-right NMT decoding without score-adaptive candidate pruning.
- **WHEN:** When decoding left-to-right neural machine translation outputs under latency or compute budgets.
- **WHY:** A fixed candidate count wastes compute expanding hypotheses whose scores are much worse than the current best while dropping near-best hypotheses outside the top-k cutoff; simply increasing beam size slows decoding, whereas score-dependent variable candidate sizing prevents wasted expansion without quality loss.
- **PROOF:** Beam Search Strategies for Neural Machine Translation (arXiv:1702.01806v2): variable score-dependent candidate sizing achieved up to 43% decoder speedup on German-English and Chinese-English without losing translation quality. ([source](http://arxiv.org/abs/1702.01806v2))

### `LOC-065` — mt_benchmark_subset_selection (`SCAR-S2` · `CRAFT` · `CODE-PROVABLE:ml_eval_repro`)
- **DON'T:** DO NOT rely on lexical or embedding-based subset selection alone when sampling MT evaluation sets for rare categories.
- **WHEN:** When curating a fixed-budget MT evaluation subset intended to cover rare linguistic categories and document coherence.
- **WHY:** Lexical and embedding-based selectors optimize surface or semantic diversity without targeting explicit locale style-guide taxonomy categories, underrepresenting rare rule-governed and contextual edge cases that actually separate MT systems in production.
- **PROOF:** TACTICS: Taxonomy-Aware Intelligent Corpus Sampling for Machine Translation (arXiv:2609.17956v3): taxonomy-aware optimization outperformed both lexical and embedding-based selection on rare-category coverage across four directions. ([source](http://arxiv.org/abs/2609.17956v3))

### `LOC-067` — mt_stalepo_ablation_coupling (`SCAR-S2` · `CRAFT` · `CODE-PROVABLE:ml_eval_repro`)
- **DON'T:** DO NOT apply downward likelihood movement, base-response anchoring, or token-level KL penalties in isolation on stale MT post-edits.
- **WHEN:** When optimizing an MT policy using legacy human post-edits where fresh preference collection is prohibitively expensive.
- **WHY:** Ablations demonstrate that each mechanism in isolation leaves model performance indistinguishable from the base model; downward likelihood movement on both responses, anchoring to the policy's own base response, and token-level KL constraints are jointly necessary to convert stale feedback into style and fluency gains.
- **PROOF:** StalePO (arXiv:2609.16340v1): isolated ablations are indistinguishable from the base model, whereas combining all three increases segments passing all LLM-as-judge MQM checks by 14.9 pp (En-Hi) and 4.6 pp (En-Tr), and human checks by 13.8 pp (En-Hi). ([source](http://arxiv.org/abs/2609.16340v1))

### `LOC-068` — smt_divergent_word_order (`SCAR-S2` · `CRAFT` · `CODE-PROVABLE:ml_eval_repro`)
- **DON'T:** DO NOT train hierarchical SMT baselines without semantically enriched target-side syntactic tags on divergent-order pairs.
- **WHEN:** When building statistical machine translation systems for low-resource languages with word order differing from English.
- **WHY:** Linguistically naive phrase or hierarchical models (such as Hiero) lack joint syntactic and semantic constraints on the target side, preventing accurate structural reordering and sense selection across divergent word-order language pairs.
- **PROOF:** Semantically-Informed Syntactic Machine Translation: A Tree-Grafting Approach (arXiv:1409.7085v1): linguistically naive Hiero baseline significantly trailed semantically-informed syntactic tree-grafting on the NIST 2009 Urdu-English task. ([source](http://arxiv.org/abs/1409.7085v1))

### `LOC-073` — unicode_homograph_attack_detection (`SCAR-S2` · `CRAFT` · `CODE-PROVABLE:ml_eval_repro`)
- **DON'T:** NEVER classify visual Unicode homograph domain attacks using only single-character Structural Similarity Index (SSIM) features.
- **WHEN:** When building automated detection systems to identify visually forged internationalized homograph domain names.
- **WHY:** Evaluating single-character visual similarity in isolation misses multi-character sequential patterns across the domain string, resulting in higher false-positive rates and lower detection accuracy than combining single-character SSIM with character N-gram sequence features in an ensemble model.
- **PROOF:** Improving Homograph Attack Classification (arXiv:2009.08006v1): augmenting Thao et al. (IFIP SEC'19) single-character SSIM features with 199 N-gram features via ensemble learning improved accuracy by 1.81% and cut false-positive rate by 2.15%. ([source](http://arxiv.org/abs/2009.08006v1))

### `LOC-078` — rnn_encoder_directional_asymmetry (`SCAR-S2` · `CRAFT` · `CODE-PROVABLE:ml_eval_repro`)
- **DON'T:** DO NOT treat forward and backward recurrent NMT encoder layers as symmetric sources for word semantics versus contextual features.
- **WHEN:** Extracting, probing, or pooling hidden states from a bidirectional/recurrent NMT encoder for lexical semantic vs. contextual representations
- **WHY:** Forward and backward recurrent layers specialize asymmetrically during NMT encoding—the backward layer retains stronger word-level semantic alignment while the forward layer encodes broader context—so pooling them blindly or tapping the forward layer for word semantics degrades semantic signal fidelity.
- **PROOF:** An Intrinsic Nearest Neighbor Analysis of Neural Machine Translation Architectures (arXiv:1907.03885v1): nearest-neighbor inspection of recurrent encoder hidden states found that the backward recurrent layer learns more about word semantics whereas the forward recurrent layer encodes more context. ([source](http://arxiv.org/abs/1907.03885v1))

### `LOC-080` — medical_terminology_instruction_tuning (`SCAR-S2` · `CRAFT` · `CODE-PROVABLE:ml_eval_repro`)
- **DON'T:** DO NOT fine-tune or run LLMs on medical translation without injecting specialized medical dictionary terminology into instruction-formatted training data.
- **WHEN:** Adapting LLMs for specialized medical translation where consistent rendering of domain terminology is required by translators, researchers, or end users
- **WHY:** Terminology consistency is critical in specialized domains and baseline LLMs lack sufficient grounding in domain lexicons; omitting dictionary-derived terminology from instruction-formatted fine-tuning datasets leaves translation quality and terminology consistency significantly below terminology-tuned instruction LLMs.
- **PROOF:** Instruction-tuned Large Language Models for Machine Translation in the Medical Domain (arXiv:2408.16440v2): introducing terminology from specialized medical dictionaries into instruction-formatted fine-tuning datasets yields instruction-tuned LLMs that significantly outperform baseline LLMs on automatic metrics. ([source](http://arxiv.org/abs/2408.16440v2))

### `LOC-129` — database_collation_locale (`SCAR-S2` · `CRAFT` · `CODE-PROVABLE:sql_db_repro`)
- **DON'T:** NEVER upgrade a Linux distribution or container base image over an existing PostgreSQL data directory using libc collations without reindexing.
- **WHEN:** When upgrading OS packages or container base images beneath an existing PostgreSQL data directory on text, varchar, char, or citext columns.
- **WHY:** PostgreSQL defaults to OS-provided glibc collations, so keeping the persisted B-tree files across an OS glibc jump desynchronizes on-disk index key order from runtime comparison rules, causing wrong ORDER BY results, missed equality lookups, and duplicate entries unless C, POSIX, or ICU collations are used.
- **PROOF:** Crunchy Data documented glibc 2.28 transitions across Ubuntu 18.10 (cosmic), RHEL/CentOS 8, and Debian 10 (buster) corrupting indexes on text, varchar, char, and citext columns while databases or columns using C, POSIX, or ICU collations remain unaffected. ([source](https://www.crunchydata.com/blog/glibc-collations-and-data-corruption))

### `LOC-051` — cross_linguistic_metrics_and_subtitling (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER use subtitle reading speed, word counts, or text-length ratios to claim one language is more information-dense or complete than another.
- **WHEN:** Auditing translation completeness, sizing UI/subtitle character budgets, or benchmarking information density across languages.
- **WHY:** Subtitles routinely drop dialogue and meaning; 'word' has no universal cross-linguistic definition; and languages trade overt connectives (German, Czech) or aspect/case morphology (Czech) against implicit reader inference (English), making raw word-count or pace comparisons invalid proxies for semantic density.
- **PROOF:** Linguistics.SE practitioner postmortem on English vs. Czech cohesion ('Is spoken English more efficient than other languages?') and Peter Roach's 'Some Languages are Spoken More Quickly Than Others'. ([source](https://linguistics.stackexchange.com/questions/2550/is-spoken-english-more-efficient-than-other-languages))

### `LOC-052` — multilingual_pos_tagging (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER hardcode English's four-way part-of-speech taxonomy (Verb, Noun, Adjective, Adverb) as a universal schema in multilingual NLP or translation databases.
- **WHEN:** Designing cross-linguistic lexical databases, POS taggers, or transfer grammars spanning non-European language families.
- **WHY:** Languages diverge into rigid systems that lack classes entirely (e.g., Hausa lacks Adjectives; Tuscarora collapses to V) and flexible systems that merge classes into single categories (e.g., German Adj/Adv, Quechua N/Adj/Adv, Samoan V/N/Adj/Adv), causing strict 4-class taggers to misclassify or fail lookup.
- **PROOF:** Hengeveld (1992a) typology cited in 'Word classes and parts of speech' (2001) on Linguistics.SE ('Are word classes universal?'), contrasting Wambon, Hausa, Tuscarora, German, Quechua, and Samoan. ([source](https://linguistics.stackexchange.com/questions/1138/are-word-classes-universal))

### `LOC-064` — mt_evaluation_corpus_sampling (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER evaluate MT system robustness using only random corpus samples without explicit style-guide taxonomy coverage.
- **WHEN:** When benchmarking large-scale MT systems under a fixed evaluation segment budget across locale conventions.
- **WHY:** Random samples inherit the distributional artifacts of how the corpus was assembled rather than spanning rule-governed conventions (terminology, punctuation, currency formatting) and context-dependent phenomena (tone, honorifics, document-level coherence), causing evaluations to miss rare categories, fail to recover true system rankings, or signal differences where none exist.
- **PROOF:** TACTICS: Taxonomy-Aware Intelligent Corpus Sampling for Machine Translation (arXiv:2609.17956v3): random sampling failed to guarantee coverage across rule-governed and contextual phenomena across four translation directions. ([source](http://arxiv.org/abs/2609.17956v3))

### `LOC-113` — geopolitical_locale_resolution (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER rank global Wikipedia article popularity above the user's active locale or local national language when choosing map landmark labels.
- **WHEN:** Resolving multilingual place-name labels for culturally or politically sensitive landmarks in post-conflict or formerly occupied regions.
- **WHY:** If global Wikipedia rank overrides the user's Latvian UI locale, a monument symbolizing Latvian independence in Riga gets labeled in Russian, creating a severe geopolitical and cultural affront to local users.
- **PROOF:** Luke Schwartz (Google TechTalks IMUG Meetup) on Google Maps labeling Riga's Monument (seen as a symbol of Latvian independence from the Soviet era) in Russian for Latvian users due to Wikipedia ranking. ([source](https://www.youtube.com/watch?v=GmGOXQSFDqQ))

### `LOC-116` — calendar_holiday_disambiguation (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT map an ambiguous English holiday or event string 1-to-1 into a target locale without disambiguating which historical date or event it refers to.
- **WHEN:** Localizing calendar holidays or country-specific commemorations where a single English umbrella phrase corresponds to multiple distinct target-language holidays.
- **WHY:** A 1-to-1 lookup picks the wrong historical commemoration—such as labeling Hungary's March 15th national day with the 1956 Revolution name—equivalent to wishing Americans 'Happy Memorial Day' on the 4th of July.
- **PROOF:** Luke Schwartz (Google TechTalks IMUG Meetup) on 'Hungarian National Day' mapping to the wrong Hungarian revolution on March 15th because one English phrase maps to two distinct Hungarian national days. ([source](https://www.youtube.com/watch?v=GmGOXQSFDqQ))

### `LOC-118` — target_length_parity_constraints (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER enforce strict English character-count or pixel-width parity on translators for agglutinative or longer target languages like Turkish.
- **WHEN:** Localizing mobile browser or constrained-viewport UI sentences where product teams mandate that translations occupy the exact same space as English.
- **WHY:** Because languages vary naturally in morphological length, forcing equal-space parity compels translators to abbreviate every single word in a sentence, reducing the UI copy to illegible fragments.
- **PROOF:** Luke Schwartz (Google TechTalks IMUG Meetup) on Google's Turkish mobile browser localization forcing translators into exact English space parity and producing sentences with every word abbreviated. ([source](https://www.youtube.com/watch?v=GmGOXQSFDqQ))

### `LOC-119` — bidi_architecture_lifecycle (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT treat BiDi (RTL) localization as a one-time launch checkmark or isolate it as a late-stage QA pass separated from core product design.
- **WHEN:** Shipping or redesigning UI frameworks and product experiences in right-to-left markets like Hebrew and Arabic after initial market entry.
- **WHY:** BiDi failures expose structural design assumptions rather than simple text bugs; discovering them in late QA forces disruptive late-stage design rewrites, and letting i18n/BiDi lag behind UI redesigns degrades product robustness.
- **PROOF:** Gilad Almosnino (20-year Microsoft BiDi/i18n veteran, Localization Academy Podcast #36) on major tech firms losing intentionality after initial launch and BiDi QA findings repeatedly requiring upstream product design changes. ([source](https://www.youtube.com/watch?v=K3R6W20s29M))

### `LOC-122` — i18n_staffing_and_automation_metrics (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT force senior BiDi/i18n specialists to spend their bandwidth writing routine QA automation scripts at the expense of early product-design intervention.
- **WHEN:** Managing localization engineering or BiDi QA teams under engineering metrics that pressure every QA-titled contributor to produce test automation.
- **WHY:** BiDi specialists create orders of magnitude more leverage by catching and fixing structural architectural/design flaws across locales before code freezes than by writing automated checks on top of a broken UI design.
- **PROOF:** Gilad Almosnino (Localization Academy Podcast #36) on struggling against managers demanding QA automation while his real impact came from driving cross-product architectural and design changes. ([source](https://www.youtube.com/watch?v=K3R6W20s29M))

### `LOC-117` — abbreviation_lqa_enforcement (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT skip LQA on single-letter tokens or short abbreviations even when developers provided accurate string descriptions.
- **WHEN:** Localizing compact token sets such as apparel sizes ('S', 'M', 'L') or status codes under tight vendor turnaround schedules.
- **WHY:** Hasty translators ignore developer context notes and expand single letters as days of the week—turning 'S / M / L' into 'Saturday / Medium / Large' or Chinese 'Sunday / Monday / Large'—which ships nonsensical UI labels.
- **PROOF:** Luke Schwartz (Google TechTalks IMUG Meetup) on 'S, M, L' (Small, Medium, Large) being translated as 'Saturday, Medium, Large' and Chinese 'Sunday, Monday, Large' despite developer string descriptions. ([source](https://www.youtube.com/watch?v=GmGOXQSFDqQ))

### `LOC-145` — non_gregorian_calendar_localization (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** NEVER apply manual +543 Buddhist Era year offsets inside UI state or parsers already configured for the Thai (th-TH) locale
- **WHEN:** Localizing date pickers, birth-date KYC checks, or temporal databases for Thai (th-TH) or non-Gregorian era calendars
- **WHY:** Modern OS/runtime Intl libraries automatically convert Gregorian years to Buddhist Era (CE + 543) under th-TH; layering a manual +543 conversion in application logic or round-trip state handlers compounds the shift (+1,086 or more) on each user interaction, corrupting stored dates centuries into the future.
- **PROOF:** Esri Calcite Design System Issue #6636 (March 23, 2023) documented that Thailand's Buddhist Era calendar is AD + 543 (e.g., 2023 CE = 2566 BE) and that repeatedly applying the +543 offset in a th-TH DatePicker compounded the year by +543 on every date selection. ([source](https://github.com/Esri/calcite-design-system/issues/6636))

## Tier B — Behavioral, Cognitive & Social Mechanics (4)

### `LOC-141` — cross_script_search_collation (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:sql_db_repro`)
- **DON'T:** NEVER persist or query macOS-originated Japanese text with SQL LIKE without normalizing both stored strings and search queries to NFC.
- **WHEN:** When building substring LIKE search over filenames or text ingested from macOS browsers/Finder containing Japanese dakuten or handakuten characters.
- **WHY:** NFD decomposes voiced and semi-voiced kana such as 'プ' (U+30D7) into base 'フ' (U+30D5) plus combining handakuten U+309A, whereas user keyboard input sends NFC 'プ', causing partial SQL LIKE queries to succeed on non-decomposed prefixes while failing silently on the full term.
- **PROOF:** A February 2026 Japanese production search postmortem documented SQL LIKE '%サン%' matching NFD-stored '資料サンプル' while LIKE '%サンプル%' and 'プル' returned zero rows because macOS stored 'プ' (U+30D7) decomposed as 'フ' + '゜' (U+30D5 + U+309A). ([source](https://zenn.dev/haru24/articles/nfc_nfd_problem?locale=en))

### `LOC-056` — toponym_localization (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER treat recent English exonym changes as purely phonetic corrections toward endonyms while ignoring political regime shifts and diplomatic intermediary languages.
- **WHEN:** Normalizing historical or geopolitical country names in knowledge graphs, media archives, or localization tables.
- **WHY:** Official and media exonyms track regime legitimacy and intermediary colonial/diplomatic languages (e.g., English mirroring French shifts between Kampuchea and Cambodia during the 1970s–1980s) while general public usage often stays fixed, causing entity-resolution mismatches across eras and registers.
- **PROOF:** Linguistics.SE case study of 'Kampuchea' vs. 'Cambodia' mirroring French diplomatic forms ('Royaume du Cambodge', 'État du Cambodge', 'République populaire du Kâmpŭchéa'). ([source](https://linguistics.stackexchange.com/questions/9942/why-kampuchea-%e2%86%92-cambodia))

### `LOC-111` — regional_dialect_qa (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT ship a single unified Latin American Spanish translation without screening idiomatic expressions across individual country dialects such as Chilean Spanish.
- **WHEN:** Localizing scheduling, action, or colloquial UI strings into a broad 'Latin American Spanish' locale intended to cover all Spanish-speaking LatAm markets.
- **WHY:** An idiom that is benign in Iberian and most LatAm Spanish can be a vulgar slang double entendre in one country—translating 'find a time' as 'encontrar un hueco' meant 'sexually find a hole' in Chile, sparking 'Google porn' blog backlash.
- **PROOF:** Luke Schwartz (Google TechTalks IMUG Meetup) on Google Calendar's 'find a time' feature being translated as 'encontrar un hueco' and triggering backlash in Chile. ([source](https://www.youtube.com/watch?v=GmGOXQSFDqQ))

### `LOC-055` — pragmatic_focus_translation (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** NEVER translate sentences solely at the lexical and syntactic surface level while discarding prosodic focus and pragmatic information structure.
- **WHEN:** Translating between languages that use different grammatical channels (e.g., intonational stress vs. word order) to mark topic and focus.
- **WHY:** Because languages deploy different toolkits across phonetics, morphology, and syntax, an English distinction carried by spoken stress must be forced into explicit word-order choices in languages like Latin (verb-first vs. subject-first vs. object-first), forcing constant trade-offs between under- and over-specification.
- **PROOF:** Linguistics.SE analysis of translating English spoken stress ('the dog is chasing the rat') into Latin word-order permutations ('Is there any formally recognised concept of a standard translation?'). ([source](https://linguistics.stackexchange.com/questions/43987/is-there-any-formally-recognised-concept-of-a-standard-translation))
