# Investing, Trading & Financial Risk (`161` constraints)

> Leverage blowups, liquidity cliffs, backtest overfitting, options & wash sales  
> Pillar: [Business, Finance, Sales & Law](README.md) · [Root](../../README.md)

## Tier S — Hard Laws, Proofs, Filings, Recalls, Exploits & Precedents (80)

### `FIN-001` — backtest_overfitting_correction (`PRIMARY`)
- **DON'T:** Do not evaluate or select parameterized systematic portfolio strategies using unpenalized historical risk/return metrics without applying a degrees-of-freedom penalty (such as Covariance-Penalty Correction) for parameter count and sample size.
- **WHEN:** Tuning large arrays of trading parameters for rule-based systematic portfolio allocation strategies on finite historical multi-asset datasets.
- **WHY:** Searching large parameter spaces over finite historical data inflates unpenalized performance metrics via data snooping and estimation bias; unless the evaluation metric is lowered according to parameter count and sample size, backtests systematically overestimate out-of-sample strategy quality.
- **PROOF:** Avoiding Backtesting Overfitting by Covariance-Penalties: an empirical investigation of the ordinary and total least squares cases (arXiv:1905.05023v1): theoretical derivation and empirical testing across more than 1,300 assets demonstrate Covariance-Penalty Correction mitigates backtesting overfitting by penalizing risk metrics for parameter count and data size. ([source](http://arxiv.org/abs/1905.05023v1))

### `FIN-002` — backtest_overfitting_mean_reversion (`PRIMARY`)
- **DON'T:** Do NOT calibrate or select a trading rule by running alternative model configurations through a historical backtest simulation when prices follow a discrete Ornstein-Uhlenbeck process.
- **WHEN:** Determining optimal trading rules for mean-reverting price series governed by a discrete Ornstein-Uhlenbeck process.
- **WHY:** Evaluating candidate rule configurations in a historical backtest simulator fits parameters to idiosyncratic historical noise, inducing backtest overfitting and out-of-sample underperformance when direct numerical OTR computation from the stochastic process is feasible.
- **PROOF:** Paper "Determining Optimal Trading Rules without Backtesting" (arXiv:1408.1159v2): demonstrates empirically for discrete Ornstein-Uhlenbeck processes that optimal trading rules (OTRs) exist and can be computed numerically directly without backtest-engine calibration, avoiding backtest overfitting. ([source](http://arxiv.org/abs/1408.1159v2))

### `FIN-003` — backtest_overfitting_multiple_testing (`PRIMARY`)
- **DON'T:** Do NOT select or evaluate a quantitative trading strategy solely by its best historical backtest without controlling for the total number of trials tested.
- **WHEN:** Developing, backtesting, or selecting algorithmic trading strategies in competitive financial markets with a very low signal-to-noise ratio.
- **WHY:** Running massive simulations and publishing only the top result combines backtest overfitting with selection bias (multiple testing), guaranteeing false positives fitted to random noise rather than signal and triggering a "winner's curse" where out-of-sample live performance collapses.
- **PROOF:** Marcos López de Prado ("Dangers of Backtest Overfitting" and Journal of Portfolio Management 40th anniversary issue article), illustrating via 10 fair dice (probability < 1 in 60,000,000 per roll) how uncounted repeated trials make pure noise appear statistically significant. ([source](https://www.youtube.com/watch?v=QxhxLwNbMMg))

### `FIN-005` — bubble_regime_detection (`PRIMARY`)
- **DON'T:** Do NOT rely on equilibrium or linear-growth pricing diagnostics that ignore positive-feedback super-exponential price acceleration when monitoring bubble crash risk.
- **WHEN:** Diagnosing unstable speculative market regimes characterized by social imitation and herding.
- **WHY:** Positive feedback loops drive transient super-exponential price acceleration toward an unstable phase-transition bifurcation, so models without super-exponential feedback fail to detect the regime shift preceding collapse.
- **PROOF:** Paper "Market bubbles and crashes" (arXiv:0812.2449v1): demonstrates via complex-system social imitation models that collective herding and positive feedback generate transient super-exponential price growth culminating in a bifurcation (phase transition) crash. ([source](http://arxiv.org/abs/0812.2449v1))

### `FIN-006` — cash_flow_investing_classification (`PRIMARY`)
- **DON'T:** Do NOT misclassify cash flows from available-for-sale (AFS) securities within the investing activities section of the consolidated statement of cash flows.
- **WHEN:** When compiling comparative multi-year consolidated statements of cash flows that include purchases, sales, or maturities of available-for-sale securities.
- **WHY:** Improperly categorizing AFS security transactions inside the investing section corrupts reported investing cash flow line items across comparative periods and contributes to a material weakness in internal controls over financial reporting.
- **PROOF:** Central Vermont Public Service Corp. was required to restate its 2004 and 2003 consolidated statements of cash flows to correct the misclassification of available-for-sale securities within the investing section. ([source](https://www.sec.gov/Archives/edgar/data/18808/000001880806000036/fnl8k.htm))

### `FIN-007` — cash_flow_quality_and_fcf (`PRIMARY`)
- **DON'T:** Do not treat a reconciled ending cash balance, clean balance sheet, and unchanged income statement as evidence that Operating Cash Flow, Investing Cash Flow, or Free Cash Flow are free of material misstatement.
- **WHEN:** When underwriting or auditing Operating Cash Flow and CapEx-derived Free Cash Flow on quarterly Form 10-Q filings of capital-intensive businesses.
- **WHY:** Intra-statement misclassifications between Operating and Investing cash flows net to zero in ending cash and never touch the balance sheet or income statement, allowing multi-million-dollar distortions in Operating Cash Flow and Free Cash Flow to pass cash-tie checks undetected.
- **PROOF:** BRC Inc. (SEC Form 8-K, 2024-03-06) suffered a combined $6.7 million ($4.4M + $2.3M) overstatement of cash used in operating activities and understatement of cash used in investing activities in its Q3 2023 Form 10-Q while its cash balances, consolidated balance sheet, and consolidated income statements remained completely unaffected. ([source](https://www.sec.gov/Archives/edgar/data/1891101/000114036124011734/ef20023446_8k.htm))

### `FIN-008` — convertible_note_maturity_default (`PRIMARY`)
- **DON'T:** Do not leave a small remaining stub of matured senior convertible notes in uncured payment default, and do not assume "all-asset" security language in note agreements guarantees perfected collateral priority.
- **WHEN:** Managing residual post-maturity convertible note balances or underwriting distressed convertible notes described as asset-backed.
- **WHY:** An uncured maturity default on even a small stub preserves full principal/interest acceleration rights and compounds into a bankruptcy default, while "purport to be secured" disclosures flag unverified or potentially unperfected blanket liens.
- **PROOF:** GigaBeam Corp. (2009-09-04 Form 8-K): Even though only $150,000 of the $2,500,000 8% Senior Convertible Notes remained outstanding, failure to pay on the Jan 28, 2008 maturity kept the notes in continuous default through the Sept 2, 2009 Chapter 11 filing (creating a "further default"), and the 8-K explicitly stated the notes merely "purport to be secured by substantially all of the Company's assets." ([source](https://www.sec.gov/Archives/edgar/data/1279831/000111650209001357/gigab_8k.htm))

### `FIN-009` — crash_prediction_time_series (`PRIMARY`)
- **DON'T:** Do NOT remove or truncate the final data window closest to a suspected critical point (such as dropping the last year or final 15% of pre-crash data) when testing for log-periodic precursors to financial crashes.
- **WHEN:** Running statistical hypothesis tests for log-periodic power-law divergence ahead of equity market crashes (e.g., pre-1987 crash window).
- **WHY:** A financial crash precursor behaves as a critical-point phenomenon with power-law divergence whose signal concentrates asymptotically near the critical time; stripping out the final 15% closest to the crash discards the primary divergence regime and produces false-negative hypothesis rejections.
- **PROOF:** Paper "Significance of log-periodic precursors to financial crashes" (arXiv:cond-mat/0106520v1): rebukes Feigenbaum (2001) by showing the log-periodic component cannot be rejected at the 95% confidence level using all pre-1987 crash data, yet becomes falsely rejected when removing the last year (~15% of data closest to the critical point). ([source](http://arxiv.org/abs/cond-mat/0106520v1))

### `FIN-010` — crypto_drl_trading (`PRIMARY`)
- **DON'T:** Do not deploy deep reinforcement learning (DRL) cryptocurrency trading agents selected purely by backtest profits without running a formal overfitting hypothesis test to reject high-overfitting-probability agents.
- **WHEN:** Training and deploying DRL agents in highly volatile cryptocurrency markets exposed to sharp drawdown regimes and market crashes.
- **WHY:** High-capacity DRL policies easily memorize historical noise in volatile crypto series, creating false-positive backtest profits; during live market crashes, these overfitted policies fail to generalize and underperform simple passive benchmarks.
- **PROOF:** Deep Reinforcement Learning for Cryptocurrency Trading: Practical Approach to Address Backtest Overfitting (arXiv:2209.05559v6): tested across 10 cryptocurrencies from 05/01/2022 to 06/27/2022 spanning two market crashes, DRL agents retained after overfitting-probability hypothesis testing outperformed more-overfitted DRL agents, an equal-weight strategy, and the S&P DBM Index. ([source](http://arxiv.org/abs/2209.05559v6))

### `FIN-012` — derivatives_futures (`PRIMARY`)
- **DON'T:** DO NOT hold physically-settled commodity futures contracts through settlement unless you are operationally and financially prepared to accept physical delivery.
- **WHEN:** When speculating in physical commodity futures contracts (such as soybeans or cocoa) rather than equities or cash-settled instruments.
- **WHY:** Unlike stocks, physically-settled futures are binding contracts to buy or sell a specific physical asset at a future date; failing to exit before settlement obligates the contract holder to take physical delivery of bulk quantities of overpriced goods.
- **PROOF:** StackExchange Money analysis of the 'soy beans and cocoa futures' trade in The Jerk (1979): because commodity futures settle in physical goods rather than shares, an unclosed futures speculator risks being forced to take physical delivery of thousands of overpriced containers of soybeans and cocoa. ([source](https://money.stackexchange.com/a/162990))

### `FIN-013` — distressed_capital_structure_priority (`PRIMARY`)
- **DON'T:** Do not assume junior creditors or equity receive cash proceeds in a Section 363 sale when senior secured noteholders sit atop pre-petition and DIP term loans.
- **WHEN:** When a secured noteholder/lender leads a ~$40.0M Section 363 asset acquisition structured via debt assumption and credit bidding.
- **WHY:** By combining assumption/payoff of pre-petition ($9.575M) and DIP facilities with a $19.0M+ credit bid of 10% Senior Secured Notes, the senior secured stack absorbs virtually the entire ~$40.0M enterprise consideration in non-cash debt release rather than distributing cash to lower-priority classes.
- **PROOF:** Ambassadors International Inc. Form 8-K (2011-04-07): Estimated ~$40.0M purchase consideration consists of cash/assumption of $9.575M 2010 Credit Agreement term loans and DIP obligations, a credit bid and release of at least $19.0M of 10% Senior Secured Notes, and assumption of specified liabilities. ([source](https://www.sec.gov/Archives/edgar/data/946842/000089968111000129/ambassadors-8k_040711.htm))

### `FIN-014` — distressed_credit_pricing (`PRIMARY`)
- **DON'T:** Never model Chapter 11 DIP borrowing costs at standard corporate revolver spreads or assume unrestricted corporate use of drawn funds.
- **WHEN:** When underwriting or forecasting cash burn under a two-tranche (Revolving + FILO) retail Chapter 11 DIP Credit Agreement.
- **WHY:** General corporate draws are strictly constrained by a lender-mandated DIP budget, FILO tranches price at punitive distressed spreads (1-month LIBOR + 10.00%), and any Event of Default imposes an immediate +2% per annum rate step-up that accelerates estate cash drain.
- **PROOF:** hhgregg, Inc. Form 8-K (2017-03-07): Revolving Loans carry Base Rate + 3.00% (subject to the DIP budget for general corporate purposes), FILO Loans carry 1-month LIBOR + 10.00%, and any Event of Default raises the interest rate by 2% per annum. ([source](https://www.sec.gov/Archives/edgar/data/1396279/000139627917000023/a8-kshell3617.htm))

### `FIN-015` — distressed_debt_indentures (`PRIMARY`)
- **DON'T:** Do not model or price Chapter 11 ipso facto acceleration clauses (such as a trustee or 25%-noteholder acceleration notice) as yielding immediate post-petition cash recovery on junior subordinated debentures.
- **WHEN:** Holding or attempting to enforce an indenture Event of Default acceleration clause after the issuing parent entity files a voluntary Chapter 11 petition.
- **WHY:** While the Chapter 11 filing legally triggers the indenture's Event of Default and acceleration notice threshold, the Bankruptcy Code's automatic stay immediately blocks creditors from enforcing those accelerated payment obligations against the debtor estate.
- **PROOF:** AmericanWest Bancorporation (2010-10-28 Form 8-K): Its Chapter 11 filing triggered an Event of Default under the Sept 26, 2002 Indenture (State Street Bank and Trust) on $10,320,000 of Floating Rate Junior Subordinated Deferrable Interest Debentures Due 2032, making principal and accrued interest immediately payable upon notice from the trustee or >=25% holders, yet the Company noted enforcement of those payment obligations was stayed by the Chapter 11 Petition. ([source](https://www.sec.gov/Archives/edgar/data/726990/000119312510239975/d8k.htm))

### `FIN-017` — financial_statement_presentation (`PRIMARY`)
- **DON'T:** Do not record unrealized gains or losses on equity securities held in another company as Other Comprehensive Income (OCI) instead of recognizing them in Net Income (Loss).
- **WHEN:** When accounting for equity investments under ASU 2016-01 (ASC Subtopic 825-10), even if the shares are held in a third-party trust account outside company control and cannot be sold due to a post-merger lock-up.
- **WHY:** ASU 2016-01 mandates that fair-value changes on equity investments flow through Net Income (Loss) regardless of lock-up restrictions or third-party trust custody; routing them to OCI artificially shields reported earnings/EPS from equity mark-to-market volatility while leaving cash flow and liquidity unchanged.
- **PROOF:** Black Ridge Oil & Gas, Inc. (SEC Form 8-K, 2020-05-15) was advised by M&K CPAS, PLLC to restate its FY2019 Form 10-K and Q3 2019 Form 10-Q under ASU 2016-01 (ASC Subtopic 825-10) because unrealized gains/losses on Allied Esports Entertainment (AESE) shares held in a locked-up Continental Stock trust account were erroneously placed in OCI instead of Net Income (Loss). ([source](https://www.sec.gov/Archives/edgar/data/1490161/000168316820001630/brog_8k.htm))

### `FIN-018` — fundamental_financial_analysis (`PRIMARY`)
- **DON'T:** Do not treat unaudited interim Form 10-Q results or stable ending cash positions in R&D-stage companies as sufficient verification against expense-versus-prepaid-asset misclassifications.
- **WHEN:** When evaluating unaudited interim 10-Q cash burn and R&D expense run-rates of clinical or R&D-stage issuers prior to their audited Form 10-K close.
- **WHY:** Because misclassifying a prepaid asset as an R&D expense leaves ending cash unchanged and interim 10-Q statements lack full year-end audit cut-off testing, distorted burn-rate and operating-loss figures persist across consecutive quarters until the annual close invalidates all prior interim releases.
- **PROOF:** Annovis Bio, Inc. (SEC Form 8-K, 2023-03-06) carried material R&D-versus-prepaid-asset misclassifications through three consecutive unaudited 2022 Form 10-Q filings (March 31, June 30, and September 30, 2022) without altering its cash position at any period end until its year-end close uncovered the errors. ([source](https://www.sec.gov/Archives/edgar/data/1477845/000110465923029078/tm238624d1_8k.htm))

### `FIN-019` — historical_universe_reconstruction (`PRIMARY`)
- **DON'T:** Do NOT adjust small-cap index backtests only for delisted stocks while ignoring graduated and demoted constituents, or attempt historical universe reconstruction without delisted-inclusive market data (such as bhavcopy).
- **WHEN:** Reconstructing historical small-cap benchmark composition via market-capitalization / price-volume ranking across multi-year backtests.
- **WHY:** Graduated (33.1%) and demoted (33.2%) stocks exceed delistings (16.1%) in turnover and all three exit pathways drive survivorship bias; omitting any category or lacking delisted security records distorts historical membership and inflates backtest performance.
- **PROOF:** Paper "Survivorship Bias in Emerging Market Small-Cap Indices: Evidence from India's NIFTY Smallcap 250" (arXiv:2603.19380v1): shows 82.5% turnover comprises delisted (16.1%), graduated (33.1%), and demoted (33.2%) stocks with all three categories contributing to bias, and demonstrates bhavcopy data yields 100% current and 85–90% historical constituent reconstruction accuracy. ([source](http://arxiv.org/abs/2603.19380v1))

### `FIN-020` — insider_trading (`PRIMARY`)
- **DON'T:** DO NOT short your own company's shares—directly or through a third party—based on foreknowledge or deliberate plans to depress the stock.
- **WHEN:** Corporate officers or insiders (such as a CEO) executing short sales or proxy trades ahead of planned negative corporate actions or non-public downturns.
- **WHY:** Trading with advance knowledge of price-moving corporate actions constitutes criminal insider trading and fiduciary breach regardless of third-party intermediaries, triggering prison exposure alongside lawsuits from the board of directors, shareholders, and employees.
- **PROOF:** Legal liability analysis in money.stackexchange.com/a/58530 detailing criminal insider-trading prosecution and civil suits against a CEO shorting via a third party. ([source](https://money.stackexchange.com/a/58530))

### `FIN-022` — investment_impairment_timing (`PRIMARY`)
- **DON'T:** Do NOT defer recognizing an investment impairment until a subsidiary writes off the remaining carrying value in a later year when the investee's financial distress and slower-than-expected growth were already present in an earlier period.
- **WHEN:** When evaluating a subsidiary's equity or strategic investment in a private company experiencing slower-than-expected growth across multi-year reporting periods.
- **WHY:** Deferring an impairment that was economically triggered in an earlier period shifts the loss across fiscal years, overstating historical earnings and artificially depressing current-period earnings, which forces an SEC Item 4.02 restatement to reallocate the after-tax charge back to the original impairment year.
- **PROOF:** Central Vermont Public Service Corp. (CIK 0000018808) recorded a $1.4M impairment ($0.8M after-tax) in Q4 2005 on its subsidiary Eversant's investment in The Home Service Store, Inc. (HSS) citing slower-than-expected growth, then determined the impairment should have been recorded in 2002—forcing a restatement decreasing 2002 earnings by $0.8M after-tax and increasing 2005 earnings by $0.8M after-tax. ([source](https://www.sec.gov/Archives/edgar/data/18808/000001880806000036/fnl8k.htm))

### `FIN-023` — leverage_regulation (`PRIMARY`)
- **DON'T:** DO NOT form a thinly capitalized LLC to borrow at 10:1 leverage for securities speculation expecting to capture upside gains while capping personal downside via LLC bankruptcy.
- **WHEN:** When attempting to bypass brokerage margin limits by placing minimal equity (e.g., $10,000) in an LLC to borrow 10:1 ($90,000 at 6% interest) for risky investment speculation.
- **WHY:** Commercial lenders conduct due diligence and refuse uncollateralized 10:1 credit to shell LLCs, requiring pledged collateral or personal guarantees from the owner's assets—eliminating the bankruptcy shield while adding LLC overhead—and 10:1 stock-purchase borrowing skirts post-1929 margin requirement laws enacted to stop leveraged market wipeouts.
- **PROOF:** StackExchange Money analysis of the $10k-equity / $100k-asset LLC leverage scheme (which produces -$45.4k debt after a 50% drop): lenders require owner asset backing, and identical 10:1 stock-buying leverage caused widespread borrower wipeouts in the 1929 crash, prompting federal margin requirement laws. ([source](https://money.stackexchange.com/a/96403))

### `FIN-024` — leveraged_etfs (`PRIMARY`)
- **DON'T:** DO NOT hold a 3x daily-reset leveraged index ETF long-term for retirement by multiplying the underlying index's multi-decade average return by 3.
- **WHEN:** When allocating long-term retirement capital (e.g., an IRA) to daily-leveraged funds like UPRO assuming an ~11% historical S&P 500 average produces ~33% annualized minus ~1% fees.
- **WHY:** Daily leveraged ETFs compound daily percentage returns rather than long-run averages, creating severe path-dependent volatility decay; alternating swings erode principal nonlinearly, and recurring high-volatility weeks over multi-year horizons compound losses far worse than linear 3x math predicts.
- **PROOF:** StackExchange Money mathematical counterexample on UPRO: if the S&P 500 rises +10% on Day 1 and falls -10% on Day 2, the index is down 1% (1.1 × 0.9 = 0.99), whereas a 3x leveraged ETF moves +30% then -30% to finish down 9% (1.3 × 0.7 = 0.91)—9x the underlying drawdown over two days. ([source](https://money.stackexchange.com/a/11641))

### `FIN-025` — margin_leverage (`PRIMARY`)
- **DON'T:** DO NOT buy long-term equities on margin simply because the broker's margin interest rate is lower than historical average stock market returns.
- **WHEN:** Funding equity positions with a margin loan over a multi-year horizon (e.g., 5 years) based on positive long-run return spreads.
- **WHY:** Long-term mean returns ignore path-dependent drawdowns; a temporary market decline in fundamentally sound holdings drops account equity below the maintenance margin, triggering a margin call and forced liquidation at depressed prices before the long-term mean can be realized.
- **PROOF:** Interactive Brokers margin analysis in money.stackexchange.com/a/96918 (3.42% margin rate vs. 1986-2016 10.4% geometric mean equity return). ([source](https://money.stackexchange.com/a/96918))

### `FIN-026` — margin_maintenance (`PRIMARY`)
- **DON'T:** DO NOT rely on the 25% statutory maintenance margin floor or assume you will choose which holdings are sold during a margin call.
- **WHEN:** Holding leveraged securities in a brokerage margin account where house maintenance requirements exceed the 25% U.S. regulatory minimum and standard margin agreements govern liquidation.
- **WHY:** Brokers can enforce stricter house maintenance ratios (e.g., 40%) that trigger margin calls well before 25% equity is breached, and margin contracts authorize the broker to liquidate arbitrary positions without your consent or selection, locking in losses at market troughs.
- **PROOF:** Investopedia margin example in money.stackexchange.com/a/9514: a $20,000 portfolio with $10,000 debt falling to $15,000 ($5,000 equity) passes a 25% floor ($3,750) yet breaches a 40% house requirement ($6,000). ([source](https://money.stackexchange.com/a/9514))

### `FIN-027` — margin_regulation (`PRIMARY`)
- **DON'T:** DO NOT execute 4 or more day trades within 5 business days in a U.S. margin account holding less than $25,000 in equity.
- **WHEN:** Opening and closing equity positions within the same trading day in a U.S.-regulated margin account funded below the $25,000 threshold.
- **WHY:** Completing 4+ round-trip day trades in 5 business days triggers automatic SEC Pattern Day Trader classification, imposing a mandatory $25,000 minimum equity floor, issuing an immediate day-trading margin call, and freezing normal trading clearance for days even after cash is deposited.
- **PROOF:** Retail margin trader with $6,900 equity hit with a $14,852.63 day-trading margin call and 1-week account restriction under SEC Pattern Day Trader rules (money.stackexchange.com/a/6435). ([source](https://money.stackexchange.com/a/6435))

### `FIN-028` — market_microstructure_equities (`PRIMARY`)
- **DON'T:** Do not deploy daily OHLCV-based equity market microstructure signals in low-volatility, stable market regimes or extrapolate high-volatility returns into calm periods.
- **WHEN:** Running daily OHLCV-based market-neutral microstructure signals across US equities under realistic transaction costs during calm, low-volatility regimes.
- **WHY:** Daily OHLCV microstructure signals require elevated information arrival and trading activity to overcome transaction costs; in stable, low-volatility regimes, reduced information flow degrades signal edge into negative net quarterly returns.
- **PROOF:** Interpretable Hypothesis-Driven Trading: A Rigorous Walk-Forward Validation Framework for Market Microstructure Signals (arXiv:2512.12924v1): across 100 US equities and 34 rolling walk-forward periods (2015–2024) with realistic transaction costs, five microstructure patterns returned +0.60% quarterly in high-volatility 2020–2024 but lost -0.16% quarterly during stable 2015–2019 markets. ([source](http://arxiv.org/abs/2512.12924v1))

### `FIN-029` — market_microstructure_flash_crashes (`PRIMARY`)
- **DON'T:** Do NOT assume mini-flash crashes only materialize in low-volume, illiquid regimes or exhibit reliable advance warning certainty right before onset.
- **WHEN:** Modeling liquidity provision and optimal execution risk on a common electronic venue with endogenous feedback loops.
- **WHY:** Human errors, modern liquidity provision, endogenous feedback loops, and partial synchronization in order submission can trigger sudden mini-flash crashes across both high- and low-volume regimes with little pre-onset predictability.
- **PROOF:** Paper "Mini-Flash Crashes, Model Risk, and Optimal Execution" (arXiv:1705.09827v2): develops a mathematical optimal-execution model matching empirical mini-flash crash features, showing disruptions materialize in both low and high trading volume environments without participants knowing with certainty just prior to onset. ([source](http://arxiv.org/abs/1705.09827v2))

### `FIN-030` — non_gaap_vs_gaap_divergence (`PRIMARY`)
- **DON'T:** Do not use an unchanged operational "licensing billings" metric as assurance that GAAP revenue and unbilled receivables are accurately recorded.
- **WHEN:** When analyzing or monitoring licensing-business issuers that report operational billings metrics alongside GAAP revenue and unbilled receivables.
- **WHY:** Operational billings track customer invoicing rather than GAAP revenue recognition and unbilled receivables; a contract-level GAAP recognition omission leaves billings completely intact, creating a false sense of operational continuity while multi-million-dollar GAAP misstatements accumulate.
- **PROOF:** Rambus Inc. (SEC Form 8-K, 2021-03-16) explicitly confirmed that its licensing billings operational metric did not change across any of the Non-Reliance Periods (Q3 2019 through FY2020) despite a $7.0 million to $8.0 million understatement of GAAP revenue and unbilled receivables on an impacted customer agreement. ([source](https://www.sec.gov/Archives/edgar/data/917273/000119312521082252/d154551d8k.htm))

### `FIN-031` — optimal_execution_model_risk (`PRIMARY`)
- **DON'T:** Do NOT use classical equilibrium assumptions where execution agents hold accurate beliefs about their own price impact and counterfactual price evolution when modeling venue-level execution risk.
- **WHEN:** Multi-agent optimal execution modeling where participants estimate own price impact and price drift in their absence while submitting orders to a shared venue.
- **WHY:** Simultaneous order submission by all interacting participants causes true venue price dynamics to diverge from every agent's internal impact/counterfactual model, generating model risk, partial order synchronization, and endogenous mini-flash crashes.
- **PROOF:** Paper "Mini-Flash Crashes, Model Risk, and Optimal Execution" (arXiv:1705.09827v2): explicitly distinguishes actual price evolution from agents' beliefs in a common-venue optimal execution framework and shows that every agent's beliefs are expressly incorrect. ([source](http://arxiv.org/abs/1705.09827v2))

### `FIN-032` — options_derivatives (`PRIMARY`)
- **DON'T:** DO NOT sell (write) naked call options as a substitute for buying puts when expressing a bearish view on a stock.
- **WHEN:** When attempting to profit from an anticipated share-price decline by writing out-of-the-money calls above current spot price without holding the underlying shares.
- **WHY:** Although the upfront premium is capped if the stock stays below strike, any rally above the strike price plus premium exposes the writer to the exact same unbounded upside loss profile as shorting the underlying stock directly, converting a bearish thesis into unlimited liability.
- **PROOF:** StackExchange Money comparison of bearish instruments: writing naked calls carries identical unbounded upside risk to a short stock sale above strike plus premium, unlike buying lower-strike puts where maximum loss is strictly bounded by the premium paid. ([source](https://money.stackexchange.com/a/89872))

### `FIN-033` — options_implied_crash_risk (`PRIMARY`)
- **DON'T:** Do NOT fit a single risk-neutral density to finitely many option bid-ask quotes when estimating crash probability and conditional crash depth.
- **WHEN:** Inferring risk-neutral crash probability and conditional shortfall depth from finitely many index put option bid-ask quotes.
- **WHY:** An index put's price equals crash probability multiplied by conditional expected shortfall, so the market quotes only their product rather than the individual factors; fitting a single density picks one arbitrary split inside the bid-ask spreads and hides the feasible range of probability-depth pairs.
- **PROOF:** Paper "The Risk-Neutral Crash Frontier: Sharp Joint Bounds on Crash Probability and Conditional Depth from Option Bid-Ask Quotes" (arXiv:2607.25353v5): establishes that finite bid-ask spreads admit a closed set of valid risk-neutral distributions whose boundary is the risk-neutral crash frontier, which single-density fitting conceals. ([source](http://arxiv.org/abs/2607.25353v5))

### `FIN-034` — options_income (`PRIMARY`)
- **DON'T:** DO NOT write naked put options on a stock you are unwilling or financially unable to own at the strike price.
- **WHEN:** Selling unhedged short puts to harvest premium on an underlying equity.
- **WHY:** A drop below the strike obligates the seller to buy the underlying shares at the strike price above prevailing market value, converting a modest premium trade into full downside equity exposure or forced loss realization.
- **PROOF:** Options risk rule documented in money.stackexchange.com/a/130344 ("Only write naked puts on stocks that you're willing to own"). ([source](https://money.stackexchange.com/a/130344))

### `FIN-035` — options_volatility (`PRIMARY`)
- **DON'T:** DO NOT sell naked straddles (short ATM call + put) or naked strangles (short OTM call + put) to bet that a stock will stay flat.
- **WHEN:** Expressing a neutral, low-volatility view via options without purchasing further out-of-the-money protective wings or possessing deep adjustment discipline.
- **WHY:** Without offsetting long OTM options (as in a butterfly or iron condor), both legs carry open-ended tail exposure beyond `strike + credit` on the call and `strike - credit` on the put, allowing a single large price gap to inflict losses multiples greater than the premium collected.
- **PROOF:** Options payoff analysis in money.stackexchange.com/a/130344 comparing open-ended risk of naked straddles/strangles against capped-risk butterflies and iron condors. ([source](https://money.stackexchange.com/a/130344))

### `FIN-036` — options_wing_calibration (`PRIMARY`)
- **DON'T:** Do NOT restrict option quote inputs to only the near-threshold strikes (e.g., the 8 strikes closest to the crash threshold) while discarding the remainder of the put wing when bounding crash probability and depth.
- **WHEN:** Computing joint risk-neutral crash probability and conditional depth bounds from SPX put cross sections.
- **WHY:** Omitting outer strikes in the put wing drops active static replication constraints on tail mass and shortfall, artificially widening the feasible crash frontier area by 5.4% to 18.2%.
- **PROOF:** Paper "The Risk-Neutral Crash Frontier: Sharp Joint Bounds on Crash Probability and Conditional Depth from Option Bid-Ask Quotes" (arXiv:2607.25353v5): in 2013–2023 weekly SPX cross sections, extending the quote set from the 8 strikes nearest the threshold to the complete put wing reduces the joint feasible probability-depth area by a median 5.4% to 18.2% across four specifications. ([source](http://arxiv.org/abs/2607.25353v5))

### `FIN-037` — portfolio_selection_metrics (`PRIMARY`)
- **DON'T:** Do not rank or select validated intraday quantitative strategy variants solely by maximizing Sharpe ratio when maximum-drawdown or tail-risk control is an operational requirement.
- **WHEN:** Comparing post-validation intraday FX strategy variants (e.g., USDJPY M5) for live capital allocation under tail-risk limits.
- **WHY:** Risk-adjusted average return (Sharpe) and worst-case tail loss (maximum drawdown) do not induce monotonic strategy rankings; optimizing solely for Sharpe causes rank reversal that can select variants with worse tail-risk behavior.
- **PROOF:** AlgoXpert Alpha Research Framework. A Rigorous IS WFA OOS Protocol for Mitigating Overfitting in Quantitative Strategies (arXiv:2603.09219v1): post-validation comparison of four USDJPY M5 alpha variants (v1 to v4) exhibits rank reversal when the selection objective changes from maximizing Sharpe ratio to minimizing maximum drawdown. ([source](http://arxiv.org/abs/2603.09219v1))

### `FIN-039` — quant_validation_protocols (`PRIMARY`)
- **DON'T:** Do not select In-Sample (IS) strategy parameters from isolated single optima, omit purge gaps between Walk-Forward Analysis (WFA) rolling windows, or perform any parameter tuning after observing Out-of-Sample (OOS) results.
- **WHEN:** Developing and transitioning parameterized intraday quantitative strategies (such as USDJPY M5 systems) from historical backtests to live trading.
- **WHY:** Isolated IS optima sit on unstable parameter cliffs vulnerable to small regime shifts; unpurged WFA windows leak information across adjacent train/test boundaries; and tuning after OOS inspection introduces selection bias, causing live performance decay and unexpected drawdowns.
- **PROOF:** AlgoXpert Alpha Research Framework. A Rigorous IS WFA OOS Protocol for Mitigating Overfitting in Quantitative Strategies (arXiv:2603.09219v1): USDJPY M5 intraday case study demonstrates chronological performance decay and drawdown degradation across validation stages without stable-region IS selection (cliff veto), WFA rolling-window purge gaps, and strict OOS parameter lock. ([source](http://arxiv.org/abs/2603.09219v1))

### `FIN-040` — seasonal_anomaly_data_mining (`PRIMARY`)
- **DON'T:** Do NOT sequentially iterate through seasonal or calendar trading rules until one appears profitable on historical returns and treat it as a real market signal.
- **WHEN:** Testing calendar anomalies or seasonal heuristics across historical asset returns without adjusting for the combinatorial search space.
- **WHY:** Across enough rule combinations, random patterns in noisy financial data mathematically ensure that at least one rule appears profitable by chance alone, producing a noise artifact with zero predictive power out of sample.
- **PROOF:** Marcos López de Prado ("Dangers of Backtest Overfitting"), demonstrating how sequentially testing calendar permutations (buy Monday/sell Wednesday, Tuesday/Wednesday/Thursday, even days of the month) inevitably uncovers a spurious profitable rule. ([source](https://www.youtube.com/watch?v=QxhxLwNbMMg))

### `FIN-041` — serial_correlation_mean_reversion (`PRIMARY`)
- **DON'T:** Do NOT deploy backtest-overfitted systematic strategies on financial processes that exhibit memory (serial correlation or mean reversion).
- **WHEN:** Fitting systematic trading models to financial time series governed by serial correlation or mean-reverting dynamics rather than memoryless i.i.d. draws.
- **WHY:** Unlike memoryless processes where prior outcomes only dilute a bet, processes with memory actively condition future outcomes against past realizations; overfitting to in-sample paths therefore causes future outcomes to systematically contradict and reverse the strategy's bets.
- **PROOF:** Marcos López de Prado ("Dangers of Backtest Overfitting"), using a microchip-weighted coin analogy to explain why mathematical forecasting tools effective in memoryless domains (aircraft, weather) cause systematic fund losses in serially correlated financial markets. ([source](https://www.youtube.com/watch?v=QxhxLwNbMMg))

### `FIN-042` — short_selling (`PRIMARY`)
- **DON'T:** NEVER take an unhedged short stock position by borrowing shares to sell without a capped-loss hedge or strict exit protection.
- **WHEN:** When betting on a stock price decline without owning the underlying shares, particularly in volatile or squeezable equities where the position remains open across weeks or months.
- **WHY:** Share prices are bounded at $0 below but unbounded above; if the price surges instead of falling, losses expand without limit, and the share lender can recall the borrowed shares at any time—forcing immediate open-market repurchase at peak price to close the short.
- **PROOF:** StackExchange Money short-selling mechanics analysis: shorting a $10 borrowed share that rises to $1,000 triggers a lender recall forcing closure at $1,000 for a $990 loss per share (99x initial sale proceeds), with no upper bound if price climbs further—whereas buying a put caps loss at the option premium. ([source](https://money.stackexchange.com/a/66720))

### `FIN-043` — speculative_bubble_tail_risk (`PRIMARY`)
- **DON'T:** Do NOT calibrate tail-risk limits during valuation-detached "New Economy" speculative bubbles (with triple-digit P/E ratios) assuming drawdowns conform to the normal bulk return distribution.
- **WHEN:** Speculative equity bubbles fueled by "New Economy" narratives and triple-digit price-to-earnings ratios (e.g., 1997–April 2000 Nasdaq and October 1929).
- **WHY:** Log-periodic speculative bubble dynamics concentrate crash energy into extreme tail drawdowns that statistically separate from the bulk drawdown distribution at >99% confidence, causing bulk-calibrated risk models to severely understate drawdown severity.
- **PROOF:** Paper "The Nasdaq crash of April 2000: Yet another example of log-periodicity in a speculative bubble ending in a crash" (arXiv:cond-mat/0004263v4): documents the Nasdaq Composite's >35% fall from 5133 (March 10, 2000) to 3321 (April 14, 2000, including a ~10% daily drop) and the October 1929 crash, showing largest drawdowns are outliers at >99% confidence under log-periodic bubble dynamics. ([source](http://arxiv.org/abs/cond-mat/0004263v4))

### `FIN-044` — strategy_due_diligence (`PRIMARY`)
- **DON'T:** Do NOT treat published academic or practitioner trading discoveries as empirically validated if the authors omit the number of trials used to find them.
- **WHEN:** Evaluating published academic papers, market almanacs, or external fund strategies for capital allocation in low signal-to-noise markets.
- **WHY:** Without knowing the number of historical trials conducted to uncover a strategy, it is impossible to compute false-positive probability or distinguish genuine signal from multiple-testing noise inflation.
- **PROOF:** Marcos López de Prado ("Dangers of Backtest Overfitting"), noting that most academic and practitioner finance literature conceals trial counts, leaving investors unable to verify whether published discoveries reflect signal or noise. ([source](https://www.youtube.com/watch?v=QxhxLwNbMMg))

### `FIN-045` — strategy_validation_statistics (`PRIMARY`)
- **DON'T:** Do not promote an equity microstructure strategy to production on the basis of low drawdown or low beta alone when rigorous rolling walk-forward testing with transaction costs fails statistical significance.
- **WHEN:** Validating multi-year systematic equity microstructure strategies using strict out-of-sample rolling walk-forward windows and realistic execution costs.
- **WHY:** Eliminating lookahead bias and charging realistic transaction costs frequently leaves apparent risk-adjusted stability indistinguishable from random noise (high p-value), so low drawdown and market neutrality do not validate a statistically real alpha edge.
- **PROOF:** Interpretable Hypothesis-Driven Trading: A Rigorous Walk-Forward Validation Framework for Market Microstructure Signals (arXiv:2512.12924v1): across 34 independent walk-forward windows on 100 US equities (2015–2024) with strict information-set discipline and transaction costs, the strategy achieved 0.55% annualized return, 0.33 Sharpe, -2.76% maximum drawdown, and 0.058 beta, yet aggregate performance was statistically insignificant (p-value 0.34). ([source](http://arxiv.org/abs/2512.12924v1))

### `FIN-046` — survivorship_bias_backtesting (`PRIMARY`)
- **DON'T:** Do NOT backtest equity strategies on emerging-market small-cap indices using only current index constituents.
- **WHEN:** Multi-year equal-weight portfolio backtesting on high-turnover emerging-market small-cap indices (e.g., NIFTY Smallcap 250 with 82.5% turnover over 9 years).
- **WHY:** Evaluating only surviving current constituents drops all historical members that exited the index, creating massive positive selection bias in measured annual return (+4.94 pp / +23.3%) and Sharpe ratio (+0.097 / +9.1%).
- **PROOF:** Paper "Survivorship Bias in Emerging Market Small-Cap Indices: Evidence from India's NIFTY Smallcap 250" (arXiv:2603.19380v1): across 1,437 stocks over 2016–2025, equal-weight survivor-only backtests overstate annual returns by 4.94 percentage points (23.3%) and Sharpe ratios by 0.097 (9.1%). ([source](http://arxiv.org/abs/2603.19380v1))

### `FIN-047` — tail_risk_drawdown_modeling (`PRIMARY`)
- **DON'T:** Do NOT pool the top 1% to 10% quantile of largest equity index drawdowns into the same probability distribution as smaller everyday market moves.
- **WHEN:** Calibrating drawdown distributions or tail-risk models on major equity indices (Nasdaq Composite, DJIA).
- **WHY:** Extreme drawdowns in the top 1%–10% tail arise from an endogenous amplification mechanism that separates them statistically from bulk market fluctuations, causing homogeneous distribution models to systematically mischaracterize crash risk.
- **PROOF:** Paper "Significance of log-periodic precursors to financial crashes" (arXiv:cond-mat/0106520v1): new statistical tests demonstrate that the 1% to 10% quantile of largest drawdowns in the Nasdaq Composite Index and Dow Jones Industrial Average belongs to a distribution significantly different from the rest of the drawdown population. ([source](http://arxiv.org/abs/cond-mat/0106520v1))

### `FIN-048` — tax_wash_sale (`PRIMARY`)
- **DON'T:** DO NOT sell a security at a loss on December 31 and repurchase the same security on January 1 assuming the calendar year rollover resets the wash-sale clock.
- **WHEN:** When executing year-end tax-loss harvesting on depreciated positions within 30 calendar days before or after December 31.
- **WHY:** The IRS 30-day wash-sale window runs continuously across calendar year boundaries; repurchasing within 30 days—even on January 1 of the following tax year—disallows the current-year loss deduction because the investor did not significantly change their economic position.
- **PROOF:** StackExchange Money tax-loss harvesting thread confirming a December 31 loss sale followed by a January 1 repurchase triggers the 30-day wash-sale rule and fails to realize the loss for the closing tax year. ([source](https://money.stackexchange.com/a/148173))

### `FIN-049` — tax_wash_sale (`PRIMARY`)
- **DON'T:** DO NOT sell a losing position and immediately repurchase it within 30 days expecting to deduct the loss in the current tax year while deferring the recovery gain to a future tax year.
- **WHEN:** When a position suffers a sharp drawdown (e.g., down 50%) and you try to lock in a current-year capital loss while staying invested for a rebound into the next tax year.
- **WHY:** The wash-sale rule transfers the original cost basis onto the replacement shares, deferring the tax benefit until the reopened position is closed; this prevents artificially lowering your current-year tax bill ('borrowing' the tax benefit from the government) without altering your overall position.
- **PROOF:** StackExchange Money analysis of a 100-share $10,000 position sold after a 50% drop ($5,000 loss) and repurchased immediately: the original $10,000 cost basis attaches to the replacement shares, neutralizing any current-year tax benefit until final exit. ([source](https://money.stackexchange.com/a/150878))

### `FIN-050` — tax_wash_sale (`PRIMARY`)
- **DON'T:** DO NOT claim an initial day-trade loss directly as a standalone tax deduction—nor report a subsequent profitable trade without adding the disallowed loss to its cost basis—after re-entering the same ticker within 30 days.
- **WHEN:** When day trading or repeatedly re-entering the same stock within 30 days after realizing a loss on an earlier round-trip.
- **WHY:** Under IRS wash-sale rules, the initial loss is disallowed as a standalone deduction and must be added to the replacement shares' cost basis; claiming the initial loss directly violates wash-sale rules, while reporting the replacement sale without basis adjustment overstates taxable profit instead of reflecting the true net loss.
- **PROOF:** StackExchange Money day-trader wash-sale calculation: buying 100 shares at $100 and selling at $90 ($1,000 loss), then buying 100 shares next day at $85 and selling at $90 ($500 apparent profit), bars claiming the $1,000 loss directly; adding the $1,000 disallowed loss to the $8,500 replacement purchase yields a $9,500 basis against $9,000 proceeds ($500 net loss). ([source](https://money.stackexchange.com/a/36458))

### `FIN-052` — venture_debt_and_warrants (`PRIMARY`)
- **DON'T:** Do not treat private/angel-syndicate secured promissory notes with attached equity warrants as soft venture capital that avoids bankruptcy acceleration.
- **WHEN:** When a small-cap issuer finances via individual/LLC-syndicated secured promissory notes ($2,224,278) paired with common stock warrants prior to a Chapter 11 filing.
- **WHY:** Even small private-syndicate Note Purchase and Security Agreements treat a Chapter 11 filing as an automatic Item 2.04 Event of Default accelerating or increasing the secured debt obligation while leaving the attached common stock warrants structurally subordinated behind secured debt recovery.
- **PROOF:** Lenco Mobile Inc. Form 8-K (2014-09-11), "SEC 8-K Event of Default & Ch.11: LENCO MOBILE INC.  (CIK 0001100202) (2014-09-11)".04: The Sept 6, 2014 Chapter 11 filing (W.D. Wash. Case Nos. 14-16660-KAO and 14-16659-KAO) constituted an Event of Default under the July 30, 2012 First Note Purchase and Security Agreement ($2,224,278 secured promissory notes + common stock warrants) and Second Note Purchase Agreement. ([source](https://www.sec.gov/Archives/edgar/data/1100202/000114420414055308/v388928_8k.htm))

### `FIN-074` — ponzi_margin_transfer_clawback (`PRIMARY`)
- **DON'T:** NEVER accept margin deposits from an opaque hedge fund without rigorous good-faith verification when red flags exist, or assume clearing-account transfers are shielded from bankruptcy clawback.
- **WHEN:** When a broker-dealer or clearing firm receives margin payments from a leveraged fund that is concealing massive trading losses or raising new investor cash to cover shortfalls.
- **WHY:** If the fund collapses into bankruptcy as a Ponzi scheme, transfers into its margin account within the lookback period can be deemed made with actual intent to hinder, delay, or defraud creditors under 11 U.S.C. § 548(a)(1)(A), exposing the clearing broker as an 'initial transferee' under § 550(a) to full clawback unless it affirmatively proves good faith.
- **PROOF:** Bear, Stearns Securities Corp. v. Gredd (In re Manhattan Investment Fund Ltd.), 359 B.R. 510 (Bankr. S.D.N.Y. 2007), rev'd in part & aff'd in part, 07 Civ. 2511 (S.D.N.Y. Dec. 17, 2007) (Bankruptcy Court avoided $141.4M in margin transfers to Bear Stearns as an initial transferee lacking proven good faith). ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `FIN-075` — hedge_fund_self_reported_nav_short_bias (`PRIMARY`)
- **DON'T:** NEVER rely on an offshore hedge fund manager's self-reported profitability statements without independent prime-broker and custodian verification, especially on uncapped short-equity strategies.
- **WHEN:** When investing in or servicing an offshore single-manager fund running directional short positions in rallying momentum sectors such as US technology equities.
- **WHY:** Short-selling appreciating stocks produces rapidly compounding mark-to-market losses that a single controlling manager can mask by issuing fabricated profitability reports to new investors while concealing true losses from brokers, auditors, and service providers until losses reach nine figures and trigger insolvency.
- **PROOF:** Gredd v. Bear, Stearns Securities Corp. (In re Manhattan Investment Fund Ltd.), 310 B.R. 500 (Bankr. S.D.N.Y. 2002) & 07 Civ. 2511 (S.D.N.Y. Dec. 17, 2007) (Michael Berger's short-tech fund accumulated $394M in concealed losses from April 1996 through January 2000). ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `FIN-076` — bankruptcy_ponzi_transfer_avoidance (`PRIMARY`)
- **DON'T:** NEVER assume distributions received from an investment pool are final or immune from federal and state fraudulent-transfer avoidance once the manager enters bankruptcy.
- **WHEN:** When receiving payouts or redemptions from a pooled investment manager who subsequently files for Chapter 11 bankruptcy and faces federal criminal fraud charges.
- **WHY:** A bankruptcy trustee can invoke both 11 U.S.C. § 548(a) and parallel state fraudulent-transfer statutes such as California Civil Code § 3439.04(a) on summary judgment to avoid and claw back transfers made during the operation of a Ponzi scheme.
- **PROOF:** Johnson v. Neilson (In re Reed E. Slatkin), No. 06-56334 (9th Cir. May 6, 2008) (affirming summary judgment avoiding transfers made during Slatkin's Ponzi scheme under 11 U.S.C. § 548(a) and Cal. Civ. Code § 3439.04(a)). ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `FIN-077` — unaudited_interpartnership_fund_accounts (`PRIMARY`)
- **DON'T:** NEVER treat a clean audit opinion on a registered broker-dealer as proof of solvency or asset existence for an affiliated unregistered fund when inter-entity accounts go unaudited.
- **WHEN:** When allocating institutional capital into an investment complex combining a regulated broker-dealer, a registered investment advisor, and an affiliated unregistered partnership with cross-entity fund transfers.
- **WHY:** Auditing only the regulated broker-dealer while excluding its interpartnership account with an unregistered affiliate leaves a blind spot where operators can shuttle and commingle investor funds across entities for over a decade despite clean audit opinions on the regulated entity.
- **PROOF:** Iowa Public Employees' Retirement System v. Deloitte & Touche LLP (S.D.N.Y. Sept. 27, 2013) (Paul Greenwood and Stephen Walsh ran a 1996–2009 Ponzi scheme across registered broker-dealer WGTC, RIA WCM, and unregistered WGTI while Deloitte issued clean audits on WGTC without auditing the WGTC–WGTI interpartnership account). ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `FIN-078` — auditor_10b5_scienter_threshold (`PRIMARY`)
- **DON'T:** NEVER underwrite fund fraud risk on the assumption that an external auditor's overlooked red flags or 'shoddy' audit guarantees investor recovery under Exchange Act § 10(b) and Rule 10b-5.
- **WHEN:** When an institutional investor suffers Ponzi losses at an audited broker-dealer complex and relies on federal securities-fraud litigation against the outside auditor to recoup losses.
- **WHY:** Under Exchange Act § 10(b) and SEC Rule 10b-5, proving an auditor conducted a 'shoddy' audit, overlooked red flags questioning client soundness, or omitted an interpartnership account establishes at most negligence—falling short of the recklessness/scienter required to survive dismissal.
- **PROOF:** Iowa Public Employees' Retirement System v. Deloitte & Touche LLP (S.D.N.Y. Sept. 27, 2013; citing 919 F. Supp. 2d 321) (denying reconsideration of Rule 10b-5 dismissal against Deloitte despite allegations it skipped auditing the WGTC–WGTI interpartnership account). ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `FIN-079` — innocent_investor_ponzi_profit_clawback (`PRIMARY`)
- **DON'T:** NEVER treat payouts exceeding your principal investment from a high-return trading pool as irrevocable, even if you are a completely innocent investor with zero knowledge of fraud.
- **WHEN:** When receiving distributions in excess of invested principal from an agent or manager whose promised trading returns later collapse into a state securities receivership.
- **WHY:** State securities regulators and court-appointed receivers can maintain enforcement actions directly against innocent victims to compel disgorgement of 'unreasonable profits' received above invested principal, leaving only equitable setoffs as a partial defense.
- **PROOF:** Oklahoma Department of Securities ex rel. Faught v. Blair (Okla. Feb. 23, 2010) (holding that both the state securities regulator under the Oklahoma Uniform Securities Act and a court-appointed receiver may sue innocent Ponzi victims to recover unreasonable profits above their investments). ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `FIN-080` — broker_rep_split_deposit_diversion (`PRIMARY`)
- **DON'T:** NEVER rely on verbal account-balance assurances from a registered broker-dealer representative or allow checks and wires to be routed through the representative's personal or DBA bank accounts.
- **WHEN:** When funding options or day-trading accounts through an individual registered agent who instructs you to pay an affiliated DBA or personal account alongside a regulated brokerage.
- **WHY:** Splitting investor deposits between a legitimate brokerage account and the agent's uncontrolled personal or business bank accounts creates an illusion of regulated trading while allowing over $200M to sit uninvested and diverted without executing any broker-dealer trades.
- **PROOF:** Oklahoma Department of Securities ex rel. Faught v. Blair (Okla. Feb. 23, 2010) (registered broker-dealer agent Marsha Schubert collected >$200M from Dec. 1999 to Oct. 2004 by splitting client funds between real brokerage accounts and personal/Schubert & Associates bank accounts where no trades were executed). ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `FIN-081` — investment_bank_control_group_tippee_liability (`PRIMARY`)
- **DON'T:** NEVER trade on nonpublic merger, takeover, or corporate-action tips sourced from an investment bank's control-group staff on the theory that the source is not an insider of the target issuer.
- **WHEN:** When receiving material nonpublic deal intelligence from an employee of an advisory bank or intermediary firm (or sharing trading profits for ongoing tips) rather than an employee of the traded company itself.
- **WHY:** Under the misappropriation doctrine (U.S. v. O'Hagan) and New York's Martin Act, prosecutors need not prove the source was an insider of the target issuer; the bank employee's fiduciary duty of confidentiality extends to any downstream tippee who knows or should know the information was wrongfully obtained, and profit-sharing corroborates criminal intent.
- **PROOF:** People v. Napolitano (N.Y. App. Div. Apr. 12, 2001) (affirming Martin Act and Penal Law insider-trading convictions where Smith Barney/Morgan Stanley control-group employee Marisa Baridis leaked M&A tips and shared trading profits with tippees, citing United States v. O'Hagan, 521 U.S. 642). ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `FIN-082` — former_executive_consultant_mnpi_channel (`PRIMARY`)
- **DON'T:** NEVER retain a recently departed corporate officer as a paid consultant expecting them to channel material nonpublic information from sitting executives they still know to guide public-equity trades.
- **WHEN:** When a hedge fund or investment team hires an external expert-network or consulting firm run by a former VP who maintains personal and professional ties with sitting officers at a publicly traded issuer.
- **WHY:** Using a recently departed officer as a two-hop conduit to sitting company executives breaches duties of confidentiality and subjects the portfolio manager to parallel federal criminal prosecution and civil liability under Securities Act § 17(a), Exchange Act § 10(b), and Rule 10b-5.
- **PROOF:** Securities & Exchange Commission v. Megalli (N.D. Ga. Sept. 24, 2015) (Level Global manager Mark Megalli hired former Carter's VP Eric M. Martin, who sourced MNPI from sitting VP Richard Posey; Megalli pleaded guilty in U.S. v. Megalli, No. 13-cr-0442-RWS, and suffered civil § 17(a)/Rule 10b-5 summary judgment). ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `FIN-083` — delaware_derivative_demand_futility_pleading (`PRIMARY`)
- **DON'T:** NEVER file a shareholder derivative action over executive insider selling against a Delaware corporation without either making a pre-suit board demand or pleading demand futility with Delaware-law particularity.
- **WHEN:** When minority shareholders bring derivative insider-selling or financial-reporting claims in state court against officers and directors of a Delaware-incorporated company.
- **WHY:** Even when asserting state statutory claims such as California Corporations Code § 25402 in a California forum, Delaware's internal-affairs demand-futility standard governs; failing to plead director-level futility with Delaware particularity results in dismissal without leave to amend.
- **PROOF:** Leyte-Vidal v. Semel, No. H037762 (Cal. Ct. App. Oct. 23, 2013) (affirming demurrer sustained without leave to amend on Cal. Corp. Code § 25402 insider-selling and fiduciary claims against 15 Yahoo! officers/directors for insufficient Delaware demand-futility pleading). ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `FIN-084` — pre_release_financial_column_insider_trading (`PRIMARY`)
- **DON'T:** NEVER trade ahead of the scheduled release of an embargoed financial publication's stock-picking column on the assumption that third-party journalism is outside insider-trading law.
- **WHEN:** When obtaining advance stock selections from a market-moving periodical such as Business Week's 'Inside Wall Street' prior to its embargoed online (Thursday 5:00 p.m. EST) or newsstand (Friday) publication.
- **WHY:** Pre-publication editorial security procedures create protected confidential information owned by the publisher, so trading on misappropriated advance column contents before public release constitutes criminal securities fraud under 15 U.S.C. § 78j(b) and SEC Rule 10b-5.
- **PROOF:** United States v. Falcone, 97 F. Supp. 2d 297 (E.D.N.Y. 2000) (denying Rule 29(c) motion and upholding jury conviction under 15 U.S.C. § 78j(b) and 17 C.F.R. § 240.10b-5 for trading on pre-release Business Week 'Inside Wall Street' columns). ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `FIN-086` — sipa_subsequent_transfer_clawback (`PRIMARY`)
- **DON'T:** DO NOT rely on receiving transfers indirectly through feeder funds to shield custodial or banking affiliates from SIPA clawback proceedings.
- **WHEN:** Acting as a downstream service provider, trustee, administrator, or bank receiving subsequent transfers from feeder funds invested in a SIPA-regulated broker-dealer.
- **WHY:** Under the Securities Investor Protection Act (15 U.S.C. §§ 78aaa et seq.), a liquidation trustee can bring adversary proceedings to avoid and recover not only initial transfers to feeder funds but also subsequent transfers routed to downstream banking and trust affiliates.
- **PROOF:** Picard v. HSBC Bank PLC (In re Bernard L. Madoff Investment Securities LLC), Bankr. S.D.N.Y. (Dec. 14, 2016) (SIPA Trustee proceeding under 15 U.S.C. §§ 78aaa et seq. to avoid and recover initial transfers to Alpha Prime and Senator and subsequent transfers to HSSB, HITSB, HBB, HSSL, and HSBC Bank plc) ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `FIN-087` — sipa_bankruptcy_crossclaim_jurisdiction (`PRIMARY`)
- **DON'T:** DO NOT bring state-law or foreign-law tort and contract cross-claims against co-defendant custodians inside a SIPA bankruptcy adversary proceeding.
- **WHEN:** Litigating feeder-fund recovery claims against third-party banks or administrators while both are named as transferees in a SIPA Trustee's avoidance action.
- **WHY:** Bankruptcy courts lack subject-matter jurisdiction over non-core third-party cross-claims sounding in state or foreign law (e.g., fraud, negligence, breach of fiduciary duty, Luxembourg law) and will decline supplemental jurisdiction, resulting in dismissal.
- **PROOF:** Picard v. HSBC Bank PLC (In re Bernard L. Madoff Investment Securities LLC), Bankr. S.D.N.Y. (Dec. 14, 2016) (granting HSBC Defendants' motion to dismiss Alpha Prime and Senator cross-claims for fraud, negligence, breach of contract, fiduciary duty, and Luxembourg law violations) ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `FIN-088` — sec_rule_10b5_tippee_gift_liability (`PRIMARY`)
- **DON'T:** NEVER trade on confidential corporate information received from a friend or relative on the assumption that lack of monetary payment to the insider avoids liability.
- **WHEN:** Evaluating material nonpublic corporate information obtained directly or indirectly from an insider who is a friend or relative-by-marriage without any quid pro quo exchange.
- **WHY:** Under Section 10(b) of the Securities Exchange Act of 1934, SEC Rule 10b-5, and Dirks v. SEC, a tipper's personal benefit is inferred when making a gift of confidential information to a trading relative or friend, transferring the fiduciary duty and exposing the trading tippee to criminal securities fraud liability.
- **PROOF:** Salman v. United States, No. 15-628, 580 U.S. ___ (Dec. 6, 2016) (affirming federal securities-fraud conviction under Section 10(b), SEC Rule 10b-5, and Dirks v. SEC, 463 U.S. 646, 664) ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `FIN-089` — bankruptcy_trustee_disinterestedness (`PRIMARY`)
- **DON'T:** DO NOT serve as or rely on a Chapter 7 bankruptcy trustee with undisclosed prior connections to insiders of a failed investment partnership.
- **WHEN:** Appointing or administering a Chapter 7 trustee in consolidated general-partner and limited-partnership insolvencies where the candidate had prior links to debtor insiders.
- **WHY:** Under 11 U.S.C. §§ 321(a)(1), 701(a)(1), and 324, courts apply a totality-of-circumstances test: undisclosed insider connections creating a material conflict of interest, an appearance of impropriety, and loss of creditor confidence constitute cause for removal and disrupt estate administration.
- **PROOF:** Dye v. Brown (In re AFI Holding, Inc.), 355 B.R. 139 (B.A.P. 9th Cir. Oct. 25, 2006) (affirming removal of Chapter 7 trustee under 11 U.S.C. § 324 for lack of disinterestedness under §§ 321(a)(1) and 701(a)(1)) ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `FIN-090` — slusa_martin_act_claim_preclusion (`PRIMARY`)
- **DON'T:** DO NOT structure investor recovery suits against intermediary banks for feeder-fund Ponzi losses as covered state-law claims subject to SLUSA or Martin Act preclusion.
- **WHEN:** Pursuing private investor litigation against major banking or custodial institutions (such as JPMorgan or BNY) after feeder funds collapse in an underlying securities Ponzi scheme.
- **WHY:** Federal courts dismiss private state-law investor claims targeting third-party banks in securities feeder collapses as statutorily precluded by the Securities Litigation Uniform Standards Act of 1998 (15 U.S.C. § 78bb(f)) and, alternatively, New York's Martin Act (N.Y. Gen. Bus. Law §§ 352 et seq.).
- **PROOF:** Trezziova v. Kohn (2d Cir. Sept. 16, 2013) (reviewing S.D.N.Y. dismissal of investor claims against JPMorgan Chase & Co. and Bank of New York Mellon as precluded by SLUSA, 15 U.S.C. § 78bb(f), and New York's Martin Act, N.Y. Gen. Bus. Law §§ 352 et seq.) ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `FIN-093` — commodity_pool_ponzi_receiver_clawback (`PRIMARY`)
- **DON'T:** DO NOT treat early cash payouts from a pooled commodity futures fund as safe realized profits insulated from post-collapse receiver clawback suits.
- **WHEN:** Evaluating or redeeming distributions from an opaque pooled commodity futures fund whose reported returns rely on continuous new investor inflows.
- **WHY:** When apparent fund success is sustained by paying fictitious profits out of new investor capital rather than trading gains, a slowdown in inflow momentum collapses the pool, triggering CFTC enforcement and an Equity Receiver empowered to sue earlier investors to recover transferred assets for the claimant pool.
- **PROOF:** Johnson v. Studholme, 619 F. Supp. 1347 (D. Colo. Oct. 15, 1985) (CFTC No. 81-F-999 Equity Receiver James P. Johnson suing Joseph and Renabelle B. Studholme following collapse of Thomas D. Chilcott's Chilcott Futures Fund Ponzi scheme) ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `FIN-121` — backtest_multiple_testing (`PRIMARY`)
- **DON'T:** NEVER run millions or billions of backtest simulations to pick the highest-performing historical strategy without correcting for selection and multiple-testing bias.
- **WHEN:** Searching historical market datasets across large parameter grids or strategy populations to select a trading model.
- **WHY:** Exhaustive historical simulation guarantees finding noise patterns that fit past data by chance, creating a false illusion of predictive skill that tells you nothing about future market draws and loses money live.
- **PROOF:** A Human in the Loop summary of Marcos Lopez de Prado's 'Advances in Financial Machine Learning' on 'the backtest illusion'—warning that massive simulation searches merely find a lottery ticket that already won. ([source](https://www.youtube.com/watch?v=BrVwYJ8oo4Q))

### `FIN-126` — multiple_testing_false_discovery (`PRIMARY`)
- **DON'T:** NEVER evaluate or present the winning strategy from an untracked search over dozens of iterations without accounting for the ~45-trial pure-luck threshold.
- **WHEN:** Iterating through strategy hypotheses, parameter tweaks, or candidate rule variations on multi-year daily price histories.
- **WHY:** With 5 years of daily data, testing just ~45 completely uninformed coin-toss variants is mathematically enough for the best survivor to climb like a genuine alpha signal, causing honest researchers who only inspect the winner to fund pure noise.
- **PROOF:** Ancient Alpha ('Why Your Perfect Backtest May Fail') citing mathematical proof that trying ~45 random coin-toss strategies over 5 years of daily data yields one winner that looks professionally impressive by luck alone. ([source](https://www.youtube.com/watch?v=A5ALW6dFmjA))

### `FIN-129` — out_of_sample_hygiene (`PRIMARY`)
- **DON'T:** NEVER repeatedly reopen, adjust parameters against, and re-run a strategy on your locked out-of-sample holdout dataset.
- **WHEN:** Validating a finalized trading rule on reserved historical out-of-sample data prior to live deployment.
- **WHY:** Every time you inspect holdout failures and go back to tweak the strategy, information from the holdout set leaks into model selection, turning your validation test into an overfitted extension of the training set.
- **PROOF:** Ancient Alpha ('Why Your Perfect Backtest May Fail', part 2) instructing quants to keep part of historical data locked away and open it strictly once at the end, otherwise it ceases to be a test. ([source](https://www.youtube.com/watch?v=A5ALW6dFmjA))

### `FIN-131` — corporate_action_price_adjustment (`PRIMARY`)
- **DON'T:** DO NOT run historical equity backtests or benchmark comparisons against buy-and-hold using unadjusted raw closing prices instead of split- and dividend-adjusted closes.
- **WHEN:** Computing daily returns and long-horizon equity curves for stocks or ETFs like SPY across multi-year histories.
- **WHY:** Raw closing prices omit dividend payouts and create artificial downward price cliffs on stock splits, systematically distorting signal triggers, understating buy-and-hold benchmarks, and manufacturing fake losses or gains.
- **PROOF:** hander quant ('Why Almost Every Backtest Lies: Build an Honest Backtest in Python') showing that SPY backtests from 2000-2025 must use adjusted closing prices or buy-and-hold appears artificially weak. ([source](https://www.youtube.com/watch?v=mzXxkAdfswE))

### `FIN-132` — market_data_quality_assurance (`PRIMARY`)
- **DON'T:** NEVER run backtest signals on free historical data sources like yfinance before plotting prices for gaps or absurd jumps and counting trading days per year.
- **WHEN:** Ingesting free daily OHLCV price feeds for systematic strategy simulation before computing indicators.
- **WHY:** Unverified free feeds frequently contain missing sessions, bad ticks, or unadjusted spikes; a single corrupted price print can trigger a massive fictional profit in simulation that completely misleads strategy evaluation.
- **PROOF:** hander quant ('Why Almost Every Backtest Lies: Build an Honest Backtest in Python') warning that free market data contains errors where a single bad price creates a completely fictional fantastic trade. ([source](https://www.youtube.com/watch?v=mzXxkAdfswE))

### `FIN-133` — equity_universe_survivorship_bias (`PRIMARY`)
- **DON'T:** NEVER backtest an equity trading universe composed solely of companies that survived to the end of the historical sample period.
- **WHEN:** Constructing historical stock universes or index constituent lists for cross-sectional or single-stock backtests.
- **WHY:** Excluding delisted, bankrupt, or acquired companies removes the worst left-tail losers from the historical sample, artificially inflating returns and win rates compared to trading the actual point-in-time universe.
- **PROOF:** hander quant ('Why Almost Every Backtest Lies: Build an Honest Backtest in Python') highlighting survivorship bias—stock lists containing only surviving companies—as one of the three classic backtest killers. ([source](https://www.youtube.com/watch?v=mzXxkAdfswE))

### `FIN-134` — transaction_cost_modeling (`PRIMARY`)
- **DON'T:** NEVER treat a gross-return backtest as viable without deducting commissions, bid-ask spreads, slippage, and taxes.
- **WHEN:** Evaluating the net profitability of high-turnover or modest-edge trading strategies prior to live execution.
- **WHY:** Real-world execution frictions compound across frequent rebalances and can easily exceed gross per-trade alpha, turning a smooth simulated $10k-to-$2M curve into a net losing strategy in live markets.
- **PROOF:** hander quant ('Why Almost Every Backtest Lies: Build an Honest Backtest in Python') demonstrating how adding commissions, spreads, slippage, and taxes makes 'miracle' strategies evaporate. ([source](https://www.youtube.com/watch?v=mzXxkAdfswE))

### `FIN-135` — look_ahead_bias_prevention (`PRIMARY`)
- **DON'T:** NEVER compute trading signals or portfolio positions using future price information not strictly available at the moment the trade executes.
- **WHEN:** Aligning historical price bars, technical indicators like 50/200-day SMAs, and next-period return vectors in backtest code.
- **WHY:** Even a one-bar indexing slip lets a strategy act on future closes before they occur, injecting impossible foresight that fabricates smooth upward equity curves which fail immediately in live trading.
- **PROOF:** hander quant ('Why Almost Every Backtest Lies: Build an Honest Backtest in Python') identifying tiny look-ahead bugs that peek into the future as a primary reason $10,000-to-$2M backtest charts fail in reality. ([source](https://www.youtube.com/watch?v=mzXxkAdfswE))

### `FIN-152` — energy_gas_calendar_and_units (`PRIMARY`)
- **DON'T:** DO NOT model British NBP natural gas delivery days as midnight-to-midnight or mix pence per therm with pounds per MWh
- **WHEN:** Pricing, scheduling, or converting quotes for UK National Balancing Point (NBP) daily gas options or cross-commodity gas-and-power deals
- **WHY:** A British gas day runs 24 hours from 05:00 to 05:00 UK time rather than midnight-to-midnight, and NBP quotes in pence per therm while power trades in pounds per MWh; mismatched clocks or unconverted units corrupt delivery windows and cross-commodity hedges.
- **PROOF:** Durga Analytics ("What a Front-Office Quant Actually Does | Price a Gas Option in Python | Ch 1") explicitly converts 87.9 pence per therm into 30 pounds per megawatt hour and specifies that a British gas day runs 05:00 to 05:00 UK time for Northstar Energy's 365-day NBP contract. ([source](https://www.youtube.com/watch?v=ZZotfE6ap38))

### `FIN-153` — energy_options_valuation_at_the_forward (`PRIMARY`)
- **DON'T:** NEVER quote zero or near-zero value for a multi-day gas supply right simply because the fixed strike equals today's forward price
- **WHEN:** A client requests a daily take-or-pass gas contract struck at the current market forward price (e.g., 30 GBP/MWh strike vs 30 GBP/MWh forward)
- **WHY:** Because the contract gives a daily right rather than an obligation, the client buys at the 30 GBP/MWh strike whenever market gas rises above 30 and takes nothing when it falls below; valuing an at-the-forward strip at zero gives away pure daily optionality across 365 days.
- **PROOF:** Durga Analytics ("What a Front-Office Quant Actually Does | Price a Gas Option in Python | Ch 1") demonstrates on Northstar Energy's 500 MWh/day NBP deal that matching the 30 GBP/MWh strike to the 30 GBP/MWh forward still carries real value purely from the client's daily freedom to choose. ([source](https://www.youtube.com/watch?v=ZZotfE6ap38))

### `FIN-154` — swing_options_volume_constraints (`PRIMARY`)
- **DON'T:** DO NOT price a daily gas option with an overall total volume cap using the same independent-daily-strip valuation as an uncapped deal
- **WHEN:** Structuring or pricing a multi-day energy option when an aggregate total volume limit is added alongside a daily maximum volume cap
- **WHY:** Without an aggregate cap each gas day is a standalone independent option, whereas adding an overall total volume limit couples exercise decisions across days and fundamentally alters the contract's payoff structure and valuation.
- **PROOF:** Durga Analytics ("What a Front-Office Quant Actually Does | Price a Gas Option in Python | Ch 1") warns on Northstar Energy's 500 MWh/day NBP contract that having no total volume limits yields an independent daily-choice base case, whereas adding an overall cap changes the contract completely. ([source](https://www.youtube.com/watch?v=ZZotfE6ap38))

### `FIN-004` — bankroll_management (`ENCYC`)
- **DON'T:** DO NOT play repeated zero-expected-value or negative-expected-value wagers against an opponent or market with effectively infinite capital, regardless of staking system.
- **WHEN:** Repeated sequential trading or wagering with finite capital when per-bet expected value is <= 0 against a deep-pocketed market or house.
- **WHY:** Modeled as a random walk on the real line with an absorbing barrier at zero wealth, a fair (EV = 0) walk hits zero with probability 1 (and infinitely often if continued), while a negative-EV walk drifts directly into bankruptcy regardless of bet-sizing tricks.
- **PROOF:** Christiaan Huygens's Gambler's ruin theorem corollary: a finite-wealth random walk against infinite wealth returns to the absorbing origin (ruin) with virtual certainty. ([source](https://en.wikipedia.org/wiki/Gambler%27s_ruin))

### `FIN-011` — derivatives_and_concentration (`ENCYC`)
- **DON'T:** NEVER build massive, concentrated single-name equity positions across multiple prime brokers using total return swaps (TRS) to conceal aggregate exposure and leverage.
- **WHEN:** Running a multi-billion-dollar family office or leveraged fund taking concentrated directional single-stock positions across multiple global investment banks.
- **WHY:** Total return swaps hide aggregate leverage from individual lending banks; when the underlying concentrated equities decline, multiple brokers issue simultaneous margin calls on the same illiquid collateral, triggering cascading defaults, multi-billion-dollar losses in days, and criminal fraud liability.
- **PROOF:** Archegos Capital Management (peaking above $36 billion) used total return swaps across Credit Suisse, Nomura Holdings, Goldman Sachs, and Morgan Stanley to hide large, concentrated positions in ViacomCBS, Baidu, Vipshop, and Farfetch; on March 26, 2021 it defaulted on simultaneous margin calls, losing $8 billion in 10 days (reported up to $20 billion in 2 days), and founder Bill Hwang was sentenced in November 2024 to 18 years in prison for fraud and racketeering. ([source](https://en.wikipedia.org/wiki/Archegos_Capital_Management))

### `FIN-016` — exchange_solvency_and_tokenomics (`ENCYC`)
- **DON'T:** NEVER back an affiliated proprietary trading firm's balance sheet with a centralized exchange's own self-issued token while customer deposits are impaired.
- **WHEN:** Operating a top-tier crypto exchange alongside an affiliated trading firm under common control, where confidence in the exchange token props up affiliate solvency.
- **WHY:** Self-issued exchange tokens collapse the moment confidence in the parent exchange wavers; public discovery of circular token collateral triggers a run on customer withdrawals that immediately exposes multi-billion-dollar account deficits and freezes redemptions.
- **PROOF:** On November 2, 2022, CoinDesk reported that Alameda Research (owned by FTX CEO Sam Bankman-Fried) held a significant amount of FTX's exchange token FTT; the disclosure triggered a withdrawal spike customers could not retrieve, exposing an $8 billion hole in FTX's accounts and forcing FTX, Alameda, and over 100 affiliated entities into bankruptcy on November 11, 2022. ([source](https://en.wikipedia.org/wiki/Bankruptcy_of_FTX))

### `FIN-021` — institutional_hedging_and_market_impact (`ENCYC`)
- **DON'T:** DO NOT accumulate outsized, market-moving credit default swap (CDS) positions inside a bank's treasury or Chief Investment Office under a "hedging" mandate.
- **WHEN:** A bank's Chief Investment Office deploying large balance-sheet capital into CDS markets under weak risk-management controls where desk notional exceeds normal market absorption.
- **WHY:** Positions large enough to visibly distort CDS pricing broadcast the bank's footprint to rival hedge funds, trapping a supposed "hedge" as an illiquid, heavily scrutinized directional book whose unwind multiplies losses and triggers major regulatory penalties.
- **PROOF:** In April–May 2012, JPMorgan Chase's Chief Investment Office (run by Ina Drew) via London trader Bruno Iksil ("the London Whale") built outsized CDS positions as a purported "hedging" strategy; hedge fund managers including Boaz Weinstein of Saba Capital detected the CDS market distortion by February 2012, and JPMorgan's initial $2 billion loss estimate swelled past $6 billion alongside $920 million in US/UK fines and halving CEO Jamie Dimon's 2012 pay. ([source](https://en.wikipedia.org/wiki/2012_JPMorgan_Chase_trading_loss))

### `FIN-038` — position_sizing (`ENCYC`)
- **DON'T:** DO NOT raise your bet to a fixed fraction of bankroll after wins without proportionally shrinking it after losses.
- **WHEN:** Sequential betting or trading with finite capital, even when every individual wager has a positive expected value.
- **WHY:** Bet sizes ratchet upward during winning streaks while remaining elevated during drawdowns; given an unbounded sequence of trials, an inevitable losing streak strikes at an inflated stake size and exhausts the entire finite bankroll.
- **PROOF:** Gambler's ruin formulation (Wikipedia): a persistent bettor who raises stakes to a fixed fraction after a win but fails to reduce them after a loss goes broke with certainty, even on positive-EV bets. ([source](https://en.wikipedia.org/wiki/Gambler%27s_ruin))

### `FIN-051` — trading_desk_governance (`ENCYC`)
- **DON'T:** NEVER promote or move a middle-office compliance employee onto an active front-office derivatives trading desk without independent, tamper-proof oversight and strict control separation.
- **WHEN:** Staffing high-velocity Delta One desks (ETFs, swaps, index and program trading) at a major bank with former compliance or middle-office staff who know internal monitoring workflows.
- **WHY:** Compliance alumni understand exact surveillance thresholds and computer-access blind spots; when unauthorized or unhedged positions implode, the bank's own established control failures can legally strip it of civil recourse against the trader.
- **PROOF:** Jérôme Kerviel worked in Société Générale's middle-office compliance department from 2000 before being promoted to its Paris Delta One trading team in 2005; after a €4.9 billion trading loss in January 2008 involving breach-of-trust and illegal computer-access charges, a French jurisdiction established Société Générale's own control wrongs, leading the Cour de cassation to cancel the €4.9 billion sanction on Kerviel. ([source](https://en.wikipedia.org/wiki/2008_Soci%C3%A9t%C3%A9_G%C3%A9n%C3%A9rale_trading_loss))

## Tier A — Empirical Failure Modes & Postmortems (75)

### `FIN-055` — corporate_finance (`PRIMARY`)
- **DON'T:** DO NOT repeatedly issue large amounts of overvalued company stock to finance acquisitions of other companies.
- **WHEN:** Publicly traded companies operating during market valuation bubbles using equity issuance as primary M&A currency instead of minor (<0.1%) organic capital raises.
- **WHY:** Massive equity issuance severely dilutes existing shareholders while acquiring assets priced at bubble multiples; when market valuations revert and acquired earnings fail to support the bloated share count, share price collapses to exchange delisting thresholds.
- **PROOF:** Dot-com bubble M&A acquirers cited in money.stackexchange.com/a/10910 that diluted themselves with stock-for-company deals and were subsequently delisted. ([source](https://money.stackexchange.com/a/10910))

### `FIN-058` — drawdown_behavior_and_forced_selling (`PRIMARY`)
- **DON'T:** Do NOT sell out of positions at market bottoms or hold leverage/liquidity terms that force liquidation during drawdowns.
- **WHEN:** Experiencing severe market declines after entering near a prior market peak.
- **WHY:** Buying at a high is recoverable if you hold because subsequent cycle highs typically surpass prior highs, whereas selling at the bottom locks in permanent capital loss, knocks you off the compounding track, and prevents participation in the recovery.
- **PROOF:** Howard Marks, 'How to Think About Risk' (Part 2), calling selling at the bottom 'the cardinal sin in investing' compared to buying at a high and holding through recovery. ([source](https://www.youtube.com/watch?v=WXQBUSryfdM))

### `FIN-059` — ex_post_risk_evaluation (`PRIMARY`)
- **DON'T:** Do NOT infer whether an investment was safe or risky from its realized outcome, nor assume risk can be quantified precisely even in hindsight.
- **WHEN:** Reviewing completed investments in post-mortems after observing a gain or loss.
- **WHY:** A single realized outcome cannot distinguish genuine safety from a risky bet that got lucky; because risk arises from ignorance over unobservable alternative outcomes, it remains unquantifiable both before and after the fact.
- **PROOF:** Howard Marks, 'How to Think About Risk' (Part 2), explaining that a doubled investment could have been a safe bet or a lucky risky bet and quoting Peter Bernstein on inherent future ignorance. ([source](https://www.youtube.com/watch?v=WXQBUSryfdM))

### `FIN-061` — leverage, overconfidence & forecast error (`PRIMARY`)
- **DON'T:** Do NOT take on debt or financial leverage based on point-estimate return or income projections (e.g., borrowing at 5% for an expected 8% return) without explicitly modeling a forecast error rate.
- **WHEN:** Making borrowing, margin, or capital-structure decisions predicated on expected asset returns or rising future income.
- **WHY:** Omitting an error rate from expected-return projections makes leverage appear mathematically superior to equity dilution, causing overconfident actors to lever up until an inevitable projection error triggers forced insolvency and systemic fragility.
- **PROOF:** Nassim Nicholas Taleb, EconTalk '03-May-2010 Taleb on Black Swans, Fragility, and Mistakes (Part 2)'—argues overconfidence maps 1-to-1 into debt accumulation when projections omit error rates, contrasting modern leverage with ancient Mediterranean prohibitions on debt. ([source](https://www.youtube.com/watch?v=J2g0atBzmW0))

### `FIN-063` — leverage_futures (`PRIMARY`)
- **DON'T:** DO NOT take leveraged positions in historically volatile commodities assuming your downside is capped at the cash equity you originally posted.
- **WHEN:** When trading commodities with extreme historical price swings (such as soybeans or cocoa) using borrowed funds from a bank or brokerage.
- **WHY:** Leverage magnifies downside moves against a thin equity base; when a volatile commodity suffers a sudden 40%+ crash, position losses rapidly exceed 100% of initial capital, leaving the borrower legally on the hook for debt beyond the original cash put in.
- **PROOF:** StackExchange Money historical volatility breakdown citing soybeans (~60% ROI in 1960–61 followed by at least three ~40% spikes and crashes in each direction over the ensuing decade) and cocoa (~900% ROI swings in the 1970s), where leveraged buyers face liability exceeding original cash invested. ([source](https://money.stackexchange.com/a/162990))

### `FIN-064` — leverage_real_estate (`PRIMARY`)
- **DON'T:** DO NOT pyramid annual leveraged real estate purchases funded solely by prior rental cashflow and adjustable-rate mortgages without deep liquidity buffers.
- **WHEN:** When scaling residential rental holdings aggressively (e.g., buying one property per year on debt) assuming continuous occupancy and rising home prices will cover debt service and permit refinancing.
- **WHY:** Debt interest reduces absolute returns and leaves zero margin of safety: a few missed months of rent, major unexpected repairs, or a home-value drop before adjustable mortgages reset blocks refinancing; losing some properties to foreclosure cuts aggregate rental income, triggering a domino cascade of foreclosures across the remaining properties.
- **PROOF:** StackExchange Money postmortem of the 'buy 1 house a year' debt-pyramiding pitch, identifying this cashflow-dependent mortgage chain and failed adjustable-rate refinancing cascade as a primary driver of 2008 financial crisis wipeouts. ([source](https://money.stackexchange.com/a/98359))

### `FIN-065` — manager_selection_and_asymmetry (`PRIMARY`)
- **DON'T:** Do NOT evaluate an investment manager by headline returns alone or pay active fees for symmetric up/down market capture (e.g., +20%/-20% or +5%/-5% against a +10%/-10% market).
- **WHEN:** Assessing active portfolio managers across bull (+10%) and bear (-10%) market environments.
- **WHY:** Symmetric return amplification or dampening reflects mere aggressiveness or passive defensiveness with zero selection skill or discernment; investors can replicate market beta or cash buffers cheaply via an index fund without paying active management fees.
- **PROOF:** Howard Marks, 'How to Think About Risk' (Part 1), contrasting zero-skill symmetric leverage (+20%/-20%) and zero-skill defensiveness (+5%/-5%) against positive asymmetry (+15%/-10% or +10%/-5%). ([source](https://www.youtube.com/watch?v=WXQBUSryfdM))

### `FIN-066` — margin_debt (`PRIMARY`)
- **DON'T:** DO NOT leave even a tiny brokerage margin debit unpaid or assume a small dollar amount shields your credit score.
- **WHEN:** Holding a small negative margin balance after a bounced or declined ACH transfer locks out online brokerage payment methods.
- **WHY:** Credit reports surface the count of derogatory/default events without emphasizing dollar magnitude; an unpaid $10-$50 margin balance reported as a default flags credit negligence identically to much larger defaults and raises future borrowing costs far beyond the debt size.
- **PROOF:** Retail trader with ~$50 TD Ameritrade margin debt after a declined bank transfer caused an ACH lockout (money.stackexchange.com/a/138031). ([source](https://money.stackexchange.com/a/138031))

### `FIN-067` — options_spreads (`PRIMARY`)
- **DON'T:** DO NOT enter calendar spreads (short near-term, long far-term at the same strike) on the assumption that the underlying stock will stay pinned at the strike.
- **WHEN:** Trading single-stock time spreads to profit from near-term expiration decay before writing new near-term contracts against the far-term leg.
- **WHY:** Single stocks rarely remain range-bound through expiration; a significant move away from the strike destroys the salvage value of the long far-term option and eliminates the ability to roll and write against it profitably.
- **PROOF:** Calendar spread breakdown in money.stackexchange.com/a/130344 noting that stocks "rarely" cooperate enough to preserve far-term salvage value for subsequent overwrites. ([source](https://money.stackexchange.com/a/130344))

### `FIN-068` — portfolio_construction_and_opportunity_risk (`PRIMARY`)
- **DON'T:** Do NOT optimize a portfolio exclusively to minimize the probability of loss while ignoring the risk of missing opportunities ('not taking enough risk').
- **WHEN:** Setting portfolio risk budgets or retreating into overly defensive holdings.
- **WHY:** Loss probability is only one of two dozen risk dimensions; avoiding all downside exposure guarantees under-participation in return-generating opportunities and erodes long-term wealth compounding.
- **PROOF:** Howard Marks, 'How to Think About Risk' (Part 2), referencing his memo 'Risk Revisited Again' on 24–25 distinct forms of risk, including opportunity-cost risk. ([source](https://www.youtube.com/watch?v=WXQBUSryfdM))

### `FIN-069` — probabilistic_sizing_and_sample_path_risk (`PRIMARY`)
- **DON'T:** Do NOT treat known probability distributions or expected-value odds as certainty about what will happen on a single upcoming decision.
- **WHEN:** Allocating capital to a single trial even when the underlying outcome distribution and odds are known.
- **WHY:** Statistical probabilities govern the universe of repeated trials, whereas any real investor experiences only one realized sample outcome—so knowing exact odds never eliminates uncertainty or prevents a ~3% tail event from occurring.
- **PROOF:** Howard Marks, 'How to Think About Risk' (Part 3), quoting Wharton professor Chris Geczy ('we live in the sample, not the universe') and illustrating two-dice odds (6/36 = 16.7% for 7 vs. 1/36 ≈ 3% for 2 or 12). ([source](https://www.youtube.com/watch?v=WXQBUSryfdM))

### `FIN-070` — risk_measurement_and_pricing (`PRIMARY`)
- **DON'T:** Do NOT equate price volatility with investment risk or use volatility as your primary risk metric.
- **WHEN:** Sizing investments, demanding risk compensation, or applying academic portfolio-theory risk models.
- **WHY:** Volatility is only a quantifiable symptom or indicator of risk, not risk itself (which is the probability of permanent loss); treating low volatility as safety or high volatility as permanent loss misprices real downside exposure.
- **PROOF:** Howard Marks, 'How to Think About Risk' (Part 1), critiquing 1960s University of Chicago investment theory for adopting volatility solely because it is readily quantifiable, rather than measuring real-world probability of loss. ([source](https://www.youtube.com/watch?v=WXQBUSryfdM))

### `FIN-071` — short_selling (`PRIMARY`)
- **DON'T:** DO NOT hold short positions in heavily shorted stocks without pricing in sudden share recalls and float cornering.
- **WHEN:** Short-selling equities where total short interest is high relative to available float and borrowed shares remain recallable on demand.
- **WHY:** Shorted shares are borrowed under ongoing interest charges and recall terms; brokers and clearing houses give zero leeway on recalls, forcing immediate buy-ins. When coordinated buyers absorb the remaining supply, forced short covering meets an empty ask book and spikes losses to 50%-200%+ above the initial sale price.
- **PROOF:** GameStop (GME) short squeeze (money.stackexchange.com/a/135469): retail buyers accumulated shares against heavily shorted stock, driving prices over $300 and forcing shorts to cover at 50%-200%+ losses. ([source](https://money.stackexchange.com/a/135469))

### `FIN-072` — startup_equity (`PRIMARY`)
- **DON'T:** DO NOT sign away voting rights on minority equity in a private startup without binding anti-dilution protections.
- **WHEN:** Holding founder or early-stage equity in a private corporation where SEC public-company protections are weaker and a 50%+1 vote authorizes new share issuances.
- **WHY:** Whoever holds 50%+1 of voting power can legally authorize selective or large new share issuances—such as structuring an issuance alongside an acquisition—to shrink a non-voting minority holder's ownership percentage toward zero without needing the minority holder's consent.
- **PROOF:** Eduardo Saverin's Facebook stake dilution (money.stackexchange.com/a/10910): Saverin surrendered voting control and was diluted via a share issuance paired with the buyout of a Florida company. ([source](https://money.stackexchange.com/a/10910))

### `FIN-073` — tax_wash_sale (`PRIMARY`)
- **DON'T:** DO NOT tax-loss harvest an index ETF by rotating within 30 days into another ETF with over 95% underlying holdings overlap—nor assume historical IRS leniency on mutual funds protects ETFs.
- **WHEN:** When selling a broad-market ETF at a loss (e.g., SPY) and immediately redeploying proceeds into a near-twin ETF tracking virtually the same stock basket (e.g., IVV or VTI) inside the 30-day window.
- **WHY:** Although former IRS Publication 564 stated one mutual fund was 'ordinarily' not substantially identical to another (and mutual funds cannot pass through individual stock losses), index ETFs with ~99% stock correlation sit in an unresolved IRS grey zone where >95% overlap risks wash-sale disallowance.
- **PROOF:** StackExchange Money ETF wash-sale analysis citing Kitces guidance and former IRS Publication 564: rotating from SPY into IVV or VTI (~99% underlying stock correlation) creates material 'substantially identical' wash-sale exposure, unlike rotating across low-overlap bond funds such as CMF into AGG or NYF. ([source](https://money.stackexchange.com/a/73239))

### `FIN-085` — feeder_fund_subcustodian_independence (`PRIMARY`)
- **DON'T:** DO NOT appoint an executing broker-dealer or external investment manager as sub-custodian of a feeder fund's own investments held with that same entity.
- **WHEN:** Structuring custody and administration agreements for pooled feeder funds allocating client capital to an external broker-dealer or asset manager.
- **WHY:** Eliminating independent sub-custody places asset verification inside the counterparty being monitored, allowing fraud (such as BLMIS) to go undetected until SIPA liquidation freezes assets and triggers Trustee avoidance and recovery claims.
- **PROOF:** Picard v. HSBC Bank PLC (In re Bernard L. Madoff Investment Securities LLC), Bankr. S.D.N.Y. (Dec. 14, 2016) (Alpha Prime Fund Limited and Senator Fund SPC cross-claims alleging HSBC Defendants appointed BLMIS as sub-custodian of their investments with BLMIS) ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `FIN-091` — offshore_feeder_single_manager_funneling (`PRIMARY`)
- **DON'T:** NEVER allocate capital to offshore multi-jurisdictional feeder funds without independently verifying that assets are not secretly funneled into a single external manager.
- **WHEN:** Conducting due diligence on foreign-domiciled investment funds (e.g., Irish, Cayman Islands, or Luxembourg vehicles) marketed as diversified or absolute-return funds.
- **WHY:** Offshore vehicles across distinct jurisdictions can silently funnel up to 100% of investor assets into a single underlying broker-dealer; when that manager's fraud collapses into bankruptcy asset freezes, the feeder funds immediately suspend redemptions and enter receivership with catastrophic investor losses.
- **PROOF:** Trezziova v. Kohn (2d Cir. Sept. 16, 2013) (Thema International Fund plc in Ireland with >$1B, Herald Fund SPC in Cayman with >=$1.5B, Herald Lux in Luxembourg with >=$255M, and Primeo funds secretly funneling assets to Madoff Securities, resulting in suspension and receivership) ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `FIN-092` — spv_structured_entity_credit_illusion (`PRIMARY`)
- **DON'T:** DO NOT underwrite a deteriorating issuer's creditworthiness or foreign-expansion equity offers when bank-formed special-purpose companies sit in the transaction structure.
- **WHEN:** Evaluating corporate debt, equity solicitations, or audited financials of an issuer utilizing newly formed offshore holding entities linked to major lending banks and foreign subsidiary capital raises.
- **WHY:** Captive or bank-structured holding vehicles (such as FHL and DHL) can be used to manufacture artificial profitability and creditworthiness on financial statements, masking deteriorating solvency while allowing corrupt insiders and allied bank entities to extract funds before collapse.
- **PROOF:** Food Holdings Ltd. v. Bank of America Corp., S.D.N.Y. No. 05 Civ. 9934 (Feb. 28, 2007) (Parmalat Finanziaria S.p.A. and Bank of America creating FHL and DHL and soliciting investments purportedly for Parmalat's Brazilian operations while exaggerating pre-December 2003 financial statements) ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `FIN-094` — short_horizon_sample_size (`PRIMARY`)
- **DON'T:** NEVER assign capital to or accept a short-horizon trading strategy before collecting at least n = (2 * s * alpha / Delta)^2 trade or return samples.
- **WHEN:** When validating positive expected edge for strategies with holding periods under 1 week and signal-to-execution latency under 1 minute (or low-frequency monthly models) given measured return standard deviation s, confidence critical value alpha, and target confidence-interval width Delta.
- **WHY:** Because standard error shrinks only with sqrt(n), under-sampled backtests or live pilots leave the 95% confidence interval wider than the expected edge—turning random variance into apparent alpha (e.g., a 2 bps/trade market-making model with 45 bps std dev needs 3,458 trades for a 3 bps interval, and a 1.5%/mo Sharpe-3 model with 1.7% std dev needs 45 months for a 1% interval).
- **PROOF:** quant.SE "How much data is needed to validate a short-horizon trading strategy?" standard-error sample-size formula n = (2*s*alpha/Delta)^2 with worked market-making (s=0.0045, Delta=0.0003, n=3458 trades) and monthly (s=0.017, Delta=0.01, n=45 months) calculations. ([source](https://quant.stackexchange.com/questions/1891/how-much-data-is-needed-to-validate-a-short-horizon-trading-strategy))

### `FIN-095` — broker_feed_tick_subsampling (`PRIMARY`)
- **DON'T:** DO NOT use Interactive Brokers' 250ms real-time or 1-second historical feeds (or treat OTC FX quotes as canonical exchange prints) to record or backtest tick-by-tick microstructure strategies.
- **WHEN:** When capturing ES index futures, ETFs, or currency data for tick-level order-flow, market-depth, or sub-second execution modeling.
- **WHY:** Interactive Brokers' Java API throttles real-time updates to 250ms snapshots and historical bars to 1-second granularity, discarding intra-interval ticks and queue changes, while FX lacks any centralized exchange so quote feeds are venue-subjective rather than true market-wide prints.
- **PROOF:** quant.SE "What broker/feed/APIsetup allows for recording the most accurate data (cheaply)?" documenting IB Java API 250ms real-time / 1-second historical update caps versus true tick-by-tick feeds like DTN IQFeed and the absence of a centralized FX exchange. ([source](https://quant.stackexchange.com/questions/37/what-broker-feed-apisetup-allows-for-recording-the-most-accurate-data-cheaply))

### `FIN-096` — multiple_hypothesis_data_snooping (`PRIMARY`)
- **DON'T:** NEVER rely on single-model cross-validation, AIC, BIC, Mallows' Cp, or a holdout check alone when selecting among multiple candidate strategy families tested on the same historical dataset.
- **WHEN:** When evaluating a pool of candidate trading models, indicators, or parameter families sequentially or simultaneously against the same asset return series.
- **WHY:** Halbert White's data-snooping mechanism shows that reusing one dataset across many hypothesis tests guarantees a high probability that at least one model looks strong on the holdout purely by chance—requiring multiple-testing controls like Benjamini-Hochberg, White's Reality Check, or Romano-Wolf rather than single-model criteria or overly conservative Bonferroni corrections.
- **PROOF:** Halbert White's data-snooping criterion and Hastie-Friedman-Tibshirani "The Elements of Statistical Learning" Ch. 7, alongside Benjamini-Hochberg, White, and Romano-Wolf multiple-testing procedures cited in quant.SE "What are the popular methodologies to minimize data snooping?". ([source](https://quant.stackexchange.com/questions/140/what-are-the-popular-methodologies-to-minimize-data-snooping))

### `FIN-097` — ohlc_next_bar_torture_test (`PRIMARY`)
- **DON'T:** DO NOT simulate multi-day OHLC equity strategies with same-bar signal fills or mid/close prices before verifying survival under the next-bar worst-case torture test.
- **WHEN:** When backtesting multi-day equity holding strategies on minute or daily OHLC bars without tick-level order-book data.
- **WHY:** Executing on the signal bar embeds lookahead bias and favorable intrabar fill assumptions that vanish in live routing; bounding fills on the bar following the signal bar—entering longs at the next bar's high and exiting at its low (and entering shorts at the next bar's low and exiting at its high)—exposes strategies whose edge relies on phantom intrabar fill precision.
- **PROOF:** quant.SE "How to design a custom equity backtester?" "torture test" specification: next-bar high entry / low exit for longs and next-bar low entry / high exit for shorts. ([source](https://quant.stackexchange.com/questions/839/how-to-design-a-custom-equity-backtester))

### `FIN-098` — strategy_eval_worst_loss_margin (`PRIMARY`)
- **DON'T:** DO NOT rank, compare, or size leveraged automated trading strategies using average losing-trade size while omitting worst-case single-trade loss, margin ratios, and capital utilization.
- **WHEN:** When comparing heterogeneous automated strategies (e.g., 1-lot single-currency vs. multi-currency variable-lot or martingale/doubling-up systems) on margin.
- **WHY:** Average loss masks asymmetric tail exposure from position doubling and multi-currency correlation; in live leveraged accounts, the single worst-case loss—not the mean losing trade—triggers the margin call and forces liquidation before long-run expectancy can materialize.
- **PROOF:** quant.SE "Evaluating automated trading strategies: accepted practice" contrasting average losses of losing trades against worst loss ("The latter is what decides the margin call") across varying lot-sizing and doubling-up FX systems. ([source](https://quant.stackexchange.com/questions/2256/evaluating-automated-trading-strategies-accepted-practice))

### `FIN-099` — high_vix_market_timing_breakdown (`PRIMARY`)
- **DON'T:** DO NOT run unattenuated directional market-timing forecasts during high-VIX or uncharted volatility regimes without shrinking exposure toward a cash prior.
- **WHEN:** When deploying regime-dependent return-forecasting models during high-VIX spikes or structural market regimes outside historical training support.
- **WHY:** Although cross-sectional factor models gain explanatory power in bear markets, elevated VIX sharply degrades directional market-factor predictability (market timing) and pushes markets into non-linear uncharted phases where standard forecasting models break down, requiring Bayesian shrinkage toward cash or flat risk.
- **PROOF:** quant.SE "How to build a regime-switching model which knows its own limits?" observation that high VIX degrades market-factor timing predictability and recommendation to apply Bayesian shrinkage toward a cash prior when VIX is high. ([source](https://quant.stackexchange.com/questions/2092/how-to-build-a-regime-switching-model-which-knows-its-own-limits))

### `FIN-100` — out_of_sample_virginal_contamination (`PRIMARY`)
- **DON'T:** NEVER revise, tune, or re-select a strategy based on out-of-sample test results and continue treating that dataset as an out-of-sample validation check.
- **WHEN:** When splitting historical data into training (in-sample) and testing (out-of-sample, at least one-third to one-half of total history) sets during iterative model refinement.
- **WHY:** Revising parameters after observing out-of-sample performance leaks test-set information into model selection and reproduces data-snooping curve-fitting bias; as David Aronson notes, the "virginal status" of out-of-sample data is destroyed the very first time it is used to inform a model change.
- **PROOF:** David Aronson, "Evidence-Based Technical Analysis" (pp. 321-323) on loss of out-of-sample "Virginal status" after one use, and Ernest Chan, "Quantitative Trading" (pp. 53-54) minimum 1/3 test-to-training ratio cited in quant.SE 1480. ([source](https://quant.stackexchange.com/questions/1480/what-is-the-ideal-ratio-of-in-sample-length-to-out-of-sample-length))

### `FIN-101` — gaussian_synthetic_fx_backtest (`PRIMARY`)
- **DON'T:** NEVER estimate parameters for, accept, or reject high-frequency FX trading strategies using synthetic price bars generated from Gaussian noise around a trend.
- **WHEN:** When constructing artificial FX tick or bar series to evaluate algorithmic trading rules or calibrate high-frequency model parameters.
- **WHY:** High-frequency FX return distributions grow increasingly fat-tailed and unstable as sampling intervals shrink, obey power-law scaling laws, and exhibit strong daily and weekly seasonal heteroskedasticity; Gaussian draws erase extreme tail jumps and volatility clustering, invalidating parameter fits and drawdown estimates.
- **PROOF:** "An Introduction to High Frequency Finance" (Ch. 5, p. 122) findings on fat-tailed unstable HF return distributions, scaling laws, and daily/weekly seasonal heteroskedasticity cited in quant.SE "How to generate synthetic FX data for backtesting?". ([source](https://quant.stackexchange.com/questions/1684/how-to-generate-synthetic-fx-data-for-backtesting))

### `FIN-102` — orderbook_replayer_double_liquidity (`PRIMARY`)
- **DON'T:** DO NOT backtest market-making or microstructure strategies on a raw historical order-book replayer without enforcing single-consumption liquidity caps and realistic latency limits.
- **WHEN:** When inserting simulated limit or market orders into recorded historical L2/L3 order-book states to evaluate high-frequency or market-making algorithms.
- **WHY:** An unconstrained replayer lets a strategy consume the same resting historical liquidity multiple times and react faster than live network/exchange latency allows, while omitting adverse reactions from other market participants (including predatory order flow), producing phantom fills and overstated PnL.
- **PROOF:** Robert Almgren "Using a Simulator to Develop Execution Algorithms" sanity limitations (preventing double liquidity removal and unrealistically fast reactions) cited in quant.SE "Backtesting Market Making Strategy or Microstructure Strategy". ([source](https://quant.stackexchange.com/questions/38781/backtesting-market-making-strategy-or-microstructure-strategy))

### `FIN-103` — queue_reactive_vs_future_price_sim (`PRIMARY`)
- **DON'T:** DO NOT evaluate highly liquidity-consuming strategies on a pure Queue-Reactive order-book simulator without accounting for excessive simulated price impact, nor mistake future-price-conditioned simulators for causal live models.
- **WHEN:** When choosing between state-only queue-reactive order-book event models and two-scale historical simulators for aggressive execution or microstructure backtesting.
- **WHY:** In the Queue-Reactive Model (Huang, L, Rosenbaum), conditioning order arrivals solely on current book state causes heavy liquidity-taking orders to over-displace the price far beyond real market impact; conversely, the Two-scale approach (L-Guéant-Razafinimanana) mitigates this only by conditioning arrival rates on historical future price.
- **PROOF:** Comparison of Huang, L, and Rosenbaum "Simulating and Analyzing Order Book Data: The Queue-Reactive Model" (over-moving price under high liquidity consumption) vs. L-Guéant-Razafinimanana "High-Frequency Simulations of an Order Book: a Two-scale Approach" (conditioning on future price) in quant.SE 38781. ([source](https://quant.stackexchange.com/questions/38781/backtesting-market-making-strategy-or-microstructure-strategy))

### `FIN-104` — static_spread_fee_on_adjusted_close (`PRIMARY`)
- **DON'T:** DO NOT proxy bid-ask spreads and execution costs across multi-year equity backtests using a single flat percentage deduction on adjusted close prices.
- **WHEN:** When simulating daily-rebalanced equity or multi-asset portfolios (e.g., DJIA stocks over 2000–2012) using historical adjusted close prices without bid-ask quotes.
- **WHY:** Bid-ask spreads are the dynamic market price of liquidity rather than a fixed brokerage fee—they shift dramatically across asset classes, multi-year liquidity regimes, intraday timing, and order size—and MOC orders frequently execute away from the exact close price unless special contract terms guarantee closing fills.
- **PROOF:** quant.SE "How to account for transaction costs in a simulated market environment?" analysis of why a flat 0.2% fee on 2000-2012 DJIA adjusted closes mismodels liquidity-driven spreads and Market-on-Close execution variance. ([source](https://quant.stackexchange.com/questions/3573/how-to-account-for-transaction-costs-in-a-simulated-market-environment))

### `FIN-105` — ohlc_analytic_eod_slippage_blindspot (`PRIMARY`)
- **DON'T:** DO NOT estimate end-of-day execution slippage analytically from daily OHLC bars or a uniform per-trade penalty without modeling intraday momentum and order-book aggression.
- **WHEN:** When backtesting EOD execution on free Yahoo/Google daily OHLC data using limit or market-on-close orders.
- **WHY:** Daily OHLC bars erase the intraday price action and book depth needed to distinguish execution slippage (cost above mid) from tracking slippage (fill vs. close); attempting to buy near the close during upward intraday momentum forces aggressive order enrichment deep into the ask book, creating asymmetric slippage that flat penalties or OHLC formulas miss.
- **PROOF:** quant.SE "How to simulate slippage" breakdown of execution vs. tracking slippage, EOD book-crossing enrichment vs. standing-order tracking error, and failure of analytic OHLC slippage models under upward vs. downward momentum. ([source](https://quant.stackexchange.com/questions/1264/how-to-simulate-slippage))

### `FIN-106` — short_selling_recall (`PRIMARY`)
- **DON'T:** NEVER hold short equity positions in heavily shorted stocks assuming you control when to cover the borrowed shares
- **WHEN:** Shorting equities with elevated short interest where float availability can tighten rapidly
- **WHY:** Brokers and clearing houses owe zero leeway on share loans and can recall borrowed stock at any moment; if buyers corner the float, forced buy-ins compel covering at arbitrary squeeze prices while borrow interest accrues.
- **PROOF:** GameStop (GME) short squeeze above $300 where retail buying cornered float and forced short buy-ins ([source](https://money.stackexchange.com/questions/135411/can-someone-explain-the-gme-short-squeeze-situation-to-a-non-stock-trader))

### `FIN-107` — startup_equity_dilution (`PRIMARY`)
- **DON'T:** DO NOT accept startup equity or minority shares while surrendering voting rights without explicit anti-dilution protections
- **WHEN:** Holding minority stock or employee options in a private corporation or acquisition-driven company
- **WHY:** Private corporations face lighter SEC regulation than listed firms, and a 50%+1 voting majority can legally authorize new share issuances or structured buyouts that dilute non-voting minority ownership stakes toward zero.
- **PROOF:** Eduardo Saverin dilution in Facebook Inc. combined with a buyout and dot-com bubble stock-issuance delistings ([source](https://money.stackexchange.com/questions/10904/if-a-startup-can-always-issue-new-shares-what-value-is-there-to-stocks-options))

### `FIN-108` — short_volatility_tail_risk (`PRIMARY`)
- **DON'T:** NEVER sell naked straddles or naked strangles instead of butterflies or iron condors to bet on price stagnation
- **WHEN:** Structuring neutral, range-bound options trades expecting low realized volatility before expiration
- **WHY:** Naked short straddles and strangles retain open-ended risk past strike plus or minus credit received, whereas adding outer long wings (butterfly or iron condor) caps worst-case loss at a defined strike width.
- **PROOF:** Practitioner comparison of uncovered short straddle/strangle tail losses against wing-hedged iron condors and butterflies ([source](https://money.stackexchange.com/questions/130340/how-do-i-bet-that-a-stock-price-will-not-move))

### `FIN-109` — option_expiration_liquidity (`PRIMARY`)
- **DON'T:** NEVER hold out-of-the-money options into the final day expecting to exit via an open-market salvage sale
- **WHEN:** Holding OTM option contracts within roughly one day of expiration after the underlying failed to cross the strike
- **WHY:** Near-expiry OTM options commonly lose all market-maker and buyer demand, leaving $0.00 bids so you cannot sell to close even for $0.01 and must absorb 100% premium expiration loss.
- **PROOF:** OTM call contracts one day before expiration failing to fill even at $0.01 due to empty bid books ([source](https://money.stackexchange.com/questions/98422/my-out-of-the-money-call-options-are-near-expiration-and-wont-sell-in-the-open))

### `FIN-110` — mna_equity_vesting (`PRIMARY`)
- **DON'T:** DO NOT assume unvested RSUs or employee stock options will automatically accelerate or vest identically upon an acquisition
- **WHEN:** Evaluating compensation or buyout outcomes while holding unvested RSUs or employee options in an acquired public firm
- **WHY:** Only negotiated Change-in-Control (CIC) provisions in the original grant agreement guarantee immediate vesting; standard employee grants are frequently converted at the deal price onto a new schedule with adjusted units and strikes.
- **PROOF:** M&A employee grant treatment split between executive Change-in-Control (CIC) clauses and regular schedule conversion ([source](https://money.stackexchange.com/questions/1465/what-typically-happens-to-unvested-stock-during-an-acquisition))

### `FIN-111` — dividend_capture_arbitrage (`PRIMARY`)
- **DON'T:** NEVER execute a naive dividend-capture trade by buying shares right before ex-dividend and selling immediately after
- **WHEN:** Trading equities around an announced dividend ex-date expecting risk-free cash yield on top of constant share price
- **WHY:** On the ex-dividend open, the exchange price adjusts downward by the dividend cash outflow, leaving the shareholder with unchanged pre-tax total value rather than free arbitrage profit.
- **PROOF:** Nokia (NOK) closing at 9.31 before a 5% dividend and automatically opening at 8.86 on the ex-dividend date ([source](https://money.stackexchange.com/questions/8165/please-explain-the-relationship-between-dividend-amount-stock-price-and-option))

### `FIN-112` — mna_option_settlement (`PRIMARY`)
- **DON'T:** NEVER hold options through a pending all-cash corporate buyout without verifying exchange special settlement rules and exercise deadlines
- **WHEN:** Holding long-dated OTM or ITM equity options on a target company undergoing an all-cash acquisition
- **WHY:** In an all-cash buyout, target shares cease to exist rather than converting into acquirer options, pinning stock near the deal price so higher strikes expire worthless while ITM holders risk missing broker/CBOE special exercise cutoffs.
- **PROOF:** Google all-cash acquisition of Motorola ($38 buyout example stranding $40 calls vs $30 calls) and CBOE special settlement rules ([source](https://money.stackexchange.com/questions/10277/what-happens-to-options-if-a-company-is-acquired-bought-out))

### `FIN-113` — deep_itm_option_exit (`PRIMARY`)
- **DON'T:** DO NOT exercise a profitable in-the-money call option early to take profits when you can sell to close at or above parity
- **WHEN:** Closing a long call that has moved deep ITM before expiration when bid prices reflect full intrinsic parity
- **WHY:** Exercising forfeits remaining time value and requires full cash or margin to hold 100 shares per contract with extra commissions, whereas STC captures intrinsic plus time value unless bids trade below parity—and holding at delta ~1.00 exposes gains 1:1 to reversal.
- **PROOF:** August $27 call bought at $0.80 rising to $8.00 intrinsic ($7.20 net) at $35 stock price with delta near 1.00 ([source](https://money.stackexchange.com/questions/96320/a-beginner-question-on-call-option))

### `FIN-114` — cash_secured_put_assignment (`PRIMARY`)
- **DON'T:** NEVER write put options as a share-acquisition discount strategy unless you are prepared for early assignment and losses below effective cost
- **WHEN:** Selling American-style puts below spot price to collect premium while targeting share ownership
- **WHY:** Put buyers can exercise early anytime before expiry, forcing you to buy 100 shares at the full strike price even if the market drops far beneath strike minus premium, capping gain at the premium while downside remains unbuffered.
- **PROOF:** Writing $20 puts for $2.00 premium on a $25 stock obligating a $2,000 purchase even if shares crash below $18.00 ([source](https://money.stackexchange.com/questions/730/how-can-put-options-be-used-to-buy-shares-at-a-lower-price))

### `FIN-115` — long_put_cost_drag (`PRIMARY`)
- **DON'T:** DO NOT buy standalone put options to express a modest short thesis without verifying the underlying drop required to overcome premium cost
- **WHEN:** Expressing a bearish directional view on volatile equities where implied volatility prices rich put premiums
- **WHY:** Unlike short sales that profit on small price declines, long puts impose a steep upfront insurance cost—requiring the stock to fall substantially (e.g., 20% in the TSLA comparison) just to reach breakeven.
- **PROOF:** TSLA put-vs-short comparison where put option cost consumed ~20% of total zero-bound short profit ([source](https://money.stackexchange.com/questions/96889/why-do-speculators-short-sell-a-stock-when-they-wish-to-go-short-rather-than-pu))

### `FIN-116` — special_dividend_early_exercise (`PRIMARY`)
- **DON'T:** NEVER hold short deep-in-the-money American call positions across an ex-dividend date for a large special cash dividend
- **WHEN:** Trading or shorting deep-ITM American call options or spreads immediately before a large special dividend ex-date
- **WHY:** Call holders who exercise before the ex-date capture the cash dividend (e.g., $2/share on an 8% DISH payout) ahead of the ex-dividend share drop, triggering mass early exercise, overnight open-interest collapse, and assignment on short call legs.
- **PROOF:** DISH 1/21/2012 $5/$2.5c credit spread dropping from 52,000 hourly volume and ~550 OI to dead overnight on 2011-11-15 $2/share special ex-dividend ([source](https://money.stackexchange.com/questions/129670/how-is-it-possible-that-these-deep-itm-stock-options-on-dish-went-from-52-000-vo))

### `FIN-117` — futures_gap_debt_risk (`PRIMARY`)
- **DON'T:** NEVER assume a stop-loss order caps your maximum loss to posted account equity when trading leveraged futures contracts
- **WHEN:** Holding leveraged index or commodity futures positions across volatile market sessions or overnight gaps
- **WHY:** Futures carry no structural risk limiter; a sharp gap up or down executes past your resting stop-loss price, wiping out deposited margin capital and leaving you legally liable for deficit debt.
- **PROOF:** CFTC-regulated futures leverage analysis showing large gaps blowing past stops into negative account debt ([source](https://money.stackexchange.com/questions/131073/why-are-options-more-popular-than-futures-among-retail-investors))

### `FIN-118` — black_scholes_american_pricing (`PRIMARY`)
- **DON'T:** DO NOT use the standard European Black-Scholes formula unmodified to value American-style options or stocks paying known discrete cash dividends
- **WHEN:** Pricing equity options with continuous early-exercise rights or near-term known dollar cash dividend payouts
- **WHY:** Closed-form Black-Scholes assumes point-in-time European settlement and proportional dividends, omitting early-exercise value and discrete cash dividend drops that require binomial lattices, finite-difference grids, or American adjustments.
- **PROOF:** Black-Scholes European point-in-time derivation vs Merton early-exercise tweaks and lattice/grid methods for discrete cash dividends ([source](https://money.stackexchange.com/questions/8898/does-the-black-scholes-model-apply-to-american-style-options))

### `FIN-119` — naked_call_asymmetry (`PRIMARY`)
- **DON'T:** NEVER treat selling naked call options as carrying risk mechanics comparable to selling naked put options
- **WHEN:** Writing uncovered short options on equities capable of multi-hundred-percent upward moves
- **WHY:** Equities cannot fall below $0, capping naked put losses at roughly 100% of strike value, whereas stocks can rally 100% to 1000%+ above strike, exposing naked call sellers and their clearing brokers to unbounded losses.
- **PROOF:** INO $10 naked call unlimited upside loss profile contrasted with $10 naked put loss bounded at zero equity value ([source](https://money.stackexchange.com/questions/124650/why-do-some-brokers-allow-selling-naked-put-options-but-not-naked-call-options))

### `FIN-122` — financial_ml_data_engineering (`PRIMARY`)
- **DON'T:** DO NOT treat messy, interconnected financial market data as a clean, independent textbook machine learning problem.
- **WHEN:** Applying standard off-the-shelf supervised ML pipelines and statistical assumptions to financial time series.
- **WHY:** Financial observations are noisy, non-stationary, and deeply interconnected rather than clean i.i.d. textbook samples, causing standard ML training and cross-validation pipelines to overfit artifacts and fail to earn a dollar in live production.
- **PROOF:** A Human in the Loop summary of Marcos Lopez de Prado's 'Advances in Financial Machine Learning' identifying 'mistaken identity' as one of the three core sins causing multi-million dollar quant ML projects to fail. ([source](https://www.youtube.com/watch?v=BrVwYJ8oo4Q))

### `FIN-123` — alternative_data_alpha (`PRIMARY`)
- **DON'T:** DO NOT expect durable predictive alpha from clean, off-the-shelf market data that every competing quant team already possesses.
- **WHEN:** Sourcing datasets for systematic alpha generation in crowded quantitative markets.
- **WHY:** Clean standardized datasets are universally accessible and already priced in by competitors, whereas genuine predictive edge typically resides in messy alternative datasets whose ingestion and cleaning make data teams miserable.
- **PROOF:** A Human in the Loop summary of Marcos Lopez de Prado's 'Advances in Financial Machine Learning' noting that easy clean data is commoditized while real edge hides in messy satellite images, shipping manifests, and web searches. ([source](https://www.youtube.com/watch?v=BrVwYJ8oo4Q))

### `FIN-124` — strategy_parameter_overfitting (`PRIMARY`)
- **DON'T:** DO NOT keep stacking ad-hoc rule parameters—such as shifting a 20-day high to 23 days, adding a 4% stop, and skipping Mondays except in March—to bend a backtest upward.
- **WHEN:** Refining entry triggers, stop-loss thresholds, and calendar filters while inspecting historical equity curves.
- **WHY:** Each added degree of freedom bends the simulated equity curve closer to past noise just like adding epicycles draws an arbitrary shape, producing a fragile historical fit that immediately diverges on the next out-of-sample data point.
- **PROOF:** Ancient Alpha ('Why Your Perfect Backtest May Fail') comparing extra trading rules and filter settings to Ptolemy's epicycles that can eventually draw an owl while learning nothing about the underlying market. ([source](https://www.youtube.com/watch?v=A5ALW6dFmjA))

### `FIN-125` — backtest_regime_selection (`PRIMARY`)
- **DON'T:** NEVER evaluate or compare style strategies like momentum versus defensive stocks over a hand-picked historical date window that favors a single market regime.
- **WHEN:** Selecting start and end dates for backtesting or benchmarking factor and style-based trading strategies.
- **WHY:** Choosing the evaluation dates effectively pre-selects the winning strategy by regime rather than measuring true edge, fooling the researcher into deploying a regime-dependent bet that breaks when market weather shifts.
- **PROOF:** Ancient Alpha ('Why Your Perfect Backtest May Fail') demonstrating that testing momentum on a good year makes it look like a genius while testing defensive stocks on a bad year makes defensive look superior. ([source](https://www.youtube.com/watch?v=A5ALW6dFmjA))

### `FIN-127` — alpha_decay_crowding (`PRIMARY`)
- **DON'T:** DO NOT assume pre-publication backtest returns of an academic factor or return-predicting anomaly will persist unchanged once published.
- **WHEN:** Implementing or sizing capital for trading strategies derived from published financial papers or known anomalies.
- **WHY:** Unlike planets, market participants read research and crowd into published signals while initial statistical luck mean-reverts, cutting average out-of-sample returns by over 50% after publication.
- **PROOF:** Ancient Alpha ('Why Your Perfect Backtest May Fail', part 2) citing research tracking 97 published return-predicting patterns whose average return dropped by more than half post-publication. ([source](https://www.youtube.com/watch?v=A5ALW6dFmjA))

### `FIN-128` — backtest_sanity_diagnostics (`PRIMARY`)
- **DON'T:** NEVER deploy a systematic strategy whose multi-year backtest shows zero losing years without treating its smoothness as an overfitting red flag.
- **WHEN:** Auditing an equity curve that climbs smoothly like a staircase with no significant annual drawdowns before committing live capital.
- **WHY:** Genuine market edges experience unfavorable regimes and losing years; a spotless backtest almost always indicates excessive curve-fitting or data leakage that collapses as soon as live market data arrives.
- **PROOF:** Ancient Alpha ('Why Your Perfect Backtest May Fail', part 2) warning that almost every real strategy has bad years and a backtest with none likely found 'an owl' rather than real edge. ([source](https://www.youtube.com/watch?v=A5ALW6dFmjA))

### `FIN-130` — backtest_code_architecture (`PRIMARY`)
- **DON'T:** NEVER collapse data loading, signal generation, position sizing, cost-adjusted return calculation, and evaluation into clever one-line expressions in backtest code.
- **WHEN:** Implementing vectorized or script-based backtesting engines in Python, NumPy, or Pandas.
- **WHY:** Entangling pipeline stages obscures subtle alignment and indexing bugs—especially optimistic look-ahead errors—that survive researcher selection precisely because they make the equity curve look attractive.
- **PROOF:** hander quant ('Why Almost Every Backtest Lies: Build an Honest Backtest in Python') warning that mixing the five backtest building blocks into one clever line hides optimistic bugs. ([source](https://www.youtube.com/watch?v=mzXxkAdfswE))

### `FIN-136` — value_portfolio_construction (`PRIMARY`)
- **DON'T:** DO NOT structure a portfolio solely to maximize upside participation without stress-testing for survival through severe downside scenarios.
- **WHEN:** When sizing positions and allocating capital across an investment portfolio before late-cycle drawdowns arrive.
- **WHY:** Concentrating purely on upside narratives leaves the portfolio unable to survive cyclical contractions, wiping out compounding capital during inevitable downturns instead of preserving survival to capture recovery upside.
- **PROOF:** Mr.Multibagger (Ryan and Taezun, Ep. 10 on Howard Marks) emphasizing that portfolio architecture must survive downside scenarios while preserving upside participation. ([source](https://www.youtube.com/watch?v=h5oxjj6m2pA))

### `FIN-138` — investment_time_horizon_arbitrage (`PRIMARY`)
- **DON'T:** DO NOT anchor an investment thesis on the 3-to-6-month short-term narrative that market sentiment is already trading on.
- **WHEN:** When evaluating a crowded equity whose near-term catalysts are heavily debated across consensus commentary.
- **WHY:** Market sentiment clusters heavily inside a 3-to-6-month window, meaning near-term narratives are rapidly priced in; failing to separate current sentiment from longer-term outcomes eliminates your edge and leaves you with crowd returns.
- **PROOF:** Mr.Multibagger (Taezun and Ryan, Ep. 10 on Howard Marks) observing that market sentiment concentrates in a 3-to-6-month span and edge requires looking past what the crowd focuses on in the moment. ([source](https://www.youtube.com/watch?v=h5oxjj6m2pA))

### `FIN-139` — market_cycle_forecasting (`PRIMARY`)
- **DON'T:** DO NOT extrapolate current boom or bust conditions linearly as permanent regimes rather than cyclical phases.
- **WHEN:** When underwriting businesses or sectors during prolonged expansions or contractions and gauging cycle positioning.
- **WHY:** Because most economic and market trends prove cyclical, treating late-stage peak earnings or trough distress as permanent causes investors to overpay at cycle tops and capitulate near cycle bottoms.
- **PROOF:** Mr.Multibagger (Ryan, Ep. 10 on Howard Marks) citing Marks' Rule #1 that most things prove to be cyclical and stressing diagnosis of early, mid, and late stages. ([source](https://www.youtube.com/watch?v=h5oxjj6m2pA))

### `FIN-140` — macro_and_crisis_risk_modeling (`PRIMARY`)
- **DON'T:** NEVER rely on Efficient Market Hypothesis or rational-actor mathematical models to assume market prices remain smoothly calibrated under stress.
- **WHEN:** When building risk assumptions or evaluating asset mispricings under the premise that markets price all known information accurately.
- **WHY:** Smooth equilibrium models assume rational behavior, but real-world markets are driven by emotional human beings; during crises like the dot-com bust or Lehman collapse, rational curves shatter violently into chaotic panic and extreme mispricing.
- **PROOF:** Alpha Byte analysis of Howard Marks contrasting Chicago School Efficient Market Hypothesis models against the dot-com bubble burst and Lehman Brothers collapse. ([source](https://www.youtube.com/watch?v=Sat4rP2kza4))

### `FIN-142` — value_investing_process_architecture (`PRIMARY`)
- **DON'T:** DO NOT rely on a single magic formula or isolated screen to produce repeatable risk-adjusted outperformance across market cycles.
- **WHEN:** When designing a repeatable investment framework intended to outperform across booms, busts, and bear markets.
- **WHY:** No single shortcut survives shifting cycle psychology and valuation regimes; escaping median returns without relying on luck requires an interconnected architecture of principles spanning risk, psychology, and price.
- **PROOF:** Alpha Byte breakdown of Howard Marks' four-decade track record explaining he rejected any single magic formula in favor of 21 interconnected philosophical principles. ([source](https://www.youtube.com/watch?v=Sat4rP2kza4))

### `FIN-143` — consensus_expectation_investing (`PRIMARY`)
- **DON'T:** NEVER buy a stock solely because the company has surging profits and a great product without checking what the stock price already reflects.
- **WHEN:** When analyzing widely admired market leaders whose strong profit growth and product quality are obvious to the consensus.
- **WHY:** When everyone already knows a company is great, the stock price is bid up to reflect that greatness; matching surface-level consensus logic mathematically caps expected returns at strictly average or worse.
- **PROOF:** Alpha Byte breakdown of Howard Marks' first-level vs. second-level thinking trap on companies with surging profits and great products. ([source](https://www.youtube.com/watch?v=Sat4rP2kza4))

### `FIN-147` — contrarian_expectation_arbitrage (`PRIMARY`)
- **DON'T:** DO NOT bet against or avoid a stock solely because an upcoming or reported quarter is objectively weak without first quantifying consensus expectations.
- **WHEN:** When evaluating an out-of-favor stock where widespread consensus expects severe fundamental deterioration or a terrible quarter.
- **WHY:** Asset prices move on actual outcomes relative to priced-in consensus expectations rather than absolute quality; if the market already prices in a terrible quarter and results are merely mildly bad, the positive surprise drives the stock higher.
- **PROOF:** AlphaBrief Daily demonstrating how determining consensus reveals why a "mildly bad" quarter lifts a stock when everyone expected a "terrible" quarter. ([source](https://www.youtube.com/watch?v=-Lrz7yxzv1k))

### `FIN-148` — institutional_cash_vs_repo_collateral (`PRIMARY`)
- **DON'T:** DO NOT leave large institutional cash pools in unsecured bank deposits when government bonds and repo funding are available.
- **WHEN:** Managing large institutional cash reserves where bank solvency risk and idle deposit opportunity cost are material.
- **WHY:** Keeping large sums on deposit forces you to forfeit bond yield and trust the bank not to go bust, whereas holding government bonds as repo collateral preserves bond yield while avoiding unsecured deposit credit exposure.
- **PROOF:** HN veteran wcoenen in "Repo Blowup Was Fueled by Big Banks and Hedge Funds, BIS Says" (#21742702), explaining that borrowers hold government bonds instead of bank deposits to earn bond yield and avoid trusting a bank not to go bust. ([source](https://news.ycombinator.com/item?id=21742702))

### `FIN-149` — sovereign_bond_repo_liquidity (`PRIMARY`)
- **DON'T:** DO NOT assume a shutdown in the multi-trillion-dollar repo market will remain isolated from government bond prices.
- **WHEN:** Assessing sovereign bond liquidity and Treasury funding risk during periods of severe repo market stress.
- **WHY:** Because borrowers hold government bonds largely to pledge as repo collateral, a repo market shutdown eliminates their collateral utility, triggering widespread bond dumping across trillions in contracts and causing a catastrophic surge in government borrowing costs.
- **PROOF:** HN veteran wcoenen in "Repo Blowup Was Fueled by Big Banks and Hedge Funds, BIS Says" (#21742702), noting that trillions in outstanding repo contracts link a repo shutdown directly to mass government bond dumping and borrowing-cost spikes. ([source](https://news.ycombinator.com/item?id=21742702))

### `FIN-150` — money_market_rate_spike_lending (`PRIMARY`)
- **DON'T:** DO NOT count on capturing sustained windfall yields from short-term repo rate spikes by sitting on the sidelines in cash.
- **WHEN:** Holding uninvested liquidity on the sidelines to profit from acute money-market funding squeezes.
- **WHY:** When short-term funding rates spike above policy targets, the Fed intervenes directly with overnight and term repo lending to tamp down short-term rates, eliminating the profit opportunity for private institutions waiting on the sidelines.
- **PROOF:** HN commentators undersuit and NovemberWhiskey in "Repo Blowup Was Fueled by Big Banks and Hedge Funds, BIS Says" (#21742702), describing how Fed overnight and term repo lending tamps down short-term rate spikes that sideline lenders hoped to monetize. ([source](https://news.ycombinator.com/item?id=21742702))

### `FIN-151` — fed_liquidity_balance_sheet_analysis (`PRIMARY`)
- **DON'T:** DO NOT conflate Fed overnight and term repo operations with Treasury-bill reserve management operations when projecting balance-sheet growth.
- **WHEN:** Analyzing Federal Reserve money-market interventions to gauge bank reserve expansion and central-bank balance-sheet growth.
- **WHY:** Overnight and term repo operations are short-term tools to hit policy target rates and do not cause significant balance-sheet growth, whereas reserve management operations buy Treasury bills and roll them at maturity, persistently expanding reserves and the Fed balance sheet.
- **PROOF:** HN practitioner NovemberWhiskey in "Repo Blowup Was Fueled by Big Banks and Hedge Funds, BIS Says" (#21742702), citing NY Fed operating policy to distinguish rolling T-bill reserve management from non-expansionary short-term repo operations. ([source](https://news.ycombinator.com/item?id=21742702))

### `FIN-155` — quant_fair_value_interpretation (`PRIMARY`)
- **DON'T:** NEVER treat option fair value as a point forecast of the single future market price that will actually occur
- **WHEN:** Computing, quoting, or explaining model fair value for an option or contingent contract on a derivatives trading desk
- **WHY:** Fair value is the timing-adjusted average payoff across all possible future outcomes rather than a prediction of tomorrow's realized price; confusing fair value with a directional forecast causes traders to misread optionality value and mismanage risk.
- **PROOF:** Durga Analytics ("What a Front-Office Quant Actually Does | Price a Gas Option in Python | Ch 1") identifies this as the mistake that trips up almost every beginner, contrasting point prediction against pricing as an average across many possible futures. ([source](https://www.youtube.com/watch?v=ZZotfE6ap38))

### `FIN-156` — options_desk_instinct_quoting (`PRIMARY`)
- **DON'T:** DO NOT let a trader quote multi-period daily optionality on market instinct instead of running a quantitative valuation within the live call window
- **WHEN:** A client waits on a live call (e.g., a 6-minute window) for a quote on a multi-million pound annual strip of daily energy options
- **WHY:** The value of daily optionality depends on daily price distributions, sharp jumps, and cumulative exercise rights that cannot be solved on instinct; missing the fair price by even a few percent either loses the deal to a rival or locks the desk into losing money every day for a year.
- **PROOF:** Durga Analytics ("What a Front-Office Quant Actually Does | Price a Gas Option in Python | Ch 1") illustrates this with Northstar Energy's 6-minute live client call on a multi-million pound 365-day NBP deal at 45% annualized volatility, where human instinct fails and a few percent error causes a year-long daily loss. ([source](https://www.youtube.com/watch?v=ZZotfE6ap38))

### `FIN-157` — monte_carlo_quote_margining (`PRIMARY`)
- **DON'T:** NEVER turn raw simulation fair value directly into a client quote without separating simulation noise from model-assumption uncertainty and adding protective margin
- **WHEN:** Converting Monte Carlo option pricing output (e.g., with 45% assumed gas volatility) into an executable client quote on a trading desk
- **WHY:** Monte Carlo standard error and confidence intervals only measure sampling variance for fixed inputs, not error in the volatility or curve assumptions themselves; quoting raw expected fair value without margining assumption uncertainty leaves the desk uncompensated when market inputs are wrong.
- **PROOF:** Durga Analytics ("What a Front-Office Quant Actually Does | Price a Gas Option in Python | Ch 1") emphasizes separating Monte Carlo simulation uncertainty from assumption uncertainty and keeping extra protective margin because model inputs and forecasts themselves can be wrong. ([source](https://www.youtube.com/watch?v=ZZotfE6ap38))

### `FIN-158` — energy_equity_model_transfer (`PRIMARY`)
- **DON'T:** DO NOT apply textbook banking Black-Scholes-Merton equity, bond, or FX pricing assumptions unmodified to physical gas and power contracts
- **WHEN:** Building or adapting quantitative option pricing models for physical natural gas (e.g., NBP, TTF) and traded power desks
- **WHY:** Classic 1970s Black-Scholes-Merton models were engineered for financial shares, bonds, and currencies, whereas physical gas and power exhibit daily delivery windows, physical scheduling quirks, and contract structures that break unmodified financial-asset formulas.
- **PROOF:** Durga Analytics ("What a Front-Office Quant Actually Does | Price a Gas Option in Python | Ch 1") explains that energy borrowed finance's core pricing seed after European gas and power markets opened in the 1990s–2000s, then had to rebuild much of the toolkit because physical energy breaks textbook finance. ([source](https://www.youtube.com/watch?v=ZZotfE6ap38))

### `FIN-159` — trading_desk_separation_of_duties (`PRIMARY`)
- **DON'T:** NEVER allow the front-office trader who executes a deal or the quant who builds the pricing model to approve the model or set official P&L marks
- **WHEN:** Operating a risk-taking derivatives desk across deal execution, daily mark-to-market valuation, P&L booking, and model governance
- **WHY:** If the same person agreeing trades can also mark official values, book P&L, and approve the pricing model, valuation mistakes and hidden losses can be concealed for months without independent checks against external market sources and risk limits.
- **PROOF:** Durga Analytics ("What a Front-Office Quant Actually Does | Price a Gas Option in Python | Ch 1") outlines the three-layer front/middle/back-office separation of duties where independent model validation approves models, product control verifies official marks, and market risk enforces limits. ([source](https://www.youtube.com/watch?v=ZZotfE6ap38))

### `FIN-160` — quant_model_latency_vs_auditability (`PRIMARY`)
- **DON'T:** DO NOT ship a trading model that either takes too long for live desk quoting or cannot be transparently explained to independent model validation
- **WHEN:** Designing and deploying production pricing models serving both live front-office quoting and middle-office risk/validation teams
- **WHY:** A slow theoretical model misses live trader quote windows and gets bypassed on the desk, whereas an opaque model without clear assumptions, tests, sensitivities, and documented limitations gets rejected by independent model validation and product control.
- **PROOF:** Durga Analytics ("What a Front-Office Quant Actually Does | Price a Gas Option in Python | Ch 1") explicitly states that a model pleasing traders yet unexplainable to validation will not survive, while a theoretically perfect model too slow for the trader will never be used. ([source](https://www.youtube.com/watch?v=ZZotfE6ap38))

### `FIN-161` — derivatives_trade_booking_and_settlement (`PRIMARY`)
- **DON'T:** DO NOT treat an agreed and accurately priced derivatives deal as complete until operations confirms, physically schedules, and settles it in back-office systems
- **WHEN:** Finalizing a physical energy or structured options deal after front-office traders and clients agree on a quant-calculated price
- **WHY:** Without clean trade representations flowing through product control into back-office operations and finance, deals fail trade confirmation, physical gas/power scheduling, cash settlement, accounting, and regulatory reporting, leaving the desk exposed to operational failure.
- **PROOF:** Durga Analytics ("What a Front-Office Quant Actually Does | Price a Gas Option in Python | Ch 1") states that "a gas deal priced perfectly that's never confirmed, scheduled or settled is just a conversation" and requires structured trade representations that operations and finance can book and settle. ([source](https://www.youtube.com/watch?v=ZZotfE6ap38))

### `FIN-053` — asset_liability_management (`ENCYC`)
- **DON'T:** NEVER fund surging, flight-risk commercial deposits with long-term fixed-rate securities parked in hold-to-maturity (HTM) accounting to chase yield during a low-rate cycle.
- **WHEN:** A commercial bank experiencing rapid deposit inflows during low interest rates while serving clients whose cash burn and liquidity needs rise when monetary policy tightens.
- **WHY:** Rate hikes attack both sides of the balance sheet simultaneously: they slash the market value of long-duration HTM bonds while raising depositors' borrowing costs, forcing cash withdrawals that compel the bank to sell depreciated securities and crystallize hidden unrealized losses.
- **PROOF:** Silicon Valley Bank dramatically increased long-term securities holdings from 2021 using hold-to-maturity accounting; as the Federal Reserve raised interest rates in 2022–2023, bond market values dropped sharply while higher borrowing costs pushed clients to withdraw cash, forcing SVB to sell >$21 billion in securities and culminating in its March 10, 2023 failure—the third-largest bank failure in U.S. history. ([source](https://en.wikipedia.org/wiki/Collapse_of_Silicon_Valley_Bank))

### `FIN-054` — bank_liquidity_crisis_management (`ENCYC`)
- **DON'T:** DO NOT publicly announce a multibillion-dollar distressed securities sale alongside an emergency equity raise to cover depositor withdrawals without locked-in liquidity backstops.
- **WHEN:** A bank sitting on large unrealized bond losses with a concentrated, tightly networked depositor base facing accelerating cash withdrawals.
- **WHY:** Publicly pairing realized asset-sale losses with emergency stock dilution signals acute balance-sheet impairment to sophisticated depositors and investors, triggering coordinated panic and an instant bank run before new capital can settle.
- **PROOF:** On March 8, 2023, SVB announced it had sold over $21 billion in securities, borrowed $15 billion, and would hold an emergency sale of treasury stock to raise $2.25 billion; paired with warnings from prominent Silicon Valley investors, the announcement triggered a bank run that killed SVB two days later on March 10, 2023. ([source](https://en.wikipedia.org/wiki/Collapse_of_Silicon_Valley_Bank))

### `FIN-056` — counterparty_credit_risk (`ENCYC`)
- **DON'T:** DO NOT extend total return swap or derivative margin financing to a client without visibility into their aggregate concentrated single-stock exposure across competing lenders.
- **WHEN:** A global investment bank underwriting bilateral swap leverage for a large family office or fund capable of mirroring identical concentrated equity bets across peer prime brokers.
- **WHY:** Without cross-dealer visibility, each lender underestimates total position size relative to market depth; when prices drop and every broker calls margin at once, collateral liquidation collapses market prices and turns bilateral swaps into unrecovered credit losses.
- **PROOF:** Lending banks including Credit Suisse, Nomura Holdings, Goldman Sachs, and Morgan Stanley had Archegos's high concentrated exposure hidden from them via total return swaps, leaving them exposed to simultaneous March 26, 2021 margin-call defaults when Archegos's concentrated trades in ViacomCBS, Baidu, Vipshop, and Farfetch turned. ([source](https://en.wikipedia.org/wiki/Archegos_Capital_Management))

### `FIN-057` — distressed_position_liquidation (`ENCYC`)
- **DON'T:** DO NOT liquidate massive uncovered equity-index derivative books via panic closeouts over a 3-day window directly into a sharp market sell-off.
- **WHEN:** Unwinding billions in uncovered Delta One equity-index positions during an acute broad-market index downturn.
- **WHY:** Dumping oversized directional exposure in a compressed 3-day window into an already falling market maximizes adverse market impact and slippage, locking in multi-billion-euro losses instead of staging an orderly unwind.
- **PROOF:** Beginning January 21, 2008 during a large drop in equity indices, Société Générale closed out positions attributed to Jérôme Kerviel over three days of trading and lost approximately €4.9 billion, with Kerviel contending the losses were caused by the bank's panic selling. ([source](https://en.wikipedia.org/wiki/2008_Soci%C3%A9t%C3%A9_G%C3%A9n%C3%A9rale_trading_loss))

### `FIN-060` — hedge_fund_capital_allocation (`ENCYC`)
- **DON'T:** NEVER pivot a multi-strategy hedge fund's core capital allocation into a single volatile commodity futures desk on the back of a one-off supply-shock windfall.
- **WHEN:** A diversified fund (e.g., convertible arbitrage with multi-billion AUM) reallocates dominant risk budget to a single trader/commodity desk after an exogenous physical-disruption windfall.
- **WHY:** Treating a supply-shock windfall as repeatable alpha destroys portfolio diversification and concentrates firm equity in one volatile futures market, allowing a single adverse move to wipe out over two-thirds of total AUM.
- **PROOF:** Multi-strategy hedge fund Amaranth Advisors (historically anchored in convertible arbitrage, peaking at $9.2 billion AUM) shifted its emphasis to energy trading in 2004–2005 after trader Brian Hunter made an estimated $1 billion on rising energy prices following Hurricane Katrina, then collapsed in September 2006 after losing over $6 billion on natural gas futures. ([source](https://en.wikipedia.org/wiki/Amaranth_Advisors))

### `FIN-062` — leverage_and_macro_risk (`ENCYC`)
- **DON'T:** NEVER apply extreme fund leverage to positions exposed to regional or sovereign financial crises on the strength of multi-year historical returns and theoretical pricing models.
- **WHEN:** Operating a quantitative or arbitrage hedge fund after 2–3 years of high model-backed returns when portfolios retain leveraged exposure to emerging-market or sovereign crisis contagion.
- **WHY:** Extreme leverage compresses the equity buffer against correlated crisis shocks; a single macro regime break wipes out years of compounded returns within months and forces systemic counterparty contagion across lending banks.
- **PROOF:** Long-Term Capital Management, whose board included Black–Scholes Nobel laureates Myron Scholes and Robert C. Merton, posted ~21%, 43%, and 41% annual returns in its first three years before losing $4.6 billion in under four months in 1998 from high leverage combined with exposure to the 1997 Asian and 1998 Russian financial crises, requiring a $3.6 billion bailout from 14 banks brokered by the Federal Reserve Bank of New York. ([source](https://en.wikipedia.org/wiki/Long-Term_Capital_Management))

## Tier B — Behavioral, Cognitive & Social Mechanics (6)

### `FIN-120` — quant_research_org_design (`PRIMARY`)
- **DON'T:** DO NOT organize quantitative machine learning research into isolated, secretive lone-PM silos where researchers hide failures and pursue intuition-led ideas alone.
- **WHEN:** Structuring quantitative alpha or financial ML research teams inside a fund or trading desk.
- **WHY:** Secrecy prevents researchers from learning from peers' failed experiments, causing teams to repeatedly waste compute and talent pushing doomed intuition-led ideas uphill like Sisyphus without generating live profit.
- **PROOF:** A Human in the Loop summary of Marcos Lopez de Prado's 'Advances in Financial Machine Learning' describing the 'Sisyphus paradigm' where isolated PhDs push strategies alone in secret and nobody learns from others' mistakes. ([source](https://www.youtube.com/watch?v=BrVwYJ8oo4Q))

### `FIN-137` — market_cycle_risk_assessment (`PRIMARY`)
- **DON'T:** DO NOT treat calm, widespread investor comfort and optimism as a low-risk environment for deploying capital.
- **WHEN:** When taking the temperature of a market cycle across early, mid, or late stages while consensus optimism dominates.
- **WHY:** Market swings oscillate between extreme optimism and pessimism; risk is actually highest when investors feel safest at late-stage peaks and lowest when fear is widespread, so buying into perceived safety maximizes drawdown exposure.
- **PROOF:** Mr.Multibagger (Ryan and Taezun, Ep. 10 on Howard Marks) noting that risk is highest when investors feel safest and lowest when fear is widespread. ([source](https://www.youtube.com/watch?v=h5oxjj6m2pA))

### `FIN-141` — behavioral_asset_mispricing (`PRIMARY`)
- **DON'T:** DO NOT equate a market's speed at processing new information with accuracy in pricing that information into intrinsic value.
- **WHEN:** When deciding whether the prevailing quote immediately following a news event reflects fair intrinsic value.
- **WHY:** Markets react instantaneously to headlines, but investors act as a herd swinging between euphoric greed and paralyzing fear, distorting quoted asset prices well above or below true intrinsic value.
- **PROOF:** Alpha Byte on Howard Marks' core distinction that markets process information quickly yet systematically fail to price it accurately due to human herd psychology. ([source](https://www.youtube.com/watch?v=Sat4rP2kza4))

### `FIN-144` — valuation_anchoring_bias (`PRIMARY`)
- **DON'T:** NEVER buy an asset just because it is trading at a steep percentage discount such as 50% off a prior price without verifying its intrinsic value.
- **WHEN:** When evaluating beaten-down stocks or post-selloff prices that look optically cheap relative to historical quotes.
- **WHY:** A large percentage drop only compares the current quote to an arbitrary past price—not to intrinsic worth—so anchoring on the discount percentage leads to buying overpriced or value-impaired assets.
- **PROOF:** AlphaBrief Daily ("Howard Marks on Market Cycles & Risk Control") using the "50% off" shop-window analogy distinguishing "is this a good deal?" from "is it trading below its true value?". ([source](https://www.youtube.com/watch?v=-Lrz7yxzv1k))

### `FIN-145` — market_volatility_signal_filtering (`PRIMARY`)
- **DON'T:** DO NOT infer that underlying corporate fundamentals changed overnight from violent back-to-back index or price swings.
- **WHEN:** When observing sharp consecutive-day market reversals such as a +1.6% rally followed immediately by a -4.36% drop.
- **WHY:** Corporate fundamental health does not radically reverse in 24 hours; violent session-to-session swings reflect abrupt shifts in prevailing market mood and assumptions, causing traders who treat price noise as fundamentals to get whipsawed.
- **PROOF:** AlphaBrief Daily citing the November 2026 S&P 500 session surging 1.6% (best day in three months) then plunging 4.36% the next session without overnight fundamental change. ([source](https://www.youtube.com/watch?v=-Lrz7yxzv1k))

### `FIN-146` — earnings_and_news_expectations (`PRIMARY`)
- **DON'T:** NEVER judge corporate news or earnings on a consensus darling (such as Nvidia) by asking "is this news good?" instead of comparing it to what is priced in.
- **WHEN:** When reacting to earnings releases, guidance, or major news catalysts on heavily watched equities.
- **WHY:** Through Kahneman's attribute substitution, the brain quietly swaps the grueling question ("is this better than what the price already assumes?") for a one-second headline check ("is this news good?"), creating an illusion of analysis while ignoring cost.
- **PROOF:** AlphaBrief Daily applying Daniel Kahneman's attribute substitution and Howard Marks' second-level thinking to Nvidia headline and earnings reactions. ([source](https://www.youtube.com/watch?v=-Lrz7yxzv1k))
