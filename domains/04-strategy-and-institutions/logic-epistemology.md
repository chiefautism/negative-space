# Logic, Epistemology & Reasoning (`82` constraints)

> Chesterton's fence, map-territory, motte-and-bailey & McNamara fallacy  
> Pillar: [Strategy, Game Theory & Institutions](README.md) · [Root](../../README.md)

## Tier S — Hard Laws, Proofs, Filings, Recalls, Exploits & Precedents (39)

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

## Tier A — Empirical Failure Modes & Postmortems (22)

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

## Tier B — Behavioral, Cognitive & Social Mechanics (21)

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
