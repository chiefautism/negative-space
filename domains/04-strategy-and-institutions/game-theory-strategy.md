# Game Theory & Mechanism Design (`171` constraints)

> Dollar auction, hold-up, adverse selection, moral hazard & brinkmanship  
> Pillar: [Strategy, Game Theory & Institutions](README.md) · [Root](../../README.md)

## Tier S — Hard Laws, Proofs, Filings, Recalls, Exploits & Precedents (92)

### `GAME-002` — algorithmic_game_theory (`PRIMARY`)
- **DON'T:** Do NOT expose failure patterns or other agents' initial preferences to rational agents in uniform consensus protocols that rely on Nash equilibrium to deter deviation under general omission failures.
- **WHEN:** Game-theoretic rational uniform consensus with n > 2t + 1 agents under general omission failures using link-state fault detection and message-chain validation.
- **WHY:** The proof that rational agents have no incentive to deviate from consensus depends on blindness (randomness) of failure patterns and initial preferences; leaking them allows strategic agents to condition omissions on known state and profit from deviating out of equilibrium.
- **PROOF:** "Rational Uniform Consensus with General Omission Failures" (arXiv:2208.07740v1) proves its rational uniform consensus protocol is a Nash equilibrium only under the condition that failure patterns and initial preferences are blind (randomized) alongside n > 2t + 1. ([source](http://arxiv.org/abs/2208.07740v1))

### `GAME-003` — algorithmic_mechanism_design (`PRIMARY`)
- **DON'T:** Do not expect any universally truthful randomized combinatorial auction with submodular valuations and value-query access to achieve an m^(1/2 - epsilon) approximation to social welfare in polynomial queries.
- **WHEN:** Designing combinatorial auctions over m items for submodular bidders queried solely through a value-query oracle under universal truthfulness.
- **WHY:** Although incentive-free algorithms achieve constant-factor welfare approximations, enforcing universal truthfulness over value queries forces an exponential query lower bound at m^(1/2 - epsilon) approximation.
- **PROOF:** arXiv:1011.1830v1 ("An Impossibility Result for Truthful Combinatorial Auctions with Submodular Valuations") proves via direct hardness that every such universally truthful value-query mechanism requires exponentially many value queries in the number of items m. ([source](http://arxiv.org/abs/1011.1830v1))

### `GAME-004` — algorithmic_mechanism_design (`PRIMARY`)
- **DON'T:** Do not assume incentive-free constant-factor approximation algorithms can be converted into polynomial-time truthful-in-expectation or universally-truthful mechanisms for combinatorial public projects.
- **WHEN:** Adapting polynomial-time approximation algorithms into strategic combinatorial public project mechanisms under universal truthfulness or truthfulness-in-expectation.
- **WHY:** Strategic incentive constraints create strict computational impossibility barriers even for truthful-in-expectation mechanisms in exact combinatorial public projects, separating them from non-strategic optimization.
- **PROOF:** arXiv:1011.1830v1 ("An Impossibility Result for Truthful Combinatorial Auctions with Submodular Valuations") establishes polynomial-time impossibility results both for universally-truthful flexible combinatorial public projects and—for the first time—for truthful-in-expectation exact combinatorial public projects. ([source](http://arxiv.org/abs/1011.1830v1))

### `GAME-005` — all_pay_auctions (`PRIMARY`)
- **DON'T:** Do not apply standard zero-failure all-pay auction equilibrium strategies when participating agents have a non-zero probability of failing to participate.
- **WHEN:** Modeling or running human or agent all-pay auctions and crowdsourcing contests where invited players can fail to submit or participate.
- **WHY:** Uncertain participation reshapes expected competition and bid shading in equilibrium, causing standard always-participating all-pay predictions to misestimate equilibrium bids and auctioneer revenue.
- **PROOF:** arXiv:1702.04138v1 ("Agent Failures in All-Pay Auctions") models participation failures in all-pay auctions and characterizes distinct symmetric and unique equilibria for both sum-profit and max-profit crowdsourcing models that differ from always-participating equilibria. ([source](http://arxiv.org/abs/1702.04138v1))

### `GAME-006` — all_pay_auctions (`PRIMARY`)
- **DON'T:** Do not expect adjusting or leveraging the participation probability of the most-likely-to-participate player to alter the equilibrium bidding behavior of the other players in an all-pay auction with agent failures.
- **WHEN:** Trying to steer rival bidding intensity in an all-pay auction with participation failures by boosting or highlighting the single most reliable participant.
- **WHY:** Under the equilibrium structure of all-pay auctions with participation failures, other players' equilibrium strategies are invariant to the participation likelihood of the most-likely-to-participate player, rendering such targeting ineffective.
- **PROOF:** arXiv:1702.04138v1 ("Agent Failures in All-Pay Auctions") establishes in its equilibrium characterization that the most-likely-to-participate player exhibits a lack of influence on the equilibrium behavior of the remaining players. ([source](http://arxiv.org/abs/1702.04138v1))

### `GAME-007` — all_pay_auctions (`PRIMARY`)
- **DON'T:** Do not assume players will truthfully report their own participation probability or leave rival participation-probability interference unmodeled in all-pay auctions with agent failures.
- **WHEN:** Designing all-pay auctions or multi-agent contests where participation probabilities are self-reported or susceptible to external/rival interference.
- **WHY:** Agents gain strategic leverage by misreporting their own participation likelihood or altering rivals' participation chances, distorting equilibrium bidding away from honest-participation baselines.
- **PROOF:** arXiv:1702.04138v1 ("Agent Failures in All-Pay Auctions") analyzes strategic participation interventions and demonstrates that both misreporting one's own probability of participating and influencing another player's participation chances shift equilibrium strategies. ([source](http://arxiv.org/abs/1702.04138v1))

### `GAME-009` — attacker_defender_resource_asymmetry (`PRIMARY`)
- **DON'T:** Do not assume equal marginal payoff scaling between defender hardening budgets and attacker targeting resources in cascading-failure infrastructure defense games.
- **WHEN:** When modeling defender-attacker budget tradeoffs or projecting resilience gains under escalating adversarial capability in networked power-station defense games.
- **WHY:** Because cascading failures amplify localized outages across downstream consumers, additional targeting resources yield disproportionately larger payoff gains to the attacker than equivalent hardening resources yield to the defender.
- **PROOF:** arXiv:1401.1086v1 ('Power Grid Defense Against Malicious Cascading Failure') demonstrates empirically on a real-world power grid network that the cascading-failure game structurally favors the attacker, who benefits more from increased resources than the defender. ([source](http://arxiv.org/abs/1401.1086v1))

### `GAME-010` — auction_mechanism_design (`PRIMARY`)
- **DON'T:** Do not assume a first-price auction is truthful or immune to strategic manipulation merely because it possesses credibility.
- **WHEN:** Designing or deploying single-unit or k-unit first-price auctions (including blockchain fee markets) where auctioneer credibility is prioritized.
- **WHY:** First-price pricing is inherently non-truthful; strategic bidding yields measurable percentage payment reductions, which induces market instability and allocative inefficiencies despite credibility.
- **PROOF:** arXiv:2203.12042v2 ("Price Manipulability in First-Price Auctions") notes that while first-price auctions uniquely possess properties like credibility, they are inherently non-truthful, enabling strategic buyers to achieve nonzero percentage changes in payment (a metric adopted from bitcoin fee-design markets). ([source](http://arxiv.org/abs/2203.12042v2))

### `GAME-017` — cooperative_and_core_auctions (`PRIMARY`)
- **DON'T:** Do not require an auction to simultaneously achieve strict incentive-compatibility and exact core (competitive) pricing under complementarities.
- **WHEN:** Designing auctions for complementary goods where you want both truthful bidding and immunity to seller-buyer coalition defection.
- **WHY:** An impossibility theorem proves no mechanism can be simultaneously incentive-compatible and produce core prices, forcing designers to relax exact core membership to an alpha-core-competitive revenue approximation.
- **PROOF:** arXiv:1505.07911v2 ("Core-competitive Auctions") cites the impossibility result barring simultaneous incentive-compatibility and core outcomes, instead introducing alpha-core-competitive incentive-compatible auctions that guarantee at least 1/alpha of minimum core revenue. ([source](http://arxiv.org/abs/1505.07911v2))

### `GAME-018` — crowdsourcing_contests (`PRIMARY`)
- **DON'T:** Do not extrapolate equilibrium behavior or auctioneer revenue predictions interchangeably between sum-profit all-pay auctions and max-profit crowdsourcing contests under agent failures.
- **WHEN:** Evaluating auctioneer returns and agent equilibrium bids in crowdsourcing contests (winner-only utility) versus revenue-aggregating all-pay auctions with participation uncertainty.
- **WHY:** In max-profit contests the auctioneer captures only the top submission rather than the sum of all submitted bids, altering how participation failures and bid distributions translate into auctioneer payoff and strategic incentives.
- **PROOF:** arXiv:1702.04138v1 ("Agent Failures in All-Pay Auctions") separates the sum-profit model (auctioneer collects the sum of all bids) from the max-profit crowdsourcing contest model (auctioneer only obtains the winning/best submission) when deriving equilibrium properties under participation failures. ([source](http://arxiv.org/abs/1702.04138v1))

### `GAME-019` — double_and_multisided_auctions (`PRIMARY`)
- **DON'T:** Do not attempt to design a two-sided or multi-sided auction that simultaneously maximizes gain-from-trade, guarantees truthfulness, satisfies individual rationality, and runs with no deficit.
- **WHEN:** Designing clearing mechanisms for two-sided or multilateral exchanges where agents have private valuations.
- **WHY:** Myerson and Satterthwaite's impossibility theorem proves these four properties are mutually incompatible; exact gain-from-trade maximization must be relaxed (via trade reduction) to keep truthfulness, individual rationality, and no deficit.
- **PROOF:** arXiv:1911.08094v2 ("Strongly Budget Balanced Auctions for Multi-Sided Markets") cites Myerson and Satterthwaite's impossibility theorem and circumvents it via trade-reduction mechanisms that achieve only approximate gain-from-trade while preserving truthfulness and budget balance. ([source](http://arxiv.org/abs/1911.08094v2))

### `GAME-020` — double_and_multisided_auctions (`PRIMARY`)
- **DON'T:** Do not use McAfee's (1992) double-sided auction mechanism when strict zero surplus (strong budget balance) is required alongside no deficit.
- **WHEN:** Operating a clearinghouse or market platform prohibited from retaining net fees or budget surplus across matched trades.
- **WHY:** McAfee's (1992) mechanism enforces weak budget balance (no deficit) by discarding/retaining a positive spread as surplus, violating strong budget balance.
- **PROOF:** arXiv:1911.08094v2 ("Strongly Budget Balanced Auctions for Multi-Sided Markets") notes that McAfee (1992) is truthful with no deficit, whereas Segal-Halevi et al. (2016) and the authors' multilateral generalization are required to eliminate surplus and achieve strong budget balance. ([source](http://arxiv.org/abs/1911.08094v2))

### `GAME-021` — epistemic_game_theory (`PRIMARY`)
- **DON'T:** Do not attempt to build a complete formal model of players' interactive temporal epistemic beliefs and assumptions in strategic games.
- **WHEN:** Formalizing multi-agent games where players hold higher-order beliefs about other players' beliefs and assumptions over time.
- **WHY:** Even without invoking self-reference, higher-order mutual beliefs about assumptions generate a paradox in interactive temporal assumption logic that makes completeness mathematically impossible.
- **PROOF:** arXiv:1601.06661v1 ("A Non-Self-Referential Paradox in Epistemic Game Theory") formalizes a non-self-referential paradox in interactive temporal assumption logic, proving that no complete interactive temporal assumption model exists. ([source](http://arxiv.org/abs/1601.06661v1))

### `GAME-022` — game_theory_rationality_paradoxes (`PRIMARY`)
- **DON'T:** Do not treat classical non-isomorphic rational outcomes in canonical paradox games as the unique rational baseline or dismiss observed human play as irrational without checking probability-space isomorphic strategy mappings.
- **WHEN:** Evaluating rational play in the chain store paradox, trust game, ultimatum game, public goods game, centipede game, or iterated prisoner's dilemma.
- **WHY:** Using weaker non-isomorphic strategy-space mappings distorts the underlying probability distribution structure and locks predictions into classical game-theory paradoxes that contradict rational outcomes under structure-preserving isomorphic mappings.
- **PROOF:** arXiv:1304.5620v1 ("Isomorphic Strategy Spaces in Game Theory") demonstrates that defining strategy spaces with strong probability-space isomorphic mappings alters rational outcomes in the chain store paradox, trust game, ultimatum game, public goods game, centipede game, and iterated prisoner's dilemma, yielding rational outcomes consistent with observed human play. ([source](http://arxiv.org/abs/1304.5620v1))

### `GAME-023` — game_theory_strategy_spaces (`PRIMARY`)
- **DON'T:** Do not construct mixed-strategy spaces using weak (non-isomorphic) mappings when computing statistical or information-theoretic properties of a game.
- **WHEN:** Analyzing mixed strategies or transforming strategy variables while evaluating Fisher information, log-likelihood functions, entropy gradients, variable-transform rank/Jacobians, or parameter-space dimensionality and volume.
- **WHY:** Weak mappings alter structural properties of the underlying probability distributions inside the mixed strategy space, causing game-theoretic calculations to diverge from probability theory on Fisher information, likelihoods, entropy gradients, Jacobians, and space dimensionality/volume.
- **PROOF:** arXiv:1304.5620v1 ("Isomorphic Strategy Spaces in Game Theory") documents that probability theory and classical game theory disagree on Fisher information, log-likelihoods, entropy gradients, transform rank/Jacobians, and parameter-space dimensionality/volume because game theory uses weak mappings rather than structure-preserving isomorphic mappings. ([source](http://arxiv.org/abs/1304.5620v1))

### `GAME-025` — multi_unit_auction_theory (`PRIMARY`)
- **DON'T:** Do not assume large n-buyer multi-unit (k-unit) or single-unit first-price auctions automatically converge to truthfulness in the large as buyer count n grows.
- **WHEN:** Scaling single-unit or k-unit first-price auctions with n i.i.d. buyers and relying on market size to drive strategic payment manipulation to zero.
- **WHY:** The percentage change in payment achievable through strategic bidding only tends to zero as n grows large inside specific structural regimes; across boundary conditions, large multi-unit first-price auctions remain manipulable.
- **PROOF:** arXiv:2203.12042v2 ("Price Manipulability in First-Price Auctions") analyzes strategic percentage payment change across single-unit and k-unit environments with n i.i.d. buyers and identifies surprising boundary conditions where truthfulness in the large fails to hold as n grows large. ([source](http://arxiv.org/abs/2203.12042v2))

### `GAME-029` — restructuring_support_agreements (`PRIMARY`)
- **DON'T:** Do not enter Chapter 11 with contested secured debt classes without first executing a binding Support Agreement covering the statutory supermajority of secured notes and bank credit claims.
- **WHEN:** Preparing a Chapter 11 reorganization across multiple senior secured debt classes (secured bonds and credit agreements).
- **WHY:** Chapter 11 plan confirmation requires at least two-thirds in dollar amount acceptance from impaired voting classes; failing to lock in >2/3 of secured noteholders and 100% of credit agreement lenders pre-filing leaves the reorganization exposed to blocking holdout creditors.
- **PROOF:** Granite Broadcasting Corp. (2006-12-13 Form 8-K): On its December 11, 2006 Chapter 11 filing date, the Company entered a Support Agreement with holders of more than two-thirds of the principal amount of its 9 3/4% Senior Secured Notes Due 2010 and 100% of its Existing Credit Agreement Claims, binding them to vote in favor of the proposed reorganization plan. ([source](https://www.sec.gov/Archives/edgar/data/839621/000110465906081239/a06-25579_18k.htm))

### `GAME-061` — token_auction_contracting_frictions (`PRIMARY`)
- **DON'T:** NEVER assume a blockchain token auction and a dollar auction with a dollar-denominated security yield equivalent outcomes under moral hazard.
- **WHEN:** When designing repeated auctions where payments use an endogenous, externally tradable protocol token versus fiat currency plus securities.
- **WHY:** Expected present-discounted revenue equivalence (where token auctions burn payment tokens for earlier, less volatile revenue) breaks down under moral hazard and contracting frictions: with mild contracting frictions, a dollar auction paired with a dollar-denominated security outperforms, whereas with severe contracting frictions, the token auction dominates.
- **PROOF:** Paper: "Auctions with Tokens: Monetary Policy as a Mechanism Design Choice" (arXiv:2301.13794v4), proving equivalence breaks under moral hazard and contracting frictions. ([source](http://arxiv.org/abs/2301.13794v4))

### `GAME-062` — non_cash_auction_full_upfront_payment (`PRIMARY`)
- **DON'T:** NEVER mandate 100% upfront cash payment in spectrum-trading auctions when secondary users face liquidity constraints.
- **WHEN:** When primary users auction dynamic spectrum access in cognitive radio networks to secondary users who generate revenue only after spectrum utilization.
- **WHY:** Requiring full upfront cash payment blocks liquidity-constrained potential buyers from participating in the auction, shrinking competition and capping the primary user's expected income relative to a down-payment plus post-utilization installment financing contract.
- **PROOF:** Paper: "Non-Cash Auction for Spectrum Trading in Cognitive Radio Networks: A Contract Theoretical Model with Joint Adverse Selection and Moral Hazard" (arXiv:1709.08317v1). ([source](http://arxiv.org/abs/1709.08317v1))

### `GAME-063` — joint_adverse_selection_moral_hazard_bounds (`PRIMARY`)
- **DON'T:** NEVER calibrate a financed non-cash spectrum auction using a single-asymmetry model of only adverse selection or moral hazard.
- **WHEN:** When an auctioneer offers down-payment plus installment financing without observing either the buyer's financial status or revenue capability.
- **WHY:** Unobserved financial status causes adverse selection while unobserved revenue-making capability causes moral hazard; solving either asymmetry alone yields only the upper and lower bounds of the true joint-asymmetry contract, mispricing contract terms.
- **PROOF:** Paper: "Non-Cash Auction for Spectrum Trading in Cognitive Radio Networks: A Contract Theoretical Model with Joint Adverse Selection and Moral Hazard" (arXiv:1709.08317v1), showing single-asymmetry cases act only as upper and lower bounds. ([source](http://arxiv.org/abs/1709.08317v1))

### `GAME-064` — model_based_policy_winners_curse (`PRIMARY`)
- **DON'T:** NEVER use model-based counterfactual policy evaluation to certify learned matching or decision policies, even with sample splitting and randomization.
- **WHEN:** When evaluating a learned assignment or decision policy (such as refugee matching) by inferring counterfactuals from an estimated outcome model.
- **WHY:** The winner's curse induces severe upward optimism bias that persists even when models are accurate, stable, and calibrated, historical treatment assignment is randomized, the model family is well-specified, and sample splitting is used—producing ~60% spurious gains where the true effect is zero.
- **PROOF:** Paper: "Winner's Curse Drives False Promises in Data-Driven Decisions" (arXiv:2602.08892v2), auditing 55 Management Science papers (53 flawed) and demonstrating ~60% spurious gains at zero true effect. ([source](http://arxiv.org/abs/2602.08892v2))

### `GAME-065` — quantum_sealed_bid_auction_attacks (`PRIMARY`)
- **DON'T:** NEVER deploy existing pure quantum sealed-bid auction protocols assuming their published security claims prevent bid disclosure.
- **WHEN:** When running quantum sealed-bid auctions exposed to participant attacks, non-participant eavesdroppers, or bidder collusion.
- **WHY:** Published security claims across a family of existing quantum sealed-bid auction protocols are incorrect: participant attacks, non-participant attacks, and participant collusion attacks compromise sealed-bid secrecy with bounded positive eavesdropper success probability.
- **PROOF:** Paper: "Quantum and semi-quantum sealed-bid auction: Vulnerabilities and advantages" (arXiv:2108.06388v1), refuting prior security claims and bounding eavesdropper success probability. ([source](http://arxiv.org/abs/2108.06388v1))

### `GAME-066` — dynamic_moral_hazard_drift_ambiguity (`PRIMARY`)
- **DON'T:** NEVER deploy steep high-powered dynamic incentives in continuous-time contracts when the action-to-output drift is ambiguous.
- **WHEN:** When both principal and agent lack precise knowledge of the production technology (drift ambiguity) and seek worst-case robust contract performance.
- **WHY:** Under drift ambiguity, principal and agent evaluate contracts against their respective worst-case drift sets; high-powered incentives become less effective under pessimistic expectations, requiring incentive compression in optimal long-run contracts to align worst-case expectations.
- **PROOF:** Paper: "Moral Hazard, Dynamic Incentives, and Ambiguous Perceptions" (arXiv:2110.15229v1). ([source](http://arxiv.org/abs/2110.15229v1))

### `GAME-067` — quantum_auction_disjunction_occupancy_leak (`PRIMARY`)
- **DON'T:** NEVER instantiate an auctioneer-free quantum sealed-bid auction or secure-summation reduction with its published disjunction routine.
- **WHEN:** When executing single-item first-price quantum sealed-bid auctions or reducing secure multi-party summation to an auctioneer-free auction.
- **WHY:** As published, the disjunction subroutine of existing auctioneer-free quantum auctions leaks bid occupancy counts, breaking bid privacy and perfect privacy against colluding semi-honest parties unless patched with a one-line subroutine modification.
- **PROOF:** Paper: "On the generic structures of the protocols for quantum auction and quantum summation and their relation" (arXiv:2606.27693v3), identifying the occupancy-count leak in the published disjunction subroutine. ([source](http://arxiv.org/abs/2606.27693v3))

### `GAME-068` — quantum_summation_auction_adaptive_bid (`PRIMARY`)
- **DON'T:** NEVER allow dynamic or unfixed query sets when implementing a sealed-bid auction via quantum summation reductions.
- **WHEN:** When realizing a single-item first-price sealed-bid auction from randomized-input quantum summation and composite-key search.
- **WHY:** Because each query physically consumes the bidders' quantum encodings, an unfixed query schedule allows a bidder to adapt its effective bid undetected during execution; a fixed query set is required to restore sealed bidding.
- **PROOF:** Paper: "On the generic structures of the protocols for quantum auction and quantum summation and their relation" (arXiv:2606.27693v3). ([source](http://arxiv.org/abs/2606.27693v3))

### `GAME-069` — budget_constrained_auction_social_welfare_impossibility (`PRIMARY`)
- **DON'T:** NEVER optimize a truthful auction for unconstrained social welfare when bidders are subject to hard budget constraints.
- **WHEN:** When allocating a divisible good among n budget-constrained agents (with public or private budgets) via any truthful mechanism.
- **WHY:** Under budget constraints, no truthful mechanism can approximate unconstrained social welfare within a factor better than n (the number of agents), forcing linear degradation with market size; truthful mechanisms must instead target liquid welfare (welfare capped by each agent's budget) for constant-factor guarantees.
- **PROOF:** Paper: "Improved Efficiency Guarantees in Auctions with Budgets" (arXiv:1407.8325v3), citing the n-factor impossibility bound vs. 1.618 public-budget and 34 private-budget liquid welfare approximations. ([source](http://arxiv.org/abs/1407.8325v3))

### `GAME-070` — dynamic_risk_moral_hazard_quadratic_variation (`PRIMARY`)
- **DON'T:** NEVER deploy output-only linear principal-agent contracts when the agent dynamically chooses volatility components of the output.
- **WHEN:** When contracting under CARA preferences with an agent who controls unobservable volatility components of a continuously observed output process.
- **WHY:** Continuous output observation reveals quadratic variation of output without identifying individual volatility choices, creating risk-management moral hazard; omitting quadratic variation and cross-variations with contractible risk sources—unlike fixed-volatility Holmström-Milgrom models—causes significant efficiency loss.
- **PROOF:** Paper: "Moral Hazard in Dynamic Risk Management" (arXiv:1406.5852v2), demonstrating significant efficiency loss when omitting the quadratic variation component. ([source](http://arxiv.org/abs/1406.5852v2))

### `GAME-071` — significance_filter_magnitude_bias (`PRIMARY`)
- **DON'T:** NEVER take raw unshrunk parameter magnitude estimates from studies or experiments filtered solely for statistical significance.
- **WHEN:** When interpreting or acting on effect-size estimates selected because they crossed a statistical significance threshold, especially in low-power regimes.
- **WHY:** Frequentist unbiasedness holds only unconditionally before data are observed; conditioning on statistical significance truncates the sampling distribution and inflates estimated magnitudes (the winner's curse), with relative magnitude bias proven to be a strictly decreasing function of statistical power unless appropriate shrinkage is applied.
- **PROOF:** The Significance Filter, the Winner's Curse and the Need to Shrink — mathematical proof that conditioning on significance induces positive relative magnitude bias that increases as statistical power decreases ([source](http://arxiv.org/abs/2009.09440v1))

### `GAME-072` — post_selection_ci_undercoverage (`PRIMARY`)
- **DON'T:** DO NOT use standard unadjusted frequentist confidence intervals for parameters selected via a significance filter when statistical power is below 50%.
- **WHEN:** Whenever constructing or relying on nominal frequentist confidence intervals after filtering results for statistical significance in tests with less than 50% statistical power.
- **WHY:** Frequentist coverage guarantees apply only before the data are observed; once an estimate is conditioned on passing a significance threshold, the post-selection conditional distribution shifts away from nominal coverage and is mathematically proven to cause the usual confidence interval to undercover whenever power is under 50%.
- **PROOF:** The Significance Filter, the Winner's Curse and the Need to Shrink — theorem proving the usual frequentist confidence interval undercovers when statistical power is less than 50% ([source](http://arxiv.org/abs/2009.09440v1))

### `GAME-073` — empirical_winner_selection_bias (`PRIMARY`)
- **DON'T:** NEVER treat the raw observed performance or standard uncertainty intervals of the empirically top-ranked candidate as valid population inference.
- **WHEN:** When selecting the best-performing treatment, demographic subgroup, policy, ML model, top-k set, or near-winner based on empirical performance across competing alternatives.
- **WHY:** Selecting the empirical winner (or top-k candidates) conditions on the maximum of noisy estimators across competing alternatives with potentially arbitrary dependencies, biasing the observed winner's performance upward via selection bias and rendering standard uncertainty measures invalid without a selection-adaptive method such as the zoom correction.
- **PROOF:** A Flexible Defense Against the Winner's Curse — establishes that cherry-picking the empirical winner biases observed performance upward and invalidates standard uncertainty measures across parametric/nonparametric settings and arbitrarily dependent candidates ([source](http://arxiv.org/abs/2411.18569v1))

### `GAME-074` — bankruptcy_sale_appeal (`PRIMARY`)
- **DON'T:** NEVER appeal a Chapter 11 bankruptcy court asset sale order without first obtaining a stay pending appeal.
- **WHEN:** When contesting a bankruptcy court-approved sale of estate property under 11 U.S.C. § 363 to a good-faith purchaser.
- **WHY:** Under 11 U.S.C. § 363(m), appellate review of a court-approved estate sale is statutorily barred whenever the purchaser acted in good faith and no party obtained a stay pending appeal, causing the appeal to be dismissed as statutorily moot regardless of underlying merits.
- **PROOF:** Pradeep Rai v. Derek Henderson (In re VCR I, L.L.C.), No. 19-60163 (5th Cir. Dec. 19, 2019), citing In re Sneed Shipbuilding, Inc., 916 F.3d 405, 409-10 (5th Cir. 2019). ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `GAME-075` — antitrust_pleading_restraint (`PRIMARY`)
- **DON'T:** DO NOT plead a municipal or subcontractor exclusivity contract as sufficient Sherman Act § 1 proof without alleging an unreasonable restraint on trade.
- **WHEN:** When challenging a municipal-subcontractor self-allocation agreement under 15 U.S.C. § 1 in federal civil litigation.
- **WHY:** Merely asserting that an allocation contract provides direct evidence of an agreement to restrain trade fails to state a claim upon which relief can be granted if the complaint fails to plead facts establishing that the restraint on trade is unreasonable.
- **PROOF:** Always Towing & Recovery, Inc. v. City of Milwaukee, No. 20-3261 (7th Cir. June 24, 2021) (affirming dismissal of Sherman Act § 1 claims over towing and abandoned-vehicle scrap metal allocation with Miller Compressing Co.). ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `GAME-076` — double_jeopardy_bid_rigging (`PRIMARY`)
- **DON'T:** NEVER assume a prior trial for bid-rigging shields conspirators from subsequent Sherman Act § 1 indictments on different projects.
- **WHEN:** When contractors face sequential federal antitrust prosecutions for rigging bids across distinct construction projects or facilities.
- **WHY:** Double jeopardy does not bar a subsequent 15 U.S.C. § 1 prosecution when the government establishes that the later-charged project bid-rigging constitutes a separate conspiracy rather than part of the previously tried conspiracy.
- **PROOF:** In re Grand Jury Proceedings, 797 F.2d 1377 (6th Cir. July 31, 1986) (affirming denial of double jeopardy dismissal for Lord Electric Co. on Spurlock Generating Station Unit II); United States v. Sargent Electric Co., 785 F.2d 1123 (3d Cir. Apr. 18, 1986) (reversing double jeopardy dismissal). ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `GAME-077` — bid_rigging_mail_fraud_stacking (`PRIMARY`)
- **DON'T:** DO NOT treat federal bid-rigging exposure as limited to Sherman Act § 1 counts when rigged bids or communications use the mail.
- **WHEN:** When competitors coordinate pre-bid pricing or allocation agreements on commercial or utility construction solicitations.
- **WHY:** Bid-rigging schemes routinely trigger stacked felony indictments for federal mail fraud under 18 U.S.C. § 1341 alongside Sherman Act § 1 counts, multiplying criminal exposure beyond antitrust-only defenses.
- **PROOF:** In re Grand Jury Proceedings, 797 F.2d 1377 (6th Cir. July 31, 1986) (indicting Lord Electric Co., Wente Construction Co., and executives under both 15 U.S.C. § 1 and two counts of 18 U.S.C. § 1341 for rigging bids on Spurlock Generating Station Unit II). ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `GAME-078` — cartel_dissolution_mootness (`PRIMARY`)
- **DON'T:** NEVER assume dissolving a trade or export association after an antitrust suit is filed will moot civil Sherman Act § 1 enforcement.
- **WHEN:** When an export association and its producer members are co-defendants in an ongoing civil antitrust suit and a regulatory shift blocks future association bidding.
- **WHY:** Neither an agency procurement rule barring the association from bidding nor the association's subsequent self-dissolution moots the litigation when the dissolved association is not the sole defendant and individual member firms remain subject to liability.
- **PROOF:** United States v. Concentrated Phosphate Export Assn., Inc. (U.S. Nov. 25, 1968) (rejecting mootness defense despite Jan. 1, 1967 AID procurement ban and Dec. 28, 1967 association dissolution because member fertilizer producers remained co-defendants). ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `GAME-079` — price_benchmark_antitrust_proof (`PRIMARY`)
- **DON'T:** DO NOT rely on parallel market dependence on a daily price-reporting publication alone to survive summary judgment on price-fixing claims.
- **WHEN:** When commodity sellers bring Sherman Act §§ 1 and 2 claims alleging downstream buyers and a price publisher depressed input prices.
- **WHY:** Absent unresolved material questions of fact proving an unlawful vertical or horizontal conspiracy to fix or depress prices, claims centered on a published daily benchmark index (such as the Yellow Sheet) fail at summary judgment.
- **PROOF:** Meat Price Investigators Ass'n v. Iowa Beef Processors, Inc. (5th Cir. Aug. 1, 1990) (affirming summary judgment for IBP, Excel Corp., and National Provisioner's "Yellow Sheet" on fed-cattle sellers' Sherman Act §§ 1 and 2 claims). ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `GAME-080` — bid_rigging_damages_proof (`PRIMARY`)
- **DON'T:** DO NOT bring civil bid-rigging, RICO, or fraud claims against bidding contractors unless you can prove actual economic damage from the contract.
- **WHEN:** When a project owner awards a solicited contract and sues competing bidders under Sherman Act § 1, state antitrust law, RICO (18 U.S.C. § 1961), and fraud.
- **WHY:** Even when price-fixing among bidders is alleged, inability to establish concrete economic damage arising from the awarded contract entitles the defendant contractors to summary judgment across federal antitrust, state antitrust, RICO, and fraud claims.
- **PROOF:** Kaiser Cement Corp. v. Fischbach and Moore, Inc., 793 F.2d 1100 (9th Cir. July 8, 1986) (affirming summary judgment for Fischbach and Howard P. Foley Co. because Kaiser could not establish any damage on its Permanente cement plant electrical contract). ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `GAME-081` — bankruptcy_stay_jurisdiction (`PRIMARY`)
- **DON'T:** NEVER assume a pending appeal of an earlier bankruptcy court ruling strips the bankruptcy court of jurisdiction to lift the automatic stay.
- **WHEN:** When one creditor opposes another creditor's motion for relief from the 11 U.S.C. § 362(a) automatic stay while a prior bankruptcy appeal is pending.
- **WHY:** Appellate courts reject the theory that a pending prior appeal divests the bankruptcy court of jurisdiction to adjudicate and grant a subsequent stay-relief order under 11 U.S.C. § 362(a), leaving the opposing creditor exposed to stay termination.
- **PROOF:** Mission Product Holdings, Inc. v. Schleicher & Stebbins Hotels, L.L.C. (In re Old Cold, LLC), No. 19-9004 (1st Cir. Oct. 1, 2020) (rejecting Mission's argument that its pending prior appeal deprived the bankruptcy court of jurisdiction to grant § 362(a) stay relief). ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `GAME-082` — bankruptcy_stay_appeal_mootness (`PRIMARY`)
- **DON'T:** NEVER assume disbursing all remaining bankruptcy estate assets to a creditor automatically moots an opponent's appeal of a stay-relief order.
- **WHEN:** When a creditor obtains relief from the 11 U.S.C. § 362(a) automatic stay and receives disbursement of all remaining estate assets before an appeal is resolved.
- **WHY:** Full disbursement of remaining estate assets to the prevailing creditor does not automatically render an opponent's appeal of the underlying § 362(a) stay-relief order moot, leaving the disbursement recipient exposed to ongoing appellate review.
- **PROOF:** Mission Product Holdings, Inc. v. Schleicher & Stebbins Hotels, L.L.C. (In re Old Cold, LLC), No. 19-9004 (1st Cir. Oct. 1, 2020) (rejecting S & S's argument that debtor's disbursement of all remaining estate assets mooted Mission's challenge to the stay-relief order). ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `GAME-083` — collateral_possession_debt_satisfaction (`PRIMARY`)
- **DON'T:** DO NOT assume a mortgagee's entry into possession of mortgaged collateral without foreclosure satisfies the debt or forces a value credit.
- **WHEN:** When a debtor argues that a creditor's pre-foreclosure possession of mortgaged real estate satisfies the underlying bond.
- **WHY:** A mortgagee may enter and continue in possession of mortgaged premises until the debt is satisfied; mere entry into possession without foreclosure does not extinguish the bond or subject the mortgagee to account for the property's full value.
- **PROOF:** Sabin v. Stickney (Vt. Jan. 15, 1837) (rejecting defendant's contention that plaintiff's entry into possession of New York mortgaged premises without foreclosure paid the bond or required accounting for its value). ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `GAME-084` — power_of_sale_credit_bid (`PRIMARY`)
- **DON'T:** DO NOT treat a creditor's purchase of collateral at a statutory power-of-sale auction as a strict foreclosure capping recovery at property value.
- **WHEN:** When a creditor exercises a statutory power of sale on mortgaged collateral and purchases the property itself.
- **WHY:** A statutory power-of-sale purchase by the mortgagee passes title freed from the equity of redemption without functioning as a strict foreclosure, so the creditor cannot be held accountable for more than the sale price unless treated as a trustee.
- **PROOF:** Sabin v. Stickney (Vt. Jan. 15, 1837) (holding that under New York statutory power-of-sale proceedings, a mortgagee-purchaser is not accountable beyond the sale price unless treated as a trustee). ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `GAME-085` — oligopoly_collusion_inference (`PRIMARY`)
- **DON'T:** DO NOT infer a cartel agreement in an oligopoly solely from competitors reacting unilaterally to each other's price moves.
- **WHEN:** When evaluating parallel or reactive pricing behavior among oligopolistic sellers (e.g., urethane chemical suppliers) under Sherman Act collusion claims.
- **WHY:** In oligopoly competition, sellers responding unilaterally to actual or anticipated competitor actions constitute non-cooperative interdependent behavior rather than an explicit cartel; courts admit economic expert testimony rejecting a cartel inference unless conduct cannot be explained without agreement.
- **PROOF:** In re Urethane Antitrust Litigation (D.N.J. Jan. 14, 2016), denying plaintiffs' motion in limine to exclude Dr. Kenneth G. Elzinga's non-cooperative interdependence framework. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `GAME-086` — auction_credit_settlement (`PRIMARY`)
- **DON'T:** NEVER structure multi-license auction credit settlements using promissory notes signed solely by bidding subsidiaries without constructive-fraudulent-transfer safeguards.
- **WHEN:** When an auctioneer awards high-value spectrum or regulatory licenses on deferred credit terms to special-purpose subsidiary bidders.
- **WHY:** In Chapter 11 reorganization, the subsidiary debtors can challenge the subsidiary-signed promissory notes as constructive fraudulent transfers under 11 U.S.C. § 548, avoiding nearly the entire auction debt ($894 million of a $954 million obligation) while retaining the auctioned licenses.
- **PROOF:** In re GWI PCS 1 Inc., 230 F.3d 788 (5th Cir. 2000), affirming a reorganization plan that avoided ~$894M of GWI PCS subsidiaries' $954M FCC spectrum-auction notes under 11 U.S.C. § 548 while debtors retained the 14 licenses. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `GAME-087` — customer_allocation_proof (`PRIMARY`)
- **DON'T:** DO NOT rely on market-wide allocation allegations or evidence against rival defendants to survive summary judgment against a specific alleged co-conspirator.
- **WHEN:** When prosecuting a multi-defendant Sherman Act § 1 customer-allocation conspiracy claim against competing buyers or suppliers (e.g., fat and bone rendering firms).
- **WHY:** Under Monsanto Co. v. Spray-Rite Serv. Corp., 465 U.S. 752, 764 (1984), a defendant wins summary judgment even while co-defendants proceed to trial unless the plaintiff's evidence specifically tends to exclude the possibility that that individual defendant acted independently.
- **PROOF:** Petruzzi's IGA Supermarkets, Inc. v. Darling-Delaware Co. (3d Cir. July 13, 1993), affirming summary judgment for The Standard Tallow Corp. under Monsanto even while reversing summary judgment for Darling-Delaware and Moyer Packing. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `GAME-095` — signaling_refinement_existence (`PRIMARY`)
- **DON'T:** NEVER require Perfect Sequential Equilibrium existence as a universal selection rule across general signaling games.
- **WHEN:** Selecting equilibrium refinements in finite or asymmetric-information signaling games such as patent licensing negotiations.
- **WHY:** Although Perfect Sequential Equilibrium ("never a weak best response") filters more aggressively than Divine Equilibrium, Grossman & Perry (1986) and Beggs (1992) prove by counterexample that PSE can fail to exist entirely, whereas Divine Equilibrium is guaranteed to exist in every signaling game (Banks & Sobel 1987, Theorem 2).
- **PROOF:** Grossman and Perry (1986, J. Economic Theory 39(1):97-119, Section 4 non-existence counterexample) and Beggs (1992, Int. J. Industrial Organization 10(2):171-191, patent licensing under asymmetric information) vs. Banks and Sobel (1987, Econometrica, Theorem 2). ([source](https://economics.stackexchange.com/questions/145/when-does-the-divine-equilibrium-refinement-coincide-with-that-of-perfect-sequen))

### `GAME-099` — equilibrium_perturbation_proofs (`PRIMARY`)
- **DON'T:** NEVER construct a profitable consumer-attracting deviation at the exact tangent slope h = f'(n*theta_hat) when utility f is strictly concave.
- **WHEN:** Proving Nash equilibrium characterization f'(n*theta*) = alpha via marginal price-attribute package deviations (p + h*Delta_theta, theta_hat + Delta_theta) under increasing strictly concave f.
- **WHY:** By strict concavity of f, f(theta_hat' + (n-1)*theta_hat) - f(n*theta_hat) < f'(n*theta_hat)*Delta_theta for any nonzero Delta_theta, so pricing at the boundary slope f'(n*theta_hat) strictly lowers consumer utility regardless of deviation sign; h must lie strictly inside the open interval between alpha and f'(n*theta_hat) with small matching-sign Delta_theta.
- **PROOF:** Proof error in Appendix A, Proposition 1 of Besley and Ghatak (2007), where (p + f'(n*theta_hat)*Delta_theta, theta_hat + Delta_theta) fails consumer strict preference for strictly concave f. ([source](https://economics.stackexchange.com/questions/27695/nash-equilibrium-mistake-in-proof-of-paper))

### `GAME-102` — receiver_randomization_dominance (`PRIMARY`)
- **DON'T:** NEVER prescribe mixed-strategy randomization for a risk-neutral receiver in a continuous-action signaling game against strictly risk-averse senders expecting higher payoff.
- **WHEN:** Solving for receiver-optimal sequential equilibria when senders have strictly concave increasing utility u(a), the receiver has linearly decreasing utility in a, and action space A on the positive real line is continuous.
- **WHY:** By sender risk aversion (Jensen's inequality), the certainty-equivalent action a'''' yielding the same expected sender utility as randomizing over a' and a'' lies strictly below the expected action a'''; shifting all probability mass onto deterministic a'''' preserves sender incentives while strictly increasing the risk-neutral receiver's payoff.
- **PROOF:** Sequential-equilibrium contradiction showing any mixed response (sigma_R^m(a') > 0, sigma_R^m(a'') > 0) is strictly dominated for a risk-neutral receiver by pure action a'''' < a''' preserving sender expected utility u(a''''). ([source](https://economics.stackexchange.com/questions/326/when-should-a-receiver-randomize-across-actions-in-a-signaling-game))

### `GAME-103` — distressed_debt_trade_confirmation (`PRIMARY`)
- **DON'T:** NEVER execute an LSTA distressed trade confirmation "subject to credit documentation" before verifying the obligor SPV is not dissolved
- **WHEN:** When orally agreeing to buy distressed loan interests (e.g., Enron-linked SPV debt) and confirming under LSTA standard non-reliance terms
- **WHY:** LSTA standard terms require each party to represent it independently ascertained the obligor's condition regardless of information held by the counterparty, while making the trade "subject to credit documentation" ties closing to loan docs; discovering the obligor SPV (Choctaw Investors B.V.) was dissolved only after doc delivery stalls negotiations, defeats summary judgment on the trade, and exposes secondary claims to dismissal.
- **PROOF:** Credit Suisse First Boston v. Utrecht-America Finance Co. (N.Y. Sup. Ct., App. Div. reversing Feb. 3, 2010 order of Bransten, J.) — buyer's summary judgment denied and second and fourth causes of action dismissed after discovering post-confirmation that Enron SPV Choctaw Investors B.V. had been dissolved. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `GAME-104` — commitment_letter_binding_clauses (`PRIMARY`)
- **DON'T:** NEVER sign a loan commitment letter stating acceptance "shall become a binding agreement" while assuming open terms allow walking away
- **WHEN:** When sophisticated business entities advised by counsel execute a preliminary financing commitment letter leaving some terms to later negotiation
- **WHY:** Under S.D.N.Y. precedent, express operative language declaring that receipt of an accepted counterpart creates a binding agreement to lend and borrow binds both parties even though terms are only partially stated for subsequent elaboration, and courts treat claims by counselled, equally knowledgeable entities that they misunderstood the binding clause as implausible.
- **PROOF:** Teachers Insurance & Annuity Ass'n v. Coaxial Communications of Central Ohio, Inc., 799 F. Supp. 16 (S.D.N.Y. 1992) — $55,000,000 commitment letter held binding on both parties despite terms only partially set forth for later negotiation. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `GAME-105` — board_approval_condition_precedent (`PRIMARY`)
- **DON'T:** NEVER treat a principal's handshake or LOI as a binding deal when the agenda or LOI requires "Board approval of all parties"
- **WHEN:** When negotiating a corporate franchise, equity participation, or M&A structure via meeting agendas, letters of intent, and executive handshakes
- **WHY:** Express language in a circulated agenda or LOI stating that terms are formulated "for Board approval of all parties"—especially when paired with a board resolution withholding authority from the counterparty's president to commit the corporation—negates contractual intent as a matter of law, resulting in summary judgment that no contract was formed despite a handshake.
- **PROOF:** Rennick v. O.P.T.I.O.N. Care, Inc. (9th Cir., Kleinfeld, J.) — summary judgment affirmed holding no contract formed from July 3, 1990 handshake and LOI where circulated agenda required "Board approval of all parties" and board had restricted president's authority. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `GAME-106` — preliminary_memo_promissory_estoppel (`PRIMARY`)
- **DON'T:** NEVER assume defeating a preliminary deal memo as an unenforceable "agreement to agree" shields you from promissory estoppel breakup liability
- **WHEN:** When walking away from a signed preliminary acquisition or joint-venture memorandum after the prospective buyer has relied on the deal framework
- **WHY:** Even when a court grants summary judgment dismissing a breach-of-contract claim because the preliminary memorandum is merely an unenforceable "agreement to agree," the spurned counterparty's separate promissory estoppel claim survives summary judgment if reliance was induced, exposing the exiting party to remand and trial liability.
- **PROOF:** Arcadian Phosphates, Inc. v. Arcadian Corp., 884 F.2d 69 (2d Cir. 1989) — Second Circuit affirmed summary judgment for seller on breach of contract over the fertilizer-business sale memorandum, but reversed and remanded summary judgment on promissory estoppel. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `GAME-107` — loi_exclusivity_carveout_trap (`PRIMARY`)
- **DON'T:** NEVER place a nonsolicitation or exclusivity clause inside a "non-binding" LOI assuming a general non-binding clause elsewhere voids it
- **WHEN:** When drafting a real-estate or asset-acquisition letter of intent that bars soliciting competing offers while disclaiming a final sale obligation
- **WHY:** Courts can treat a specific interim promise to refrain from soliciting or accepting other offers for a defined period as an enforceable obligation even though another clause in the LOI states that only a fully executed purchase and sale agreement creates binding obligations, exposing a seller who shops the property to breach litigation and claims for consequential damages such as increased tax liability.
- **PROOF:** Logan v. D.W. Sivers Co., 343 Or. 339, 169 P.3d 1255 (2007) — Oregon Court of Appeals held LOI nonsolicitation clause enforceable despite non-binding disclaimer elsewhere and allowed jury consideration of plaintiff's increased tax liability; Oregon Supreme Court affirmed in part and reversed in part. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `GAME-108` — overdetailed_loi_enforceability_risk (`PRIMARY`)
- **DON'T:** NEVER draft a 12-page detailed LOI with an express covenant of good faith in Illinois-law deals unless you accept contract-binding risk
- **WHEN:** When negotiating real estate or commercial acquisitions under Illinois law using comprehensive pre-formal-contract letters of intent
- **WHY:** Illinois precedent sends mixed signals and holds preliminary letters enforceable in contract whenever the ultimate contract will be substantially based on the letter's terms and intent to be bound is shown (Weil, Freiburg & Thomas, P.C. v. Sara Lee Corp.); packing exhaustive terms and an express good-faith covenant into a multi-page LOI immediately raises red flags and invites surviving breach-of-contract and good-faith counts.
- **PROOF:** Berco Investments, Inc. v. Earle M. Jorgensen Co., 861 F. Supp. 705 (N.D. Ill. 1994) — 12-plus single-spaced page LOI with an express good-faith covenant triggered contract and good-faith claims under Illinois's mixed preliminary-agreement precedent (Weil, Freiburg & Thomas, P.C. v. Sara Lee Corp.). ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `GAME-109` — oral_good_faith_negotiation_duty (`PRIMARY`)
- **DON'T:** NEVER assume unresolved material terms in an oral deal shield you from damages for breaking off negotiations toward a written contract
- **WHEN:** When negotiating a complex project (e.g., building construction) orally without yet achieving a meeting of the minds on all material terms
- **WHY:** Even if unresolved material terms prevent finding an enforceable final construction contract, an appellate court can sustain a damages judgment by recharacterizing the parties' oral agreement and conduct as an enforceable oral preliminary commitment to negotiate in good faith toward a written contract.
- **PROOF:** United House of Prayer for All People v. Therrien Waddell, Inc., No. 13-CV-912 (D.C. Mar. 26, 2015) — D.C. Court of Appeals upheld damages judgment despite appellant's argument of no meeting of the minds on several material terms, concluding the parties formed a binding oral preliminary commitment to negotiate in good faith toward a written agreement. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `GAME-110` — nonwaiver_settlement_clawback_risk (`PRIMARY`)
- **DON'T:** NEVER rely on a settlement contribution funded under a "Partial Funding and Non-Waiver Agreement" as final when insurer notice was delayed
- **WHEN:** When co-funding an underlying tort settlement alongside liability insurers that preserve coverage defenses via a non-waiver agreement
- **WHY:** A Partial Funding and Non-Waiver Agreement preserves the insurer's late-notice defense after the underlying claimant is paid; if notice is adjudicated late as a matter of law, the insurer can obtain summary judgment both denying policy liability and prevailing on a counterclaim to claw back its entire settlement contribution.
- **PROOF:** Sybron Transition Corp. v. Security Insurance Co. of Hartford, 107 F.3d 1250 (7th Cir. 1997) — Hartford contributed $500,000 toward a $1.3M mesothelioma settlement under a Partial Funding and Non-Waiver Agreement, then won summary judgment denying coverage for late notice and recouping its $500,000 contribution. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `GAME-111` — multi_insurer_notice_sequencing (`PRIMARY`)
- **DON'T:** DO NOT notify only one historical carrier upon suit and delay notifying co-insurers on overlapping exposure years until the defending insurer asks
- **WHEN:** When defending long-tail claims spanning multiple policy periods across several primary or excess liability insurers
- **WHY:** Deferring notice to a co-insurer while another carrier manages the defense—here waiting from August 1989 until May 1991 at the defending carrier's request—causes notice to be held late as a matter of law, forfeiting coverage for the deferred carrier's policy years and enabling settlement clawback.
- **PROOF:** Sybron Transition Corp. v. Security Insurance Co. of Hartford, 107 F.3d 1250 (7th Cir. 1997) — Sybron notified Security in August 1989 but delayed notifying Hartford until May 1991 at Security's request; Seventh Circuit affirmed summary judgment that notice to Hartford was late as a matter of law. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `GAME-112` — rival_bidder_loi_interference (`PRIMARY`)
- **DON'T:** NEVER assume an LOI with a distressed seller gives you viable interference, G.L. c. 93A, or constructive-trust leverage over a rival buyer
- **WHEN:** When competing to acquire assets from a financially distressed seller under creditor pressure (e.g., FDIC debt workout) after signing an LOI
- **WHY:** When a distressed seller pivots and sells its assets to a competing acquirer despite an earlier LOI, Massachusetts courts can dispose of tortious-interference, statutory unfair-competition (G.L. c. 93A), and constructive-trust claims against the winning rival buyer on summary judgment, leaving the jilted LOI signer without third-party recovery.
- **PROOF:** Hunneman Real Estate Corp. v. Norwood Realty, Inc. (Mass. App. Ct., Jacobs, J.) — after FDIC-pressured seller signed Jan. 5, 1995 LOI with Hunneman and later sold assets to Carlson/Meredith, summary judgment dismissed all G.L. c. 93A, tortious-interference, and constructive-trust claims against the rival acquirers. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `GAME-113` — stipulated_settlement_reasonableness_reversal (`PRIMARY`)
- **DON'T:** NEVER treat a trial court's approval of a plaintiff-insured stipulated settlement as secure merely because the insurer reserved rights and misrepresented limits
- **WHEN:** When negotiating a stipulated settlement with an insured defended under a reservation of rights where the insurer declined policy-limits settlement
- **WHY:** An insurer can intervene to challenge the settlement's reasonableness, and appellate courts can reverse the district court's reasonableness finding and resulting judgment even where the insurer defended under a reservation of rights without filing a declaratory coverage action, declined policy limits, and misrepresented policy limits—prolonging litigation across multiple appeals.
- **PROOF:** Draggin' Y Cattle Co. v. Junkermier, Clark, Campanella, Stevens, P.C. (Mont., Baker, J.) — Montana Supreme Court reversed and remanded the District Court's reasonableness finding on a stipulated settlement on the case's fourth appeal despite New York Marine's reservation of rights, failure to seek declaratory relief, refusal to settle at limits, and misrepresentation of policy limits. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `GAME-114` — incomplete_specs_bid_trap (`PRIMARY`)
- **DON'T:** DO NOT commit to obtaining and submitting binding construction bids for counterparty approval when the counterparty controls and can alter prototype plans without a frozen working-drawing delivery condition precedent.
- **WHEN:** Negotiating build-to-suit leases or development agreements where the builder must source third-party bids using plans furnished and locally modified by the counterparty.
- **WHY:** If the counterparty alters a standard prototype plan (such as a franchise B-76 floor plan) without delivering a complete working set of drawings, the builder cannot generate accurate bids, triggering an execution deadlock and summary judgment litigation over non-performance.
- **PROOF:** Chadd v. Midwest Franchise Corp., 412 N.W.2d 453, 226 Neb. 502 (Neb. 1987) — Chadds executed a lease requiring them to erect a Bonanza restaurant and obtain bids from plans furnished by Midwest, which altered the standard B-76 floor plan while Chadd alleged he was unable to obtain a complete working set of drawings required for an accurate bid. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `GAME-115` — informal_spec_defect_notice (`PRIMARY`)
- **DON'T:** DO NOT rely on repeated informal notifications to counterparty principals about missing architectural drawings to excuse bid delays when the written lease assigns bid submission to you unconditionally.
- **WHEN:** Executing construction-contingent leases where plans originate from a third-party franchisor and are locally altered by the counterparty after signing.
- **WHY:** Without an explicit written condition precedent halting the bid and construction timeline until complete working drawings are delivered and acknowledged, informal complaints to counterparty executives fail to shift contractual risk and expose the builder to summary judgment.
- **PROOF:** Chadd v. Midwest Franchise Corp., 412 N.W.2d 453, 226 Neb. 502 (Neb. 1987) — Chadd notified Midwest principals Larry Miller and Charles Shada on several occasions that he could not obtain a complete working set of drawings for an accurate bid, yet still ended up in a contract dispute decided against him on summary judgment. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `GAME-116` — notice_and_cure_breach_gate (`PRIMARY`)
- **DON'T:** NEVER treat a missed production milestone deadline as an actionable breach when the agreement specifies that non-performance is not a breach until written notice is delivered and a 30-day cure window expires.
- **WHEN:** Managing creative or joint-venture agreements with fixed delivery timelines (such as delivering master recordings within 10 weeks) paired with a formal notice-and-cure clause.
- **WHY:** Under a mandatory notice-and-cure gate, delay beyond the nominal deadline does not legally constitute a breach until formal written notice is received and the cure period lapses uncured; holding back written notice grants the counterparty a free, open-ended extension.
- **PROOF:** St. James Entertainment LLC v. Crofts (Order by District Judge Richard W. Story) — Paragraph 10 required Seals and Crofts to deliver at least 45 minutes of master recordings within 10 weeks of the first recording session, but Paragraph 19 stipulated that failure to perform material obligations is not a breach unless St. James gives Crofts written notice and the failure goes uncorrected for 30 days after receipt. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `GAME-117` — outside_pursuits_carveout_leakage (`PRIMARY`)
- **DON'T:** NEVER grant co-venturers an unqualified right to pursue other business opportunities or competing creative productions in an agreement that relies on their time-sensitive personal deliverables.
- **WHEN:** Structuring LLC or production joint ventures where key talent must deliver core assets (such as re-recorded master tracks) within a tight multi-week production window.
- **WHY:** An unrestricted outside-pursuits clause expressly authorizes partners to allocate time and effort to competing ventures and productions, legally insulating resource diversion and stripping the financing partner of exclusivity leverage when delivery stalls.
- **PROOF:** St. James Entertainment LLC v. Crofts (Order by District Judge Richard W. Story) — Agreement required Seals and Crofts to deliver 45 minutes of master recordings within 10 weeks for SCHR Productions, LLC while expressly entitling each member to pursue other investments, business opportunities, or musical pursuits (including production of other music). ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `GAME-118` — board_seat_vs_binding_authority (`PRIMARY`)
- **DON'T:** NEVER assume a seat on an LLC Board of Managers gives operational veto power when a separate signatory clause vests sole authority to bind the company on commercial contracts in counterparty members.
- **WHEN:** Forming multi-member production or operating LLCs where creative contributors sit on the managing board alongside capital or distribution partners.
- **WHY:** Nominal board control over business affairs is hollowed out if binding-authority clauses restrict third-party contracting (promotion, manufacturing, distribution) exclusively to the counterparty faction, leaving the creative member unable to block or steer downstream deals.
- **PROOF:** St. James Entertainment LLC v. Crofts (Order by District Judge Richard W. Story) — SCHR Productions, LLC affairs were run exclusively by a Board of Managers including Hale, Seals, and Crofts, yet Paragraph 6 stipulated only St. James and Hale had authority to bind the Company on contracts reasonably necessary for promotion, manufacturing, or distribution of the Album. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `GAME-119` — loi_counsel_approval_veto (`PRIMARY`)
- **DON'T:** NEVER treat a Letter of Intent that leaves material deal issues unresolved and conditions a future definitive agreement on counsel approval as a binding obligation to close.
- **WHEN:** Negotiating M&A or stock-purchase Letters of Intent with a fixed window to execute a final definitive agreement subject to approval of counsel for both parties.
- **WHY:** Unresolved material terms combined with an express 'subject to counsel approval' condition prevent mutual assent from forming; once the target execution deadline expires without a signed definitive agreement, sellers have no duty to sell and defeat enforcement on summary judgment.
- **PROOF:** Knight v. Sharif (Circuit Judge Johnson) — April 19, 1986 LOI for GAF stock left several important issues unresolved and provided for a final definitive agreement within 30 days subject to approval of counsel for both parties; after deadlines expired unsigned, Sharif's demand to compel the stock sale failed on summary judgment. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `GAME-120` — conditional_escrow_earnest_money_trap (`PRIMARY`)
- **DON'T:** NEVER rely on placing funds in trust as conditional earnest money under an LOI to lock in a counterparty past the execution deadline when the deposit only converts upon signing a final agreement.
- **WHEN:** Putting up substantial trust funds (such as $250,000 with seller's counsel) under a follow-on LOI where earnest-money status is conditioned on executing a definitive agreement by a drop-dead date.
- **WHY:** Because the deposit only becomes earnest money in the event a final agreement is executed on or before the deadline, failure to execute by that date prevents the condition precedent from occurring, leaving the buyer with zero contractual compulsion over the sellers.
- **PROOF:** Knight v. Sharif (Circuit Judge Johnson) — Under the May 19, 1986 second LOI, Sharif placed ~$250,000 in trust with GAF shareholders' counsel James Knight to become earnest money in the event a final agreement was executed on or before June 20, 1986; when June 20 expired unsigned, Sharif lost his contract enforcement claim on summary judgment. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `GAME-121` — loi_rollover_without_term_closure (`PRIMARY`)
- **DON'T:** NEVER roll an expired LOI into a second short-fuse LOI backed by a conditional trust deposit without first resolving the open material issues that caused the initial deadline to fail.
- **WHEN:** Re-negotiating a lapsed preliminary acquisition LOI after missing the initial 30-day target date for a definitive agreement while key stock-sale terms remain open.
- **WHY:** Extending the calendar deadline and posting conditional trust funds without closing the unresolved issues merely reproduces the original deadlock under a second drop-dead clock, immobilizing buyer capital while preserving the sellers' walk-away option.
- **PROOF:** Knight v. Sharif (Circuit Judge Johnson) — After missing the May 19, 1986 30-day deadline on an incomplete April 19 LOI, the parties executed a second LOI on May 19 with a June 20, 1986 deadline and ~$250,000 placed in trust, which likewise expired without a definitive agreement being executed. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `GAME-122` — retaliatory_counsel_interference_claim (`PRIMARY`)
- **DON'T:** NEVER file a tortious-interference-with-contract counterclaim against opposing counsel after an LOI conditioned on counsel approval expires without a definitive agreement.
- **WHEN:** Litigating a failed M&A or stock-purchase LOI where opposing counsel held trust funds or had contract-approval authority and the final agreement deadline lapsed unsigned.
- **WHY:** Tortious interference requires an underlying enforceable contract and wrongful third-party conduct; suing the counterparty's lawyer when no definitive agreement ever existed exposes the claimant to Rule 11 sanctions litigation on top of losing the contract claim.
- **PROOF:** Knight v. Sharif (Circuit Judge Johnson) — After the June 20, 1986 LOI deadline lapsed, Sharif filed a counterclaim against GAF shareholders' counsel James Knight alleging tortious interference with contract; the appellate court affirmed summary judgment on the contract dispute and vacated and remanded in part the denial of Knight's Rule 11 sanctions motion. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `GAME-123` — uncertain_sublease_option_unenforceable (`PRIMARY`)
- **DON'T:** NEVER accept a purchase option inside a sublease without locking down definite essential sale terms, because material uncertainty renders the option void when you attempt to exercise it.
- **WHEN:** Negotiating commercial subleases that include an option for the sublessee to purchase the lessee's interest in the lease and leasehold improvements.
- **WHY:** If the option provision omits or leaves uncertain essential transaction terms, the lessee can simply decline to sell when the sublessee tries to exercise, and courts will affirm dismissal of specific-performance claims for indefiniteness.
- **PROOF:** Alaska Fur Gallery, Inc. v. Tok Hwang, Supreme Court No. S-16132, Opinion No. 7164 (Alaska Mar. 31, 2017) — Sublessee entered into an agreement containing an option to purchase the lessee's interest in the lease and leasehold improvements; when the sublessee attempted to exercise, the lessee declined to sell and the option was held too uncertain to enforce. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `GAME-124` — agreement_to_negotiate_fallback_illusion (`PRIMARY`)
- **DON'T:** DO NOT assume a court will salvage an indefinite purchase option as an enforceable agreement to negotiate in good faith once the counterparty refuses to sell.
- **WHEN:** Relying on an imprecise option clause or preliminary purchase language in a lease or commercial contract as a backstop to force good-faith buyout talks.
- **WHY:** When an option lacks definite terms, the same fatal uncertainty defeats both direct enforcement of the option and any fallback claim that the clause creates a binding agreement to negotiate, leaving the counterparty with an unconstrained walk-away.
- **PROOF:** Alaska Fur Gallery, Inc. v. Tok Hwang, Supreme Court No. S-16132, Opinion No. 7164 (Alaska Mar. 31, 2017) — Superior court held and the Alaska Supreme Court affirmed that the sublessee's purchase option provision was 'too uncertain to enforce either as an option or as an agreement to negotiate.' ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `GAME-165` — salary_history_tax_verification (`PRIMARY`)
- **DON'T:** NEVER fabricate or inflate your previous salary in jurisdictions where employers can inspect tax records (such as outside US at-will employment regimes).
- **WHEN:** When asked about prior earnings during interviews or onboarding in non-US or non-at-will jurisdictions where tax documents expose historical pay.
- **WHY:** Once the employer sees your tax details and catches the interview lie, they gain cause to fire you immediately whenever you displease your boss, forfeiting all the statutory employment protections you would otherwise hold outside at-will regimes.
- **PROOF:** HN veteran rmc in Salary negotiations for techies (2011): warns that lying about prior pay is exposed by tax details in non-US, non-at-will countries, stripping away statutory job protections and allowing immediate dismissal if you ever displease your boss. ([source](https://news.ycombinator.com/item?id=8908301))

### `GAME-001` — agency_theory (`ENCYC`)
- **DON'T:** DO NOT grant unchecked operational discretion to an agent whose interests conflict with the principal's when the agent holds private information about its actions and intentions.
- **WHEN:** Principal-agent delegations where goals diverge and the principal cannot monitor the agent's true effort, actions, or risk intentions.
- **WHY:** The agent exploits the observability gap and principal-borne consequences to take riskier or self-serving actions that maximize the agent's utility while imposing uncompensated risk and losses on the principal.
- **PROOF:** Agency theory shows that under asymmetric information and conflicting interests, an agent who knows more than the principal about its actions or intentions has a systematic incentive to act too riskily relative to the principal's interests. ([source](https://en.wikipedia.org/wiki/Moral_hazard))

### `GAME-008` — asymmetric_signaling (`ENCYC`)
- **DON'T:** NEVER treat a cheap or uniformly affordable signal as credible evidence of unobservable quality under incomplete information.
- **WHEN:** Communication and decision-making under incomplete information where high- and low-quality signalers compete to influence a receiver's choice.
- **WHY:** Signals are informative only when they are differentially costly—highly expensive for low-quality signalers to produce or imitate and cheaper for high-quality ones; non-differential signals can be cheaply mimicked by low-quality types, destroying informational credibility.
- **PROOF:** Economic signaling theory demonstrates that signals only carry credible information when production, maintenance, or false-signaling costs are differentially prohibitive for low-quality signalers. ([source](https://en.wikipedia.org/wiki/Signalling_%28economics%29))

### `GAME-011` — common_pool_resources (`ENCYC`)
- **DON'T:** DO NOT leave a shared, rivalrous resource open to unrestricted individual extraction expecting voluntary restraint to prevent depletion.
- **WHEN:** Shared resource regimes where each extraction unit yields direct private benefit to the user while its depletion cost is spread across the entire community.
- **WHY:** Because each actor captures the full upside of marginal overuse while paying only a small fraction of the communal cost, over-exploitation is individually rational for every participant, inevitably degrading or exhausting the shared resource.
- **PROOF:** Garrett Hardin's 1968 tragedy of the commons analysis (tracing back to Aristotle) establishes that unconstrained shared-cost access makes individual overuse rational and depletes the commons unless replaced by 'mutual coercion, mutually agreed upon.' ([source](https://en.wikipedia.org/wiki/Tragedy_of_the_commons))

### `GAME-012` — congestion_games (`ENCYC`)
- **DON'T:** NEVER deploy an identical deterministic decision rule across symmetric agents competing for a capacity-constrained resource without communication.
- **WHEN:** Simultaneous binary attendance choices by a fixed population without visibility into others' choices, where utility turns negative above a crowding threshold (e.g., 60% attendance).
- **WHY:** Any shared deterministic pure strategy is mathematically self-defeating: if it predicts under-capacity, every agent attends and causes overcrowding; if it predicts overcrowding, nobody attends and everyone misses the utility. Only probabilistic mixed strategies sustain equilibrium.
- **PROOF:** Analysis of the single-stage El Farol Bar problem proves every symmetric deterministic pure strategy fails at the 60% crowding threshold, whereas a unique symmetric mixed-strategy Nash equilibrium exists. ([source](https://en.wikipedia.org/wiki/El_Farol_Bar_problem))

### `GAME-013` — contract_theory (`ENCYC`)
- **DON'T:** DO NOT make noncontractible, relationship-specific upfront investments before locking down optimal transaction terms (quality, quantity, delivery) with a counterparty.
- **WHEN:** Incomplete-contract settings where upfront assets must be tailored to a specific partner before exact quality specs, delivery schedules, or quantities can be contracted with certainty.
- **WHY:** Once the irreversible relationship-specific commitment is made, your outside options drop and the counterparty acquires ex-post bargaining leverage to expropriate the surplus created by your investment.
- **PROOF:** Incomplete-contract theory establishes that once party A commits to a relationship-specific investment before optimal specifications can be determined, party B gains bargaining power and can 'hold up' party A for the value of that commitment. ([source](https://en.wikipedia.org/wiki/Hold-up_problem))

### `GAME-014` — contract_theory (`ENCYC`)
- **DON'T:** DO NOT expect partners to invest efficiently in relationship-specific cooperation when incomplete contracts leave future transaction terms open to ex-post hold-up.
- **WHEN:** Joint production or supply relationships requiring pre-transaction relationship-specific investments under uncertain future operational parameters.
- **WHY:** Because rational investors foresee that a partner can hold them up after commitments are sunk and cannot guarantee a return on their investment, they withhold capital and cooperate below the efficient level.
- **PROOF:** Hold-up theory proves that parties refrain from optimal cooperation and underinvest in relation-specific capital because they cannot guarantee themselves protection against ex-post hold-up, generating severe economic cost. ([source](https://en.wikipedia.org/wiki/Hold-up_problem))

### `GAME-015` — cooperation_dilemmas (`ENCYC`)
- **DON'T:** NEVER rely on voluntary mutual cooperation in a single-round interaction where unilateral defection strictly outperforms mutual cooperation.
- **WHEN:** A one-shot interaction between two rational agents with no future rounds, where defecting yields a higher individual payoff than cooperating regardless of the partner's move, even though mutual cooperation beats mutual defection.
- **WHY:** Because defection is individually rational for each agent in isolation, both agents choose defection and lock in a mutually inferior payoff instead of capturing the shared surplus of cooperation.
- **PROOF:** Merrill Flood and Melvin Dresher's 1950 RAND Prisoner's Dilemma formulation (named by Albert W. Tucker) establishes that single-round individual rationality drives both agents to defect despite mutual cooperation offering a higher payoff to both. ([source](https://en.wikipedia.org/wiki/Prisoner%27s_dilemma))

### `GAME-016` — cooperation_dilemmas (`ENCYC`)
- **DON'T:** DO NOT extrapolate single-round Prisoner's Dilemma defection strategies to repeated interactions, or assume iterated cooperation norms survive once play becomes one-off.
- **WHEN:** Strategic interactions transitioning between multi-round repeated play with the same rational partner and isolated single-shot encounters.
- **WHY:** Repeated play alters incentives so rational cooperation can emerge across rounds, whereas collapsing future rounds removes intertemporal discipline and reverts the rational equilibrium to immediate defection.
- **PROOF:** In Flood and Dresher's 100-round RAND experiment, Armen Alchian and John Williams frequently cooperated; John Nash observed that rational behavior in the iterated game differs fundamentally from the single-round version. ([source](https://en.wikipedia.org/wiki/Prisoner%27s_dilemma))

### `GAME-024` — information_asymmetry (`ENCYC`)
- **DON'T:** NEVER price or operate a pooled two-sided market expecting high-quality sellers to participate alongside hidden low-quality sellers without quality verification.
- **WHEN:** Markets with one-sided information asymmetry where sellers know product quality (e.g., hidden flaws in used cars) and buyers cannot observe or confirm quality prior to purchase.
- **WHY:** Because buyers cannot verify quality, their willingness to pay drops to a discounted pooled price reflecting the risk of buying a lemon; this reduced price falls below high-quality sellers' reservation value, driving high-quality goods out, increasing the share of lemons, and destroying mutually beneficial trades.
- **PROOF:** George Akerlof's "Market for 'Lemons'" model proves that asymmetric quality information drives high-quality used cars out of the market even when high-quality cars are worth more to both buyer and seller than low-quality cars. ([source](https://en.wikipedia.org/wiki/Adverse_selection))

### `GAME-026` — public_goods (`ENCYC`)
- **DON'T:** DO NOT provision non-excludable public goods or shared pools without clearly defined property rights, fees, tolls, or tax enforcement.
- **WHEN:** Non-excludable, non-rivalrous public goods or common-pool resources where non-payers cannot be barred from consumption and property rights are neither defined nor enforced.
- **WHY:** Because users capture full benefits without paying fees, tolls, or taxes, rational self-interest favors free-riding, starving funding for provision and driving resource under-production, overuse, or degradation.
- **PROOF:** Public-goods and free-rider economics show that non-excludable, non-rivalrous goods and poorly defined property rights strip consumers of contribution incentives, leading to under-production, overuse, or degradation. ([source](https://en.wikipedia.org/wiki/Free-rider_problem))

### `GAME-027` — public_goods_free_riding (`ENCYC`)
- **DON'T:** DO NOT design a collective safeguard or public-good trigger that relies on one uncompensated bystander paying a private cost while non-volunteers capture the full benefit.
- **WHEN:** Multi-actor situations where a public good is created only if at least one person pays an arbitrary private sacrifice, non-volunteers benefit freely, and inaction harms everyone.
- **WHY:** Because the sole volunteer receives no differential reward beyond the shared good while paying the full cost, every individual has a greater incentive to freeride than to sacrifice themselves, driving diffusion of responsibility and mutual failure.
- **PROOF:** The Volunteer's Dilemma (illustrated by neighborhood power-outage reporting) shows that independent bystanders face a dominant incentive to freeride rather than bear the sacrifice, leading to the worst outcome for all if no one volunteers. ([source](https://en.wikipedia.org/wiki/Volunteer%27s_dilemma))

### `GAME-028` — public_goods_free_riding (`ENCYC`)
- **DON'T:** DO NOT rely on secret, unmonitored voluntary contributions to fund a shared pool whose multiplied output is distributed equally regardless of individual input.
- **WHEN:** Multi-player pooling where individuals secretly choose how many private tokens to contribute to a common pot whose multiplied sum is shared across all players.
- **WHY:** Because each player's payoff equals their withheld endowment ("private consumption") plus their fraction of the multiplied pool, keeping private tokens retains 100% of private value while still capturing the shared benefit of others' contributions, systematically rewarding free-riding.
- **PROOF:** The experimental Public Goods Game demonstrates structural free-riding whenever private consumption is paired with equal distribution of a multiplied common pool. ([source](https://en.wikipedia.org/wiki/Public_goods_game))

### `GAME-030` — risk_allocation (`ENCYC`)
- **DON'T:** DO NOT shield a counterparty from the downside costs of post-contract risk choices while their behavior remains unobservable to the cost-bearer.
- **WHEN:** Post-transaction financial or insurance contracts under information asymmetry where the risk-taker controls actions or intentions that the cost-bearing party cannot observe.
- **WHY:** Because the risk-taker retains private knowledge and no longer bears the full cost of failure, their incentives shift after the transaction toward taking excessive risk at the expense of the party absorbing the losses.
- **PROOF:** Moral-hazard theory demonstrates that an insured corporation takes on higher risk after a contract takes effect because it knows its insurer will pay the resulting costs. ([source](https://en.wikipedia.org/wiki/Moral_hazard))

### `GAME-031` — security_studies (`ENCYC`)
- **DON'T:** DO NOT unilaterally increase military strength assuming rival states will interpret the buildup as purely defensive.
- **WHEN:** Competitive or anarchic rivalries where adversaries cannot verify each other's true strategic intentions.
- **WHY:** Because rivals cannot tell whether growing military capacity is meant for defense or future offense, your defensive buildup threatens their security, prompting counter-buildups and an escalation spiral that leaves all parties worse off than intended.
- **PROOF:** John H. Herz (1950) and Herbert Butterfield formalized the security dilemma ('spiral model') as a political prisoner's dilemma in which one state's security-increasing measures generate fear, escalation, and undesired conflict among other states. ([source](https://en.wikipedia.org/wiki/Security_dilemma))

### `GAME-032` — security_studies (`ENCYC`)
- **DON'T:** DO NOT field weapons or force postures with indistinguishable offensive/defensive signatures during crises when offense holds a tactical advantage over defense.
- **WHEN:** Geopolitical or military rivalries governed by technologies and geography that favor offensive first strikes and blur offensive versus defensive capabilities.
- **WHY:** When defensive deployments look identical to offensive preparations and striking first yields a decisive edge, rivals cannot afford to wait for proof of benign intent, maximizing preemptive fear and spiral intensity.
- **PROOF:** Security dilemma theory explicitly demonstrates that escalation spirals become particularly intense when (1) offensive and defensive weapons are hard to distinguish and (2) offense has the advantage over defense due to technology or geography. ([source](https://en.wikipedia.org/wiki/Security_dilemma))

### `GAME-033` — sequential_auctions (`ENCYC`)
- **DON'T:** DO NOT enter a low opening bid in a second-loser-pays sequential auction assuming short-term marginal profit calculations will keep total bids bounded.
- **WHEN:** Non-zero-sum sequential bidding contests where the highest bidder wins the prize and the second-highest bidder must also forfeit their bid amount.
- **WHY:** Once outbid, the runner-up faces a guaranteed sunk loss for nothing versus bidding one small increment higher to pursue a positive net return or smaller loss; this asymmetric margin forces rational step-by-step escalation past the prize's actual value.
- **PROOF:** Martin Shubik's dollar auction shows that starting at a 5-cent bid for a $1 bill invites 10-cent and 15-cent counterbids, forcing the trailing bidder to bid 20 cents to convert a 10-cent loss into an 80-cent gain, spiraling short-term rational moves into long-run irrational overbidding. ([source](https://en.wikipedia.org/wiki/Dollar_auction))

### `GAME-034` — social_choice_theory (`ENCYC`)
- **DON'T:** DO NOT design or adopt an ordinal ranked-choice voting or group aggregation rule expecting it to eliminate spoiler effects or satisfy independence of irrelevant alternatives.
- **WHEN:** Group decision-making or elections over three or more alternatives that aggregate individual ordinal preference rankings.
- **WHY:** By Arrow's impossibility theorem, no ordinal-utility rule satisfies independence of irrelevant alternatives, so the group choice between A and B can flip based on the quality or presence of a third unrelated option C, while majority rule can produce non-transitive self-contradictory cycles.
- **PROOF:** Kenneth Arrow's impossibility theorem generalizes Condorcet's voting paradox to prove that no ordinal-utility group decision rule—including majoritarian, oligarchic, collective, or consensus rules—can satisfy independence of irrelevant alternatives or eliminate spoilers. ([source](https://en.wikipedia.org/wiki/Arrow%27s_impossibility_theorem))

### `GAME-035` — social_choice_theory (`ENCYC`)
- **DON'T:** DO NOT select choose-one plurality or instant-runoff voting when low spoiler sensitivity in multi-candidate contests is required.
- **WHEN:** Multi-candidate elections or group rankings where minor third-party alternatives can enter the ballot.
- **WHY:** While no ranked rule eliminates spoilers entirely, plurality-based procedures like choose-one and instant-runoff voting amplify spoiler vulnerability and trigger outcome flips in scenarios where less sensitive rules do not.
- **PROOF:** Social choice results following Arrow's impossibility theorem show that spoiler frequency varies dramatically by rule and that plurality-rule methods like choose-one and instant-runoff voting are highly sensitive to spoilers. ([source](https://en.wikipedia.org/wiki/Arrow%27s_impossibility_theorem))

### `GAME-036` — social_choice_voting (`ENCYC`)
- **DON'T:** NEVER assume majority pairwise voting across three or more options yields a transitive group preference or a stable winner.
- **WHEN:** Group decisions or elections over three or more alternatives aggregated via pairwise majority rule, even when every individual voter holds strictly rational, non-contradictory preferences.
- **WHY:** Aggregating individually rational rankings via majority rule can produce intransitive Condorcet cycles where every choice is defeated by more than half the electorate in favor of another option, creating self-contradictory outcomes and spoiler effects.
- **PROOF:** Marquis de Condorcet's voting paradox demonstrates that rock-paper-scissors preference cycles (A > B, B > C, C > A) emerge under majority rule with three or more alternatives even when every individual voter's preferences are rational and transitive. ([source](https://en.wikipedia.org/wiki/Condorcet_paradox))

### `GAME-037` — strategic_communication (`ENCYC`)
- **DON'T:** NEVER treat costless, non-binding, unverifiable statements ('cheap talk') as credible commitments when sender and receiver incentives diverge.
- **WHEN:** Games or negotiations where messages are free to transmit and receive, impose zero binding constraints on future strategic choices, and cannot be verified by a third party such as a court.
- **WHY:** Because cheap talk neither directly alters payoffs nor enables external enforcement or verification, a sender pays zero penalty for deception and can misrepresent private information with impunity outside pure coordination alignment.
- **PROOF:** Crawford and Sobel's cheap talk framework demonstrates that costless, non-binding, unverifiable messages allow agents to lie with impunity, unlike costly signaling where message cost depends on the state of the world. ([source](https://en.wikipedia.org/wiki/Cheap_talk))

### `GAME-038` — timing_games (`ENCYC`)
- **DON'T:** DO NOT enter a war-of-attrition timing contest or all-pay auction treating endurance costs as recoverable or assuming only the winner pays.
- **WHEN:** Dynamic timing contests or second-price all-pay auctions where competitors wait each other out for a prize of value V while incurring real time-dependent or bid costs.
- **WHY:** Because every participant pays real accumulated costs from elapsed time (or the loser's bid in an all-pay auction) regardless of outcome, losing yields -b and prolonged contests erode even the winner's net payoff to V - b.
- **PROOF:** John Maynard Smith's war of attrition model (with ESS solved by Bishop & Cannings) models the contest as a second-price all-pay auction where a player bidding b receives -b if they lose and V - b if they win. ([source](https://en.wikipedia.org/wiki/War_of_attrition_%28game%29))

### `GAME-039` — trust_and_coordination (`ENCYC`)
- **DON'T:** NEVER commit unilaterally to a high-upside joint venture without assurance of your partner's commitment when the partner holds a safe solo fallback.
- **WHEN:** Simultaneous, unobservable choices between an ambitious cooperative goal that fails completely if attempted alone and a modest, guaranteed unilateral option.
- **WHY:** Hunting the high-value target alone fails completely while the solo fallback yields guaranteed value with less effort and time; uncertainty about the partner's cooperation pits safety against social cooperation and induces retreat to the inferior solo option.
- **PROOF:** In the Stag Hunt (assurance game), two hunters decide independently without communication; because one hunter cannot catch a stag alone, rational players retreat to hunting a hare solo despite its far lower payoff. ([source](https://en.wikipedia.org/wiki/Stag_hunt))

## Tier A — Empirical Failure Modes & Postmortems (38)

### `GAME-088` — signaling_equilibrium_refinement (`PRIMARY`)
- **DON'T:** NEVER treat an arbitrary Perfect Bayesian Equilibrium in a signaling game as credible without filtering off-path beliefs via the Intuitive Criterion.
- **WHEN:** Analyzing or designing asymmetric-information signaling games where pooling equilibria exist in which no sender invests in the signal.
- **WHY:** Perfect Bayesian Equilibrium leaves out-of-equilibrium beliefs unconstrained, letting a zero-signal pooling equilibrium survive via an implausible threat that any costly deviation signals a low-ability type—even when the signal is strictly cheaper for high-ability types and strictly suboptimal for low-ability types to send.
- **PROOF:** Cho and Kreps Intuitive Criterion applied to Spence job-market signaling, which eliminates the zero-education pooling equilibrium sustained by punitive low-ability off-path beliefs. ([source](https://economics.stackexchange.com/questions/225/how-to-intuitively-understand-the-intuitive-criterion))

### `GAME-089` — disclosure_cream_skimming (`PRIMARY`)
- **DON'T:** DO NOT mandate public provider performance report cards in heterogeneous-risk services without shielding high-severity cases from selection.
- **WHEN:** Introducing public quality scorecards or outcome disclosures in healthcare or advisory markets where providers can select which clients to treat.
- **WHY:** Providers maximize visible scorecard metrics by refusing very old or severely ill patients whose baseline mortality risk drags down scores, causing aggregate welfare to fall and severely harming vulnerable patients despite universal information availability.
- **PROOF:** Danove et al. (2003) study of 1990s mandatory bypass-surgery report cards in New York and Pennsylvania reducing welfare by pushing doctors to avoid very old or sick patients. ([source](https://economics.stackexchange.com/questions/34141/what-are-examples-for-the-phenomenon-that-more-or-better-information-makes-eve))

### `GAME-090` — public_information_congestion (`PRIMARY`)
- **DON'T:** NEVER assume broadcasting public real-time road or congestion reports reduces expected travel time in large networks with excess capacity.
- **WHEN:** Deploying public congestion advisories or shared state broadcasts across large-scale routing networks that retain excess capacity.
- **WHY:** Public state signals correlate decentralized agents' routing decisions and drive excessive crowding onto reported uncongested links; as proven in Wiseman and Wiseman (2019) Theorem 3, scaling up any excess-capacity network makes public traffic reports strictly increase average expected travel time.
- **PROOF:** Wiseman and Wiseman (2019), Theorem 3: in a scaled-up version of any traffic environment with excess capacity, public traffic reports increase expected travel time. ([source](https://economics.stackexchange.com/questions/34141/what-are-examples-for-the-phenomenon-that-more-or-better-information-makes-eve))

### `GAME-091` — monitoring_transparency_collusion (`PRIMARY`)
- **DON'T:** DO NOT assume increasing monitoring transparency weakens or harms cartel participants in repeated-game settings.
- **WHEN:** Evaluating monitoring architectures in repeated oligopoly competition, procurement rings, or multi-party coordination mechanisms.
- **WHY:** Under imperfect monitoring, reduced transparency obscures individual deviation signals and dampens private incentives to undercut, allowing cartel participants to sustain collusion more easily and achieve higher payoffs than under sharper monitoring.
- **PROOF:** Sugaya and Wolitzky (2018), Journal of Political Economy analysis of imperfect monitoring in cartels showing less transparency facilitates collusion and raises participant payoffs. ([source](https://economics.stackexchange.com/questions/34141/what-are-examples-for-the-phenomenon-that-more-or-better-information-makes-eve))

### `GAME-092` — common_pool_governance (`PRIMARY`)
- **DON'T:** DO NOT prescribe privatization or top-down regulation solely from a one-shot tragedy-of-the-commons model without auditing user self-governance.
- **WHEN:** Designing governance or property-rights interventions for shared natural or common-pool resources used repeatedly by the same community.
- **WHY:** Garrett Hardin's one-shot depletion model ignores that repeated-game users endogenously create and enforce local rules mitigating overexploitation, while one-size-fits-all privatization and government regulation introduce severe practical governance difficulties.
- **PROOF:** Elinor Ostrom Nobel-winning empirical studies of natural-resource management demonstrating surprisingly well-managed common property reconciled via repeated non-cooperative game theory. ([source](https://economics.stackexchange.com/questions/65/are-there-theories-that-invalidate-the-tragedy-of-the-commons))

### `GAME-093` — mixed_strategy_interpretation (`PRIMARY`)
- **DON'T:** NEVER treat a mixed-strategy Nash equilibrium in a one-shot game as a statistical prediction of play or a valid basis for comparative statics.
- **WHEN:** Interpreting mixed-strategy Nash equilibria in one-shot interactions where agents do not physically deploy randomizing devices.
- **WHY:** When interpreted as opponents' common-knowledge beliefs about player i rather than deliberate randomization, any pure action that best-responds to those beliefs—including actions outside the mixed strategy's support—is equilibrium-consistent, invalidating behavioral predictions, comparative statics, and welfare analysis.
- **PROOF:** Ariel Rubinstein (Section 3 critique of mixed strategies in one-shot games): viewing mixed strategies as opponents' beliefs renders statistical predictions, comparative statics, and welfare analysis meaningless. ([source](https://economics.stackexchange.com/questions/232/explaining-mixed-strategies-for-one-shot-games))

### `GAME-094` — continuous_game_uniqueness (`PRIMARY`)
- **DON'T:** NEVER infer Nash equilibrium uniqueness in an n-player continuous game solely from each player's payoff being concave in their own strategy.
- **WHEN:** Verifying equilibrium uniqueness or single-point convergence in n-player continuous games with bounded strategy sets and own-strategy concave payoffs.
- **WHY:** Own-strategy concavity ensures existence, not uniqueness; uniqueness requires Rosen's Diagonal Strict Concavity—non-negative weights z (not all zero) making the weighted pseudo-gradient strictly monotone across distinct strategy profiles—otherwise multiple Nash equilibria persist.
- **PROOF:** J. B. Rosen (1965), Econometrica 33(3):520-534, establishing Diagonal Strict Concavity (strict monotonicity of weighted pseudo-gradient) as required for n-player concave game uniqueness. ([source](https://economics.stackexchange.com/questions/11217/rosens-diagonal-strict-concavity-condition))

### `GAME-096` — stackelberg_leader_warfare (`PRIMARY`)
- **DON'T:** NEVER commit to an aggressive Stackelberg leader output or capacity strategy without verifying the rival accepts the follower role.
- **WHEN:** Competing in bilateral quantity, capacity, or product-line rivalry where each firm anticipates the rival's contemporaneous reaction when choosing its own strategy.
- **WHY:** When both firms simultaneously believe they are Stackelberg leaders expecting the rival to accommodate high output with small output, both expand aggressively in parallel, driving total industry output far above what either firm projected and ruining expected payoffs.
- **PROOF:** Brander and Eaton (1984), "Product Line Rivalry" (AER), defining the Stackelberg leader-leader equilibrium where global production far exceeds both firms' expectations. ([source](https://economics.stackexchange.com/questions/3340/what-is-the-definition-of-a-stackelberg-leader-leader-equilibrium))

### `GAME-097` — repeated_game_forgetting (`PRIMARY`)
- **DON'T:** DO NOT enforce permanent grim-trigger memory of ancient deviations when attempting to sustain cooperation under noisy monitoring.
- **WHEN:** Structuring long-horizon cartel agreements or repeated cooperation mechanisms with imperfect observability of partner actions.
- **WHY:** Holding indefinite memory of distant-past deviations locks participants into fragile or permanent punishment regimes under noisy observations; Green and Porter (1984) show cartel stability requires forgetting deviations once they fall sufficiently far in the past.
- **PROOF:** Green and Porter (1984) showing cartel members must forget deviations in a sufficiently distant past to sustain cartel cooperation. ([source](https://economics.stackexchange.com/questions/5284/economics-of-forgetting))

### `GAME-098` — reputation_history_expiration (`PRIMARY`)
- **DON'T:** DO NOT publicize an agent's misconduct indefinitely in a reputation or rating system that must incentivize ongoing good behavior.
- **WHEN:** Designing marketplace reputation, credit, or peer-rating mechanisms intended to sustain high-effort compliance over time.
- **WHY:** Indefinite publication of old misconduct permanently degrades tarnished agents' future returns from effort, destroying forward-looking incentives; stopping disclosure of sufficiently old misconduct restores recovery incentives and improves overall rating-system performance.
- **PROOF:** Ekmekciy (2011) demonstrating that a rating system works better when it stops publicizing misconducts once they are old enough. ([source](https://economics.stackexchange.com/questions/5284/economics-of-forgetting))

### `GAME-125` — stakeholder_mapping (`PRIMARY`)
- **DON'T:** DO NOT negotiate as if the transaction is strictly between two isolated individuals, even in personal or consumer deals where only one person is speaking.
- **WHEN:** When negotiating across the table with a single counterparty representative who handles all the talking in a seemingly bilateral deal.
- **WHY:** There is always a hidden team influencing the speaker on the other side, so an apparent agreement with the lone person in the room breaks down afterward when off-table family members, partners, or advisors intervene.
- **PROOF:** Chris Voss (former FBI lead international hostage negotiator) on International Spy Museum's SpyCast, citing a home-sale example where a husband does all the talking but cannot buy the house without later alignment from his wife, father-in-law, or neighbors. ([source](https://www.youtube.com/watch?v=8YiZlXVStsw))

### `GAME-126` — decision_maker_authority (`PRIMARY`)
- **DON'T:** NEVER assume the vocal speaker across the table is the final decision maker or that all deal killers are present at the negotiating table.
- **WHEN:** When a persuasive or talkative counterparty representative appears ready to transact and no dissenting voices are physically in the room.
- **WHY:** Deal killers rarely attend negotiations and the speaker is usually only the most influenced person on their team, leaving unseen veto holders free to overturn whatever terms you closed at the table.
- **PROOF:** Chris Voss on International Spy Museum's SpyCast warning that the speaker is rarely the decision maker (often just the most influenced person on that side) and that deal killers rarely come to the table. ([source](https://www.youtube.com/watch?v=8YiZlXVStsw))

### `GAME-127` — concession_strategy (`PRIMARY`)
- **DON'T:** NEVER split the difference or pursue a 50/50 'fair' middle-ground compromise between competing positions or specifications.
- **WHEN:** When two negotiating parties hold divergent demands and feel social or intuitive pressure to 'meet in the middle' to appear fair.
- **WHY:** Compromising 50/50 instead of finding the proper asymmetric blend destroys functional viability—just as a 50/50 iron-carbon mix cannot form steel—producing an unworkable deal that fails both sides.
- **PROOF:** Chris Voss on International Spy Museum's SpyCast using the steel metallurgy analogy: steel requires 98% iron and 2% carbon, whereas a 'fair' 50/50 split between an iron union and carbon union yields an unusable, unworkable product. ([source](https://www.youtube.com/watch?v=8YiZlXVStsw))

### `GAME-133` — deal_formalization (`PRIMARY`)
- **DON'T:** NEVER treat multi-day informal verbal 'alignment' in a bundled deal as settled agreement on concrete budgets or scope before formalization.
- **WHEN:** When transitioning from days of rapport-heavy informal alignment to formalizing written terms in a multi-part deal (such as investment paired with a service contract).
- **WHY:** Warm verbal alignment often masks unverified assumptions on core numbers; when the contract is formalized, critical line items like the actual marketing budget can diverge drastically from what you believed was agreed.
- **PROOF:** Live case study in Chris Voss's Genius Network Highlights session where a week of seemingly aligned talks on an investment plus agency-of-record marketing contract produced a sharply different actual marketing budget at formalization. ([source](https://www.youtube.com/watch?v=P6ZXv8ES4SE))

### `GAME-136` — vc_institutional_due_diligence (`PRIMARY`)
- **DON'T:** DO NOT expect an investment from a formal VC fund to skip full due diligence regardless of early stage or deal size.
- **WHEN:** When negotiating an investment coming from an institutional venture fund rather than an individual angel investor.
- **WHY:** Fund managers face liability exposure if a backed company implodes after closing without documented diligence, structurally forcing every fund-backed deal through the full diligence process regardless of stage or momentum.
- **PROOF:** Practitioner jacquesm in HN thread "Tell HN: Dealing with VCs, my experience", explaining that anything coming from a fund triggers "the whole show" because managers could be held liable if the company implodes post-deal. ([source](https://news.ycombinator.com/item?id=866299))

### `GAME-137` — angel_investment_due_diligence (`PRIMARY`)
- **DON'T:** DO NOT assume an angel deal above $250K will remain lightweight or bypass substantial due diligence without longstanding mutual ties.
- **WHEN:** When raising an angel round exceeding $250K from investors who do not share a longstanding prior relationship with all parties.
- **WHY:** While small personal angel checks can be informal, deals above $250K without deep pre-existing trust trigger significant due diligence that stalls closing if founders have not prepared thorough documentation and verification.
- **PROOF:** Practitioner jacquesm in HN thread "Tell HN: Dealing with VCs, my experience", noting that even an angel deal over $250K involves considerable due diligence unless there is a longstanding relationship between all parties. ([source](https://news.ycombinator.com/item?id=866299))

### `GAME-138` — angel_backchannel_vetting (`PRIMARY`)
- **DON'T:** DO NOT underestimate small-time angel investors or assume they lack the technical or domain depth to verify your pitch claims.
- **WHEN:** When pitching smaller or individual investors during early-stage fundraising and assuming informal diligence means superficial checks.
- **WHY:** Savvy small-time investors maintain an informal network ("small army") of domain specialists they call on to audit claims, exposing overstated metrics, technical gaps, or misrepresentations that founders expected to slip past.
- **PROOF:** Practitioner jacquesm in HN thread "Tell HN: Dealing with VCs, my experience", noting that some small-time investors are quite savvy and maintain their own small army of people to call on during vetting. ([source](https://news.ycombinator.com/item?id=866299))

### `GAME-145` — enterprise_sales_discovery (`PRIMARY`)
- **DON'T:** NEVER explain your offer, pitch product features, or argue to convince a prospect before surfacing their hidden deal-closing constraints ("Black Swans").
- **WHEN:** Running a sales call or commercial pitch with a prospect whose real pressures, cost targets, and decision criteria are not yet known.
- **WHY:** Talking at the buyer with premature feature pitches triggers defensive resistance and leaves you blind to the hidden "Black Swan" information required to tailor a winning offer, causing otherwise winnable deals to stall and die.
- **PROOF:** Chris Voss & The Black Swan Group ("How To UNFCK Your Sales In 15 Minutes or Less! [part 1]"): states "Most sales fail because you're talking at your customer, not with them. If you're explaining, you're losing. Pitching features instead of finding the hidden information, the black swans that actually close the deal." ([source](https://www.youtube.com/watch?v=yTF3qQUXiDE))

### `GAME-146` — sales_discovery_questioning (`PRIMARY`)
- **DON'T:** NEVER ask a prospect or counterpart the open-ended question "How can I help you?" during a sales or discovery conversation.
- **WHEN:** Opening a discovery call or qualifying a busy prospect's needs at the start of a commercial conversation.
- **WHY:** Asking "How can I help you?" signals cluelessness about the buyer's reality, forces the buyer to do the mental work of figuring out where to start, and immediately frames you as a time-wasting commodity salesperson.
- **PROOF:** Chris Voss & The Black Swan Group ("How To UNFCK Your Sales In 15 Minutes or Less! [part 1]"): singles out "How can I help you?" as "the dreaded and most common robot question you could ask, which makes you sound like every other dumb salesperson," noting the buyer thinks "If you don't know how you might help me, why should I waste my time with you?" ([source](https://www.youtube.com/watch?v=yTF3qQUXiDE))

### `GAME-149` — sales_objection_handling (`PRIMARY`)
- **DON'T:** DO NOT accept a surface objection like "we just don't have the budget right now" at face value by conceding or defending price; mirror the last few words instead.
- **WHEN:** Hearing a reflex budget or timing pushback during commercial negotiations before knowing whether funds exist under different terms or quarters.
- **WHY:** Taking a stated lack of budget at face value cuts off discovery prematurely or triggers needless discounting, when a simple mirror would get the buyer to reveal next-quarter budget availability or ROI thresholds.
- **PROOF:** Chris Voss & The Black Swan Group ("How To UNFCK Your Sales In 15 Minutes or Less! [part 1]"): shows that mirroring "The budget right now?" unlocks the true story behind the objection—such as budget opening next quarter or being available for the right ROI. ([source](https://www.youtube.com/watch?v=yTF3qQUXiDE))

### `GAME-150` — high_stakes_deal_structuring (`PRIMARY`)
- **DON'T:** NEVER pursue a business-school "win-win" compromise or split the difference in high-stakes commercial, founder, equity, or crisis negotiations.
- **WHEN:** Negotiating capital raises, executive hires, stock/equity deals, enterprise contracts, or co-CEO strategic disagreements under pressure.
- **WHY:** Splitting the difference forces both sides to forfeit something essential just to preserve superficial emotional comfort and avoid loss, locking in a guaranteed lose-lose outcome and destroying leverage instead of solving for true collaboration.
- **PROOF:** Chris Voss on Foundr ("FBI Negotiator Explains How to Win Any Deal (Without Compromise) [part 1]"): explains that "compromise is guaranteed lose-lose. I have to lose something and you have to lose something," comparing it to compromising integrity or values and warning it destroys leverage while costing millions. ([source](https://www.youtube.com/watch?v=awJUQ-ucNP8))

### `GAME-156` — total_compensation_structure (`PRIMARY`)
- **DON'T:** NEVER equate base salary with total compensation or negotiate base alone without breaking out annual equity grants, bonuses, and leveling.
- **WHEN:** When evaluating or countering a multi-component tech offer (such as Google new-grad or senior compensation packages).
- **WHY:** Treating total comp (e.g., $160k) as base salary misprices the offer and leaves money on the table: Google new-grad $160k comprises $110k base + $35k/yr GSU + $15k bonus, while senior packages ($140k base + $90k/yr GSU + $20k bonus) scale sharply via extra $15k-$20k/yr GSU negotiation, leveling, and years 2-4 stock top-ups.
- **PROOF:** HN veteran phamilton on Kalzumeus Salary Negotiation: breaks down Google L4 vs Senior offers ($110k/$140k base vs $160k/$250k total comp with GSU/yr, annual bonus, signing bonus, and years 2-4 stock top-ups). ([source](https://news.ycombinator.com/item?id=11830598))

### `GAME-158` — startup_equity_upside_asymmetry (`PRIMARY`)
- **DON'T:** DO NOT accept below-market cash compensation paired with capped employee upside at a for-profit startup where the founder retains uncapped equity upside.
- **WHEN:** When negotiating compensation at a founder-owned, for-profit startup that imposes compensation caps below market rate.
- **WHY:** Startups are inherently risky for employees; if the company caps employee pay below market while the founder retains unlimited salary, dividend, and exit upside, employees subsidize startup risk without receiving market salaries or risk-adjusted equity.
- **PROOF:** HN veteran shostack challenging a 'for-profit, founder-owned' employer in the Kalzumeus Salary Negotiation thread: highlights the hypocrisy of imposing below-market employee compensation caps when founder exit, dividend, and equity upside has no cap. ([source](https://news.ycombinator.com/item?id=11830598))

### `GAME-159` — compensation_cost_vs_turnover (`PRIMARY`)
- **DON'T:** DO NOT treat minimizing employee salaries as pure cost reduction without factoring in the inverse rise in turnover, recruiting, and replacement training costs.
- **WHEN:** When an employer sets compensation budgets or negotiates aggressively downward to minimize payroll expenses.
- **WHY:** There is an inverse relationship between employee pay and attrition; payroll saved by underpaying is offset by higher turnover, repeated hiring expenses, and the heavy cost of training replacement hires.
- **PROOF:** HN veteran davidcuddeback in Salary Negotiation: Make More Money, Be More Valued: counters the 'spend as little as possible' rule by citing the inverse relationship between salary levels and turnover/replacement-training costs. ([source](https://news.ycombinator.com/item?id=3501366))

### `GAME-161` — counterparty_incentive_mispricing (`PRIMARY`)
- **DON'T:** NEVER anchor your bid or counteroffer solely on estimated average market value without checking whether the counterparty's private quota incentives let them accept a loss.
- **WHEN:** When negotiating price with an agent or salesperson whose personal bonus or KPI (such as a quarterly sales target) diverges from their employer's unit profit.
- **WHY:** Because an agent may happily take a loss for the business to hit a quarterly number their boss rewards, anchoring on expected average market value risks setting your offer higher than the agent's true reservation price at that moment.
- **PROOF:** HN veteran vidarh in patio11's Salary Negotiation thread: notes that a car salesman chasing a quarterly quota reward from his boss may take a loss to the business, so bidding at average market value sets the price higher than what he would accept. ([source](https://news.ycombinator.com/item?id=3501366))

### `GAME-162` — competing_offer_match_assumption (`PRIMARY`)
- **DON'T:** DO NOT assume a preferred large company will match a competing offer just because they have deep pockets and HR or the hiring manager verbally begs you to join.
- **WHEN:** When juggling two offers where a preferred large employer offers slightly less than a rival offer and tries to persuade you without raising pay.
- **WHY:** Even when a big company can easily afford to match and both HR and the hiring manager actively call to recruit you—even after you start elsewhere—they may still flatly refuse to budge, leaving you underpaid if you fold on verbal enthusiasm alone.
- **PROOF:** HN veteran user5994461 in the 2020 Salary Negotiation thread: received a slightly lower offer from a preferred big company whose HR and manager kept calling even after he started at the rival firm, yet they still refused to match £XYZ. ([source](https://news.ycombinator.com/item?id=24588379))

### `GAME-163` — after_tax_hours_tradeoff (`PRIMARY`)
- **DON'T:** DO NOT evaluate a part-time or reduced-days pay cut in pre-tax gross percentages without calculating your after-tax net income under progressive tax brackets.
- **WHEN:** When negotiating non-cash schedule concessions such as dropping from a 5-day to a 4-day workweek in a progressive income-tax jurisdiction.
- **WHY:** Progressive tax brackets absorb a larger share of your marginal top-end pay, so a 25% gross cut for a 4-day week at ~$160k/year in the UK produces only a 12.5% reduction in net take-home pay—making time concessions twice as cheap in net terms as gross math implies.
- **PROOF:** HN veteran etothepii in the 2020 Salary Negotiation thread: calculates that under the UK progressive income tax system, dropping from 5 days to 4 days at ~$160k/yr (a 25% gross pay cut) reduces net income by only 12.5%. ([source](https://news.ycombinator.com/item?id=24588379))

### `GAME-164` — internal_raise_vs_job_hop (`PRIMARY`)
- **DON'T:** DO NOT expect internal raises at an underpaying first employer to correct a botched initial salary negotiation; switch employers externally instead.
- **WHEN:** When you under-negotiated your starting salary early in your career and are deciding whether to wait for internal raises or change companies.
- **WHY:** A low initial salary anchors you far below market; switching jobs externally—combined with solid delivery and communicating business value to non-technical stakeholders—allowed roughly tripling a botched ~$50k starting salary across two job changes.
- **PROOF:** HN veteran eru in Salary negotiations for techies (2011): botched his first salary negotiation at ~$50k USD in 2009 and roughly tripled his salary by changing jobs twice, aided by talking convincingly to non-technical people. ([source](https://news.ycombinator.com/item?id=8908301))

### `GAME-166` — deferred_raise_promise_amnesia (`PRIMARY`)
- **DON'T:** DO NOT accept a below-market starting offer on a verbal promise that your compensation will be trued up in 6 months after proving yourself.
- **WHEN:** When a hiring manager or recruiter asks you to start below your target with an informal pledge to revisit pay after a 6-month ramp-up.
- **WHY:** Companies rarely have the organizational continuity to execute deferred promises: within 6 months you will likely be on a different project with a different manager or office, and HR turnover will have erased anyone committed to honoring it.
- **PROOF:** HN veteran gaius in Salary negotiations for techies: debunks promises of future adjustments, noting that within 6 months you will likely have a different project, manager, or office alongside HR turnover. ([source](https://news.ycombinator.com/item?id=2309317))

### `GAME-167` — post_merger_scapegoat_loyalty (`PRIMARY`)
- **DON'T:** DO NOT accept a demoted, pay-cut scapegoat role after an outsourcing or merger out of long-term loyalty, nor remain where wage talks trigger outsourcing searches.
- **WHEN:** When a long-tenured employer merges, outsources your team, or reacts to constructive criticism and wage requests by exploring outsourcing or recruiters.
- **WHY:** Blind tenure loyalty leaves you pressured to absorb blame for management's bad outsourcing decisions at reduced pay—or sidelined downstairs into 'Storage B'—whereas only employers who engage wage requests without seeking replacements actually value your work.
- **PROOF:** HN veteran mncolinlee in Salary negotiations for techies: recounts his father turning down a pay-cut scapegoat role after 40+ years and two mergers when his IT staff was outsourced, warning against bosses who google 'outsourcing' or 'recruiters' at wage requests. ([source](https://news.ycombinator.com/item?id=2309317))

### `GAME-168` — dual_recruiter_no_poach_collision (`PRIMARY`)
- **DON'T:** NEVER let a second third-party recruiter submit you to another company (Company Y) while you are near offer stage at Company X through a first recruiter without checking investor overlap.
- **WHEN:** When working with multiple recruiting agencies simultaneously and nearing an offer at one company while a second recruiter pitches another startup.
- **WHY:** If Company X and Company Y share founders or funders with a no-compete agreement on candidates—even a potentially illegal one—simply interviewing with Company Y at the second recruiter's urging can cause Company X to drop you right at the offer stage.
- **PROOF:** HN veteran metageek in Salary negotiations for techies: was near offer stage at Company X via recruiter A when recruiter B pushed him to talk to Company Y; X and Y shared founders/funders with a non-compete agreement, and X dropped him. ([source](https://news.ycombinator.com/item?id=2309317))

### `GAME-171` — insolvent_employer_pay_excuse (`PRIMARY`)
- **DON'T:** DO NOT accept a for-profit employer's claim that 'there is no money for market-rate pay' as benign frugality without auditing the company's solvency.
- **WHEN:** When a commercial, for-profit employer claims during compensation talks that they genuinely lack the money to pay market rates.
- **WHY:** Unlike mission-driven nonprofits, a for-profit company that cannot afford market-rate compensation lacks viable unit economics and will likely fail before long, exposing you to sudden insolvency or wasted career equity.
- **PROOF:** HN veteran droithomme in Salary Negotiations: What is Possible When There's no More Money: argues that a commercial business unable to afford market-rate pay cannot afford to stay in business for long, making the excuse a financial health red flag. ([source](https://news.ycombinator.com/item?id=5337641))

### `GAME-040` — asymmetric_signaling (`ENCYC`)
- **DON'T:** DO NOT deploy targeted signals or unguarded observable actions in open channels without accounting for unintended signals and third-party reaction costs.
- **WHEN:** Asymmetric-information environments where actions or signals aimed at a target receiver are observable by unintended third-party audiences.
- **WHY:** Observable behavior transmits unintended signals to receivers even without deliberate intent to communicate, and targeted signals trigger "reaction costs" whenever unintended observers perceive them and retaliate or respond negatively.
- **PROOF:** Economic signaling analysis identifies both unintentional signals from observable behavior and "reaction costs" when unintended audiences respond negatively to a signal directed elsewhere. ([source](https://en.wikipedia.org/wiki/Signalling_%28economics%29))

### `GAME-041` — attritional_strategy (`ENCYC`)
- **DON'T:** DO NOT trade irreplaceable veteran forces, key commanders, or finite capital for tactical wins against an adversary with a continuous replenishment pipeline.
- **WHEN:** Multi-battle attritional campaigns where the victor lacks local recruiting or reinforcement capacity while the opponent can continuously replenish manpower and materiel.
- **WHY:** Winning engagements at high irreplaceable cost permanently hollows out your operational core and leadership, whereas the opponent absorbs defeats and regenerates fresh capacity, converting cumulative tactical victories into strategic ruin.
- **PROOF:** In the Pyrrhic War (280–279 BC), Pyrrhus defeated Rome at Heraclea and Asculum but lost most of his army and principal commanders with no replacements available, while Rome refilled its camp 'as from a fountain,' leading Pyrrhus to warn that one more such victory would ruin him. ([source](https://en.wikipedia.org/wiki/Pyrrhic_victory))

### `GAME-042` — institutional_inertia (`ENCYC`)
- **DON'T:** NEVER authorize temporary crisis spending, emergency bureaucracies, or provisional scope expansions assuming they can be cleanly rolled back after the emergency ends.
- **WHEN:** Expanding government budgets, bureaucratic organizations, or corporate scope ostensibly for temporary emergencies such as wars, natural disasters, or economic crises.
- **WHY:** Like a mechanical ratchet that moves forward easily but locks against reversal, temporary crisis expansions create entrenched bureaucratic layers and organizational interests that resist dismantling, locking in permanent scope, mission, and feature creep.
- **PROOF:** Peacock and Wiseman (1961) documented public spending ratcheting up after UK crises, and Robert Higgs (1987, Crisis and Leviathan) showed temporary wartime/disaster/crisis bureaucracies resist dismantling afterward. ([source](https://en.wikipedia.org/wiki/Ratchet_effect))

### `GAME-043` — macroeconomic_coordination (`ENCYC`)
- **DON'T:** DO NOT leave interdependent firms to make uncoordinated defensive cuts during a demand scare, expecting decentralized rationality to preserve high-output equilibrium.
- **WHEN:** Multiple-equilibrium economic systems where interdependent firms set prices or employment independently amid expectations shocks or non-fundamental "sunspot" variables.
- **WHY:** When one firm anticipates a downturn and fires workers, other firms lose demand from those layoffs and rationally fire their own workers in response—turning expectations or sunspot signals into a self-fulfilling prophecy that traps everyone in an underemployment equilibrium.
- **PROOF:** Economic coordination failure models explain recessions and underemployment equilibria as self-fulfilling layoff spirals across uncoordinated price setters, reversible via focal-point coordination or fiscal policy. ([source](https://en.wikipedia.org/wiki/Coordination_failure_%28economics%29))

### `GAME-044` — moral_hazard_charity (`ENCYC`)
- **DON'T:** NEVER structure short-term charity or bailout transfers as open-ended unconditional relief without dependency guardrails.
- **WHEN:** A benevolent donor or institution transferring intended short-term relief to recipients who can choose between investing in self-improvement or relying on aid for survival.
- **WHY:** Unconditional relief creates a moral hazard in which recipients find it advantageous to rely on ongoing charity rather than improving their condition, trapping both donor and recipient in worse long-term outcomes.
- **PROOF:** James M. Buchanan (1970, "The 'Social' Efficiency of Education", Mont Pelerin Society) formalized the Samaritan's dilemma as a moral hazard where short-term relief causes recipient dependence and mutual harm. ([source](https://en.wikipedia.org/wiki/Samaritan%27s_dilemma))

### `GAME-045` — principal_agent_compensation (`ENCYC`)
- **DON'T:** DO NOT pay bare market-clearing wages when worker effort cannot be reliably measured or incentivized via piece-rate commissions.
- **WHEN:** Employment relationships where measuring effort quantity or quality is difficult and piece-rate or commission contracts are impossible.
- **WHY:** At the market-clearing equilibrium wage, losing a job carries minimal financial penalty, stripping the threat of firing of its sting and giving workers a rational incentive to shirk rather than deliver full effort.
- **PROOF:** Efficiency wage theory establishes that when effort quantity or quality is unobservable and piece rates or commissions are impossible, managers must pay above-market wages to create a sufficient cost of job loss. ([source](https://en.wikipedia.org/wiki/Efficiency_wage))

## Tier B — Behavioral, Cognitive & Social Mechanics (41)

### `GAME-046` — alignment_signals (`PRIMARY`)
- **DON'T:** Do not treat "You're right" from a counterparty, executive, or partner as agreement and walk away satisfied instead of stopping to find where you are off track.
- **WHEN:** Persuading a team, negotiation counterparty, or partner who responds with "You're right" rather than "That's right".
- **WHY:** "You're right" is typically a polite brush-off used to make the speaker stop talking when they are off track; celebrating it and exiting the conversation leaves fundamental misalignment unresolved and destroys buy-in.
- **PROOF:** Chris Voss in "The 6 Deadly Negotiation Mistakes You’re Probably Making (Former FBI Expert Explains) Ft. Chris Voss (Part 3)": describes an executive telling Tim "Tim, you're right" during a rant, which Tim recognized meant "they're trying to politely get me to shut up, I need to stop the meeting right now. I need to back up. I need to find out where I'm off track," contrasting it with "That's right," which signals 100% agreement and felt empathy. ([source](https://www.youtube.com/watch?v=zDyTHye3Y0c))

### `GAME-047` — asymmetric_value_discovery (`PRIMARY`)
- **DON'T:** Do not withhold planned deliverables from a counteroffer argument merely because you cannot precisely quantify their dollar impact in advance.
- **WHEN:** When justifying a counteroffer for outcomes (such as audience growth, brand, or process improvements) whose exact revenue figure you cannot calculate externally.
- **WHY:** Skipping unquantified outcomes leaves the employer focused strictly on your salary cost, whereas enumerating concrete milestones forces the employer's own imagination to supply the financial upside—and iterating with direct questions puts them on the spot to monetize the gain themselves.
- **PROOF:** Career coach Andy in "How to Negotiate Salary After Job Offer | Show Your Value in a Counteroffer" states: "if you say well I can't quantify it I don't even care list out what it is you're going to accomplish and let their imagination run," demonstrating asking a business owner directly what +100,000 YouTube followers equates to in money to put them on the spot. ([source](https://www.youtube.com/watch?v=SjvS20YqUJ4))

### `GAME-049` — commitment_and_belief_lock_in (`PRIMARY`)
- **DON'T:** Do not publicly state or vocally argue an unverified conclusion before rigorously testing it against disconfirming evidence.
- **WHEN:** Evaluating contested hypotheses, strategic positions, or beliefs where public declaration binds ego and consistency pressure to an early stance.
- **WHY:** Vocalizing or publicly committing to a conclusion activates consistency-and-commitment bias and cognitive-dissonance avoidance, hard-locking your own mind against subsequent disconfirming evidence even if you fail to persuade anyone else.
- **PROOF:** Charlie Munger speech "The Psychology of Human Misjudgement": Munger compares the mind to a human egg that shuts out subsequent inputs once penetrated, citing Max Planck's observation that old-guard physicists never accepted new physics and noting that shouting conclusions "pounds them into your own head," forming mental chains via consistency and commitment tendency. ([source](https://www.youtube.com/watch?v=pqzcCfUglws))

### `GAME-050` — compensation_anchoring (`PRIMARY`)
- **DON'T:** Do not make a salary counteroffer by simply stating a higher target number (e.g., "I want 120, not 100") or asserting "I'm worth more" without shifting focus to future employer ROI.
- **WHEN:** When presenting a counteroffer after receiving a verbal or written job offer.
- **WHY:** At offer time, the employer's attention is locked on immediate payroll cost rather than Year-1 value creation; stating an unanchored higher number gives the decision-maker no business rationale to override their cost focus.
- **PROOF:** Career coach Andy in "How to Negotiate Salary After Job Offer | Show Your Value in a Counteroffer" explains why candidates lose: "the fact that you say well I want 120 not 100 I don't care... you need to get my eyes off the hundred and on the 2 million." ([source](https://www.youtube.com/watch?v=SjvS20YqUJ4))

### `GAME-054` — in_group_unity_exploitation (`PRIMARY`)
- **DON'T:** Do NOT let a persuader's invocation of shared identity ('I'm one of you') bypass critical verification of whether their request serves the group's interests or only their own.
- **WHEN:** Receiving appeals framed around shared family, locality, local-team fandom, or tribal beliefs ('we' relationships).
- **WHY:** Shared-identity framing converts a self-interested persuader into an implicit ally, disabling critical scrutiny so requests benefiting only the speaker are accepted as serving the group.
- **PROOF:** Robert Cialdini, 'The 7 Secrets of Persuasion' (Part 3), explaining the 7th principle (Unity) used by politicians and community-building brands to turn a persuader into a presumed 'trusted adviser.' ([source](https://www.youtube.com/watch?v=2442_EHlDw4))

### `GAME-055` — negotiation_preparation (`PRIMARY`)
- **DON'T:** Do not hold yourself back from coming to the negotiation table until you have gathered all information upfront out of fear of being caught off guard.
- **WHEN:** Preparing for a negotiation where you hesitate to engage because you feel under-informed or fear unexpected turns.
- **WHY:** Assuming you must arrive with complete information causes unnecessary delay and misses the fact that the live table itself is the highest-signal venue for extracting the counterparty's true constraints and information.
- **PROOF:** Chris Voss in "The 6 Deadly Negotiation Mistakes You’re Probably Making (Former FBI Expert Explains) Ft. Chris Voss (Part 1)": explains "we don't just use information, we gather it and use it... The table's the best place to gather information," and notes roughly a third of people hold themselves back because they are horrified at getting caught off guard. ([source](https://www.youtube.com/watch?v=zDyTHye3Y0c))

### `GAME-056` — no_oriented_questions (`PRIMARY`)
- **DON'T:** Do not chase "yes" or settle for ambiguous "maybe" responses ("I'll call you back") in an important negotiation instead of inviting a clear "no".
- **WHEN:** Seeking commitment or trying to advance dialogue in high-stakes business or sales negotiations.
- **WHY:** Pushing for "yes" triggers defensive anxiety and produces unreliable "false yes" compliance or stalling "maybes" that leave you with zero leverage, whereas being afraid of "no" blocks the clearest signal of the counterparty's real boundaries.
- **PROOF:** Chris Voss in "The 6 Deadly Negotiation Mistakes You’re Probably Making (Former FBI Expert Explains) Ft. Chris Voss (Part 1 & 2)": states "yes is a useless word... in any important negotiation, I don't bother with yes at all" and "yes is commitment. Yes is hesitation. Yes is concern. That's why people are really good at the false yes," while noting "maybe's are what kill you" and "no" establishes where someone actually stands as a starting point. ([source](https://www.youtube.com/watch?v=zDyTHye3Y0c))

### `GAME-100` — coercive_punishment_sequencing (`PRIMARY`)
- **DON'T:** DO NOT rely on randomized or undisclosed single-target punishment to coerce universal compliance across a group of N agents.
- **WHEN:** Using a single-punishment threat with penalty p exceeding compliance cost r (p > r) to compel N agents to comply simultaneously, especially when common knowledge of rationality is fragile.
- **WHY:** When target selection is random or unannounced, every agent perceives only a 1/N chance of being punished; if p/N < r, expected punishment falls below compliance cost and everyone defects, whereas a pre-announced deterministic ranking (e.g., alphabetical or birthdate) plus common knowledge of rationality concentrates probability 1 onto each sequential holdout.
- **PROOF:** Dixit and Nalebuff (Thinking Strategically) military-registration coercion mechanism and Gotham/Batman crime deterrence breakdown when punishment order is unknown. ([source](https://economics.stackexchange.com/questions/52424/why-is-pre-specification-of-punishment-order-necessary-to-manipulate-compliance))

### `GAME-101` — matching_market_signaling (`PRIMARY`)
- **DON'T:** DO NOT use valuable, recipient-desirable gifts as costly signals when trying to screen out opportunistic counterparties in matching negotiations.
- **WHEN:** Signaling commitment or valuation in bilateral matching markets where counterparties can exploit unconditional availability or extract transfers without genuine match intent.
- **WHY:** Valuable gifts attract opportunistic types ("gold-diggers") who feign interest solely for the transfer, while conveying unconditional availability lets the counterparty bank you as a guaranteed fallback and safely search for higher-value matches; screening opportunists requires signals that are costly to the sender yet worthless to the recipient.
- **PROOF:** Paul Oyer (Everything I Ever Needed to Know About Economics I Learned from Online Dating) and costly-signaling theory on worthless costly signals screening out gold-diggers vs. unconditional availability enabling upward search. ([source](https://economics.stackexchange.com/questions/6176/game-theory-for-showing-interest-and-availability-when-dating))

### `GAME-128` — loss_aversion_calibration (`PRIMARY`)
- **DON'T:** DO NOT calibrate your persuasion strategy assuming the counterparty weighs losses equally with gains, or even at the textbook 2x prospect-theory ratio.
- **WHEN:** When modeling how a counterparty will react to risk, concessions, or status-quo trade-offs during high-stakes deal negotiations.
- **WHY:** Because perceived loss distorts a person's view of reality by 5 to 7 times rather than 1x or 2x, underestimating loss sensitivity leaves you blind to the primary force blocking their decision.
- **PROOF:** Chris Voss on Genius Network Highlights citing Daniel Kahneman's interview clarification that perceived loss actually outweighs equivalent gain by 5 to 7 times (Kahneman and Tversky lowered it to 2x only to reduce colleague pushback). ([source](https://www.youtube.com/watch?v=P6ZXv8ES4SE))

### `GAME-129` — deal_opening_framing (`PRIMARY`)
- **DON'T:** NEVER open a negotiation or deal conversation by pitching positive value or upside gains such as a 20% profitability increase.
- **WHEN:** When initiating a deal or persuasion conversation with a decision maker (such as a CEO) to overcome inertia and trigger a buy decision.
- **WHY:** 70% of buy decisions are made to avoid losses rather than capture upside; opening with a value pitch fails to activate the 5–7x loss-aversion bias that keeps decision makers up at night and skips diagnosing their real fear.
- **PROOF:** Chris Voss on Genius Network Highlights contrasting a '20% increase in profitability' pitch against 'lose 20% year over year each day you don't change,' noting that 70% of buy decisions are made to avoid losses. ([source](https://www.youtube.com/watch?v=P6ZXv8ES4SE))

### `GAME-130` — diagnostic_discovery (`PRIMARY`)
- **DON'T:** DO NOT launch into your own talking points or proposals before getting the counterparty talking to reveal what loss they perceive and how they see it.
- **WHEN:** At the start of a negotiation when you have not yet identified the specific downside or threat occupying the counterparty's mind.
- **WHY:** Since the counterparty's view of loss bends their perception of reality by five times, speaking before surfacing their exact perceived loss and mental framing guarantees your arguments miss the real driver of the deal.
- **PROOF:** Chris Voss on Genius Network Highlights explaining that negotiators must start by getting the counterparty talking to uncover what they think the loss is and how they view it before trying to shift it. ([source](https://www.youtube.com/watch?v=P6ZXv8ES4SE))

### `GAME-131` — tactical_empathy (`PRIMARY`)
- **DON'T:** DO NOT try to override a counterparty's loss fears with direct argument instead of listening for specific cues and using tactical empathy for guided discovery.
- **WHEN:** After a counterparty reveals a perceived loss that is distorting their view of reality and stalling movement toward an agreement.
- **WHY:** Direct persuasion fails against deeply held loss calculations; without targeting specific cues via tactical empathy and guided discovery, the counterparty never shifts their own framing of the loss.
- **PROOF:** Chris Voss on Genius Network Highlights explaining that neuroscience-informed tactical empathy looks for very specific loss cues and uses therapist-style guided discovery so the counterparty sees the loss differently. ([source](https://www.youtube.com/watch?v=P6ZXv8ES4SE))

### `GAME-132` — rapport_calibration (`PRIMARY`)
- **DON'T:** DO NOT overextend concessions during negotiations out of a personal default of wanting to be liked by the counterparty.
- **WHEN:** When negotiating deal terms with a counterparty with whom you already share strong personal rapport and social warmth.
- **WHY:** Seeking likeability pushes you to concede value early without reciprocal protections, leaving you resentful and holding the short end of the stick once terms harden.
- **PROOF:** Live case study in Chris Voss's Genius Network Highlights session where a founder/agency negotiator admits wanting to be liked caused him to overextend himself and end up with 'the short end of the stick' in an investment-plus-marketing deal. ([source](https://www.youtube.com/watch?v=P6ZXv8ES4SE))

### `GAME-134` — impasse_communication (`PRIMARY`)
- **DON'T:** DO NOT go silent for days out of discomfort or fear of hurting rapport when formalized contract numbers diverge from earlier verbal discussions.
- **WHEN:** When written or formalized terms arrive showing an unexpected gap (such as a lower budget) in a high-rapport deal and you feel stuck on how to respond.
- **WHY:** Going dark for days abandons momentum and leaves you paralyzed without uncovering what loss or constraint caused the counterparty to change the formalized numbers.
- **PROOF:** Live case study in Chris Voss's Genius Network Highlights session where a negotiator froze and went silent for two days after seeing the formalized marketing budget drop, stalling the deal because he feared damaging rapport. ([source](https://www.youtube.com/watch?v=P6ZXv8ES4SE))

### `GAME-135` — vc_fundraising_pipeline_management (`PRIMARY`)
- **DON'T:** DO NOT treat a VC's "maybe", soft deferral, or polite non-denial as live interest or wait for an explicit "no".
- **WHEN:** When pitching venture capitalists and receiving ambiguous follow-ups or hedged interest instead of a clear rejection or term sheet.
- **WHY:** VCs systematically use indirect phrasing to avoid saying "no" and preserve optionality; treating a "maybe" as an active prospect drains founder time, runway, and momentum far more expensively than an outright rejection.
- **PROOF:** Thomas Ptacek (tptacek) in HN thread "Tell HN: Dealing with VCs, my experience", warning that VCs have many ways to avoid using the word "no" and that "'Maybe' is so much more expensive than 'no'". ([source](https://news.ycombinator.com/item?id=866299))

### `GAME-139` — vc_confidentiality_counterparty_selection (`PRIMARY`)
- **DON'T:** NEVER do repeat business with or trust a VC who deliberately leaks competing startups' pitches to you after investing.
- **WHEN:** When an existing or prospective VC investor offers you confidential pitch materials from rival companies currently pitching their fund.
- **WHY:** A VC who feeds competitor pitches to a portfolio company demonstrates zero confidentiality discipline and cannot be trusted, meaning your own sensitive strategy, metrics, and pitch materials are equally exposed to future rivals.
- **PROOF:** Practitioner jacquesm in HN thread "Tell HN: Dealing with VCs, my experience", recounting a VC who fed them pitches of competing companies after investing and concluding that such a VC cannot be trusted or dealt with again. ([source](https://news.ycombinator.com/item?id=866299))

### `GAME-140` — accusations_audit_defusal (`PRIMARY`)
- **DON'T:** DO NOT avoid voicing the worst negative assumptions or criticisms your counterpart holds about you out of fear of how they will react.
- **WHEN:** Opening or resetting a tense negotiation where the counterpart is guarded, stalled on price, or silently harboring skepticism toward your motives.
- **WHY:** Leaving the counterpart's negative assumptions unspoken allows those suspicions to control the interaction—making you the hostage to their unspoken fears—whereas calling them out first neutralizes the threat and lowers their defensive guard.
- **PROOF:** Chris Voss & The Black Swan Group ("How to Get The Truth Without Asking for it Directly! [part 1]"): demonstrates an Accusations Audit when buying a car from a salesman who refuses to budge on price by preemptively stating "You probably think I'm here to either get a cheap deal or I'm just shopping around. It will waste your time." ([source](https://www.youtube.com/watch?v=ZG0S-4oNNuI))

### `GAME-141` — tactical_empathy_tonality (`PRIMARY`)
- **DON'T:** DO NOT deliver an accusations audit in a stiff, defensive, or deadly serious tone when calling out a counterpart's negative assumptions.
- **WHEN:** Delivering an accusations audit to defuse suspicion at the start of a price or commercial negotiation.
- **WHY:** A tense or confrontational delivery makes the negative statements sound like accusations or hostility rather than disarming acknowledgment, keeping threat defenses elevated instead of removing you as a threat.
- **PROOF:** Chris Voss & The Black Swan Group ("How to Get The Truth Without Asking for it Directly! [part 1]"): explicitly instructs negotiators delivering a car-buying accusations audit to "say it like that. Be playful. Removes you as a threat when you're playful." ([source](https://www.youtube.com/watch?v=ZG0S-4oNNuI))

### `GAME-142` — dynamic_silence_neurochemistry (`PRIMARY`)
- **DON'T:** NEVER speak or fill the silence before waiting at least six full seconds (counting "thousands" silently) after delivering an accusations audit or emotional label.
- **WHEN:** Immediately after delivering an accusations audit or labeling a counterpart's emotional pressure during discovery or price pushback.
- **WHY:** Neurochemicals triggered by an audit or label require at least six seconds to run their course through the counterpart's brain; jumping in early rescues them from the awkward gap before that discomfort compels them to spill the real constraint.
- **PROOF:** Chris Voss & The Black Swan Group ("How to Get The Truth Without Asking for it Directly! [part 1]"): warns negotiators to "Get a PhD in shutting up... wait six seconds. Count thousands to yourself to let the neurochemicals run their course through the brain. Takes at least six seconds for them to have full impact," citing a car-price label ("Seems like you've got some pressure on you to keep this price high") that prompts the salesperson to reveal the manager sets the floor. ([source](https://www.youtube.com/watch?v=ZG0S-4oNNuI))

### `GAME-143` — discovery_correction_dynamics (`PRIMARY`)
- **DON'T:** NEVER try to correct your counterpart's misconceptions during discovery or pushback; always set up the exchange so they correct you instead.
- **WHEN:** Uncovering hidden constraints, internal decision-makers, or motives while a counterpart is withholding information or stalling.
- **WHY:** Correcting the counterpart triggers adversarial ego defense and hardens their resistance, whereas letting them correct you triggers a rewarding feeling of mentoring and helping, shifting them from across the table onto your side.
- **PROOF:** Chris Voss & The Black Swan Group ("How to Get The Truth Without Asking for it Directly! [part 1]"): emphasizes "getting corrected, not correcting them, getting corrected" and explains that when a car salesperson corrects a label ("Well, it's actually the manager that sets the floor price"), they step onto your side of the table as a mentor rather than an adversary. ([source](https://www.youtube.com/watch?v=ZG0S-4oNNuI))

### `GAME-144` — emotional_labeling_discovery (`PRIMARY`)
- **DON'T:** DO NOT withhold a well-intentioned emotional label out of fear of guessing wrong, and DO NOT abandon labeling for small talk or direct interrogation.
- **WHEN:** Trying to extract hidden constraints or motivations when a counterpart is hiding behind polite small talk or evasive answers.
- **WHY:** Direct questioning and polite small talk allow counterparts to keep their guard up and conceal sensitive facts, whereas a bold—even slightly inaccurate—emotional label forces them to open up and volunteer the true story to set the record straight.
- **PROOF:** Chris Voss & The Black Swan Group ("How to Get The Truth Without Asking for it Directly! [part 1]"): notes that "secrets hide behind small talk" and that even a well-intentioned mislabel makes the counterpart lower their guard to correct you with the real story on a silver platter. ([source](https://www.youtube.com/watch?v=ZG0S-4oNNuI))

### `GAME-147` — calibrated_question_design (`PRIMARY`)
- **DON'T:** DO NOT rely on surface-level questions or recite memorized sales scripts instead of calibrated "How" and "What" questions grounded in their context.
- **WHEN:** Probing past failures, fit criteria, or strategic alignment during a complex B2B sales or negotiation conversation.
- **WHY:** Surface-level questions put the counterpart in uncomfortable defensive postures and memorized scripts sound robotic, failing to tap accessible memory or shift collaborative problem-solving and outcome ownership onto the buyer.
- **PROOF:** Chris Voss & The Black Swan Group ("How To UNFCK Your Sales In 15 Minutes or Less! [part 1]"): contrasts robotic memorized scripts and surface questions—which put buyers in uncomfortable spots—with calibrated questions like "How have things failed in the past?" and "What might make this a good fit for you?" ([source](https://www.youtube.com/watch?v=yTF3qQUXiDE))

### `GAME-148` — mirroring_tonal_calibration (`PRIMARY`)
- **DON'T:** NEVER deliver a verbal mirror (repeating the counterpart's last few words) in a flat, detached, or robotic tone devoid of genuine curiosity or comprehension.
- **WHEN:** Using repetition mirroring of the last one to three words to prompt a counterpart to elaborate on an objection or vague statement.
- **WHY:** Without genuine curiosity or comprehension in your voice, repeating someone's last words sounds mechanical, mocking, or insincere—breaking rapport instead of buying time and making them feel heard enough to elaborate.
- **PROOF:** Chris Voss & The Black Swan Group ("How To UNFCK Your Sales In 15 Minutes or Less! [part 1]"): warns on mirroring ("The budget right now") that "Tone is critical. It must convey either comprehension or curiosity or you're a robot. And if you neither comprehend nor are curious about what was said, you are a robot." ([source](https://www.youtube.com/watch?v=yTF3qQUXiDE))

### `GAME-151` — negotiation_leverage_dynamics (`PRIMARY`)
- **DON'T:** DO NOT rely on rational business-school bargaining models that chase premature "yes" agreements instead of inviting the counterpart to say "no".
- **WHEN:** Dealing with aggressive or guarded counterparts in high-stakes business deals or crises where you appear to have little leverage.
- **WHY:** Rational bargaining and "getting to yes" push counterparts into cornered defensiveness and conceal true deal-breakers, destroying your leverage when a counterpart feels pressured rather than safe to voice "no" and reveal real constraints.
- **PROOF:** Chris Voss & Foundr ("FBI Negotiator Explains How to Win Any Deal (Without Compromise) [part 1]"): contrasts FBI hostage-tested tactical empathy against rational bargaining models taught in business schools, explaining that chasing "yes" destroys leverage and costs millions while forcing or allowing "no" unlocks real control and hidden information. ([source](https://www.youtube.com/watch?v=awJUQ-ucNP8))

### `GAME-152` — negotiator_emotional_regulation (`PRIMARY`)
- **DON'T:** NEVER frame a tense negotiation as a battle of arguments or follow the fear-driven internal voices triggered by your own amygdala.
- **WHEN:** Feeling out of your depth, anxious, or cornered during a high-stakes workplace or personal negotiation.
- **WHY:** Viewing the interaction as an adversarial debate activates your amygdala's fear centers, overwhelming your attention with internal anxiety-driven monologues so you react defensively instead of listening and applying tactical empathy.
- **PROOF:** Chris Voss on Jefferson Fisher Podcast ("Chris Voss: FBI-Backed Tactics for Better Communication [part 1]"): discusses his Never Split the Difference principle that negotiators who treat talks as a battle of arguments are overwhelmed by the voices in their own head—identifying those voices as your amygdala and fear centers ("they're just not your friend"). ([source](https://www.youtube.com/watch?v=jC30mx2ozLI))

### `GAME-153` — exploding_offer_pipeline_leverage (`PRIMARY`)
- **DON'T:** DO NOT halt your active interview pipeline or accept an exploding offer on day one; wait until the final deadline day while keeping other offers in play.
- **WHEN:** When a hiring company gives you a short-fuse exploding offer while you still have active interviews or pending pipelines elsewhere.
- **WHY:** Capitulating early forfeits your highest-return leverage—competing options and the hiring company's sunk cost in qualifying you—locking you into a lower compensation baseline that later in-role raises and promotions rarely match.
- **PROOF:** HN veteran sammorrowdrums on salary negotiation exploding offers: notes exploding offers often do not actually explode, waiting until the final day reveals how your rest of pipeline is progressing, and initial offer leverage beats in-role pay rises. ([source](https://news.ycombinator.com/item?id=37239747))

### `GAME-154` — exploding_offer_culture_signal (`PRIMARY`)
- **DON'T:** NEVER issue an exploding offer to force a candidate's decision, and as a candidate NEVER treat artificial hiring urgency as normal rather than a planning red flag.
- **WHEN:** When extending a job offer to a sought-after candidate or evaluating an employer who pressures you for an immediate signature.
- **WHY:** Forcing someone's hand with artificial deadline pressure indicates poor workforce planning and weak organizational culture, repelling strong candidates who have alternatives instead of letting confident teams wait for an uncoerced decision.
- **PROOF:** HN veteran ohthatsnotright in Common mistakes in salary negotiation: argues teams confident in their culture can wait for their best candidate to accept or decline, whereas rushing hires in most cases indicates lack of planning. ([source](https://news.ycombinator.com/item?id=37239747))

### `GAME-155` — salary_anchoring_first_number (`PRIMARY`)
- **DON'T:** NEVER state your actual minimum or exact target salary (such as quoting $210k when you want $210k) as your opening number in a negotiation.
- **WHEN:** When a recruiter or hiring manager asks you to name your compensation target before making an offer.
- **WHY:** Employers treat your stated number as a ceiling to negotiate downward from rather than a floor; quoting $210k anchors $210k as the max and forecloses higher offers, whereas anchoring significantly higher (such as $250k) leaves room to settle around $225k.
- **PROOF:** HN veteran nunez dissecting interviewing.io's salary negotiation mistakes: explains that quoting $210k sets $210k as the max the employer tries to beat down, whereas asking $250k yields ~$225k, and any number below their ceiling forecloses higher offers. ([source](https://news.ycombinator.com/item?id=37239747))

### `GAME-157` — salary_range_reciprocity (`PRIMARY`)
- **DON'T:** NEVER answer a recruiter's demand for your salary number without first requesting their compensation range, and DO NOT work for firms that refuse to share one.
- **WHEN:** When a company asks for your salary expectations early in the process before giving full role scope and compensation bands.
- **WHY:** Without role details you lack enough information to value the opportunity accurately, so naming a number shifts all pricing risk onto you; asking 'can you share your range' puts the data burden back on them, and firms that refuse to reciprocate expose an asymmetric culture.
- **PROOF:** HN veteran shostack on Kalzumeus Podcast Ep. 12 with Josh Doody: recommends appending 'can you share your range' to deflect early salary questions and warns that companies demanding a number while withholding their range are places to avoid. ([source](https://news.ycombinator.com/item?id=11830598))

### `GAME-160` — credential_selectivity_framing (`PRIMARY`)
- **DON'T:** NEVER state an award, grant, or achievement by its name or dollar value alone without specifying the exact selection ratio or percentile.
- **WHEN:** When positioning yourself on a resume or during compensation and value-framing discussions, especially when transitioning from academia to industry.
- **WHY:** Business decision-makers dismiss small absolute sums like a $7,000 scholarship as minor in commercial terms; leading with relative selectivity (such as two best out of 10,000 graduate students or only 0.05% of applicants) immediately proves top-1% caliber and raises callbacks.
- **PROOF:** HN veteran SatvikBeri in patio11's Salary Negotiation thread: recounts a friend whose $7,000 graduate grant looked minor until she led on line one with 'only 0.05% of applicants got the grant' (two out of 10,000), driving significantly more callbacks. ([source](https://news.ycombinator.com/item?id=3501366))

### `GAME-169` — concession_decoy_anchoring (`PRIMARY`)
- **DON'T:** DO NOT present a completely spotless, zero-concession setup to an aggressive auditor, boss, or negotiator who expects to find and extract a flaw.
- **WHEN:** When facing a routine inspection, review, or adversarial negotiation where the counterparty feels obligated to find and ding at least one issue.
- **WHY:** If everything appears spotless, an aggressive reviewer will keep digging until they find genuine vulnerabilities or extract costly concessions; deliberately leaving one minor, low-cost flaw visible lets them score their expected win and move on without scrutinizing core items.
- **PROOF:** HN veteran thejteam in Salary Negotiations: What is Possible When There's no More Money: shares how 7-Eleven store managers deliberately left one display slightly wrong on regional inspections so the boss could ding them on it and move on without scrutinizing the rest of the store. ([source](https://news.ycombinator.com/item?id=5337641))

### `GAME-170` — non_monetary_concession_trade (`PRIMARY`)
- **DON'T:** DO NOT treat compensation negotiation as strictly cash-only when negotiating with mission-driven or cash-constrained organizations like nonprofits.
- **WHEN:** When negotiating with a shoestring nonprofit or resource-constrained organization that cannot afford market cash salaries.
- **WHY:** Treating money as the sole currency collapses viable deals and forces understaffing; both sides can unlock surplus by trading below-market cash for high-value non-monetary terms such as flexible hours/surfing time, mission alignment, low stress, recognition, and strong benefits.
- **PROOF:** HN veteran wpietri in Salary Negotiations: What is Possible When There's no More Money: points to kzyx.org still operating 5+ years later on shoestring pay by trading below-market cash for surfing time, mission, low stress, solid benefits, and good colleagues. ([source](https://news.ycombinator.com/item?id=5337641))

### `GAME-048` — collective_action (`ENCYC`)
- **DON'T:** DO NOT leave free-riders unaddressed in a group of naturally cooperative contributors assuming prosocial norms alone will sustain contribution.
- **WHEN:** Collective-action groups or shared-resource communities composed primarily of prosocial, naturally cooperative participants.
- **WHY:** Unchecked free-riding demonstrates to cooperative members that others are extracting benefits without paying costs, triggering a collapse of prosocial reciprocity that degrades overall group cooperation.
- **PROOF:** Social-science evidence in free-rider research shows that even though people tend to be prosocial and cooperative by nature, the presence of free-riders causes cooperation to deteriorate and perpetuates free-riding. ([source](https://en.wikipedia.org/wiki/Free-rider_problem))

### `GAME-051` — conflict_bargaining (`ENCYC`)
- **DON'T:** DO NOT taunt an adversary or escalate the reputational shame of backing down during a collision-course standoff.
- **WHEN:** Two-player Chicken / Hawk-Dove conflicts where mutual refusal to yield causes catastrophic loss (such as a head-on crash or mutual destruction) and yielding carries reputational stigma.
- **WHY:** Taunting raises the opponent's perceived social cost and shame of capitulating, making it harder for them to swerve out of pride and increasing the likelihood that neither side yields until both crash.
- **PROOF:** The Chicken / Hawk-Dove game-theoretic model identifies that while conflict is only avoided when one player yields, players taunt each other to raise the shame of looking like a 'chicken,' driving pride-based refusal to yield toward the worst mutual outcome. ([source](https://en.wikipedia.org/wiki/Chicken_%28game%29))

### `GAME-052` — decision_psychology (`ENCYC`)
- **DON'T:** DO NOT use past, irrecoverable investments ('sunk costs') of money, time, effort, or reputation to justify continuing a failing course of action.
- **WHEN:** Ongoing projects, negotiations, or strategies after substantial irrecoverable resources have been committed and new evidence shows the course is failing.
- **WHY:** Anchoring future allocation on sunk costs violates forward-looking cost-benefit reasoning, trapping decision-makers in commitment bias so they continue pouring resources into a losing path that yields worse outcomes than cutting losses or switching to superior alternatives.
- **PROOF:** Research across organizational behavior, economics, and psychology on escalation of commitment and the sunk-cost fallacy documents persistent irrational continuation after heavy prior investment even when superior alternatives exist. ([source](https://en.wikipedia.org/wiki/Escalation_of_commitment))

### `GAME-053` — fairness_and_ultimatums (`ENCYC`)
- **DON'T:** NEVER propose a maximally lopsided take-it-or-leave-it split assuming a counterparty will accept any tiny positive sum over zero, even in a strictly one-shot deal.
- **WHEN:** Two-player division of a sum where the responder holds binary accept/reject veto power and rejection leaves both players with nothing, including one-shot interactions.
- **WHY:** Because humans evolved in societies that interact repeatedly, responders implicitly bring fairness norms and repeated-interaction consequences into one-shot encounters, rejecting insulting splits and destroying the entire pot for both sides.
- **PROOF:** Experimental economics tests of John Harsanyi's (1961) Ultimatum game demonstrate that responders reject unfair one-shot offers at zero payout to both players rather than accepting meager gains. ([source](https://en.wikipedia.org/wiki/Ultimatum_game))

### `GAME-057` — sequential_bargaining (`ENCYC`)
- **DON'T:** NEVER use backward-induction subgame perfect equilibrium to trigger immediate round-1 defection in finite sequential-exchange negotiations with human counterparts.
- **WHEN:** Finite alternating-turn sequential games where passing grows a shared pot and further switches yield larger rewards, even though taking now beats letting the opponent take next round.
- **WHY:** Backward induction predicts immediate round-1 taking as the unique subgame perfect and Nash equilibrium, destroying almost all joint surplus, whereas human players regularly pass early rounds and realize substantially higher payoffs.
- **PROOF:** Empirical tests of Robert Rosenthal's (1981) Centipede game show relatively few players take the pot on round 1, achieving higher payoffs than predicted by the unique subgame perfect and Nash equilibria. ([source](https://en.wikipedia.org/wiki/Centipede_game))

### `GAME-058` — social_learning_cascades (`ENCYC`)
- **DON'T:** NEVER collect sequential, publicly visible binary decisions when later participants can observe prior choices without inspecting the private evidence behind them.
- **WHEN:** Sequential binary adoption or voting decisions where actors hold private information and observe predecessors' choices but cannot directly observe predecessors' outside information.
- **WHY:** Unable to inspect the private evidence motivating earlier actors, subsequent decision-makers infer information purely from observed choices and override their own private signals to follow the sequence, locking in uniform collective decisions.
- **PROOF:** Behavioral economics and network theory models of information cascades establish that sequential binary choices with hidden private signals cause agents to infer from prior actors' choices and converge into cascades. ([source](https://en.wikipedia.org/wiki/Information_cascade))

### `GAME-059` — tacit_coordination (`ENCYC`)
- **DON'T:** DO NOT rely on a tacit focal point (Schelling point) as a universal or guaranteed coordination mechanism across differing times, locations, or populations.
- **WHEN:** No-communication coordination games where actors rely on environmental salience to converge on one equilibrium among many (such as choosing a meeting spot and time in a city).
- **WHY:** Because salience is context-dependent rather than fixed, a landmark or default option that seems obvious to one cohort at a given time and place may not stand out to counterparties with different priors, causing coordination failure.
- **PROOF:** Thomas Schelling's The Strategy of Conflict (1960) establishes that a focal point's conspicuousness depends on time, place, and the people themselves, making it an indefinite solution rather than a guaranteed equilibrium. ([source](https://en.wikipedia.org/wiki/Focal_point_%28game_theory%29))

### `GAME-060` — unilateral_allocation (`ENCYC`)
- **DON'T:** DO NOT model unilateral allocation decisions solely on narrow self-interested profit maximization, even when the counterparty is completely passive and lacks veto power.
- **WHEN:** Unilateral distribution of an endowment where the allocator has complete action space from zero to full transfer and the recipient has zero influence over the outcome.
- **WHY:** Social norms and internalized fairness preferences still govern allocator behavior even without formal retaliation or veto power, causing non-zero transfers that falsify models built solely on narrow self-interest.
- **PROOF:** In Dictator Game experiments (a derivative of the Ultimatum Game with a passive recipient), most dictators choose to send money rather than keeping the entire endowment. ([source](https://en.wikipedia.org/wiki/Dictator_game))
