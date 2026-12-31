# Logic, Epistemology & Reasoning (`58` distilled walls · `11` Diamond S3)

> Chesterton's fence, map-territory, motte-and-bailey & McNamara fallacy  
> Pillar: [Strategy, Game Theory & Institutions](README.md) · [Root](../../README.md)

## Tier S — Hard Laws, Proofs, Filings, Recalls, Exploits & Precedents (30)

### `LOGIC-048` — multi_factor_simpson_reversal (`DIAMOND-S3` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT assume adding extra covariates to a statistical model converges monotonically toward the true causal sign of an explanatory variable.
- **WHEN:** Running sequential covariate adjustment or observational regression with multiple potential confounders B_1,...,B_n without an identified causal graph.
- **WHY:** Because n-factor Simpson's Paradox distributions exist for arbitrarily large n, every newly included conditioning factor can flip the sign of the estimated A-to-X effect relative to the previous specification, making robustness checks by adding covariates inconclusive without causal structure.
- **PROOF:** "Simpson's Paradox with Any Given Number of Factors": geometric construction proving that for any positive integer n, a probability distribution exists in which the inferred effect of A on X reverses every single time an additional factor B_i (i=1,...,n) is introduced. ([source](http://arxiv.org/abs/2502.12864v1))

### `LOGIC-053` — binary_paradox_identifiability (`DIAMOND-S3` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER treat the existence of a binary stratifying variable Z that reverses a binary X-Y association as empirical evidence of a causal confounder by itself.
- **WHEN:** Analyzing contingency tables or subgroup splits between two binary variables X and Y with non-extreme dependence.
- **WHY:** Because a reversing binary partition Z is always mathematically guaranteed to exist for non-extreme binary dependence, discovering a sign-flipping split proves nothing beyond arithmetic possibility unless subject-domain causal structure justifies Z as a real pre-treatment or mechanistic variable.
- **PROOF:** "Viewing Simpson's Paradox": algebraic and geometric proof that for any non-extreme statistical dependence between binary variables X and Y, a third binary variable Z reversing their association can always be algebraically constructed. ([source](http://arxiv.org/abs/1804.07940v1))

### `LOGIC-068` — categorical_logic_toposes (`DIAMOND-S3` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER assume the Law of Excluded Middle or the Axiom of Choice can be freely added to a topos without collapsing its constructive or geometric structure.
- **WHEN:** Working with elementary or smooth toposes as foundations for intuitionistic higher-order logic or synthetic differential geometry.
- **WHY:** An elementary topos natively models higher-order intuitionistic logic (without Choice), and enforcing the Axiom of Choice forces its internal logic to collapse into classical logic; conversely, smooth toposes modeling synthetic differential geometry strictly require the Law of Excluded Middle to fail in order to define the infinitesimal line.
- **PROOF:** Categorical logic results on elementary toposes, Cohen forcing/sheaves, Lawvere's foundations, and smooth toposes for synthetic differential geometry. ([source](https://philosophy.stackexchange.com/questions/1238/what-are-the-major-research-programmes-in-contemporary-logic))

### `LOGIC-103` — criminal_reference_class_conditioning (`DIAMOND-S3` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT evaluate domestic-abuse motive using the rate at which abused partners are murdered instead of conditioning on the murder having occurred.
- **WHEN:** Assessing prior-abuse evidence in a homicide trial where the victim has already been killed.
- **WHY:** Using the broad denominator of all abused women makes prior abuse look weakly predictive, whereas conditioning on the actual event—battered women who were murdered—flips the probability of partner culpability to around 90%.
- **PROOF:** Learn Fast critique of the OJ Simpson defense's base-rate framing (~90% of murdered battered women are killed by their partners). ([source](https://www.youtube.com/watch?v=XwAtUhssAoI))

### `LOGIC-104` — rare_event_alternative_hypothesis (`DIAMOND-S3` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER convict or conclude foul play solely from an astronomically small accidental odds figure without comparing the base rate of the alternative.
- **WHEN:** Weighing expert witness rarity claims (such as 1-in-73-million accidental odds) against an equally rare criminal explanation.
- **WHY:** Treating P(evidence | accident) as proof of guilt without weighing the tiny prior probability of a mother murdering both children guarantees false convictions whenever both competing hypotheses are exceedingly rare.
- **PROOF:** Learn Fast postmortem of the Sally Clark wrongful conviction based on uncalibrated 1-in-73-million crib-death odds. ([source](https://www.youtube.com/watch?v=XwAtUhssAoI))

### `LOGIC-049` — common_cause_conditioning (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT marginalize over a binary third variable B instead of conditioning on B when B and a quaternary variable A share an unobserved minimal binary common cause C.
- **WHEN:** Resolving a Simpson's paradox reversal between events a_1 and a_2 across variable B (binary or 3-variable Gaussian setup) when an unobserved common cause C screens out A from B.
- **WHY:** When C is an unobserved minimal common cause screening A from B, marginalizing over B destroys the directional alignment with C-conditioning, whereas conditioning on B is mathematically guaranteed to recover the same association direction as conditioning on any valid binary common cause C.
- **PROOF:** "Resolution of Simpson's paradox via the common cause principle": proven for minimal binary B, binary C, and quaternary A (and 3 continuous Gaussian variables A_1, A_2, B) that conditioning over any screening binary common cause C gives the same association direction as conditioning over B. ([source](http://arxiv.org/abs/2403.00957v2))

### `LOGIC-055` — trial_unobserved_confounding (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT treat uniform treatment-effect agreement across all state combinations of observed covariates in a trial as proof against unobserved confounding reversal.
- **WHEN:** Interpreting subgroup-consistent positive or negative effects across arbitrarily many measured covariates in medical or controlled trials with residual unmeasured confounding risk.
- **WHY:** Exhaustive stratification over all measured variables provides zero mathematical immunity against Simpson's paradox: a single unmeasured lurking variable can partition every observed stratum so that every resulting sub-stratum reverses the uniform conclusion.
- **PROOF:** "Simpson's Paradox and the implications for medical trials": constructive demonstration that for any number of observed variables, a trial uniformly showing treatment efficacy in every state combination can invert to show inefficacy in every state combination once an unobserved confounder is added. ([source](http://arxiv.org/abs/1912.01422v1))

### `LOGIC-057` — directed_network_assortativity_reversal (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT infer disassortative degree mixing in growing directed networks from undirected degree-correlation summaries that ignore link direction.
- **WHEN:** Measuring degree-degree mixing patterns in directed growing graphs (such as preferential-attachment, fitness networks, or the World Wide Web) to model resilience, epidemics, or synchronization.
- **WHY:** Collapsing directed edges into undirected mixing statistics pools in-degree and out-degree strata with differing sizes and weights, producing a Simpson's paradox sign flip from positive directed correlation to spurious disassortativity and corrupting downstream dynamical predictions.
- **PROOF:** "Mixing properties of growing networks and the Simpson's paradox": analytical calculations and simulations for preferential-attachment and fitness models prove undirected aggregation induces spurious disassortativity via Simpson's paradox despite genuine positive directed correlations. ([source](http://arxiv.org/abs/cond-mat/0506509v2))

### `LOGIC-064` — probability_infinite_trials (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER equate probability-1 ('almost surely') outcomes in an infinite trial sequence with deterministic necessity or impossibility of the complement.
- **WHEN:** Evaluating infinite-horizon random processes such as infinite coin flips or the infinite monkeys on a typewriter thought experiment.
- **WHY:** As trials approach infinity, the failure probability drops to 0 in the limit (1/X -> 0), making an event like typing Hamlet or flipping at least one heads occur 'almost surely' with probability 1, yet the single all-tails infinite sequence remains a coherent, non-impossible outcome in the sample space.
- **PROOF:** Philosophy.SE question on infinite timelines, the gambler's fallacy, and the infinite monkeys/coin-flip 'almost surely' vs. impossibility distinction. ([source](https://philosophy.stackexchange.com/questions/69911/isnt-the-notion-that-everything-will-occur-in-an-infinite-timeline-an-example-o))

### `LOGIC-066` — formal_logic_consequence (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER conflate the truth-functional material conditional (φ → ψ) with the meta-logical entailment relation (Γ ⊨ ψ) across interpretations.
- **WHEN:** Evaluating conditional claims, programming boolean logic analogues, or translating between classical and non-classical logics (intuitionistic, paraconsistent, relevantist).
- **WHY:** In classical bivalent logic, (φ → ψ) reduces to (¬φ ∨ ψ) and short-circuits to true whenever φ is false, whereas (Γ ⊨ ψ) requires every arbitrary interpretation making all premises in Γ true to also make ψ true; furthermore, both characterizations diverge in intuitionistic, paraconsistent, and relevantist systems.
- **PROOF:** Philosophy.SE analysis of classical bivalent implication (¬φ ∨ ψ) vs. semantic entailment (Γ ⊨ ψ) and non-classical logic divergences. ([source](https://philosophy.stackexchange.com/questions/12816/difference-between-implication-conditional-and-logical-entailment))

### `LOGIC-071` — constructive_negation_rules (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT treat reductio ad absurdum (¬-Introduction) and indirect proof (¬-Elimination) as interchangeable across classical and constructive proof systems.
- **WHEN:** Formalizing proofs by contradiction in natural deduction or verifying whether a derivation remains valid in intuitionistic logic.
- **WHY:** Assuming P to derive Q ∧ ¬Q and concluding ¬P is ¬-Introduction (RAA), whereas assuming ¬P to derive Q ∧ ¬Q and concluding P is ¬-Elimination (indirect proof); stripping ¬-Elimination from classical propositional natural deduction produces intuitionistic logic (equivalent to dropping P ∨ ¬P), so indirect proofs fail constructively.
- **PROOF:** Natural deduction rule separation showing classical propositional logic minus ¬-Elimination (indirect proof) collapses to intuitionistic logic. ([source](https://philosophy.stackexchange.com/questions/561/what-is-the-difference-between-reductio-ad-absurdum-and-proof-by-contradictio))

### `LOGIC-074` — paradox_explosion_tradeoff (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER attempt to support an unrestricted, self-referential truth predicate inside classical logic without triggering triviality via Explosion.
- **WHEN:** Designing formal systems intended to represent the Liar Paradox directly without semantic stratification or truth-value restrictions.
- **WHY:** Classical logic combines unrestricted bivalent inference with the Principle of Explosion and Law of Excluded Middle; representing the Liar sentence produces a contradiction that explodes into arbitrary theorems unless you either restrict which propositions truth applies to or weaken logic to non-classical systems (like Basic De Morgan / FDE) that drop Excluded Middle or Explosion as axioms.
- **PROOF:** Hartry Field, Saving Truth from Paradox (2009), splitting Liar resolution into truth-restriction vs. weakening Classical Logic to De Morgan (BDM/FDE) systems. ([source](https://philosophy.stackexchange.com/questions/6431/what-formal-logical-systems-resolve-the-liar-paradox))

### `LOGIC-098` — rare_disease_screening_calibration (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT treat a positive result on a 99%-accurate test as strong evidence of infection when condition prevalence is 1 in 10,000.
- **WHEN:** Interpreting single-test positive results during population-wide screening for ultra-rare medical conditions.
- **WHY:** A 1% false-positive rate across the 9,999 healthy individuals generates roughly 100 false alarms for every 1 true case, dragging the true posterior probability of having the rare disease below 1% despite 99% test accuracy.
- **PROOF:** Learn Fast breakdown of a 99%-accurate medical test applied to a 1-in-10,000 prevalence condition yielding <1% true probability. ([source](https://www.youtube.com/watch?v=XwAtUhssAoI))

### `LOGIC-100` — low_prevalence_field_testing (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT presume guilt or impairment from a lone positive 95%-accurate breathalyzer reading during random stops at a 1-in-1,000 base rate.
- **WHEN:** Screening random motorists or unselected populations where true positives occur around 0.1% of encounters.
- **WHY:** Across 1,000 drivers, a 5% false-positive rate flags about 50 of the 999 sober drivers alongside 1 actually drunk driver, diluting the positive predictive value of a positive blow to roughly 1 in 51 (about 2%).
- **PROOF:** Learn Fast natural-frequency calculation of a 95%-accurate breathalyzer at a 1-in-1,000 drunk-driver base rate yielding 2% posterior probability. ([source](https://www.youtube.com/watch?v=XwAtUhssAoI))

### `LOGIC-101` — mass_surveillance_alert_triage (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER deploy a 99%-accurate biometric or facial-recognition classifier citywide without accounting for false-alarm volume at scale.
- **WHEN:** Running automated threat detection across a population of 1,000,000 civilians to locate roughly 100 actual targets.
- **WHY:** Catching 99 of 100 targets simultaneously misflags 1% of the 999,900 innocent civilians, generating nearly 10,000 false alarms that overwhelm investigators and bury real alerts under a 100:1 noise ratio.
- **PROOF:** Learn Fast city-scale facial recognition model (1,000,000 population, 100 targets, 99% accuracy -> ~10,000 false alarms vs 99 hits). ([source](https://www.youtube.com/watch?v=XwAtUhssAoI))

### `LOGIC-102` — forensic_prosecutors_fallacy (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER equate the probability of a random person's DNA matching crime-scene evidence with the probability that the defendant is innocent.
- **WHEN:** Presenting or evaluating forensic match statistics in criminal trials, especially across large metropolitan suspect pools.
- **WHY:** Confusing P(match | innocent) with P(innocent | match) erases the pool of potential false matches; as highlighted in the OJ Simpson blood-match argument, even a small match rate still yields a football stadium full of matching Los Angeles residents.
- **PROOF:** Learn Fast forensic reasoning breakdown of the prosecutor's fallacy and blood-match base-rate arguments in the OJ Simpson trial. ([source](https://www.youtube.com/watch?v=XwAtUhssAoI))

### `LOGIC-106` — prior_vs_witness_reliability_triage (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER let an 80%-accurate eyewitness or binary sensor override a 90% population base rate when judging which class is more likely.
- **WHEN:** Making a binary classification decision under noisy observation (such as identifying a dark-hour hit-and-run taxi or reading a medical test) where the prior exceeds sensor accuracy.
- **WHY:** In a city with 90 blue and 10 green cabs, an 80%-accurate witness reporting green hits 8 true greens but misidentifies 18 blue cabs, making the majority class over twice as likely; neglecting this caused two-thirds of doctors in a study to pick the wrong binary answer.
- **PROOF:** Deciderata analysis of the blue/green taxi problem (18 false blue vs 8 true green) and cited physician study where 2/3 failed binary test triage. ([source](https://www.youtube.com/watch?v=YuURK_q2NR8))

### `LOGIC-108` — clinical_outcome_aggregation_bias (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER select a hospital, vendor, or treatment provider using aggregate survival rates without stratifying by incoming case severity.
- **WHEN:** Comparing overall performance metrics (e.g., 900/1000 vs 800/1000 survivors) across institutions with different patient intake mixes.
- **WHY:** Simpson's paradox allows an inferior provider (Hospital A) to post a higher aggregate rate solely by admitting mostly low-risk patients (900 good-health vs 100 poor-health), while Hospital B outperforms in both poor-health (52.5% vs 30%) and good-health (>98%) subgroups.
- **PROOF:** TED-Ed (Mark Liddell) hospital surgery breakdown showing Hospital B beats Hospital A in every health tier despite lower aggregate survival (800 vs 900/1000). ([source](https://www.youtube.com/watch?v=sxYrzzy3cq8))

### `LOGIC-109` — longitudinal_survival_confounding (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER publish or act on aggregate multi-decade survival comparisons between lifestyle cohorts without stratifying by participant age.
- **WHEN:** Evaluating observational cohort studies spanning decades (such as 20-year smoker vs nonsmoker mortality trials).
- **WHY:** Age acts as a lurking variable that can invert the true causal signal; a 20-year UK study made smokers appear to outlive nonsmokers only because the nonsmoker cohort was significantly older at baseline and died of age-related causes.
- **PROOF:** TED-Ed (Mark Liddell) example of the 20-year UK smoking study where unstratified age differences inverted survival rates. ([source](https://www.youtube.com/watch?v=sxYrzzy3cq8))

### `LOGIC-110` — disparate_impact_lurking_variables (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT declare zero racial or demographic disparity from aggregate sentencing statistics without testing conditional victim or case-type subgroups.
- **WHEN:** Auditing legal sentencing, lending, or policy datasets where cases cluster within subgroups that carry different baseline penalties.
- **WHY:** In Florida death-penalty data, aggregate rates hid anti-Black defendant disparity (making white defendants look slightly more likely to receive death sentences) because white-victim homicides drew far more death sentences and most murders were intra-racial, reversing the trend inside every victim-race stratum.
- **PROOF:** TED-Ed (Mark Liddell) citation of Florida death-penalty sentencing data reversed by victim-race stratification. ([source](https://www.youtube.com/watch?v=sxYrzzy3cq8))

### `LOGIC-003` — causal_inference (`SCAR-S2` · `SPEC` · `ENCYC`)
- **DON'T:** NEVER conclude that a causal claim is false merely because the correlation-to-causation argument used to support it is fallacious.
- **WHEN:** Auditing an argument that commits cum hoc ergo propter hoc or post hoc ergo propter hoc to argue for a causal hypothesis.
- **WHY:** Exposing invalid causal reasoning establishes only that the premise fails to prove the conclusion, not that the underlying causal conclusion itself is false.
- **PROOF:** Correlation-does-not-imply-causation validity scope (flawed reasoning ≠ false conclusion) ([source](https://en.wikipedia.org/wiki/Correlation_does_not_imply_causation))

### `LOGIC-007` — epistemology (`SCAR-S2` · `SPEC` · `ENCYC`)
- **DON'T:** NEVER claim a non-circular logical justification for inferring unobserved future cases solely from past observed instances.
- **WHEN:** Attempting to justify inductive empirical laws deductively or non-circularly from past observations alone.
- **WHY:** Any attempt to justify induction by citing its past reliability presupposes that the future resembles the past, begging the question in an inescapable circularity.
- **PROOF:** David Hume's problem of induction (1739; C. D. Broad's "the glory of science and the scandal of philosophy") ([source](https://en.wikipedia.org/wiki/Problem_of_induction))

### `LOGIC-009` — epistemology_and_metaethics (`SCAR-S2` · `SPEC` · `ENCYC`)
- **DON'T:** DO NOT equate moral properties directly with natural empirical properties without surviving the check of whether it remains an open question whether the natural property is actually good.
- **WHEN:** Defining moral goodness as identical to a measurable or natural property in ethical naturalism.
- **WHY:** If one can coherently ask whether an instance of that natural property is good, the identity fails to close the fact–value gap and smuggles in an unexamined normative premise.
- **PROOF:** G. E. Moore's open-question argument against ethical naturalism (naturalistic fallacy debate) ([source](https://en.wikipedia.org/wiki/Is%E2%80%93ought_problem))

### `LOGIC-016` — mereological_logic (`SCAR-S2` · `SPEC` · `ENCYC`)
- **DON'T:** NEVER infer that a whole system possesses a property merely because one or even every proper part of that whole possesses it.
- **WHEN:** Part-to-whole inferences projecting a property of a component (e.g., rubber tire → rubber vehicle) or of every constituent (e.g., non-living atoms → non-living composite) onto the whole.
- **WHY:** Wholes combine heterogeneous parts and exhibit emergent system-level properties (such as life arising from non-living atoms) that do not exist in or transfer from individual parts.
- **PROOF:** Fallacy of composition (rubber-tire vehicle / non-living atoms emergence) ([source](https://en.wikipedia.org/wiki/Fallacy_of_composition))

### `LOGIC-017` — mereological_logic (`SCAR-S2` · `SPEC` · `ENCYC`)
- **DON'T:** NEVER deduce that an individual member or part possesses a property solely because the aggregate whole or group exhibits it.
- **WHEN:** Whole-to-part inferences attributing an aggregate group trait or emergent system property to an individual constituent (e.g., second grade eats much ice cream → individual second-grader Carlos eats much ice cream).
- **WHY:** Aggregate or emergent properties of a whole need not distribute uniformly to—or even exist within—its individual constituents.
- **PROOF:** Fallacy of division (mereological whole-to-part projection) ([source](https://en.wikipedia.org/wiki/Fallacy_of_division))

### `LOGIC-018` — philosophical_razors (`SCAR-S2` · `SPEC` · `ENCYC`)
- **DON'T:** NEVER apply Occam's razor to choose between competing hypotheses that make different empirical predictions.
- **WHEN:** Comparing candidate theories whose predictions diverge or whose explanatory power is unequal.
- **WHY:** Parsimony only arbitrates between theories making the same prediction with equal explanatory power; using simplicity when predictions differ substitutes assumption-counting for empirical falsification or discrimination.
- **PROOF:** Occam's razor scope constraint (lex parsimoniae / equal explanatory power requirement) ([source](https://en.wikipedia.org/wiki/Occam%27s_razor))

### `LOGIC-019` — philosophy_of_science (`SCAR-S2` · `SPEC` · `ENCYC`)
- **DON'T:** NEVER classify a theory or statement as scientifically falsifiable unless its own logical structure and initial conditions formally exclude some describable empirical observation.
- **WHEN:** Evaluating whether a hypothesis satisfies the demarcation criterion by making formal, testable predictions within a conventional empirical language.
- **WHY:** A statement whose logical structure excludes no empirical observation cannot be contradicted by evidence, stripping it of predictive utility and scientific testability.
- **PROOF:** Karl Popper's falsifiability criterion (The Logic of Scientific Discovery, 1934) ([source](https://en.wikipedia.org/wiki/Falsifiability))

### `LOGIC-020` — philosophy_of_science (`SCAR-S2` · `SPEC` · `ENCYC`)
- **DON'T:** DO NOT attempt to verify universal empirical laws by accumulating confirming observations instead of testing for a single falsifying counterexample.
- **WHEN:** Evaluating universal generalizations across unbounded empirical populations in contrast to logical positivist verifiability.
- **WHY:** Verifying a universal claim requires empirically observing every instance (pragmatically impossible), whereas a single valid counterexample suffices logically to refute it within an agreed empirical language.
- **PROOF:** Popper's verification–falsification asymmetry ("All swans are white" vs. observation of a single black swan) ([source](https://en.wikipedia.org/wiki/Falsifiability))

### `LOGIC-021` — philosophy_of_science (`SCAR-S2` · `SPEC` · `ENCYC`)
- **DON'T:** NEVER conflate falsifiability (a logical property of a theory's structure) with falsificationism (the methodological practice of actively seeking disconfirming evidence).
- **WHEN:** Distinguishing formal logical testability from practical scientific methodology where raw observations remain contested.
- **WHY:** Conflating logic with methodology obscures the fact that outside a conventionally accepted empirical language, an isolated counter-observation constitutes at best a problematic methodological refutation rather than a clean logical contradiction.
- **PROOF:** Popperian falsifiability vs. Lakatos's falsificationism distinction ([source](https://en.wikipedia.org/wiki/Falsifiability))

### `LOGIC-022` — probability_logic (`SCAR-S2` · `SPEC` · `ENCYC`)
- **DON'T:** NEVER assign a higher probability to a logical conjunction (A ∧ B) than to its constituent claim A alone.
- **WHEN:** Evaluating compound statements or narratives where adding extra plausible or descriptive details (∧ B) makes the combined statement appear more likely than A by itself.
- **WHY:** Adding conjunct B can turn a true A into a false A ∧ B when B is false, whereas a false A guarantees A ∧ B is false regardless of B; thus A ∧ B can never be more likely than A.
- **PROOF:** Conjunction fallacy (Linda problem / A ∧ B probability upper bound) ([source](https://en.wikipedia.org/wiki/Conjunction_fallacy))

## Tier A — Empirical Failure Modes & Postmortems (21)

### `LOGIC-083` — skepticism_semantic_externalism (`DIAMOND-S3` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER invoke Wittgenstein's Private Language Argument or Semantic Externalism to prove you are not currently dreaming or hallucinating.
- **WHEN:** When countering radical Cartesian dreaming, demon, or brain-in-a-vat skepticism about present-moment sensory experience.
- **WHY:** Both arguments prove only that a language user cannot have always been deceived—because word correctness and shared reference require a common external world during language acquisition—leaving present-tense localized dreaming or hallucination completely unrefuted.
- **PROOF:** Wittgenstein's Private Language Argument (Philosophical Investigations) and Semantic Externalism (Davidson, Putnam, Burge, Kripke) scope limit on Philosophy SE #24 ([source](https://philosophy.stackexchange.com/questions/24/how-does-one-know-one-is-not-dreaming))

### `LOGIC-093` — formal_systems_incompleteness (`DIAMOND-S3` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER conflate Gödel's syntactic unprovability with semantic "unprovable truth" without separately specifying an intended interpretation and omega-consistency.
- **WHEN:** When invoking Gödel's First Incompleteness Theorem for any effectively axiomatized formal theory T extending Robinson Arithmetic Q.
- **WHY:** Gödel's original syntactic theorem establishes only symbol-manipulation limits—consistency blocks proving G, and omega-consistency blocks proving ¬G—containing zero semantic notion of "truth"; calling G an "unprovable truth" requires an external semantic commitment to an intended model of T.
- **PROOF:** Syntactic Gödel First Incompleteness Theorem over Robinson Arithmetic Q (consistency vs. omega-consistency) vs. Kleene (1967) semantic formulation on Philosophy SE #305 ([source](https://philosophy.stackexchange.com/questions/305/what-are-the-philosophical-implications-of-g%c3%b6dels-first-incompleteness-theorem))

### `LOGIC-111` — arbitrary_subgroup_stratification (`DIAMOND-S3` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER blindly trust disaggregated subgroup metrics over overall totals when the grouping categories are arbitrary or causally irrelevant.
- **WHEN:** Investigating potential Simpson's paradox reversals by slicing datasets across candidate demographic or operational dimensions.
- **WHY:** Data can be partitioned in endless ways; splitting on spurious or misleading categories manufactures artificial reversals, making unstratified overall numbers more faithful than an arbitrary breakdown.
- **PROOF:** TED-Ed (Mark Liddell) warning that arbitrary category splits can mislead worse than aggregate totals when avoiding Simpson's paradox. ([source](https://www.youtube.com/watch?v=sxYrzzy3cq8))

### `LOGIC-028` — epistemic_tinkering_and_optionality (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** Do NOT suppress or heavily penalize small, bounded-cost mistakes in experimentation or tinkering.
- **WHEN:** Designing social, organizational, or innovation incentives under fat-tailed uncertainty.
- **WHY:** Anything of small cost acts as an option purchase that buys information and discovery; penalizing small errors suppresses decentralized learning while concentrating fragility into rare, catastrophic failures.
- **PROOF:** Nassim Nicholas Taleb, 'Black Swans, Fragility, and Mistakes' (03-May-2010), arguing that small mistakes are low-cost discovery options ('price for an option, price for information') whereas large mistakes are crippling. ([source](https://www.youtube.com/watch?v=J2g0atBzmW0))

### `LOGIC-050` — federated_simpson_aggregation (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER rely on standard client-server parameter alignment or control-variate drift correction alone to aggregate federated learning models across Simpson's Paradox client distributions.
- **WHEN:** Training federated learning models where local client subsets exhibit opposite or vanished feature-label trends relative to the pooled global distribution.
- **WHY:** Standard Non-IID FL methods assume local gradients only suffer variance or covariate shift around a shared trend; when local subset trends invert the global trend, naive parameter aggregation yields a global model that misrepresents the true global data distribution unless local critical factors are counterfactually aligned and decorrelated.
- **PROOF:** "FedCFA: Alleviating Simpson's Paradox in Model Aggregation with Counterfactual Federated Learning": benchmarked across six datasets showing existing Non-IID FL alignment/control-variate methods perform mediocrely under Simpson's Paradox unless augmented with counterfactual factor replacement and factor decorrelation (FDC) loss. ([source](http://arxiv.org/abs/2412.18904v1))

### `LOGIC-051` — paradox_discovery_redundancy (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT report or rank raw multidimensional Simpson's paradox discoveries without deduplicating sibling-child, separator, and statistic-equivalent splits.
- **WHEN:** Automated mining of multidimensional tabular datasets for sub-population trend reversals across large attribute hierarchies.
- **WHY:** Equivalent subset selections, identical sub-population partitions, and correlated outcome variables generate >40% duplicate paradox alerts that waste up to 60% of search compute and drown out structurally robust reversals under data perturbation.
- **PROOF:** "Finding Non-Redundant Simpson's Paradox from Multidimensional Data": experiments on real-world datasets show >40% of discovered multidimensional paradoxes are redundant across those three equivalence classes, and redundancy-aware pruning cuts runtime by up to 60%. ([source](http://arxiv.org/abs/2511.00748v1))

### `LOGIC-052` — retrieval_benchmark_survivorship_bias (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT train or evaluate retrieval and QA models on benchmark subsets that discard unanswered queries as unanswerable without auditing collection coverage.
- **WHEN:** Building, training, or scoring neural rankers and QA systems on human-annotated passage datasets where queries without annotated positives were dropped.
- **WHY:** Dropping hard-to-annotate valid queries biases the dataset toward easy information-need types, artificially inflating absolute evaluation metrics and starving trained models of harder query distributions, which degrades real-world transfer and completeness-adjusted accuracy.
- **PROOF:** "On Survivorship Bias in MS MARCO": MS MARCO discarded 38-45% of queries lacking annotator-found answers despite ~2/3 being answerable via modern ranking; simulating higher survivorship bias cuts model scores by up to 9.9% on fuller annotations and 3.5% in zero-shot transfer. ([source](http://arxiv.org/abs/2204.12852v1))

### `LOGIC-059` — mt_aggregation_level_paradox (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT evaluate or rule out the accuracy-fluency tradeoff in machine translation using corpus-level aggregate quality correlations.
- **WHEN:** Benchmarking machine translation quality dimensions or analyzing whether adequacy/accuracy and fluency compete in decoding or human evaluation.
- **WHY:** Across heterogeneous documents or systems, overall translation capability drives both accuracy and fluency upward at the corpus level, masking the genuine per-sentence tradeoff where capturing fine source detail degrades target-language fluency.
- **PROOF:** "Simpson's Paradox and the Accuracy-Fluency Tradeoff in Translation": demonstrates that accuracy and fluency correlate positively at the corpus level (explaining Callison-Burch et al., 2007 rater findings) while negatively trading off at the individual source-segment level. ([source](http://arxiv.org/abs/2402.12690v2))

### `LOGIC-061` — association_rule_simpson_masking (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER apply classical unweighted association-rule measures assuming customer homogeneity directly to pooled multi-location brick-and-mortar retail transaction data.
- **WHEN:** When discovering purchasing association rules across brick-and-mortar retail stores located in geographically and demographically diverse areas.
- **WHY:** Classical association-rule metrics assume a homogeneous customer population, so aggregating transactions across demographically and geographically heterogeneous stores triggers Simpson's paradox that cancels or hides genuine subgroup association rules, requiring subgroup-weighted entropy measures to recover them.
- **PROOF:** Modified Entropy Measure for Detection of Association Rules Under Simpson's Paradox Context (real-world case study of a major fashion-goods brick-and-mortar retailer where standard measures failed to detect rules hidden by geographic and demographic diversity) ([source](http://arxiv.org/abs/1210.1288v1))

### `LOGIC-062` — population_median_survivorship_inversion (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT infer individual protoplanetary disc mass growth or stationary mass distributions from an observed temporal increase in the median mass of surviving discs.
- **WHEN:** When analyzing observed mass-distribution evolution across protoplanetary disc populations undergoing turbulence-driven viscous accretion and inside-out internal photoevaporative dispersal.
- **WHY:** Rapid photoevaporative removal of low-mass discs preferentially truncates the light end of the population, driving an apparent upward shift in the surviving cohort's median mass even though individual discs are losing mass—an inversion that persists both when disc properties are independent and when correlated with stellar mass.
- **PROOF:** The survivorship bias of protoplanetary disc populations (population synthesis and numerical simulations showing rapid removal of light discs raises surviving median disc mass under viscous-photoevaporative inside-out dispersal) ([source](http://arxiv.org/abs/2505.05578v1))

### `LOGIC-063` — cohort_metric_survivorship_asymmetry (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER assume survivorship bias shifts all population summary medians identically or use median accretion rate evolution to capture the inside-out photoevaporation survivorship signature.
- **WHEN:** When using population synthesis summary statistics in large protoplanetary disc surveys to distinguish viscous-photoevaporative evolution from MHD wind-driven accretion.
- **WHY:** Under viscous-photoevaporative inside-out dispersal, selective loss of light discs causes surviving median disc mass to increase over time (a signature rarely seen in MHD wind-driven accretion), whereas median accretion rate decreases monotonically with time and masks this survivorship bias.
- **PROOF:** The survivorship bias of protoplanetary disc populations (numerical verification showing median disc mass rises via light-disc removal under inside-out photoevaporation while median accretion rate decreases with time) ([source](http://arxiv.org/abs/2505.05578v1))

### `LOGIC-069` — probabilistic_falsifiability (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT treat statistical idealizations like 'this coin is fair' as empirically falsifiable in finite time by observing physical coin tosses.
- **WHEN:** Testing probabilistic claims about ideal random processes against finite sequences of physical observations.
- **WHY:** Asking if 'this coin is fair' is falsifiable confuses two distinct pictures (Wittgenstein, Philosophical Investigations §193–§195): fairness refers to the symbolic rule of an ideal 50-50 process over all infinite future flips, not a physical property of the copper disc, and any arbitrarily long finite run of heads retains nonzero probability.
- **PROOF:** Wittgenstein's Philosophical Investigations §193–§195 critique applied to falsifying the fairness of a physical coin in finite flips. ([source](https://philosophy.stackexchange.com/questions/412/is-the-claim-this-coin-is-fair-falsifiable))

### `LOGIC-073` — computational_legal_formalism (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT encode statutory law in classical, monotonic formal logic under the assumption that statutes are self-contained and truth-values are time-invariant.
- **WHEN:** Translating real legislation into executable logic programs (such as Prolog) or automated statutory consistency checkers.
- **WHY:** As Imperial College's Prolog formalization of the British Nationality Act 1981 demonstrated, real statutes depend on unstated legal background knowledge, counterfactual conditionals, temporal event reasoning, non-monotonic default rules for discretionary waivers (e.g., by the Home Secretary), and retroactive effects that flip whether a proposition was true at an earlier time t.
- **PROOF:** Imperial College Prolog formalization of the British Nationality Act 1981, Communications of the ACM, Vol. 29 No. 5 (May 1986), pp. 370–385. ([source](https://philosophy.stackexchange.com/questions/102927/could-law-be-written-in-formal-logic))

### `LOGIC-080` — philosophy_of_language_reference (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER substitute co-referential names inside belief attributions assuming truth preserves across both names.
- **WHEN:** When evaluating epistemic consistency across statements using distinct names for the same referent.
- **WHY:** As in the Greeks' beliefs about Hesperus (evening star) and Phosphorus (morning star) before recognizing both name Venus, Frege and Kripke's naming puzzles show belief contexts block extensional substitution.
- **PROOF:** Philosophy.SE #14323 (Hesperus and Phosphorus naming puzzle / Frege and Kripke) ([source](https://philosophy.stackexchange.com/questions/14323/why-cant-humans-believe-contradictions))

### `LOGIC-084` — foundationalism_cartesian_cogito (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT treat "I think, therefore I am" as a presuppositionless axiom proving a unified subject or persistent "I".
- **WHEN:** When applying Descartes' method of radical doubt to isolate the minimum indubitable epistemic premise.
- **WHY:** The premise "I think" smuggles the existence of a unified thinker ("I") into the antecedent before deducing it in the conclusion; under radical doubt, the true minimum non-circular observation is merely "there are thoughts," without presupposing a unified consciousness.
- **PROOF:** Bernard Williams and Søren Kierkegaard's circularity objection to Descartes' cogito ergo sum on Philosophy SE #70 ([source](https://philosophy.stackexchange.com/questions/70/is-cogito-ergo-sum-false))

### `LOGIC-085` — epistemic_indistinguishability_revelation (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER claim that verifiable future predictions or private personal facts in a text logically guarantee divine authorship.
- **WHEN:** When attempting to specify an epistemic criterion in a human-verifiable text that distinguishes divine omniscience from all non-divine sources.
- **WHY:** Any fact verifiable by a reader—whether global earthquakes, local weather, or private thoughts—could equally be gathered by future surveillance technology combined with a future self's cooperation and sent backward via time travel, creating an unbreakable indistinguishability barrier.
- **PROOF:** Time-travel, future-self collaboration, and monitoring micro-insect counterexample to divine-text preconditions on Philosophy SE #596 ([source](https://philosophy.stackexchange.com/questions/596/what-logical-preconditions-would-guarantee-that-a-book-is-of-divine-origin))

### `LOGIC-087` — common_sense_inductive_inference (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER classify everyday "common sense" beliefs or foundational introspective claims as evidence-free or indubitable axioms.
- **WHEN:** When justifying trivial low-stakes claims or purportedly self-evident foundations like Descartes' cogito as if they lacked empirical support.
- **WHY:** Such acceptances are subconscious inductive surmises (Peirce's logica utens) compressed from long ordinary experience, empathy, and linguistic familiarity—not evidence-free decrees or self-supporting axioms—so treating them as indubitable obscures their fallible empirical grounding.
- **PROOF:** Charles Sanders Peirce's logica utens critique of Descartes' cogito as an instinctive surmise intertwined with ordinary acceptances on Philosophy SE #70304 ([source](https://philosophy.stackexchange.com/questions/70304/why-should-one-accept-trivial-claims-without-evidence))

### `LOGIC-088` — abductive_elimination_fallacy (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER conclude that a remaining hypothesis is true solely by eliminating all known impossible alternatives without proving exhaustiveness.
- **WHEN:** When explaining or diagnosing an event via process-of-elimination where the surviving candidate explanation remains highly improbable.
- **WHY:** Unless the initial candidate set strictly partitions every logically and physically possible explanation, ruling out impossible options merely leaves the least-unlikely member of an incomplete list; settling on an improbable survivor instead of expanding the search commits the Holmesian fallacy.
- **PROOF:** Holmesian fallacy (process-of-elimination fallacy) in Arthur Conan Doyle's The Sign of Four on Philosophy SE #81505 ([source](https://philosophy.stackexchange.com/questions/81505/fallacy-by-sherlock-holmes-eliminate-the-impossible-and-what-remains-must-be-t))

### `LOGIC-092` — doxastic_voluntarism_belief_formation (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER assume an agent can directly choose to believe a proposition via willpower or pragmatic payoffs against their rational assessment.
- **WHEN:** When modeling belief formation or evaluating decision-theoretic wagers (such as Pascal's Wager) that incentivize adopting a belief.
- **WHY:** Under doxastic involuntarism, beliefs are compelled by perceived evidence rather than subject to the will; attempting to choose to believe an absurd or rationally rejected claim purely for utility yields behavioral pretense rather than genuine belief.
- **PROOF:** Doxastic involuntarism vs. Pascal's Wager pragmatic-payoff objection on Philosophy SE #849 ([source](https://philosophy.stackexchange.com/questions/849/to-what-extent-do-we-choose-our-beliefs))

### `LOGIC-094` — evidential_reasoning_negative_observations (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT dismiss failed empirical detections of predicted phenomena as mere "absence of evidence" rather than disconfirming negative observations.
- **WHEN:** When evaluating an existential claim that predicts concrete observable consequences (e.g., detectable signatures) that fail to appear under measurement.
- **WHY:** When a hypothesis entails specific physical observables (such as radar returns from a flying sleigh) and targeted observation detects nothing, that is an informative negative observation against the hypothesis; rescuing it with ad-hoc invisibility claims violates Occam's Razor.
- **PROOF:** Flying-sleigh radar-return negative observation vs. pixie-dust stealth ad-hoc rescue on Philosophy SE #60072 ([source](https://philosophy.stackexchange.com/questions/60072/when-is-absence-of-evidence-not-evidence-of-absence))

### `LOGIC-027` — decision_theory (`SCAR-S2` · `SPEC` · `ENCYC`)
- **DON'T:** NEVER base strategic decisions solely on easily measured quantitative metrics while disregarding, arbitrarily scoring, or treating unmeasurable variables as nonexistent.
- **WHEN:** High-stakes strategic, military, or organizational decision-making where decisive qualitative factors cannot be cleanly quantified.
- **WHY:** Progressing from measuring the easy, to discarding or arbitrarily quantifying the hard-to-measure, to assuming the unmeasured is unimportant, to declaring it nonexistent produces institutional blindness and strategic defeat.
- **PROOF:** McNamara fallacy / quantitative fallacy (Vietnam War enemy body counts analyzed by Yankelovich) ([source](https://en.wikipedia.org/wiki/McNamara_fallacy))

## Tier B — Behavioral, Cognitive & Social Mechanics (7)

### `LOGIC-039` — epistemology of tail risk & institutional memory (`DIAMOND-S3` · `SPEC` · `PRIMARY`)
- **DON'T:** Do NOT reduce systemic risk analysis solely to formal compressible equations (episteme) while discarding uncompressible historical outlier stories and practical heuristics (techne), or treat a recent milder shock as unprecedented.
- **WHEN:** Modeling systemic risk or diagnosing fragility using academic models or recent post-crisis market windows.
- **WHY:** Academic incentives reward formal equations (episteme) over non-compressible historical stories and tricks (techne), causing institutional amnesia that repeats fragile architectures and misjudges tail severity when underlying system robustness declines.
- **PROOF:** Nassim Nicholas Taleb, EconTalk '03-May-2010 Taleb on Black Swans, Fragility, and Mistakes (Part 1)'—explains that 1987 was a more severe outlier than 2008 and that academic incentives toward episteme erase techne and historical memory of fragility known since the Babylonians. ([source](https://www.youtube.com/watch?v=J2g0atBzmW0))

### `LOGIC-107` — debiasing_study_interpretation (`DIAMOND-S3` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT assume merely swapping "90%" for "90 out of 100" cures base-rate neglect unless the joint subgroup counts are explicitly computed.
- **WHEN:** Designing decision-support interfaces or interpreting cognitive-bias research on the frequency-format hypothesis.
- **WHY:** Many studies crediting frequency wording actually pre-computed the conditional counts (turning 80% into 72/90 and 8/10), so raw frequency phrasing alone still leaves users doing the conditional multiplication step wrong.
- **PROOF:** Deciderata critique of frequency-format hypothesis studies showing pre-computed joint counts (72/90, 8/10) drove the observed accuracy gains. ([source](https://www.youtube.com/watch?v=YuURK_q2NR8))

### `LOGIC-034` — dialectics (`DIAMOND-S3` · `SPEC` · `ENCYC`)
- **DON'T:** NEVER equate a mere insult or a traditional dialectical ad hominem (arguing from the target's own premises) with a fallacious ad hominem factual refutation.
- **WHEN:** Evaluating philosophical arguments tailored to an audience's own beliefs (without the arguer endorsing those beliefs) or rhetorical insults directed at an opponent.
- **WHY:** Conflating personal insults or legitimate internal critiques from an opponent's own commitments with the ad hominem fallacy misclassifies valid dialectical refutation as an irrelevant diversion.
- **PROOF:** Ad hominem misconception (abusive insult vs. traditional dialectical ad hominem) ([source](https://en.wikipedia.org/wiki/Ad_hominem))

### `LOGIC-079` — doxastic_logic_contradictions (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT infer immunity to contradictory beliefs from a person's inability to endorse an explicit A and not-A.
- **WHEN:** When testing or modeling human adherence to the law of noncontradiction across separate beliefs.
- **WHY:** While consciously believing A and not-A simultaneously with full understanding (Kant's rationality limit) fails, agents still hold beliefs A and B that are factually contradictory via cognitive dissonance.
- **PROOF:** Philosophy.SE #14323 ("Why can't humans believe contradictions?", Case #1 vs. Case #2) ([source](https://philosophy.stackexchange.com/questions/14323/why-cant-humans-believe-contradictions))

### `LOGIC-105` — probability_representation_for_humans (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER communicate diagnostic error rates to laypeople or juries solely as abstract percentages when concrete natural-frequency counts are available.
- **WHEN:** Explaining false-positive risk in medical consultations, courtroom testimony, or stakeholder briefings.
- **WHY:** Human intuition anchors on headline accuracy percentages and neglects denominators, whereas reframing "5% false positive" as "50 out of 999 sober drivers test positive" exposes the true 1-in-51 ratio immediately without formulas.
- **PROOF:** Learn Fast natural-frequencies debiasing method converting a 5% false-positive rate into 50 false positives out of 999 sober drivers. ([source](https://www.youtube.com/watch?v=XwAtUhssAoI))

### `LOGIC-036` — dialectics (`SCAR-S2` · `SPEC` · `ENCYC`)
- **DON'T:** NEVER conflate a bold, controversial position (bailey) with a modest, easily defended claim (motte) by retreating to the modest claim under challenge and claiming the bold position survives unrefuted.
- **WHEN:** An arguer advances a controversial thesis (bailey), pivots to a modest similar-sounding truism (motte) when challenged, and frames criticism of the bailey as an unreasonable attack on the motte.
- **WHY:** Establishing or defending the modest motte provides no warrant for the stronger bailey; conflating the two shifts the burden of proof and simulates immunity from refutation without addressing the actual claim.
- **PROOF:** Motte-and-bailey fallacy (castle-and-courtyard conflation) ([source](https://en.wikipedia.org/wiki/Motte-and-bailey_fallacy))

### `LOGIC-043` — philosophical_razors (`SCAR-S2` · `SPEC` · `ENCYC`)
- **DON'T:** DO NOT treat Occam's razor as a rigorous arbiter between candidate scientific models rather than an abductive heuristic for model development.
- **WHEN:** Validating or finalizing competing scientific models without independent empirical verification.
- **WHY:** Parsimony aids initial hypothesis generation by avoiding bloated constructs, but provides no deductive guarantee that nature favors the simpler model over a more complex accurate one.
- **PROOF:** Occam's razor in scientific method (abductive heuristic vs. rigorous arbiter) ([source](https://en.wikipedia.org/wiki/Occam%27s_razor))
