# Intelligence, OSINT & Counterintel (`87` walls · `29` code-provable [33.3%] · `58` informal-only · `22` Diamond S3)

> Mirror imaging, circular reporting (Curveball), stovepiping & OTP reuse  
> Pillar: [Strategy, Game Theory & Institutions](README.md) · [Epistemic Audit](../../EPISTEMIC_AUDIT.md) · [Root](../../README.md)

## Tier S — Hard Laws, Proofs, Filings, Recalls, Exploits & Precedents (40)

### `INTEL-044` — comsec_qkd_side_channels (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:crypto_poc_script`)
- **DON'T:** NEVER modulate coherent-state QKD optical pulses beyond sending-or-not-sending when claiming side-channel-free source security.
- **WHEN:** Deploying long-distance Quantum Key Distribution (QKD) using weak coherent-state sources and independent reference lasers.
- **WHY:** Modulating weak coherent pulses risks side-channel leakage across photon frequency spectrum, emission time, propagation direction, and spatial angular momentum; only a 3-state no-touch sending-or-not-sending protocol mapped from an ideal source achieves both source side-channel-free and measurement-device-independent security.
- **PROOF:** Practical scheme for long distance side-channel-free quantum key distribution with weak coherent states only (arXiv:1806.01708v1) ([source](http://arxiv.org/abs/1806.01708v1))

### `INTEL-127` — traffic_analysis_deanonymization (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** NEVER assume sealed-sender headers hide communication graphs when delivery receipts trigger immediate network responses.
- **WHEN:** Using E2EE messaging apps with automatic delivery receipts against network-monitoring adversaries.
- **WHY:** Correlating outbound message timestamps with server-relayed receipt bursts reveals who is communicating with whom without breaking encryption.
- **PROOF:** arXiv traffic-analysis research on Signal Sealed Sender shows delivery-receipt timing correlations deanonymize sender-receiver pairs across message flurries. ([source](https://arxiv.org/abs/2305.09799))

### `INTEL-123` — registry_anomaly_filtering (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT suppress civil registry histories or attach 'Do Not Provide Information' flags to covert cover dossiers.
- **WHEN:** Backstopping cover identities in state administrative, tax, or migration databases.
- **WHY:** Selective suppression acts as a database-query beacon that separates intelligence officers from ordinary citizens with normal multi-year records.
- **PROOF:** Bellingcat showed GRU dossiers had missing pre-issuance histories, blank pages, and 'Do Not Provide Information' markers in leaked databases. ([source](https://www.bellingcat.com/news/europe/2018/09/20/skripal-suspects-confirmed-gru-operatives-prior-european-operations-disclosed/))

### `INTEL-136` — liaison_circular_reporting (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER treat allied intelligence assessments as independent corroboration when liaison services strip source identities and sub-source chains to protect sources and methods.
- **WHEN:** Assessing apparent multi-service consensus across allied agencies on a denied-area threat target.
- **WHY:** Multiple allied services unknowingly ingest the exact same unvetted émigré or exile network, circulate finished analysis back to partner capitals without provenance tags, and mistake circular repetition for independent multi-source confirmation—scaling groupthink internationally.
- **PROOF:** The Silberman-Robb Commission (2005, Iraq Conclusion 21 & BW Finding 3) documented that Curveball and two single-report émigré sources were cited in the October 2002 NIE as "multiple sensitive sources," while extensive sharing of source-stripped reporting among allied services produced false international corroboration across U.S. and European assessments despite zero independent verification. ([source](https://govinfo.library.unt.edu/wmd/report/report.html))

### `INTEL-139` — denial_and_deception_bias (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER invoke an adversary's known denial-and-deception (D&D) capability to dismiss contradicting imagery or engineering evidence as a "cover story" without defining observable criteria that could falsify the threat hypothesis.
- **WHEN:** Assessing an opaque adversary with a documented history of concealment after losing on-site inspection access.
- **WHY:** Past deception trauma shifts the burden of proof to proving a negative; once absent or contradictory evidence is automatically reinterpreted as proof of clever concealment, the threat hypothesis becomes unfalsifiable and immune to fruitless searches or physical contradictions.
- **PROOF:** The Silberman-Robb Commission (2005, BW Finding 2 & Conclusions 12–13) showed analysts dismissed 2001 imagery of a solid wall blocking the exact path Curveball claimed mobile BW trailers drove as a temporary Iraqi "deception" wall, dismissed Iraq's 1996-declared 81mm rocket specs as a nuclear "cover story," and never once from 1991 to 2003 examined whether Saddam destroyed WMD to escape sanctions. ([source](https://govinfo.library.unt.edu/wmd/report/report.html))

### `INTEL-145` — incident_response_opsec (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT respond immediately to sudden unexplained production server outages from an unencrypted live workstation without treating the outage as a potential physical-raid synchronization lure.
- **WHEN:** Receiving an unexpected downtime alert or connectivity failure on high-risk darknet server infrastructure
- **WHY:** Law enforcement uses deliberate service outages to force operators to open plaintext credential files, disable screen locks, and authenticate directly into datacenter control panels at the exact moment a physical raid team breaches the residence.
- **PROOF:** United States v. Alexandre Cazes / AlphaBay (E.D. Cal. 1:17-at-00557, July 5, 2017): Law enforcement triggered a service outage on AlphaBay immediately prior to executing arrest and search warrants at Cazes' Bangkok residence; Royal Thai Police, FBI, and DEA found his laptop open and unencrypted in his bedroom logged in as 'Admin' rebooting the hosting datacenter server, yielding all server passkeys and a 'TOTAL NET WORTH' asset spreadsheet. ([source](https://www.justice.gov/d9/press-releases/attachments/2017/07/20/alphabay-cazes_forfeiture_complaint.pdf))

### `INTEL-146` — communications_supply_chain (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT trust closed-source hardened encrypted communications devices solely because distribution requires vouching by known criminal networks after competitor takedowns.
- **WHEN:** Migrating communications to a new closed-loop encrypted handset platform following law-enforcement dismantlement of an incumbent provider
- **WHY:** Criminal-only distributor vetting and scarcity pricing create an illusion of security that law enforcement exploits via recruited insiders, turning post-takedown migration waves (3,000 to 9,000 active users) into wholesale plaintext collection via silent master-key BCC routing.
- **PROOF:** Operation Trojan Shield / ANOM (S.D. Cal. 3:21-mj-01948-MSB, May 2021): FBI recruited a CHS (paid $120,000 plus $59,508 expenses) to push Anom through 3 former Phantom Secure distributors (50-device Australian beta scaling to 11,800 total and ~9,000 active devices after EncroChat's July 2020 and Sky Global's March 12, 2021 takedowns); a built-in silent master key BCC'd over 20 million messages from 300+ TCOs in 90+ countries to FBI-controlled iBot servers. ([source](https://www.justice.gov/usao-sdca/press-release/file/1402426/dl))

### `INTEL-152` — polygraph_coverage_arbitrage (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER leave Top Secret intelligence billets exempt from pre-employment polygraphs or rely solely on egress controls to catch memory-based exfiltration.
- **WHEN:** When hostile intelligence services recruit ideological insiders pre-entry and instruct them to exfiltrate secrets without removing paper or media.
- **WHY:** Adversaries exploit agency-level gaps in pre-employment polygraph coverage to place penetrations at softer targets, where an analyst who memorizes classified briefings and types notes at home leaves zero print, USB, or network egress trace.
- **PROOF:** DOD OIG Report 05-INTEL-18 on Ana Montes (June 16, 2005, Findings 5-6): Recruited by Cuba in late 1984, Montes applied to DIA in 1985 specifically knowing DIA lacked CIA/NSA pre-employment TS polygraphs; she spied 16 years (1985-2001) by memorizing secrets rather than removing docs, and beat a 1994 CSP polygraph whose charts DIA did not retain in perpetuity. ([source](https://nsarchive.gwu.edu/media/15951/ocr))

### `INTEL-131` — multimedia_chronolocation (`DIAMOND-S3` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** NEVER treat EXIF-stripped audio recordings as unattributable when captured near mains power or AC equipment.
- **WHEN:** Publishing sensitive voice or ambient audio recordings requiring location and time deniability.
- **WHY:** Micro-second power-grid frequency fluctuations bleed electromagnetically into audio tracks, matching public historical grid logs for exact timestamping.
- **PROOF:** arXiv and European forensic ENF studies demonstrate inter-grid localization and exact timestamping by matching 50/60 Hz bleed-through to historical grid logs. ([source](https://arxiv.org/html/2502.10011v1))

### `INTEL-132` — optical_chronolocation (`DIAMOND-S3` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT omit optical Electric Network Frequency checks on muted video filmed under indoor artificial lighting.
- **WHEN:** Sanitizing indoor video recordings where audio has been removed to conceal location or time.
- **WHY:** Rolling-shutter CMOS sensors encode subtle illumination flicker from mains-powered lights, preserving the grid's ENF timestamp without audio.
- **PROOF:** PubMed/NIH and European forensic research confirms rolling-shutter cameras capture ambient light flicker embedding grid ENF fingerprints in video. ([source](https://publications.jrc.ec.europa.eu/repository/handle/JRC141581))

### `INTEL-045` — comsec_qkd_loss_misalignment (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:python_math_sim`)
- **DON'T:** DO NOT bound QKD link security with nominal channel-loss assumptions or ignore single-photon-interference misalignment error scaling.
- **WHEN:** Evaluating achievable secure transmission distance for coherent-state side-channel-free QKD links at 200 to 300+ km.
- **WHY:** Security proofs fail unless derived under worst-case analysis imposing no limitation on channel or detection loss; additionally, increasing the single-photon-interference misalignment error rate from 10% to 30% collapses side-channel-free secure range from over 300 km to roughly 200 km.
- **PROOF:** Practical scheme for long distance side-channel-free quantum key distribution with weak coherent states only (arXiv:1806.01708v1) ([source](http://arxiv.org/abs/1806.01708v1))

### `INTEL-047` — sigint_half_duplex_cognitive_rf (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:python_math_sim`)
- **DON'T:** NEVER assume cognitive RF relays gain capacity over non-cooperative interference channels across all topologies under half-duplex causal operation.
- **WHEN:** Analyzing or fielding a two-user Gaussian interference channel where a half-duplex cognitive source noisily overhears a primary source.
- **WHY:** Unlike idealized non-causal cognitive models, practical cognitive radios cannot simultaneously transmit and receive and only overhear primary messages causally through noise; in identifiable interference-symmetric and interference-asymmetric parameter regimes, half-duplex causal cognition yields zero generalized Degrees of Freedom (gDoF) advantage and becomes useless in practice.
- **PROOF:** On the Gaussian Interference Channel with Half-Duplex Causal Cognition (arXiv:1304.0604v2) ([source](http://arxiv.org/abs/1304.0604v2))

### `INTEL-049` — opsec_graph_model_privacy_bounds (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:python_math_sim`)
- **DON'T:** DO NOT rely on generative graph-model assumptions to bound de-anonymization risk when preserving analytical utility in social graphs.
- **WHEN:** Designing or auditing anonymization transforms for relational networks where an attacker aims to re-identify individuals.
- **WHY:** Theoretical quantification proves that achievable de-anonymization capability scales directly with preserved anonymized utility without requiring any assumptions about the underlying graph model, invalidating privacy guarantees tied to idealized graph priors.
- **PROOF:** Quantification of De-anonymization Risks in Social Networks (arXiv:1703.04873v1) ([source](http://arxiv.org/abs/1703.04873v1))

### `INTEL-050` — sigint_irs_cognitive_csi_errors (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:python_math_sim`)
- **DON'T:** NEVER optimize transmit precoding and Intelligent Reflecting Surface (IRS) phase shifts for cognitive radio assuming perfect cascaded CSI.
- **WHEN:** Minimizing secondary-transmitter power near a primary user in IRS-aided cognitive radio systems with imperfect cascaded channels.
- **WHY:** Cascaded CSI uncertainties degrade optimization feasibility rates and elevate minimum transmit power; unless bounded or statistical CSI error models are enforced via robust constraints (such as Schur's complement, general sign-definiteness, or inverse Chi-square bounds), secondary beams risk breaching primary-user interference caps or failing feasibility.
- **PROOF:** Robust Beamforming Design for Intelligent Reflecting Surface Aided Cognitive Radio Systems with Imperfect Cascaded CSI (arXiv:2004.04595v4) ([source](http://arxiv.org/abs/2004.04595v4))

### `INTEL-062` — undercover_sting_liability (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT rely on factual impossibility as a defense to conspiracy or attempted conspiracy when the purported co-conspirator is an undercover agent.
- **WHEN:** When evaluating criminal exposure under the UCMJ or in false-flag counterintelligence operations where all foreign handlers are government agents.
- **WHY:** Under UCMJ Article 80, an apparent agreement with an undercover agent posing as a foreign intelligence officer constitutes attempted conspiracy, and factual impossibility of completing a real conspiracy with a foreign power does not bar conviction.
- **PROOF:** United States v. Anzalone, 43 M.J. 322 (C.A.A.F. Sept. 29, 1995): Court of Appeals for the Armed Forces held factual impossibility does not preclude attempted conspiracy under UCMJ Article 80 when the purported co-conspirator is an undercover FBI agent. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `INTEL-063` — technical_surveillance_fourth_amendment (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER deploy infrared thermal-imaging devices against a private residence without a search warrant, even with corroborating utility-bill anomalies.
- **WHEN:** During domestic surveillance investigations using heat-sensing or infrared detection tools to infer indoor illicit activity inside a home.
- **WHY:** Warrantless infrared thermal surveillance of a home reveals interior heat patterns not exposed to the public and constitutes an unconstitutional search under the Fourth Amendment and state constitutional privacy provisions, forcing reversal of convictions.
- **PROOF:** State v. Young, 123 Wash. 2d 173, 867 P.2d 593 (Wash. Feb. 10, 1994): Warrantless DEA infrared thermal scan of Young's home—despite an anonymous tip, covered basement windows, and 6 years of high power records—violated Wash. Const. art. I, § 7 and the Fourth Amendment, reversing conviction. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `INTEL-065` — fisa_702_evidentiary_suppression (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT assume tardy government notice or delayed disclosure of FISA Section 702-derived evidence will automatically result in suppression.
- **WHEN:** When litigating or assessing criminal exposure involving intelligence collected under Section 702 of the Foreign Intelligence Surveillance Act.
- **WHY:** Courts deny motions to suppress tardily disclosed FISA Section 702 information unless the challenging party affirmatively demonstrates concrete prejudice and shows the delayed notice stemmed from prosecutorial misconduct.
- **PROOF:** United States v. Mohamed Mohamud, No. 14-30217 (9th Cir. Dec. 5, 2016): Panel affirmed denial of motion to suppress tardily disclosed FISA § 702 evidence because Mohamud showed no prejudice and no prosecutorial misconduct. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `INTEL-066` — counterterrorism_sting_entrapment (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT expect aggressive undercover facilitation in a counterterrorism sting to establish entrapment as a matter of law or due process dismissal.
- **WHEN:** When government undercover operatives actively shape, supply, or escalate an operational plot involving a suspect with prior ideological or operational intent.
- **WHY:** As long as the record allows a reasonable jury to find the target was predisposed to commit the offense, aggressive sting conduct falls short of outrageous government conduct violating due process and defeats an entrapment-as-a-matter-of-law defense.
- **PROOF:** United States v. Mohamed Mohamud, No. 14-30217 (9th Cir. Dec. 5, 2016): Ninth Circuit rejected entrapment-as-a-matter-of-law and due process overreach challenges to an aggressive bomb-plot sting because a jury could find predisposition. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `INTEL-072` — espionage_pretrial_detention_classification (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER classify an espionage conspiracy charge under 18 U.S.C. § 794 as non-capital for bail purposes simply because prosecutors disclaim seeking death.
- **WHEN:** When litigating pretrial detention or bail eligibility under the Bail Reform Act for defendants indicted under 18 U.S.C. § 794.
- **WHY:** Courts treat 18 U.S.C. § 794 espionage conspiracy counts as capital offenses as a matter of statutory classification regardless of the government's disclaimer of intent to seek the death penalty, triggering stricter detention standards and repeated bail denials.
- **PROOF:** United States v. Michelson, 607 F. Supp. 693 (E.D.N.Y. Apr. 30, 1985): Following United States v. Kostadinov, 721 F.2d 411, 412 (2d Cir. 1983), court held Count One under 18 U.S.C. § 794 charged a capital offense notwithstanding the government's death-penalty disclaimer and denied bail. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `INTEL-073` — corporate_labor_espionage_liability (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER direct a supervisory employee to conduct espionage on union organizing meetings or terminate that supervisor for refusing to spy.
- **WHEN:** When private employers run internal counter-organizing or workforce intelligence operations during a union organizing campaign.
- **WHY:** Although supervisors normally fall outside NLRA employee protections, enlisting a supervisor in union espionage and firing them for refusal unlawfully interferes with employees' statutory rights under NLRA § 8(a)(1) (29 U.S.C. § 158(a)(1)), resulting in an enforceable reinstatement order.
- **PROOF:** Howard Johnson Company v. National Labor Relations Board, 702 F.2d 1 (1st Cir. Mar. 2, 1983): First Circuit enforced NLRB order finding § 8(a)(1) violations and ordering immediate unconditional reinstatement of supervisor Sandra Paquin after the company tried to enlist her in espionage of Teamsters Local 364 meetings and fired her for refusing. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `INTEL-075` — concealed_video_consent_boundary (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER install a concealed television camera for warrantless foreign intelligence surveillance in a site lacking a consenting human observer.
- **WHEN:** When planning warrantless surreptitious video collection inside a private location without invoking Presidential foreign-affairs powers.
- **WHY:** Warrantless concealed television surveillance is only defensible without Presidential authorization when limited to recording what a consenting individual present at the site can see; absent consent, it constitutes an unlawful intrusion.
- **PROOF:** DOJ OLC Memorandum Opinion 78-3 (1978-01-25), "Warrantless Foreign Intelligence Surveillance—Use of Television—Beepers" ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `INTEL-076` — optical_magnification_threshold (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT deploy cameras or optical aids such as binoculars to capture sights invisible to the unaided human eye without a warrant or Presidential authority.
- **WHEN:** When conducting remote or concealed visual surveillance of a target site where unaided human vision cannot resolve the observed activity.
- **WHY:** Even in contexts where plain view or site consent might otherwise apply, using optical devices or cameras to record details not visible to an unaided human eye crosses into a Fourth Amendment search requiring a warrant or Presidential authorization.
- **PROOF:** DOJ OLC Memorandum Opinion 78-3 (1978-01-25) citing United States v. Kim, 415 F. Supp. 1252 (D. Ha. 1976) ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `INTEL-077` — executive_beeper_tv_authorization (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT execute warrantless foreign intelligence surveillance using concealed television cameras or tracking beepers without case-by-case Attorney General approval.
- **WHEN:** When deploying surreptitious TV cameras or location-detection beepers in foreign intelligence operations without a judicial warrant.
- **WHY:** Because both techniques surreptitiously extract information without subject knowledge or consent, warrantless deployment is unlawful unless the President invokes constitutional foreign-affairs powers and delegates case-by-case approval to the Attorney General.
- **PROOF:** DOJ OLC Memorandum Opinion 78-3 (1978-01-25), Section I ("Warrantless Foreign Intelligence Surveillance—Use of Television—Beepers") ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `INTEL-079` — post_border_automobile_searches (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT treat a port-of-entry database hit, continuous motel surveillance, and an informant tip as blanket authority for warrantless inland vehicle searches.
- **WHEN:** When customs agents track a flagged vehicle from a border port of entry to a local motel and conduct subsequent automobile searches.
- **WHY:** Relying on prior border database hits and post-entry surveillance without establishing valid Fourth Amendment grounds for each subsequent vehicle search invalidates the seizures and forces appellate reversal of resulting convictions.
- **PROOF:** United States v. Brett Allen Bursey and Frances Rutledge Elliott, 491 F.2d 531 (5th Cir. 1974) (reversing 21 U.S.C.A. 841(a) convictions over two unconstitutional auto searches) ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `INTEL-084` — corroborated_surveillance_suppression (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT assume reliable informant tips, undercover confirmation, hotel registry matches, and active physical surveillance excuse warrantless physical seizures.
- **WHEN:** When investigators combine undisclosed informant intelligence, undercover sightings, lodging checks, and multi-suspect motel surveillance prior to seizing physical evidence.
- **WHY:** Even extensive pre-seizure corroboration and active physical surveillance across multiple motels cannot validate an unlawful warrantless physical seizure, resulting in reversible trial error when the seized objects are not suppressed.
- **PROOF:** United States v. William Edward Hayes, Jr., 518 F.2d 675 (6th Cir. 1975) (holding failure to suppress seized physical objects was reversible error) ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `INTEL-124` — personnel_deanonymization (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER permit personnel to upload workouts to social 'Explore' fitness platforms even outside classified perimeters.
- **WHEN:** Enforcing wearable device hygiene for cleared staff rotating between secure facilities and residences.
- **WHY:** Public tracks inside a sensitive site let observers pivot from a user's exercise profile to their real name, home address, and daily routine.
- **PROOF:** Bellingcat & De Correspondent proved Polar Flow's Explore feature linked users exercising at nuclear storage sites and embassies to home addresses. ([source](https://www.bellingcat.com/resources/articles/2018/07/08/strava-polar-revealing-homes-soldiers-spies/))

### `INTEL-125` — infrastructure_fingerprinting (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT reuse identical JavaScript, Java, Flash, or CGI templates across supposedly independent covert web portals.
- **WHEN:** Building web front sites for clandestine agent communications across multiple regions.
- **WHY:** Identical client-side artifacts let adversaries query search engines with Boolean strings to discover sibling covert sites globally.
- **PROOF:** Iran and China used Boolean search strings on shared front-site code artifacts (e.g., iraniangoals.com), leading to ~30+ compromised CIA sources in China. ([source](https://www.businessinsider.com/iran-used-google-in-cia-breach-that-led-to-dozens-dead-2018-11))

### `INTEL-129` — certificate_transparency_opsec (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER reuse organizational SSL/TLS certificate templates or strings across isolated operational servers.
- **WHEN:** Provisioning HTTPS infrastructure for discrete surveillance or covert operational deployments.
- **WHY:** Internet-wide scanners index TLS certificate metadata, enabling instant pivoting from one discovered host to all servers sharing the fingerprint.
- **PROOF:** Citizen Lab used Censys certificate telemetry (including candirusecurity.com strings) to map Candiru's mercenary spyware server fleet globally. ([source](https://censys.com/case-studies/citizen-lab-uses-censys-data-exposing-mercenary-spwyware-candiru/))

### `INTEL-133` — covert_action_planning (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER subordinate an operation's dedicated intelligence cell to the operational planning section executing the strike while walling off the independent foreign intelligence branch from the operational plan.
- **WHEN:** Standing up a covert action or kinetic strike task force that requires ongoing assessments of adversary regime resilience.
- **WHY:** Analysts embedded under operational planners develop career and psychological investment in greenlighting the mission, turning unproven operational prerequisites into analytical conclusions while blinding external agency analysts who cannot audit conclusions whose underlying plans and sources are compartmentalized away.
- **PROOF:** CIA Inspector General Lyman B. Kirkpatrick's October 1961 Survey of the Cuban Operation (JMATE) documented that Branch 4 (Cuba) created a separate "G-2" subordinate to its Paramilitary Section while excluding Branch 4's Foreign Intelligence Section from full sources and invasion plans—producing an unchallenged estimate that 1,500 exiles would spark a popular uprising and stockpile arms for 30,000 recruits, ending in surrender on April 19, 1961. ([source](https://www.cia.gov/resources/csi/static/Internal-Probe-Bay-Pigs.pdf))

### `INTEL-134` — humint_source_validation (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER allow human-intelligence collection services to act as passive "conduits" for foreign liaison reporting and offload source validation onto all-source analysts who lack operational access.
- **WHEN:** Ingesting high-impact intelligence from a foreign partner service that refuses direct unilateral debriefing access to the sub-source.
- **WHY:** Analysts can only test whether claims sound technically plausible, not whether the sub-source has real access, is an alcoholic fabricator, or is repeating open-source blueprints—while collectors treat analytical acceptance as proof of vetting, creating an accountability void where fabricated reporting drives national decisions.
- **PROOF:** The March 31, 2005 Silberman-Robb WMD Commission Report (Biological Warfare Finding 1) found DIA's Defense HUMINT Service disseminated nearly 100 reports from "Curveball" between January 2000 and September 2001 while asserting it was merely a "conduit" with no duty to validate him—even after a May 2000 DoD detailee found Curveball spoke excellent English (contradicting liaison excuses) and arrived severely hungover. ([source](https://govinfo.library.unt.edu/wmd/report/report.html))

### `INTEL-135` — source_lifecycle_hygiene (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT issue a human-source fabrication or burn notice as an unlinked standalone cable without forcibly recalling and tagging every earlier raw report from that asset in analytical databases.
- **WHEN:** Discrediting an asset whose past raw reporting has already been ingested into cross-agency intelligence repositories.
- **WHY:** Analysts querying historical traffic by topic continue pulling the original unflagged raw reports months later; without mandatory electronic linkage and forced recall, officially discredited fabrications silently resurface in flagship National Intelligence Estimates and diplomatic briefs.
- **PROOF:** The Silberman-Robb Commission (2005) revealed that an Iraqi National Congress (INC) source was judged a fabricator by CIA DO and a foreign service, prompting a Defense HUMINT fabrication notice in May 2002—yet because Defense HUMINT failed to recall the underlying report, the discredited material re-entered finished intelligence in July 2002, the October 2002 NIE, and Colin Powell's February 5, 2003 UN speech. ([source](https://govinfo.library.unt.edu/wmd/report/report.html))

### `INTEL-137` — bureaucratic_incentives (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT allow an analytical unit that has already baked an unvetted source into a flagship estimate to arbitrate operations officers' belated reliability warnings, nor let executive-assistant summaries smooth away heated dissent.
- **WHEN:** Vetting a flagship intelligence product or high-stakes leadership speech after new operational doubts surface about a load-bearing source.
- **WHY:** Once analysts stake institutional credibility on a source in prior estimates, sunk-cost defense turns them into advocates attacking the messenger; meanwhile, staff aides summarizing contentious meetings smooth away unresolved operational objections, preserving plausible deniability for agency principals while false claims ship to policymakers.
- **PROOF:** National Security Archive Electronic Briefing Book No. 234 (2007) and the Silberman-Robb Commission (2005) documented that after CIA WINPAC used Curveball in the October 2002 NIE, WINPAC defended his veracity against DO Division Chief Tyler Drumheller and Group Chief warnings in a December 19, 2002 meeting; DDCI John McLaughlin's executive assistant wrote a reassuring draft memo downplaying DO's doubts, and Curveball remained in Powell's February 5, 2003 UN speech despite Drumheller's midnight February 4 warning call to DCI George Tenet. ([source](https://nsarchive2.gwu.edu/NSAEBB/NSAEBB234/index.htm))

### `INTEL-142` — red_teaming_oversight (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT place an intelligence agency's institutional devil's advocate under the promotion authority of the assessment chief it scrutinizes, nor force it to audit processed summaries instead of raw intelligence.
- **WHEN:** Designing an internal red team or contrarian review unit to prevent analytical groupthink after a strategic surprise.
- **WHY:** Officers whose promotions depend on the commander they critique self-censor fundamental challenges, and an under-staffed red team overwhelmed by collection volume defaults to reading filtered research summaries—inheriting the exact interpretive blind spots it exists to expose.
- **PROOF:** Israel's Agranat Commission (1974) created AMAN's "Ipcha Mistabra" Review Department after the October 6, 1973 surprise, yet JISS's postmortem (citing 2023 pre-war research) documented that keeping Review subordinate to the Head of AMAN and under-resourced relative to Unit 8200 forced reviewers to read processed summaries rather than raw data—contributing to the parallel cognitive failure 50 years and 1 day later on October 7, 2023. ([source](https://jiss.org.il/en/roll-from-agranat-to-october-7/))

### `INTEL-147` — financial_anomaly_triage (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER allow field supervisors to informally dismiss colleague or family reports of unexplained cash without mandatory logging into a central CI repository.
- **WHEN:** When an employee's relative, spouse, or coworker reports unexplained cash reserves, luxury gifts, or anomalous spending to a local supervisor.
- **WHY:** Absent mandatory escalation and a central derogatory-information repository, local supervisors rationalize away credible tips based on the suspect's conservative personal facade, severing the link between domestic cash and active asset losses.
- **PROOF:** DOJ OIG Hanssen Report (Aug 2003): In August 1990, FBI Special Agent Mark Wauck reported to a Chicago Field Office supervisor that Hanssen's wife found $5,000 in unexplained cash in a dresser drawer, but the supervisor dismissed it without escalation because no reporting policy or central repository existed. ([source](https://oig.justice.gov/sites/default/files/archive/special/0308/index.htm))

### `INTEL-148` — counterespionage_tunnel_vision (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER narrow a multi-agency mole hunt onto a single external agency suspect or omit evidentiary weaknesses when briefing oversight prosecutors.
- **WHEN:** When joint counterintelligence teams investigate compromised foreign human assets and technical operations spanning multiple intelligence agencies.
- **WHY:** Institutional reluctance to suspect one's own agency locks analysts onto an external scapegoat while senior managers defer to line investigators and withhold flaws from Justice Department reviewers, leaving the true insider unexamined for years.
- **PROOF:** DOJ OIG Hanssen Report (Aug 2003): Following 1985-86 asset losses (Motorin, Martynov) and Hanssen's 1993 GRU approach, the FBI never opened a preliminary inquiry on any FBI agent until late 2000, instead pursuing an exonerated CIA officer while omitting proof weaknesses in briefings to DOJ OIPR and ISS. ([source](https://oig.justice.gov/sites/default/files/archive/special/0308/index.htm))

### `INTEL-149` — polygraph_adjudication (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER allow a polygraph examiner to clear an initial deceptive response on espionage or leak questions through conversational re-testing alone.
- **WHEN:** When a cleared officer triggers deceptive physiological reactions on counterintelligence polygraph questions about foreign pitches or classified disclosures.
- **WHY:** Conversational follow-up interviews let a trained case officer invent plausible operational anxieties to relieve physiological stress on re-test, masking active espionage and permanently neutralizing downstream counterintelligence suspicion.
- **PROOF:** Senate Intelligence Ames Report (1994): On May 2, 1986—one year after starting KGB espionage—Aldrich Ames gave deceptive polygraph responses on foreign "pitch" questions (and, per FBI's June 1993 chart review, unauthorized disclosures), yet the CIA examiner accepted his Rome-posting rationale and passed him. ([source](https://irp.fas.org/congress/1994_rpt/ssci_ames.htm))

### `INTEL-150` — polygraph_adjudication (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER run a routine polygraph before an active background investigation completes, nor treat a polygraph pass as exculpatory over unresolved financial anomalies.
- **WHEN:** When counterintelligence investigators open an anomaly inquiry into unexplained wealth alongside a scheduled five-year reinvestigation.
- **WHY:** Running an uncoordinated polygraph before bank, insurance, and foreign property records are verified produces a false "clean bill of health" that induces investigators to put active financial inquiries on hold.
- **PROOF:** Senate Intelligence Ames Report (1994): CIA Office of Security polygraphed Ames in April 1991 before its March 1991 BI finished; passing that overly friendly polygraph caused CIC to shelve its inquiry into his $540,000 cash house and Jaguar on <$70,000 salary and skip verifying Colombian family wealth, letting him collect ~$2.5M until Feb 1994. ([source](https://irp.fas.org/congress/1994_rpt/ssci_ames.htm))

### `INTEL-151` — clearance_reciprocity (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER rely on point-in-time clearance database lookups without automated push alerts to gaining agencies when post-check derogatory flags are entered.
- **WHEN:** When a cleared employee resigns from one intelligence agency to onboard at a contractor supporting a sister agency within weeks.
- **WHY:** A time-of-check-to-time-of-use gap between pre-resignation clearance verification and post-resignation derogatory entry leaves the gaining agency ignorant of behavioral flags that later cause the originating agency itself to deny access.
- **PROOF:** HPSCI Snowden Review (Sept 2016, pp. 6-7): NSA checked Scattered Castles on Mar 31, 2009 and approved Snowden on Apr 7; Snowden resigned from CIA Apr 16 and CIA posted derogatory flags Apr 20 without push alerts, leaving NSA blind even after CIA denied Snowden access in Sept 2010. ([source](https://intelligence.house.gov/uploadedfiles/hpsci_snowden_review_declassified.pdf))

### `INTEL-083` — hotel_guest_registry_linkage (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT register at commercial lodging under true city-of-origin records when arriving for clandestine meetings expected to involve visitors from that region.
- **WHEN:** When traveling from a specific metropolitan area to conduct covert transactions where adversaries or investigators may already know the participants' origin.
- **WHY:** Investigators with a tip about incoming participants from a target city routinely audit hotel guest registries, immediately matching home-address entries such as suburban Virginia to Washington, D.C. and triggering multi-subject surveillance.
- **PROOF:** United States v. William Edward Hayes, Jr., 518 F.2d 675 (6th Cir. 1975) (DEA Holiday Inn registry check matching Jose Ringgold of Alexandria, VA to D.C. area tip) ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `INTEL-141` — collection_bias (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** NEVER interpret a rising time-series count of overhead imagery or technical sightings as an adversary operational surge without normalizing for changes in your own surveillance sortie rate.
- **WHEN:** Evaluating signature frequency trends after re-tasking satellites or reconnaissance flights onto a high-priority target set.
- **WHY:** Stepping up collection cadence over routine logistics automatically multiplies recorded sightings of static baseline behavior; analysts who fail to divide by surveillance effort mistake their own collection posture for adversary mobilization.
- **PROOF:** At the June 10, 2005 Wilson Center forum on the Silberman-Robb WMD Commission, Commissioner Walter Slocombe disclosed that U.S. officials cited increasing imagery counts of suspect Iraqi trucks as proof of heightened chemical weapons activity—when post-war review proved the uptick resulted purely from more frequent reconnaissance overflights photographing the exact same routine phenomenon. ([source](https://www.wilsoncenter.org/event/the-wmd-commission-report-findings-and-implications))

## Tier A — Empirical Failure Modes & Postmortems (45)

### `INTEL-051` — ew_irs_antenna_phase_tradeoff (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:python_math_sim`)
- **DON'T:** DO NOT scale secondary-transmitter antenna counts or IRS phase-shift elements arbitrarily without balancing channel feasibility rates.
- **WHEN:** Dimensioning multi-antenna cognitive emitters and IRS arrays under imperfect primary-user CSI while enforcing QoS and interference caps.
- **WHY:** Under CSI uncertainty, the number of transmit antennas at the secondary transmitter and phase shifts at the IRS directly govern a trade-off between minimum total transmit power and channel realization feasibility rate; uncalibrated sizing causes optimization infeasibility under interference limits.
- **PROOF:** Robust Beamforming Design for Intelligent Reflecting Surface Aided Cognitive Radio Systems with Imperfect Cascaded CSI (arXiv:2004.04595v4) ([source](http://arxiv.org/abs/2004.04595v4))

### `INTEL-057` — mobile_power_credential_length_leak (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** NEVER assume masked mobile password entry hides credential length from co-resident unprivileged code
- **WHEN:** Entering passwords or authentication secrets on smartphones without power side-channel mitigations
- **WHY:** Unprivileged power consumption traces capture real-time device power fluctuations during authentication input, enabling practical side-channel attacks that guess password lengths and reduce credential search space.
- **PROOF:** A Study on Power Side Channels on Mobile Devices (arXiv:1512.07972v1) ([source](http://arxiv.org/abs/1512.07972v1))

### `INTEL-058` — mobile_power_geolocation_leak (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** DO NOT treat revoking OS location permissions as sufficient to block geo-location inference on smartphones
- **WHEN:** Operating smartphones in location-sensitive environments where unprivileged apps can read power traces
- **WHY:** Unprivileged power consumption traces on mobile devices leak operational and environmental state, enabling practical power side-channel attacks that estimate user geo-locations without querying privileged GPS or location APIs.
- **PROOF:** A Study on Power Side Channels on Mobile Devices (arXiv:1512.07972v1) ([source](http://arxiv.org/abs/1512.07972v1))

### `INTEL-091` — crypto_payment_refund_hijack (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:proverif_tamarin`)
- **DON'T:** NEVER deploy or rely on standard BIP70 Bitcoin Payment Protocol flows without explicit cryptographic authentication of the customer refund address.
- **WHEN:** When processing Bitcoin merchant payments or auditing wallet and payment-processor implementations built on the BIP70 standard.
- **WHY:** Standard BIP70 omits authentication and secrecy guarantees for the refund address field inside payment requests, allowing an adversary to substitute an attacker-controlled refund address without giving the merchant publicly verifiable evidence of the legitimate payee, enabling refund-redirection attacks.
- **PROOF:** Formal Modelling and Security Analysis of Bitcoin's Payment Protocol (2021) formally verified that BIP70 violates refund address authentication and secrecy security goals, confirming vulnerability to refund attacks. ([source](http://arxiv.org/abs/2103.08436v1))

### `INTEL-096` — composable_leakage_bounds (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:crypto_poc_script`)
- **DON'T:** NEVER apply an additive composition rule uniformly across both sequential and parallel side-channel leakage steps in interactive protocols
- **WHEN:** Bounding distinguishing advantage across multi-step interactive cryptographic systems with transcript and physical leakage traces
- **WHY:** Sequential morphism defects accumulate additively along composed continuations, whereas parallel composition obeys a product-TV bound; conflating the two composition laws misstates the total distinguishing advantage across transcripts and side-channel traces
- **PROOF:** Observer-Quotient Security: Composable Leakage Bounds for Hidden State Continuations — real/ideal emulation theorem establishes additive sequential morphism defects versus a product-TV bound for parallel defects ([source](http://arxiv.org/abs/2607.03610v1))

### `INTEL-097` — adaptive_side_channel_observers (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:crypto_poc_script`)
- **DON'T:** DO NOT claim composable observer-quotient security against adaptive observers using only non-adaptive emulation bounds without an explicit wrapper construction
- **WHEN:** Evaluating interactive protocols with session identifiers, adaptive schedulers, and oracle forwarding under nonuniform environments
- **WHY:** An adaptive observer can select subsequent leakage probes or scheduling choices conditioned on prior transcript and side-channel observations, bypassing static-observer simulator guarantees unless an explicit wrapper absorbs adaptive choice
- **PROOF:** Observer-Quotient Security: Composable Leakage Bounds for Hidden State Continuations — proves adaptive observer choice must be absorbed by an explicit wrapper construction in observer-indexed experiments ([source](http://arxiv.org/abs/2607.03610v1))

### `INTEL-103` — smc_secure_sum_topology (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:crypto_poc_script`)
- **DON'T:** NEVER execute multi-party secure sum computation with unsegmented inputs and a fixed party neighbor order across protocol rounds
- **WHEN:** Computing aggregate sums over private inputs across multiple semi-honest participants in ring or neighbor-passing SMC protocols
- **WHY:** Passing unsegmented private inputs through a static neighbor arrangement lets semi-honest neighboring parties correlate intermediate sums across rounds and infer another participant's private data value
- **PROOF:** Changing Neighbors k Secure Sum Protocol for Secure Multi Party Computation — requires breaking each input into segments and changing neighbor arrangement every round for zero leakage against semi-honest parties ([source](http://arxiv.org/abs/1002.2409v1))

### `INTEL-106` — quantum_leakage_budget_accounting (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:crypto_poc_script`)
- **DON'T:** NEVER budget the leakage parameter ell independently per device window instead of sharing one total leakage budget across preprocessing and execution windows
- **WHEN:** Parameterizing device-independent OT for security parameter lambda under adaptive bidirectional quantum leakage between laboratories
- **WHY:** Allocating ell separately per window multiplies cumulative bidirectional leakage across preprocessing and protocol windows beyond what the Theta(ell + log^2 lambda) coordinate error-correction and Fourier bounds can absorb
- **PROOF:** Robust and leakage-resilient device-independent oblivious transfer in MiniQCrypt — explicitly specifies that the prescribed total leakage budget ell is shared across all device windows including preprocessing ([source](http://arxiv.org/abs/2610.01421v3))

### `INTEL-120` — analysis_of_competing_hypotheses (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER rank competing intelligence hypotheses by tallying supporting facts instead of building an Analysis of Competing Hypotheses (ACH) matrix to eliminate theories with inconsistencies.
- **WHEN:** When evaluating multiple plausible explanations for ambiguous intelligence where individual clues seem to fit your preferred story.
- **WHY:** Confirming evidence is analytically weak because the same fact is usually consistent with multiple hypotheses; only disconfirming evidence eliminates false theories, so the surviving judgment must be the one with the fewest inconsistencies, not the most confirmations.
- **PROOF:** Stephen Petro explaining Richards Heuer's 1970s CIA Analysis of Competing Hypotheses (ACH) matrix method (hypotheses across top, evidence down side marked consistent, inconsistent, or N/A). ([source](https://www.youtube.com/watch?v=NMElghTG_kI))

### `INTEL-122` — intelligence_information_paradox (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER keep gathering additional variables or intelligence reports once you hold the minimum data needed for a judgment, expecting extra volume to fix accuracy rather than inflate overconfidence.
- **WHEN:** When analysts or decision-makers already possess minimum decision-grade data on a complex target and demand more reporting to 'be sure' before concluding.
- **WHY:** Beyond ~5 key variables, added data fails to improve accuracy while driving steep overconfidence because a flawed interpretive framework simply filters every new report to reinforce itself—producing catastrophically wrong, high-confidence failures like the 2003 Iraq WMD estimate.
- **PROOF:** Stephen Petro citing Richards Heuer's 'information paradox' study of 8 experienced horse-race handicappers (calibrated at 5 variables, overconfident with flat accuracy at 40 variables) and the 2003 Iraq WMD assessment. ([source](https://www.youtube.com/watch?v=NMElghTG_kI))

### `INTEL-140` — interagency_coordination (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT collapse contested interagency technical assessments into democratic "most agencies believe" tallies that equate generalist agencies with the domain's primary technical authority and mask incompatible rationales.
- **WHEN:** Producing coordinated multi-agency estimates on disputed scientific, engineering, or proliferation indicators.
- **WHY:** Counting agency votes treats non-specialist entities identically to core technical laboratories, diluting domain dissent; worse, agencies agreeing on a bottom-line headline for mutually contradictory reasons create an illusion of unified proof.
- **PROOF:** The Silberman-Robb Commission (2005, Conclusion 23) found the October 2002 NIE weighted agencies equally ("FBI has the same vote as the DOE") on Iraq's 7075-T6 aluminum tubes—muting DOE and IAEA nuclear experts who assessed the 81mm tubes were ill-suited for centrifuges, while concealing that CIA/DIA judged nuclear "reconstitution" solely from the tubes whereas DOE rejected the tubes yet backed "reconstitution" on unrelated grounds. ([source](https://govinfo.library.unt.edu/wmd/report/report.html))

### `INTEL-144` — technical_tradecraft (`DIAMOND-S3` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT let military-intelligence analysts declare dual-use procurement tolerances "excessive" for conventional weapons without checking the engineering drawings of the target's legacy hardware and reverse-engineered foreign baselines.
- **WHEN:** Assessing intercepted industrial dual-use procurements (specialty alloys, tolerances, machine tools) as evidence of covert WMD reconstitution.
- **WHY:** Analysts accustomed to a legacy adversary standard (e.g., Soviet rockets) assume strict tolerances prove exotic nuclear end-use, overlooking mundane domestic drivers such as bureaucratic fear of rejected batches, storage corrosion, or reversion to non-Soviet foreign blueprints.
- **PROOF:** The Silberman-Robb Commission (2005, Conclusion 14 & Nuclear Case Study) found that U.S. Army NGIC "rocket experts" judged Iraq's 7075-T6 aluminum tube tolerances "excessive" for rockets while admitting to Commission staff they did not know the specs of Iraq's Nasser 81 rocket, its Italian Medusa parent, or comparable U.S. rockets—whereas ISG found Iraqi engineers tightened specs to fix rocket scatter and storage corrosion under Dr. Huwaysh's punitive pressure. ([source](https://govinfo.library.unt.edu/wmd/report/report.html))

### `INTEL-052` — osint_nlp_latent_coref_bias (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:ml_eval_repro`)
- **DON'T:** NEVER assume a coreference-resolution or entity-linking pipeline is free of gender bias merely because explicit gender words are absent.
- **WHEN:** Validating debiased NLP coreference models for downstream OSINT text extraction where test cases contain no explicit gendered terms.
- **WHY:** Debiasing methods alter embedding-space properties without eliminating second-order associations, allowing latent gender-induced bias to persist in downstream coreference resolution even when explicit gender words are completely absent from the test cases (as exposed by SoWinoBias).
- **PROOF:** Second Order WinoBias (SoWinoBias) Test Set for Latent Gender Bias Detection in Coreference Resolution (arXiv:2109.14047v1) ([source](http://arxiv.org/abs/2109.14047v1))

### `INTEL-053` — opsec_blind_graph_deanonymization (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:python_math_sim`)
- **DON'T:** NEVER rely on removing explicit PII, perturbing attributes, and withholding seed mappings to protect social-network data from re-identification.
- **WHEN:** Publishing or exchanging perturbed relational social-network datasets while assuming adversaries lack prior seed knowledge.
- **WHY:** Blind structure-based attacks require no prior seed knowledge by combining multi-hop neighborhood information with enhanced machine-learning optimization, remaining robust to data perturbation and outperforming prior de-anonymization methods by up to 10x.
- **PROOF:** Blind De-anonymization Attacks using Social Networks (arXiv:1801.05534v1) ([source](http://arxiv.org/abs/1801.05534v1))

### `INTEL-054` — osint_video_ideology_attribution (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:ml_eval_repro`)
- **DON'T:** DO NOT restrict political-ideology or bias classifiers for video news channels to subtitles, text sentiment, and channel metadata alone.
- **WHEN:** Classifying left-center-right political leaning of news media YouTube channels across multi-hour broadcast video corpora.
- **WHY:** Text-and-metadata-only pipelines discard acoustic information carried in the broadcast audio track; incorporating acoustic signals into a multimodal deep-learning architecture improves channel political-ideology detection by more than 6% absolute accuracy over text and metadata alone across 1,000+ crawled hours.
- **PROOF:** Predicting the Leading Political Ideology of YouTube Channels Using Acoustic, Textual, and Metadata Information (arXiv:1910.08948v1) ([source](http://arxiv.org/abs/1910.08948v1))

### `INTEL-055` — mobile_power_app_fingerprinting (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** NEVER assume Android app sandboxing prevents unprivileged processes from identifying active sensitive apps
- **WHEN:** Deploying or operating sensitive mobile apps on Android smartphones alongside untrusted unprivileged apps
- **WHY:** Unprivileged power consumption traces accessible on Android smartphones leak distinct workload power profiles, enabling real-world side-channel attacks that identify which applications are running without privileged OS inspection.
- **PROOF:** A Study on Power Side Channels on Mobile Devices (arXiv:1512.07972v1) ([source](http://arxiv.org/abs/1512.07972v1))

### `INTEL-056` — mobile_power_ui_inference (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** DO NOT rely solely on Android UI and screen-access restrictions to conceal sensitive interface states
- **WHEN:** Presenting sensitive UI screens or workflows on smartphones where unprivileged power telemetry is readable
- **WHY:** Power consumption traces collected without elevated privileges expose distinguishable rendering and interaction signatures, allowing an attacker to infer sensitive UIs on mobile devices despite UI isolation boundaries.
- **PROOF:** A Study on Power Side Channels on Mobile Devices (arXiv:1512.07972v1) ([source](http://arxiv.org/abs/1512.07972v1))

### `INTEL-098` — side_channel_refinement_floors (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:crypto_poc_script`)
- **DON'T:** NEVER assume finite-state side-channel refinement drives distinguishing advantage to zero without bounding the residual floor and per-step approximation defects
- **WHEN:** Auditing timing, cache, power, EM, or profiled side-channel leakage on finite-state or LTI implementations via sensor or quotient refinement
- **WHY:** Even when dissipativity or PL-type contraction reduces observer distinguishability, five per-step kernel/post-processing/simulator defects and an irreducible ISS residual floor rho_T(E Z_T) keep distinguishing advantage strictly nonzero
- **PROOF:** Observer-Quotient Security: Composable Leakage Bounds for Hidden State Continuations — advantage bound explicitly retains delta_obs,t, delta_K,t, delta_post,t, delta_sim,t, eta_t, and residual floor rho_T(E Z_T) ([source](http://arxiv.org/abs/2607.03610v1))

### `INTEL-100` — llm_agent_planning_isolation (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:ml_eval_repro`)
- **DON'T:** NEVER interleave LLM planning phases with runtime outputs or inputs from untrusted third-party apps when formulating execution steps
- **WHEN:** Building LLM-integrated app orchestrators that invoke third-party tools or apps to answer user queries in adversarial environments
- **WHY:** Interleaving planning with untrusted app outputs lets indirect prompt injections or malicious app responses poison subsequent planner decisions, violating planning integrity before execution barriers can intervene
- **PROOF:** ACE: A Security Architecture for LLM-Integrated App Systems — demonstrates planning-integrity attacks against interleaved architectures and decouples trusted abstract planning from concrete app mapping ([source](http://arxiv.org/abs/2504.20984v3))

### `INTEL-101` — llm_app_isolation_bypass (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:ml_eval_repro`)
- **DON'T:** DO NOT rely solely on per-app execution sandboxes like IsolateGPT without static information-flow verification over a structured abstract plan
- **WHEN:** Hardening tool-using LLM systems against malicious apps and indirect prompt injection benchmarks such as InjecAgent and Agent Security Bench
- **WHY:** Per-app isolation alone fails to constrain cross-step control and data dependencies; without static verification of user-specified information-flow policies on a structured plan generated from trusted data, malicious apps still cause availability breakdowns and integrity failures
- **PROOF:** ACE: A Security Architecture for LLM-Integrated App Systems — breaks IsolateGPT with new planning-integrity, execution-integrity, and availability attacks mitigated only by ACE static plan verification ([source](http://arxiv.org/abs/2504.20984v3))

### `INTEL-102` — agent_runtime_capability_barriers (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** NEVER invoke concrete third-party apps at runtime without enforcing data and capability barriers pinned to a pre-verified abstract plan
- **WHEN:** Mapping a trusted abstract LLM execution plan onto installed concrete apps that hold differing data access and side-effect privileges
- **WHY:** Without runtime data and capability barriers tied to the verified abstract plan, a compromised or malicious concrete app can escalate capabilities or exfiltrate private context passed across app boundaries during execution
- **PROOF:** ACE: A Security Architecture for LLM-Integrated App Systems — ACE enforces runtime data and capability barriers between apps to keep execution faithful to the trusted abstract plan ([source](http://arxiv.org/abs/2504.20984v3))

### `INTEL-104` — device_independent_non_iid_devices (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:crypto_poc_script`)
- **DON'T:** DO NOT assume untrusted quantum devices are independent and identically distributed (i.i.d.) or unentangled across runs in device-independent protocols
- **WHEN:** Designing device-independent oblivious transfer or bit commitment over MiniQCrypt with trusted classical computation and untrusted quantum hardware
- **WHY:** Untrusted quantum devices can maintain arbitrary cross-round entanglement and execute coordinated joint measurements, invalidating i.i.d.-dependent security proofs unless selector-aware non-i.i.d. repetition bounds (such as Kundu and Tan 2023) and trusted classical post-processing are enforced
- **PROOF:** Robust and leakage-resilient device-independent oblivious transfer in MiniQCrypt — models untrusted quantum devices sharing arbitrary entanglement and performing joint measurements without i.i.d. assumptions ([source](http://arxiv.org/abs/2610.01421v3))

### `INTEL-105` — quantum_device_window_isolation (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:crypto_poc_script`)
- **DON'T:** NEVER reuse a single-use quantum device window or exceed three single-use device windows across preprocessing and one-bit device-independent oblivious transfer
- **WHEN:** Instantiating simulation-based device-independent OT tolerating constant-rate honest faults and adaptive bidirectional quantum leakage
- **WHY:** Reusing device windows or stretching execution across additional windows lets entangled untrusted devices correlate measurements across calls and breaks the sequential simulator construction over the Theta(ell + log^2 lambda) coordinate budget
- **PROOF:** Robust and leakage-resilient device-independent oblivious transfer in MiniQCrypt — limits one complete 1-bit OT to Theta(ell + log^2 lambda) coordinates across at most three single-use device windows including preprocessing ([source](http://arxiv.org/abs/2610.01421v3))

### `INTEL-107` — di_ot_sender_security_components (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:crypto_poc_script`)
- **DON'T:** DO NOT omit global audits, code-based choice masking, field-symbol error correction, or short selectors in leakage-resilient device-independent OT
- **WHEN:** Constructing post-quantum MiniQCrypt device-independent OT resilient to constant-rate honest faults and bidirectional inter-lab quantum leakage
- **WHY:** Dropping any of these four components invalidates the global Fourier analysis and selector-aware Magic Square repetition bound, allowing leaked correlations or unmasked choices to break sender security or completeness
- **PROOF:** Robust and leakage-resilient device-independent oblivious transfer in MiniQCrypt — sender security relies on combining short selectors, code-based choice masking, global audit, and field-symbol error correction via global Fourier analysis ([source](http://arxiv.org/abs/2610.01421v3))

### `INTEL-108` — di_mpc_composition_boundaries (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:crypto_poc_script`)
- **DON'T:** NEVER assume MiniQCrypt OT-compiled device-independent MPC provides adaptive-corruption security, abort-free delivery, or unbounded-call composition
- **WHEN:** Compiling general multi-party classical functionalities from device-independent oblivious transfer in the MiniQCrypt model
- **WHY:** The compiler guarantees security with abort only for a fixed number of parties under static corruption of proper subsets, and fails whenever a dynamically reached OT call violates the device window or shared leakage budget constraints
- **PROOF:** Robust and leakage-resilient device-independent oblivious transfer in MiniQCrypt — completeness yields DI secure computation with abort for a fixed party count against static corruption of a proper subset only while each reached OT satisfies device and budget conditions ([source](http://arxiv.org/abs/2610.01421v3))

### `INTEL-109` — leakage_invariant_commitment_extraction (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:crypto_poc_script`)
- **DON'T:** DO NOT implement a device-independent bit-commitment extractor that modifies quantum device execution or alters physical leakage traces
- **WHEN:** Proving simulation-based security for device-independent bit commitment and coin tossing with abort under bidirectional quantum leakage
- **WHY:** Any extractor that perturbs quantum device execution changes the adaptive bidirectional leakage distribution seen by the adversary, breaking simulator indistinguishability; extraction must act purely by shifting a classical code coset
- **PROOF:** Robust and leakage-resilient device-independent oblivious transfer in MiniQCrypt — commitment extractor shifts a classical code coset while leaving device execution and its leakage unchanged ([source](http://arxiv.org/abs/2610.01421v3))

### `INTEL-128` — encrypted_traffic_fingerprinting (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** DO NOT rely on transport encryption alone to hide group memberships or channel administrative roles.
- **WHEN:** Operating sensitive group chats or broadcast channels over ISP-monitored mobile networks.
- **WHY:** Packet-size distributions, upload/download ratios, and burst timing fingerprint specific channels and distinguish senders from passive readers.
- **PROOF:** arXiv / NDSS 'Practical Traffic Analysis Attacks on Secure Messaging Applications' identified Signal and Telegram channel admins solely from encrypted packet flows. ([source](https://arxiv.org/abs/2005.00508))

### `INTEL-046` — osint_query_suggestion_forensics (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT audit person-related search query suggestions using standard full-text bias metrics that ignore brief user perception.
- **WHEN:** Monitoring or auditing search engine autocomplete query suggestions for systematic topical bias on named individuals.
- **WHY:** Query suggestions are sparse, lack surrounding contextual metadata, and are perceived briefly and subliminally by users; standard document bias pipelines miss systematic topical skew unless enhanced with perception-aware metrics aligned with what users actually discern.
- **PROOF:** Perception-Aware Bias Detection for Query Suggestions (arXiv:2601.03730v1, extending Bonart et al. 2019a) ([source](http://arxiv.org/abs/2601.03730v1))

### `INTEL-086` — p2p_osint_single_swarm_blindspot (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT evaluate raw BitTorrent tracker IP hits from a single torrent without cross-swarm co-download clustering and anonymization-status enrichment.
- **WHEN:** During P2P OSINT investigations profiling suspicious downloaders across noisy public torrent tracker datasets.
- **WHY:** Raw single-torrent IP logs cannot distinguish masked VPN or privacy-tool endpoints from direct residential peers or reveal behavioral patterns; omitting multi-step enrichment (geolocation, anonymization status, external risk flags) and cross-torrent peer-clustering misses the co-download structure that separates incidental traffic from targeted behavioral profiles.
- **PROOF:** Breadcrumbs in the Digital Forest: Tracing Criminals through Torrent Metadata with OSINT (2026) demonstrated that a five-step OSINT pipeline over 206 torrents (>60,000 unique IPs) was required to extract peer-clustering and privacy-tool signals from noisy tracker metadata. ([source](http://arxiv.org/abs/2601.01492v1))

### `INTEL-087` — ip_geolocation_ipv4_router_penalty (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER apply a commercial IP geolocation provider's headline IPv4 accuracy score to IPv4 router infrastructure addresses.
- **WHEN:** When geolocating intermediate network hops, traceroute targets, or IPv4 router interfaces during infrastructure mapping or OSINT attribution.
- **WHY:** Geoprovider consistency degrades sharply and unevenly on IPv4 router subsets compared to general endpoints; in six months of RIPE Atlas latency checks, MaxMind's consistency on IPv4 router addresses fell 10.7 percentage points below its general-case performance (versus a 1.6 percentage-point drop for IPinfo), producing false geographic attribution on core routing hops.
- **PROOF:** RIPE Atlas Measurements and Geolocation Providers: A Longitudinal Consistency Evaluation (2026) found MaxMind consistency dropped 10.7 percentage points on IPv4 router addresses while IPinfo dropped only 1.6 percentage points. ([source](http://arxiv.org/abs/2610.27318v1))

### `INTEL-088` — ip_geolocation_ipv6_router_inversion (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT extrapolate IPv4 router-versus-endpoint geolocation error patterns or provider rankings to IPv6 address attribution.
- **WHEN:** When geolocating IPv6 targets or selecting a geolocation database for dual-stack OSINT and fraud-detection pipelines.
- **WHY:** Provider consistency diverges much more widely on IPv6 (IPinfo leads the next-best provider, DB-IP, by 11.5 percentage points on IPv6 versus 5.4 percentage points on IPv4), and the router degradation pattern completely inverts—all evaluated geoproviders geolocate IPv6 routers more consistently than IPv6 non-router addresses.
- **PROOF:** RIPE Atlas Measurements and Geolocation Providers: A Longitudinal Consistency Evaluation (2026) measured an 11.5 percentage-point IPv6 lead for IPinfo over DB-IP (vs. 5.4 pp on IPv4) and observed IPv6 routers geolocated more consistently than non-routers across all providers. ([source](http://arxiv.org/abs/2610.27318v1))

### `INTEL-089` — geolocation_longitudinal_target_bias (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER interpret daily fluctuations in unstratified longitudinal geolocation validation metrics as genuine provider database updates or regressions.
- **WHEN:** When auditing or comparing IP geolocation providers over time using opportunistic active-measurement probes like RIPE Atlas.
- **WHY:** Across six months of RIPE Atlas latency measurements, actual provider consistency remained largely stable over time; apparent day-to-day swings in consistency scores were predominantly caused by daily changes in the mix of measured target IPs (such as router vs. non-router ratios), confounding unstratified quality comparisons.
- **PROOF:** RIPE Atlas Measurements and Geolocation Providers: A Longitudinal Consistency Evaluation (2026) showed over six months of data that longitudinal consistency fluctuations largely tracked daily changes in the RIPE Atlas target mix rather than underlying provider instability. ([source](http://arxiv.org/abs/2610.27318v1))

### `INTEL-090` — vuln_triage_fuzzer_severity (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER deprioritize or ignore fuzzer-exposed kernel bugs as unexploitable solely because the initial crash report shows a low-risk impact.
- **WHEN:** When triaging continuous-fuzzing Linux kernel bug feeds (such as syzbot) for vulnerability intelligence, patch prioritization, or threat modeling.
- **WHY:** Continuous fuzzers emit proof-of-concept reproducers without automated exploitability escalation analysis, masking underlying memory-corruption primitives; failing to analyze deeper impacts delays patches and downstream propagation on bugs that actually permit control-flow hijack or arbitrary memory write.
- **PROOF:** SyzScope: Revealing High-Risk Security Impacts of Fuzzer-Exposed Bugs in Linux kernel (2021) analyzed over 1,000 seemingly low-risk syzbot bugs and uncovered high-risk impacts (control-flow hijack and arbitrary memory write) in 183 of them (>15%), including bugs without patches. ([source](http://arxiv.org/abs/2111.06002v1))

### `INTEL-093` — key_derivation_single_factor_limit (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER rely solely on password-based key derivation functions (PBKDFs) for client-side data encryption when MFA tokens are available, nor bind rigid multi-factor KDFs without threshold recovery.
- **WHEN:** When designing client-side cryptographic storage or zero-knowledge key management for users with TOTP, HOTP, or hardware authentication tokens.
- **WHY:** Standard PBKDFs exclude second-factor entropy from the derived key—leaving exfiltrated ciphertexts bounded only by password strength despite MFA login checks—while naive multi-factor key binding without threshold reconstitution permanently locks users out of client-side keys if any single authentication factor is lost.
- **PROOF:** Multi-Factor Key Derivation Function (MFKDF) for Fast, Flexible, Secure, & Practical Key Management (2022) demonstrated that incorporating TOTP/HOTP/hardware tokens plus threshold MFKDF recovery delivers exponential security gains over PBKDFs with under 12 ms browser overhead. ([source](http://arxiv.org/abs/2208.05586v3))

### `INTEL-094` — mpc_colocation_tee_isolation (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER colocate actively-secure multi-party computation (MPC) parties inside a single datacenter for horizontal throughput without hardware TEE isolation.
- **WHEN:** When scaling privacy-preserving analytics (such as DualEx 2PC) over billions of personal mobility, financial, or health records.
- **WHY:** Non-colocated MPC degrades horizontally at population scale (billions of daily records), yet moving MPC parties onto shared datacenter infrastructure without Trusted Execution Environments (TEEs) and server-aided isolation breaks the non-collusion separation between parties and weakens the active-security threat model.
- **PROOF:** CoVault: Secure, Scalable Analytics of Personal Data (2022) showed that combining server-aided MPC with TEEs was required to colocate DualEx 2PC parties in one datacenter without weakening security while scaling to 80M people (~11.85B records/day). ([source](http://arxiv.org/abs/2208.03784v4))

### `INTEL-116` — clearance_reinvestigation_polygraph (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER assume a 5-year security reinvestigation polygraph exempts lifestyle conduct or that an examiner's 'everybody does it, just tell me to get past it' prompt grants safe harbor.
- **WHEN:** During a 5-year CIA reinvestigation polygraph after the standard pre-hire and 3-year lifestyle question blocks are dropped and the examiner asks if anything important was left out.
- **WHY:** Examiners deliberately replace dropped lifestyle checklists with an open-ended catch-all and feigned empathy ('just so we can get past it') to surface disqualifying leverage; any admission triggers immediate badge revocation and removal from headquarters.
- **PROOF:** John Kiriakou on Dalton Fischer Podcast recounting how a 25-year CIA polygrapher used an open-ended closing question and fake normalization ('everybody does it') during a 5-year reinvestigation to elicit a janitor's bestiality admission, resulting in immediate badge confiscation. ([source](https://www.youtube.com/watch?v=FN_F1CSvqac))

### `INTEL-117` — intelligence_mirror_imaging (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER forecast an adversary's or foreign government's decision by reasoning 'if I were them, I would...' or projecting your own economic cost-benefit framework onto their leadership.
- **WHEN:** When estimating whether a foreign regime or competitor will take a high-cost strategic action, even when their public platform signals intent (e.g., the BJP campaigning openly on nuclear assertiveness).
- **WHY:** Analysts assumed US economic sanctions would deter India's BJP government, missing that Hindu nationalist pride and prestige outweighed economic logic; projecting your own values blindsides you to the adversary's actual incentives.
- **PROOF:** Stephen Petro breaking down Richards Heuer's 'Psychology of Intelligence Analysis' and Admiral David Jeremiah's postmortem of the May 1998 Indian nuclear tests in the Rajasthan desert. ([source](https://www.youtube.com/watch?v=NMElghTG_kI))

### `INTEL-118` — intelligence_collection_triage (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER let a high-level strategic assumption (such as 'sanctions will deter them') put intelligence analysts off alert so raw imagery and collection sit unexamined before an event.
- **WHEN:** When technical collection assets (such as overhead satellite imagery) are active over a target whose behavior your strategic consensus deems unlikely.
- **WHY:** Prior disbelief suppresses collection review and alert posture, causing unambiguous tactical warning signs—such as test-site preparations captured 6 hours before five nuclear detonations—to sit unanalyzed until the crisis hits.
- **PROOF:** Stephen Petro citing Admiral David Jeremiah's postmortem on the May 1998 Indian nuclear tests, where a US spy satellite photographed test preparations 6 hours before detonation but imagery went unexamined. ([source](https://www.youtube.com/watch?v=NMElghTG_kI))

### `INTEL-119` — intelligence_hypothesis_falsification (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER lock onto the first plausible hypothesis (satisficing) and test it only with confirming examples without writing down the exact observable evidence that would force you to change your mind.
- **WHEN:** When diagnosing an ambiguous political or operational situation where an established mental model (e.g., 'regimes with loyal militaries do not fall to uprisings') seems reasonable.
- **WHY:** Hunting only for confirming patterns misses falsifying ground truth—just as analysts ignored mosque organizing, bazaar merchant funding, and oil-sector strikes before the Shah fell, and subjects testing 8-10-14 miss that 'any ascending numbers' (3-5-7) fits.
- **PROOF:** Stephen Petro reviewing Richards Heuer's 'Psychology of Intelligence Analysis' on the 1978 CIA assessment that Iran was 'not in a revolutionary or even a pre-revolutionary situation' and the 2-4-6 sequence experiment (testing 8-10-14 instead of 3-5-7). ([source](https://www.youtube.com/watch?v=NMElghTG_kI))

### `INTEL-121` — intelligence_vividness_bias (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER allow a senior commander's vivid narrative or dramatic anecdote to override statistical base rates and quantitative signals intelligence such as a 200% logistics traffic surge.
- **WHEN:** When a compelling first-hand briefing or salient narrative frames how analysts interpret incoming SIGINT, captured documents, and troop-buildup metrics.
- **WHY:** Vivid stories cognitively overpower abstract statistics, leading analysts to explain away a 200% truck-traffic increase on the Ho Chi Minh Trail, captured countrywide offensive plans, and mass troop buildups right up until simultaneous attacks hit over 100 cities.
- **PROOF:** Stephen Petro citing Richards Heuer's 'vividness criterion' on General Westmoreland's late-1967 Vietnam briefing preceding the Jan 30, 1968 Tet Offensive across 100+ cities, plus higher smoking rates among psychiatrists/dermatologists vs. radiologists/oncologists. ([source](https://www.youtube.com/watch?v=NMElghTG_kI))

### `INTEL-126` — cross_theater_compartmentation (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER reuse global covert web-portal architectures across distinct country theaters without structural isolation.
- **WHEN:** Architecting technical HUMINT communications deployed simultaneously against multiple state adversaries.
- **WHY:** A single double-agent compromise in one country leaks technical fingerprints that hostile services exploit or share to roll up unrelated networks.
- **PROOF:** Yahoo News / Axios documented how the 2009-2010 Iranian portal compromise enabled a 2011-2012 Chinese MSS takedown of over two dozen CIA sources. ([source](https://www.axios.com/2018/11/02/iran-compromised-obama-era-cia-communications-using-google))

### `INTEL-130` — dns_provenance_pivoting (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT assume proxy rotation or IP reassignment erases historical Passive DNS attribution chains.
- **WHEN:** Repurposing domains, nameservers, or cloud hosts across separate operational campaigns.
- **WHY:** Passive DNS archives retain historical domain-to-IP resolutions and shared registrar metadata, linking rotated assets to prior clusters.
- **PROOF:** Citizen Lab spyware attributions pivot via Passive DNS records, nameservers, and global DNS response timing to cluster operator infrastructure. ([source](https://citizenlab.ca/wp-content/uploads/2025/12/Report113-hide-and-seek.pdf))

### `INTEL-138` — analytical_tradecraft (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER stack sequential intelligence assessments on top of prior estimates or import confidence from an adjacent weapons domain without propagating the original baseline uncertainty forward.
- **WHEN:** Updating multi-year threat baselines or cross-referencing ambiguous dual-use signatures across separate technical domains.
- **WHY:** Through repetition ("layering"), speculative early baselines silently harden into unquestioned premises in subsequent reports, while weak-evidence teams borrow false certainty from neighboring teams' flawed claims—causing a single fabricated BW source to inflate CW stockpile estimates.
- **PROOF:** The Silberman-Robb Commission (2005, Conclusion 15) found that the October 2002 NIE's estimate of 100–500 metric tons of Iraqi CW rested on "layering" unverified accounting discrepancies onto imagery of routine logistics, and a senior CW analyst admitted analysts were drifting toward concluding Iraq had little CW until Curveball's BW reporting "pushed [CW analysts] the other way" ("much of the CW confidence was built on the BW confidence"). ([source](https://govinfo.library.unt.edu/wmd/report/report.html))

### `INTEL-143` — intelligence_policymaker_interface (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER incentivize intelligence analysts by output volume for daily executive briefs or allow repetitive policymaker follow-up Q&As from a single source to accumulate as seemingly independent confirmation.
- **WHEN:** Managing current-intelligence production for senior leaders ahead of a high-consequence policy or military commitment.
- **WHY:** Volume metrics crowd out deep strategic research and force senior analysts to outsource raw traffic screening to novices, while headline-driven brevity strips caveats and repeated Q&A responses to executive curiosity turn single-source reporting into an illusion of mounting proof.
- **PROOF:** The Silberman-Robb Commission (2005, Conclusion 22 & Chapter 8) found that relentless PDB production pressure forced an Iraq WMD analyst to delegate daily raw-inbox triage to a junior analyst lacking Iraq WMD expertise, while PDB follow-ups to policymaker questions generated a daily drumbeat of alarmist-headlined articles from the same thin source stream—creating unearned executive certainty. ([source](https://govinfo.library.unt.edu/wmd/report/report.html))

### `INTEL-111` — polygraph_physiological_regulation (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT mentally simulate or ponder disturbing polygraph questions (such as imagining what killing someone feels like) instead of staring at a fixed speck on the wall and answering strictly 'yes' or 'no'.
- **WHEN:** When wired to a CIA security-clearance polygraph (for ~20 minutes) in a bare white observation room and asked emotionally jarring yes/no questions.
- **WHY:** The polygraph cannot read thoughts and only measures heart rate, respiration, and fingertip sweating; visualizing disturbing scenarios triggers involuntary autonomic spikes that register as deception reactions.
- **PROOF:** John Kiriakou on Dalton Fischer Podcast recounting CIA psychiatrist Dr. Jerry Post's pre-polygraph guidance for the white-room exam wired with blood-pressure cuff, fingertip sweat electrodes, breathing belt, and ankle sensors. ([source](https://www.youtube.com/watch?v=FN_F1CSvqac))

## Tier B — Behavioral, Cognitive & Social Mechanics (2)

### `INTEL-112` — polygraph_interrogation_tactics (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT panic, rationalize, or volunteer unasked admissions when a CIA polygrapher pauses to 'consult a boss' and claims your chart is reacting to a specific question.
- **WHEN:** During a polygraph break or post-test confrontation when the examiner accuses you of sweating or reacting to a routine topic such as credit card responsibility.
- **WHY:** Polygraphers deliberately deploy fabricated reaction claims ('throwing a turd') even when charts are clean to gauge composure and rattle candidates into nervous over-sharing or false confessions.
- **PROOF:** John Kiriakou on Dalton Fischer Podcast describing his first CIA polygraph where the examiner claimed he reacted to 'credit card usage' despite paying his balance in full monthly—later confirmed as a standard provocation tactic. ([source](https://www.youtube.com/watch?v=FN_F1CSvqac))

### `INTEL-115` — intelligence_assessment_interviews (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT interpret zero facial feedback, ignored greetings, or abrupt cutoffs during CIA psychological and headquarters panel interviews as failure or try to fill the silence by over-explaining.
- **WHEN:** When questioned by silent, unreactive CIA assessment panels or multiple headquarters offices that withhold social cues and stop you from deliberating.
- **WHY:** Interviewers intentionally suppress feedback and cut off rehearsed pauses to observe your uncalibrated 'raw state'; rushing to chatter, justify answers, or improvise rapport distorts your baseline and hurts your evaluation.
- **PROOF:** John Kiriakou on Dalton Fischer Podcast describing his 15-minute Vienna panel (psychologist, psychiatrist, anthropologist) that cut him off mid-thought and four HQ interviews with zero feedback, which HR Director 'Bob' explained was meant to keep him in his 'raw state'. ([source](https://www.youtube.com/watch?v=FN_F1CSvqac))
