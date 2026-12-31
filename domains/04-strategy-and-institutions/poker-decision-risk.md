# Poker, Betting & Tail Risk (`56` constraints)

> Tilt, Martingale ruin, reverse implied odds, non-ergodicity & resulting  
> Pillar: [Strategy, Game Theory & Institutions](README.md) · [Root](../../README.md)

## Tier S — Hard Laws, Proofs, Filings, Recalls, Exploits & Precedents (25)

### `RISK-001` — auctions_and_adverse_selection (`ENCYC`)
- **DON'T:** NEVER bid average-quality prices in an asymmetric-information market where quality is private to the seller without verification or screening.
- **WHEN:** Trades (e.g., used goods, insurance) where product quality is observable to one side (seller/insured) and unobservable to the buyer/underwriter.
- **WHY:** Rational buyers discount willingness to pay to price in low-quality ("lemon") risk, which drives high-quality sellers out of the market, concentrates lemons in the remaining supply, and triggers market collapse despite gains from trade under symmetric information.
- **PROOF:** George Akerlof's "The Market for 'Lemons'" adverse selection model ([source](https://en.wikipedia.org/wiki/Adverse_selection))

### `RISK-002` — bankroll_sizing (`ENCYC`)
- **DON'T:** NEVER wager 100% of your bankroll or investment capital on a single binary 50/50 coin-toss outcome.
- **WHEN:** Single-bet all-in exposure on an even-odds (50% win/loss) random outcome.
- **WHY:** A single adverse realization immediately extinguishes 100% of capital below the minimum stake required for further play, creating an unrecoverable 50% risk of ruin on trial one.
- **PROOF:** Risk of ruin binary coin-toss capital extinction bound ([source](https://en.wikipedia.org/wiki/Risk_of_ruin))

### `RISK-003` — bankroll_sizing (`ENCYC`)
- **DON'T:** NEVER assume repeated fixed-exposure gambling preserves a constant per-session survival probability over unbounded trials.
- **WHEN:** Multiple-bet sequences under persistent play with finite bankroll and a minimum-stake floor for continuing play.
- **WHY:** Risk of ruin accumulates monotonically with each additional bet played, driving persistent play toward the stochastic certainty of extinguishing capital below the minimum continuation threshold.
- **PROOF:** Multi-bet cumulative risk of ruin convergence to gambler's ruin ([source](https://en.wikipedia.org/wiki/Risk_of_ruin))

### `RISK-004` — bankroll_sizing (`ENCYC`)
- **DON'T:** NEVER rely on a progressive or structured betting system to generate long-run solvency in a game with non-positive expected value (EV <= 0).
- **WHEN:** Any persistent betting sequence where expected value per wager is zero or negative, regardless of stake progression rules.
- **WHY:** No staking system can alter the underlying non-positive drift; over persistent play, variance against finite capital guarantees eventual bankruptcy.
- **PROOF:** Gambler's ruin theorem for non-positive expected value games ([source](https://en.wikipedia.org/wiki/Gambler%27s_ruin))

### `RISK-005` — bankroll_sizing (`ENCYC`)
- **DON'T:** NEVER raise wager size to a fixed fraction of bankroll after wins while failing to reduce wager size proportionally after losses—even in positive-EV games.
- **WHEN:** Repeated positive-expected-value (+EV) wagering where bet size ratchets upward as a fixed bankroll fraction on wins without shrinking after drawdowns.
- **WHY:** Because bet size expands during peaks and remains oversized during losing streaks, drawdowns consume an accelerating share of remaining capital, yielding eventual and inevitable bankruptcy despite positive per-bet EV.
- **PROOF:** Asymmetric fixed-fraction bankroll ratchet corollary of Gambler's ruin ([source](https://en.wikipedia.org/wiki/Gambler%27s_ruin))

### `RISK-006` — bankroll_sizing (`ENCYC`)
- **DON'T:** NEVER play a fair (zero-EV) game persistently with finite wealth against an opponent or market with effectively infinite wealth.
- **WHEN:** Symmetric fair-odds wagering (EV = 0) between a finite-bankroll player and an infinitely capitalized counterparty over unbounded trials.
- **WHY:** Modeled as an unbiased random walk on the real line with an absorbing barrier only at the finite player's origin (zero), the walk returns to zero with virtual certainty, ruining the finite player.
- **PROOF:** Christiaan Huygens's Gambler's ruin theorem and 1D random-walk absorption at zero ([source](https://en.wikipedia.org/wiki/Gambler%27s_ruin))

### `RISK-007` — bayesian_decision_theory (`ENCYC`)
- **DON'T:** NEVER use probability matching (predicting classes at rates p and 1-p) in stationary independent classification or betting tasks when class base rates differ (p != 0.5).
- **WHEN:** Independent classification or binary prediction with unequal base rates (e.g., 60%/40% class split) and no additional discriminating signal.
- **WHY:** Randomizing predictions proportional to base rates yields p^2 + (1-p)^2 accuracy (e.g., 0.6^2 + 0.4^2 = 52%) instead of the Bayesian-optimal max(p, 1-p) (60%) achieved by deterministically predicting the majority class.
- **PROOF:** Probability matching accuracy p^2 + (1-p)^2 vs. Bayesian majority-class optimum max(p, 1-p) ([source](https://en.wikipedia.org/wiki/Probability_matching))

### `RISK-008` — bayesian_inference (`ENCYC`)
- **DON'T:** NEVER infer posterior probability or guilt solely from case-specific test evidence (e.g., a DNA match likelihood) while ignoring the population base rate.
- **WHEN:** Evaluating diagnostic, forensic, or classification evidence on an individual case drawn from a population with a known or low prior prevalence.
- **WHY:** Ignoring prior prevalence commits extension neglect and violates Bayes's theorem, systematically overstating (prosecutor's fallacy) or misattributing conditional probabilities from rare-event test accuracy.
- **PROOF:** Base rate neglect / Prosecutor's fallacy and Defense attorney's fallacy (William C. Thompson & Edward Schumann, 1987) ([source](https://en.wikipedia.org/wiki/Base_rate_fallacy))

### `RISK-009` — bet_sizing (`ENCYC`)
- **DON'T:** DO NOT size a sequence of reinvested bets to maximize arithmetic expected wealth instead of maximizing the expected value of the logarithm of wealth.
- **WHEN:** Sequential capital allocation across repeated gambling or investment rounds.
- **WHY:** Maximizing the expected value of log-wealth is mathematically equivalent to maximizing the long-term expected geometric growth rate, whereas linear arithmetic expectation ignores geometric compounding dynamics.
- **PROOF:** John Larry Kelly Jr. (1956, Bell Labs), Kelly criterion for log-wealth maximization. ([source](https://en.wikipedia.org/wiki/Kelly_criterion))

### `RISK-010` — betting_arbitrage (`ENCYC`)
- **DON'T:** DO NOT treat multi-bookmaker hedged bets as risk-free arbitrage if any mutually exclusive outcome in the event's state space is left uncovered.
- **WHEN:** Constructing cross-bookmaker arbitrage ('sure bet') tickets across event outcomes with differing bookmaker odds.
- **WHY:** Mathematical arbitrage requires a set of bets covering every mutually exclusive outcome across all state-space possibilities; omitting any state leaves unhedged exposure to an outcome where all placed bets lose.
- **PROOF:** Sports arbitrage state-space completeness requirement (Betting arbitrage). ([source](https://en.wikipedia.org/wiki/Arbitrage_betting))

### `RISK-011` — betting_arbitrage (`ENCYC`)
- **DON'T:** DO NOT execute cross-bookmaker arbitrage bets when the sum of implied probabilities across all mutually exclusive outcomes is greater than or equal to 1.
- **WHEN:** Pricing combined odds across multiple bookmakers covering all mutually exclusive outcomes of an event.
- **WHY:** Guaranteed outcome-invariant profit exists mathematically only when the implied probabilities of all mutually exclusive outcomes sum to strictly less than 1; at >= 1, total stake equals or exceeds guaranteed payout.
- **PROOF:** Mathematical arbitrage condition on implied probabilities (sum < 1). ([source](https://en.wikipedia.org/wiki/Arbitrage_betting))

### `RISK-012` — decision_theory_and_arbitrage (`ENCYC`)
- **DON'T:** NEVER set or accept a collection of betting odds whose implied subjective probabilities violate the mathematical axioms of probability.
- **WHEN:** Posting prices, odds, or event-probability beliefs across exhaustive/mutually exclusive outcomes in a betting or prediction market.
- **WHY:** Any incoherence with probability axioms lets a counterparty assemble a Dutch book—a portfolio of bets at your quoted odds that guarantees you a strict financial loss under every possible event outcome.
- **PROOF:** Dutch book argument / Bayesian coherence theorem (Bruno de Finetti; Frank P. Ramsey) ([source](https://en.wikipedia.org/wiki/Dutch_book_arguments))

### `RISK-013` — decision_theory_and_arbitrage (`ENCYC`)
- **DON'T:** NEVER act on wager or trade preferences that violate the von Neumann-Morgenstern (VNM) axioms of rational choice.
- **WHEN:** Sequential or simultaneous choice under uncertainty where preference orderings fail VNM axioms (such as transitivity or independence).
- **WHY:** Incoherent preferences allow an adversary to construct a money pump—a cycle of trades the agent willingly accepts that deterministically drains wealth for zero net reward.
- **PROOF:** Savage / von Neumann-Morgenstern rational-choice money-pump Dutch book theorem ([source](https://en.wikipedia.org/wiki/Dutch_book_arguments))

### `RISK-014` — ergodicity_economics (`ENCYC`)
- **DON'T:** DO NOT optimize sequential decisions under uncertainty using ensemble expectation values when the underlying economic process is non-ergodic.
- **WHEN:** Single-trajectory decision-making or wealth accumulation over time in non-ergodic processes.
- **WHY:** In a non-ergodic process, the ensemble expectation value of an observable does not equal its time average along a single agent's path, so expectation-value maximization misrepresents actual realized performance over time.
- **PROOF:** Ergodicity economics non-ergodicity framework (expectation value != time average). ([source](https://en.wikipedia.org/wiki/Ergodicity_economics))

### `RISK-015` — gambling_strategy (`ENCYC`)
- **DON'T:** DO NOT extrapolate a temporary player winning streak into long-run profitability over high-volume play in a negative-expectation game such as roulette.
- **WHEN:** Playing repeated independent spins or rounds against fixed negative-EV game parameters over a large number of trials.
- **WHY:** Over a large number of independent trials, the Law of Large Numbers drives the casino's realized earnings toward its predictable house percentage, mathematically overcoming any prior winning streak by the player.
- **PROOF:** Law of Large Numbers applied to casino roulette wheel spins. ([source](https://en.wikipedia.org/wiki/Law_of_large_numbers))

### `RISK-016` — game_theory_and_markov_dynamics (`ENCYC`)
- **DON'T:** NEVER assume alternating between two individually negative-EV strategies always produces a negative-EV combined strategy when payoffs are state-dependent.
- **WHEN:** Combining two losing games where one game's odds depend on current state (e.g., even/odd winnings parity) and the second game resets transitions into favorable states.
- **WHY:** Naive linear addition of standalone expectations ignores Markov state occupancy; alternating shifts the distribution toward the favorable branch of the state-dependent game, flipping net expectation positive.
- **PROOF:** Parrondo's paradox (Juan Parrondo, 1996: Game A 50.5%-loss coin + state-parity Game B) ([source](https://en.wikipedia.org/wiki/Parrondo%27s_paradox))

### `RISK-017` — poker_strategy (`ENCYC`)
- **DON'T:** DO NOT call a poker bet without comparing the ratio of current pot size to call cost (pot odds) against the odds of winning the hand with a future card.
- **WHEN:** Deciding between calling, folding, or raising while drawing to a winning hand with future cards to come.
- **WHY:** Pot odds compared against future-card winning odds determine the call's expected value; omitting this comparison prevents statistically distinguishing positive-EV calls from folds (or shifting the decision via a raise).
- **PROOF:** Poker pot-odds expected-value decision rule. ([source](https://en.wikipedia.org/wiki/Pot_odds))

### `RISK-018` — probability_theory (`ENCYC`)
- **DON'T:** DO NOT treat a random variable's expected value as a guaranteed long-run sample average unless the expectation is finite and trials are independent repetitions of the same experiment.
- **WHEN:** Applying expected-value averages to distributions with infinite/undefined first moments or to dependent, non-identical trials.
- **WHY:** By the Law of Large Numbers, the Lebesgue integral (first moment) converges to the long-run sample average only provided the expected value is finite and drawn from independent repetitions of the same random experiment.
- **PROOF:** Formal Expected Value theorem (Lebesgue integral / Law of Large Numbers finiteness condition). ([source](https://en.wikipedia.org/wiki/Expected_value))

### `RISK-019` — probability_theory (`ENCYC`)
- **DON'T:** DO NOT expect a small number of i.i.d. observations to match the theoretical expected value or assume a short-term streak will immediately balance itself out.
- **WHEN:** Evaluating outcomes or variance over small sample sizes of random trials.
- **WHY:** The Law of Large Numbers guarantees sample-mean convergence to the true mean (if it exists) only asymptotically over a large number of independent observations; no mechanism forces small samples to coincide with expectation or immediately offset streaks.
- **PROOF:** Law of Large Numbers (i.i.d. asymptotic convergence theorem). ([source](https://en.wikipedia.org/wiki/Law_of_large_numbers))

### `RISK-020` — sports_betting_pricing (`ENCYC`)
- **DON'T:** NEVER equate bookmaker overround (o) with bookmaker vigorish (v) when computing the house fee or break-even hurdle on a wagering market.
- **WHEN:** Whenever converting total implied probabilities exceeding 100% (overround o) into the bookmaker's expected percentage profit on total stakes (vigorish v).
- **WHY:** Overround measures excess implied probability above 100% while vigorish is v = o / (1 + o) (and o = v / (1 - v)); treating them as identical distorts edge, margin, and fair-odds calculations by o^2 / (1 + o).
- **PROOF:** Vigorish-to-overround identity v = o / (1 + o), where a 20% overround yields 16.66% vigorish ([source](https://en.wikipedia.org/wiki/Vigorish))

### `RISK-021` — statistical_modeling (`ENCYC`)
- **DON'T:** NEVER fit a predictive model whose parameter count approaches or exceeds the number of observations, or whose function class capacity (e.g., polynomial degree) is excessive relative to dataset size.
- **WHEN:** Training statistical or polynomial regression models on finite datasets where degrees of freedom match or exceed sample size N.
- **WHY:** Excess parameters absorb residual noise as if it were underlying signal, allowing near-perfect training-set memorization that collapses severely on out-of-sample predictions.
- **PROOF:** Overfitting memorization bound (parameters >= observations) in statistical modeling ([source](https://en.wikipedia.org/wiki/Overfitting))

### `RISK-022` — statistical_modeling (`ENCYC`)
- **DON'T:** NEVER judge a predictive model's deployment suitability using the same in-sample training metric used to optimize and select it.
- **WHEN:** Model selection pipelines optimizing fit on training observations when true suitability depends on unseen-data generalization.
- **WHY:** Optimizing the selection criterion encourages memorizing sample-specific noise rather than generalizable trend, causing systematic performance degradation on new datasets.
- **PROOF:** Overfitting selection-versus-evaluation criterion mismatch principle ([source](https://en.wikipedia.org/wiki/Overfitting))

### `RISK-023` — statistical_modeling (`ENCYC`)
- **DON'T:** NEVER fit a linear specification to nonlinear data-generating processes without required nonlinear terms or parameters.
- **WHEN:** Modeling relationships with genuine curvature or nonlinear interactions using an overly constrained linear model class.
- **WHY:** Omitted structural parameters prevent the model from capturing the true underlying functional form, producing systematic bias and poor predictive accuracy both in-sample and out-of-sample.
- **PROOF:** Underfitting structural misspecification failure in statistical modeling ([source](https://en.wikipedia.org/wiki/Overfitting))

### `RISK-024` — tail_risk (`ENCYC`)
- **DON'T:** DO NOT treat the probabilities of consequential rare outlier events as scientifically computable.
- **WHEN:** Risk modeling in history, economics, science, or technology exposed to extreme, outside-expectation events.
- **WHY:** Because of the mathematical nature of very small probabilities, scientific estimation methods cannot compute reliable occurrence probabilities for rare consequential events, even though those extreme outliers collectively dominate regular occurrences.
- **PROOF:** Nassim Nicholas Taleb's Black Swan theory (2001/2010) and monograph 'Silent Risk'. ([source](https://en.wikipedia.org/wiki/Black_swan_theory))

### `RISK-025` — tail_risk (`ENCYC`)
- **DON'T:** DO NOT model empirical processes in economics, political science, physics, or earth sciences with normal or exponential distributions when their tails decay as power laws or log-normals.
- **WHEN:** Estimating tail probabilities, skewness, or kurtosis in empirical domains governed by slowly decaying distributions.
- **WHY:** Fat-tailed distributions exhibit vastly larger skewness or kurtosis than normal or exponential distributions because of slow tail decay (e.g., power-law or log-normal), causing thin-tailed models to mischaracterize extreme tail behavior.
- **PROOF:** Fat-tailed distribution characterization (power-law and log-normal empirical tail decay across physics, earth sciences, economics, and political science). ([source](https://en.wikipedia.org/wiki/Fat-tailed_distribution))

## Tier A — Empirical Failure Modes & Postmortems (15)

### `RISK-043` — mtt_late_registration_stack_depth (`PRIMARY`)
- **DON'T:** DO NOT delay tournament entry until the tail end of late registration when you hold a skill edge over the field
- **WHEN:** Entering a multi-table tournament with a multi-hour late-registration window where late entry drops starting depth from ~150 BBs to ~30 BBs
- **WHY:** Joining at 30 BBs instead of 150 BBs removes postflop depth where skill edges are realized, forces marginal preflop coin-flips, forfeits dead money from the weakest players who bust early, and reduces total hands played so variance dominates over the Law of Large Numbers.
- **PROOF:** Entering a 2-hour late-registration tournament with 12-15 minute blinds at start gives 150 BBs versus ~30 BBs 5 minutes before reg closes, compressing postflop maneuverability into preflop coin-flips and forfeiting early mistakes from the weakest players. ([source](https://poker.stackexchange.com/questions/1543/whats-the-optimum-time-to-enter-a-tournament-with-late-registration))

### `RISK-044` — mtt_bubble_stalling_ev_tradeoff (`PRIMARY`)
- **DON'T:** DO NOT rely on passive time-stalling as your default bubble strategy when you can still pressure tighter opponents for blinds
- **WHEN:** Approaching the money bubble in a multi-table tournament with a playable or below-average stack unless you are strictly outskilled at your specific table
- **WHY:** Opponents tighten up dramatically near the bubble and fold a high frequency of hands, so stalling passively forfeits uncontested blind-steal equity while Hand-for-Hand play nullifies cross-table orbit-speed differentials once the actual bubble arrives.
- **PROOF:** Poker.SE MTT live-stalling analysis notes that stalling pre-bubble slows table orbits from 12 to 20 minutes to blind out other tables' short stacks, yet is a losing default because bubble players over-fold, forfeiting high-EV blind steals, and Hand-for-Hand kills the clock edge on the actual bubble. ([source](https://poker.stackexchange.com/questions/1459/stalling-as-a-strategy-in-real-life-tournaments))

### `RISK-045` — mtt_bb_defense_vs_chipleader (`PRIMARY`)
- **DON'T:** DO NOT defend your big blind with weak or speculative non-premium hands against the table chip leader's opens or steals
- **WHEN:** Sitting in the big blind in a tournament facing an open raise from a big stack or table chip leader rather than an M3-M5 short-stack pusher
- **WHY:** Unlike short stacks whose wide M3-M5 push ranges fold out or lock equity preflop, a chip leader absorbs raises and calls to realize equity and leverage stack pressure postflop, punishing dominated or marginal holdings that lack range superiority.
- **PROOF:** Poker.SE tournament BB-defense breakdown contrasts defending with "almost any two" against an M3-M5 short-stack stealer's ultra-wide shove range versus restricting BB defense against the table chip leader to premium hands because he will flat raises and play postflop. ([source](https://poker.stackexchange.com/questions/1057/when-should-you-defend-your-big-blind-in-tournament-play))

### `RISK-047` — multiway_pot_odds_collusion_trap (`PRIMARY`)
- **DON'T:** NEVER treat improved multi-way pot odds alone as a profitable call trigger when two active players jam over your open raise and collusion is possible
- **WHEN:** Facing an all-in squeeze followed by a second all-in call/jam behind you in a three-way or multi-way spot where opponent incentives may be linked
- **WHY:** A second player jamming into a dead or already-committed pot artificially inflates nominal pot odds (e.g., from 2:1 / 33.33% equity to 3.3:1 / 23% equity) without reducing the lead hand's true strength (AA), luring a dominated hand like KJ into a negative-EV call.
- **PROOF:** Three-handed collusion payoff model (500 stacks, 25/50 blinds): honest player S (KJ) opens 150 and colluder A (SB, AA) shoves all-in; alone, S faces 700:350 (2:1, needing 33.33% equity -> easy fold), but colluder B (BB) also jams to shift S's pot odds to 3.3:1 (23% equity threshold) and induce a losing call. ([source](https://poker.stackexchange.com/questions/1166/do-two-or-more-players-colluding-against-honest-players-gain-on-average-more-mon))

### `RISK-048` — multiway_flop_overbet_range_isolation (`PRIMARY`)
- **DON'T:** DO NOT overbet the flop out of position to protect a weak top-pair hand in a multi-way pot against loose callers
- **WHEN:** Holding vulnerable top pair weak kicker (e.g., Q6s on 7Q8) multi-way against three or more loose preflop callers
- **WHY:** Massive overbets fold out every dominated pocket pair and air hand you beat while strictly isolating your stack against stronger top pairs, two-pairs (Q8, 87), and high-equity draws (T9, QT), turning a small-pot bluff-catcher into severe negative reverse implied odds.
- **PROOF:** Cash-game 7-handed hand (Q6s opened 3BB EP, 3 callers, flop 7s Qd 8c): hero's 15BB flop overbet folds out 44/55/Ax/99 while keeping T9/QT live and getting called/raised by AQ/KQ or stacked by Q8/87, whereas a 3/4-pot c-bet suffices before controlling pot size. ([source](https://poker.stackexchange.com/questions/5526/defending-a-made-hand-is-it-good-to-make-a-high-bet))

### `RISK-049` — tournament_allin_sidepot_equity_dilution (`PRIMARY`)
- **DON'T:** NEVER bet or semi-bluff to fold out live third-party callers in a dry side pot when a short stack is already all-in in a tournament
- **WHEN:** Competing in a multi-way tournament pot where one player is already all-in and you hold a draw or marginal hand against remaining active players
- **WHY:** Forcing active opponents out of a side pot removes independent live outs that could beat the all-in hand, increasing the short stack's equity to scoop the main pot and survive (e.g., raising survival from ~14% multi-way toward 23%+ heads-up) instead of checking down to maximize elimination probability.
- **PROOF:** Poker.SE equity calculation on Kd 7d 2c with Td9d vs all-in SB (8s8c) and a TAG third player (18% range): 3-way equities are 43%/23%/34%, whereas adding two random hands drops the all-in's survival equity from 23% to 14%, showing that folding out the 34%-equity third player helps the all-in player survive. ([source](https://poker.stackexchange.com/questions/4200/bluffing-when-somebody-is-all-in))

### `RISK-050` — mtt_chipleader_icm_stack_preservation (`PRIMARY`)
- **DON'T:** DO NOT clash in stack-threatening pots as a tournament chip leader against any opponent holding over half your chip stack without near-certain equity
- **WHEN:** Holding the No-Limit tournament chip lead against another big stack exceeding 50% of your total chips
- **WHY:** Risking over half your stack in a marginal or coin-flip confrontation with another big stack forfeits your asymmetric chip-lead pressure over the rest of the field in a single variance event.
- **PROOF:** MTT 30-40 player chip-leader guidance specifies avoiding big confrontations against opponents holding more than 50% of your stack in No-Limit unless heavily favored, while also warning not to stay passive indefinitely at a wild table lest a lucky big stack overtakes the lead. ([source](https://poker.stackexchange.com/questions/1232/what-is-the-best-strategy-once-you-are-chip-leader-in-a-tournament))

### `RISK-051` — cash_short_stack_pot_geometry (`PRIMARY`)
- **DON'T:** NEVER play speculative implied-odds hands when sitting on a 40-BB or shorter stack in cash games
- **WHEN:** Playing No-Limit cash games with a ~40 BB short stack rather than a 100 BB full stack
- **WHY:** Geometric pot growth (107 BBs committed across a 3-BB open and three pot-sized streets) forces a 40-BB stack all-in by the turn, eliminating the implied odds required for speculative hands to recover from frequent misses.
- **PROOF:** Cash-game pot-geometry calculation demonstrates that a 3-BB preflop open with one caller followed by pot-sized bets on flop, turn, and river commits 107 BBs total, forcing a 40-BB short stack all-in by the turn and violating the gap principle for speculative hands. ([source](https://poker.stackexchange.com/questions/1309/short-stack-play-best-way-to-deal-with-it))

### `RISK-052` — mtt_red_zone_open_sizing (`PRIMARY`)
- **DON'T:** DO NOT open-raise with standard 2.5-BB sizing instead of shoving all-in when your Harrington M-ratio drops below 5 in an MTT
- **WHEN:** Entering Harrington's Red Zone (M < 5, e.g., M = 4.4 with 10 BB / 8,000 chips against 400/800/100 ante) in a late-stage MTT
- **WHY:** A non-all-in 2.5-BB open pot-commits your remaining stack while handing callers ~2:1 pot odds (calling 6k to win 11k) on the flop, destroying your fold equity and letting dominated hands call profitably instead of folding preflop to an 8k shove.
- **PROOF:** 6-handed MTT late-stage calculation (8,000 stack, 400/800/100 ante, orbit cost 1,800 -> M = 4.4 Red Zone): a 2.5-BB open to 2,000 leaves 6,000 behind into a 5,000 pot if BB calls, giving villain ~2:1 odds (6k to win 11k) on any postflop shove, whereas open-shoving 8k forces 8k to win 9.8k. ([source](https://poker.stackexchange.com/questions/4137/is-harringtons-zones-strategy-still-valid-at-the-end-of-a-mtt-tournament))

### `RISK-053` — live_cash_rake_and_game_selection (`PRIMARY`)
- **DON'T:** DO NOT move up from tourist-heavy $1/$2 live cash games to reg-dense $2/$5 games assuming a slim >50% edge clears casino rake
- **WHEN:** Grinding raked live No-Limit cash games (~7% rake, ~30 hands/hour) and considering moving up stakes or playing off-peak non-weekend sessions
- **WHY:** High casino rake raises the break-even threshold to a 53.5% field winrate (58-60% net of expenses), and higher stakes like $2/$5 concentrate all table regulars onto a single table with fewer tourists, compressing your edge below the rake hurdle.
- **PROOF:** Live cash-game grinder postmortem establishes that a 7% casino rake plus session expenses shifts break-even winrate to 53.5% and profitable play to 58-60% against the field—achievable at 8 BB/hr ($200/12h at 30 hands/hr) across 12 weekend $1/$2 tables with 2-3 regs, but unattainable in the single reg-heavy $2/$5 game. ([source](https://poker.stackexchange.com/questions/10116/why-isnt-every-value-player-rich))

### `RISK-054` — oop_checking_range_protection (`PRIMARY`)
- **DON'T:** NEVER restrict your out-of-position checking range solely to check-calls and check-folds while donk-betting all strong hands
- **WHEN:** Playing out of position against observant opponents who frequently continuation-bet or stab in position when checked to
- **WHY:** Splitting your range so every strong hand leads out and every check is passive caps your checking range completely, letting in-position opponents auto-bet with 100% profitability and zero fear of check-raise semi-bluffs or polarized nutted traps.
- **PROOF:** Poker.SE check-raise balance analysis shows that donk-betting every made hand and reserving checks strictly for check-call or check-fold telegraphs weakness whenever you check, allowing opponents to auto-bet in position profitably while river check-raises polarize nuts/air and turn check-raises mix semi-bluffs. ([source](https://poker.stackexchange.com/questions/2650/what-is-the-rationale-behind-a-check-raise))

### `RISK-055` — non_nut_draw_reverse_implied_odds (`PRIMARY`)
- **DON'T:** DO NOT call a bet with a drawing hand solely on direct pot odds without discounting outs that still lose to stronger made or higher draws
- **WHEN:** Evaluating a drawing hand call (such as a non-nut flush draw) where raw pot odds appear to justify continuing to the next card
- **WHY:** Direct pot-odds calculations assume hitting your draw wins 100% of the pot at showdown, so ignoring dominated draws (higher flush or paired-board full house) overstates realized equity and creates severe reverse implied odds when you hit and pay off a better hand.
- **PROOF:** Poker.SE EV walkthrough on drawing to a flush (1-in-4 chance to hit): beginners routinely see 4:1 direct odds and call while ignoring that an opponent's range can hold a higher flush or full house, turning a nominally +EV pot-odds call into negative EV. ([source](https://poker.stackexchange.com/questions/8247/explaining-poker-to-a-chess-player))

### `RISK-056` — mixed_game_rotation_edge_allocation (`PRIMARY`)
- **DON'T:** DO NOT play loose or marginal starting hands in your weakest H.O.R.S.E. rotation while deep-stacked, and DO NOT stay nit-tight once short-stacked in that rotation
- **WHEN:** Competing in a mixed-game rotation tournament (e.g., H.O.R.S.E.) where one variant (such as 7-Card Stud) is a clear skill deficit compared to your other games
- **WHY:** Playing speculative hands when deep in a weak variant drags you into unfamiliar multi-street spots where opponents bleed your stack before your strong rotations return, whereas refusing to steal when short-stacked lets blinds and antes eliminate you passively.
- **PROOF:** Mixed-game H.O.R.S.E. strategy analysis for a Stud-weak player: playing ultra-tight starting hands avoids negative-EV post-street Stud decisions while preserving chips for strong rotations (Hold'em, O8, Razz, Stud8), except when short-stacked where stack size dictates taking Stud steal spots. ([source](https://poker.stackexchange.com/questions/844/how-to-play-online-horse-tournament-when-you-lack-knowledge-in-one-of-the-games))

### `RISK-026` — advantage_play (`ENCYC`)
- **DON'T:** NEVER bet flat amounts or maintain invariant playing decisions in blackjack regardless of the running count of high- versus low-valued cards dealt.
- **WHEN:** Playing multi-hand blackjack from a depleting shoe where remaining deck composition shifts player versus dealer edge.
- **WHY:** Remaining high- vs. low-card concentration determines whether the player or dealer holds the next-hand advantage; failing to bet smaller when the dealer holds the edge and larger (with count-adjusted play) when the player holds the edge surrenders the only mechanism to overcome the house edge.
- **PROOF:** Blackjack card counting running-count bet sizing and deck-composition strategy ([source](https://en.wikipedia.org/wiki/Card_counting))

### `RISK-027` — market_making_risk (`ENCYC`)
- **DON'T:** NEVER leave sportsbook outcome payouts (the line) static when total wagered amounts become imbalanced across mutually exclusive event outcomes.
- **WHEN:** When client bet volume accumulates asymmetrically on one side of a sporting event.
- **WHY:** Static payouts leave the bookmaker holding unhedged directional exposure to the event outcome instead of locking in guaranteed risk-free vigorish across balanced offsetting stakes.
- **PROOF:** Bookmaker line-adjustment risk management practice for offsetting wagers ([source](https://en.wikipedia.org/wiki/Vigorish))

## Tier B — Behavioral, Cognitive & Social Mechanics (16)

### `RISK-030` — bet_sizing_and_value (`PRIMARY`)
- **DON'T:** Do not justify a poker bet by cut-and-pasting the phrase "bet for value" without verifying that worse hands will actually call and that checking does not extract higher value.
- **WHEN:** Evaluating a bet vs. check decision with a defined hand range in poker.
- **WHY:** Using "bet for value" as a verbal shortcut bypasses range-vs-calling-range analysis, causing value-owning bets where only better hands call or missing check-induce lines that generate more EV.
- **PROOF:** Speaker in "Don't Make This BIG Poker Mistake in 2017 (Part 1)": identifies "cut and pasting" as the biggest systemic mistake, noting players invoke "bet for value" as an "instant justification for any action" despite "so many spots where a player shouldn't be betting for Value because all the hands that call them beat them or because checking in a specific spot might be the only way you're actually going to get more value out of your opponent." ([source](https://www.youtube.com/watch?v=gWE_z1H2bZc))

### `RISK-031` — decision_audit_and_learning (`PRIMARY`)
- **DON'T:** Do not accept a hand-history analysis (yours or another player's) as valid merely because it uses sophisticated jargon like "balance" or "GTO" without interrogating the concrete "why".
- **WHEN:** Reviewing poker hand histories, auditing your own thought process, or evaluating another player's strategic explanation.
- **WHY:** Technical buzzwords create an illusion of competence and an ego-driven in-crowd signal that masks broken logic, causing players to repeat losing lines unless they explicitly interrogate the underlying "why" behind each action.
- **PROOF:** Speaker in "Don't Make This BIG Poker Mistake in 2017 (Part 2)": notes he has read hand histories using complicated language and initially thought "oh that makes sense" before seeing "all the problems and flaws and logic," explaining that "using the cool language is such an artificial ego boost" to feel part of the in-crowd, and urges players to check their thoughts and defend concrete reasons rather than hiding behind buzzwords. ([source](https://www.youtube.com/watch?v=gWE_z1H2bZc))

### `RISK-033` — decision_quality_vs_outcome_evaluation (`PRIMARY`)
- **DON'T:** Do NOT judge the soundness of a decision solely by its realized outcome ('resulting').
- **WHEN:** Conducting post-mortems on high-stakes decisions after an unexpected win or loss.
- **WHY:** Every decision sits at the root of a branching outcome tree where luck mediates results; an interception was just one branch of a clock-preserving pass play, so tying decision quality directly to outcome punishes good process after unlucky losses and reinforces flawed process after lucky wins.
- **PROOF:** Annie Duke, 'Thinking in Bets' visual summary (Parts 1–2), analyzing Pete Carroll's 2015 Super Bowl goal-line pass call against the Patriots that ended in an interception instead of handing off to Marshawn Lynch. ([source](https://www.youtube.com/watch?v=H49lFODYp7g))

### `RISK-036` — exploitative_vs_gto_play (`PRIMARY`)
- **DON'T:** Do not take suboptimal lines with marginal hands under the pretext of "balancing your range" in low-stakes live games against bad, unaware opponents.
- **WHEN:** Playing low-stakes live poker (especially with a small bankroll) against unobservant, weak opponents who do not track your frequencies.
- **WHY:** Range balancing protects against observant opponents exploiting predictable lines; against unaware players, taking bad lines to "balance" surrenders immediate EV without any counter-exploitation benefit because you lack the deeper understanding of why and when balance applies.
- **PROOF:** Speaker in "Don't Make This BIG Poker Mistake in 2017 (Part 1)": describes players "with practically no bankroll who play live poker with players who are really bad and not that aware say that they need to balance the range and use that as a justification for just taking really horrible lines at the table" after hearing top players use the term on Twitch or poker vlogs. ([source](https://www.youtube.com/watch?v=gWE_z1H2bZc))

### `RISK-038` — probabilistic_decision_framing (`PRIMARY`)
- **DON'T:** Do NOT frame uncertain choices as 100% binary certainties instead of explicit confidence-weighted bets (e.g., 75% confidence vs. 25% failure risk).
- **WHEN:** Committing to decisions under incomplete information where failure remains possible.
- **WHY:** Binary certainty blinds you to minority failure branches during pre-decision planning, worsening decision quality upfront and triggering destructive self-blame if the non-zero downside branch materializes.
- **PROOF:** Annie Duke, 'Thinking in Bets' visual summary (Part 2), demonstrating how quantifying 75% confidence explicitly surfaces the 25% failure branch. ([source](https://www.youtube.com/watch?v=H49lFODYp7g))

### `RISK-039` — retrospective_calibration (`PRIMARY`)
- **DON'T:** Do NOT reconstruct past decisions backwards from the single realized result as if that outcome were inevitable (hindsight bias).
- **WHEN:** Reviewing past strategic calls or explaining why a known outcome occurred.
- **WHY:** Backward-looking storytelling mentally prunes all alternative branches that held real ex-ante probability, falsely inflating perceived predictability and corrupting future risk calibration.
- **PROOF:** Annie Duke, 'Thinking in Bets' visual summary (Part 2), explaining how hindsight bias 'chops off all of the other branches on this tree' once one outcome lands. ([source](https://www.youtube.com/watch?v=H49lFODYp7g))

### `RISK-046` — exploitative_range_modeling_novices (`PRIMARY`)
- **DON'T:** DO NOT extrapolate tight-regular hand-reading ranges or run board-texture fold-equity bluffs against novice players
- **WHEN:** Facing inexperienced or recreational opponents who enter pots with wide uncondensed ranges and overvalue one-pair hands
- **WHY:** Novice opponents fail to narrow ranges street-by-street and refuse to fold weak made hands or off-odds draws, causing fold-equity bluffs to get hero-called by mediocre pairs while leaving thin value bets and heavy draw-charging uncollected.
- **PROOF:** Live NLHE novice-player analysis documents regular reads failing when a rookie bets big on a flush-board turn with a mediocre pair or slow-plays a full house, because novices carry arbitrarily wide ranges, refuse to fold weak made hands like top-pair-top-kicker, and call big draw bets without direct or implied odds. ([source](https://poker.stackexchange.com/questions/736/dealing-with-rookie-novice-players))

### `RISK-028` — ambiguity_aversion (`ENCYC`)
- **DON'T:** DO NOT choose a prospect with lower utility solely because its risk probabilities are transparent and calculable over an ambiguous alternative with unknown probabilities.
- **WHEN:** Comparing choices with known, quantifiable odds against alternatives with unknown, incalculable likelihoods.
- **WHY:** Ambiguity aversion drives decision-makers to systematically overweight probability transparency, causing them to reject unknown-risk alternatives that likely produce greater utility.
- **PROOF:** Daniel Ellsberg's 1961 paper 'Risk, Ambiguity, and the Savage Axioms' (building on John Maynard Keynes, 1921). ([source](https://en.wikipedia.org/wiki/Ellsberg_paradox))

### `RISK-029` — behavioral_risk_control (`ENCYC`)
- **DON'T:** NEVER continue executing aggressive betting or high-stakes play while experiencing emotional frustration, opponent animosity, or bad-luck-induced confusion ("tilt" or "steam").
- **WHEN:** During active poker, chess, or competitive play immediately following bad luck, frustration, or interpersonal animosity.
- **WHY:** Emotional confusion hijacks strategic selection into a suboptimal, overly aggressive posture (or acute ragequit abandonment and hardware destruction), bleeding expected value to disciplined opponents.
- **PROOF:** Tilt / steam suboptimal aggression and ragequit breakdown in poker and esports ([source](https://en.wikipedia.org/wiki/Tilt_%28poker%29))

### `RISK-032` — decision_evaluation (`ENCYC`)
- **DON'T:** DO NOT weight the realized outcome heavier than ex-ante decision information when evaluating the quality or ethics of a past decision affected by chance.
- **WHEN:** Post-decision performance reviews or ethical evaluations once a chance-dependent outcome is already known.
- **WHY:** Outcome bias corrupts evaluation by condemning identical decision behavior more harshly after a bad chance outcome than a good one, distorting learning separately from hindsight memory distortion.
- **PROOF:** Outcome bias / outcome effect empirical decision-evaluation findings. ([source](https://en.wikipedia.org/wiki/Outcome_bias))

### `RISK-034` — decision_theory (`ENCYC`)
- **DON'T:** DO NOT use subjective expected utility theory (Savage axioms) to predict human choices across known-risk versus ambiguous-risk prospects.
- **WHEN:** Behavioral modeling or mechanism design where agents choose between quantifiable risks and unknown, incalculable risks.
- **WHY:** Observed human ambiguity aversion produces choice reversals directly inconsistent with Savage's subjective expected utility axioms whenever transparent likelihoods compete against unquantified uncertainty.
- **PROOF:** Ellsberg paradox (Ellsberg 1961; Keynes 1921). ([source](https://en.wikipedia.org/wiki/Ellsberg_paradox))

### `RISK-035` — expected_utility_theory (`ENCYC`)
- **DON'T:** DO NOT assume human choice preferences remain invariant when two lotteries are altered by equal proportions, especially under immediate decision pressure.
- **WHEN:** Evaluating or predicting immediate human choices across lottery pairs scaled or shifted by equal proportions.
- **WHY:** Human decision-makers rarely maintain consistent rationality when required to decide immediately, systematically violating the independence axiom of expected utility theory and reversing predicted lottery rankings.
- **PROOF:** Maurice Allais's 1953 choice problem (Allais paradox). ([source](https://en.wikipedia.org/wiki/Allais_paradox))

### `RISK-037` — gambling_psychology (`ENCYC`)
- **DON'T:** DO NOT bet that an independent, equally probable outcome is more likely to occur next simply because it has appeared less frequently than expected in recent trials.
- **WHEN:** Sequential independent random events (e.g., fair dice rolls, roulette spins) following extreme streaks such as 26 consecutive identical outcomes.
- **WHY:** Independent trials are memoryless (e.g., a fair die's probability of rolling '4' remains fixed at 1/6); while regression toward the mean occurs over long sequences, it never alters the conditional probability of the next individual event.
- **PROOF:** 1913 Monte Carlo Casino roulette incident (26 consecutive black spins, 'Monte Carlo fallacy'). ([source](https://en.wikipedia.org/wiki/Gambler%27s_fallacy))

### `RISK-040` — sports_analytics (`ENCYC`)
- **DON'T:** DO NOT assume a large, universal 'hot hand' performance boost across all athletes or across dynamic variable-location plays like live basketball field goals.
- **WHEN:** Sizing sports bets or evaluating athlete streaks in variable-context play versus fixed-location tasks.
- **WHY:** Statistical studies show conflicting evidence for the hot hand; even where detected, it appears in only a small subset of players, exhibits a small effect size, and may apply strictly to identical-location sequences (free throws, three-point contests) rather than field goals.
- **PROOF:** Basketball hot-hand statistical studies (contrasting free throws/three-point contests with general field goals). ([source](https://en.wikipedia.org/wiki/Hot_hand))

### `RISK-041` — tail_risk (`ENCYC`)
- **DON'T:** DO NOT define or model a Black Swan event as an objective, observer-invariant property across all participants.
- **WHEN:** Assessing surprise risk or adversarial threats involving asymmetric information between planners and targets.
- **WHY:** Black Swan status is strictly observer-relative ('in the eye of the beholder'): an event that is an unforeseeable catastrophic shock to outside observers can be fully anticipated and engineered by insiders or perpetrators.
- **PROOF:** Nassim Nicholas Taleb's 9/11 attacks analysis (Black Swan for targets and observers, not for its planners and perpetrators). ([source](https://en.wikipedia.org/wiki/Black_swan_theory))

### `RISK-042` — tail_risk (`ENCYC`)
- **DON'T:** DO NOT dismiss extreme outliers based on regular historical patterns or rationalize unexpected catastrophes post hoc as having been predictable.
- **WHEN:** Forecasting under uncertainty or conducting post-incident reviews after major unexpected shocks.
- **WHY:** Individual and collective psychological biases blind observers to uncertainty and trigger inappropriate hindsight rationalization, masking the structural dominance of rare high-magnitude outliers over routine events.
- **PROOF:** Taleb's Black Swan theory and the 1697 Dutch mariners' discovery of black swans in Australia. ([source](https://en.wikipedia.org/wiki/Black_swan_theory))
