# Logic, Epistemology & Reasoning Fallacies — Negative-Space Constraints (`46` verified)

> Chesterton's fence, map-territory, motte-and-bailey, McNamara fallacy & formal logic traps  
> **Compressed constraints:** `46` | **Back to:** [README.md](../README.md)

## Tier S — Hard Laws, Proofs, Filings, Recalls, Exploits & Precedents (26)

### `LOGIC-001` — causal_inference
- **DON'T:** DO NOT deduce a cause-and-effect relationship between two variables solely from their observed statistical correlation or co-occurrence.
- **WHEN (Context/Regime):** Observational analysis where two events or variables co-vary without explicit causal assumptions or frameworks (such as Bradford Hill criteria, Granger causality, or convergent cross mapping).
- **WHY IT BREAKS:** Observed association alone cannot exclude common causes, coincidental co-occurrence, or conflation (errantly merging two distinct events, ideas, or databases into one).
- **PROOF:** Cum hoc ergo propter hoc (correlation-implies-causation / conflation fallacy) ([source](https://en.wikipedia.org/wiki/Correlation_does_not_imply_causation))

### `LOGIC-002` — causal_inference
- **DON'T:** DO NOT infer that an earlier event caused a later event merely because the second occurred chronologically after the first.
- **WHEN (Context/Regime):** Temporal ordering of events where event B follows event A and succession alone is treated as establishing necessary causation.
- **WHY IT BREAKS:** Temporal precedence is insufficient for causation; treating sequence as necessity conflates mere succession with causal production without ruling out alternative causes or explicit causal assumptions.
- **PROOF:** Post hoc ergo propter hoc (chronological succession as causal necessity) ([source](https://en.wikipedia.org/wiki/Correlation_does_not_imply_causation))

### `LOGIC-003` — causal_inference
- **DON'T:** NEVER conclude that a causal claim is false merely because the correlation-to-causation argument used to support it is fallacious.
- **WHEN (Context/Regime):** Auditing an argument that commits cum hoc ergo propter hoc or post hoc ergo propter hoc to argue for a causal hypothesis.
- **WHY IT BREAKS:** Exposing invalid causal reasoning establishes only that the premise fails to prove the conclusion, not that the underlying causal conclusion itself is false.
- **PROOF:** Correlation-does-not-imply-causation validity scope (flawed reasoning ≠ false conclusion) ([source](https://en.wikipedia.org/wiki/Correlation_does_not_imply_causation))

### `LOGIC-004` — causal_inference
- **DON'T:** NEVER infer that event X caused event Y solely because event Y closely followed event X in temporal order.
- **WHEN (Context/Regime):** Evaluating two sequential events (X preceding Y) without controlling for external confounding factors.
- **WHY IT BREAKS:** Mere temporal succession establishes chronological order, not a causal mechanism, and ignores other factors potentially responsible for producing Y.
- **PROOF:** Post hoc ergo propter hoc fallacy ("The rooster crows immediately before sunrise; therefore the rooster causes the sun to rise.") ([source](https://en.wikipedia.org/wiki/Post_hoc_ergo_propter_hoc))

### `LOGIC-005` — causal_inference
- **DON'T:** DO NOT conflate post hoc ergo propter hoc (strict temporal precedence) with cum hoc ergo propter hoc (simultaneous or unsequenced correlation).
- **WHEN (Context/Regime):** Diagnosing questionable-cause fallacies where events either occur sequentially or occur simultaneously with insignificant or unknown chronological ordering.
- **WHY IT BREAKS:** Post hoc specifically infers causality from preceding order, whereas cum hoc infers causality from simultaneous co-occurrence; conflating them misidentifies whether temporal ordering drove the invalid inference.
- **PROOF:** Questionable-cause taxonomy distinguishing post hoc ergo propter hoc ("after this, therefore because of this") from cum hoc ergo propter hoc ("with this, therefore because of this") ([source](https://en.wikipedia.org/wiki/Post_hoc_ergo_propter_hoc))

### `LOGIC-006` — epistemology
- **DON'T:** NEVER treat an authority figure's opinion as a deductively valid logical proof of a conclusion.
- **WHEN (Context/Regime):** Citing an authority's stance (argumentum ab auctoritate / ad verecundiam) as evidence in an argument, even when the authority is real, pertinent, and widely accepted.
- **WHY IT BREAKS:** Authoritative testimony yields at best fallible, defeasible support rather than truth-preserving logical entailment, so the conclusion remains vulnerable to error despite expert endorsement.
- **PROOF:** Argumentum ad verecundiam (fallibility of appeal to authority) ([source](https://en.wikipedia.org/wiki/Argument_from_authority))

### `LOGIC-007` — epistemology
- **DON'T:** NEVER claim a non-circular logical justification for inferring unobserved future cases solely from past observed instances.
- **WHEN (Context/Regime):** Attempting to justify inductive empirical laws deductively or non-circularly from past observations alone.
- **WHY IT BREAKS:** Any attempt to justify induction by citing its past reliability presupposes that the future resembles the past, begging the question in an inescapable circularity.
- **PROOF:** David Hume's problem of induction (1739; C. D. Broad's "the glory of science and the scandal of philosophy") ([source](https://en.wikipedia.org/wiki/Problem_of_induction))

### `LOGIC-008` — epistemology_and_metaethics
- **DON'T:** NEVER infer a prescriptive moral conclusion ("what ought to be") purely from descriptive factual premises ("what is").
- **WHEN (Context/Regime):** Deriving ethical, aesthetic, or normative judgements strictly from objective factual observations without an explicit normative bridge.
- **WHY IT BREAKS:** Descriptive statements establish only empirical states of affairs and contain no logical entailment of obligation or value, making any unbridged transition from "is" to "ought" incoherent.
- **PROOF:** Hume's law / Hume's guillotine (David Hume's is–ought problem and the fact–value distinction) ([source](https://en.wikipedia.org/wiki/Is%E2%80%93ought_problem))

### `LOGIC-009` — epistemology_and_metaethics
- **DON'T:** DO NOT equate moral properties directly with natural empirical properties without surviving the check of whether it remains an open question whether the natural property is actually good.
- **WHEN (Context/Regime):** Defining moral goodness as identical to a measurable or natural property in ethical naturalism.
- **WHY IT BREAKS:** If one can coherently ask whether an instance of that natural property is good, the identity fails to close the fact–value gap and smuggles in an unexamined normative premise.
- **PROOF:** G. E. Moore's open-question argument against ethical naturalism (naturalistic fallacy debate) ([source](https://en.wikipedia.org/wiki/Is%E2%80%93ought_problem))

### `LOGIC-010` — informal_fallacies
- **DON'T:** DO NOT infer that a factual claim is false from a repugnant character trait, motive, or physical attribute of the speaker making the claim.
- **WHEN (Context/Regime):** Speaker A asserts a claim of fact and responder B cites a personal trait, motive, or background attribute of A to dismiss the claim without addressing its substance.
- **WHY IT BREAKS:** The speaker's character is logically irrelevant to the truth value of the factual claim; diverting to personal attributes leaves the proposition unrefuted and rejects sound information solely because of its source.
- **PROOF:** Argumentum ad hominem (character/motive diversion replacing refutation) ([source](https://en.wikipedia.org/wiki/Ad_hominem))

### `LOGIC-011` — informal_fallacies
- **DON'T:** DO NOT presuppose the truth of the conclusion inside the premises offered to justify that conclusion.
- **WHEN (Context/Regime):** Constructing a deductive or explanatory argument where a premise assumes an undemonstrated conclusion or restates an intrinsic tautology (e.g., "wool sweaters beat nylon because wool has higher wool content").
- **WHY IT BREAKS:** Circular premises contribute zero independent evidential or explanatory power: anyone who doubts the conclusion has equal reason to reject the premise that assumes it.
- **PROOF:** Begging the question (petitio principii / circular wool-content justification) ([source](https://en.wikipedia.org/wiki/Begging_the_question))

### `LOGIC-012` — informal_fallacies
- **DON'T:** DO NOT shift the semantic sense of a word or phrase across premises and conclusion while treating it as an invariant term.
- **WHEN (Context/Regime):** Arguments using undefined or polysemous terms whose meaning changes across steps or differs from the sense understood by the audience (stemming from lexical ambiguity rather than grammar).
- **WHY IT BREAKS:** Calling two distinct concepts by the same name creates a spurious bridge between unconnected premises and conclusions, invalidating the inference via hidden semantic substitution.
- **PROOF:** Fallacy of equivocation (lexical ambiguity sense-shift) ([source](https://en.wikipedia.org/wiki/Equivocation))

### `LOGIC-013` — informal_fallacies
- **DON'T:** NEVER reject an initial policy or action by asserting a chain reaction to an extreme disaster without providing a warrant demonstrating that the initial step is actually likely to cause the claimed effects.
- **WHEN (Context/Regime):** Debating an incremental decision where an opponent invokes an extreme downstream chain reaction without demonstrating the causal process connecting each step.
- **WHY IT BREAKS:** Without a warrant demonstrating the causal mechanism from the small step to the severe outcome, the argument exaggerates probable consequences into fearmongering rather than establishing causal likelihood.
- **PROOF:** Slippery-slope fallacy (thin edge of the wedge, domino fallacy, camel's nose in the tent, parade of horribles) ([source](https://en.wikipedia.org/wiki/Slippery_slope))

### `LOGIC-014` — informal_fallacies
- **DON'T:** DO NOT assume a binary, discrete transition from category A to category B when evaluating an incremental change along a spectrum.
- **WHEN (Context/Regime):** Analyzing gradual or incremental steps between an acceptable state A and an undesirable state B where intermediate stopping points exist.
- **WHY IT BREAKS:** Assuming an immediate discrete jump from A to B ignores the possibility of middle ground and treats a continuous gradient as an all-or-nothing collapse.
- **PROOF:** Slippery-slope fallacy as a subset of the continuum fallacy (boiling frog / dam burst) ([source](https://en.wikipedia.org/wiki/Slippery_slope))

### `LOGIC-015` — informal_fallacies
- **DON'T:** NEVER claim to have refuted an opponent's position by covertly substituting a different, unstated proposition and refuting that substitute instead.
- **WHEN (Context/Regime):** Polemical or emotionally charged debates where an opponent's thesis is restated or distorted without acknowledging the distinction.
- **WHY IT BREAKS:** Standing up and knocking down an altered proposition creates only an illusion of defeat while leaving the opponent's actual proposition completely unrefuted.
- **PROOF:** Straw man fallacy (United Kingdom pub-game idiom: Aunt Sally; "putting words in one's mouth") ([source](https://en.wikipedia.org/wiki/Straw_man))

### `LOGIC-016` — mereological_logic
- **DON'T:** NEVER infer that a whole system possesses a property merely because one or even every proper part of that whole possesses it.
- **WHEN (Context/Regime):** Part-to-whole inferences projecting a property of a component (e.g., rubber tire → rubber vehicle) or of every constituent (e.g., non-living atoms → non-living composite) onto the whole.
- **WHY IT BREAKS:** Wholes combine heterogeneous parts and exhibit emergent system-level properties (such as life arising from non-living atoms) that do not exist in or transfer from individual parts.
- **PROOF:** Fallacy of composition (rubber-tire vehicle / non-living atoms emergence) ([source](https://en.wikipedia.org/wiki/Fallacy_of_composition))

### `LOGIC-017` — mereological_logic
- **DON'T:** NEVER deduce that an individual member or part possesses a property solely because the aggregate whole or group exhibits it.
- **WHEN (Context/Regime):** Whole-to-part inferences attributing an aggregate group trait or emergent system property to an individual constituent (e.g., second grade eats much ice cream → individual second-grader Carlos eats much ice cream).
- **WHY IT BREAKS:** Aggregate or emergent properties of a whole need not distribute uniformly to—or even exist within—its individual constituents.
- **PROOF:** Fallacy of division (mereological whole-to-part projection) ([source](https://en.wikipedia.org/wiki/Fallacy_of_division))

### `LOGIC-018` — philosophical_razors
- **DON'T:** NEVER apply Occam's razor to choose between competing hypotheses that make different empirical predictions.
- **WHEN (Context/Regime):** Comparing candidate theories whose predictions diverge or whose explanatory power is unequal.
- **WHY IT BREAKS:** Parsimony only arbitrates between theories making the same prediction with equal explanatory power; using simplicity when predictions differ substitutes assumption-counting for empirical falsification or discrimination.
- **PROOF:** Occam's razor scope constraint (lex parsimoniae / equal explanatory power requirement) ([source](https://en.wikipedia.org/wiki/Occam%27s_razor))

### `LOGIC-019` — philosophy_of_science
- **DON'T:** NEVER classify a theory or statement as scientifically falsifiable unless its own logical structure and initial conditions formally exclude some describable empirical observation.
- **WHEN (Context/Regime):** Evaluating whether a hypothesis satisfies the demarcation criterion by making formal, testable predictions within a conventional empirical language.
- **WHY IT BREAKS:** A statement whose logical structure excludes no empirical observation cannot be contradicted by evidence, stripping it of predictive utility and scientific testability.
- **PROOF:** Karl Popper's falsifiability criterion (The Logic of Scientific Discovery, 1934) ([source](https://en.wikipedia.org/wiki/Falsifiability))

### `LOGIC-020` — philosophy_of_science
- **DON'T:** DO NOT attempt to verify universal empirical laws by accumulating confirming observations instead of testing for a single falsifying counterexample.
- **WHEN (Context/Regime):** Evaluating universal generalizations across unbounded empirical populations in contrast to logical positivist verifiability.
- **WHY IT BREAKS:** Verifying a universal claim requires empirically observing every instance (pragmatically impossible), whereas a single valid counterexample suffices logically to refute it within an agreed empirical language.
- **PROOF:** Popper's verification–falsification asymmetry ("All swans are white" vs. observation of a single black swan) ([source](https://en.wikipedia.org/wiki/Falsifiability))

### `LOGIC-021` — philosophy_of_science
- **DON'T:** NEVER conflate falsifiability (a logical property of a theory's structure) with falsificationism (the methodological practice of actively seeking disconfirming evidence).
- **WHEN (Context/Regime):** Distinguishing formal logical testability from practical scientific methodology where raw observations remain contested.
- **WHY IT BREAKS:** Conflating logic with methodology obscures the fact that outside a conventionally accepted empirical language, an isolated counter-observation constitutes at best a problematic methodological refutation rather than a clean logical contradiction.
- **PROOF:** Popperian falsifiability vs. Lakatos's falsificationism distinction ([source](https://en.wikipedia.org/wiki/Falsifiability))

### `LOGIC-022` — probability_logic
- **DON'T:** NEVER assign a higher probability to a logical conjunction (A ∧ B) than to its constituent claim A alone.
- **WHEN (Context/Regime):** Evaluating compound statements or narratives where adding extra plausible or descriptive details (∧ B) makes the combined statement appear more likely than A by itself.
- **WHY IT BREAKS:** Adding conjunct B can turn a true A into a false A ∧ B when B is false, whereas a false A guarantees A ∧ B is false regardless of B; thus A ∧ B can never be more likely than A.
- **PROOF:** Conjunction fallacy (Linda problem / A ∧ B probability upper bound) ([source](https://en.wikipedia.org/wiki/Conjunction_fallacy))

### `LOGIC-023` — propositional_logic
- **DON'T:** NEVER deduce the antecedent P from an indicative conditional "If P, then Q" and the truth of its consequent Q.
- **WHEN (Context/Regime):** Indicative conditional reasoning of the form P → Q combined with premise Q to conclude P (or Q → P), such as inferring a broken lamp from a dark room.
- **WHY IT BREAKS:** It confuses sufficiency with necessity: consequent Q can arise from alternative antecedents (e.g., no lamp or an off switch), leaving P false even when both P → Q and Q hold true.
- **PROOF:** Affirming the consequent (converse error / P→Q, Q ⊢ P) ([source](https://en.wikipedia.org/wiki/Affirming_the_consequent))

### `LOGIC-024` — propositional_logic
- **DON'T:** NEVER infer ¬Q from an indicative conditional "If P, then Q" and the negation of its antecedent ¬P unless P and Q represent the same proposition.
- **WHEN (Context/Regime):** Mixed hypothetical syllogisms of the form P → Q, ¬P ⊢ ¬Q where P and Q are distinct propositions (not trivially reducible to modus tollens by propositional identity).
- **WHY IT BREAKS:** Denying the "if" clause removes only one sufficient condition for Q; even with true premises, Q can still hold through other conditions, rendering the inverse inference invalid.
- **PROOF:** Denying the antecedent (inverse error / P→Q, ¬P ⊢ ¬Q) ([source](https://en.wikipedia.org/wiki/Denying_the_antecedent))

### `LOGIC-025` — propositional_logic
- **DON'T:** DO NOT frame two contrary options that could both be false as exhaustive contradictories in a disjunctive premise.
- **WHEN (Context/Regime):** Deductive or defeasible arguments (constructive dilemma, destructive dilemma, or disjunctive syllogism) presenting only two absolute alternatives while viable or intermediate options exist.
- **WHY IT BREAKS:** Even if the deductive step from the disjunction is formally valid, excluding valid third options or vagueness renders the disjunctive premise false and the forced conclusion unsound.
- **PROOF:** False dilemma (false dichotomy / contraries-as-contradictories) ([source](https://en.wikipedia.org/wiki/False_dilemma))

### `LOGIC-026` — semantics_and_modeling
- **DON'T:** NEVER confuse a conceptual model, semantic term, statistical abstraction, or menu with the underlying physical reality it represents.
- **WHEN (Context/Regime):** Using semantic labels, statistical models, logistics abstractions, or business representations as proxies for real-world entities.
- **WHY IT BREAKS:** Mistaking an abstraction or reaction for the thing itself hides model-to-reality discrepancies, causing decisions tuned to model artifacts to fail against physical reality.
- **PROOF:** Alfred Korzybski's map–territory relation ("the map is not the territory"; "the word is not the thing"; Alan Watts's "The menu is not the meal") ([source](https://en.wikipedia.org/wiki/Map%E2%80%93territory_relation))

## Tier A — Repeated Empirical Failure Modes & Postmortems (5)

### `LOGIC-027` — decision_theory
- **DON'T:** NEVER base strategic decisions solely on easily measured quantitative metrics while disregarding, arbitrarily scoring, or treating unmeasurable variables as nonexistent.
- **WHEN (Context/Regime):** High-stakes strategic, military, or organizational decision-making where decisive qualitative factors cannot be cleanly quantified.
- **WHY IT BREAKS:** Progressing from measuring the easy, to discarding or arbitrarily quantifying the hard-to-measure, to assuming the unmeasured is unimportant, to declaring it nonexistent produces institutional blindness and strategic defeat.
- **PROOF:** McNamara fallacy / quantitative fallacy (Vietnam War enemy body counts analyzed by Yankelovich) ([source](https://en.wikipedia.org/wiki/McNamara_fallacy))

### `LOGIC-028` — epistemic_tinkering_and_optionality
- **DON'T:** Do NOT suppress or heavily penalize small, bounded-cost mistakes in experimentation or tinkering.
- **WHEN (Context/Regime):** Designing social, organizational, or innovation incentives under fat-tailed uncertainty.
- **WHY IT BREAKS:** Anything of small cost acts as an option purchase that buys information and discovery; penalizing small errors suppresses decentralized learning while concentrating fragility into rare, catastrophic failures.
- **PROOF:** Nassim Nicholas Taleb, 'Black Swans, Fragility, and Mistakes' (03-May-2010), arguing that small mistakes are low-cost discovery options ('price for an option, price for information') whereas large mistakes are crippling. ([source](https://www.youtube.com/watch?v=J2g0atBzmW0))

### `LOGIC-029` — epistemology
- **DON'T:** NEVER infer a general conclusion from selected confirming cases, anecdotes, or favorable observations while suppressing contradicting cases from the same body of evidence.
- **WHEN (Context/Regime):** Evaluating or reporting evidence in legal science, journalism, or epidemiology where individual case reports or anecdotes confirm a pre-established position while significant contradicting data exist.
- **WHY IT BREAKS:** Willfully or unintentionally omitting disconfirming records introduces severe reporting bias, making an unrepresentative subset appear to substantiate a position contradicted by the full dataset.
- **PROOF:** Cherry picking / fallacy of incomplete evidence (reporting bias) ([source](https://en.wikipedia.org/wiki/Cherry_picking))

### `LOGIC-030` — observational_bias
- **DON'T:** NEVER restrict a diagnostic, scientific, or performance-optimization search exclusively to regions where observation is easiest when the target problem lies elsewhere.
- **WHEN (Context/Regime):** Debugging computing bottlenecks, designing empirical studies, or searching for root causes where convenient telemetry covers only a fraction of the domain.
- **WHY IT BREAKS:** Searching only under existing instrumentation ("where the light is") expends optimization and investigative effort on non-causal regions while leaving the true bottleneck or root cause unexamined.
- **PROOF:** Streetlight effect / principle of the drunkard's search (Abraham Kaplan, 1964; Nasreddin's lost ring; computing optimization misuse) ([source](https://en.wikipedia.org/wiki/Streetlight_effect))

### `LOGIC-031` — statistical_bias
- **DON'T:** NEVER evaluate population performance or infer causal success traits exclusively from survivors of a selection process while excluding failures that dropped out.
- **WHEN (Context/Regime):** Computing financial performance averages or extracting success drivers from datasets filtered by survival or selection.
- **WHY IT BREAKS:** Omitting failed or defunct entities produces incomplete data that inflates performance estimates toward false optimism and mistakes coincidental survivor traits for causal success properties.
- **PROOF:** Survivorship bias (excluding defunct companies from financial performance analyses) ([source](https://en.wikipedia.org/wiki/Survivorship_bias))

## Tier B — Behavioral, Cognitive & Social Failure Mechanics (15)

### `LOGIC-032` — debiasing_and_peer_accountability
- **DON'T:** Do NOT rely solely on solitary self-reflection to audit your own decisions for bias.
- **WHEN (Context/Regime):** Evaluating personal judgment where confirmation bias, reluctance to admit ignorance/error, and crediting skill for wins while blaming luck for losses are active.
- **WHY IT BREAKS:** Built-in cognitive conflicts of interest are easily rationalized in isolation, whereas a disinterested truth-seeking group exposes self-serving narratives that individual introspection sustains.
- **PROOF:** Annie Duke, 'Thinking in Bets' visual summary (Part 3), applying Robert Merton's CUDOS 'Disinterestedness' norm to overcome confirmation bias, status comparison, and self-serving attribution. ([source](https://www.youtube.com/watch?v=H49lFODYp7g))

### `LOGIC-033` — decision_theory
- **DON'T:** NEVER allow irrecoverable past expenditures (sunk costs) to dictate forward-looking decisions about future actions or continued investment.
- **WHEN (Context/Regime):** Deciding whether to continue repairing, funding, or maintaining an asset after incurring non-recoverable prior expenses.
- **WHY IT BREAKS:** Past costs cannot be recovered regardless of the chosen path; weighting retrospective spending against avoidable prospective costs distorts rational resource allocation into further avoidable losses.
- **PROOF:** Sunk cost fallacy (retrospective vs. prospective cost asymmetry in car/house repair and business decisions) ([source](https://en.wikipedia.org/wiki/Sunk_cost))

### `LOGIC-034` — dialectics
- **DON'T:** NEVER equate a mere insult or a traditional dialectical ad hominem (arguing from the target's own premises) with a fallacious ad hominem factual refutation.
- **WHEN (Context/Regime):** Evaluating philosophical arguments tailored to an audience's own beliefs (without the arguer endorsing those beliefs) or rhetorical insults directed at an opponent.
- **WHY IT BREAKS:** Conflating personal insults or legitimate internal critiques from an opponent's own commitments with the ad hominem fallacy misclassifies valid dialectical refutation as an irrelevant diversion.
- **PROOF:** Ad hominem misconception (abusive insult vs. traditional dialectical ad hominem) ([source](https://en.wikipedia.org/wiki/Ad_hominem))

### `LOGIC-035` — dialectics
- **DON'T:** DO NOT use "begs the question" in formal logical analysis to mean "raises the question".
- **WHEN (Context/Regime):** Logical or philosophical critique diagnosing argument structure and premise-conclusion dependency.
- **WHY IT BREAKS:** Substituting the colloquial sense ("prompts a follow-up question") dilutes and obscures the distinct logical diagnostic for circular reasoning (petitio principii).
- **PROOF:** Petitio principii semantic dilution ("beg the question" vs. "raise the question") ([source](https://en.wikipedia.org/wiki/Begging_the_question))

### `LOGIC-036` — dialectics
- **DON'T:** NEVER conflate a bold, controversial position (bailey) with a modest, easily defended claim (motte) by retreating to the modest claim under challenge and claiming the bold position survives unrefuted.
- **WHEN (Context/Regime):** An arguer advances a controversial thesis (bailey), pivots to a modest similar-sounding truism (motte) when challenged, and frames criticism of the bailey as an unreasonable attack on the motte.
- **WHY IT BREAKS:** Establishing or defending the modest motte provides no warrant for the stronger bailey; conflating the two shifts the burden of proof and simulates immunity from refutation without addressing the actual claim.
- **PROOF:** Motte-and-bailey fallacy (castle-and-courtyard conflation) ([source](https://en.wikipedia.org/wiki/Motte-and-bailey_fallacy))

### `LOGIC-037` — dialectics
- **DON'T:** DO NOT change the rule, success criterion, or goal of a process or competition while it is in progress to advantage or disadvantage one side.
- **WHEN (Context/Regime):** An ongoing evaluation, competition, or argumentative test where established criteria are about to be satisfied by one side.
- **WHY IT BREAKS:** Altering the target threshold mid-stream prevents fair resolution under fixed rules and systematically blocks the disadvantaged party from ever meeting the burden of proof.
- **PROOF:** Moving the goalposts (mid-process criterion shift) ([source](https://en.wikipedia.org/wiki/Moving_the_goalposts))

### `LOGIC-038` — epistemic_source_neutrality
- **DON'T:** Do NOT reject evidence because you dislike the messenger ('shoot the message') or lower scrutiny because you like the source.
- **WHEN (Context/Regime):** Weighing critiques, counterarguments, or claims from rivals versus trusted allies.
- **WHY IT BREAKS:** Allowing personal affinity to gate evidentiary weight causes you to close your mind to valid feedback from disliked sources and uncritically absorb flawed reasoning from liked ones.
- **PROOF:** Annie Duke, 'Thinking in Bets' visual summary (Part 3), invoking Robert Merton's CUDOS 'Universalism' standard for source-independent evaluation. ([source](https://www.youtube.com/watch?v=H49lFODYp7g))

### `LOGIC-039` — epistemology of tail risk & institutional memory
- **DON'T:** Do NOT reduce systemic risk analysis solely to formal compressible equations (episteme) while discarding uncompressible historical outlier stories and practical heuristics (techne), or treat a recent milder shock as unprecedented.
- **WHEN (Context/Regime):** Modeling systemic risk or diagnosing fragility using academic models or recent post-crisis market windows.
- **WHY IT BREAKS:** Academic incentives reward formal equations (episteme) over non-compressible historical stories and tricks (techne), causing institutional amnesia that repeats fragile architectures and misjudges tail severity when underlying system robustness declines.
- **PROOF:** Nassim Nicholas Taleb, EconTalk '03-May-2010 Taleb on Black Swans, Fragility, and Mistakes (Part 1)'—explains that 1987 was a more severe outlier than 2008 and that academic incentives toward episteme erase techne and historical memory of fragility known since the Babylonians. ([source](https://www.youtube.com/watch?v=J2g0atBzmW0))

### `LOGIC-040` — informal_fallacies
- **DON'T:** NEVER rescue a refuted universal generalization from a counterexample by retroactively inserting a non-substantive purity qualifier ("true", "pure", "genuine", "real", "authentic") to exclude it by definition.
- **WHEN (Context/Regime):** A prior universal generalization meets an empirical counterexample and the claimant redefines the category via ad hoc purity modifiers instead of refuting the counterexample or retracting the claim.
- **WHY IT BREAKS:** Redefining the subject post-hoc turns a falsifiable empirical generalization into an unfalsifiable definitional tautology, destroying evidentiary accountability without disproving the counterexample.
- **PROOF:** No true Scotsman (appeal to purity / ad hoc rescue) ([source](https://en.wikipedia.org/wiki/No_true_Scotsman))

### `LOGIC-041` — informal_fallacies
- **DON'T:** NEVER reject an achievable real-world solution simply because it is imperfect when compared against an unrealistic, idealized alternative.
- **WHEN (Context/Regime):** Evaluating practical trade-offs by constructing a false dichotomy between a flawed realistic option and an imaginary perfect solution.
- **WHY IT BREAKS:** Benchmarking reality against an unattainable ideal disqualifies viable improvements and falsely assumes a zero-flaw solution exists.
- **PROOF:** Nirvana fallacy (perfect solution fallacy) ([source](https://en.wikipedia.org/wiki/Nirvana_fallacy))

### `LOGIC-042` — philosophical_razors
- **DON'T:** NEVER default to attributing human errors or adverse outcomes to deliberate malice when stupidity or incompetence adequately explains the behavior.
- **WHEN (Context/Regime):** Explaining human blunders or negative behavior where intentional hostility has not been established.
- **WHY IT BREAKS:** Defaulting to malice favors unlikely intentional explanations over far more common incompetence, misdirecting diagnosis and response toward nonexistent conspiracies.
- **PROOF:** Hanlon's razor (Robert J. Hanlon, Murphy's Law Book Two: More Reasons Why Things Go Wrong!, 1980) ([source](https://en.wikipedia.org/wiki/Hanlon%27s_razor))

### `LOGIC-043` — philosophical_razors
- **DON'T:** DO NOT treat Occam's razor as a rigorous arbiter between candidate scientific models rather than an abductive heuristic for model development.
- **WHEN (Context/Regime):** Validating or finalizing competing scientific models without independent empirical verification.
- **WHY IT BREAKS:** Parsimony aids initial hypothesis generation by avoiding bloated constructs, but provides no deductive guarantee that nature favors the simpler model over a more complex accurate one.
- **PROOF:** Occam's razor in scientific method (abductive heuristic vs. rigorous arbiter) ([source](https://en.wikipedia.org/wiki/Occam%27s_razor))

### `LOGIC-044` — philosophical_razors
- **DON'T:** DO NOT multiply explanatory entities or assumptions beyond necessity when competing explanations share equal explanatory power over the same prediction.
- **WHEN (Context/Regime):** Constructing or selecting between two theoretical explanations that account identically for the same observations.
- **WHY IT BREAKS:** Introducing superfluous entities or assumptions adds unjustified theoretical commitments without increasing explanatory or predictive power.
- **PROOF:** Law of parsimony ("Entia non sunt multiplicanda praeter necessitatem", attributed to William of Ockham) ([source](https://en.wikipedia.org/wiki/Occam%27s_razor))

### `LOGIC-045` — semantics_and_modeling
- **DON'T:** DO NOT discard all models as useless simply because every model diverges from reality; instead evaluate whether discrepancies are negligible or significant and iterate the model.
- **WHEN (Context/Regime):** Applying models in statistics, logistics, applied ontology, or business administration despite known abstraction gaps.
- **WHY IT BREAKS:** Rejecting imperfect maps wholesale forfeits useful approximations instead of bounding context-specific discrepancies and iteratively refining the representation.
- **PROOF:** Map–territory modeling coda ("all models are wrong (but some are useful)") ([source](https://en.wikipedia.org/wiki/Map%E2%80%93territory_relation))

### `LOGIC-046` — truth_seeking_feedback_groups
- **DON'T:** Do NOT withhold uncomfortable context or gloss over decision details to protect your self-image when debriefing in a truth-seeking group (nor confuse a supportive mirror with an honest mirror).
- **WHEN (Context/Regime):** Presenting past decisions to a peer review pod or accountability buddy for objective feedback.
- **WHY IT BREAKS:** Sanitizing facts to preserve ego starves peers of the complete dataset needed to diagnose reasoning errors, converting an honest truth-seeking mirror into empty emotional support.
- **PROOF:** Annie Duke, 'Thinking in Bets' visual summary (Part 3), applying Robert Merton's CUDOS 'Communism' norm (data belongs to the group) to truth-seeking buddy systems. ([source](https://www.youtube.com/watch?v=H49lFODYp7g))
