# Game Theory & Mechanism Design (`148` walls · `48` code-provable [32.4%] · `100` informal-only · `47` Diamond S3)

> Dollar auction, hold-up, adverse selection, moral hazard & brinkmanship  
> Pillar: [Strategy, Game Theory & Institutions](README.md) · [Epistemic Audit](../../EPISTEMIC_AUDIT.md) · [Root](../../README.md)

## Tier S — Hard Laws, Proofs, Filings, Recalls, Exploits & Precedents (95)

### `GAME-002` — algorithmic_game_theory (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:python_math_sim`)
- **DON'T:** Do NOT expose failure patterns or other agents' initial preferences to rational agents in uniform consensus protocols that rely on Nash equilibrium to deter deviation under general omission failures.
- **WHEN:** Game-theoretic rational uniform consensus with n > 2t + 1 agents under general omission failures using link-state fault detection and message-chain validation.
- **WHY:** The proof that rational agents have no incentive to deviate from consensus depends on blindness (randomness) of failure patterns and initial preferences; leaking them allows strategic agents to condition omissions on known state and profit from deviating out of equilibrium.
- **PROOF:** "Rational Uniform Consensus with General Omission Failures" (arXiv:2208.07740v1) proves its rational uniform consensus protocol is a Nash equilibrium only under the condition that failure patterns and initial preferences are blind (randomized) alongside n > 2t + 1. ([source](http://arxiv.org/abs/2208.07740v1))

### `GAME-003` — algorithmic_mechanism_design (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:lean4_math`)
- **DON'T:** Do not expect any universally truthful randomized combinatorial auction with submodular valuations and value-query access to achieve an m^(1/2 - epsilon) approximation to social welfare in polynomial queries.
- **WHEN:** Designing combinatorial auctions over m items for submodular bidders queried solely through a value-query oracle under universal truthfulness.
- **WHY:** Although incentive-free algorithms achieve constant-factor welfare approximations, enforcing universal truthfulness over value queries forces an exponential query lower bound at m^(1/2 - epsilon) approximation.
- **PROOF:** arXiv:1011.1830v1 ("An Impossibility Result for Truthful Combinatorial Auctions with Submodular Valuations") proves via direct hardness that every such universally truthful value-query mechanism requires exponentially many value queries in the number of items m. ([source](http://arxiv.org/abs/1011.1830v1))

### `GAME-004` — algorithmic_mechanism_design (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:lean4_math`)
- **DON'T:** Do not assume incentive-free constant-factor approximation algorithms can be converted into polynomial-time truthful-in-expectation or universally-truthful mechanisms for combinatorial public projects.
- **WHEN:** Adapting polynomial-time approximation algorithms into strategic combinatorial public project mechanisms under universal truthfulness or truthfulness-in-expectation.
- **WHY:** Strategic incentive constraints create strict computational impossibility barriers even for truthful-in-expectation mechanisms in exact combinatorial public projects, separating them from non-strategic optimization.
- **PROOF:** arXiv:1011.1830v1 ("An Impossibility Result for Truthful Combinatorial Auctions with Submodular Valuations") establishes polynomial-time impossibility results both for universally-truthful flexible combinatorial public projects and—for the first time—for truthful-in-expectation exact combinatorial public projects. ([source](http://arxiv.org/abs/1011.1830v1))

### `GAME-006` — all_pay_auctions (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:python_math_sim`)
- **DON'T:** Do not expect adjusting or leveraging the participation probability of the most-likely-to-participate player to alter the equilibrium bidding behavior of the other players in an all-pay auction with agent failures.
- **WHEN:** Trying to steer rival bidding intensity in an all-pay auction with participation failures by boosting or highlighting the single most reliable participant.
- **WHY:** Under the equilibrium structure of all-pay auctions with participation failures, other players' equilibrium strategies are invariant to the participation likelihood of the most-likely-to-participate player, rendering such targeting ineffective.
- **PROOF:** arXiv:1702.04138v1 ("Agent Failures in All-Pay Auctions") establishes in its equilibrium characterization that the most-likely-to-participate player exhibits a lack of influence on the equilibrium behavior of the remaining players. ([source](http://arxiv.org/abs/1702.04138v1))

### `GAME-017` — cooperative_and_core_auctions (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:z3_smt`)
- **DON'T:** Do not require an auction to simultaneously achieve strict incentive-compatibility and exact core (competitive) pricing under complementarities.
- **WHEN:** Designing auctions for complementary goods where you want both truthful bidding and immunity to seller-buyer coalition defection.
- **WHY:** An impossibility theorem proves no mechanism can be simultaneously incentive-compatible and produce core prices, forcing designers to relax exact core membership to an alpha-core-competitive revenue approximation.
- **PROOF:** arXiv:1505.07911v2 ("Core-competitive Auctions") cites the impossibility result barring simultaneous incentive-compatibility and core outcomes, instead introducing alpha-core-competitive incentive-compatible auctions that guarantee at least 1/alpha of minimum core revenue. ([source](http://arxiv.org/abs/1505.07911v2))

### `GAME-018` — crowdsourcing_contests (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:python_math_sim`)
- **DON'T:** Do not extrapolate equilibrium behavior or auctioneer revenue predictions interchangeably between sum-profit all-pay auctions and max-profit crowdsourcing contests under agent failures.
- **WHEN:** Evaluating auctioneer returns and agent equilibrium bids in crowdsourcing contests (winner-only utility) versus revenue-aggregating all-pay auctions with participation uncertainty.
- **WHY:** In max-profit contests the auctioneer captures only the top submission rather than the sum of all submitted bids, altering how participation failures and bid distributions translate into auctioneer payoff and strategic incentives.
- **PROOF:** arXiv:1702.04138v1 ("Agent Failures in All-Pay Auctions") separates the sum-profit model (auctioneer collects the sum of all bids) from the max-profit crowdsourcing contest model (auctioneer only obtains the winning/best submission) when deriving equilibrium properties under participation failures. ([source](http://arxiv.org/abs/1702.04138v1))

### `GAME-019` — double_and_multisided_auctions (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:lean4_math`)
- **DON'T:** Do not attempt to design a two-sided or multi-sided auction that simultaneously maximizes gain-from-trade, guarantees truthfulness, satisfies individual rationality, and runs with no deficit.
- **WHEN:** Designing clearing mechanisms for two-sided or multilateral exchanges where agents have private valuations.
- **WHY:** Myerson and Satterthwaite's impossibility theorem proves these four properties are mutually incompatible; exact gain-from-trade maximization must be relaxed (via trade reduction) to keep truthfulness, individual rationality, and no deficit.
- **PROOF:** arXiv:1911.08094v2 ("Strongly Budget Balanced Auctions for Multi-Sided Markets") cites Myerson and Satterthwaite's impossibility theorem and circumvents it via trade-reduction mechanisms that achieve only approximate gain-from-trade while preserving truthfulness and budget balance. ([source](http://arxiv.org/abs/1911.08094v2))

### `GAME-020` — double_and_multisided_auctions (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:python_math_sim`)
- **DON'T:** Do not use McAfee's (1992) double-sided auction mechanism when strict zero surplus (strong budget balance) is required alongside no deficit.
- **WHEN:** Operating a clearinghouse or market platform prohibited from retaining net fees or budget surplus across matched trades.
- **WHY:** McAfee's (1992) mechanism enforces weak budget balance (no deficit) by discarding/retaining a positive spread as surplus, violating strong budget balance.
- **PROOF:** arXiv:1911.08094v2 ("Strongly Budget Balanced Auctions for Multi-Sided Markets") notes that McAfee (1992) is truthful with no deficit, whereas Segal-Halevi et al. (2016) and the authors' multilateral generalization are required to eliminate surplus and achieve strong budget balance. ([source](http://arxiv.org/abs/1911.08094v2))

### `GAME-021` — epistemic_game_theory (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:lean4_math`)
- **DON'T:** Do not attempt to build a complete formal model of players' interactive temporal epistemic beliefs and assumptions in strategic games.
- **WHEN:** Formalizing multi-agent games where players hold higher-order beliefs about other players' beliefs and assumptions over time.
- **WHY:** Even without invoking self-reference, higher-order mutual beliefs about assumptions generate a paradox in interactive temporal assumption logic that makes completeness mathematically impossible.
- **PROOF:** arXiv:1601.06661v1 ("A Non-Self-Referential Paradox in Epistemic Game Theory") formalizes a non-self-referential paradox in interactive temporal assumption logic, proving that no complete interactive temporal assumption model exists. ([source](http://arxiv.org/abs/1601.06661v1))

### `GAME-022` — game_theory_rationality_paradoxes (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:python_math_sim`)
- **DON'T:** Do not treat classical non-isomorphic rational outcomes in canonical paradox games as the unique rational baseline or dismiss observed human play as irrational without checking probability-space isomorphic strategy mappings.
- **WHEN:** Evaluating rational play in the chain store paradox, trust game, ultimatum game, public goods game, centipede game, or iterated prisoner's dilemma.
- **WHY:** Using weaker non-isomorphic strategy-space mappings distorts the underlying probability distribution structure and locks predictions into classical game-theory paradoxes that contradict rational outcomes under structure-preserving isomorphic mappings.
- **PROOF:** arXiv:1304.5620v1 ("Isomorphic Strategy Spaces in Game Theory") demonstrates that defining strategy spaces with strong probability-space isomorphic mappings alters rational outcomes in the chain store paradox, trust game, ultimatum game, public goods game, centipede game, and iterated prisoner's dilemma, yielding rational outcomes consistent with observed human play. ([source](http://arxiv.org/abs/1304.5620v1))

### `GAME-023` — game_theory_strategy_spaces (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:python_math_sim`)
- **DON'T:** Do not construct mixed-strategy spaces using weak (non-isomorphic) mappings when computing statistical or information-theoretic properties of a game.
- **WHEN:** Analyzing mixed strategies or transforming strategy variables while evaluating Fisher information, log-likelihood functions, entropy gradients, variable-transform rank/Jacobians, or parameter-space dimensionality and volume.
- **WHY:** Weak mappings alter structural properties of the underlying probability distributions inside the mixed strategy space, causing game-theoretic calculations to diverge from probability theory on Fisher information, likelihoods, entropy gradients, Jacobians, and space dimensionality/volume.
- **PROOF:** arXiv:1304.5620v1 ("Isomorphic Strategy Spaces in Game Theory") documents that probability theory and classical game theory disagree on Fisher information, log-likelihoods, entropy gradients, transform rank/Jacobians, and parameter-space dimensionality/volume because game theory uses weak mappings rather than structure-preserving isomorphic mappings. ([source](http://arxiv.org/abs/1304.5620v1))

### `GAME-025` — multi_unit_auction_theory (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:python_math_sim`)
- **DON'T:** Do not assume large n-buyer multi-unit (k-unit) or single-unit first-price auctions automatically converge to truthfulness in the large as buyer count n grows.
- **WHEN:** Scaling single-unit or k-unit first-price auctions with n i.i.d. buyers and relying on market size to drive strategic payment manipulation to zero.
- **WHY:** The percentage change in payment achievable through strategic bidding only tends to zero as n grows large inside specific structural regimes; across boundary conditions, large multi-unit first-price auctions remain manipulable.
- **PROOF:** arXiv:2203.12042v2 ("Price Manipulability in First-Price Auctions") analyzes strategic percentage payment change across single-unit and k-unit environments with n i.i.d. buyers and identifies surprising boundary conditions where truthfulness in the large fails to hold as n grows large. ([source](http://arxiv.org/abs/2203.12042v2))

### `GAME-061` — token_auction_contracting_frictions (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:monte_carlo_quant`)
- **DON'T:** NEVER assume a blockchain token auction and a dollar auction with a dollar-denominated security yield equivalent outcomes under moral hazard.
- **WHEN:** When designing repeated auctions where payments use an endogenous, externally tradable protocol token versus fiat currency plus securities.
- **WHY:** Expected present-discounted revenue equivalence (where token auctions burn payment tokens for earlier, less volatile revenue) breaks down under moral hazard and contracting frictions: with mild contracting frictions, a dollar auction paired with a dollar-denominated security outperforms, whereas with severe contracting frictions, the token auction dominates.
- **PROOF:** Paper: "Auctions with Tokens: Monetary Policy as a Mechanism Design Choice" (arXiv:2301.13794v4), proving equivalence breaks under moral hazard and contracting frictions. ([source](http://arxiv.org/abs/2301.13794v4))

### `GAME-066` — dynamic_moral_hazard_drift_ambiguity (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:monte_carlo_quant`)
- **DON'T:** NEVER deploy steep high-powered dynamic incentives in continuous-time contracts when the action-to-output drift is ambiguous.
- **WHEN:** When both principal and agent lack precise knowledge of the production technology (drift ambiguity) and seek worst-case robust contract performance.
- **WHY:** Under drift ambiguity, principal and agent evaluate contracts against their respective worst-case drift sets; high-powered incentives become less effective under pessimistic expectations, requiring incentive compression in optimal long-run contracts to align worst-case expectations.
- **PROOF:** Paper: "Moral Hazard, Dynamic Incentives, and Ambiguous Perceptions" (arXiv:2110.15229v1). ([source](http://arxiv.org/abs/2110.15229v1))

### `GAME-069` — budget_constrained_auction_social_welfare_impossibility (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:z3_smt`)
- **DON'T:** NEVER optimize a truthful auction for unconstrained social welfare when bidders are subject to hard budget constraints.
- **WHEN:** When allocating a divisible good among n budget-constrained agents (with public or private budgets) via any truthful mechanism.
- **WHY:** Under budget constraints, no truthful mechanism can approximate unconstrained social welfare within a factor better than n (the number of agents), forcing linear degradation with market size; truthful mechanisms must instead target liquid welfare (welfare capped by each agent's budget) for constant-factor guarantees.
- **PROOF:** Paper: "Improved Efficiency Guarantees in Auctions with Budgets" (arXiv:1407.8325v3), citing the n-factor impossibility bound vs. 1.618 public-budget and 34 private-budget liquid welfare approximations. ([source](http://arxiv.org/abs/1407.8325v3))

### `GAME-180` — epistemic_game_theory (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:lean4_math`)
- **DON'T:** NEVER assume backward induction in finite perfect-information games remains coherent at off-equilibrium nodes under naive Common Knowledge of Rationality.
- **WHEN:** Proving backward-induction uniqueness or modeling belief updating at off-equilibrium nodes in multi-stage perfect-information games like Centipede.
- **WHY:** At any node ruled out by backward induction, conditioning on reaching that node contradicts the assumption that prior movers were rational, leaving continuation beliefs undefined and generating paradoxes between deductive equilibrium and observed play.
- **PROOF:** Robert Aumann (1995, 'Backward Induction and Common Knowledge of Rationality') vs Ken Binmore / Robert Rosenthal's (1981) Centipede Game: if a player reaches a late decision node that backward induction forbids, the antecedent 'common knowledge of rationality' is falsified at that node, collapsing material Bayesian conditioning unless counterfactual belief revision or substantive rationality is explicitly modeled. ([source](http://ma.huji.ac.il/raumann/pdf/36.pdf))

### `GAME-183` — combinatorial_auctions_vcg (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:python_math_sim`)
- **DON'T:** NEVER assume Vickrey-Clarke-Groves (VCG) auction revenue increases monotonically with bidder entry or higher bids in combinatorial package auctions.
- **WHEN:** Designing or proving revenue and monotonicity properties for multi-item combinatorial VCG auctions where bidders value bundles as complements.
- **WHY:** Because VCG charges each winner only the externality imposed on others' next-best allocation, complementary package bids by losing competitors can cancel out marginal externalities and drive equilibrium payments below the core to zero.
- **PROOF:** Lawrence Ausubel & Paul Milgrom (2004/2006, 'The Lovely but Lonely Vickrey Auction'): when goods are complements (violating the gross substitutes condition), adding a third competing bidder or increasing losing bids can alter opportunity-cost externalities such that VCG seller revenue collapses all the way to zero. ([source](https://milgrom.people.stanford.edu/wp-content/uploads/2005/12/Lovely-but-Lonely-Vickrey-Auction-072404a.pdf))

### `GAME-188` — mechanism_design_correlated_types (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:python_math_sim`)
- **DON'T:** NEVER assume private information rents remain strictly positive or independent of mechanism design when agents' valuation distributions are correlated.
- **WHEN:** Bounding information rents or proving revenue equivalence in Bayesian mechanism design whenever types are not statistically independent.
- **WHY:** Even arbitrarily weak correlation allows the mechanism designer to construct truth-inducing conditional side bets that punish misreporting in expectation while keeping truthful expected transfers equal to zero, wiping out all buyer information rent.
- **PROOF:** Jacques Cremer & Richard McLean (1985, 1988, reviewed in Klemperer 1999, Nuffield College): proved that whenever bidders' joint belief matrix satisfies a full-rank correlation condition, a designer can attach zero-expectation side-bet lotteries conditioned on opponents' reports to achieve full (100%) surplus extraction under Bayesian IC and interim IR. ([source](https://www.nuffield.ox.ac.uk/economics/papers/1999/w12/ectheorya.pdf))

### `GAME-074` — bankruptcy_sale_appeal (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER appeal a Chapter 11 bankruptcy court asset sale order without first obtaining a stay pending appeal.
- **WHEN:** When contesting a bankruptcy court-approved sale of estate property under 11 U.S.C. § 363 to a good-faith purchaser.
- **WHY:** Under 11 U.S.C. § 363(m), appellate review of a court-approved estate sale is statutorily barred whenever the purchaser acted in good faith and no party obtained a stay pending appeal, causing the appeal to be dismissed as statutorily moot regardless of underlying merits.
- **PROOF:** Pradeep Rai v. Derek Henderson (In re VCR I, L.L.C.), No. 19-60163 (5th Cir. Dec. 19, 2019), citing In re Sneed Shipbuilding, Inc., 916 F.3d 405, 409-10 (5th Cir. 2019). ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `GAME-082` — bankruptcy_stay_appeal_mootness (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER assume disbursing all remaining bankruptcy estate assets to a creditor automatically moots an opponent's appeal of a stay-relief order.
- **WHEN:** When a creditor obtains relief from the 11 U.S.C. § 362(a) automatic stay and receives disbursement of all remaining estate assets before an appeal is resolved.
- **WHY:** Full disbursement of remaining estate assets to the prevailing creditor does not automatically render an opponent's appeal of the underlying § 362(a) stay-relief order moot, leaving the disbursement recipient exposed to ongoing appellate review.
- **PROOF:** Mission Product Holdings, Inc. v. Schleicher & Stebbins Hotels, L.L.C. (In re Old Cold, LLC), No. 19-9004 (1st Cir. Oct. 1, 2020) (rejecting S & S's argument that debtor's disbursement of all remaining estate assets mooted Mission's challenge to the stay-relief order). ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `GAME-086` — auction_credit_settlement (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER structure multi-license auction credit settlements using promissory notes signed solely by bidding subsidiaries without constructive-fraudulent-transfer safeguards.
- **WHEN:** When an auctioneer awards high-value spectrum or regulatory licenses on deferred credit terms to special-purpose subsidiary bidders.
- **WHY:** In Chapter 11 reorganization, the subsidiary debtors can challenge the subsidiary-signed promissory notes as constructive fraudulent transfers under 11 U.S.C. § 548, avoiding nearly the entire auction debt ($894 million of a $954 million obligation) while retaining the auctioned licenses.
- **PROOF:** In re GWI PCS 1 Inc., 230 F.3d 788 (5th Cir. 2000), affirming a reorganization plan that avoided ~$894M of GWI PCS subsidiaries' $954M FCC spectrum-auction notes under 11 U.S.C. § 548 while debtors retained the 14 licenses. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `GAME-172` — empty_voting_decoupling (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER assume record-date voting power implies positive economic exposure or aligned incentives toward maximizing target share value.
- **WHEN:** Modeling shareholder vote probabilities in contested M&A transactions or activist proxy fights.
- **WHY:** Investors can borrow shares solely across the record date or hedge with short sales and swaps, creating "empty voters" with zero or even negative net economic ownership who can sway corporate elections without bearing losses from a value-destructive vote.
- **PROOF:** Henry T. C. Hu & Bernard S. Black, "The New Vote Buying: Empty Voting and Hidden (Morphable) Ownership," 79 S. Cal. L. Rev. 811 (2006) & 61 Bus. Law. 1011 (2006). ([source](https://www.ecgi.global/publications/working-papers/empty-voting-and-hidden-morphable-ownership-taxonomy-implications-and))

### `GAME-174` — sovereign_debt_restructuring (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER treat a sovereign bond's pari passu clause as mere legal ranking protection that permits paying restructured creditors while stiffing NY-law holdouts.
- **WHEN:** Designing a coercive sovereign debt exchange on New York-law bonds containing "at least equally" pari passu language.
- **WHY:** Courts can enforce "at least equally" pari passu clauses via equitable injunctions prohibiting payments to consenting exchange bondholders unless holdout vulture funds are simultaneously paid 100% of principal and interest.
- **PROOF:** NML Capital, Ltd. v. Republic of Argentina (SDNY / 2d Cir.): courts read "at least equally" pari passu language in Argentina's 1994 FAA to bar paying 93% exchange holders unless ~7% holdouts were paid 100% concurrently. ([source](https://www.cliffordchance.com/content/dam/cliffordchance/briefings/2014/07/sovereign_debt_restructuring_nml_capital_2__argentina-0.pdf))

### `GAME-176` — sovereign_debt_restructuring (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER include an uncapped Rights Upon Future Offers (RUFO) parity clause in a sovereign debt exchange when holdout litigation remains unresolved.
- **WHEN:** Structuring creditor sweeteners to achieve >90% participation in a distressed sovereign bond swap.
- **WHY:** An active RUFO clause turns into a self-imposed settlement trap: offering holdouts better terms triggers mandatory multi-billion-dollar repricing across the entire restructured pool, paralyzing negotiated resolution until the clause expires.
- **PROOF:** Argentina 2005 & 2010 Exchange Prospectuses (RUFO expiring Dec 31, 2014): obligated Argentina to match any better holdout terms for the 93% who took ~30 cents on the dollar, deadlocking NML Capital settlement until RUFO expired for the 2016 deal. ([source](https://restructuring.weil.com/case-overviews/second-circuit-construes-pari-passu-clause-in-argentine-bond-issuance-but-the-saga-continues/))

### `GAME-200` — common_value_bidding (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER prune dominated intermediate bids in adverse-selection negotiations unless you also complete the conditional expectation update on acceptance
- **WHEN:** When bidding or making take-it-or-leave-it offers where counterparty acceptance reveals their private valuation does not exceed your offer
- **WHY:** Partial sophistication hurts: eliminating dominated intermediate bids pushes a bidder to an all-in corner bid (e.g., 99 instead of 0), inflicting strictly larger expected losses than naive mid-range heuristic bids when conditional adverse selection is ignored.
- **PROOF:** Charness and Levin (2005, 12,360 lab bidding observations across 100VT/4VT/2VT) found 63%-80% positive overbidding even in an individual-choice takeover task; in 2VT, partially sophisticated bidders who ruled out intermediate bids and bid 99 instead of 0 lost 24.75 on average vs 17 for naive bidders in 100VT, and starting with 100VT yielded a negative zero-bid learning trend. ([source](http://www.johncbutler.com/Curses/origin_012405.pdf))

### `GAME-202` — sovereign_debt_restructuring (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER treat boilerplate pari passu clauses in foreign-law sovereign bonds as symbolic ranking language during partial debt restructurings.
- **WHEN:** When a sovereign issuer restructures New York-law bonds via a partial exchange offer while leaving non-tendering holdouts unpaid through U.S. clearing agents.
- **WHY:** New York courts can construe pari passu as a ratable-payment covenant and bind third-party trustees and paying agents under active-concert contempt liability, blocking payments to the 90%+ cooperative creditors and forcing a technical default.
- **PROOF:** In NML Capital Ltd. v. Argentina (Second Circuit Aug 2013; U.S. Supreme Court cert. denied June 2014), U.S. courts enjoined Argentina from paying coupon interest due June 30, 2014 on its 2005/2010 restructured bonds (93% of $80B+ defaulted debt) unless holdout NML Capital received 100% ratable payment. ([source](https://www.cliffordchance.com/content/dam/cliffordchance/briefings/2014/07/sovereign_debt_restructuring_nml_capital_2__argentina-0.pdf))

### `GAME-203` — sovereign_debt_restructuring (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT grant multi-year Rights Upon Future Offers (RUFO) parity clauses to consenting bondholders while an unrestrained holdout tranche remains outstanding.
- **WHEN:** When a sovereign debt exchange achieves under 100% participation and uses a future-offer sweetener clause to persuade creditors to accept a haircut.
- **WHY:** A RUFO clause converts any voluntary holdout settlement into a mandatory retroactive payout across the entire restructured debt stock, erasing the debtor's settlement zone and paralyzing negotiations until the RUFO sunset date.
- **PROOF:** Argentina's 2005 and 2010 exchange bonds (93% participation) included a RUFO clause through end-2014 alongside its Lock Law; settling up to $15B in holdout claims after the June 2014 U.S. Supreme Court denial threatened tens of billions in matching liabilities, forcing Argentina into default. ([source](https://www.cliffordchance.com/content/dam/cliffordchance/briefings/2014/07/sovereign_debt_restructuring_nml_capital_2__argentina-0.pdf))

### `GAME-191` — buyer_psychology_indecision (`DIAMOND-S3` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** NEVER escalate FOMO urgency, extra ROI claims, or feature options once an enterprise buyer exhibits moderate-to-high indecision.
- **WHEN:** Late-stage deals stalling despite validated pain, where buyers repeatedly ask for extra demos, edge-case data, or more time.
- **WHY:** Indecisive buyers are paralyzed by Fear of Messing Up (FOMU) and commission bias—they bear asymmetric career downside for choosing wrong versus doing nothing; piling on urgency or more capabilities expands cognitive surface area and triggers total freeze.
- **PROOF:** Matthew Dixon and Ted McKenna's JOLT Effect study analyzing over 2.5 million recorded sales conversations found 40% to 60% of qualified pipeline ends in no decision, 56% of inaction losses occur when buyers wanted to change but froze from indecision (present in 87% of calls), and high indecision collapses win rates from 45–55% down to under 6%. ([source](https://challengerinc.com/losing-to-customer-indecision/))

### `GAME-193` — crisis_hostage_negotiation (`DIAMOND-S3` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT deploy coercive tactical harassment or armored demonstrations immediately after a negotiated concession or partial release
- **WHEN:** Following partial compliance, hostage releases, or rapport breakthroughs during a tense standoff
- **WHY:** Coercive punishment immediately following cooperation teaches the trapped counterparty that concessions are rewarded with escalation rather than safety; it destroys the negotiator's personal credibility, locks remaining subjects into apocalyptic or zero-sum paranoia, and makes further voluntary surrenders irrational from inside the perimeter.
- **PROOF:** DOJ Report to the Deputy Attorney General on the Events at Waco, Texas, Executive Summary (Oct 8, 1993): After FBI negotiators secured exits of children and adults from David Koresh and Steve Schneider, HRT deployed night spotlights, loud music, and armored vehicles crushing cars and building berms, eroding negotiator credibility before the fatal April 19, 1993 tear gas assault. ([source](https://www.justice.gov/archives/publications/waco/report-deputy-attorney-general-events-waco-texas-executive-summary))

### `GAME-005` — all_pay_auctions (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:python_math_sim`)
- **DON'T:** Do not apply standard zero-failure all-pay auction equilibrium strategies when participating agents have a non-zero probability of failing to participate.
- **WHEN:** Modeling or running human or agent all-pay auctions and crowdsourcing contests where invited players can fail to submit or participate.
- **WHY:** Uncertain participation reshapes expected competition and bid shading in equilibrium, causing standard always-participating all-pay predictions to misestimate equilibrium bids and auctioneer revenue.
- **PROOF:** arXiv:1702.04138v1 ("Agent Failures in All-Pay Auctions") models participation failures in all-pay auctions and characterizes distinct symmetric and unique equilibria for both sum-profit and max-profit crowdsourcing models that differ from always-participating equilibria. ([source](http://arxiv.org/abs/1702.04138v1))

### `GAME-007` — all_pay_auctions (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:python_math_sim`)
- **DON'T:** Do not assume players will truthfully report their own participation probability or leave rival participation-probability interference unmodeled in all-pay auctions with agent failures.
- **WHEN:** Designing all-pay auctions or multi-agent contests where participation probabilities are self-reported or susceptible to external/rival interference.
- **WHY:** Agents gain strategic leverage by misreporting their own participation likelihood or altering rivals' participation chances, distorting equilibrium bidding away from honest-participation baselines.
- **PROOF:** arXiv:1702.04138v1 ("Agent Failures in All-Pay Auctions") analyzes strategic participation interventions and demonstrates that both misreporting one's own probability of participating and influencing another player's participation chances shift equilibrium strategies. ([source](http://arxiv.org/abs/1702.04138v1))

### `GAME-009` — attacker_defender_resource_asymmetry (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:python_math_sim`)
- **DON'T:** Do not assume equal marginal payoff scaling between defender hardening budgets and attacker targeting resources in cascading-failure infrastructure defense games.
- **WHEN:** When modeling defender-attacker budget tradeoffs or projecting resilience gains under escalating adversarial capability in networked power-station defense games.
- **WHY:** Because cascading failures amplify localized outages across downstream consumers, additional targeting resources yield disproportionately larger payoff gains to the attacker than equivalent hardening resources yield to the defender.
- **PROOF:** arXiv:1401.1086v1 ('Power Grid Defense Against Malicious Cascading Failure') demonstrates empirically on a real-world power grid network that the cascading-failure game structurally favors the attacker, who benefits more from increased resources than the defender. ([source](http://arxiv.org/abs/1401.1086v1))

### `GAME-010` — auction_mechanism_design (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:python_math_sim`)
- **DON'T:** Do not assume a first-price auction is truthful or immune to strategic manipulation merely because it possesses credibility.
- **WHEN:** Designing or deploying single-unit or k-unit first-price auctions (including blockchain fee markets) where auctioneer credibility is prioritized.
- **WHY:** First-price pricing is inherently non-truthful; strategic bidding yields measurable percentage payment reductions, which induces market instability and allocative inefficiencies despite credibility.
- **PROOF:** arXiv:2203.12042v2 ("Price Manipulability in First-Price Auctions") notes that while first-price auctions uniquely possess properties like credibility, they are inherently non-truthful, enabling strategic buyers to achieve nonzero percentage changes in payment (a metric adopted from bitcoin fee-design markets). ([source](http://arxiv.org/abs/2203.12042v2))

### `GAME-062` — non_cash_auction_full_upfront_payment (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:python_math_sim`)
- **DON'T:** NEVER mandate 100% upfront cash payment in spectrum-trading auctions when secondary users face liquidity constraints.
- **WHEN:** When primary users auction dynamic spectrum access in cognitive radio networks to secondary users who generate revenue only after spectrum utilization.
- **WHY:** Requiring full upfront cash payment blocks liquidity-constrained potential buyers from participating in the auction, shrinking competition and capping the primary user's expected income relative to a down-payment plus post-utilization installment financing contract.
- **PROOF:** Paper: "Non-Cash Auction for Spectrum Trading in Cognitive Radio Networks: A Contract Theoretical Model with Joint Adverse Selection and Moral Hazard" (arXiv:1709.08317v1). ([source](http://arxiv.org/abs/1709.08317v1))

### `GAME-063` — joint_adverse_selection_moral_hazard_bounds (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:python_math_sim`)
- **DON'T:** NEVER calibrate a financed non-cash spectrum auction using a single-asymmetry model of only adverse selection or moral hazard.
- **WHEN:** When an auctioneer offers down-payment plus installment financing without observing either the buyer's financial status or revenue capability.
- **WHY:** Unobserved financial status causes adverse selection while unobserved revenue-making capability causes moral hazard; solving either asymmetry alone yields only the upper and lower bounds of the true joint-asymmetry contract, mispricing contract terms.
- **PROOF:** Paper: "Non-Cash Auction for Spectrum Trading in Cognitive Radio Networks: A Contract Theoretical Model with Joint Adverse Selection and Moral Hazard" (arXiv:1709.08317v1), showing single-asymmetry cases act only as upper and lower bounds. ([source](http://arxiv.org/abs/1709.08317v1))

### `GAME-064` — model_based_policy_winners_curse (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:ml_eval_repro`)
- **DON'T:** NEVER use model-based counterfactual policy evaluation to certify learned matching or decision policies, even with sample splitting and randomization.
- **WHEN:** When evaluating a learned assignment or decision policy (such as refugee matching) by inferring counterfactuals from an estimated outcome model.
- **WHY:** The winner's curse induces severe upward optimism bias that persists even when models are accurate, stable, and calibrated, historical treatment assignment is randomized, the model family is well-specified, and sample splitting is used—producing ~60% spurious gains where the true effect is zero.
- **PROOF:** Paper: "Winner's Curse Drives False Promises in Data-Driven Decisions" (arXiv:2602.08892v2), auditing 55 Management Science papers (53 flawed) and demonstrating ~60% spurious gains at zero true effect. ([source](http://arxiv.org/abs/2602.08892v2))

### `GAME-065` — quantum_sealed_bid_auction_attacks (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:crypto_poc_script`)
- **DON'T:** NEVER deploy existing pure quantum sealed-bid auction protocols assuming their published security claims prevent bid disclosure.
- **WHEN:** When running quantum sealed-bid auctions exposed to participant attacks, non-participant eavesdroppers, or bidder collusion.
- **WHY:** Published security claims across a family of existing quantum sealed-bid auction protocols are incorrect: participant attacks, non-participant attacks, and participant collusion attacks compromise sealed-bid secrecy with bounded positive eavesdropper success probability.
- **PROOF:** Paper: "Quantum and semi-quantum sealed-bid auction: Vulnerabilities and advantages" (arXiv:2108.06388v1), refuting prior security claims and bounding eavesdropper success probability. ([source](http://arxiv.org/abs/2108.06388v1))

### `GAME-067` — quantum_auction_disjunction_occupancy_leak (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:crypto_poc_script`)
- **DON'T:** NEVER instantiate an auctioneer-free quantum sealed-bid auction or secure-summation reduction with its published disjunction routine.
- **WHEN:** When executing single-item first-price quantum sealed-bid auctions or reducing secure multi-party summation to an auctioneer-free auction.
- **WHY:** As published, the disjunction subroutine of existing auctioneer-free quantum auctions leaks bid occupancy counts, breaking bid privacy and perfect privacy against colluding semi-honest parties unless patched with a one-line subroutine modification.
- **PROOF:** Paper: "On the generic structures of the protocols for quantum auction and quantum summation and their relation" (arXiv:2606.27693v3), identifying the occupancy-count leak in the published disjunction subroutine. ([source](http://arxiv.org/abs/2606.27693v3))

### `GAME-068` — quantum_summation_auction_adaptive_bid (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:crypto_poc_script`)
- **DON'T:** NEVER allow dynamic or unfixed query sets when implementing a sealed-bid auction via quantum summation reductions.
- **WHEN:** When realizing a single-item first-price sealed-bid auction from randomized-input quantum summation and composite-key search.
- **WHY:** Because each query physically consumes the bidders' quantum encodings, an unfixed query schedule allows a bidder to adapt its effective bid undetected during execution; a fixed query set is required to restore sealed bidding.
- **PROOF:** Paper: "On the generic structures of the protocols for quantum auction and quantum summation and their relation" (arXiv:2606.27693v3). ([source](http://arxiv.org/abs/2606.27693v3))

### `GAME-070` — dynamic_risk_moral_hazard_quadratic_variation (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:monte_carlo_quant`)
- **DON'T:** NEVER deploy output-only linear principal-agent contracts when the agent dynamically chooses volatility components of the output.
- **WHEN:** When contracting under CARA preferences with an agent who controls unobservable volatility components of a continuously observed output process.
- **WHY:** Continuous output observation reveals quadratic variation of output without identifying individual volatility choices, creating risk-management moral hazard; omitting quadratic variation and cross-variations with contractible risk sources—unlike fixed-volatility Holmström-Milgrom models—causes significant efficiency loss.
- **PROOF:** Paper: "Moral Hazard in Dynamic Risk Management" (arXiv:1406.5852v2), demonstrating significant efficiency loss when omitting the quadratic variation component. ([source](http://arxiv.org/abs/1406.5852v2))

### `GAME-071` — significance_filter_magnitude_bias (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:python_math_sim`)
- **DON'T:** NEVER take raw unshrunk parameter magnitude estimates from studies or experiments filtered solely for statistical significance.
- **WHEN:** When interpreting or acting on effect-size estimates selected because they crossed a statistical significance threshold, especially in low-power regimes.
- **WHY:** Frequentist unbiasedness holds only unconditionally before data are observed; conditioning on statistical significance truncates the sampling distribution and inflates estimated magnitudes (the winner's curse), with relative magnitude bias proven to be a strictly decreasing function of statistical power unless appropriate shrinkage is applied.
- **PROOF:** The Significance Filter, the Winner's Curse and the Need to Shrink — mathematical proof that conditioning on significance induces positive relative magnitude bias that increases as statistical power decreases ([source](http://arxiv.org/abs/2009.09440v1))

### `GAME-072` — post_selection_ci_undercoverage (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:python_math_sim`)
- **DON'T:** DO NOT use standard unadjusted frequentist confidence intervals for parameters selected via a significance filter when statistical power is below 50%.
- **WHEN:** Whenever constructing or relying on nominal frequentist confidence intervals after filtering results for statistical significance in tests with less than 50% statistical power.
- **WHY:** Frequentist coverage guarantees apply only before the data are observed; once an estimate is conditioned on passing a significance threshold, the post-selection conditional distribution shifts away from nominal coverage and is mathematically proven to cause the usual confidence interval to undercover whenever power is under 50%.
- **PROOF:** The Significance Filter, the Winner's Curse and the Need to Shrink — theorem proving the usual frequentist confidence interval undercovers when statistical power is less than 50% ([source](http://arxiv.org/abs/2009.09440v1))

### `GAME-073` — empirical_winner_selection_bias (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:python_math_sim`)
- **DON'T:** NEVER treat the raw observed performance or standard uncertainty intervals of the empirically top-ranked candidate as valid population inference.
- **WHEN:** When selecting the best-performing treatment, demographic subgroup, policy, ML model, top-k set, or near-winner based on empirical performance across competing alternatives.
- **WHY:** Selecting the empirical winner (or top-k candidates) conditions on the maximum of noisy estimators across competing alternatives with potentially arbitrary dependencies, biasing the observed winner's performance upward via selection bias and rendering standard uncertainty measures invalid without a selection-adaptive method such as the zoom correction.
- **PROOF:** A Flexible Defense Against the Winner's Curse — establishes that cherry-picking the empirical winner biases observed performance upward and invalidates standard uncertainty measures across parametric/nonparametric settings and arbitrarily dependent candidates ([source](http://arxiv.org/abs/2411.18569v1))

### `GAME-095` — signaling_refinement_existence (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:lean4_math`)
- **DON'T:** NEVER require Perfect Sequential Equilibrium existence as a universal selection rule across general signaling games.
- **WHEN:** Selecting equilibrium refinements in finite or asymmetric-information signaling games such as patent licensing negotiations.
- **WHY:** Although Perfect Sequential Equilibrium ("never a weak best response") filters more aggressively than Divine Equilibrium, Grossman & Perry (1986) and Beggs (1992) prove by counterexample that PSE can fail to exist entirely, whereas Divine Equilibrium is guaranteed to exist in every signaling game (Banks & Sobel 1987, Theorem 2).
- **PROOF:** Grossman and Perry (1986, J. Economic Theory 39(1):97-119, Section 4 non-existence counterexample) and Beggs (1992, Int. J. Industrial Organization 10(2):171-191, patent licensing under asymmetric information) vs. Banks and Sobel (1987, Econometrica, Theorem 2). ([source](https://economics.stackexchange.com/questions/145/when-does-the-divine-equilibrium-refinement-coincide-with-that-of-perfect-sequen))

### `GAME-099` — equilibrium_perturbation_proofs (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:lean4_math`)
- **DON'T:** NEVER construct a profitable consumer-attracting deviation at the exact tangent slope h = f'(n*theta_hat) when utility f is strictly concave.
- **WHEN:** Proving Nash equilibrium characterization f'(n*theta*) = alpha via marginal price-attribute package deviations (p + h*Delta_theta, theta_hat + Delta_theta) under increasing strictly concave f.
- **WHY:** By strict concavity of f, f(theta_hat' + (n-1)*theta_hat) - f(n*theta_hat) < f'(n*theta_hat)*Delta_theta for any nonzero Delta_theta, so pricing at the boundary slope f'(n*theta_hat) strictly lowers consumer utility regardless of deviation sign; h must lie strictly inside the open interval between alpha and f'(n*theta_hat) with small matching-sign Delta_theta.
- **PROOF:** Proof error in Appendix A, Proposition 1 of Besley and Ghatak (2007), where (p + f'(n*theta_hat)*Delta_theta, theta_hat + Delta_theta) fails consumer strict preference for strictly concave f. ([source](https://economics.stackexchange.com/questions/27695/nash-equilibrium-mistake-in-proof-of-paper))

### `GAME-102` — receiver_randomization_dominance (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:lean4_math`)
- **DON'T:** NEVER prescribe mixed-strategy randomization for a risk-neutral receiver in a continuous-action signaling game against strictly risk-averse senders expecting higher payoff.
- **WHEN:** Solving for receiver-optimal sequential equilibria when senders have strictly concave increasing utility u(a), the receiver has linearly decreasing utility in a, and action space A on the positive real line is continuous.
- **WHY:** By sender risk aversion (Jensen's inequality), the certainty-equivalent action a'''' yielding the same expected sender utility as randomizing over a' and a'' lies strictly below the expected action a'''; shifting all probability mass onto deterministic a'''' preserves sender incentives while strictly increasing the risk-neutral receiver's payoff.
- **PROOF:** Sequential-equilibrium contradiction showing any mixed response (sigma_R^m(a') > 0, sigma_R^m(a'') > 0) is strictly dominated for a risk-neutral receiver by pure action a'''' < a''' preserving sender expected utility u(a''''). ([source](https://economics.stackexchange.com/questions/326/when-should-a-receiver-randomize-across-actions-in-a-signaling-game))

### `GAME-181` — equilibrium_existence (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:lean4_math`)
- **DON'T:** NEVER apply Kakutani's or Glicksberg's fixed-point theorem to claim Nash equilibrium existence when payoffs jump discontinuously at ties or boundaries.
- **WHEN:** Proving existence of pure or mixed Nash equilibria in price competition, spatial Hotelling models, or auctions with discontinuous tie-breaking rules.
- **WHY:** Discontinuous payoffs break the closed-graph (upper hemicontinuity) requirement of Kakutani's theorem and the continuity requirement of Glicksberg's mixed-extension theorem, so limit profiles of finite approximations need not be equilibria.
- **PROOF:** Dasgupta & Maskin (1986) and Philip Reny (1999) better-reply security framework (reviewed in Tian, Texas A&M): in Bertrand price competition or timing games with tie-breaking jumps, best-response correspondences fail upper hemicontinuity and pure-strategy argmax sets can be empty, requiring diagonal/transfer continuity or better-reply security instead of standard Kakutani hypotheses. ([source](http://people.tamu.edu/~gtian/On%20the%20Existence%20of%20Nash%20Equilibrium%20in%20Discontinuous%20Games.pdf))

### `GAME-182` — equilibrium_existence (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:lean4_math`)
- **DON'T:** NEVER infer Nash equilibrium existence over unbounded or open strategy spaces without proving coercivity or compactification bounds on best responses.
- **WHEN:** Formulating games with infinite, open, or unbounded action sets such as uncapped bidding, capacity, or timing choices.
- **WHY:** Without compactness of strategy spaces or an explicit coercivity condition confining best responses to a compact subset, maximizing sequences escape to the boundary or infinity and fixed-point theorems fail completely.
- **PROOF:** Glicksberg-Fan fixed-point counterexamples on non-compact domains (lecture notes by Xiang Sun, 2015): in a two-player game on [0, infinity) where each player wants to pick a strictly larger number than their opponent, best-response correspondences drift to infinity without attaining a supremum, violating compactness and leaving no Nash equilibrium. ([source](https://www.xiangsun.org/wp-content/uploads/2013/02/notes-2015-game.pdf))

### `GAME-184` — combinatorial_auctions_vcg (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:python_math_sim`)
- **DON'T:** NEVER claim VCG or Generalized Vickrey Auctions are coalition-proof or false-name-proof in anonymous multi-item combinatorial settings.
- **WHEN:** Deploying or specifying VCG combinatorial auctions in open or internet environments without strict identity verification and anti-collusion rules.
- **WHY:** VCG truthfulness only protects against unilateral misreports under fixed bidder identities; losing coalitions or a single agent splitting bids across sybil/shill accounts can manipulate marginal externalities to lower winning prices or extract surplus.
- **PROOF:** Makoto Yokoo, Yuko Sakurai & Shigeo Matsubara (AAAI 2000; Games and Economic Behavior 2004): proved it is impossible for any combinatorial auction protocol to be simultaneously Pareto-efficient and false-name-proof, and exhibited exact GVA counterexamples where a single bidder splits demand across two fictitious identities to slash total payment. ([source](https://cdn.aaai.org/AAAI/2000/AAAI00-017.pdf))

### `GAME-185` — mechanism_design_budgets (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:python_math_sim`)
- **DON'T:** NEVER apply quasilinear VCG truthfulness and Pareto-efficiency proofs when bidders face hard private financial budget constraints.
- **WHEN:** Designing auctions or allocation mechanisms (such as ad-slot or spectrum markets) where buyers have hard spending caps.
- **WHY:** Hard budget limits introduce infinite marginal disutility of money above the cap, destroying quasilinearity and causing VCG payments calculated from marginal externalities to exceed a bidder's available cash.
- **PROOF:** Shahar Dobzinski, Ron Lavi & Noam Nisan (FOCS 2008 / GEB 2012, 'Multi-unit Auctions with Budget Limits'): proved that VCG fails incentive compatibility and individual rationality under budget caps, and established an impossibility theorem showing no deterministic incentive-compatible multi-unit auction is always Pareto-optimal when budgets are private. ([source](https://www.cs.huji.ac.il/~noam/focs-budget.pdf))

### `GAME-186` — auction_theory_ret (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:python_math_sim`)
- **DON'T:** NEVER invoke the Revenue Equivalence Theorem to equate first-price and second-price auction revenues when bidders are risk-averse.
- **WHEN:** Comparing expected seller revenue across sealed-bid first-price and second-price/ascending auction formats in empirical or theoretical models.
- **WHY:** In a first-price auction, raising one's bid slightly trades a small drop in winning surplus for a higher probability of winning, acting as insurance against losing, whereas second-price dominant-strategy bidding offers no such risk-hedging benefit.
- **PROOF:** Eric Maskin & John Riley (1984, Econometrica; UCLA research notes): proved that when bidders exhibit constant or decreasing absolute risk aversion, equilibrium bids in a first-price sealed-bid auction are strictly higher than under risk neutrality, causing first-price auctions to strictly revenue-dominate second-price and English auctions. ([source](http://www.econ.ucla.edu/riley/research/asyRES.PDF))

### `GAME-187` — auction_theory_ret (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:python_math_sim`)
- **DON'T:** NEVER extrapolate Revenue Equivalence from Independent Private Values to affiliated or common-value auctions where format leaks information.
- **WHEN:** Designing or modeling auctions for mineral rights, spectrum, financial assets, or other items with correlated or common valuation components.
- **WHY:** Affiliated signals link each bidder's payment to opponents' private information; concealing competitor signals in sealed-bid formats forces bidders to shade bids more aggressively against the winner's curse, breaking revenue invariance across formats.
- **PROOF:** Paul Milgrom & Robert Weber (1982, Econometrica, 'A Theory of Auctions and Competitive Bidding'): proved the Linkage Principle for affiliated signals, showing expected seller revenue obeys English (open ascending) >= Second-Price Sealed-Bid >= First-Price Sealed-Bid because public dropout observations mitigate the winner's curse. ([source](https://www.cs.princeton.edu/courses/archive/spr10/cos444/papers/milgrom_weber82.pdf))

### `GAME-189` — repeated_games_folk_theorem (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:lean4_math`)
- **DON'T:** NEVER apply the Fudenberg-Maskin discounted Folk Theorem for n >= 3 players without verifying full dimensionality of the feasible payoff set.
- **WHEN:** Proving that patient players can sustain any individually rational payoff vector as a subgame-perfect equilibrium in n-player repeated games.
- **WHY:** Without full n-dimensionality of feasible payoffs, punishment phases cannot simultaneously penalize a lone deviator while granting strictly higher continuation payoffs to the punishers, causing punisher incentive compatibility to collapse.
- **PROOF:** Drew Fudenberg & Eric Maskin (1986, Econometrica, Example 3, analyzed in Lones Smith's NEU1 notes): in a three-player game where every outcome yields identical payoffs to all three players, the feasible payoff set lies on a 1D line (empty interior in R^3), making it impossible to reward punishers relative to a deviator and blocking strictly individually rational SPNE payoffs. ([source](https://users.ssc.wisc.edu/~lsmith9/wp-content/uploads/2016/12/NEU1.pdf))

### `GAME-190` — matching_markets (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:python_math_sim`)
- **DON'T:** NEVER treat Gale-Shapley Deferred Acceptance as dominant-strategy incentive compatible for both sides of a two-sided matching market.
- **WHEN:** Designing two-sided clearinghouses (school choice, medical residency, labor markets) using Deferred Acceptance and claiming full strategy-proofness.
- **WHY:** Stability pins down a lattice of core matchings where the receiving side faces a trade-off against the proposing side's optimal match, creating strict incentives for receivers to misreport capacity or truncate acceptable partners to force a more preferred stable matching.
- **PROOF:** Alvin Roth (1982, Mathematics of Operations Research, 'The Economics of Matching: Stability and Incentives'): proved that no stable matching mechanism can make truth-telling a dominant strategy for all agents on both sides simultaneously; under Proposer-Optimal DA, only the proposing side is strategy-proof while receiving hospitals/colleges can strictly improve outcomes by truncating preference lists. ([source](https://stanford.edu/~alroth/papers/1982_MOR_EconomicsOfMatching.pdf))

### `GAME-029` — restructuring_support_agreements (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** Do not enter Chapter 11 with contested secured debt classes without first executing a binding Support Agreement covering the statutory supermajority of secured notes and bank credit claims.
- **WHEN:** Preparing a Chapter 11 reorganization across multiple senior secured debt classes (secured bonds and credit agreements).
- **WHY:** Chapter 11 plan confirmation requires at least two-thirds in dollar amount acceptance from impaired voting classes; failing to lock in >2/3 of secured noteholders and 100% of credit agreement lenders pre-filing leaves the reorganization exposed to blocking holdout creditors.
- **PROOF:** Granite Broadcasting Corp. (2006-12-13 Form 8-K): On its December 11, 2006 Chapter 11 filing date, the Company entered a Support Agreement with holders of more than two-thirds of the principal amount of its 9 3/4% Senior Secured Notes Due 2010 and 100% of its Existing Credit Agreement Claims, binding them to vote in favor of the proposed reorganization plan. ([source](https://www.sec.gov/Archives/edgar/data/839621/000110465906081239/a06-25579_18k.htm))

### `GAME-075` — antitrust_pleading_restraint (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT plead a municipal or subcontractor exclusivity contract as sufficient Sherman Act § 1 proof without alleging an unreasonable restraint on trade.
- **WHEN:** When challenging a municipal-subcontractor self-allocation agreement under 15 U.S.C. § 1 in federal civil litigation.
- **WHY:** Merely asserting that an allocation contract provides direct evidence of an agreement to restrain trade fails to state a claim upon which relief can be granted if the complaint fails to plead facts establishing that the restraint on trade is unreasonable.
- **PROOF:** Always Towing & Recovery, Inc. v. City of Milwaukee, No. 20-3261 (7th Cir. June 24, 2021) (affirming dismissal of Sherman Act § 1 claims over towing and abandoned-vehicle scrap metal allocation with Miller Compressing Co.). ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `GAME-076` — double_jeopardy_bid_rigging (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER assume a prior trial for bid-rigging shields conspirators from subsequent Sherman Act § 1 indictments on different projects.
- **WHEN:** When contractors face sequential federal antitrust prosecutions for rigging bids across distinct construction projects or facilities.
- **WHY:** Double jeopardy does not bar a subsequent 15 U.S.C. § 1 prosecution when the government establishes that the later-charged project bid-rigging constitutes a separate conspiracy rather than part of the previously tried conspiracy.
- **PROOF:** In re Grand Jury Proceedings, 797 F.2d 1377 (6th Cir. July 31, 1986) (affirming denial of double jeopardy dismissal for Lord Electric Co. on Spurlock Generating Station Unit II); United States v. Sargent Electric Co., 785 F.2d 1123 (3d Cir. Apr. 18, 1986) (reversing double jeopardy dismissal). ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `GAME-077` — bid_rigging_mail_fraud_stacking (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT treat federal bid-rigging exposure as limited to Sherman Act § 1 counts when rigged bids or communications use the mail.
- **WHEN:** When competitors coordinate pre-bid pricing or allocation agreements on commercial or utility construction solicitations.
- **WHY:** Bid-rigging schemes routinely trigger stacked felony indictments for federal mail fraud under 18 U.S.C. § 1341 alongside Sherman Act § 1 counts, multiplying criminal exposure beyond antitrust-only defenses.
- **PROOF:** In re Grand Jury Proceedings, 797 F.2d 1377 (6th Cir. July 31, 1986) (indicting Lord Electric Co., Wente Construction Co., and executives under both 15 U.S.C. § 1 and two counts of 18 U.S.C. § 1341 for rigging bids on Spurlock Generating Station Unit II). ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `GAME-078` — cartel_dissolution_mootness (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER assume dissolving a trade or export association after an antitrust suit is filed will moot civil Sherman Act § 1 enforcement.
- **WHEN:** When an export association and its producer members are co-defendants in an ongoing civil antitrust suit and a regulatory shift blocks future association bidding.
- **WHY:** Neither an agency procurement rule barring the association from bidding nor the association's subsequent self-dissolution moots the litigation when the dissolved association is not the sole defendant and individual member firms remain subject to liability.
- **PROOF:** United States v. Concentrated Phosphate Export Assn., Inc. (U.S. Nov. 25, 1968) (rejecting mootness defense despite Jan. 1, 1967 AID procurement ban and Dec. 28, 1967 association dissolution because member fertilizer producers remained co-defendants). ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `GAME-079` — price_benchmark_antitrust_proof (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT rely on parallel market dependence on a daily price-reporting publication alone to survive summary judgment on price-fixing claims.
- **WHEN:** When commodity sellers bring Sherman Act §§ 1 and 2 claims alleging downstream buyers and a price publisher depressed input prices.
- **WHY:** Absent unresolved material questions of fact proving an unlawful vertical or horizontal conspiracy to fix or depress prices, claims centered on a published daily benchmark index (such as the Yellow Sheet) fail at summary judgment.
- **PROOF:** Meat Price Investigators Ass'n v. Iowa Beef Processors, Inc. (5th Cir. Aug. 1, 1990) (affirming summary judgment for IBP, Excel Corp., and National Provisioner's "Yellow Sheet" on fed-cattle sellers' Sherman Act §§ 1 and 2 claims). ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `GAME-081` — bankruptcy_stay_jurisdiction (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER assume a pending appeal of an earlier bankruptcy court ruling strips the bankruptcy court of jurisdiction to lift the automatic stay.
- **WHEN:** When one creditor opposes another creditor's motion for relief from the 11 U.S.C. § 362(a) automatic stay while a prior bankruptcy appeal is pending.
- **WHY:** Appellate courts reject the theory that a pending prior appeal divests the bankruptcy court of jurisdiction to adjudicate and grant a subsequent stay-relief order under 11 U.S.C. § 362(a), leaving the opposing creditor exposed to stay termination.
- **PROOF:** Mission Product Holdings, Inc. v. Schleicher & Stebbins Hotels, L.L.C. (In re Old Cold, LLC), No. 19-9004 (1st Cir. Oct. 1, 2020) (rejecting Mission's argument that its pending prior appeal deprived the bankruptcy court of jurisdiction to grant § 362(a) stay relief). ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `GAME-083` — collateral_possession_debt_satisfaction (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT assume a mortgagee's entry into possession of mortgaged collateral without foreclosure satisfies the debt or forces a value credit.
- **WHEN:** When a debtor argues that a creditor's pre-foreclosure possession of mortgaged real estate satisfies the underlying bond.
- **WHY:** A mortgagee may enter and continue in possession of mortgaged premises until the debt is satisfied; mere entry into possession without foreclosure does not extinguish the bond or subject the mortgagee to account for the property's full value.
- **PROOF:** Sabin v. Stickney (Vt. Jan. 15, 1837) (rejecting defendant's contention that plaintiff's entry into possession of New York mortgaged premises without foreclosure paid the bond or required accounting for its value). ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `GAME-084` — power_of_sale_credit_bid (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT treat a creditor's purchase of collateral at a statutory power-of-sale auction as a strict foreclosure capping recovery at property value.
- **WHEN:** When a creditor exercises a statutory power of sale on mortgaged collateral and purchases the property itself.
- **WHY:** A statutory power-of-sale purchase by the mortgagee passes title freed from the equity of redemption without functioning as a strict foreclosure, so the creditor cannot be held accountable for more than the sale price unless treated as a trustee.
- **PROOF:** Sabin v. Stickney (Vt. Jan. 15, 1837) (holding that under New York statutory power-of-sale proceedings, a mortgagee-purchaser is not accountable beyond the sale price unless treated as a trustee). ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `GAME-085` — oligopoly_collusion_inference (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT infer a cartel agreement in an oligopoly solely from competitors reacting unilaterally to each other's price moves.
- **WHEN:** When evaluating parallel or reactive pricing behavior among oligopolistic sellers (e.g., urethane chemical suppliers) under Sherman Act collusion claims.
- **WHY:** In oligopoly competition, sellers responding unilaterally to actual or anticipated competitor actions constitute non-cooperative interdependent behavior rather than an explicit cartel; courts admit economic expert testimony rejecting a cartel inference unless conduct cannot be explained without agreement.
- **PROOF:** In re Urethane Antitrust Litigation (D.N.J. Jan. 14, 2016), denying plaintiffs' motion in limine to exclude Dr. Kenneth G. Elzinga's non-cooperative interdependence framework. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `GAME-103` — distressed_debt_trade_confirmation (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER execute an LSTA distressed trade confirmation "subject to credit documentation" before verifying the obligor SPV is not dissolved
- **WHEN:** When orally agreeing to buy distressed loan interests (e.g., Enron-linked SPV debt) and confirming under LSTA standard non-reliance terms
- **WHY:** LSTA standard terms require each party to represent it independently ascertained the obligor's condition regardless of information held by the counterparty, while making the trade "subject to credit documentation" ties closing to loan docs; discovering the obligor SPV (Choctaw Investors B.V.) was dissolved only after doc delivery stalls negotiations, defeats summary judgment on the trade, and exposes secondary claims to dismissal.
- **PROOF:** Credit Suisse First Boston v. Utrecht-America Finance Co. (N.Y. Sup. Ct., App. Div. reversing Feb. 3, 2010 order of Bransten, J.) — buyer's summary judgment denied and second and fourth causes of action dismissed after discovering post-confirmation that Enron SPV Choctaw Investors B.V. had been dissolved. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `GAME-104` — commitment_letter_binding_clauses (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER sign a loan commitment letter stating acceptance "shall become a binding agreement" while assuming open terms allow walking away
- **WHEN:** When sophisticated business entities advised by counsel execute a preliminary financing commitment letter leaving some terms to later negotiation
- **WHY:** Under S.D.N.Y. precedent, express operative language declaring that receipt of an accepted counterpart creates a binding agreement to lend and borrow binds both parties even though terms are only partially stated for subsequent elaboration, and courts treat claims by counselled, equally knowledgeable entities that they misunderstood the binding clause as implausible.
- **PROOF:** Teachers Insurance & Annuity Ass'n v. Coaxial Communications of Central Ohio, Inc., 799 F. Supp. 16 (S.D.N.Y. 1992) — $55,000,000 commitment letter held binding on both parties despite terms only partially set forth for later negotiation. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `GAME-106` — preliminary_memo_promissory_estoppel (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER assume defeating a preliminary deal memo as an unenforceable "agreement to agree" shields you from promissory estoppel breakup liability
- **WHEN:** When walking away from a signed preliminary acquisition or joint-venture memorandum after the prospective buyer has relied on the deal framework
- **WHY:** Even when a court grants summary judgment dismissing a breach-of-contract claim because the preliminary memorandum is merely an unenforceable "agreement to agree," the spurned counterparty's separate promissory estoppel claim survives summary judgment if reliance was induced, exposing the exiting party to remand and trial liability.
- **PROOF:** Arcadian Phosphates, Inc. v. Arcadian Corp., 884 F.2d 69 (2d Cir. 1989) — Second Circuit affirmed summary judgment for seller on breach of contract over the fertilizer-business sale memorandum, but reversed and remanded summary judgment on promissory estoppel. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `GAME-107` — loi_exclusivity_carveout_trap (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER place a nonsolicitation or exclusivity clause inside a "non-binding" LOI assuming a general non-binding clause elsewhere voids it
- **WHEN:** When drafting a real-estate or asset-acquisition letter of intent that bars soliciting competing offers while disclaiming a final sale obligation
- **WHY:** Courts can treat a specific interim promise to refrain from soliciting or accepting other offers for a defined period as an enforceable obligation even though another clause in the LOI states that only a fully executed purchase and sale agreement creates binding obligations, exposing a seller who shops the property to breach litigation and claims for consequential damages such as increased tax liability.
- **PROOF:** Logan v. D.W. Sivers Co., 343 Or. 339, 169 P.3d 1255 (2007) — Oregon Court of Appeals held LOI nonsolicitation clause enforceable despite non-binding disclaimer elsewhere and allowed jury consideration of plaintiff's increased tax liability; Oregon Supreme Court affirmed in part and reversed in part. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `GAME-108` — overdetailed_loi_enforceability_risk (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER draft a 12-page detailed LOI with an express covenant of good faith in Illinois-law deals unless you accept contract-binding risk
- **WHEN:** When negotiating real estate or commercial acquisitions under Illinois law using comprehensive pre-formal-contract letters of intent
- **WHY:** Illinois precedent sends mixed signals and holds preliminary letters enforceable in contract whenever the ultimate contract will be substantially based on the letter's terms and intent to be bound is shown (Weil, Freiburg & Thomas, P.C. v. Sara Lee Corp.); packing exhaustive terms and an express good-faith covenant into a multi-page LOI immediately raises red flags and invites surviving breach-of-contract and good-faith counts.
- **PROOF:** Berco Investments, Inc. v. Earle M. Jorgensen Co., 861 F. Supp. 705 (N.D. Ill. 1994) — 12-plus single-spaced page LOI with an express good-faith covenant triggered contract and good-faith claims under Illinois's mixed preliminary-agreement precedent (Weil, Freiburg & Thomas, P.C. v. Sara Lee Corp.). ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `GAME-109` — oral_good_faith_negotiation_duty (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER assume unresolved material terms in an oral deal shield you from damages for breaking off negotiations toward a written contract
- **WHEN:** When negotiating a complex project (e.g., building construction) orally without yet achieving a meeting of the minds on all material terms
- **WHY:** Even if unresolved material terms prevent finding an enforceable final construction contract, an appellate court can sustain a damages judgment by recharacterizing the parties' oral agreement and conduct as an enforceable oral preliminary commitment to negotiate in good faith toward a written contract.
- **PROOF:** United House of Prayer for All People v. Therrien Waddell, Inc., No. 13-CV-912 (D.C. Mar. 26, 2015) — D.C. Court of Appeals upheld damages judgment despite appellant's argument of no meeting of the minds on several material terms, concluding the parties formed a binding oral preliminary commitment to negotiate in good faith toward a written agreement. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `GAME-110` — nonwaiver_settlement_clawback_risk (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER rely on a settlement contribution funded under a "Partial Funding and Non-Waiver Agreement" as final when insurer notice was delayed
- **WHEN:** When co-funding an underlying tort settlement alongside liability insurers that preserve coverage defenses via a non-waiver agreement
- **WHY:** A Partial Funding and Non-Waiver Agreement preserves the insurer's late-notice defense after the underlying claimant is paid; if notice is adjudicated late as a matter of law, the insurer can obtain summary judgment both denying policy liability and prevailing on a counterclaim to claw back its entire settlement contribution.
- **PROOF:** Sybron Transition Corp. v. Security Insurance Co. of Hartford, 107 F.3d 1250 (7th Cir. 1997) — Hartford contributed $500,000 toward a $1.3M mesothelioma settlement under a Partial Funding and Non-Waiver Agreement, then won summary judgment denying coverage for late notice and recouping its $500,000 contribution. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `GAME-111` — multi_insurer_notice_sequencing (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT notify only one historical carrier upon suit and delay notifying co-insurers on overlapping exposure years until the defending insurer asks
- **WHEN:** When defending long-tail claims spanning multiple policy periods across several primary or excess liability insurers
- **WHY:** Deferring notice to a co-insurer while another carrier manages the defense—here waiting from August 1989 until May 1991 at the defending carrier's request—causes notice to be held late as a matter of law, forfeiting coverage for the deferred carrier's policy years and enabling settlement clawback.
- **PROOF:** Sybron Transition Corp. v. Security Insurance Co. of Hartford, 107 F.3d 1250 (7th Cir. 1997) — Sybron notified Security in August 1989 but delayed notifying Hartford until May 1991 at Security's request; Seventh Circuit affirmed summary judgment that notice to Hartford was late as a matter of law. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `GAME-112` — rival_bidder_loi_interference (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER assume an LOI with a distressed seller gives you viable interference, G.L. c. 93A, or constructive-trust leverage over a rival buyer
- **WHEN:** When competing to acquire assets from a financially distressed seller under creditor pressure (e.g., FDIC debt workout) after signing an LOI
- **WHY:** When a distressed seller pivots and sells its assets to a competing acquirer despite an earlier LOI, Massachusetts courts can dispose of tortious-interference, statutory unfair-competition (G.L. c. 93A), and constructive-trust claims against the winning rival buyer on summary judgment, leaving the jilted LOI signer without third-party recovery.
- **PROOF:** Hunneman Real Estate Corp. v. Norwood Realty, Inc. (Mass. App. Ct., Jacobs, J.) — after FDIC-pressured seller signed Jan. 5, 1995 LOI with Hunneman and later sold assets to Carlson/Meredith, summary judgment dismissed all G.L. c. 93A, tortious-interference, and constructive-trust claims against the rival acquirers. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `GAME-113` — stipulated_settlement_reasonableness_reversal (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER treat a trial court's approval of a plaintiff-insured stipulated settlement as secure merely because the insurer reserved rights and misrepresented limits
- **WHEN:** When negotiating a stipulated settlement with an insured defended under a reservation of rights where the insurer declined policy-limits settlement
- **WHY:** An insurer can intervene to challenge the settlement's reasonableness, and appellate courts can reverse the district court's reasonableness finding and resulting judgment even where the insurer defended under a reservation of rights without filing a declaratory coverage action, declined policy limits, and misrepresented policy limits—prolonging litigation across multiple appeals.
- **PROOF:** Draggin' Y Cattle Co. v. Junkermier, Clark, Campanella, Stevens, P.C. (Mont., Baker, J.) — Montana Supreme Court reversed and remanded the District Court's reasonableness finding on a stipulated settlement on the case's fourth appeal despite New York Marine's reservation of rights, failure to seek declaratory relief, refusal to settle at limits, and misrepresentation of policy limits. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `GAME-114` — incomplete_specs_bid_trap (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT commit to obtaining and submitting binding construction bids for counterparty approval when the counterparty controls and can alter prototype plans without a frozen working-drawing delivery condition precedent.
- **WHEN:** Negotiating build-to-suit leases or development agreements where the builder must source third-party bids using plans furnished and locally modified by the counterparty.
- **WHY:** If the counterparty alters a standard prototype plan (such as a franchise B-76 floor plan) without delivering a complete working set of drawings, the builder cannot generate accurate bids, triggering an execution deadlock and summary judgment litigation over non-performance.
- **PROOF:** Chadd v. Midwest Franchise Corp., 412 N.W.2d 453, 226 Neb. 502 (Neb. 1987) — Chadds executed a lease requiring them to erect a Bonanza restaurant and obtain bids from plans furnished by Midwest, which altered the standard B-76 floor plan while Chadd alleged he was unable to obtain a complete working set of drawings required for an accurate bid. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `GAME-115` — informal_spec_defect_notice (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT rely on repeated informal notifications to counterparty principals about missing architectural drawings to excuse bid delays when the written lease assigns bid submission to you unconditionally.
- **WHEN:** Executing construction-contingent leases where plans originate from a third-party franchisor and are locally altered by the counterparty after signing.
- **WHY:** Without an explicit written condition precedent halting the bid and construction timeline until complete working drawings are delivered and acknowledged, informal complaints to counterparty executives fail to shift contractual risk and expose the builder to summary judgment.
- **PROOF:** Chadd v. Midwest Franchise Corp., 412 N.W.2d 453, 226 Neb. 502 (Neb. 1987) — Chadd notified Midwest principals Larry Miller and Charles Shada on several occasions that he could not obtain a complete working set of drawings for an accurate bid, yet still ended up in a contract dispute decided against him on summary judgment. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `GAME-120` — conditional_escrow_earnest_money_trap (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER rely on placing funds in trust as conditional earnest money under an LOI to lock in a counterparty past the execution deadline when the deposit only converts upon signing a final agreement.
- **WHEN:** Putting up substantial trust funds (such as $250,000 with seller's counsel) under a follow-on LOI where earnest-money status is conditioned on executing a definitive agreement by a drop-dead date.
- **WHY:** Because the deposit only becomes earnest money in the event a final agreement is executed on or before the deadline, failure to execute by that date prevents the condition precedent from occurring, leaving the buyer with zero contractual compulsion over the sellers.
- **PROOF:** Knight v. Sharif (Circuit Judge Johnson) — Under the May 19, 1986 second LOI, Sharif placed ~$250,000 in trust with GAF shareholders' counsel James Knight to become earnest money in the event a final agreement was executed on or before June 20, 1986; when June 20 expired unsigned, Sharif lost his contract enforcement claim on summary judgment. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `GAME-123` — uncertain_sublease_option_unenforceable (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER accept a purchase option inside a sublease without locking down definite essential sale terms, because material uncertainty renders the option void when you attempt to exercise it.
- **WHEN:** Negotiating commercial subleases that include an option for the sublessee to purchase the lessee's interest in the lease and leasehold improvements.
- **WHY:** If the option provision omits or leaves uncertain essential transaction terms, the lessee can simply decline to sell when the sublessee tries to exercise, and courts will affirm dismissal of specific-performance claims for indefiniteness.
- **PROOF:** Alaska Fur Gallery, Inc. v. Tok Hwang, Supreme Court No. S-16132, Opinion No. 7164 (Alaska Mar. 31, 2017) — Sublessee entered into an agreement containing an option to purchase the lessee's interest in the lease and leasehold improvements; when the sublessee attempted to exercise, the lessee declined to sell and the option was held too uncertain to enforce. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `GAME-124` — agreement_to_negotiate_fallback_illusion (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT assume a court will salvage an indefinite purchase option as an enforceable agreement to negotiate in good faith once the counterparty refuses to sell.
- **WHEN:** Relying on an imprecise option clause or preliminary purchase language in a lease or commercial contract as a backstop to force good-faith buyout talks.
- **WHY:** When an option lacks definite terms, the same fatal uncertainty defeats both direct enforcement of the option and any fallback claim that the clause creates a binding agreement to negotiate, leaving the counterparty with an unconstrained walk-away.
- **PROOF:** Alaska Fur Gallery, Inc. v. Tok Hwang, Supreme Court No. S-16132, Opinion No. 7164 (Alaska Mar. 31, 2017) — Superior court held and the Alaska Supreme Court affirmed that the sublessee's purchase option provision was 'too uncertain to enforce either as an option or as an agreement to negotiate.' ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `GAME-165` — salary_history_tax_verification (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER fabricate or inflate your previous salary in jurisdictions where employers can inspect tax records (such as outside US at-will employment regimes).
- **WHEN:** When asked about prior earnings during interviews or onboarding in non-US or non-at-will jurisdictions where tax documents expose historical pay.
- **WHY:** Once the employer sees your tax details and catches the interview lie, they gain cause to fire you immediately whenever you displease your boss, forfeiting all the statutory employment protections you would otherwise hold outside at-will regimes.
- **PROOF:** HN veteran rmc in Salary negotiations for techies (2011): warns that lying about prior pay is exposed by tax details in non-US, non-at-will countries, stripping away statutory job protections and allowing immediate dismissal if you ever displease your boss. ([source](https://news.ycombinator.com/item?id=8908301))

### `GAME-173` — empty_voting_decoupling (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT rely solely on standard beneficial-ownership disclosures to detect an activist's or counterparty's true stake before a contested vote.
- **WHEN:** Surveilling activist accumulation or hidden voting blocks prior to a merger vote or proxy contest.
- **WHY:** Derivatives and equity swaps allow investors to build substantial hidden economic stakes without triggering traditional beneficial-ownership disclosure thresholds, then morph that exposure into voting power when needed.
- **PROOF:** Hu & Black, "The New Vote Buying: Empty Voting and Hidden (Morphable) Ownership," 79 S. Cal. L. Rev. 811 (2006), detailing how equity swaps enable hidden and morphable ownership below disclosure thresholds. ([source](https://www.sec.gov/comments/s7-32-10/s73210-20149133-316329.pdf))

### `GAME-175` — sovereign_debt_restructuring (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER route restructured sovereign coupon payments through U.S. financial intermediaries when an unsatisfied NY-law holdout pari passu injunction exists.
- **WHEN:** Managing cross-border trustee and clearing-bank payment rails during ongoing sovereign holdout litigation.
- **WHY:** Even when the sovereign has funds and willingness to pay restructured creditors, U.S. courts have jurisdiction over U.S. paying agents like Bank of New York Mellon to freeze coupon transfers, forcing a technical default on the restructured debt.
- **PROOF:** NML Capital, Ltd. v. Republic of Argentina (2d Cir. / 2014 technical default): injunctions barred Bank of New York Mellon from passing payments to restructured bondholders, forcing Argentina into mid-2014 technical default despite willingness and cash to pay. ([source](https://chasecambria.com/site/journal/article.php?id=721))

### `GAME-178` — sovereign_debt_enforcement (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER assume sovereign immunity shields a defaulting state's global assets from sweeping U.S. post-judgment discovery orders.
- **WHEN:** Advising a sovereign borrower on cross-border asset exposure after U.S. litigation default on waived-immunity debt.
- **WHY:** Holdout creditors with U.S. judgments can obtain broad discovery into a sovereign's worldwide assets held outside U.S. borders, stripping away opacity over external financial holdings.
- **PROOF:** Republic of Argentina v. NML Capital, Ltd. (U.S. Supreme Court 2014): Supreme Court ruled against Argentina on global asset discovery rights while leaving the Second Circuit's pari passu injunction intact. ([source](https://www.ejiltalk.org/republic-of-argentina-v-nml-capital-ltd-the-global-reach-of-creditor-execution-on-sovereign-assets-and-the-case-for-an-international-treaty-on-sovereign-restructuring/))

### `GAME-179` — bilateral_holdup_incomplete_contracts (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER sink relationship-specific capital under an arm's-length contract without vertical integration or hold-up safeguards over appropriable quasi-rents.
- **WHEN:** Structuring bespoke manufacturing or supply partnerships requiring dedicated, non-redeployable tooling or plants.
- **WHY:** Relationship-specific investments generate appropriable quasi-rents once sunk; due to inherent contractual incompleteness, the counterparty can threaten walkaway or demand price cuts post-investment, making vertical integration necessary to prevent opportunism.
- **PROOF:** Klein, Crawford & Alchian, "Vertical Integration, Appropriable Rents, and the Competitive Contracting Process" (1978): Fisher Body's GM-specific stamping plants generated appropriable quasi-rents and bilateral hold-up pressure. ([source](https://www.nber.org/system/files/working_papers/w13540/w13540.pdf))

### `GAME-192` — crisis_command_architecture (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER physically isolate crisis negotiators in a rear command post away from forward tactical commanders during an active standoff
- **WHEN:** Managing a multi-day barricade or hostage standoff with separate negotiation and tactical units
- **WHY:** Spatial separation fractures shared situational awareness and lets tactical and negotiation tracks diverge into incompatible realities; without daily co-located joint planning, tactical commanders optimize for perimeter coercion while negotiators optimize for patience, turning every tactical move into an uncoordinated ambush of the dialogue channel.
- **PROOF:** DOJ Evaluation of the Handling of the Branch Davidian Stand-Off in Waco, Texas (1993): Main command (commanders, FBI Crisis Negotiation Unit, behavioral scientists) sat miles away at a former air force base while tactical HRT ran a forward post near Mount Carmel; the first formal joint strategy meeting did not happen until March 22, weeks into the 51-day siege (Feb 28–Apr 19, 1993). ([source](https://www.justice.gov/archives/publications/waco/evaluation-handling-branch-davidian-stand-waco-texas-february-28-april-19-1993))

### `GAME-194` — institutional_escalation_bias (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER let a forward tactical unit's operational fatigue and finite deployment clock dictate the negotiation termination deadline
- **WHEN:** An extended stalemate strains tactical personnel, overtime budgets, or political patience while dialogue remains open
- **WHY:** Internal logistical exhaustion creates an artificial urgency completely decoupled from risk inside the target room; tactical leaders project their own resource burnout onto the standoff as "stagnation" and override behavioral warnings with kinetic deadlines that trigger mass-casualty outcomes.
- **PROOF:** DOJ Report to the Deputy Attorney General on the Events at Waco, Texas (Oct 8, 1993): Over the 51-day standoff following the Feb 28 deaths of 4 ATF agents, mounting operational strain and finite resources inside the FBI Hostage Rescue Team drove institutional pressure to force the April 19, 1993 gas insertion despite fierce opposition from negotiators predicting catastrophic fire and mass casualties. ([source](https://www.justice.gov/archives/publications/waco/report-deputy-attorney-general-events-waco-texas))

### `GAME-199` — ultimatum_bargaining (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER propose an asymmetric split giving the counterparty 20% or less assuming rational self-interest guarantees acceptance
- **WHEN:** In take-it-or-leave-it bargaining or split-the-surplus negotiations where the counterparty holds veto power
- **WHY:** Because perceived exploitation and autonomy loss carry far stronger psychological weight than equivalent monetary gains, responders willingly incur 100% personal payoff loss to punish unfair proposers via negative reciprocity.
- **PROOF:** Empirical Ultimatum Game studies integrating Brehm reactance and Baumeister (2001) negativity bias consistently find responders reject unfair splits of 20% or less—causing both parties to receive zero—to punish perceived injustice. ([source](https://pmc.ncbi.nlm.nih.gov/articles/PMC12421318/))

### `GAME-201` — winner_curse_mechanisms (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT diagnose persistent overbidding in competitive acquisitions as solely a rival-belief error or solely a conditional-reasoning flaw
- **WHEN:** When designing auction formats or negotiation protocols where participants keep overbidding despite training on rival rationality or payoff distributions
- **WHY:** Conditional reasoning ('winning implies rivals held lower signals') and belief formation about rival bidding rules interact super-additively; fixing only one channel leaves the amplifying interaction intact and collapses strategic sophistication.
- **PROOF:** Koch and Penczynski (2018, Journal of Economic Theory 174(C):57-102) jointly tested transformed common-value auctions removing conditional reasoning and interventions aiding belief formation, showing both cognitive obstacles produce comparable reductions individually and amplify each other when jointly present. ([source](https://ideas.repec.org/a/eee/jetheo/v174y2018icp57-102.html))

### `GAME-204` — collective_action_clauses (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER rely on classic series-by-series Collective Action Clauses (CACs) to block holdouts across fragmented sovereign bond issues.
- **WHEN:** When a sovereign debt restructuring spans multiple small or foreign-law bond series governed by per-issue 75% voting thresholds.
- **WHY:** Distressed-debt funds can cheaply accumulate 25%+ blocking minorities in individual small or obscure bond series regardless of high aggregate acceptance, rendering bond-by-bond CACs ineffective compared to single-limb aggregate voting.
- **PROOF:** Kiel Working Paper 2175 (2021, 23 restructurings since 1994) found over half of Greece's 2012 foreign-law bonds with classic bond-by-bond CACs missed voting thresholds—leaving EUR 6.4B in holdouts (71% final participation)—whereas retrofitting a 66 2/3% single-limb aggregate CAC on 75 Greek-law bonds achieved 100% participation. ([source](https://www.kielinstitut.de/fileadmin/Dateiverwaltung/IfW-Publications/fis-import/c4328c93-0e06-48c4-a204-9d56fb81cf7b-KWP_2175.pdf))

### `GAME-206` — sovereign_immunity_leverage (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER assume Foreign Sovereign Immunities Act (FSIA) execution immunity shields a sovereign debtor's worldwide bank records or commercial assets from discovery.
- **WHEN:** When a sovereign judgment debtor conducts USD international commerce or deploys state vessels abroad while refusing to satisfy foreign court judgments.
- **WHY:** Broad U.S. post-judgment discovery compels third-party banks to reveal worldwide sovereign account flows without FSIA immunity, enabling judgment creditors to map commercial receivables and pursue disruptive foreign port seizures.
- **PROOF:** In Republic of Argentina v. NML Capital Ltd. (2014), the U.S. Supreme Court held FSIA does not bar third-party post-judgment discovery into Argentina's global assets, following NML's late-2012 seizure of the Argentine naval vessel ARA Libertad in Tema, Ghana (later released by ITLOS on military immunity grounds). ([source](https://www.ejiltalk.org/republic-of-argentina-v-nml-capital-ltd-the-global-reach-of-creditor-execution-on-sovereign-assets-and-the-case-for-an-international-treaty-on-sovereign-restructuring/))

### `GAME-207` — labor_strike_batna (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER benchmark labor strike leverage on peacetime operational fragility without auditing management's pre-staged substitution capacity.
- **WHEN:** When a specialized union prepares an all-out walkout in critical infrastructure after months of public conflict and prior slowdowns.
- **WHY:** Extended pre-strike hostility gives management months to assemble non-striking reserves, military/contractor substitutes, and peak-demand throttling schedules, neutralizing the economic shutdown the union relies on for leverage.
- **PROOF:** During the August 3, 1981 PATCO strike (~13,000 of 17,500 controllers walking out), the FAA activated a pre-built contingency plan combining 3,000 supervisors, 2,000 non-strikers, 900 military controllers, and 50% peak-hour slot cuts—rapidly restoring ~80% of airline flights and leaving air freight virtually unaffected. ([source](https://www.ebhsoc.org/journal/index.php/ebhs/article/download/155/136/311))

### `GAME-208` — ratification_governance (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER treat a landslide contract rejection obtained without uniform secret ballots as an accurate signal of members' true strike tolerance.
- **WHEN:** When union chapters vote to reject a negotiated settlement and authorize a walkout through open meetings or inconsistent facility voting procedures.
- **WHY:** Non-secret ballots amplify militant peer pressure and mask moderate rank-and-file risk aversion, trapping leadership into a rigid strike posture whose membership cohesion collapses once management issues an ultimatum.
- **PROOF:** In a declassified 1981 White House memo to Craig Fuller, Transportation Secretary Drew Lewis noted PATCO's rejection of the June 22, 1981 tentative deal (which reached 95% rejection) lacked secret ballots at every facility, allowing local representatives to exert institutional pressure before the catastrophic August 3 strike. ([source](https://www.reaganlibrary.gov/public/2020-12/40-199-12011813-OA8982-004-2020.pdf))

### `GAME-195` — ultimatum_reactance (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** NEVER issue hard binary ultimatums or countdown deadlines to an expressive, emotionally dysregulated subject
- **WHEN:** Negotiating with a counterparty driven by identity grievance, humiliation, or acute emotional distress rather than tangible loot
- **WHY:** Expressive subjects lack baseline emotional regulation to compute rational expected-value threats; an explicit deadline ("comply by X or else") strips their last shred of agency and converts a negotiable standoff into a self-fulfilling countdown to violent finality, destroying time—the negotiator's primary de-escalation tool.
- **PROOF:** FBI Crisis Negotiation Unit behavioral studies (FBI Law Enforcement Bulletin): Differentiating instrumental criminals (transactional demands for money/vehicles) from expressive subjects (emotional crisis, psychosis, depression), FBI postmortems document that ultimatums remove perceived control and trigger extinction bursts, hostage execution, or suicide-by-cop. ([source](https://leb.fbi.gov/articles/featured-articles/crisis-or-hostage-negotiation-the-distinction-between-two-important-terms))

### `GAME-197` — loss_vs_gain_framing (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** NEVER frame a distributive split or concession as taking value away from the counterparty's baseline ("I take X") when the same net split can be framed as a gain ("I give you Y")
- **WHEN:** Presenting a mathematically identical net allocation or fee split in high-stakes bargaining
- **WHY:** Loss framing activates visceral disgust/pain neural circuits and defensive cardiovascular arousal even on identical economic payoffs; responders willingly pay a punishment tax to reject loss-framed splits that they would accept under gain framing.
- **PROOF:** Tomasino et al. (2013), Frontiers in Human Neuroscience 7:337 (PMC3705201, N=17 fMRI Ultimatum Game, 62 €10 trials), citing Sarlo et al. (2012): Loss-framed offers ("I take") selectively recruited bilateral operculo-insular visceral/pain cortex (Z = 4.76, 4.22, 3.63, pSVC < .05) and anterior cingulate, and in Sarlo et al. (2012) triggered defensive heart-rate/skin-conductance spikes and higher rejection of mid-value €3/€10 offers. ([source](https://pmc.ncbi.nlm.nih.gov/articles/PMC3705201/))

### `GAME-198` — status_reference_framing (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT enter a negotiation assuming a universal 50–50 fairness norm without explicitly reconciling each side's role and status frame first
- **WHEN:** Bargaining across mismatched institutional roles (e.g., joint-venture partner vs. vendor/service provider) over shared surplus
- **WHY:** Culturally transmitted role frames shift what counts as "fair" by over 30 percentage points; if one side frames the deal as a 50–50 windfall partnership while the other frames it as an 80/20 customer-banker exchange, both parties perceive the other's opening anchor as an insulting violation of status and walk away.
- **PROOF:** Lightner, Barclay & Hagen (2017), Royal Society Open Science 4(12):170543 (PMC5749986): In an Ultimatum Game experiment, unframed control offers had a 60/40 modal split, windfall framing stayed near 50–50, but currency-exchange role vignettes shifted modal splits to >80% for customers and <20% for bankers (effect sizes d = 1.09 and d = -2.04). ([source](https://pmc.ncbi.nlm.nih.gov/articles/PMC5749986/))

## Tier A — Empirical Failure Modes & Postmortems (29)

### `GAME-090` — public_information_congestion (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:python_math_sim`)
- **DON'T:** NEVER assume broadcasting public real-time road or congestion reports reduces expected travel time in large networks with excess capacity.
- **WHEN:** Deploying public congestion advisories or shared state broadcasts across large-scale routing networks that retain excess capacity.
- **WHY:** Public state signals correlate decentralized agents' routing decisions and drive excessive crowding onto reported uncongested links; as proven in Wiseman and Wiseman (2019) Theorem 3, scaling up any excess-capacity network makes public traffic reports strictly increase average expected travel time.
- **PROOF:** Wiseman and Wiseman (2019), Theorem 3: in a scaled-up version of any traffic environment with excess capacity, public traffic reports increase expected travel time. ([source](https://economics.stackexchange.com/questions/34141/what-are-examples-for-the-phenomenon-that-more-or-better-information-makes-eve))

### `GAME-091` — monitoring_transparency_collusion (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:python_math_sim`)
- **DON'T:** DO NOT assume increasing monitoring transparency weakens or harms cartel participants in repeated-game settings.
- **WHEN:** Evaluating monitoring architectures in repeated oligopoly competition, procurement rings, or multi-party coordination mechanisms.
- **WHY:** Under imperfect monitoring, reduced transparency obscures individual deviation signals and dampens private incentives to undercut, allowing cartel participants to sustain collusion more easily and achieve higher payoffs than under sharper monitoring.
- **PROOF:** Sugaya and Wolitzky (2018), Journal of Political Economy analysis of imperfect monitoring in cartels showing less transparency facilitates collusion and raises participant payoffs. ([source](https://economics.stackexchange.com/questions/34141/what-are-examples-for-the-phenomenon-that-more-or-better-information-makes-eve))

### `GAME-097` — repeated_game_forgetting (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:python_math_sim`)
- **DON'T:** DO NOT enforce permanent grim-trigger memory of ancient deviations when attempting to sustain cooperation under noisy monitoring.
- **WHEN:** Structuring long-horizon cartel agreements or repeated cooperation mechanisms with imperfect observability of partner actions.
- **WHY:** Holding indefinite memory of distant-past deviations locks participants into fragile or permanent punishment regimes under noisy observations; Green and Porter (1984) show cartel stability requires forgetting deviations once they fall sufficiently far in the past.
- **PROOF:** Green and Porter (1984) showing cartel members must forget deviations in a sufficiently distant past to sustain cartel cooperation. ([source](https://economics.stackexchange.com/questions/5284/economics-of-forgetting))

### `GAME-089` — disclosure_cream_skimming (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT mandate public provider performance report cards in heterogeneous-risk services without shielding high-severity cases from selection.
- **WHEN:** Introducing public quality scorecards or outcome disclosures in healthcare or advisory markets where providers can select which clients to treat.
- **WHY:** Providers maximize visible scorecard metrics by refusing very old or severely ill patients whose baseline mortality risk drags down scores, causing aggregate welfare to fall and severely harming vulnerable patients despite universal information availability.
- **PROOF:** Danove et al. (2003) study of 1990s mandatory bypass-surgery report cards in New York and Pennsylvania reducing welfare by pushing doctors to avoid very old or sick patients. ([source](https://economics.stackexchange.com/questions/34141/what-are-examples-for-the-phenomenon-that-more-or-better-information-makes-eve))

### `GAME-098` — reputation_history_expiration (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT publicize an agent's misconduct indefinitely in a reputation or rating system that must incentivize ongoing good behavior.
- **WHEN:** Designing marketplace reputation, credit, or peer-rating mechanisms intended to sustain high-effort compliance over time.
- **WHY:** Indefinite publication of old misconduct permanently degrades tarnished agents' future returns from effort, destroying forward-looking incentives; stopping disclosure of sufficiently old misconduct restores recovery incentives and improves overall rating-system performance.
- **PROOF:** Ekmekciy (2011) demonstrating that a rating system works better when it stops publicizing misconducts once they are old enough. ([source](https://economics.stackexchange.com/questions/5284/economics-of-forgetting))

### `GAME-127` — concession_strategy (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER split the difference or pursue a 50/50 'fair' middle-ground compromise between competing positions or specifications.
- **WHEN:** When two negotiating parties hold divergent demands and feel social or intuitive pressure to 'meet in the middle' to appear fair.
- **WHY:** Compromising 50/50 instead of finding the proper asymmetric blend destroys functional viability—just as a 50/50 iron-carbon mix cannot form steel—producing an unworkable deal that fails both sides.
- **PROOF:** Chris Voss on International Spy Museum's SpyCast using the steel metallurgy analogy: steel requires 98% iron and 2% carbon, whereas a 'fair' 50/50 split between an iron union and carbon union yields an unusable, unworkable product. ([source](https://www.youtube.com/watch?v=8YiZlXVStsw))

### `GAME-150` — high_stakes_deal_structuring (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER pursue a business-school "win-win" compromise or split the difference in high-stakes commercial, founder, equity, or crisis negotiations.
- **WHEN:** Negotiating capital raises, executive hires, stock/equity deals, enterprise contracts, or co-CEO strategic disagreements under pressure.
- **WHY:** Splitting the difference forces both sides to forfeit something essential just to preserve superficial emotional comfort and avoid loss, locking in a guaranteed lose-lose outcome and destroying leverage instead of solving for true collaboration.
- **PROOF:** Chris Voss on Foundr ("FBI Negotiator Explains How to Win Any Deal (Without Compromise) [part 1]"): explains that "compromise is guaranteed lose-lose. I have to lose something and you have to lose something," comparing it to compromising integrity or values and warning it destroys leverage while costing millions. ([source](https://www.youtube.com/watch?v=awJUQ-ucNP8))

### `GAME-161` — counterparty_incentive_mispricing (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER anchor your bid or counteroffer solely on estimated average market value without checking whether the counterparty's private quota incentives let them accept a loss.
- **WHEN:** When negotiating price with an agent or salesperson whose personal bonus or KPI (such as a quarterly sales target) diverges from their employer's unit profit.
- **WHY:** Because an agent may happily take a loss for the business to hit a quarterly number their boss rewards, anchoring on expected average market value risks setting your offer higher than the agent's true reservation price at that moment.
- **PROOF:** HN veteran vidarh in patio11's Salary Negotiation thread: notes that a car salesman chasing a quarterly quota reward from his boss may take a loss to the business, so bidding at average market value sets the price higher than what he would accept. ([source](https://news.ycombinator.com/item?id=3501366))

### `GAME-168` — dual_recruiter_no_poach_collision (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER let a second third-party recruiter submit you to another company (Company Y) while you are near offer stage at Company X through a first recruiter without checking investor overlap.
- **WHEN:** When working with multiple recruiting agencies simultaneously and nearing an offer at one company while a second recruiter pitches another startup.
- **WHY:** If Company X and Company Y share founders or funders with a no-compete agreement on candidates—even a potentially illegal one—simply interviewing with Company Y at the second recruiter's urging can cause Company X to drop you right at the offer stage.
- **PROOF:** HN veteran metageek in Salary negotiations for techies: was near offer stage at Company X via recruiter A when recruiter B pushed him to talk to Company Y; X and Y shared founders/funders with a non-compete agreement, and X dropped him. ([source](https://news.ycombinator.com/item?id=2309317))

### `GAME-196` — power_asymmetry_withdrawal (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT treat a demand-withdraw stalemate as a symmetric communication mismatch when one party benefits from the status quo
- **WHEN:** Mediating a chronic deadlock between a party pushing for structural change and a party refusing to engage
- **WHY:** Withdrawal is not passive neutrality—when one side controls resources, alternatives, or the default arrangement, refusing to engage preserves the status quo at zero concession cost; telling both sides to "communicate nicer" leaves the power asymmetry untouched and escalates the disadvantaged party's desperation.
- **PROOF:** Empathi analysis of 58,221 completed relationship assessments (6,159 dual-partner couples) grounded in Christensen & Heavey's demand-withdraw research: 74.1% of dual-partner couples exhibited pursue-withdraw dynamics, with both partners typically claiming the other withdraws, while structural power and status-quo advantage incentivized non-engagement. ([source](https://empathi.com/blog/what-is-the-demand-withdraw-pattern/))

### `GAME-094` — continuous_game_uniqueness (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:lean4_math`)
- **DON'T:** NEVER infer Nash equilibrium uniqueness in an n-player continuous game solely from each player's payoff being concave in their own strategy.
- **WHEN:** Verifying equilibrium uniqueness or single-point convergence in n-player continuous games with bounded strategy sets and own-strategy concave payoffs.
- **WHY:** Own-strategy concavity ensures existence, not uniqueness; uniqueness requires Rosen's Diagonal Strict Concavity—non-negative weights z (not all zero) making the weighted pseudo-gradient strictly monotone across distinct strategy profiles—otherwise multiple Nash equilibria persist.
- **PROOF:** J. B. Rosen (1965), Econometrica 33(3):520-534, establishing Diagonal Strict Concavity (strict monotonicity of weighted pseudo-gradient) as required for n-player concave game uniqueness. ([source](https://economics.stackexchange.com/questions/11217/rosens-diagonal-strict-concavity-condition))

### `GAME-088` — signaling_equilibrium_refinement (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER treat an arbitrary Perfect Bayesian Equilibrium in a signaling game as credible without filtering off-path beliefs via the Intuitive Criterion.
- **WHEN:** Analyzing or designing asymmetric-information signaling games where pooling equilibria exist in which no sender invests in the signal.
- **WHY:** Perfect Bayesian Equilibrium leaves out-of-equilibrium beliefs unconstrained, letting a zero-signal pooling equilibrium survive via an implausible threat that any costly deviation signals a low-ability type—even when the signal is strictly cheaper for high-ability types and strictly suboptimal for low-ability types to send.
- **PROOF:** Cho and Kreps Intuitive Criterion applied to Spence job-market signaling, which eliminates the zero-education pooling equilibrium sustained by punitive low-ability off-path beliefs. ([source](https://economics.stackexchange.com/questions/225/how-to-intuitively-understand-the-intuitive-criterion))

### `GAME-092` — common_pool_governance (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT prescribe privatization or top-down regulation solely from a one-shot tragedy-of-the-commons model without auditing user self-governance.
- **WHEN:** Designing governance or property-rights interventions for shared natural or common-pool resources used repeatedly by the same community.
- **WHY:** Garrett Hardin's one-shot depletion model ignores that repeated-game users endogenously create and enforce local rules mitigating overexploitation, while one-size-fits-all privatization and government regulation introduce severe practical governance difficulties.
- **PROOF:** Elinor Ostrom Nobel-winning empirical studies of natural-resource management demonstrating surprisingly well-managed common property reconciled via repeated non-cooperative game theory. ([source](https://economics.stackexchange.com/questions/65/are-there-theories-that-invalidate-the-tragedy-of-the-commons))

### `GAME-093` — mixed_strategy_interpretation (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER treat a mixed-strategy Nash equilibrium in a one-shot game as a statistical prediction of play or a valid basis for comparative statics.
- **WHEN:** Interpreting mixed-strategy Nash equilibria in one-shot interactions where agents do not physically deploy randomizing devices.
- **WHY:** When interpreted as opponents' common-knowledge beliefs about player i rather than deliberate randomization, any pure action that best-responds to those beliefs—including actions outside the mixed strategy's support—is equilibrium-consistent, invalidating behavioral predictions, comparative statics, and welfare analysis.
- **PROOF:** Ariel Rubinstein (Section 3 critique of mixed strategies in one-shot games): viewing mixed strategies as opponents' beliefs renders statistical predictions, comparative statics, and welfare analysis meaningless. ([source](https://economics.stackexchange.com/questions/232/explaining-mixed-strategies-for-one-shot-games))

### `GAME-096` — stackelberg_leader_warfare (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER commit to an aggressive Stackelberg leader output or capacity strategy without verifying the rival accepts the follower role.
- **WHEN:** Competing in bilateral quantity, capacity, or product-line rivalry where each firm anticipates the rival's contemporaneous reaction when choosing its own strategy.
- **WHY:** When both firms simultaneously believe they are Stackelberg leaders expecting the rival to accommodate high output with small output, both expand aggressively in parallel, driving total industry output far above what either firm projected and ruining expected payoffs.
- **PROOF:** Brander and Eaton (1984), "Product Line Rivalry" (AER), defining the Stackelberg leader-leader equilibrium where global production far exceeds both firms' expectations. ([source](https://economics.stackexchange.com/questions/3340/what-is-the-definition-of-a-stackelberg-leader-leader-equilibrium))

### `GAME-125` — stakeholder_mapping (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT negotiate as if the transaction is strictly between two isolated individuals, even in personal or consumer deals where only one person is speaking.
- **WHEN:** When negotiating across the table with a single counterparty representative who handles all the talking in a seemingly bilateral deal.
- **WHY:** There is always a hidden team influencing the speaker on the other side, so an apparent agreement with the lone person in the room breaks down afterward when off-table family members, partners, or advisors intervene.
- **PROOF:** Chris Voss (former FBI lead international hostage negotiator) on International Spy Museum's SpyCast, citing a home-sale example where a husband does all the talking but cannot buy the house without later alignment from his wife, father-in-law, or neighbors. ([source](https://www.youtube.com/watch?v=8YiZlXVStsw))

### `GAME-126` — decision_maker_authority (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER assume the vocal speaker across the table is the final decision maker or that all deal killers are present at the negotiating table.
- **WHEN:** When a persuasive or talkative counterparty representative appears ready to transact and no dissenting voices are physically in the room.
- **WHY:** Deal killers rarely attend negotiations and the speaker is usually only the most influenced person on their team, leaving unseen veto holders free to overturn whatever terms you closed at the table.
- **PROOF:** Chris Voss on International Spy Museum's SpyCast warning that the speaker is rarely the decision maker (often just the most influenced person on that side) and that deal killers rarely come to the table. ([source](https://www.youtube.com/watch?v=8YiZlXVStsw))

### `GAME-133` — deal_formalization (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER treat multi-day informal verbal 'alignment' in a bundled deal as settled agreement on concrete budgets or scope before formalization.
- **WHEN:** When transitioning from days of rapport-heavy informal alignment to formalizing written terms in a multi-part deal (such as investment paired with a service contract).
- **WHY:** Warm verbal alignment often masks unverified assumptions on core numbers; when the contract is formalized, critical line items like the actual marketing budget can diverge drastically from what you believed was agreed.
- **PROOF:** Live case study in Chris Voss's Genius Network Highlights session where a week of seemingly aligned talks on an investment plus agency-of-record marketing contract produced a sharply different actual marketing budget at formalization. ([source](https://www.youtube.com/watch?v=P6ZXv8ES4SE))

### `GAME-137` — angel_investment_due_diligence (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT assume an angel deal above $250K will remain lightweight or bypass substantial due diligence without longstanding mutual ties.
- **WHEN:** When raising an angel round exceeding $250K from investors who do not share a longstanding prior relationship with all parties.
- **WHY:** While small personal angel checks can be informal, deals above $250K without deep pre-existing trust trigger significant due diligence that stalls closing if founders have not prepared thorough documentation and verification.
- **PROOF:** Practitioner jacquesm in HN thread "Tell HN: Dealing with VCs, my experience", noting that even an angel deal over $250K involves considerable due diligence unless there is a longstanding relationship between all parties. ([source](https://news.ycombinator.com/item?id=866299))

### `GAME-158` — startup_equity_upside_asymmetry (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT accept below-market cash compensation paired with capped employee upside at a for-profit startup where the founder retains uncapped equity upside.
- **WHEN:** When negotiating compensation at a founder-owned, for-profit startup that imposes compensation caps below market rate.
- **WHY:** Startups are inherently risky for employees; if the company caps employee pay below market while the founder retains unlimited salary, dividend, and exit upside, employees subsidize startup risk without receiving market salaries or risk-adjusted equity.
- **PROOF:** HN veteran shostack challenging a 'for-profit, founder-owned' employer in the Kalzumeus Salary Negotiation thread: highlights the hypocrisy of imposing below-market employee compensation caps when founder exit, dividend, and equity upside has no cap. ([source](https://news.ycombinator.com/item?id=11830598))

### `GAME-162` — competing_offer_match_assumption (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT assume a preferred large company will match a competing offer just because they have deep pockets and HR or the hiring manager verbally begs you to join.
- **WHEN:** When juggling two offers where a preferred large employer offers slightly less than a rival offer and tries to persuade you without raising pay.
- **WHY:** Even when a big company can easily afford to match and both HR and the hiring manager actively call to recruit you—even after you start elsewhere—they may still flatly refuse to budge, leaving you underpaid if you fold on verbal enthusiasm alone.
- **PROOF:** HN veteran user5994461 in the 2020 Salary Negotiation thread: received a slightly lower offer from a preferred big company whose HR and manager kept calling even after he started at the rival firm, yet they still refused to match £XYZ. ([source](https://news.ycombinator.com/item?id=24588379))

### `GAME-163` — after_tax_hours_tradeoff (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT evaluate a part-time or reduced-days pay cut in pre-tax gross percentages without calculating your after-tax net income under progressive tax brackets.
- **WHEN:** When negotiating non-cash schedule concessions such as dropping from a 5-day to a 4-day workweek in a progressive income-tax jurisdiction.
- **WHY:** Progressive tax brackets absorb a larger share of your marginal top-end pay, so a 25% gross cut for a 4-day week at ~$160k/year in the UK produces only a 12.5% reduction in net take-home pay—making time concessions twice as cheap in net terms as gross math implies.
- **PROOF:** HN veteran etothepii in the 2020 Salary Negotiation thread: calculates that under the UK progressive income tax system, dropping from 5 days to 4 days at ~$160k/yr (a 25% gross pay cut) reduces net income by only 12.5%. ([source](https://news.ycombinator.com/item?id=24588379))

### `GAME-164` — internal_raise_vs_job_hop (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT expect internal raises at an underpaying first employer to correct a botched initial salary negotiation; switch employers externally instead.
- **WHEN:** When you under-negotiated your starting salary early in your career and are deciding whether to wait for internal raises or change companies.
- **WHY:** A low initial salary anchors you far below market; switching jobs externally—combined with solid delivery and communicating business value to non-technical stakeholders—allowed roughly tripling a botched ~$50k starting salary across two job changes.
- **PROOF:** HN veteran eru in Salary negotiations for techies (2011): botched his first salary negotiation at ~$50k USD in 2009 and roughly tripled his salary by changing jobs twice, aided by talking convincingly to non-technical people. ([source](https://news.ycombinator.com/item?id=8908301))

### `GAME-171` — insolvent_employer_pay_excuse (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT accept a for-profit employer's claim that 'there is no money for market-rate pay' as benign frugality without auditing the company's solvency.
- **WHEN:** When a commercial, for-profit employer claims during compensation talks that they genuinely lack the money to pay market rates.
- **WHY:** Unlike mission-driven nonprofits, a for-profit company that cannot afford market-rate compensation lacks viable unit economics and will likely fail before long, exposing you to sudden insolvency or wasted career equity.
- **PROOF:** HN veteran droithomme in Salary Negotiations: What is Possible When There's no More Money: argues that a commercial business unable to afford market-rate pay cannot afford to stay in business for long, making the excuse a financial health red flag. ([source](https://news.ycombinator.com/item?id=5337641))

### `GAME-177` — sovereign_debt_restructuring (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT assume 90%+ aggregate creditor participation binds holdouts in sovereign bond workouts lacking Enhanced Collective Action Clauses.
- **WHEN:** Evaluating holdout blocking risk in legacy sovereign bond issuances prior to drafting a restructuring offer.
- **WHY:** Without ICMA-style Enhanced Collective Action Clauses enabling supermajority cramdowns across bond series, a small minority of distressed-debt holdouts can refuse the exchange and pursue full-principal recovery plus interest.
- **PROOF:** Post-NML Capital ICMA Enhanced CAC reforms: enacted worldwide after ~7% holdouts in Argentina's $80B default bypassed 93% aggregate participation in the 2005/2010 swaps to demand full repayment. ([source](https://scholarship.law.unc.edu/cgi/viewcontent.cgi?article=1317&context=faculty_publications))

### `GAME-205` — sovereign_debt_restructuring (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT impose steep, uneven NPV haircuts across bond series when small, high-coupon foreign-law tranches lack cross-series aggregation.
- **WHEN:** When structuring a multi-series sovereign debt exchange menu where implied losses vary sharply across maturities, coupons, or governing laws.
- **WHY:** Holdout rates rise predictably with haircut depth, smaller issue size, higher coupons, and Bloomberg liquidity because low float makes buying blocking stakes cheap while deep haircuts maximize litigation upside.
- **PROOF:** Kiel Working Paper 2175 (2021) documents a 17.7 percentage point average intra-deal haircut spread across 23 sovereign restructurings (1994-2015) and shows high haircuts on small, actively traded foreign-law bonds drove sub-90% participation in Argentina 2005 (~80%), Ukraine 1999 (50% Merrill Lynch add-on), and Greece 2012 foreign-law bonds (29% final holdout rate). ([source](https://www.kielinstitut.de/fileadmin/Dateiverwaltung/IfW-Publications/fis-import/c4328c93-0e06-48c4-a204-9d56fb81cf7b-KWP_2175.pdf))

### `GAME-146` — sales_discovery_questioning (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** NEVER ask a prospect or counterpart the open-ended question "How can I help you?" during a sales or discovery conversation.
- **WHEN:** Opening a discovery call or qualifying a busy prospect's needs at the start of a commercial conversation.
- **WHY:** Asking "How can I help you?" signals cluelessness about the buyer's reality, forces the buyer to do the mental work of figuring out where to start, and immediately frames you as a time-wasting commodity salesperson.
- **PROOF:** Chris Voss & The Black Swan Group ("How To UNFCK Your Sales In 15 Minutes or Less! [part 1]"): singles out "How can I help you?" as "the dreaded and most common robot question you could ask, which makes you sound like every other dumb salesperson," noting the buyer thinks "If you don't know how you might help me, why should I waste my time with you?" ([source](https://www.youtube.com/watch?v=yTF3qQUXiDE))

### `GAME-149` — sales_objection_handling (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT accept a surface objection like "we just don't have the budget right now" at face value by conceding or defending price; mirror the last few words instead.
- **WHEN:** Hearing a reflex budget or timing pushback during commercial negotiations before knowing whether funds exist under different terms or quarters.
- **WHY:** Taking a stated lack of budget at face value cuts off discovery prematurely or triggers needless discounting, when a simple mirror would get the buyer to reveal next-quarter budget availability or ROI thresholds.
- **PROOF:** Chris Voss & The Black Swan Group ("How To UNFCK Your Sales In 15 Minutes or Less! [part 1]"): shows that mirroring "The budget right now?" unlocks the true story behind the objection—such as budget opening next quarter or being available for the right ROI. ([source](https://www.youtube.com/watch?v=yTF3qQUXiDE))

### `GAME-209` — escalation_traps (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT declare at the final bargaining table that a walkout will begin even if 100% of economic demands are granted.
- **WHEN:** When late-night impasse talks shift from divisible wage/benefit terms to non-negotiable dominance or inevitability threats.
- **WHY:** Signaling that concessions will not avert conflict eliminates the counterparty's payoff for compromising and transforms an economic bargain into an existential sovereignty test requiring decisive defeat of the challenger.
- **PROOF:** FAA Labor Relations Director James McGurrin documented that in the early hours of August 3, 1981—before two federal mediators and PATCO's chief lawyer—PATCO President Robert Poli stated the 7 a.m. strike would proceed even if all PATCO demands were granted, leaving zero negotiated exit before Reagan fired strikers. ([source](https://www.ebhsoc.org/journal/index.php/ebhs/article/download/155/136/311))

## Tier B — Behavioral, Cognitive & Social Mechanics (24)

### `GAME-100` — coercive_punishment_sequencing (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:lean4_math`)
- **DON'T:** DO NOT rely on randomized or undisclosed single-target punishment to coerce universal compliance across a group of N agents.
- **WHEN:** Using a single-punishment threat with penalty p exceeding compliance cost r (p > r) to compel N agents to comply simultaneously, especially when common knowledge of rationality is fragile.
- **WHY:** When target selection is random or unannounced, every agent perceives only a 1/N chance of being punished; if p/N < r, expected punishment falls below compliance cost and everyone defects, whereas a pre-announced deterministic ranking (e.g., alphabetical or birthdate) plus common knowledge of rationality concentrates probability 1 onto each sequential holdout.
- **PROOF:** Dixit and Nalebuff (Thinking Strategically) military-registration coercion mechanism and Gotham/Batman crime deterrence breakdown when punishment order is unknown. ([source](https://economics.stackexchange.com/questions/52424/why-is-pre-specification-of-punishment-order-necessary-to-manipulate-compliance))

### `GAME-101` — matching_market_signaling (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT use valuable, recipient-desirable gifts as costly signals when trying to screen out opportunistic counterparties in matching negotiations.
- **WHEN:** Signaling commitment or valuation in bilateral matching markets where counterparties can exploit unconditional availability or extract transfers without genuine match intent.
- **WHY:** Valuable gifts attract opportunistic types ("gold-diggers") who feign interest solely for the transfer, while conveying unconditional availability lets the counterparty bank you as a guaranteed fallback and safely search for higher-value matches; screening opportunists requires signals that are costly to the sender yet worthless to the recipient.
- **PROOF:** Paul Oyer (Everything I Ever Needed to Know About Economics I Learned from Online Dating) and costly-signaling theory on worthless costly signals screening out gold-diggers vs. unconditional availability enabling upward search. ([source](https://economics.stackexchange.com/questions/6176/game-theory-for-showing-interest-and-availability-when-dating))

### `GAME-129` — deal_opening_framing (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER open a negotiation or deal conversation by pitching positive value or upside gains such as a 20% profitability increase.
- **WHEN:** When initiating a deal or persuasion conversation with a decision maker (such as a CEO) to overcome inertia and trigger a buy decision.
- **WHY:** 70% of buy decisions are made to avoid losses rather than capture upside; opening with a value pitch fails to activate the 5–7x loss-aversion bias that keeps decision makers up at night and skips diagnosing their real fear.
- **PROOF:** Chris Voss on Genius Network Highlights contrasting a '20% increase in profitability' pitch against 'lose 20% year over year each day you don't change,' noting that 70% of buy decisions are made to avoid losses. ([source](https://www.youtube.com/watch?v=P6ZXv8ES4SE))

### `GAME-169` — concession_decoy_anchoring (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT present a completely spotless, zero-concession setup to an aggressive auditor, boss, or negotiator who expects to find and extract a flaw.
- **WHEN:** When facing a routine inspection, review, or adversarial negotiation where the counterparty feels obligated to find and ding at least one issue.
- **WHY:** If everything appears spotless, an aggressive reviewer will keep digging until they find genuine vulnerabilities or extract costly concessions; deliberately leaving one minor, low-cost flaw visible lets them score their expected win and move on without scrutinizing core items.
- **PROOF:** HN veteran thejteam in Salary Negotiations: What is Possible When There's no More Money: shares how 7-Eleven store managers deliberately left one display slightly wrong on regional inspections so the boss could ding them on it and move on without scrutinizing the rest of the store. ([source](https://news.ycombinator.com/item?id=5337641))

### `GAME-046` — alignment_signals (`DIAMOND-S3` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** Do not treat "You're right" from a counterparty, executive, or partner as agreement and walk away satisfied instead of stopping to find where you are off track.
- **WHEN:** Persuading a team, negotiation counterparty, or partner who responds with "You're right" rather than "That's right".
- **WHY:** "You're right" is typically a polite brush-off used to make the speaker stop talking when they are off track; celebrating it and exiting the conversation leaves fundamental misalignment unresolved and destroys buy-in.
- **PROOF:** Chris Voss in "The 6 Deadly Negotiation Mistakes You’re Probably Making (Former FBI Expert Explains) Ft. Chris Voss (Part 3)": describes an executive telling Tim "Tim, you're right" during a rant, which Tim recognized meant "they're trying to politely get me to shut up, I need to stop the meeting right now. I need to back up. I need to find out where I'm off track," contrasting it with "That's right," which signals 100% agreement and felt empathy. ([source](https://www.youtube.com/watch?v=zDyTHye3Y0c))

### `GAME-056` — no_oriented_questions (`DIAMOND-S3` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** Do not chase "yes" or settle for ambiguous "maybe" responses ("I'll call you back") in an important negotiation instead of inviting a clear "no".
- **WHEN:** Seeking commitment or trying to advance dialogue in high-stakes business or sales negotiations.
- **WHY:** Pushing for "yes" triggers defensive anxiety and produces unreliable "false yes" compliance or stalling "maybes" that leave you with zero leverage, whereas being afraid of "no" blocks the clearest signal of the counterparty's real boundaries.
- **PROOF:** Chris Voss in "The 6 Deadly Negotiation Mistakes You’re Probably Making (Former FBI Expert Explains) Ft. Chris Voss (Part 1 & 2)": states "yes is a useless word... in any important negotiation, I don't bother with yes at all" and "yes is commitment. Yes is hesitation. Yes is concern. That's why people are really good at the false yes," while noting "maybe's are what kill you" and "no" establishes where someone actually stands as a starting point. ([source](https://www.youtube.com/watch?v=zDyTHye3Y0c))

### `GAME-143` — discovery_correction_dynamics (`DIAMOND-S3` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** NEVER try to correct your counterpart's misconceptions during discovery or pushback; always set up the exchange so they correct you instead.
- **WHEN:** Uncovering hidden constraints, internal decision-makers, or motives while a counterpart is withholding information or stalling.
- **WHY:** Correcting the counterpart triggers adversarial ego defense and hardens their resistance, whereas letting them correct you triggers a rewarding feeling of mentoring and helping, shifting them from across the table onto your side.
- **PROOF:** Chris Voss & The Black Swan Group ("How to Get The Truth Without Asking for it Directly! [part 1]"): emphasizes "getting corrected, not correcting them, getting corrected" and explains that when a car salesperson corrects a label ("Well, it's actually the manager that sets the floor price"), they step onto your side of the table as a mentor rather than an adversary. ([source](https://www.youtube.com/watch?v=ZG0S-4oNNuI))

### `GAME-151` — negotiation_leverage_dynamics (`DIAMOND-S3` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT rely on rational business-school bargaining models that chase premature "yes" agreements instead of inviting the counterpart to say "no".
- **WHEN:** Dealing with aggressive or guarded counterparts in high-stakes business deals or crises where you appear to have little leverage.
- **WHY:** Rational bargaining and "getting to yes" push counterparts into cornered defensiveness and conceal true deal-breakers, destroying your leverage when a counterpart feels pressured rather than safe to voice "no" and reveal real constraints.
- **PROOF:** Chris Voss & Foundr ("FBI Negotiator Explains How to Win Any Deal (Without Compromise) [part 1]"): contrasts FBI hostage-tested tactical empathy against rational bargaining models taught in business schools, explaining that chasing "yes" destroys leverage and costs millions while forcing or allowing "no" unlocks real control and hidden information. ([source](https://www.youtube.com/watch?v=awJUQ-ucNP8))

### `GAME-055` — negotiation_preparation (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** Do not hold yourself back from coming to the negotiation table until you have gathered all information upfront out of fear of being caught off guard.
- **WHEN:** Preparing for a negotiation where you hesitate to engage because you feel under-informed or fear unexpected turns.
- **WHY:** Assuming you must arrive with complete information causes unnecessary delay and misses the fact that the live table itself is the highest-signal venue for extracting the counterparty's true constraints and information.
- **PROOF:** Chris Voss in "The 6 Deadly Negotiation Mistakes You’re Probably Making (Former FBI Expert Explains) Ft. Chris Voss (Part 1)": explains "we don't just use information, we gather it and use it... The table's the best place to gather information," and notes roughly a third of people hold themselves back because they are horrified at getting caught off guard. ([source](https://www.youtube.com/watch?v=zDyTHye3Y0c))

### `GAME-128` — loss_aversion_calibration (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT calibrate your persuasion strategy assuming the counterparty weighs losses equally with gains, or even at the textbook 2x prospect-theory ratio.
- **WHEN:** When modeling how a counterparty will react to risk, concessions, or status-quo trade-offs during high-stakes deal negotiations.
- **WHY:** Because perceived loss distorts a person's view of reality by 5 to 7 times rather than 1x or 2x, underestimating loss sensitivity leaves you blind to the primary force blocking their decision.
- **PROOF:** Chris Voss on Genius Network Highlights citing Daniel Kahneman's interview clarification that perceived loss actually outweighs equivalent gain by 5 to 7 times (Kahneman and Tversky lowered it to 2x only to reduce colleague pushback). ([source](https://www.youtube.com/watch?v=P6ZXv8ES4SE))

### `GAME-130` — diagnostic_discovery (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT launch into your own talking points or proposals before getting the counterparty talking to reveal what loss they perceive and how they see it.
- **WHEN:** At the start of a negotiation when you have not yet identified the specific downside or threat occupying the counterparty's mind.
- **WHY:** Since the counterparty's view of loss bends their perception of reality by five times, speaking before surfacing their exact perceived loss and mental framing guarantees your arguments miss the real driver of the deal.
- **PROOF:** Chris Voss on Genius Network Highlights explaining that negotiators must start by getting the counterparty talking to uncover what they think the loss is and how they view it before trying to shift it. ([source](https://www.youtube.com/watch?v=P6ZXv8ES4SE))

### `GAME-131` — tactical_empathy (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT try to override a counterparty's loss fears with direct argument instead of listening for specific cues and using tactical empathy for guided discovery.
- **WHEN:** After a counterparty reveals a perceived loss that is distorting their view of reality and stalling movement toward an agreement.
- **WHY:** Direct persuasion fails against deeply held loss calculations; without targeting specific cues via tactical empathy and guided discovery, the counterparty never shifts their own framing of the loss.
- **PROOF:** Chris Voss on Genius Network Highlights explaining that neuroscience-informed tactical empathy looks for very specific loss cues and uses therapist-style guided discovery so the counterparty sees the loss differently. ([source](https://www.youtube.com/watch?v=P6ZXv8ES4SE))

### `GAME-132` — rapport_calibration (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT overextend concessions during negotiations out of a personal default of wanting to be liked by the counterparty.
- **WHEN:** When negotiating deal terms with a counterparty with whom you already share strong personal rapport and social warmth.
- **WHY:** Seeking likeability pushes you to concede value early without reciprocal protections, leaving you resentful and holding the short end of the stick once terms harden.
- **PROOF:** Live case study in Chris Voss's Genius Network Highlights session where a founder/agency negotiator admits wanting to be liked caused him to overextend himself and end up with 'the short end of the stick' in an investment-plus-marketing deal. ([source](https://www.youtube.com/watch?v=P6ZXv8ES4SE))

### `GAME-134` — impasse_communication (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT go silent for days out of discomfort or fear of hurting rapport when formalized contract numbers diverge from earlier verbal discussions.
- **WHEN:** When written or formalized terms arrive showing an unexpected gap (such as a lower budget) in a high-rapport deal and you feel stuck on how to respond.
- **WHY:** Going dark for days abandons momentum and leaves you paralyzed without uncovering what loss or constraint caused the counterparty to change the formalized numbers.
- **PROOF:** Live case study in Chris Voss's Genius Network Highlights session where a negotiator froze and went silent for two days after seeing the formalized marketing budget drop, stalling the deal because he feared damaging rapport. ([source](https://www.youtube.com/watch?v=P6ZXv8ES4SE))

### `GAME-135` — vc_fundraising_pipeline_management (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT treat a VC's "maybe", soft deferral, or polite non-denial as live interest or wait for an explicit "no".
- **WHEN:** When pitching venture capitalists and receiving ambiguous follow-ups or hedged interest instead of a clear rejection or term sheet.
- **WHY:** VCs systematically use indirect phrasing to avoid saying "no" and preserve optionality; treating a "maybe" as an active prospect drains founder time, runway, and momentum far more expensively than an outright rejection.
- **PROOF:** Thomas Ptacek (tptacek) in HN thread "Tell HN: Dealing with VCs, my experience", warning that VCs have many ways to avoid using the word "no" and that "'Maybe' is so much more expensive than 'no'". ([source](https://news.ycombinator.com/item?id=866299))

### `GAME-139` — vc_confidentiality_counterparty_selection (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER do repeat business with or trust a VC who deliberately leaks competing startups' pitches to you after investing.
- **WHEN:** When an existing or prospective VC investor offers you confidential pitch materials from rival companies currently pitching their fund.
- **WHY:** A VC who feeds competitor pitches to a portfolio company demonstrates zero confidentiality discipline and cannot be trusted, meaning your own sensitive strategy, metrics, and pitch materials are equally exposed to future rivals.
- **PROOF:** Practitioner jacquesm in HN thread "Tell HN: Dealing with VCs, my experience", recounting a VC who fed them pitches of competing companies after investing and concluding that such a VC cannot be trusted or dealt with again. ([source](https://news.ycombinator.com/item?id=866299))

### `GAME-153` — exploding_offer_pipeline_leverage (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT halt your active interview pipeline or accept an exploding offer on day one; wait until the final deadline day while keeping other offers in play.
- **WHEN:** When a hiring company gives you a short-fuse exploding offer while you still have active interviews or pending pipelines elsewhere.
- **WHY:** Capitulating early forfeits your highest-return leverage—competing options and the hiring company's sunk cost in qualifying you—locking you into a lower compensation baseline that later in-role raises and promotions rarely match.
- **PROOF:** HN veteran sammorrowdrums on salary negotiation exploding offers: notes exploding offers often do not actually explode, waiting until the final day reveals how your rest of pipeline is progressing, and initial offer leverage beats in-role pay rises. ([source](https://news.ycombinator.com/item?id=37239747))

### `GAME-047` — asymmetric_value_discovery (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** Do not withhold planned deliverables from a counteroffer argument merely because you cannot precisely quantify their dollar impact in advance.
- **WHEN:** When justifying a counteroffer for outcomes (such as audience growth, brand, or process improvements) whose exact revenue figure you cannot calculate externally.
- **WHY:** Skipping unquantified outcomes leaves the employer focused strictly on your salary cost, whereas enumerating concrete milestones forces the employer's own imagination to supply the financial upside—and iterating with direct questions puts them on the spot to monetize the gain themselves.
- **PROOF:** Career coach Andy in "How to Negotiate Salary After Job Offer | Show Your Value in a Counteroffer" states: "if you say well I can't quantify it I don't even care list out what it is you're going to accomplish and let their imagination run," demonstrating asking a business owner directly what +100,000 YouTube followers equates to in money to put them on the spot. ([source](https://www.youtube.com/watch?v=SjvS20YqUJ4))

### `GAME-050` — compensation_anchoring (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** Do not make a salary counteroffer by simply stating a higher target number (e.g., "I want 120, not 100") or asserting "I'm worth more" without shifting focus to future employer ROI.
- **WHEN:** When presenting a counteroffer after receiving a verbal or written job offer.
- **WHY:** At offer time, the employer's attention is locked on immediate payroll cost rather than Year-1 value creation; stating an unanchored higher number gives the decision-maker no business rationale to override their cost focus.
- **PROOF:** Career coach Andy in "How to Negotiate Salary After Job Offer | Show Your Value in a Counteroffer" explains why candidates lose: "the fact that you say well I want 120 not 100 I don't care... you need to get my eyes off the hundred and on the 2 million." ([source](https://www.youtube.com/watch?v=SjvS20YqUJ4))

### `GAME-140` — accusations_audit_defusal (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT avoid voicing the worst negative assumptions or criticisms your counterpart holds about you out of fear of how they will react.
- **WHEN:** Opening or resetting a tense negotiation where the counterpart is guarded, stalled on price, or silently harboring skepticism toward your motives.
- **WHY:** Leaving the counterpart's negative assumptions unspoken allows those suspicions to control the interaction—making you the hostage to their unspoken fears—whereas calling them out first neutralizes the threat and lowers their defensive guard.
- **PROOF:** Chris Voss & The Black Swan Group ("How to Get The Truth Without Asking for it Directly! [part 1]"): demonstrates an Accusations Audit when buying a car from a salesman who refuses to budge on price by preemptively stating "You probably think I'm here to either get a cheap deal or I'm just shopping around. It will waste your time." ([source](https://www.youtube.com/watch?v=ZG0S-4oNNuI))

### `GAME-141` — tactical_empathy_tonality (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT deliver an accusations audit in a stiff, defensive, or deadly serious tone when calling out a counterpart's negative assumptions.
- **WHEN:** Delivering an accusations audit to defuse suspicion at the start of a price or commercial negotiation.
- **WHY:** A tense or confrontational delivery makes the negative statements sound like accusations or hostility rather than disarming acknowledgment, keeping threat defenses elevated instead of removing you as a threat.
- **PROOF:** Chris Voss & The Black Swan Group ("How to Get The Truth Without Asking for it Directly! [part 1]"): explicitly instructs negotiators delivering a car-buying accusations audit to "say it like that. Be playful. Removes you as a threat when you're playful." ([source](https://www.youtube.com/watch?v=ZG0S-4oNNuI))

### `GAME-142` — dynamic_silence_neurochemistry (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** NEVER speak or fill the silence before waiting at least six full seconds (counting "thousands" silently) after delivering an accusations audit or emotional label.
- **WHEN:** Immediately after delivering an accusations audit or labeling a counterpart's emotional pressure during discovery or price pushback.
- **WHY:** Neurochemicals triggered by an audit or label require at least six seconds to run their course through the counterpart's brain; jumping in early rescues them from the awkward gap before that discomfort compels them to spill the real constraint.
- **PROOF:** Chris Voss & The Black Swan Group ("How to Get The Truth Without Asking for it Directly! [part 1]"): warns negotiators to "Get a PhD in shutting up... wait six seconds. Count thousands to yourself to let the neurochemicals run their course through the brain. Takes at least six seconds for them to have full impact," citing a car-price label ("Seems like you've got some pressure on you to keep this price high") that prompts the salesperson to reveal the manager sets the floor. ([source](https://www.youtube.com/watch?v=ZG0S-4oNNuI))

### `GAME-144` — emotional_labeling_discovery (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT withhold a well-intentioned emotional label out of fear of guessing wrong, and DO NOT abandon labeling for small talk or direct interrogation.
- **WHEN:** Trying to extract hidden constraints or motivations when a counterpart is hiding behind polite small talk or evasive answers.
- **WHY:** Direct questioning and polite small talk allow counterparts to keep their guard up and conceal sensitive facts, whereas a bold—even slightly inaccurate—emotional label forces them to open up and volunteer the true story to set the record straight.
- **PROOF:** Chris Voss & The Black Swan Group ("How to Get The Truth Without Asking for it Directly! [part 1]"): notes that "secrets hide behind small talk" and that even a well-intentioned mislabel makes the counterpart lower their guard to correct you with the real story on a silver platter. ([source](https://www.youtube.com/watch?v=ZG0S-4oNNuI))

### `GAME-160` — credential_selectivity_framing (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** NEVER state an award, grant, or achievement by its name or dollar value alone without specifying the exact selection ratio or percentile.
- **WHEN:** When positioning yourself on a resume or during compensation and value-framing discussions, especially when transitioning from academia to industry.
- **WHY:** Business decision-makers dismiss small absolute sums like a $7,000 scholarship as minor in commercial terms; leading with relative selectivity (such as two best out of 10,000 graduate students or only 0.05% of applicants) immediately proves top-1% caliber and raises callbacks.
- **PROOF:** HN veteran SatvikBeri in patio11's Salary Negotiation thread: recounts a friend whose $7,000 graduate grant looked minor until she led on line one with 'only 0.05% of applicants got the grant' (two out of 10,000), driving significantly more callbacks. ([source](https://news.ycombinator.com/item?id=3501366))
