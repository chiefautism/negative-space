# Intelligence, OSINT & Counterintel (`82` distilled walls · `14` Diamond S3)

> Mirror imaging, circular reporting (Curveball), stovepiping & OTP reuse  
> Pillar: [Strategy, Game Theory & Institutions](README.md) · [Root](../../README.md)

## Tier S — Hard Laws, Proofs, Filings, Recalls, Exploits & Precedents (32)

### `INTEL-044` — comsec_qkd_side_channels (`DIAMOND-S3` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER modulate coherent-state QKD optical pulses beyond sending-or-not-sending when claiming side-channel-free source security.
- **WHEN:** Deploying long-distance Quantum Key Distribution (QKD) using weak coherent-state sources and independent reference lasers.
- **WHY:** Modulating weak coherent pulses risks side-channel leakage across photon frequency spectrum, emission time, propagation direction, and spatial angular momentum; only a 3-state no-touch sending-or-not-sending protocol mapped from an ideal source achieves both source side-channel-free and measurement-device-independent security.
- **PROOF:** Practical scheme for long distance side-channel-free quantum key distribution with weak coherent states only (arXiv:1806.01708v1) ([source](http://arxiv.org/abs/1806.01708v1))

### `INTEL-004` — counterintelligence (`DIAMOND-S3` · `SPEC` · `ENCYC`)
- **DON'T:** NEVER treat an agent's delivery of accurate, verifiable intelligence as proof of loyalty or clearance against double-agentry.
- **WHEN:** Vetting human sources embedded in a target organization who receive compensation or handling from both services.
- **WHY:** Target services deliberately feed double agents true but useless or counterproductive information to build extreme trust with the controlling service, enabling them to inject disinformation and identify other assets.
- **PROOF:** Counterintelligence tradecraft on target-controlled double agents passing true-but-useless feeds. ([source](https://en.wikipedia.org/wiki/Double_agent))

### `INTEL-045` — comsec_qkd_loss_misalignment (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT bound QKD link security with nominal channel-loss assumptions or ignore single-photon-interference misalignment error scaling.
- **WHEN:** Evaluating achievable secure transmission distance for coherent-state side-channel-free QKD links at 200 to 300+ km.
- **WHY:** Security proofs fail unless derived under worst-case analysis imposing no limitation on channel or detection loss; additionally, increasing the single-photon-interference misalignment error rate from 10% to 30% collapses side-channel-free secure range from over 300 km to roughly 200 km.
- **PROOF:** Practical scheme for long distance side-channel-free quantum key distribution with weak coherent states only (arXiv:1806.01708v1) ([source](http://arxiv.org/abs/1806.01708v1))

### `INTEL-047` — sigint_half_duplex_cognitive_rf (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER assume cognitive RF relays gain capacity over non-cooperative interference channels across all topologies under half-duplex causal operation.
- **WHEN:** Analyzing or fielding a two-user Gaussian interference channel where a half-duplex cognitive source noisily overhears a primary source.
- **WHY:** Unlike idealized non-causal cognitive models, practical cognitive radios cannot simultaneously transmit and receive and only overhear primary messages causally through noise; in identifiable interference-symmetric and interference-asymmetric parameter regimes, half-duplex causal cognition yields zero generalized Degrees of Freedom (gDoF) advantage and becomes useless in practice.
- **PROOF:** On the Gaussian Interference Channel with Half-Duplex Causal Cognition (arXiv:1304.0604v2) ([source](http://arxiv.org/abs/1304.0604v2))

### `INTEL-049` — opsec_graph_model_privacy_bounds (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT rely on generative graph-model assumptions to bound de-anonymization risk when preserving analytical utility in social graphs.
- **WHEN:** Designing or auditing anonymization transforms for relational networks where an attacker aims to re-identify individuals.
- **WHY:** Theoretical quantification proves that achievable de-anonymization capability scales directly with preserved anonymized utility without requiring any assumptions about the underlying graph model, invalidating privacy guarantees tied to idealized graph priors.
- **PROOF:** Quantification of De-anonymization Risks in Social Networks (arXiv:1703.04873v1) ([source](http://arxiv.org/abs/1703.04873v1))

### `INTEL-050` — sigint_irs_cognitive_csi_errors (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER optimize transmit precoding and Intelligent Reflecting Surface (IRS) phase shifts for cognitive radio assuming perfect cascaded CSI.
- **WHEN:** Minimizing secondary-transmitter power near a primary user in IRS-aided cognitive radio systems with imperfect cascaded channels.
- **WHY:** Cascaded CSI uncertainties degrade optimization feasibility rates and elevate minimum transmit power; unless bounded or statistical CSI error models are enforced via robust constraints (such as Schur's complement, general sign-definiteness, or inverse Chi-square bounds), secondary beams risk breaching primary-user interference caps or failing feasibility.
- **PROOF:** Robust Beamforming Design for Intelligent Reflecting Surface Aided Cognitive Radio Systems with Imperfect Cascaded CSI (arXiv:2004.04595v4) ([source](http://arxiv.org/abs/2004.04595v4))

### `INTEL-062` — undercover_sting_liability (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT rely on factual impossibility as a defense to conspiracy or attempted conspiracy when the purported co-conspirator is an undercover agent.
- **WHEN:** When evaluating criminal exposure under the UCMJ or in false-flag counterintelligence operations where all foreign handlers are government agents.
- **WHY:** Under UCMJ Article 80, an apparent agreement with an undercover agent posing as a foreign intelligence officer constitutes attempted conspiracy, and factual impossibility of completing a real conspiracy with a foreign power does not bar conviction.
- **PROOF:** United States v. Anzalone, 43 M.J. 322 (C.A.A.F. Sept. 29, 1995): Court of Appeals for the Armed Forces held factual impossibility does not preclude attempted conspiracy under UCMJ Article 80 when the purported co-conspirator is an undercover FBI agent. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `INTEL-063` — technical_surveillance_fourth_amendment (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER deploy infrared thermal-imaging devices against a private residence without a search warrant, even with corroborating utility-bill anomalies.
- **WHEN:** During domestic surveillance investigations using heat-sensing or infrared detection tools to infer indoor illicit activity inside a home.
- **WHY:** Warrantless infrared thermal surveillance of a home reveals interior heat patterns not exposed to the public and constitutes an unconstitutional search under the Fourth Amendment and state constitutional privacy provisions, forcing reversal of convictions.
- **PROOF:** State v. Young, 123 Wash. 2d 173, 867 P.2d 593 (Wash. Feb. 10, 1994): Warrantless DEA infrared thermal scan of Young's home—despite an anonymous tip, covered basement windows, and 6 years of high power records—violated Wash. Const. art. I, § 7 and the Fourth Amendment, reversing conviction. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `INTEL-065` — fisa_702_evidentiary_suppression (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT assume tardy government notice or delayed disclosure of FISA Section 702-derived evidence will automatically result in suppression.
- **WHEN:** When litigating or assessing criminal exposure involving intelligence collected under Section 702 of the Foreign Intelligence Surveillance Act.
- **WHY:** Courts deny motions to suppress tardily disclosed FISA Section 702 information unless the challenging party affirmatively demonstrates concrete prejudice and shows the delayed notice stemmed from prosecutorial misconduct.
- **PROOF:** United States v. Mohamed Mohamud, No. 14-30217 (9th Cir. Dec. 5, 2016): Panel affirmed denial of motion to suppress tardily disclosed FISA § 702 evidence because Mohamud showed no prejudice and no prosecutorial misconduct. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `INTEL-066` — counterterrorism_sting_entrapment (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT expect aggressive undercover facilitation in a counterterrorism sting to establish entrapment as a matter of law or due process dismissal.
- **WHEN:** When government undercover operatives actively shape, supply, or escalate an operational plot involving a suspect with prior ideological or operational intent.
- **WHY:** As long as the record allows a reasonable jury to find the target was predisposed to commit the offense, aggressive sting conduct falls short of outrageous government conduct violating due process and defeats an entrapment-as-a-matter-of-law defense.
- **PROOF:** United States v. Mohamed Mohamud, No. 14-30217 (9th Cir. Dec. 5, 2016): Ninth Circuit rejected entrapment-as-a-matter-of-law and due process overreach challenges to an aggressive bomb-plot sting because a jury could find predisposition. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `INTEL-072` — espionage_pretrial_detention_classification (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER classify an espionage conspiracy charge under 18 U.S.C. § 794 as non-capital for bail purposes simply because prosecutors disclaim seeking death.
- **WHEN:** When litigating pretrial detention or bail eligibility under the Bail Reform Act for defendants indicted under 18 U.S.C. § 794.
- **WHY:** Courts treat 18 U.S.C. § 794 espionage conspiracy counts as capital offenses as a matter of statutory classification regardless of the government's disclaimer of intent to seek the death penalty, triggering stricter detention standards and repeated bail denials.
- **PROOF:** United States v. Michelson, 607 F. Supp. 693 (E.D.N.Y. Apr. 30, 1985): Following United States v. Kostadinov, 721 F.2d 411, 412 (2d Cir. 1983), court held Count One under 18 U.S.C. § 794 charged a capital offense notwithstanding the government's death-penalty disclaimer and denied bail. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `INTEL-073` — corporate_labor_espionage_liability (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER direct a supervisory employee to conduct espionage on union organizing meetings or terminate that supervisor for refusing to spy.
- **WHEN:** When private employers run internal counter-organizing or workforce intelligence operations during a union organizing campaign.
- **WHY:** Although supervisors normally fall outside NLRA employee protections, enlisting a supervisor in union espionage and firing them for refusal unlawfully interferes with employees' statutory rights under NLRA § 8(a)(1) (29 U.S.C. § 158(a)(1)), resulting in an enforceable reinstatement order.
- **PROOF:** Howard Johnson Company v. National Labor Relations Board, 702 F.2d 1 (1st Cir. Mar. 2, 1983): First Circuit enforced NLRB order finding § 8(a)(1) violations and ordering immediate unconditional reinstatement of supervisor Sandra Paquin after the company tried to enlist her in espionage of Teamsters Local 364 meetings and fired her for refusing. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `INTEL-075` — concealed_video_consent_boundary (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER install a concealed television camera for warrantless foreign intelligence surveillance in a site lacking a consenting human observer.
- **WHEN:** When planning warrantless surreptitious video collection inside a private location without invoking Presidential foreign-affairs powers.
- **WHY:** Warrantless concealed television surveillance is only defensible without Presidential authorization when limited to recording what a consenting individual present at the site can see; absent consent, it constitutes an unlawful intrusion.
- **PROOF:** DOJ OLC Memorandum Opinion 78-3 (1978-01-25), "Warrantless Foreign Intelligence Surveillance—Use of Television—Beepers" ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `INTEL-076` — optical_magnification_threshold (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT deploy cameras or optical aids such as binoculars to capture sights invisible to the unaided human eye without a warrant or Presidential authority.
- **WHEN:** When conducting remote or concealed visual surveillance of a target site where unaided human vision cannot resolve the observed activity.
- **WHY:** Even in contexts where plain view or site consent might otherwise apply, using optical devices or cameras to record details not visible to an unaided human eye crosses into a Fourth Amendment search requiring a warrant or Presidential authorization.
- **PROOF:** DOJ OLC Memorandum Opinion 78-3 (1978-01-25) citing United States v. Kim, 415 F. Supp. 1252 (D. Ha. 1976) ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `INTEL-077` — executive_beeper_tv_authorization (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT execute warrantless foreign intelligence surveillance using concealed television cameras or tracking beepers without case-by-case Attorney General approval.
- **WHEN:** When deploying surreptitious TV cameras or location-detection beepers in foreign intelligence operations without a judicial warrant.
- **WHY:** Because both techniques surreptitiously extract information without subject knowledge or consent, warrantless deployment is unlawful unless the President invokes constitutional foreign-affairs powers and delegates case-by-case approval to the Attorney General.
- **PROOF:** DOJ OLC Memorandum Opinion 78-3 (1978-01-25), Section I ("Warrantless Foreign Intelligence Surveillance—Use of Television—Beepers") ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `INTEL-079` — post_border_automobile_searches (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT treat a port-of-entry database hit, continuous motel surveillance, and an informant tip as blanket authority for warrantless inland vehicle searches.
- **WHEN:** When customs agents track a flagged vehicle from a border port of entry to a local motel and conduct subsequent automobile searches.
- **WHY:** Relying on prior border database hits and post-entry surveillance without establishing valid Fourth Amendment grounds for each subsequent vehicle search invalidates the seizures and forces appellate reversal of resulting convictions.
- **PROOF:** United States v. Brett Allen Bursey and Frances Rutledge Elliott, 491 F.2d 531 (5th Cir. 1974) (reversing 21 U.S.C.A. 841(a) convictions over two unconstitutional auto searches) ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `INTEL-084` — corroborated_surveillance_suppression (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT assume reliable informant tips, undercover confirmation, hotel registry matches, and active physical surveillance excuse warrantless physical seizures.
- **WHEN:** When investigators combine undisclosed informant intelligence, undercover sightings, lodging checks, and multi-suspect motel surveillance prior to seizing physical evidence.
- **WHY:** Even extensive pre-seizure corroboration and active physical surveillance across multiple motels cannot validate an unlawful warrantless physical seizure, resulting in reversible trial error when the seized objects are not suppressed.
- **PROOF:** United States v. William Edward Hayes, Jr., 518 F.2d 675 (6th Cir. 1975) (holding failure to suppress seized physical objects was reversible error) ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `INTEL-083` — hotel_guest_registry_linkage (`SCAR-S2` · `CRAFT` · `PRIMARY`)
- **DON'T:** DO NOT register at commercial lodging under true city-of-origin records when arriving for clandestine meetings expected to involve visitors from that region.
- **WHEN:** When traveling from a specific metropolitan area to conduct covert transactions where adversaries or investigators may already know the participants' origin.
- **WHY:** Investigators with a tip about incoming participants from a target city routinely audit hotel guest registries, immediately matching home-address entries such as suburban Virginia to Washington, D.C. and triggering multi-subject surveillance.
- **PROOF:** United States v. William Edward Hayes, Jr., 518 F.2d 675 (6th Cir. 1975) (DEA Holiday Inn registry check matching Jose Ringgold of Alexandria, VA to D.C. area tip) ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `INTEL-001` — compartmentalization_opsec (`SCAR-S2` · `SPEC` · `ENCYC`)
- **DON'T:** NEVER grant a single counterintelligence officer unsegmented access to both foreign human-asset identities and sensitive technical-collection or nuclear war plans.
- **WHEN:** Structuring internal access privileges for counterintelligence officers and federal agents across human-source rosters, strategic defense plans, and high-cost technical collection infrastructure.
- **WHY:** Unsegmented cross-domain access lets a single compromised insider simultaneously burn lethal human networks and neutralize strategic military and technical collection investments.
- **PROOF:** CIA counterintelligence officer Aldrich Ames compromised numerous Soviet/Russian officials working for the US to arrest and execution (convicted 1994), while FBI agent Robert Hanssen compromised US-recruited KGB agents, ~6,000 documents on nuclear war strategies and weapons technologies, and the multimillion-dollar FBI tunnel under the Soviet Embassy. ([source](https://en.wikipedia.org/wiki/Aldrich_Ames))

### `INTEL-007` — counterintelligence_forensics (`SCAR-S2` · `SPEC` · `ENCYC`)
- **DON'T:** DO NOT neglect physical dead-drop surveillance and biometric forensics (latent fingerprints, voice matching) in favor of purely financial or digital mole detection.
- **WHEN:** Tracking a covert insider who avoids overt foreign contacts and receives covert cash or valuables via physical dead drops.
- **WHY:** Covert cash, diamonds, and anonymous drops bypass routine banking alerts, whereas physical packaging, recorded handler audio, and dead-drop sites leave irrefutable biometric and physical evidence once surveilled.
- **PROOF:** Despite receiving over $1.4 million in cash, diamonds, and Rolex watches over 22 years, Robert Hanssen was definitively identified through fingerprint and voice analysis on a KGB file and arrested on February 18, 2001, at Foxstone Park in Vienna, Virginia, after servicing a dead drop. ([source](https://en.wikipedia.org/wiki/Robert_Hanssen))

### `INTEL-008` — counterintelligence_mole_hunt (`SCAR-S2` · `SPEC` · `ENCYC`)
- **DON'T:** NEVER close a counterintelligence mole hunt or declare damage contained after arresting one insider while earlier asset compromises or technical breaches remain unexplained.
- **WHEN:** Conducting post-arrest damage assessments following the capture of a high-level penetration in one intelligence agency while cross-agency leaks fall outside that spy's known access.
- **WHY:** Adversary services run parallel, compartmentalized moles across separate domestic agencies under the same handler; attributing all historical losses to the first caught spy leaves the second mole free to keep exfiltrating secrets.
- **PROOF:** After CIA officer Aldrich Ames was arrested in 1994 for spying under KGB officer Victor Cherkashin, unexplained compromises—including executed US-recruited KGB assets and a multimillion-dollar FBI eavesdropping tunnel under the Soviet Embassy—persisted until FBI agent Robert Hanssen (also run by Cherkashin) was caught in 2001. ([source](https://en.wikipedia.org/wiki/Robert_Hanssen))

### `INTEL-009` — counterintelligence_mole_hunt (`SCAR-S2` · `SPEC` · `ENCYC`)
- **DON'T:** NEVER rely exclusively on internal personnel vetting or adversary-side name rosters to catch an insider who conceals their identity from foreign handlers.
- **WHEN:** Hunting a suspected penetration inside a counterintelligence agency when routine internal audits fail and foreign liaison or defector lists contain no matching officer name.
- **WHY:** Anonymous recruitment denies foreign intelligence bureaucracies the mole's true name, rendering standard identity-based defector cross-checks useless unless physical or behavioral forensics are applied to exfiltrated handler files.
- **PROOF:** Robert Hanssen remained completely anonymous to his Soviet and Russian handlers across 22 years and ~6,000 leaked documents, forcing the FBI to pay $7 million to a KGB agent for a file on the anonymous mole and identify him via fingerprint and voice analysis. ([source](https://en.wikipedia.org/wiki/Robert_Hanssen))

### `INTEL-010` — covert_action_and_maritime_law (`SCAR-S2` · `SPEC` · `ENCYC`)
- **DON'T:** NEVER open fire or commence a naval attack while still flying a neutral or enemy false flag.
- **WHEN:** Naval warfare engagements using deceptive flags to disguise vessel identity and close distance to a target.
- **WHY:** International maritime law permits flying a false flag strictly as a pre-attack approach ruse; failing to hoist and display the vessel's true flag before commencing an attack crosses the legal boundary into unlawful combat.
- **PROOF:** International maritime law governing naval false-flag ruses (pirate, privateer, and warship rules of engagement). ([source](https://en.wikipedia.org/wiki/False_flag))

### `INTEL-011` — covert_communications (`SCAR-S2` · `SPEC` · `ENCYC`)
- **DON'T:** NEVER rely on internet or satellite links for covert one-way agent tasking when infrastructure independence and receiver plausible deniability are mandatory.
- **WHEN:** Delivering operational instructions to clandestine officers operating inside denied or heavily surveilled foreign territory.
- **WHY:** Internet and satellite channels depend on third-party infrastructure that logs endpoint routing and device identity, whereas high-frequency ionospheric shortwave broadcasts leave no linkable return path on consumer receivers.
- **PROOF:** Espionage prosecutions of the Cuban Five (2001) and the Russian Illegals Program (2010) confirmed state services transmitted one-way instructions via shortwave numbers stations reflecting off the ionosphere, requiring only ordinary consumer shortwave radios that preserve plausible deniability and bypass internet/satellite networks. ([source](https://en.wikipedia.org/wiki/Numbers_station))

### `INTEL-013` — cryptanalysis_secrecy (`SCAR-S2` · `SPEC` · `ENCYC`)
- **DON'T:** NEVER disclose successful long-term cryptanalytic decryption capabilities immediately upon terminating a signals intelligence program.
- **WHEN:** Closing out a multi-year or multi-decade decryption effort targeting foreign intelligence communications that uncovered active or historical espionage rings.
- **WHY:** Immediate acknowledgment reveals cryptanalytic reach, decrypted message boundaries, and counterintelligence lead origins while allied security equities and ongoing investigations remain sensitive.
- **PROOF:** The US Army Signal Intelligence Service and NSA decrypted ~3,000 Soviet NKVD, KGB, and GRU messages under the Venona project from 1943 to 1980—exposing the Cambridge Five and Manhattan Project espionage—yet kept the program secret for more than 15 years after concluding. ([source](https://en.wikipedia.org/wiki/Venona_project))

### `INTEL-014` — cryptography (`SCAR-S2` · `SPEC` · `ENCYC`)
- **DON'T:** NEVER rely on per-keypress rotor stepping under shared daily initial key settings across high-volume traffic when the machine design leaks ciphertext patterns.
- **WHEN:** Bidirectional military, diplomatic, or commercial cipher networks distributing advance daily key lists to high-traffic stations.
- **WHY:** High daily message volume under shared initial rotor settings provides sufficient aligned ciphertext for cryptanalysts to exploit underlying electromechanical design flaws despite changing keys on every keypress.
- **PROOF:** Polish Cipher Bureau solution of the Nazi German Enigma machine (December 1932). ([source](https://en.wikipedia.org/wiki/Enigma_machine))

### `INTEL-019` — insider_threat_monitoring (`SCAR-S2` · `SPEC` · `ENCYC`)
- **DON'T:** NEVER assume an insider espionage threat has ended because active leaks or adversary communications cease during periods of geopolitical upheaval.
- **WHEN:** Investigating dormant historical leaks or evaluating personnel with prior unattributed access after an adversary regime collapses or communications go dark for multiple years.
- **WHY:** Moles go dormant when external chaos elevates compromise risk and reactivate once adversary handler networks stabilize, outlasting short-horizon counterintelligence scrutiny.
- **PROOF:** FBI agent Robert Hanssen spied from 1979 to 1981 and 1985 to 1991, halted communications for eight years during the 1991 Soviet collapse out of fear of exposure, and successfully resumed spying from 1999 until his 2001 arrest. ([source](https://en.wikipedia.org/wiki/Robert_Hanssen))

### `INTEL-025` — source_validation (`SCAR-S2` · `SPEC` · `ENCYC`)
- **DON'T:** NEVER treat apparent corroboration across multiple intelligence reports or media outlets as independent confirmation without tracing each claim back to its originating primary source.
- **WHEN:** Multi-source intelligence fusion, OSINT verification, or journalism where secondary channels relay unattributed claims.
- **WHY:** A single erroneous or deliberately contrived fabrication propagates across distinct outlets and loops back into analysis as seeming multi-source consensus (false confirmation).
- **PROOF:** 2002 Niger uranium forgeries (circular reporting across intelligence agencies). ([source](https://en.wikipedia.org/wiki/Circular_reporting))

### `INTEL-027` — traffic_analysis_comsec (`SCAR-S2` · `SPEC` · `ENCYC`)
- **DON'T:** NEVER transmit stereotyped or operationally synchronized messages over encrypted channels when external operational context is visible to the adversary.
- **WHEN:** Sending encrypted tactical or command traffic immediately tied to observable troop movements, launches, or routine reporting schedules.
- **WHY:** Observable external events expose likely message semantics; correlating traffic bursts with operational context supplies known-plaintext cribs that compromise the underlying encryption system.
- **PROOF:** In historical cryptanalysis, traffic analysis paired with specific operational context enables analysts to make an inspired guess establishing a short "crib" that seeds a known-plaintext attack against encrypted communications. ([source](https://en.wikipedia.org/wiki/Traffic_analysis))

### `INTEL-012` — covert_communications (`SCAR-S2` · `CRAFT` · `ENCYC`)
- **DON'T:** NEVER operate covert numbers broadcasts with distinctive interval signals, fixed schedules, or improper one-time pad discipline.
- **WHEN:** Broadcasting one-way formatted-number transmissions via speech synthesis, PSK, FSK, or Morse over high-frequency shortwave bands to foreign agents.
- **WHY:** Predictable schedules and signature interval tones enable external monitors to fingerprint active tasking channels and correlate broadcast timing with agent activity, while flawed one-time pad implementation breaks theoretical secrecy.
- **PROOF:** Shortwave monitoring groups including ENIGMA 2000 systematically detect and classify numbers stations by their distinctive interval signals, schedules, and frequencies, while one-time pad encryption remains theoretically unbreakable only "when applied correctly" (as exposed in prosecutions of the Cuban Five in 2001 and Russian Illegals Program in 2010). ([source](https://en.wikipedia.org/wiki/Numbers_station))

### `INTEL-015` — cryptography (`SCAR-S2` · `CRAFT` · `ENCYC`)
- **DON'T:** NEVER encrypt an operator-chosen session rotor setting twice consecutively (e.g., typing a 3-letter key twice as 6 characters) under the daily key.
- **WHEN:** Transmitting per-message random session indicators before switching electromechanical cipher rotors to the message-body setting.
- **WHY:** Encrypting the 3-letter session setting twice under identical daily settings creates deterministic cryptographic correlations between positions 1–4, 2–5, and 3–6, exposing day settings and internal wiring while operator-chosen indicators fall short of true randomness.
- **PROOF:** World War II German Enigma indicator procedure ("GTZ" doubled under day settings) solved by Poland in December 1932. ([source](https://en.wikipedia.org/wiki/Enigma_machine))

### `INTEL-017` — field_tradecraft (`SCAR-S2` · `CRAFT` · `ENCYC`)
- **DON'T:** NEVER execute a dead drop without pre-agreeing on both the cache location and signal in advance—and DO NOT assume during counter-surveillance that the signal is physically adjacent to the cache.
- **WHEN:** Asynchronous clandestine transfers between compartmentalized operatives who cannot communicate directly.
- **WHY:** Without pre-agreed location and signal protocols, uninformed operatives risk exposure searching or revisiting the cache; conversely, sweeping only the cache perimeter misses decoupled signals placed away from the drop site.
- **PROOF:** Espionage dead-letter-box tradecraft separating pre-arranged signal sites from drop caches. ([source](https://en.wikipedia.org/wiki/Dead_drop))

## Tier A — Empirical Failure Modes & Postmortems (41)

### `INTEL-051` — ew_irs_antenna_phase_tradeoff (`DIAMOND-S3` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT scale secondary-transmitter antenna counts or IRS phase-shift elements arbitrarily without balancing channel feasibility rates.
- **WHEN:** Dimensioning multi-antenna cognitive emitters and IRS arrays under imperfect primary-user CSI while enforcing QoS and interference caps.
- **WHY:** Under CSI uncertainty, the number of transmit antennas at the secondary transmitter and phase shifts at the IRS directly govern a trade-off between minimum total transmit power and channel realization feasibility rate; uncalibrated sizing causes optimization infeasibility under interference limits.
- **PROOF:** Robust Beamforming Design for Intelligent Reflecting Surface Aided Cognitive Radio Systems with Imperfect Cascaded CSI (arXiv:2004.04595v4) ([source](http://arxiv.org/abs/2004.04595v4))

### `INTEL-057` — mobile_power_credential_length_leak (`DIAMOND-S3` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER assume masked mobile password entry hides credential length from co-resident unprivileged code
- **WHEN:** Entering passwords or authentication secrets on smartphones without power side-channel mitigations
- **WHY:** Unprivileged power consumption traces capture real-time device power fluctuations during authentication input, enabling practical side-channel attacks that guess password lengths and reduce credential search space.
- **PROOF:** A Study on Power Side Channels on Mobile Devices (arXiv:1512.07972v1) ([source](http://arxiv.org/abs/1512.07972v1))

### `INTEL-058` — mobile_power_geolocation_leak (`DIAMOND-S3` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT treat revoking OS location permissions as sufficient to block geo-location inference on smartphones
- **WHEN:** Operating smartphones in location-sensitive environments where unprivileged apps can read power traces
- **WHY:** Unprivileged power consumption traces on mobile devices leak operational and environmental state, enabling practical power side-channel attacks that estimate user geo-locations without querying privileged GPS or location APIs.
- **PROOF:** A Study on Power Side Channels on Mobile Devices (arXiv:1512.07972v1) ([source](http://arxiv.org/abs/1512.07972v1))

### `INTEL-091` — crypto_payment_refund_hijack (`DIAMOND-S3` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER deploy or rely on standard BIP70 Bitcoin Payment Protocol flows without explicit cryptographic authentication of the customer refund address.
- **WHEN:** When processing Bitcoin merchant payments or auditing wallet and payment-processor implementations built on the BIP70 standard.
- **WHY:** Standard BIP70 omits authentication and secrecy guarantees for the refund address field inside payment requests, allowing an adversary to substitute an attacker-controlled refund address without giving the merchant publicly verifiable evidence of the legitimate payee, enabling refund-redirection attacks.
- **PROOF:** Formal Modelling and Security Analysis of Bitcoin's Payment Protocol (2021) formally verified that BIP70 violates refund address authentication and secrecy security goals, confirming vulnerability to refund attacks. ([source](http://arxiv.org/abs/2103.08436v1))

### `INTEL-096` — composable_leakage_bounds (`DIAMOND-S3` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER apply an additive composition rule uniformly across both sequential and parallel side-channel leakage steps in interactive protocols
- **WHEN:** Bounding distinguishing advantage across multi-step interactive cryptographic systems with transcript and physical leakage traces
- **WHY:** Sequential morphism defects accumulate additively along composed continuations, whereas parallel composition obeys a product-TV bound; conflating the two composition laws misstates the total distinguishing advantage across transcripts and side-channel traces
- **PROOF:** Observer-Quotient Security: Composable Leakage Bounds for Hidden State Continuations — real/ideal emulation theorem establishes additive sequential morphism defects versus a product-TV bound for parallel defects ([source](http://arxiv.org/abs/2607.03610v1))

### `INTEL-097` — adaptive_side_channel_observers (`DIAMOND-S3` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT claim composable observer-quotient security against adaptive observers using only non-adaptive emulation bounds without an explicit wrapper construction
- **WHEN:** Evaluating interactive protocols with session identifiers, adaptive schedulers, and oracle forwarding under nonuniform environments
- **WHY:** An adaptive observer can select subsequent leakage probes or scheduling choices conditioned on prior transcript and side-channel observations, bypassing static-observer simulator guarantees unless an explicit wrapper absorbs adaptive choice
- **PROOF:** Observer-Quotient Security: Composable Leakage Bounds for Hidden State Continuations — proves adaptive observer choice must be absorbed by an explicit wrapper construction in observer-indexed experiments ([source](http://arxiv.org/abs/2607.03610v1))

### `INTEL-103` — smc_secure_sum_topology (`DIAMOND-S3` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER execute multi-party secure sum computation with unsegmented inputs and a fixed party neighbor order across protocol rounds
- **WHEN:** Computing aggregate sums over private inputs across multiple semi-honest participants in ring or neighbor-passing SMC protocols
- **WHY:** Passing unsegmented private inputs through a static neighbor arrangement lets semi-honest neighboring parties correlate intermediate sums across rounds and infer another participant's private data value
- **PROOF:** Changing Neighbors k Secure Sum Protocol for Secure Multi Party Computation — requires breaking each input into segments and changing neighbor arrangement every round for zero leakage against semi-honest parties ([source](http://arxiv.org/abs/1002.2409v1))

### `INTEL-106` — quantum_leakage_budget_accounting (`DIAMOND-S3` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER budget the leakage parameter ell independently per device window instead of sharing one total leakage budget across preprocessing and execution windows
- **WHEN:** Parameterizing device-independent OT for security parameter lambda under adaptive bidirectional quantum leakage between laboratories
- **WHY:** Allocating ell separately per window multiplies cumulative bidirectional leakage across preprocessing and protocol windows beyond what the Theta(ell + log^2 lambda) coordinate error-correction and Fourier bounds can absorb
- **PROOF:** Robust and leakage-resilient device-independent oblivious transfer in MiniQCrypt — explicitly specifies that the prescribed total leakage budget ell is shared across all device windows including preprocessing ([source](http://arxiv.org/abs/2610.01421v3))

### `INTEL-120` — analysis_of_competing_hypotheses (`DIAMOND-S3` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER rank competing intelligence hypotheses by tallying supporting facts instead of building an Analysis of Competing Hypotheses (ACH) matrix to eliminate theories with inconsistencies.
- **WHEN:** When evaluating multiple plausible explanations for ambiguous intelligence where individual clues seem to fit your preferred story.
- **WHY:** Confirming evidence is analytically weak because the same fact is usually consistent with multiple hypotheses; only disconfirming evidence eliminates false theories, so the surviving judgment must be the one with the fewest inconsistencies, not the most confirmations.
- **PROOF:** Stephen Petro explaining Richards Heuer's 1970s CIA Analysis of Competing Hypotheses (ACH) matrix method (hypotheses across top, evidence down side marked consistent, inconsistent, or N/A). ([source](https://www.youtube.com/watch?v=NMElghTG_kI))

### `INTEL-122` — intelligence_information_paradox (`DIAMOND-S3` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER keep gathering additional variables or intelligence reports once you hold the minimum data needed for a judgment, expecting extra volume to fix accuracy rather than inflate overconfidence.
- **WHEN:** When analysts or decision-makers already possess minimum decision-grade data on a complex target and demand more reporting to 'be sure' before concluding.
- **WHY:** Beyond ~5 key variables, added data fails to improve accuracy while driving steep overconfidence because a flawed interpretive framework simply filters every new report to reinforce itself—producing catastrophically wrong, high-confidence failures like the 2003 Iraq WMD estimate.
- **PROOF:** Stephen Petro citing Richards Heuer's 'information paradox' study of 8 experienced horse-race handicappers (calibrated at 5 variables, overconfident with flat accuracy at 40 variables) and the 2003 Iraq WMD assessment. ([source](https://www.youtube.com/watch?v=NMElghTG_kI))

### `INTEL-046` — osint_query_suggestion_forensics (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT audit person-related search query suggestions using standard full-text bias metrics that ignore brief user perception.
- **WHEN:** Monitoring or auditing search engine autocomplete query suggestions for systematic topical bias on named individuals.
- **WHY:** Query suggestions are sparse, lack surrounding contextual metadata, and are perceived briefly and subliminally by users; standard document bias pipelines miss systematic topical skew unless enhanced with perception-aware metrics aligned with what users actually discern.
- **PROOF:** Perception-Aware Bias Detection for Query Suggestions (arXiv:2601.03730v1, extending Bonart et al. 2019a) ([source](http://arxiv.org/abs/2601.03730v1))

### `INTEL-052` — osint_nlp_latent_coref_bias (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER assume a coreference-resolution or entity-linking pipeline is free of gender bias merely because explicit gender words are absent.
- **WHEN:** Validating debiased NLP coreference models for downstream OSINT text extraction where test cases contain no explicit gendered terms.
- **WHY:** Debiasing methods alter embedding-space properties without eliminating second-order associations, allowing latent gender-induced bias to persist in downstream coreference resolution even when explicit gender words are completely absent from the test cases (as exposed by SoWinoBias).
- **PROOF:** Second Order WinoBias (SoWinoBias) Test Set for Latent Gender Bias Detection in Coreference Resolution (arXiv:2109.14047v1) ([source](http://arxiv.org/abs/2109.14047v1))

### `INTEL-053` — opsec_blind_graph_deanonymization (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER rely on removing explicit PII, perturbing attributes, and withholding seed mappings to protect social-network data from re-identification.
- **WHEN:** Publishing or exchanging perturbed relational social-network datasets while assuming adversaries lack prior seed knowledge.
- **WHY:** Blind structure-based attacks require no prior seed knowledge by combining multi-hop neighborhood information with enhanced machine-learning optimization, remaining robust to data perturbation and outperforming prior de-anonymization methods by up to 10x.
- **PROOF:** Blind De-anonymization Attacks using Social Networks (arXiv:1801.05534v1) ([source](http://arxiv.org/abs/1801.05534v1))

### `INTEL-054` — osint_video_ideology_attribution (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT restrict political-ideology or bias classifiers for video news channels to subtitles, text sentiment, and channel metadata alone.
- **WHEN:** Classifying left-center-right political leaning of news media YouTube channels across multi-hour broadcast video corpora.
- **WHY:** Text-and-metadata-only pipelines discard acoustic information carried in the broadcast audio track; incorporating acoustic signals into a multimodal deep-learning architecture improves channel political-ideology detection by more than 6% absolute accuracy over text and metadata alone across 1,000+ crawled hours.
- **PROOF:** Predicting the Leading Political Ideology of YouTube Channels Using Acoustic, Textual, and Metadata Information (arXiv:1910.08948v1) ([source](http://arxiv.org/abs/1910.08948v1))

### `INTEL-055` — mobile_power_app_fingerprinting (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER assume Android app sandboxing prevents unprivileged processes from identifying active sensitive apps
- **WHEN:** Deploying or operating sensitive mobile apps on Android smartphones alongside untrusted unprivileged apps
- **WHY:** Unprivileged power consumption traces accessible on Android smartphones leak distinct workload power profiles, enabling real-world side-channel attacks that identify which applications are running without privileged OS inspection.
- **PROOF:** A Study on Power Side Channels on Mobile Devices (arXiv:1512.07972v1) ([source](http://arxiv.org/abs/1512.07972v1))

### `INTEL-056` — mobile_power_ui_inference (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT rely solely on Android UI and screen-access restrictions to conceal sensitive interface states
- **WHEN:** Presenting sensitive UI screens or workflows on smartphones where unprivileged power telemetry is readable
- **WHY:** Power consumption traces collected without elevated privileges expose distinguishable rendering and interaction signatures, allowing an attacker to infer sensitive UIs on mobile devices despite UI isolation boundaries.
- **PROOF:** A Study on Power Side Channels on Mobile Devices (arXiv:1512.07972v1) ([source](http://arxiv.org/abs/1512.07972v1))

### `INTEL-086` — p2p_osint_single_swarm_blindspot (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT evaluate raw BitTorrent tracker IP hits from a single torrent without cross-swarm co-download clustering and anonymization-status enrichment.
- **WHEN:** During P2P OSINT investigations profiling suspicious downloaders across noisy public torrent tracker datasets.
- **WHY:** Raw single-torrent IP logs cannot distinguish masked VPN or privacy-tool endpoints from direct residential peers or reveal behavioral patterns; omitting multi-step enrichment (geolocation, anonymization status, external risk flags) and cross-torrent peer-clustering misses the co-download structure that separates incidental traffic from targeted behavioral profiles.
- **PROOF:** Breadcrumbs in the Digital Forest: Tracing Criminals through Torrent Metadata with OSINT (2026) demonstrated that a five-step OSINT pipeline over 206 torrents (>60,000 unique IPs) was required to extract peer-clustering and privacy-tool signals from noisy tracker metadata. ([source](http://arxiv.org/abs/2601.01492v1))

### `INTEL-087` — ip_geolocation_ipv4_router_penalty (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER apply a commercial IP geolocation provider's headline IPv4 accuracy score to IPv4 router infrastructure addresses.
- **WHEN:** When geolocating intermediate network hops, traceroute targets, or IPv4 router interfaces during infrastructure mapping or OSINT attribution.
- **WHY:** Geoprovider consistency degrades sharply and unevenly on IPv4 router subsets compared to general endpoints; in six months of RIPE Atlas latency checks, MaxMind's consistency on IPv4 router addresses fell 10.7 percentage points below its general-case performance (versus a 1.6 percentage-point drop for IPinfo), producing false geographic attribution on core routing hops.
- **PROOF:** RIPE Atlas Measurements and Geolocation Providers: A Longitudinal Consistency Evaluation (2026) found MaxMind consistency dropped 10.7 percentage points on IPv4 router addresses while IPinfo dropped only 1.6 percentage points. ([source](http://arxiv.org/abs/2610.27318v1))

### `INTEL-088` — ip_geolocation_ipv6_router_inversion (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT extrapolate IPv4 router-versus-endpoint geolocation error patterns or provider rankings to IPv6 address attribution.
- **WHEN:** When geolocating IPv6 targets or selecting a geolocation database for dual-stack OSINT and fraud-detection pipelines.
- **WHY:** Provider consistency diverges much more widely on IPv6 (IPinfo leads the next-best provider, DB-IP, by 11.5 percentage points on IPv6 versus 5.4 percentage points on IPv4), and the router degradation pattern completely inverts—all evaluated geoproviders geolocate IPv6 routers more consistently than IPv6 non-router addresses.
- **PROOF:** RIPE Atlas Measurements and Geolocation Providers: A Longitudinal Consistency Evaluation (2026) measured an 11.5 percentage-point IPv6 lead for IPinfo over DB-IP (vs. 5.4 pp on IPv4) and observed IPv6 routers geolocated more consistently than non-routers across all providers. ([source](http://arxiv.org/abs/2610.27318v1))

### `INTEL-089` — geolocation_longitudinal_target_bias (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER interpret daily fluctuations in unstratified longitudinal geolocation validation metrics as genuine provider database updates or regressions.
- **WHEN:** When auditing or comparing IP geolocation providers over time using opportunistic active-measurement probes like RIPE Atlas.
- **WHY:** Across six months of RIPE Atlas latency measurements, actual provider consistency remained largely stable over time; apparent day-to-day swings in consistency scores were predominantly caused by daily changes in the mix of measured target IPs (such as router vs. non-router ratios), confounding unstratified quality comparisons.
- **PROOF:** RIPE Atlas Measurements and Geolocation Providers: A Longitudinal Consistency Evaluation (2026) showed over six months of data that longitudinal consistency fluctuations largely tracked daily changes in the RIPE Atlas target mix rather than underlying provider instability. ([source](http://arxiv.org/abs/2610.27318v1))

### `INTEL-090` — vuln_triage_fuzzer_severity (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER deprioritize or ignore fuzzer-exposed kernel bugs as unexploitable solely because the initial crash report shows a low-risk impact.
- **WHEN:** When triaging continuous-fuzzing Linux kernel bug feeds (such as syzbot) for vulnerability intelligence, patch prioritization, or threat modeling.
- **WHY:** Continuous fuzzers emit proof-of-concept reproducers without automated exploitability escalation analysis, masking underlying memory-corruption primitives; failing to analyze deeper impacts delays patches and downstream propagation on bugs that actually permit control-flow hijack or arbitrary memory write.
- **PROOF:** SyzScope: Revealing High-Risk Security Impacts of Fuzzer-Exposed Bugs in Linux kernel (2021) analyzed over 1,000 seemingly low-risk syzbot bugs and uncovered high-risk impacts (control-flow hijack and arbitrary memory write) in 183 of them (>15%), including bugs without patches. ([source](http://arxiv.org/abs/2111.06002v1))

### `INTEL-093` — key_derivation_single_factor_limit (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER rely solely on password-based key derivation functions (PBKDFs) for client-side data encryption when MFA tokens are available, nor bind rigid multi-factor KDFs without threshold recovery.
- **WHEN:** When designing client-side cryptographic storage or zero-knowledge key management for users with TOTP, HOTP, or hardware authentication tokens.
- **WHY:** Standard PBKDFs exclude second-factor entropy from the derived key—leaving exfiltrated ciphertexts bounded only by password strength despite MFA login checks—while naive multi-factor key binding without threshold reconstitution permanently locks users out of client-side keys if any single authentication factor is lost.
- **PROOF:** Multi-Factor Key Derivation Function (MFKDF) for Fast, Flexible, Secure, & Practical Key Management (2022) demonstrated that incorporating TOTP/HOTP/hardware tokens plus threshold MFKDF recovery delivers exponential security gains over PBKDFs with under 12 ms browser overhead. ([source](http://arxiv.org/abs/2208.05586v3))

### `INTEL-094` — mpc_colocation_tee_isolation (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER colocate actively-secure multi-party computation (MPC) parties inside a single datacenter for horizontal throughput without hardware TEE isolation.
- **WHEN:** When scaling privacy-preserving analytics (such as DualEx 2PC) over billions of personal mobility, financial, or health records.
- **WHY:** Non-colocated MPC degrades horizontally at population scale (billions of daily records), yet moving MPC parties onto shared datacenter infrastructure without Trusted Execution Environments (TEEs) and server-aided isolation breaks the non-collusion separation between parties and weakens the active-security threat model.
- **PROOF:** CoVault: Secure, Scalable Analytics of Personal Data (2022) showed that combining server-aided MPC with TEEs was required to colocate DualEx 2PC parties in one datacenter without weakening security while scaling to 80M people (~11.85B records/day). ([source](http://arxiv.org/abs/2208.03784v4))

### `INTEL-098` — side_channel_refinement_floors (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER assume finite-state side-channel refinement drives distinguishing advantage to zero without bounding the residual floor and per-step approximation defects
- **WHEN:** Auditing timing, cache, power, EM, or profiled side-channel leakage on finite-state or LTI implementations via sensor or quotient refinement
- **WHY:** Even when dissipativity or PL-type contraction reduces observer distinguishability, five per-step kernel/post-processing/simulator defects and an irreducible ISS residual floor rho_T(E Z_T) keep distinguishing advantage strictly nonzero
- **PROOF:** Observer-Quotient Security: Composable Leakage Bounds for Hidden State Continuations — advantage bound explicitly retains delta_obs,t, delta_K,t, delta_post,t, delta_sim,t, eta_t, and residual floor rho_T(E Z_T) ([source](http://arxiv.org/abs/2607.03610v1))

### `INTEL-100` — llm_agent_planning_isolation (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER interleave LLM planning phases with runtime outputs or inputs from untrusted third-party apps when formulating execution steps
- **WHEN:** Building LLM-integrated app orchestrators that invoke third-party tools or apps to answer user queries in adversarial environments
- **WHY:** Interleaving planning with untrusted app outputs lets indirect prompt injections or malicious app responses poison subsequent planner decisions, violating planning integrity before execution barriers can intervene
- **PROOF:** ACE: A Security Architecture for LLM-Integrated App Systems — demonstrates planning-integrity attacks against interleaved architectures and decouples trusted abstract planning from concrete app mapping ([source](http://arxiv.org/abs/2504.20984v3))

### `INTEL-101` — llm_app_isolation_bypass (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT rely solely on per-app execution sandboxes like IsolateGPT without static information-flow verification over a structured abstract plan
- **WHEN:** Hardening tool-using LLM systems against malicious apps and indirect prompt injection benchmarks such as InjecAgent and Agent Security Bench
- **WHY:** Per-app isolation alone fails to constrain cross-step control and data dependencies; without static verification of user-specified information-flow policies on a structured plan generated from trusted data, malicious apps still cause availability breakdowns and integrity failures
- **PROOF:** ACE: A Security Architecture for LLM-Integrated App Systems — breaks IsolateGPT with new planning-integrity, execution-integrity, and availability attacks mitigated only by ACE static plan verification ([source](http://arxiv.org/abs/2504.20984v3))

### `INTEL-102` — agent_runtime_capability_barriers (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER invoke concrete third-party apps at runtime without enforcing data and capability barriers pinned to a pre-verified abstract plan
- **WHEN:** Mapping a trusted abstract LLM execution plan onto installed concrete apps that hold differing data access and side-effect privileges
- **WHY:** Without runtime data and capability barriers tied to the verified abstract plan, a compromised or malicious concrete app can escalate capabilities or exfiltrate private context passed across app boundaries during execution
- **PROOF:** ACE: A Security Architecture for LLM-Integrated App Systems — ACE enforces runtime data and capability barriers between apps to keep execution faithful to the trusted abstract plan ([source](http://arxiv.org/abs/2504.20984v3))

### `INTEL-104` — device_independent_non_iid_devices (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT assume untrusted quantum devices are independent and identically distributed (i.i.d.) or unentangled across runs in device-independent protocols
- **WHEN:** Designing device-independent oblivious transfer or bit commitment over MiniQCrypt with trusted classical computation and untrusted quantum hardware
- **WHY:** Untrusted quantum devices can maintain arbitrary cross-round entanglement and execute coordinated joint measurements, invalidating i.i.d.-dependent security proofs unless selector-aware non-i.i.d. repetition bounds (such as Kundu and Tan 2023) and trusted classical post-processing are enforced
- **PROOF:** Robust and leakage-resilient device-independent oblivious transfer in MiniQCrypt — models untrusted quantum devices sharing arbitrary entanglement and performing joint measurements without i.i.d. assumptions ([source](http://arxiv.org/abs/2610.01421v3))

### `INTEL-105` — quantum_device_window_isolation (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER reuse a single-use quantum device window or exceed three single-use device windows across preprocessing and one-bit device-independent oblivious transfer
- **WHEN:** Instantiating simulation-based device-independent OT tolerating constant-rate honest faults and adaptive bidirectional quantum leakage
- **WHY:** Reusing device windows or stretching execution across additional windows lets entangled untrusted devices correlate measurements across calls and breaks the sequential simulator construction over the Theta(ell + log^2 lambda) coordinate budget
- **PROOF:** Robust and leakage-resilient device-independent oblivious transfer in MiniQCrypt — limits one complete 1-bit OT to Theta(ell + log^2 lambda) coordinates across at most three single-use device windows including preprocessing ([source](http://arxiv.org/abs/2610.01421v3))

### `INTEL-107` — di_ot_sender_security_components (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT omit global audits, code-based choice masking, field-symbol error correction, or short selectors in leakage-resilient device-independent OT
- **WHEN:** Constructing post-quantum MiniQCrypt device-independent OT resilient to constant-rate honest faults and bidirectional inter-lab quantum leakage
- **WHY:** Dropping any of these four components invalidates the global Fourier analysis and selector-aware Magic Square repetition bound, allowing leaked correlations or unmasked choices to break sender security or completeness
- **PROOF:** Robust and leakage-resilient device-independent oblivious transfer in MiniQCrypt — sender security relies on combining short selectors, code-based choice masking, global audit, and field-symbol error correction via global Fourier analysis ([source](http://arxiv.org/abs/2610.01421v3))

### `INTEL-108` — di_mpc_composition_boundaries (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER assume MiniQCrypt OT-compiled device-independent MPC provides adaptive-corruption security, abort-free delivery, or unbounded-call composition
- **WHEN:** Compiling general multi-party classical functionalities from device-independent oblivious transfer in the MiniQCrypt model
- **WHY:** The compiler guarantees security with abort only for a fixed number of parties under static corruption of proper subsets, and fails whenever a dynamically reached OT call violates the device window or shared leakage budget constraints
- **PROOF:** Robust and leakage-resilient device-independent oblivious transfer in MiniQCrypt — completeness yields DI secure computation with abort for a fixed party count against static corruption of a proper subset only while each reached OT satisfies device and budget conditions ([source](http://arxiv.org/abs/2610.01421v3))

### `INTEL-109` — leakage_invariant_commitment_extraction (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT implement a device-independent bit-commitment extractor that modifies quantum device execution or alters physical leakage traces
- **WHEN:** Proving simulation-based security for device-independent bit commitment and coin tossing with abort under bidirectional quantum leakage
- **WHY:** Any extractor that perturbs quantum device execution changes the adaptive bidirectional leakage distribution seen by the adversary, breaking simulator indistinguishability; extraction must act purely by shifting a classical code coset
- **PROOF:** Robust and leakage-resilient device-independent oblivious transfer in MiniQCrypt — commitment extractor shifts a classical code coset while leaving device execution and its leakage unchanged ([source](http://arxiv.org/abs/2610.01421v3))

### `INTEL-116` — clearance_reinvestigation_polygraph (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER assume a 5-year security reinvestigation polygraph exempts lifestyle conduct or that an examiner's 'everybody does it, just tell me to get past it' prompt grants safe harbor.
- **WHEN:** During a 5-year CIA reinvestigation polygraph after the standard pre-hire and 3-year lifestyle question blocks are dropped and the examiner asks if anything important was left out.
- **WHY:** Examiners deliberately replace dropped lifestyle checklists with an open-ended catch-all and feigned empathy ('just so we can get past it') to surface disqualifying leverage; any admission triggers immediate badge revocation and removal from headquarters.
- **PROOF:** John Kiriakou on Dalton Fischer Podcast recounting how a 25-year CIA polygrapher used an open-ended closing question and fake normalization ('everybody does it') during a 5-year reinvestigation to elicit a janitor's bestiality admission, resulting in immediate badge confiscation. ([source](https://www.youtube.com/watch?v=FN_F1CSvqac))

### `INTEL-117` — intelligence_mirror_imaging (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER forecast an adversary's or foreign government's decision by reasoning 'if I were them, I would...' or projecting your own economic cost-benefit framework onto their leadership.
- **WHEN:** When estimating whether a foreign regime or competitor will take a high-cost strategic action, even when their public platform signals intent (e.g., the BJP campaigning openly on nuclear assertiveness).
- **WHY:** Analysts assumed US economic sanctions would deter India's BJP government, missing that Hindu nationalist pride and prestige outweighed economic logic; projecting your own values blindsides you to the adversary's actual incentives.
- **PROOF:** Stephen Petro breaking down Richards Heuer's 'Psychology of Intelligence Analysis' and Admiral David Jeremiah's postmortem of the May 1998 Indian nuclear tests in the Rajasthan desert. ([source](https://www.youtube.com/watch?v=NMElghTG_kI))

### `INTEL-118` — intelligence_collection_triage (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER let a high-level strategic assumption (such as 'sanctions will deter them') put intelligence analysts off alert so raw imagery and collection sit unexamined before an event.
- **WHEN:** When technical collection assets (such as overhead satellite imagery) are active over a target whose behavior your strategic consensus deems unlikely.
- **WHY:** Prior disbelief suppresses collection review and alert posture, causing unambiguous tactical warning signs—such as test-site preparations captured 6 hours before five nuclear detonations—to sit unanalyzed until the crisis hits.
- **PROOF:** Stephen Petro citing Admiral David Jeremiah's postmortem on the May 1998 Indian nuclear tests, where a US spy satellite photographed test preparations 6 hours before detonation but imagery went unexamined. ([source](https://www.youtube.com/watch?v=NMElghTG_kI))

### `INTEL-119` — intelligence_hypothesis_falsification (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER lock onto the first plausible hypothesis (satisficing) and test it only with confirming examples without writing down the exact observable evidence that would force you to change your mind.
- **WHEN:** When diagnosing an ambiguous political or operational situation where an established mental model (e.g., 'regimes with loyal militaries do not fall to uprisings') seems reasonable.
- **WHY:** Hunting only for confirming patterns misses falsifying ground truth—just as analysts ignored mosque organizing, bazaar merchant funding, and oil-sector strikes before the Shah fell, and subjects testing 8-10-14 miss that 'any ascending numbers' (3-5-7) fits.
- **PROOF:** Stephen Petro reviewing Richards Heuer's 'Psychology of Intelligence Analysis' on the 1978 CIA assessment that Iran was 'not in a revolutionary or even a pre-revolutionary situation' and the 2-4-6 sequence experiment (testing 8-10-14 instead of 3-5-7). ([source](https://www.youtube.com/watch?v=NMElghTG_kI))

### `INTEL-121` — intelligence_vividness_bias (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER allow a senior commander's vivid narrative or dramatic anecdote to override statistical base rates and quantitative signals intelligence such as a 200% logistics traffic surge.
- **WHEN:** When a compelling first-hand briefing or salient narrative frames how analysts interpret incoming SIGINT, captured documents, and troop-buildup metrics.
- **WHY:** Vivid stories cognitively overpower abstract statistics, leading analysts to explain away a 200% truck-traffic increase on the Ho Chi Minh Trail, captured countrywide offensive plans, and mass troop buildups right up until simultaneous attacks hit over 100 cities.
- **PROOF:** Stephen Petro citing Richards Heuer's 'vividness criterion' on General Westmoreland's late-1967 Vietnam briefing preceding the Jan 30, 1968 Tet Offensive across 100+ cities, plus higher smoking rates among psychiatrists/dermatologists vs. radiologists/oncologists. ([source](https://www.youtube.com/watch?v=NMElghTG_kI))

### `INTEL-111` — polygraph_physiological_regulation (`SCAR-S2` · `CRAFT` · `PRIMARY`)
- **DON'T:** DO NOT mentally simulate or ponder disturbing polygraph questions (such as imagining what killing someone feels like) instead of staring at a fixed speck on the wall and answering strictly 'yes' or 'no'.
- **WHEN:** When wired to a CIA security-clearance polygraph (for ~20 minutes) in a bare white observation room and asked emotionally jarring yes/no questions.
- **WHY:** The polygraph cannot read thoughts and only measures heart rate, respiration, and fingertip sweating; visualizing disturbing scenarios triggers involuntary autonomic spikes that register as deception reactions.
- **PROOF:** John Kiriakou on Dalton Fischer Podcast recounting CIA psychiatrist Dr. Jerry Post's pre-polygraph guidance for the white-room exam wired with blood-pressure cuff, fingertip sweat electrodes, breathing belt, and ankle sensors. ([source](https://www.youtube.com/watch?v=FN_F1CSvqac))

### `INTEL-028` — counterintelligence_mole_hunt (`SCAR-S2` · `SPEC` · `ENCYC`)
- **DON'T:** NEVER assume classified strategic weapons R&D or allied intelligence services are secure against deep penetration without sustained SIGINT monitoring.
- **WHEN:** Protecting foundational defense R&D (e.g., nuclear weapons programs) and senior diplomatic/intelligence corps where ideological or covert foreign networks bypass standard physical screening.
- **WHY:** Deep-cover ideological networks evade routine vetting inside trusted institutions, leaving long-horizon interception and decryption of adversary traffic as the primary mechanism exposing their existence.
- **PROOF:** Over 37 years (1943–1980), the Venona project decrypted ~3,000 Soviet messages that uncovered both the Cambridge Five espionage ring in the United Kingdom and Soviet penetration of the US Manhattan Project (Project Enormous) aiding the Soviet atomic bomb project. ([source](https://en.wikipedia.org/wiki/Venona_project))

### `INTEL-032` — institutional_oversight (`SCAR-S2` · `SPEC` · `ENCYC`)
- **DON'T:** NEVER grant a counterintelligence chief unchecked, multi-decade authority to wage internal mole hunts anchored on a single defector's narrative and uncritical executive backing.
- **WHEN:** Handling conflicting high-level adversary defectors inside an intelligence agency without independent counterintelligence review.
- **WHY:** Uncritical reliance on one defector's mole claim (Golitsyn) shielded by six directors' trust enabled a two-decade internal hunt around defectors like Yuri Nosenko that became widely criticized as a destructive witch hunt.
- **PROOF:** CIA Counterintelligence Staff tenure of James Jesus Angleton (1954–1975) and the Anatoliy Golitsyn / Yuri Nosenko defector controversy. ([source](https://en.wikipedia.org/wiki/James_Jesus_Angleton))

### `INTEL-035` — kompromat_and_black_pr (`SCAR-S2` · `SPEC` · `ENCYC`)
- **DON'T:** NEVER assume leaked kompromat is authentic intelligence—or assume blackmailers seek monetary payout rather than political or operational leverage.
- **WHEN:** Assessing damaging disclosures ("dark PR" or "black PR") aimed at politicians, businesspeople, or public figures via PR officials or security leaks.
- **WHY:** Kompromat is routinely outright forged (or selectively obtained from intelligence agencies) and is primarily deployed to exert coercive influence or discredit targets in smear campaigns rather than for financial extortion.
- **PROOF:** Soviet and post-Soviet "dark PR" / kompromat operational history. ([source](https://en.wikipedia.org/wiki/Kompromat))

## Tier B — Behavioral, Cognitive & Social Mechanics (9)

### `INTEL-037` — cognitive_analysis (`DIAMOND-S3` · `SPEC` · `ENCYC`)
- **DON'T:** NEVER expect exposing opposing analysts or decision-makers to the exact same body of ambiguous evidence to resolve a dispute.
- **WHEN:** Emotionally charged issues, desired strategic outcomes, or deeply entrenched analytical beliefs where evidence permits multiple interpretations.
- **WHY:** Biased search, selective exposure, and biased interpretation let each side assimilate ambiguous evidence as support for prior beliefs, driving attitude polarization into more extreme disagreement.
- **PROOF:** Psychological research on confirmation bias, selective exposure, and attitude polarization. ([source](https://en.wikipedia.org/wiki/Confirmation_bias))

### `INTEL-038` — cognitive_analysis (`DIAMOND-S3` · `SPEC` · `ENCYC`)
- **DON'T:** NEVER assume that proving the original supporting evidence false will cause analysts or stakeholders to abandon the resulting conclusion.
- **WHEN:** Post-hoc intelligence corrections or policy reviews after foundational reporting is retracted or invalidated.
- **WHY:** Biased memory recall and congeniality bias sustain belief perseverance, leaving the conclusion entrenched long after its evidentiary basis has been falsified.
- **PROOF:** Empirical psychological studies on confirmation bias and belief perseverance. ([source](https://en.wikipedia.org/wiki/Confirmation_bias))

### `INTEL-112` — polygraph_interrogation_tactics (`SCAR-S2` · `CRAFT` · `PRIMARY`)
- **DON'T:** DO NOT panic, rationalize, or volunteer unasked admissions when a CIA polygrapher pauses to 'consult a boss' and claims your chart is reacting to a specific question.
- **WHEN:** During a polygraph break or post-test confrontation when the examiner accuses you of sweating or reacting to a routine topic such as credit card responsibility.
- **WHY:** Polygraphers deliberately deploy fabricated reaction claims ('throwing a turd') even when charts are clean to gauge composure and rattle candidates into nervous over-sharing or false confessions.
- **PROOF:** John Kiriakou on Dalton Fischer Podcast describing his first CIA polygraph where the examiner claimed he reacted to 'credit card usage' despite paying his balance in full monthly—later confirmed as a standard provocation tactic. ([source](https://www.youtube.com/watch?v=FN_F1CSvqac))

### `INTEL-115` — intelligence_assessment_interviews (`SCAR-S2` · `CRAFT` · `PRIMARY`)
- **DON'T:** DO NOT interpret zero facial feedback, ignored greetings, or abrupt cutoffs during CIA psychological and headquarters panel interviews as failure or try to fill the silence by over-explaining.
- **WHEN:** When questioned by silent, unreactive CIA assessment panels or multiple headquarters offices that withhold social cues and stop you from deliberating.
- **WHY:** Interviewers intentionally suppress feedback and cut off rehearsed pauses to observe your uncalibrated 'raw state'; rushing to chatter, justify answers, or improvise rapport distorts your baseline and hurts your evaluation.
- **PROOF:** John Kiriakou on Dalton Fischer Podcast describing his 15-minute Vienna panel (psychologist, psychiatrist, anthropologist) that cut him off mid-thought and four HQ interviews with zero feedback, which HR Director 'Bob' explained was meant to keep him in his 'raw state'. ([source](https://www.youtube.com/watch?v=FN_F1CSvqac))

### `INTEL-036` — analytical_presentation (`SCAR-S2` · `SPEC` · `ENCYC`)
- **DON'T:** DO NOT render unverified oral informant descriptions as polished computer-generated imagery (CGI) for diplomatic or public persuasion.
- **WHEN:** Briefing international bodies or policymakers on technical facilities or weapons systems known only through uncorroborated human testimony rather than physical inspection or imagery.
- **WHY:** Visualizing verbal claims as precision CGI creates an illusion of verified physical evidence and conceals benign dual-use explanations for the described equipment.
- **PROOF:** US Secretary of State Colin Powell's 2003 UN Security Council presentation displayed a computer-generated image of an alleged Iraqi mobile biological weapons lab derived from Curveball's fabricated testimony, depicting trucks later suggested as mobile production units for artillery balloons and disproven by the 2004 Iraq Survey Group. ([source](https://en.wikipedia.org/wiki/Curveball_%28informant%29))

### `INTEL-039` — cognitive_analysis (`SCAR-S2` · `SPEC` · `ENCYC`)
- **DON'T:** NEVER place unvetted, speculative, or single-source claims at the start of a sequential intelligence briefing or serialized reporting stream.
- **WHEN:** Sequential evaluation of evidence under limited human information-processing capacity.
- **WHY:** The irrational primacy effect disproportionately weights early-encountered items in a series, distorting interpretation of stronger contradictory evidence arriving later.
- **PROOF:** Psychological confirmation-bias research documenting the irrational primacy effect. ([source](https://en.wikipedia.org/wiki/Confirmation_bias))

### `INTEL-041` — information_warfare (`SCAR-S2` · `SPEC` · `ENCYC`)
- **DON'T:** NEVER restrict disinformation detection and counter-analysis strictly to fact-checking demonstrably false claims.
- **WHEN:** Analyzing coordinated state, military, or commercial influence campaigns targeting identity-driven controversies and culture wars.
- **WHY:** Adversarial campaigns deliberately weaponize truths, half-truths, and value judgments alongside falsehoods, bypassing binary false-claim filters while still achieving strategic deception.
- **PROOF:** Communications and strategic-deception scholarship on orchestrated adversarial media manipulation. ([source](https://en.wikipedia.org/wiki/Disinformation))

### `INTEL-042` — information_warfare (`SCAR-S2` · `SPEC` · `ENCYC`)
- **DON'T:** DO NOT dismiss inadvertent misinformation as benign noise outside adversarial threat models during fast-moving crises.
- **WHEN:** Public-harm or high-velocity news environments where unverified errors circulate organically.
- **WHY:** Orchestrated threat actors intentionally harvest and re-disseminate known inadvertent misinformation, converting accidental error into active disinformation.
- **PROOF:** Information-operations scholarship distinguishing inadvertent misinformation from purposeful disinformation. ([source](https://en.wikipedia.org/wiki/Disinformation))

### `INTEL-043` — intelligence_to_policy (`SCAR-S2` · `SPEC` · `ENCYC`)
- **DON'T:** NEVER deliver single-stream or policy-cherry-picked intelligence to national decision-makers stripped of multi-source analytical context.
- **WHEN:** Passing raw outputs from specialized collection technologies or selective analytical extracts directly to executive leadership during high-stakes policy debates.
- **WHY:** Omitting caveats and contradicting streams prevents leadership from weighing alternative hypotheses, concentrating institutional funding and action on one fragile conclusion.
- **PROOF:** Intelligence stovepiping in national policy structures—caused either by specialized collection security constraints or groups presenting only evidence supporting preferred conclusions—skews policy and resource allocation toward a single uncorroborated remedy. ([source](https://en.wikipedia.org/wiki/Stovepiping))
