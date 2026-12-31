# Intelligence, OSINT & Counterintel (`58` constraints)

> Mirror imaging, circular reporting (Curveball), stovepiping & OTP reuse  
> Pillar: [Strategy, Game Theory & Institutions](README.md) · [Root](../../README.md)

## Tier S — Hard Laws, Proofs, Filings, Recalls, Exploits & Precedents (33)

### `INTEL-044` — comsec_qkd_side_channels (`PRIMARY`)
- **DON'T:** NEVER modulate coherent-state QKD optical pulses beyond sending-or-not-sending when claiming side-channel-free source security.
- **WHEN:** Deploying long-distance Quantum Key Distribution (QKD) using weak coherent-state sources and independent reference lasers.
- **WHY:** Modulating weak coherent pulses risks side-channel leakage across photon frequency spectrum, emission time, propagation direction, and spatial angular momentum; only a 3-state no-touch sending-or-not-sending protocol mapped from an ideal source achieves both source side-channel-free and measurement-device-independent security.
- **PROOF:** Practical scheme for long distance side-channel-free quantum key distribution with weak coherent states only (arXiv:1806.01708v1) ([source](http://arxiv.org/abs/1806.01708v1))

### `INTEL-045` — comsec_qkd_loss_misalignment (`PRIMARY`)
- **DON'T:** DO NOT bound QKD link security with nominal channel-loss assumptions or ignore single-photon-interference misalignment error scaling.
- **WHEN:** Evaluating achievable secure transmission distance for coherent-state side-channel-free QKD links at 200 to 300+ km.
- **WHY:** Security proofs fail unless derived under worst-case analysis imposing no limitation on channel or detection loss; additionally, increasing the single-photon-interference misalignment error rate from 10% to 30% collapses side-channel-free secure range from over 300 km to roughly 200 km.
- **PROOF:** Practical scheme for long distance side-channel-free quantum key distribution with weak coherent states only (arXiv:1806.01708v1) ([source](http://arxiv.org/abs/1806.01708v1))

### `INTEL-047` — sigint_half_duplex_cognitive_rf (`PRIMARY`)
- **DON'T:** NEVER assume cognitive RF relays gain capacity over non-cooperative interference channels across all topologies under half-duplex causal operation.
- **WHEN:** Analyzing or fielding a two-user Gaussian interference channel where a half-duplex cognitive source noisily overhears a primary source.
- **WHY:** Unlike idealized non-causal cognitive models, practical cognitive radios cannot simultaneously transmit and receive and only overhear primary messages causally through noise; in identifiable interference-symmetric and interference-asymmetric parameter regimes, half-duplex causal cognition yields zero generalized Degrees of Freedom (gDoF) advantage and becomes useless in practice.
- **PROOF:** On the Gaussian Interference Channel with Half-Duplex Causal Cognition (arXiv:1304.0604v2) ([source](http://arxiv.org/abs/1304.0604v2))

### `INTEL-048` — counterintel_anonymization_false_safety (`PRIMARY`)
- **DON'T:** NEVER treat an anonymized social-network dataset as re-identification-proof merely because current de-anonymization attacks fail empirically.
- **WHEN:** Assessing counterintelligence or OPSEC leakage before publishing anonymized social-graph data (such as Facebook-scale networks).
- **WHY:** Evaluations on a real-world Facebook dataset demonstrate that existing de-anonymization attacks fall short of the theoretically achievable de-anonymization capability determined by preserved anonymized utility; empirical failure of weak current attacks masks latent vulnerability to stronger future attacks.
- **PROOF:** Quantification of De-anonymization Risks in Social Networks (arXiv:1703.04873v1) ([source](http://arxiv.org/abs/1703.04873v1))

### `INTEL-049` — opsec_graph_model_privacy_bounds (`PRIMARY`)
- **DON'T:** DO NOT rely on generative graph-model assumptions to bound de-anonymization risk when preserving analytical utility in social graphs.
- **WHEN:** Designing or auditing anonymization transforms for relational networks where an attacker aims to re-identify individuals.
- **WHY:** Theoretical quantification proves that achievable de-anonymization capability scales directly with preserved anonymized utility without requiring any assumptions about the underlying graph model, invalidating privacy guarantees tied to idealized graph priors.
- **PROOF:** Quantification of De-anonymization Risks in Social Networks (arXiv:1703.04873v1) ([source](http://arxiv.org/abs/1703.04873v1))

### `INTEL-050` — sigint_irs_cognitive_csi_errors (`PRIMARY`)
- **DON'T:** NEVER optimize transmit precoding and Intelligent Reflecting Surface (IRS) phase shifts for cognitive radio assuming perfect cascaded CSI.
- **WHEN:** Minimizing secondary-transmitter power near a primary user in IRS-aided cognitive radio systems with imperfect cascaded channels.
- **WHY:** Cascaded CSI uncertainties degrade optimization feasibility rates and elevate minimum transmit power; unless bounded or statistical CSI error models are enforced via robust constraints (such as Schur's complement, general sign-definiteness, or inverse Chi-square bounds), secondary beams risk breaching primary-user interference caps or failing feasibility.
- **PROOF:** Robust Beamforming Design for Intelligent Reflecting Surface Aided Cognitive Radio Systems with Imperfect Cascaded CSI (arXiv:2004.04595v4) ([source](http://arxiv.org/abs/2004.04595v4))

### `INTEL-001` — compartmentalization_opsec (`ENCYC`)
- **DON'T:** NEVER grant a single counterintelligence officer unsegmented access to both foreign human-asset identities and sensitive technical-collection or nuclear war plans.
- **WHEN:** Structuring internal access privileges for counterintelligence officers and federal agents across human-source rosters, strategic defense plans, and high-cost technical collection infrastructure.
- **WHY:** Unsegmented cross-domain access lets a single compromised insider simultaneously burn lethal human networks and neutralize strategic military and technical collection investments.
- **PROOF:** CIA counterintelligence officer Aldrich Ames compromised numerous Soviet/Russian officials working for the US to arrest and execution (convicted 1994), while FBI agent Robert Hanssen compromised US-recruited KGB agents, ~6,000 documents on nuclear war strategies and weapons technologies, and the multimillion-dollar FBI tunnel under the Soviet Embassy. ([source](https://en.wikipedia.org/wiki/Aldrich_Ames))

### `INTEL-002` — compartmentalization_opsec (`ENCYC`)
- **DON'T:** NEVER grant access to codeword-compartmented programs solely on the basis of holding a high general security clearance.
- **WHEN:** Managing access control for sensitive military, intelligence, or commercial secrets (e.g., medical records) across personnel cleared at senior hierarchical tiers.
- **WHY:** General clearance certifies background trustworthiness rather than operational authorization; permitting top-clearance holders blanket access multiplies the insider compromise surface for fragile sources and methods.
- **PROOF:** In World War II, documents marked "Top Secret Ultra" restricted readership strictly to operators cleared for the "Ultra" codeword compartment even if other personnel held the highest general "Top Secret" clearance, mirroring historical compartmentalization that protected Greek fire. ([source](https://en.wikipedia.org/wiki/Compartmentalization_%28information_security%29))

### `INTEL-003` — compartmentalization_opsec (`ENCYC`)
- **DON'T:** DO NOT permit cleared personnel to browse sensitive operational or confidential repositories unrelated to their immediate official duties.
- **WHEN:** Administering read permissions across shared classified networks or sensitive organizational databases where cleared staff hold overlapping clearances.
- **WHY:** Unrestricted browsing by cleared staff expands the pool of human targets vulnerable to coercion, recruitment, or accidental leakage without contributing to mission execution.
- **PROOF:** Under formal need-to-know doctrine in military and intelligence organizations, even fully cleared personnel are barred from accessing clandestine operations or confidential data unless strictly required for their official duties, explicitly preventing unauthorized "browsing". ([source](https://en.wikipedia.org/wiki/Need_to_know))

### `INTEL-004` — counterintelligence (`ENCYC`)
- **DON'T:** NEVER treat an agent's delivery of accurate, verifiable intelligence as proof of loyalty or clearance against double-agentry.
- **WHEN:** Vetting human sources embedded in a target organization who receive compensation or handling from both services.
- **WHY:** Target services deliberately feed double agents true but useless or counterproductive information to build extreme trust with the controlling service, enabling them to inject disinformation and identify other assets.
- **PROOF:** Counterintelligence tradecraft on target-controlled double agents passing true-but-useless feeds. ([source](https://en.wikipedia.org/wiki/Double_agent))

### `INTEL-005` — counterintelligence (`ENCYC`)
- **DON'T:** NEVER assume a captured intelligence agent—or an already-turned double agent—retains original allegiance after falling under hostile detention.
- **WHEN:** Managing assets arrested, compromised, or coerced by a foreign intelligence service capable of lethal reprisal.
- **WHY:** The threat of execution is the primary mechanism used to turn a captured agent into a double agent (or a double agent into a re-doubled/triple agent), silently converting the asset into a hostile counter-espionage channel.
- **PROOF:** Historical counterintelligence record of captured-agent turning and triple-agent operations. ([source](https://en.wikipedia.org/wiki/Double_agent))

### `INTEL-006` — counterintelligence (`ENCYC`)
- **DON'T:** NEVER design counterintelligence deception chains assuming quadruple-or-deeper agentry is empirically achievable or stable beyond seven layers.
- **WHEN:** Planning or auditing multi-layered re-doubled or triple-agent counter-espionage operations.
- **WHY:** As of 2026 there are zero documented cases of quadruple agentry or beyond, and even the theorized seven-layer (septuple) maximum ultimately collapses allegiance back to the agent's initial entity.
- **PROOF:** Documented counterintelligence history through 2026 (no documented quadruple agents; theoretical septuple-agentry bound). ([source](https://en.wikipedia.org/wiki/Double_agent))

### `INTEL-007` — counterintelligence_forensics (`ENCYC`)
- **DON'T:** DO NOT neglect physical dead-drop surveillance and biometric forensics (latent fingerprints, voice matching) in favor of purely financial or digital mole detection.
- **WHEN:** Tracking a covert insider who avoids overt foreign contacts and receives covert cash or valuables via physical dead drops.
- **WHY:** Covert cash, diamonds, and anonymous drops bypass routine banking alerts, whereas physical packaging, recorded handler audio, and dead-drop sites leave irrefutable biometric and physical evidence once surveilled.
- **PROOF:** Despite receiving over $1.4 million in cash, diamonds, and Rolex watches over 22 years, Robert Hanssen was definitively identified through fingerprint and voice analysis on a KGB file and arrested on February 18, 2001, at Foxstone Park in Vienna, Virginia, after servicing a dead drop. ([source](https://en.wikipedia.org/wiki/Robert_Hanssen))

### `INTEL-008` — counterintelligence_mole_hunt (`ENCYC`)
- **DON'T:** NEVER close a counterintelligence mole hunt or declare damage contained after arresting one insider while earlier asset compromises or technical breaches remain unexplained.
- **WHEN:** Conducting post-arrest damage assessments following the capture of a high-level penetration in one intelligence agency while cross-agency leaks fall outside that spy's known access.
- **WHY:** Adversary services run parallel, compartmentalized moles across separate domestic agencies under the same handler; attributing all historical losses to the first caught spy leaves the second mole free to keep exfiltrating secrets.
- **PROOF:** After CIA officer Aldrich Ames was arrested in 1994 for spying under KGB officer Victor Cherkashin, unexplained compromises—including executed US-recruited KGB assets and a multimillion-dollar FBI eavesdropping tunnel under the Soviet Embassy—persisted until FBI agent Robert Hanssen (also run by Cherkashin) was caught in 2001. ([source](https://en.wikipedia.org/wiki/Robert_Hanssen))

### `INTEL-009` — counterintelligence_mole_hunt (`ENCYC`)
- **DON'T:** NEVER rely exclusively on internal personnel vetting or adversary-side name rosters to catch an insider who conceals their identity from foreign handlers.
- **WHEN:** Hunting a suspected penetration inside a counterintelligence agency when routine internal audits fail and foreign liaison or defector lists contain no matching officer name.
- **WHY:** Anonymous recruitment denies foreign intelligence bureaucracies the mole's true name, rendering standard identity-based defector cross-checks useless unless physical or behavioral forensics are applied to exfiltrated handler files.
- **PROOF:** Robert Hanssen remained completely anonymous to his Soviet and Russian handlers across 22 years and ~6,000 leaked documents, forcing the FBI to pay $7 million to a KGB agent for a file on the anonymous mole and identify him via fingerprint and voice analysis. ([source](https://en.wikipedia.org/wiki/Robert_Hanssen))

### `INTEL-010` — covert_action_and_maritime_law (`ENCYC`)
- **DON'T:** NEVER open fire or commence a naval attack while still flying a neutral or enemy false flag.
- **WHEN:** Naval warfare engagements using deceptive flags to disguise vessel identity and close distance to a target.
- **WHY:** International maritime law permits flying a false flag strictly as a pre-attack approach ruse; failing to hoist and display the vessel's true flag before commencing an attack crosses the legal boundary into unlawful combat.
- **PROOF:** International maritime law governing naval false-flag ruses (pirate, privateer, and warship rules of engagement). ([source](https://en.wikipedia.org/wiki/False_flag))

### `INTEL-011` — covert_communications (`ENCYC`)
- **DON'T:** NEVER rely on internet or satellite links for covert one-way agent tasking when infrastructure independence and receiver plausible deniability are mandatory.
- **WHEN:** Delivering operational instructions to clandestine officers operating inside denied or heavily surveilled foreign territory.
- **WHY:** Internet and satellite channels depend on third-party infrastructure that logs endpoint routing and device identity, whereas high-frequency ionospheric shortwave broadcasts leave no linkable return path on consumer receivers.
- **PROOF:** Espionage prosecutions of the Cuban Five (2001) and the Russian Illegals Program (2010) confirmed state services transmitted one-way instructions via shortwave numbers stations reflecting off the ionosphere, requiring only ordinary consumer shortwave radios that preserve plausible deniability and bypass internet/satellite networks. ([source](https://en.wikipedia.org/wiki/Numbers_station))

### `INTEL-012` — covert_communications (`ENCYC`)
- **DON'T:** NEVER operate covert numbers broadcasts with distinctive interval signals, fixed schedules, or improper one-time pad discipline.
- **WHEN:** Broadcasting one-way formatted-number transmissions via speech synthesis, PSK, FSK, or Morse over high-frequency shortwave bands to foreign agents.
- **WHY:** Predictable schedules and signature interval tones enable external monitors to fingerprint active tasking channels and correlate broadcast timing with agent activity, while flawed one-time pad implementation breaks theoretical secrecy.
- **PROOF:** Shortwave monitoring groups including ENIGMA 2000 systematically detect and classify numbers stations by their distinctive interval signals, schedules, and frequencies, while one-time pad encryption remains theoretically unbreakable only "when applied correctly" (as exposed in prosecutions of the Cuban Five in 2001 and Russian Illegals Program in 2010). ([source](https://en.wikipedia.org/wiki/Numbers_station))

### `INTEL-013` — cryptanalysis_secrecy (`ENCYC`)
- **DON'T:** NEVER disclose successful long-term cryptanalytic decryption capabilities immediately upon terminating a signals intelligence program.
- **WHEN:** Closing out a multi-year or multi-decade decryption effort targeting foreign intelligence communications that uncovered active or historical espionage rings.
- **WHY:** Immediate acknowledgment reveals cryptanalytic reach, decrypted message boundaries, and counterintelligence lead origins while allied security equities and ongoing investigations remain sensitive.
- **PROOF:** The US Army Signal Intelligence Service and NSA decrypted ~3,000 Soviet NKVD, KGB, and GRU messages under the Venona project from 1943 to 1980—exposing the Cambridge Five and Manhattan Project espionage—yet kept the program secret for more than 15 years after concluding. ([source](https://en.wikipedia.org/wiki/Venona_project))

### `INTEL-014` — cryptography (`ENCYC`)
- **DON'T:** NEVER rely on per-keypress rotor stepping under shared daily initial key settings across high-volume traffic when the machine design leaks ciphertext patterns.
- **WHEN:** Bidirectional military, diplomatic, or commercial cipher networks distributing advance daily key lists to high-traffic stations.
- **WHY:** High daily message volume under shared initial rotor settings provides sufficient aligned ciphertext for cryptanalysts to exploit underlying electromechanical design flaws despite changing keys on every keypress.
- **PROOF:** Polish Cipher Bureau solution of the Nazi German Enigma machine (December 1932). ([source](https://en.wikipedia.org/wiki/Enigma_machine))

### `INTEL-015` — cryptography (`ENCYC`)
- **DON'T:** NEVER encrypt an operator-chosen session rotor setting twice consecutively (e.g., typing a 3-letter key twice as 6 characters) under the daily key.
- **WHEN:** Transmitting per-message random session indicators before switching electromechanical cipher rotors to the message-body setting.
- **WHY:** Encrypting the 3-letter session setting twice under identical daily settings creates deterministic cryptographic correlations between positions 1–4, 2–5, and 3–6, exposing day settings and internal wiring while operator-chosen indicators fall short of true randomness.
- **PROOF:** World War II German Enigma indicator procedure ("GTZ" doubled under day settings) solved by Poland in December 1932. ([source](https://en.wikipedia.org/wiki/Enigma_machine))

### `INTEL-016` — field_tradecraft (`ENCYC`)
- **DON'T:** NEVER use face-to-face live drops to pass money, instructions, or intelligence when operational security requires non-attribution between participants.
- **WHEN:** Compartmentalized clandestine exchanges between a case officer and agent or between agents who must not know or meet each other.
- **WHY:** Live drops synchronize both parties in space and time, exposing identities and enabling hostile counter-surveillance to compromise both ends of the link simultaneously.
- **PROOF:** Cold War and modern espionage dead-drop tradecraft; Russian Darknet drug market (DNM) escrow drop systems. ([source](https://en.wikipedia.org/wiki/Dead_drop))

### `INTEL-017` — field_tradecraft (`ENCYC`)
- **DON'T:** NEVER execute a dead drop without pre-agreeing on both the cache location and signal in advance—and DO NOT assume during counter-surveillance that the signal is physically adjacent to the cache.
- **WHEN:** Asynchronous clandestine transfers between compartmentalized operatives who cannot communicate directly.
- **WHY:** Without pre-agreed location and signal protocols, uninformed operatives risk exposure searching or revisiting the cache; conversely, sweeping only the cache perimeter misses decoupled signals placed away from the drop site.
- **PROOF:** Espionage dead-letter-box tradecraft separating pre-arranged signal sites from drop caches. ([source](https://en.wikipedia.org/wiki/Dead_drop))

### `INTEL-018` — humint_vulnerability (`ENCYC`)
- **DON'T:** NEVER confine honey-trap counterintelligence screening to physical sexual relationships initiated by strangers.
- **WHEN:** Personnel security vetting and OPSEC monitoring of targets holding sensitive information, political access, or financial authority.
- **WHY:** Operators lure targets into false relationships via dating sites without any physical involvement—or recruit the target's existing romantic partner—to elicit secrets, gain leverage, or stage incriminating blackmail photos.
- **PROOF:** State espionage and private-investigation honey-trap tradecraft (dating-site and existing-partner recruitment vectors). ([source](https://en.wikipedia.org/wiki/Honey_trapping))

### `INTEL-019` — insider_threat_monitoring (`ENCYC`)
- **DON'T:** NEVER assume an insider espionage threat has ended because active leaks or adversary communications cease during periods of geopolitical upheaval.
- **WHEN:** Investigating dormant historical leaks or evaluating personnel with prior unattributed access after an adversary regime collapses or communications go dark for multiple years.
- **WHY:** Moles go dormant when external chaos elevates compromise risk and reactivate once adversary handler networks stabilize, outlasting short-horizon counterintelligence scrutiny.
- **PROOF:** FBI agent Robert Hanssen spied from 1979 to 1981 and 1985 to 1991, halted communications for eight years during the 1991 Soviet collapse out of fear of exposure, and successfully resumed spying from 1999 until his 2001 arrest. ([source](https://en.wikipedia.org/wiki/Robert_Hanssen))

### `INTEL-020` — key_management (`ENCYC`)
- **DON'T:** NEVER reuse a one-time pad key—in whole or even in part—across multiple messages.
- **WHEN:** Modular-addition or XOR encryption using pre-shared single-use keys for critical diplomatic or military traffic.
- **WHY:** Reusing any portion of a pad violates one of the four mandatory OTP conditions and immediately destroys information-theoretic unbreakability, allowing ciphertext cross-correlation.
- **PROOF:** Information-theoretic security proof of the Vernam cipher / One-Time Pad (Frank Miller 1882; Gilbert Vernam U.S. Patent 1,310,719, 1919). ([source](https://en.wikipedia.org/wiki/One-time_pad))

### `INTEL-021` — key_management (`ENCYC`)
- **DON'T:** NEVER use a key shorter than the plaintext or non-randomly generated (or confuse a repeating Vigenère cipher with an OTP) while assuming unbreakable secrecy.
- **WHEN:** Cryptographic protocol design or auditing claiming information-theoretic security.
- **WHY:** Any key shorter than the plaintext or lacking true randomness breaks the four information-theory requirements, collapsing into periodic or predictable substitution vulnerable to cryptanalysis.
- **PROOF:** Vernam cipher / One-Time Pad mathematical conditions (U.S. Patent 1,310,719; Joseph Mauborgne randomness requirement). ([source](https://en.wikipedia.org/wiki/One-time_pad))

### `INTEL-022` — key_management (`ENCYC`)
- **DON'T:** NEVER retain spent physical one-time pad key sheets after single-use encryption or decryption.
- **WHEN:** Field or diplomatic operations relying on physical pre-shared key pads under seizure risk.
- **WHY:** Information-theoretic secrecy requires keeping the key completely secret; surviving spent pads allow any adversary who captures them to decrypt previously intercepted traffic verbatim.
- **PROOF:** Historical diplomatic/military practice of printing one-time pads on highly flammable nitrocellulose sheets for immediate burning. ([source](https://en.wikipedia.org/wiki/One-time_pad))

### `INTEL-023` — opsec_and_traffic_analysis (`ENCYC`)
- **DON'T:** NEVER rely on message payload encryption alone to conceal identity, associations, or activity patterns on telecommunications and Internet networks.
- **WHEN:** Clandestine or sensitive communications traversing telecom or Internet infrastructure subject to state collection.
- **WHY:** National governmental organizations widely collect telecommunication and Internet traffic metadata to run traffic analysis and mass surveillance without decrypting the underlying message content.
- **PROOF:** National government telecommunication and Internet metadata collection for traffic analysis and mass surveillance. ([source](https://en.wikipedia.org/wiki/Metadata))

### `INTEL-024` — opsec_and_traffic_analysis (`ENCYC`)
- **DON'T:** NEVER release digital files, documents, media, or web pages in OPSEC-sensitive workflows without stripping descriptive metadata.
- **WHEN:** Publishing or transferring digital assets whose authorship, production timeline, or software tooling must remain unattributed.
- **WHY:** While a data asset is finite, its metadata is unbounded ("infinite"), embedding author, creation date, file size, keywords, and HTML/software creation tools that directly attribute and link files.
- **PROOF:** Document and web metadata forensic exposure (author, creation date, file size, keywords, and authoring tool tags). ([source](https://en.wikipedia.org/wiki/Metadata))

### `INTEL-025` — source_validation (`ENCYC`)
- **DON'T:** NEVER treat apparent corroboration across multiple intelligence reports or media outlets as independent confirmation without tracing each claim back to its originating primary source.
- **WHEN:** Multi-source intelligence fusion, OSINT verification, or journalism where secondary channels relay unattributed claims.
- **WHY:** A single erroneous or deliberately contrived fabrication propagates across distinct outlets and loops back into analysis as seeming multi-source consensus (false confirmation).
- **PROOF:** 2002 Niger uranium forgeries (circular reporting across intelligence agencies). ([source](https://en.wikipedia.org/wiki/Circular_reporting))

### `INTEL-026` — traffic_analysis_comsec (`ENCYC`)
- **DON'T:** NEVER treat payload encryption as protection against endpoint mapping, pattern-of-life inference, or social network reconstruction.
- **WHEN:** Transmitting encrypted messages over observable radio, tactical, or networked channels where metadata (sender, recipient, timing, and volume) remains visible to interceptors.
- **WHY:** Cryptographic confidentiality protects message content but leaks relational topology and behavioral cadence; accumulating message volume lets adversaries reconstruct command networks and operational tempo without breaking the cipher.
- **PROOF:** Traffic analysis across encrypted communications intelligence (COMINT) allows military and counterintelligence analysts—aided by social network analysis software—to deduce organizational hierarchies and pattern-of-life purely from message counts and sender-receiver patterns, with inferred intelligence rising as observed message volume grows. ([source](https://en.wikipedia.org/wiki/Traffic_analysis))

### `INTEL-027` — traffic_analysis_comsec (`ENCYC`)
- **DON'T:** NEVER transmit stereotyped or operationally synchronized messages over encrypted channels when external operational context is visible to the adversary.
- **WHEN:** Sending encrypted tactical or command traffic immediately tied to observable troop movements, launches, or routine reporting schedules.
- **WHY:** Observable external events expose likely message semantics; correlating traffic bursts with operational context supplies known-plaintext cribs that compromise the underlying encryption system.
- **PROOF:** In historical cryptanalysis, traffic analysis paired with specific operational context enables analysts to make an inspired guess establishing a short "crib" that seeds a known-plaintext attack against encrypted communications. ([source](https://en.wikipedia.org/wiki/Traffic_analysis))

## Tier A — Empirical Failure Modes & Postmortems (17)

### `INTEL-046` — osint_query_suggestion_forensics (`PRIMARY`)
- **DON'T:** DO NOT audit person-related search query suggestions using standard full-text bias metrics that ignore brief user perception.
- **WHEN:** Monitoring or auditing search engine autocomplete query suggestions for systematic topical bias on named individuals.
- **WHY:** Query suggestions are sparse, lack surrounding contextual metadata, and are perceived briefly and subliminally by users; standard document bias pipelines miss systematic topical skew unless enhanced with perception-aware metrics aligned with what users actually discern.
- **PROOF:** Perception-Aware Bias Detection for Query Suggestions (arXiv:2601.03730v1, extending Bonart et al. 2019a) ([source](http://arxiv.org/abs/2601.03730v1))

### `INTEL-051` — ew_irs_antenna_phase_tradeoff (`PRIMARY`)
- **DON'T:** DO NOT scale secondary-transmitter antenna counts or IRS phase-shift elements arbitrarily without balancing channel feasibility rates.
- **WHEN:** Dimensioning multi-antenna cognitive emitters and IRS arrays under imperfect primary-user CSI while enforcing QoS and interference caps.
- **WHY:** Under CSI uncertainty, the number of transmit antennas at the secondary transmitter and phase shifts at the IRS directly govern a trade-off between minimum total transmit power and channel realization feasibility rate; uncalibrated sizing causes optimization infeasibility under interference limits.
- **PROOF:** Robust Beamforming Design for Intelligent Reflecting Surface Aided Cognitive Radio Systems with Imperfect Cascaded CSI (arXiv:2004.04595v4) ([source](http://arxiv.org/abs/2004.04595v4))

### `INTEL-052` — osint_nlp_latent_coref_bias (`PRIMARY`)
- **DON'T:** NEVER assume a coreference-resolution or entity-linking pipeline is free of gender bias merely because explicit gender words are absent.
- **WHEN:** Validating debiased NLP coreference models for downstream OSINT text extraction where test cases contain no explicit gendered terms.
- **WHY:** Debiasing methods alter embedding-space properties without eliminating second-order associations, allowing latent gender-induced bias to persist in downstream coreference resolution even when explicit gender words are completely absent from the test cases (as exposed by SoWinoBias).
- **PROOF:** Second Order WinoBias (SoWinoBias) Test Set for Latent Gender Bias Detection in Coreference Resolution (arXiv:2109.14047v1) ([source](http://arxiv.org/abs/2109.14047v1))

### `INTEL-053` — opsec_blind_graph_deanonymization (`PRIMARY`)
- **DON'T:** NEVER rely on removing explicit PII, perturbing attributes, and withholding seed mappings to protect social-network data from re-identification.
- **WHEN:** Publishing or exchanging perturbed relational social-network datasets while assuming adversaries lack prior seed knowledge.
- **WHY:** Blind structure-based attacks require no prior seed knowledge by combining multi-hop neighborhood information with enhanced machine-learning optimization, remaining robust to data perturbation and outperforming prior de-anonymization methods by up to 10x.
- **PROOF:** Blind De-anonymization Attacks using Social Networks (arXiv:1801.05534v1) ([source](http://arxiv.org/abs/1801.05534v1))

### `INTEL-054` — osint_video_ideology_attribution (`PRIMARY`)
- **DON'T:** DO NOT restrict political-ideology or bias classifiers for video news channels to subtitles, text sentiment, and channel metadata alone.
- **WHEN:** Classifying left-center-right political leaning of news media YouTube channels across multi-hour broadcast video corpora.
- **WHY:** Text-and-metadata-only pipelines discard acoustic information carried in the broadcast audio track; incorporating acoustic signals into a multimodal deep-learning architecture improves channel political-ideology detection by more than 6% absolute accuracy over text and metadata alone across 1,000+ crawled hours.
- **PROOF:** Predicting the Leading Political Ideology of YouTube Channels Using Acoustic, Textual, and Metadata Information (arXiv:1910.08948v1) ([source](http://arxiv.org/abs/1910.08948v1))

### `INTEL-055` — mobile_power_app_fingerprinting (`PRIMARY`)
- **DON'T:** NEVER assume Android app sandboxing prevents unprivileged processes from identifying active sensitive apps
- **WHEN:** Deploying or operating sensitive mobile apps on Android smartphones alongside untrusted unprivileged apps
- **WHY:** Unprivileged power consumption traces accessible on Android smartphones leak distinct workload power profiles, enabling real-world side-channel attacks that identify which applications are running without privileged OS inspection.
- **PROOF:** A Study on Power Side Channels on Mobile Devices (arXiv:1512.07972v1) ([source](http://arxiv.org/abs/1512.07972v1))

### `INTEL-056` — mobile_power_ui_inference (`PRIMARY`)
- **DON'T:** DO NOT rely solely on Android UI and screen-access restrictions to conceal sensitive interface states
- **WHEN:** Presenting sensitive UI screens or workflows on smartphones where unprivileged power telemetry is readable
- **WHY:** Power consumption traces collected without elevated privileges expose distinguishable rendering and interaction signatures, allowing an attacker to infer sensitive UIs on mobile devices despite UI isolation boundaries.
- **PROOF:** A Study on Power Side Channels on Mobile Devices (arXiv:1512.07972v1) ([source](http://arxiv.org/abs/1512.07972v1))

### `INTEL-057` — mobile_power_credential_length_leak (`PRIMARY`)
- **DON'T:** NEVER assume masked mobile password entry hides credential length from co-resident unprivileged code
- **WHEN:** Entering passwords or authentication secrets on smartphones without power side-channel mitigations
- **WHY:** Unprivileged power consumption traces capture real-time device power fluctuations during authentication input, enabling practical side-channel attacks that guess password lengths and reduce credential search space.
- **PROOF:** A Study on Power Side Channels on Mobile Devices (arXiv:1512.07972v1) ([source](http://arxiv.org/abs/1512.07972v1))

### `INTEL-058` — mobile_power_geolocation_leak (`PRIMARY`)
- **DON'T:** DO NOT treat revoking OS location permissions as sufficient to block geo-location inference on smartphones
- **WHEN:** Operating smartphones in location-sensitive environments where unprivileged apps can read power traces
- **WHY:** Unprivileged power consumption traces on mobile devices leak operational and environmental state, enabling practical power side-channel attacks that estimate user geo-locations without querying privileged GPS or location APIs.
- **PROOF:** A Study on Power Side Channels on Mobile Devices (arXiv:1512.07972v1) ([source](http://arxiv.org/abs/1512.07972v1))

### `INTEL-028` — counterintelligence_mole_hunt (`ENCYC`)
- **DON'T:** NEVER assume classified strategic weapons R&D or allied intelligence services are secure against deep penetration without sustained SIGINT monitoring.
- **WHEN:** Protecting foundational defense R&D (e.g., nuclear weapons programs) and senior diplomatic/intelligence corps where ideological or covert foreign networks bypass standard physical screening.
- **WHY:** Deep-cover ideological networks evade routine vetting inside trusted institutions, leaving long-horizon interception and decryption of adversary traffic as the primary mechanism exposing their existence.
- **PROOF:** Over 37 years (1943–1980), the Venona project decrypted ~3,000 Soviet messages that uncovered both the Cambridge Five espionage ring in the United Kingdom and Soviet penetration of the US Manhattan Project (Project Enormous) aiding the Soviet atomic bomb project. ([source](https://en.wikipedia.org/wiki/Venona_project))

### `INTEL-029` — covert_action_and_maritime_law (`ENCYC`)
- **DON'T:** DO NOT accept an attack's apparent attribution at face value when the targeted state immediately uses it as a pretext for domestic repression or foreign military aggression.
- **WHEN:** Sudden geopolitical crises, attacks blamed on enemy nations or terrorists, or peacetime organizational frameups.
- **WHY:** States organize attacks on themselves and attribute them to adversaries precisely to manufacture domestic crackdown pretexts, justify foreign military aggression, or generate political sympathy.
- **PROOF:** Historical state false-flag operations and peacetime frameup/setup doctrine. ([source](https://en.wikipedia.org/wiki/False_flag))

### `INTEL-030` — humint_vetting (`ENCYC`)
- **DON'T:** NEVER rely on an uncorroborated defector seeking asylum or residency as primary justification for military intervention or strategic WMD claims.
- **WHEN:** Evaluating HUMINT from a foreign defector whose immigration status, asylum outcome, or political goal (regime overthrow) creates direct personal incentives to fabricate high-value intelligence.
- **WHY:** Self-interested defectors tailor dramatic fabrications to match collector expectations; without independent technical corroboration, policy consumers mistake motivated fiction for confirmed threat intelligence.
- **PROOF:** Iraqi defector Rafid Ahmed Alwan al-Janabi ("Curveball") fabricated mobile biological weapons lab claims after defecting in 1999 while seeking German asylum ("trying to get his green card"), fueling the 2003 invasion of Iraq before the 2004 Iraq Survey Group refuted the claims and Alwan admitted lying in 2011 to "topple the regime". ([source](https://en.wikipedia.org/wiki/Curveball_%28informant%29))

### `INTEL-031` — humint_vulnerability (`ENCYC`)
- **DON'T:** DO NOT model honey-trap threats solely around intelligence elicitation or blackmail photos in high-exposure targets.
- **WHEN:** Vulnerability assessments of personnel exposed to illicit networks or coercive social targeting.
- **WHY:** Honey traps are operationally used to addict targeted new users to illegal drugs and subsequently coerce them into drug smuggling.
- **PROOF:** Counterintelligence and law-enforcement documentation of honey-trap coercion into drug addiction and smuggling. ([source](https://en.wikipedia.org/wiki/Honey_trapping))

### `INTEL-032` — institutional_oversight (`ENCYC`)
- **DON'T:** NEVER grant a counterintelligence chief unchecked, multi-decade authority to wage internal mole hunts anchored on a single defector's narrative and uncritical executive backing.
- **WHEN:** Handling conflicting high-level adversary defectors inside an intelligence agency without independent counterintelligence review.
- **WHY:** Uncritical reliance on one defector's mole claim (Golitsyn) shielded by six directors' trust enabled a two-decade internal hunt around defectors like Yuri Nosenko that became widely criticized as a destructive witch hunt.
- **PROOF:** CIA Counterintelligence Staff tenure of James Jesus Angleton (1954–1975) and the Anatoliy Golitsyn / Yuri Nosenko defector controversy. ([source](https://en.wikipedia.org/wiki/James_Jesus_Angleton))

### `INTEL-033` — intelligence_to_policy (`ENCYC`)
- **DON'T:** NEVER override explicit authenticity warnings from collection agencies to assert unverified HUMINT claims as "beyond doubt" in executive dossiers or war briefings.
- **WHEN:** Drafting head-of-state speeches, public intelligence dossiers, or casus belli briefings when multiple domestic or allied intelligence services have flagged source credibility doubts.
- **WHY:** Stripping source-reliability caveats from executive assessments converts disputed single-source claims into false certainty, locking leadership into irreversible military escalation based on fabricated premises.
- **PROOF:** Despite explicit warnings from the CIA, German Federal Intelligence Service, and British Secret Intelligence Service questioning Curveball's authenticity, the UK's September 24, 2002 dossier declared Iraqi WMD production "beyond doubt" and the 2003 US State of the Union cited mobile biological weapons labs prior to the 2003 invasion of Iraq. ([source](https://en.wikipedia.org/wiki/Curveball_%28informant%29))

### `INTEL-034` — interagency_sharing (`ENCYC`)
- **DON'T:** NEVER hoard operational intelligence inside a single governmental body while obstructing cross-agency dissemination.
- **WHEN:** Operating separate intelligence, military, or law enforcement agencies whose daily operational threats cross institutional boundaries.
- **WHY:** Institutional hoarding fractures situational awareness across agencies, creating coordination blind spots and operational delays that persist until higher authority mandates inter-body integration.
- **PROOF:** Governmental stovepiping—sharing intelligence internally within one body while hindering distribution across other governmental bodies—produces weak coordination, systemic inefficiencies, and delays in daily inter-governmental communications until external pressure compels joint sharing. ([source](https://en.wikipedia.org/wiki/Stovepiping))

### `INTEL-035` — kompromat_and_black_pr (`ENCYC`)
- **DON'T:** NEVER assume leaked kompromat is authentic intelligence—or assume blackmailers seek monetary payout rather than political or operational leverage.
- **WHEN:** Assessing damaging disclosures ("dark PR" or "black PR") aimed at politicians, businesspeople, or public figures via PR officials or security leaks.
- **WHY:** Kompromat is routinely outright forged (or selectively obtained from intelligence agencies) and is primarily deployed to exert coercive influence or discredit targets in smear campaigns rather than for financial extortion.
- **PROOF:** Soviet and post-Soviet "dark PR" / kompromat operational history. ([source](https://en.wikipedia.org/wiki/Kompromat))

## Tier B — Behavioral, Cognitive & Social Mechanics (8)

### `INTEL-036` — analytical_presentation (`ENCYC`)
- **DON'T:** DO NOT render unverified oral informant descriptions as polished computer-generated imagery (CGI) for diplomatic or public persuasion.
- **WHEN:** Briefing international bodies or policymakers on technical facilities or weapons systems known only through uncorroborated human testimony rather than physical inspection or imagery.
- **WHY:** Visualizing verbal claims as precision CGI creates an illusion of verified physical evidence and conceals benign dual-use explanations for the described equipment.
- **PROOF:** US Secretary of State Colin Powell's 2003 UN Security Council presentation displayed a computer-generated image of an alleged Iraqi mobile biological weapons lab derived from Curveball's fabricated testimony, depicting trucks later suggested as mobile production units for artillery balloons and disproven by the 2004 Iraq Survey Group. ([source](https://en.wikipedia.org/wiki/Curveball_%28informant%29))

### `INTEL-037` — cognitive_analysis (`ENCYC`)
- **DON'T:** NEVER expect exposing opposing analysts or decision-makers to the exact same body of ambiguous evidence to resolve a dispute.
- **WHEN:** Emotionally charged issues, desired strategic outcomes, or deeply entrenched analytical beliefs where evidence permits multiple interpretations.
- **WHY:** Biased search, selective exposure, and biased interpretation let each side assimilate ambiguous evidence as support for prior beliefs, driving attitude polarization into more extreme disagreement.
- **PROOF:** Psychological research on confirmation bias, selective exposure, and attitude polarization. ([source](https://en.wikipedia.org/wiki/Confirmation_bias))

### `INTEL-038` — cognitive_analysis (`ENCYC`)
- **DON'T:** NEVER assume that proving the original supporting evidence false will cause analysts or stakeholders to abandon the resulting conclusion.
- **WHEN:** Post-hoc intelligence corrections or policy reviews after foundational reporting is retracted or invalidated.
- **WHY:** Biased memory recall and congeniality bias sustain belief perseverance, leaving the conclusion entrenched long after its evidentiary basis has been falsified.
- **PROOF:** Empirical psychological studies on confirmation bias and belief perseverance. ([source](https://en.wikipedia.org/wiki/Confirmation_bias))

### `INTEL-039` — cognitive_analysis (`ENCYC`)
- **DON'T:** NEVER place unvetted, speculative, or single-source claims at the start of a sequential intelligence briefing or serialized reporting stream.
- **WHEN:** Sequential evaluation of evidence under limited human information-processing capacity.
- **WHY:** The irrational primacy effect disproportionately weights early-encountered items in a series, distorting interpretation of stronger contradictory evidence arriving later.
- **PROOF:** Psychological confirmation-bias research documenting the irrational primacy effect. ([source](https://en.wikipedia.org/wiki/Confirmation_bias))

### `INTEL-040` — cognitive_analysis (`ENCYC`)
- **DON'T:** DO NOT test an intelligence hypothesis via one-sided searches that look exclusively for confirming indicators.
- **WHEN:** Political, financial, or intelligence investigations where evaluators pragmatically weigh the cost of being wrong rather than running neutral tests.
- **WHY:** Focusing on a single possibility while ignoring alternatives obscures disconfirming data and produces illusory correlation—falsely linking unrelated events or situations.
- **PROOF:** 1960s psychological hypothesis-testing experiments and subsequent selective-exposure studies. ([source](https://en.wikipedia.org/wiki/Confirmation_bias))

### `INTEL-041` — information_warfare (`ENCYC`)
- **DON'T:** NEVER restrict disinformation detection and counter-analysis strictly to fact-checking demonstrably false claims.
- **WHEN:** Analyzing coordinated state, military, or commercial influence campaigns targeting identity-driven controversies and culture wars.
- **WHY:** Adversarial campaigns deliberately weaponize truths, half-truths, and value judgments alongside falsehoods, bypassing binary false-claim filters while still achieving strategic deception.
- **PROOF:** Communications and strategic-deception scholarship on orchestrated adversarial media manipulation. ([source](https://en.wikipedia.org/wiki/Disinformation))

### `INTEL-042` — information_warfare (`ENCYC`)
- **DON'T:** DO NOT dismiss inadvertent misinformation as benign noise outside adversarial threat models during fast-moving crises.
- **WHEN:** Public-harm or high-velocity news environments where unverified errors circulate organically.
- **WHY:** Orchestrated threat actors intentionally harvest and re-disseminate known inadvertent misinformation, converting accidental error into active disinformation.
- **PROOF:** Information-operations scholarship distinguishing inadvertent misinformation from purposeful disinformation. ([source](https://en.wikipedia.org/wiki/Disinformation))

### `INTEL-043` — intelligence_to_policy (`ENCYC`)
- **DON'T:** NEVER deliver single-stream or policy-cherry-picked intelligence to national decision-makers stripped of multi-source analytical context.
- **WHEN:** Passing raw outputs from specialized collection technologies or selective analytical extracts directly to executive leadership during high-stakes policy debates.
- **WHY:** Omitting caveats and contradicting streams prevents leadership from weighing alternative hypotheses, concentrating institutional funding and action on one fragile conclusion.
- **PROOF:** Intelligence stovepiping in national policy structures—caused either by specialized collection security constraints or groups presenting only evidence supporting preferred conclusions—skews policy and resource allocation toward a single uncorroborated remedy. ([source](https://en.wikipedia.org/wiki/Stovepiping))
