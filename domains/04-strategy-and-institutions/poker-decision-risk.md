# Poker, Betting & Tail Risk (`83` walls · `39` code-provable [47.0%] · `44` informal-only · `18` Diamond S3)

> Tilt, Martingale ruin, reverse implied odds, non-ergodicity & resulting  
> Pillar: [Strategy, Game Theory & Institutions](README.md) · [Epistemic Audit](../../EPISTEMIC_AUDIT.md) · [Root](../../README.md)

## Tier S — Hard Laws, Proofs, Filings, Recalls, Exploits & Precedents (23)

### `RISK-066` — strict_local_martingale_bsde (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:monte_carlo_quant`)
- **DON'T:** NEVER assume uniqueness of BSDE pricing or quasi-linear PDE viscosity solutions when the driving local martingale lacks a Lyapunov function.
- **WHEN:** Solving BSDEs with integrable terminal conditions and bounded-z-growth generators driven by a strict local martingale.
- **WHY:** Without a Lyapunov function ensuring a true martingale, the BSDE admits at least two Lp-integrable (0<p<1) solutions—a class D solution and a strictly dominating non-class-D solution—which generate distinct viscosity solutions to the associated quasi-linear PDE.
- **PROOF:** On backward stochastic differential equations and strict local martingales (arXiv:1105.2973v4) ([source](http://arxiv.org/abs/1105.2973v4))

### `RISK-130` — non_ergodic_wealth_dynamics (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:monte_carlo_quant`)
- **DON'T:** NEVER accept a repeated proportional-wealth wager solely because its single-period arithmetic expected value is positive
- **WHEN:** Evaluating sequential bets, compounding portfolios, or survival paths where payoffs multiply current wealth rather than adding fixed dollar amounts
- **WHY:** Multiplicative wealth dynamics are non-ergodic: the ensemble mean is propped up by an exponentially vanishing subset of lucky histories while the median individual trajectory decays at the geometric mean toward ruin despite positive arithmetic EV.
- **PROOF:** Peters (2019, Nature Physics 15:1216-1221) and MacKinlay's analysis of Peters' fair coin game (+50% heads / -40% tails): ensemble expected wealth compounds at 1.05x/round to 130*W0 after 100 rounds, whereas the geometric time-average multiplier is sqrt(1.5*0.6)=0.9487/round, leaving the median player with 0.9^50*W0 (~0.5% of initial stake). ([source](https://danmackinlay.name/notebook/ergodicity_economics.html))

### `RISK-131` — kelly_overbetting_ruin (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:monte_carlo_quant`)
- **DON'T:** NEVER size proportional wagers or portfolio leverage at or above twice the Kelly optimal fraction even with a verified positive edge
- **WHEN:** Scaling bet fractions or portfolio leverage on positive-expectation edges in an attempt to accelerate wealth accumulation
- **WHY:** Expected log-wealth growth is a concave parabola peaking at 1x Kelly (f*); at exactly 2*f* excess compound growth collapses to zero while volatility doubles, and beyond 2*f* long-term growth turns strictly negative, causing asymptotic ruin despite positive EV per bet.
- **PROOF:** MacLean, Thorp & Ziemba (2010, Appendix & Table 3): in continuous time g_p = r0 + (E_M - r0)Y - 0.5*sigma_M^2*Y^2 drops to g_0 = r0 at double Kelly Y = 2*f*; in discrete 2% blackjack edge (p=0.51, q=0.49), 2.0x Kelly produces 0.00 relative growth rate and drops P[doubling before halving] to 0.50. ([source](https://www.stat.berkeley.edu/~aldous/157/Papers/Good_Bad_Kelly.pdf))

### `RISK-135` — utility_criterion_mismatch (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:python_math_sim`)
- **DON'T:** NEVER assume maximizing asymptotic almost-sure wealth growth (Kelly) maximizes expected utility for non-logarithmic terminal objectives
- **WHEN:** Optimizing bet sizing for risk-neutral agents, convex tournament payouts, or finite-horizon mandates with linear wealth utility
- **WHY:** Even though Kelly wealth exceeds essentially different strategies with probability approaching 1 as N grows, expected terminal wealth E[X_N] is dominated by exponentially rare extreme-win paths that log-utility deliberately trades away to avoid ruin.
- **PROOF:** MacLean, Thorp & Ziemba (2010, "Some Observations", citing Samuelson 1971 and Thorp 1971/2006): for linear utility u(x)=x on Bernoulli trials with 1/2 < p < 1, betting f=1 maximizes EU(x) for any N, whereas E[log X_N] is maximized at f = 2p - 1 < 1, disproving that asymptotic almost-sure dominance implies expected-utility optimality. ([source](https://www.stat.berkeley.edu/~aldous/157/Papers/Good_Bad_Kelly.pdf))

### `RISK-071` — skill_contest_constitutional_safe_harbor (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT rely on a "game of skill" constitutional defense for real-money contests unless prizes are predetermined and fixed by a neutral operator.
- **WHEN:** When structuring or defending skill-influenced wagering formats (such as fantasy sports or tournament pools) against state constitutional gambling bans like NY Const. art. I, § 9.
- **WHY:** Under the White v. Cuomo demarcation, participant skill alone does not exempt a contest from constitutional gambling prohibitions if the operator acts as an interested counterparty rather than a neutral operator or pays variable, non-predetermined prizes.
- **PROOF:** Jennifer White v. Andrew Cuomo (New York Court of Appeals, 2022-03-22): The court held NY Const. art. I, § 9's gambling ban did not cover Article 14 Interactive Fantasy Sports specifically because contestants exercise substantial skill influence over outcomes and receive predetermined fixed prizes from a neutral operator. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `RISK-072` — venue_rake_double_clawback (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER collect a percentage rake from poker or card-game winners as a venue proprietor in jurisdictions with statutory loser-recovery clawbacks.
- **WHEN:** When hosting or profiting from unlicensed poker, drawpoker, or card games in jurisdictions with double-damages gaming statutes (e.g., Laws of Oregon 1876 / O.C.L.A. §§ 23-928, 64-102).
- **WHY:** Collecting a percentage of winners' pots establishes that the game was played for the proprietor's benefit, exposing the venue owner—alongside the dealer and winning players—to statutory civil liability for double (2x) every losing player's total losses across all sessions.
- **PROOF:** Lairmore v. Drake and Borough (Oregon Supreme Court, 1948-12-09): Tiny's Cafe proprietors who took a percentage of card-game winnings faced 38 causes of action under Oregon O.C.L.A. § 64-102 for twice the plaintiff's losses, and the Oregon Supreme Court reversed a directed verdict for defendants. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `RISK-076` — cardroom_shill_tax_deduction_trap (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER fund cardroom shills by absorbing their losses and splitting their winnings assuming net shill losses are deductible business expenses under 26 U.S.C. § 162(a).
- **WHEN:** When a locally legal poker or card club derives revenue from table rentals and food while employing house shills to start or sustain games.
- **WHY:** Even though shills keep tables active for table-rental revenue and must vacate seats for paying patrons, funding their chips, absorbing their losses, and splitting their wins exposes the club to IRS reclassification under 26 U.S.C. § 165(d), capping wagering loss deductions strictly at wagering gains rather than offsetting ordinary rental income.
- **PROOF:** Irving Nitzberg and Sid Miller v. Commissioner of Internal Revenue, 580 F.2d 357 (9th Cir. 1978): Operators of the locally legal Avalon Club (lo-ball draw poker and pan) funded shills with chips, absorbed losses, and split winnings, prompting IRS litigation to reclassify the net losses from § 162(a) business expenses to § 165(d) wagering losses deductible only to the extent of gains. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `RISK-082` — poker_loser_statutory_clawback (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT run or win cash poker sessions at or above low statutory thresholds ($10 per sitting) assuming settled losses are immune from loser lawsuits.
- **WHEN:** When operating a poker room or winning pots where state statutes grant losers recovery above a low threshold (e.g., $10 at any time or sitting under Illinois Criminal Code § 132).
- **WHY:** Losers who pay $10 or more from a single sitting can sue in general assumpsit ("money had and received") without even pleading the gambling statute specifically, overcoming technical pleading objections and indirect-recipient variance defenses to claw back full losses.
- **PROOF:** Zeller v. White (Appellate Court of Illinois, 1903-01-27): Saloon-upstairs poker operator Jacob Zeller suffered an $870 judgment under Illinois Criminal Code § 132 ($10 loss threshold) via general assumpsit pleading, with the appellate court rejecting his failure-to-cite-statute and indirect-loss variance objections. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `RISK-138` — auction_information_disclosure (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER assume releasing accurate public valuation information raises auction prices across all bidder sophistication regimes
- **WHEN:** Disclosing independent appraisals, reserve surveys, or audit reports prior to sealed-bid or open-outcry common-value auctions
- **WHY:** Standard Milgrom-Weber linkage theory assumes equilibrium bid shading; when bidders still suffer from the winner's curse, accurate public signals compress valuation dispersion and shrink the extreme optimistic errors that previously inflated winning bids, reducing seller proceeds.
- **PROOF:** Kagel & Levin (1986, American Economic Review 76(5):894-920; Encyclopedia summary): public information correlated with true common value raises seller revenue in first-price sealed-bid and English auctions for experienced bidders without a winner's curse, but contrary to standard theory lowers seller revenue when less experienced bidders still suffer the curse. ([source](https://www.asc.ohio-state.edu/kagel.4/Encyclopedia_SS.pdf))

### `RISK-139` — nfl_draft_surplus_pricing (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER price NFL draft-pick trades using steep legacy trade charts that assume near-certain scout discrimination
- **WHEN:** When a front office cites Jimmy Johnson-style exponential trade charts to justify trading up in Round 1 for a targeted prospect
- **WHY:** Scouts exhibit extreme forecasting overconfidence: because actual discrimination between adjacent picks at a position is 52%, steep exponential trade curves grossly overprice early picks relative to marginal talent separation.
- **PROOF:** Massey & Thaler (Management Science 59(7), July 2013) proved across NFL drafts that adjacent same-position pick accuracy is only 52% (barely a coin flip), yet teams priced trades to within 1/50th of #1 pick deviation from the Jimmy Johnson Chart by 2008, valuing pick #32 at ~25% of #1 despite flat performance slopes. ([source](https://faculty.wharton.upenn.edu/wp-content/uploads/2013/08/massey---thaler---losers-curse---management-science-july-2013.pdf))

### `RISK-141` — nfl_rookie_cap_arbitrage (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER ignore the rookie-wage cliff after Pick 32 when calculating surplus value on early first-round selections
- **WHEN:** When comparing the expected on-field surplus of a top-10 pick against a late-Round-1 or Pick-33+ second-round asset
- **WHY:** Fixed rookie-cap guarantees compress top-pick upside while creating massive downside dead-cap exposure on busts; Pick #32/#33 captures nearly identical starter probability at a fraction of the salary-cap hit.
- **PROOF:** Massey & Thaler (Management Science, July 2013) demonstrated that rookie compensation drops sharply after Pick #32 without any matching cliff in on-field performance, leaving the #1 overall pick with lower expected surplus (~1.0 baseline) and higher downside variance than late-Round-1/early-Round-2 picks (~1.2x surplus peak). ([source](https://faculty.wharton.upenn.edu/wp-content/uploads/2013/08/massey---thaler---losers-curse---management-science-july-2013.pdf))

### `RISK-132` — fractional_kelly_sizing (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:monte_carlo_quant`)
- **DON'T:** DO NOT deploy full 1.0x Kelly sizing when intermediate 33% to 50% bankroll drawdowns would trigger margin calls, investor redemptions, or tilt
- **WHEN:** Selecting bankroll fractions for long-term compounding under real-world liquidity, margin, or drawdown survival constraints
- **WHY:** Because log-growth is flat near its peak while variance scales quadratically with bet fraction, full Kelly suffers severe path drawdowns (50% odds of halving at some point), whereas halving the bet sacrifices only 25% of growth while cutting halving-before-doubling risk by two-thirds.
- **PROOF:** Thorp (2006, Handbook of Asset and Liability Management Ch. 9, Eq. 3.2 & 7.10-7.11): in continuous approximation, full Kelly f* has P[ever reduced to fraction x] = x and P[halving before doubling] = 1/3 (33.3%), whereas half-Kelly (0.5*f*) preserves 75% of optimal growth g_inf while raising P[doubling before halving] to 8/9 (88.9%). ([source](https://gwern.net/doc/statistics/decision/2006-thorp.pdf))

### `RISK-134` — statistical_dominance_horizon (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:monte_carlo_quant`)
- **DON'T:** DO NOT expect a higher-growth Kelly strategy to statistically dominate a neighboring or lower-volatility strategy within short sample sizes
- **WHEN:** Evaluating competing wagering fractions, trading models, or active managers with modest edge differences or unequal return volatility over multi-year windows
- **WHY:** Growth-rate separation scales linearly with n while stochastic noise scales as sqrt(n), and higher volatility or independent trial paths (adding a sqrt(R) penalty) expand the variance denominator so that true dominance can take over a century to materialize.
- **PROOF:** MacLean, Thorp & Ziemba (2010, "Some Observations") and Thorp (2006): for mu_alpha=20%, mu_beta=10% with sigma_alpha=sigma_beta=10%, alpha beats beta at 95% confidence in 5 years, but raising sigma_alpha to 20% stretches 95% dominance to 157 years; in coin tossing (1.0% vs 1.1% edge), 84% dominance requires 2 million trials. ([source](https://www.stat.berkeley.edu/~aldous/157/Papers/Good_Bad_Kelly.pdf))

### `RISK-136` — common_value_auctions (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:python_math_sim`)
- **DON'T:** NEVER bid your unbiased point estimate of intrinsic value in a common-value auction without shading downward for the number of active rivals
- **WHEN:** Bidding in M&A auctions, mineral/oil leases, spectrum sales, or syndicated assets where true value is identical across bidders but estimated with noise
- **WHY:** Even with unbiased individual estimates, winning is conditional evidence that your error was the highest (most optimistic) in the pool; moreover, curse-avoidance learning is fragile and context-locked, failing to scale when rival count increases or auction rules shift from open-outcry to sealed-bid.
- **PROOF:** Capen, Clapp & Campbell (1971, J. Petroleum Tech. 23:641-653) on Gulf of Mexico OCS oil leases; Kagel & Levin (1986 AER; 2002): experienced industry executives suffer the winner's curse to the same extent as students, bidders who adapt at N=4 rivals fail again when N rises to 7, and English open-outcry learning does not transfer to sealed-bid auctions. ([source](https://www.asc.ohio-state.edu/kagel.4/Encyclopedia_SS.pdf))

### `RISK-133` — multiplicative_symmetry_trap (`SCAR-S2` · `CRAFT` · `CODE-PROVABLE:python_math_sim`)
- **DON'T:** NEVER treat an equal count of wins and losses or a positive unweighted per-trade return average as breakeven under proportional sizing
- **WHEN:** Auditing fixed-fraction betting records, constant-leverage strategies, or unweighted per-trade return logs where stake scales with capital
- **WHY:** Each win expands the capital base exposed to the next loss while each loss shrinks the base for the next win, compounding a symmetric (1+f)(1-f) = 1-f^2 drag; meanwhile unweighted trade averaging ignores stake size and overstates arithmetic growth by 2x.
- **PROOF:** MacLean, Thorp & Ziemba (2010, "The Bad Properties"): for n wins and n losses on even-money coin tosses with fixed fraction f, final wealth shrinks strictly to W_{2n} = W_0*(1 - f^2)^n, and unweighted average return converges to half the true arithmetic rate of return (citing Ethier & Tavare 1983; Griffin 1985). ([source](https://www.stat.berkeley.edu/~aldous/157/Papers/Good_Bad_Kelly.pdf))

### `RISK-073` — gambling_credit_draft_unenforceability (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT cash commercial drafts or partnership checks to supply gambling cash or chips expecting judicial collection upon dishonor.
- **WHEN:** When a gaming-house manager or creditor advances money or chips against checks or drafts (even partnership-drawn drafts payable to "Cash") used for gambling.
- **WHY:** Courts classify advancing money or chips for gambling purposes as a transaction contra bonos mores (against good morals), voiding enforceability of the negotiable drafts and barring recovery against both the individual bettor and the commercial partnership.
- **PROOF:** West v. Loe Pipe Yard (Louisiana Court of Appeal, 1960-12-19): Famous Corner gambling-house assistant manager W. T. West cashed nine Loe Pipe Yard partnership drafts totaling $5,000 payable to "Cash" for Bert Loe's gambling chips/funds and had his recovery suit dismissed as contra bonos mores. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `RISK-075` — liquor_license_social_pool_exception (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT allow non-social walk-ins, commercial entities, or professional gamblers to join sports pools kept visibly on liquor-licensed premises.
- **WHEN:** When maintaining a sports bracket or pool grid on premises governed by state liquor-gambling bans (e.g., Colorado C.R.S. §§ 12-47-901(5), 18-10-102(2)(d)).
- **WHY:** Permitting visiting inspectors or unvetted patrons to enter a visible bar pool immediately triggers license-suspension enforcement unless all three statutory exclusion prongs are met: incidental to a bona fide social relationship, natural-person-only participation, and zero direct or indirect professional gambling.
- **PROOF:** Leichliter v. State Liquor Licensing Authority (Colorado Court of Appeals, 2000-01-20): Allowing visiting Liquor Authority investigators to join a back-bar NCAA basketball pool grid triggered a liquor-license suspension order under C.R.S. § 12-47-901(5), which was overturned only because the pool satisfied the § 18-10-102(2)(d) bona fide social relationship exception. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `RISK-077` — amusement_video_poker_liquor_ban (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT deploy "no-payout" video poker or blackjack machines on liquor-licensed premises assuming zero-payout programming bypasses gaming-device bans.
- **WHEN:** When placing video card or dice machines (video poker, blackjack, hi-low) in alcohol-licensed establishments under regulations like N.J.A.C. 13:2-23.7.
- **WHY:** Liquor regulators prohibit video poker machines even when programmed to pay out nothing of value because minimal coordinative-skill requirements invite side-betting between players and observers, and machines can be reprogrammed after placement to award payouts.
- **PROOF:** Rosenkranz v. Vassallo (N.J. Super. Ct. App. Div., 1984-01-25): New Jersey ABC Bulletin No. 2430, Item 3 barred video poker, blackjack, dice, and hi-low machines from liquor-licensed premises under N.J.A.C. 13:2-23.7 regardless of non-payout programming due to observer side-betting susceptibility and post-placement reprogrammability. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `RISK-078` — interstate_odds_line_search_probable_cause (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER purchase, resell, or exchange out-of-state "line" or "odds" information while taking bets on out-of-state sporting events.
- **WHEN:** When operating a bookmaking setup with repeat bettors wagering on out-of-state events or downstream bookies buying odds feeds.
- **WHY:** Repeat bettors wagering on out-of-state events combined with downstream bookies buying out-of-state "line" or "odds" data furnish sufficient informant corroboration for federal/state agents to establish probable cause, raid the premises, seize betting paraphernalia, and secure bookmaking convictions.
- **PROOF:** State v. Harrison (Court of Appeals of Washington, 1971-06-14): Sworn informant reports of 1–1.5 years of bets on out-of-state horse races plus purchases of out-of-state "line" or "odds" information established probable cause for a Seattle apartment search warrant, paraphernalia seizure, and bookmaking convictions for Harrison and Winkler. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `RISK-083` — private_home_basement_game_liability (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT host basement card or dice games in a private home with casual acquaintances or outside dealers assuming residential privacy grants immunity.
- **WHEN:** When equipping a private residence with card or dice tables and inviting casual acquaintances or prospective dealers to play even modest stakes ($22).
- **WHY:** Residential privacy does not bar criminal liability: a single undercover guest asking to shoot dice in a private basement establishes multi-count "common gambler" and "possession of gambling devices" convictions for the host and gambling convictions for participating and watching players.
- **PROOF:** State v. Coleman, 1 Wn. App. 315, 461 P.2d 351 (Wash. Ct. App. 1969): After hosting a $22 craps game in his private basement for an undercover officer recruited as a construction worker/prospective dealer, Coleman was convicted of 4 counts of being a common gambler (RCW 9.47.010) and 3 counts of possessing gambling devices (RCW 9.47.030), while guests Priest and Goree were convicted of gambling. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `RISK-137` — competitive_overbidding_bias (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT rely on quantitative valuation training or explicit Nash equilibrium formulas to prevent overbidding when humans compete against live human rivals
- **WHEN:** Running competitive M&A bidding, procurement, or trading contests where human decision-makers know they are bidding directly against human opponents
- **WHY:** Humans assign intrinsic social utility to beating human opponents ("value of victory") rather than automated rivals, treating the optimal Risk Neutral Nash Equilibrium bid as a psychological floor and systematically skewing bids upward into negative-expectation territory even when cognitively capable of solving the equilibrium.
- **PROOF:** van den Bos, Maskin, Cohen, Montague & McClure (2008, Judgment and Decision Making 3(7):483-492): even after explicit RNNE instruction and competence testing in Exp. 2, human-vs-human median overbid factor remained kappa=0.25 (vs 0 optimal), whereas facing computer opponents matching Exp. 2's bid distribution in Exp. 3 dropped kappa to 0.102 (p=0.003) and yielded net profits (p<0.001). ([source](https://pmc.ncbi.nlm.nih.gov/articles/PMC2841440/))

### `RISK-140` — nfl_draft_surplus_pricing (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT trade two Round-1/Day-2 picks for one higher first-round pick expecting elite-tier upside to offset lost starter volume
- **WHEN:** When evaluating a 2-for-1 draft-day package whose Chart totals are within 90%-100% of a higher first-round pick
- **WHY:** Because two picks double roster shots in a noisy evaluation regime, trading up sacrifices ~5.4 starter-seasons per deal with no statistically reliable gain in Pro Bowl hits, directly costing ~1.5 wins per SD of negative trade surplus.
- **PROOF:** Massey & Thaler (Management Science, 2013) analyzed 8,526 potential 2-for-1 trades across 1991-2004 NFL drafts and found trading down gained +5.4 starts/season (positive in 31/32 first-round slots, 74% win rate) with zero Pro Bowl loss; in 1997-2008 (n=393 team-seasons), +1 SD in net trade surplus added ~1.5 wins/year (p<.05). ([source](https://faculty.wharton.upenn.edu/wp-content/uploads/2013/08/massey---thaler---losers-curse---management-science-july-2013.pdf))

### `RISK-144` — nfl_salary_cap_restructuring (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER layer repeated base-salary-to-bonus restructures and void years onto a 100%-guaranteed veteran contract
- **WHEN:** When a team restructures a fully guaranteed deal's annual base salary down to ~$1.3M and appends void years to clear current-year cap space
- **WHY:** Restructuring never erases cash obligations; it accelerates future unamortized bonus proration upon release, creating negative cap-savings lock-in where cutting an injured or underperforming player costs tens of millions more cap space than keeping him.
- **PROOF:** CapMechanics (Dec 26, 2026) and Fox Sports showed Cleveland's 5-year $230M fully guaranteed Deshaun Watson deal (2022, +3 1st-round picks; only 19 games played, 9-10 record) converted salaries into $125.87M remaining prorated bonuses across 4 void years (2027-2030), triggering $127.17M dead cap (-$86.21M cap savings) on a pre-June-1 2026 cut and $36.01M (2027) / $51.54M (2028) post-expiry cap hits. ([source](https://www.capmechanics.com/nfl/player/deshaun-watson))

## Tier A — Empirical Failure Modes & Postmortems (53)

### `RISK-063` — parisian_ruin_control (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:python_math_sim`)
- **DON'T:** DO NOT assume classical smooth HJB verification or standard comparison principles hold when minimizing discounted exponential Parisian ruin.
- **WHEN:** Controlling surplus under mean-variance-priced risk transfer where ruin occurs if a below-zero excursion outlasts an exponential clock.
- **WHY:** The Hamilton-Jacobi-Bellman equation for discounted exponential Parisian ruin exhibits a discontinuous Hamiltonian, which breaks classical comparison-principle proofs and requires constructing the unique viscosity solution via stochastic Perron's method.
- **PROOF:** Minimizing the Discounted Probability of Exponential Parisian Ruin via Reinsurance (arXiv:2001.08344v2) ([source](http://arxiv.org/abs/2001.08344v2))

### `RISK-064` — adaptive_measurement_kelly (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:python_math_sim`)
- **DON'T:** DO NOT lock into the classical static-basis Kelly betting strategy when the bettor can adaptively steer observation settings across sequential trials.
- **WHEN:** Wagering on a sequential stream of quantum spin-1/2 or state-dependent trials where measurement directions are updated from prior outcomes.
- **WHY:** Progressively adjusting measurement directions as information accrues changes the achievable outcome probabilities and raises the portfolio growth rate, causing the true optimal adaptive strategy to diverge from and outperform the classical Kelly strategy.
- **PROOF:** A quantum double-or-nothing game: The Kelly Criterion for Spins (arXiv:2308.01305v1) ([source](http://arxiv.org/abs/2308.01305v1))

### `RISK-065` — kelly_variable_payoff (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:monte_carlo_quant`)
- **DON'T:** NEVER plug the constant average payoff of a variable-payoff bet into the classical Kelly formula to size your wager.
- **WHEN:** Sizing repeated positive-edge bets whose return multiple or payoff is stochastic rather than fixed.
- **WHY:** Under variable payoffs, the true growth-optimal Kelly fraction solves an integral equation and is strictly smaller than the classical Kelly fraction for the same constant average payoff, so using the mean payoff systematically overbets and degrades log-wealth growth.
- **PROOF:** Kelly criterion for variable pay-off (arXiv:1411.3615v1) ([source](http://arxiv.org/abs/1411.3615v1))

### `RISK-126` — major_gto_deviation_confidence_gate (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:python_math_sim`)
- **DON'T:** DO NOT make massive exploitative deviations far off the GTO game tree based on low-confidence (~10%) reads.
- **WHEN:** When considering an extreme non-GTO adjustment—such as folding very strong hands or over-bluffing heavily—against an opponent.
- **WHY:** Unlike close neutral bluff-catchers where a wrong read costs little, huge off-GTO deviations carry severe EV penalties if your early hypothesis is wrong, exposing your stack to massive counter-exploitation.
- **PROOF:** Phil Galfond ("Why Comfort is Your Biggest Poker Enemy") distinguishing close bluff-catchers from big adjustments way off the GTO game tree, which require high confidence before execution. ([source](https://www.youtube.com/watch?v=QmxPBfKWrvU))

### `RISK-049` — tournament_allin_sidepot_equity_dilution (`DIAMOND-S3` · `CRAFT` · `CODE-PROVABLE:monte_carlo_quant`)
- **DON'T:** NEVER bet or semi-bluff to fold out live third-party callers in a dry side pot when a short stack is already all-in in a tournament
- **WHEN:** Competing in a multi-way tournament pot where one player is already all-in and you hold a draw or marginal hand against remaining active players
- **WHY:** Forcing active opponents out of a side pot removes independent live outs that could beat the all-in hand, increasing the short stack's equity to scoop the main pot and survive (e.g., raising survival from ~14% multi-way toward 23%+ heads-up) instead of checking down to maximize elimination probability.
- **PROOF:** Poker.SE equity calculation on Kd 7d 2c with Td9d vs all-in SB (8s8c) and a TAG third player (18% range): 3-way equities are 43%/23%/34%, whereas adding two random hands drops the all-in's survival equity from 23% to 14%, showing that folding out the 34%-equity third player helps the all-in player survive. ([source](https://poker.stackexchange.com/questions/4200/bluffing-when-somebody-is-all-in))

### `RISK-112` — spr_draw_construction (`DIAMOND-S3` · `CRAFT` · `CODE-PROVABLE:monte_carlo_quant`)
- **DON'T:** DO NOT default to checking open-ended straight draws out of position to check-raise after a checked flop in a shallow-SPR 3-bet or 4-bet pot.
- **WHEN:** Playing OOP as the preflop caller on the turn in a shallow-SPR 3-bet or 4-bet pot after the in-position aggressor checked back the flop.
- **WHY:** At shallow stack-to-pot ratios, draws to the nuts lose implied-odds leverage because too little money remains behind; bloating the pot via check-raise hurts nut draws that prefer a single bet or keeping chips behind, while weaker top-pair draws like AJ take the check-raise slots because top pair suffices at low SPR.
- **PROOF:** GTOWizard / Uri Peleg ("How to Study Poker Like a Pro With Uri Peleg"): On T93r -> turn Th in a 3-bet pot OOP after flop checks through, QJs (OESD) leads almost pure rather than check-raising, whereas a 300bb deep SRP sim actually checks QJs. ([source](https://www.youtube.com/watch?v=Nf1u7z6FpKo))

### `RISK-125` — marginal_bluff_catcher_read_threshold (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT wait for a "stone cold read" before calling with a near-neutral bluff catcher when you have even 10% confidence they are weaker than normal.
- **WHEN:** When facing a bet with a marginal bluff catcher whose baseline EV between calling and folding is close to neutral.
- **WHY:** Holding out for complete certainty before acting on small reads forfeits an immediate ~10% edge in close spots and starves you of showdown data needed to confirm or refute your hypothesis about that opponent's tendencies.
- **PROOF:** Phil Galfond ("Why Comfort is Your Biggest Poker Enemy") advising that on close bluff-catcher decisions, a 10% confidence read that an opponent is weaker warrants calling both to push the edge and gather data. ([source](https://www.youtube.com/watch?v=QmxPBfKWrvU))

### `RISK-050` — mtt_chipleader_icm_stack_preservation (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:monte_carlo_quant`)
- **DON'T:** DO NOT clash in stack-threatening pots as a tournament chip leader against any opponent holding over half your chip stack without near-certain equity
- **WHEN:** Holding the No-Limit tournament chip lead against another big stack exceeding 50% of your total chips
- **WHY:** Risking over half your stack in a marginal or coin-flip confrontation with another big stack forfeits your asymmetric chip-lead pressure over the rest of the field in a single variance event.
- **PROOF:** MTT 30-40 player chip-leader guidance specifies avoiding big confrontations against opponents holding more than 50% of your stack in No-Limit unless heavily favored, while also warning not to stay passive indefinitely at a wild table lest a lucky big stack overtakes the lead. ([source](https://poker.stackexchange.com/questions/1232/what-is-the-best-strategy-once-you-are-chip-leader-in-a-tournament))

### `RISK-057` — bet_sizing_equilibrium (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:python_math_sim`)
- **DON'T:** DO NOT reuse unrestricted or fixed-limit continuous poker Nash equilibrium profiles in games with bounded variable bet sizes.
- **WHEN:** Computing bluffing, balancing, and calling frequencies in imperfect-information poker with variable but capped bet sizes.
- **WHY:** Both the bettor's and caller's Nash equilibrium strategy profiles depend directly on the bet-size limits and only converge to other continuous poker variants as those limits approach extreme values, so mismatched limits miscalibrate bluff-to-value and calling thresholds.
- **PROOF:** Limit Continuous Poker: A Variant of Continuous Poker with Limited Bet Sizes (arXiv:2606.01390v1) ([source](http://arxiv.org/abs/2606.01390v1))

### `RISK-058` — abstraction_exploitability (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:python_math_sim`)
- **DON'T:** NEVER assume a poker bot trained by solving an abstracted game tree is a close Nash equilibrium approximation in full no-limit hold'em.
- **WHEN:** Deploying or benchmarking heads-up no-limit Texas hold'em bots built via game-tree state or action abstraction.
- **WHY:** Game abstraction collapses strategically distinct hands and bet sizes into coarse buckets, and Local Best Response measurements show that existing abstraction-based poker programs remain remarkably poor Nash equilibrium approximations with large exploitable weaknesses.
- **PROOF:** Equilibrium Approximation Quality of Current No-Limit Poker Bots (arXiv:1612.07547v2) ([source](http://arxiv.org/abs/1612.07547v2))

### `RISK-059` — exploitability_auditing (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:python_math_sim`)
- **DON'T:** DO NOT skip exploitability auditing of large imperfect-information poker bots merely because exact best-response computation is intractable.
- **WHEN:** Evaluating strategic soundness in large games like heads-up no-limit Texas hold'em where full best-response traversal is computationally infeasible.
- **WHY:** Without a computationally cheap Local Best Response lower bound on the best-response value, severe equilibrium approximation errors remain invisible in head-to-head self-play or tournament matches, leaving bots exposed to targeted local exploitation.
- **PROOF:** Equilibrium Approximation Quality of Current No-Limit Poker Bots (arXiv:1612.07547v2) ([source](http://arxiv.org/abs/1612.07547v2))

### `RISK-060` — correlated_ruin_dynamics (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:python_math_sim`)
- **DON'T:** DO NOT apply independent-increment gambler's ruin formulas to sequences with serial outcome correlation, push/delay states, or competing pattern bets.
- **WHEN:** Estimating bankroll ruin probability or expected survival duration for correlated random walks with increments {1,-1} or delayed {1,0,-1}.
- **WHY:** Serial correlation between consecutive outcomes, zero-increment delay steps, and pattern-betting dependencies alter stopping-time distributions, causing standard i.i.d. formulas to misstate both ruin probability and expected game duration compared to Optional Stopping on the correlated-walk martingale.
- **PROOF:** Martingale Approach to Gambler's Ruin Problem for Correlated Random Walks (arXiv:2501.10302v2) ([source](http://arxiv.org/abs/2501.10302v2))

### `RISK-061` — ratcheted_bankroll_drain (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:monte_carlo_quant`)
- **DON'T:** DO NOT use unconstrained return-maximizing or reversible-drawdown wagering policies when bankroll consumption obligations are ratcheted.
- **WHEN:** Managing a risk-bearing bankroll whose consumption or withdrawal rate forms a non-decreasing ratcheted process.
- **WHY:** Because a ratcheted consumption rate cannot be scaled back after adverse variance, unadjusted aggressive risk-taking elevates the probability that portfolio drawdowns cross the ruin threshold before wealth recovers to support the locked-in outflow rate.
- **PROOF:** Minimizing the Probability of Ruin when Consumption is Ratcheted (arXiv:0806.2358v1) ([source](http://arxiv.org/abs/0806.2358v1))

### `RISK-062` — path_dependent_ruin (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:monte_carlo_quant`)
- **DON'T:** DO NOT replace path-dependent lifetime ruin constraints with terminal-horizon utility or end-of-period risk checks when bankruptcy is absorbing.
- **WHEN:** Optimizing ongoing consumption and risky allocation over a horizon truncated at the minimum of bankruptcy and death.
- **WHY:** Lifetime ruin probability acts as a risk measure over the entire sample path of the wealth process rather than its final value, so strategies validated only on terminal distributions can suffer intermediate bankruptcy exits before the target horizon.
- **PROOF:** Maximizing Utility of Consumption Subject to a Constraint on the Probability of Lifetime Ruin (arXiv:1206.6268v1) ([source](http://arxiv.org/abs/1206.6268v1))

### `RISK-067` — multi_asset_martingale_hedging (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:monte_carlo_quant`)
- **DON'T:** DO NOT apply single-asset Martingale Optimal Transport bounds to contingent payoffs that depend on multiple correlated risk factors.
- **WHEN:** Constructing robust pricing bounds or hedging portfolios from vectorial marginal distributions over multiple underlying asset prices.
- **WHY:** Single-asset MOT ignores cross-asset joint martingale couplings; multi-asset payoffs require solving the infinite-dimensional linear program of Vectorial Martingale Optimal Transport (VMOT) and using its dual optimizer to form valid hedging portfolios.
- **PROOF:** Geometry of vectorial martingale optimal transportations and duality (arXiv:1611.01496v4) ([source](http://arxiv.org/abs/1611.01496v4))

### `RISK-068` — extremal_martingale_correlation (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:monte_carlo_quant`)
- **DON'T:** DO NOT assume benign or moderate cross-factor correlation when evaluating worst-case expectations over multiple martingales with fixed marginals.
- **WHEN:** Stress-testing joint multi-asset martingale payoffs against distance-type cost functions under marginal constraints.
- **WHY:** Primal optimizers in Vectorial Martingale Optimal Transport must exhibit an extremal conditional correlation structure across the multiple martingales, meaning average-correlation assumptions systematically understate worst-case joint risk.
- **PROOF:** Geometry of vectorial martingale optimal transportations and duality (arXiv:1611.01496v4) ([source](http://arxiv.org/abs/1611.01496v4))

### `RISK-069` — exploitative_rl_memory (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:ml_eval_repro`)
- **DON'T:** NEVER deploy a memoryless single-hand Nash-equilibrium RL agent when your objective is to maximize expected utility against suboptimal opponents.
- **WHEN:** Playing sequential imperfect-information poker matches against weak or suboptimal in-distribution and out-of-distribution opponents.
- **WHY:** A pure Nash equilibrium policy only guarantees minimax protection rather than maximal exploitation; without cross-hand history reasoning (such as a hierarchical transformer encoder over prior hands) and training against a diverse pool of exploitable opponents, the agent fails to detect and punish opponent leaks.
- **PROOF:** AlphaExploitem: Going Beyond the Nash Equilibrium in Poker by Learning to Exploit Suboptimal Play (arXiv:2605.09150v1) ([source](http://arxiv.org/abs/2605.09150v1))

### `RISK-086` — sample_size_variance_diagnosis (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:python_math_sim`)
- **DON'T:** NEVER diagnose your win-rate standard deviation as a strategic leak or alter your playstyle based on a ~7,000-hand live sample.
- **WHEN:** Tracking live 1/2 NL cash play over roughly 35 four-hour sessions (30–50 hands/hour) and observing seemingly elevated hourly volatility.
- **WHY:** At ~7,000 hands the sample is far too small to approximate a normal distribution, making empirical standard deviation unreliable for separating personal leaks from baseline NL cash variance (~90bb/100 in 6-max, ~80bb/100 in full ring).
- **PROOF:** Live 1/2 NL TAG tracking case (35 four-hour sessions, $34.42/hr win rate, $157.67 SD over ~7,000 hands) dissected against baseline ~80-90bb/100 hand volatility. ([source](https://poker.stackexchange.com/questions/373/optimal-win-rate-standard-deviation))

### `RISK-089` — multitabling_bankroll_scaling (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:monte_carlo_quant`)
- **DON'T:** NEVER multi-table online cash games using a single-table bankroll (or a thin 20-buy-in roll) without adding at least one extra buy-in per additional simultaneous table.
- **WHEN:** Scaling from one table to multiple simultaneous online NLH tables at the same stake while aiming to keep risk of ruin low.
- **WHY:** Splitting attention across simultaneous tables degrades per-table decision quality, lowering your win rate (EV) while raising variance across concurrent stacks; a 20-buy-in cushion leaves excessive bust risk unless backed by a 25–40 buy-in base plus one buy-in per extra table.
- **PROOF:** PocketFives multi-table bankroll scaling rule (25-40 buy-ins baseline plus 1 buy-in per extra table) contrasted against a 20-buy-in $400 roll at $0.05/$0.10 NLH. ([source](https://poker.stackexchange.com/questions/2639/bank-roll-management-multiple-tables))

### `RISK-104` — mtt_bankroll_risk_management (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:monte_carlo_quant`)
- **DON'T:** DO NOT minimize MTT bankroll risk unconditionally by perpetually under-staking yourself or selling off excessive action.
- **WHEN:** Deciding tournament stake levels or staking splits when you already have an edge and a bankroll capable of absorbing calculated variance.
- **WHY:** Risk minimization contradicts earnings optimization: playing far below your variance-adjusted bankroll threshold or giving away too much equity via action sales artificially caps your hourly win rate and wastes the compounding value of your edge.
- **PROOF:** GTOWizard ("Maximize Your Winnings: Bankroll Management Tips for MTTs"): Manuel (Fimo) warns that optimizing purely to minimize risk causes +EV players to play too low or sell too much action, cutting hourly income to an unnecessarily low level. ([source](https://www.youtube.com/watch?v=oj423z7xB1Q))

### `RISK-045` — mtt_bb_defense_vs_chipleader (`SCAR-S2` · `CRAFT` · `CODE-PROVABLE:monte_carlo_quant`)
- **DON'T:** DO NOT defend your big blind with weak or speculative non-premium hands against the table chip leader's opens or steals
- **WHEN:** Sitting in the big blind in a tournament facing an open raise from a big stack or table chip leader rather than an M3-M5 short-stack pusher
- **WHY:** Unlike short stacks whose wide M3-M5 push ranges fold out or lock equity preflop, a chip leader absorbs raises and calls to realize equity and leverage stack pressure postflop, punishing dominated or marginal holdings that lack range superiority.
- **PROOF:** Poker.SE tournament BB-defense breakdown contrasts defending with "almost any two" against an M3-M5 short-stack stealer's ultra-wide shove range versus restricting BB defense against the table chip leader to premium hands because he will flat raises and play postflop. ([source](https://poker.stackexchange.com/questions/1057/when-should-you-defend-your-big-blind-in-tournament-play))

### `RISK-051` — cash_short_stack_pot_geometry (`SCAR-S2` · `CRAFT` · `CODE-PROVABLE:monte_carlo_quant`)
- **DON'T:** NEVER play speculative implied-odds hands when sitting on a 40-BB or shorter stack in cash games
- **WHEN:** Playing No-Limit cash games with a ~40 BB short stack rather than a 100 BB full stack
- **WHY:** Geometric pot growth (107 BBs committed across a 3-BB open and three pot-sized streets) forces a 40-BB stack all-in by the turn, eliminating the implied odds required for speculative hands to recover from frequent misses.
- **PROOF:** Cash-game pot-geometry calculation demonstrates that a 3-BB preflop open with one caller followed by pot-sized bets on flop, turn, and river commits 107 BBs total, forcing a 40-BB short stack all-in by the turn and violating the gap principle for speculative hands. ([source](https://poker.stackexchange.com/questions/1309/short-stack-play-best-way-to-deal-with-it))

### `RISK-052` — mtt_red_zone_open_sizing (`SCAR-S2` · `CRAFT` · `CODE-PROVABLE:monte_carlo_quant`)
- **DON'T:** DO NOT open-raise with standard 2.5-BB sizing instead of shoving all-in when your Harrington M-ratio drops below 5 in an MTT
- **WHEN:** Entering Harrington's Red Zone (M < 5, e.g., M = 4.4 with 10 BB / 8,000 chips against 400/800/100 ante) in a late-stage MTT
- **WHY:** A non-all-in 2.5-BB open pot-commits your remaining stack while handing callers ~2:1 pot odds (calling 6k to win 11k) on the flop, destroying your fold equity and letting dominated hands call profitably instead of folding preflop to an 8k shove.
- **PROOF:** 6-handed MTT late-stage calculation (8,000 stack, 400/800/100 ante, orbit cost 1,800 -> M = 4.4 Red Zone): a 2.5-BB open to 2,000 leaves 6,000 behind into a 5,000 pot if BB calls, giving villain ~2:1 odds (6k to win 11k) on any postflop shove, whereas open-shoving 8k forces 8k to win 9.8k. ([source](https://poker.stackexchange.com/questions/4137/is-harringtons-zones-strategy-still-valid-at-the-end-of-a-mtt-tournament))

### `RISK-054` — oop_checking_range_protection (`SCAR-S2` · `CRAFT` · `CODE-PROVABLE:python_math_sim`)
- **DON'T:** NEVER restrict your out-of-position checking range solely to check-calls and check-folds while donk-betting all strong hands
- **WHEN:** Playing out of position against observant opponents who frequently continuation-bet or stab in position when checked to
- **WHY:** Splitting your range so every strong hand leads out and every check is passive caps your checking range completely, letting in-position opponents auto-bet with 100% profitability and zero fear of check-raise semi-bluffs or polarized nutted traps.
- **PROOF:** Poker.SE check-raise balance analysis shows that donk-betting every made hand and reserving checks strictly for check-call or check-fold telegraphs weakness whenever you check, allowing opponents to auto-bet in position profitably while river check-raises polarize nuts/air and turn check-raises mix semi-bluffs. ([source](https://poker.stackexchange.com/questions/2650/what-is-the-rationale-behind-a-check-raise))

### `RISK-055` — non_nut_draw_reverse_implied_odds (`SCAR-S2` · `CRAFT` · `CODE-PROVABLE:monte_carlo_quant`)
- **DON'T:** DO NOT call a bet with a drawing hand solely on direct pot odds without discounting outs that still lose to stronger made or higher draws
- **WHEN:** Evaluating a drawing hand call (such as a non-nut flush draw) where raw pot odds appear to justify continuing to the next card
- **WHY:** Direct pot-odds calculations assume hitting your draw wins 100% of the pot at showdown, so ignoring dominated draws (higher flush or paired-board full house) overstates realized equity and creates severe reverse implied odds when you hit and pay off a better hand.
- **PROOF:** Poker.SE EV walkthrough on drawing to a flush (1-in-4 chance to hit): beginners routinely see 4:1 direct odds and call while ignoring that an opponent's range can hold a higher flush or full house, turning a nominally +EV pot-odds call into negative EV. ([source](https://poker.stackexchange.com/questions/8247/explaining-poker-to-a-chess-player))

### `RISK-102` — multiway_oop_cbetting (`SCAR-S2` · `CRAFT` · `CODE-PROVABLE:monte_carlo_quant`)
- **DON'T:** NEVER fire a large (~80% pot) continuation bet out of position in a multiway pot on a middling connected texture like J93 rainbow.
- **WHEN:** Acting as the preflop aggressor out of position on a J93 rainbow flop facing two or more tight cold-calling ranges.
- **WHY:** Out of position against multiple tight ranges, even AA holds only ~67% equity and checking still puts substantial money into the pot; betting 80% pot bleeds EV with most hands because only overpairs and select bluffs (like KQ) want that sizing, immediately telegraphing a narrow, polarized range to attentive callers.
- **PROOF:** GTOWizard ("Why Everyone Punts in Multiway Pots (and How to Fix It)"): On J93 rainbow after UTG opens 3x (13% range) and HJ/BTN/SB enter, UTG's 80% pot ($200) c-bet loses massive EV across almost the entire range where the solver checks 100%. ([source](https://www.youtube.com/watch?v=KAASuvslFkU))

### `RISK-105` — preflop_positional_defense (`SCAR-S2` · `CRAFT` · `CODE-PROVABLE:monte_carlo_quant`)
- **DON'T:** DO NOT apply the "loose-passive calling is a fish leak" heuristic to Big Blind preflop defense facing an open raise.
- **WHEN:** Evaluating or constructing your own preflop calling frequency from the Big Blind against an open raise when facing favorable pot odds.
- **WHY:** Unlike open-limping or cold-calling too wide from early and middle positions, the Big Blind closes the action with discounted pot odds; forcing a tight-aggressive-only filter there surrenders profitable equity realization on hands that are mathematically required to call passively.
- **PROOF:** Dan "Jungleman" Cates ("The Blueprint to Exploit Most Poker Players"): While defining loose-passive preflop play as the telltale fish trait, Cates explicitly notes that in the big blind you are supposed to play loose-passive with a wide range of hands. ([source](https://www.youtube.com/watch?v=RuZMlaX4_AQ))

### `RISK-113` — river_bluff_frequency_budgeting (`SCAR-S2` · `CRAFT` · `CODE-PROVABLE:python_math_sim`)
- **DON'T:** NEVER bluff every plausible missed straight draw on the river when there are no busted flush draws to absorb your bluff frequency.
- **WHEN:** Reaching a river where all straight draws missed on a rainbow/non-flush-draw flop so your range lacks busted flush draws as natural give-ups.
- **WHY:** Without busted flush draws filling the surrender bucket, your air range is oversaturated with missed straight draws and king-highs; finding a plausible story to bluff every combo massively over-bluffs, forcing you to discard ~75% of air combos instead.
- **PROOF:** GTOWizard / Uri Peleg ("How to Study Poker Like a Pro With Uri Peleg"): On T93r-Th-As where all straight draws brick and no flush draw existed, Peleg shows you must give up ~75% of air/king-high combos (QJ, KJ, KQ, 86, 76) despite each looking tempting. ([source](https://www.youtube.com/watch?v=Nf1u7z6FpKo))

### `RISK-128` — short_stack_hu_button_open_vs_limp (`SCAR-S2` · `CRAFT` · `CODE-PROVABLE:python_math_sim`)
- **DON'T:** DO NOT open-raise a playable medium hand like Q8s from the button at ~20 big blinds heads-up when your opponent can three-bet shove all-in.
- **WHEN:** When playing heads-up ~20 big blinds deep on the button with playable hands like Q8 suited that fare poorly against a 20bb re-shove.
- **WHY:** Raising gives your opponent a profitable 20bb jam spot that forces you to either fold away playable equity or call off as an underdog, whereas limping lets you play in position and cleanly call if they isolate.
- **PROOF:** Jonathan Little analyzing Charlie Carrel vs. Robin Poker at ~20bb deep heads-up ("INSANE READ By Charlie Carrel!!!!!"), explaining why Carrel limps Q8c on the button rather than open-raising and getting shoved on. ([source](https://www.youtube.com/watch?v=UiIsCD60qG4))

### `RISK-129` — short_stack_turn_draw_bet_after_flop_check (`SCAR-S2` · `CRAFT` · `CODE-PROVABLE:python_math_sim`)
- **DON'T:** DO NOT bet an unimproved high-equity flush draw with an overcard on the turn after checking back a low draw-heavy flop at ~20 big blinds deep.
- **WHEN:** When ~20bb effective on a low draw-heavy board (e.g., 9c-4c-3h-7s) with a hand like Q8c after checking behind on the flop and facing a turn check.
- **WHY:** While betting the flop with two cards to come retains enough equity to happily call off a check-raise all-in, betting the turn with only one card left invites check-raise jams from vulnerable pairs and draws, forcing you to fold substantial equity because you lack pot odds to call.
- **PROOF:** Jonathan Little breaking down Charlie Carrel's turn check-back with Q8c on 9c-4c-3h-7s ("INSANE READ By Charlie Carrel!!!!!"), contrasting profitable flop betting against folding equity to a turn check-raise jam. ([source](https://www.youtube.com/watch?v=UiIsCD60qG4))

### `RISK-043` — mtt_late_registration_stack_depth (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT delay tournament entry until the tail end of late registration when you hold a skill edge over the field
- **WHEN:** Entering a multi-table tournament with a multi-hour late-registration window where late entry drops starting depth from ~150 BBs to ~30 BBs
- **WHY:** Joining at 30 BBs instead of 150 BBs removes postflop depth where skill edges are realized, forces marginal preflop coin-flips, forfeits dead money from the weakest players who bust early, and reduces total hands played so variance dominates over the Law of Large Numbers.
- **PROOF:** Entering a 2-hour late-registration tournament with 12-15 minute blinds at start gives 150 BBs versus ~30 BBs 5 minutes before reg closes, compressing postflop maneuverability into preflop coin-flips and forfeiting early mistakes from the weakest players. ([source](https://poker.stackexchange.com/questions/1543/whats-the-optimum-time-to-enter-a-tournament-with-late-registration))

### `RISK-053` — live_cash_rake_and_game_selection (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT move up from tourist-heavy $1/$2 live cash games to reg-dense $2/$5 games assuming a slim >50% edge clears casino rake
- **WHEN:** Grinding raked live No-Limit cash games (~7% rake, ~30 hands/hour) and considering moving up stakes or playing off-peak non-weekend sessions
- **WHY:** High casino rake raises the break-even threshold to a 53.5% field winrate (58-60% net of expenses), and higher stakes like $2/$5 concentrate all table regulars onto a single table with fewer tourists, compressing your edge below the rake hurdle.
- **PROOF:** Live cash-game grinder postmortem establishes that a 7% casino rake plus session expenses shifts break-even winrate to 53.5% and profitable play to 58-60% against the field—achievable at 8 BB/hr ($200/12h at 30 hands/hr) across 12 weekend $1/$2 tables with 2-3 regs, but unattainable in the single reg-heavy $2/$5 game. ([source](https://poker.stackexchange.com/questions/10116/why-isnt-every-value-player-rich))

### `RISK-087` — online_bankroll_custody (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER keep your entire poker bankroll parked inside an online poker site wallet when deposits and withdrawals carry zero fees.
- **WHEN:** Managing an online poker bankroll on a platform where you can freely withdraw excess funds and redeposit on demand.
- **WHY:** Holding 100% of your roll on-site exposes your total capital to Poker Black Friday-style regulatory freezes and removes the friction barrier against instant infinite rebuys while tilted, whereas keeping only a fraction online forces a cooling-off pause to redeposit.
- **PROOF:** Poker Black Friday US account freeze precedent paired with Poker.SE bankroll segregation practice restricting on-site balances to a fraction of total roll. ([source](https://poker.stackexchange.com/questions/2832/storing-bankroll-on-poker-sites))

### `RISK-090` — session_stop_loss_rule (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER enforce a rigid single-buy-in dollar stop-loss or constantly monitor your session profit-and-loss mid-game while your edge and composure remain intact.
- **WHEN:** Playing live cash games (e.g., $2/$3 NL with a $200 buy-in) after losing a big pot due to variance against weaker opponents.
- **WHY:** Watching your up/down dollar total distracts attention from active hand decisions, and quitting solely because you hit -$200 forces you to abandon soft tables or fish opponents who got lucky before you can recover EV—whereas quitting should be gated by mental-state degradation, not a fixed dollar loss.
- **PROOF:** Live $2/$3 AUD casino stop-loss critique ($200 buy-in with rigid -$200 stop-loss after a +$50 peak) demonstrating premature departure from soft lineups and cognitive distraction. ([source](https://poker.stackexchange.com/questions/6050/bankroll-strategy))

### `RISK-098` — unproven_winrate_bankroll_sizing (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER adopt aggressive 20–40 buy-in cash or 50–100 buy-in tournament bankroll rules when transitioning from soft home games to online pools without a proven online win rate.
- **WHEN:** Moving from casual friend house games into tougher online poker pools as a developing or student player.
- **WHY:** Aggressive buy-in sizing assumes an established winning edge; in tougher online fields where a newcomer is actually losing or high-variance, a thin 20–40 buy-in cushion guarantees rapid bustouts, repeated redeposits, and tilt, whereas a 100–200 cash / 100–1,000 MTT buffer absorbs variance while learning.
- **PROOF:** Undergrad home-game-to-online bankroll transition case ('down down down' online after house-game wins) contrasting 20-40 aggressive vs 100-200 cash / 100-1000 tournament safer sizing. ([source](https://poker.stackexchange.com/questions/10391/how-to-manage-money-in-the-early-stages-of-a-poker-journey))

### `RISK-101` — preflop_solver_modeling (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT use standard raked-game GTO preflop solutions as your literal baseline when analyzing or playing loose live multiway cash games.
- **WHEN:** Setting up postflop solver baselines for deep-stacked live cash tables (e.g., 300-400bb effective) where players overcall preflop opens.
- **WHY:** Raked-game GTO trees heavily penalize cold-calling and force tight preflop folds, which understates how wide live opponents enter pots; without switching to a wider defense model (such as chipEV/no-rake), downstream multiway equity and c-bet frequencies become severely miscalibrated.
- **PROOF:** GTOWizard ("Why Everyone Punts in Multiway Pots (and How to Fix It)"): Analyzing a $10/$20 7-max 400bb live game with KJcc, the coach switches to a no-rake chipEV solution because raked GTO ranges fold far too tight compared to live cold-calling pools. ([source](https://www.youtube.com/watch?v=KAASuvslFkU))

### `RISK-142` — nfl_draft_war_valuation (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT value non-quarterback Day-2 picks using Approximate Value or Jimmy Johnson weights instead of cap-normalized WAR
- **WHEN:** When packaging second-round picks as low-value throw-ins to climb inside the top 15 for a non-quarterback
- **WHY:** Non-WAR trade charts underprice Pick #33 by 1.4x to 2.9x relative to actual cap-adjusted WAR, causing teams to surrender more than half of a #1 pick's non-QB win contribution for marginal draft-board jumps.
- **PROOF:** Riske / Pro Football Focus (March 3, 2020; calibrating 1 PFF WAR = 20% of salary cap) showed Pick #33 (start of Round 2) delivers 56% of the #1 overall pick's PFF WAR for non-QBs, versus 19.3% on Jimmy Johnson's chart, 35.5% in Approximate Value, and 40.9% in Fitzgerald-Spielberger. ([source](https://www.pff.com/news/nfl-revisiting-the-losers-curse-the-surplus-value-of-draft-picks))

### `RISK-143` — draft_utility_tail_risk (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER invoke Super Bowl right-tail variance to justify top-5 draft capital or trade-ups for non-quarterback positions
- **WHEN:** When a general manager justifies trading multiple picks for a top-5 non-QB on the grounds of chasing "transformational ceiling"
- **WHY:** Only quarterbacks exhibit a sufficiently fat right tail of cap-adjusted performance to clear early-pick costs under championship tail-probability utility; non-QBs fail both mean-surplus and tail-utility thresholds.
- **PROOF:** Brill & Wyner (arXiv:2411.10400v3, March 13, 2025; Bayesian spike-plus-Beta regression, y_bust=0.5% cap) showed non-QB early-pick right tails are too thin to justify top-pick cost under either expected surplus or right-tail utility, leaving top-pick prices rationalizable solely for QB right-tail variance. ([source](https://arxiv.org/html/2411.10400v3))

### `RISK-044` — mtt_bubble_stalling_ev_tradeoff (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT rely on passive time-stalling as your default bubble strategy when you can still pressure tighter opponents for blinds
- **WHEN:** Approaching the money bubble in a multi-table tournament with a playable or below-average stack unless you are strictly outskilled at your specific table
- **WHY:** Opponents tighten up dramatically near the bubble and fold a high frequency of hands, so stalling passively forfeits uncontested blind-steal equity while Hand-for-Hand play nullifies cross-table orbit-speed differentials once the actual bubble arrives.
- **PROOF:** Poker.SE MTT live-stalling analysis notes that stalling pre-bubble slows table orbits from 12 to 20 minutes to blind out other tables' short stacks, yet is a losing default because bubble players over-fold, forfeiting high-EV blind steals, and Hand-for-Hand kills the clock edge on the actual bubble. ([source](https://poker.stackexchange.com/questions/1459/stalling-as-a-strategy-in-real-life-tournaments))

### `RISK-047` — multiway_pot_odds_collusion_trap (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** NEVER treat improved multi-way pot odds alone as a profitable call trigger when two active players jam over your open raise and collusion is possible
- **WHEN:** Facing an all-in squeeze followed by a second all-in call/jam behind you in a three-way or multi-way spot where opponent incentives may be linked
- **WHY:** A second player jamming into a dead or already-committed pot artificially inflates nominal pot odds (e.g., from 2:1 / 33.33% equity to 3.3:1 / 23% equity) without reducing the lead hand's true strength (AA), luring a dominated hand like KJ into a negative-EV call.
- **PROOF:** Three-handed collusion payoff model (500 stacks, 25/50 blinds): honest player S (KJ) opens 150 and colluder A (SB, AA) shoves all-in; alone, S faces 700:350 (2:1, needing 33.33% equity -> easy fold), but colluder B (BB) also jams to shift S's pot odds to 3.3:1 (23% equity threshold) and induce a losing call. ([source](https://poker.stackexchange.com/questions/1166/do-two-or-more-players-colluding-against-honest-players-gain-on-average-more-mon))

### `RISK-048` — multiway_flop_overbet_range_isolation (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT overbet the flop out of position to protect a weak top-pair hand in a multi-way pot against loose callers
- **WHEN:** Holding vulnerable top pair weak kicker (e.g., Q6s on 7Q8) multi-way against three or more loose preflop callers
- **WHY:** Massive overbets fold out every dominated pocket pair and air hand you beat while strictly isolating your stack against stronger top pairs, two-pairs (Q8, 87), and high-equity draws (T9, QT), turning a small-pot bluff-catcher into severe negative reverse implied odds.
- **PROOF:** Cash-game 7-handed hand (Q6s opened 3BB EP, 3 callers, flop 7s Qd 8c): hero's 15BB flop overbet folds out 44/55/Ax/99 while keeping T9/QT live and getting called/raised by AQ/KQ or stacked by Q8/87, whereas a 3/4-pot c-bet suffices before controlling pot size. ([source](https://poker.stackexchange.com/questions/5526/defending-a-made-hand-is-it-good-to-make-a-high-bet))

### `RISK-056` — mixed_game_rotation_edge_allocation (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT play loose or marginal starting hands in your weakest H.O.R.S.E. rotation while deep-stacked, and DO NOT stay nit-tight once short-stacked in that rotation
- **WHEN:** Competing in a mixed-game rotation tournament (e.g., H.O.R.S.E.) where one variant (such as 7-Card Stud) is a clear skill deficit compared to your other games
- **WHY:** Playing speculative hands when deep in a weak variant drags you into unfamiliar multi-street spots where opponents bleed your stack before your strong rotations return, whereas refusing to steal when short-stacked lets blinds and antes eliminate you passively.
- **PROOF:** Mixed-game H.O.R.S.E. strategy analysis for a Stud-weak player: playing ultra-tight starting hands avoids negative-EV post-street Stud decisions while preserving chips for strong rotations (Hold'em, O8, Razz, Stud8), except when short-stacked where stack size dictates taking Stud steal spots. ([source](https://poker.stackexchange.com/questions/844/how-to-play-online-horse-tournament-when-you-lack-knowledge-in-one-of-the-games))

### `RISK-091` — cash_table_ratholing (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** NEVER pocket chips or cash out part of your active cash-game stack mid-session to lock up profits while continuing to play at the table.
- **WHEN:** Playing a live or online No-Limit Hold'em cash game after running your stack well above the table's maximum buy-in (e.g., $1,000 stack at $1/$2 $200 max).
- **WHY:** Removing chips from an active cash-game table ('ratholing' / going south) violates standard cardroom rules designed to keep won money in play, resulting at minimum in forced sit-out penalties or table sanctions.
- **PROOF:** $1/$2 NLH ($200 max buy-in) scenario where attempting to pocket part of a $1,000 stack triggers anti-ratholing cardroom penalties. ([source](https://poker.stackexchange.com/questions/6008/should-i-ever-reduce-cash-out-money-from-my-stack-when-playing-nl-holden-cash))

### `RISK-092` — stack_depth_reloading (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** NEVER leave your online cash-game stack below the table maximum buy-in without auto-reloading when you hold a post-flop skill edge.
- **WHEN:** Playing online cash games where your stack drops below 100bb/max buy-in and you have an edge over opponents in multi-street post-flop play.
- **WHY:** Playing short-stacked caps the maximum pot size you can win from weaker deep-stacked opponents; conversely, only players uncomfortable with post-flop complexity benefit from staying shorter to simplify trees into shove-or-fold spots.
- **PROOF:** Online auto-reload analysis showing that failing to top off shrinks maximum value extraction with an edge, while PokerTracker removes manual bankroll-tracking friction. ([source](https://poker.stackexchange.com/questions/5633/for-online-play-what-are-the-benefits-of-reloading-your-stack-below-a-certain-li))

### `RISK-099` — satellite_structure_blind_entry (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** NEVER enter multi-step poker satellites blindly without first observing the blind pace and projected post-break average stack depth.
- **WHEN:** Planning a satellite qualification campaign (e.g., toward a major live event like the PCA on a $1,000 budget).
- **WHY:** Blindly buying into hyper-fast or low-entry initial steps traps you in <10BB lottery shove-fests where post-flop skill edge is neutralized, while jumping into overly expensive steps makes you play scared money relative to your bankroll.
- **PROOF:** PokerStars PCA $1,000 satellite campaign dissection warning against entering unmonitored <10BB post-second-break shove-fests vs skill-playable qualifier levels. ([source](https://poker.stackexchange.com/questions/8070/sensible-plan-to-satellite-myself-into-the-pca))

### `RISK-100` — home_game_chip_purchase_ratholing (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** NEVER buy chips directly from a home-game chip leader when the chip case runs empty unless that cash remains visibly in play on the table.
- **WHEN:** Running out of physical chips in a late-night home cash game and buying chips from a big stack with cash (e.g., €10).
- **WHY:** If the chip leader pockets the €10 cash instead of leaving it on the table as active stack value, €10 of liquidity is silently removed from the game (effective ratholing), causing chips and total cash pot reconciliation to break at cashout.
- **PROOF:** Home-game chip-shortage €10 buy-in incident requiring the chip leader to keep the €10 cash playing on the table so total table chips and cash remain balanced. ([source](https://poker.stackexchange.com/questions/11375/the-poker-chips-in-the-case-are-all-gone-can-i-buy-some-from-my-fellow-player))

### `RISK-107` — exploitative_multi_street_bluffing (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT give up passively on the river after firing a delayed turn c-bet against a non-stationary loose-passive player.
- **WHEN:** Holding air after raising preflop, checking through the flop, and getting called on a low turn (e.g., a 2) by a loose-passive opponent who is not a pure calling station.
- **WHY:** Loose-passive players enter pots and peel early streets with weak, bloated ranges ("a steaming pile of crap") that cannot withstand sustained pressure; stopping after a single turn bet lets them realize cheap equity or win with weak high cards instead of folding on the river.
- **PROOF:** Dan "Jungleman" Cates ("The Blueprint to Exploit Most Poker Players"): Cates demonstrates that after raising preflop and checking back the flop vs a loose-passive caller, a 1/3 pot turn delayed c-bet on a 2 followed by a river barrel succeeds on ~90% of rivers. ([source](https://www.youtube.com/watch?v=RuZMlaX4_AQ))

### `RISK-109` — thin_value_extraction (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT check back medium-strength top/second pairs for pot control on checked-through flops against loose-passive fish.
- **WHEN:** In position (e.g., BTN vs BB) with a hand like QT on a low turn after raising preflop and checking back the flop against a loose-passive opponent.
- **WHY:** Although strong regulars force you to check even hands like Kings for range protection, loose-passive fish arrive with far wider, weaker ranges than theory permits, inflating QT's showdown equity so checking back forfeits two streets of profitable thin value.
- **PROOF:** Dan "Jungleman" Cates ("The Blueprint to Exploit Most Poker Players"): Cates contrasts checking a King vs a strong regular with betting QT on turn and river for paper-thin value against a fish on BTN vs BB after a checked flop. ([source](https://www.youtube.com/watch?v=RuZMlaX4_AQ))

### `RISK-111` — solver_study_methodology (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** NEVER stop a solver hand review after checking only whether your single exact combo matched GTO EV in isolation.
- **WHEN:** Reviewing played hands in a GTO solver to evaluate decision quality on turn or river spots where mixed actions show near-zero EV gaps.
- **WHY:** Individual combos frequently mix with negligible EV differences (e.g., shoving vs checking QJs on the river), giving a false "well played" signal while concealing systemic range-level errors across your entire hand matrix.
- **PROOF:** GTOWizard / Uri Peleg ("How to Study Poker Like a Pro With Uri Peleg"): Reviewing QJs on T93r-Th-As ($10/$20 3-bet pot), Peleg shows that checking only QJs hides the fact that the solver leads OESDs ~95% and gutshots 77% on the turn instead of check-raising. ([source](https://www.youtube.com/watch?v=Nf1u7z6FpKo))

### `RISK-114` — blocker_indifference_vs_humans (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT ignore key value-hand blockers (such as blocking trips) on the river just because a GTO solver outputs suit-indifferent bluff EVs.
- **WHEN:** Selecting river bluff-shove combos on a paired board against human opponents when solver outputs show minimal EV differences between blocker and non-blocker suits.
- **WHY:** A solver achieves suit indifference only by manipulating the defender's exact suit combinations across calls and folds (such as J9o, AJs, and AQo) in the opposite direction; human opponents fail to rebalance suit-by-suit, making trips blockers strictly superior in practice.
- **PROOF:** GTOWizard / Uri Peleg ("How to Study Poker Like a Pro With Uri Peleg"): On T93r-Th-As, solver makes QJ bluff suits indifferent only by precisely splitting calling/folding suits on J9o, AJs, and AQo—an adjustment Peleg notes naive humans will not make. ([source](https://www.youtube.com/watch?v=Nf1u7z6FpKo))

### `RISK-121` — draw_heavy_turn_shove_vs_call (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT shove the turn with a strong made hand just to avoid scary river cards when facing a big bet on a draw-heavy board.
- **WHEN:** When facing a large turn bet on a draw-heavy board with a strong hand where flat-calling is the GTO play.
- **WHY:** Shoving to eliminate river anxiety torches EV by forcing out your opponent's bluffs that would fire again on the river and driving away thin value hands that would otherwise value-jam or check-call the river.
- **PROOF:** Phil Galfond ("Why Comfort is Your Biggest Poker Enemy") detailing how players facing a big turn bet on a draw-heavy board shove instead of flat-calling to avoid scary rivers, killing opponent bluffs and thin value. ([source](https://www.youtube.com/watch?v=QmxPBfKWrvU))

### `RISK-122` — weak_top_pair_turn_comfort_bet (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT fire a turn bet with a weak top pair that is not strong enough for value solely to avoid tough decisions on scary rivers.
- **WHEN:** When holding a weak top pair on the turn that should be checked back for pot control and bluff-catching.
- **WHY:** Betting for comfort to shut down future decisions folds out worse hands, gets called by better ones, bloats the pot with a marginal holding, and creates an exploitable turn-betting frequency leak.
- **PROOF:** Phil Galfond ("Why Comfort is Your Biggest Poker Enemy") describing players who bet weak top pair on the turn instead of checking back because they would rather get called and lose than face tough bets on scary rivers. ([source](https://www.youtube.com/watch?v=QmxPBfKWrvU))

### `RISK-123` — flop_raise_for_information_comfort (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT raise flop continuation bets purely to "find out where you're at" or over-protect your hand out of discomfort with later streets.
- **WHEN:** When facing a flop c-bet with a vulnerable or medium-strength hand and feeling anxious about navigating turns and rivers.
- **WHY:** Raising to buy clarity forces weaker hands to fold while isolating you against stronger continuing ranges, and embeds a rigid facing-c-bet pattern that skilled opponents can read and exploit on later streets.
- **PROOF:** Phil Galfond ("Why Comfort is Your Biggest Poker Enemy") identifying raising flops to find out where you're at and protect your hand as a comfort-driven leak that forms strong exploitable tendencies facing flop c-bets. ([source](https://www.youtube.com/watch?v=QmxPBfKWrvU))

## Tier B — Behavioral, Cognitive & Social Mechanics (7)

### `RISK-097` — asymmetric_session_quitting (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:monte_carlo_quant`)
- **DON'T:** NEVER cut winning cash-game sessions short to lock in a fixed profit target while staying longer in losing sessions to recoup losses.
- **WHEN:** Deciding when to end a $1/$2 NLHE session based on current session profit or deficit rather than table EV and personal focus.
- **WHY:** Session-level profit targets have zero effect on true hourly expectation and invert optimal game selection—forcing you to leave profitable +EV lineups where you are playing well and remain trapped in -EV games where you are outplayed, tilted, or even cheated.
- **PROOF:** $1/$2 NLHE session-cashout analysis demonstrating that win-locking / loss-chasing systematically lowers long-term hourly win rate by shrinking +EV hours and expanding -EV hours. ([source](https://poker.stackexchange.com/questions/5814/amount-to-cashout-when-building-a-bankroll))

### `RISK-030` — bet_sizing_and_value (`SCAR-S2` · `CRAFT` · `CODE-PROVABLE:python_math_sim`)
- **DON'T:** Do not justify a poker bet by cut-and-pasting the phrase "bet for value" without verifying that worse hands will actually call and that checking does not extract higher value.
- **WHEN:** Evaluating a bet vs. check decision with a defined hand range in poker.
- **WHY:** Using "bet for value" as a verbal shortcut bypasses range-vs-calling-range analysis, causing value-owning bets where only better hands call or missing check-induce lines that generate more EV.
- **PROOF:** Speaker in "Don't Make This BIG Poker Mistake in 2017 (Part 1)": identifies "cut and pasting" as the biggest systemic mistake, noting players invoke "bet for value" as an "instant justification for any action" despite "so many spots where a player shouldn't be betting for Value because all the hands that call them beat them or because checking in a specific spot might be the only way you're actually going to get more value out of your opponent." ([source](https://www.youtube.com/watch?v=gWE_z1H2bZc))

### `RISK-124` — range_reading_comfort_projection (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT project your own emotional comfort triggers onto opponents by assuming they avoid the same betting or calling lines you dislike.
- **WHEN:** When narrowing an opponent's range and inferring which hands they are scared, excited, or reluctant to play in a big pot.
- **WHY:** Different players experience discomfort in opposite nodes—such as avoiding river bluffs versus avoiding flatting turns—so projecting your own leaks onto their strategy causes misreads of which hand categories are congruent with their line.
- **PROOF:** Phil Galfond ("Why Comfort is Your Biggest Poker Enemy") cautioning that you cannot simply project and assume everybody is like you when translating self-awareness of discomfort into opponent hand reading. ([source](https://www.youtube.com/watch?v=QmxPBfKWrvU))

### `RISK-127` — showdown_comfort_diagnosis (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT dismiss an opponent's seemingly poorly played showdown hand as mere incompetence without checking if the line felt emotionally comfortable to them.
- **WHEN:** When an opponent shows down a hand at the end of a pot whose betting line appears strategically illogical.
- **WHY:** Treating weird showdowns as random bad play overlooks whether the player chose an easier, low-stress shortcut or an intentional adjustment against you, costing you crucial insight into future spots where their line is incongruent with the hand they represent.
- **PROOF:** Phil Galfond ("Why Comfort is Your Biggest Poker Enemy") instructing players to ask at showdown whether a poorly played hand was a perceived right play, an adjustment to you, or simply an easier, more comfortable line. ([source](https://www.youtube.com/watch?v=QmxPBfKWrvU))

### `RISK-036` — exploitative_vs_gto_play (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** Do not take suboptimal lines with marginal hands under the pretext of "balancing your range" in low-stakes live games against bad, unaware opponents.
- **WHEN:** Playing low-stakes live poker (especially with a small bankroll) against unobservant, weak opponents who do not track your frequencies.
- **WHY:** Range balancing protects against observant opponents exploiting predictable lines; against unaware players, taking bad lines to "balance" surrenders immediate EV without any counter-exploitation benefit because you lack the deeper understanding of why and when balance applies.
- **PROOF:** Speaker in "Don't Make This BIG Poker Mistake in 2017 (Part 1)": describes players "with practically no bankroll who play live poker with players who are really bad and not that aware say that they need to balance the range and use that as a justification for just taking really horrible lines at the table" after hearing top players use the term on Twitch or poker vlogs. ([source](https://www.youtube.com/watch?v=gWE_z1H2bZc))

### `RISK-117` — tilt_post_bluff_tightening (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT swear off bluffing or abruptly tighten your range for subsequent hands immediately after getting a bluff called.
- **WHEN:** When you run a bluff that gets looked up and called, triggering frustration or embarrassment at the table.
- **WHY:** Emotional overcorrection into tight, passive tilt stops you from firing profitable bluffs in legitimate later spots, allowing attentive opponents to over-fold against your value bets and pressure your capped checking ranges.
- **PROOF:** Jonathan Little (Poker Coaching, "Mastering The Fundamentals: Mental Game Strategy") warning that getting a bluff called leads players to tilt tight and decide not to bluff anytime in the near future. ([source](https://www.youtube.com/watch?v=e82QW5PEo0g))

### `RISK-120` — river_bluff_jam_comfort_avoidance (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** NEVER take the comfortable route of checking back on the river with a hand that should bluff-shove merely because the spot feels close.
- **WHEN:** When you reach the river with a clear bluff-shove candidate where checking feels close enough to rationalize avoiding stack risk.
- **WHY:** Choosing emotional comfort over risking your stack surrenders immediate bluff EV and builds a recurring under-bluffing pattern on rivers, which observant opponents exploit by folding far more often to your river shoves.
- **PROOF:** Phil Galfond ("Why Comfort is Your Biggest Poker Enemy") explaining how competent players justify checking instead of bluff-shoving the river out of discomfort rather than outright fear, creating exploitable tendencies. ([source](https://www.youtube.com/watch?v=QmxPBfKWrvU))
