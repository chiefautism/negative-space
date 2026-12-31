# Governance, Diplomacy & Institutions (`81` distilled walls · `22` Diamond S3)

> Emergency-power capture, kleptocracy, sovereign defaults & voting traps  
> Pillar: [Strategy, Game Theory & Institutions](README.md) · [Root](../../README.md)

## Tier S — Hard Laws, Proofs, Filings, Recalls, Exploits & Precedents (51)

### `GOV-042` — arrow_intransitive_all_cycle (`DIAMOND-S3` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER assume that dropping transitivity while preserving Arrow's remaining fairness axioms—even with voter indifference allowed—leaves partial global ranking structure intact
- **WHEN:** Designing ranked-choice aggregation rules allowing weak preferences (ties) that enforce Unanimity, Independence of Irrelevant Alternatives, and non-dictatorship without enforcing transitivity
- **WHY:** Joint satisfaction of Arrow's axioms other than transitivity under weak preferences forces an aggregation containing an intransitive preference cycle that spans every single available alternative, completely precluding any global ranking information.
- **PROOF:** "Arrow's Impossibility Theorem as a Generalisation of Condorcet's Paradox" — generalization of D'Antoni's construction to weak preferences proving non-transitive Arrovian aggregations contain an all-alternative preference cycle ([source](http://arxiv.org/abs/2510.09076v3))

### `GOV-043` — hyperplane_arrangement_dictatorship (`DIAMOND-S3` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER attempt to construct a non-dictatorial, half-space-sign-compatible aggregation rule over chambers of an indecomposable real central hyperplane arrangement
- **WHEN:** Aggregating m >= 2 agents' chamber positions over any indecomposable real central arrangement A with |A| >= 3 hyperplanes (including standard braid arrangements)
- **WHY:** Geometric indecomposability of the hyperplane arrangement constrains every map compatible with the half-space sign maps epsilon_H^+/- to collapse identically into a projection onto one component, mathematically forcing dictatorship.
- **PROOF:** "Chambers of Arrangements of Hyperplanes and Arrow's Impossibility Theorem" — Theorem proving that for |A| >= 3 and m >= 2, a real central hyperplane arrangement A is indecomposable if and only if every admissible map Ch^m -> Ch is a projection to a single component ([source](http://arxiv.org/abs/math/0608591v2))

### `GOV-044` — infinite_electorate_uncomputability (`DIAMOND-S3` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER rely on infinite-electorate Possibility Theorem constructions to implement algorithmic or automated non-dictatorial social welfare functions
- **WHEN:** Building software or formal algorithmic voting mechanisms that invoke infinite-voter sets to bypass Arrow's finite-voter dictatorship result
- **WHY:** Even though non-dictatorial Arrovian social welfare functions exist set-theoretically for infinite electorates, Mihara proved that every voting system satisfying computability—even extended pairwise computability—is necessarily dictatorial, rendering non-dictatorial constructions uncomputable.
- **PROOF:** "Arrow's Impossibility Theorem: Computability in Social Choice Theory" — Mihara's computability results demonstrating that all computable and pairwise-computable social welfare functions satisfying Arrow's axioms remain dictatorial even over infinite voter sets ([source](http://arxiv.org/abs/2311.09789v1))

### `GOV-047` — stv_involvement_paradox (`DIAMOND-S3` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER assume Single Transferable Vote (STV) guarantees participation monotonicity where higher supporter turnout helps a winner or non-supporter turnout hurts a loser
- **WHEN:** Running multi-round ranked-choice elections under Single Transferable Vote (STV) in multi-member or single-winner political contests
- **WHY:** Under STV elimination and vote-transfer mechanics, additional ballots from a winner's own supporters can shift elimination order and turn that winner into a loser (positive involvement paradox), while extra ballots from a loser's non-supporters can make that loser win (negative involvement paradox), as observed in Scottish elections.
- **PROOF:** "Single Transferable Vote and Paradoxes of Negative and Positive Involvement" — worst-case STV involvement paradox analysis with documented real-world instances from political elections in Scotland ([source](http://arxiv.org/abs/2406.20045v2))

### `GOV-049` — distributed_arrovian_k_set_agreement (`DIAMOND-S3` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER expect dropping IIA and relaxing consensus to k-set agreement to make distributed preference aggregation solvable under crash faults.
- **WHEN:** Aggregating public preference rankings across distributed nodes subject to crash faults in synchronous or asynchronous systems when IIA is dropped and consensus is relaxed to k-set agreement.
- **WHY:** Even after discarding Independence of Irrelevant Alternatives (IIA) and weakening single-preference consensus to k-set agreement, crash faults still prevent distributed processes from coordinating compatible preference rankings, reproducing Arrovian impossibility in both synchronous and asynchronous models.
- **PROOF:** Distributed Agreement in the Arrovian Framework (2024): impossibility theorems for distributed k-set preference agreement without IIA under crash faults in synchronous and asynchronous systems. ([source](http://arxiv.org/abs/2409.04685v2))

### `GOV-050` — distributed_arrovian_approx_agreement (`DIAMOND-S3` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER assume epsilon-approximate preference agreement under Kendall tau or Spearman footrule metrics circumvents Arrovian impossibility in crash-prone distributed voting.
- **WHEN:** Distributed preference aggregation with crash faults (synchronous or asynchronous) where IIA is omitted and consensus is relaxed to epsilon-approximate agreement under Kendall tau, Spearman footrule, or any preference metric.
- **WHY:** Replacing exact preference consensus with metric proximity (even under extremely weak assumptions on Kendall tau or Spearman footrule distances) leaves nodes unable to guarantee bounded pairwise disagreement across crash-fault executions, triggering formal impossibility.
- **PROOF:** Distributed Agreement in the Arrovian Framework (2024): impossibility results for epsilon-approximate preference agreement under Kendall tau and Spearman footrule metrics under extremely weak assumptions. ([source](http://arxiv.org/abs/2409.04685v2))

### `GOV-052` — quantitative_arrow_near_transitivity (`DIAMOND-S3` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER deploy an IIA-preserving Generalized Social Welfare Function on 3 or more alternatives hoping rare non-transitivity avoids near-dictatorship or unanimity failure.
- **WHEN:** Designing a Generalized Social Welfare Function (GSWF) over k >= 3 alternatives that enforces IIA while allowing a small probability delta of non-transitive (cyclic) outcomes.
- **WHY:** By the tight quantitative Arrow theorem (combining Bonami-Beckner hypercontractivity and Borell's reverse hypercontractive inequality on the discrete cube), keeping non-transitivity probability at or below delta(epsilon) = C * epsilon^3 forces the GSWF to lie within epsilon distance of either a dictatorship or a Unanimity violation, collapsing egalitarian aggregation at cubic scaling.
- **PROOF:** A tight quantitative version of Arrow's impossibility theorem (2010): tight delta(epsilon) = C * epsilon^3 bound up to log factors via Bonami-Beckner and Borell reverse hypercontractivity on the discrete cube. ([source](http://arxiv.org/abs/1003.3956v1))

### `GOV-053` — icsid_award_enforcement (`DIAMOND-S3` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT petition a U.S. federal court to dismiss an ICSID arbitral award enforcement action by re-litigating whether the ICSID tribunal had jurisdiction under the underlying bilateral investment treaty.
- **WHEN:** Enforcing or opposing an ICSID arbitral award in U.S. federal court under 22 U.S.C. § 1650a(a) full-faith-and-credit mandates.
- **WHY:** Congress mandated full faith and credit for ICSID awards under 22 U.S.C. § 1650a(a), and binding D.C. Circuit precedent requires federal courts to defer to ICSID's own arbitrability determinations, foreclosing collateral jurisdictional dismissal motions by the sovereign respondent.
- **PROOF:** Tethyan Copper Company Pty Limited v. Islamic Republic of Pakistan, Case No. 1:19-cv-02424 (TNM) (D.D.C. Mar. 10, 2022): Pakistan's motion to dismiss enforcement of a $6 billion ICSID award under the 1998 Pakistan-Australia BIT for lack of ICSID jurisdiction was denied due to D.C. Circuit deference to ICSID arbitrability determinations. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `GOV-055` — fsia_interpleader_jurisdiction (`DIAMOND-S3` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT assume that a foreign sovereign's participation as a claimant to court-held interpleader funds allows competing claimants to maintain cross-complaints against the sovereign.
- **WHEN:** Competing private claimants file cross-claims against a foreign state in a U.S. interpleader action over funds deposited in the court's possession.
- **WHY:** Presence of the disputed res in the U.S. court's custody and the sovereign's claim to those interpleader funds do not automatically confer subject-matter or personal jurisdiction over affirmative cross-complaints against the foreign state, exposing the cross-complaint to complete dismissal under Fed.R.Civ.P. 12(b)(1), 12(b)(2), and 12(c).
- **PROOF:** Lord Day & Lord v. Socialist Republic of Vietnam, 134 F.Supp.2d 549 (S.D.N.Y. Mar. 27, 2001): Reinsurers (Swiss Re, AGF, GMA) filed a cross-complaint against Vietnam over court-held interpleader funds from a 1970 rice cargo loss, and Vietnam's Rule 12(b)(1), (b)(2), and (c) motion to dismiss was granted in its entirety. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `GOV-063` — nato_sofa_ftca_exclusivity (`DIAMOND-S3` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT sue a NATO ally directly under the FSIA for noncommercial torts committed by its visiting military servicemen on U.S. soil.
- **WHEN:** A civilian injured in the United States by foreign military personnel of a NATO sending state seeks tort damages in U.S. federal court.
- **WHY:** The North Atlantic Treaty Organization Status of Forces Agreement (NATO-SOFA, 4 U.S.T. 1792, TIAS No. 2846) supersedes FSIA jurisdiction for such torts and makes a suit against the United States under the Federal Tort Claims Act (28 U.S.C. § 2671 et seq.) the plaintiff's exclusive tort remedy, requiring jurisdictional dismissal of the foreign sovereign.
- **PROOF:** Moore v. The United Kingdom, 384 F.3d 1079 (9th Cir. Sept. 23, 2004): Following a Tacoma, Washington bar fight involving British military personnel, the Ninth Circuit affirmed dismissal of Moore's FSIA claim against the UK for lack of jurisdiction because NATO-SOFA makes an FTCA suit against the U.S. exclusive. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `GOV-064` — ftca_foreign_country_exception (`DIAMOND-S3` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER assume Federal Tort Claims Act suits arising from U.S. government negligence in Antarctica avoid the FTCA's "foreign country" exception simply because Antarctica has no sovereign government.
- **WHEN:** Bringing an FTCA wrongful-death or negligence action against the United States based on acts or omissions occurring in Antarctica.
- **WHY:** Because the United States is immune from suit absent unequivocal statutory consent, federal courts construe the FTCA's "foreign country" exception to bar claims arising in Antarctica despite its stateless status, triggering Rule 12 dismissal.
- **PROOF:** Smith v. United States, 953 F.2d 1116 (9th Cir. Dec. 24, 1991): Affirming Rule 12 dismissal (702 F. Supp. 1480), the Ninth Circuit held that a wrongful death FTCA claim alleging U.S. negligent acts or omissions in Antarctica is barred by the statute's "foreign country" exception. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `GOV-067` — ftca_sovereignless_territory (`DIAMOND-S3` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT bring a Federal Tort Claims Act suit against the United States for negligent acts or omissions occurring in Antarctica on the premise that a sovereignless region is not a "foreign country."
- **WHEN:** When pursuing wrongful-death or personal-injury tort claims against the United States under 28 U.S.C. §§ 1346(b), 2671-2680 arising from acts or omissions in Antarctica.
- **WHY:** The FTCA's foreign-country exception, 28 U.S.C. § 2680(k), bars jurisdiction over "[a]ny claim arising in a foreign country," and the Supreme Court held that the FTCA does not apply to Antarctica—a sovereignless region without civil tort law of its own—requiring dismissal for lack of subject-matter jurisdiction.
- **PROOF:** Smith v. United States, Supreme Court (March 8, 1993) (affirming dismissal under 28 U.S.C. § 2680(k) of wrongful-death suit for carpenter who fell into an Antarctic crevasse). ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `GOV-070` — diplomatic_recognition_immunity (`DIAMOND-S3` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER assume that filing a breach-of-contract suit and attaching U.S. assets of an unrecognized foreign government while diplomatic relations are severed prevents subsequent sovereign-immunity dismissal if recognition resumes.
- **WHEN:** When a commercial plaintiff sues a foreign state whose diplomatic relations with the United States are interrupted at filing, and the U.S. recognizes that government before the sovereign's dismissal motion is decided.
- **WHY:** Even though diplomatic relations were interrupted when the state-court suit and asset attachment were initiated, subsequent U.S. recognition of the foreign government and resumption of diplomatic relations prior to adjudication triggers sovereign immunity from process without consent, forcing vacatur of the attachment and dismissal.
- **PROOF:** Oliver American Trading Co. v. Government of the United States of Mexico, 5 F.2d 659 (2d Cir. 1924) ($1,164,348.90 contract suit and Oct. 1922 attachment dismissed after U.S. recognized Mexico before dismissal motion was decided). ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `GOV-076` — cardinal_voting_equivalence (`DIAMOND-S3` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER adopt negative voting (-1/0/+1) expecting different mathematical outcomes or Condorcet compliance compared to positive range voting (1-to-3).
- **WHEN:** Designing multi-candidate public elections where voters may cast +1, 0, or -1 ballots in place of positive cardinal scores.
- **WHY:** Adding a constant offset maps (-1, 0, +1) identically to (1, 2, 3), leaving all candidate rankings and exact vote-total margins unchanged while still failing both the Condorcet and Majority criteria and biasing abstaining voters toward the middle score (0) as inaction.
- **PROOF:** 3,500-voter affine-shift counterexample across four parties (Gaullists 500 vs 7,500; Socialists 1,000 vs 8,000; Communists 25 vs 7,025; National Front -100 vs 6,900) demonstrating identical margins under [-1,1] and [1,3] range voting. ([source](https://politics.stackexchange.com/questions/40672/has-negative-voting-ever-been-officially-implemented-in-elections-or-seriously))

### `GOV-085` — ballot_traceability_coercion_oracle (`DIAMOND-S3` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER issue verifiable vote-tracking receipts, GUIDs, or public-ledger proofs allowing individual voters to confirm how their specific ballot was cast in a public election.
- **WHEN:** Designing digital, cryptographic, or blockchain-based voting systems for high-stakes political elections subject to bribery or voter coercion.
- **WHY:** Any credential or transaction ID enabling a voter to trace their cast vote becomes a coercion and vote-buying oracle that attackers can steal, extort, or pay to inspect, destroying ballot secrecy; conversely, issuing multiple plausible-deniability decoy IDs destroys the voter's ability to verify which vote was actually counted.
- **PROOF:** Cryptographic secret-ballot vs. individual-traceability impossibility in public-ledger/GUID e-voting designs and the self-verification breakdown of decoy plausible-deniability IDs. ([source](https://politics.stackexchange.com/questions/13519/is-it-possible-to-use-blockchain-or-public-ledgers-for-voting))

### `GOV-013` — security_and_arms_control (`DIAMOND-S3` · `SPEC` · `ENCYC`)
- **DON'T:** DO NOT deploy military capabilities whose offensive and defensive roles are indistinguishable during mutual distrust under offense-dominant conditions.
- **WHEN:** In an interstate security environment where rivals cannot verify peaceful intent, offensive and defensive weapons look identical, and military technology or geography gives offense the advantage over defense.
- **WHY:** Because adversaries cannot distinguish defensive strengthening from offensive preparation, one state's security buildup triggers fear, reciprocal arming, and an escalatory conflict spiral that leaves all parties worse off than mutual restraint.
- **PROOF:** Security dilemma (spiral model) formalized by John H. Herz (1950) and Herbert Butterfield (History and Human Relations), showing how offense-defense indistinguishability and offense advantage trap security-seeking states in a prisoner's dilemma. ([source](https://en.wikipedia.org/wiki/Security_dilemma))

### `GOV-020` — voting_systems (`DIAMOND-S3` · `SPEC` · `ENCYC`)
- **DON'T:** DO NOT adopt instant-runoff voting (IRV/RCV) or a two-round system (TRS) assuming complete immunity to spoiler effects.
- **WHEN:** When choosing a ranked or runoff single-winner voting rule for multi-candidate elections to eliminate spoilers
- **WHY:** Both IRV/RCV and TRS remain susceptible to spoiler effects during sequential elimination rounds, unlike Condorcet methods (vulnerable only to rare cyclic ties) or consistent-rating cardinal voting systems outside Arrow's theorem.
- **PROOF:** Arrow's impossibility theorem and social-choice comparisons of IRV/RCV and TRS against Condorcet and consistent-rating cardinal voting systems. ([source](https://en.wikipedia.org/wiki/Spoiler_effect))

### `GOV-021` — voting_systems (`DIAMOND-S3` · `SPEC` · `ENCYC`)
- **DON'T:** NEVER use the largest remainders method or single transferable vote (STV/RCV-PR) in proportional representation if seat allocations must be invariant to zero-seat minor-party entrants.
- **WHEN:** When designing multi-member proportional representation seat-allocation formulas open to new minor-party ballot entrants
- **WHY:** Under largest remainders (new states paradox) or STV, a new party winning zero seats still perturbs remainders or transfer thresholds enough to shift seats between unrelated parties—a failure avoided by divisor methods and proportional approval.
- **PROOF:** The new states paradox in largest-remainders party-list PR and spoiler seat shifts in STV (RCV-PR), compared against divisor methods and proportional approval. ([source](https://en.wikipedia.org/wiki/Spoiler_effect))

### `GOV-045` — restricted_domain_arrovian_trap (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT assume that restricting voter preference domains away from the unrestricted domain automatically avoids Arrow's dictatorship impossibility
- **WHEN:** Imposing domain restrictions on finite-voter, finite-alternative preference profiles while hoping to recover non-dictatorial Arrovian aggregation
- **WHY:** Whenever the restricted preference domain preserves polarization and diversity over triples—a structural property captured in the 2-skeleton of the preference simplicial complex—Arrow's dictatorship impossibility continues to hold in full generality.
- **PROOF:** "A Generalization of Arrow's Impossibility Theorem Through Combinatorial Topology" — 2-skeleton simplicial complex proof generalizing Arrow's theorem to the restricted domain class of polarization and diversity over triples ([source](http://arxiv.org/abs/2402.06024v2))

### `GOV-046` — quantum_voting_tactical_exploit (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT deploy quantum majority-rule voting systems assuming that violating the Quantum Arrow Conjecture eliminates strategic voting manipulation
- **WHEN:** Designing quantum-mechanical voting constitutions that leverage quantum states to escape classical Arrovian impossibility bounds
- **WHY:** While quantum majority rule violates the quantum analog of Arrow's Impossibility Theorem, the same quantum mechanics open new tactical-voting attack surfaces where coalitions exploit entanglement, interference, and superpositions for strategic advantage.
- **PROOF:** "Quantum voting and violation of Arrow's Impossibility Theorem" — quantum voting construction demonstrating violation of the Quantum Arrow Conjecture alongside tactical-voting strategies via entanglement, interference, and superpositions ([source](http://arxiv.org/abs/1501.00458v3))

### `GOV-051` — positional_committee_voting_paradox (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER treat the choice of positional weighting vector in multi-department committee elections as a neutral calibration that preserves a stable aggregate outcome.
- **WHEN:** Selecting an n-member committee (one of m candidates from each of n distinct departments) via positional voting procedures such as Borda count.
- **WHY:** Positional voting rules act as QS_m \wr S_n-module homomorphisms whose Schur's Lemma decomposition into simple submodules structurally discards voter preference subspaces; applying sufficiently different weighting vectors to the exact same ballots yields arbitrarily different committee outcomes.
- **PROOF:** Algebraic Voting Theory & Representations of S_m \wr S_n (2018): Schur's Lemma decomposition of positional voting as QS_m \wr S_n-module homomorphisms and the arbitrary-divergence voting paradox. ([source](http://arxiv.org/abs/1807.03743v1))

### `GOV-054` — icsid_enforcement_stays (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER assume pending ICSID annulment or modification proceedings will keep U.S. federal enforcement of an arbitral award stayed once ICSID's automatic provisional stays expire.
- **WHEN:** A sovereign respondent seeks to pause U.S. federal recognition and enforcement under 22 U.S.C. § 1650a(a) while pursuing post-award ICSID remedies.
- **WHY:** While ICSID annulment or modification filings trigger automatic provisional stays that a district court initially applies, once those provisional stays expire the sovereign must affirmatively establish entitlement to a further stay, or the court will deny the stay and proceed toward enforcement.
- **PROOF:** Tethyan Copper Company Pty Limited v. Islamic Republic of Pakistan, Case No. 1:19-cv-02424 (TNM) (D.D.C. Mar. 10, 2022): Two years after the enforcement petition and over a decade after arbitration began, all ICSID automatic provisional stays had expired and the court denied Pakistan's renewed stay request. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `GOV-056` — fsia_expropriation_exception (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER invoke the FSIA expropriation exception under 28 U.S.C. § 1605(a)(3) for assets nationalized abroad without establishing both sovereign-instrumentality control and U.S. commercial activity.
- **WHEN:** Suing a foreign state and state-owned enterprises over physical assets expropriated outside the United States after commercial-activities contract claims have failed.
- **WHY:** When expropriated property remains abroad, 28 U.S.C. § 1605(a)(3) requires proving not only an international-law taking, but also that the property is presently owned or operated by an agency or instrumentality of the foreign state that itself engages in commercial activity in the United States; rhetoric or mere state seizure is insufficient.
- **PROOF:** Helmerich & Payne Int'l Drilling Co. v. Bolivarian Republic of Venezuela, Case No. 11-cv-01735 (CRC) (D.D.C. May 13, 2016): After the D.C. Circuit (784 F.3d 804, 808) eliminated Plaintiffs' commercial-activities breach-of-contract claim over 11 nationalized drilling rigs, the surviving expropriation claim depended on satisfying § 1605(a)(3)'s agency-ownership and U.S.-commercial-activity prongs. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `GOV-057` — fsia_default_judgment_durability (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER treat an uncontested default judgment against a non-appearing foreign sovereign as permanently locked in against subsequent jurisdictional attack.
- **WHEN:** A plaintiff obtains an FSIA default judgment after a foreign state declines to appear, and intervening appellate or Supreme Court precedent narrows sovereign-immunity exceptions.
- **WHY:** A foreign sovereign can enter a special appearance years later solely to contest subject-matter jurisdiction—potentially backed by a U.S. Statement of Interest—and if intervening precedent removes subject-matter jurisdiction, the court must vacate the default judgment and dismiss the entire action.
- **PROOF:** Von Dardel v. Union of Soviet Socialist Republics, 736 F.Supp. 1 (D.D.C. Mar. 9, 1990): After ignoring the 1984 suit and suffering a 1985 default judgment (623 F.Supp. 246), the USSR entered a special appearance in 1989 with U.S. support citing Amerada Hess, causing the court to vacate the default judgment and dismiss. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `GOV-058` — fsia_exclusivity_atca (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT rely on the Alien Tort Claims Act (28 U.S.C. § 1350) to establish subject-matter jurisdiction over a foreign state outside the exceptions of the FSIA.
- **WHEN:** Litigating international-law torts or unlawful seizures directly against a foreign sovereign in U.S. federal court.
- **WHY:** Under Supreme Court precedent in Argentine Republic v. Amerada Hess Shipping Corp., 488 U.S. 428 (1989), the FSIA (28 U.S.C. § 1330 et seq.) is the sole basis for obtaining jurisdiction over a foreign state, rendering § 1350 Alien Tort Claims Act jurisdictional theories void and forcing dismissal.
- **PROOF:** Von Dardel v. Union of Soviet Socialist Republics, 736 F.Supp. 1 (D.D.C. Mar. 9, 1990): Judge Parker's 1985 finding of jurisdiction under both the FSIA and the Alien Tort Claims Act (28 U.S.C. § 1350) for Raoul Wallenberg's seizure was overturned and the complaint dismissed under Amerada Hess. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `GOV-059` — fsia_substantive_law_litigation (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER assume U.S. federal law supplies the substantive cause of action in an FSIA expropriation suit or that sovereign-expropriation litigation resolves within a single appellate cycle.
- **WHEN:** Litigating equity expropriation and withheld-dividend claims against a foreign state in U.S. federal court after overcoming threshold immunity barriers.
- **WHY:** Even when FSIA jurisdiction and act-of-state challenges are overcome, plaintiffs may have to establish an actionable merits claim under the foreign sovereign's own domestic law while enduring repeated remands and multi-decade appellate attrition before collecting a judgment.
- **PROOF:** McKesson Corp. v. Islamic Republic of Iran, 752 F.Supp.2d 12 (D.D.C. Nov. 19, 2010): Suit over Iran's 1979 expropriation of Pak Dairy interest spanned 28 years and five D.C. Circuit appeals before the court entered a $43,980,205.58 judgment specifically on McKesson's Iranian law causes of action. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `GOV-060` — fsia_commercial_direct_effect (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT assume that paying detention or release fees from a U.S. bank account for property seized abroad establishes FSIA subject-matter jurisdiction over a foreign state or its airport authority.
- **WHEN:** A U.S. entity sues a foreign state and a statutory state-owned enterprise for foreign conversion of an asset after wiring ransom or release fees from the United States.
- **WHY:** When the underlying seizure and conversion occur abroad at the hands of a foreign corporate instrumentality created by governmental decree, merely funding the release payment from a U.S. bank account and arguing state attribution failed to persuade the district court that FSIA subject-matter jurisdiction existed.
- **PROOF:** Antares Aircraft, L.P. v. Federal Republic of Nigeria, 948 F.2d 90 (2d Cir. Oct. 28, 1991): The S.D.N.Y. dismissed Antares's conversion action against Nigeria and the Nigerian Airports Authority for lack of FSIA subject-matter jurisdiction despite Antares's NY principal place of business and payment of fees from its NY bank account. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `GOV-061` — fsia_venue_selection (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER file an FSIA suit against a foreign state and its state agencies in a U.S. plaintiff's preferred federal district without satisfying FSIA venue rules.
- **WHEN:** Bringing an international-law property taking claim against a foreign sovereign and its state agencies over cultural or physical assets located abroad.
- **WHY:** Filing in an improper venue forces transfer to the District of Columbia under 28 U.S.C. § 1406(a) before the initial court will even reach threshold FSIA immunity, act-of-state, or forum non conveniens motions, adding years of procedural delay and briefing.
- **PROOF:** Agudas Chasidei Chabad v. Russian Federation, 466 F. Supp. 2d 6 (D.D.C. Dec. 4, 2006): After NY nonprofit Chabad filed suit against Russia in C.D. Cal. in Nov. 2004, C.D. Cal. declined to rule on FSIA, act-of-state, and forum non conveniens motions and transferred the case to D.D.C. under 28 U.S.C. § 1406(a). ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `GOV-062` — fsia_implied_waiver (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER treat a foreign government's diplomatic assurances or extradition understandings with the U.S. Department of State as an implicit waiver of FSIA sovereign immunity.
- **WHEN:** Suing a foreign sovereign in U.S. federal court for alleged post-extradition abuses or breaches of diplomatic commitments made to U.S. officials.
- **WHY:** Courts construe FSIA implied waivers strictly around three recognized categories (such as agreeing to U.S. arbitration or filing a responsive pleading without raising immunity); bilateral diplomatic communications with the State Department do not express intent to submit to U.S. judicial jurisdiction.
- **PROOF:** Barapind v. Government of the Republic of India, No. 14-16983 (9th Cir. Dec. 21, 2016): Affirming dismissal for lack of subject-matter jurisdiction, the Ninth Circuit held India's alleged violation of a diplomatic understanding with the U.S. State Department against post-extradition torture was not an implied waiver of sovereign immunity. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `GOV-066` — fsia_removal_waiver (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER treat a contractual clause placing jurisdiction in "any court of competent jurisdiction within the United States" as a waiver of a foreign state instrumentality's right to remove a state-court action to federal court.
- **WHEN:** When a foreign state agency or instrumentality removes a state-court contract or liquidation lawsuit to federal court and the plaintiff moves to remand based on general U.S. forum-selection language.
- **WHY:** Agencies and instrumentalities of foreign states hold a statutory right to remove state-court suits to federal court; generic phrasing accepting "any court of competent jurisdiction within the United States" does not waive that removal right, so a district court order remanding the case to state court on a waiver theory is reversible error.
- **PROOF:** In re Delta America Re Insurance Co. (Morgan v. National Distillers & Chemical Corp.), 900 F.2d 890 (6th Cir. 1990) (reversing district court remand of Kentucky Insurance Commissioner liquidator's contract suit). ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `GOV-068` — ftca_federal_outpost_nexus (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER assume that federal agency administration and U.S. contractor operations at an Antarctic research station bring off-route field hazards within the Federal Tort Claims Act's waiver of sovereign immunity.
- **WHEN:** When a U.S. federal agency (such as the National Science Foundation) runs an Antarctic outpost through U.S. contractors and a claimant alleges negligent failure to warn of terrain hazards beyond marked paths.
- **WHY:** Even when the decedent worked at McMurdo Station for a National Science Foundation contractor and the claim alleges U.S. negligence in failing to warn of crevasses between McMurdo Station and Scott Base, FTCA coverage turns on territorial scope and § 2680(k), which exclude Antarctica entirely.
- **PROOF:** Smith v. United States, Supreme Court (March 8, 1993) (affirming 702 F. Supp. 1480 and 953 F.2d 1116 dismissals despite National Science Foundation station operations at McMurdo Station and U.S. contractor employment). ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `GOV-069` — ftca_domicile_venue_trap (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT rely on FTCA plaintiff-residence venue in a domestic federal district court to establish subject-matter jurisdiction over tortious acts or omissions that occurred outside U.S. territorial sovereignty.
- **WHEN:** When a U.S.-resident estate representative files an FTCA action in their home federal district court for an injury or death occurring exclusively in Antarctica.
- **WHY:** Filing in the plaintiff's home judicial district under FTCA venue rules does not cure a lack of subject-matter jurisdiction under 28 U.S.C. § 2680(k); where the allegedly negligent act or omission occurred exclusively in Antarctica, the domestic district court must still dismiss the complaint.
- **PROOF:** Smith v. United States, Supreme Court (March 8, 1993) (District of Oregon action filed by Oregon-resident widow dismissed for lack of subject-matter jurisdiction under 28 U.S.C. § 2680(k)). ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `GOV-071` — sovereign_attachment_vacatur (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT count on a New York state-court attachment of a foreign sovereign's tangible personal property and credits to survive removal and sustain merits jurisdiction.
- **WHEN:** When attempting to obtain quasi-in-rem leverage or compel appearance in a contract dispute by attaching a foreign nation's U.S.-sited tangible personal property and credits at suit commencement.
- **WHY:** A foreign state can appear specially in state court, remove the case to federal district court, and move on sovereign-immunity grounds to vacate both the attachment and any levy executed thereunder while declining further jurisdiction, wiping out the plaintiff's security.
- **PROOF:** Oliver American Trading Co. v. Government of the United States of Mexico, 5 F.2d 659 (2d Cir. 1924) (S.D.N.Y. vacated prior NY Supreme Court attachment, set aside levies thereunder, declined jurisdiction, and dismissed). ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `GOV-072` — sovereign_special_appearance (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER enter a general appearance when defending a foreign sovereign against state-court attachment and summons; maintain sequential special appearances in state court and post-removal federal court.
- **WHEN:** When a foreign sovereign is served by attachment of property and summons in state court and seeks to remove to federal court and dismiss for sovereign immunity without consenting to jurisdiction.
- **WHY:** Because an independent sovereign nation is immune from court process except upon its consent, entering a general appearance risks submitting to jurisdiction; appearing specially to move to vacate and dismiss in state court, removing, and appearing specially in federal court to obtain a show-cause rule preserves immunity.
- **PROOF:** Oliver American Trading Co. v. Government of the United States of Mexico, 5 F.2d 659 (2d Cir. 1924) (Mexico appeared specially in NY Supreme Court to move to vacate/dismiss, removed to S.D.N.Y., and appeared specially to procure dismissal). ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `GOV-073` — treaty_annuity_limitations (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER assume that treaty obligations promising "annual payments in perpetuity" or framed as fiduciary and statutory breaches override statutory time bars in monetary claims against the United States.
- **WHEN:** When an indigenous nation or treaty successor seeks monetary damages in the Court of Federal Claims for long-suspended perpetual treaty annuities cut off over a century earlier.
- **WHY:** Even when historic treaties (1795-1833) ceded Great Lakes aboriginal land rights in exchange for perpetual annual payments and statutory/fiduciary duties are alleged, an action for unpaid annuities brought over a century later remains subject to statutory time-bar rules and fails on limitations grounds.
- **PROOF:** Pottawatomi Nation in Canada v. United States, Court of Federal Claims (Dec. 14, 1992) (denying reconsideration and holding plaintiff's 1795-1833 treaty-annuity damages claim time-barred). ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `GOV-074` — cross_border_treaty_appropriations (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT assume that Congressional appropriations or Interior Department debt reports recognizing unpaid treaty annuities for a domestic U.S. tribal band preserve or fund claims for cross-border bands living in Canada.
- **WHEN:** When treaty signatories split geographically across an international border and Congress later investigates or appropriates unpaid annuities solely for the band residing inside the United States.
- **WHY:** Federal authorities cut off annuities after 1838 to bands that refused to move west or moved to Canada; although Congress accepted a 1908 Interior report finding $447,339 owed to the U.S.-resident Wisconsin Band, zero funds were appropriated for the Canadian Pottawatomies, leaving the Canadian band's later claim time-barred.
- **PROOF:** Pottawatomi Nation in Canada v. United States, Court of Federal Claims (Dec. 14, 1992) (contrasting 1908 Interior report finding $447,339 owed to U.S. Wisconsin Band with zero appropriations for Canadian Pottawatomies). ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `GOV-075` — conditional_treasury_credit_tolling (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER rely on a conditional Congressional Treasury credit contingent on tribal relocation as an unconditional waiver of treaty relocation conditions or indefinite tolling of judicial claims.
- **WHEN:** When Congress rejects an executive forfeiture ruling and directs the Treasury to hold unpaid treaty funds to a band's credit "until it moved west," and claimants instead remain unmoved or relocate abroad.
- **WHY:** While Congress rejected the Interior Secretary's forfeiture ruling via an 1864 $10,000 appropriation, keeping unpaid annuities in the Treasury conditioned on moving west of the Mississippi neither disbursed funds to bands that moved to Canada nor prevented the Canadian nation's subsequent damages suit from being ruled time-barred.
- **PROOF:** Pottawatomi Nation in Canada v. United States, Court of Federal Claims (Dec. 14, 1992) (discussing 1864 $10,000 conditional Treasury credit for Wisconsin Band and holding Canadian band's claim time-barred). ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `GOV-084` — arrows_theorem_ranked_systems (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER promise that switching to a ranked-order voting system eliminates majority-loser outcomes or strategic vulnerability across three or more candidates.
- **WHEN:** Designing non-dictatorial ordinal (ranked-preference) collective choice rules over three or more alternatives.
- **WHY:** By Arrow's Impossibility Theorem, any non-dictatorial ranked system satisfying unanimity (Pareto) must violate Independence of Irrelevant Alternatives (IIA), allowing shifts in voters' rankings of a third candidate (Carl) to flip the group winner from a 60%-preferred Alice to Bob.
- **PROOF:** Arrow's Impossibility Theorem applied to ordinal ranked systems (showing 60% Alice-over-Bob preference reversed to a Bob victory upon Carl's entry, which IRV reduces but cannot eliminate). ([source](https://politics.stackexchange.com/questions/2/why-cant-voting-be-fair-if-there-are-more-than-two-alternatives))

### `GOV-086` — turnout_quorum_election_paralysis (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER set a high turnout quorum (such as >50% of registered voters) as a hard validity threshold in two-round elections without expecting repeated cycle invalidations.
- **WHEN:** Presidential or national runoff elections governed by constitutional turnout-validity mandates in polities with voter fatigue or boycott incentives.
- **WHY:** If second-round participation falls below the statutory quorum of registered voters, the entire electoral procedure is legally invalidated and must be repeated from scratch, creating constitutional deadlock until the threshold is lowered.
- **PROOF:** Article 81 of the Constitution of North Macedonia and its 31st Amendment (2009), which had to lower the second-round presidential turnout quorum from 50% to 40% of registered voters. ([source](https://politics.stackexchange.com/questions/60313/is-there-an-operating-political-system-in-which-an-election-can-be-invalidated-b))

### `GOV-114` — continuing_resolution_new_starts (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER budget startup revenue ramp or factory capex on Q1-Q2 federal program transitions or production rate increases assuming prior-year DoD authorization guarantees execution.
- **WHEN:** When a defense or GovTech vendor depends on transitioning from R&D/prototyping into a new federal contract vehicle or scaling unit production rates across the October 1 fiscal year boundary.
- **WHY:** Under a statutory Continuing Resolution (CR), federal agencies are legally barred from initiating "new starts," entering multiyear contracts, or expanding production quantities above prior-year funding levels, freezing contract awards and milestone cash inflows indefinitely until full appropriations pass.
- **PROOF:** GAO-26-107065 documents severe administrative delays and stalled modernization/new-start awards under Continuing Resolutions; Kratos Defense & Security Solutions' Form 10-K warns CRs bar new program starts and production rate increases while products stall in development ("Valley of Death"). ([source](https://www.gao.gov/assets/gao-26-107065.pdf))

### `GOV-115` — cica_automatic_stay_revenue_freeze (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER staff up full delivery headcount or recognize Q1-Q2 revenue immediately upon winning a competitive federal award before the GAO post-award bid protest window closes.
- **WHEN:** When a GovTech or defense vendor wins a competitive federal contract award or recompete subject to GAO bid-protest jurisdiction under CICA.
- **WHY:** A losing incumbent filing a timely GAO protest triggers an automatic CICA stay (31 U.S.C. § 3553) that legally halts contract performance and billing for up to 100 days while the incumbent retains bridge work—or an agency override lets a rival perform through the protest, leaving challengers with pyrrhic wins.
- **PROOF:** Under 31 U.S.C. § 3553, GAO protests freeze contract award or performance across the 100-day statutory decision window; in Life Science Logistics, LLC v. United States, the Federal Circuit set the arbitrary-and-capricious standard for COFC challenges to agency CICA stay overrides. ([source](https://www.legal500.com/intelligence/united-states/government-public-sector/clarified-standard-for-challenging-cica-stay-overrides))

### `GOV-116` — sovereign_concession_arbitration (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER treat contractual corporate-tax pass-through clauses or sovereign undertaking letters as immune from domestic public-utility caps.
- **WHEN:** Structuring water or utility concessions in jurisdictions with constitutional or statutory public-utility ROI ceilings alongside international arbitration clauses.
- **WHY:** Even when a state agency contractually permits corporate income tax (CIT) recovery and the national government backs it with Undertaking Letters, domestic supreme courts can void CIT pass-throughs on public-policy grounds and block local enforcement of billion-peso international arbitral awards.
- **PROOF:** After MWSS disallowed corporate-income-tax pass-throughs, PCA tribunals awarded billions of pesos to Maynilad and ~₱7.39B to Manila Water under sovereign Undertaking Letters, yet the Philippine Supreme Court ruled water concessionaires are public utilities barred from passing CIT to consumers. ([source](https://arbitrationasia.rajahtannasia.com/philippine-supreme-court-refuses-confirmation-of-domestic-arbitral-award-on-public-policy-grounds/))

### `GOV-117` — toll_road_exclusivity_clauses (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER rely on corridor non-compete covenants barring free public lane expansion as a durable 30-year moat for private toll roads.
- **WHEN:** Negotiating private express-lane or highway franchise agreements in high-growth metropolitan commuter corridors.
- **WHY:** Contractual bans on expanding adjacent free lanes become politically untenable once regional congestion chokes commuters, sparking legislative intervention, litigation, and forced public buyouts rather than decades of protected toll monopoly.
- **PROOF:** California's 1990s SR 91 Express Lanes private franchise included a strict non-compete clause blocking competing free capacity; severe corridor congestion triggered public controversy and legal gridlock until the Orange County Transportation Authority (OCTA) bought out the private franchise. ([source](https://legal-planet.org/2025/04/14/wildfire-liability-in-california-a-primer/))

### `GOV-005` — currency_union_macroeconomics (`SCAR-S2` · `SPEC` · `ENCYC`)
- **DON'T:** DO NOT run persistent structural deficits inside a currency union without independent monetary policy, nor rely on procyclical austerity and nominal creditor haircuts without funding bank recapitalization.
- **WHEN:** When a currency-union member with structural economic weaknesses enters a recession unable to devalue its currency or conduct independent monetary policy.
- **WHY:** Without exchange-rate or monetary flexibility, adjustment falls entirely on repeated tax increases and spending cuts that contract GDP, spark social unrest and skilled emigration, and erode private-bank capital so heavily that nominal debt haircuts are partially eaten back by bank recapitalization costs.
- **PROOF:** Greek government-debt crisis (2009–2016): lack of eurozone monetary flexibility, 12 rounds of tax hikes/cuts triggering riots and brain drain, longest recession of any advanced mixed economy, and a 2011 50% private-bank haircut (€100bn nominal relief partially offset by bank recapitalization needs). ([source](https://en.wikipedia.org/wiki/Greek_government-debt_crisis))

### `GOV-007` — electoral_systems (`SCAR-S2` · `SPEC` · `ENCYC`)
- **DON'T:** DO NOT adopt single-member district plurality (first-past-the-post) voting when the constitutional objective is sustained multiparty competition across non-localized electorates.
- **WHEN:** When designing legislative elections with single-member districts and plurality seat-allocation rules without geographically concentrated minor-party strongholds
- **WHY:** The mechanical effect denies seats to smaller parties falling short of district pluralities, triggering a psychological effect in which voters and parties defect to perceived viable contenders and compress competition into two parties.
- **PROOF:** Duverger's law comparing single-member plurality democracies against proportional representation and two-round majority systems. ([source](https://en.wikipedia.org/wiki/Duverger%27s_law))

### `GOV-009` — international_institutions (`SCAR-S2` · `SPEC` · `ENCYC`)
- **DON'T:** DO NOT build a collective-security institution lacking its own armed force and relying on member states to enforce economically self-harming sanctions.
- **WHEN:** When designing an intergovernmental body to deter military aggression via collective security and economic sanctions
- **WHY:** Because sanctions impose economic losses on enforcing members and military intervention requires voluntary great-power commitments, Council powers shirk compliance and enforcement collapses.
- **PROOF:** The League of Nations (1920–1946), whose dependence on Britain, France, Italy, and Japan for troops and costly sanctions left it unable to enforce resolutions and led to its replacement by the UN. ([source](https://en.wikipedia.org/wiki/League_of_Nations))

### `GOV-010` — international_monetary_architecture (`SCAR-S2` · `SPEC` · `ENCYC`)
- **DON'T:** DO NOT operate a multilateral fixed-exchange-rate gold-dollar convertibility system once low capital mobility, tight financial regulation, or reserve-issuer dominance erodes.
- **WHEN:** In a negotiated multi-state pegged currency order where foreign central banks convert national currencies into an anchor currency redeemable for gold bullion.
- **WHY:** Removing any of the three structural supports—capital immobility, tight regulation, or reserve-issuer dominance—undermines fixed-rate credibility, amplifies balance-of-payments deficits, and makes gold-dollar convertibility unsustainable.
- **PROOF:** Bretton Woods system (1944–1976): 44-nation IMF/IBRD regime requiring currency-to-USD and official USD-to-gold convertibility, which Barry Eichengreen showed depended on low international capital mobility, tight financial regulation, and dominant U.S. economic/gold reserves (two-thirds of global gold in 1944). ([source](https://en.wikipedia.org/wiki/Bretton_Woods_system))

### `GOV-011` — monetary_regime_stability (`SCAR-S2` · `SPEC` · `ENCYC`)
- **DON'T:** NEVER unilaterally cancel the anchor currency's core gold convertibility while expecting the surrounding fixed-exchange-rate treaty regime to pause and later resume via reform.
- **WHEN:** When the reserve-currency issuer faces rising domestic inflation and currency-crisis threats under a fixed gold-exchange standard.
- **WHY:** Suspending the single load-bearing convertibility pledge immediately renders the entire Bretton Woods architecture non-functional; announced intent to resume convertibility after reforms fails because anchor credibility cannot be retroactively restored, permanently converting the system to floating fiat exchange rates.
- **PROOF:** Nixon shock (15 August 1971): unilateral cancellation of direct USD-to-gold convertibility alongside wage/price freezes and import surcharges, rendering the Bretton Woods system inoperative and forcing a de facto transition to floating fiat currencies by 1973 after all reform efforts failed. ([source](https://en.wikipedia.org/wiki/Nixon_shock))

### `GOV-014` — sovereign_debt_monetary_policy (`SCAR-S2` · `SPEC` · `ENCYC`)
- **DON'T:** NEVER instruct a central bank to buy foreign hard currency with unbacked domestic paper currency "at any price" to service external obligations on top of unfinanced sovereign debt.
- **WHEN:** When a state holds massive wartime domestic debt (e.g., 156 billion marks in 1918) plus large external hard-currency or in-kind liabilities (e.g., 50 billion marks in 1921 reparations)
- **WHY:** Price-insensitive dumping of domestic fiat for hard cash destroys exchange-rate anchoring and ignites exponential currency collapse, wiping out nominal debt claims and triggering severe internal political instability.
- **PROOF:** Weimar Papiermark hyperinflation (August 1921–November 1923), where Reichsbank open-ended paper-for-cash purchases drove the mark from 320/USD (mid-1922) to 7,400/USD (Dec 1922) and 4,210,500,000,000/USD (Nov 1923). ([source](https://en.wikipedia.org/wiki/Hyperinflation_in_the_Weimar_Republic))

### `GOV-015` — sovereign_debt_structuring (`SCAR-S2` · `SPEC` · `ENCYC`)
- **DON'T:** NEVER finance long-term public obligations predominantly through short-term sovereign bonds.
- **WHEN:** When a government relies on frequent short-term debt rollovers against a long-duration tax base and bondholders begin suspecting default risk.
- **WHY:** Maturity mismatch forces continuous refinancing; once lenders doubt repayment capacity, they immediately demand punitive interest rates on maturing tranches, turning liquidity anxiety into a self-reinforcing sovereign debt crisis.
- **PROOF:** Sovereign default vulnerability analysis: maturity mismatch between short-term bond financing and long-term tax-base asset value triggering abrupt sovereign debt crises. ([source](https://en.wikipedia.org/wiki/Sovereign_default))

### `GOV-016` — sovereign_debt_structuring (`SCAR-S2` · `SPEC` · `ENCYC`)
- **DON'T:** NEVER accumulate heavy foreign-currency-denominated sovereign debt without corresponding foreign-currency repayment capacity.
- **WHEN:** When international investors refuse domestic-currency debt ('original sin') and a sovereign issues foreign-currency-denominated bonds exposed to exchange-rate depreciation.
- **WHY:** Any decline in the domestic currency's value instantaneously multiplies the local-currency fiscal burden of foreign-currency principal and interest, making repayment prohibitively expensive and forcing default.
- **PROOF:** Sovereign 'original sin' currency-mismatch trap in sovereign debt crises, where domestic currency depreciation renders foreign-currency-denominated bonds prohibitively expensive to service. ([source](https://en.wikipedia.org/wiki/Sovereign_default))

## Tier A — Empirical Failure Modes & Postmortems (27)

### `GOV-039` — sovereign_default_correlation_illusion (`DIAMOND-S3` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER infer heightened cross-sector shock contagion during a sovereign default from unadjusted equity correlations or rely on macro indicators for 30-day risk forecasts
- **WHEN:** Analyzing market volatility regimes and systemic contagion across industry sectors during a sovereign default crisis over short 30-day horizons
- **WHY:** Cross-sector correlations appear to spike during default only because overall variance inflates—after variance adjustment, apparent propagation largely disappears—while negative-shock asymmetry hits 9 of 14 series and macroeconomic variables explain under 4% of 30-day ASPI forecast-error variance.
- **PROOF:** "Data-Driven Detection of Volatility Regimes and Sector-Level Asymmetry During Sovereign Default" — 1,559 trading days of Sri Lanka's ASPI and 13 sector indices showing variance-adjusted correlation collapse, <4% macro FEVD at 30 days, and negative-shock asymmetry in 9 of 14 series (0.647 persistence vs. 0.936 in COVID-19) ([source](http://arxiv.org/abs/2611.26967v1))

### `GOV-078` — irv_competitive_spoiler (`DIAMOND-S3` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER assume Instant-Runoff Voting (IRV) eliminates the spoiler effect or prevents two-party convergence once third-party candidates become competitive.
- **WHEN:** Multi-candidate elections using sequential lowest-first elimination (IRV) where a rising third-party challenger wins enough first-choice votes to rival a major coalition partner.
- **WHY:** While IRV protects sincere votes for fringe candidates who are eliminated first, a competitive third-party candidate siphons first-preference votes from the voter's second-choice mainstream candidate, causing that mainstream candidate to be eliminated early and handing the final round to the voter's most-disliked opponent.
- **PROOF:** Instant-Runoff Voting (IRV) competitive-third-party elimination reversal and persistent two-party domination observed across countries that have adopted IRV. ([source](https://politics.stackexchange.com/questions/14582/what-arguments-are-there-against-ranked-choice-voting))

### `GOV-082` — mmp_overhang_leveling_bloat (`DIAMOND-S3` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER combine un-reclaimed single-member district overhang seats with sub-national leveling seats in Mixed-Member Proportional (MMP) parliaments without a hard seat cap or overhang offset.
- **WHEN:** MMP electoral systems where parties can win more geographic constituencies than their proportional list share and compensatory seats are calculated separately per state.
- **WHY:** When a party wins more direct district seats than its proportional entitlement (overhang seats) and retains them, compensatory seats must be added to all other parties to restore proportionality; performing this allocation independently across 16 states compounds overhang creation and triggers runaway legislative expansion.
- **PROOF:** 2017 German Bundestag expansion from its 598-seat baseline (299 districts + 299 list) to 631 seats and then 709 seats (+12%) driven by overhang and state-level leveling seats. ([source](https://politics.stackexchange.com/questions/25493/why-is-the-new-german-parliament-12-bigger))

### `GOV-026` — coordinated_fx_intervention (`DIAMOND-S3` · `SPEC` · `ENCYC`)
- **DON'T:** DO NOT execute coordinated foreign-exchange interventions to sharply appreciate surplus-partner currencies without accounting for domestic asset-price bubble spillovers.
- **WHEN:** When major economies conduct concerted FX market intervention to drive rapid depreciation of the reserve currency against major trade partners' currencies.
- **WHY:** Rapidly forcing down the reserve currency over two years (before requiring reversal under the Louvre Accord) distorts capital and liquidity conditions inside appreciating partner economies, fueling severe domestic asset-price bubbles such as late-1980s Japan.
- **PROOF:** Plaza Accord (22 September 1985): joint intervention by France, West Germany, Japan, the UK, and the U.S. to depreciate the USD against franc, Deutsche Mark, yen, and pound, requiring replacement by the Louvre Accord in 1987 and linked by commentators to Japan's late-1980s asset price bubble. ([source](https://en.wikipedia.org/wiki/Plaza_Accord))

### `GOV-037` — sovereign_uncertainty_premia (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT model or price sovereign default risk and bond spreads assuming investors trust a single known state-probability distribution
- **WHEN:** Evaluating or forecasting sovereign debt spreads in emerging markets with low observed default frequencies but high macro-state ambiguity
- **WHY:** International investors fear that their probability model of the borrowing economy's underlying state is misspecified, so they demand steep uncertainty premia on bond holdings that inflate sovereign spreads far beyond what historical default frequency alone implies.
- **PROOF:** "Sovereign Default Risk and Uncertainty Premia" — general equilibrium sovereign debt model matching Argentina's bond spread dynamics and business cycles while keeping default frequency at historical low levels ([source](http://arxiv.org/abs/1512.06960v1))

### `GOV-038` — sovereign_bank_credit_nexus (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER treat deteriorating sovereign creditworthiness as fiscally isolated from private-sector corporate credit supply in bank-intermediated currency unions
- **WHEN:** Monitoring sovereign debt stress in economies where domestic commercial banks hold significant sovereign bond portfolios on their balance sheets
- **WHY:** A decline in sovereign creditworthiness reduces the market value of domestic banks' sovereign asset holdings and crowds out private lending, directly contracting firms' credit access and depressing real macroeconomic activity.
- **PROOF:** "Sovereign Default Risk and Credit Supply: Evidence from the Euro Area" — structural panel VAR with sign restrictions across Italy, Spain, Portugal, and Ireland during the European sovereign debt crisis ([source](http://arxiv.org/abs/2006.03592v1))

### `GOV-040` — reserve_depletion_default_trap (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT rely on passive international reserve stockpiling meant solely for drawdown during downturns as a sovereign default buffer under dual trade shocks
- **WHEN:** Managing developing-economy external debt and FX reserves amid concurrent export-income declines and sharp import-price surges
- **WHY:** Accumulating reserves purely to deplete in bad times exhausts static buffers rapidly when export earnings fall and import bills spike, precipitating sovereign default unless backed by sustained non-debt inflows like remittances or reserves leveraged as borrowing collateral (which itself induces Dutch Disease effects).
- **PROOF:** "Comparative Analysis of Remittance Inflows- International Reserves-External Debt Dyad: Exploring Bangladesh's Economic Resilience in Avoiding Sovereign Default Compared to Sri Lank" — econometric comparison showing Sri Lanka's reserve-depletion model failed into default while Bangladesh combined remittance inflows (with Dutch Disease effects) and collateralized reserves ([source](http://arxiv.org/abs/2410.09594v2))

### `GOV-041` — sovereign_default_wrong_way_risk (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER price credit valuation adjustments (CVA) or funding valuation adjustments (FVA) on interest-rate or FX derivatives using linear correlation models under sovereign risk
- **WHEN:** Valuing counterparty credit and funding exposures on interest-rate and foreign exchange derivatives exposed to systemic crises or sovereign default tail events
- **WHY:** Linear correlation fails to capture wrong-way risk during sovereign defaults, where counterparty credit quality deteriorates at the exact moment derivative exposure spikes, severely underpricing CVA and FVA unless probability-weighted tail events are added explicitly.
- **PROOF:** "Wrong-way risk in credit and funding valuation adjustments" — tail-event probability-weighted CVA/FVA model applied to sovereign default scenarios for interest-rate and foreign exchange derivatives ([source](http://arxiv.org/abs/1208.5382v1))

### `GOV-077` — gerrymandering_single_member_districts (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT rely on independent redistricting commissions or neutral algorithms on single-member districts to eliminate gerrymandering or ensure proportional representation.
- **WHEN:** Apportioning legislative seats across single-winner geographic districts in populations that exhibit partisan residential clustering or unequal district sizes.
- **WHY:** Voters geographically self-gerrymander into concentrated precincts, and single-member plurality treats a 50.001% bare majority identically to an 80% landslide while erasing large local minorities (e.g., 40% opposition voters) and granting equal floor votes to representatives of vastly unequal populations.
- **PROOF:** US House apportionment disparity between Montana (994,000 residents per representative with ~40% unrepresented Democratic minority) and Rhode Island 1st District (526,000 residents per representative). ([source](https://politics.stackexchange.com/questions/59204/how-could-i-build-a-political-system-immune-to-gerrymandering-yet-still-giving-l))

### `GOV-081` — electoral_reform_incumbent_trap (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT expect a ruling majority party to enact proportional representation simply because its broader ideological bloc loses plurality-split elections.
- **WHEN:** Legislatures under regional plurality rules where a single-party winner exercises statutory control over electoral-system reform.
- **WHY:** Regional plurality grants winning parties massive seat-to-vote amplification—and retains inflated seat shares even in defeat—so once a party wins power under the existing rules, its leadership loses all institutional incentive to replace the distortion that produced its majority.
- **PROOF:** UK Labour Party seat-vs-vote bonuses under FPTP: 63% of seats on 43% vote (1997), 63% on 41% (2001), 55% on 35% (2005), and 40% of seats on 29% vote even in defeat (2010). ([source](https://politics.stackexchange.com/questions/62114/why-doesnt-the-uk-labour-party-push-for-proportional-representation))

### `GOV-087` — two_round_runoff_weak_mandate (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT assume a two-round top-two runoff guarantees a strong governing mandate or elects the Condorcet consensus winner.
- **WHEN:** Direct executive elections (such as France or Ukraine) where all candidates run in Round 1 and only the top two advance to a head-to-head Round 2.
- **WHY:** A Condorcet winner who beats every rival head-to-head can be eliminated in a fragmented Round 1; Round-1 frontrunners face supporter complacency and voter fatigue in Round 2; and a 20%-base finalist can win Round 2 purely because the remaining 40% rate them marginally less awful than a 40%-base opponent, yielding a fragile mandate.
- **PROOF:** Structural failure modes of two-round top-two runoff systems (used in France and Ukraine): Round-1 Condorcet elimination, Round-2 turnout drop, and 20%-base least-bad victory. ([source](https://politics.stackexchange.com/questions/72564/what-are-the-disadvantages-to-2-round-elections-where-the-top-candidates-from-th))

### `GOV-091` — diplomatic_contingency_planning (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER skip building baseline sanctions contingency plans merely because current foreign policy prioritizes a diplomatic reset with a rival power.
- **WHEN:** When managing relations with a major geopolitical adversary during a period of attempted diplomatic thaw or rapprochement.
- **WHY:** Treating sanctions preparation as obsolete thinking leaves officials uncomprehending and empty-handed when sudden territorial aggression erupts, forcing slow, improvised incremental responses while the aggressor keeps escalating.
- **PROOF:** Ambassador Daniel Fried (Network 20/20 webinar) describing State Department unreadiness when Russia invaded Crimea and Donbas in 2014 after the U.S.-Russia reset made sanctions planning seem "ridiculous." ([source](https://www.youtube.com/watch?v=HRt8CWkmtY0))

### `GOV-096` — regime_recognition_humanitarian_tradeoffs (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT withhold diplomatic recognition and freeze state engagement to extract human-rights concessions without isolating humanitarian impact on civilians.
- **WHEN:** When responding to an authoritarian takeover in an aid-dependent country where Western states refuse formal recognition.
- **WHY:** Conditioning recognition and economic access strictly on human-rights concessions from an uncompromising de facto regime fails to compel rapid reform while directly deepening acute humanitarian deprivation across the population.
- **PROOF:** Courtney Daugher (President of Network 20/20, Network 20/20 webinar) highlighting the post-Taliban takeover dilemma in Afghanistan where withholding recognition for human-rights concessions exacerbated a growing humanitarian crisis. ([source](https://www.youtube.com/watch?v=HRt8CWkmtY0))

### `GOV-098` — sanctions_targeting_intelligence (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT issue statutorily mandated sanctions packages without firming up intelligence that targets sit in genuine proximity to the top decision-maker.
- **WHEN:** When statutory legal timelines compel follow-on sanctions shortly after a sensitive bilateral leadership summit.
- **WHY:** Even when the target expects legally mandated penalties, designating peripheral individuals without verified proximity to the leader strips sanctions of coercive bite while still handing the rival an excuse to declare summit diplomacy overshadowed.
- **PROOF:** Olivia Gazis (CBS News) reporting on statutorily mandated follow-on U.S. chemical-weapons sanctions over Alexei Navalny's poisoning after the Biden-Putin summit, where NSC staff worked to verify targets close to Putin. ([source](https://www.youtube.com/watch?v=2pXR_VBgH0g))

### `GOV-100` — multilateral_coercive_diplomacy (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT rely on narrow, unilateral reprimands against an autocrat who selectively courts Western powers while balancing under a dominant patron.
- **WHEN:** When sanctioning a regime that plays Western engagement off against its regional patron after transnational repression or civil crackdowns.
- **WHY:** Piecemeal reprimands leave the regime room to hedge selectively with Western governments; only coordinated multi-power sectoral sanctions hitting core exports force hard behavioral choices before the patron replaces the leader with a more loyal proxy.
- **PROOF:** Olivia Gazis (CBS News) analyzing joint U.S.-Canada-UK-EU sanctions on 62 Belarusian individuals and 5 entities targeting oil and tobacco exports after Lukashenko's forced Ryanair diversion and journalist arrest. ([source](https://www.youtube.com/watch?v=2pXR_VBgH0g))

### `GOV-102` — unilateral_treaty_withdrawal_escalation (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER unilaterally exit a nuclear accord while international inspectors verify counterparty compliance, then escalate to total-zero export blockades.
- **WHEN:** When international atomic agencies confirm the counterparty is adhering to enrichment limits and third-party buyers still purchase regulated volumes.
- **WHY:** Abandoning a complied-with agreement forfeits credibility to object when enrichment exceeds prior caps, while squeezing oil sales to China, India, Japan, and South Korea to zero reads as economic warfare that drives military confrontation.
- **PROOF:** Matt Kibbe analyzing US withdrawal from the Iran nuclear deal and subsequent maximum-pressure oil sanctions driving Iran above enrichment limits and toward military confrontation. ([source](https://www.youtube.com/watch?v=Y2Up9EsurYk))

### `GOV-104` — extraterritorial_sanctions_alliance_blowback (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER pass infrastructure-targeted sanctions bills without mapping collateral penalties on neutral states, treaty allies, and domestic-employing firms.
- **WHEN:** Drafting legislative sanctions targeting cross-border energy pipelines or joint commercial projects involving multiple third-country stakeholders.
- **WHY:** Blunt pipeline sanctions end up penalizing neutral countries like Switzerland, European allies (Germany, Austria, Netherlands), and multinationals like Royal Dutch Shell employing roughly 100,000 US workers, harming allies without deterring the target.
- **PROOF:** Matt Kibbe criticizing US Senate Foreign Relations Committee Nord Stream 2 sanctions for hitting Switzerland, Germany, Austria, Holland, and Royal Dutch Shell. ([source](https://www.youtube.com/watch?v=Y2Up9EsurYk))

### `GOV-106` — broad_sectoral_sanctions_duration (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER keep broad country-wide or sector-wide economic sanctions active over multi-year timelines instead of scrapping them for targeted measures.
- **WHEN:** Maintaining sanctions pressure against an entrenched regime after an initial short-term shock window fails to produce political transition.
- **WHY:** Country and sector-based sanctions operate like indiscriminate wrecking balls that devastate civilian livelihoods without compelling regime change, whereas targeted travel bans, asset freezes, and secondary sanctions minimize collateral harm.
- **PROOF:** Middle East Institute panelist Karam summarizing recommendations from his MEI study on US and EU sanctions in Syria, urging scrapping broad country and sector sanctions. ([source](https://www.youtube.com/watch?v=n9qui02owjQ))

### `GOV-108` — sanctions_target_selection_deep_networks (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER restrict individual sanctions designations to visible cabinet figureheads while leaving operational security branch heads off the list.
- **WHEN:** Drafting individual asset-freeze and travel-ban lists against a personalist or military-security authoritarian regime.
- **WHY:** Sanctioning marginal state ministers only scratches the tip of the iceberg and leaves real power brokers untouched, allowing publicly known security-branch heads involved in civilian torture to operate without personal consequence.
- **PROOF:** Middle East Institute panelist Karam citing his Syria sanctions tracker showing marginal state ministers sanctioned while heads of torture-linked security branches remain unsanctioned. ([source](https://www.youtube.com/watch?v=n9qui02owjQ))

### `GOV-109` — sanctions_intelligence_local_sourcing (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT build regime-network sanctions packages purely from distant capital desks without local civil-society partners and whistleblower reward programs.
- **WHEN:** Mapping hidden patronage networks, front entities, and culpable security officials inside an opaque conflict-affected state.
- **WHY:** Without local organizations explaining actual regime power structures and incentivized whistleblowers via Rewards for Justice mechanisms, sanctions lists miss deep regime networks and strike irrelevant peripheral actors.
- **PROOF:** Middle East Institute panelist Karam recommending local-organization partnerships and a Rewards for Justice whistleblower program to expose deep Syrian regime networks. ([source](https://www.youtube.com/watch?v=n9qui02owjQ))

### `GOV-110` — secondary_sanctions_credible_enforcement (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER issue repeated public threats of secondary sanctions against third-party intermediaries without executing even one enforcement action.
- **WHEN:** Deterring foreign businesses and brokers from transacting with already-designated regime individuals across non-sanctioned sectors.
- **WHY:** Zero actual designations turns secondary sanctions into empty bluffs; third parties continue empowering sanctioned individuals whenever specific deals fall outside narrow sanctionable conduct because no penalty ever materializes.
- **PROOF:** Middle East Institute panelist Karam noting the US threatened secondary sanctions on Syria repeatedly without using them once, urging strict liability for any work with sanctioned individuals. ([source](https://www.youtube.com/watch?v=n9qui02owjQ))

### `GOV-112` — illicit_revenue_antifragility_trap (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER assume multi-year financial isolation will starve an authoritarian elite without spawning state-run illicit 'Room 39' hard-currency syndicates.
- **WHEN:** Applying prolonged financial and trade sanctions to regimes with state-captured security forces and porous regional borders.
- **WHY:** Long-sanctioned regimes build anti-fragility by monopolizing counterfeiting, trafficking, and narcotics—like North Korea's Room 39 or Syria's $4-6 billion/year Captagon trade—enriching loyalist elites while impoverishing 25 million civilians and destabilizing neighbors.
- **PROOF:** CSIS Senior Fellow Natasha Hall on Middle East Institute panel comparing Syria's $4-6 billion/year Captagon trade to North Korea's Room 39 hard-currency apparatus. ([source](https://www.youtube.com/watch?v=n9qui02owjQ))

### `GOV-113` — sanctions_universal_jurisdiction_pairing (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT rely exclusively on administrative financial sanctions against atrocity perpetrators while neglecting universal-jurisdiction criminal prosecutions.
- **WHEN:** Holding senior regime officials accountable from Western capitals whose domestic laws authorize universal-jurisdiction prosecution.
- **WHY:** Slow-walking or skipping criminal prosecution leaves regime officials facing only financial inconveniences rather than arrest risk, weakening accountability and forfeiting a high-leverage legal complement to targeted sanctions.
- **PROOF:** Middle East Institute panelist Karam urging Western states to move beyond shy initial steps and expedite universal-jurisdiction legal cases alongside Syria sanctions. ([source](https://www.youtube.com/watch?v=n9qui02owjQ))

### `GOV-023` — alliance_logistics (`SCAR-S2` · `SPEC` · `ENCYC`)
- **DON'T:** DO NOT rely on military assistance guarantees from a non-contiguous ally without pre-negotiated overland transit rights through intervening states.
- **WHEN:** When a mutual-defense commitment requires an allied army to cross third-party sovereign territory to reach the conflict theater
- **WHY:** Intervening states fearing the transit force can deny passage during mobilization, nullifying the military guarantee in practice.
- **PROOF:** The September 1938 Czechoslovak crisis, when Poland and Romania refused Red Army transit across their territories, blocking Soviet military assistance to Czechoslovakia. ([source](https://en.wikipedia.org/wiki/Munich_Agreement))

### `GOV-030` — organizational_governance (`SCAR-S2` · `SPEC` · `ENCYC`)
- **DON'T:** DO NOT rely on formal direct-democratic charters or prophylactic bylaws alone to prevent administrative elite capture in a large organization.
- **WHEN:** When scaling a democratic party, union, or complex organization beyond direct small-group decision-making
- **WHY:** Technical and tactical coordination necessities force delegation to paid administrators, executives, spokespersons, and strategists who monopolize organizational machinery ("dominion of the elected over the electors") and steer member votes.
- **PROOF:** Robert Michels's 1911 study Political Parties analyzing European mass political parties and trade unions failing to sustain non-oligarchic internal democracy. ([source](https://en.wikipedia.org/wiki/Iron_law_of_oligarchy))

### `GOV-034` — regulatory_governance (`SCAR-S2` · `SPEC` · `ENCYC`)
- **DON'T:** DO NOT structure regulatory programs or subsidies with concentrated benefits for a small industry or group and diffuse costs spread across all taxpayers.
- **WHEN:** When designing statutory agencies, licensing rules, or fiscal programs affecting concentrated special interests versus the general public
- **WHY:** Under client politics, the small beneficiary constituency has intense incentives to co-opt policymakers while dispersed taxpayers lack coordination incentives to resist, resulting in agency capture and net societal loss.
- **PROOF:** Empirical studies of regulatory capture and client politics / rent-seeking where agencies are co-opted by regulated professions, industries, or localities. ([source](https://en.wikipedia.org/wiki/Regulatory_capture))

### `GOV-035` — sovereign_debt_covenants (`SCAR-S2` · `SPEC` · `ENCYC`)
- **DON'T:** DO NOT assume altering fixed metal/FX convertibility or inflating away nominal obligations avoids credit-rating default penalties.
- **WHEN:** When a sovereign seeks to escape real debt burdens by printing money or ending/altering fixed convertibility into precious metals or foreign currency.
- **WHY:** Although nominal principal is formally paid in devalued currency, unilaterally altering convertibility terms breaches debt instrument covenants and is graded by credit rating agencies as an extraneous or procedural default, raising future risk premia.
- **PROOF:** Credit rating agency default taxonomy covering extraneous and procedural defaults when sovereigns unilaterally breach bond convertibility terms. ([source](https://en.wikipedia.org/wiki/Sovereign_default))

## Tier B — Behavioral, Cognitive & Social Mechanics (3)

### `GOV-088` — economic_sanctions_negotiation (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT attach sweeping maximalist regime-change demands (such as a 13-point demand list to stop all malign behavior) to an active sanctions campaign.
- **WHEN:** When calibrating coercive economic leverage to extract a strategic compromise from a sanctioned adversary.
- **WHY:** Expecting sanctions to deliver instant maximalist capitulation destroys achievable partial agreements like the JCPOA; inflating demands into total behavioral transformation traps the sanctions regime in guaranteed failure.
- **PROOF:** Ambassador Daniel Fried (4-year U.S. State Department Sanctions Coordinator, Network 20/20 webinar) contrasting the JCPOA nuclear compromise against Secretary Pompeo's 13 maximalist demands on Iran. ([source](https://www.youtube.com/watch?v=HRt8CWkmtY0))

### `GOV-103` — sanctions_negotiation_concession_sequencing (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT withhold all sanctions relief until an adversarial regime capitulates completely on every single policy demand simultaneously.
- **WHEN:** Using economic sanctions as diplomatic leverage to extract specific policy or behavioral changes from an entrenched foreign government.
- **WHY:** Making zero-relief maximalist demands gives the target no achievable off-ramp or incentive to bargain, locking both sides into multi-decade deadlocks like the US embargo on Cuba without dislodging the regime.
- **PROOF:** Matt Kibbe on Iran and Cuba sanctions, warning that refusing to trade partial sanctions relief for incremental behavior change guarantees zero diplomatic progress. ([source](https://www.youtube.com/watch?v=Y2Up9EsurYk))

### `GOV-107` — sanctions_relief_concession_linkage (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT lift legacy country-wide or sector-wide sanctions unilaterally without securing concrete, verifiable regime concessions in return.
- **WHEN:** Reforming an overly broad, counterproductive sanctions architecture while negotiating humanitarian or political outcomes with a sanctioned state.
- **WHY:** Unconditional removal squanders high-value bargaining leverage that could have been traded for tangible deliverables—such as the release of political prisoners—without extracting any behavioral change.
- **PROOF:** Middle East Institute panelist Karam cautioning that even counterproductive country/sector sanctions on Syria must not be gifted to the Assad regime for free, but traded for concessions like prisoner releases. ([source](https://www.youtube.com/watch?v=n9qui02owjQ))
