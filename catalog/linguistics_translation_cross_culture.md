# Localization, Unicode & Cross-Cultural Comm — Negative-Space Constraints (`48` verified)

> Turkish İ/ı crash, mojibake, RTL/LTR bugs, MM/DD dates, false friends & face-loss norms  
> **Compressed constraints:** `48` | **Back to:** [README.md](../README.md)

## Tier S — Hard Laws, Proofs, Filings, Recalls, Exploits & Precedents (15)

### `LOC-001` — bidi_text_rendering
- **DON'T:** NEVER render right-to-left (RTL) scripts such as Hebrew, Arabic, Urdu, or Persian using a unidirectional left-to-right (LTR) text engine.
- **WHEN (Context/Regime):** Displaying RTL words or names (e.g., Hebrew "שרה") in UI labels, editors, or legacy rendering pipelines built for single-direction output.
- **WHY IT BREAKS:** Unidirectional engines lay out glyphs strictly left-to-right, reversing visual character order (placing initial RTL letters on the wrong side) and destroying legibility and word identity.
- **PROOF:** Unidirectional display corruption of Hebrew RTL name "שרה" (sin on right, resh middle, heh left) in single-direction computer programs. ([source](https://en.wikipedia.org/wiki/Bidirectional_text))

### `LOC-002` — bidi_text_rendering
- **DON'T:** DO NOT apply blanket RTL reversal to an entire Arabic, Urdu, or Persian text run without isolating embedded LTR spans.
- **WHEN (Context/Regime):** Rendering or reversing Arabic, Urdu, or Persian strings containing mathematical expressions, numeric dates, numbers with units, or embedded English—or embedding Arabic inside English.
- **WHY IT BREAKS:** Arabic and Arabic-derived scripts are bidirectional rather than purely RTL: numbers bearing units, numeric dates, formulas, and embedded English run LTR inside the RTL stream, so naive global reversal scrambles values, equations, and cross-script phrases.
- **PROOF:** Bidirectional embedding rule for Arabic and Arabic-derived scripts (Urdu, Persian) mixing RTL prose with LTR mathematics, numeric dates, unit-bearing numbers, and English. ([source](https://en.wikipedia.org/wiki/Bidirectional_text))

### `LOC-003` — character_encoding
- **DON'T:** NEVER parse, sanitize, or render every code point in a character encoding as a printable natural-language symbol.
- **WHEN (Context/Regime):** Processing byte or code-point streams in ASCII, ISO/IEC 8859, UTF-8, or UTF-16 text pipelines.
- **WHY IT BREAKS:** Code spaces include control characters and whitespace whose roles are structural or functional outside spoken language; stripping, printing, or misclassifying them as language glyphs breaks framing, delimiters, and layout semantics.
- **PROOF:** Non-linguistic functional code points (control characters and whitespace) embedded within character sets alongside natural-language symbols. ([source](https://en.wikipedia.org/wiki/Character_encoding))

### `LOC-004` — character_encoding
- **DON'T:** DO NOT assume application programs or OS APIs encode strings in UTF-8 solely because 99.0% of web sites serve UTF-8.
- **WHEN (Context/Regime):** Passing character data across web frontends, native desktop/mobile applications, and operating-system interfaces.
- **WHY IT BREAKS:** While UTF-8 dominates the World Wide Web, operating systems and application programs widely operate on UTF-16 alongside UTF-8; assuming UTF-8 without explicit encoding checks or transcoding misdecodes multi-byte code points.
- **PROOF:** Web UTF-8 dominance (99.0% of surveyed websites as of September 2026) versus dual UTF-8/UTF-16 usage in application programs and OS tasks. ([source](https://en.wikipedia.org/wiki/Character_encoding))

### `LOC-005` — character_encoding
- **DON'T:** NEVER store or transmit multilingual or general natural-language text using legacy restricted encodings modeled on telegraphy subsets.
- **WHEN (Context/Regime):** Persisting or transmitting non-English scripts, lowercase orthography, or full punctuation across modern software systems.
- **WHY IT BREAKS:** Early restricted code spaces lack code points for lowercase letters, extended punctuation, and non-Latin writing systems, causing silent character loss or corruption unless replaced by broader encodings such as UTF-8 or UTF-16.
- **PROOF:** Code-space truncation in early telegraphy- and early-computer-derived encodings limited to uppercase letters, numerals, and narrow punctuation versus ISO/IEC 8859, UTF-8, and UTF-16. ([source](https://en.wikipedia.org/wiki/Character_encoding))

### `LOC-006` — character_encoding
- **DON'T:** NEVER decode a byte stream with a guessed or mismatched character encoding across 8-bit European, 16-bit Asian, or variable-width UTF-8/UTF-16 encodings.
- **WHEN (Context/Regime):** Ingesting, transmitting, or displaying text whose source encoding metadata is missing, stripped, or overridden.
- **WHY IT BREAKS:** Differing constant-length (16-bit Asian vs. 8-bit European) and variable-length (UTF-8, UTF-16) encodings misalign byte boundaries, causing multiple consecutive symbols in one encoding to collapse into a single unrelated symbol (or vice versa) and invalid byte sequences to become ⟨⟩ replacement characters.
- **PROOF:** Mojibake (文字化け) cross-encoding byte-boundary corruption and ⟨⟩ replacement. ([source](https://en.wikipedia.org/wiki/Mojibake))

### `LOC-007` — glyph_rendering
- **DON'T:** NEVER misdiagnose missing-font or missing-glyph rendering fallbacks (hex-codepoint blocks or valid ⟨⟩ placeholders) as mojibake or re-transcode the underlying bytes.
- **WHEN (Context/Regime):** Triaging UI or document text displaying hexadecimal code-point boxes or generic replacement characters when the character encoding is already valid.
- **WHY IT BREAKS:** Missing-glyph boxes and fallback ⟨⟩ glyphs result from correct software error handling when a font lacks the required glyph, not from encoding mismatch; re-encoding already valid bytes destroys intact text data.
- **PROOF:** Missing-glyph rendering fallback (hex blocks / valid ⟨⟩) vs. mojibake encoding corruption. ([source](https://en.wikipedia.org/wiki/Mojibake))

### `LOC-008` — numeric_localization
- **DON'T:** NEVER hardcode dot (.) as the decimal mark or comma (,) as the digit-grouping separator in international number parsers or formatters.
- **WHEN (Context/Regime):** Parsing, validating, or rendering decimal numbers across locales with differing official decimal marks.
- **WHY IT BREAKS:** Countries officially designate different symbols (comma vs. baseline or middle dot) to separate integer and fractional parts; misidentifying a locale's decimal comma as a thousands separator shifts numeric magnitude by orders of magnitude.
- **PROOF:** National divergence between decimal point (baseline or vertically middle dot) and decimal comma across official country standards. ([source](https://en.wikipedia.org/wiki/Decimal_separator))

### `LOC-009` — numeric_localization
- **DON'T:** NEVER say "point" or "comma" to read a decimal separator in ICAO-regulated air traffic control voice transmissions.
- **WHEN (Context/Regime):** Spoken air traffic control (ATC) communications governed by ICAO rules, especially across multilingual crews and controllers.
- **WHY IT BREAKS:** Everyday speakers call the radix mark "point" or "comma" depending on native convention, creating cross-locale confusion over fractional vs. grouping boundaries; ICAO mandates "decimal" to prevent dangerous numeric misreads.
- **PROOF:** International Civil Aviation Organization (ICAO) radio communication standard mandating the spoken word "decimal" instead of "point" or "comma". ([source](https://en.wikipedia.org/wiki/Decimal_separator))

### `LOC-010` — search_and_indexing
- **DON'T:** DO NOT conflate unordered classification with collation, or run binary/interpolation search on data not ordered by a consistent collation algorithm.
- **WHEN (Context/Regime):** Implementing fast item lookup, range queries, or absence confirmation on localized lists and catalogs.
- **WHY IT BREAKS:** Classification groups items without ordering the classes, whereas binary search, interpolation search, and boundary/absence checks depend on a total sort-key order (such as the Unicode Collation Algorithm); violating collation order breaks search correctness.
- **PROOF:** Collation vs. classification prerequisite for binary search and absence confirmation. ([source](https://en.wikipedia.org/wiki/Collation))

### `LOC-011` — turkic_case_folding
- **DON'T:** NEVER apply English/ASCII case-folding (i <-> I) to identifiers, keys, or protocol strings under a Turkish or Turkic locale, nor conflate dotted İ/i and dotless I/ı as one letter.
- **WHEN (Context/Regime):** Uppercasing, lowercasing, or case-insensitive matching Latin-script strings when the system or user locale is Turkish or a Turkic language.
- **WHY IT BREAKS:** Unlike English, Turkic alphabets treat dotted İ/i and dotless I/ı as two distinct letters: lowercasing "I" yields "ı" and uppercasing "i" yields "İ", breaking string equality, parser keywords, and round-trip case conversion.
- **PROOF:** Turkish dotted İ/i and dotless I/ı case-mapping failure (i uppercasing to İ and I lowercasing to ı instead of I/i). ([source](https://en.wikipedia.org/wiki/Dotted_and_dotless_I_in_computing))

### `LOC-012` — unicode_canonical_equivalence
- **DON'T:** NEVER compare, search, or alphabetize Unicode strings by raw code-point sequence without applying Unicode normalization first.
- **WHEN (Context/Regime):** Comparing, indexing, or sorting text containing combining diacritics (e.g., U+006E + U+0303 vs. U+00F1) or Hangul (precomposed syllable blocks vs. conjoining jamo).
- **WHY IT BREAKS:** Canonically equivalent code-point sequences represent the exact same character in appearance and meaning, yet raw unnormalized byte/code-point comparisons treat decomposed and precomposed forms as distinct strings and fail lookups.
- **PROOF:** Unicode canonical equivalence failure (U+006E U+0303 vs. U+00F1 and Hangul jamo vs. syllable blocks). ([source](https://en.wikipedia.org/wiki/Unicode_equivalence))

### `LOC-013` — unicode_collation
- **DON'T:** NEVER assume a collation sort produces a deterministic total order or stable tie-breaking among items sharing identical sort keys.
- **WHEN (Context/Regime):** Sorting localized records, paginating results, or comparing items with equal collation keys.
- **WHY IT BREAKS:** A collation method defines a total order only on sort-key identifiers, yielding merely a total preorder on the underlying items; items mapped to the same sort key have no defined relative order.
- **PROOF:** Collation total order on sort keys inducing only a total preorder on items. ([source](https://en.wikipedia.org/wiki/Collation))

### `LOC-014` — unicode_compatibility_equivalence
- **DON'T:** NEVER equate Unicode compatibility equivalence with canonical equivalence or blindly substitute compatibility-equivalent sequences across visual rendering contexts.
- **WHEN (Context/Regime):** Handling typographic ligatures (e.g., U+FB00 ﬀ vs. U+0066 U+0066) or other compatibility-equivalent forms across both indexing and display pipelines.
- **WHY IT BREAKS:** Canonical equivalence implies compatibility, but compatibility equivalence does NOT imply canonical equivalence; compatible sequences can have distinct visual appearances and are substitutable in sorting or indexing but not unconditionally in all applications.
- **PROOF:** Unicode compatibility vs. canonical equivalence asymmetry (U+FB00 ﬀ ligature vs. U+0066 U+0066). ([source](https://en.wikipedia.org/wiki/Unicode_equivalence))

### `LOC-015` — unicode_encoding
- **DON'T:** NEVER assume 1 byte equals 1 character or use single-byte extended-ASCII offsets when slicing, counting, or buffering UTF-8 text outside the 128-character ASCII subset.
- **WHEN (Context/Regime):** Processing any of the 1,112,064 valid Unicode code points in UTF-8 string manipulation, truncation, or storage pipelines.
- **WHY IT BREAKS:** Only the first 128 Unicode code points match single-byte ASCII; all higher code points encode across two to four 8-bit code units, so byte-indexed truncation splits multi-byte sequences and corrupts characters.
- **PROOF:** UTF-8 variable-width 1-to-4-byte encoding vs. 128-character ASCII compatibility subset. ([source](https://en.wikipedia.org/wiki/UTF-8))

## Tier A — Repeated Empirical Failure Modes & Postmortems (13)

### `LOC-016` — date_time_localization
- **DON'T:** DO NOT serialize cross-border protocol dates using regional notations or legacy RFC 822 email strings instead of ISO 8601 / RFC 3339.
- **WHEN (Context/Regime):** Designing new internet protocols, APIs, or web payloads exchanged between users and systems with different regional date conventions.
- **WHY IT BREAKS:** Regional date orders conflict globally and RFC 822 relies on English month abbreviations and two-digit years ("20 Jun 82 14:01:17"), whereas RFC 3339 and W3C require unambiguous ISO 8601 format ("1982-06-20").
- **PROOF:** RFC 3339 ("Date and Time on the Internet: Timestamps", 1982-06-20) and W3C international date guidance superseding ambiguous regional and RFC 822 (20 Jun 82) formats. ([source](https://en.wikipedia.org/wiki/Date_and_time_notation))

### `LOC-017` — date_time_localization
- **DON'T:** NEVER assume one rigid timestamp parser can consume email, calendaring, and modern web internet RFC dates interchangeably.
- **WHEN (Context/Regime):** Integrating email headers (RFC 822), iCalendar objects (RFC 2445), and modern JSON/web timestamps (RFC 3339).
- **WHY IT BREAKS:** Even official internet RFCs encode timestamps with incompatible syntax—space-separated month names in RFC 822, compact unhyphenated "T...Z" strings in RFC 2445, and hyphenated ISO dates in RFC 3339—causing single-format parsers to reject valid inputs.
- **PROOF:** Format divergence across internet standards: RFC 822 ("[day ,] 20 Jun 82 14:01:17"), RFC 2445 ("19960401T235959Z"), and RFC 3339 ("1982-06-20"). ([source](https://en.wikipedia.org/wiki/Date_and_time_notation))

### `LOC-018` — figurative_translation
- **DON'T:** NEVER translate or parse idiomatic expressions compositionally word-by-word from the literal meanings of their constituent words.
- **WHEN (Context/Regime):** Translating natural-language text containing formulaic expressions (e.g., English's ~25,000 idioms).
- **WHY IT BREAKS:** An idiom's figurative meaning diverges completely from the literal meanings of each component word, so literal word-by-word translation produces nonsensical or contradictory output ("injury" instead of "good luck" for "break a leg").
- **PROOF:** Non-compositional idiomatic expressions ("spill the beans", "raining cats and dogs", "break a leg"). ([source](https://en.wikipedia.org/wiki/Idiom))

### `LOC-019` — i18n_l10n_architecture
- **DON'T:** NEVER begin per-locale localization (l10n) before engineering internationalization (i18n) separation into the software architecture.
- **WHEN (Context/Regime):** Expanding an application from a single launch market to multiple target languages and regional specifications.
- **WHY IT BREAKS:** Localization must be repeated for every target locale and relies on i18n abstractions; skipping upfront i18n forces invasive engineering rewrites across the codebase each time a new language or region is added.
- **PROOF:** Software i18n-before-l10n architectural separation: designing once for adaptation without engineering changes before repeated per-locale localization. ([source](https://en.wikipedia.org/wiki/Internationalization_and_localization))

### `LOC-020` — i18n_l10n_architecture
- **DON'T:** DO NOT treat English as a single monolithic locale without separating North American and Commonwealth spelling and regional conventions.
- **WHEN (Context/Regime):** Localizing UI copy, documentation, or regional presets across North American and Commonwealth English markets.
- **WHY IT BREAKS:** Even within the same language, regional peculiarities and orthography diverge systematically (e.g., "-ization" vs. "-isation"), producing inconsistent or non-native copy when one English variant is served globally.
- **PROOF:** Intralingual regional localization split: North American "internationalization and localization" versus Commonwealth "internationalisation and localisation". ([source](https://en.wikipedia.org/wiki/Internationalization_and_localization))

### `LOC-021` — lexical_false_friends
- **DON'T:** NEVER infer word meaning from orthographic or phonetic resemblance across European languages without checking false-friend and polysemy traps.
- **WHEN (Context/Regime):** Translating or interpreting lookalike cognates across English, Spanish, French, Portuguese, Italian, German, or Norwegian—especially in medical, legal, family, or safety contexts.
- **WHY IT BREAKS:** False friends share surface form while carrying divergent, opposite, or hazardous meanings (e.g., "embarazada" = pregnant, "Gift" = poison, Norwegian "gift" = both married and poison), producing severe medical, legal, or social mistranslations.
- **PROOF:** Classic false friends documented since Les Faux Amis (1928): EN embarrassed/ES embarazada ('pregnant'), EN parents/PT parentes & IT parenti ('relatives'), EN demand/FR demander ('ask'), and EN gift/DE Gift ('poison')/NO gift ('married' and 'poison'). ([source](https://en.wikipedia.org/wiki/False_friend))

### `LOC-022` — lexical_false_friends
- **DON'T:** NEVER assume a borrowed loanword preserves the full semantic range of its source language when translating back or across languages.
- **WHEN (Context/Regime):** Translating loanwords such as "Angst" or "gymnasium" between German, English, Latin, or Ancient Greek contexts.
- **WHY IT BREAKS:** Loanwords borrowed into a narrow domain shed their broader original senses and evolve separate meanings, turning historical cognates into false friends across academic, psychological, and everyday registers.
- **PROOF:** Loanword semantic restriction in German Angst ('fear' general vs. English psychological anxiety) and gymnasium (Latin/Ancient Greek 'education' + 'exercise' vs. German academic school vs. English athletic facility). ([source](https://en.wikipedia.org/wiki/False_friend))

### `LOC-023` — localization_terminology
- **DON'T:** DO NOT assume target languages share English's terminological distinction between written "translation" and oral or signed "interpretation."
- **WHEN (Context/Regime):** Designing multilingual localization UIs, vendor contracts, or service taxonomy labels across languages.
- **WHY IT BREAKS:** The written-translation versus oral/signed-interpretation split exists in English but not in all languages, so mapping English UI labels one-to-one without disambiguation creates ambiguous or inaccurate target terminology.
- **PROOF:** Non-universal English lexical boundary between translation and interpretation. ([source](https://en.wikipedia.org/wiki/Translation))

### `LOC-024` — machine_translation
- **DON'T:** NEVER deploy uncustomized machine translation without human intervention for emotionally nuanced, culturally sensitive prose or live simultaneous interpretation without visual cues.
- **WHEN (Context/Regime):** Translating general expressive text across differing grammatical/tonal/cultural norms or performing simultaneous interpretation, as opposed to domain-customized technical or official texts.
- **WHY IT BREAKS:** MT lacks semantic precision and depth across linguistic, grammatical, tonal, and cultural gaps, cannot replace human translators understanding target customs and historical context, and degrades without human intervention and visual cues during simultaneous interpretation.
- **PROOF:** Machine translation tonal/cultural failure and human + visual-cue requirement in simultaneous interpretation. ([source](https://en.wikipedia.org/wiki/Machine_translation))

### `LOC-025` — multilingual_tokenization
- **DON'T:** NEVER assume code-switching occurs only at sentence or whitespace-separated word boundaries in multilingual speech or text.
- **WHEN (Context/Regime):** Tokenizing, language-identifying, or translating multilingual discourse involving synthetic languages.
- **WHY IT BREAKS:** Multilingual speakers switch codes across sentences, sentence fragments, words, and individual morphemes in synthetic languages while obeying each variety's syntax and phonology, breaking word-level language splitters.
- **PROOF:** Intra-word morpheme-level code-switching in synthetic languages. ([source](https://en.wikipedia.org/wiki/Code-switching))

### `LOC-026` — numeric_localization
- **DON'T:** DO NOT modify a locale's decimal separator independently without updating its thousands/digit-grouping separator to match.
- **WHEN (Context/Regime):** Configuring custom numeric formatting templates or overriding locale separators in UI and data-export pipelines.
- **WHY IT BREAKS:** The choice of decimal separator directly constrains the valid thousands separator; changing one without the other can assign the same symbol (comma or dot) to both fractional separation and digit grouping, making numbers unreadable.
- **PROOF:** Coupled dependency between official decimal mark choice and thousands separator selection in digit grouping. ([source](https://en.wikipedia.org/wiki/Decimal_separator))

### `LOC-027` — translation_interference
- **DON'T:** DO NOT allow source-language words, grammar, or syntax to inadvertently spill over into target-language renderings during translation.
- **WHEN (Context/Regime):** Translating written texts from a source language into an equivalent target-language rendering.
- **WHY IT BREAKS:** Unchecked cross-linguistic interference leaks source-language lexical items, grammar, and syntax into the target text, corrupting target-language equivalence even though deliberate calques or loanwords occasionally enrich a language.
- **PROOF:** Inadvertent source-language spill-over (unintended calques and syntactic interference) in translation. ([source](https://en.wikipedia.org/wiki/Translation))

### `LOC-028` — web_encoding_standards
- **DON'T:** DO NOT serve web pages or build modern interchange pipelines on legacy non-UTF-8 encodings instead of UTF-8.
- **WHEN (Context/Regime):** Publishing web pages (99.1% UTF-8 as of 2026) or exchanging text across modern operating systems and programming languages.
- **WHY IT BREAKS:** Modern web standards treat UTF-8 as dominant or the sole allowed encoding across all countries and languages; emitting non-UTF-8 encodings triggers avoidable internationalization and decoding failures.
- **PROOF:** 99.1% UTF-8 web dominance and single-encoding mandate in modern standards. ([source](https://en.wikipedia.org/wiki/UTF-8))

## Tier B — Behavioral, Cognitive & Social Failure Mechanics (20)

### `LOC-029` — cognitive_linguistics
- **DON'T:** NEVER build localization or cross-cultural UX assumptions on strong linguistic determinism (assuming a user's language blocks them from conceiving categories it lacks).
- **WHEN (Context/Regime):** Designing cross-language conceptual workflows, user education, or cognitive accessibility models across distinct language families.
- **WHY IT BREAKS:** Strong linguistic determinism—that language strictly limits and restricts cognitive categories—is rejected by contemporary linguists; empirical evidence supports only weak linguistic relativity where structures influence perception without obstructing thought.
- **PROOF:** Post-WWII rejection of strong linguistic determinism in favor of weak linguistic relativity. ([source](https://en.wikipedia.org/wiki/Linguistic_relativity))

### `LOC-030` — cross_cultural_face
- **DON'T:** NEVER deliver public contradiction, humiliation, or status-lowering criticism before peers in face-oriented cultures.
- **WHEN (Context/Regime):** Managing, negotiating, or giving corrective feedback in Chinese, Confucian-influenced East Asian, Arab, South/Southeast Asian, Persian, Russian, or other East Slavic group settings.
- **WHY IT BREAKS:** In these societies, face ties an individual's or group's dignity and prestige directly to perceived morality, honor, and authority within social relationships; public face loss ruptures group standing and triggers defensive breakdown rather than compliance.
- **PROOF:** Cross-cultural "face" dynamics linking social dignity, morality, honor, and authority across Chinese, Arab, Indonesian, Korean, Malaysian, Laotian, Indian, Japanese, Vietnamese, Filipino, Thai, Persian, and East Slavic societies. ([source](https://en.wikipedia.org/wiki/Face_%28sociological_concept%29))

### `LOC-031` — cross_cultural_face
- **DON'T:** DO NOT assume the English idiom "face" captures the full normative structure of Chinese or Confucian-influenced face obligations.
- **WHEN (Context/Regime):** Interpreting interpersonal leverage, deference, and honor obligations in Chinese, Japanese, Korean, or Vietnamese negotiations.
- **WHY IT BREAKS:** Although English borrowed the term from Chinese, Chinese face operates through complex Confucian rules of morality, authority, and group honor rather than simple personal embarrassment, causing outsiders to misread concessions and refusals.
- **PROOF:** Lexical borrowing of "face" into English from Chinese versus deeper Confucian social-hierarchy dynamics in China, Japan, Vietnam, and Korea. ([source](https://en.wikipedia.org/wiki/Face_%28sociological_concept%29))

### `LOC-032` — cultural_dimensions_modeling
- **DON'T:** NEVER project Hofstede's national cultural dimension scores (PDI, IDV, MAS, UAI, LTO, IVR) onto an individual user, customer, or employee.
- **WHEN (Context/Regime):** Personalizing interfaces, evaluating individual behavior, or making management decisions for specific people using Hofstede's six dimensions.
- **WHY IT BREAKS:** Hofstede's dimensions capture aggregate national-level tendencies rather than individual-level preferences; applying country averages to an individual commits the ecological fallacy and ignores within-nation variance.
- **PROOF:** Scope limit of Hofstede's factor analysis (derived from 1967–1973 IBM employee surveys) measuring national rather than individual cultural preferences. ([source](https://en.wikipedia.org/wiki/Hofstede%27s_cultural_dimensions_theory))

### `LOC-033` — euphemism_translation
- **DON'T:** DO NOT translate euphemisms literally or take euphemistic phrasing at surface value in clinical, safety, or sensitive cross-cultural communication.
- **WHEN (Context/Regime):** Localizing, moderating, or triaging speech and text involving disability, sex, bodily functions, pain, violence, illness, death, or profanity.
- **WHY IT BREAKS:** Euphemisms deliberately replace unpleasant or offensive words with mild, neutral, or humorous substitutes to downplay severity; literal translation either misses the actual symptom/harm referent or strips the social buffer and causes acute offense.
- **PROOF:** Euphemistic substitution masking or softening taboo topics (disability, sex, bodily functions, pain, violence, illness, death). ([source](https://en.wikipedia.org/wiki/Euphemism))

### `LOC-034` — high_low_context_communication
- **DON'T:** NEVER rely on implicit context, understatement, or unspoken nonverbal cues when communicating with low-context audiences or in explicit text channels.
- **WHEN (Context/Regime):** Communicating warnings, instructions, or expectations across low-context cultures or text-mediated online environments lacking shared nonverbal channels.
- **WHY IT BREAKS:** Low-context receivers extract meaning primarily from direct, explicit verbal statements; unstated subtext or subtle hints are ignored or misread as absence of objection or requirement.
- **PROOF:** Low-context communication dependence on explicit verbal messages versus high-context reliance on implicit gestures and relational cues. ([source](https://en.wikipedia.org/wiki/High-context_and_low-context_cultures))

### `LOC-035` — high_low_context_communication
- **DON'T:** NEVER take minimalist or indirect verbal responses at literal face value inside high-context cultures, professions, or corporate settings.
- **WHEN (Context/Regime):** Operating in high-context national communities, tightly knit professions, corporate subcultures, or offline relational meetings.
- **WHY IT BREAKS:** High-context communicators pack critical meaning into indirect wording, small behavioral cues, and shared relational history; treating brief or polite surface remarks as literal consent misses active disagreement or hidden constraints.
- **PROOF:** High-context encoding of substantive meaning in small gestures, relations, and indirect verbal phrasing. ([source](https://en.wikipedia.org/wiki/High-context_and_low-context_cultures))

### `LOC-036` — high_low_context_communication
- **DON'T:** DO NOT treat the high-context / low-context continuum as an empirically validated predictive law or a purely national label.
- **WHEN (Context/Regime):** Building communication models, localization heuristics, or cultural training programs around high-context vs. low-context classifications.
- **WHY IT BREAKS:** The framework has been criticized as lacking empirical validation and varies across professions, corporations, and online vs. offline settings, so stereotyping people purely by nationality yields brittle mispredictions.
- **PROOF:** Criticism of the high-context/low-context model for lacking empirical validation, plus its applicability across corporations, professions, and online/offline settings. ([source](https://en.wikipedia.org/wiki/High-context_and_low-context_cultures))

### `LOC-037` — identity_markers
- **DON'T:** DO NOT paraphrase, normalize, or swap out a single word or phrasing that operates as a group shibboleth without verifying its insider/outsider signaling role.
- **WHEN (Context/Regime):** Localizing community-identifying copy, cultural passwords, or phrasing tied to group loyalty, segregation, or unreflective moral formulas.
- **WHY IT BREAKS:** Because a shibboleth distinguishes insiders from outsiders via a specific custom, phrasing, or single word, substituting a semantically equivalent synonym erases the loyalty signal or exposes the speaker as an outgroup member.
- **PROOF:** Shibboleth single-word/phrasing ingroup-outgroup boundary signaling. ([source](https://en.wikipedia.org/wiki/Shibboleth))

### `LOC-038` — lexical_gaps
- **DON'T:** DO NOT treat a lexical gap (lacuna) as an absolute barrier that renders a source text's meaning untranslatable.
- **WHEN (Context/Regime):** Localizing source concepts or culturally specific words that have no one-to-one target-language equivalent.
- **WHY IT BREAKS:** A lacuna indicates the absence of a single matching word, not impossibility of meaning transfer; translators can compensate via translation procedures so meaning is virtually always conveyed, even if not with exact technical equivalence.
- **PROOF:** Lexical lacuna compensated via translation procedures without absolute untranslatability. ([source](https://en.wikipedia.org/wiki/Untranslatability))

### `LOC-039` — linguistic_historiography
- **DON'T:** DO NOT attribute the "Sapir–Whorf hypothesis" or the "weak vs. strong" dichotomy as formal claims authored by Edward Sapir and Benjamin Lee Whorf.
- **WHEN (Context/Regime):** Grounding localization, anthropology, or cognitive-linguistics specifications in primary scholarship.
- **WHY IT BREAKS:** Neither Sapir nor Whorf stated their relativity principle as a formal hypothesis or used the weak-versus-strong dichotomy; citing retrospective labels as their stated framework misrepresents the primary record.
- **PROOF:** The "Sapir–Whorf hypothesis" misnomer and retrospective weak/strong split. ([source](https://en.wikipedia.org/wiki/Linguistic_relativity))

### `LOC-040` — pragmatic_register
- **DON'T:** DO NOT mix casual phonological reductions (-in vs. -ing), informal lexical variants (dad/kid), or nonstandard slang (hella, ain't, y'all) into formal/public-register localization.
- **WHEN (Context/Regime):** Authoring or localizing speech and copy intended for official, public, or prescriptive formal communicative situations.
- **WHY IT BREAKS:** Formal public settings trigger prescriptive norms—velar nasal -ing over alveolar -in, formal nouns like father/child over dad/kid, and exclusion of slang—so casual cues violate situational appropriateness.
- **PROOF:** Formal vs. casual register phonological and lexical cue mismatch. ([source](https://en.wikipedia.org/wiki/Register_%28sociolinguistics%29))

### `LOC-041` — pragmatics_ambiguity
- **DON'T:** NEVER attempt to resolve ambiguity by narrowing word-level boundary precision as if you were fixing vagueness.
- **WHEN (Context/Regime):** Messages, specifications, or prompts where multiple distinct interpretations compete because context or a shared interpretive frame is missing.
- **WHY IT BREAKS:** Ambiguity is caused by an undefined frame of meaning rather than fuzzy boundaries; refining thresholds or word precision leaves the competing mental models intact and forces readers to project prior assumptions and imagination.
- **PROOF:** Ambiguity vs. vagueness epistemic conflation: competing discrete interpretations versus a single fuzzy-bounded concept. ([source](https://en.wikipedia.org/wiki/Ambiguity))

### `LOC-042` — pragmatics_ambiguity
- **DON'T:** DO NOT treat ambiguity as informational uncertainty solvable by probability estimates or raw data alone without defining the shared frame.
- **WHEN (Context/Regime):** Cross-group communication or requirements resolution where participants disagree on what the problem is or what counts as a valid answer.
- **WHY IT BREAKS:** Uncertainty assumes meanings and outcomes are known while likelihoods are unknown, whereas ambiguity means even the problem definition and valid resolution criteria are undefined—more facts without explicit framing just reinforce divergent interpretations.
- **PROOF:** Ambiguity vs. uncertainty category error: undefined interpretive frame versus known outcomes with unassessed likelihoods. ([source](https://en.wikipedia.org/wiki/Ambiguity))

### `LOC-043` — register_modeling
- **DON'T:** DO NOT model sociolinguistic registers as discrete, cleanly separated buckets isolated from regional or age dialects.
- **WHEN (Context/Regime):** Designing style-transfer systems, discourse classifiers, or multi-register localization pipelines.
- **WHY IT BREAKS:** Registers form a continuous spectrum without sharp boundaries and intersect with user-based variation such as regional and age dialects, causing rigid discrete-bucket schemas to misclassify real-world utterances.
- **PROOF:** Continuous register spectrum overlapping regional and age dialects. ([source](https://en.wikipedia.org/wiki/Register_%28sociolinguistics%29))

### `LOC-044` — register_terminology
- **DON'T:** DO NOT treat "register", "field", or "tenor" as standardized, consensus-defined technical primitives across sociolinguistics frameworks.
- **WHEN (Context/Regime):** Reconciling style, genre, diatype, sociolect, or register specifications across different linguistics papers or annotation guides.
- **WHY IT BREAKS:** Scholars hold contradictory definitions of register, field, and tenor—and Crystal and Davy critique the indiscriminate use of "register"—so assuming uniform terminology across sources silently introduces annotation mismatches.
- **PROOF:** Crystal and Davy critique and contradictory scholarly definitions of register, field, and tenor. ([source](https://en.wikipedia.org/wiki/Register_%28sociolinguistics%29))

### `LOC-045` — sociolinguistic_taxonomy
- **DON'T:** DO NOT enforce a single universal distinction among "jargon", "slang", and "argot" across linguistic taxonomies or localization style guides.
- **WHEN (Context/Regime):** Classifying, tagging, or translating specialized and nonstandard vocabularies across multiple reference sources.
- **WHY IT BREAKS:** Authors interpret these terms inconsistently—some define jargon as secretive like argot, others tie it strictly to professional/technical circles, and others treat all three as synonymous—breaking cross-source tag consistency.
- **PROOF:** Contradictory scholarly definitions splitting or equating jargon, slang, and argot. ([source](https://en.wikipedia.org/wiki/Jargon))

### `LOC-046` — sociolinguistics_modeling
- **DON'T:** DO NOT conflate plurilingualism (individual multi-language ability) or static lexical borrowing with active code-switching.
- **WHEN (Context/Regime):** Annotating multilingual datasets, modeling user language profiles, or analyzing mixed-language conversations.
- **WHY IT BREAKS:** Plurilingualism measures an individual's capability, whereas code-switching is real-time alternation signaling shared identity, audience alignment, or expressive need—and linguists separate stable word/morpheme borrowing from true syntactic/phonological code-switching.
- **PROOF:** Code-switching vs. plurilingualism and linguistic borrowing distinction. ([source](https://en.wikipedia.org/wiki/Code-switching))

### `LOC-047` — specialized_terminology
- **DON'T:** DO NOT deploy field-specific jargon—especially terms sharing surface forms with everyday words but carrying narrower, exact definitions—to outgroup audiences without explicit disambiguation.
- **WHEN (Context/Regime):** Technical documentation, cross-functional communication, or localization targeting audiences outside the originating profession, trade, or ingroup.
- **WHY IT BREAKS:** Outgroup readers lack the specialized context and decode familiar terms under their broader colloquial meanings instead of the narrower, exact ingroup definition, producing systematic misinterpretation.
- **PROOF:** Jargon semantic narrowing vs. colloquial polysemy causing outgroup comprehension failure. ([source](https://en.wikipedia.org/wiki/Jargon))

### `LOC-048` — translation_ideology
- **DON'T:** DO NOT label words "untranslatable" to claim that a language possesses an irreducible "national genius" or unique cultural "soul."
- **WHEN (Context/Regime):** Authoring localization commentary, translation rationales, or cross-cultural product notes on culturally loaded terms.
- **WHY IT BREAKS:** Invoking untranslatability reinforces nationalist essentialism—treating lexical gaps as proof of a distinct cultural essence—which obscures standard translation procedures and exaggerates inter-lingual barriers.
- **PROOF:** Brian James Baer and Alexandra Jaffe's critique of "untranslatable" national-genius essentialism. ([source](https://en.wikipedia.org/wiki/Untranslatability))
