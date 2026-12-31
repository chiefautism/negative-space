# Poker, Betting & Tail Risk (`129` constraints)

> Tilt, Martingale ruin, reverse implied odds, non-ergodicity & resulting  
> Pillar: [Strategy, Game Theory & Institutions](README.md) · [Root](../../README.md)

## Tier S — Hard Laws, Proofs, Filings, Recalls, Exploits & Precedents (40)

### `RISK-066` — strict_local_martingale_bsde (`PRIMARY`)
- **DON'T:** NEVER assume uniqueness of BSDE pricing or quasi-linear PDE viscosity solutions when the driving local martingale lacks a Lyapunov function.
- **WHEN:** Solving BSDEs with integrable terminal conditions and bounded-z-growth generators driven by a strict local martingale.
- **WHY:** Without a Lyapunov function ensuring a true martingale, the BSDE admits at least two Lp-integrable (0<p<1) solutions—a class D solution and a strictly dominating non-class-D solution—which generate distinct viscosity solutions to the associated quasi-linear PDE.
- **PROOF:** On backward stochastic differential equations and strict local martingales (arXiv:1105.2973v4) ([source](http://arxiv.org/abs/1105.2973v4))

### `RISK-071` — skill_contest_constitutional_safe_harbor (`PRIMARY`)
- **DON'T:** DO NOT rely on a "game of skill" constitutional defense for real-money contests unless prizes are predetermined and fixed by a neutral operator.
- **WHEN:** When structuring or defending skill-influenced wagering formats (such as fantasy sports or tournament pools) against state constitutional gambling bans like NY Const. art. I, § 9.
- **WHY:** Under the White v. Cuomo demarcation, participant skill alone does not exempt a contest from constitutional gambling prohibitions if the operator acts as an interested counterparty rather than a neutral operator or pays variable, non-predetermined prizes.
- **PROOF:** Jennifer White v. Andrew Cuomo (New York Court of Appeals, 2022-03-22): The court held NY Const. art. I, § 9's gambling ban did not cover Article 14 Interactive Fantasy Sports specifically because contestants exercise substantial skill influence over outcomes and receive predetermined fixed prizes from a neutral operator. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `RISK-072` — venue_rake_double_clawback (`PRIMARY`)
- **DON'T:** NEVER collect a percentage rake from poker or card-game winners as a venue proprietor in jurisdictions with statutory loser-recovery clawbacks.
- **WHEN:** When hosting or profiting from unlicensed poker, drawpoker, or card games in jurisdictions with double-damages gaming statutes (e.g., Laws of Oregon 1876 / O.C.L.A. §§ 23-928, 64-102).
- **WHY:** Collecting a percentage of winners' pots establishes that the game was played for the proprietor's benefit, exposing the venue owner—alongside the dealer and winning players—to statutory civil liability for double (2x) every losing player's total losses across all sessions.
- **PROOF:** Lairmore v. Drake and Borough (Oregon Supreme Court, 1948-12-09): Tiny's Cafe proprietors who took a percentage of card-game winnings faced 38 causes of action under Oregon O.C.L.A. § 64-102 for twice the plaintiff's losses, and the Oregon Supreme Court reversed a directed verdict for defendants. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `RISK-073` — gambling_credit_draft_unenforceability (`PRIMARY`)
- **DON'T:** DO NOT cash commercial drafts or partnership checks to supply gambling cash or chips expecting judicial collection upon dishonor.
- **WHEN:** When a gaming-house manager or creditor advances money or chips against checks or drafts (even partnership-drawn drafts payable to "Cash") used for gambling.
- **WHY:** Courts classify advancing money or chips for gambling purposes as a transaction contra bonos mores (against good morals), voiding enforceability of the negotiable drafts and barring recovery against both the individual bettor and the commercial partnership.
- **PROOF:** West v. Loe Pipe Yard (Louisiana Court of Appeal, 1960-12-19): Famous Corner gambling-house assistant manager W. T. West cashed nine Loe Pipe Yard partnership drafts totaling $5,000 payable to "Cash" for Bert Loe's gambling chips/funds and had his recovery suit dismissed as contra bonos mores. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `RISK-074` — bookmaking_proceeds_laundering_exposure (`PRIMARY`)
- **DON'T:** NEVER cycle illegal bookmaking proceeds through >$10,000 financial transfers or laundering transactions while keeping betting ledgers and tax filings.
- **WHEN:** When running an illegal wagering or bookmaking operation whose proceeds are routed into financial transactions or >$10,000 monetary transfers.
- **WHY:** Each financial transaction promoting an illegal gambling business or moving over $10,000 of criminally derived property stacks separate federal counts under 18 U.S.C. §§ 1956(a)(1)(A)(i) and 1957 onto § 1955, multiplying prison exposure while tax returns and seized gambling records serve as admissible trial evidence.
- **PROOF:** United States v. Robert Mick, 263 F.3d 553 (6th Cir. 2001): Admitted bookmaker convicted on 1 count under 18 U.S.C. § 1955, 1 count under § 1952(a)(3), 59 counts of money laundering under § 1956(a)(1)(A)(i), and 11 counts under § 1957 (sentenced to 57 months prison), with tax returns and gambling records admitted at trial. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `RISK-075` — liquor_license_social_pool_exception (`PRIMARY`)
- **DON'T:** DO NOT allow non-social walk-ins, commercial entities, or professional gamblers to join sports pools kept visibly on liquor-licensed premises.
- **WHEN:** When maintaining a sports bracket or pool grid on premises governed by state liquor-gambling bans (e.g., Colorado C.R.S. §§ 12-47-901(5), 18-10-102(2)(d)).
- **WHY:** Permitting visiting inspectors or unvetted patrons to enter a visible bar pool immediately triggers license-suspension enforcement unless all three statutory exclusion prongs are met: incidental to a bona fide social relationship, natural-person-only participation, and zero direct or indirect professional gambling.
- **PROOF:** Leichliter v. State Liquor Licensing Authority (Colorado Court of Appeals, 2000-01-20): Allowing visiting Liquor Authority investigators to join a back-bar NCAA basketball pool grid triggered a liquor-license suspension order under C.R.S. § 12-47-901(5), which was overturned only because the pool satisfied the § 18-10-102(2)(d) bona fide social relationship exception. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `RISK-076` — cardroom_shill_tax_deduction_trap (`PRIMARY`)
- **DON'T:** NEVER fund cardroom shills by absorbing their losses and splitting their winnings assuming net shill losses are deductible business expenses under 26 U.S.C. § 162(a).
- **WHEN:** When a locally legal poker or card club derives revenue from table rentals and food while employing house shills to start or sustain games.
- **WHY:** Even though shills keep tables active for table-rental revenue and must vacate seats for paying patrons, funding their chips, absorbing their losses, and splitting their wins exposes the club to IRS reclassification under 26 U.S.C. § 165(d), capping wagering loss deductions strictly at wagering gains rather than offsetting ordinary rental income.
- **PROOF:** Irving Nitzberg and Sid Miller v. Commissioner of Internal Revenue, 580 F.2d 357 (9th Cir. 1978): Operators of the locally legal Avalon Club (lo-ball draw poker and pan) funded shills with chips, absorbed losses, and split winnings, prompting IRS litigation to reclassify the net losses from § 162(a) business expenses to § 165(d) wagering losses deductible only to the extent of gains. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `RISK-077` — amusement_video_poker_liquor_ban (`PRIMARY`)
- **DON'T:** DO NOT deploy "no-payout" video poker or blackjack machines on liquor-licensed premises assuming zero-payout programming bypasses gaming-device bans.
- **WHEN:** When placing video card or dice machines (video poker, blackjack, hi-low) in alcohol-licensed establishments under regulations like N.J.A.C. 13:2-23.7.
- **WHY:** Liquor regulators prohibit video poker machines even when programmed to pay out nothing of value because minimal coordinative-skill requirements invite side-betting between players and observers, and machines can be reprogrammed after placement to award payouts.
- **PROOF:** Rosenkranz v. Vassallo (N.J. Super. Ct. App. Div., 1984-01-25): New Jersey ABC Bulletin No. 2430, Item 3 barred video poker, blackjack, dice, and hi-low machines from liquor-licensed premises under N.J.A.C. 13:2-23.7 regardless of non-payout programming due to observer side-betting susceptibility and post-placement reprogrammability. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `RISK-078` — interstate_odds_line_search_probable_cause (`PRIMARY`)
- **DON'T:** NEVER purchase, resell, or exchange out-of-state "line" or "odds" information while taking bets on out-of-state sporting events.
- **WHEN:** When operating a bookmaking setup with repeat bettors wagering on out-of-state events or downstream bookies buying odds feeds.
- **WHY:** Repeat bettors wagering on out-of-state events combined with downstream bookies buying out-of-state "line" or "odds" data furnish sufficient informant corroboration for federal/state agents to establish probable cause, raid the premises, seize betting paraphernalia, and secure bookmaking convictions.
- **PROOF:** State v. Harrison (Court of Appeals of Washington, 1971-06-14): Sworn informant reports of 1–1.5 years of bets on out-of-state horse races plus purchases of out-of-state "line" or "odds" information established probable cause for a Seattle apartment search warrant, paraphernalia seizure, and bookmaking convictions for Harrison and Winkler. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `RISK-079` — fixed_bet_double_cross_trap (`PRIMARY`)
- **DON'T:** NEVER stake bankroll on an ostensibly fixed "sure-thing" bet believing insiders are letting you fleece third-party bettors risk-free.
- **WHEN:** When solicited as a nominal bettor or financial backer in a purportedly rigged match or wager promising "easy money" with no downside.
- **WHY:** Confidence syndicates routinely bait greedy outsiders with a fake "sure thing" so the backer becomes the actual mark ("lamb for the sacrifice") in a deeper double-cross, while committing funds to an illegal conspiracy triggers the in pari delicto (potior est conditio defendentis) defense against judicial recovery.
- **PROOF:** Auxer v. Llewellyn (Appellate Court of Illinois, 1908-08-10): Auxer joined a purported fake-fight conspiracy expecting $300 "easy money" at zero risk against Bloomington bettors, only to discover the real conspiracy had selected him as "the lamb... for the sacrifice" and face a Circuit Court directed verdict under in pari delicto. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `RISK-080` — poker_debt_tainted_negotiable_paper (`PRIMARY`)
- **DON'T:** DO NOT advance cash on or accept assignment of third-party checks backed solely by oral assurances without verifying the underlying consideration.
- **WHEN:** When cashing, discounting, or taking assignment of third-party checks payable "for cash" or to your business on the strength of the payee's trade story and the drawer's oral promise.
- **WHY:** If the check actually originated from a poker loss or gambling loan, the drawer's oral assurance of payment at maturity offers zero protection against next-day repudiation, dragging even innocent holders and downstream assignees without notice into dishonor and collection litigation.
- **PROOF:** Hurlburt v. Straub (West Virginia Supreme Court, 1903-12-05): Drawer Charles Straub gave P. L. Bartlett a $500 check for a poker loss/loan, orally assured jeweler George Loar he would pay it at maturity despite having no bank funds, then repudiated it the next morning, leaving Loar Bros. and assignees Hurlburt & Sons unpaid despite lacking notice of the poker game. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `RISK-081` — telephone_wagering_wiretap_conspiracy (`PRIMARY`)
- **DON'T:** NEVER place, accept, or coordinate illegal wagers over telephone lines linked to a central bookmaking operation.
- **WHEN:** When communicating wagers or betting instructions over telephone lines with an operation exposed to 18 U.S.C. §§ 1084(a) (Wire Act) and 1955 enforcement.
- **WHY:** Court-authorized wiretaps on a central bookmaker's phones sweep in every inbound and outbound caller, converting even minor 1-to-2-count participants into prosecutable defendants for Wire Act violations (§ 1084(a)), aiding and abetting (§ 2), and conspiracy (§ 371).
- **PROOF:** United States v. Southard (First Circuit, 1983-01-28): Court-authorized wiretaps on central figures Brian's and Kachougian's telephones plus home searches produced convictions across multiple defendants—including peripheral actors named in only one or two counts—under 18 U.S.C. §§ 1955, 1084(a), 2, and 371. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `RISK-082` — poker_loser_statutory_clawback (`PRIMARY`)
- **DON'T:** DO NOT run or win cash poker sessions at or above low statutory thresholds ($10 per sitting) assuming settled losses are immune from loser lawsuits.
- **WHEN:** When operating a poker room or winning pots where state statutes grant losers recovery above a low threshold (e.g., $10 at any time or sitting under Illinois Criminal Code § 132).
- **WHY:** Losers who pay $10 or more from a single sitting can sue in general assumpsit ("money had and received") without even pleading the gambling statute specifically, overcoming technical pleading objections and indirect-recipient variance defenses to claw back full losses.
- **PROOF:** Zeller v. White (Appellate Court of Illinois, 1903-01-27): Saloon-upstairs poker operator Jacob Zeller suffered an $870 judgment under Illinois Criminal Code § 132 ($10 loss threshold) via general assumpsit pleading, with the appellate court rejecting his failure-to-cite-statute and indirect-loss variance objections. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `RISK-083` — private_home_basement_game_liability (`PRIMARY`)
- **DON'T:** DO NOT host basement card or dice games in a private home with casual acquaintances or outside dealers assuming residential privacy grants immunity.
- **WHEN:** When equipping a private residence with card or dice tables and inviting casual acquaintances or prospective dealers to play even modest stakes ($22).
- **WHY:** Residential privacy does not bar criminal liability: a single undercover guest asking to shoot dice in a private basement establishes multi-count "common gambler" and "possession of gambling devices" convictions for the host and gambling convictions for participating and watching players.
- **PROOF:** State v. Coleman, 1 Wn. App. 315, 461 P.2d 351 (Wash. Ct. App. 1969): After hosting a $22 craps game in his private basement for an undercover officer recruited as a construction worker/prospective dealer, Coleman was convicted of 4 counts of being a common gambler (RCW 9.47.010) and 3 counts of possessing gambling devices (RCW 9.47.030), while guests Priest and Goree were convicted of gambling. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `RISK-084` — stakeholder_sure_thing_cabal_fraud (`PRIMARY`)
- **DON'T:** NEVER finance a "sure-thing" match-fixing wager through a stakeholder who charges compensation specifically because the contest is fixed rather than square.
- **WHEN:** When persistently solicited to bankroll a purportedly thrown sporting match where a stakeholder demands a fee solely for handling a "sure-thing" bet.
- **WHY:** A stakeholder demanding special compensation for a "sure-thing" contest signals an organized cabal of shill bettors and athletes whose incentives make it more profitable for the athlete to double-cross the backer, ensuring the outside financier is the real target fleeced.
- **PROOF:** Falkenberg v. Allen (Supreme Court of Oklahoma, 1907-02-13): A confidence cabal including stakeholder Falkenberg (who acted free for "square" races but demanded compensation for a "sure-thing" race) and sprinter Beatty solicited farmer-banker Allen four times to fund a purportedly thrown foot race rigged to fleece Allen. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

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

## Tier A — Empirical Failure Modes & Postmortems (62)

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

### `RISK-057` — bet_sizing_equilibrium (`PRIMARY`)
- **DON'T:** DO NOT reuse unrestricted or fixed-limit continuous poker Nash equilibrium profiles in games with bounded variable bet sizes.
- **WHEN:** Computing bluffing, balancing, and calling frequencies in imperfect-information poker with variable but capped bet sizes.
- **WHY:** Both the bettor's and caller's Nash equilibrium strategy profiles depend directly on the bet-size limits and only converge to other continuous poker variants as those limits approach extreme values, so mismatched limits miscalibrate bluff-to-value and calling thresholds.
- **PROOF:** Limit Continuous Poker: A Variant of Continuous Poker with Limited Bet Sizes (arXiv:2606.01390v1) ([source](http://arxiv.org/abs/2606.01390v1))

### `RISK-058` — abstraction_exploitability (`PRIMARY`)
- **DON'T:** NEVER assume a poker bot trained by solving an abstracted game tree is a close Nash equilibrium approximation in full no-limit hold'em.
- **WHEN:** Deploying or benchmarking heads-up no-limit Texas hold'em bots built via game-tree state or action abstraction.
- **WHY:** Game abstraction collapses strategically distinct hands and bet sizes into coarse buckets, and Local Best Response measurements show that existing abstraction-based poker programs remain remarkably poor Nash equilibrium approximations with large exploitable weaknesses.
- **PROOF:** Equilibrium Approximation Quality of Current No-Limit Poker Bots (arXiv:1612.07547v2) ([source](http://arxiv.org/abs/1612.07547v2))

### `RISK-059` — exploitability_auditing (`PRIMARY`)
- **DON'T:** DO NOT skip exploitability auditing of large imperfect-information poker bots merely because exact best-response computation is intractable.
- **WHEN:** Evaluating strategic soundness in large games like heads-up no-limit Texas hold'em where full best-response traversal is computationally infeasible.
- **WHY:** Without a computationally cheap Local Best Response lower bound on the best-response value, severe equilibrium approximation errors remain invisible in head-to-head self-play or tournament matches, leaving bots exposed to targeted local exploitation.
- **PROOF:** Equilibrium Approximation Quality of Current No-Limit Poker Bots (arXiv:1612.07547v2) ([source](http://arxiv.org/abs/1612.07547v2))

### `RISK-060` — correlated_ruin_dynamics (`PRIMARY`)
- **DON'T:** DO NOT apply independent-increment gambler's ruin formulas to sequences with serial outcome correlation, push/delay states, or competing pattern bets.
- **WHEN:** Estimating bankroll ruin probability or expected survival duration for correlated random walks with increments {1,-1} or delayed {1,0,-1}.
- **WHY:** Serial correlation between consecutive outcomes, zero-increment delay steps, and pattern-betting dependencies alter stopping-time distributions, causing standard i.i.d. formulas to misstate both ruin probability and expected game duration compared to Optional Stopping on the correlated-walk martingale.
- **PROOF:** Martingale Approach to Gambler's Ruin Problem for Correlated Random Walks (arXiv:2501.10302v2) ([source](http://arxiv.org/abs/2501.10302v2))

### `RISK-061` — ratcheted_bankroll_drain (`PRIMARY`)
- **DON'T:** DO NOT use unconstrained return-maximizing or reversible-drawdown wagering policies when bankroll consumption obligations are ratcheted.
- **WHEN:** Managing a risk-bearing bankroll whose consumption or withdrawal rate forms a non-decreasing ratcheted process.
- **WHY:** Because a ratcheted consumption rate cannot be scaled back after adverse variance, unadjusted aggressive risk-taking elevates the probability that portfolio drawdowns cross the ruin threshold before wealth recovers to support the locked-in outflow rate.
- **PROOF:** Minimizing the Probability of Ruin when Consumption is Ratcheted (arXiv:0806.2358v1) ([source](http://arxiv.org/abs/0806.2358v1))

### `RISK-062` — path_dependent_ruin (`PRIMARY`)
- **DON'T:** DO NOT replace path-dependent lifetime ruin constraints with terminal-horizon utility or end-of-period risk checks when bankruptcy is absorbing.
- **WHEN:** Optimizing ongoing consumption and risky allocation over a horizon truncated at the minimum of bankruptcy and death.
- **WHY:** Lifetime ruin probability acts as a risk measure over the entire sample path of the wealth process rather than its final value, so strategies validated only on terminal distributions can suffer intermediate bankruptcy exits before the target horizon.
- **PROOF:** Maximizing Utility of Consumption Subject to a Constraint on the Probability of Lifetime Ruin (arXiv:1206.6268v1) ([source](http://arxiv.org/abs/1206.6268v1))

### `RISK-063` — parisian_ruin_control (`PRIMARY`)
- **DON'T:** DO NOT assume classical smooth HJB verification or standard comparison principles hold when minimizing discounted exponential Parisian ruin.
- **WHEN:** Controlling surplus under mean-variance-priced risk transfer where ruin occurs if a below-zero excursion outlasts an exponential clock.
- **WHY:** The Hamilton-Jacobi-Bellman equation for discounted exponential Parisian ruin exhibits a discontinuous Hamiltonian, which breaks classical comparison-principle proofs and requires constructing the unique viscosity solution via stochastic Perron's method.
- **PROOF:** Minimizing the Discounted Probability of Exponential Parisian Ruin via Reinsurance (arXiv:2001.08344v2) ([source](http://arxiv.org/abs/2001.08344v2))

### `RISK-064` — adaptive_measurement_kelly (`PRIMARY`)
- **DON'T:** DO NOT lock into the classical static-basis Kelly betting strategy when the bettor can adaptively steer observation settings across sequential trials.
- **WHEN:** Wagering on a sequential stream of quantum spin-1/2 or state-dependent trials where measurement directions are updated from prior outcomes.
- **WHY:** Progressively adjusting measurement directions as information accrues changes the achievable outcome probabilities and raises the portfolio growth rate, causing the true optimal adaptive strategy to diverge from and outperform the classical Kelly strategy.
- **PROOF:** A quantum double-or-nothing game: The Kelly Criterion for Spins (arXiv:2308.01305v1) ([source](http://arxiv.org/abs/2308.01305v1))

### `RISK-065` — kelly_variable_payoff (`PRIMARY`)
- **DON'T:** NEVER plug the constant average payoff of a variable-payoff bet into the classical Kelly formula to size your wager.
- **WHEN:** Sizing repeated positive-edge bets whose return multiple or payoff is stochastic rather than fixed.
- **WHY:** Under variable payoffs, the true growth-optimal Kelly fraction solves an integral equation and is strictly smaller than the classical Kelly fraction for the same constant average payoff, so using the mean payoff systematically overbets and degrades log-wealth growth.
- **PROOF:** Kelly criterion for variable pay-off (arXiv:1411.3615v1) ([source](http://arxiv.org/abs/1411.3615v1))

### `RISK-067` — multi_asset_martingale_hedging (`PRIMARY`)
- **DON'T:** DO NOT apply single-asset Martingale Optimal Transport bounds to contingent payoffs that depend on multiple correlated risk factors.
- **WHEN:** Constructing robust pricing bounds or hedging portfolios from vectorial marginal distributions over multiple underlying asset prices.
- **WHY:** Single-asset MOT ignores cross-asset joint martingale couplings; multi-asset payoffs require solving the infinite-dimensional linear program of Vectorial Martingale Optimal Transport (VMOT) and using its dual optimizer to form valid hedging portfolios.
- **PROOF:** Geometry of vectorial martingale optimal transportations and duality (arXiv:1611.01496v4) ([source](http://arxiv.org/abs/1611.01496v4))

### `RISK-068` — extremal_martingale_correlation (`PRIMARY`)
- **DON'T:** DO NOT assume benign or moderate cross-factor correlation when evaluating worst-case expectations over multiple martingales with fixed marginals.
- **WHEN:** Stress-testing joint multi-asset martingale payoffs against distance-type cost functions under marginal constraints.
- **WHY:** Primal optimizers in Vectorial Martingale Optimal Transport must exhibit an extremal conditional correlation structure across the multiple martingales, meaning average-correlation assumptions systematically understate worst-case joint risk.
- **PROOF:** Geometry of vectorial martingale optimal transportations and duality (arXiv:1611.01496v4) ([source](http://arxiv.org/abs/1611.01496v4))

### `RISK-069` — exploitative_rl_memory (`PRIMARY`)
- **DON'T:** NEVER deploy a memoryless single-hand Nash-equilibrium RL agent when your objective is to maximize expected utility against suboptimal opponents.
- **WHEN:** Playing sequential imperfect-information poker matches against weak or suboptimal in-distribution and out-of-distribution opponents.
- **WHY:** A pure Nash equilibrium policy only guarantees minimax protection rather than maximal exploitation; without cross-hand history reasoning (such as a hierarchical transformer encoder over prior hands) and training against a diverse pool of exploitable opponents, the agent fails to detect and punish opponent leaks.
- **PROOF:** AlphaExploitem: Going Beyond the Nash Equilibrium in Poker by Learning to Exploit Suboptimal Play (arXiv:2605.09150v1) ([source](http://arxiv.org/abs/2605.09150v1))

### `RISK-070` — exploitative_policy_robustness (`PRIMARY`)
- **DON'T:** DO NOT train an exploitative poker agent exclusively on weak opponent pools without verifying zero performance degradation against Nash equilibrium opponents.
- **WHEN:** Modifying RL poker training pipelines to deviate from Nash-equilibrium play in pursuit of opponent exploitation.
- **WHY:** Deviating blindly from Nash equilibrium to chase weak-player leaks risks overfitting to specific opponent errors and sacrificing baseline equilibrium robustness unless the agent maintains performance parity when facing Nash-equilibrium opponents.
- **PROOF:** AlphaExploitem: Going Beyond the Nash Equilibrium in Poker by Learning to Exploit Suboptimal Play (arXiv:2605.09150v1) ([source](http://arxiv.org/abs/2605.09150v1))

### `RISK-086` — sample_size_variance_diagnosis (`PRIMARY`)
- **DON'T:** NEVER diagnose your win-rate standard deviation as a strategic leak or alter your playstyle based on a ~7,000-hand live sample.
- **WHEN:** Tracking live 1/2 NL cash play over roughly 35 four-hour sessions (30–50 hands/hour) and observing seemingly elevated hourly volatility.
- **WHY:** At ~7,000 hands the sample is far too small to approximate a normal distribution, making empirical standard deviation unreliable for separating personal leaks from baseline NL cash variance (~90bb/100 in 6-max, ~80bb/100 in full ring).
- **PROOF:** Live 1/2 NL TAG tracking case (35 four-hour sessions, $34.42/hr win rate, $157.67 SD over ~7,000 hands) dissected against baseline ~80-90bb/100 hand volatility. ([source](https://poker.stackexchange.com/questions/373/optimal-win-rate-standard-deviation))

### `RISK-087` — online_bankroll_custody (`PRIMARY`)
- **DON'T:** NEVER keep your entire poker bankroll parked inside an online poker site wallet when deposits and withdrawals carry zero fees.
- **WHEN:** Managing an online poker bankroll on a platform where you can freely withdraw excess funds and redeposit on demand.
- **WHY:** Holding 100% of your roll on-site exposes your total capital to Poker Black Friday-style regulatory freezes and removes the friction barrier against instant infinite rebuys while tilted, whereas keeping only a fraction online forces a cooling-off pause to redeposit.
- **PROOF:** Poker Black Friday US account freeze precedent paired with Poker.SE bankroll segregation practice restricting on-site balances to a fraction of total roll. ([source](https://poker.stackexchange.com/questions/2832/storing-bankroll-on-poker-sites))

### `RISK-089` — multitabling_bankroll_scaling (`PRIMARY`)
- **DON'T:** NEVER multi-table online cash games using a single-table bankroll (or a thin 20-buy-in roll) without adding at least one extra buy-in per additional simultaneous table.
- **WHEN:** Scaling from one table to multiple simultaneous online NLH tables at the same stake while aiming to keep risk of ruin low.
- **WHY:** Splitting attention across simultaneous tables degrades per-table decision quality, lowering your win rate (EV) while raising variance across concurrent stacks; a 20-buy-in cushion leaves excessive bust risk unless backed by a 25–40 buy-in base plus one buy-in per extra table.
- **PROOF:** PocketFives multi-table bankroll scaling rule (25-40 buy-ins baseline plus 1 buy-in per extra table) contrasted against a 20-buy-in $400 roll at $0.05/$0.10 NLH. ([source](https://poker.stackexchange.com/questions/2639/bank-roll-management-multiple-tables))

### `RISK-090` — session_stop_loss_rule (`PRIMARY`)
- **DON'T:** NEVER enforce a rigid single-buy-in dollar stop-loss or constantly monitor your session profit-and-loss mid-game while your edge and composure remain intact.
- **WHEN:** Playing live cash games (e.g., $2/$3 NL with a $200 buy-in) after losing a big pot due to variance against weaker opponents.
- **WHY:** Watching your up/down dollar total distracts attention from active hand decisions, and quitting solely because you hit -$200 forces you to abandon soft tables or fish opponents who got lucky before you can recover EV—whereas quitting should be gated by mental-state degradation, not a fixed dollar loss.
- **PROOF:** Live $2/$3 AUD casino stop-loss critique ($200 buy-in with rigid -$200 stop-loss after a +$50 peak) demonstrating premature departure from soft lineups and cognitive distraction. ([source](https://poker.stackexchange.com/questions/6050/bankroll-strategy))

### `RISK-091` — cash_table_ratholing (`PRIMARY`)
- **DON'T:** NEVER pocket chips or cash out part of your active cash-game stack mid-session to lock up profits while continuing to play at the table.
- **WHEN:** Playing a live or online No-Limit Hold'em cash game after running your stack well above the table's maximum buy-in (e.g., $1,000 stack at $1/$2 $200 max).
- **WHY:** Removing chips from an active cash-game table ('ratholing' / going south) violates standard cardroom rules designed to keep won money in play, resulting at minimum in forced sit-out penalties or table sanctions.
- **PROOF:** $1/$2 NLH ($200 max buy-in) scenario where attempting to pocket part of a $1,000 stack triggers anti-ratholing cardroom penalties. ([source](https://poker.stackexchange.com/questions/6008/should-i-ever-reduce-cash-out-money-from-my-stack-when-playing-nl-holden-cash))

### `RISK-092` — stack_depth_reloading (`PRIMARY`)
- **DON'T:** NEVER leave your online cash-game stack below the table maximum buy-in without auto-reloading when you hold a post-flop skill edge.
- **WHEN:** Playing online cash games where your stack drops below 100bb/max buy-in and you have an edge over opponents in multi-street post-flop play.
- **WHY:** Playing short-stacked caps the maximum pot size you can win from weaker deep-stacked opponents; conversely, only players uncomfortable with post-flop complexity benefit from staying shorter to simplify trees into shove-or-fold spots.
- **PROOF:** Online auto-reload analysis showing that failing to top off shrinks maximum value extraction with an edge, while PokerTracker removes manual bankroll-tracking friction. ([source](https://poker.stackexchange.com/questions/5633/for-online-play-what-are-the-benefits-of-reloading-your-stack-below-a-certain-li))

### `RISK-093` — discounted_chip_laundering (`PRIMARY`)
- **DON'T:** NEVER buy large-denomination casino chips or gaming tickets at a discount from another player or stranger to cash out at the cage.
- **WHEN:** Approached in a poker room by an acquaintance or stranger offering high-value chips or sports/slot tickets below face value.
- **WHY:** Large casino chips carry embedded RFID tags; if the chip was stolen or tied to tax evasion or money laundering, presenting it at the cage makes you unable to prove legitimate provenance and turns you into a criminal accessory or suspect.
- **PROOF:** Poker-room discounted chip/ticket hustle dissection citing RFID-tracked high-denomination chips and a $100K ticket cash-out scheme exposing the buyer to theft and money-laundering liability. ([source](https://poker.stackexchange.com/questions/9649/if-someone-offers-you-a-large-casino-chip-at-a-discount-should-you-take-them-up))

### `RISK-095` — small_sample_strategy_overfit (`PRIMARY`)
- **DON'T:** NEVER overhaul your core poker strategy in response to a 5-session streak of heaters and downswings.
- **WHEN:** Evaluating whether your game is winning or broken immediately after several volatile sessions (e.g., +$3,781 followed by -$1,840).
- **WHY:** Five live sessions are statistically meaningless noise; making drastic strategic pivots before accumulating at least 100 live sessions or 100,000 online hands causes you to abandon sound lines over normal variance instead of incrementally fixing real leaks.
- **PROOF:** 5-session heater/downswing case (+373, +3781, +852, -760, -1840) countered by the >=100 live sessions / >=100k online hands threshold for evaluating true win rate. ([source](https://poker.stackexchange.com/questions/10927/how-to-recover-from-big-losses-and-stop-chasing))

### `RISK-098` — unproven_winrate_bankroll_sizing (`PRIMARY`)
- **DON'T:** NEVER adopt aggressive 20–40 buy-in cash or 50–100 buy-in tournament bankroll rules when transitioning from soft home games to online pools without a proven online win rate.
- **WHEN:** Moving from casual friend house games into tougher online poker pools as a developing or student player.
- **WHY:** Aggressive buy-in sizing assumes an established winning edge; in tougher online fields where a newcomer is actually losing or high-variance, a thin 20–40 buy-in cushion guarantees rapid bustouts, repeated redeposits, and tilt, whereas a 100–200 cash / 100–1,000 MTT buffer absorbs variance while learning.
- **PROOF:** Undergrad home-game-to-online bankroll transition case ('down down down' online after house-game wins) contrasting 20-40 aggressive vs 100-200 cash / 100-1000 tournament safer sizing. ([source](https://poker.stackexchange.com/questions/10391/how-to-manage-money-in-the-early-stages-of-a-poker-journey))

### `RISK-099` — satellite_structure_blind_entry (`PRIMARY`)
- **DON'T:** NEVER enter multi-step poker satellites blindly without first observing the blind pace and projected post-break average stack depth.
- **WHEN:** Planning a satellite qualification campaign (e.g., toward a major live event like the PCA on a $1,000 budget).
- **WHY:** Blindly buying into hyper-fast or low-entry initial steps traps you in <10BB lottery shove-fests where post-flop skill edge is neutralized, while jumping into overly expensive steps makes you play scared money relative to your bankroll.
- **PROOF:** PokerStars PCA $1,000 satellite campaign dissection warning against entering unmonitored <10BB post-second-break shove-fests vs skill-playable qualifier levels. ([source](https://poker.stackexchange.com/questions/8070/sensible-plan-to-satellite-myself-into-the-pca))

### `RISK-100` — home_game_chip_purchase_ratholing (`PRIMARY`)
- **DON'T:** NEVER buy chips directly from a home-game chip leader when the chip case runs empty unless that cash remains visibly in play on the table.
- **WHEN:** Running out of physical chips in a late-night home cash game and buying chips from a big stack with cash (e.g., €10).
- **WHY:** If the chip leader pockets the €10 cash instead of leaving it on the table as active stack value, €10 of liquidity is silently removed from the game (effective ratholing), causing chips and total cash pot reconciliation to break at cashout.
- **PROOF:** Home-game chip-shortage €10 buy-in incident requiring the chip leader to keep the €10 cash playing on the table so total table chips and cash remain balanced. ([source](https://poker.stackexchange.com/questions/11375/the-poker-chips-in-the-case-are-all-gone-can-i-buy-some-from-my-fellow-player))

### `RISK-101` — preflop_solver_modeling (`PRIMARY`)
- **DON'T:** DO NOT use standard raked-game GTO preflop solutions as your literal baseline when analyzing or playing loose live multiway cash games.
- **WHEN:** Setting up postflop solver baselines for deep-stacked live cash tables (e.g., 300-400bb effective) where players overcall preflop opens.
- **WHY:** Raked-game GTO trees heavily penalize cold-calling and force tight preflop folds, which understates how wide live opponents enter pots; without switching to a wider defense model (such as chipEV/no-rake), downstream multiway equity and c-bet frequencies become severely miscalibrated.
- **PROOF:** GTOWizard ("Why Everyone Punts in Multiway Pots (and How to Fix It)"): Analyzing a $10/$20 7-max 400bb live game with KJcc, the coach switches to a no-rake chipEV solution because raked GTO ranges fold far too tight compared to live cold-calling pools. ([source](https://www.youtube.com/watch?v=KAASuvslFkU))

### `RISK-102` — multiway_oop_cbetting (`PRIMARY`)
- **DON'T:** NEVER fire a large (~80% pot) continuation bet out of position in a multiway pot on a middling connected texture like J93 rainbow.
- **WHEN:** Acting as the preflop aggressor out of position on a J93 rainbow flop facing two or more tight cold-calling ranges.
- **WHY:** Out of position against multiple tight ranges, even AA holds only ~67% equity and checking still puts substantial money into the pot; betting 80% pot bleeds EV with most hands because only overpairs and select bluffs (like KQ) want that sizing, immediately telegraphing a narrow, polarized range to attentive callers.
- **PROOF:** GTOWizard ("Why Everyone Punts in Multiway Pots (and How to Fix It)"): On J93 rainbow after UTG opens 3x (13% range) and HJ/BTN/SB enter, UTG's 80% pot ($200) c-bet loses massive EV across almost the entire range where the solver checks 100%. ([source](https://www.youtube.com/watch?v=KAASuvslFkU))

### `RISK-103` — mtt_bankroll_risk_management (`PRIMARY`)
- **DON'T:** NEVER optimize tournament stake selection solely for raw hourly EV without formally bounding variance and risk of ruin.
- **WHEN:** Allocating a finite bankroll across multi-table tournaments where you hold a positive edge but face high field-size variance.
- **WHY:** Maximizing raw income pushes buy-in sizing too aggressively relative to bankroll depth, guaranteeing that normal downswings force you either out of action or down significantly in stakes—inflicting a far steeper long-term EV loss than playing within variance-bounded limits.
- **PROOF:** GTOWizard ("Maximize Your Winnings: Bankroll Management Tips for MTTs"): Manuel (Fimo) notes that even highly skilled winning players routinely go broke or get forced down stakes—one of the largest EV cuts possible—when pursuing raw earnings without variance calculators like PrimeDope. ([source](https://www.youtube.com/watch?v=oj423z7xB1Q))

### `RISK-104` — mtt_bankroll_risk_management (`PRIMARY`)
- **DON'T:** DO NOT minimize MTT bankroll risk unconditionally by perpetually under-staking yourself or selling off excessive action.
- **WHEN:** Deciding tournament stake levels or staking splits when you already have an edge and a bankroll capable of absorbing calculated variance.
- **WHY:** Risk minimization contradicts earnings optimization: playing far below your variance-adjusted bankroll threshold or giving away too much equity via action sales artificially caps your hourly win rate and wastes the compounding value of your edge.
- **PROOF:** GTOWizard ("Maximize Your Winnings: Bankroll Management Tips for MTTs"): Manuel (Fimo) warns that optimizing purely to minimize risk causes +EV players to play too low or sell too much action, cutting hourly income to an unnecessarily low level. ([source](https://www.youtube.com/watch?v=oj423z7xB1Q))

### `RISK-105` — preflop_positional_defense (`PRIMARY`)
- **DON'T:** DO NOT apply the "loose-passive calling is a fish leak" heuristic to Big Blind preflop defense facing an open raise.
- **WHEN:** Evaluating or constructing your own preflop calling frequency from the Big Blind against an open raise when facing favorable pot odds.
- **WHY:** Unlike open-limping or cold-calling too wide from early and middle positions, the Big Blind closes the action with discounted pot odds; forcing a tight-aggressive-only filter there surrenders profitable equity realization on hands that are mathematically required to call passively.
- **PROOF:** Dan "Jungleman" Cates ("The Blueprint to Exploit Most Poker Players"): While defining loose-passive preflop play as the telltale fish trait, Cates explicitly notes that in the big blind you are supposed to play loose-passive with a wide range of hands. ([source](https://www.youtube.com/watch?v=RuZMlaX4_AQ))

### `RISK-106` — exploitative_fold_discipline (`PRIMARY`)
- **DON'T:** NEVER call down light or hero-call when a confirmed loose-passive ("goldfish") player suddenly raises or bets aggressively.
- **WHEN:** Facing a raise or uncharacteristic postflop bet from a passive recreational opponent who predominantly check-calls and check-folds.
- **WHY:** Loose-passive players overwhelmingly take passive check-call lines with medium-strength hands and lack creative bluffing frequencies; when they break character to raise or lead aggressively, their range is heavily skewed toward strong made hands that crush bluff-catchers.
- **PROOF:** Dan "Jungleman" Cates ("The Blueprint to Exploit Most Poker Players"): On loose-passive players at $1/$2 and $2/$5 live, Cates warns: "almost never if they raise run the hell away. If they bet, be afraid," noting creative aggressive bluffs from them are rare. ([source](https://www.youtube.com/watch?v=RuZMlaX4_AQ))

### `RISK-107` — exploitative_multi_street_bluffing (`PRIMARY`)
- **DON'T:** DO NOT give up passively on the river after firing a delayed turn c-bet against a non-stationary loose-passive player.
- **WHEN:** Holding air after raising preflop, checking through the flop, and getting called on a low turn (e.g., a 2) by a loose-passive opponent who is not a pure calling station.
- **WHY:** Loose-passive players enter pots and peel early streets with weak, bloated ranges ("a steaming pile of crap") that cannot withstand sustained pressure; stopping after a single turn bet lets them realize cheap equity or win with weak high cards instead of folding on the river.
- **PROOF:** Dan "Jungleman" Cates ("The Blueprint to Exploit Most Poker Players"): Cates demonstrates that after raising preflop and checking back the flop vs a loose-passive caller, a 1/3 pot turn delayed c-bet on a 2 followed by a river barrel succeeds on ~90% of rivers. ([source](https://www.youtube.com/watch?v=RuZMlaX4_AQ))

### `RISK-108` — exploitative_multi_street_bluffing (`PRIMARY`)
- **DON'T:** NEVER run a delayed turn c-bet and river bluff sequence against a true calling station or on high broadway river cards like a Queen.
- **WHEN:** Considering a multi-street delayed c-bet bluff on turn and river when the villain never folds weak pairs/ace-high or when a Queen hits the river.
- **WHY:** Stationary calling stations refuse to fold regardless of street pressure, turning bluff barrels into pure chip burn, while high broadway rivers like a Queen directly hit the passive caller's wide preflop and checked-flop range, collapsing your river fold equity.
- **PROOF:** Dan "Jungleman" Cates ("The Blueprint to Exploit Most Poker Players"): Cates explicitly distinguishes calling stations (check 6-high on turn instead of bluffing) and notes river follow-up bluffs perform wildly better on low bricks like a 3 than on a Queen. ([source](https://www.youtube.com/watch?v=RuZMlaX4_AQ))

### `RISK-109` — thin_value_extraction (`PRIMARY`)
- **DON'T:** DO NOT check back medium-strength top/second pairs for pot control on checked-through flops against loose-passive fish.
- **WHEN:** In position (e.g., BTN vs BB) with a hand like QT on a low turn after raising preflop and checking back the flop against a loose-passive opponent.
- **WHY:** Although strong regulars force you to check even hands like Kings for range protection, loose-passive fish arrive with far wider, weaker ranges than theory permits, inflating QT's showdown equity so checking back forfeits two streets of profitable thin value.
- **PROOF:** Dan "Jungleman" Cates ("The Blueprint to Exploit Most Poker Players"): Cates contrasts checking a King vs a strong regular with betting QT on turn and river for paper-thin value against a fish on BTN vs BB after a checked flop. ([source](https://www.youtube.com/watch?v=RuZMlaX4_AQ))

### `RISK-110` — exploitative_preflop_isolation (`PRIMARY`)
- **DON'T:** DO NOT passively over-limp or flat-call behind loose-passive players instead of isolating and 3-betting wide with your stronger hands.
- **WHEN:** Facing an open or limp from a confirmed loose-passive player who enters too many pots and avoids 4-betting or postflop aggression.
- **WHY:** Flatting passively invites other players into cheap multiway pots, shrinking your equity realization and letting the fish see flops cheaply instead of trapping their weak, dominated range in inflated heads-up pots where they over-call and fold later.
- **PROOF:** Dan "Jungleman" Cates ("The Blueprint to Exploit Most Poker Players"): Cates emphasizes isolating and 3-betting wide against loose-passive players so you play more heads-up pots against someone playing far too many hands and rarely fighting back. ([source](https://www.youtube.com/watch?v=RuZMlaX4_AQ))

### `RISK-111` — solver_study_methodology (`PRIMARY`)
- **DON'T:** NEVER stop a solver hand review after checking only whether your single exact combo matched GTO EV in isolation.
- **WHEN:** Reviewing played hands in a GTO solver to evaluate decision quality on turn or river spots where mixed actions show near-zero EV gaps.
- **WHY:** Individual combos frequently mix with negligible EV differences (e.g., shoving vs checking QJs on the river), giving a false "well played" signal while concealing systemic range-level errors across your entire hand matrix.
- **PROOF:** GTOWizard / Uri Peleg ("How to Study Poker Like a Pro With Uri Peleg"): Reviewing QJs on T93r-Th-As ($10/$20 3-bet pot), Peleg shows that checking only QJs hides the fact that the solver leads OESDs ~95% and gutshots 77% on the turn instead of check-raising. ([source](https://www.youtube.com/watch?v=Nf1u7z6FpKo))

### `RISK-112` — spr_draw_construction (`PRIMARY`)
- **DON'T:** DO NOT default to checking open-ended straight draws out of position to check-raise after a checked flop in a shallow-SPR 3-bet or 4-bet pot.
- **WHEN:** Playing OOP as the preflop caller on the turn in a shallow-SPR 3-bet or 4-bet pot after the in-position aggressor checked back the flop.
- **WHY:** At shallow stack-to-pot ratios, draws to the nuts lose implied-odds leverage because too little money remains behind; bloating the pot via check-raise hurts nut draws that prefer a single bet or keeping chips behind, while weaker top-pair draws like AJ take the check-raise slots because top pair suffices at low SPR.
- **PROOF:** GTOWizard / Uri Peleg ("How to Study Poker Like a Pro With Uri Peleg"): On T93r -> turn Th in a 3-bet pot OOP after flop checks through, QJs (OESD) leads almost pure rather than check-raising, whereas a 300bb deep SRP sim actually checks QJs. ([source](https://www.youtube.com/watch?v=Nf1u7z6FpKo))

### `RISK-113` — river_bluff_frequency_budgeting (`PRIMARY`)
- **DON'T:** NEVER bluff every plausible missed straight draw on the river when there are no busted flush draws to absorb your bluff frequency.
- **WHEN:** Reaching a river where all straight draws missed on a rainbow/non-flush-draw flop so your range lacks busted flush draws as natural give-ups.
- **WHY:** Without busted flush draws filling the surrender bucket, your air range is oversaturated with missed straight draws and king-highs; finding a plausible story to bluff every combo massively over-bluffs, forcing you to discard ~75% of air combos instead.
- **PROOF:** GTOWizard / Uri Peleg ("How to Study Poker Like a Pro With Uri Peleg"): On T93r-Th-As where all straight draws brick and no flush draw existed, Peleg shows you must give up ~75% of air/king-high combos (QJ, KJ, KQ, 86, 76) despite each looking tempting. ([source](https://www.youtube.com/watch?v=Nf1u7z6FpKo))

### `RISK-114` — blocker_indifference_vs_humans (`PRIMARY`)
- **DON'T:** DO NOT ignore key value-hand blockers (such as blocking trips) on the river just because a GTO solver outputs suit-indifferent bluff EVs.
- **WHEN:** Selecting river bluff-shove combos on a paired board against human opponents when solver outputs show minimal EV differences between blocker and non-blocker suits.
- **WHY:** A solver achieves suit indifference only by manipulating the defender's exact suit combinations across calls and folds (such as J9o, AJs, and AQo) in the opposite direction; human opponents fail to rebalance suit-by-suit, making trips blockers strictly superior in practice.
- **PROOF:** GTOWizard / Uri Peleg ("How to Study Poker Like a Pro With Uri Peleg"): On T93r-Th-As, solver makes QJ bluff suits indifferent only by precisely splitting calling/folding suits on J9o, AJs, and AQo—an adjustment Peleg notes naive humans will not make. ([source](https://www.youtube.com/watch?v=Nf1u7z6FpKo))

### `RISK-115` — cash_game_selection_and_rake (`PRIMARY`)
- **DON'T:** DO NOT blame bad luck or variance for consistent cash-game losses without auditing the table rake and your skill edge.
- **WHEN:** When you are losing consistently across live or online cash-game sessions over an extended sample.
- **WHY:** Consistent losses rarely stem from bad luck; either the house rake is too large to overcome or your opponents hold a skill edge over you, meaning continuing to play in that lineup locks in negative hourly expectation.
- **PROOF:** Jonathan Little (Poker Coaching, "Cash Game LEAKS & How To FIX Them!") explaining that consistent cash-game losers are almost never simply unlucky, but are facing either unbeatable rake or opponents they lack a substantial edge against. ([source](https://www.youtube.com/watch?v=lYsKx3TGQNQ))

### `RISK-116` — preflop_range_chart_adjustment (`PRIMARY`)
- **DON'T:** DO NOT apply full-ring preflop opening range charts unmodified when seated at a short-handed cash-game table.
- **WHEN:** When playing short-handed cash games while referencing standard full-ring preflop opening range charts.
- **WHY:** Full-ring charts include tight early-position opening ranges designed for two extra seats behind; retaining those early positions distorts your seat-relative frequencies instead of shifting cleanly to the remaining later positions.
- **PROOF:** Jonathan Little (Poker Coaching, "Cash Game LEAKS & How To FIX Them!") instructing players adjusting 200 big blind full-ring range charts for shorter-handed tables to remove the first two spots. ([source](https://www.youtube.com/watch?v=lYsKx3TGQNQ))

### `RISK-121` — draw_heavy_turn_shove_vs_call (`PRIMARY`)
- **DON'T:** DO NOT shove the turn with a strong made hand just to avoid scary river cards when facing a big bet on a draw-heavy board.
- **WHEN:** When facing a large turn bet on a draw-heavy board with a strong hand where flat-calling is the GTO play.
- **WHY:** Shoving to eliminate river anxiety torches EV by forcing out your opponent's bluffs that would fire again on the river and driving away thin value hands that would otherwise value-jam or check-call the river.
- **PROOF:** Phil Galfond ("Why Comfort is Your Biggest Poker Enemy") detailing how players facing a big turn bet on a draw-heavy board shove instead of flat-calling to avoid scary rivers, killing opponent bluffs and thin value. ([source](https://www.youtube.com/watch?v=QmxPBfKWrvU))

### `RISK-122` — weak_top_pair_turn_comfort_bet (`PRIMARY`)
- **DON'T:** DO NOT fire a turn bet with a weak top pair that is not strong enough for value solely to avoid tough decisions on scary rivers.
- **WHEN:** When holding a weak top pair on the turn that should be checked back for pot control and bluff-catching.
- **WHY:** Betting for comfort to shut down future decisions folds out worse hands, gets called by better ones, bloats the pot with a marginal holding, and creates an exploitable turn-betting frequency leak.
- **PROOF:** Phil Galfond ("Why Comfort is Your Biggest Poker Enemy") describing players who bet weak top pair on the turn instead of checking back because they would rather get called and lose than face tough bets on scary rivers. ([source](https://www.youtube.com/watch?v=QmxPBfKWrvU))

### `RISK-123` — flop_raise_for_information_comfort (`PRIMARY`)
- **DON'T:** DO NOT raise flop continuation bets purely to "find out where you're at" or over-protect your hand out of discomfort with later streets.
- **WHEN:** When facing a flop c-bet with a vulnerable or medium-strength hand and feeling anxious about navigating turns and rivers.
- **WHY:** Raising to buy clarity forces weaker hands to fold while isolating you against stronger continuing ranges, and embeds a rigid facing-c-bet pattern that skilled opponents can read and exploit on later streets.
- **PROOF:** Phil Galfond ("Why Comfort is Your Biggest Poker Enemy") identifying raising flops to find out where you're at and protect your hand as a comfort-driven leak that forms strong exploitable tendencies facing flop c-bets. ([source](https://www.youtube.com/watch?v=QmxPBfKWrvU))

### `RISK-125` — marginal_bluff_catcher_read_threshold (`PRIMARY`)
- **DON'T:** DO NOT wait for a "stone cold read" before calling with a near-neutral bluff catcher when you have even 10% confidence they are weaker than normal.
- **WHEN:** When facing a bet with a marginal bluff catcher whose baseline EV between calling and folding is close to neutral.
- **WHY:** Holding out for complete certainty before acting on small reads forfeits an immediate ~10% edge in close spots and starves you of showdown data needed to confirm or refute your hypothesis about that opponent's tendencies.
- **PROOF:** Phil Galfond ("Why Comfort is Your Biggest Poker Enemy") advising that on close bluff-catcher decisions, a 10% confidence read that an opponent is weaker warrants calling both to push the edge and gather data. ([source](https://www.youtube.com/watch?v=QmxPBfKWrvU))

### `RISK-126` — major_gto_deviation_confidence_gate (`PRIMARY`)
- **DON'T:** DO NOT make massive exploitative deviations far off the GTO game tree based on low-confidence (~10%) reads.
- **WHEN:** When considering an extreme non-GTO adjustment—such as folding very strong hands or over-bluffing heavily—against an opponent.
- **WHY:** Unlike close neutral bluff-catchers where a wrong read costs little, huge off-GTO deviations carry severe EV penalties if your early hypothesis is wrong, exposing your stack to massive counter-exploitation.
- **PROOF:** Phil Galfond ("Why Comfort is Your Biggest Poker Enemy") distinguishing close bluff-catchers from big adjustments way off the GTO game tree, which require high confidence before execution. ([source](https://www.youtube.com/watch?v=QmxPBfKWrvU))

### `RISK-128` — short_stack_hu_button_open_vs_limp (`PRIMARY`)
- **DON'T:** DO NOT open-raise a playable medium hand like Q8s from the button at ~20 big blinds heads-up when your opponent can three-bet shove all-in.
- **WHEN:** When playing heads-up ~20 big blinds deep on the button with playable hands like Q8 suited that fare poorly against a 20bb re-shove.
- **WHY:** Raising gives your opponent a profitable 20bb jam spot that forces you to either fold away playable equity or call off as an underdog, whereas limping lets you play in position and cleanly call if they isolate.
- **PROOF:** Jonathan Little analyzing Charlie Carrel vs. Robin Poker at ~20bb deep heads-up ("INSANE READ By Charlie Carrel!!!!!"), explaining why Carrel limps Q8c on the button rather than open-raising and getting shoved on. ([source](https://www.youtube.com/watch?v=UiIsCD60qG4))

### `RISK-129` — short_stack_turn_draw_bet_after_flop_check (`PRIMARY`)
- **DON'T:** DO NOT bet an unimproved high-equity flush draw with an overcard on the turn after checking back a low draw-heavy flop at ~20 big blinds deep.
- **WHEN:** When ~20bb effective on a low draw-heavy board (e.g., 9c-4c-3h-7s) with a hand like Q8c after checking behind on the flop and facing a turn check.
- **WHY:** While betting the flop with two cards to come retains enough equity to happily call off a check-raise all-in, betting the turn with only one card left invites check-raise jams from vulnerable pairs and draws, forcing you to fold substantial equity because you lack pot odds to call.
- **PROOF:** Jonathan Little breaking down Charlie Carrel's turn check-back with Q8c on 9c-4c-3h-7s ("INSANE READ By Charlie Carrel!!!!!"), contrasting profitable flop betting against folding equity to a turn check-raise jam. ([source](https://www.youtube.com/watch?v=UiIsCD60qG4))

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

## Tier B — Behavioral, Cognitive & Social Mechanics (27)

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

### `RISK-085` — tournament_stake_demotion (`PRIMARY`)
- **DON'T:** NEVER refuse to drop down in tournament buy-in stakes when your bankroll falls below your buy-in floor (e.g., staying in $1 MTTs on a $40 roll instead of dropping to $0.50).
- **WHEN:** Playing multi-table tournaments after a downswing shrinks your bankroll below a 60-buy-in threshold for your current stake.
- **WHY:** Ego causes players to view moving down as career regression, leaving them under-rolled so normal tournament variance wipes out the remaining bankroll before a recovery run can materialize.
- **PROOF:** Poker.SE practitioner rule on tournament bankroll ladders (60 buy-ins baseline, 150 buy-ins to step up permanently): keeping a $40 roll in $1 buy-ins instead of dropping to $0.50 leads players to go broke. ([source](https://poker.stackexchange.com/questions/718/what-is-a-proper-starting-bankroll))

### `RISK-088` — bankroll_accounting_leakage (`PRIMARY`)
- **DON'T:** NEVER cash out monthly profits while topping up losses from outside income if you intend to move up in stakes.
- **WHEN:** Operating on a recurring monthly poker budget (e.g., $100/month) rather than maintaining a segregated, self-contained bankroll.
- **WHY:** Constantly pulling winnings out and injecting fresh monthly cash prevents honest cashflow and win-rate auditing, creating a psychological crutch ('it resets next month') that rationalizes negative-EV calls and masks strategic leaks.
- **PROOF:** Monthly-reset $100 poker budget failure analysis showing that unsegregated inflows/outflows conceal negative-EV calls and prevent stake-progression readiness. ([source](https://poker.stackexchange.com/questions/4354/bankroll-management-on-a-monthly-budget))

### `RISK-094` — unbudgeted_rebuy_liquidity (`PRIMARY`)
- **DON'T:** NEVER carry unbudgeted spare cash to a poker venue or tap a home-game line of credit after busting your planned session buy-in.
- **WHEN:** Experiencing a tournament bustout or cash-game loss while frustrated and tempted to chase losses immediately.
- **WHY:** Immediate access to unallocated liquidity (such as extra cash meant for a friend or open home-game credit) bypasses session loss caps and enables impulsive, out-of-bankroll chasing across unfamiliar stakes (e.g., jumping into $1/$2 after busting a tournament).
- **PROOF:** Tilt-chasing postmortem where spare $500 cash after a tournament bustout led to a -$760 loss and a home-game line of credit escalated a session loss to -$1,840. ([source](https://poker.stackexchange.com/questions/10927/how-to-recover-from-big-losses-and-stop-chasing))

### `RISK-096` — microstakes_utility_apathy (`PRIMARY`)
- **DON'T:** DO NOT evaluate betting decisions by the nominal dollar size of microstakes pots once the cash sums begin to feel trivial.
- **WHEN:** Grinding microstakes cash games ($0.01/$0.02 or $0.02/$0.05) after an initial winning stretch makes small dollar profits lose subjective utility.
- **WHY:** Measuring pots in tiny dollar amounts rather than big-blind or chip score units induces boredom and apathy, causing players to play increasingly weak hands and punt away their edge instead of building repeatable habits that transfer to higher stakes.
- **PROOF:** Microstakes utility decay report where a winning $0.01/$0.02 and $0.02/$0.05 player repeatedly lost their roll once small dollar wins triggered loose hand selection. ([source](https://poker.stackexchange.com/questions/6893/decrease-in-utility-playing-in-same-stakes-i-stop-caring-about-the-amount-of-wi))

### `RISK-097` — asymmetric_session_quitting (`PRIMARY`)
- **DON'T:** NEVER cut winning cash-game sessions short to lock in a fixed profit target while staying longer in losing sessions to recoup losses.
- **WHEN:** Deciding when to end a $1/$2 NLHE session based on current session profit or deficit rather than table EV and personal focus.
- **WHY:** Session-level profit targets have zero effect on true hourly expectation and invert optimal game selection—forcing you to leave profitable +EV lineups where you are playing well and remain trapped in -EV games where you are outplayed, tilted, or even cheated.
- **PROOF:** $1/$2 NLHE session-cashout analysis demonstrating that win-locking / loss-chasing systematically lowers long-term hourly win rate by shrinking +EV hours and expanding -EV hours. ([source](https://poker.stackexchange.com/questions/5814/amount-to-cashout-when-building-a-bankroll))

### `RISK-117` — tilt_post_bluff_tightening (`PRIMARY`)
- **DON'T:** DO NOT swear off bluffing or abruptly tighten your range for subsequent hands immediately after getting a bluff called.
- **WHEN:** When you run a bluff that gets looked up and called, triggering frustration or embarrassment at the table.
- **WHY:** Emotional overcorrection into tight, passive tilt stops you from firing profitable bluffs in legitimate later spots, allowing attentive opponents to over-fold against your value bets and pressure your capped checking ranges.
- **PROOF:** Jonathan Little (Poker Coaching, "Mastering The Fundamentals: Mental Game Strategy") warning that getting a bluff called leads players to tilt tight and decide not to bluff anytime in the near future. ([source](https://www.youtube.com/watch?v=e82QW5PEo0g))

### `RISK-118` — opponent_blunder_tilt_control (`PRIMARY`)
- **DON'T:** DO NOT tilt, feel wronged, or alter your strategy when a weak opponent makes an absurdly bad play and outdraws you.
- **WHEN:** When an opponent makes an obvious blunder—such as chasing bad draws or value-betting bottom pair—and wins the pot anyway.
- **WHY:** In raked poker games, if everyone played well the house would rake away all the money, so opponent blunders are your primary profit source; letting their occasional wins trigger aggressive or call-happy tilt destroys your edge against the exact players funding the game.
- **PROOF:** Jonathan Little (Poker Coaching, "Mastering The Fundamentals: Mental Game Strategy") citing an opponent value-betting bottom pair or outdrawing after a blunder, noting you desperately need opponents to make mistakes to beat the house rake. ([source](https://www.youtube.com/watch?v=e82QW5PEo0g))

### `RISK-119` — external_event_tilt_isolation (`PRIMARY`)
- **DON'T:** DO NOT let out-of-control table incidents—such as a dealer misdeal costing you pocket aces—alter your aggression or calling frequency.
- **WHEN:** When non-strategic disruptions occur at the table, such as a misdeal voiding a premium hand or a drink spill.
- **WHY:** Reacting emotionally to events outside your control pushes you into suboptimal over-aggression or call-happy play where you refuse to fold, compounding an unlucky moment into sustained strategic EV losses across future hands.
- **PROOF:** Jonathan Little (Poker Coaching, "Mastering The Fundamentals: Mental Game Strategy") illustrating how a dealer misdealing pocket aces or a cocktail waiter spilling a drink on your head triggers irrational tilt. ([source](https://www.youtube.com/watch?v=e82QW5PEo0g))

### `RISK-120` — river_bluff_jam_comfort_avoidance (`PRIMARY`)
- **DON'T:** NEVER take the comfortable route of checking back on the river with a hand that should bluff-shove merely because the spot feels close.
- **WHEN:** When you reach the river with a clear bluff-shove candidate where checking feels close enough to rationalize avoiding stack risk.
- **WHY:** Choosing emotional comfort over risking your stack surrenders immediate bluff EV and builds a recurring under-bluffing pattern on rivers, which observant opponents exploit by folding far more often to your river shoves.
- **PROOF:** Phil Galfond ("Why Comfort is Your Biggest Poker Enemy") explaining how competent players justify checking instead of bluff-shoving the river out of discomfort rather than outright fear, creating exploitable tendencies. ([source](https://www.youtube.com/watch?v=QmxPBfKWrvU))

### `RISK-124` — range_reading_comfort_projection (`PRIMARY`)
- **DON'T:** DO NOT project your own emotional comfort triggers onto opponents by assuming they avoid the same betting or calling lines you dislike.
- **WHEN:** When narrowing an opponent's range and inferring which hands they are scared, excited, or reluctant to play in a big pot.
- **WHY:** Different players experience discomfort in opposite nodes—such as avoiding river bluffs versus avoiding flatting turns—so projecting your own leaks onto their strategy causes misreads of which hand categories are congruent with their line.
- **PROOF:** Phil Galfond ("Why Comfort is Your Biggest Poker Enemy") cautioning that you cannot simply project and assume everybody is like you when translating self-awareness of discomfort into opponent hand reading. ([source](https://www.youtube.com/watch?v=QmxPBfKWrvU))

### `RISK-127` — showdown_comfort_diagnosis (`PRIMARY`)
- **DON'T:** DO NOT dismiss an opponent's seemingly poorly played showdown hand as mere incompetence without checking if the line felt emotionally comfortable to them.
- **WHEN:** When an opponent shows down a hand at the end of a pot whose betting line appears strategically illogical.
- **WHY:** Treating weird showdowns as random bad play overlooks whether the player chose an easier, low-stress shortcut or an intentional adjustment against you, costing you crucial insight into future spots where their line is incongruent with the hand they represent.
- **PROOF:** Phil Galfond ("Why Comfort is Your Biggest Poker Enemy") instructing players to ask at showdown whether a poorly played hand was a perceived right play, an adjustment to you, or simply an easier, more comfortable line. ([source](https://www.youtube.com/watch?v=QmxPBfKWrvU))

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
