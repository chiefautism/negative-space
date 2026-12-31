# Game Theory, Mechanism Design & Strategy — Negative-Space Constraints (`42` verified)

> Dollar auction, hold-up, adverse selection, moral hazard, brinkmanship & coordination failures  
> **Compressed constraints:** `42` | **Back to:** [README.md](../README.md)

## Tier S — Hard Laws, Proofs, Filings, Recalls, Exploits & Precedents (24)

### `GAME-001` — agency_theory
- **DON'T:** DO NOT grant unchecked operational discretion to an agent whose interests conflict with the principal's when the agent holds private information about its actions and intentions.
- **WHEN (Context/Regime):** Principal-agent delegations where goals diverge and the principal cannot monitor the agent's true effort, actions, or risk intentions.
- **WHY IT BREAKS:** The agent exploits the observability gap and principal-borne consequences to take riskier or self-serving actions that maximize the agent's utility while imposing uncompensated risk and losses on the principal.
- **PROOF:** Agency theory shows that under asymmetric information and conflicting interests, an agent who knows more than the principal about its actions or intentions has a systematic incentive to act too riskily relative to the principal's interests. ([source](https://en.wikipedia.org/wiki/Moral_hazard))

### `GAME-002` — algorithmic_game_theory
- **DON'T:** Do NOT expose failure patterns or other agents' initial preferences to rational agents in uniform consensus protocols that rely on Nash equilibrium to deter deviation under general omission failures.
- **WHEN (Context/Regime):** Game-theoretic rational uniform consensus with n > 2t + 1 agents under general omission failures using link-state fault detection and message-chain validation.
- **WHY IT BREAKS:** The proof that rational agents have no incentive to deviate from consensus depends on blindness (randomness) of failure patterns and initial preferences; leaking them allows strategic agents to condition omissions on known state and profit from deviating out of equilibrium.
- **PROOF:** "Rational Uniform Consensus with General Omission Failures" (arXiv:2208.07740v1) proves its rational uniform consensus protocol is a Nash equilibrium only under the condition that failure patterns and initial preferences are blind (randomized) alongside n > 2t + 1. ([source](http://arxiv.org/abs/2208.07740v1))

### `GAME-003` — asymmetric_signaling
- **DON'T:** NEVER treat a cheap or uniformly affordable signal as credible evidence of unobservable quality under incomplete information.
- **WHEN (Context/Regime):** Communication and decision-making under incomplete information where high- and low-quality signalers compete to influence a receiver's choice.
- **WHY IT BREAKS:** Signals are informative only when they are differentially costly—highly expensive for low-quality signalers to produce or imitate and cheaper for high-quality ones; non-differential signals can be cheaply mimicked by low-quality types, destroying informational credibility.
- **PROOF:** Economic signaling theory demonstrates that signals only carry credible information when production, maintenance, or false-signaling costs are differentially prohibitive for low-quality signalers. ([source](https://en.wikipedia.org/wiki/Signalling_%28economics%29))

### `GAME-004` — common_pool_resources
- **DON'T:** DO NOT leave a shared, rivalrous resource open to unrestricted individual extraction expecting voluntary restraint to prevent depletion.
- **WHEN (Context/Regime):** Shared resource regimes where each extraction unit yields direct private benefit to the user while its depletion cost is spread across the entire community.
- **WHY IT BREAKS:** Because each actor captures the full upside of marginal overuse while paying only a small fraction of the communal cost, over-exploitation is individually rational for every participant, inevitably degrading or exhausting the shared resource.
- **PROOF:** Garrett Hardin's 1968 tragedy of the commons analysis (tracing back to Aristotle) establishes that unconstrained shared-cost access makes individual overuse rational and depletes the commons unless replaced by 'mutual coercion, mutually agreed upon.' ([source](https://en.wikipedia.org/wiki/Tragedy_of_the_commons))

### `GAME-005` — congestion_games
- **DON'T:** NEVER deploy an identical deterministic decision rule across symmetric agents competing for a capacity-constrained resource without communication.
- **WHEN (Context/Regime):** Simultaneous binary attendance choices by a fixed population without visibility into others' choices, where utility turns negative above a crowding threshold (e.g., 60% attendance).
- **WHY IT BREAKS:** Any shared deterministic pure strategy is mathematically self-defeating: if it predicts under-capacity, every agent attends and causes overcrowding; if it predicts overcrowding, nobody attends and everyone misses the utility. Only probabilistic mixed strategies sustain equilibrium.
- **PROOF:** Analysis of the single-stage El Farol Bar problem proves every symmetric deterministic pure strategy fails at the 60% crowding threshold, whereas a unique symmetric mixed-strategy Nash equilibrium exists. ([source](https://en.wikipedia.org/wiki/El_Farol_Bar_problem))

### `GAME-006` — contract_theory
- **DON'T:** DO NOT make noncontractible, relationship-specific upfront investments before locking down optimal transaction terms (quality, quantity, delivery) with a counterparty.
- **WHEN (Context/Regime):** Incomplete-contract settings where upfront assets must be tailored to a specific partner before exact quality specs, delivery schedules, or quantities can be contracted with certainty.
- **WHY IT BREAKS:** Once the irreversible relationship-specific commitment is made, your outside options drop and the counterparty acquires ex-post bargaining leverage to expropriate the surplus created by your investment.
- **PROOF:** Incomplete-contract theory establishes that once party A commits to a relationship-specific investment before optimal specifications can be determined, party B gains bargaining power and can 'hold up' party A for the value of that commitment. ([source](https://en.wikipedia.org/wiki/Hold-up_problem))

### `GAME-007` — contract_theory
- **DON'T:** DO NOT expect partners to invest efficiently in relationship-specific cooperation when incomplete contracts leave future transaction terms open to ex-post hold-up.
- **WHEN (Context/Regime):** Joint production or supply relationships requiring pre-transaction relationship-specific investments under uncertain future operational parameters.
- **WHY IT BREAKS:** Because rational investors foresee that a partner can hold them up after commitments are sunk and cannot guarantee a return on their investment, they withhold capital and cooperate below the efficient level.
- **PROOF:** Hold-up theory proves that parties refrain from optimal cooperation and underinvest in relation-specific capital because they cannot guarantee themselves protection against ex-post hold-up, generating severe economic cost. ([source](https://en.wikipedia.org/wiki/Hold-up_problem))

### `GAME-008` — cooperation_dilemmas
- **DON'T:** NEVER rely on voluntary mutual cooperation in a single-round interaction where unilateral defection strictly outperforms mutual cooperation.
- **WHEN (Context/Regime):** A one-shot interaction between two rational agents with no future rounds, where defecting yields a higher individual payoff than cooperating regardless of the partner's move, even though mutual cooperation beats mutual defection.
- **WHY IT BREAKS:** Because defection is individually rational for each agent in isolation, both agents choose defection and lock in a mutually inferior payoff instead of capturing the shared surplus of cooperation.
- **PROOF:** Merrill Flood and Melvin Dresher's 1950 RAND Prisoner's Dilemma formulation (named by Albert W. Tucker) establishes that single-round individual rationality drives both agents to defect despite mutual cooperation offering a higher payoff to both. ([source](https://en.wikipedia.org/wiki/Prisoner%27s_dilemma))

### `GAME-009` — cooperation_dilemmas
- **DON'T:** DO NOT extrapolate single-round Prisoner's Dilemma defection strategies to repeated interactions, or assume iterated cooperation norms survive once play becomes one-off.
- **WHEN (Context/Regime):** Strategic interactions transitioning between multi-round repeated play with the same rational partner and isolated single-shot encounters.
- **WHY IT BREAKS:** Repeated play alters incentives so rational cooperation can emerge across rounds, whereas collapsing future rounds removes intertemporal discipline and reverts the rational equilibrium to immediate defection.
- **PROOF:** In Flood and Dresher's 100-round RAND experiment, Armen Alchian and John Williams frequently cooperated; John Nash observed that rational behavior in the iterated game differs fundamentally from the single-round version. ([source](https://en.wikipedia.org/wiki/Prisoner%27s_dilemma))

### `GAME-010` — information_asymmetry
- **DON'T:** NEVER price or operate a pooled two-sided market expecting high-quality sellers to participate alongside hidden low-quality sellers without quality verification.
- **WHEN (Context/Regime):** Markets with one-sided information asymmetry where sellers know product quality (e.g., hidden flaws in used cars) and buyers cannot observe or confirm quality prior to purchase.
- **WHY IT BREAKS:** Because buyers cannot verify quality, their willingness to pay drops to a discounted pooled price reflecting the risk of buying a lemon; this reduced price falls below high-quality sellers' reservation value, driving high-quality goods out, increasing the share of lemons, and destroying mutually beneficial trades.
- **PROOF:** George Akerlof's "Market for 'Lemons'" model proves that asymmetric quality information drives high-quality used cars out of the market even when high-quality cars are worth more to both buyer and seller than low-quality cars. ([source](https://en.wikipedia.org/wiki/Adverse_selection))

### `GAME-011` — public_goods
- **DON'T:** DO NOT provision non-excludable public goods or shared pools without clearly defined property rights, fees, tolls, or tax enforcement.
- **WHEN (Context/Regime):** Non-excludable, non-rivalrous public goods or common-pool resources where non-payers cannot be barred from consumption and property rights are neither defined nor enforced.
- **WHY IT BREAKS:** Because users capture full benefits without paying fees, tolls, or taxes, rational self-interest favors free-riding, starving funding for provision and driving resource under-production, overuse, or degradation.
- **PROOF:** Public-goods and free-rider economics show that non-excludable, non-rivalrous goods and poorly defined property rights strip consumers of contribution incentives, leading to under-production, overuse, or degradation. ([source](https://en.wikipedia.org/wiki/Free-rider_problem))

### `GAME-012` — public_goods_free_riding
- **DON'T:** DO NOT design a collective safeguard or public-good trigger that relies on one uncompensated bystander paying a private cost while non-volunteers capture the full benefit.
- **WHEN (Context/Regime):** Multi-actor situations where a public good is created only if at least one person pays an arbitrary private sacrifice, non-volunteers benefit freely, and inaction harms everyone.
- **WHY IT BREAKS:** Because the sole volunteer receives no differential reward beyond the shared good while paying the full cost, every individual has a greater incentive to freeride than to sacrifice themselves, driving diffusion of responsibility and mutual failure.
- **PROOF:** The Volunteer's Dilemma (illustrated by neighborhood power-outage reporting) shows that independent bystanders face a dominant incentive to freeride rather than bear the sacrifice, leading to the worst outcome for all if no one volunteers. ([source](https://en.wikipedia.org/wiki/Volunteer%27s_dilemma))

### `GAME-013` — public_goods_free_riding
- **DON'T:** DO NOT rely on secret, unmonitored voluntary contributions to fund a shared pool whose multiplied output is distributed equally regardless of individual input.
- **WHEN (Context/Regime):** Multi-player pooling where individuals secretly choose how many private tokens to contribute to a common pot whose multiplied sum is shared across all players.
- **WHY IT BREAKS:** Because each player's payoff equals their withheld endowment ("private consumption") plus their fraction of the multiplied pool, keeping private tokens retains 100% of private value while still capturing the shared benefit of others' contributions, systematically rewarding free-riding.
- **PROOF:** The experimental Public Goods Game demonstrates structural free-riding whenever private consumption is paired with equal distribution of a multiplied common pool. ([source](https://en.wikipedia.org/wiki/Public_goods_game))

### `GAME-014` — restructuring_support_agreements
- **DON'T:** Do not enter Chapter 11 with contested secured debt classes without first executing a binding Support Agreement covering the statutory supermajority of secured notes and bank credit claims.
- **WHEN (Context/Regime):** Preparing a Chapter 11 reorganization across multiple senior secured debt classes (secured bonds and credit agreements).
- **WHY IT BREAKS:** Chapter 11 plan confirmation requires at least two-thirds in dollar amount acceptance from impaired voting classes; failing to lock in >2/3 of secured noteholders and 100% of credit agreement lenders pre-filing leaves the reorganization exposed to blocking holdout creditors.
- **PROOF:** Granite Broadcasting Corp. (2006-12-13 Form 8-K): On its December 11, 2006 Chapter 11 filing date, the Company entered a Support Agreement with holders of more than two-thirds of the principal amount of its 9 3/4% Senior Secured Notes Due 2010 and 100% of its Existing Credit Agreement Claims, binding them to vote in favor of the proposed reorganization plan. ([source](https://www.sec.gov/Archives/edgar/data/839621/000110465906081239/a06-25579_18k.htm))

### `GAME-015` — risk_allocation
- **DON'T:** DO NOT shield a counterparty from the downside costs of post-contract risk choices while their behavior remains unobservable to the cost-bearer.
- **WHEN (Context/Regime):** Post-transaction financial or insurance contracts under information asymmetry where the risk-taker controls actions or intentions that the cost-bearing party cannot observe.
- **WHY IT BREAKS:** Because the risk-taker retains private knowledge and no longer bears the full cost of failure, their incentives shift after the transaction toward taking excessive risk at the expense of the party absorbing the losses.
- **PROOF:** Moral-hazard theory demonstrates that an insured corporation takes on higher risk after a contract takes effect because it knows its insurer will pay the resulting costs. ([source](https://en.wikipedia.org/wiki/Moral_hazard))

### `GAME-016` — security_studies
- **DON'T:** DO NOT unilaterally increase military strength assuming rival states will interpret the buildup as purely defensive.
- **WHEN (Context/Regime):** Competitive or anarchic rivalries where adversaries cannot verify each other's true strategic intentions.
- **WHY IT BREAKS:** Because rivals cannot tell whether growing military capacity is meant for defense or future offense, your defensive buildup threatens their security, prompting counter-buildups and an escalation spiral that leaves all parties worse off than intended.
- **PROOF:** John H. Herz (1950) and Herbert Butterfield formalized the security dilemma ('spiral model') as a political prisoner's dilemma in which one state's security-increasing measures generate fear, escalation, and undesired conflict among other states. ([source](https://en.wikipedia.org/wiki/Security_dilemma))

### `GAME-017` — security_studies
- **DON'T:** DO NOT field weapons or force postures with indistinguishable offensive/defensive signatures during crises when offense holds a tactical advantage over defense.
- **WHEN (Context/Regime):** Geopolitical or military rivalries governed by technologies and geography that favor offensive first strikes and blur offensive versus defensive capabilities.
- **WHY IT BREAKS:** When defensive deployments look identical to offensive preparations and striking first yields a decisive edge, rivals cannot afford to wait for proof of benign intent, maximizing preemptive fear and spiral intensity.
- **PROOF:** Security dilemma theory explicitly demonstrates that escalation spirals become particularly intense when (1) offensive and defensive weapons are hard to distinguish and (2) offense has the advantage over defense due to technology or geography. ([source](https://en.wikipedia.org/wiki/Security_dilemma))

### `GAME-018` — sequential_auctions
- **DON'T:** DO NOT enter a low opening bid in a second-loser-pays sequential auction assuming short-term marginal profit calculations will keep total bids bounded.
- **WHEN (Context/Regime):** Non-zero-sum sequential bidding contests where the highest bidder wins the prize and the second-highest bidder must also forfeit their bid amount.
- **WHY IT BREAKS:** Once outbid, the runner-up faces a guaranteed sunk loss for nothing versus bidding one small increment higher to pursue a positive net return or smaller loss; this asymmetric margin forces rational step-by-step escalation past the prize's actual value.
- **PROOF:** Martin Shubik's dollar auction shows that starting at a 5-cent bid for a $1 bill invites 10-cent and 15-cent counterbids, forcing the trailing bidder to bid 20 cents to convert a 10-cent loss into an 80-cent gain, spiraling short-term rational moves into long-run irrational overbidding. ([source](https://en.wikipedia.org/wiki/Dollar_auction))

### `GAME-019` — social_choice_theory
- **DON'T:** DO NOT design or adopt an ordinal ranked-choice voting or group aggregation rule expecting it to eliminate spoiler effects or satisfy independence of irrelevant alternatives.
- **WHEN (Context/Regime):** Group decision-making or elections over three or more alternatives that aggregate individual ordinal preference rankings.
- **WHY IT BREAKS:** By Arrow's impossibility theorem, no ordinal-utility rule satisfies independence of irrelevant alternatives, so the group choice between A and B can flip based on the quality or presence of a third unrelated option C, while majority rule can produce non-transitive self-contradictory cycles.
- **PROOF:** Kenneth Arrow's impossibility theorem generalizes Condorcet's voting paradox to prove that no ordinal-utility group decision rule—including majoritarian, oligarchic, collective, or consensus rules—can satisfy independence of irrelevant alternatives or eliminate spoilers. ([source](https://en.wikipedia.org/wiki/Arrow%27s_impossibility_theorem))

### `GAME-020` — social_choice_theory
- **DON'T:** DO NOT select choose-one plurality or instant-runoff voting when low spoiler sensitivity in multi-candidate contests is required.
- **WHEN (Context/Regime):** Multi-candidate elections or group rankings where minor third-party alternatives can enter the ballot.
- **WHY IT BREAKS:** While no ranked rule eliminates spoilers entirely, plurality-based procedures like choose-one and instant-runoff voting amplify spoiler vulnerability and trigger outcome flips in scenarios where less sensitive rules do not.
- **PROOF:** Social choice results following Arrow's impossibility theorem show that spoiler frequency varies dramatically by rule and that plurality-rule methods like choose-one and instant-runoff voting are highly sensitive to spoilers. ([source](https://en.wikipedia.org/wiki/Arrow%27s_impossibility_theorem))

### `GAME-021` — social_choice_voting
- **DON'T:** NEVER assume majority pairwise voting across three or more options yields a transitive group preference or a stable winner.
- **WHEN (Context/Regime):** Group decisions or elections over three or more alternatives aggregated via pairwise majority rule, even when every individual voter holds strictly rational, non-contradictory preferences.
- **WHY IT BREAKS:** Aggregating individually rational rankings via majority rule can produce intransitive Condorcet cycles where every choice is defeated by more than half the electorate in favor of another option, creating self-contradictory outcomes and spoiler effects.
- **PROOF:** Marquis de Condorcet's voting paradox demonstrates that rock-paper-scissors preference cycles (A > B, B > C, C > A) emerge under majority rule with three or more alternatives even when every individual voter's preferences are rational and transitive. ([source](https://en.wikipedia.org/wiki/Condorcet_paradox))

### `GAME-022` — strategic_communication
- **DON'T:** NEVER treat costless, non-binding, unverifiable statements ('cheap talk') as credible commitments when sender and receiver incentives diverge.
- **WHEN (Context/Regime):** Games or negotiations where messages are free to transmit and receive, impose zero binding constraints on future strategic choices, and cannot be verified by a third party such as a court.
- **WHY IT BREAKS:** Because cheap talk neither directly alters payoffs nor enables external enforcement or verification, a sender pays zero penalty for deception and can misrepresent private information with impunity outside pure coordination alignment.
- **PROOF:** Crawford and Sobel's cheap talk framework demonstrates that costless, non-binding, unverifiable messages allow agents to lie with impunity, unlike costly signaling where message cost depends on the state of the world. ([source](https://en.wikipedia.org/wiki/Cheap_talk))

### `GAME-023` — timing_games
- **DON'T:** DO NOT enter a war-of-attrition timing contest or all-pay auction treating endurance costs as recoverable or assuming only the winner pays.
- **WHEN (Context/Regime):** Dynamic timing contests or second-price all-pay auctions where competitors wait each other out for a prize of value V while incurring real time-dependent or bid costs.
- **WHY IT BREAKS:** Because every participant pays real accumulated costs from elapsed time (or the loser's bid in an all-pay auction) regardless of outcome, losing yields -b and prolonged contests erode even the winner's net payoff to V - b.
- **PROOF:** John Maynard Smith's war of attrition model (with ESS solved by Bishop & Cannings) models the contest as a second-price all-pay auction where a player bidding b receives -b if they lose and V - b if they win. ([source](https://en.wikipedia.org/wiki/War_of_attrition_%28game%29))

### `GAME-024` — trust_and_coordination
- **DON'T:** NEVER commit unilaterally to a high-upside joint venture without assurance of your partner's commitment when the partner holds a safe solo fallback.
- **WHEN (Context/Regime):** Simultaneous, unobservable choices between an ambitious cooperative goal that fails completely if attempted alone and a modest, guaranteed unilateral option.
- **WHY IT BREAKS:** Hunting the high-value target alone fails completely while the solo fallback yields guaranteed value with less effort and time; uncertainty about the partner's cooperation pits safety against social cooperation and induces retreat to the inferior solo option.
- **PROOF:** In the Stag Hunt (assurance game), two hunters decide independently without communication; because one hunter cannot catch a stag alone, rational players retreat to hunting a hare solo despite its far lower payoff. ([source](https://en.wikipedia.org/wiki/Stag_hunt))

## Tier A — Repeated Empirical Failure Modes & Postmortems (6)

### `GAME-025` — asymmetric_signaling
- **DON'T:** DO NOT deploy targeted signals or unguarded observable actions in open channels without accounting for unintended signals and third-party reaction costs.
- **WHEN (Context/Regime):** Asymmetric-information environments where actions or signals aimed at a target receiver are observable by unintended third-party audiences.
- **WHY IT BREAKS:** Observable behavior transmits unintended signals to receivers even without deliberate intent to communicate, and targeted signals trigger "reaction costs" whenever unintended observers perceive them and retaliate or respond negatively.
- **PROOF:** Economic signaling analysis identifies both unintentional signals from observable behavior and "reaction costs" when unintended audiences respond negatively to a signal directed elsewhere. ([source](https://en.wikipedia.org/wiki/Signalling_%28economics%29))

### `GAME-026` — attritional_strategy
- **DON'T:** DO NOT trade irreplaceable veteran forces, key commanders, or finite capital for tactical wins against an adversary with a continuous replenishment pipeline.
- **WHEN (Context/Regime):** Multi-battle attritional campaigns where the victor lacks local recruiting or reinforcement capacity while the opponent can continuously replenish manpower and materiel.
- **WHY IT BREAKS:** Winning engagements at high irreplaceable cost permanently hollows out your operational core and leadership, whereas the opponent absorbs defeats and regenerates fresh capacity, converting cumulative tactical victories into strategic ruin.
- **PROOF:** In the Pyrrhic War (280–279 BC), Pyrrhus defeated Rome at Heraclea and Asculum but lost most of his army and principal commanders with no replacements available, while Rome refilled its camp 'as from a fountain,' leading Pyrrhus to warn that one more such victory would ruin him. ([source](https://en.wikipedia.org/wiki/Pyrrhic_victory))

### `GAME-027` — institutional_inertia
- **DON'T:** NEVER authorize temporary crisis spending, emergency bureaucracies, or provisional scope expansions assuming they can be cleanly rolled back after the emergency ends.
- **WHEN (Context/Regime):** Expanding government budgets, bureaucratic organizations, or corporate scope ostensibly for temporary emergencies such as wars, natural disasters, or economic crises.
- **WHY IT BREAKS:** Like a mechanical ratchet that moves forward easily but locks against reversal, temporary crisis expansions create entrenched bureaucratic layers and organizational interests that resist dismantling, locking in permanent scope, mission, and feature creep.
- **PROOF:** Peacock and Wiseman (1961) documented public spending ratcheting up after UK crises, and Robert Higgs (1987, Crisis and Leviathan) showed temporary wartime/disaster/crisis bureaucracies resist dismantling afterward. ([source](https://en.wikipedia.org/wiki/Ratchet_effect))

### `GAME-028` — macroeconomic_coordination
- **DON'T:** DO NOT leave interdependent firms to make uncoordinated defensive cuts during a demand scare, expecting decentralized rationality to preserve high-output equilibrium.
- **WHEN (Context/Regime):** Multiple-equilibrium economic systems where interdependent firms set prices or employment independently amid expectations shocks or non-fundamental "sunspot" variables.
- **WHY IT BREAKS:** When one firm anticipates a downturn and fires workers, other firms lose demand from those layoffs and rationally fire their own workers in response—turning expectations or sunspot signals into a self-fulfilling prophecy that traps everyone in an underemployment equilibrium.
- **PROOF:** Economic coordination failure models explain recessions and underemployment equilibria as self-fulfilling layoff spirals across uncoordinated price setters, reversible via focal-point coordination or fiscal policy. ([source](https://en.wikipedia.org/wiki/Coordination_failure_%28economics%29))

### `GAME-029` — moral_hazard_charity
- **DON'T:** NEVER structure short-term charity or bailout transfers as open-ended unconditional relief without dependency guardrails.
- **WHEN (Context/Regime):** A benevolent donor or institution transferring intended short-term relief to recipients who can choose between investing in self-improvement or relying on aid for survival.
- **WHY IT BREAKS:** Unconditional relief creates a moral hazard in which recipients find it advantageous to rely on ongoing charity rather than improving their condition, trapping both donor and recipient in worse long-term outcomes.
- **PROOF:** James M. Buchanan (1970, "The 'Social' Efficiency of Education", Mont Pelerin Society) formalized the Samaritan's dilemma as a moral hazard where short-term relief causes recipient dependence and mutual harm. ([source](https://en.wikipedia.org/wiki/Samaritan%27s_dilemma))

### `GAME-030` — principal_agent_compensation
- **DON'T:** DO NOT pay bare market-clearing wages when worker effort cannot be reliably measured or incentivized via piece-rate commissions.
- **WHEN (Context/Regime):** Employment relationships where measuring effort quantity or quality is difficult and piece-rate or commission contracts are impossible.
- **WHY IT BREAKS:** At the market-clearing equilibrium wage, losing a job carries minimal financial penalty, stripping the threat of firing of its sting and giving workers a rational incentive to shirk rather than deliver full effort.
- **PROOF:** Efficiency wage theory establishes that when effort quantity or quality is unobservable and piece rates or commissions are impossible, managers must pay above-market wages to create a sufficient cost of job loss. ([source](https://en.wikipedia.org/wiki/Efficiency_wage))

## Tier B — Behavioral, Cognitive & Social Failure Mechanics (12)

### `GAME-031` — alignment_signals
- **DON'T:** Do not treat "You're right" from a counterparty, executive, or partner as agreement and walk away satisfied instead of stopping to find where you are off track.
- **WHEN (Context/Regime):** Persuading a team, negotiation counterparty, or partner who responds with "You're right" rather than "That's right".
- **WHY IT BREAKS:** "You're right" is typically a polite brush-off used to make the speaker stop talking when they are off track; celebrating it and exiting the conversation leaves fundamental misalignment unresolved and destroys buy-in.
- **PROOF:** Chris Voss in "The 6 Deadly Negotiation Mistakes You’re Probably Making (Former FBI Expert Explains) Ft. Chris Voss (Part 3)": describes an executive telling Tim "Tim, you're right" during a rant, which Tim recognized meant "they're trying to politely get me to shut up, I need to stop the meeting right now. I need to back up. I need to find out where I'm off track," contrasting it with "That's right," which signals 100% agreement and felt empathy. ([source](https://www.youtube.com/watch?v=zDyTHye3Y0c))

### `GAME-032` — collective_action
- **DON'T:** DO NOT leave free-riders unaddressed in a group of naturally cooperative contributors assuming prosocial norms alone will sustain contribution.
- **WHEN (Context/Regime):** Collective-action groups or shared-resource communities composed primarily of prosocial, naturally cooperative participants.
- **WHY IT BREAKS:** Unchecked free-riding demonstrates to cooperative members that others are extracting benefits without paying costs, triggering a collapse of prosocial reciprocity that degrades overall group cooperation.
- **PROOF:** Social-science evidence in free-rider research shows that even though people tend to be prosocial and cooperative by nature, the presence of free-riders causes cooperation to deteriorate and perpetuates free-riding. ([source](https://en.wikipedia.org/wiki/Free-rider_problem))

### `GAME-033` — commitment_and_belief_lock_in
- **DON'T:** Do not publicly state or vocally argue an unverified conclusion before rigorously testing it against disconfirming evidence.
- **WHEN (Context/Regime):** Evaluating contested hypotheses, strategic positions, or beliefs where public declaration binds ego and consistency pressure to an early stance.
- **WHY IT BREAKS:** Vocalizing or publicly committing to a conclusion activates consistency-and-commitment bias and cognitive-dissonance avoidance, hard-locking your own mind against subsequent disconfirming evidence even if you fail to persuade anyone else.
- **PROOF:** Charlie Munger speech "The Psychology of Human Misjudgement": Munger compares the mind to a human egg that shuts out subsequent inputs once penetrated, citing Max Planck's observation that old-guard physicists never accepted new physics and noting that shouting conclusions "pounds them into your own head," forming mental chains via consistency and commitment tendency. ([source](https://www.youtube.com/watch?v=pqzcCfUglws))

### `GAME-034` — conflict_bargaining
- **DON'T:** DO NOT taunt an adversary or escalate the reputational shame of backing down during a collision-course standoff.
- **WHEN (Context/Regime):** Two-player Chicken / Hawk-Dove conflicts where mutual refusal to yield causes catastrophic loss (such as a head-on crash or mutual destruction) and yielding carries reputational stigma.
- **WHY IT BREAKS:** Taunting raises the opponent's perceived social cost and shame of capitulating, making it harder for them to swerve out of pride and increasing the likelihood that neither side yields until both crash.
- **PROOF:** The Chicken / Hawk-Dove game-theoretic model identifies that while conflict is only avoided when one player yields, players taunt each other to raise the shame of looking like a 'chicken,' driving pride-based refusal to yield toward the worst mutual outcome. ([source](https://en.wikipedia.org/wiki/Chicken_%28game%29))

### `GAME-035` — decision_psychology
- **DON'T:** DO NOT use past, irrecoverable investments ('sunk costs') of money, time, effort, or reputation to justify continuing a failing course of action.
- **WHEN (Context/Regime):** Ongoing projects, negotiations, or strategies after substantial irrecoverable resources have been committed and new evidence shows the course is failing.
- **WHY IT BREAKS:** Anchoring future allocation on sunk costs violates forward-looking cost-benefit reasoning, trapping decision-makers in commitment bias so they continue pouring resources into a losing path that yields worse outcomes than cutting losses or switching to superior alternatives.
- **PROOF:** Research across organizational behavior, economics, and psychology on escalation of commitment and the sunk-cost fallacy documents persistent irrational continuation after heavy prior investment even when superior alternatives exist. ([source](https://en.wikipedia.org/wiki/Escalation_of_commitment))

### `GAME-036` — fairness_and_ultimatums
- **DON'T:** NEVER propose a maximally lopsided take-it-or-leave-it split assuming a counterparty will accept any tiny positive sum over zero, even in a strictly one-shot deal.
- **WHEN (Context/Regime):** Two-player division of a sum where the responder holds binary accept/reject veto power and rejection leaves both players with nothing, including one-shot interactions.
- **WHY IT BREAKS:** Because humans evolved in societies that interact repeatedly, responders implicitly bring fairness norms and repeated-interaction consequences into one-shot encounters, rejecting insulting splits and destroying the entire pot for both sides.
- **PROOF:** Experimental economics tests of John Harsanyi's (1961) Ultimatum game demonstrate that responders reject unfair one-shot offers at zero payout to both players rather than accepting meager gains. ([source](https://en.wikipedia.org/wiki/Ultimatum_game))

### `GAME-037` — negotiation_preparation
- **DON'T:** Do not hold yourself back from coming to the negotiation table until you have gathered all information upfront out of fear of being caught off guard.
- **WHEN (Context/Regime):** Preparing for a negotiation where you hesitate to engage because you feel under-informed or fear unexpected turns.
- **WHY IT BREAKS:** Assuming you must arrive with complete information causes unnecessary delay and misses the fact that the live table itself is the highest-signal venue for extracting the counterparty's true constraints and information.
- **PROOF:** Chris Voss in "The 6 Deadly Negotiation Mistakes You’re Probably Making (Former FBI Expert Explains) Ft. Chris Voss (Part 1)": explains "we don't just use information, we gather it and use it... The table's the best place to gather information," and notes roughly a third of people hold themselves back because they are horrified at getting caught off guard. ([source](https://www.youtube.com/watch?v=zDyTHye3Y0c))

### `GAME-038` — no_oriented_questions
- **DON'T:** Do not chase "yes" or settle for ambiguous "maybe" responses ("I'll call you back") in an important negotiation instead of inviting a clear "no".
- **WHEN (Context/Regime):** Seeking commitment or trying to advance dialogue in high-stakes business or sales negotiations.
- **WHY IT BREAKS:** Pushing for "yes" triggers defensive anxiety and produces unreliable "false yes" compliance or stalling "maybes" that leave you with zero leverage, whereas being afraid of "no" blocks the clearest signal of the counterparty's real boundaries.
- **PROOF:** Chris Voss in "The 6 Deadly Negotiation Mistakes You’re Probably Making (Former FBI Expert Explains) Ft. Chris Voss (Part 1 & 2)": states "yes is a useless word... in any important negotiation, I don't bother with yes at all" and "yes is commitment. Yes is hesitation. Yes is concern. That's why people are really good at the false yes," while noting "maybe's are what kill you" and "no" establishes where someone actually stands as a starting point. ([source](https://www.youtube.com/watch?v=zDyTHye3Y0c))

### `GAME-039` — sequential_bargaining
- **DON'T:** NEVER use backward-induction subgame perfect equilibrium to trigger immediate round-1 defection in finite sequential-exchange negotiations with human counterparts.
- **WHEN (Context/Regime):** Finite alternating-turn sequential games where passing grows a shared pot and further switches yield larger rewards, even though taking now beats letting the opponent take next round.
- **WHY IT BREAKS:** Backward induction predicts immediate round-1 taking as the unique subgame perfect and Nash equilibrium, destroying almost all joint surplus, whereas human players regularly pass early rounds and realize substantially higher payoffs.
- **PROOF:** Empirical tests of Robert Rosenthal's (1981) Centipede game show relatively few players take the pot on round 1, achieving higher payoffs than predicted by the unique subgame perfect and Nash equilibria. ([source](https://en.wikipedia.org/wiki/Centipede_game))

### `GAME-040` — social_learning_cascades
- **DON'T:** NEVER collect sequential, publicly visible binary decisions when later participants can observe prior choices without inspecting the private evidence behind them.
- **WHEN (Context/Regime):** Sequential binary adoption or voting decisions where actors hold private information and observe predecessors' choices but cannot directly observe predecessors' outside information.
- **WHY IT BREAKS:** Unable to inspect the private evidence motivating earlier actors, subsequent decision-makers infer information purely from observed choices and override their own private signals to follow the sequence, locking in uniform collective decisions.
- **PROOF:** Behavioral economics and network theory models of information cascades establish that sequential binary choices with hidden private signals cause agents to infer from prior actors' choices and converge into cascades. ([source](https://en.wikipedia.org/wiki/Information_cascade))

### `GAME-041` — tacit_coordination
- **DON'T:** DO NOT rely on a tacit focal point (Schelling point) as a universal or guaranteed coordination mechanism across differing times, locations, or populations.
- **WHEN (Context/Regime):** No-communication coordination games where actors rely on environmental salience to converge on one equilibrium among many (such as choosing a meeting spot and time in a city).
- **WHY IT BREAKS:** Because salience is context-dependent rather than fixed, a landmark or default option that seems obvious to one cohort at a given time and place may not stand out to counterparties with different priors, causing coordination failure.
- **PROOF:** Thomas Schelling's The Strategy of Conflict (1960) establishes that a focal point's conspicuousness depends on time, place, and the people themselves, making it an indefinite solution rather than a guaranteed equilibrium. ([source](https://en.wikipedia.org/wiki/Focal_point_%28game_theory%29))

### `GAME-042` — unilateral_allocation
- **DON'T:** DO NOT model unilateral allocation decisions solely on narrow self-interested profit maximization, even when the counterparty is completely passive and lacks veto power.
- **WHEN (Context/Regime):** Unilateral distribution of an endowment where the allocator has complete action space from zero to full transfer and the recipient has zero influence over the outcome.
- **WHY IT BREAKS:** Social norms and internalized fairness preferences still govern allocator behavior even without formal retaliation or veto power, causing non-zero transfers that falsify models built solely on narrow self-interest.
- **PROOF:** In Dictator Game experiments (a derivative of the Ultimatum Game with a passive recipient), most dictators choose to send money rather than keeping the entire endowment. ([source](https://en.wikipedia.org/wiki/Dictator_game))
