# Logic, Epistemology & Reasoning (`65` walls · `32` code-provable [49.2%] · `33` informal-only · `22` Diamond S3)

> Chesterton's fence, map-territory, motte-and-bailey & McNamara fallacy  
> Pillar: [Strategy, Game Theory & Institutions](README.md) · [Epistemic Audit](../../EPISTEMIC_AUDIT.md) · [Root](../../README.md)

## Tier S — Hard Laws, Proofs, Filings, Recalls, Exploits & Precedents (34)

### `LOGIC-048` — multi_factor_simpson_reversal (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:python_math_sim`)
- **DON'T:** DO NOT assume adding extra covariates to a statistical model converges monotonically toward the true causal sign of an explanatory variable.
- **WHEN:** Running sequential covariate adjustment or observational regression with multiple potential confounders B_1,...,B_n without an identified causal graph.
- **WHY:** Because n-factor Simpson's Paradox distributions exist for arbitrarily large n, every newly included conditioning factor can flip the sign of the estimated A-to-X effect relative to the previous specification, making robustness checks by adding covariates inconclusive without causal structure.
- **PROOF:** "Simpson's Paradox with Any Given Number of Factors": geometric construction proving that for any positive integer n, a probability distribution exists in which the inferred effect of A on X reverses every single time an additional factor B_i (i=1,...,n) is introduced. ([source](http://arxiv.org/abs/2502.12864v1))

### `LOGIC-053` — binary_paradox_identifiability (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:python_math_sim`)
- **DON'T:** NEVER treat the existence of a binary stratifying variable Z that reverses a binary X-Y association as empirical evidence of a causal confounder by itself.
- **WHEN:** Analyzing contingency tables or subgroup splits between two binary variables X and Y with non-extreme dependence.
- **WHY:** Because a reversing binary partition Z is always mathematically guaranteed to exist for non-extreme binary dependence, discovering a sign-flipping split proves nothing beyond arithmetic possibility unless subject-domain causal structure justifies Z as a real pre-treatment or mechanistic variable.
- **PROOF:** "Viewing Simpson's Paradox": algebraic and geometric proof that for any non-extreme statistical dependence between binary variables X and Y, a third binary variable Z reversing their association can always be algebraically constructed. ([source](http://arxiv.org/abs/1804.07940v1))

### `LOGIC-068` — categorical_logic_toposes (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:lean4_math`)
- **DON'T:** NEVER assume the Law of Excluded Middle or the Axiom of Choice can be freely added to a topos without collapsing its constructive or geometric structure.
- **WHEN:** Working with elementary or smooth toposes as foundations for intuitionistic higher-order logic or synthetic differential geometry.
- **WHY:** An elementary topos natively models higher-order intuitionistic logic (without Choice), and enforcing the Axiom of Choice forces its internal logic to collapse into classical logic; conversely, smooth toposes modeling synthetic differential geometry strictly require the Law of Excluded Middle to fail in order to define the infinitesimal line.
- **PROOF:** Categorical logic results on elementary toposes, Cohen forcing/sheaves, Lawvere's foundations, and smooth toposes for synthetic differential geometry. ([source](https://philosophy.stackexchange.com/questions/1238/what-are-the-major-research-programmes-in-contemporary-logic))

### `LOGIC-103` — criminal_reference_class_conditioning (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:python_math_sim`)
- **DON'T:** DO NOT evaluate domestic-abuse motive using the rate at which abused partners are murdered instead of conditioning on the murder having occurred.
- **WHEN:** Assessing prior-abuse evidence in a homicide trial where the victim has already been killed.
- **WHY:** Using the broad denominator of all abused women makes prior abuse look weakly predictive, whereas conditioning on the actual event—battered women who were murdered—flips the probability of partner culpability to around 90%.
- **PROOF:** Learn Fast critique of the OJ Simpson defense's base-rate framing (~90% of murdered battered women are killed by their partners). ([source](https://www.youtube.com/watch?v=XwAtUhssAoI))

### `LOGIC-104` — rare_event_alternative_hypothesis (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:python_math_sim`)
- **DON'T:** NEVER convict or conclude foul play solely from an astronomically small accidental odds figure without comparing the base rate of the alternative.
- **WHEN:** Weighing expert witness rarity claims (such as 1-in-73-million accidental odds) against an equally rare criminal explanation.
- **WHY:** Treating P(evidence | accident) as proof of guilt without weighing the tiny prior probability of a mother murdering both children guarantees false convictions whenever both competing hypotheses are exceedingly rare.
- **PROOF:** Learn Fast postmortem of the Sally Clark wrongful conviction based on uncalibrated 1-in-73-million crib-death odds. ([source](https://www.youtube.com/watch?v=XwAtUhssAoI))

### `LOGIC-119` — frequentist_inference_multiplicity (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:python_math_sim`)
- **DON'T:** NEVER treat a single p<0.05 test as valid frequentist evidence merely because the analyst ran only one model without fishing across alternatives
- **WHEN:** An analyst defends a p<0.05 finding on a non-preregistered dataset by truthfully insisting they only ran one theoretically motivated test and never went fishing.
- **WHY:** A frequentist p-value measures tail probability across hypothetical datasets y' that could have occurred; when coding, exclusions, or subgroup splits φ(y) are chosen contingently after seeing y, alternative datasets y' would have triggered equally defensible choices φ(y'), creating implicit multiple comparisons across the entire garden of forking paths.
- **PROOF:** Gelman & Loken (2013) contrast preregistered T(y; φ) against data-contingent T(y; φ(y)) in two 2013 Psychological Science studies on ovulation: Beall & Tracy compared days 6–14 to all others and pooled red+pink shirts (excluding 31% for precision while retaining 22% of sample 1 and 9/24 of sample 2 who violated the >5-day criterion), whereas Durante et al. compared days 7–14 to 17–25 (dropping days 1–6, 15–16, 26–28) and pivoted to a single-vs-married interaction. ([source](https://sites.stat.columbia.edu/gelman/research/unpublished/p_hacking.pdf))

### `LOGIC-121` — metascience_predictive_value (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:python_math_sim`)
- **DON'T:** DO NOT treat unusually large effect sizes and tiny p-values in low-pre-study-odds exploratory fields as stronger proof of a real discovery
- **WHEN:** An exploratory, flexible, or small-sample subfield (low pre-study odds R) reports eye-popping relative risks or highly significant p-values that surpass typical domain magnitudes.
- **WHY:** In low-PPV regimes, true signals are scarce or weak, so the tail of published significant estimates is dominated by analytic, reporting, and design bias u; consequently, larger observed effects invert their evidentiary meaning and quantify the magnitude of systemic distortion rather than biological truth.
- **PROOF:** Ioannidis (2005, PLOS Medicine 2(8):e124) proves analytically that in a "null field" (e.g., 60 dietary nutrients claimed to yield RR 1.2–1.4 for a tumor), claimed effect sizes equal the net prevailing bias u, and concludes that subfields claiming the strongest effects are simply those that have sustained the worst biases. ([source](https://buster.zibmt.uni-ulm.de/static/Dokumente/DPV/DPV-Wiss-False-Research-Findings.pdf))

### `LOGIC-113` — experimental_metrology (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT rely on static pre-run delay calibration or blind analysis offsets to clear a timing chain when two unmonitored subsystems can drift in opposite directions.
- **WHEN:** When end-to-end physical pulsing is omitted during live runs and delays between GPS receivers and local timestamp oscillators are treated as fixed constants.
- **WHY:** Two independent hardware faults—a loose optical-fiber connector delaying GPS sync and a drifting oscillator skewing inter-sync timestamps—can push time-of-flight in opposite directions, partially masking each other and surviving internal consistency checks until independent external detectors break the loop.
- **PROOF:** OPERA official verification statement (Feb 23, 2012) & CERN Kyoto update (June 8, 2012): OPERA identified both a faulty optical-fiber GPS link and a master-clock oscillator modifying neutrino TOF in opposite directions; only independent cross-checks by ICARUS, Borexino, and LVD restored consistency with c over the 731,278.0 ± 0.2 m baseline. ([source](https://home.cern/opera-experiment-reports-anomaly-in-flight-time-of-neutrinos-from-cern-to-gran-sasso/))

### `LOGIC-118` — replication_epistemology (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT assume Bayesian reanalysis or conceptual replications neutralize researcher degrees of freedom when analytic choices remain unfixed
- **WHEN:** Reviewers or authors propose replacing p-values with Bayes factors or confirming an exploratory finding via a modified "conceptual replication" using different measures or conditions.
- **WHY:** Unlike exact replications, conceptual replications impose no binding constraint to keep the same exclusion rules, covariates, or dependent variables across studies, while Bayesian priors introduce additional subjective parameters that expand rather than shrink the analyst's searchable hypothesis space.
- **PROOF:** Simmons, Nelson & Simonsohn (2011, "Nonsolutions", p. 1365) explicitly show Bayesian modeling adds prior-distribution choices and a second suite of tests alongside frequentist ones, and demonstrate via their own Studies 1 and 2 how "conceptual replication" let them switch outcomes from subjective age ("Hot Potato", p=.033) to birth date ("When I'm Sixty-Four", p=.040) while dropping measures that failed (p=.168). ([source](https://dmg5c1valy4me.cloudfront.net/wp-content/uploads/2020/09/08145800/simmons-nelson-simonsohn-false_positive_statistics-psycholsci2011.pdf))

### `LOGIC-124` — interrogation_mechanics (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER use "bluff" claims about unanalyzed physical, video, or log evidence expecting only guilty targets to capitulate
- **WHEN:** When an investigator implies that pending lab tests, audit logs, or camera footage will objectively resolve guilt if the suspect confesses now
- **WHY:** Unlike guilty actors, innocent targets treat future objective review as a guaranteed rescue mechanism; the bluff removes perceived long-term risk and makes immediate false compliance appear to be the fastest escape from acute interrogation stress.
- **PROOF:** In three experiments by Perillo & Kassin (2011) cited in Kassin (2012), innocent participants falsely confessed at substantially higher rates when told keystrokes or surveillance video had been recorded for later review, explaining that the bluff implied eventual exoneration. ([source](https://www.innocenceproject.org/wp-content/uploads/2016/05/Kassin-2012.pdf))

### `LOGIC-125` — interrogation_mechanics (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER deploy moral minimization themes—framing an act as accidental, provoked, or impulsive—as a "non-coercive" alternative to leniency bargains
- **WHEN:** When an interviewer shifts from confronting a suspect to offering sympathetic excuses or face-saving motives for an alleged offense
- **WHY:** Minimization operates via pragmatic implication: targets reliably infer reduced sentencing or immunity in exchange for admission, replicating the false-confession yield of explicit promises while remaining legally disguised as rapport-building.
- **PROOF:** Kassin & McNall (1991) and Russano, Meissner, Narchet & Kassin (2005) cited in Kassin (2008) showed that minimization remarks lowered expected punishment to the same degree as explicit offers of leniency and sharply increased false confessions from innocent subjects. ([source](https://saulkassin.org/wp-content/uploads/2024/06/Kassin-2008-APS-CD.pdf))

### `LOGIC-126` — evidence_contamination (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT treat accurate nonpublic crime details inside a confession as independent proof of the suspect's guilty knowledge
- **WHEN:** When evaluating a retracted confession whose vivid narrative, sketches, or nonpublic crime-scene facts match physical evidence
- **WHY:** Without start-to-finish uncontaminated transcripts, leading questions, crime-scene photos, and coached rehearsals leak inside facts to innocent suspects, producing "Hollywood production" narratives that masquerade as dependent corroboration.
- **PROOF:** Garrett (2010) found 36 of 38 Innocence Project DNA-exonerated false confessions contained accurate nonpublic crime facts leaked during questioning (e.g., Barry Laughman, imprisoned 16 years), and Appleby, Hasel & Kassin (2011) showed 100% of 20 false confessions contained rich visual/spatial/victim details and 80% stated motives. ([source](https://www.innocenceproject.org/wp-content/uploads/2016/05/Kassin-2012.pdf))

### `LOGIC-127` — corroboration_inflation (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER disclose a suspect's confession or accusation status to forensic lab examiners, eyewitnesses, or alibi witnesses before independent testing and recall
- **WHEN:** When sequencing forensic pattern analysis (prints, DNA mixtures, handwriting, polygraphs), witness lineups, or alibi interviews after an interrogation admission
- **WHY:** Knowledge of a confession induces top-down forensic confirmation bias in ambiguous judgments and flips lay witnesses and alibis—manufacturing "corroboration inflation" that destroys the evidentiary independence assumed by pretrial corroboration and appellate harmless-error rules.
- **PROOF:** Kassin, Bogart & Kerner (2012) analyzed 241 DNA exonerations and found 78% of false-confession cases had additional errors (63% invalid forensics, 29% mistaken eyewitnesses, 19% informants; confession obtained first in 65% of multi-error cases); Hasel & Kassin (2009) showed 61% of witnesses altered lineup IDs when told another person confessed, and Dror & Charlton (2006) documented 17% fingerprint judgment reversals. ([source](https://www.innocenceproject.org/wp-content/uploads/2016/05/Kassin-2012.pdf))

### `LOGIC-128` — judicial_cognition (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT rely on judicial limiting instructions, juror skepticism, or even post-hoc DNA exclusions to neutralize an admitted coerced confession
- **WHEN:** When assessing whether an improperly obtained or coerced confession can be weighed neutrally by fact-finders or deemed "harmless error" on appeal
- **WHY:** Human cognition treats statements against self-interest as Spinozan default truth and commits correspondence bias, making confessions functionally un-discountable even by trained judges and prompting prosecutors to fabricate ad-hoc narratives around exculpatory DNA.
- **PROOF:** Wallace & Kassin (2012) tested 132 judges across three states: despite ruling a 15-hour screamed/gun-waved confession involuntary (only 29% admissible vs. 84% low-pressure), weak-evidence conviction votes jumped from 17% (no confession) to 69% (high-pressure); Appleby & Kassin (2011) showed community conviction votes rose from 14% to 45% when prosecutors invented theories reconciling confessions with excluding DNA (as in the 1989 Central Park Five and Bruce Godschalk cases). ([source](https://www.innocenceproject.org/wp-content/uploads/2016/05/Kassin-2012.pdf))

### `LOGIC-112` — experimental_metrology (`DIAMOND-S3` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** NEVER validate an anomalous physics timing result by re-running with a different beam pulse profile through the exact same unbypassed clock-distribution link.
- **WHEN:** When a precision time-of-flight or synchronization experiment yields a multi-sigma anomaly and the team tests an alternative upstream waveform profile.
- **WHY:** Changing only the upstream signal structure (such as switching from 10.5 microsecond extractions to short bunched beams) leaves downstream common-mode hardware paths untouched, so an identical timing offset reappears with tighter statistical error bars and creates false independent confirmation.
- **PROOF:** OPERA Collaboration & CERN (2011–2012): initial 60.7 ± 6.9 (stat.) ± 7.4 (sys.) ns superluminal neutrino claim across >15,000 events persisted in the late-2011 bunched-beam test at 62.1 ± 3.7 (stat.) +8.3/-5.9 (sys.) ns because both runs shared the same faulty optical fiber link to the Gran Sasso master clock. ([source](https://www.physik.uni-hamburg.de/iexp/gruppe-hagner/pdf/torben-ferber-opera-velocity.pdf))

### `LOGIC-049` — common_cause_conditioning (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:python_math_sim`)
- **DON'T:** DO NOT marginalize over a binary third variable B instead of conditioning on B when B and a quaternary variable A share an unobserved minimal binary common cause C.
- **WHEN:** Resolving a Simpson's paradox reversal between events a_1 and a_2 across variable B (binary or 3-variable Gaussian setup) when an unobserved common cause C screens out A from B.
- **WHY:** When C is an unobserved minimal common cause screening A from B, marginalizing over B destroys the directional alignment with C-conditioning, whereas conditioning on B is mathematically guaranteed to recover the same association direction as conditioning on any valid binary common cause C.
- **PROOF:** "Resolution of Simpson's paradox via the common cause principle": proven for minimal binary B, binary C, and quaternary A (and 3 continuous Gaussian variables A_1, A_2, B) that conditioning over any screening binary common cause C gives the same association direction as conditioning over B. ([source](http://arxiv.org/abs/2403.00957v2))

### `LOGIC-055` — trial_unobserved_confounding (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:python_math_sim`)
- **DON'T:** DO NOT treat uniform treatment-effect agreement across all state combinations of observed covariates in a trial as proof against unobserved confounding reversal.
- **WHEN:** Interpreting subgroup-consistent positive or negative effects across arbitrarily many measured covariates in medical or controlled trials with residual unmeasured confounding risk.
- **WHY:** Exhaustive stratification over all measured variables provides zero mathematical immunity against Simpson's paradox: a single unmeasured lurking variable can partition every observed stratum so that every resulting sub-stratum reverses the uniform conclusion.
- **PROOF:** "Simpson's Paradox and the implications for medical trials": constructive demonstration that for any number of observed variables, a trial uniformly showing treatment efficacy in every state combination can invert to show inefficacy in every state combination once an unobserved confounder is added. ([source](http://arxiv.org/abs/1912.01422v1))

### `LOGIC-057` — directed_network_assortativity_reversal (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:python_math_sim`)
- **DON'T:** DO NOT infer disassortative degree mixing in growing directed networks from undirected degree-correlation summaries that ignore link direction.
- **WHEN:** Measuring degree-degree mixing patterns in directed growing graphs (such as preferential-attachment, fitness networks, or the World Wide Web) to model resilience, epidemics, or synchronization.
- **WHY:** Collapsing directed edges into undirected mixing statistics pools in-degree and out-degree strata with differing sizes and weights, producing a Simpson's paradox sign flip from positive directed correlation to spurious disassortativity and corrupting downstream dynamical predictions.
- **PROOF:** "Mixing properties of growing networks and the Simpson's paradox": analytical calculations and simulations for preferential-attachment and fitness models prove undirected aggregation induces spurious disassortativity via Simpson's paradox despite genuine positive directed correlations. ([source](http://arxiv.org/abs/cond-mat/0506509v2))

### `LOGIC-064` — probability_infinite_trials (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:lean4_math`)
- **DON'T:** NEVER equate probability-1 ('almost surely') outcomes in an infinite trial sequence with deterministic necessity or impossibility of the complement.
- **WHEN:** Evaluating infinite-horizon random processes such as infinite coin flips or the infinite monkeys on a typewriter thought experiment.
- **WHY:** As trials approach infinity, the failure probability drops to 0 in the limit (1/X -> 0), making an event like typing Hamlet or flipping at least one heads occur 'almost surely' with probability 1, yet the single all-tails infinite sequence remains a coherent, non-impossible outcome in the sample space.
- **PROOF:** Philosophy.SE question on infinite timelines, the gambler's fallacy, and the infinite monkeys/coin-flip 'almost surely' vs. impossibility distinction. ([source](https://philosophy.stackexchange.com/questions/69911/isnt-the-notion-that-everything-will-occur-in-an-infinite-timeline-an-example-o))

### `LOGIC-066` — formal_logic_consequence (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:lean4_math`)
- **DON'T:** NEVER conflate the truth-functional material conditional (φ → ψ) with the meta-logical entailment relation (Γ ⊨ ψ) across interpretations.
- **WHEN:** Evaluating conditional claims, programming boolean logic analogues, or translating between classical and non-classical logics (intuitionistic, paraconsistent, relevantist).
- **WHY:** In classical bivalent logic, (φ → ψ) reduces to (¬φ ∨ ψ) and short-circuits to true whenever φ is false, whereas (Γ ⊨ ψ) requires every arbitrary interpretation making all premises in Γ true to also make ψ true; furthermore, both characterizations diverge in intuitionistic, paraconsistent, and relevantist systems.
- **PROOF:** Philosophy.SE analysis of classical bivalent implication (¬φ ∨ ψ) vs. semantic entailment (Γ ⊨ ψ) and non-classical logic divergences. ([source](https://philosophy.stackexchange.com/questions/12816/difference-between-implication-conditional-and-logical-entailment))

### `LOGIC-071` — constructive_negation_rules (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:lean4_math`)
- **DON'T:** DO NOT treat reductio ad absurdum (¬-Introduction) and indirect proof (¬-Elimination) as interchangeable across classical and constructive proof systems.
- **WHEN:** Formalizing proofs by contradiction in natural deduction or verifying whether a derivation remains valid in intuitionistic logic.
- **WHY:** Assuming P to derive Q ∧ ¬Q and concluding ¬P is ¬-Introduction (RAA), whereas assuming ¬P to derive Q ∧ ¬Q and concluding P is ¬-Elimination (indirect proof); stripping ¬-Elimination from classical propositional natural deduction produces intuitionistic logic (equivalent to dropping P ∨ ¬P), so indirect proofs fail constructively.
- **PROOF:** Natural deduction rule separation showing classical propositional logic minus ¬-Elimination (indirect proof) collapses to intuitionistic logic. ([source](https://philosophy.stackexchange.com/questions/561/what-is-the-difference-between-reductio-ad-absurdum-and-proof-by-contradictio))

### `LOGIC-074` — paradox_explosion_tradeoff (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:lean4_math`)
- **DON'T:** NEVER attempt to support an unrestricted, self-referential truth predicate inside classical logic without triggering triviality via Explosion.
- **WHEN:** Designing formal systems intended to represent the Liar Paradox directly without semantic stratification or truth-value restrictions.
- **WHY:** Classical logic combines unrestricted bivalent inference with the Principle of Explosion and Law of Excluded Middle; representing the Liar sentence produces a contradiction that explodes into arbitrary theorems unless you either restrict which propositions truth applies to or weaken logic to non-classical systems (like Basic De Morgan / FDE) that drop Excluded Middle or Explosion as axioms.
- **PROOF:** Hartry Field, Saving Truth from Paradox (2009), splitting Liar resolution into truth-restriction vs. weakening Classical Logic to De Morgan (BDM/FDE) systems. ([source](https://philosophy.stackexchange.com/questions/6431/what-formal-logical-systems-resolve-the-liar-paradox))

### `LOGIC-098` — rare_disease_screening_calibration (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:python_math_sim`)
- **DON'T:** DO NOT treat a positive result on a 99%-accurate test as strong evidence of infection when condition prevalence is 1 in 10,000.
- **WHEN:** Interpreting single-test positive results during population-wide screening for ultra-rare medical conditions.
- **WHY:** A 1% false-positive rate across the 9,999 healthy individuals generates roughly 100 false alarms for every 1 true case, dragging the true posterior probability of having the rare disease below 1% despite 99% test accuracy.
- **PROOF:** Learn Fast breakdown of a 99%-accurate medical test applied to a 1-in-10,000 prevalence condition yielding <1% true probability. ([source](https://www.youtube.com/watch?v=XwAtUhssAoI))

### `LOGIC-100` — low_prevalence_field_testing (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:python_math_sim`)
- **DON'T:** DO NOT presume guilt or impairment from a lone positive 95%-accurate breathalyzer reading during random stops at a 1-in-1,000 base rate.
- **WHEN:** Screening random motorists or unselected populations where true positives occur around 0.1% of encounters.
- **WHY:** Across 1,000 drivers, a 5% false-positive rate flags about 50 of the 999 sober drivers alongside 1 actually drunk driver, diluting the positive predictive value of a positive blow to roughly 1 in 51 (about 2%).
- **PROOF:** Learn Fast natural-frequency calculation of a 95%-accurate breathalyzer at a 1-in-1,000 drunk-driver base rate yielding 2% posterior probability. ([source](https://www.youtube.com/watch?v=XwAtUhssAoI))

### `LOGIC-101` — mass_surveillance_alert_triage (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:python_math_sim`)
- **DON'T:** NEVER deploy a 99%-accurate biometric or facial-recognition classifier citywide without accounting for false-alarm volume at scale.
- **WHEN:** Running automated threat detection across a population of 1,000,000 civilians to locate roughly 100 actual targets.
- **WHY:** Catching 99 of 100 targets simultaneously misflags 1% of the 999,900 innocent civilians, generating nearly 10,000 false alarms that overwhelm investigators and bury real alerts under a 100:1 noise ratio.
- **PROOF:** Learn Fast city-scale facial recognition model (1,000,000 population, 100 targets, 99% accuracy -> ~10,000 false alarms vs 99 hits). ([source](https://www.youtube.com/watch?v=XwAtUhssAoI))

### `LOGIC-102` — forensic_prosecutors_fallacy (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:python_math_sim`)
- **DON'T:** NEVER equate the probability of a random person's DNA matching crime-scene evidence with the probability that the defendant is innocent.
- **WHEN:** Presenting or evaluating forensic match statistics in criminal trials, especially across large metropolitan suspect pools.
- **WHY:** Confusing P(match | innocent) with P(innocent | match) erases the pool of potential false matches; as highlighted in the OJ Simpson blood-match argument, even a small match rate still yields a football stadium full of matching Los Angeles residents.
- **PROOF:** Learn Fast forensic reasoning breakdown of the prosecutor's fallacy and blood-match base-rate arguments in the OJ Simpson trial. ([source](https://www.youtube.com/watch?v=XwAtUhssAoI))

### `LOGIC-106` — prior_vs_witness_reliability_triage (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:python_math_sim`)
- **DON'T:** NEVER let an 80%-accurate eyewitness or binary sensor override a 90% population base rate when judging which class is more likely.
- **WHEN:** Making a binary classification decision under noisy observation (such as identifying a dark-hour hit-and-run taxi or reading a medical test) where the prior exceeds sensor accuracy.
- **WHY:** In a city with 90 blue and 10 green cabs, an 80%-accurate witness reporting green hits 8 true greens but misidentifies 18 blue cabs, making the majority class over twice as likely; neglecting this caused two-thirds of doctors in a study to pick the wrong binary answer.
- **PROOF:** Deciderata analysis of the blue/green taxi problem (18 false blue vs 8 true green) and cited physician study where 2/3 failed binary test triage. ([source](https://www.youtube.com/watch?v=YuURK_q2NR8))

### `LOGIC-108` — clinical_outcome_aggregation_bias (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:python_math_sim`)
- **DON'T:** NEVER select a hospital, vendor, or treatment provider using aggregate survival rates without stratifying by incoming case severity.
- **WHEN:** Comparing overall performance metrics (e.g., 900/1000 vs 800/1000 survivors) across institutions with different patient intake mixes.
- **WHY:** Simpson's paradox allows an inferior provider (Hospital A) to post a higher aggregate rate solely by admitting mostly low-risk patients (900 good-health vs 100 poor-health), while Hospital B outperforms in both poor-health (52.5% vs 30%) and good-health (>98%) subgroups.
- **PROOF:** TED-Ed (Mark Liddell) hospital surgery breakdown showing Hospital B beats Hospital A in every health tier despite lower aggregate survival (800 vs 900/1000). ([source](https://www.youtube.com/watch?v=sxYrzzy3cq8))

### `LOGIC-109` — longitudinal_survival_confounding (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:python_math_sim`)
- **DON'T:** NEVER publish or act on aggregate multi-decade survival comparisons between lifestyle cohorts without stratifying by participant age.
- **WHEN:** Evaluating observational cohort studies spanning decades (such as 20-year smoker vs nonsmoker mortality trials).
- **WHY:** Age acts as a lurking variable that can invert the true causal signal; a 20-year UK study made smokers appear to outlive nonsmokers only because the nonsmoker cohort was significantly older at baseline and died of age-related causes.
- **PROOF:** TED-Ed (Mark Liddell) example of the 20-year UK smoking study where unstratified age differences inverted survival rates. ([source](https://www.youtube.com/watch?v=sxYrzzy3cq8))

### `LOGIC-110` — disparate_impact_lurking_variables (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:python_math_sim`)
- **DON'T:** DO NOT declare zero racial or demographic disparity from aggregate sentencing statistics without testing conditional victim or case-type subgroups.
- **WHEN:** Auditing legal sentencing, lending, or policy datasets where cases cluster within subgroups that carry different baseline penalties.
- **WHY:** In Florida death-penalty data, aggregate rates hid anti-Black defendant disparity (making white defendants look slightly more likely to receive death sentences) because white-victim homicides drew far more death sentences and most murders were intra-racial, reversing the trend inside every victim-race stratum.
- **PROOF:** TED-Ed (Mark Liddell) citation of Florida death-penalty sentencing data reversed by victim-race stratification. ([source](https://www.youtube.com/watch?v=sxYrzzy3cq8))

### `LOGIC-120` — causal_bayesian_networks (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:python_math_sim`)
- **DON'T:** DO NOT adjust for or stratify on variables affected by both exposure and outcome, or analyze testing-selected cohorts with occupational confounders, without a causal DAG
- **WHEN:** An observational dataset combines non-random selection (such as routine healthcare-worker testing plus severe-symptom testing) with risk factors correlated with the tested occupation.
- **WHY:** Combining a selection collider with a confounder creates double sign-reversal: traits enriched in routinely tested healthy workers (stress, close patient contact) appear protective against severe outcomes even when they double true disease risk, invalidating standard regression without explicit causal structure.
- **PROOF:** Fenton (2020, arXiv:2005.08608) simulates a realistic causal Bayesian network (5% healthcare workers, 14% vs 28% smoking) showing that conditioning on COVID-19 testing flips a true +2% relative smoking risk into apparent protection (15% vs 17% severe COVID), flips stress (higher in healthcare workers, true risk 5.52% vs 5.02%) to 10.6% vs 15.9%, and flips "close contact with COVID-19 patients" (2× true risk) into apparent protection (6.6% vs 7.9%). ([source](https://arxiv.org/abs/2005.08608))

### `LOGIC-116` — electrochemical_calorimetry (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT infer anomalous nuclear excess heat from open-cell electrolysis calorimetry where evolved deuterium and oxygen gases escape unmeasured or recombine unpredictably.
- **WHEN:** When computing energy balance (Pout = Pin - P_f,D2O) in an electrochemical cell claiming MeV-scale nuclear reactions from small percentage thermal residuals.
- **WHY:** In open cells, assuming zero O2/D2 gas recombination biases inferred excess power upward by up to 1.527 V * I while small residuals over input power fall inside calibration drift; without closed-system mass/energy balance and commensurate nuclear byproducts, chemical artifacts masquerade as nuclear output.
- **PROOF:** U.S. DOE ERAB 1989 Report & 2004 LENR Review (ARPA-E 2021 summary): 13 of 18 surveyed experiments showed no excess heat, most positive claims used open cells, reported ~1 W heat lacked the ~10^12 atoms/s of 3He/4He/3H/n required by D-D branching ratios, and 2004 4He signals in 5/16 heat cells hovered near apparatus background. ([source](https://arpa-e.energy.gov/sites/default/files/migrated/2021LENR_workshop_Greco.pdf))

### `LOGIC-122` — forensic_epistemology (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER use Reid-style behavioral deception cues or demeanor interviews to gatekeep guilt or trigger accusatory interrogation
- **WHEN:** When screening suspects, interviewees, or employees in pre-accusatory interviews based on eye contact, posture, pauses, or fidgeting
- **WHY:** Verbal and nonverbal anxiety cues touted by interrogation manuals have negligible diagnostic validity; training on them replaces calibrated base-rate judgment with illusory confidence, misclassifying truthful but anxious subjects for coercive interrogation.
- **PROOF:** Kassin & Fong (1999), Meissner & Kassin (2002), and Hartwig & Bond's (2014) meta-analysis of 144 samples (9,380 speakers, 26,866 messages) reported in Kassin (2014) show lie-detection accuracy sits near 54% while Reid-trained observers become significantly less accurate, overconfident, and biased toward presuming guilt. ([source](https://saulkassin.org/wp-content/uploads/2024/06/Kassin-2014-PIBBS-review.pdf))

### `LOGIC-114` — foreground_modeling (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** NEVER claim discovery of a faint cosmological signal from a single-frequency sky patch by subtracting foregrounds estimated from external unpublished plots instead of in-band multi-frequency maps.
- **WHEN:** When an astrophysical detector cannot directly measure the confounding foreground spectrum (such as polarized Galactic dust) inside its own observing band.
- **WHY:** Thermal emission from magnetized dust grains produces curl-like B-mode polarization that mimics primordial gravitational waves identically at a single frequency; extrapolating low-dust assumptions from prior surveys or preliminary public slides systematically underestimates dust power in supposedly clean sky patches.
- **PROOF:** BICEP2 / Keck Array & ESA Planck Joint Analysis (PRL Vol. 114 Issue 10, March 2015 & ESA Jan 30, 2015): BICEP2's March 17, 2014 inflation claim collapsed once Planck's 353 GHz polarized dust maps were cross-correlated with BICEP2's Southern-sky patch, leaving no conclusive evidence of primordial gravitational waves. ([source](https://www.esa.int/articles/about-us/directorates/science/planck/planck-gravitational-waves-remain-elusive))

## Tier A — Empirical Failure Modes & Postmortems (27)

### `LOGIC-093` — formal_systems_incompleteness (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:lean4_math`)
- **DON'T:** NEVER conflate Gödel's syntactic unprovability with semantic "unprovable truth" without separately specifying an intended interpretation and omega-consistency.
- **WHEN:** When invoking Gödel's First Incompleteness Theorem for any effectively axiomatized formal theory T extending Robinson Arithmetic Q.
- **WHY:** Gödel's original syntactic theorem establishes only symbol-manipulation limits—consistency blocks proving G, and omega-consistency blocks proving ¬G—containing zero semantic notion of "truth"; calling G an "unprovable truth" requires an external semantic commitment to an intended model of T.
- **PROOF:** Syntactic Gödel First Incompleteness Theorem over Robinson Arithmetic Q (consistency vs. omega-consistency) vs. Kleene (1967) semantic formulation on Philosophy SE #305 ([source](https://philosophy.stackexchange.com/questions/305/what-are-the-philosophical-implications-of-g%c3%b6dels-first-incompleteness-theorem))

### `LOGIC-111` — arbitrary_subgroup_stratification (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:python_math_sim`)
- **DON'T:** NEVER blindly trust disaggregated subgroup metrics over overall totals when the grouping categories are arbitrary or causally irrelevant.
- **WHEN:** Investigating potential Simpson's paradox reversals by slicing datasets across candidate demographic or operational dimensions.
- **WHY:** Data can be partitioned in endless ways; splitting on spurious or misleading categories manufactures artificial reversals, making unstratified overall numbers more faithful than an arbitrary breakdown.
- **PROOF:** TED-Ed (Mark Liddell) warning that arbitrary category splits can mislead worse than aggregate totals when avoiding Simpson's paradox. ([source](https://www.youtube.com/watch?v=sxYrzzy3cq8))

### `LOGIC-083` — skepticism_semantic_externalism (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER invoke Wittgenstein's Private Language Argument or Semantic Externalism to prove you are not currently dreaming or hallucinating.
- **WHEN:** When countering radical Cartesian dreaming, demon, or brain-in-a-vat skepticism about present-moment sensory experience.
- **WHY:** Both arguments prove only that a language user cannot have always been deceived—because word correctness and shared reference require a common external world during language acquisition—leaving present-tense localized dreaming or hallucination completely unrefuted.
- **PROOF:** Wittgenstein's Private Language Argument (Philosophical Investigations) and Semantic Externalism (Davidson, Putnam, Burge, Kripke) scope limit on Philosophy SE #24 ([source](https://philosophy.stackexchange.com/questions/24/how-does-one-know-one-is-not-dreaming))

### `LOGIC-129` — procedural_transparency (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER record only the final confession recap or frame the camera solely on the suspect instead of an equal-focus full-session recording
- **WHEN:** When designing custodial interview recording protocols or auditing recorded admissions for voluntariness and contamination
- **WHY:** Suspect-focused framing creates an illusory dispositional attribution bias while omitting pre-confession minimization and fact-leakage—locking innocent confessors into hopeless trials or coerced guilty pleas that forfeit appellate review.
- **PROOF:** Lassiter et al. (2002, 2007) cited in Kassin (2014) demonstrated that suspect-only camera angles obscure coercion and bias verdicts regardless of viewer expertise; Innocence Project data on 289 DNA exonerations in Kassin (2012) showed false confessors pled guilty at 25.97% vs. 3.78% for non-confessing exonerees, while Drizin & Leo (2004) found 81% of innocent confessors who went to trial were convicted. ([source](https://www.innocenceproject.org/wp-content/uploads/2016/05/Kassin-2012.pdf))

### `LOGIC-132` — methodological_epistemology (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT cite Festinger's 1956 Seekers case as clean proof of universal post-disconfirmation proselytizing without auditing observer contamination and baseline behavior
- **WHEN:** When modeling belief-perseverance interventions or citing single-case field studies to predict how real-world cults or communities react to failed forecasts
- **WHY:** Covert participant-observers who validate group norms and omit pre-event baselines can co-produce the very proselytizing spike they claim to discover, inflating confidence in an N=1 observational claim.
- **PROOF:** Atticus Li's archival audit of Festinger, Riecken & Schachter (1956) and Stone (2000) notes the Lake City study observed <12 core members (Oct 1954–Jan 1955) with covert researchers who voiced agreement, were treated as receiving confirmatory messages, and lacked baseline comparison against pre-Dec 21 press outreach. ([source](https://atticusli.com/replication-crisis/festinger-when-prophecy-fails/))

### `LOGIC-050` — federated_simpson_aggregation (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:ml_eval_repro`)
- **DON'T:** NEVER rely on standard client-server parameter alignment or control-variate drift correction alone to aggregate federated learning models across Simpson's Paradox client distributions.
- **WHEN:** Training federated learning models where local client subsets exhibit opposite or vanished feature-label trends relative to the pooled global distribution.
- **WHY:** Standard Non-IID FL methods assume local gradients only suffer variance or covariate shift around a shared trend; when local subset trends invert the global trend, naive parameter aggregation yields a global model that misrepresents the true global data distribution unless local critical factors are counterfactually aligned and decorrelated.
- **PROOF:** "FedCFA: Alleviating Simpson's Paradox in Model Aggregation with Counterfactual Federated Learning": benchmarked across six datasets showing existing Non-IID FL alignment/control-variate methods perform mediocrely under Simpson's Paradox unless augmented with counterfactual factor replacement and factor decorrelation (FDC) loss. ([source](http://arxiv.org/abs/2412.18904v1))

### `LOGIC-051` — paradox_discovery_redundancy (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:python_math_sim`)
- **DON'T:** DO NOT report or rank raw multidimensional Simpson's paradox discoveries without deduplicating sibling-child, separator, and statistic-equivalent splits.
- **WHEN:** Automated mining of multidimensional tabular datasets for sub-population trend reversals across large attribute hierarchies.
- **WHY:** Equivalent subset selections, identical sub-population partitions, and correlated outcome variables generate >40% duplicate paradox alerts that waste up to 60% of search compute and drown out structurally robust reversals under data perturbation.
- **PROOF:** "Finding Non-Redundant Simpson's Paradox from Multidimensional Data": experiments on real-world datasets show >40% of discovered multidimensional paradoxes are redundant across those three equivalence classes, and redundancy-aware pruning cuts runtime by up to 60%. ([source](http://arxiv.org/abs/2511.00748v1))

### `LOGIC-052` — retrieval_benchmark_survivorship_bias (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:ml_eval_repro`)
- **DON'T:** DO NOT train or evaluate retrieval and QA models on benchmark subsets that discard unanswered queries as unanswerable without auditing collection coverage.
- **WHEN:** Building, training, or scoring neural rankers and QA systems on human-annotated passage datasets where queries without annotated positives were dropped.
- **WHY:** Dropping hard-to-annotate valid queries biases the dataset toward easy information-need types, artificially inflating absolute evaluation metrics and starving trained models of harder query distributions, which degrades real-world transfer and completeness-adjusted accuracy.
- **PROOF:** "On Survivorship Bias in MS MARCO": MS MARCO discarded 38-45% of queries lacking annotator-found answers despite ~2/3 being answerable via modern ranking; simulating higher survivorship bias cuts model scores by up to 9.9% on fuller annotations and 3.5% in zero-shot transfer. ([source](http://arxiv.org/abs/2204.12852v1))

### `LOGIC-059` — mt_aggregation_level_paradox (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:ml_eval_repro`)
- **DON'T:** DO NOT evaluate or rule out the accuracy-fluency tradeoff in machine translation using corpus-level aggregate quality correlations.
- **WHEN:** Benchmarking machine translation quality dimensions or analyzing whether adequacy/accuracy and fluency compete in decoding or human evaluation.
- **WHY:** Across heterogeneous documents or systems, overall translation capability drives both accuracy and fluency upward at the corpus level, masking the genuine per-sentence tradeoff where capturing fine source detail degrades target-language fluency.
- **PROOF:** "Simpson's Paradox and the Accuracy-Fluency Tradeoff in Translation": demonstrates that accuracy and fluency correlate positively at the corpus level (explaining Callison-Burch et al., 2007 rater findings) while negatively trading off at the individual source-segment level. ([source](http://arxiv.org/abs/2402.12690v2))

### `LOGIC-061` — association_rule_simpson_masking (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:python_math_sim`)
- **DON'T:** NEVER apply classical unweighted association-rule measures assuming customer homogeneity directly to pooled multi-location brick-and-mortar retail transaction data.
- **WHEN:** When discovering purchasing association rules across brick-and-mortar retail stores located in geographically and demographically diverse areas.
- **WHY:** Classical association-rule metrics assume a homogeneous customer population, so aggregating transactions across demographically and geographically heterogeneous stores triggers Simpson's paradox that cancels or hides genuine subgroup association rules, requiring subgroup-weighted entropy measures to recover them.
- **PROOF:** Modified Entropy Measure for Detection of Association Rules Under Simpson's Paradox Context (real-world case study of a major fashion-goods brick-and-mortar retailer where standard measures failed to detect rules hidden by geographic and demographic diversity) ([source](http://arxiv.org/abs/1210.1288v1))

### `LOGIC-062` — population_median_survivorship_inversion (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:python_math_sim`)
- **DON'T:** DO NOT infer individual protoplanetary disc mass growth or stationary mass distributions from an observed temporal increase in the median mass of surviving discs.
- **WHEN:** When analyzing observed mass-distribution evolution across protoplanetary disc populations undergoing turbulence-driven viscous accretion and inside-out internal photoevaporative dispersal.
- **WHY:** Rapid photoevaporative removal of low-mass discs preferentially truncates the light end of the population, driving an apparent upward shift in the surviving cohort's median mass even though individual discs are losing mass—an inversion that persists both when disc properties are independent and when correlated with stellar mass.
- **PROOF:** The survivorship bias of protoplanetary disc populations (population synthesis and numerical simulations showing rapid removal of light discs raises surviving median disc mass under viscous-photoevaporative inside-out dispersal) ([source](http://arxiv.org/abs/2505.05578v1))

### `LOGIC-063` — cohort_metric_survivorship_asymmetry (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:python_math_sim`)
- **DON'T:** NEVER assume survivorship bias shifts all population summary medians identically or use median accretion rate evolution to capture the inside-out photoevaporation survivorship signature.
- **WHEN:** When using population synthesis summary statistics in large protoplanetary disc surveys to distinguish viscous-photoevaporative evolution from MHD wind-driven accretion.
- **WHY:** Under viscous-photoevaporative inside-out dispersal, selective loss of light discs causes surviving median disc mass to increase over time (a signature rarely seen in MHD wind-driven accretion), whereas median accretion rate decreases monotonically with time and masks this survivorship bias.
- **PROOF:** The survivorship bias of protoplanetary disc populations (numerical verification showing median disc mass rises via light-disc removal under inside-out photoevaporation while median accretion rate decreases with time) ([source](http://arxiv.org/abs/2505.05578v1))

### `LOGIC-028` — epistemic_tinkering_and_optionality (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** Do NOT suppress or heavily penalize small, bounded-cost mistakes in experimentation or tinkering.
- **WHEN:** Designing social, organizational, or innovation incentives under fat-tailed uncertainty.
- **WHY:** Anything of small cost acts as an option purchase that buys information and discovery; penalizing small errors suppresses decentralized learning while concentrating fragility into rare, catastrophic failures.
- **PROOF:** Nassim Nicholas Taleb, 'Black Swans, Fragility, and Mistakes' (03-May-2010), arguing that small mistakes are low-cost discovery options ('price for an option, price for information') whereas large mistakes are crippling. ([source](https://www.youtube.com/watch?v=J2g0atBzmW0))

### `LOGIC-069` — probabilistic_falsifiability (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT treat statistical idealizations like 'this coin is fair' as empirically falsifiable in finite time by observing physical coin tosses.
- **WHEN:** Testing probabilistic claims about ideal random processes against finite sequences of physical observations.
- **WHY:** Asking if 'this coin is fair' is falsifiable confuses two distinct pictures (Wittgenstein, Philosophical Investigations §193–§195): fairness refers to the symbolic rule of an ideal 50-50 process over all infinite future flips, not a physical property of the copper disc, and any arbitrarily long finite run of heads retains nonzero probability.
- **PROOF:** Wittgenstein's Philosophical Investigations §193–§195 critique applied to falsifying the fairness of a physical coin in finite flips. ([source](https://philosophy.stackexchange.com/questions/412/is-the-claim-this-coin-is-fair-falsifiable))

### `LOGIC-073` — computational_legal_formalism (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT encode statutory law in classical, monotonic formal logic under the assumption that statutes are self-contained and truth-values are time-invariant.
- **WHEN:** Translating real legislation into executable logic programs (such as Prolog) or automated statutory consistency checkers.
- **WHY:** As Imperial College's Prolog formalization of the British Nationality Act 1981 demonstrated, real statutes depend on unstated legal background knowledge, counterfactual conditionals, temporal event reasoning, non-monotonic default rules for discretionary waivers (e.g., by the Home Secretary), and retroactive effects that flip whether a proposition was true at an earlier time t.
- **PROOF:** Imperial College Prolog formalization of the British Nationality Act 1981, Communications of the ACM, Vol. 29 No. 5 (May 1986), pp. 370–385. ([source](https://philosophy.stackexchange.com/questions/102927/could-law-be-written-in-formal-logic))

### `LOGIC-080` — philosophy_of_language_reference (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER substitute co-referential names inside belief attributions assuming truth preserves across both names.
- **WHEN:** When evaluating epistemic consistency across statements using distinct names for the same referent.
- **WHY:** As in the Greeks' beliefs about Hesperus (evening star) and Phosphorus (morning star) before recognizing both name Venus, Frege and Kripke's naming puzzles show belief contexts block extensional substitution.
- **PROOF:** Philosophy.SE #14323 (Hesperus and Phosphorus naming puzzle / Frege and Kripke) ([source](https://philosophy.stackexchange.com/questions/14323/why-cant-humans-believe-contradictions))

### `LOGIC-084` — foundationalism_cartesian_cogito (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT treat "I think, therefore I am" as a presuppositionless axiom proving a unified subject or persistent "I".
- **WHEN:** When applying Descartes' method of radical doubt to isolate the minimum indubitable epistemic premise.
- **WHY:** The premise "I think" smuggles the existence of a unified thinker ("I") into the antecedent before deducing it in the conclusion; under radical doubt, the true minimum non-circular observation is merely "there are thoughts," without presupposing a unified consciousness.
- **PROOF:** Bernard Williams and Søren Kierkegaard's circularity objection to Descartes' cogito ergo sum on Philosophy SE #70 ([source](https://philosophy.stackexchange.com/questions/70/is-cogito-ergo-sum-false))

### `LOGIC-085` — epistemic_indistinguishability_revelation (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER claim that verifiable future predictions or private personal facts in a text logically guarantee divine authorship.
- **WHEN:** When attempting to specify an epistemic criterion in a human-verifiable text that distinguishes divine omniscience from all non-divine sources.
- **WHY:** Any fact verifiable by a reader—whether global earthquakes, local weather, or private thoughts—could equally be gathered by future surveillance technology combined with a future self's cooperation and sent backward via time travel, creating an unbreakable indistinguishability barrier.
- **PROOF:** Time-travel, future-self collaboration, and monitoring micro-insect counterexample to divine-text preconditions on Philosophy SE #596 ([source](https://philosophy.stackexchange.com/questions/596/what-logical-preconditions-would-guarantee-that-a-book-is-of-divine-origin))

### `LOGIC-087` — common_sense_inductive_inference (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER classify everyday "common sense" beliefs or foundational introspective claims as evidence-free or indubitable axioms.
- **WHEN:** When justifying trivial low-stakes claims or purportedly self-evident foundations like Descartes' cogito as if they lacked empirical support.
- **WHY:** Such acceptances are subconscious inductive surmises (Peirce's logica utens) compressed from long ordinary experience, empathy, and linguistic familiarity—not evidence-free decrees or self-supporting axioms—so treating them as indubitable obscures their fallible empirical grounding.
- **PROOF:** Charles Sanders Peirce's logica utens critique of Descartes' cogito as an instinctive surmise intertwined with ordinary acceptances on Philosophy SE #70304 ([source](https://philosophy.stackexchange.com/questions/70304/why-should-one-accept-trivial-claims-without-evidence))

### `LOGIC-088` — abductive_elimination_fallacy (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER conclude that a remaining hypothesis is true solely by eliminating all known impossible alternatives without proving exhaustiveness.
- **WHEN:** When explaining or diagnosing an event via process-of-elimination where the surviving candidate explanation remains highly improbable.
- **WHY:** Unless the initial candidate set strictly partitions every logically and physically possible explanation, ruling out impossible options merely leaves the least-unlikely member of an incomplete list; settling on an improbable survivor instead of expanding the search commits the Holmesian fallacy.
- **PROOF:** Holmesian fallacy (process-of-elimination fallacy) in Arthur Conan Doyle's The Sign of Four on Philosophy SE #81505 ([source](https://philosophy.stackexchange.com/questions/81505/fallacy-by-sherlock-holmes-eliminate-the-impossible-and-what-remains-must-be-t))

### `LOGIC-092` — doxastic_voluntarism_belief_formation (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER assume an agent can directly choose to believe a proposition via willpower or pragmatic payoffs against their rational assessment.
- **WHEN:** When modeling belief formation or evaluating decision-theoretic wagers (such as Pascal's Wager) that incentivize adopting a belief.
- **WHY:** Under doxastic involuntarism, beliefs are compelled by perceived evidence rather than subject to the will; attempting to choose to believe an absurd or rationally rejected claim purely for utility yields behavioral pretense rather than genuine belief.
- **PROOF:** Doxastic involuntarism vs. Pascal's Wager pragmatic-payoff objection on Philosophy SE #849 ([source](https://philosophy.stackexchange.com/questions/849/to-what-extent-do-we-choose-our-beliefs))

### `LOGIC-094` — evidential_reasoning_negative_observations (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT dismiss failed empirical detections of predicted phenomena as mere "absence of evidence" rather than disconfirming negative observations.
- **WHEN:** When evaluating an existential claim that predicts concrete observable consequences (e.g., detectable signatures) that fail to appear under measurement.
- **WHY:** When a hypothesis entails specific physical observables (such as radar returns from a flying sleigh) and targeted observation detects nothing, that is an informative negative observation against the hypothesis; rescuing it with ad-hoc invisibility claims violates Occam's Razor.
- **PROOF:** Flying-sleigh radar-return negative observation vs. pixie-dust stealth ad-hoc rescue on Philosophy SE #60072 ([source](https://philosophy.stackexchange.com/questions/60072/when-is-absence-of-evidence-not-evidence-of-absence))

### `LOGIC-123` — confirmation_bias (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT allow interviewers who already hold a guilt hypothesis to question suspects before blind evidence evaluation
- **WHEN:** When an investigator enters an interview convinced a target is culpable and frames questions to extract an admission
- **WHY:** Guilt-presumptive questioning triggers behavioral confirmation—aggressive interruptions and accusatory framing elicit hesitation, hostility, and defensive speech from innocent targets, manufacturing apparent proof of guilt on the resulting record.
- **PROOF:** Kassin, Goldstein & Savitsky (2003), Hill et al. (2008), and Narchet et al. (2011) cited in Kassin (2014) demonstrated that interrogators randomly induced to presume guilt used more aggressive tactics that made truly innocent interviewees sound defensive, causing blind third-party raters to judge those innocents guilty. ([source](https://saulkassin.org/wp-content/uploads/2024/06/Kassin-2014-PIBBS-review.pdf))

### `LOGIC-130` — groupthink_dynamics (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER interpret unanimous public endorsement inside a group meeting as genuine consensus without checking for private dissent and negative fantasies
- **WHEN:** When team members nod unanimously in formal meetings yet express private doubts or cynicism in one-on-one hallway conversations afterward
- **WHY:** Individuals withhold dissent due to "action anxiety" and imagined catastrophic retaliation ("negative fantasies"), causing the entire group to execute a plan nobody wants and subsequently erupt into blame-shifting ("phony conflict") once it fails.
- **PROOF:** Jerry P. Harvey's Abilene Paradox analysis documents collective self-sabotage from mismanaged agreement—from a family enduring an unwanted 106-mile 104°F drive to Abilene, Texas, to Watergate conspirators testifying none saw valid purpose in the break-in, to a corporate team advancing a project every key member believed would bankrupt the firm. ([source](https://institutional-partnerships.unm.edu/Download_PDFS/details/The%20Abilene%20Paradox%20The%20Management%20Of%20Agreement/T61460451500))

### `LOGIC-131` — cognitive_dissonance (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER expect public factual disconfirmation or external ridicule to dismantle a high-sunk-cost group belief surrounded by peer reinforcement
- **WHEN:** When committed believers face unmistakable empirical falsification while embedded in a tight social support network after irreversible personal sacrifices
- **WHY:** Admitting error at peak sunk cost inflicts unbearable identity dissonance; when fellow believers remain present to validate a post-hoc rationalization, external mockery acts as fuel that drives defensive proselytizing instead of recantation.
- **PROOF:** In Festinger, Riecken & Schachter (1956) analyzed by the University of Sydney (2016), Dorothy Martin's ("Marian Keech") followers had sold homes, quit jobs, and discarded possessions for a Dec 21, 1954 alien flood rescue; when midnight passed empty, a 4:45 a.m. message reframed their vigil as having saved the world, triggering immediate press outreach and intensified conviction. ([source](https://theory-practice.sydney.edu.au/2016/08/leon-festinger-when-prophecy-fails-1956/))

### `LOGIC-115` — materials_characterization (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** NEVER attribute a sharp resistivity drop or partial magnetic levitation in a polycrystalline sintered sample to a new bulk phase without first isolating and testing phase-pure single crystals.
- **WHEN:** When solid-state synthesis leaves unreacted precursors or secondary phases inside a heterogeneous pellet and transport measurements show an abrupt transition.
- **WHY:** Residual synthesis byproducts can undergo classical structural phase transitions at the exact target temperature—dropping resistivity by orders of magnitude or producing magnetic quirks in flakes—completely mimicking a revolutionary bulk transition in an underlying insulator.
- **PROOF:** LK-99 replication postmortem (July–August 2023, Korea University preprint -> Nature Aug 16, 2023 consensus): Cu2S impurities left from synthesis underwent a first-order phase transition around 385–400 K causing a sharp resistivity drop, whereas phase-pure crystals grown at the Max Planck Institute in Stuttgart proved LK-99 is an insulator. ([source](https://neilcatton.com/writing/room-temperature-superconductor-lk99-replication))

### `LOGIC-117` — analytical_biochemistry (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** NEVER treat bulk radioactivity in extracted DNA from a nominal nutrient-free growth medium as proof of covalent backbone substitution without mass-spectrometric bond verification and trace reagent baselines.
- **WHEN:** When testing whether an organism substitutes an exotic element (such as arsenic) for a canonical essential element (phosphorus) in nucleic acids or proteins.
- **WHY:** Trace phosphorus contamination in laboratory media sustains phosphate-dependent growth while radiolabeled 73As adheres non-covalently to the outside of imperfectly purified DNA; combined with ignoring ecological priors, surface contamination reads as an alternative biochemistry.
- **PROOF:** Wolfe-Simon et al. GFAJ-1 Science study (2010, retracted 2025 after 15 years): 2012 independent replications proved Mono Lake Halomonas GFAJ-1 is arsenate-resistant but strictly phosphate-dependent (Mono Lake has 88 mg/L P vs 17 mg/L As), with 73As merely adhering externally to inadequately purified DNA. ([source](https://www.lbscience.org/en/2025/09/02/the-new-life-form-that-never-was/))

## Tier B — Behavioral, Cognitive & Social Mechanics (4)

### `LOGIC-039` — epistemology of tail risk & institutional memory (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** Do NOT reduce systemic risk analysis solely to formal compressible equations (episteme) while discarding uncompressible historical outlier stories and practical heuristics (techne), or treat a recent milder shock as unprecedented.
- **WHEN:** Modeling systemic risk or diagnosing fragility using academic models or recent post-crisis market windows.
- **WHY:** Academic incentives reward formal equations (episteme) over non-compressible historical stories and tricks (techne), causing institutional amnesia that repeats fragile architectures and misjudges tail severity when underlying system robustness declines.
- **PROOF:** Nassim Nicholas Taleb, EconTalk '03-May-2010 Taleb on Black Swans, Fragility, and Mistakes (Part 1)'—explains that 1987 was a more severe outlier than 2008 and that academic incentives toward episteme erase techne and historical memory of fragility known since the Babylonians. ([source](https://www.youtube.com/watch?v=J2g0atBzmW0))

### `LOGIC-107` — debiasing_study_interpretation (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT assume merely swapping "90%" for "90 out of 100" cures base-rate neglect unless the joint subgroup counts are explicitly computed.
- **WHEN:** Designing decision-support interfaces or interpreting cognitive-bias research on the frequency-format hypothesis.
- **WHY:** Many studies crediting frequency wording actually pre-computed the conditional counts (turning 80% into 72/90 and 8/10), so raw frequency phrasing alone still leaves users doing the conditional multiplication step wrong.
- **PROOF:** Deciderata critique of frequency-format hypothesis studies showing pre-computed joint counts (72/90, 8/10) drove the observed accuracy gains. ([source](https://www.youtube.com/watch?v=YuURK_q2NR8))

### `LOGIC-079` — doxastic_logic_contradictions (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT infer immunity to contradictory beliefs from a person's inability to endorse an explicit A and not-A.
- **WHEN:** When testing or modeling human adherence to the law of noncontradiction across separate beliefs.
- **WHY:** While consciously believing A and not-A simultaneously with full understanding (Kant's rationality limit) fails, agents still hold beliefs A and B that are factually contradictory via cognitive dissonance.
- **PROOF:** Philosophy.SE #14323 ("Why can't humans believe contradictions?", Case #1 vs. Case #2) ([source](https://philosophy.stackexchange.com/questions/14323/why-cant-humans-believe-contradictions))

### `LOGIC-105` — probability_representation_for_humans (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER communicate diagnostic error rates to laypeople or juries solely as abstract percentages when concrete natural-frequency counts are available.
- **WHEN:** Explaining false-positive risk in medical consultations, courtroom testimony, or stakeholder briefings.
- **WHY:** Human intuition anchors on headline accuracy percentages and neglects denominators, whereas reframing "5% false positive" as "50 out of 999 sober drivers test positive" exposes the true 1-in-51 ratio immediately without formulas.
- **PROOF:** Learn Fast natural-frequencies debiasing method converting a 5% false-positive rate into 50 false positives out of 999 sober drivers. ([source](https://www.youtube.com/watch?v=XwAtUhssAoI))
