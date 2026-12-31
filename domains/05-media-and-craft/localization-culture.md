# Localization, Unicode & Culture (`87` constraints)

> Turkish İ/ı crash, mojibake, RTL/LTR bugs, MM/DD dates & face-loss norms  
> Pillar: [Media, Communication & Craft](README.md) · [Root](../../README.md)

## Tier S — Hard Laws, Proofs, Filings, Recalls, Exploits & Precedents (25)

### `LOC-049` — machine_translation_invertibility (`PRIMARY`)
- **DON'T:** NEVER use round-trip back-translation as an automated fidelity check or assume machine translation is mathematically invertible.
- **WHEN:** Validating MT output quality or building automated semantic-equivalence tests across language pairs.
- **WHY:** Natural-language vocabularies lack one-to-one bijection; a narrow word like French 'allumette' maps deterministically to English 'match', but reverse translation hits polysemy ('le match', 'associer', 'assortir') and context-free ambiguity ('I saw the match'), causing irreversible drift.
- **PROOF:** Linguistics.SE question on non-invertibility of machine translation ('Why don't you get back the original text...'), demonstrating asymmetric mapping between French 'allumette'/'le match' and English 'match'. ([source](https://linguistics.stackexchange.com/questions/26845/why-dont-you-get-back-the-original-text-when-you-use-translation-software-to-tr))

### `LOC-057` — locale_code_i18n (`PRIMARY`)
- **DON'T:** NEVER use the macro-code 'no' interchangeably with 'nb' (Bokmål) or 'nn' (Nynorsk) in locale configurations, currency formatters, or dual-variant Norwegian sites.
- **WHEN:** Configuring ISO 639-1 language codes, currency/number formatters, and translation fallbacks for Norwegian web applications.
- **WHY:** ISO code 'no' is an umbrella covering both Bokmål ('nb'), Nynorsk ('nn'), and uncoded dialects; conflating 'no' and 'nb' breaks currency formatting consistency (as observed against Norges Bank), labeling Bokmål text as 'nn' is outright invalid, and serving Bokmål-only sites under 'no' creates written-standard ambiguity where no neutral written form exists.
- **PROOF:** Linguistics.SE localization report on Norges Bank vs. Norwegian web portals ('Norwegian Translation Codes (no, nn, nb) - Which to use on a website?'), highlighting currency formatting divergence between 'no' and 'nb'. ([source](https://linguistics.stackexchange.com/questions/36784/norwegian-translation-codes-no-nn-nb-which-to-use-on-a-website))

### `LOC-059` — interlinear_gloss_notation (`PRIMARY`)
- **DON'T:** NEVER use hyphens in an interlinear gloss for grammatical features fused within one source morpheme, and NEVER allow mismatched hyphen counts between source and gloss lines.
- **WHEN:** Authoring, parsing, or validating linguistic interlinear morphemic glosses in documentation, corpora, or NLP datasets.
- **WHY:** Under the Leipzig Glossing Rules, hyphens strictly align 1-to-1 with segmentable source morphemes while periods join multiple target gloss elements fused into a single source morpheme; violating hyphen parity or adding trailing dots on abbreviations corrupts morphological segmentation alignment.
- **PROOF:** Leipzig Glossing Rules cited on Linguistics.SE ('Where this notation comes from and what it means'), contrasting 'am-ō' -> 'love-1P.SING.PRES' and 'çık-mak' -> 'come.out-INF' and flagging non-standard trailing periods like 'plr.'. ([source](https://linguistics.stackexchange.com/questions/28868/where-this-notation-comes-from-and-what-it-means))

### `LOC-081` — courtroom_simultaneous_interpretation (`PRIMARY`)
- **DON'T:** NEVER have an in-court interpreter re-translate recorded foreign-language video testimony live from scratch during jury deliberations without a fixed transcript or standardized rendering.
- **WHEN:** When a foreign-language (Spanish) videotaped interview is played at trial via simultaneous oral interpretation and later replayed at the jury's request during deliberations.
- **WHY:** Simultaneous oral interpretation of recorded audio/video is not deterministic across separate playbacks; during deliberations in Moreno v. State, the interpreter shifted the victim's Spanish statement from "after what happened" to "after that," introducing an evidentiary discrepancy into jury deliberations and prompting a defense accuracy objection.
- **PROOF:** Moreno v. State, 553 S.E.2d 387, 251 Ga. App. 352 (Ga. Ct. App. 2001) ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `LOC-082` — legal_translation_harmless_error (`PRIMARY`)
- **DON'T:** DO NOT expect minor lexical drift between an interpreter's trial translation and deliberation re-translation to win appellate reversal without demonstrating materiality.
- **WHEN:** When appealing a Georgia trial court's decision to allow a jury to hear a slightly altered live re-translation of a recorded Spanish interview during deliberations.
- **WHY:** Trial judges hold broad discretion over what evidence is admitted for jury review, and appellate courts affirm absent an abuse of discretion; the Georgia Court of Appeals held that changing "after what happened" to "after that" was not materially different and therefore not reversible error.
- **PROOF:** Moreno v. State, 553 S.E.2d 387, 251 Ga. App. 352 (Ga. Ct. App. 2001) ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `LOC-083` — criminal_procedure_interpreter_entitlement (`PRIMARY`)
- **DON'T:** DO NOT assume higher fluency in a non-English language legally entitles a criminal defendant to an interpreter throughout an entire proceeding under Texas Art. 38.30.
- **WHEN:** When a Texas criminal defendant is more fluent in Spanish than English during a guilty-plea proceeding where the defendant demonstrates an ability to speak and understand English.
- **WHY:** Tex. Code Crim. Proc. art. 38.30 mandates a sworn interpreter only when it is determined that the accused "does not understand and speak the English language"; under Flores v. State and Cantu v. State, greater fluency in Spanish alone does not trigger continuous interpreter entitlement if English comprehension is shown.
- **PROOF:** Cantu v. State, 716 S.W.2d 688 (Tex. App. Corpus Christi 1986) ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `LOC-084` — criminal_plea_language_access (`PRIMARY`)
- **DON'T:** DO NOT proceed through English plea questioning and admonishments without requesting translation if an interpreter is present on standby and full comprehension is lacking.
- **WHEN:** When a trial court provides a standby interpreter at a plea hearing, instructs the accused to ask for interpretation whenever anything is unclear, translates the indictment on request, and conducts subsequent admonishments in English.
- **WHY:** Once the court expressly invites the accused to request Spanish interpretation as needed, reads the indictment in Spanish upon request, and receives responsive answers to English plea admonishments without further translation requests, an appellate claim challenging the lack of an interpreter during the remainder of the proceedings fails.
- **PROOF:** Cantu v. State, 716 S.W.2d 688 (Tex. App. Corpus Christi 1986) ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `LOC-085` — forensic_translation_audit (`PRIMARY`)
- **DON'T:** DO NOT rely solely on the written English trial transcript or assume appellate counsel will preserve interpreter-error claims without reviewing the original trial audio recording.
- **WHEN:** When auditing or challenging the accuracy of courtroom interpretation of non-English (Hmong) witness testimony after a criminal jury conviction.
- **WHY:** The written trial transcript preserves only the English output of the court interpreters rather than the source-language Hmong testimony, so three bilingual Hmong experts on remand had to examine both the audio tape and the transcript to identify translation problems—and appellate counsel omitted the issue on direct appeal, forcing the defendant to raise it in a pro se supplemental brief.
- **PROOF:** State v. Her, 510 N.W.2d 218 (Minn. Ct. App. 1994) ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `LOC-086` — court_and_agency_interpreters (`PRIMARY`)
- **DON'T:** NEVER rely on an inmate's native Spanish language alone to establish a right to an interpreter in a New York prison disciplinary hearing
- **WHEN:** During New York Department of Correctional Services disciplinary proceedings and subsequent CPLR article 78 judicial review under 7 NYCRR 253.2 and 254.2 when institutional records mark the inmate as bilingual and staff testify to English-only communication
- **WHY:** Under 7 NYCRR 253.2 and 254.2, an interpreter is legally mandated only when an inmate cannot understand English, not as a native-language accommodation. When a correction counselor testifies to communicating solely in English and prison records list the inmate as bilingual, the court finds sufficient English fluency to understand and knowledgeably participate, rejecting the procedural challenge and confirming the disciplinary determination.
- **PROOF:** Rodriguez v. Murphy (N.Y. App. Div. June 23, 2005), citing 7 NYCRR 253.2, 254.2, Matter of Wan Zhang v. Murphy (1 AD3d 784), and Matter of Santiago v. Goord (253 AD2d 970) ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `LOC-087` — bilingual_educational_evaluation (`PRIMARY`)
- **DON'T:** DO NOT formulate an Individualized Education Program (IEP) or move for dismissal while leaving an ordered bilingual psychoeducational and speech/language evaluation unfunded or uncompleted
- **WHEN:** When a public school district under the Individuals with Disabilities Education Act (IDEA, 20 U.S.C. § 1414(a)(2)(A)) is subject to an administrative Hearing Officer's Decision (HOD) ordering bilingual psychoeducational and speech/language evaluations
- **WHY:** Failing to conduct a hearing-officer-ordered bilingual psychoeducational evaluation and subsequently failing to fund independent bilingual psychoeducational and speech/language evaluations under applicable reimbursement schedules (such as DCPS Superintendent's Directive 530.6) leaves the resulting IEP unsupported by full and appropriate evaluations under 20 U.S.C. § 1414(a)(2)(A). That evidentiary gap states a viable Free Appropriate Public Education (FAPE) denial claim under the IDEA, defeating the school district's motion to dismiss or for summary judgment.
- **PROOF:** Flores ex rel. J.F. v. District of Columbia, 437 F. Supp. 2d 22 (D.D.C. June 15, 2006), Civil Action No. 05-653(RBW) ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `LOC-001` — bidi_text_rendering (`ENCYC`)
- **DON'T:** NEVER render right-to-left (RTL) scripts such as Hebrew, Arabic, Urdu, or Persian using a unidirectional left-to-right (LTR) text engine.
- **WHEN:** Displaying RTL words or names (e.g., Hebrew "שרה") in UI labels, editors, or legacy rendering pipelines built for single-direction output.
- **WHY:** Unidirectional engines lay out glyphs strictly left-to-right, reversing visual character order (placing initial RTL letters on the wrong side) and destroying legibility and word identity.
- **PROOF:** Unidirectional display corruption of Hebrew RTL name "שרה" (sin on right, resh middle, heh left) in single-direction computer programs. ([source](https://en.wikipedia.org/wiki/Bidirectional_text))

### `LOC-002` — bidi_text_rendering (`ENCYC`)
- **DON'T:** DO NOT apply blanket RTL reversal to an entire Arabic, Urdu, or Persian text run without isolating embedded LTR spans.
- **WHEN:** Rendering or reversing Arabic, Urdu, or Persian strings containing mathematical expressions, numeric dates, numbers with units, or embedded English—or embedding Arabic inside English.
- **WHY:** Arabic and Arabic-derived scripts are bidirectional rather than purely RTL: numbers bearing units, numeric dates, formulas, and embedded English run LTR inside the RTL stream, so naive global reversal scrambles values, equations, and cross-script phrases.
- **PROOF:** Bidirectional embedding rule for Arabic and Arabic-derived scripts (Urdu, Persian) mixing RTL prose with LTR mathematics, numeric dates, unit-bearing numbers, and English. ([source](https://en.wikipedia.org/wiki/Bidirectional_text))

### `LOC-003` — character_encoding (`ENCYC`)
- **DON'T:** NEVER parse, sanitize, or render every code point in a character encoding as a printable natural-language symbol.
- **WHEN:** Processing byte or code-point streams in ASCII, ISO/IEC 8859, UTF-8, or UTF-16 text pipelines.
- **WHY:** Code spaces include control characters and whitespace whose roles are structural or functional outside spoken language; stripping, printing, or misclassifying them as language glyphs breaks framing, delimiters, and layout semantics.
- **PROOF:** Non-linguistic functional code points (control characters and whitespace) embedded within character sets alongside natural-language symbols. ([source](https://en.wikipedia.org/wiki/Character_encoding))

### `LOC-004` — character_encoding (`ENCYC`)
- **DON'T:** DO NOT assume application programs or OS APIs encode strings in UTF-8 solely because 99.0% of web sites serve UTF-8.
- **WHEN:** Passing character data across web frontends, native desktop/mobile applications, and operating-system interfaces.
- **WHY:** While UTF-8 dominates the World Wide Web, operating systems and application programs widely operate on UTF-16 alongside UTF-8; assuming UTF-8 without explicit encoding checks or transcoding misdecodes multi-byte code points.
- **PROOF:** Web UTF-8 dominance (99.0% of surveyed websites as of September 2026) versus dual UTF-8/UTF-16 usage in application programs and OS tasks. ([source](https://en.wikipedia.org/wiki/Character_encoding))

### `LOC-005` — character_encoding (`ENCYC`)
- **DON'T:** NEVER store or transmit multilingual or general natural-language text using legacy restricted encodings modeled on telegraphy subsets.
- **WHEN:** Persisting or transmitting non-English scripts, lowercase orthography, or full punctuation across modern software systems.
- **WHY:** Early restricted code spaces lack code points for lowercase letters, extended punctuation, and non-Latin writing systems, causing silent character loss or corruption unless replaced by broader encodings such as UTF-8 or UTF-16.
- **PROOF:** Code-space truncation in early telegraphy- and early-computer-derived encodings limited to uppercase letters, numerals, and narrow punctuation versus ISO/IEC 8859, UTF-8, and UTF-16. ([source](https://en.wikipedia.org/wiki/Character_encoding))

### `LOC-006` — character_encoding (`ENCYC`)
- **DON'T:** NEVER decode a byte stream with a guessed or mismatched character encoding across 8-bit European, 16-bit Asian, or variable-width UTF-8/UTF-16 encodings.
- **WHEN:** Ingesting, transmitting, or displaying text whose source encoding metadata is missing, stripped, or overridden.
- **WHY:** Differing constant-length (16-bit Asian vs. 8-bit European) and variable-length (UTF-8, UTF-16) encodings misalign byte boundaries, causing multiple consecutive symbols in one encoding to collapse into a single unrelated symbol (or vice versa) and invalid byte sequences to become ⟨⟩ replacement characters.
- **PROOF:** Mojibake (文字化け) cross-encoding byte-boundary corruption and ⟨⟩ replacement. ([source](https://en.wikipedia.org/wiki/Mojibake))

### `LOC-007` — glyph_rendering (`ENCYC`)
- **DON'T:** NEVER misdiagnose missing-font or missing-glyph rendering fallbacks (hex-codepoint blocks or valid ⟨⟩ placeholders) as mojibake or re-transcode the underlying bytes.
- **WHEN:** Triaging UI or document text displaying hexadecimal code-point boxes or generic replacement characters when the character encoding is already valid.
- **WHY:** Missing-glyph boxes and fallback ⟨⟩ glyphs result from correct software error handling when a font lacks the required glyph, not from encoding mismatch; re-encoding already valid bytes destroys intact text data.
- **PROOF:** Missing-glyph rendering fallback (hex blocks / valid ⟨⟩) vs. mojibake encoding corruption. ([source](https://en.wikipedia.org/wiki/Mojibake))

### `LOC-008` — numeric_localization (`ENCYC`)
- **DON'T:** NEVER hardcode dot (.) as the decimal mark or comma (,) as the digit-grouping separator in international number parsers or formatters.
- **WHEN:** Parsing, validating, or rendering decimal numbers across locales with differing official decimal marks.
- **WHY:** Countries officially designate different symbols (comma vs. baseline or middle dot) to separate integer and fractional parts; misidentifying a locale's decimal comma as a thousands separator shifts numeric magnitude by orders of magnitude.
- **PROOF:** National divergence between decimal point (baseline or vertically middle dot) and decimal comma across official country standards. ([source](https://en.wikipedia.org/wiki/Decimal_separator))

### `LOC-009` — numeric_localization (`ENCYC`)
- **DON'T:** NEVER say "point" or "comma" to read a decimal separator in ICAO-regulated air traffic control voice transmissions.
- **WHEN:** Spoken air traffic control (ATC) communications governed by ICAO rules, especially across multilingual crews and controllers.
- **WHY:** Everyday speakers call the radix mark "point" or "comma" depending on native convention, creating cross-locale confusion over fractional vs. grouping boundaries; ICAO mandates "decimal" to prevent dangerous numeric misreads.
- **PROOF:** International Civil Aviation Organization (ICAO) radio communication standard mandating the spoken word "decimal" instead of "point" or "comma". ([source](https://en.wikipedia.org/wiki/Decimal_separator))

### `LOC-010` — search_and_indexing (`ENCYC`)
- **DON'T:** DO NOT conflate unordered classification with collation, or run binary/interpolation search on data not ordered by a consistent collation algorithm.
- **WHEN:** Implementing fast item lookup, range queries, or absence confirmation on localized lists and catalogs.
- **WHY:** Classification groups items without ordering the classes, whereas binary search, interpolation search, and boundary/absence checks depend on a total sort-key order (such as the Unicode Collation Algorithm); violating collation order breaks search correctness.
- **PROOF:** Collation vs. classification prerequisite for binary search and absence confirmation. ([source](https://en.wikipedia.org/wiki/Collation))

### `LOC-011` — turkic_case_folding (`ENCYC`)
- **DON'T:** NEVER apply English/ASCII case-folding (i <-> I) to identifiers, keys, or protocol strings under a Turkish or Turkic locale, nor conflate dotted İ/i and dotless I/ı as one letter.
- **WHEN:** Uppercasing, lowercasing, or case-insensitive matching Latin-script strings when the system or user locale is Turkish or a Turkic language.
- **WHY:** Unlike English, Turkic alphabets treat dotted İ/i and dotless I/ı as two distinct letters: lowercasing "I" yields "ı" and uppercasing "i" yields "İ", breaking string equality, parser keywords, and round-trip case conversion.
- **PROOF:** Turkish dotted İ/i and dotless I/ı case-mapping failure (i uppercasing to İ and I lowercasing to ı instead of I/i). ([source](https://en.wikipedia.org/wiki/Dotted_and_dotless_I_in_computing))

### `LOC-012` — unicode_canonical_equivalence (`ENCYC`)
- **DON'T:** NEVER compare, search, or alphabetize Unicode strings by raw code-point sequence without applying Unicode normalization first.
- **WHEN:** Comparing, indexing, or sorting text containing combining diacritics (e.g., U+006E + U+0303 vs. U+00F1) or Hangul (precomposed syllable blocks vs. conjoining jamo).
- **WHY:** Canonically equivalent code-point sequences represent the exact same character in appearance and meaning, yet raw unnormalized byte/code-point comparisons treat decomposed and precomposed forms as distinct strings and fail lookups.
- **PROOF:** Unicode canonical equivalence failure (U+006E U+0303 vs. U+00F1 and Hangul jamo vs. syllable blocks). ([source](https://en.wikipedia.org/wiki/Unicode_equivalence))

### `LOC-013` — unicode_collation (`ENCYC`)
- **DON'T:** NEVER assume a collation sort produces a deterministic total order or stable tie-breaking among items sharing identical sort keys.
- **WHEN:** Sorting localized records, paginating results, or comparing items with equal collation keys.
- **WHY:** A collation method defines a total order only on sort-key identifiers, yielding merely a total preorder on the underlying items; items mapped to the same sort key have no defined relative order.
- **PROOF:** Collation total order on sort keys inducing only a total preorder on items. ([source](https://en.wikipedia.org/wiki/Collation))

### `LOC-014` — unicode_compatibility_equivalence (`ENCYC`)
- **DON'T:** NEVER equate Unicode compatibility equivalence with canonical equivalence or blindly substitute compatibility-equivalent sequences across visual rendering contexts.
- **WHEN:** Handling typographic ligatures (e.g., U+FB00 ﬀ vs. U+0066 U+0066) or other compatibility-equivalent forms across both indexing and display pipelines.
- **WHY:** Canonical equivalence implies compatibility, but compatibility equivalence does NOT imply canonical equivalence; compatible sequences can have distinct visual appearances and are substitutable in sorting or indexing but not unconditionally in all applications.
- **PROOF:** Unicode compatibility vs. canonical equivalence asymmetry (U+FB00 ﬀ ligature vs. U+0066 U+0066). ([source](https://en.wikipedia.org/wiki/Unicode_equivalence))

### `LOC-015` — unicode_encoding (`ENCYC`)
- **DON'T:** NEVER assume 1 byte equals 1 character or use single-byte extended-ASCII offsets when slicing, counting, or buffering UTF-8 text outside the 128-character ASCII subset.
- **WHEN:** Processing any of the 1,112,064 valid Unicode code points in UTF-8 string manipulation, truncation, or storage pipelines.
- **WHY:** Only the first 128 Unicode code points match single-byte ASCII; all higher code points encode across two to four 8-bit code units, so byte-indexed truncation splits multi-byte sequences and corrupts characters.
- **PROOF:** UTF-8 variable-width 1-to-4-byte encoding vs. 128-character ASCII compatibility subset. ([source](https://en.wikipedia.org/wiki/UTF-8))

## Tier A — Empirical Failure Modes & Postmortems (39)

### `LOC-050` — literary_register_adaptation (`PRIMARY`)
- **DON'T:** NEVER flatten embedded liturgical or archaic language layers into uniform modern target prose when translating multi-register works.
- **WHEN:** Localizing historical fiction or multi-dialect texts where ancient, liturgical, or ancestral languages appear alongside vernacular narration.
- **WHY:** Flattening embedded ancestral or liturgical passages (e.g., Latin inside Italian) erases the historical, institutional, and stylistic distance that the source text relies on, whereas mapping them to an analogous target-culture ancestor/liturgical register (e.g., Church Slavonic for Russian) preserves the relational register structure.
- **PROOF:** Elena Kostioukovitch's prize-winning 1988 Russian translation of Umberto Eco's 'Il nome della rosa' (The Name of the Rose), substituting archaic Italian with archaic Russian and Latin with Church Slavonic. ([source](https://linguistics.stackexchange.com/questions/46612/is-j-r-r-tolkiens-translation-scheme-found-in-real-life))

### `LOC-051` — cross_linguistic_metrics_and_subtitling (`PRIMARY`)
- **DON'T:** NEVER use subtitle reading speed, word counts, or text-length ratios to claim one language is more information-dense or complete than another.
- **WHEN:** Auditing translation completeness, sizing UI/subtitle character budgets, or benchmarking information density across languages.
- **WHY:** Subtitles routinely drop dialogue and meaning; 'word' has no universal cross-linguistic definition; and languages trade overt connectives (German, Czech) or aspect/case morphology (Czech) against implicit reader inference (English), making raw word-count or pace comparisons invalid proxies for semantic density.
- **PROOF:** Linguistics.SE practitioner postmortem on English vs. Czech cohesion ('Is spoken English more efficient than other languages?') and Peter Roach's 'Some Languages are Spoken More Quickly Than Others'. ([source](https://linguistics.stackexchange.com/questions/2550/is-spoken-english-more-efficient-than-other-languages))

### `LOC-052` — multilingual_pos_tagging (`PRIMARY`)
- **DON'T:** NEVER hardcode English's four-way part-of-speech taxonomy (Verb, Noun, Adjective, Adverb) as a universal schema in multilingual NLP or translation databases.
- **WHEN:** Designing cross-linguistic lexical databases, POS taggers, or transfer grammars spanning non-European language families.
- **WHY:** Languages diverge into rigid systems that lack classes entirely (e.g., Hausa lacks Adjectives; Tuscarora collapses to V) and flexible systems that merge classes into single categories (e.g., German Adj/Adv, Quechua N/Adj/Adv, Samoan V/N/Adj/Adv), causing strict 4-class taggers to misclassify or fail lookup.
- **PROOF:** Hengeveld (1992a) typology cited in 'Word classes and parts of speech' (2001) on Linguistics.SE ('Are word classes universal?'), contrasting Wambon, Hausa, Tuscarora, German, Quechua, and Samoan. ([source](https://linguistics.stackexchange.com/questions/1138/are-word-classes-universal))

### `LOC-053` — script_decipherment_and_nlp (`PRIMARY`)
- **DON'T:** NEVER rely on pure computational pattern analysis or cryptographic statistics to decipher an unknown script without a known-language anchor and sufficient corpus.
- **WHEN:** Applying statistical, cryptographic, or unsupervised pattern-matching pipelines to undeciphered corpora or zero-resource scripts.
- **WHY:** Statistical regularity cannot resolve meaning when corpus size is too small (Linear A), when it is unknown whether symbols encode conventional spoken language (Harappan), or when no known cognate/parallel language exists (Navajo vs. Champollion needing cartouche proper-name anchors and fluent Coptic).
- **PROOF:** Linguistics.SE analysis of Rosetta Stone, Hittite, Linear A, Harappan script, and German failure on Navajo code ('If the Rosetta stone were to be translated today...'). ([source](https://linguistics.stackexchange.com/questions/4371/if-the-rosetta-stone-were-to-be-translated-today-would-the-process-be-the-same))

### `LOC-054` — semantic_primes_modeling (`PRIMARY`)
- **DON'T:** NEVER assume universal human semantic concepts map one-to-one to standalone single words across languages when designing multilingual embeddings or lexicons.
- **WHEN:** Encoding cross-linguistic semantic primitives into LLM vocabularies, tokenizers, or ontology alignment tables.
- **WHY:** Even across the ~65 empirically universal semantic primes identified by Natural Semantic Metalanguage, many languages realize specific primes as bound affixes or multi-word phrases rather than discrete lexical items, breaking word-level tokenization or vocabulary assumptions.
- **PROOF:** Natural Semantic Metalanguage (NSM) empirical finding of ~65 universal semantic primes cited on Linguistics.SE ('Is there a list of word meanings that are universally represented in all languages?'). ([source](https://linguistics.stackexchange.com/questions/47476/is-there-a-list-of-word-meanings-that-are-universally-represented-in-all-languag))

### `LOC-058` — translation_api_glossing (`PRIMARY`)
- **DON'T:** NEVER call single-word machine translation APIs per isolated token to build word-by-word learner glosses without prior phrase, POS, and lemma resolution.
- **WHEN:** Generating inline word-by-word dictionary glosses over full sentences using standard commercial translation APIs.
- **WHY:** Standard MT APIs return only a single contextless translation per isolated token instead of full dictionary senses, mis-translating polysemous words and multi-word expressions unless the pipeline first matches longest bi/tri-grams, tags parts of speech, and lemmatizes to canonical forms.
- **PROOF:** Linguistics.SE engineering breakdown ('How to perform word by word translations?') on Google/Bing Translate API single-translation failures vs. GoSlate/spaCy longest-match n-gram, POS, and lemmatization pipelines. ([source](https://linguistics.stackexchange.com/questions/4415/how-to-perform-word-by-word-translations))

### `LOC-060` — cross_linguistic_false_friends (`PRIMARY`)
- **DON'T:** NEVER infer shared meaning across languages from identical CJK characters, shared etymological cognates, or phonetic similarity without verifying sense divergence.
- **WHEN:** Building bilingual terminology glossaries, translating between cognate languages, or transferring Hanzi/Kanji compounds across East Asian locales.
- **WHY:** Words share overlapping meaning clouds rather than full semantic scopes; both true cognates (Spanish 'actual' = current; Japanese 'aisu' = ice-cream) and shared-character compounds ('手紙') drift into radically incompatible or embarrassing senses across languages.
- **PROOF:** Linguistics.SE catalog of cognate and non-cognate false friends ('Is there a linguistic term for words that can have the same meaning...'), citing Japanese '手紙' (tegami, letter) vs. Chinese '手紙' (shǒuzhǐ, toilet paper) and English 'preservative' vs. Spanish 'preservativo' (condom). ([source](https://linguistics.stackexchange.com/questions/26672/is-there-a-linguistic-term-for-words-that-can-have-the-same-meaning-in-different))

### `LOC-062` — mt_syntactic_disambiguation (`PRIMARY`)
- **DON'T:** NEVER rely on syntactic parse trees alone to disambiguate word senses during machine translation without contextual semantic and pragmatic resolution.
- **WHEN:** Debugging sense-selection errors in hybrid or rule-augmented machine translation pipelines between structurally distant languages like English and Japanese.
- **WHY:** Syntactic trees constrain phrase boundaries and grammatical roles, not lexical polysemy; whenever meaning depends on discourse context or common-sense world knowledge, pure parse-tree rules cannot select the correct target sense without downstream semantic/pragmatic interpretation.
- **PROOF:** Linguistics.SE MT architecture discussion ('Does translation software use syntactic trees?') explaining why parse trees cannot resolve semantic ambiguity without pragmatic context and world knowledge. ([source](https://linguistics.stackexchange.com/questions/6595/does-translation-software-use-syntactic-trees))

### `LOC-063` — nmt_beam_search_decoding (`PRIMARY`)
- **DON'T:** NEVER use a fixed-width beam size in left-to-right NMT decoding without score-adaptive candidate pruning.
- **WHEN:** When decoding left-to-right neural machine translation outputs under latency or compute budgets.
- **WHY:** A fixed candidate count wastes compute expanding hypotheses whose scores are much worse than the current best while dropping near-best hypotheses outside the top-k cutoff; simply increasing beam size slows decoding, whereas score-dependent variable candidate sizing prevents wasted expansion without quality loss.
- **PROOF:** Beam Search Strategies for Neural Machine Translation (arXiv:1702.01806v2): variable score-dependent candidate sizing achieved up to 43% decoder speedup on German-English and Chinese-English without losing translation quality. ([source](http://arxiv.org/abs/1702.01806v2))

### `LOC-064` — mt_evaluation_corpus_sampling (`PRIMARY`)
- **DON'T:** NEVER evaluate MT system robustness using only random corpus samples without explicit style-guide taxonomy coverage.
- **WHEN:** When benchmarking large-scale MT systems under a fixed evaluation segment budget across locale conventions.
- **WHY:** Random samples inherit the distributional artifacts of how the corpus was assembled rather than spanning rule-governed conventions (terminology, punctuation, currency formatting) and context-dependent phenomena (tone, honorifics, document-level coherence), causing evaluations to miss rare categories, fail to recover true system rankings, or signal differences where none exist.
- **PROOF:** TACTICS: Taxonomy-Aware Intelligent Corpus Sampling for Machine Translation (arXiv:2609.17956v3): random sampling failed to guarantee coverage across rule-governed and contextual phenomena across four translation directions. ([source](http://arxiv.org/abs/2609.17956v3))

### `LOC-065` — mt_benchmark_subset_selection (`PRIMARY`)
- **DON'T:** DO NOT rely on lexical or embedding-based subset selection alone when sampling MT evaluation sets for rare categories.
- **WHEN:** When curating a fixed-budget MT evaluation subset intended to cover rare linguistic categories and document coherence.
- **WHY:** Lexical and embedding-based selectors optimize surface or semantic diversity without targeting explicit locale style-guide taxonomy categories, underrepresenting rare rule-governed and contextual edge cases that actually separate MT systems in production.
- **PROOF:** TACTICS: Taxonomy-Aware Intelligent Corpus Sampling for Machine Translation (arXiv:2609.17956v3): taxonomy-aware optimization outperformed both lexical and embedding-based selection on rare-category coverage across four directions. ([source](http://arxiv.org/abs/2609.17956v3))

### `LOC-066` — mt_stale_preference_dpo (`PRIMARY`)
- **DON'T:** NEVER run standard DPO on legacy human post-edits from an older MT model after upgrading to a stronger base model.
- **WHEN:** When aligning an upgraded MT model using historical post-edits generated from a weaker predecessor system.
- **WHY:** Under the Stale Preference problem, the newer base model may already surpass the legacy post-edits; standard sequence-level DPO increases the likelihood of inferior legacy post-edits, erodes existing model quality, and lacks the per-token control needed to fix localized translation errors.
- **PROOF:** StalePO: Anchored Token-Level Preference Optimization using Legacy Post-Edits in Machine Translation (arXiv:2609.16340v1): standard DPO degrades upgraded models on English-to-Hindi and English-to-Turkish localization data under the Stale Preference problem. ([source](http://arxiv.org/abs/2609.16340v1))

### `LOC-067` — mt_stalepo_ablation_coupling (`PRIMARY`)
- **DON'T:** DO NOT apply downward likelihood movement, base-response anchoring, or token-level KL penalties in isolation on stale MT post-edits.
- **WHEN:** When optimizing an MT policy using legacy human post-edits where fresh preference collection is prohibitively expensive.
- **WHY:** Ablations demonstrate that each mechanism in isolation leaves model performance indistinguishable from the base model; downward likelihood movement on both responses, anchoring to the policy's own base response, and token-level KL constraints are jointly necessary to convert stale feedback into style and fluency gains.
- **PROOF:** StalePO (arXiv:2609.16340v1): isolated ablations are indistinguishable from the base model, whereas combining all three increases segments passing all LLM-as-judge MQM checks by 14.9 pp (En-Hi) and 4.6 pp (En-Tr), and human checks by 13.8 pp (En-Hi). ([source](http://arxiv.org/abs/2609.16340v1))

### `LOC-068` — smt_divergent_word_order (`PRIMARY`)
- **DON'T:** DO NOT train hierarchical SMT baselines without semantically enriched target-side syntactic tags on divergent-order pairs.
- **WHEN:** When building statistical machine translation systems for low-resource languages with word order differing from English.
- **WHY:** Linguistically naive phrase or hierarchical models (such as Hiero) lack joint syntactic and semantic constraints on the target side, preventing accurate structural reordering and sense selection across divergent word-order language pairs.
- **PROOF:** Semantically-Informed Syntactic Machine Translation: A Tree-Grafting Approach (arXiv:1409.7085v1): linguistically naive Hiero baseline significantly trailed semantically-informed syntactic tree-grafting on the NIST 2009 Urdu-English task. ([source](http://arxiv.org/abs/1409.7085v1))

### `LOC-069` — mt_discourse_evaluation (`PRIMARY`)
- **DON'T:** DO NOT omit Rhetorical Structure Theory (RST) parse-tree nuclearity from MT evaluation metrics when targeting human correlation.
- **WHEN:** When developing or combining automatic MT evaluation metrics for segment-level and system-level alignment with human judgments.
- **WHY:** Existing lexical and sentence-level MT metrics miss sentence-level discourse structure; evaluating RST parse-tree similarity via all-subtree kernels shows discourse structure provides complementary signal, and nuclearity carries stronger quality signal than relation type alone.
- **PROOF:** Discourse Structure in Machine Translation Evaluation (arXiv:1710.01504v1): combining RST all-subtree kernels improved human judgment correlation across metrics (supporting WMT-14 winner DiscoTKparty), with nuclearity proving more useful than relation type. ([source](http://arxiv.org/abs/1710.01504v1))

### `LOC-070` — slavic_long_distance_agreement (`PRIMARY`)
- **DON'T:** NEVER use pure phrase-based SMT for morphologically rich Slavic languages when long-distance agreement is required.
- **WHEN:** When translating from English into morphologically rich Slavic languages such as Croatian with sentence-level agreement dependencies.
- **WHY:** Pure phrase-based SMT only models short phrase-level dependencies and breaks down on long-distance sentence-level morphological agreement, producing more than double the errors of neural MT; additionally, evaluation requires a Slavic-tailored MQM taxonomy rather than generic error categories.
- **PROOF:** Quantitative Fine-Grained Human Evaluation of Machine Translation Systems: a Case Study on English to Croatian (arXiv:1802.01451v1): NMT reduced pure phrase-based SMT MQM errors by 54%, with phrase-based SMT specifically failing on long-distance sentence-level agreement. ([source](http://arxiv.org/abs/1802.01451v1))

### `LOC-071` — nmt_adversarial_keyword_injection (`PRIMARY`)
- **DON'T:** NEVER assume preserved source-sentence semantic similarity protects NMT models from targeted output keyword injection.
- **WHEN:** When running neural machine translation models on untrusted external inputs without adversarial robustness defenses.
- **WHY:** Adversaries can solve a joint optimization combining an adversarial loss and a source-similarity loss via gradient projection in embedding space, crafting minor input perturbations that preserve source-domain similarity while forcing a predefined target keyword into the translated output.
- **PROOF:** Targeted Adversarial Attacks against Neural Machine Translation (arXiv:2303.01068v1): embedding-space gradient projection injected predefined keywords into >75% of translations while preserving source similarity, outperforming Seq2Sick. ([source](http://arxiv.org/abs/2303.01068v1))

### `LOC-072` — llm_domain_terminology_post_editing (`PRIMARY`)
- **DON'T:** DO NOT rely solely on MT from scratch or unguided automatic post-editing with LLMs for specialized technical terminology.
- **WHEN:** When translating specialized technical domains with LLMs where consistent domain terminology is mandatory.
- **WHY:** Even state-of-the-art pre-trained LLMs make domain terminology and translation errors at inference time; without first-pass human error markings paired with retrieved post-edited translation memory (PE-TM) examples, unguided automatic post-editing fails to focus corrections on the actual erroneous terms.
- **PROOF:** Prompting Large Language Models with Human Error Markings for Self-Correcting Machine Translation (arXiv:2406.02267v1): prompting LLMs with human-marked errors plus retrieved PE-TM examples consistently beat both automatic PE (APE) and MT from scratch. ([source](http://arxiv.org/abs/2406.02267v1))

### `LOC-073` — unicode_homograph_attack_detection (`PRIMARY`)
- **DON'T:** NEVER classify visual Unicode homograph domain attacks using only single-character Structural Similarity Index (SSIM) features.
- **WHEN:** When building automated detection systems to identify visually forged internationalized homograph domain names.
- **WHY:** Evaluating single-character visual similarity in isolation misses multi-character sequential patterns across the domain string, resulting in higher false-positive rates and lower detection accuracy than combining single-character SSIM with character N-gram sequence features in an ensemble model.
- **PROOF:** Improving Homograph Attack Classification (arXiv:2009.08006v1): augmenting Thao et al. (IFIP SEC'19) single-character SSIM features with 199 N-gram features via ensemble learning improved accuracy by 1.81% and cut false-positive rate by 2.15%. ([source](http://arxiv.org/abs/2009.08006v1))

### `LOC-074` — language_variety_disambiguation (`PRIMARY`)
- **DON'T:** NEVER collapse national or closely related language varieties into a single undifferentiated MT target class.
- **WHEN:** When translating into national dialects or standardized varieties such as European/Brazilian Portuguese, European/Canadian French, Croatian/Serbian, or Indonesian/Malay.
- **WHY:** Treating distinct language varieties as a single class forces the model to conflate divergent spelling, lexical, and grammatical conventions, producing inconsistent mixed-variety outputs; varieties must be distinguished explicitly as separate tasks within a shared-representation multilingual setup.
- **PROOF:** Neural Machine Translation into Language Varieties (arXiv:1811.01064v1): showed commercial MT systems mix varieties when modeling them as one class, whereas distinct variety modeling in shared multilingual training improved BLEU across pt-PT/pt-BR, fr-FR/fr-CA, hr/sr, and id/ms. ([source](http://arxiv.org/abs/1811.01064v1))

### `LOC-075` — interactive_nmt_online_adaptation (`PRIMARY`)
- **DON'T:** DO NOT deploy NMT models in static offline mode for interactive human post-editing in specialized domains like patents.
- **WHEN:** When integrating NMT into interactive computer-assisted translation workflows where post-editors repeatedly correct domain texts.
- **WHY:** A static NMT model fails to incorporate immediate user corrections across consecutive segments, forcing post-editors to repeatedly fix the same domain-specific errors and resulting in significantly higher human effort (hTER, hBLEU, KSMR) and worse alignment with professional translations.
- **PROOF:** A User-Study on Online Adaptation of Neural Machine Translation to Human Post-Edits (arXiv:1712.04853v3): 29-subject patent study (~4,500 interactions) proved online adaptation significantly reduced hTER, hBLEU, and KSMR effort and improved BLEU/TER over static NMT. ([source](http://arxiv.org/abs/1712.04853v3))

### `LOC-076` — low_resource_distant_pair_ape (`PRIMARY`)
- **DON'T:** NEVER rely exclusively on unadapted zero-shot or pivot NMT outputs for under-resourced, distant non-English language pairs.
- **WHEN:** When translating low-resource, non-English-centric distant language pairs in specific genres such as Arabic-to-Japanese news.
- **WHY:** Domain-agnostic zero-shot and pivot translation models suffer quality degradation on distant, under-resourced pairs lacking large direct parallel corpora; adapting their outputs via automatic post-editing (APE) trained on a smaller direct domain parallel corpus is necessary to close the quality gap.
- **PROOF:** Simple Automatic Post-editing for Arabic-Japanese Machine Translation (arXiv:1907.06210v1): domain/genre-agnostic zero-shot and pivoting baselines lagged well-supported pairs on Arabic news to Japanese until adapted with direct parallel data via simple APE. ([source](http://arxiv.org/abs/1907.06210v1))

### `LOC-077` — nmt_encoder_representation_analysis (`PRIMARY`)
- **DON'T:** DO NOT assume Transformer NMT encoders outperform recurrent NMT encoders on syntactic structure representation solely because they capture stronger lexical semantics.
- **WHEN:** Selecting between Transformer and recurrent NMT architectures or probing encoder hidden states for syntactic vs. lexical properties
- **WHY:** Lexical semantic clustering in Transformer encoder hidden states does not automatically translate into superior syntactic representation; relying on Transformer encoders under the assumption of uniform syntactic superiority risks mischaracterizing or under-capturing underlying syntactic structure compared to recurrent encoders.
- **PROOF:** An Intrinsic Nearest Neighbor Analysis of Neural Machine Translation Architectures (arXiv:1907.03885v1): intrinsic nearest-neighbor evaluation of encoder hidden states against word embeddings, WordNet entries, and syntactic structures showed Transformers are superior at lexical semantics but not necessarily better at capturing underlying syntax. ([source](http://arxiv.org/abs/1907.03885v1))

### `LOC-078` — rnn_encoder_directional_asymmetry (`PRIMARY`)
- **DON'T:** DO NOT treat forward and backward recurrent NMT encoder layers as symmetric sources for word semantics versus contextual features.
- **WHEN:** Extracting, probing, or pooling hidden states from a bidirectional/recurrent NMT encoder for lexical semantic vs. contextual representations
- **WHY:** Forward and backward recurrent layers specialize asymmetrically during NMT encoding—the backward layer retains stronger word-level semantic alignment while the forward layer encodes broader context—so pooling them blindly or tapping the forward layer for word semantics degrades semantic signal fidelity.
- **PROOF:** An Intrinsic Nearest Neighbor Analysis of Neural Machine Translation Architectures (arXiv:1907.03885v1): nearest-neighbor inspection of recurrent encoder hidden states found that the backward recurrent layer learns more about word semantics whereas the forward recurrent layer encodes more context. ([source](http://arxiv.org/abs/1907.03885v1))

### `LOC-079` — specialized_domain_llm_translation (`PRIMARY`)
- **DON'T:** DO NOT deploy baseline LLMs for specialized medical machine translation on the assumption that high-resource general-domain MT performance transfers over.
- **WHEN:** Evaluating or deploying general-purpose baseline LLMs instead of standard NMT models for specialized-domain (e.g., medical) translation workloads
- **WHY:** Although baseline LLMs perform strongly on high-resource language pairs and general domains, they lose accuracy in specialized domains where domain-specific phrasing and strict terminology consistency are required, causing them to underperform standard NMT baselines.
- **PROOF:** Instruction-tuned Large Language Models for Machine Translation in the Medical Domain (arXiv:2408.16440v2): empirical comparison reports that in specialized domains such as medical translation, baseline LLMs exhibit lower performance than standard neural machine translation models. ([source](http://arxiv.org/abs/2408.16440v2))

### `LOC-080` — medical_terminology_instruction_tuning (`PRIMARY`)
- **DON'T:** DO NOT fine-tune or run LLMs on medical translation without injecting specialized medical dictionary terminology into instruction-formatted training data.
- **WHEN:** Adapting LLMs for specialized medical translation where consistent rendering of domain terminology is required by translators, researchers, or end users
- **WHY:** Terminology consistency is critical in specialized domains and baseline LLMs lack sufficient grounding in domain lexicons; omitting dictionary-derived terminology from instruction-formatted fine-tuning datasets leaves translation quality and terminology consistency significantly below terminology-tuned instruction LLMs.
- **PROOF:** Instruction-tuned Large Language Models for Machine Translation in the Medical Domain (arXiv:2408.16440v2): introducing terminology from specialized medical dictionaries into instruction-formatted fine-tuning datasets yields instruction-tuned LLMs that significantly outperform baseline LLMs on automatic metrics. ([source](http://arxiv.org/abs/2408.16440v2))

### `LOC-016` — date_time_localization (`ENCYC`)
- **DON'T:** DO NOT serialize cross-border protocol dates using regional notations or legacy RFC 822 email strings instead of ISO 8601 / RFC 3339.
- **WHEN:** Designing new internet protocols, APIs, or web payloads exchanged between users and systems with different regional date conventions.
- **WHY:** Regional date orders conflict globally and RFC 822 relies on English month abbreviations and two-digit years ("20 Jun 82 14:01:17"), whereas RFC 3339 and W3C require unambiguous ISO 8601 format ("1982-06-20").
- **PROOF:** RFC 3339 ("Date and Time on the Internet: Timestamps", 1982-06-20) and W3C international date guidance superseding ambiguous regional and RFC 822 (20 Jun 82) formats. ([source](https://en.wikipedia.org/wiki/Date_and_time_notation))

### `LOC-017` — date_time_localization (`ENCYC`)
- **DON'T:** NEVER assume one rigid timestamp parser can consume email, calendaring, and modern web internet RFC dates interchangeably.
- **WHEN:** Integrating email headers (RFC 822), iCalendar objects (RFC 2445), and modern JSON/web timestamps (RFC 3339).
- **WHY:** Even official internet RFCs encode timestamps with incompatible syntax—space-separated month names in RFC 822, compact unhyphenated "T...Z" strings in RFC 2445, and hyphenated ISO dates in RFC 3339—causing single-format parsers to reject valid inputs.
- **PROOF:** Format divergence across internet standards: RFC 822 ("[day ,] 20 Jun 82 14:01:17"), RFC 2445 ("19960401T235959Z"), and RFC 3339 ("1982-06-20"). ([source](https://en.wikipedia.org/wiki/Date_and_time_notation))

### `LOC-018` — figurative_translation (`ENCYC`)
- **DON'T:** NEVER translate or parse idiomatic expressions compositionally word-by-word from the literal meanings of their constituent words.
- **WHEN:** Translating natural-language text containing formulaic expressions (e.g., English's ~25,000 idioms).
- **WHY:** An idiom's figurative meaning diverges completely from the literal meanings of each component word, so literal word-by-word translation produces nonsensical or contradictory output ("injury" instead of "good luck" for "break a leg").
- **PROOF:** Non-compositional idiomatic expressions ("spill the beans", "raining cats and dogs", "break a leg"). ([source](https://en.wikipedia.org/wiki/Idiom))

### `LOC-019` — i18n_l10n_architecture (`ENCYC`)
- **DON'T:** NEVER begin per-locale localization (l10n) before engineering internationalization (i18n) separation into the software architecture.
- **WHEN:** Expanding an application from a single launch market to multiple target languages and regional specifications.
- **WHY:** Localization must be repeated for every target locale and relies on i18n abstractions; skipping upfront i18n forces invasive engineering rewrites across the codebase each time a new language or region is added.
- **PROOF:** Software i18n-before-l10n architectural separation: designing once for adaptation without engineering changes before repeated per-locale localization. ([source](https://en.wikipedia.org/wiki/Internationalization_and_localization))

### `LOC-020` — i18n_l10n_architecture (`ENCYC`)
- **DON'T:** DO NOT treat English as a single monolithic locale without separating North American and Commonwealth spelling and regional conventions.
- **WHEN:** Localizing UI copy, documentation, or regional presets across North American and Commonwealth English markets.
- **WHY:** Even within the same language, regional peculiarities and orthography diverge systematically (e.g., "-ization" vs. "-isation"), producing inconsistent or non-native copy when one English variant is served globally.
- **PROOF:** Intralingual regional localization split: North American "internationalization and localization" versus Commonwealth "internationalisation and localisation". ([source](https://en.wikipedia.org/wiki/Internationalization_and_localization))

### `LOC-021` — lexical_false_friends (`ENCYC`)
- **DON'T:** NEVER infer word meaning from orthographic or phonetic resemblance across European languages without checking false-friend and polysemy traps.
- **WHEN:** Translating or interpreting lookalike cognates across English, Spanish, French, Portuguese, Italian, German, or Norwegian—especially in medical, legal, family, or safety contexts.
- **WHY:** False friends share surface form while carrying divergent, opposite, or hazardous meanings (e.g., "embarazada" = pregnant, "Gift" = poison, Norwegian "gift" = both married and poison), producing severe medical, legal, or social mistranslations.
- **PROOF:** Classic false friends documented since Les Faux Amis (1928): EN embarrassed/ES embarazada ('pregnant'), EN parents/PT parentes & IT parenti ('relatives'), EN demand/FR demander ('ask'), and EN gift/DE Gift ('poison')/NO gift ('married' and 'poison'). ([source](https://en.wikipedia.org/wiki/False_friend))

### `LOC-022` — lexical_false_friends (`ENCYC`)
- **DON'T:** NEVER assume a borrowed loanword preserves the full semantic range of its source language when translating back or across languages.
- **WHEN:** Translating loanwords such as "Angst" or "gymnasium" between German, English, Latin, or Ancient Greek contexts.
- **WHY:** Loanwords borrowed into a narrow domain shed their broader original senses and evolve separate meanings, turning historical cognates into false friends across academic, psychological, and everyday registers.
- **PROOF:** Loanword semantic restriction in German Angst ('fear' general vs. English psychological anxiety) and gymnasium (Latin/Ancient Greek 'education' + 'exercise' vs. German academic school vs. English athletic facility). ([source](https://en.wikipedia.org/wiki/False_friend))

### `LOC-023` — localization_terminology (`ENCYC`)
- **DON'T:** DO NOT assume target languages share English's terminological distinction between written "translation" and oral or signed "interpretation."
- **WHEN:** Designing multilingual localization UIs, vendor contracts, or service taxonomy labels across languages.
- **WHY:** The written-translation versus oral/signed-interpretation split exists in English but not in all languages, so mapping English UI labels one-to-one without disambiguation creates ambiguous or inaccurate target terminology.
- **PROOF:** Non-universal English lexical boundary between translation and interpretation. ([source](https://en.wikipedia.org/wiki/Translation))

### `LOC-024` — machine_translation (`ENCYC`)
- **DON'T:** NEVER deploy uncustomized machine translation without human intervention for emotionally nuanced, culturally sensitive prose or live simultaneous interpretation without visual cues.
- **WHEN:** Translating general expressive text across differing grammatical/tonal/cultural norms or performing simultaneous interpretation, as opposed to domain-customized technical or official texts.
- **WHY:** MT lacks semantic precision and depth across linguistic, grammatical, tonal, and cultural gaps, cannot replace human translators understanding target customs and historical context, and degrades without human intervention and visual cues during simultaneous interpretation.
- **PROOF:** Machine translation tonal/cultural failure and human + visual-cue requirement in simultaneous interpretation. ([source](https://en.wikipedia.org/wiki/Machine_translation))

### `LOC-025` — multilingual_tokenization (`ENCYC`)
- **DON'T:** NEVER assume code-switching occurs only at sentence or whitespace-separated word boundaries in multilingual speech or text.
- **WHEN:** Tokenizing, language-identifying, or translating multilingual discourse involving synthetic languages.
- **WHY:** Multilingual speakers switch codes across sentences, sentence fragments, words, and individual morphemes in synthetic languages while obeying each variety's syntax and phonology, breaking word-level language splitters.
- **PROOF:** Intra-word morpheme-level code-switching in synthetic languages. ([source](https://en.wikipedia.org/wiki/Code-switching))

### `LOC-026` — numeric_localization (`ENCYC`)
- **DON'T:** DO NOT modify a locale's decimal separator independently without updating its thousands/digit-grouping separator to match.
- **WHEN:** Configuring custom numeric formatting templates or overriding locale separators in UI and data-export pipelines.
- **WHY:** The choice of decimal separator directly constrains the valid thousands separator; changing one without the other can assign the same symbol (comma or dot) to both fractional separation and digit grouping, making numbers unreadable.
- **PROOF:** Coupled dependency between official decimal mark choice and thousands separator selection in digit grouping. ([source](https://en.wikipedia.org/wiki/Decimal_separator))

### `LOC-027` — translation_interference (`ENCYC`)
- **DON'T:** DO NOT allow source-language words, grammar, or syntax to inadvertently spill over into target-language renderings during translation.
- **WHEN:** Translating written texts from a source language into an equivalent target-language rendering.
- **WHY:** Unchecked cross-linguistic interference leaks source-language lexical items, grammar, and syntax into the target text, corrupting target-language equivalence even though deliberate calques or loanwords occasionally enrich a language.
- **PROOF:** Inadvertent source-language spill-over (unintended calques and syntactic interference) in translation. ([source](https://en.wikipedia.org/wiki/Translation))

### `LOC-028` — web_encoding_standards (`ENCYC`)
- **DON'T:** DO NOT serve web pages or build modern interchange pipelines on legacy non-UTF-8 encodings instead of UTF-8.
- **WHEN:** Publishing web pages (99.1% UTF-8 as of 2026) or exchanging text across modern operating systems and programming languages.
- **WHY:** Modern web standards treat UTF-8 as dominant or the sole allowed encoding across all countries and languages; emitting non-UTF-8 encodings triggers avoidable internationalization and decoding failures.
- **PROOF:** 99.1% UTF-8 web dominance and single-encoding mandate in modern standards. ([source](https://en.wikipedia.org/wiki/UTF-8))

## Tier B — Behavioral, Cognitive & Social Mechanics (23)

### `LOC-055` — pragmatic_focus_translation (`PRIMARY`)
- **DON'T:** NEVER translate sentences solely at the lexical and syntactic surface level while discarding prosodic focus and pragmatic information structure.
- **WHEN:** Translating between languages that use different grammatical channels (e.g., intonational stress vs. word order) to mark topic and focus.
- **WHY:** Because languages deploy different toolkits across phonetics, morphology, and syntax, an English distinction carried by spoken stress must be forced into explicit word-order choices in languages like Latin (verb-first vs. subject-first vs. object-first), forcing constant trade-offs between under- and over-specification.
- **PROOF:** Linguistics.SE analysis of translating English spoken stress ('the dog is chasing the rat') into Latin word-order permutations ('Is there any formally recognised concept of a standard translation?'). ([source](https://linguistics.stackexchange.com/questions/43987/is-there-any-formally-recognised-concept-of-a-standard-translation))

### `LOC-056` — toponym_localization (`PRIMARY`)
- **DON'T:** NEVER treat recent English exonym changes as purely phonetic corrections toward endonyms while ignoring political regime shifts and diplomatic intermediary languages.
- **WHEN:** Normalizing historical or geopolitical country names in knowledge graphs, media archives, or localization tables.
- **WHY:** Official and media exonyms track regime legitimacy and intermediary colonial/diplomatic languages (e.g., English mirroring French shifts between Kampuchea and Cambodia during the 1970s–1980s) while general public usage often stays fixed, causing entity-resolution mismatches across eras and registers.
- **PROOF:** Linguistics.SE case study of 'Kampuchea' vs. 'Cambodia' mirroring French diplomatic forms ('Royaume du Cambodge', 'État du Cambodge', 'République populaire du Kâmpŭchéa'). ([source](https://linguistics.stackexchange.com/questions/9942/why-kampuchea-%e2%86%92-cambodia))

### `LOC-061` — cross_linguistic_semantics (`PRIMARY`)
- **DON'T:** NEVER treat cross-linguistic dictionary equivalents as interchangeable absolute synonyms across registers, connotations, and figurative contexts.
- **WHEN:** Designing automated synonym-substitution rules, translation memories, or rigid bilingual termbases for non-technical prose.
- **WHY:** Lexical meaning encompasses register, pragmatic implication, figurative usage, and speaker experiential history—which diverge even within a single language—so blind substitution across dictionary pairs breaks tone, implicature, and metaphor everywhere outside nascent technical terminology.
- **PROOF:** Linguistics.SE semantic analysis ('Can two words in different languages be absolutely synonymous?'), noting that only newly coined technical terms before figurative extension approach equivalence. ([source](https://linguistics.stackexchange.com/questions/53951/can-two-words-in-different-languages-be-absolutely-synonymous))

### `LOC-029` — cognitive_linguistics (`ENCYC`)
- **DON'T:** NEVER build localization or cross-cultural UX assumptions on strong linguistic determinism (assuming a user's language blocks them from conceiving categories it lacks).
- **WHEN:** Designing cross-language conceptual workflows, user education, or cognitive accessibility models across distinct language families.
- **WHY:** Strong linguistic determinism—that language strictly limits and restricts cognitive categories—is rejected by contemporary linguists; empirical evidence supports only weak linguistic relativity where structures influence perception without obstructing thought.
- **PROOF:** Post-WWII rejection of strong linguistic determinism in favor of weak linguistic relativity. ([source](https://en.wikipedia.org/wiki/Linguistic_relativity))

### `LOC-030` — cross_cultural_face (`ENCYC`)
- **DON'T:** NEVER deliver public contradiction, humiliation, or status-lowering criticism before peers in face-oriented cultures.
- **WHEN:** Managing, negotiating, or giving corrective feedback in Chinese, Confucian-influenced East Asian, Arab, South/Southeast Asian, Persian, Russian, or other East Slavic group settings.
- **WHY:** In these societies, face ties an individual's or group's dignity and prestige directly to perceived morality, honor, and authority within social relationships; public face loss ruptures group standing and triggers defensive breakdown rather than compliance.
- **PROOF:** Cross-cultural "face" dynamics linking social dignity, morality, honor, and authority across Chinese, Arab, Indonesian, Korean, Malaysian, Laotian, Indian, Japanese, Vietnamese, Filipino, Thai, Persian, and East Slavic societies. ([source](https://en.wikipedia.org/wiki/Face_%28sociological_concept%29))

### `LOC-031` — cross_cultural_face (`ENCYC`)
- **DON'T:** DO NOT assume the English idiom "face" captures the full normative structure of Chinese or Confucian-influenced face obligations.
- **WHEN:** Interpreting interpersonal leverage, deference, and honor obligations in Chinese, Japanese, Korean, or Vietnamese negotiations.
- **WHY:** Although English borrowed the term from Chinese, Chinese face operates through complex Confucian rules of morality, authority, and group honor rather than simple personal embarrassment, causing outsiders to misread concessions and refusals.
- **PROOF:** Lexical borrowing of "face" into English from Chinese versus deeper Confucian social-hierarchy dynamics in China, Japan, Vietnam, and Korea. ([source](https://en.wikipedia.org/wiki/Face_%28sociological_concept%29))

### `LOC-032` — cultural_dimensions_modeling (`ENCYC`)
- **DON'T:** NEVER project Hofstede's national cultural dimension scores (PDI, IDV, MAS, UAI, LTO, IVR) onto an individual user, customer, or employee.
- **WHEN:** Personalizing interfaces, evaluating individual behavior, or making management decisions for specific people using Hofstede's six dimensions.
- **WHY:** Hofstede's dimensions capture aggregate national-level tendencies rather than individual-level preferences; applying country averages to an individual commits the ecological fallacy and ignores within-nation variance.
- **PROOF:** Scope limit of Hofstede's factor analysis (derived from 1967–1973 IBM employee surveys) measuring national rather than individual cultural preferences. ([source](https://en.wikipedia.org/wiki/Hofstede%27s_cultural_dimensions_theory))

### `LOC-033` — euphemism_translation (`ENCYC`)
- **DON'T:** DO NOT translate euphemisms literally or take euphemistic phrasing at surface value in clinical, safety, or sensitive cross-cultural communication.
- **WHEN:** Localizing, moderating, or triaging speech and text involving disability, sex, bodily functions, pain, violence, illness, death, or profanity.
- **WHY:** Euphemisms deliberately replace unpleasant or offensive words with mild, neutral, or humorous substitutes to downplay severity; literal translation either misses the actual symptom/harm referent or strips the social buffer and causes acute offense.
- **PROOF:** Euphemistic substitution masking or softening taboo topics (disability, sex, bodily functions, pain, violence, illness, death). ([source](https://en.wikipedia.org/wiki/Euphemism))

### `LOC-034` — high_low_context_communication (`ENCYC`)
- **DON'T:** NEVER rely on implicit context, understatement, or unspoken nonverbal cues when communicating with low-context audiences or in explicit text channels.
- **WHEN:** Communicating warnings, instructions, or expectations across low-context cultures or text-mediated online environments lacking shared nonverbal channels.
- **WHY:** Low-context receivers extract meaning primarily from direct, explicit verbal statements; unstated subtext or subtle hints are ignored or misread as absence of objection or requirement.
- **PROOF:** Low-context communication dependence on explicit verbal messages versus high-context reliance on implicit gestures and relational cues. ([source](https://en.wikipedia.org/wiki/High-context_and_low-context_cultures))

### `LOC-035` — high_low_context_communication (`ENCYC`)
- **DON'T:** NEVER take minimalist or indirect verbal responses at literal face value inside high-context cultures, professions, or corporate settings.
- **WHEN:** Operating in high-context national communities, tightly knit professions, corporate subcultures, or offline relational meetings.
- **WHY:** High-context communicators pack critical meaning into indirect wording, small behavioral cues, and shared relational history; treating brief or polite surface remarks as literal consent misses active disagreement or hidden constraints.
- **PROOF:** High-context encoding of substantive meaning in small gestures, relations, and indirect verbal phrasing. ([source](https://en.wikipedia.org/wiki/High-context_and_low-context_cultures))

### `LOC-036` — high_low_context_communication (`ENCYC`)
- **DON'T:** DO NOT treat the high-context / low-context continuum as an empirically validated predictive law or a purely national label.
- **WHEN:** Building communication models, localization heuristics, or cultural training programs around high-context vs. low-context classifications.
- **WHY:** The framework has been criticized as lacking empirical validation and varies across professions, corporations, and online vs. offline settings, so stereotyping people purely by nationality yields brittle mispredictions.
- **PROOF:** Criticism of the high-context/low-context model for lacking empirical validation, plus its applicability across corporations, professions, and online/offline settings. ([source](https://en.wikipedia.org/wiki/High-context_and_low-context_cultures))

### `LOC-037` — identity_markers (`ENCYC`)
- **DON'T:** DO NOT paraphrase, normalize, or swap out a single word or phrasing that operates as a group shibboleth without verifying its insider/outsider signaling role.
- **WHEN:** Localizing community-identifying copy, cultural passwords, or phrasing tied to group loyalty, segregation, or unreflective moral formulas.
- **WHY:** Because a shibboleth distinguishes insiders from outsiders via a specific custom, phrasing, or single word, substituting a semantically equivalent synonym erases the loyalty signal or exposes the speaker as an outgroup member.
- **PROOF:** Shibboleth single-word/phrasing ingroup-outgroup boundary signaling. ([source](https://en.wikipedia.org/wiki/Shibboleth))

### `LOC-038` — lexical_gaps (`ENCYC`)
- **DON'T:** DO NOT treat a lexical gap (lacuna) as an absolute barrier that renders a source text's meaning untranslatable.
- **WHEN:** Localizing source concepts or culturally specific words that have no one-to-one target-language equivalent.
- **WHY:** A lacuna indicates the absence of a single matching word, not impossibility of meaning transfer; translators can compensate via translation procedures so meaning is virtually always conveyed, even if not with exact technical equivalence.
- **PROOF:** Lexical lacuna compensated via translation procedures without absolute untranslatability. ([source](https://en.wikipedia.org/wiki/Untranslatability))

### `LOC-039` — linguistic_historiography (`ENCYC`)
- **DON'T:** DO NOT attribute the "Sapir–Whorf hypothesis" or the "weak vs. strong" dichotomy as formal claims authored by Edward Sapir and Benjamin Lee Whorf.
- **WHEN:** Grounding localization, anthropology, or cognitive-linguistics specifications in primary scholarship.
- **WHY:** Neither Sapir nor Whorf stated their relativity principle as a formal hypothesis or used the weak-versus-strong dichotomy; citing retrospective labels as their stated framework misrepresents the primary record.
- **PROOF:** The "Sapir–Whorf hypothesis" misnomer and retrospective weak/strong split. ([source](https://en.wikipedia.org/wiki/Linguistic_relativity))

### `LOC-040` — pragmatic_register (`ENCYC`)
- **DON'T:** DO NOT mix casual phonological reductions (-in vs. -ing), informal lexical variants (dad/kid), or nonstandard slang (hella, ain't, y'all) into formal/public-register localization.
- **WHEN:** Authoring or localizing speech and copy intended for official, public, or prescriptive formal communicative situations.
- **WHY:** Formal public settings trigger prescriptive norms—velar nasal -ing over alveolar -in, formal nouns like father/child over dad/kid, and exclusion of slang—so casual cues violate situational appropriateness.
- **PROOF:** Formal vs. casual register phonological and lexical cue mismatch. ([source](https://en.wikipedia.org/wiki/Register_%28sociolinguistics%29))

### `LOC-041` — pragmatics_ambiguity (`ENCYC`)
- **DON'T:** NEVER attempt to resolve ambiguity by narrowing word-level boundary precision as if you were fixing vagueness.
- **WHEN:** Messages, specifications, or prompts where multiple distinct interpretations compete because context or a shared interpretive frame is missing.
- **WHY:** Ambiguity is caused by an undefined frame of meaning rather than fuzzy boundaries; refining thresholds or word precision leaves the competing mental models intact and forces readers to project prior assumptions and imagination.
- **PROOF:** Ambiguity vs. vagueness epistemic conflation: competing discrete interpretations versus a single fuzzy-bounded concept. ([source](https://en.wikipedia.org/wiki/Ambiguity))

### `LOC-042` — pragmatics_ambiguity (`ENCYC`)
- **DON'T:** DO NOT treat ambiguity as informational uncertainty solvable by probability estimates or raw data alone without defining the shared frame.
- **WHEN:** Cross-group communication or requirements resolution where participants disagree on what the problem is or what counts as a valid answer.
- **WHY:** Uncertainty assumes meanings and outcomes are known while likelihoods are unknown, whereas ambiguity means even the problem definition and valid resolution criteria are undefined—more facts without explicit framing just reinforce divergent interpretations.
- **PROOF:** Ambiguity vs. uncertainty category error: undefined interpretive frame versus known outcomes with unassessed likelihoods. ([source](https://en.wikipedia.org/wiki/Ambiguity))

### `LOC-043` — register_modeling (`ENCYC`)
- **DON'T:** DO NOT model sociolinguistic registers as discrete, cleanly separated buckets isolated from regional or age dialects.
- **WHEN:** Designing style-transfer systems, discourse classifiers, or multi-register localization pipelines.
- **WHY:** Registers form a continuous spectrum without sharp boundaries and intersect with user-based variation such as regional and age dialects, causing rigid discrete-bucket schemas to misclassify real-world utterances.
- **PROOF:** Continuous register spectrum overlapping regional and age dialects. ([source](https://en.wikipedia.org/wiki/Register_%28sociolinguistics%29))

### `LOC-044` — register_terminology (`ENCYC`)
- **DON'T:** DO NOT treat "register", "field", or "tenor" as standardized, consensus-defined technical primitives across sociolinguistics frameworks.
- **WHEN:** Reconciling style, genre, diatype, sociolect, or register specifications across different linguistics papers or annotation guides.
- **WHY:** Scholars hold contradictory definitions of register, field, and tenor—and Crystal and Davy critique the indiscriminate use of "register"—so assuming uniform terminology across sources silently introduces annotation mismatches.
- **PROOF:** Crystal and Davy critique and contradictory scholarly definitions of register, field, and tenor. ([source](https://en.wikipedia.org/wiki/Register_%28sociolinguistics%29))

### `LOC-045` — sociolinguistic_taxonomy (`ENCYC`)
- **DON'T:** DO NOT enforce a single universal distinction among "jargon", "slang", and "argot" across linguistic taxonomies or localization style guides.
- **WHEN:** Classifying, tagging, or translating specialized and nonstandard vocabularies across multiple reference sources.
- **WHY:** Authors interpret these terms inconsistently—some define jargon as secretive like argot, others tie it strictly to professional/technical circles, and others treat all three as synonymous—breaking cross-source tag consistency.
- **PROOF:** Contradictory scholarly definitions splitting or equating jargon, slang, and argot. ([source](https://en.wikipedia.org/wiki/Jargon))

### `LOC-046` — sociolinguistics_modeling (`ENCYC`)
- **DON'T:** DO NOT conflate plurilingualism (individual multi-language ability) or static lexical borrowing with active code-switching.
- **WHEN:** Annotating multilingual datasets, modeling user language profiles, or analyzing mixed-language conversations.
- **WHY:** Plurilingualism measures an individual's capability, whereas code-switching is real-time alternation signaling shared identity, audience alignment, or expressive need—and linguists separate stable word/morpheme borrowing from true syntactic/phonological code-switching.
- **PROOF:** Code-switching vs. plurilingualism and linguistic borrowing distinction. ([source](https://en.wikipedia.org/wiki/Code-switching))

### `LOC-047` — specialized_terminology (`ENCYC`)
- **DON'T:** DO NOT deploy field-specific jargon—especially terms sharing surface forms with everyday words but carrying narrower, exact definitions—to outgroup audiences without explicit disambiguation.
- **WHEN:** Technical documentation, cross-functional communication, or localization targeting audiences outside the originating profession, trade, or ingroup.
- **WHY:** Outgroup readers lack the specialized context and decode familiar terms under their broader colloquial meanings instead of the narrower, exact ingroup definition, producing systematic misinterpretation.
- **PROOF:** Jargon semantic narrowing vs. colloquial polysemy causing outgroup comprehension failure. ([source](https://en.wikipedia.org/wiki/Jargon))

### `LOC-048` — translation_ideology (`ENCYC`)
- **DON'T:** DO NOT label words "untranslatable" to claim that a language possesses an irreducible "national genius" or unique cultural "soul."
- **WHEN:** Authoring localization commentary, translation rationales, or cross-cultural product notes on culturally loaded terms.
- **WHY:** Invoking untranslatability reinforces nationalist essentialism—treating lexical gaps as proof of a distinct cultural essence—which obscures standard translation procedures and exaggerates inter-lingual barriers.
- **PROOF:** Brian James Baer and Alexandra Jaffe's critique of "untranslatable" national-genius essentialism. ([source](https://en.wikipedia.org/wiki/Untranslatability))
