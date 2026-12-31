# Poker, Betting, Auctions & Decision Under Risk — Negative-Space Constraints (`42` verified)

> Tilt, Martingale ruin, reverse implied odds, non-ergodicity, resulting & Dutch books  
> **Compressed constraints:** `42` | **Back to:** [README.md](../README.md)

## Tier S — Hard Laws, Proofs, Filings, Recalls, Exploits & Precedents (25)

### `RISK-001` — auctions_and_adverse_selection
- **DON'T:** NEVER bid average-quality prices in an asymmetric-information market where quality is private to the seller without verification or screening.
- **WHEN (Context/Regime):** Trades (e.g., used goods, insurance) where product quality is observable to one side (seller/insured) and unobservable to the buyer/underwriter.
- **WHY IT BREAKS:** Rational buyers discount willingness to pay to price in low-quality ("lemon") risk, which drives high-quality sellers out of the market, concentrates lemons in the remaining supply, and triggers market collapse despite gains from trade under symmetric information.
- **PROOF:** George Akerlof's "The Market for 'Lemons'" adverse selection model ([source](https://en.wikipedia.org/wiki/Adverse_selection))

### `RISK-002` — bankroll_sizing
- **DON'T:** NEVER wager 100% of your bankroll or investment capital on a single binary 50/50 coin-toss outcome.
- **WHEN (Context/Regime):** Single-bet all-in exposure on an even-odds (50% win/loss) random outcome.
- **WHY IT BREAKS:** A single adverse realization immediately extinguishes 100% of capital below the minimum stake required for further play, creating an unrecoverable 50% risk of ruin on trial one.
- **PROOF:** Risk of ruin binary coin-toss capital extinction bound ([source](https://en.wikipedia.org/wiki/Risk_of_ruin))

### `RISK-003` — bankroll_sizing
- **DON'T:** NEVER assume repeated fixed-exposure gambling preserves a constant per-session survival probability over unbounded trials.
- **WHEN (Context/Regime):** Multiple-bet sequences under persistent play with finite bankroll and a minimum-stake floor for continuing play.
- **WHY IT BREAKS:** Risk of ruin accumulates monotonically with each additional bet played, driving persistent play toward the stochastic certainty of extinguishing capital below the minimum continuation threshold.
- **PROOF:** Multi-bet cumulative risk of ruin convergence to gambler's ruin ([source](https://en.wikipedia.org/wiki/Risk_of_ruin))

### `RISK-004` — bankroll_sizing
- **DON'T:** NEVER rely on a progressive or structured betting system to generate long-run solvency in a game with non-positive expected value (EV <= 0).
- **WHEN (Context/Regime):** Any persistent betting sequence where expected value per wager is zero or negative, regardless of stake progression rules.
- **WHY IT BREAKS:** No staking system can alter the underlying non-positive drift; over persistent play, variance against finite capital guarantees eventual bankruptcy.
- **PROOF:** Gambler's ruin theorem for non-positive expected value games ([source](https://en.wikipedia.org/wiki/Gambler%27s_ruin))

### `RISK-005` — bankroll_sizing
- **DON'T:** NEVER raise wager size to a fixed fraction of bankroll after wins while failing to reduce wager size proportionally after losses—even in positive-EV games.
- **WHEN (Context/Regime):** Repeated positive-expected-value (+EV) wagering where bet size ratchets upward as a fixed bankroll fraction on wins without shrinking after drawdowns.
- **WHY IT BREAKS:** Because bet size expands during peaks and remains oversized during losing streaks, drawdowns consume an accelerating share of remaining capital, yielding eventual and inevitable bankruptcy despite positive per-bet EV.
- **PROOF:** Asymmetric fixed-fraction bankroll ratchet corollary of Gambler's ruin ([source](https://en.wikipedia.org/wiki/Gambler%27s_ruin))

### `RISK-006` — bankroll_sizing
- **DON'T:** NEVER play a fair (zero-EV) game persistently with finite wealth against an opponent or market with effectively infinite wealth.
- **WHEN (Context/Regime):** Symmetric fair-odds wagering (EV = 0) between a finite-bankroll player and an infinitely capitalized counterparty over unbounded trials.
- **WHY IT BREAKS:** Modeled as an unbiased random walk on the real line with an absorbing barrier only at the finite player's origin (zero), the walk returns to zero with virtual certainty, ruining the finite player.
- **PROOF:** Christiaan Huygens's Gambler's ruin theorem and 1D random-walk absorption at zero ([source](https://en.wikipedia.org/wiki/Gambler%27s_ruin))

### `RISK-007` — bayesian_decision_theory
- **DON'T:** NEVER use probability matching (predicting classes at rates p and 1-p) in stationary independent classification or betting tasks when class base rates differ (p != 0.5).
- **WHEN (Context/Regime):** Independent classification or binary prediction with unequal base rates (e.g., 60%/40% class split) and no additional discriminating signal.
- **WHY IT BREAKS:** Randomizing predictions proportional to base rates yields p^2 + (1-p)^2 accuracy (e.g., 0.6^2 + 0.4^2 = 52%) instead of the Bayesian-optimal max(p, 1-p) (60%) achieved by deterministically predicting the majority class.
- **PROOF:** Probability matching accuracy p^2 + (1-p)^2 vs. Bayesian majority-class optimum max(p, 1-p) ([source](https://en.wikipedia.org/wiki/Probability_matching))

### `RISK-008` — bayesian_inference
- **DON'T:** NEVER infer posterior probability or guilt solely from case-specific test evidence (e.g., a DNA match likelihood) while ignoring the population base rate.
- **WHEN (Context/Regime):** Evaluating diagnostic, forensic, or classification evidence on an individual case drawn from a population with a known or low prior prevalence.
- **WHY IT BREAKS:** Ignoring prior prevalence commits extension neglect and violates Bayes's theorem, systematically overstating (prosecutor's fallacy) or misattributing conditional probabilities from rare-event test accuracy.
- **PROOF:** Base rate neglect / Prosecutor's fallacy and Defense attorney's fallacy (William C. Thompson & Edward Schumann, 1987) ([source](https://en.wikipedia.org/wiki/Base_rate_fallacy))

### `RISK-009` — bet_sizing
- **DON'T:** DO NOT size a sequence of reinvested bets to maximize arithmetic expected wealth instead of maximizing the expected value of the logarithm of wealth.
- **WHEN (Context/Regime):** Sequential capital allocation across repeated gambling or investment rounds.
- **WHY IT BREAKS:** Maximizing the expected value of log-wealth is mathematically equivalent to maximizing the long-term expected geometric growth rate, whereas linear arithmetic expectation ignores geometric compounding dynamics.
- **PROOF:** John Larry Kelly Jr. (1956, Bell Labs), Kelly criterion for log-wealth maximization. ([source](https://en.wikipedia.org/wiki/Kelly_criterion))

### `RISK-010` — betting_arbitrage
- **DON'T:** DO NOT treat multi-bookmaker hedged bets as risk-free arbitrage if any mutually exclusive outcome in the event's state space is left uncovered.
- **WHEN (Context/Regime):** Constructing cross-bookmaker arbitrage ('sure bet') tickets across event outcomes with differing bookmaker odds.
- **WHY IT BREAKS:** Mathematical arbitrage requires a set of bets covering every mutually exclusive outcome across all state-space possibilities; omitting any state leaves unhedged exposure to an outcome where all placed bets lose.
- **PROOF:** Sports arbitrage state-space completeness requirement (Betting arbitrage). ([source](https://en.wikipedia.org/wiki/Arbitrage_betting))

### `RISK-011` — betting_arbitrage
- **DON'T:** DO NOT execute cross-bookmaker arbitrage bets when the sum of implied probabilities across all mutually exclusive outcomes is greater than or equal to 1.
- **WHEN (Context/Regime):** Pricing combined odds across multiple bookmakers covering all mutually exclusive outcomes of an event.
- **WHY IT BREAKS:** Guaranteed outcome-invariant profit exists mathematically only when the implied probabilities of all mutually exclusive outcomes sum to strictly less than 1; at >= 1, total stake equals or exceeds guaranteed payout.
- **PROOF:** Mathematical arbitrage condition on implied probabilities (sum < 1). ([source](https://en.wikipedia.org/wiki/Arbitrage_betting))

### `RISK-012` — decision_theory_and_arbitrage
- **DON'T:** NEVER set or accept a collection of betting odds whose implied subjective probabilities violate the mathematical axioms of probability.
- **WHEN (Context/Regime):** Posting prices, odds, or event-probability beliefs across exhaustive/mutually exclusive outcomes in a betting or prediction market.
- **WHY IT BREAKS:** Any incoherence with probability axioms lets a counterparty assemble a Dutch book—a portfolio of bets at your quoted odds that guarantees you a strict financial loss under every possible event outcome.
- **PROOF:** Dutch book argument / Bayesian coherence theorem (Bruno de Finetti; Frank P. Ramsey) ([source](https://en.wikipedia.org/wiki/Dutch_book_arguments))

### `RISK-013` — decision_theory_and_arbitrage
- **DON'T:** NEVER act on wager or trade preferences that violate the von Neumann-Morgenstern (VNM) axioms of rational choice.
- **WHEN (Context/Regime):** Sequential or simultaneous choice under uncertainty where preference orderings fail VNM axioms (such as transitivity or independence).
- **WHY IT BREAKS:** Incoherent preferences allow an adversary to construct a money pump—a cycle of trades the agent willingly accepts that deterministically drains wealth for zero net reward.
- **PROOF:** Savage / von Neumann-Morgenstern rational-choice money-pump Dutch book theorem ([source](https://en.wikipedia.org/wiki/Dutch_book_arguments))

### `RISK-014` — ergodicity_economics
- **DON'T:** DO NOT optimize sequential decisions under uncertainty using ensemble expectation values when the underlying economic process is non-ergodic.
- **WHEN (Context/Regime):** Single-trajectory decision-making or wealth accumulation over time in non-ergodic processes.
- **WHY IT BREAKS:** In a non-ergodic process, the ensemble expectation value of an observable does not equal its time average along a single agent's path, so expectation-value maximization misrepresents actual realized performance over time.
- **PROOF:** Ergodicity economics non-ergodicity framework (expectation value != time average). ([source](https://en.wikipedia.org/wiki/Ergodicity_economics))

### `RISK-015` — gambling_strategy
- **DON'T:** DO NOT extrapolate a temporary player winning streak into long-run profitability over high-volume play in a negative-expectation game such as roulette.
- **WHEN (Context/Regime):** Playing repeated independent spins or rounds against fixed negative-EV game parameters over a large number of trials.
- **WHY IT BREAKS:** Over a large number of independent trials, the Law of Large Numbers drives the casino's realized earnings toward its predictable house percentage, mathematically overcoming any prior winning streak by the player.
- **PROOF:** Law of Large Numbers applied to casino roulette wheel spins. ([source](https://en.wikipedia.org/wiki/Law_of_large_numbers))

### `RISK-016` — game_theory_and_markov_dynamics
- **DON'T:** NEVER assume alternating between two individually negative-EV strategies always produces a negative-EV combined strategy when payoffs are state-dependent.
- **WHEN (Context/Regime):** Combining two losing games where one game's odds depend on current state (e.g., even/odd winnings parity) and the second game resets transitions into favorable states.
- **WHY IT BREAKS:** Naive linear addition of standalone expectations ignores Markov state occupancy; alternating shifts the distribution toward the favorable branch of the state-dependent game, flipping net expectation positive.
- **PROOF:** Parrondo's paradox (Juan Parrondo, 1996: Game A 50.5%-loss coin + state-parity Game B) ([source](https://en.wikipedia.org/wiki/Parrondo%27s_paradox))

### `RISK-017` — poker_strategy
- **DON'T:** DO NOT call a poker bet without comparing the ratio of current pot size to call cost (pot odds) against the odds of winning the hand with a future card.
- **WHEN (Context/Regime):** Deciding between calling, folding, or raising while drawing to a winning hand with future cards to come.
- **WHY IT BREAKS:** Pot odds compared against future-card winning odds determine the call's expected value; omitting this comparison prevents statistically distinguishing positive-EV calls from folds (or shifting the decision via a raise).
- **PROOF:** Poker pot-odds expected-value decision rule. ([source](https://en.wikipedia.org/wiki/Pot_odds))

### `RISK-018` — probability_theory
- **DON'T:** DO NOT treat a random variable's expected value as a guaranteed long-run sample average unless the expectation is finite and trials are independent repetitions of the same experiment.
- **WHEN (Context/Regime):** Applying expected-value averages to distributions with infinite/undefined first moments or to dependent, non-identical trials.
- **WHY IT BREAKS:** By the Law of Large Numbers, the Lebesgue integral (first moment) converges to the long-run sample average only provided the expected value is finite and drawn from independent repetitions of the same random experiment.
- **PROOF:** Formal Expected Value theorem (Lebesgue integral / Law of Large Numbers finiteness condition). ([source](https://en.wikipedia.org/wiki/Expected_value))

### `RISK-019` — probability_theory
- **DON'T:** DO NOT expect a small number of i.i.d. observations to match the theoretical expected value or assume a short-term streak will immediately balance itself out.
- **WHEN (Context/Regime):** Evaluating outcomes or variance over small sample sizes of random trials.
- **WHY IT BREAKS:** The Law of Large Numbers guarantees sample-mean convergence to the true mean (if it exists) only asymptotically over a large number of independent observations; no mechanism forces small samples to coincide with expectation or immediately offset streaks.
- **PROOF:** Law of Large Numbers (i.i.d. asymptotic convergence theorem). ([source](https://en.wikipedia.org/wiki/Law_of_large_numbers))

### `RISK-020` — sports_betting_pricing
- **DON'T:** NEVER equate bookmaker overround (o) with bookmaker vigorish (v) when computing the house fee or break-even hurdle on a wagering market.
- **WHEN (Context/Regime):** Whenever converting total implied probabilities exceeding 100% (overround o) into the bookmaker's expected percentage profit on total stakes (vigorish v).
- **WHY IT BREAKS:** Overround measures excess implied probability above 100% while vigorish is v = o / (1 + o) (and o = v / (1 - v)); treating them as identical distorts edge, margin, and fair-odds calculations by o^2 / (1 + o).
- **PROOF:** Vigorish-to-overround identity v = o / (1 + o), where a 20% overround yields 16.66% vigorish ([source](https://en.wikipedia.org/wiki/Vigorish))

### `RISK-021` — statistical_modeling
- **DON'T:** NEVER fit a predictive model whose parameter count approaches or exceeds the number of observations, or whose function class capacity (e.g., polynomial degree) is excessive relative to dataset size.
- **WHEN (Context/Regime):** Training statistical or polynomial regression models on finite datasets where degrees of freedom match or exceed sample size N.
- **WHY IT BREAKS:** Excess parameters absorb residual noise as if it were underlying signal, allowing near-perfect training-set memorization that collapses severely on out-of-sample predictions.
- **PROOF:** Overfitting memorization bound (parameters >= observations) in statistical modeling ([source](https://en.wikipedia.org/wiki/Overfitting))

### `RISK-022` — statistical_modeling
- **DON'T:** NEVER judge a predictive model's deployment suitability using the same in-sample training metric used to optimize and select it.
- **WHEN (Context/Regime):** Model selection pipelines optimizing fit on training observations when true suitability depends on unseen-data generalization.
- **WHY IT BREAKS:** Optimizing the selection criterion encourages memorizing sample-specific noise rather than generalizable trend, causing systematic performance degradation on new datasets.
- **PROOF:** Overfitting selection-versus-evaluation criterion mismatch principle ([source](https://en.wikipedia.org/wiki/Overfitting))

### `RISK-023` — statistical_modeling
- **DON'T:** NEVER fit a linear specification to nonlinear data-generating processes without required nonlinear terms or parameters.
- **WHEN (Context/Regime):** Modeling relationships with genuine curvature or nonlinear interactions using an overly constrained linear model class.
- **WHY IT BREAKS:** Omitted structural parameters prevent the model from capturing the true underlying functional form, producing systematic bias and poor predictive accuracy both in-sample and out-of-sample.
- **PROOF:** Underfitting structural misspecification failure in statistical modeling ([source](https://en.wikipedia.org/wiki/Overfitting))

### `RISK-024` — tail_risk
- **DON'T:** DO NOT treat the probabilities of consequential rare outlier events as scientifically computable.
- **WHEN (Context/Regime):** Risk modeling in history, economics, science, or technology exposed to extreme, outside-expectation events.
- **WHY IT BREAKS:** Because of the mathematical nature of very small probabilities, scientific estimation methods cannot compute reliable occurrence probabilities for rare consequential events, even though those extreme outliers collectively dominate regular occurrences.
- **PROOF:** Nassim Nicholas Taleb's Black Swan theory (2001/2010) and monograph 'Silent Risk'. ([source](https://en.wikipedia.org/wiki/Black_swan_theory))

### `RISK-025` — tail_risk
- **DON'T:** DO NOT model empirical processes in economics, political science, physics, or earth sciences with normal or exponential distributions when their tails decay as power laws or log-normals.
- **WHEN (Context/Regime):** Estimating tail probabilities, skewness, or kurtosis in empirical domains governed by slowly decaying distributions.
- **WHY IT BREAKS:** Fat-tailed distributions exhibit vastly larger skewness or kurtosis than normal or exponential distributions because of slow tail decay (e.g., power-law or log-normal), causing thin-tailed models to mischaracterize extreme tail behavior.
- **PROOF:** Fat-tailed distribution characterization (power-law and log-normal empirical tail decay across physics, earth sciences, economics, and political science). ([source](https://en.wikipedia.org/wiki/Fat-tailed_distribution))

## Tier A — Repeated Empirical Failure Modes & Postmortems (2)

### `RISK-026` — advantage_play
- **DON'T:** NEVER bet flat amounts or maintain invariant playing decisions in blackjack regardless of the running count of high- versus low-valued cards dealt.
- **WHEN (Context/Regime):** Playing multi-hand blackjack from a depleting shoe where remaining deck composition shifts player versus dealer edge.
- **WHY IT BREAKS:** Remaining high- vs. low-card concentration determines whether the player or dealer holds the next-hand advantage; failing to bet smaller when the dealer holds the edge and larger (with count-adjusted play) when the player holds the edge surrenders the only mechanism to overcome the house edge.
- **PROOF:** Blackjack card counting running-count bet sizing and deck-composition strategy ([source](https://en.wikipedia.org/wiki/Card_counting))

### `RISK-027` — market_making_risk
- **DON'T:** NEVER leave sportsbook outcome payouts (the line) static when total wagered amounts become imbalanced across mutually exclusive event outcomes.
- **WHEN (Context/Regime):** When client bet volume accumulates asymmetrically on one side of a sporting event.
- **WHY IT BREAKS:** Static payouts leave the bookmaker holding unhedged directional exposure to the event outcome instead of locking in guaranteed risk-free vigorish across balanced offsetting stakes.
- **PROOF:** Bookmaker line-adjustment risk management practice for offsetting wagers ([source](https://en.wikipedia.org/wiki/Vigorish))

## Tier B — Behavioral, Cognitive & Social Failure Mechanics (15)

### `RISK-028` — ambiguity_aversion
- **DON'T:** DO NOT choose a prospect with lower utility solely because its risk probabilities are transparent and calculable over an ambiguous alternative with unknown probabilities.
- **WHEN (Context/Regime):** Comparing choices with known, quantifiable odds against alternatives with unknown, incalculable likelihoods.
- **WHY IT BREAKS:** Ambiguity aversion drives decision-makers to systematically overweight probability transparency, causing them to reject unknown-risk alternatives that likely produce greater utility.
- **PROOF:** Daniel Ellsberg's 1961 paper 'Risk, Ambiguity, and the Savage Axioms' (building on John Maynard Keynes, 1921). ([source](https://en.wikipedia.org/wiki/Ellsberg_paradox))

### `RISK-029` — behavioral_risk_control
- **DON'T:** NEVER continue executing aggressive betting or high-stakes play while experiencing emotional frustration, opponent animosity, or bad-luck-induced confusion ("tilt" or "steam").
- **WHEN (Context/Regime):** During active poker, chess, or competitive play immediately following bad luck, frustration, or interpersonal animosity.
- **WHY IT BREAKS:** Emotional confusion hijacks strategic selection into a suboptimal, overly aggressive posture (or acute ragequit abandonment and hardware destruction), bleeding expected value to disciplined opponents.
- **PROOF:** Tilt / steam suboptimal aggression and ragequit breakdown in poker and esports ([source](https://en.wikipedia.org/wiki/Tilt_%28poker%29))

### `RISK-030` — bet_sizing_and_value
- **DON'T:** Do not justify a poker bet by cut-and-pasting the phrase "bet for value" without verifying that worse hands will actually call and that checking does not extract higher value.
- **WHEN (Context/Regime):** Evaluating a bet vs. check decision with a defined hand range in poker.
- **WHY IT BREAKS:** Using "bet for value" as a verbal shortcut bypasses range-vs-calling-range analysis, causing value-owning bets where only better hands call or missing check-induce lines that generate more EV.
- **PROOF:** Speaker in "Don't Make This BIG Poker Mistake in 2017 (Part 1)": identifies "cut and pasting" as the biggest systemic mistake, noting players invoke "bet for value" as an "instant justification for any action" despite "so many spots where a player shouldn't be betting for Value because all the hands that call them beat them or because checking in a specific spot might be the only way you're actually going to get more value out of your opponent." ([source](https://www.youtube.com/watch?v=gWE_z1H2bZc))

### `RISK-031` — decision_audit_and_learning
- **DON'T:** Do not accept a hand-history analysis (yours or another player's) as valid merely because it uses sophisticated jargon like "balance" or "GTO" without interrogating the concrete "why".
- **WHEN (Context/Regime):** Reviewing poker hand histories, auditing your own thought process, or evaluating another player's strategic explanation.
- **WHY IT BREAKS:** Technical buzzwords create an illusion of competence and an ego-driven in-crowd signal that masks broken logic, causing players to repeat losing lines unless they explicitly interrogate the underlying "why" behind each action.
- **PROOF:** Speaker in "Don't Make This BIG Poker Mistake in 2017 (Part 2)": notes he has read hand histories using complicated language and initially thought "oh that makes sense" before seeing "all the problems and flaws and logic," explaining that "using the cool language is such an artificial ego boost" to feel part of the in-crowd, and urges players to check their thoughts and defend concrete reasons rather than hiding behind buzzwords. ([source](https://www.youtube.com/watch?v=gWE_z1H2bZc))

### `RISK-032` — decision_evaluation
- **DON'T:** DO NOT weight the realized outcome heavier than ex-ante decision information when evaluating the quality or ethics of a past decision affected by chance.
- **WHEN (Context/Regime):** Post-decision performance reviews or ethical evaluations once a chance-dependent outcome is already known.
- **WHY IT BREAKS:** Outcome bias corrupts evaluation by condemning identical decision behavior more harshly after a bad chance outcome than a good one, distorting learning separately from hindsight memory distortion.
- **PROOF:** Outcome bias / outcome effect empirical decision-evaluation findings. ([source](https://en.wikipedia.org/wiki/Outcome_bias))

### `RISK-033` — decision_quality_vs_outcome_evaluation
- **DON'T:** Do NOT judge the soundness of a decision solely by its realized outcome ('resulting').
- **WHEN (Context/Regime):** Conducting post-mortems on high-stakes decisions after an unexpected win or loss.
- **WHY IT BREAKS:** Every decision sits at the root of a branching outcome tree where luck mediates results; an interception was just one branch of a clock-preserving pass play, so tying decision quality directly to outcome punishes good process after unlucky losses and reinforces flawed process after lucky wins.
- **PROOF:** Annie Duke, 'Thinking in Bets' visual summary (Parts 1–2), analyzing Pete Carroll's 2015 Super Bowl goal-line pass call against the Patriots that ended in an interception instead of handing off to Marshawn Lynch. ([source](https://www.youtube.com/watch?v=H49lFODYp7g))

### `RISK-034` — decision_theory
- **DON'T:** DO NOT use subjective expected utility theory (Savage axioms) to predict human choices across known-risk versus ambiguous-risk prospects.
- **WHEN (Context/Regime):** Behavioral modeling or mechanism design where agents choose between quantifiable risks and unknown, incalculable risks.
- **WHY IT BREAKS:** Observed human ambiguity aversion produces choice reversals directly inconsistent with Savage's subjective expected utility axioms whenever transparent likelihoods compete against unquantified uncertainty.
- **PROOF:** Ellsberg paradox (Ellsberg 1961; Keynes 1921). ([source](https://en.wikipedia.org/wiki/Ellsberg_paradox))

### `RISK-035` — expected_utility_theory
- **DON'T:** DO NOT assume human choice preferences remain invariant when two lotteries are altered by equal proportions, especially under immediate decision pressure.
- **WHEN (Context/Regime):** Evaluating or predicting immediate human choices across lottery pairs scaled or shifted by equal proportions.
- **WHY IT BREAKS:** Human decision-makers rarely maintain consistent rationality when required to decide immediately, systematically violating the independence axiom of expected utility theory and reversing predicted lottery rankings.
- **PROOF:** Maurice Allais's 1953 choice problem (Allais paradox). ([source](https://en.wikipedia.org/wiki/Allais_paradox))

### `RISK-036` — exploitative_vs_gto_play
- **DON'T:** Do not take suboptimal lines with marginal hands under the pretext of "balancing your range" in low-stakes live games against bad, unaware opponents.
- **WHEN (Context/Regime):** Playing low-stakes live poker (especially with a small bankroll) against unobservant, weak opponents who do not track your frequencies.
- **WHY IT BREAKS:** Range balancing protects against observant opponents exploiting predictable lines; against unaware players, taking bad lines to "balance" surrenders immediate EV without any counter-exploitation benefit because you lack the deeper understanding of why and when balance applies.
- **PROOF:** Speaker in "Don't Make This BIG Poker Mistake in 2017 (Part 1)": describes players "with practically no bankroll who play live poker with players who are really bad and not that aware say that they need to balance the range and use that as a justification for just taking really horrible lines at the table" after hearing top players use the term on Twitch or poker vlogs. ([source](https://www.youtube.com/watch?v=gWE_z1H2bZc))

### `RISK-037` — gambling_psychology
- **DON'T:** DO NOT bet that an independent, equally probable outcome is more likely to occur next simply because it has appeared less frequently than expected in recent trials.
- **WHEN (Context/Regime):** Sequential independent random events (e.g., fair dice rolls, roulette spins) following extreme streaks such as 26 consecutive identical outcomes.
- **WHY IT BREAKS:** Independent trials are memoryless (e.g., a fair die's probability of rolling '4' remains fixed at 1/6); while regression toward the mean occurs over long sequences, it never alters the conditional probability of the next individual event.
- **PROOF:** 1913 Monte Carlo Casino roulette incident (26 consecutive black spins, 'Monte Carlo fallacy'). ([source](https://en.wikipedia.org/wiki/Gambler%27s_fallacy))

### `RISK-038` — probabilistic_decision_framing
- **DON'T:** Do NOT frame uncertain choices as 100% binary certainties instead of explicit confidence-weighted bets (e.g., 75% confidence vs. 25% failure risk).
- **WHEN (Context/Regime):** Committing to decisions under incomplete information where failure remains possible.
- **WHY IT BREAKS:** Binary certainty blinds you to minority failure branches during pre-decision planning, worsening decision quality upfront and triggering destructive self-blame if the non-zero downside branch materializes.
- **PROOF:** Annie Duke, 'Thinking in Bets' visual summary (Part 2), demonstrating how quantifying 75% confidence explicitly surfaces the 25% failure branch. ([source](https://www.youtube.com/watch?v=H49lFODYp7g))

### `RISK-039` — retrospective_calibration
- **DON'T:** Do NOT reconstruct past decisions backwards from the single realized result as if that outcome were inevitable (hindsight bias).
- **WHEN (Context/Regime):** Reviewing past strategic calls or explaining why a known outcome occurred.
- **WHY IT BREAKS:** Backward-looking storytelling mentally prunes all alternative branches that held real ex-ante probability, falsely inflating perceived predictability and corrupting future risk calibration.
- **PROOF:** Annie Duke, 'Thinking in Bets' visual summary (Part 2), explaining how hindsight bias 'chops off all of the other branches on this tree' once one outcome lands. ([source](https://www.youtube.com/watch?v=H49lFODYp7g))

### `RISK-040` — sports_analytics
- **DON'T:** DO NOT assume a large, universal 'hot hand' performance boost across all athletes or across dynamic variable-location plays like live basketball field goals.
- **WHEN (Context/Regime):** Sizing sports bets or evaluating athlete streaks in variable-context play versus fixed-location tasks.
- **WHY IT BREAKS:** Statistical studies show conflicting evidence for the hot hand; even where detected, it appears in only a small subset of players, exhibits a small effect size, and may apply strictly to identical-location sequences (free throws, three-point contests) rather than field goals.
- **PROOF:** Basketball hot-hand statistical studies (contrasting free throws/three-point contests with general field goals). ([source](https://en.wikipedia.org/wiki/Hot_hand))

### `RISK-041` — tail_risk
- **DON'T:** DO NOT define or model a Black Swan event as an objective, observer-invariant property across all participants.
- **WHEN (Context/Regime):** Assessing surprise risk or adversarial threats involving asymmetric information between planners and targets.
- **WHY IT BREAKS:** Black Swan status is strictly observer-relative ('in the eye of the beholder'): an event that is an unforeseeable catastrophic shock to outside observers can be fully anticipated and engineered by insiders or perpetrators.
- **PROOF:** Nassim Nicholas Taleb's 9/11 attacks analysis (Black Swan for targets and observers, not for its planners and perpetrators). ([source](https://en.wikipedia.org/wiki/Black_swan_theory))

### `RISK-042` — tail_risk
- **DON'T:** DO NOT dismiss extreme outliers based on regular historical patterns or rationalize unexpected catastrophes post hoc as having been predictable.
- **WHEN (Context/Regime):** Forecasting under uncertainty or conducting post-incident reviews after major unexpected shocks.
- **WHY IT BREAKS:** Individual and collective psychological biases blind observers to uncertainty and trigger inappropriate hindsight rationalization, masking the structural dominance of rare high-magnitude outliers over routine events.
- **PROOF:** Taleb's Black Swan theory and the 1697 Dutch mariners' discovery of black swans in Australia. ([source](https://en.wikipedia.org/wiki/Black_swan_theory))
