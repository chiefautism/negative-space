# Logic, Epistemology & Reasoning (`123` constraints)

> Chesterton's fence, map-territory, motte-and-bailey & McNamara fallacy  
> Pillar: [Strategy, Game Theory & Institutions](README.md) · [Root](../../README.md)

## Tier S — Hard Laws, Proofs, Filings, Recalls, Exploits & Precedents (52)

### `LOGIC-048` — multi_factor_simpson_reversal (`PRIMARY`)
- **DON'T:** DO NOT assume adding extra covariates to a statistical model converges monotonically toward the true causal sign of an explanatory variable.
- **WHEN:** Running sequential covariate adjustment or observational regression with multiple potential confounders B_1,...,B_n without an identified causal graph.
- **WHY:** Because n-factor Simpson's Paradox distributions exist for arbitrarily large n, every newly included conditioning factor can flip the sign of the estimated A-to-X effect relative to the previous specification, making robustness checks by adding covariates inconclusive without causal structure.
- **PROOF:** "Simpson's Paradox with Any Given Number of Factors": geometric construction proving that for any positive integer n, a probability distribution exists in which the inferred effect of A on X reverses every single time an additional factor B_i (i=1,...,n) is introduced. ([source](http://arxiv.org/abs/2502.12864v1))

### `LOGIC-049` — common_cause_conditioning (`PRIMARY`)
- **DON'T:** DO NOT marginalize over a binary third variable B instead of conditioning on B when B and a quaternary variable A share an unobserved minimal binary common cause C.
- **WHEN:** Resolving a Simpson's paradox reversal between events a_1 and a_2 across variable B (binary or 3-variable Gaussian setup) when an unobserved common cause C screens out A from B.
- **WHY:** When C is an unobserved minimal common cause screening A from B, marginalizing over B destroys the directional alignment with C-conditioning, whereas conditioning on B is mathematically guaranteed to recover the same association direction as conditioning on any valid binary common cause C.
- **PROOF:** "Resolution of Simpson's paradox via the common cause principle": proven for minimal binary B, binary C, and quaternary A (and 3 continuous Gaussian variables A_1, A_2, B) that conditioning over any screening binary common cause C gives the same association direction as conditioning over B. ([source](http://arxiv.org/abs/2403.00957v2))

### `LOGIC-053` — binary_paradox_identifiability (`PRIMARY`)
- **DON'T:** NEVER treat the existence of a binary stratifying variable Z that reverses a binary X-Y association as empirical evidence of a causal confounder by itself.
- **WHEN:** Analyzing contingency tables or subgroup splits between two binary variables X and Y with non-extreme dependence.
- **WHY:** Because a reversing binary partition Z is always mathematically guaranteed to exist for non-extreme binary dependence, discovering a sign-flipping split proves nothing beyond arithmetic possibility unless subject-domain causal structure justifies Z as a real pre-treatment or mechanistic variable.
- **PROOF:** "Viewing Simpson's Paradox": algebraic and geometric proof that for any non-extreme statistical dependence between binary variables X and Y, a third binary variable Z reversing their association can always be algebraically constructed. ([source](http://arxiv.org/abs/1804.07940v1))

### `LOGIC-055` — trial_unobserved_confounding (`PRIMARY`)
- **DON'T:** DO NOT treat uniform treatment-effect agreement across all state combinations of observed covariates in a trial as proof against unobserved confounding reversal.
- **WHEN:** Interpreting subgroup-consistent positive or negative effects across arbitrarily many measured covariates in medical or controlled trials with residual unmeasured confounding risk.
- **WHY:** Exhaustive stratification over all measured variables provides zero mathematical immunity against Simpson's paradox: a single unmeasured lurking variable can partition every observed stratum so that every resulting sub-stratum reverses the uniform conclusion.
- **PROOF:** "Simpson's Paradox and the implications for medical trials": constructive demonstration that for any number of observed variables, a trial uniformly showing treatment efficacy in every state combination can invert to show inefficacy in every state combination once an unobserved confounder is added. ([source](http://arxiv.org/abs/1912.01422v1))

### `LOGIC-057` — directed_network_assortativity_reversal (`PRIMARY`)
- **DON'T:** DO NOT infer disassortative degree mixing in growing directed networks from undirected degree-correlation summaries that ignore link direction.
- **WHEN:** Measuring degree-degree mixing patterns in directed growing graphs (such as preferential-attachment, fitness networks, or the World Wide Web) to model resilience, epidemics, or synchronization.
- **WHY:** Collapsing directed edges into undirected mixing statistics pools in-degree and out-degree strata with differing sizes and weights, producing a Simpson's paradox sign flip from positive directed correlation to spurious disassortativity and corrupting downstream dynamical predictions.
- **PROOF:** "Mixing properties of growing networks and the Simpson's paradox": analytical calculations and simulations for preferential-attachment and fitness models prove undirected aggregation induces spurious disassortativity via Simpson's paradox despite genuine positive directed correlations. ([source](http://arxiv.org/abs/cond-mat/0506509v2))

### `LOGIC-064` — probability_infinite_trials (`PRIMARY`)
- **DON'T:** NEVER equate probability-1 ('almost surely') outcomes in an infinite trial sequence with deterministic necessity or impossibility of the complement.
- **WHEN:** Evaluating infinite-horizon random processes such as infinite coin flips or the infinite monkeys on a typewriter thought experiment.
- **WHY:** As trials approach infinity, the failure probability drops to 0 in the limit (1/X -> 0), making an event like typing Hamlet or flipping at least one heads occur 'almost surely' with probability 1, yet the single all-tails infinite sequence remains a coherent, non-impossible outcome in the sample space.
- **PROOF:** Philosophy.SE question on infinite timelines, the gambler's fallacy, and the infinite monkeys/coin-flip 'almost surely' vs. impossibility distinction. ([source](https://philosophy.stackexchange.com/questions/69911/isnt-the-notion-that-everything-will-occur-in-an-infinite-timeline-an-example-o))

### `LOGIC-065` — semantics_truth_bearers (`PRIMARY`)
- **DON'T:** DO NOT treat syntactic declarative statements as identical to the non-linguistic propositions that bear truth-values.
- **WHEN:** Analyzing formal semantics, mathematical philosophy, or equivalent formulations of the same claim across different languages or notations.
- **WHY:** Statements are linguistic objects that express propositions (analogous to distinct programs implementing a single algorithm); equating them forces syntactically distinct expressions like '2 + 2 = 4' and 'two plus two equals four' to become separate propositions rather than one shared truth-bearer.
- **PROOF:** Leitgeb & Hartmann (2014), Introduction to Mathematical Philosophy (Lecture 2-1), on the '2 + 2 = 4' vs. 'two plus two equals four' statement/proposition split. ([source](https://philosophy.stackexchange.com/questions/10894/what-is-the-difference-between-a-statement-and-a-proposition))

### `LOGIC-066` — formal_logic_consequence (`PRIMARY`)
- **DON'T:** NEVER conflate the truth-functional material conditional (φ → ψ) with the meta-logical entailment relation (Γ ⊨ ψ) across interpretations.
- **WHEN:** Evaluating conditional claims, programming boolean logic analogues, or translating between classical and non-classical logics (intuitionistic, paraconsistent, relevantist).
- **WHY:** In classical bivalent logic, (φ → ψ) reduces to (¬φ ∨ ψ) and short-circuits to true whenever φ is false, whereas (Γ ⊨ ψ) requires every arbitrary interpretation making all premises in Γ true to also make ψ true; furthermore, both characterizations diverge in intuitionistic, paraconsistent, and relevantist systems.
- **PROOF:** Philosophy.SE analysis of classical bivalent implication (¬φ ∨ ψ) vs. semantic entailment (Γ ⊨ ψ) and non-classical logic divergences. ([source](https://philosophy.stackexchange.com/questions/12816/difference-between-implication-conditional-and-logical-entailment))

### `LOGIC-067` — ontological_argument_validity (`PRIMARY`)
- **DON'T:** DO NOT accept an ontological existence proof as deductively valid merely by granting the premise that 'existence is part of essence'.
- **WHEN:** Evaluating Anselm-style ontological arguments that infer actual existence from a definition of maximal greatness or completeness.
- **WHY:** Even if existence is required for a thing to count as the greatest or most complete essence, that premise only implies that if the entity fails to exist, it is not the greatest—it commits a non sequitur by turning a conditional definition into an existential claim, as shown by the parallel 'greatest/perfect number' counterexample.
- **PROOF:** Counterexample to Anselm's ontological proof substituting 'the perfect number than which no greater number exists' to expose the existential non sequitur. ([source](https://philosophy.stackexchange.com/questions/825/where-is-the-weakness-in-the-ontological-proof-for-gods-existence))

### `LOGIC-068` — categorical_logic_toposes (`PRIMARY`)
- **DON'T:** NEVER assume the Law of Excluded Middle or the Axiom of Choice can be freely added to a topos without collapsing its constructive or geometric structure.
- **WHEN:** Working with elementary or smooth toposes as foundations for intuitionistic higher-order logic or synthetic differential geometry.
- **WHY:** An elementary topos natively models higher-order intuitionistic logic (without Choice), and enforcing the Axiom of Choice forces its internal logic to collapse into classical logic; conversely, smooth toposes modeling synthetic differential geometry strictly require the Law of Excluded Middle to fail in order to define the infinitesimal line.
- **PROOF:** Categorical logic results on elementary toposes, Cohen forcing/sheaves, Lawvere's foundations, and smooth toposes for synthetic differential geometry. ([source](https://philosophy.stackexchange.com/questions/1238/what-are-the-major-research-programmes-in-contemporary-logic))

### `LOGIC-071` — constructive_negation_rules (`PRIMARY`)
- **DON'T:** DO NOT treat reductio ad absurdum (¬-Introduction) and indirect proof (¬-Elimination) as interchangeable across classical and constructive proof systems.
- **WHEN:** Formalizing proofs by contradiction in natural deduction or verifying whether a derivation remains valid in intuitionistic logic.
- **WHY:** Assuming P to derive Q ∧ ¬Q and concluding ¬P is ¬-Introduction (RAA), whereas assuming ¬P to derive Q ∧ ¬Q and concluding P is ¬-Elimination (indirect proof); stripping ¬-Elimination from classical propositional natural deduction produces intuitionistic logic (equivalent to dropping P ∨ ¬P), so indirect proofs fail constructively.
- **PROOF:** Natural deduction rule separation showing classical propositional logic minus ¬-Elimination (indirect proof) collapses to intuitionistic logic. ([source](https://philosophy.stackexchange.com/questions/561/what-is-the-difference-between-reductio-ad-absurdum-and-proof-by-contradictio))

### `LOGIC-072` — algebraic_identity_ontology (`PRIMARY`)
- **DON'T:** NEVER infer a single shared object from the shared symbol '0', nor equate a partial zero coordinate like 'zero pens' with the full group identity element.
- **WHEN:** Reasoning across distinct algebraic structures (matrices, functions, vectors) or multi-category count spaces using zero or empty-set notation.
- **WHY:** In group theory, additive identity elements differ by structure (n×n zero-matrix, zero-function, n-dimensional zero-vector); in a multi-item count vector [pens, notebooks, pencils], having 'zero pens' represents [0, b, c], which is structurally distinct from 'zero notebooks' [a, 0, c] and from the true group identity [0, 0, 0].
- **PROOF:** Group-theoretic counterexample distinguishing additive identity elements across matrices/functions/vectors and [0, b, c] vs. [0, 0, 0] in ℝ³. ([source](https://philosophy.stackexchange.com/questions/119770/is-there-just-one-zero))

### `LOGIC-074` — paradox_explosion_tradeoff (`PRIMARY`)
- **DON'T:** NEVER attempt to support an unrestricted, self-referential truth predicate inside classical logic without triggering triviality via Explosion.
- **WHEN:** Designing formal systems intended to represent the Liar Paradox directly without semantic stratification or truth-value restrictions.
- **WHY:** Classical logic combines unrestricted bivalent inference with the Principle of Explosion and Law of Excluded Middle; representing the Liar sentence produces a contradiction that explodes into arbitrary theorems unless you either restrict which propositions truth applies to or weaken logic to non-classical systems (like Basic De Morgan / FDE) that drop Excluded Middle or Explosion as axioms.
- **PROOF:** Hartry Field, Saving Truth from Paradox (2009), splitting Liar resolution into truth-restriction vs. weakening Classical Logic to De Morgan (BDM/FDE) systems. ([source](https://philosophy.stackexchange.com/questions/6431/what-formal-logical-systems-resolve-the-liar-paradox))

### `LOGIC-097` — medical_diagnostic_bayesian_inference (`PRIMARY`)
- **DON'T:** NEVER equate a 90% or 95% diagnostic test accuracy with the post-test probability that a positive patient has the disease.
- **WHEN:** Evaluating a positive screening result for an individual animal or patient in clinical practice without computing predictive value.
- **WHY:** At a 5% disease incidence across 100,000 animals with 90% test accuracy, 9,500 false positives swamp 4,500 true positives, yielding only a 32% actual chance of disease; ignoring prevalence caused 50% of surveyed medical students to misstate a 95%-accurate test as 95% certainty.
- **PROOF:** Operators to Owners (Dr. Eric) veterinary diagnostic challenge (5% incidence, 90% accuracy -> 32% PPV) and cited medical student survey where 50% guessed 95%. ([source](https://www.youtube.com/watch?v=BtLVMY-cFaI))

### `LOGIC-098` — rare_disease_screening_calibration (`PRIMARY`)
- **DON'T:** DO NOT treat a positive result on a 99%-accurate test as strong evidence of infection when condition prevalence is 1 in 10,000.
- **WHEN:** Interpreting single-test positive results during population-wide screening for ultra-rare medical conditions.
- **WHY:** A 1% false-positive rate across the 9,999 healthy individuals generates roughly 100 false alarms for every 1 true case, dragging the true posterior probability of having the rare disease below 1% despite 99% test accuracy.
- **PROOF:** Learn Fast breakdown of a 99%-accurate medical test applied to a 1-in-10,000 prevalence condition yielding <1% true probability. ([source](https://www.youtube.com/watch?v=XwAtUhssAoI))

### `LOGIC-099` — epidemiological_cohort_comparison (`PRIMARY`)
- **DON'T:** NEVER infer vaccine or treatment ineffectiveness by comparing raw hospitalized headcounts between vaccinated and unvaccinated groups.
- **WHEN:** Analyzing hospital admission data when one group (such as vaccinated citizens) makes up the vast majority of the population.
- **WHY:** Raw bed counts reflect population size rather than individual risk; during COVID-19, vaccinated patients outnumbered unvaccinated patients in hospitals only because most people were vaccinated, hiding a 5x higher hospitalization rate among the unvaccinated.
- **PROOF:** Learn Fast analysis of COVID-19 hospital occupancy data showing raw headcounts inverted a 5x higher unvaccinated hospitalization rate. ([source](https://www.youtube.com/watch?v=XwAtUhssAoI))

### `LOGIC-100` — low_prevalence_field_testing (`PRIMARY`)
- **DON'T:** DO NOT presume guilt or impairment from a lone positive 95%-accurate breathalyzer reading during random stops at a 1-in-1,000 base rate.
- **WHEN:** Screening random motorists or unselected populations where true positives occur around 0.1% of encounters.
- **WHY:** Across 1,000 drivers, a 5% false-positive rate flags about 50 of the 999 sober drivers alongside 1 actually drunk driver, diluting the positive predictive value of a positive blow to roughly 1 in 51 (about 2%).
- **PROOF:** Learn Fast natural-frequency calculation of a 95%-accurate breathalyzer at a 1-in-1,000 drunk-driver base rate yielding 2% posterior probability. ([source](https://www.youtube.com/watch?v=XwAtUhssAoI))

### `LOGIC-101` — mass_surveillance_alert_triage (`PRIMARY`)
- **DON'T:** NEVER deploy a 99%-accurate biometric or facial-recognition classifier citywide without accounting for false-alarm volume at scale.
- **WHEN:** Running automated threat detection across a population of 1,000,000 civilians to locate roughly 100 actual targets.
- **WHY:** Catching 99 of 100 targets simultaneously misflags 1% of the 999,900 innocent civilians, generating nearly 10,000 false alarms that overwhelm investigators and bury real alerts under a 100:1 noise ratio.
- **PROOF:** Learn Fast city-scale facial recognition model (1,000,000 population, 100 targets, 99% accuracy -> ~10,000 false alarms vs 99 hits). ([source](https://www.youtube.com/watch?v=XwAtUhssAoI))

### `LOGIC-102` — forensic_prosecutors_fallacy (`PRIMARY`)
- **DON'T:** NEVER equate the probability of a random person's DNA matching crime-scene evidence with the probability that the defendant is innocent.
- **WHEN:** Presenting or evaluating forensic match statistics in criminal trials, especially across large metropolitan suspect pools.
- **WHY:** Confusing P(match | innocent) with P(innocent | match) erases the pool of potential false matches; as highlighted in the OJ Simpson blood-match argument, even a small match rate still yields a football stadium full of matching Los Angeles residents.
- **PROOF:** Learn Fast forensic reasoning breakdown of the prosecutor's fallacy and blood-match base-rate arguments in the OJ Simpson trial. ([source](https://www.youtube.com/watch?v=XwAtUhssAoI))

### `LOGIC-103` — criminal_reference_class_conditioning (`PRIMARY`)
- **DON'T:** DO NOT evaluate domestic-abuse motive using the rate at which abused partners are murdered instead of conditioning on the murder having occurred.
- **WHEN:** Assessing prior-abuse evidence in a homicide trial where the victim has already been killed.
- **WHY:** Using the broad denominator of all abused women makes prior abuse look weakly predictive, whereas conditioning on the actual event—battered women who were murdered—flips the probability of partner culpability to around 90%.
- **PROOF:** Learn Fast critique of the OJ Simpson defense's base-rate framing (~90% of murdered battered women are killed by their partners). ([source](https://www.youtube.com/watch?v=XwAtUhssAoI))

### `LOGIC-104` — rare_event_alternative_hypothesis (`PRIMARY`)
- **DON'T:** NEVER convict or conclude foul play solely from an astronomically small accidental odds figure without comparing the base rate of the alternative.
- **WHEN:** Weighing expert witness rarity claims (such as 1-in-73-million accidental odds) against an equally rare criminal explanation.
- **WHY:** Treating P(evidence | accident) as proof of guilt without weighing the tiny prior probability of a mother murdering both children guarantees false convictions whenever both competing hypotheses are exceedingly rare.
- **PROOF:** Learn Fast postmortem of the Sally Clark wrongful conviction based on uncalibrated 1-in-73-million crib-death odds. ([source](https://www.youtube.com/watch?v=XwAtUhssAoI))

### `LOGIC-106` — prior_vs_witness_reliability_triage (`PRIMARY`)
- **DON'T:** NEVER let an 80%-accurate eyewitness or binary sensor override a 90% population base rate when judging which class is more likely.
- **WHEN:** Making a binary classification decision under noisy observation (such as identifying a dark-hour hit-and-run taxi or reading a medical test) where the prior exceeds sensor accuracy.
- **WHY:** In a city with 90 blue and 10 green cabs, an 80%-accurate witness reporting green hits 8 true greens but misidentifies 18 blue cabs, making the majority class over twice as likely; neglecting this caused two-thirds of doctors in a study to pick the wrong binary answer.
- **PROOF:** Deciderata analysis of the blue/green taxi problem (18 false blue vs 8 true green) and cited physician study where 2/3 failed binary test triage. ([source](https://www.youtube.com/watch?v=YuURK_q2NR8))

### `LOGIC-108` — clinical_outcome_aggregation_bias (`PRIMARY`)
- **DON'T:** NEVER select a hospital, vendor, or treatment provider using aggregate survival rates without stratifying by incoming case severity.
- **WHEN:** Comparing overall performance metrics (e.g., 900/1000 vs 800/1000 survivors) across institutions with different patient intake mixes.
- **WHY:** Simpson's paradox allows an inferior provider (Hospital A) to post a higher aggregate rate solely by admitting mostly low-risk patients (900 good-health vs 100 poor-health), while Hospital B outperforms in both poor-health (52.5% vs 30%) and good-health (>98%) subgroups.
- **PROOF:** TED-Ed (Mark Liddell) hospital surgery breakdown showing Hospital B beats Hospital A in every health tier despite lower aggregate survival (800 vs 900/1000). ([source](https://www.youtube.com/watch?v=sxYrzzy3cq8))

### `LOGIC-109` — longitudinal_survival_confounding (`PRIMARY`)
- **DON'T:** NEVER publish or act on aggregate multi-decade survival comparisons between lifestyle cohorts without stratifying by participant age.
- **WHEN:** Evaluating observational cohort studies spanning decades (such as 20-year smoker vs nonsmoker mortality trials).
- **WHY:** Age acts as a lurking variable that can invert the true causal signal; a 20-year UK study made smokers appear to outlive nonsmokers only because the nonsmoker cohort was significantly older at baseline and died of age-related causes.
- **PROOF:** TED-Ed (Mark Liddell) example of the 20-year UK smoking study where unstratified age differences inverted survival rates. ([source](https://www.youtube.com/watch?v=sxYrzzy3cq8))

### `LOGIC-110` — disparate_impact_lurking_variables (`PRIMARY`)
- **DON'T:** DO NOT declare zero racial or demographic disparity from aggregate sentencing statistics without testing conditional victim or case-type subgroups.
- **WHEN:** Auditing legal sentencing, lending, or policy datasets where cases cluster within subgroups that carry different baseline penalties.
- **WHY:** In Florida death-penalty data, aggregate rates hid anti-Black defendant disparity (making white defendants look slightly more likely to receive death sentences) because white-victim homicides drew far more death sentences and most murders were intra-racial, reversing the trend inside every victim-race stratum.
- **PROOF:** TED-Ed (Mark Liddell) citation of Florida death-penalty sentencing data reversed by victim-race stratification. ([source](https://www.youtube.com/watch?v=sxYrzzy3cq8))

### `LOGIC-120` — probability_independent_trials (`PRIMARY`)
- **DON'T:** NEVER alter probability estimates for an independent random event based on a preceding streak of identical results.
- **WHEN:** When forecasting the next trial in an independent random sequence after five consecutive identical outcomes.
- **WHY:** Independent trials have no memory of past outcomes, so assuming a streak of five coin heads changes the fixed 50% probability of the next flip produces systematically wrong predictions.
- **PROOF:** Practical Psychology ("12 Cognitive Biases Explained - How to Think Better and More Logically Removing Bias"): gambler's fallacy example noting that flipping heads five times in a row does not push the next flip above a 50% probability of heads. ([source](https://www.youtube.com/watch?v=wEwGBIr_RIw))

### `LOGIC-001` — causal_inference (`ENCYC`)
- **DON'T:** DO NOT deduce a cause-and-effect relationship between two variables solely from their observed statistical correlation or co-occurrence.
- **WHEN:** Observational analysis where two events or variables co-vary without explicit causal assumptions or frameworks (such as Bradford Hill criteria, Granger causality, or convergent cross mapping).
- **WHY:** Observed association alone cannot exclude common causes, coincidental co-occurrence, or conflation (errantly merging two distinct events, ideas, or databases into one).
- **PROOF:** Cum hoc ergo propter hoc (correlation-implies-causation / conflation fallacy) ([source](https://en.wikipedia.org/wiki/Correlation_does_not_imply_causation))

### `LOGIC-002` — causal_inference (`ENCYC`)
- **DON'T:** DO NOT infer that an earlier event caused a later event merely because the second occurred chronologically after the first.
- **WHEN:** Temporal ordering of events where event B follows event A and succession alone is treated as establishing necessary causation.
- **WHY:** Temporal precedence is insufficient for causation; treating sequence as necessity conflates mere succession with causal production without ruling out alternative causes or explicit causal assumptions.
- **PROOF:** Post hoc ergo propter hoc (chronological succession as causal necessity) ([source](https://en.wikipedia.org/wiki/Correlation_does_not_imply_causation))

### `LOGIC-003` — causal_inference (`ENCYC`)
- **DON'T:** NEVER conclude that a causal claim is false merely because the correlation-to-causation argument used to support it is fallacious.
- **WHEN:** Auditing an argument that commits cum hoc ergo propter hoc or post hoc ergo propter hoc to argue for a causal hypothesis.
- **WHY:** Exposing invalid causal reasoning establishes only that the premise fails to prove the conclusion, not that the underlying causal conclusion itself is false.
- **PROOF:** Correlation-does-not-imply-causation validity scope (flawed reasoning ≠ false conclusion) ([source](https://en.wikipedia.org/wiki/Correlation_does_not_imply_causation))

### `LOGIC-004` — causal_inference (`ENCYC`)
- **DON'T:** NEVER infer that event X caused event Y solely because event Y closely followed event X in temporal order.
- **WHEN:** Evaluating two sequential events (X preceding Y) without controlling for external confounding factors.
- **WHY:** Mere temporal succession establishes chronological order, not a causal mechanism, and ignores other factors potentially responsible for producing Y.
- **PROOF:** Post hoc ergo propter hoc fallacy ("The rooster crows immediately before sunrise; therefore the rooster causes the sun to rise.") ([source](https://en.wikipedia.org/wiki/Post_hoc_ergo_propter_hoc))

### `LOGIC-005` — causal_inference (`ENCYC`)
- **DON'T:** DO NOT conflate post hoc ergo propter hoc (strict temporal precedence) with cum hoc ergo propter hoc (simultaneous or unsequenced correlation).
- **WHEN:** Diagnosing questionable-cause fallacies where events either occur sequentially or occur simultaneously with insignificant or unknown chronological ordering.
- **WHY:** Post hoc specifically infers causality from preceding order, whereas cum hoc infers causality from simultaneous co-occurrence; conflating them misidentifies whether temporal ordering drove the invalid inference.
- **PROOF:** Questionable-cause taxonomy distinguishing post hoc ergo propter hoc ("after this, therefore because of this") from cum hoc ergo propter hoc ("with this, therefore because of this") ([source](https://en.wikipedia.org/wiki/Post_hoc_ergo_propter_hoc))

### `LOGIC-006` — epistemology (`ENCYC`)
- **DON'T:** NEVER treat an authority figure's opinion as a deductively valid logical proof of a conclusion.
- **WHEN:** Citing an authority's stance (argumentum ab auctoritate / ad verecundiam) as evidence in an argument, even when the authority is real, pertinent, and widely accepted.
- **WHY:** Authoritative testimony yields at best fallible, defeasible support rather than truth-preserving logical entailment, so the conclusion remains vulnerable to error despite expert endorsement.
- **PROOF:** Argumentum ad verecundiam (fallibility of appeal to authority) ([source](https://en.wikipedia.org/wiki/Argument_from_authority))

### `LOGIC-007` — epistemology (`ENCYC`)
- **DON'T:** NEVER claim a non-circular logical justification for inferring unobserved future cases solely from past observed instances.
- **WHEN:** Attempting to justify inductive empirical laws deductively or non-circularly from past observations alone.
- **WHY:** Any attempt to justify induction by citing its past reliability presupposes that the future resembles the past, begging the question in an inescapable circularity.
- **PROOF:** David Hume's problem of induction (1739; C. D. Broad's "the glory of science and the scandal of philosophy") ([source](https://en.wikipedia.org/wiki/Problem_of_induction))

### `LOGIC-008` — epistemology_and_metaethics (`ENCYC`)
- **DON'T:** NEVER infer a prescriptive moral conclusion ("what ought to be") purely from descriptive factual premises ("what is").
- **WHEN:** Deriving ethical, aesthetic, or normative judgements strictly from objective factual observations without an explicit normative bridge.
- **WHY:** Descriptive statements establish only empirical states of affairs and contain no logical entailment of obligation or value, making any unbridged transition from "is" to "ought" incoherent.
- **PROOF:** Hume's law / Hume's guillotine (David Hume's is–ought problem and the fact–value distinction) ([source](https://en.wikipedia.org/wiki/Is%E2%80%93ought_problem))

### `LOGIC-009` — epistemology_and_metaethics (`ENCYC`)
- **DON'T:** DO NOT equate moral properties directly with natural empirical properties without surviving the check of whether it remains an open question whether the natural property is actually good.
- **WHEN:** Defining moral goodness as identical to a measurable or natural property in ethical naturalism.
- **WHY:** If one can coherently ask whether an instance of that natural property is good, the identity fails to close the fact–value gap and smuggles in an unexamined normative premise.
- **PROOF:** G. E. Moore's open-question argument against ethical naturalism (naturalistic fallacy debate) ([source](https://en.wikipedia.org/wiki/Is%E2%80%93ought_problem))

### `LOGIC-010` — informal_fallacies (`ENCYC`)
- **DON'T:** DO NOT infer that a factual claim is false from a repugnant character trait, motive, or physical attribute of the speaker making the claim.
- **WHEN:** Speaker A asserts a claim of fact and responder B cites a personal trait, motive, or background attribute of A to dismiss the claim without addressing its substance.
- **WHY:** The speaker's character is logically irrelevant to the truth value of the factual claim; diverting to personal attributes leaves the proposition unrefuted and rejects sound information solely because of its source.
- **PROOF:** Argumentum ad hominem (character/motive diversion replacing refutation) ([source](https://en.wikipedia.org/wiki/Ad_hominem))

### `LOGIC-011` — informal_fallacies (`ENCYC`)
- **DON'T:** DO NOT presuppose the truth of the conclusion inside the premises offered to justify that conclusion.
- **WHEN:** Constructing a deductive or explanatory argument where a premise assumes an undemonstrated conclusion or restates an intrinsic tautology (e.g., "wool sweaters beat nylon because wool has higher wool content").
- **WHY:** Circular premises contribute zero independent evidential or explanatory power: anyone who doubts the conclusion has equal reason to reject the premise that assumes it.
- **PROOF:** Begging the question (petitio principii / circular wool-content justification) ([source](https://en.wikipedia.org/wiki/Begging_the_question))

### `LOGIC-012` — informal_fallacies (`ENCYC`)
- **DON'T:** DO NOT shift the semantic sense of a word or phrase across premises and conclusion while treating it as an invariant term.
- **WHEN:** Arguments using undefined or polysemous terms whose meaning changes across steps or differs from the sense understood by the audience (stemming from lexical ambiguity rather than grammar).
- **WHY:** Calling two distinct concepts by the same name creates a spurious bridge between unconnected premises and conclusions, invalidating the inference via hidden semantic substitution.
- **PROOF:** Fallacy of equivocation (lexical ambiguity sense-shift) ([source](https://en.wikipedia.org/wiki/Equivocation))

### `LOGIC-013` — informal_fallacies (`ENCYC`)
- **DON'T:** NEVER reject an initial policy or action by asserting a chain reaction to an extreme disaster without providing a warrant demonstrating that the initial step is actually likely to cause the claimed effects.
- **WHEN:** Debating an incremental decision where an opponent invokes an extreme downstream chain reaction without demonstrating the causal process connecting each step.
- **WHY:** Without a warrant demonstrating the causal mechanism from the small step to the severe outcome, the argument exaggerates probable consequences into fearmongering rather than establishing causal likelihood.
- **PROOF:** Slippery-slope fallacy (thin edge of the wedge, domino fallacy, camel's nose in the tent, parade of horribles) ([source](https://en.wikipedia.org/wiki/Slippery_slope))

### `LOGIC-014` — informal_fallacies (`ENCYC`)
- **DON'T:** DO NOT assume a binary, discrete transition from category A to category B when evaluating an incremental change along a spectrum.
- **WHEN:** Analyzing gradual or incremental steps between an acceptable state A and an undesirable state B where intermediate stopping points exist.
- **WHY:** Assuming an immediate discrete jump from A to B ignores the possibility of middle ground and treats a continuous gradient as an all-or-nothing collapse.
- **PROOF:** Slippery-slope fallacy as a subset of the continuum fallacy (boiling frog / dam burst) ([source](https://en.wikipedia.org/wiki/Slippery_slope))

### `LOGIC-015` — informal_fallacies (`ENCYC`)
- **DON'T:** NEVER claim to have refuted an opponent's position by covertly substituting a different, unstated proposition and refuting that substitute instead.
- **WHEN:** Polemical or emotionally charged debates where an opponent's thesis is restated or distorted without acknowledging the distinction.
- **WHY:** Standing up and knocking down an altered proposition creates only an illusion of defeat while leaving the opponent's actual proposition completely unrefuted.
- **PROOF:** Straw man fallacy (United Kingdom pub-game idiom: Aunt Sally; "putting words in one's mouth") ([source](https://en.wikipedia.org/wiki/Straw_man))

### `LOGIC-016` — mereological_logic (`ENCYC`)
- **DON'T:** NEVER infer that a whole system possesses a property merely because one or even every proper part of that whole possesses it.
- **WHEN:** Part-to-whole inferences projecting a property of a component (e.g., rubber tire → rubber vehicle) or of every constituent (e.g., non-living atoms → non-living composite) onto the whole.
- **WHY:** Wholes combine heterogeneous parts and exhibit emergent system-level properties (such as life arising from non-living atoms) that do not exist in or transfer from individual parts.
- **PROOF:** Fallacy of composition (rubber-tire vehicle / non-living atoms emergence) ([source](https://en.wikipedia.org/wiki/Fallacy_of_composition))

### `LOGIC-017` — mereological_logic (`ENCYC`)
- **DON'T:** NEVER deduce that an individual member or part possesses a property solely because the aggregate whole or group exhibits it.
- **WHEN:** Whole-to-part inferences attributing an aggregate group trait or emergent system property to an individual constituent (e.g., second grade eats much ice cream → individual second-grader Carlos eats much ice cream).
- **WHY:** Aggregate or emergent properties of a whole need not distribute uniformly to—or even exist within—its individual constituents.
- **PROOF:** Fallacy of division (mereological whole-to-part projection) ([source](https://en.wikipedia.org/wiki/Fallacy_of_division))

### `LOGIC-018` — philosophical_razors (`ENCYC`)
- **DON'T:** NEVER apply Occam's razor to choose between competing hypotheses that make different empirical predictions.
- **WHEN:** Comparing candidate theories whose predictions diverge or whose explanatory power is unequal.
- **WHY:** Parsimony only arbitrates between theories making the same prediction with equal explanatory power; using simplicity when predictions differ substitutes assumption-counting for empirical falsification or discrimination.
- **PROOF:** Occam's razor scope constraint (lex parsimoniae / equal explanatory power requirement) ([source](https://en.wikipedia.org/wiki/Occam%27s_razor))

### `LOGIC-019` — philosophy_of_science (`ENCYC`)
- **DON'T:** NEVER classify a theory or statement as scientifically falsifiable unless its own logical structure and initial conditions formally exclude some describable empirical observation.
- **WHEN:** Evaluating whether a hypothesis satisfies the demarcation criterion by making formal, testable predictions within a conventional empirical language.
- **WHY:** A statement whose logical structure excludes no empirical observation cannot be contradicted by evidence, stripping it of predictive utility and scientific testability.
- **PROOF:** Karl Popper's falsifiability criterion (The Logic of Scientific Discovery, 1934) ([source](https://en.wikipedia.org/wiki/Falsifiability))

### `LOGIC-020` — philosophy_of_science (`ENCYC`)
- **DON'T:** DO NOT attempt to verify universal empirical laws by accumulating confirming observations instead of testing for a single falsifying counterexample.
- **WHEN:** Evaluating universal generalizations across unbounded empirical populations in contrast to logical positivist verifiability.
- **WHY:** Verifying a universal claim requires empirically observing every instance (pragmatically impossible), whereas a single valid counterexample suffices logically to refute it within an agreed empirical language.
- **PROOF:** Popper's verification–falsification asymmetry ("All swans are white" vs. observation of a single black swan) ([source](https://en.wikipedia.org/wiki/Falsifiability))

### `LOGIC-021` — philosophy_of_science (`ENCYC`)
- **DON'T:** NEVER conflate falsifiability (a logical property of a theory's structure) with falsificationism (the methodological practice of actively seeking disconfirming evidence).
- **WHEN:** Distinguishing formal logical testability from practical scientific methodology where raw observations remain contested.
- **WHY:** Conflating logic with methodology obscures the fact that outside a conventionally accepted empirical language, an isolated counter-observation constitutes at best a problematic methodological refutation rather than a clean logical contradiction.
- **PROOF:** Popperian falsifiability vs. Lakatos's falsificationism distinction ([source](https://en.wikipedia.org/wiki/Falsifiability))

### `LOGIC-022` — probability_logic (`ENCYC`)
- **DON'T:** NEVER assign a higher probability to a logical conjunction (A ∧ B) than to its constituent claim A alone.
- **WHEN:** Evaluating compound statements or narratives where adding extra plausible or descriptive details (∧ B) makes the combined statement appear more likely than A by itself.
- **WHY:** Adding conjunct B can turn a true A into a false A ∧ B when B is false, whereas a false A guarantees A ∧ B is false regardless of B; thus A ∧ B can never be more likely than A.
- **PROOF:** Conjunction fallacy (Linda problem / A ∧ B probability upper bound) ([source](https://en.wikipedia.org/wiki/Conjunction_fallacy))

### `LOGIC-023` — propositional_logic (`ENCYC`)
- **DON'T:** NEVER deduce the antecedent P from an indicative conditional "If P, then Q" and the truth of its consequent Q.
- **WHEN:** Indicative conditional reasoning of the form P → Q combined with premise Q to conclude P (or Q → P), such as inferring a broken lamp from a dark room.
- **WHY:** It confuses sufficiency with necessity: consequent Q can arise from alternative antecedents (e.g., no lamp or an off switch), leaving P false even when both P → Q and Q hold true.
- **PROOF:** Affirming the consequent (converse error / P→Q, Q ⊢ P) ([source](https://en.wikipedia.org/wiki/Affirming_the_consequent))

### `LOGIC-024` — propositional_logic (`ENCYC`)
- **DON'T:** NEVER infer ¬Q from an indicative conditional "If P, then Q" and the negation of its antecedent ¬P unless P and Q represent the same proposition.
- **WHEN:** Mixed hypothetical syllogisms of the form P → Q, ¬P ⊢ ¬Q where P and Q are distinct propositions (not trivially reducible to modus tollens by propositional identity).
- **WHY:** Denying the "if" clause removes only one sufficient condition for Q; even with true premises, Q can still hold through other conditions, rendering the inverse inference invalid.
- **PROOF:** Denying the antecedent (inverse error / P→Q, ¬P ⊢ ¬Q) ([source](https://en.wikipedia.org/wiki/Denying_the_antecedent))

### `LOGIC-025` — propositional_logic (`ENCYC`)
- **DON'T:** DO NOT frame two contrary options that could both be false as exhaustive contradictories in a disjunctive premise.
- **WHEN:** Deductive or defeasible arguments (constructive dilemma, destructive dilemma, or disjunctive syllogism) presenting only two absolute alternatives while viable or intermediate options exist.
- **WHY:** Even if the deductive step from the disjunction is formally valid, excluding valid third options or vagueness renders the disjunctive premise false and the forced conclusion unsound.
- **PROOF:** False dilemma (false dichotomy / contraries-as-contradictories) ([source](https://en.wikipedia.org/wiki/False_dilemma))

### `LOGIC-026` — semantics_and_modeling (`ENCYC`)
- **DON'T:** NEVER confuse a conceptual model, semantic term, statistical abstraction, or menu with the underlying physical reality it represents.
- **WHEN:** Using semantic labels, statistical models, logistics abstractions, or business representations as proxies for real-world entities.
- **WHY:** Mistaking an abstraction or reaction for the thing itself hides model-to-reality discrepancies, causing decisions tuned to model artifacts to fail against physical reality.
- **PROOF:** Alfred Korzybski's map–territory relation ("the map is not the territory"; "the word is not the thing"; Alan Watts's "The menu is not the meal") ([source](https://en.wikipedia.org/wiki/Map%E2%80%93territory_relation))

## Tier A — Empirical Failure Modes & Postmortems (42)

### `LOGIC-028` — epistemic_tinkering_and_optionality (`PRIMARY`)
- **DON'T:** Do NOT suppress or heavily penalize small, bounded-cost mistakes in experimentation or tinkering.
- **WHEN:** Designing social, organizational, or innovation incentives under fat-tailed uncertainty.
- **WHY:** Anything of small cost acts as an option purchase that buys information and discovery; penalizing small errors suppresses decentralized learning while concentrating fragility into rare, catastrophic failures.
- **PROOF:** Nassim Nicholas Taleb, 'Black Swans, Fragility, and Mistakes' (03-May-2010), arguing that small mistakes are low-cost discovery options ('price for an option, price for information') whereas large mistakes are crippling. ([source](https://www.youtube.com/watch?v=J2g0atBzmW0))

### `LOGIC-047` — index_survivorship_bias (`PRIMARY`)
- **DON'T:** DO NOT backtest small-cap index strategies using only current surviving constituents instead of reconstructed historical membership including delisted, graduated, and demoted names.
- **WHEN:** Evaluating equal-weight or factor portfolios over multi-year horizons in high-turnover small-cap or emerging-market equity indices (e.g., >80% 9-year turnover).
- **WHY:** Excluding delisted failures along with graduated winners and demoted laggards truncates the true historical universe, mechanically inflating backtested annual returns by ~23% and Sharpe ratios by ~9% even when all non-delisted categories remain publicly traded.
- **PROOF:** "Survivorship Bias in Emerging Market Small-Cap Indices: Evidence from India's NIFTY Smallcap 250" (1,437 stocks, 2016-2025): survivor-only backtesting overstates annual returns by 4.94 pp (23.3%) and Sharpe ratios by 0.097 (9.1%) amid 82.5% turnover (16.1% delisted, 33.1% graduated, 33.2% demoted). ([source](http://arxiv.org/abs/2603.19380v1))

### `LOGIC-050` — federated_simpson_aggregation (`PRIMARY`)
- **DON'T:** NEVER rely on standard client-server parameter alignment or control-variate drift correction alone to aggregate federated learning models across Simpson's Paradox client distributions.
- **WHEN:** Training federated learning models where local client subsets exhibit opposite or vanished feature-label trends relative to the pooled global distribution.
- **WHY:** Standard Non-IID FL methods assume local gradients only suffer variance or covariate shift around a shared trend; when local subset trends invert the global trend, naive parameter aggregation yields a global model that misrepresents the true global data distribution unless local critical factors are counterfactually aligned and decorrelated.
- **PROOF:** "FedCFA: Alleviating Simpson's Paradox in Model Aggregation with Counterfactual Federated Learning": benchmarked across six datasets showing existing Non-IID FL alignment/control-variate methods perform mediocrely under Simpson's Paradox unless augmented with counterfactual factor replacement and factor decorrelation (FDC) loss. ([source](http://arxiv.org/abs/2412.18904v1))

### `LOGIC-051` — paradox_discovery_redundancy (`PRIMARY`)
- **DON'T:** DO NOT report or rank raw multidimensional Simpson's paradox discoveries without deduplicating sibling-child, separator, and statistic-equivalent splits.
- **WHEN:** Automated mining of multidimensional tabular datasets for sub-population trend reversals across large attribute hierarchies.
- **WHY:** Equivalent subset selections, identical sub-population partitions, and correlated outcome variables generate >40% duplicate paradox alerts that waste up to 60% of search compute and drown out structurally robust reversals under data perturbation.
- **PROOF:** "Finding Non-Redundant Simpson's Paradox from Multidimensional Data": experiments on real-world datasets show >40% of discovered multidimensional paradoxes are redundant across those three equivalence classes, and redundancy-aware pruning cuts runtime by up to 60%. ([source](http://arxiv.org/abs/2511.00748v1))

### `LOGIC-052` — retrieval_benchmark_survivorship_bias (`PRIMARY`)
- **DON'T:** DO NOT train or evaluate retrieval and QA models on benchmark subsets that discard unanswered queries as unanswerable without auditing collection coverage.
- **WHEN:** Building, training, or scoring neural rankers and QA systems on human-annotated passage datasets where queries without annotated positives were dropped.
- **WHY:** Dropping hard-to-annotate valid queries biases the dataset toward easy information-need types, artificially inflating absolute evaluation metrics and starving trained models of harder query distributions, which degrades real-world transfer and completeness-adjusted accuracy.
- **PROOF:** "On Survivorship Bias in MS MARCO": MS MARCO discarded 38-45% of queries lacking annotator-found answers despite ~2/3 being answerable via modern ranking; simulating higher survivorship bias cuts model scores by up to 9.9% on fuller annotations and 3.5% in zero-shot transfer. ([source](http://arxiv.org/abs/2204.12852v1))

### `LOGIC-054` — world_model_survivorship_bias (`PRIMARY`)
- **DON'T:** NEVER train or deploy an autonomous driving world model for trajectory reward scoring exclusively on routine safe driving logs.
- **WHEN:** Using generative world models as imagination engines to roll out and score candidate ego trajectories in safety-critical driving scenarios.
- **WHY:** Prevailing driving datasets almost exclusively contain trajectories that end safely, so the learned transition prior hallucinates collision avoidance or benign futures even on crash-bound ego plans, blinding the planner's reward function to imminent collisions.
- **PROOF:** "Breaking survivorship bias in driving world models": baseline world models trained on prevailing safe-ending driving datasets imagine benign outcomes during imminent collisions, failing on NAVSIM and real pedestrian-dummy crossing tests until trained jointly on accident videos with a bounding-box objective. ([source](http://arxiv.org/abs/2611.11516v1))

### `LOGIC-056` — recsys_closed_loop_eval_bias (`PRIMARY`)
- **DON'T:** DO NOT rank candidate recommendation models offline using raw user-interaction logs from a deployed recommender without correcting for the deployed policy's exposure bias.
- **WHEN:** Conducting offline comparative evaluation of recommendation models on observational feedback logs generated by an existing production recommender.
- **WHY:** Users can only give feedback on items exposed by the production system, so a tiny minority of heavily exposed items acts as a closed-loop confounder across exposure strata, causing aggregate offline metrics to invert true open-loop model rankings.
- **PROOF:** "The Simpson's Paradox in the Offline Evaluation of Recommendation Systems": stratified experiments on Yahoo! and Coat open-loop datasets show a small minority of heavily exposed items induces Simpson's paradox; accounting for deployed exposure improves Kendall rank correlation with randomized eval by 14% (Yahoo!) and 40% (Coat). ([source](http://arxiv.org/abs/2104.08912v1))

### `LOGIC-058` — observational_confounder_cascade (`PRIMARY`)
- **DON'T:** DO NOT draw causal claims from pooled or single-variable-stratified observational AI-agent PR metrics without controlling for repository selection and PR commit structure.
- **WHEN:** Analyzing cross-sectional software-engineering telemetry across heterogeneous AI coding agents, repositories, and commit counts.
- **WHY:** Dominant agent composition (e.g., Codex at 64.9%) creates an initial Simpson's paradox when pooled, while stopping after one layer of stratification leaves large illusory within-agent gaps driven by repository mix and single-vs-multi-commit PR structure.
- **PROOF:** "Beyond Simpson's Paradox: A Cascade of Confounders in AI Agent Pull-Request Co-Authorship" (33,596 AIDev PRs): pooled Co-Authored-By merge deficit (53.8% vs 79.8%) flips per agent (Copilot +41.2 pp, Devin +33.5 pp) due to Codex's 64.9% share, then collapses under within-repo controls (Devin +1.6 pp, p=0.73) and multi-commit PR controls (Copilot +4.8 pp, p=0.59). ([source](http://arxiv.org/abs/2606.22711v1))

### `LOGIC-059` — mt_aggregation_level_paradox (`PRIMARY`)
- **DON'T:** DO NOT evaluate or rule out the accuracy-fluency tradeoff in machine translation using corpus-level aggregate quality correlations.
- **WHEN:** Benchmarking machine translation quality dimensions or analyzing whether adequacy/accuracy and fluency compete in decoding or human evaluation.
- **WHY:** Across heterogeneous documents or systems, overall translation capability drives both accuracy and fluency upward at the corpus level, masking the genuine per-sentence tradeoff where capturing fine source detail degrades target-language fluency.
- **PROOF:** "Simpson's Paradox and the Accuracy-Fluency Tradeoff in Translation": demonstrates that accuracy and fluency correlate positively at the corpus level (explaining Callison-Burch et al., 2007 rater findings) while negatively trading off at the individual source-segment level. ([source](http://arxiv.org/abs/2402.12690v2))

### `LOGIC-061` — association_rule_simpson_masking (`PRIMARY`)
- **DON'T:** NEVER apply classical unweighted association-rule measures assuming customer homogeneity directly to pooled multi-location brick-and-mortar retail transaction data.
- **WHEN:** When discovering purchasing association rules across brick-and-mortar retail stores located in geographically and demographically diverse areas.
- **WHY:** Classical association-rule metrics assume a homogeneous customer population, so aggregating transactions across demographically and geographically heterogeneous stores triggers Simpson's paradox that cancels or hides genuine subgroup association rules, requiring subgroup-weighted entropy measures to recover them.
- **PROOF:** Modified Entropy Measure for Detection of Association Rules Under Simpson's Paradox Context (real-world case study of a major fashion-goods brick-and-mortar retailer where standard measures failed to detect rules hidden by geographic and demographic diversity) ([source](http://arxiv.org/abs/1210.1288v1))

### `LOGIC-062` — population_median_survivorship_inversion (`PRIMARY`)
- **DON'T:** DO NOT infer individual protoplanetary disc mass growth or stationary mass distributions from an observed temporal increase in the median mass of surviving discs.
- **WHEN:** When analyzing observed mass-distribution evolution across protoplanetary disc populations undergoing turbulence-driven viscous accretion and inside-out internal photoevaporative dispersal.
- **WHY:** Rapid photoevaporative removal of low-mass discs preferentially truncates the light end of the population, driving an apparent upward shift in the surviving cohort's median mass even though individual discs are losing mass—an inversion that persists both when disc properties are independent and when correlated with stellar mass.
- **PROOF:** The survivorship bias of protoplanetary disc populations (population synthesis and numerical simulations showing rapid removal of light discs raises surviving median disc mass under viscous-photoevaporative inside-out dispersal) ([source](http://arxiv.org/abs/2505.05578v1))

### `LOGIC-063` — cohort_metric_survivorship_asymmetry (`PRIMARY`)
- **DON'T:** NEVER assume survivorship bias shifts all population summary medians identically or use median accretion rate evolution to capture the inside-out photoevaporation survivorship signature.
- **WHEN:** When using population synthesis summary statistics in large protoplanetary disc surveys to distinguish viscous-photoevaporative evolution from MHD wind-driven accretion.
- **WHY:** Under viscous-photoevaporative inside-out dispersal, selective loss of light discs causes surviving median disc mass to increase over time (a signature rarely seen in MHD wind-driven accretion), whereas median accretion rate decreases monotonically with time and masks this survivorship bias.
- **PROOF:** The survivorship bias of protoplanetary disc populations (numerical verification showing median disc mass rises via light-disc removal under inside-out photoevaporation while median accretion rate decreases with time) ([source](http://arxiv.org/abs/2505.05578v1))

### `LOGIC-069` — probabilistic_falsifiability (`PRIMARY`)
- **DON'T:** DO NOT treat statistical idealizations like 'this coin is fair' as empirically falsifiable in finite time by observing physical coin tosses.
- **WHEN:** Testing probabilistic claims about ideal random processes against finite sequences of physical observations.
- **WHY:** Asking if 'this coin is fair' is falsifiable confuses two distinct pictures (Wittgenstein, Philosophical Investigations §193–§195): fairness refers to the symbolic rule of an ideal 50-50 process over all infinite future flips, not a physical property of the copper disc, and any arbitrarily long finite run of heads retains nonzero probability.
- **PROOF:** Wittgenstein's Philosophical Investigations §193–§195 critique applied to falsifying the fairness of a physical coin in finite flips. ([source](https://philosophy.stackexchange.com/questions/412/is-the-claim-this-coin-is-fair-falsifiable))

### `LOGIC-070` — causal_regress_logic (`PRIMARY`)
- **DON'T:** NEVER invoke classical propositional logic alone to prove or rule out infinite causal regresses, nor treat uncaused first causes as the sole alternative.
- **WHEN:** Debating cosmological first-cause arguments, temporal chains, or the compatibility of 'everything has a cause' with 'no infinite regress'.
- **WHY:** Classical propositional logic contains no built-in rules about time or infinite causal chains, so any logical conclusion on regress only reflects assumptions smuggled into the premises; moreover, denying both infinite regress and uncaused events still leaves coherent mutual-causation cycles (A ⇒ B ⇒ C ⇒ A) unless cycles are also excluded by fiat.
- **PROOF:** Philosophy.SE analysis of Aristotle's first mover and the conflict between universal causation and no-infinite-regress admitting A ⇒ B ⇒ C ⇒ A causal cycles. ([source](https://philosophy.stackexchange.com/questions/6388/is-infinite-regress-of-causation-possible-is-infinite-regress-of-causation-nece))

### `LOGIC-073` — computational_legal_formalism (`PRIMARY`)
- **DON'T:** DO NOT encode statutory law in classical, monotonic formal logic under the assumption that statutes are self-contained and truth-values are time-invariant.
- **WHEN:** Translating real legislation into executable logic programs (such as Prolog) or automated statutory consistency checkers.
- **WHY:** As Imperial College's Prolog formalization of the British Nationality Act 1981 demonstrated, real statutes depend on unstated legal background knowledge, counterfactual conditionals, temporal event reasoning, non-monotonic default rules for discretionary waivers (e.g., by the Home Secretary), and retroactive effects that flip whether a proposition was true at an earlier time t.
- **PROOF:** Imperial College Prolog formalization of the British Nationality Act 1981, Communications of the ACM, Vol. 29 No. 5 (May 1986), pp. 370–385. ([source](https://philosophy.stackexchange.com/questions/102927/could-law-be-written-in-formal-logic))

### `LOGIC-076` — epistemic_category_errors (`PRIMARY`)
- **DON'T:** DO NOT call facts or deductive arguments 'true', nor assume a logically valid argument brings its conclusion's referent into physical reality.
- **WHEN:** Distinguishing states of affairs in the world, truth-bearing propositions/sentences, and deductive arguments for existential claims.
- **WHY:** Facts are parts of reality (like physical chairs) rather than truth-bearers, while arguments are valid and truth-conserving rather than 'true'; treating validity as reality-altering falsely implies that constructing a valid argument for an entity (such as God) causes that entity to exist.
- **PROOF:** Russellian fact vs. proposition distinction and existential argument critique on Philosophy.SE ('the fact that grass is green is true' category error). ([source](https://philosophy.stackexchange.com/questions/8053/what-is-the-difference-between-fact-and-truth))

### `LOGIC-080` — philosophy_of_language_reference (`PRIMARY`)
- **DON'T:** NEVER substitute co-referential names inside belief attributions assuming truth preserves across both names.
- **WHEN:** When evaluating epistemic consistency across statements using distinct names for the same referent.
- **WHY:** As in the Greeks' beliefs about Hesperus (evening star) and Phosphorus (morning star) before recognizing both name Venus, Frege and Kripke's naming puzzles show belief contexts block extensional substitution.
- **PROOF:** Philosophy.SE #14323 (Hesperus and Phosphorus naming puzzle / Frege and Kripke) ([source](https://philosophy.stackexchange.com/questions/14323/why-cant-humans-believe-contradictions))

### `LOGIC-082` — scientific_modeling_epistemology (`PRIMARY`)
- **DON'T:** NEVER equate using a known-false scientific approximation with irrationally believing a contradiction.
- **WHEN:** When an engineer or scientist deploys a simplified model known not to be literally true for tractable explanation.
- **WHY:** Relying on classical orbital theory to describe common non-metal chemical bonds while knowing it is strictly false is rational instrumental approximation (Case #3), distinct from believing A and not-A simultaneously.
- **PROOF:** Philosophy.SE #14323 (Case #3 classical orbital theory approximation for non-metal chemical bonds) ([source](https://philosophy.stackexchange.com/questions/14323/why-cant-humans-believe-contradictions))

### `LOGIC-083` — skepticism_semantic_externalism (`PRIMARY`)
- **DON'T:** NEVER invoke Wittgenstein's Private Language Argument or Semantic Externalism to prove you are not currently dreaming or hallucinating.
- **WHEN:** When countering radical Cartesian dreaming, demon, or brain-in-a-vat skepticism about present-moment sensory experience.
- **WHY:** Both arguments prove only that a language user cannot have always been deceived—because word correctness and shared reference require a common external world during language acquisition—leaving present-tense localized dreaming or hallucination completely unrefuted.
- **PROOF:** Wittgenstein's Private Language Argument (Philosophical Investigations) and Semantic Externalism (Davidson, Putnam, Burge, Kripke) scope limit on Philosophy SE #24 ([source](https://philosophy.stackexchange.com/questions/24/how-does-one-know-one-is-not-dreaming))

### `LOGIC-084` — foundationalism_cartesian_cogito (`PRIMARY`)
- **DON'T:** DO NOT treat "I think, therefore I am" as a presuppositionless axiom proving a unified subject or persistent "I".
- **WHEN:** When applying Descartes' method of radical doubt to isolate the minimum indubitable epistemic premise.
- **WHY:** The premise "I think" smuggles the existence of a unified thinker ("I") into the antecedent before deducing it in the conclusion; under radical doubt, the true minimum non-circular observation is merely "there are thoughts," without presupposing a unified consciousness.
- **PROOF:** Bernard Williams and Søren Kierkegaard's circularity objection to Descartes' cogito ergo sum on Philosophy SE #70 ([source](https://philosophy.stackexchange.com/questions/70/is-cogito-ergo-sum-false))

### `LOGIC-085` — epistemic_indistinguishability_revelation (`PRIMARY`)
- **DON'T:** NEVER claim that verifiable future predictions or private personal facts in a text logically guarantee divine authorship.
- **WHEN:** When attempting to specify an epistemic criterion in a human-verifiable text that distinguishes divine omniscience from all non-divine sources.
- **WHY:** Any fact verifiable by a reader—whether global earthquakes, local weather, or private thoughts—could equally be gathered by future surveillance technology combined with a future self's cooperation and sent backward via time travel, creating an unbreakable indistinguishability barrier.
- **PROOF:** Time-travel, future-self collaboration, and monitoring micro-insect counterexample to divine-text preconditions on Philosophy SE #596 ([source](https://philosophy.stackexchange.com/questions/596/what-logical-preconditions-would-guarantee-that-a-book-is-of-divine-origin))

### `LOGIC-086` — explanatory_demarcation_falsifiability (`PRIMARY`)
- **DON'T:** DO NOT grant equal epistemic standing to unfalsifiable "starting assumptions" that exclude no conceivable observable state of affairs.
- **WHEN:** When comparing scientific theories against non-scientific explanations (such as creationism) under the slogan "different starting assumptions yield different conclusions."
- **WHY:** An assumption like "God made the world 6,000 years or 5 seconds ago to look billions of years old" is compatible with every possible observation, so it solves no problems, resists criticism, and explains nothing; scientific hypotheses must exclude conceivable states of affairs.
- **PROOF:** Creation Museum "different starting assumptions" exhibit and Stephen Law's "going nuclear" critique (6000-year/5-second-old universe & 96% human-chimp DNA) on Philosophy SE #21569 ([source](https://philosophy.stackexchange.com/questions/21569/why-arent-creationism-and-natural-science-on-the-same-intellectual-level))

### `LOGIC-087` — common_sense_inductive_inference (`PRIMARY`)
- **DON'T:** NEVER classify everyday "common sense" beliefs or foundational introspective claims as evidence-free or indubitable axioms.
- **WHEN:** When justifying trivial low-stakes claims or purportedly self-evident foundations like Descartes' cogito as if they lacked empirical support.
- **WHY:** Such acceptances are subconscious inductive surmises (Peirce's logica utens) compressed from long ordinary experience, empathy, and linguistic familiarity—not evidence-free decrees or self-supporting axioms—so treating them as indubitable obscures their fallible empirical grounding.
- **PROOF:** Charles Sanders Peirce's logica utens critique of Descartes' cogito as an instinctive surmise intertwined with ordinary acceptances on Philosophy SE #70304 ([source](https://philosophy.stackexchange.com/questions/70304/why-should-one-accept-trivial-claims-without-evidence))

### `LOGIC-088` — abductive_elimination_fallacy (`PRIMARY`)
- **DON'T:** NEVER conclude that a remaining hypothesis is true solely by eliminating all known impossible alternatives without proving exhaustiveness.
- **WHEN:** When explaining or diagnosing an event via process-of-elimination where the surviving candidate explanation remains highly improbable.
- **WHY:** Unless the initial candidate set strictly partitions every logically and physically possible explanation, ruling out impossible options merely leaves the least-unlikely member of an incomplete list; settling on an improbable survivor instead of expanding the search commits the Holmesian fallacy.
- **PROOF:** Holmesian fallacy (process-of-elimination fallacy) in Arthur Conan Doyle's The Sign of Four on Philosophy SE #81505 ([source](https://philosophy.stackexchange.com/questions/81505/fallacy-by-sherlock-holmes-eliminate-the-impossible-and-what-remains-must-be-t))

### `LOGIC-089` — scientific_realism_approximation (`PRIMARY`)
- **DON'T:** DO NOT equate all superseded scientific models as equally wrong or interpret predictive empirical accuracy as ontological finality.
- **WHEN:** When evaluating historical scientific theory turnover (e.g., flat Earth, spherical Earth, Newtonian mechanics, Relativity) against epistemic certainty.
- **WHY:** Treating spherical-Earth or Newtonian models as "just as wrong" as flat-Earth or phlogiston models collapses quantitative degrees of predictive approximation; conversely, science builds domain-bounded predictive models from data rather than proving how reality "actually is" in absolute terms.
- **PROOF:** Isaac Asimov's "The Relativity of Wrong" (flat-Earth vs. spherical-Earth error comparison; Newtonian mechanics vs. Relativity) on Philosophy SE #427 ([source](https://philosophy.stackexchange.com/questions/427/what-basis-do-we-have-for-certainty-in-current-scientific-theories))

### `LOGIC-090` — scientific_proof_limits (`PRIMARY`)
- **DON'T:** NEVER claim that scientific observation or even repeated physical manifestations can deliver 100% deductive proof of a deity or physical law.
- **WHEN:** When using empirical science, cosmology, or repeatable physical events to "prove" God's existence or 100% theoretical certainty.
- **WHY:** Science only ranks testable hypotheses by predictive fit and stays permanently vulnerable to unseen edge-case anomalies (like Mercury's orbital perturbations); moreover, even proving a "creator of the universe" leaves an unbridged gap to any specific deity's claimed attributes.
- **PROOF:** Mercury orbital perturbation anomaly refuting prior orbital laws and NIST Saturday-manifestation thought experiment on Philosophy SE #51173 ([source](https://philosophy.stackexchange.com/questions/51173/fundamental-idea-on-proving-gods-existence-with-science))

### `LOGIC-092` — doxastic_voluntarism_belief_formation (`PRIMARY`)
- **DON'T:** NEVER assume an agent can directly choose to believe a proposition via willpower or pragmatic payoffs against their rational assessment.
- **WHEN:** When modeling belief formation or evaluating decision-theoretic wagers (such as Pascal's Wager) that incentivize adopting a belief.
- **WHY:** Under doxastic involuntarism, beliefs are compelled by perceived evidence rather than subject to the will; attempting to choose to believe an absurd or rationally rejected claim purely for utility yields behavioral pretense rather than genuine belief.
- **PROOF:** Doxastic involuntarism vs. Pascal's Wager pragmatic-payoff objection on Philosophy SE #849 ([source](https://philosophy.stackexchange.com/questions/849/to-what-extent-do-we-choose-our-beliefs))

### `LOGIC-093` — formal_systems_incompleteness (`PRIMARY`)
- **DON'T:** NEVER conflate Gödel's syntactic unprovability with semantic "unprovable truth" without separately specifying an intended interpretation and omega-consistency.
- **WHEN:** When invoking Gödel's First Incompleteness Theorem for any effectively axiomatized formal theory T extending Robinson Arithmetic Q.
- **WHY:** Gödel's original syntactic theorem establishes only symbol-manipulation limits—consistency blocks proving G, and omega-consistency blocks proving ¬G—containing zero semantic notion of "truth"; calling G an "unprovable truth" requires an external semantic commitment to an intended model of T.
- **PROOF:** Syntactic Gödel First Incompleteness Theorem over Robinson Arithmetic Q (consistency vs. omega-consistency) vs. Kleene (1967) semantic formulation on Philosophy SE #305 ([source](https://philosophy.stackexchange.com/questions/305/what-are-the-philosophical-implications-of-g%c3%b6dels-first-incompleteness-theorem))

### `LOGIC-094` — evidential_reasoning_negative_observations (`PRIMARY`)
- **DON'T:** DO NOT dismiss failed empirical detections of predicted phenomena as mere "absence of evidence" rather than disconfirming negative observations.
- **WHEN:** When evaluating an existential claim that predicts concrete observable consequences (e.g., detectable signatures) that fail to appear under measurement.
- **WHY:** When a hypothesis entails specific physical observables (such as radar returns from a flying sleigh) and targeted observation detects nothing, that is an informative negative observation against the hypothesis; rescuing it with ad-hoc invisibility claims violates Occam's Razor.
- **PROOF:** Flying-sleigh radar-return negative observation vs. pixie-dust stealth ad-hoc rescue on Philosophy SE #60072 ([source](https://philosophy.stackexchange.com/questions/60072/when-is-absence-of-evidence-not-evidence-of-absence))

### `LOGIC-095` — formal_vs_empirical_epistemology (`PRIMARY`)
- **DON'T:** NEVER treat empirical repetition as mathematical proof or attempt to deduce properties of the physical world solely from pure mathematical axioms.
- **WHEN:** When crossing boundaries between formal deductive mathematics and sensory-dependent empirical natural sciences.
- **WHY:** Mathematics is sense-agnostic and proves theorems strictly from chosen axioms—so a million consistent experiments cannot prove a mathematical claim—while science depends on sensory observation and experimentation, meaning pure axioms inside a sensory-isolated box cannot establish external physical truths.
- **PROOF:** Sense-agnostic box thought experiment and million-experiment vs. deductive-axiom demarcation on Philosophy SE #14818 ([source](https://philosophy.stackexchange.com/questions/14818/is-mathematics-considered-a-science))

### `LOGIC-096` — radical_skepticism_self_refutation (`PRIMARY`)
- **DON'T:** NEVER adopt radical philosophical skepticism as the supreme rational standpoint or treat universal doubt as immune to self-refutation.
- **WHEN:** When defending global philosophical skepticism ("true knowledge is impossible") as a rational baseline against axiom-based reasoning.
- **WHY:** Denying the possibility of knowledge destroys the skeptic's own standing to claim that philosophical skepticism itself is correct, leaving critics under zero rational compulsion to accept its claims; rational inquiry requires agreed-upon unprovable axioms rather than universal rejection.
- **PROOF:** Self-defeating paradox of global philosophical skepticism on Philosophy SE #206 ([source](https://philosophy.stackexchange.com/questions/206/is-skepticism-the-most-rational-standpoint))

### `LOGIC-111` — arbitrary_subgroup_stratification (`PRIMARY`)
- **DON'T:** NEVER blindly trust disaggregated subgroup metrics over overall totals when the grouping categories are arbitrary or causally irrelevant.
- **WHEN:** Investigating potential Simpson's paradox reversals by slicing datasets across candidate demographic or operational dimensions.
- **WHY:** Data can be partitioned in endless ways; splitting on spurious or misleading categories manufactures artificial reversals, making unstratified overall numbers more faithful than an arbitrary breakdown.
- **PROOF:** TED-Ed (Mark Liddell) warning that arbitrary category splits can mislead worse than aggregate totals when avoiding Simpson's paradox. ([source](https://www.youtube.com/watch?v=sxYrzzy3cq8))

### `LOGIC-113` — risk_assessment_base_rates (`PRIMARY`)
- **DON'T:** NEVER estimate threat probabilities or allocate safety budgets from vivid news stories instead of base-rate mortality statistics.
- **WHEN:** When assessing public safety risks or prioritizing mitigation resources for dramatic, heavily publicized events.
- **WHY:** News outlets amplify rare, frightening threats like terrorism for ratings while ignoring mundane hazards, even though falling TVs cause 55 times more deaths and police encounters are 130 times more likely to be fatal.
- **PROOF:** Practical Psychology ("12 Cognitive Biases Explained - How to Think Better and More Logically Removing Bias"): availability heuristic example citing Consumer Product Safety Commission risk comparisons where falling TVs cause 55x more deaths than terrorism, and cows, coconuts, and police (130x) exceed terrorism fatalities. ([source](https://www.youtube.com/watch?v=wEwGBIr_RIw))

### `LOGIC-116` — scientific_inquiry_hypothesis_testing (`PRIMARY`)
- **DON'T:** DO NOT search exclusively for evidence supporting your hypothesis or ignore counter-queries when researching a claim.
- **WHEN:** When conducting scientific investigations, literature searches, or diagnostics around a belief you already hold.
- **WHY:** Confirmation bias steers researchers toward one-sided queries and selective interpretation of ambiguous results, systematically excluding disconfirming mechanisms and corrupting scientific conclusions.
- **PROOF:** Practical Psychology ("12 Cognitive Biases Explained - How to Think Better and More Logically Removing Bias"): confirmation bias example of searching Google only for "how bad is sugar for you" instead of positive blood-glucose effects, noted as a severe danger in scientific settings. ([source](https://www.youtube.com/watch?v=wEwGBIr_RIw))

### `LOGIC-117` — research_anomaly_monitoring (`PRIMARY`)
- **DON'T:** NEVER dismiss recurring negative metrics as outliers or stop tracking adverse indicators to avoid confronting a problem.
- **WHEN:** When an ongoing experiment, personal habit, or deliverable starts showing inconvenient signs of failure or harm.
- **WHY:** The ostrich bias induces people to treat negative signals as exceptions and halt further data collection, letting underlying damage compound unchecked and breeding institutional ignorance in research labs.
- **PROOF:** Practical Psychology ("12 Cognitive Biases Explained - How to Think Better and More Logically Removing Bias"): ostrich bias examples of smokers ignoring health damage as outliers, procrastinating on assignments, and researchers ignoring negative findings in scientific laboratories. ([source](https://www.youtube.com/watch?v=wEwGBIr_RIw))

### `LOGIC-118` — decision_postmortem_evaluation (`PRIMARY`)
- **DON'T:** NEVER validate an intuitive override of team data and statistics merely because the resulting bet happened to succeed.
- **WHEN:** When reviewing a manager's decision-making process after a gut call contradicted team analysis yet turned out well.
- **WHY:** Outcome bias mistakes lucky results for sound decision quality, reinforcing reckless intuition over empirical analysis and guaranteeing ruinous outcomes when variance normalizes over repeated decisions.
- **PROOF:** Practical Psychology ("12 Cognitive Biases Explained - How to Think Better and More Logically Removing Bias"): outcome bias example of a manager overriding team facts and statistics with a gut call that turns out right by luck. ([source](https://www.youtube.com/watch?v=wEwGBIr_RIw))

### `LOGIC-119` — investment_streak_risk_management (`PRIMARY`)
- **DON'T:** DO NOT drop fundamental fact-checking for gut instinct after five consecutive winning picks or correct forecasts.
- **WHEN:** When making high-stakes investment or strategic decisions immediately following a multi-year winning streak.
- **WHY:** Repeated past wins inflate ego and overconfidence until practitioners stop verifying underlying facts and trade purely on personal opinion, leaving them exposed when market conditions change.
- **PROOF:** Practical Psychology ("12 Cognitive Biases Explained - How to Think Better and More Logically Removing Bias"): overconfidence example of a stock trader picking five profitable stocks over a couple of years and concluding every future pick will win. ([source](https://www.youtube.com/watch?v=wEwGBIr_RIw))

### `LOGIC-121` — performance_benchmarking_sampling (`PRIMARY`)
- **DON'T:** DO NOT reverse-engineer success formulas from winners' habits without measuring the failure rate among peers with identical habits.
- **WHEN:** When extracting best practices from surviving companies, wealthy individuals, or durable historical artifacts.
- **WHY:** Sampling only survivors omits the massive population of non-survivors who followed the exact same routines and failed, mistaking shared background noise for a causal recipe for success.
- **PROOF:** Practical Psychology ("12 Cognitive Biases Explained - How to Think Better and More Logically Removing Bias"): survivorship bias critique of "five things millionaires do every morning" articles that ignore the many non-millionaires following the exact same routines. ([source](https://www.youtube.com/watch?v=wEwGBIr_RIw))

### `LOGIC-027` — decision_theory (`ENCYC`)
- **DON'T:** NEVER base strategic decisions solely on easily measured quantitative metrics while disregarding, arbitrarily scoring, or treating unmeasurable variables as nonexistent.
- **WHEN:** High-stakes strategic, military, or organizational decision-making where decisive qualitative factors cannot be cleanly quantified.
- **WHY:** Progressing from measuring the easy, to discarding or arbitrarily quantifying the hard-to-measure, to assuming the unmeasured is unimportant, to declaring it nonexistent produces institutional blindness and strategic defeat.
- **PROOF:** McNamara fallacy / quantitative fallacy (Vietnam War enemy body counts analyzed by Yankelovich) ([source](https://en.wikipedia.org/wiki/McNamara_fallacy))

### `LOGIC-029` — epistemology (`ENCYC`)
- **DON'T:** NEVER infer a general conclusion from selected confirming cases, anecdotes, or favorable observations while suppressing contradicting cases from the same body of evidence.
- **WHEN:** Evaluating or reporting evidence in legal science, journalism, or epidemiology where individual case reports or anecdotes confirm a pre-established position while significant contradicting data exist.
- **WHY:** Willfully or unintentionally omitting disconfirming records introduces severe reporting bias, making an unrepresentative subset appear to substantiate a position contradicted by the full dataset.
- **PROOF:** Cherry picking / fallacy of incomplete evidence (reporting bias) ([source](https://en.wikipedia.org/wiki/Cherry_picking))

### `LOGIC-030` — observational_bias (`ENCYC`)
- **DON'T:** NEVER restrict a diagnostic, scientific, or performance-optimization search exclusively to regions where observation is easiest when the target problem lies elsewhere.
- **WHEN:** Debugging computing bottlenecks, designing empirical studies, or searching for root causes where convenient telemetry covers only a fraction of the domain.
- **WHY:** Searching only under existing instrumentation ("where the light is") expends optimization and investigative effort on non-causal regions while leaving the true bottleneck or root cause unexamined.
- **PROOF:** Streetlight effect / principle of the drunkard's search (Abraham Kaplan, 1964; Nasreddin's lost ring; computing optimization misuse) ([source](https://en.wikipedia.org/wiki/Streetlight_effect))

### `LOGIC-031` — statistical_bias (`ENCYC`)
- **DON'T:** NEVER evaluate population performance or infer causal success traits exclusively from survivors of a selection process while excluding failures that dropped out.
- **WHEN:** Computing financial performance averages or extracting success drivers from datasets filtered by survival or selection.
- **WHY:** Omitting failed or defunct entities produces incomplete data that inflates performance estimates toward false optimism and mistakes coincidental survivor traits for causal success properties.
- **PROOF:** Survivorship bias (excluding defunct companies from financial performance analyses) ([source](https://en.wikipedia.org/wiki/Survivorship_bias))

## Tier B — Behavioral, Cognitive & Social Mechanics (29)

### `LOGIC-032` — debiasing_and_peer_accountability (`PRIMARY`)
- **DON'T:** Do NOT rely solely on solitary self-reflection to audit your own decisions for bias.
- **WHEN:** Evaluating personal judgment where confirmation bias, reluctance to admit ignorance/error, and crediting skill for wins while blaming luck for losses are active.
- **WHY:** Built-in cognitive conflicts of interest are easily rationalized in isolation, whereas a disinterested truth-seeking group exposes self-serving narratives that individual introspection sustains.
- **PROOF:** Annie Duke, 'Thinking in Bets' visual summary (Part 3), applying Robert Merton's CUDOS 'Disinterestedness' norm to overcome confirmation bias, status comparison, and self-serving attribution. ([source](https://www.youtube.com/watch?v=H49lFODYp7g))

### `LOGIC-038` — epistemic_source_neutrality (`PRIMARY`)
- **DON'T:** Do NOT reject evidence because you dislike the messenger ('shoot the message') or lower scrutiny because you like the source.
- **WHEN:** Weighing critiques, counterarguments, or claims from rivals versus trusted allies.
- **WHY:** Allowing personal affinity to gate evidentiary weight causes you to close your mind to valid feedback from disliked sources and uncritically absorb flawed reasoning from liked ones.
- **PROOF:** Annie Duke, 'Thinking in Bets' visual summary (Part 3), invoking Robert Merton's CUDOS 'Universalism' standard for source-independent evaluation. ([source](https://www.youtube.com/watch?v=H49lFODYp7g))

### `LOGIC-039` — epistemology of tail risk & institutional memory (`PRIMARY`)
- **DON'T:** Do NOT reduce systemic risk analysis solely to formal compressible equations (episteme) while discarding uncompressible historical outlier stories and practical heuristics (techne), or treat a recent milder shock as unprecedented.
- **WHEN:** Modeling systemic risk or diagnosing fragility using academic models or recent post-crisis market windows.
- **WHY:** Academic incentives reward formal equations (episteme) over non-compressible historical stories and tricks (techne), causing institutional amnesia that repeats fragile architectures and misjudges tail severity when underlying system robustness declines.
- **PROOF:** Nassim Nicholas Taleb, EconTalk '03-May-2010 Taleb on Black Swans, Fragility, and Mistakes (Part 1)'—explains that 1987 was a more severe outlier than 2008 and that academic incentives toward episteme erase techne and historical memory of fragility known since the Babylonians. ([source](https://www.youtube.com/watch?v=J2g0atBzmW0))

### `LOGIC-046` — truth_seeking_feedback_groups (`PRIMARY`)
- **DON'T:** Do NOT withhold uncomfortable context or gloss over decision details to protect your self-image when debriefing in a truth-seeking group (nor confuse a supportive mirror with an honest mirror).
- **WHEN:** Presenting past decisions to a peer review pod or accountability buddy for objective feedback.
- **WHY:** Sanitizing facts to preserve ego starves peers of the complete dataset needed to diagnose reasoning errors, converting an honest truth-seeking mirror into empty emotional support.
- **PROOF:** Annie Duke, 'Thinking in Bets' visual summary (Part 3), applying Robert Merton's CUDOS 'Communism' norm (data belongs to the group) to truth-seeking buddy systems. ([source](https://www.youtube.com/watch?v=H49lFODYp7g))

### `LOGIC-060` — llm_eval_published_baseline_survivorship (`PRIMARY`)
- **DON'T:** NEVER benchmark one-shot LLM-generated research proposals directly against a baseline of published human papers to infer an intrinsic human-LLM idea-distribution gap.
- **WHEN:** When evaluating the distributional fidelity or prevalence of research idea categories (such as bridge-like or synthesis-like ideas) generated by LLMs in one shot against human scientific output.
- **WHY:** Published papers reflect a post-selection surviving tail rather than the unseen pool of initial human proposals; if bridge-like or synthesis-like ideas are easy to generate yet unlikely to survive peer review and publication, the published human baseline systematically understates their true prevalence and attributes a survivorship-bias artifact to model-human divergence.
- **PROOF:** Comment on arXiv:2607.01233: Survivorship Bias in Published-Paper Baselines for Research-Idea Distributions (critique of Chen, Zhao, and Cohan's distributional evaluation showing differential publication survival for bridge-like and synthesis-like ideas) ([source](http://arxiv.org/abs/2609.15996v1))

### `LOGIC-075` — dialectical_stalling_tactics (`PRIMARY`)
- **DON'T:** NEVER misclassify bad-faith demands to define common terms ('What do you mean by dog?') as a logical fallacy, nor leave load-bearing ambiguous terms undefined.
- **WHEN:** Diagnosing an interlocutor who stalls an argument by requesting definitions for ordinary words vs. legitimately contested concepts.
- **WHY:** A fallacy requires an argument asserting a claim; endlessly demanding definitions of unambiguous words makes no claim and instead acts as a non-argumentative stalling tactic, whereas failing to provide working definitions for genuinely contested terms like 'person', 'real', or 'harm' leaves the argument vulnerable to equivocation.
- **PROOF:** Philosophy.SE distinction between bad-faith definition stalling on 'dog'/'bites' (non-argument) and legitimate ambiguity in 'person'/'real'/'harm'. ([source](https://philosophy.stackexchange.com/questions/60737/is-it-a-fallacy-if-someone-claims-they-need-an-explanation-for-every-word-of-you))

### `LOGIC-077` — dialectical_burden_shifting (`PRIMARY`)
- **DON'T:** NEVER accept the burden of proof when an opponent cites an unindexed, sprawling source without specifying which passage supports their claim.
- **WHEN:** Evaluating empirical or argumentative disputes where a claimant drops a lengthy document and accuses skeptics of not having read it.
- **WHY:** Dropping a long unpinpointed source shifts the burden of proof onto the listener to hunt for a needle in a haystack; requesting the exact supporting passage shifts the burden back to the claimant, and their refusal—or substitution of another vague source—exposes false attribution, moving the goalposts, and a breakdown of fair argumentation.
- **PROOF:** Philosophy.SE argumentation analysis of unindexed long-source citation ('needle in a haystack'), burden shifting, false attribution, and moving the goalposts. ([source](https://philosophy.stackexchange.com/questions/68231/what-type-of-rhetorical-device-is-the-offering-of-a-source-which-is-really-long))

### `LOGIC-078` — informal_fallacy_classification (`PRIMARY`)
- **DON'T:** NEVER classify "perfection is impossible, so overlook flaws" as whataboutism or a valid defense.
- **WHEN:** When a speaker dismisses bug reports or incremental improvement requests by asking for bug-free examples.
- **WHY:** Citing impossible perfection (e.g., bug-free software) executes a straw man (Aunt Sally) by fabricating an extreme perfectionist demand that the critic never made, derailing evaluation of fixable defects.
- **PROOF:** Philosophy.SE #95162 ("Perfection is impossible, therefore imperfection should be overlooked" / bug-free software argument) ([source](https://philosophy.stackexchange.com/questions/95162/what-is-this-fallacy-perfection-is-impossible-therefore-imperfection-should-be))

### `LOGIC-079` — doxastic_logic_contradictions (`PRIMARY`)
- **DON'T:** DO NOT infer immunity to contradictory beliefs from a person's inability to endorse an explicit A and not-A.
- **WHEN:** When testing or modeling human adherence to the law of noncontradiction across separate beliefs.
- **WHY:** While consciously believing A and not-A simultaneously with full understanding (Kant's rationality limit) fails, agents still hold beliefs A and B that are factually contradictory via cognitive dissonance.
- **PROOF:** Philosophy.SE #14323 ("Why can't humans believe contradictions?", Case #1 vs. Case #2) ([source](https://philosophy.stackexchange.com/questions/14323/why-cant-humans-believe-contradictions))

### `LOGIC-081` — intentional_attitude_disambiguation (`PRIMARY`)
- **DON'T:** DO NOT treat opposing attitudes toward one person under distinct roles as an unresolvable contradiction.
- **WHEN:** When an agent learns that two differently valued roles or bodies of work belong to the same person.
- **WHY:** In the Sartre novelist-versus-philosopher puzzle, loving the novelist and hating the philosopher remains coherent once the attitude is qualified by the differing content of the novels and philosophical works.
- **PROOF:** Philosophy.SE #14323 (Sartre author of novels vs. author of philosophical works) ([source](https://philosophy.stackexchange.com/questions/14323/why-cant-humans-believe-contradictions))

### `LOGIC-091` — collective_epistemology_voting (`PRIMARY`)
- **DON'T:** DO NOT rely on crowd upvoting as a truth filter in subjective or non-empirical domains lacking an execution verification loop.
- **WHEN:** When transplanting Q&A crowd-voting mechanics (like Stack Overflow) to humanities, philosophy, or normatively contested question spaces.
- **WHY:** Programming Q&A succeeds because askers empirically execute candidate answers to verify which solves the problem; in subjective domains lacking empirical verification feedback, upvotes amplify consensus and opinion bias unless askers restrict prompts to objectively verifiable facts.
- **PROOF:** Stack Overflow empirical code-execution verification loop vs. Philosophy Stack Exchange consensus/opinion bias on Philosophy SE #30217 ([source](https://philosophy.stackexchange.com/questions/30217/are-methodological-assumptions-of-stackexchange-fundamentally-flawed))

### `LOGIC-105` — probability_representation_for_humans (`PRIMARY`)
- **DON'T:** NEVER communicate diagnostic error rates to laypeople or juries solely as abstract percentages when concrete natural-frequency counts are available.
- **WHEN:** Explaining false-positive risk in medical consultations, courtroom testimony, or stakeholder briefings.
- **WHY:** Human intuition anchors on headline accuracy percentages and neglects denominators, whereas reframing "5% false positive" as "50 out of 999 sober drivers test positive" exposes the true 1-in-51 ratio immediately without formulas.
- **PROOF:** Learn Fast natural-frequencies debiasing method converting a 5% false-positive rate into 50 false positives out of 999 sober drivers. ([source](https://www.youtube.com/watch?v=XwAtUhssAoI))

### `LOGIC-107` — debiasing_study_interpretation (`PRIMARY`)
- **DON'T:** DO NOT assume merely swapping "90%" for "90 out of 100" cures base-rate neglect unless the joint subgroup counts are explicitly computed.
- **WHEN:** Designing decision-support interfaces or interpreting cognitive-bias research on the frequency-format hypothesis.
- **WHY:** Many studies crediting frequency wording actually pre-computed the conditional counts (turning 80% into 72/90 and 8/10), so raw frequency phrasing alone still leaves users doing the conditional multiplication step wrong.
- **PROOF:** Deciderata critique of frequency-format hypothesis studies showing pre-computed joint counts (72/90, 8/10) drove the observed accuracy gains. ([source](https://www.youtube.com/watch?v=YuURK_q2NR8))

### `LOGIC-112` — negotiation_price_anchoring (`PRIMARY`)
- **DON'T:** DO NOT evaluate a price drop or counteroffer against the seller's opening quote without an independent valuation baseline.
- **WHEN:** When negotiating a vehicle purchase or estimating an unknown figure after hearing an initial reference number.
- **WHY:** Anchoring bias locks human judgment onto the first number received regardless of its accuracy, making a $20,000 car price feel cheap after a $30,000 opening quote or expensive after a $10,000 quote.
- **PROOF:** Practical Psychology ("12 Cognitive Biases Explained - How to Think Better and More Logically Removing Bias"): car-pricing example ($30,000 initial anchor making $20,000 look cheap vs. $10,000 anchor making $20,000 look bad) and 1,200-foot tree-height anchoring example. ([source](https://www.youtube.com/watch?v=wEwGBIr_RIw))

### `LOGIC-114` — team_decision_facilitation (`PRIMARY`)
- **DON'T:** DO NOT collect team opinions sequentially in an open meeting once an apparent majority consensus starts forming.
- **WHEN:** When facilitating a group decision where nine out of ten participants already express agreement on a proposal.
- **WHY:** The bandwagon effect pressures holdouts to conform without independent thought, causing the tenth person to stay silent and suppressing dissenting ideas that could prevent groupthink.
- **PROOF:** Practical Psychology ("12 Cognitive Biases Explained - How to Think Better and More Logically Removing Bias"): bandwagon effect and management groupthink example where nine out of ten people agree in a meeting, silencing the tenth person. ([source](https://www.youtube.com/watch?v=wEwGBIr_RIw))

### `LOGIC-115` — post_purchase_vendor_auditing (`PRIMARY`)
- **DON'T:** NEVER rely on a stakeholder's self-assessment to evaluate a tool, platform, or hire they personally chose.
- **WHEN:** When auditing the ongoing performance or flaws of a product, vendor, or candidate selected by the reviewer.
- **WHY:** Choice-supportive bias makes people defend past decisions to avoid admitting error, causing them to excuse defects in their chosen option while magnifying flaws in rejected alternatives.
- **PROOF:** Practical Psychology ("12 Cognitive Biases Explained - How to Think Better and More Logically Removing Bias"): choice-supportive bias examples of a MacBook buyer ignoring Apple defects while criticizing Windows PCs, a dog owner excusing mess, and voters defending chosen candidates. ([source](https://www.youtube.com/watch?v=wEwGBIr_RIw))

### `LOGIC-122` — risk_communication_framing (`PRIMARY`)
- **DON'T:** NEVER assume audiences will notice or retain warning messages that conflict with their established habits or identity.
- **WHEN:** When delivering safety warnings, compliance notices, or critical feedback to people committed to the criticized behavior.
- **WHY:** Selective perception filters incoming information through the recipient's frame of reference, causing them to overlook and forget contradictory warnings while readily absorbing messages aligned with their interests.
- **PROOF:** Practical Psychology ("12 Cognitive Biases Explained - How to Think Better and More Logically Removing Bias"): selective perception example of a smoker who loves soccer ignoring anti-smoking ads while immediately noticing soccer ads. ([source](https://www.youtube.com/watch?v=wEwGBIr_RIw))

### `LOGIC-123` — conflict_of_interest_governance (`PRIMARY`)
- **DON'T:** NEVER accept a decision-maker's claim of impartiality when evaluating gifts, favors, or conflicts of interest.
- **WHEN:** When auditing subjective grading, vendor selection, or evaluations after the reviewer received a gift or favor.
- **WHY:** Blind spot bias convinces people they judge purely on facts and are less biased than average, causing them to deny any influence on their own decisions even while recognizing the exact same bias in peers.
- **PROOF:** Practical Psychology ("12 Cognitive Biases Explained - How to Think Better and More Logically Removing Bias"): blind spot bias example of a teacher denying that a student's gift influenced her high test grade while agreeing that gifts bias most other teachers. ([source](https://www.youtube.com/watch?v=wEwGBIr_RIw))

### `LOGIC-033` — decision_theory (`ENCYC`)
- **DON'T:** NEVER allow irrecoverable past expenditures (sunk costs) to dictate forward-looking decisions about future actions or continued investment.
- **WHEN:** Deciding whether to continue repairing, funding, or maintaining an asset after incurring non-recoverable prior expenses.
- **WHY:** Past costs cannot be recovered regardless of the chosen path; weighting retrospective spending against avoidable prospective costs distorts rational resource allocation into further avoidable losses.
- **PROOF:** Sunk cost fallacy (retrospective vs. prospective cost asymmetry in car/house repair and business decisions) ([source](https://en.wikipedia.org/wiki/Sunk_cost))

### `LOGIC-034` — dialectics (`ENCYC`)
- **DON'T:** NEVER equate a mere insult or a traditional dialectical ad hominem (arguing from the target's own premises) with a fallacious ad hominem factual refutation.
- **WHEN:** Evaluating philosophical arguments tailored to an audience's own beliefs (without the arguer endorsing those beliefs) or rhetorical insults directed at an opponent.
- **WHY:** Conflating personal insults or legitimate internal critiques from an opponent's own commitments with the ad hominem fallacy misclassifies valid dialectical refutation as an irrelevant diversion.
- **PROOF:** Ad hominem misconception (abusive insult vs. traditional dialectical ad hominem) ([source](https://en.wikipedia.org/wiki/Ad_hominem))

### `LOGIC-035` — dialectics (`ENCYC`)
- **DON'T:** DO NOT use "begs the question" in formal logical analysis to mean "raises the question".
- **WHEN:** Logical or philosophical critique diagnosing argument structure and premise-conclusion dependency.
- **WHY:** Substituting the colloquial sense ("prompts a follow-up question") dilutes and obscures the distinct logical diagnostic for circular reasoning (petitio principii).
- **PROOF:** Petitio principii semantic dilution ("beg the question" vs. "raise the question") ([source](https://en.wikipedia.org/wiki/Begging_the_question))

### `LOGIC-036` — dialectics (`ENCYC`)
- **DON'T:** NEVER conflate a bold, controversial position (bailey) with a modest, easily defended claim (motte) by retreating to the modest claim under challenge and claiming the bold position survives unrefuted.
- **WHEN:** An arguer advances a controversial thesis (bailey), pivots to a modest similar-sounding truism (motte) when challenged, and frames criticism of the bailey as an unreasonable attack on the motte.
- **WHY:** Establishing or defending the modest motte provides no warrant for the stronger bailey; conflating the two shifts the burden of proof and simulates immunity from refutation without addressing the actual claim.
- **PROOF:** Motte-and-bailey fallacy (castle-and-courtyard conflation) ([source](https://en.wikipedia.org/wiki/Motte-and-bailey_fallacy))

### `LOGIC-037` — dialectics (`ENCYC`)
- **DON'T:** DO NOT change the rule, success criterion, or goal of a process or competition while it is in progress to advantage or disadvantage one side.
- **WHEN:** An ongoing evaluation, competition, or argumentative test where established criteria are about to be satisfied by one side.
- **WHY:** Altering the target threshold mid-stream prevents fair resolution under fixed rules and systematically blocks the disadvantaged party from ever meeting the burden of proof.
- **PROOF:** Moving the goalposts (mid-process criterion shift) ([source](https://en.wikipedia.org/wiki/Moving_the_goalposts))

### `LOGIC-040` — informal_fallacies (`ENCYC`)
- **DON'T:** NEVER rescue a refuted universal generalization from a counterexample by retroactively inserting a non-substantive purity qualifier ("true", "pure", "genuine", "real", "authentic") to exclude it by definition.
- **WHEN:** A prior universal generalization meets an empirical counterexample and the claimant redefines the category via ad hoc purity modifiers instead of refuting the counterexample or retracting the claim.
- **WHY:** Redefining the subject post-hoc turns a falsifiable empirical generalization into an unfalsifiable definitional tautology, destroying evidentiary accountability without disproving the counterexample.
- **PROOF:** No true Scotsman (appeal to purity / ad hoc rescue) ([source](https://en.wikipedia.org/wiki/No_true_Scotsman))

### `LOGIC-041` — informal_fallacies (`ENCYC`)
- **DON'T:** NEVER reject an achievable real-world solution simply because it is imperfect when compared against an unrealistic, idealized alternative.
- **WHEN:** Evaluating practical trade-offs by constructing a false dichotomy between a flawed realistic option and an imaginary perfect solution.
- **WHY:** Benchmarking reality against an unattainable ideal disqualifies viable improvements and falsely assumes a zero-flaw solution exists.
- **PROOF:** Nirvana fallacy (perfect solution fallacy) ([source](https://en.wikipedia.org/wiki/Nirvana_fallacy))

### `LOGIC-042` — philosophical_razors (`ENCYC`)
- **DON'T:** NEVER default to attributing human errors or adverse outcomes to deliberate malice when stupidity or incompetence adequately explains the behavior.
- **WHEN:** Explaining human blunders or negative behavior where intentional hostility has not been established.
- **WHY:** Defaulting to malice favors unlikely intentional explanations over far more common incompetence, misdirecting diagnosis and response toward nonexistent conspiracies.
- **PROOF:** Hanlon's razor (Robert J. Hanlon, Murphy's Law Book Two: More Reasons Why Things Go Wrong!, 1980) ([source](https://en.wikipedia.org/wiki/Hanlon%27s_razor))

### `LOGIC-043` — philosophical_razors (`ENCYC`)
- **DON'T:** DO NOT treat Occam's razor as a rigorous arbiter between candidate scientific models rather than an abductive heuristic for model development.
- **WHEN:** Validating or finalizing competing scientific models without independent empirical verification.
- **WHY:** Parsimony aids initial hypothesis generation by avoiding bloated constructs, but provides no deductive guarantee that nature favors the simpler model over a more complex accurate one.
- **PROOF:** Occam's razor in scientific method (abductive heuristic vs. rigorous arbiter) ([source](https://en.wikipedia.org/wiki/Occam%27s_razor))

### `LOGIC-044` — philosophical_razors (`ENCYC`)
- **DON'T:** DO NOT multiply explanatory entities or assumptions beyond necessity when competing explanations share equal explanatory power over the same prediction.
- **WHEN:** Constructing or selecting between two theoretical explanations that account identically for the same observations.
- **WHY:** Introducing superfluous entities or assumptions adds unjustified theoretical commitments without increasing explanatory or predictive power.
- **PROOF:** Law of parsimony ("Entia non sunt multiplicanda praeter necessitatem", attributed to William of Ockham) ([source](https://en.wikipedia.org/wiki/Occam%27s_razor))

### `LOGIC-045` — semantics_and_modeling (`ENCYC`)
- **DON'T:** DO NOT discard all models as useless simply because every model diverges from reality; instead evaluate whether discrepancies are negligible or significant and iterate the model.
- **WHEN:** Applying models in statistics, logistics, applied ontology, or business administration despite known abstraction gaps.
- **WHY:** Rejecting imperfect maps wholesale forfeits useful approximations instead of bounding context-specific discrepancies and iteratively refining the representation.
- **PROOF:** Map–territory modeling coda ("all models are wrong (but some are useful)") ([source](https://en.wikipedia.org/wiki/Map%E2%80%93territory_relation))
