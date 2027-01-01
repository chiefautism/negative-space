# Investing, Trading & Financial Risk (`203` walls · `69` code-provable [34.0%] · `134` informal-only · `56` Diamond S3)

> Leverage blowups, liquidity cliffs, backtest overfitting, options & wash sales  
> Pillar: [Business, Finance, Sales & Law](README.md) · [Epistemic Audit](../../EPISTEMIC_AUDIT.md) · [Root](../../README.md)

## Tier S — Hard Laws, Proofs, Filings, Recalls, Exploits & Precedents (131)

### `FIN-002` — backtest_overfitting_mean_reversion (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:monte_carlo_quant`)
- **DON'T:** Do NOT calibrate or select a trading rule by running alternative model configurations through a historical backtest simulation when prices follow a discrete Ornstein-Uhlenbeck process.
- **WHEN:** Determining optimal trading rules for mean-reverting price series governed by a discrete Ornstein-Uhlenbeck process.
- **WHY:** Evaluating candidate rule configurations in a historical backtest simulator fits parameters to idiosyncratic historical noise, inducing backtest overfitting and out-of-sample underperformance when direct numerical OTR computation from the stochastic process is feasible.
- **PROOF:** Paper "Determining Optimal Trading Rules without Backtesting" (arXiv:1408.1159v2): demonstrates empirically for discrete Ornstein-Uhlenbeck processes that optimal trading rules (OTRs) exist and can be computed numerically directly without backtest-engine calibration, avoiding backtest overfitting. ([source](http://arxiv.org/abs/1408.1159v2))

### `FIN-009` — crash_prediction_time_series (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:monte_carlo_quant`)
- **DON'T:** Do NOT remove or truncate the final data window closest to a suspected critical point (such as dropping the last year or final 15% of pre-crash data) when testing for log-periodic precursors to financial crashes.
- **WHEN:** Running statistical hypothesis tests for log-periodic power-law divergence ahead of equity market crashes (e.g., pre-1987 crash window).
- **WHY:** A financial crash precursor behaves as a critical-point phenomenon with power-law divergence whose signal concentrates asymptotically near the critical time; stripping out the final 15% closest to the crash discards the primary divergence regime and produces false-negative hypothesis rejections.
- **PROOF:** Paper "Significance of log-periodic precursors to financial crashes" (arXiv:cond-mat/0106520v1): rebukes Feigenbaum (2001) by showing the log-periodic component cannot be rejected at the 95% confidence level using all pre-1987 crash data, yet becomes falsely rejected when removing the last year (~15% of data closest to the critical point). ([source](http://arxiv.org/abs/cond-mat/0106520v1))

### `FIN-019` — historical_universe_reconstruction (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:monte_carlo_quant`)
- **DON'T:** Do NOT adjust small-cap index backtests only for delisted stocks while ignoring graduated and demoted constituents, or attempt historical universe reconstruction without delisted-inclusive market data (such as bhavcopy).
- **WHEN:** Reconstructing historical small-cap benchmark composition via market-capitalization / price-volume ranking across multi-year backtests.
- **WHY:** Graduated (33.1%) and demoted (33.2%) stocks exceed delistings (16.1%) in turnover and all three exit pathways drive survivorship bias; omitting any category or lacking delisted security records distorts historical membership and inflates backtest performance.
- **PROOF:** Paper "Survivorship Bias in Emerging Market Small-Cap Indices: Evidence from India's NIFTY Smallcap 250" (arXiv:2603.19380v1): shows 82.5% turnover comprises delisted (16.1%), graduated (33.1%), and demoted (33.2%) stocks with all three categories contributing to bias, and demonstrates bhavcopy data yields 100% current and 85–90% historical constituent reconstruction accuracy. ([source](http://arxiv.org/abs/2603.19380v1))

### `FIN-029` — market_microstructure_flash_crashes (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:monte_carlo_quant`)
- **DON'T:** Do NOT assume mini-flash crashes only materialize in low-volume, illiquid regimes or exhibit reliable advance warning certainty right before onset.
- **WHEN:** Modeling liquidity provision and optimal execution risk on a common electronic venue with endogenous feedback loops.
- **WHY:** Human errors, modern liquidity provision, endogenous feedback loops, and partial synchronization in order submission can trigger sudden mini-flash crashes across both high- and low-volume regimes with little pre-onset predictability.
- **PROOF:** Paper "Mini-Flash Crashes, Model Risk, and Optimal Execution" (arXiv:1705.09827v2): develops a mathematical optimal-execution model matching empirical mini-flash crash features, showing disruptions materialize in both low and high trading volume environments without participants knowing with certainty just prior to onset. ([source](http://arxiv.org/abs/1705.09827v2))

### `FIN-033` — options_implied_crash_risk (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:monte_carlo_quant`)
- **DON'T:** Do NOT fit a single risk-neutral density to finitely many option bid-ask quotes when estimating crash probability and conditional crash depth.
- **WHEN:** Inferring risk-neutral crash probability and conditional shortfall depth from finitely many index put option bid-ask quotes.
- **WHY:** An index put's price equals crash probability multiplied by conditional expected shortfall, so the market quotes only their product rather than the individual factors; fitting a single density picks one arbitrary split inside the bid-ask spreads and hides the feasible range of probability-depth pairs.
- **PROOF:** Paper "The Risk-Neutral Crash Frontier: Sharp Joint Bounds on Crash Probability and Conditional Depth from Option Bid-Ask Quotes" (arXiv:2607.25353v5): establishes that finite bid-ask spreads admit a closed set of valid risk-neutral distributions whose boundary is the risk-neutral crash frontier, which single-density fitting conceals. ([source](http://arxiv.org/abs/2607.25353v5))

### `FIN-036` — options_wing_calibration (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:monte_carlo_quant`)
- **DON'T:** Do NOT restrict option quote inputs to only the near-threshold strikes (e.g., the 8 strikes closest to the crash threshold) while discarding the remainder of the put wing when bounding crash probability and depth.
- **WHEN:** Computing joint risk-neutral crash probability and conditional depth bounds from SPX put cross sections.
- **WHY:** Omitting outer strikes in the put wing drops active static replication constraints on tail mass and shortfall, artificially widening the feasible crash frontier area by 5.4% to 18.2%.
- **PROOF:** Paper "The Risk-Neutral Crash Frontier: Sharp Joint Bounds on Crash Probability and Conditional Depth from Option Bid-Ask Quotes" (arXiv:2607.25353v5): in 2013–2023 weekly SPX cross sections, extending the quote set from the 8 strikes nearest the threshold to the complete put wing reduces the joint feasible probability-depth area by a median 5.4% to 18.2% across four specifications. ([source](http://arxiv.org/abs/2607.25353v5))

### `FIN-047` — tail_risk_drawdown_modeling (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:monte_carlo_quant`)
- **DON'T:** Do NOT pool the top 1% to 10% quantile of largest equity index drawdowns into the same probability distribution as smaller everyday market moves.
- **WHEN:** Calibrating drawdown distributions or tail-risk models on major equity indices (Nasdaq Composite, DJIA).
- **WHY:** Extreme drawdowns in the top 1%–10% tail arise from an endogenous amplification mechanism that separates them statistically from bulk market fluctuations, causing homogeneous distribution models to systematically mischaracterize crash risk.
- **PROOF:** Paper "Significance of log-periodic precursors to financial crashes" (arXiv:cond-mat/0106520v1): new statistical tests demonstrate that the 1% to 10% quantile of largest drawdowns in the Nasdaq Composite Index and Dow Jones Industrial Average belongs to a distribution significantly different from the rest of the drawdown population. ([source](http://arxiv.org/abs/cond-mat/0106520v1))

### `FIN-126` — multiple_testing_false_discovery (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:monte_carlo_quant`)
- **DON'T:** NEVER evaluate or present the winning strategy from an untracked search over dozens of iterations without accounting for the ~45-trial pure-luck threshold.
- **WHEN:** Iterating through strategy hypotheses, parameter tweaks, or candidate rule variations on multi-year daily price histories.
- **WHY:** With 5 years of daily data, testing just ~45 completely uninformed coin-toss variants is mathematically enough for the best survivor to climb like a genuine alpha signal, causing honest researchers who only inspect the winner to fund pure noise.
- **PROOF:** Ancient Alpha ('Why Your Perfect Backtest May Fail') citing mathematical proof that trying ~45 random coin-toss strategies over 5 years of daily data yields one winner that looks professionally impressive by luck alone. ([source](https://www.youtube.com/watch?v=A5ALW6dFmjA))

### `FIN-153` — energy_options_valuation_at_the_forward (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:monte_carlo_quant`)
- **DON'T:** NEVER quote zero or near-zero value for a multi-day gas supply right simply because the fixed strike equals today's forward price
- **WHEN:** A client requests a daily take-or-pass gas contract struck at the current market forward price (e.g., 30 GBP/MWh strike vs 30 GBP/MWh forward)
- **WHY:** Because the contract gives a daily right rather than an obligation, the client buys at the 30 GBP/MWh strike whenever market gas rises above 30 and takes nothing when it falls below; valuing an at-the-forward strip at zero gives away pure daily optionality across 365 days.
- **PROOF:** Durga Analytics ("What a Front-Office Quant Actually Does | Price a Gas Option in Python | Ch 1") demonstrates on Northstar Energy's 500 MWh/day NBP deal that matching the 30 GBP/MWh strike to the 30 GBP/MWh forward still carries real value purely from the client's daily freedom to choose. ([source](https://www.youtube.com/watch?v=ZZotfE6ap38))

### `FIN-154` — swing_options_volume_constraints (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:monte_carlo_quant`)
- **DON'T:** DO NOT price a daily gas option with an overall total volume cap using the same independent-daily-strip valuation as an uncapped deal
- **WHEN:** Structuring or pricing a multi-day energy option when an aggregate total volume limit is added alongside a daily maximum volume cap
- **WHY:** Without an aggregate cap each gas day is a standalone independent option, whereas adding an overall total volume limit couples exercise decisions across days and fundamentally alters the contract's payoff structure and valuation.
- **PROOF:** Durga Analytics ("What a Front-Office Quant Actually Does | Price a Gas Option in Python | Ch 1") warns on Northstar Energy's 500 MWh/day NBP contract that having no total volume limits yields an independent daily-choice base case, whereas adding an overall cap changes the contract completely. ([source](https://www.youtube.com/watch?v=ZZotfE6ap38))

### `FIN-166` — smb_bank_graduation_adverse_selection (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:monte_carlo_quant`)
- **DON'T:** NEVER project long-term SMB lender unit economics from static early-vintage loss curves without modeling prime-borrower graduation to deposit-funded banks and SBA lenders
- **WHEN:** Scaling high-cost non-bank digital SMB lending in markets where deposit-funded commercial banks and subsidized SBA programs serve prime borrowers
- **WHY:** Creditworthy SMBs use expensive fintech credit only briefly until establishing bankable operating history, then refinance ("graduate") into low-cost bank or SBA loans. Repeat borrowers disproportionately skew toward deteriorating credits rejected by banks, while raising interest rates to offset rising losses accelerates prime-borrower exit (Stiglitz-Weiss adverse selection), collapsing LTV-to-CAC ratios.
- **PROOF:** Funding Circle exited the US market in June 2024—selling its US unit to iBusiness Funding for ~£33M and surrendering its SBA SBLC license—after group pre-tax losses widened to £33.2M in 2023 amid heavy US cash burn against incumbent bank and SBA competition. ([source](https://businesscloud.co.uk/news/funding-circle-disposes-of-loss-making-us-business/))

### `FIN-199` — litigation_finance_duration (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:monte_carlo_quant`)
- **DON'T:** NEVER underwrite litigation-finance debt capacity or fund liquidity using concluded-case Weighted Average Life (WAL) when active portfolio duration is lengthening and carries 6-to-10-year appellate tails.
- **WHEN:** Structuring debt maturities, hurdle rates, or fixed-multiple pricing for commercial litigation finance portfolios
- **WHY:** Litigation settlements follow a skewed survival curve where fast wins exit early and drag-out cases stay stuck in appeals or sovereign collection. Funding multi-year active cases with shorter-dated corporate debt creates an asset-liability refinancing crunch while time decay crushes realized IRR on capped multiples.
- **PROOF:** Burford Capital's 2024 and 2025 Form 10-K filings report concluded-asset WAL at 2.6 years (87%/83% ROIC, 26% IRR) while active deployed WAL stretched from 3.1 years (2024) to 3.3 years (2025) against ~4.5-4.7 year debt WAM, and outlier cases like Petersen/YPF (filed 2015) exceeded 10 years. ([source](https://www.sec.gov/Archives/edgar/data/1714174/000171417426000007/bur-20251231.htm))

### `FIN-205` — wrong_way_collateral_loops (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:monte_carlo_quant`)
- **DON'T:** NEVER back leveraged interest-rate derivative or repo positions with long-duration sovereign bonds under contractual leverage ceilings
- **WHEN:** Designing liability-driven investment (LDI) collateral buffers or leveraged fixed-income hedging structures
- **WHY:** Although sovereign bonds carry zero credit default risk and rising yields lower pension liability present value, a sudden yield spike triggers variation margin calls while simultaneously collapsing the mark-to-market value of the sovereign bonds posted as collateral (wrong-way liquidity risk). Multi-day operational lags in raising cash from pension sponsors force leveraged funds into one-way fire sales in concentrated markets, driving yields higher in a self-reinforcing doom loop.
- **PROOF:** In Sept 2022 (Wilkins, Princeton GCEPS WP 336, Aug 2024), 30-year UK nominal gilt yields jumped 130 bps in three trading days (-24% price) and 30-year index-linked gilts jumped ~170 bps (-38% price), exceeding ~100 bps LDI buffers; LDI funds faced £66B–£70B+ in collateral/VM calls while <£5B of sales cleared, forcing £19.3B in Bank of England gilt purchases. ([source](https://gceps.princeton.edu/wp-content/uploads/2024/08/wp336_Carolyn-Wilkins_UK-LDI-Crisis.pdf))

### `FIN-208` — pegged_fx_gap_risk (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:monte_carlo_quant`)
- **DON'T:** NEVER size broker capital or client leverage on central-bank-pegged currencies from realized volatility or assume stop-loss orders cap client negative equity
- **WHEN:** Setting leverage caps, prime-brokerage credit limits, and stress-capital buffers on managed-floor or pegged FX pairs
- **WHY:** A credible central-bank peg suppresses historical volatility near zero, encouraging extreme 50×–200× leverage while masking unsustainable balance-sheet intervention pressure. When the peg snaps without warning, price jumps discontinuously across an empty order book where stop-loss orders fail to execute until far below zero equity, converting client leverage directly into unrecoverable broker insolvency.
- **PROOF:** CRS Report IN10230 documents that on Jan 15, 2015, after accumulating ~$556B in EUR assets (~85% of Swiss GDP) defending the 1.20 EUR/CHF floor since Sept 2011, the SNB abruptly removed the cap; CHF surged ~30% vs EUR, bankrupting Alpari Ltd (insolvency Jan 19, 2015) and leaving FXCM (50×+ leverage rules) with >$225M in uncollectible client shortfalls (>200× margin on some accounts), requiring a $300M Leucadia rescue loan. ([source](https://www.everycrsreport.com/reports/IN10230.html))

### `FIN-209` — derivatives_pricing (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:monte_carlo_quant`)
- **DON'T:** NEVER apply standard risk-neutral put-call parity or assume European call prices increase with maturity when discounted underlyings are strict local martingales.
- **WHEN:** Pricing options or enforcing no-arbitrage parity identities in continuous-time asset bubble models under an ELMM Q.
- **WHY:** When a discounted asset price S_t is a strict local martingale under Q, E_Q[S_T] < S_0 strictly; expectation-based forward prices diverge from replication cost, put-call parity fails by S_0 - E_Q[S_T], and call prices can strictly decrease with maturity.
- **PROOF:** Soumik Pal & Philip Protter (2007), 'Strict Local Martingales, Bubbles, and No Early Exercise', show that for S_t modeled as the reciprocal of a 3D Bessel process under Q, European call prices decay monotonically with maturity T and put-call parity fails by the lost mass. ([source](https://pi.math.cornell.edu/~soumik/strictlocmgle4.pdf))

### `FIN-210` — arbitrage_pricing_theory (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:monte_carlo_quant`)
- **DON'T:** DO NOT assume an arbitrage-free market under general admissible integrands remains arbitrage-free after changing numéraire or inverting an exchange rate.
- **WHEN:** Inverting a strictly positive FX rate or switching numéraire in continuous-time semi-martingale pricing models.
- **WHY:** Strict local martingality is not preserved under reciprocal transformation: an arbitrage-free strict local martingale 1/S_t admits an equivalent local martingale measure, yet inverting it to S_t can produce a process that allows arbitrage with general admissible strategies.
- **PROOF:** Freddy Delbaen & Walter Schachermayer ('Arbitrage Possibilities in Bessel Processes and Their Relations to Local Martingales') prove that 1/Bes^3 is a strict local martingale and arbitrage-free, whereas its reciprocal Bes^3 admits arbitrage under general admissible integrands. ([source](https://www.mat.univie.ac.at/~schachermayer/pubs/preprnts/prpr0071.pdf))

### `FIN-214` — synthetic_prime_brokerage (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:monte_carlo_quant`)
- **DON'T:** NEVER calibrate prime-brokerage initial margin or liquidation-horizon haircuts assuming your own book represents the counterparty's total market footprint in synthetic OTC derivatives.
- **WHEN:** Pricing concentration add-ons, liquidity haircuts, and counterparty credit limits for hedge funds or family offices trading opaque bilateral swaps.
- **WHY:** Total return swaps split legal share ownership across prime-broker hedges while bypassing 13D/beneficial-ownership transparency, so each dealer assumes it can liquidate its slice smoothly until all dealers fire-sell the same illiquid float simultaneously.
- **PROOF:** Paul, Weiss Credit Suisse Report (July 29, 2021) & FINMA Archegos Release (July 24, 2023): Archegos replicated identical concentrated single-name TRS positions (e.g., ViacomCBS) across multiple prime brokers simultaneously—reaching $120B gross exposure on $9–10B equity ($24B at CS alone, >8% float in one issuer)—causing ~$10B Street-wide fire-sale losses ($5.5B at CS). ([source](https://www.finma.ch/en/news/2023/07/20230724-mm-archegos/))

### `FIN-223` — finite_horizon_compounding (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:monte_carlo_quant`)
- **DON'T:** DO NOT assume full Kelly leverage reaches high-confidence positive return milestones faster than conservative fractional Kelly over finite horizons
- **WHEN:** Comparing levered growth-optimal allocations against unlevered or fractional-Kelly portfolios over 2-to-10-year investment horizons
- **WHY:** Near the Kelly peak, marginal leverage increases portfolio standard deviation faster than geometric drift, widening outcome dispersion so that achieving a fixed confidence level of beating initial capital or T-bills takes nearly four times longer under full Kelly.
- **PROOF:** Thorp (2006, Ch. 9, Example 7.2) on S&P 500 parameters (m=0.11, s=0.15, r=0.06): full Kelly f*=2.222 yields g_inf=0.1156 but requires 8.32*k^2 years to beat initial wealth V0 with k-sigma confidence (8.32 years for 84% at k=1), whereas unlevered f=1 (0.45*f*) achieves g_inf=0.09875 and hits 84% confidence in 2.31 years. ([source](https://gwern.net/doc/statistics/decision/2006-thorp.pdf))

### `FIN-225` — etp_rebalancing_feedback_loop (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:monte_carlo_quant`)
- **DON'T:** NEVER hold or provide liquidity to daily-reset inverse volatility ETPs when issuer hedging concentration grows large relative to futures market depth
- **WHEN:** Operating or trading daily-rebalanced inverse ETPs in volatility futures or thin derivative markets after extended low-volatility crowding
- **WHY:** Under daily-reset rules, an inverse ETP losing NAV becomes over-leveraged relative to its daily target and must mechanically buy the spiking futures at the close; when ETPs hold a large market share, their own mandatory rebalancing drives futures higher, crushing AUM further in a self-reinforcing death spiral.
- **PROOF:** Augustin, Cheng & Van den Bergen (2021, Financial Analysts Journal Q3 2021): on Feb 5, 2018, a volatility shock shrank XIV and SVXY AUM while raising their short notional VIX futures exposure, forcing massive mechanical VIX futures buying in a concentrated market that drove futures prices higher and triggered a negative feedback loop wiping out >90% of ETP value in one day. ([source](https://rpc.cfainstitute.org/research/financial-analysts-journal/2021/volmageddon-failure-short-volatility-products))

### `FIN-238` — structured_product_termination_triggers (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:monte_carlo_quant`)
- **DON'T:** NEVER price or size structured notes or ETNs as continuous linear exposures when the governing prospectus contains an intraday Acceleration Event knock-out clause.
- **WHEN:** When holding, market-making, or risk-managing daily-reset inverse or leveraged ETNs during transitions from low-volatility carry to tail spikes.
- **WHY:** Crossing an intraday indicative-value knock-out threshold permanently locks in terminal impairment via an irrevocable issuer call notice—eliminating any subsequent mean-reversion recovery path even if the underlying index later normalizes.
- **PROOF:** Credit Suisse XIV Acceleration (Feb 2018, SEC EDGAR EX-99.1): XIV's Closing Indicative Value fell from $108.3681 on Feb 2, 2018 to <=20% of prior-day closing value intraday on Feb 5, 2018, triggering an Event Acceleration, an irrevocable call notice on Feb 6/15, immediate halt of new issuances, and terminal redemption on Feb 21, 2018. ([source](https://www.sec.gov/Archives/edgar/data/1053092/000095010318001572/dp86358_ex9901.htm))

### `FIN-252` — exchange_risk_controls (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:python_math_sim`)
- **DON'T:** DO NOT hardcode a zero-price floor into commodity futures risk models, option pricers, or spread-margin stress tests when an exchange permits negative ticks
- **WHEN:** When an exchange updates matching-engine software to allow negative pricing ahead of a delivery bottleneck and front-to-second-month calendar spreads decouple from carry economics
- **WHY:** A model assuming P >= 0 truncates tail variation margin precisely when the prompt month plunges below zero while deferred months remain positive, producing mark-to-market losses exceeding 100% of initial notional entry price in a single day.
- **PROOF:** Weeks before April 20, 2020, CME updated its matching-engine software to process negative prices without halting trading; on April 20, May 2020 NYMEX WTI fell over $50/bbl in one session from $17.73 to -$37.63 (-312%) while June 2020 WTI did not drop comparably, triggering severe uneconomic margin calls across long positions. ([source](https://www.cliffordchance.com/content/dam/cliffordchance/briefings/2020/04/Unprecedented%20Drop%20in%20Price%20of%20WTI%20Crude%20Oil%20Futures%20Contract-What%20to%20Expect%20from%20CME%20and%20CFTC%20in%20Response.pdf))

### `FIN-007` — cash_flow_quality_and_fcf (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** Do not treat a reconciled ending cash balance, clean balance sheet, and unchanged income statement as evidence that Operating Cash Flow, Investing Cash Flow, or Free Cash Flow are free of material misstatement.
- **WHEN:** When underwriting or auditing Operating Cash Flow and CapEx-derived Free Cash Flow on quarterly Form 10-Q filings of capital-intensive businesses.
- **WHY:** Intra-statement misclassifications between Operating and Investing cash flows net to zero in ending cash and never touch the balance sheet or income statement, allowing multi-million-dollar distortions in Operating Cash Flow and Free Cash Flow to pass cash-tie checks undetected.
- **PROOF:** BRC Inc. (SEC Form 8-K, 2024-03-06) suffered a combined $6.7 million ($4.4M + $2.3M) overstatement of cash used in operating activities and understatement of cash used in investing activities in its Q3 2023 Form 10-Q while its cash balances, consolidated balance sheet, and consolidated income statements remained completely unaffected. ([source](https://www.sec.gov/Archives/edgar/data/1891101/000114036124011734/ef20023446_8k.htm))

### `FIN-008` — convertible_note_maturity_default (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** Do not leave a small remaining stub of matured senior convertible notes in uncured payment default, and do not assume "all-asset" security language in note agreements guarantees perfected collateral priority.
- **WHEN:** Managing residual post-maturity convertible note balances or underwriting distressed convertible notes described as asset-backed.
- **WHY:** An uncured maturity default on even a small stub preserves full principal/interest acceleration rights and compounds into a bankruptcy default, while "purport to be secured" disclosures flag unverified or potentially unperfected blanket liens.
- **PROOF:** GigaBeam Corp. (2009-09-04 Form 8-K): Even though only $150,000 of the $2,500,000 8% Senior Convertible Notes remained outstanding, failure to pay on the Jan 28, 2008 maturity kept the notes in continuous default through the Sept 2, 2009 Chapter 11 filing (creating a "further default"), and the 8-K explicitly stated the notes merely "purport to be secured by substantially all of the Company's assets." ([source](https://www.sec.gov/Archives/edgar/data/1279831/000111650209001357/gigab_8k.htm))

### `FIN-015` — distressed_debt_indentures (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** Do not model or price Chapter 11 ipso facto acceleration clauses (such as a trustee or 25%-noteholder acceleration notice) as yielding immediate post-petition cash recovery on junior subordinated debentures.
- **WHEN:** Holding or attempting to enforce an indenture Event of Default acceleration clause after the issuing parent entity files a voluntary Chapter 11 petition.
- **WHY:** While the Chapter 11 filing legally triggers the indenture's Event of Default and acceleration notice threshold, the Bankruptcy Code's automatic stay immediately blocks creditors from enforcing those accelerated payment obligations against the debtor estate.
- **PROOF:** AmericanWest Bancorporation (2010-10-28 Form 8-K): Its Chapter 11 filing triggered an Event of Default under the Sept 26, 2002 Indenture (State Street Bank and Trust) on $10,320,000 of Floating Rate Junior Subordinated Deferrable Interest Debentures Due 2032, making principal and accrued interest immediately payable upon notice from the trustee or >=25% holders, yet the Company noted enforcement of those payment obligations was stayed by the Chapter 11 Petition. ([source](https://www.sec.gov/Archives/edgar/data/726990/000119312510239975/d8k.htm))

### `FIN-152` — energy_gas_calendar_and_units (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT model British NBP natural gas delivery days as midnight-to-midnight or mix pence per therm with pounds per MWh
- **WHEN:** Pricing, scheduling, or converting quotes for UK National Balancing Point (NBP) daily gas options or cross-commodity gas-and-power deals
- **WHY:** A British gas day runs 24 hours from 05:00 to 05:00 UK time rather than midnight-to-midnight, and NBP quotes in pence per therm while power trades in pounds per MWh; mismatched clocks or unconverted units corrupt delivery windows and cross-commodity hedges.
- **PROOF:** Durga Analytics ("What a Front-Office Quant Actually Does | Price a Gas Option in Python | Ch 1") explicitly converts 87.9 pence per therm into 30 pounds per megawatt hour and specifies that a British gas day runs 05:00 to 05:00 UK time for Northstar Energy's 365-day NBP contract. ([source](https://www.youtube.com/watch?v=ZZotfE6ap38))

### `FIN-159` — durbin_interchange_cliff (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT build a free-checking neobank whose contribution margin depends on exempt debit interchange without contractual balance-sheet caps keeping the issuer under $10B in assets.
- **WHEN:** Operating a debit-interchange-driven neobank via a small sponsor bank or acquiring a charter as total deposits approach $10 billion.
- **WHY:** Under Dodd-Frank's Durbin Amendment (Reg II), crossing $10B in consolidated bank assets abruptly cuts debit swipe fees from uncapped ~1%–2% market rates to a statutory cap of $0.21 + 5 bps (+ $0.01 fraud), destroying most gross payment yield overnight while fixed compliance and servicing costs remain.
- **PROOF:** In September 2026, Chime announced a $590M cash acquisition of sponsor Stride Bank while explicitly stating it will manage combined assets below the $10B Durbin threshold to protect its debit interchange revenue engine. ([source](https://fintechmagazine.com/news/chime-acquires-stride-bank-to-scale-ai-native-banking))

### `FIN-163` — custody_rehypothecation_unsecured_creditors (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER include title-transfer or rehypothecation clauses in Terms of Use if depositors expect bankruptcy-remote custody
- **WHEN:** When a centralized crypto custodian's user agreement grants the platform legal title or broad rights to lend, pledge, or commingle assets
- **WHY:** In U.S. bankruptcy proceedings, contractual title transfer pulls deposited coins into the corporate bankruptcy estate rather than preserving bailed customer ownership. Depositors lose in-kind asset claims and fall behind secured creditors and administrative fees into the general unsecured creditor pool.
- **PROOF:** Coinbase's SEC Form 10-K explicitly warns that custodially held crypto assets may be considered property of a bankruptcy estate, which could leave customers treated as general unsecured creditors—mirroring Judge Martin Glenn's Celsius Earn ruling. ([source](https://d18rn0p25nwr6d.cloudfront.net/CIK-0001679788/823624fc-6ca2-437f-bc35-1f30db3e727d.pdf))

### `FIN-168` — net_capital_haircuts (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER size a single-issuer market-making or block-facilitation position above 10% of tentative net capital without pre-modeling the undue concentration surcharge.
- **WHEN:** Managing concentrated overnight or intraday inventory inside a broker-dealer computing net capital under SEC Rule 15c3-1.
- **WHY:** Once a single-name position crosses 10% of tentative net capital, Rule 15c3-1(c)(2)(vi) stacks a punitive undue concentration haircut onto the excess slice, shrinking final net capital non-linearly and triggering forced inventory liquidations or capital-withdrawal freezes.
- **PROOF:** SEC Rule 15c3-1(c)(2)(vi) imposes an additional undue concentration charge (typically an extra 50% on top of the standard market-risk haircut) on any non-exempt security position exceeding 10% of tentative net capital. ([source](https://www.sec.gov/about/offices/oia/oia_market/key_rules.pdf))

### `FIN-170` — broker_dealer_registration (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER build a U.S. off-exchange proprietary trading broker-dealer budget assuming Exchange Act Rule 15b9-1 exempts you from FINRA membership and regulatory fees.
- **WHEN:** Launching or operating a non-customer proprietary trading firm executing across multiple exchanges, ATSs, or off-exchange venues.
- **WHY:** The 2023 amendment to Rule 15b9-1 eliminated the proprietary-trading carve-out, compelling cross-market prop firms into mandatory FINRA membership, supervisory compliance overhead, and potential Trading Activity Fee (TAF) exposure on off-exchange sales not covered by Notice 23-16.
- **PROOF:** SEC August 2023 Final Rule amending Exchange Act Rule 15b9-1 to strip the off-exchange proprietary-trading exemption, paired with FINRA Regulatory Notice 23-16 restricting Trading Activity Fee (TAF) exemptions exclusively to proprietary fills on exchanges where the firm is already a member. ([source](https://www.finra.org/rules-guidance/notices/23-19))

### `FIN-171` — short_sale_locate_exemptions (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER assume your Reg SHO Rule 203(b)(2)(iii) bona-fide market-maker locate exemption remains valid if your clearing firm carries an unclosed fail-to-deliver in that ticker.
- **WHEN:** Market-making or shorting hard-to-borrow equities through a third-party clearing broker under SEC Regulation SHO.
- **WHY:** Under Reg SHO Rule 204(b), a single unclosed settlement fail at the clearing firm drops both the clearing participant and every introducing broker-dealer routing through it into the penalty box, stripping even bona-fide market makers of locate-free shorting in that security until pre-borrowed.
- **PROOF:** SEC Regulation SHO Rule 204(b) and FINRA Reg SHO guidance establishing that an unclosed fail-to-deliver at a clearing participant locks out all introducing broker-dealers routing through it from shorting without a pre-borrow, overriding Rule 203(b)(2)(iii) market-maker exceptions. ([source](https://www.finra.org/rules-guidance/guidance/reports/2025-finra-annual-regulatory-oversight-report/regulation-sho))

### `FIN-177` — warehouse_receipt_attornment (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER treat blank-endorsed warehouse receipts as valid legal delivery or transfer of constructive possession in a commodity repo without formal warehouse operator attornment.
- **WHEN:** Structuring commodity inventory repos, buy-back financing, or collateralized metal loans under English law or cross-border port storage.
- **WHY:** Under Section 29(4) of the Sale of Goods Act 1979, ordinary warehouse receipts are mere evidential tokens of bailment—not documents of title like bills of lading or LME warrants. Without the warehouse keeper formally attorning to the new holder, handing over endorsed receipts fails to effect legal delivery, blocking recovery of the repurchase price if metal is missing or locked down.
- **PROOF:** Mercuria Energy Trading Pte Ltd v Citibank NA [2015] EWHC 1481 (Comm) (Qingdao port metals scandal): Citibank failed to obtain summary judgment for the $270M repurchase price after tendering blank-endorsed warehouse receipts without warehouse attornment. ([source](https://www.casemine.com/judgement/uk/5a8ff7dd60d03e7f57eb28a9))

### `FIN-180` — exchange_trade_cancellation_risk (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER price exchange-cleared commodity futures fills as irreversible legal entitlements during disorderly short squeezes without modeling exchange rulebook cancellation risk.
- **WHEN:** Trading illiquid or squeeze-prone exchange commodity contracts or relying on executed fills to flatten physical or options exposure.
- **WHY:** Exchange rulebooks grant clearing houses broad emergency powers to suspend trading and retroactively void executed trades to avert systemic clearing failure, leaving winning longs exposed on offsetting physical or OTC legs. English courts confirmed that canceling trades under exchange powers does not unlawfully infringe property rights under human rights law.
- **PROOF:** Elliott Associates & Jane Street v LME (March 2022): LME suspended nickel trading and cancelled ~$12B in trades; English courts rejected Elliott's ~$472M damages claim and upheld LME's cancellation authority. ([source](https://www.stephensonharwood.com/insights/court-of-appeal-finds-for-london-metal-exchange-in-elliott-nickel-trade-cancellation-litigation/))

### `FIN-189` — vamp_ratio_double_counting (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER model Visa monitoring risk solely off net chargeback-to-sales percentages without tracking combined TC40 fraud and TC15 dispute double-counts
- **WHEN:** Underwriting Card-Not-Present payment portfolios or building dispute-prevention flows for payment processors and PayFacs
- **WHY:** Under the Visa Acquirer Monitoring Program (VAMP), the ratio numerator sums both TC40 fraud alerts and TC15 chargebacks over TC05 settled transactions. A single unauthorized transaction reported as TC40 that escalates into a TC15 chargeback counts twice in the numerator, doubling the effective rate and triggering $8-per-item fines or acquirer portfolio breach.
- **PROOF:** Visa Acquirer Monitoring Program (VAMP) calculates (TC40 + TC15) / TC05, capping merchants at 1.5% Excessive (with a 1,500-event monthly floor) effective April 1, 2026 and acquirer portfolios at 0.5% Above Standard / 0.7% Excessive, with $8 per excess disputed/fraud transaction. ([source](https://corporate.visa.com/content/dam/VCOM/corporate/visa-perspectives/security-and-trust/documents/visa-acquirer-monitoring-program-fact-sheet-2025.pdf))

### `FIN-190` — mtl_permissible_investment_exclusion (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER count foreign-corridor receivables, >30-day agent balances, or fiat assets against crypto liabilities toward state MTL permissible investments
- **WHEN:** Managing treasury liquidity and capital adequacy for state-licensed money transmitters or stablecoin/remittance ramps
- **WHY:** State examiners test permissible investments continuously at all times, not just quarter-end, and strip out illiquid foreign receivables, trapped emerging-market balances, >30-day delegate receivables, and mismatched fiat/crypto assets—creating an instant statutory trust deficiency and license suspension even when the company is GAAP solvent.
- **PROOF:** CSBS Model Money Transmission Modernization Act (MTMA) Section 10.03 (adopted across 35+ states) enforces continuous 100% coverage, caps single-delegate receivables at 10%, excludes >30-day/doubtful/undue-risk foreign receivables, and requires like-kind virtual-currency matching (mirroring 23 NYCRR Part 200). ([source](https://www.csbs.org/sites/default/files/2023-02/CSBS%20Money%20Transmission%20Modernization%20Act.pdf))

### `FIN-198` — infrastructure_refinancing_economics (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER model 100% of post-construction debt refinancing spread compression into PFI/PPP sponsor equity IRR projections.
- **WHEN:** Underwriting greenfield PPP equity returns predicated on refinancing high-margin construction debt once completion risk expires.
- **WHY:** Standardized PPP/PFI regimes classify post-completion margin compression or tenor extensions as "qualifying refinancing gains" subject to mandatory authority approval and 50% to 70% cash clawbacks, evaporating modeled equity IRR lift.
- **PROOF:** HM Treasury standardized PFI/PF2 contracts and refinancing codes enforce mandatory public-sector gain-sharing clawbacks—historically splitting qualifying refinancing windfalls 50:50 to 70:30—requiring authority consent and capping private sponsor upside. ([source](https://www.gov.uk/government/publications/pfippp-finance-guidance))

### `FIN-203` — unregistered_broker_dealer_platform_risk (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER collect transaction-linked sourcing fees on direct platform primary securities offerings without a registered broker-dealer.
- **WHEN:** Selling continuous series of Regulation A+ fractional asset securities directly through a platform's own web checkout.
- **WHY:** Repeatedly marketing series offerings for transaction-based fees or facilitating secondary ATS resales without Exchange Act § 15(a) broker-dealer registration exposes the issuer to SEC enforcement and Section 29(b) investor rescission demands for full principal plus interest.
- **PROOF:** Masterworks 2025 Form 1-A (CIK 0001956601) warns in Risk Factors that Masterworks is not a registered broker-dealer under the Securities Exchange Act of 1934 or state laws and could face claims that direct primary sales and ATS facilitation require broker-dealer registration. ([source](https://www.sec.gov/Archives/edgar/data/1956601/000149315225011207/partiiandiii.htm))

### `FIN-231` — float_cornering_and_beneficial_ownership (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER treat exchange-reported public float as genuine free-trading liquidity when offshore funds hold >90%-concentrated single-group portfolios
- **WHEN:** WHEN nominee-directed tax-haven FPI funds hold near-100% single-group equity portfolios and drive >30% of non-intraday exchange delivery volume
- **WHY:** Promoter-linked offshore shells disguised as public investors evade mandatory 25% minimum-float delisting rules while cornering deliverable supply, manufacturing 800%+ price appreciation on illiquid float that collapses if margin-pledged shares face collateral calls.
- **PROOF:** Adani Group (2023): Hindenburg mapped 38 Mauritius shells tied to Vinod Adani; offshore funds at Elara (~99% Adani-concentrated, ~$3B), Monterosa ($4.5B), and New Leaina (~95% Adani Green, $420M) drove 30%–47% of annual delivery volume in Adani Transmission (2018–2019) and up to 33% in Adani Enterprises, putting 4 listed firms near SEBI's 25% float delisting floor. ([source](https://hindenburgresearch.com/adani/))

### `FIN-240` — capital_arbitrage_and_notional_limits (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER reduce regulatory capital charges on an illiquid derivative book by layering offsetting long-risk credit indices over existing shorts without gross notional limits.
- **WHEN:** When a trading desk attempts to offset regulatory risk-weighted assets (RWA) or Basel III capital charges by adding new derivative legs rather than unwinding core risk.
- **WHY:** Imperfect cross-index hedges multiply gross and net notional while preserving tail correlation and market-impact concentration, creating a sprawling position too large for market depth to absorb when spreads move against the book.
- **PROOF:** JPMorgan London Whale (2012–2013, SEC Release No. 34-70458): To cut Basel III capital without paying unwind costs on high-yield CDS shorts, JPMorgan CIO added long CDX.NA.IG.9 10Y positions while also adding high-yield shorts; lacking notional limits, SCP tripled net notional in Q1 2012 to $157B across 132 positions and lost nearly $6B. ([source](https://www.sec.gov/files/litigation/admin/2013/34-70458.pdf))

### `FIN-241` — credit_derivatives_valuation_controls (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER treat trader marks that systematically migrate to the aggressive boundary of a bid-offer tolerance band as presumptively fair value.
- **WHEN:** When independent price verification (VCG) applies symmetric bid-offer spread tolerances around consensus mid-market prices on large illiquid books.
- **WHY:** When positions exceed normal market depth, traders deliberately shift marks to the favorable boundary of the audit corridor to mask mounting losses while appearing compliant—accumulating hundreds of millions in unrecognized P&L shortfalls.
- **PROOF:** JPMorgan London Whale (2012, SEC Release No. 34-70458): CIO-VCG wrote down SCP by only $17M on April 4, 2012 because marks stayed near or inside bid-offer thresholds; IB-VCG later showed trader marks exceeded Markit/Totem consensus mid by $767M (and conservative exit bids by >$1B), forcing a Q1 2012 restatement and $200M SEC penalty. ([source](https://www.sec.gov/files/litigation/admin/2013/34-70458.pdf))

### `FIN-249` — bank_liquidity_runs (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER rely on Held-to-Maturity (HTM) amortized-cost accounting to shield capital when >90% of funding is concentrated, uninsured corporate demand deposits
- **WHEN:** When unrealized HTM mark-to-market losses approach or exceed CET1 capital at a bank whose uninsured depositors share tight social/VC communication networks
- **WHY:** Any forced AFS sale or equity raise signals that HTM losses are effectively realized upon liquidity stress, triggering instantaneous digital withdrawals at 25%+ of deposits per day that instantly exhaust cash and force regulatory seizure.
- **PROOF:** Federal Reserve OIG Material Loss Review of SVB (Sept 2023): with 94% of its ~$166B deposits uninsured at year-end 2022 and $15.5B in unrealized HTM losses (nearly 100% of capital), SVB's March 8, 2023 sale of $21B AFS at a $1.8B loss and $2B–$2.25B capital raise triggered a $42B single-day run on March 9 (~25% of deposits, ~300% of capital) and $100B queued for March 10, causing a ~$20B FDIC DIF loss. ([source](https://oig.federalreserve.gov/reports/board-material-loss-review-silicon-valley-bank-sep2023.pdf))

### `FIN-172` — after_hours_pin_risk (`DIAMOND-S3` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** NEVER leave near-the-money short options positions unflattened into the 4:00 p.m. ET expiration close assuming OTM settlement or protective spread legs eliminate overnight assignment risk.
- **WHEN:** Managing an options market-making or volatility-arbitrage book into expiration Friday under OCC Rule 805.
- **WHY:** OCC Rule 805 gives option holders until 5:30 p.m. ET—90 minutes after the 4:00 p.m. equity close—to submit Contrary Exercise Advices; post-close earnings or macro news lets counterparties selectively exercise OTM shorts after protective long legs have lapsed, leaving unhedged Monday stock exposure.
- **PROOF:** OCC Rule 805 Exercise-by-Exception ($0.01 ITM automatic exercise at 4:00 p.m. ET) combined with the 5:30 p.m. ET Contrary Exercise Advice deadline documented in Nasdaq/OCC expiration guidance. ([source](https://listingcenter.nasdaq.com/rulebook/phlx/rules/Phlx%20Options%206B))

### `FIN-221` — market_microstructure (`DIAMOND-S3` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** NEVER assume automatic dividend reinvestment or purchases on major dividend payout dates execute free of marketwide price-pressure drag.
- **WHEN:** Large index funds or retail DRIPs automatically deploy dividend cash into broad equities on peak corporate payout dates.
- **WHY:** Even though dividend payment dates convey zero new information weeks after announcement and ex-dividend dates, predictable uninformed reinvestment demand temporarily pushes up aggregate value-weighted market prices across deep equity markets worldwide.
- **PROOF:** Hartzmark & Solomon (FESE working paper, Predictable Price Pressure) document that a 1-SD increase in daily dividend payouts raises value-weighted market returns by 3.2 bps (vs 4.1 bps mean), with top-quintile payout days earning 4x bottom-quintile days (+12.8 bps on top-5 days of past 250) across 58 countries. ([source](https://www.fese.eu/app/uploads/2025/01/ppp-021722.pdf))

### `FIN-001` — backtest_overfitting_correction (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:monte_carlo_quant`)
- **DON'T:** Do not evaluate or select parameterized systematic portfolio strategies using unpenalized historical risk/return metrics without applying a degrees-of-freedom penalty (such as Covariance-Penalty Correction) for parameter count and sample size.
- **WHEN:** Tuning large arrays of trading parameters for rule-based systematic portfolio allocation strategies on finite historical multi-asset datasets.
- **WHY:** Searching large parameter spaces over finite historical data inflates unpenalized performance metrics via data snooping and estimation bias; unless the evaluation metric is lowered according to parameter count and sample size, backtests systematically overestimate out-of-sample strategy quality.
- **PROOF:** Avoiding Backtesting Overfitting by Covariance-Penalties: an empirical investigation of the ordinary and total least squares cases (arXiv:1905.05023v1): theoretical derivation and empirical testing across more than 1,300 assets demonstrate Covariance-Penalty Correction mitigates backtesting overfitting by penalizing risk metrics for parameter count and data size. ([source](http://arxiv.org/abs/1905.05023v1))

### `FIN-003` — backtest_overfitting_multiple_testing (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:monte_carlo_quant`)
- **DON'T:** Do NOT select or evaluate a quantitative trading strategy solely by its best historical backtest without controlling for the total number of trials tested.
- **WHEN:** Developing, backtesting, or selecting algorithmic trading strategies in competitive financial markets with a very low signal-to-noise ratio.
- **WHY:** Running massive simulations and publishing only the top result combines backtest overfitting with selection bias (multiple testing), guaranteeing false positives fitted to random noise rather than signal and triggering a "winner's curse" where out-of-sample live performance collapses.
- **PROOF:** Marcos López de Prado ("Dangers of Backtest Overfitting" and Journal of Portfolio Management 40th anniversary issue article), illustrating via 10 fair dice (probability < 1 in 60,000,000 per roll) how uncounted repeated trials make pure noise appear statistically significant. ([source](https://www.youtube.com/watch?v=QxhxLwNbMMg))

### `FIN-005` — bubble_regime_detection (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:monte_carlo_quant`)
- **DON'T:** Do NOT rely on equilibrium or linear-growth pricing diagnostics that ignore positive-feedback super-exponential price acceleration when monitoring bubble crash risk.
- **WHEN:** Diagnosing unstable speculative market regimes characterized by social imitation and herding.
- **WHY:** Positive feedback loops drive transient super-exponential price acceleration toward an unstable phase-transition bifurcation, so models without super-exponential feedback fail to detect the regime shift preceding collapse.
- **PROOF:** Paper "Market bubbles and crashes" (arXiv:0812.2449v1): demonstrates via complex-system social imitation models that collective herding and positive feedback generate transient super-exponential price growth culminating in a bifurcation (phase transition) crash. ([source](http://arxiv.org/abs/0812.2449v1))

### `FIN-010` — crypto_drl_trading (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:monte_carlo_quant`)
- **DON'T:** Do not deploy deep reinforcement learning (DRL) cryptocurrency trading agents selected purely by backtest profits without running a formal overfitting hypothesis test to reject high-overfitting-probability agents.
- **WHEN:** Training and deploying DRL agents in highly volatile cryptocurrency markets exposed to sharp drawdown regimes and market crashes.
- **WHY:** High-capacity DRL policies easily memorize historical noise in volatile crypto series, creating false-positive backtest profits; during live market crashes, these overfitted policies fail to generalize and underperform simple passive benchmarks.
- **PROOF:** Deep Reinforcement Learning for Cryptocurrency Trading: Practical Approach to Address Backtest Overfitting (arXiv:2209.05559v6): tested across 10 cryptocurrencies from 05/01/2022 to 06/27/2022 spanning two market crashes, DRL agents retained after overfitting-probability hypothesis testing outperformed more-overfitted DRL agents, an equal-weight strategy, and the S&P DBM Index. ([source](http://arxiv.org/abs/2209.05559v6))

### `FIN-024` — leveraged_etfs (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:monte_carlo_quant`)
- **DON'T:** DO NOT hold a 3x daily-reset leveraged index ETF long-term for retirement by multiplying the underlying index's multi-decade average return by 3.
- **WHEN:** When allocating long-term retirement capital (e.g., an IRA) to daily-leveraged funds like UPRO assuming an ~11% historical S&P 500 average produces ~33% annualized minus ~1% fees.
- **WHY:** Daily leveraged ETFs compound daily percentage returns rather than long-run averages, creating severe path-dependent volatility decay; alternating swings erode principal nonlinearly, and recurring high-volatility weeks over multi-year horizons compound losses far worse than linear 3x math predicts.
- **PROOF:** StackExchange Money mathematical counterexample on UPRO: if the S&P 500 rises +10% on Day 1 and falls -10% on Day 2, the index is down 1% (1.1 × 0.9 = 0.99), whereas a 3x leveraged ETF moves +30% then -30% to finish down 9% (1.3 × 0.7 = 0.91)—9x the underlying drawdown over two days. ([source](https://money.stackexchange.com/a/11641))

### `FIN-031` — optimal_execution_model_risk (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:monte_carlo_quant`)
- **DON'T:** Do NOT use classical equilibrium assumptions where execution agents hold accurate beliefs about their own price impact and counterfactual price evolution when modeling venue-level execution risk.
- **WHEN:** Multi-agent optimal execution modeling where participants estimate own price impact and price drift in their absence while submitting orders to a shared venue.
- **WHY:** Simultaneous order submission by all interacting participants causes true venue price dynamics to diverge from every agent's internal impact/counterfactual model, generating model risk, partial order synchronization, and endogenous mini-flash crashes.
- **PROOF:** Paper "Mini-Flash Crashes, Model Risk, and Optimal Execution" (arXiv:1705.09827v2): explicitly distinguishes actual price evolution from agents' beliefs in a common-venue optimal execution framework and shows that every agent's beliefs are expressly incorrect. ([source](http://arxiv.org/abs/1705.09827v2))

### `FIN-039` — quant_validation_protocols (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:monte_carlo_quant`)
- **DON'T:** Do not select In-Sample (IS) strategy parameters from isolated single optima, omit purge gaps between Walk-Forward Analysis (WFA) rolling windows, or perform any parameter tuning after observing Out-of-Sample (OOS) results.
- **WHEN:** Developing and transitioning parameterized intraday quantitative strategies (such as USDJPY M5 systems) from historical backtests to live trading.
- **WHY:** Isolated IS optima sit on unstable parameter cliffs vulnerable to small regime shifts; unpurged WFA windows leak information across adjacent train/test boundaries; and tuning after OOS inspection introduces selection bias, causing live performance decay and unexpected drawdowns.
- **PROOF:** AlgoXpert Alpha Research Framework. A Rigorous IS WFA OOS Protocol for Mitigating Overfitting in Quantitative Strategies (arXiv:2603.09219v1): USDJPY M5 intraday case study demonstrates chronological performance decay and drawdown degradation across validation stages without stable-region IS selection (cliff veto), WFA rolling-window purge gaps, and strict OOS parameter lock. ([source](http://arxiv.org/abs/2603.09219v1))

### `FIN-044` — strategy_due_diligence (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:monte_carlo_quant`)
- **DON'T:** Do NOT treat published academic or practitioner trading discoveries as empirically validated if the authors omit the number of trials used to find them.
- **WHEN:** Evaluating published academic papers, market almanacs, or external fund strategies for capital allocation in low signal-to-noise markets.
- **WHY:** Without knowing the number of historical trials conducted to uncover a strategy, it is impossible to compute false-positive probability or distinguish genuine signal from multiple-testing noise inflation.
- **PROOF:** Marcos López de Prado ("Dangers of Backtest Overfitting"), noting that most academic and practitioner finance literature conceals trial counts, leaving investors unable to verify whether published discoveries reflect signal or noise. ([source](https://www.youtube.com/watch?v=QxhxLwNbMMg))

### `FIN-121` — backtest_multiple_testing (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:monte_carlo_quant`)
- **DON'T:** NEVER run millions or billions of backtest simulations to pick the highest-performing historical strategy without correcting for selection and multiple-testing bias.
- **WHEN:** Searching historical market datasets across large parameter grids or strategy populations to select a trading model.
- **WHY:** Exhaustive historical simulation guarantees finding noise patterns that fit past data by chance, creating a false illusion of predictive skill that tells you nothing about future market draws and loses money live.
- **PROOF:** A Human in the Loop summary of Marcos Lopez de Prado's 'Advances in Financial Machine Learning' on 'the backtest illusion'—warning that massive simulation searches merely find a lottery ticket that already won. ([source](https://www.youtube.com/watch?v=BrVwYJ8oo4Q))

### `FIN-131` — corporate_action_price_adjustment (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:monte_carlo_quant`)
- **DON'T:** DO NOT run historical equity backtests or benchmark comparisons against buy-and-hold using unadjusted raw closing prices instead of split- and dividend-adjusted closes.
- **WHEN:** Computing daily returns and long-horizon equity curves for stocks or ETFs like SPY across multi-year histories.
- **WHY:** Raw closing prices omit dividend payouts and create artificial downward price cliffs on stock splits, systematically distorting signal triggers, understating buy-and-hold benchmarks, and manufacturing fake losses or gains.
- **PROOF:** hander quant ('Why Almost Every Backtest Lies: Build an Honest Backtest in Python') showing that SPY backtests from 2000-2025 must use adjusted closing prices or buy-and-hold appears artificially weak. ([source](https://www.youtube.com/watch?v=mzXxkAdfswE))

### `FIN-133` — equity_universe_survivorship_bias (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:monte_carlo_quant`)
- **DON'T:** NEVER backtest an equity trading universe composed solely of companies that survived to the end of the historical sample period.
- **WHEN:** Constructing historical stock universes or index constituent lists for cross-sectional or single-stock backtests.
- **WHY:** Excluding delisted, bankrupt, or acquired companies removes the worst left-tail losers from the historical sample, artificially inflating returns and win rates compared to trading the actual point-in-time universe.
- **PROOF:** hander quant ('Why Almost Every Backtest Lies: Build an Honest Backtest in Python') highlighting survivorship bias—stock lists containing only surviving companies—as one of the three classic backtest killers. ([source](https://www.youtube.com/watch?v=mzXxkAdfswE))

### `FIN-173` — adverse_selection_sniping (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:monte_carlo_quant`)
- **DON'T:** NEVER price passive limit-order market-making spreads off average realized volatility without subtracting winner-take-all stale-quote sniping losses.
- **WHEN:** Quoting continuous two-sided passive liquidity on continuous limit order books against faster cross-venue arbitrageurs.
- **WHY:** Because latency arbitrage is a winner-take-all 5-10 microsecond race consuming ~20% of major equity volume, even marginally slower market makers suffer systematic adverse selection whenever their stale quotes get picked off before cancel messages arrive.
- **PROOF:** Aquilina, Budish & O'Neill (2022 QJE / FCA Occasional Paper, BIS summary): exchange message-level data shows 5-10 microsecond latency-arbitrage races drive ~20% of FTSE 350 volume and impose a ~0.42-0.5 bps (~£60M/yr UK, ~$5B/yr global) tax on passive liquidity. ([source](https://www.bis.org/publications/working-paper-955-quantifying-high-frequency-trading-arms-race))

### `FIN-179` — variation_margin_liquidity_squeeze (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:monte_carlo_quant`)
- **DON'T:** NEVER hedge long physical inventories or forward production 1:1 with centrally cleared short futures without committed cash lines sized for extreme intraday variation-margin spikes.
- **WHEN:** Running hedged physical metal or natural gas books where futures hedges mark-to-market daily while physical cargoes monetize slowly.
- **WHY:** Variation margin is symmetric in accounting but asymmetric in liquidity timing: when prices spike violently, short paper hedges generate immediate intraday cash calls from clearing houses while paper gains on physical inventory cannot be monetized or pledged instantaneously. Procyclical margin models escalate cash demands precisely when credit dries up, triggering insolvency or bailouts.
- **PROOF:** 2022 LME nickel crisis (prices >$100,000/tonne; LME Clear faced ~$20B intraday margin calls on Tsingshan hedges) and Dutch TTF gas surge (€227–€339/MWh in 2022, forcing a multi-billion-euro German state bailout of Uniper). ([source](https://www.ecb.europa.eu/press/financial-stability-publications/fsr/special/html/ecb.fsrart202211_01~173476301a.en.html))

### `FIN-195` — fleet_abs_collateral_triggers (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:monte_carlo_quant`)
- **DON'T:** NEVER finance high-volatility fleet assets through ABS Variable Funding Notes without stress-testing mark-to-market collateral deficiency and OEM concentration triggers
- **WHEN:** Structuring bankruptcy-remote vehicle ABS facilities, dynamic overcollateralization tests, and fleet equity cushions
- **WHY:** Rental fleet ABS facilities run continuous mark-to-market valuation tests and OEM concentration caps; when secondary prices fall, collateral deficiency triggers force immediate cash equity injections or rapid amortization right as operating cash flow weakens.
- **PROOF:** Hertz Vehicle Financing III LLC (HVF III) 2024 Form 10-K disclosures: declining EV fair values pressured ABS asset-coverage and fleet equity cushions, requiring formal May 2024 facility amendments to cut the Tesla concentration limit and extend Series 2021-A Variable Funding Notes. ([source](https://www.sec.gov/Archives/edgar/data/47129/000165785325000015/htz-20241231.htm))

### `FIN-211` — fundamental_theorem_asset_pricing (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:monte_carlo_quant`)
- **DON'T:** NEVER assume every absolutely continuous local martingale measure in an incomplete continuous market is equivalent to the physical measure P.
- **WHEN:** Analyzing the geometry of pricing measures in incomplete continuous-time markets with non-unique ELMMs.
- **WHY:** Equivalence to P is not closed in the convex set of local martingale measures; non-uniqueness forces boundary local martingale measures that are absolutely continuous with respect to P yet assign zero probability to P-non-null events.
- **PROOF:** Freddy Delbaen & Walter Schachermayer ('The Existence of Absolutely Continuous Local Martingale Measures', citing Delbaen-Schachermayer 1994a Example 7.7) prove that whenever the set of local martingale measures for continuous S has more than one element, non-equivalent absolutely continuous local martingale measures exist. ([source](https://people.math.ethz.ch/~delbaen/ftp/preprints/ACMM.pdf))

### `FIN-213` — prime_brokerage_margining (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:monte_carlo_quant`)
- **DON'T:** NEVER finance long-tenor equity "bullet swaps" with fixed dollar initial margin that does not reset upward automatically as the underlying position appreciates.
- **WHEN:** Structuring initial margin schedules and reset clauses for OTC equity total return swaps and synthetic prime brokerage financing.
- **WHY:** When dollar initial margin stays static while stock prices double or triple, the percentage collateral buffer shrinks inversely with price appreciation—giving the counterparty maximum leverage precisely at peak valuation right before a mean-reversion crash.
- **PROOF:** Paul, Weiss Credit Suisse Special Committee Report (SEC Ex. 99.2, July 29, 2021) & BoE PRA Final Notice: Archegos's ~24-month "bullet" total return swaps froze initial margin in dollar terms for only a 5 bps fee upcharge; as single-name tech longs surged toward ~$24B gross notional at CS, IM % eroded and effective leverage spiked before CS's $5.5B loss in March 2021. ([source](https://www.sec.gov/Archives/edgar/data/1053092/000137036821000064/a210729-ex992.htm))

### `FIN-215` — repo_and_otc_margining (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:monte_carlo_quant`)
- **DON'T:** NEVER waive reverse-repo haircuts (100% financing) or Potential Future Exposure (PFE) initial margin on OTC derivatives for prestigious counterparties based on daily two-way variation margin alone.
- **WHEN:** Setting bilateral credit terms, repo haircuts, and ISDA initial-margin schedules for leveraged funds and institutional trading counterparties.
- **WHY:** Daily variation margin only settles yesterday's price moves; during a liquidity shock, asset values gap below collateral value faster than close-out and replacement take place, leaving zero-haircut creditors immediately undercollateralized.
- **PROOF:** President's Working Group on Financial Markets LTCM Report (April 1999, p. 11–17): Competitive pressure led banks to eliminate repo haircuts and rely on daily mark-to-market variation margin with <$5M loss thresholds and zero PFE collateral for LTCM, leaving dealers exposed to sudden gapping losses across >$1.4T gross notional derivatives in August–September 1998. ([source](https://home.treasury.gov/system/files/236/hedgfund.pdf))

### `FIN-216` — crowded_unwind_liquidity (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:monte_carlo_quant`)
- **DON'T:** NEVER return equity capital to investors without proportionally shrinking gross balance-sheet and derivatives positions, nor build positions exceeding market exit depth.
- **WHEN:** Managing fund redemptions, capital distributions, and position-size limits relative to exchange open interest and dealer market depth.
- **WHY:** Returning capital while holding gross exposures constant mechanically spikes leverage, while holding >5–10% of market open interest turns any forced liquidation into self-inflicted market impact that triggers margin calls across every remaining position.
- **PROOF:** President's Working Group on Financial Markets LTCM Report (April 1999): At year-end 1997, LTCM returned ~$2.7B (36% of equity) down to $4.8B without reducing its >$100B securities book or >$1.4T notional derivatives (holding >5–10% open interest in major futures); when losses hit in September 1998, positions could not be unwound without destructive price impact, forcing a $3.6B 14-bank consortium rescue. ([source](https://home.treasury.gov/system/files/236/hedgfund.pdf))

### `FIN-218` — retirement_drawdown (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:monte_carlo_quant`)
- **DON'T:** NEVER treat Year-1 crash survival or high 30-year nominal average returns as proof that sequence-of-returns risk has been neutralized.
- **WHEN:** A retiree evaluates withdrawal sustainability using either first-year market stress tests or multi-decade nominal return projections.
- **WHY:** A brief Year-1 drop in a rebalanced portfolio is absorbed by bond liquidity, and high 30-year nominal returns often accompany destructive inflation spikes; true retirement ruin is driven by an entire first decade of poor inflation-adjusted real returns eroding principal during ongoing draws.
- **PROOF:** Michael Kitces (Oct 1, 2014) shows for a 60/40 portfolio that Year-1 equity returns have only a 0.21 correlation with Safe Withdrawal Rate (even -42% in Year 1 yielded 5.34% SWR) and 30-year nominal returns correlate slightly negatively with SWR, whereas first-10-year real equity returns jump to a 0.79 correlation. ([source](https://www.kitces.com/blog/understanding-sequence-of-return-risk-safe-withdrawal-rates-bear-market-crashes-and-bad-decades/))

### `FIN-224` — parameter_estimation_asymmetry (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:monte_carlo_quant`)
- **DON'T:** NEVER plug unshrunk backtested sample mean returns directly into Kelly or mean-variance optimizers without conservative haircuts for estimation error
- **WHEN:** Constructing optimal portfolios or sizing Kelly bets from historical return samples, factor backtests, or noisy alpha forecasts
- **WHY:** Optimizer sensitivity to expected-return error dwarfs variance and covariance errors by an order of magnitude—especially at low Arrow-Pratt risk aversion like log utility—so modest overestimation of mean edge silently pushes live sizing past 2x true Kelly into negative growth.
- **PROOF:** MacLean, Thorp & Ziemba (2010, Table 1 citing Chopra & Ziemba 1993): certainty-equivalent wealth losses from errors in means vs variances vs covariances follow a 20:2:1 ratio; at risk tolerance 50, mean errors inflict 22.50x the loss of covariance errors and 10.98x the loss of variance errors (56.84x and 21.42x at risk tolerance 75). ([source](https://www.stat.berkeley.edu/~aldous/157/Papers/Good_Bad_Kelly.pdf))

### `FIN-226` — absorbing_barrier_path_dependence (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:monte_carlo_quant`)
- **DON'T:** NEVER treat a mean-reverting asset as recoverable in an inverse ETP whose prospectus embeds an intraday or closing forced-termination trigger
- **WHEN:** Betting on volatility mean-reversion via structured ETNs, inverse ETPs, or leveraged vehicles subject to acceleration clauses or maintenance liquidations
- **WHY:** Even when the underlying process (volatility) reliably mean-reverts over weeks, an absorbing barrier (such as an 80% drop acceleration clause or margin closeout) locks in terminal realization at the trough, permanently severing the position before mean reversion occurs.
- **PROOF:** Cboe & SEC Exhibit 99.1 data (Feb 2018): on Feb 5, 2018, S&P 500 fell -4.10% (2,762.13 to 2,648.94) while VIX jumped +115.6% (17.31 to 37.32) and VIX futures rose ~100% around the 4:00-4:15 PM ET close; XIV's >=80% drop triggered Credit Suisse's Event Acceleration (cash-settled Feb 21), and SVXY fell -88.4% ($105.60 to $12.24) before cutting leverage to -0.5x. ([source](https://www.yxinsights.com/p/volmageddon-2018))

### `FIN-227` — realization_utility_trap (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:python_math_sim`)
- **DON'T:** NEVER assume annual mark-to-market risk limits neutralize disposition-effect loss holding when traders derive utility from discrete trade realizations
- **WHEN:** Designing trading risk controls, stop-loss governance, or behavioral models where entry cost serves as the psychological reference point at liquidation
- **WHY:** Annual-wealth prospect theory fails to reliably generate the disposition effect and often predicts selling losers instead; the trap stems specifically from the discrete psychological jolt of realizing a loss relative to purchase price, causing traders to escalate commitment on underwater positions until external rules force exit.
- **PROOF:** Barberis & Xiong (2009, Journal of Finance 64(2):751-784): solving optimal multi-period trading under Tversky-Kahneman (1992) preferences over T>=2 periods shows annual-profit prospect theory frequently predicts the opposite of the disposition effect across (mu, T) regimes, whereas utility defined over realized gains and losses reliably produces holding losers and selling winners. ([source](https://wxiong.mycpanel.princeton.edu/papers/disposition.pdf))

### `FIN-175` — luld_etf_liquidity_halts (`SCAR-S2` · `CRAFT` · `CODE-PROVABLE:monte_carlo_quant`)
- **DON'T:** NEVER leave automated ETF market-making or stop-loss execution algos active using stale primary-exchange reference prices when constituent equities are delayed or halted.
- **WHEN:** Market-making Exchange-Traded Products (ETPs/ETFs) during market-open gap shocks or NYSE Rule 48 delayed openings.
- **WHY:** When underlying basket stocks delay opening, ETFs print against stale reference prices and repeatedly trip LULD collars; automated risk controls misread real dislocations as corrupt feeds and withdraw liquidity, causing cascading reopening loops and 20%-40%+ NAV discounts.
- **PROOF:** SEC Staff Post-Mortem on August 24, 2015: a record 1,278 Limit Up-Limit Down (LULD) halts occurred, with 83% (1,058 pauses across 327 ETPs) hitting ETFs/ETPs and driving temporary secondary discounts of 20% to over 40% below actual NAV. ([source](https://www.sec.gov/files/litigation/admin/2018/33-10463.pdf))

### `FIN-013` — distressed_capital_structure_priority (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** Do not assume junior creditors or equity receive cash proceeds in a Section 363 sale when senior secured noteholders sit atop pre-petition and DIP term loans.
- **WHEN:** When a secured noteholder/lender leads a ~$40.0M Section 363 asset acquisition structured via debt assumption and credit bidding.
- **WHY:** By combining assumption/payoff of pre-petition ($9.575M) and DIP facilities with a $19.0M+ credit bid of 10% Senior Secured Notes, the senior secured stack absorbs virtually the entire ~$40.0M enterprise consideration in non-cash debt release rather than distributing cash to lower-priority classes.
- **PROOF:** Ambassadors International Inc. Form 8-K (2011-04-07): Estimated ~$40.0M purchase consideration consists of cash/assumption of $9.575M 2010 Credit Agreement term loans and DIP obligations, a credit bid and release of at least $19.0M of 10% Senior Secured Notes, and assumption of specified liabilities. ([source](https://www.sec.gov/Archives/edgar/data/946842/000089968111000129/ambassadors-8k_040711.htm))

### `FIN-014` — distressed_credit_pricing (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** Never model Chapter 11 DIP borrowing costs at standard corporate revolver spreads or assume unrestricted corporate use of drawn funds.
- **WHEN:** When underwriting or forecasting cash burn under a two-tranche (Revolving + FILO) retail Chapter 11 DIP Credit Agreement.
- **WHY:** General corporate draws are strictly constrained by a lender-mandated DIP budget, FILO tranches price at punitive distressed spreads (1-month LIBOR + 10.00%), and any Event of Default imposes an immediate +2% per annum rate step-up that accelerates estate cash drain.
- **PROOF:** hhgregg, Inc. Form 8-K (2017-03-07): Revolving Loans carry Base Rate + 3.00% (subject to the DIP budget for general corporate purposes), FILO Loans carry 1-month LIBOR + 10.00%, and any Event of Default raises the interest rate by 2% per annum. ([source](https://www.sec.gov/Archives/edgar/data/1396279/000139627917000023/a8-kshell3617.htm))

### `FIN-017` — financial_statement_presentation (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** Do not record unrealized gains or losses on equity securities held in another company as Other Comprehensive Income (OCI) instead of recognizing them in Net Income (Loss).
- **WHEN:** When accounting for equity investments under ASU 2016-01 (ASC Subtopic 825-10), even if the shares are held in a third-party trust account outside company control and cannot be sold due to a post-merger lock-up.
- **WHY:** ASU 2016-01 mandates that fair-value changes on equity investments flow through Net Income (Loss) regardless of lock-up restrictions or third-party trust custody; routing them to OCI artificially shields reported earnings/EPS from equity mark-to-market volatility while leaving cash flow and liquidity unchanged.
- **PROOF:** Black Ridge Oil & Gas, Inc. (SEC Form 8-K, 2020-05-15) was advised by M&K CPAS, PLLC to restate its FY2019 Form 10-K and Q3 2019 Form 10-Q under ASU 2016-01 (ASC Subtopic 825-10) because unrealized gains/losses on Allied Esports Entertainment (AESE) shares held in a locked-up Continental Stock trust account were erroneously placed in OCI instead of Net Income (Loss). ([source](https://www.sec.gov/Archives/edgar/data/1490161/000168316820001630/brog_8k.htm))

### `FIN-018` — fundamental_financial_analysis (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** Do not treat unaudited interim Form 10-Q results or stable ending cash positions in R&D-stage companies as sufficient verification against expense-versus-prepaid-asset misclassifications.
- **WHEN:** When evaluating unaudited interim 10-Q cash burn and R&D expense run-rates of clinical or R&D-stage issuers prior to their audited Form 10-K close.
- **WHY:** Because misclassifying a prepaid asset as an R&D expense leaves ending cash unchanged and interim 10-Q statements lack full year-end audit cut-off testing, distorted burn-rate and operating-loss figures persist across consecutive quarters until the annual close invalidates all prior interim releases.
- **PROOF:** Annovis Bio, Inc. (SEC Form 8-K, 2023-03-06) carried material R&D-versus-prepaid-asset misclassifications through three consecutive unaudited 2022 Form 10-Q filings (March 31, June 30, and September 30, 2022) without altering its cash position at any period end until its year-end close uncovered the errors. ([source](https://www.sec.gov/Archives/edgar/data/1477845/000110465923029078/tm238624d1_8k.htm))

### `FIN-026` — margin_maintenance (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT rely on the 25% statutory maintenance margin floor or assume you will choose which holdings are sold during a margin call.
- **WHEN:** Holding leveraged securities in a brokerage margin account where house maintenance requirements exceed the 25% U.S. regulatory minimum and standard margin agreements govern liquidation.
- **WHY:** Brokers can enforce stricter house maintenance ratios (e.g., 40%) that trigger margin calls well before 25% equity is breached, and margin contracts authorize the broker to liquidate arbitrary positions without your consent or selection, locking in losses at market troughs.
- **PROOF:** Investopedia margin example in money.stackexchange.com/a/9514: a $20,000 portfolio with $10,000 debt falling to $15,000 ($5,000 equity) passes a 25% floor ($3,750) yet breaches a 40% house requirement ($6,000). ([source](https://money.stackexchange.com/a/9514))

### `FIN-027` — margin_regulation (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT execute 4 or more day trades within 5 business days in a U.S. margin account holding less than $25,000 in equity.
- **WHEN:** Opening and closing equity positions within the same trading day in a U.S.-regulated margin account funded below the $25,000 threshold.
- **WHY:** Completing 4+ round-trip day trades in 5 business days triggers automatic SEC Pattern Day Trader classification, imposing a mandatory $25,000 minimum equity floor, issuing an immediate day-trading margin call, and freezing normal trading clearance for days even after cash is deposited.
- **PROOF:** Retail margin trader with $6,900 equity hit with a $14,852.63 day-trading margin call and 1-week account restriction under SEC Pattern Day Trader rules (money.stackexchange.com/a/6435). ([source](https://money.stackexchange.com/a/6435))

### `FIN-028` — market_microstructure_equities (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** Do not deploy daily OHLCV-based equity market microstructure signals in low-volatility, stable market regimes or extrapolate high-volatility returns into calm periods.
- **WHEN:** Running daily OHLCV-based market-neutral microstructure signals across US equities under realistic transaction costs during calm, low-volatility regimes.
- **WHY:** Daily OHLCV microstructure signals require elevated information arrival and trading activity to overcome transaction costs; in stable, low-volatility regimes, reduced information flow degrades signal edge into negative net quarterly returns.
- **PROOF:** Interpretable Hypothesis-Driven Trading: A Rigorous Walk-Forward Validation Framework for Market Microstructure Signals (arXiv:2512.12924v1): across 100 US equities and 34 rolling walk-forward periods (2015–2024) with realistic transaction costs, five microstructure patterns returned +0.60% quarterly in high-volatility 2020–2024 but lost -0.16% quarterly during stable 2015–2019 markets. ([source](http://arxiv.org/abs/2512.12924v1))

### `FIN-030` — non_gaap_vs_gaap_divergence (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** Do not use an unchanged operational "licensing billings" metric as assurance that GAAP revenue and unbilled receivables are accurately recorded.
- **WHEN:** When analyzing or monitoring licensing-business issuers that report operational billings metrics alongside GAAP revenue and unbilled receivables.
- **WHY:** Operational billings track customer invoicing rather than GAAP revenue recognition and unbilled receivables; a contract-level GAAP recognition omission leaves billings completely intact, creating a false sense of operational continuity while multi-million-dollar GAAP misstatements accumulate.
- **PROOF:** Rambus Inc. (SEC Form 8-K, 2021-03-16) explicitly confirmed that its licensing billings operational metric did not change across any of the Non-Reliance Periods (Q3 2019 through FY2020) despite a $7.0 million to $8.0 million understatement of GAAP revenue and unbilled receivables on an impacted customer agreement. ([source](https://www.sec.gov/Archives/edgar/data/917273/000119312521082252/d154551d8k.htm))

### `FIN-043` — speculative_bubble_tail_risk (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** Do NOT calibrate tail-risk limits during valuation-detached "New Economy" speculative bubbles (with triple-digit P/E ratios) assuming drawdowns conform to the normal bulk return distribution.
- **WHEN:** Speculative equity bubbles fueled by "New Economy" narratives and triple-digit price-to-earnings ratios (e.g., 1997–April 2000 Nasdaq and October 1929).
- **WHY:** Log-periodic speculative bubble dynamics concentrate crash energy into extreme tail drawdowns that statistically separate from the bulk drawdown distribution at >99% confidence, causing bulk-calibrated risk models to severely understate drawdown severity.
- **PROOF:** Paper "The Nasdaq crash of April 2000: Yet another example of log-periodicity in a speculative bubble ending in a crash" (arXiv:cond-mat/0004263v4): documents the Nasdaq Composite's >35% fall from 5133 (March 10, 2000) to 3321 (April 14, 2000, including a ~10% daily drop) and the October 1929 crash, showing largest drawdowns are outliers at >99% confidence under log-periodic bubble dynamics. ([source](http://arxiv.org/abs/cond-mat/0004263v4))

### `FIN-048` — tax_wash_sale (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT sell a security at a loss on December 31 and repurchase the same security on January 1 assuming the calendar year rollover resets the wash-sale clock.
- **WHEN:** When executing year-end tax-loss harvesting on depreciated positions within 30 calendar days before or after December 31.
- **WHY:** The IRS 30-day wash-sale window runs continuously across calendar year boundaries; repurchasing within 30 days—even on January 1 of the following tax year—disallows the current-year loss deduction because the investor did not significantly change their economic position.
- **PROOF:** StackExchange Money tax-loss harvesting thread confirming a December 31 loss sale followed by a January 1 repurchase triggers the 30-day wash-sale rule and fails to realize the loss for the closing tax year. ([source](https://money.stackexchange.com/a/148173))

### `FIN-050` — tax_wash_sale (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT claim an initial day-trade loss directly as a standalone tax deduction—nor report a subsequent profitable trade without adding the disallowed loss to its cost basis—after re-entering the same ticker within 30 days.
- **WHEN:** When day trading or repeatedly re-entering the same stock within 30 days after realizing a loss on an earlier round-trip.
- **WHY:** Under IRS wash-sale rules, the initial loss is disallowed as a standalone deduction and must be added to the replacement shares' cost basis; claiming the initial loss directly violates wash-sale rules, while reporting the replacement sale without basis adjustment overstates taxable profit instead of reflecting the true net loss.
- **PROOF:** StackExchange Money day-trader wash-sale calculation: buying 100 shares at $100 and selling at $90 ($1,000 loss), then buying 100 shares next day at $85 and selling at $90 ($500 apparent profit), bars claiming the $1,000 loss directly; adding the $1,000 disallowed loss to the $8,500 replacement purchase yields a $9,500 basis against $9,000 proceeds ($500 net loss). ([source](https://money.stackexchange.com/a/36458))

### `FIN-052` — venture_debt_and_warrants (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** Do not treat private/angel-syndicate secured promissory notes with attached equity warrants as soft venture capital that avoids bankruptcy acceleration.
- **WHEN:** When a small-cap issuer finances via individual/LLC-syndicated secured promissory notes ($2,224,278) paired with common stock warrants prior to a Chapter 11 filing.
- **WHY:** Even small private-syndicate Note Purchase and Security Agreements treat a Chapter 11 filing as an automatic Item 2.04 Event of Default accelerating or increasing the secured debt obligation while leaving the attached common stock warrants structurally subordinated behind secured debt recovery.
- **PROOF:** Lenco Mobile Inc. Form 8-K (2014-09-11), "SEC 8-K Event of Default & Ch.11: LENCO MOBILE INC.  (CIK 0001100202) (2014-09-11)".04: The Sept 6, 2014 Chapter 11 filing (W.D. Wash. Case Nos. 14-16660-KAO and 14-16659-KAO) constituted an Event of Default under the July 30, 2012 First Note Purchase and Security Agreement ($2,224,278 secured promissory notes + common stock warrants) and Second Note Purchase Agreement. ([source](https://www.sec.gov/Archives/edgar/data/1100202/000114420414055308/v388928_8k.htm))

### `FIN-074` — ponzi_margin_transfer_clawback (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER accept margin deposits from an opaque hedge fund without rigorous good-faith verification when red flags exist, or assume clearing-account transfers are shielded from bankruptcy clawback.
- **WHEN:** When a broker-dealer or clearing firm receives margin payments from a leveraged fund that is concealing massive trading losses or raising new investor cash to cover shortfalls.
- **WHY:** If the fund collapses into bankruptcy as a Ponzi scheme, transfers into its margin account within the lookback period can be deemed made with actual intent to hinder, delay, or defraud creditors under 11 U.S.C. § 548(a)(1)(A), exposing the clearing broker as an 'initial transferee' under § 550(a) to full clawback unless it affirmatively proves good faith.
- **PROOF:** Bear, Stearns Securities Corp. v. Gredd (In re Manhattan Investment Fund Ltd.), 359 B.R. 510 (Bankr. S.D.N.Y. 2007), rev'd in part & aff'd in part, 07 Civ. 2511 (S.D.N.Y. Dec. 17, 2007) (Bankruptcy Court avoided $141.4M in margin transfers to Bear Stearns as an initial transferee lacking proven good faith). ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `FIN-076` — bankruptcy_ponzi_transfer_avoidance (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER assume distributions received from an investment pool are final or immune from federal and state fraudulent-transfer avoidance once the manager enters bankruptcy.
- **WHEN:** When receiving payouts or redemptions from a pooled investment manager who subsequently files for Chapter 11 bankruptcy and faces federal criminal fraud charges.
- **WHY:** A bankruptcy trustee can invoke both 11 U.S.C. § 548(a) and parallel state fraudulent-transfer statutes such as California Civil Code § 3439.04(a) on summary judgment to avoid and claw back transfers made during the operation of a Ponzi scheme.
- **PROOF:** Johnson v. Neilson (In re Reed E. Slatkin), No. 06-56334 (9th Cir. May 6, 2008) (affirming summary judgment avoiding transfers made during Slatkin's Ponzi scheme under 11 U.S.C. § 548(a) and Cal. Civ. Code § 3439.04(a)). ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `FIN-077` — unaudited_interpartnership_fund_accounts (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER treat a clean audit opinion on a registered broker-dealer as proof of solvency or asset existence for an affiliated unregistered fund when inter-entity accounts go unaudited.
- **WHEN:** When allocating institutional capital into an investment complex combining a regulated broker-dealer, a registered investment advisor, and an affiliated unregistered partnership with cross-entity fund transfers.
- **WHY:** Auditing only the regulated broker-dealer while excluding its interpartnership account with an unregistered affiliate leaves a blind spot where operators can shuttle and commingle investor funds across entities for over a decade despite clean audit opinions on the regulated entity.
- **PROOF:** Iowa Public Employees' Retirement System v. Deloitte & Touche LLP (S.D.N.Y. Sept. 27, 2013) (Paul Greenwood and Stephen Walsh ran a 1996–2009 Ponzi scheme across registered broker-dealer WGTC, RIA WCM, and unregistered WGTI while Deloitte issued clean audits on WGTC without auditing the WGTC–WGTI interpartnership account). ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `FIN-078` — auditor_10b5_scienter_threshold (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER underwrite fund fraud risk on the assumption that an external auditor's overlooked red flags or 'shoddy' audit guarantees investor recovery under Exchange Act § 10(b) and Rule 10b-5.
- **WHEN:** When an institutional investor suffers Ponzi losses at an audited broker-dealer complex and relies on federal securities-fraud litigation against the outside auditor to recoup losses.
- **WHY:** Under Exchange Act § 10(b) and SEC Rule 10b-5, proving an auditor conducted a 'shoddy' audit, overlooked red flags questioning client soundness, or omitted an interpartnership account establishes at most negligence—falling short of the recklessness/scienter required to survive dismissal.
- **PROOF:** Iowa Public Employees' Retirement System v. Deloitte & Touche LLP (S.D.N.Y. Sept. 27, 2013; citing 919 F. Supp. 2d 321) (denying reconsideration of Rule 10b-5 dismissal against Deloitte despite allegations it skipped auditing the WGTC–WGTI interpartnership account). ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `FIN-079` — innocent_investor_ponzi_profit_clawback (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER treat payouts exceeding your principal investment from a high-return trading pool as irrevocable, even if you are a completely innocent investor with zero knowledge of fraud.
- **WHEN:** When receiving distributions in excess of invested principal from an agent or manager whose promised trading returns later collapse into a state securities receivership.
- **WHY:** State securities regulators and court-appointed receivers can maintain enforcement actions directly against innocent victims to compel disgorgement of 'unreasonable profits' received above invested principal, leaving only equitable setoffs as a partial defense.
- **PROOF:** Oklahoma Department of Securities ex rel. Faught v. Blair (Okla. Feb. 23, 2010) (holding that both the state securities regulator under the Oklahoma Uniform Securities Act and a court-appointed receiver may sue innocent Ponzi victims to recover unreasonable profits above their investments). ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `FIN-083` — delaware_derivative_demand_futility_pleading (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER file a shareholder derivative action over executive insider selling against a Delaware corporation without either making a pre-suit board demand or pleading demand futility with Delaware-law particularity.
- **WHEN:** When minority shareholders bring derivative insider-selling or financial-reporting claims in state court against officers and directors of a Delaware-incorporated company.
- **WHY:** Even when asserting state statutory claims such as California Corporations Code § 25402 in a California forum, Delaware's internal-affairs demand-futility standard governs; failing to plead director-level futility with Delaware particularity results in dismissal without leave to amend.
- **PROOF:** Leyte-Vidal v. Semel, No. H037762 (Cal. Ct. App. Oct. 23, 2013) (affirming demurrer sustained without leave to amend on Cal. Corp. Code § 25402 insider-selling and fiduciary claims against 15 Yahoo! officers/directors for insufficient Delaware demand-futility pleading). ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `FIN-084` — pre_release_financial_column_insider_trading (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER trade ahead of the scheduled release of an embargoed financial publication's stock-picking column on the assumption that third-party journalism is outside insider-trading law.
- **WHEN:** When obtaining advance stock selections from a market-moving periodical such as Business Week's 'Inside Wall Street' prior to its embargoed online (Thursday 5:00 p.m. EST) or newsstand (Friday) publication.
- **WHY:** Pre-publication editorial security procedures create protected confidential information owned by the publisher, so trading on misappropriated advance column contents before public release constitutes criminal securities fraud under 15 U.S.C. § 78j(b) and SEC Rule 10b-5.
- **PROOF:** United States v. Falcone, 97 F. Supp. 2d 297 (E.D.N.Y. 2000) (denying Rule 29(c) motion and upholding jury conviction under 15 U.S.C. § 78j(b) and 17 C.F.R. § 240.10b-5 for trading on pre-release Business Week 'Inside Wall Street' columns). ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `FIN-086` — sipa_subsequent_transfer_clawback (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT rely on receiving transfers indirectly through feeder funds to shield custodial or banking affiliates from SIPA clawback proceedings.
- **WHEN:** Acting as a downstream service provider, trustee, administrator, or bank receiving subsequent transfers from feeder funds invested in a SIPA-regulated broker-dealer.
- **WHY:** Under the Securities Investor Protection Act (15 U.S.C. §§ 78aaa et seq.), a liquidation trustee can bring adversary proceedings to avoid and recover not only initial transfers to feeder funds but also subsequent transfers routed to downstream banking and trust affiliates.
- **PROOF:** Picard v. HSBC Bank PLC (In re Bernard L. Madoff Investment Securities LLC), Bankr. S.D.N.Y. (Dec. 14, 2016) (SIPA Trustee proceeding under 15 U.S.C. §§ 78aaa et seq. to avoid and recover initial transfers to Alpha Prime and Senator and subsequent transfers to HSSB, HITSB, HBB, HSSL, and HSBC Bank plc) ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `FIN-087` — sipa_bankruptcy_crossclaim_jurisdiction (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT bring state-law or foreign-law tort and contract cross-claims against co-defendant custodians inside a SIPA bankruptcy adversary proceeding.
- **WHEN:** Litigating feeder-fund recovery claims against third-party banks or administrators while both are named as transferees in a SIPA Trustee's avoidance action.
- **WHY:** Bankruptcy courts lack subject-matter jurisdiction over non-core third-party cross-claims sounding in state or foreign law (e.g., fraud, negligence, breach of fiduciary duty, Luxembourg law) and will decline supplemental jurisdiction, resulting in dismissal.
- **PROOF:** Picard v. HSBC Bank PLC (In re Bernard L. Madoff Investment Securities LLC), Bankr. S.D.N.Y. (Dec. 14, 2016) (granting HSBC Defendants' motion to dismiss Alpha Prime and Senator cross-claims for fraud, negligence, breach of contract, fiduciary duty, and Luxembourg law violations) ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `FIN-088` — sec_rule_10b5_tippee_gift_liability (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER trade on confidential corporate information received from a friend or relative on the assumption that lack of monetary payment to the insider avoids liability.
- **WHEN:** Evaluating material nonpublic corporate information obtained directly or indirectly from an insider who is a friend or relative-by-marriage without any quid pro quo exchange.
- **WHY:** Under Section 10(b) of the Securities Exchange Act of 1934, SEC Rule 10b-5, and Dirks v. SEC, a tipper's personal benefit is inferred when making a gift of confidential information to a trading relative or friend, transferring the fiduciary duty and exposing the trading tippee to criminal securities fraud liability.
- **PROOF:** Salman v. United States, No. 15-628, 580 U.S. ___ (Dec. 6, 2016) (affirming federal securities-fraud conviction under Section 10(b), SEC Rule 10b-5, and Dirks v. SEC, 463 U.S. 646, 664) ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `FIN-090` — slusa_martin_act_claim_preclusion (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT structure investor recovery suits against intermediary banks for feeder-fund Ponzi losses as covered state-law claims subject to SLUSA or Martin Act preclusion.
- **WHEN:** Pursuing private investor litigation against major banking or custodial institutions (such as JPMorgan or BNY) after feeder funds collapse in an underlying securities Ponzi scheme.
- **WHY:** Federal courts dismiss private state-law investor claims targeting third-party banks in securities feeder collapses as statutorily precluded by the Securities Litigation Uniform Standards Act of 1998 (15 U.S.C. § 78bb(f)) and, alternatively, New York's Martin Act (N.Y. Gen. Bus. Law §§ 352 et seq.).
- **PROOF:** Trezziova v. Kohn (2d Cir. Sept. 16, 2013) (reviewing S.D.N.Y. dismissal of investor claims against JPMorgan Chase & Co. and Bank of New York Mellon as precluded by SLUSA, 15 U.S.C. § 78bb(f), and New York's Martin Act, N.Y. Gen. Bus. Law §§ 352 et seq.) ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `FIN-160` — bnpl_phantom_debt_stacking (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT rely solely on traditional credit-bureau DTI and delinquency scores to price BNPL underwriting when borrowers stack unreported installment loans across rival apps.
- **WHEN:** Underwriting point-of-sale BNPL or subprime unsecured loans while Pay-in-4 obligations remain absent from major credit bureau files.
- **WHY:** Each lender is blind to concurrent off-bureau "phantom debt" owed to competitors; cash-constrained borrowers stack multiple apps for essentials, and when macro rates or living costs rise, simultaneous auto-debits fail in a nonlinear default cascade uncaptured by single-lender scorecards.
- **PROOF:** A CFPB study across Affirm, Klarna, Afterpay, Sezzle, Zip, and PayPal found ~63% of BNPL borrowers held multiple simultaneous loans during the year and one-third stacked across multiple providers concurrently while carrying higher credit-card debt. ([source](https://files.consumerfinance.gov/f/documents/cfpb_BNPL_Report_2025_01.pdf))

### `FIN-162` — exchange_proof_of_reserves_omissions (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER rely on or market a point-in-time Merkle-tree Proof of Reserves snapshot as proof of exchange solvency
- **WHEN:** When a centralized exchange publishes on-chain wallet balances and user Merkle inclusions without an independent audit of total liabilities
- **WHY:** Asset-only snapshots prove wallet control at a single second but ignore off-chain corporate debt, undisclosed loans, and borrowed "window-dressing" balances returned right after the snapshot. An exchange can show >100% on-chain reserves on snapshot day while remaining deeply insolvent on a net-equity basis.
- **PROOF:** After Mazars reviewed Binance's December 2022 BTC Proof of Reserves snapshot, the PCAOB warned investors that PoR reports are not financial audits and omit liabilities, and Mazars abruptly halted all crypto attestation work and removed its reports. ([source](https://banxa.com/learn/security-and-self-custody/what-is-proof-of-reserves))

### `FIN-164` — unregistered_retail_crypto_yield (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER launch retail crypto interest accounts without Securities Act and Investment Company Act registration or exemption
- **WHEN:** When a centralized crypto platform pools retail deposits to lend institutionally and pays depositors promised interest yields
- **WHY:** Pooling customer assets to fund yield-bearing loans triggers securities-offering registration duties and Investment Company Act restrictions. Enforcement orders impose massive civil penalties and force immediate freezes on new deposit inflows, cutting off the liquidity needed to service short-term liabilities.
- **PROOF:** In February 2022, BlockFi settled SEC and 32-state charges for $100M for failing to register its BlockFi Interest Accounts (BIAs) and violating Investment Company Act provisions, halting U.S. retail interest account growth prior to its 2022 bankruptcy. ([source](https://www.sec.gov/newsroom/press-releases/2022-26))

### `FIN-165` — iso_commission_stacking_spiral (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER pay Independent Sales Organizations (ISOs) uncapped 5%–15% upfront cash commissions on gross MCA funded volume without strict early-stacking clawbacks
- **WHEN:** Distributing high-factor-rate Merchant Cash Advances through third-party ISO brokers to cash-constrained small businesses
- **WHY:** Uncapped upfront commissions on gross funded volume without clawbacks reward brokers for churning existing borrowers into second, third, and fourth simultaneous daily-ACH MCAs ("stacking") or fee-heavy "reverse consolidations." Combined daily debits rapidly exceed the merchant's operating cash margin, guaranteeing strategic default or bankruptcy and destroying net recovery across all stacked positions.
- **PROOF:** Industry ISO channel structures documented in Troutman litigation analyses and OnDeck 10-K/regulatory records pay 5%–15%+ commissions on funded volume; NYAG's Yellowstone Capital case detailed 18,000+ merchants trapped in stacked daily-ACH advances up to 820% APR. ([source](https://www.troutman.com/insights/in-re-kossoff-pllc-takeaways-for-smb-lenders-and-funders/))

### `FIN-169` — joint_back_office_margin (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER structure a proprietary trading desk inside a Joint Back Office (JBO) account without keeping liquidating equity strictly above $1,000,000 and above SEC haircut levels.
- **WHEN:** Using a Regulation T § 220.7 JBO arrangement with a carrying broker-dealer to obtain exempt proprietary margin leverage.
- **WHY:** If account equity drops below the $1M floor or below SEC Rule 15c3-1 position haircuts, the carrying broker must absorb the deficiency as a dollar-for-dollar deduction against its own net capital, forcing immediate position liquidation or JBO termination regardless of strategy alpha.
- **PROOF:** Regulation T (12 CFR § 220.7) and FINRA JBO interpretive rules requiring at least $1,000,000 in minimum liquidating equity (exclusive of ownership stock in the carrying firm) and mandating direct SEC Rule 15c3-1 net-capital deductions on carrying brokers for any JBO haircut shortfall. ([source](https://www.finra.org/rules-guidance/notices/00-51))

### `FIN-178` — commodity_repo_risk_allocation (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER assume a commodity repo sale of metal backed by third-party-authenticated warehouse receipts is void for common mistake if the receipts later prove forged.
- **WHEN:** Acting as seller or intermediary in structured metal repo trades relying on warehouse operator verification of receipts.
- **WHY:** English Commercial Court precedent holds that standard repo contracts allocate the risk of counterfeit or non-existent collateral to the seller, so common mistake does not void the trade even when the warehouse operator mistakenly authenticated the forged receipts. Warehouse operators also shield themselves with limitation clauses tested under UCTA 1977, leaving the repo seller exposed.
- **PROOF:** Natixis v Marex Financial and Access World [2019] EWHC 2549 (Comm): Natixis recovered tens of millions in hedge close-out losses from seller Marex on forged nickel warehouse receipts mistakenly authenticated by Access World. ([source](https://www.nortonrosefulbright.com/content/dam/nrf-eds/media-library/files/nrf/inside-disputes/inside-disputes-six-key-cases-on-commodities-disputes-question-3.pdf))

### `FIN-184` — fcpa_benchmark_manipulation_nexus (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER assume foreign state-oil-company bribery risks only DOJ FCPA exposure while staying insulated from US derivatives regulators if you trade around price benchmarks.
- **WHEN:** Sourcing physical crude or fuel oil tenders from state-owned enterprises while trading swaps or futures settled against Platts Market on Close (MOC) assessments.
- **WHY:** US regulators now link overseas tender corruption directly to Commodity Exchange Act (CEA) fraud and benchmark manipulation jurisdiction. Securing corrupt tender advantages or skewing physical trades during Platts MOC windows triggers dual DOJ criminal FCPA forfeitures plus massive CFTC manipulation penalties and disgorgement.
- **PROOF:** DOJ & CFTC enforcement sweep (>$1.7B combined penalties): Vitol paid $163M+ including a $95M CFTC penalty tying foreign bribery to Platts fuel-oil benchmark manipulation; Glencore paid >$1.1B (DOJ/CFTC); Gunvor paid $661M (DOJ Ecuador); Trafigura paid ~$126M (DOJ Brazil). ([source](https://www.gibsondunn.com/wp-content/uploads/2021/01/what-the-cftcs-settlement-with-vitol-inc-portends-about-enforcement-trends.pdf))

### `FIN-185` — cat_bond_liquidity_mismatch (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER package lower-layer indemnity catastrophe bonds from litigation-stressed primary insurers inside open-ended UCITS funds with frequent NAV redemptions
- **WHEN:** Structuring retail or open-ended UCITS cat-bond funds and marking secondary ILS books immediately after catastrophe landfall
- **WHY:** In thin post-landfall OTC markets, dealers widen quotes to price unknown loss creep and trapped-collateral lockup before claims adjusters even inspect sites, forcing daily/weekly NAV vehicles to crystallize artificial losses or fire-sale notes to meet redemptions.
- **PROOF:** Following Hurricane Ian's Sept 28, 2022 Florida landfall (Verisk $42B-$57B estimate), the Swiss Re Global Cat Bond Index fell ~10% and its US hurricane sub-index ~32% by Sept 30 on thin dealer quotes embedding liquidity and trapped-collateral discounts, forcing UCITS funds to book NAV markdowns on Florida indemnity bonds that later settlements partly reversed (index ended 2022 down 2.2%). ([source](https://algopolis.eu/glossary/hurricane-ian-shock-to-the-cat-bond-market))

### `FIN-186` — ucits_unlisted_threshold (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT cure a UCITS 10% unlisted-asset breach by cross-listing illiquid stocks on thin venues like TISE
- **WHEN:** When an open-ended UK or EU UCITS fund approaches the 10% NAV limit on unquoted or unlisted equities.
- **WHY:** Thin technical listings do not create real trading depth; during redemption waves, early redeemers exit at stale NAVs (first-mover advantage) while remaining investors are trapped, triggering regulatory redress orders.
- **PROOF:** FCA Final Notice (Apr 2024) on Link Fund Solutions over LF Woodford Equity Income Fund (suspended June 3, 2019) cited TISE secondary listings to bypass the 10% unlisted cap; preliminary redress reached £298M, settling up to £230M. ([source](https://www.fca.org.uk/publication/decision-notices/woodford-investment-management-ltd-2025.pdf))

### `FIN-187` — marketing_rule_hypothetical_performance (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER publish annualized short-window backtests or model returns on public sites without audience-relevance policies
- **WHEN:** When marketing hedge fund, SMA, or quantitative strategies via websites, apps, or mass pitch decks.
- **WHY:** SEC Marketing Rule 206(4)-1 bars hypothetical performance unless written policies ensure it matches the specific recipient's financial situation—which public distribution inherently fails—resulting in strict enforcement sweeps.
- **PROOF:** In Aug 2023, SEC fined Titan Global Capital Management >$1M ($850K penalty, $192,454 disgorgement, $7,598 interest) under Rule 206(4)-1 for advertising 2,700% annualized crypto returns from a 3-week window without written relevance policies. ([source](https://www.sec.gov/newsroom/press-releases/2023-153))

### `FIN-191` — weekend_bank_closure_stablecoin_depeg (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER back a 24/7 redeemable stablecoin or instant crypto-fiat ramp with uninsured commercial bank deposits lacking weekend settlement rails
- **WHEN:** Designing stablecoin reserve custody, mint/redeem liquidity, or weekend crypto-fiat market-making desks
- **WHY:** Traditional Fedwire and commercial banking rails shut down Friday evening through Monday morning while on-chain DEXs and perpetual markets trade 24/7. A bank receivership or cutoff on Friday afternoon traps reserves behind closed settlement windows, triggering immediate secondary-market depegs and redemption bank runs before reserves can be wired out.
- **PROOF:** When Silicon Valley Bank was seized by the FDIC on Friday, March 10, 2023, $3.3 billion of Circle's USDC cash reserves were frozen over the weekend while Uniswap and Curve traded nonstop, depegging USDC to $0.87-$0.88 until U.S. government intervention. ([source](https://www.galaxy.com/insights/research/usdcs-fall-below-usd1-sends-ripples-across-defi))

### `FIN-192` — non_cls_fx_herstatt_gap (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER price or settle emerging-market FX corridors assuming CLS Payment-versus-Payment protection eliminates Herstatt gap exposure
- **WHEN:** Executing cross-border FX settlement or liquidity provisioning in non-G10 and emerging-market currency corridors
- **WHY:** CLS Payment-versus-Payment (PvP) only covers 18 currencies, forcing emerging-market legs onto gross bilateral correspondent settlement across misaligned time zones and weekend/holiday calendars. One leg pays out hours or days before the counter-currency settles, exposing full principal—not just mark-to-market spread—to counterparty default.
- **PROOF:** BIS Triennial Survey data shows ~$2.2 trillion of daily deliverable FX turnover (nearly one-third of all global deliverable FX, up from $1.9T) remains exposed to Herstatt settlement risk because CLS PvP natively settles only 18 major sovereign currencies. ([source](https://www.bis.org/publications/qr-202212/fx-settlement-risk-unsettled-issue))

### `FIN-193` — em_corridor_capital_control_trap (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER quote emerging-market B2B pay-in/pay-out spreads off official spot FX rates without pricing capital-control repatriation and bond-hedge costs
- **WHEN:** Operating local-collection cross-border acquiring or payout corridors in capital-controlled emerging markets
- **WHY:** Strict central-bank repatriation gates (such as Argentina's CEPO or Nigerian FX rationing) trap collected local currency onshore while merchants demand hard-currency USD/EUR settlement. Processors must either absorb parallel-market FX haircuts and expensive sovereign-bond conversion spreads or freeze merchant payouts, collapsing corridor unit economics.
- **PROOF:** dLocal Limited's Form 20-F filings disclose multi-million-dollar local merchant and corporate balances constrained by Argentina's CEPO capital controls, sovereign-bond repatriation hedging structures, IAS 29 hyperinflation adjustments, and Nigerian official-versus-parallel FX spreads. ([source](https://www.sec.gov/Archives/edgar/data/1846832/000095017023011942/dlo-20221231.htm))

### `FIN-194` — nacha_unauthorized_return_ceiling (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER advance instant payout or stablecoin mints against inbound ACH debits without enforcing controls below Nacha's 0.5% unauthorized return ceiling
- **WHEN:** Offering instant ACH bank-funding into remittances, wallets, or crypto/stablecoin on-ramps
- **WHY:** Because ACH debits settle asynchronously and consumers can file R10/R29 unauthorized returns weeks after instant payout or irreversible on-chain withdrawal, fraudsters drain funds while pushing the ODFI/Third-Party Sender past the rolling 60-day 0.5% unauthorized ceiling, causing sponsor-bank termination of ACH rails.
- **PROOF:** Nacha Operating Rules enforce a strict 0.5% Unauthorized Entry Return Rate cap (return codes R05, R07, R10, R29) measured over a rolling 60-day period; breaching it triggers mandatory ODFI inquiry, fines, and suspension of ACH origination privileges. ([source](https://www.nacha.org/rules/ach-network-risk-and-enforcement-topics))

### `FIN-197` — warehouse_lending_double_pledging (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER advance funds on warehouse credit lines or purchase ABS pools based on originator-reported loan tapes without independent electronic chattel-paper and VIN-level lien control
- **WHEN:** Funding subprime auto or equipment warehouse revolvers and auditing collateral uniqueness prior to securitization
- **WHY:** Relying on paper-trail attestations and delayed perfection lets distressed originators pledge the exact same VIN/contract across multiple warehouse lenders, wiping out senior collateral recovery overnight upon bankruptcy.
- **PROOF:** Tricolor Holdings LLC (Sept 2025 Chapter 7; Dec 2025 DOJ SDNY indictment; Aug 2026 SEC complaint): executives raised >$1.9B in ABS and ~$900M-$1B in warehouse debt by fabricating loans, masking delinquencies, and double-pledging identical auto receivables across facilities. ([source](https://www.sec.gov/newsroom/press-releases/2026-77-sec-charges-former-executives-fraud-connection-19-billion-collapse-subprime-auto-lender-tricolor))

### `FIN-200` — irrevocable_bid_disclosure_deregulation (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER rely on municipal auction deregulation to drop pre-sale disclosures for irrevocable bids or house-backed guarantees.
- **WHEN:** Designing catalog disclosures and bidder terms for lots backed by third-party irrevocable bids in New York.
- **WHY:** Removing city-level DCA signage rules creates a false sense of legal freedom; undisclosed third-party guarantee fee-sharing or reserve manipulation still exposes auctioneers to statutory buyer avoidance under NY UCC § 2-328 and state consumer-fraud claims that destroy room confidence.
- **PROOF:** New York City Council's 2022 deregulation repealed municipal DCA licensing and specific city-level disclosure mandates for chandelier bidding and irrevocable bids/guarantees, but houses remain exposed to NY UCC § 2-328, NY General Business Law, and common-law fraud remedies if bidding mechanics mislead buyers. ([source](https://www.charlesrussellspeechlys.com/en/insights/expert-insights/quick-reads/102hsam-surprise-deregulation-of-new-yorks-auction-market-what-why-and-what-next/))

### `FIN-201` — art_backed_loan_collateral_perfection (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT extend art-backed loans relying solely on borrower wall-display custody or unacknowledged third-party warehouse receipts.
- **WHEN:** Structuring recourse or non-recourse credit facilities collateralized by high-value art stored in homes or freeports.
- **WHY:** A UCC-1 filing alone does not stop a borrower from physically moving or double-selling collateral, nor does it defeat a warehouseman's lien; without physical possession or a binding tri-party bailee attornment, the lender loses operational control upon default.
- **PROOF:** Day Pitney's art-financing legal guidance establishes that perfecting UCC Article 9 security interests in art collateral requires public UCC-1 filings paired with either lender vault possession or executed third-party bailee/freeport control agreements barring release without lender consent. ([source](https://www.daypitney.com/from-collection-to-collateral-what-families-should-know-about-art-financing))

### `FIN-202` — fractional_manager_going_concern_orphan (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER launch single-asset Series LLCs without ring-fenced cash reserves covering multi-year storage, insurance, and SEC 1-K reporting independent of the parent.
- **WHEN:** Operating a multi-series Reg A+ fractional collectibles platform dependent on ongoing primary drop fees to fund overhead.
- **WHY:** Series LLCs segregate liabilities on paper, yet every series relies on the parent sponsor for vault storage, specialty insurance, Form 1-K audits, and eventual asset liquidation; if primary issuance slows and the sponsor hits going-concern distress, non-voting investors are stranded in orphaned illiquid assets.
- **PROOF:** RSE Collection, LLC (Rally) Form 1-A POS (CIK 0001688804) discloses an auditor going-concern warning that RSE Markets' liquid capital is insufficient for 12 months of operational obligations across the Company and each listed Series, alongside 0.75% custody fees and up to 50% Free Cash Flow management fees. ([source](https://www.sec.gov/Archives/edgar/data/1688804/000168880423000010/rsec1apos.htm))

### `FIN-204` — art_market_aml_freeport_kyc (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT transfer title to artworks inside bonded freeports or handle €10,000+ European art deals without full UBO and source-of-funds KYC.
- **WHEN:** Custodying, trading, or financing high-value artworks through bonded freeport warehouses or European art market intermediaries.
- **WHY:** Freeport storage shields works from immediate customs duties, not AML enforcement; paper title transfers inside freeports trigger FATF/5AMLD KYC mandates and banking de-risking that freeze sale proceeds if beneficial ownership cannot be verified.
- **PROOF:** White & Case's art-market AML analysis highlights that bonded freeports—historically flagged by FATF for anonymous paper title transfers—alongside EU art dealers and auction houses face statutory AML/KYC customer due diligence and suspicious-activity reporting duties under 5AMLD. ([source](https://www.whitecase.com/insight-alert/money-laundering-issues-art-market))

### `FIN-206` — fx_pvp_settlement_risk (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER classify simultaneous on-us or inter-affiliate FX settlement across a single institution as risk-free PvP unless contractual atomic loss protection binds both legs
- **WHEN:** Auditing FX settlement risk hierarchies, correspondent bank book transfers, or internal banking-group settlement flows
- **WHY:** Scheduling two currency legs at the same timestamp on a single clearer's ledger or across banking affiliates does not enforce conditional atomicity: without explicit loss-protection or single-entity legal finality, one leg can debit unconditionally while the counter-leg fails due to credit-line exhaustion or host-country ring-fencing moratoriums, silently leaving full principal exposed.
- **PROOF:** Glowka & Nilsson (BIS Quarterly Review, Dec 2022, fn 4 & Table 1) warn that simultaneous on-us settlement differs from PvP because timed legs settle unconditionally and one leg may settle even if the other fails; $2.2 trillion/day (31% of deliverable FX turnover in April 2022) remained at risk via non-PvP and unprotected on-us channels, following losses such as KfW's €300M loss to Lehman (2008) and Barclays' $130M loss (March 2020). ([source](https://www.bis.org/publications/qr-202212/fx-settlement-risk-unsettled-issue))

### `FIN-212` — asset_liability_management (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER exempt held-to-maturity (HTM) fixed-income portfolios from interest-rate risk hedges or economic-capital limits solely because accounting rules exclude unrealized AOCI losses from CET1 regulatory capital.
- **WHEN:** Designing bank treasury investment policy, interest-rate risk limits, or capital-adequacy governance for banks holding long-duration fixed-income securities.
- **WHY:** Accounting insulation (HTM non-mark-to-market and Category IV AOCI opt-out) hides real market-value insolvency only while deposits stay put. Once forced to sell AFS or raise capital, unrealized HTM losses become instantly visible to uninsured depositors, converting an accounting duration mismatch into an immediate solvency run.
- **PROOF:** Federal Reserve SVB Review (April 28, 2023) & OIG Material Loss Review (Sept 25, 2023): SVB parked surging deposits in long-duration Treasuries and agency MBS (~65% >5y maturity, HTM/assets ~6x peers), removed rising-rate hedges by July 2022 to preserve short-term NII, and accumulated massive off-CET1 unrealized losses; selling $21B AFS at a $1.8B after-tax loss on March 8, 2023 triggered a $42B single-day run. ([source](https://www.federalreserve.gov/publications/files/svb-review-20230428.pdf))

### `FIN-217` — equity_compensation (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER hold discounted ESPP shares or employer stock long-term under the belief that a 10%–15% purchase discount compensates for single-stock risk.
- **WHEN:** An employee participates in an Employee Stock Purchase Plan (ESPP) or holds concentrated vested employer equity past the earliest permissible sale window.
- **WHY:** Single-stock exposure adds uncompensated idiosyncratic volatility without higher expected market return, destroying more certainty-equivalent economic value than typical purchase discounts; even risk-tolerant employees seeking high variance achieve superior risk-return by diversifying and applying leverage.
- **PROOF:** Lisa Meulbroek, Harvard Business School Working Paper 02-058 (2002) shows employees holding 25% of total wealth in company stock sacrifice 42% of its market value over 10 years (52% over 15 years; 68%–80% at 100% concentration), and even 12.5% total-wealth concentration sacrifices 27% (48% for Internet firms at 117% volatility vs 22% diversified equity). ([source](https://www.hbs.edu/ris/Publication%20Files/02-058_7e51c79e-3ad6-4b75-96bf-d7d7336e1ce9.pdf))

### `FIN-219` — retirement_drawdown (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER apply the unconditional 4% initial withdrawal rule blindly when retiring into historically elevated equity CAPE valuations.
- **WHEN:** A near-retiree sets initial portfolio drawdown percentages while market-wide CAPE valuations exceed 25x earnings.
- **WHY:** The classic 4% rule blends cheap and expensive historical starting points; retiring at rich starting valuations compresses expected first-decade real returns—the exact 10-year window responsible for roughly three-quarters of retirement survival or failure.
- **PROOF:** Shiller CAPE and Pfau/Kitces empirical analyses (Real Investment Advice, Oct 2026) show starting CAPE <15 averaged ~9% 10-year real equity returns whereas starting CAPE >=25 shrank forward 10-year real returns to ~2%, pulling high-valuation safe withdrawal rates down to 3.0%–3.5% as the first decade drives ~77% of outcome. ([source](https://realinvestmentadvice.com/resources/blog/sequence-of-return-risk-the-math-that-breaks-retirements/))

### `FIN-220` — dividend_traps (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER evaluate or hold high-dividend stocks on cash yield separately from price performance under the free-dividends illusion.
- **WHEN:** An investor chases high trailing dividend yields or refuses to sell losing dividend-paying shares because cash payouts feel like steady profit.
- **WHY:** Mental accounting separates cash dividends from the mechanical ex-dividend price reduction, blinding investors and analysts to capital erosion, suppressing rational loss-realization on deteriorating businesses, and silently shrinking portfolio weights when dividends are not reinvested.
- **PROOF:** Hartzmark & Solomon (Journal of Finance 74(5), Oct 2019; CFA Institute Digest May 2020) analyzed CRSP (1991–1996) and Thomson Reuters institutional/fund data (1980–2015), finding a -0.50 correlation between daily prices and dividend yields yet a 1.1% lower mutual-fund and 0.7% lower institutional disposition effect on dividend payers. ([source](https://rpc.cfainstitute.org/research/cfa-digest/2020/05/dig-v5-n5-4))

### `FIN-222` — asset_pricing (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER rely on standard single-factor CAPM betas to measure sensitivity to aggregate dividend-yield risk across dividend or non-dividend stocks.
- **WHEN:** A portfolio manager uses standard total-market CAPM regressions to neutralize factor risks or evaluate cross-sectional return drivers post-1978.
- **WHY:** Bundling capital gains and dividends into one market factor lets capital-gains volatility (up to 1,000x larger) silence dividend-yield variance; when isolated, exposure to aggregate dividend-yield innovations carries a significant negative return premium even for non-dividend stocks.
- **PROOF:** Di Carlo, Mondria & Tsiakas (Sept 2024) show market capital-gains variance is up to 1,000x market dividend-yield variance, drowning out dividend-yield betas in standard CAPM; sorting post-1978 stocks on dividend-yield innovation beta yields a High-minus-Low spread of -0.28%/month (t = -2.04) across payers and non-payers. ([source](https://jordimondria.com/assets/papers/DividendYield.pdf))

### `FIN-228` — insider_pledge_and_liquidity_risk (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER interpret "zero insider share sales" as management alignment when founder and family stakes are pledged as margin collateral
- **WHEN:** WHEN controlling insiders pledge substantial equity stakes to investment banks while publicly claiming they have never sold a share
- **WHY:** Margin-loan share pledges let insiders extract hundreds of millions in cash without triggering open-market sale disclosures, while embedding an involuntary forced-liquidation cascade that dumps massive blocks into collapsing bid depth upon any fraud shock.
- **PROOF:** Luckin Coffee (2020): After admitting on April 2, 2020 that its COO fabricated >$300M in sales (crashing ADSs >75% from $26.20 to $6.40), Goldman Sachs announced on April 6, 2020 that Chairman Lu's entity defaulted on a $518M margin loan secured by ADSs, driving shares to $4.39 before a $180M SEC penalty. ([source](https://www.blbglaw.com/cases-investigations/luckin-coffee))

### `FIN-232` — regulatory_capture_and_enforcement_failure (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT treat a domestic regulator's short-selling ban or criminal complaints against critics as proof that accounting fraud allegations are false
- **WHEN:** WHEN a national supervisor prosecutes investigative journalists and bans short-selling a "national champion" while accounting enforcement stalls for >1 year
- **WHY:** Regulatory home-country bias suppresses price discovery and manufactures false institutional social proof (DAX inclusion, €900M SoftBank convertibles, €2.25B bank/bond debt), letting an insolvent company burn cash until external auditors finally verify bank balances.
- **PROOF:** Wirecard AG (2019–2020): After Jan 2019 FT whistleblower leaks, BaFin imposed Germany's first single-stock short ban on Feb 18, 2019 (despite Bundesbank advice) and filed criminal complaints against FT journalists in April 2019 while DPR had ~1 employee probing accounts; Wirecard collapsed owing €3.5B on June 25, 2020, and APAS fined EY €500,000 with a 2-year mandate ban. ([source](https://riskhub.org/blogs/the-wirecard-fraud))

### `FIN-233` — pre_trade_risk_and_kill_switches (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT decouple post-trade error-account position monitoring or parent-to-child order fan-out limits from automated pre-trade order-entry kill switches.
- **WHEN:** When operating automated smart order routers (SORs) or execution algorithms with direct market access under SEC Rule 15c3-5.
- **WHY:** NBBO-relative price collars do not catch opening-auction orders or gradual price walks, and passive human-watched position dashboards cannot react before an algorithmic loop consumes firm net capital via unmatched child fills.
- **PROOF:** Knight Capital (2012, SEC Release No. 34-70694): SMARS lacked parent-vs-child volume reconciliation and automated kill switches; its "33 Account" had a $2M gross limit unlinked to order entry, PMON relied solely on human observation, and its 9.5% NBBO price collar skipped pre-open auction orders—leading to 397M shares across 154 stocks and a $12M SEC penalty. ([source](https://www.sec.gov/files/litigation/admin/2013/34-70694.pdf))

### `FIN-234` — synthetic_prime_brokerage_and_swaps (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER underwrite bilateral Total Return Swaps (TRSs) using single-broker exposure visibility and low static initial margin without cross-prime-broker concentration disclosures.
- **WHEN:** When extending synthetic equity leverage via OTC swaps or CFDs to funds or family offices exempt from Form PF/13D look-through.
- **WHY:** A counterparty can replicate massive undisclosed equity stakes across multiple prime brokers simultaneously; because each dealer delta-hedges by buying physical shares, simultaneous margin-call defaults turn the dealers' own hedges into a correlated fire-sale spiral.
- **PROOF:** Archegos Capital Management (2021, SEC Release 2022-70): Archegos grew from $1.5B NAV ($10B exposure) in March 2020 to >$36B ($160B peak exposure) by March 2021 using margin TRSs across multiple prime brokers while deceiving counterparties on aggregate concentration and liquidity, collapsing into billions of dollars in forced-liquidation losses. ([source](https://www.sec.gov/newsroom/press-releases/2022-70))

### `FIN-239` — path_dependent_rebalancing_decay (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER assume early redemption of a daily-rebalanced ETN locks in the price observable when the redemption notice is submitted.
- **WHEN:** When submitting or hedging ETN redemptions near daily valuation cutoffs (e.g., 4:00 p.m. ET) during stressed volatility regimes.
- **WHY:** Because early redemption amounts are struck one to two Index Business Days later—and delayed across Market Disruption Events—redeeming holders remain exposed to overnight path-dependent gap risk and compounding volatility decay.
- **PROOF:** VelocityShares XIV Pricing Supplement (2018, SEC Form 424B2): Credit Suisse's prospectus specifies that redemption notices delivered before 4:00 p.m. ET price at the Closing Indicative Value on the next Index Business Day (or second following day if after 4:00 p.m.), can be postponed by Market Disruption Events, and warns daily rebalancing can drive ETN value to zero even if the index is flat. ([source](https://www.sec.gov/Archives/edgar/data/1053092/000095010318000969/dp85741_424b2-vix48.htm))

### `FIN-242` — commodity_calendar_spreads (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER value a commodity calendar-spread portfolio at screen mark-to-market prices once single-entity open interest exceeds natural commercial hedging capacity.
- **WHEN:** When a single fund's futures concentration exceeds 30–75% of delivery-month open interest and stretches seasonal spreads beyond historical storage/transport economics.
- **WHY:** The dominant trader's own buying manufactures the paper mark-to-market gains used to post margin; when weather or supply shifts force liquidation, no natural commercial counterparties exist to absorb the exit, collapsing the spread violently against the seller.
- **PROOF:** Amaranth Advisors (2006, US Senate PSI Hearing 110-235): Holding up to 100,000 natural gas contracts/month (~40% of total NYMEX open interest, and up to 75% of Nov, 60% of Jan, and 60% of Mar winter months) pushed winter-over-summer spreads to $4 vs $1–$1.50 historical norms; forced unwinding in Sept 2006 caused >$6B in losses within weeks. ([source](https://www.govinfo.gov/content/pkg/CHRG-110shrg36616/html/CHRG-110shrg36616.htm))

### `FIN-243` — cross_venue_regulatory_arbitrage (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER enforce commodity exchange position or accountability limits on a single regulated venue without aggregating economically equivalent OTC electronic swaps.
- **WHEN:** When large commodity speculators trade economically equivalent calendar spreads across both regulated futures exchanges and exempt OTC electronic platforms.
- **WHY:** Traders bypass exchange reduction orders by migrating notional exposure onto less-regulated OTC venues whose price discovery still feeds directly into benchmark futures settlements, concentrating systemic liquidation risk out of view.
- **PROOF:** Amaranth Advisors (2006, US Senate PSI Hearing 110-235): When NYMEX issued an accountability/position order to curb Amaranth's outsized natural gas positions, Amaranth evaded the order by shifting positions onto the Intercontinental Exchange (ICE) under the "Enron loophole," driving NYMEX price distortions until its Sept 2006 collapse. ([source](https://www.govinfo.gov/content/pkg/CHRG-110shrg36616/html/CHRG-110shrg36616.htm))

### `FIN-246` — ldi_collateral_loops (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER pool multiple under-resourced pension investors into shared leveraged LDI funds without automated pre-funded cash waterfall commitments
- **WHEN:** When a pooled leveraged fund requires unanimous or multi-client capital calls from dozens of small pension schemes to cure an intraday collateral deficit
- **WHY:** Multi-party coordination lags turn slow-moving capital into deadlocked capital during rapid yield spikes, forcing the pooled manager to dump core sovereign bonds into an evaporating bid to survive margin calls.
- **PROOF:** Bank of England Bank Underground (2024) difference-in-differences analysis of Sept–Oct 2022 EMIR/MiFID II/SMMD transaction data: pooled LDI funds sold ~11 percentage points more of their gilt holdings than segregated single-pension LDI funds and drove ~10% gilt price discounts. ([source](https://bankunderground.co.uk/2024/07/26/what-caused-the-ldi-crisis/))

### `FIN-247` — nbfi_leverage_liquidity (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER size leveraged long-duration bond repo portfolios against calm-regime volatility without comparing worst-case margin calls to daily market turnover
- **WHEN:** When aggregate leveraged sector margin demands over a 5-day yield shock exceed normal daily secondary-market turnover in the underlying sovereign bond
- **WHY:** Forced one-way deleveraging overwhelms dealer balance-sheet intermediation, causing bid-ask spreads to multiply and turning each liquidated tranche into a steep yield spike that triggers the next round of margin calls.
- **PROOF:** IMF/SUERF Policy Brief No. 790 (2024) & BoE Quarterly Bulletin (Nov 2023) on the Sept 2022 UK gilt crisis: following the Sept 23 £45B unfunded mini-budget, 30-year gilt yields spiked 130–140 bps in 3 days (3x any historical move), 30-year bid-ask spreads jumped 5x (0.5 to 2.5 bps), and LDI/DB funds faced ~£70B in margin calls, liquidating £37B gilts against normal long-gilt daily turnover of ~£12B. ([source](https://www.suerf.org/publications/suerf-policy-notes-and-briefs/putting-out-the-nbfire-lessons-from-the-uks-liability-driven-investment-crisis/))

### `FIN-248` — bank_duration_risk (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER unwind rising-rate interest-rate hedges to realize short-term trading gains when an inverted yield curve tempts bets on falling rates
- **WHEN:** When treasury management terminates pay-fixed swaps or rate-rise hedges solely to lock in mark-to-market P&L or boost near-term NII during yield-curve inversion
- **WHY:** Removing convexity and duration protection leaves long-dated fixed-rate bond portfolios fully exposed if inflation forces continued central bank tightening, turning a hedged duration book into an unrecoverable solvency hole.
- **PROOF:** Federal Reserve SVB Review (April 28, 2023): in March 2022, SVBFG began removing interest-rate hedges designed to protect against rising rates to harvest profits and guard NII against recessionary rate cuts, which mechanically extended securities portfolio duration and worsened EVE throughout 2022 as rates surged. ([source](https://www.federalreserve.gov/publications/files/svb-review-20230428.pdf))

### `FIN-253` — exchange_risk_controls (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER assume exchange trading rules, position limits, or permissible order types will remain symmetric when a concentrated position threatens delivery congestion
- **WHEN:** When an exchange Board or Business Conduct Committee declares an emergency under rules like CME Rules 230/402 or restricts trading to liquidation-only orders
- **WHY:** Exchanges hold broad judicial immunity for good-faith emergency interventions—including banning new long purchases, altering delivery terms, or fixing liquidation prices—instantly removing fresh bid liquidity while allowing existing shorts to sell or cover, shattering leveraged corners.
- **PROOF:** On January 21, 1980, COMEX invoked emergency "liquidation-only" rules on silver futures (following January 7 position caps) banning new long entries while CFTC data cited in Fortune showed 9 of 23 COMEX board members held ~75M oz net short; silver fell ~$10 to ~$34 on January 22 and crashed to $10.80 by March 27, 1980, while Sam Wong and Son v. NYMEX (735 F.2d 653) affirmed exchange immunity. ([source](https://riskhub.org/blogs/the-hunt-brothers-silver-corner))

### `FIN-254` — broker_credit_risk (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER finance physical commodity hoarding with collateralized bank loans while simultaneously holding leveraged futures on the same underlying asset
- **WHEN:** When a combined physical-plus-futures position exceeds 30% of reported domestic stocks and daily futures variation margin demands cash before bullion loans re-price
- **WHY:** Every downward tick triggers immediate cash variation-margin calls on the futures leg while eroding collateral coverage on the physical bullion loans; because liquidating a dominant stockpile crashes the exit price, paper equity collapses faster than cash can be raised.
- **PROOF:** Per the October 1982 SEC staff report "The Silver Crisis of 1980," the Hunt group held >195M oz against 339.6M oz total US silver stocks with $1.1B broker equity (a 31% or $11/oz cushion); when silver dropped 64% from $29.75 (March 10) to $10.80 (March 27, 1980), Hunts missed a $44M margin call on March 17, left a $122M unsecured debit at Bache, and required a $1.1B 13-bank Placid Oil rescue loan. ([source](https://jorgai.com/blog/hunt-brothers-silver))

### `FIN-132` — market_data_quality_assurance (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** NEVER run backtest signals on free historical data sources like yfinance before plotting prices for gaps or absurd jumps and counting trading days per year.
- **WHEN:** Ingesting free daily OHLCV price feeds for systematic strategy simulation before computing indicators.
- **WHY:** Unverified free feeds frequently contain missing sessions, bad ticks, or unadjusted spikes; a single corrupted price print can trigger a massive fictional profit in simulation that completely misleads strategy evaluation.
- **PROOF:** hander quant ('Why Almost Every Backtest Lies: Build an Honest Backtest in Python') warning that free market data contains errors where a single bad price creates a completely fictional fantastic trade. ([source](https://www.youtube.com/watch?v=mzXxkAdfswE))

### `FIN-167` — pre_trade_risk_controls (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** NEVER rely on alert-only cumulative capital caps or partial-fleet router deploys without hard, automated pre-trade execution blocks.
- **WHEN:** Operating an automated equity router or direct-market-access prop desk subject to Exchange Act Rule 15c3-5.
- **WHY:** Reusing a dormant feature flag during a partial server rollout can trigger legacy execution logic at wire speed, while email-only cumulative loss alerts fail to halt order flow until millions of erroneous orders accumulate billions in unhedged principal exposure.
- **PROOF:** SEC Release No. 34-70694 against Knight Capital Americas LLC: on Aug 1, 2012, an un-updated server in its SMARS router caused 45-minute losses exceeding $460M ($461M) across 154 stocks with ~$6.65B in unintended positions, resulting in a $12M SEC penalty for violating Rule 15c3-5 and Reg SHO. ([source](https://www.sec.gov/newsroom/press-releases/2013-222))

### `FIN-176` — self_trade_wash_compliance (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** NEVER run multiple independent prop strategies under common beneficial ownership on futures exchanges without exchange-native Self-Match Prevention (SMP) enabled.
- **WHEN:** Operating multi-strategy or multi-pod proprietary trading desks executing simultaneously on CME Group exchanges (CME, CBOT, NYMEX, COMEX).
- **WHY:** Under CME Rule 534, opposing buy and sell fills between accounts with common beneficial ownership that negate market risk—even via uncoordinated automated bots—constitute prohibited wash trades triggering disciplinary fines, profit disgorgements, and multi-year exchange suspensions.
- **PROOF:** CME Rule 534 Notices of Disciplinary Action (including fines and profit disgorgements against Virtu Financial subsidiaries and individual prop traders) prohibiting direct/indirect cross-trades and common-ownership wash fills. ([source](https://www.cmegroup.com/notices/disciplinary/2022/07/COMEX-20-1273-BC-2-VIRTU-FINANCIAL-GLOBAL-MARKETS-LLC.html))

### `FIN-229` — physical_and_technical_due_diligence (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT accept promotional "in-motion" vehicle footage as proof of a working drivetrain without road-grade and telemetry verification
- **WHEN:** WHEN a pre-revenue hardware company releases short edited demo clips lacking continuous telemetry, ambient horizon references, or independent test drives
- **WHY:** Towing a motorless prototype to the top of a straight, featureless 3% downhill grade and tilting the camera angle creates the visual illusion of level-road cruising at highway speed, deceiving OEMs and state officials into billion-dollar partnerships.
- **PROOF:** Nikola Corp. (2020): Hindenburg inspected the Mormon Trail road south of Grantsville, Utah, documenting a straight 2-mile, 3% downhill grade where an SUV coasted in neutral at 56 mph for ~2.1 miles; employee texts confirmed the "Nikola One in Motion" semi was towed uphill and rolled down, while stage cables powered its 2016 reveal. ([source](https://hindenburgresearch.com/nikola/))

### `FIN-230` — ip_and_vendor_verification (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT credit "proprietary in-house technology" claims without checking off-the-shelf vendor catalogs and prior M&A warranty write-downs
- **WHEN:** WHEN a founder claims revolutionary vertical integration despite component label masking, quiet redesign outsourcing, and prior acquirer defect impairments
- **WHY:** Rebranding off-the-shelf supplier hardware masks an empty R&D pipeline and turns marquee OEM "partnerships" into cash-burning licensing deals, while prior field defect-patching foretells systemic product-readiness fraud.
- **PROOF:** Nikola Corp. (2020): Hindenburg showed Nikola taped over Cascadia Motion labels on off-the-shelf inverters, outsourced its unbuildable 2019 NZT mockup to Stellar Strategy, paid GM up to $700M + $2B stock for battery/fuel-cell tech, and earlier concealed broken dHybrid CNG truck frames before Worthington's $15.9M buyout triggered a $2.3M impairment + $1.5M warranty expense. ([source](https://hindenburgresearch.com/nikola/))

### `FIN-251` — futures_delivery (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** NEVER hold unhedged physically settled commodity futures into the penultimate expiry session without committed physical storage capacity at the contract delivery hub
- **WHEN:** When front-month hub working storage utilization climbs above 70% while non-commercial ETF and CTA open interest remains concentrated in the expiring contract within 48 hours of expiry
- **WHY:** Physical settlement obligates every open long contract at expiry to take delivery of 1,000 barrels at the landlocked hub; once uncommitted tanks fill, natural physical buyers vanish and clearing longs must pay takers to lift the oil, driving prices deeply negative.
- **PROOF:** On April 20, 2020 (one day before May 2020 NYMEX WTI expiry), with Cushing inventories at ~76% of working capacity (up from ~50% in mid-March) and retail funds such as USO holding up to 25% of front-month open interest without storage, May WTI opened at $17.73/bbl, broke $0 at 2:08 p.m. ET, hit -$40.32/bbl intraday, and settled at -$37.63/bbl while June WTI remained above $20/bbl. ([source](https://commoditieshistory.com/events/2020-negative-wti-crude-shock))

## Tier A — Empirical Failure Modes & Postmortems (68)

### `FIN-103` — queue_reactive_vs_future_price_sim (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:monte_carlo_quant`)
- **DON'T:** DO NOT evaluate highly liquidity-consuming strategies on a pure Queue-Reactive order-book simulator without accounting for excessive simulated price impact, nor mistake future-price-conditioned simulators for causal live models.
- **WHEN:** When choosing between state-only queue-reactive order-book event models and two-scale historical simulators for aggressive execution or microstructure backtesting.
- **WHY:** In the Queue-Reactive Model (Huang, L, Rosenbaum), conditioning order arrivals solely on current book state causes heavy liquidity-taking orders to over-displace the price far beyond real market impact; conversely, the Two-scale approach (L-Guéant-Razafinimanana) mitigates this only by conditioning arrival rates on historical future price.
- **PROOF:** Comparison of Huang, L, and Rosenbaum "Simulating and Analyzing Order Book Data: The Queue-Reactive Model" (over-moving price under high liquidity consumption) vs. L-Guéant-Razafinimanana "High-Frequency Simulations of an Order Book: a Two-scale Approach" (conditioning on future price) in quant.SE 38781. ([source](https://quant.stackexchange.com/questions/38781/backtesting-market-making-strategy-or-microstructure-strategy))

### `FIN-116` — special_dividend_early_exercise (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:monte_carlo_quant`)
- **DON'T:** NEVER hold short deep-in-the-money American call positions across an ex-dividend date for a large special cash dividend
- **WHEN:** Trading or shorting deep-ITM American call options or spreads immediately before a large special dividend ex-date
- **WHY:** Call holders who exercise before the ex-date capture the cash dividend (e.g., $2/share on an 8% DISH payout) ahead of the ex-dividend share drop, triggering mass early exercise, overnight open-interest collapse, and assignment on short call legs.
- **PROOF:** DISH 1/21/2012 $5/$2.5c credit spread dropping from 52,000 hourly volume and ~550 OI to dead overnight on 2011-11-15 $2/share special ex-dividend ([source](https://money.stackexchange.com/questions/129670/how-is-it-possible-that-these-deep-itm-stock-options-on-dish-went-from-52-000-vo))

### `FIN-174` — exchange_fee_tier_cliffs (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:monte_carlo_quant`)
- **DON'T:** NEVER build a tick-constrained market-making strategy whose net positive expectancy depends on top-tier monthly exchange maker rebates without modeling tier-miss cliffs.
- **WHEN:** Pricing passive quoting strategies in $0.01-spread tick-constrained equities under exchange volume-tiered maker-taker schedules.
- **WHY:** Exchange rebates hinge on non-linear monthly Total Consolidated Volume (TCV) thresholds capped under SEC Rule 610(c) at $0.0030/share; missing a tier cutoff by a fraction of a basis point retroactively slashes per-share rebates across the whole month and pushes marginal algos into negative-EV volume chasing.
- **PROOF:** SEC Rule 610(c) ($0.0030/share access fee cap) and SEC market-structure releases analyzing volume-tiered maker-taker rebate conflicts and non-linear Total Consolidated Volume (TCV) cliff distortions. ([source](https://www.sec.gov/spotlight/emsac/memo-maker-taker-fees-on-equities-exchanges.pdf))

### `FIN-237` — inverse_volatility_etp_mechanics (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:python_math_sim`)
- **DON'T:** NEVER deploy or hold daily-reset inverse volatility ETPs in concentrated futures markets without modeling their deterministic end-of-day positive-feedback buying spiral.
- **WHEN:** When aggregate short-volatility ETP vega or rebalancing notional approaches a double-digit share of front-month VIX futures liquidity.
- **WHY:** For a daily-reset inverse (-1x) product, a volatility spike simultaneously shrinks NAV and raises target short notional relative to remaining capital, forcing issuers to buy VIX futures at the close—pushing futures higher and forcing yet more buying in a self-reinforcing loop.
- **PROOF:** XIV & SVXY Volmageddon (2018, Augustin, Cheng & Van den Bergen, Financial Analysts Journal 2021): On February 5, 2018, mechanical end-of-day hedge and leverage rebalancing forced short-volatility ETPs (XIV and SVXY) to buy massive VIX futures into an illiquid spike, amplifying futures prices and driving a >90% single-day wipeout. ([source](https://rpc.cfainstitute.org/research/financial-analysts-journal/2021/volmageddon-failure-short-volatility-products))

### `FIN-065` — manager_selection_and_asymmetry (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** Do NOT evaluate an investment manager by headline returns alone or pay active fees for symmetric up/down market capture (e.g., +20%/-20% or +5%/-5% against a +10%/-10% market).
- **WHEN:** Assessing active portfolio managers across bull (+10%) and bear (-10%) market environments.
- **WHY:** Symmetric return amplification or dampening reflects mere aggressiveness or passive defensiveness with zero selection skill or discernment; investors can replicate market beta or cash buffers cheaply via an index fund without paying active management fees.
- **PROOF:** Howard Marks, 'How to Think About Risk' (Part 1), contrasting zero-skill symmetric leverage (+20%/-20%) and zero-skill defensiveness (+5%/-5%) against positive asymmetry (+15%/-10% or +10%/-5%). ([source](https://www.youtube.com/watch?v=WXQBUSryfdM))

### `FIN-072` — startup_equity (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT sign away voting rights on minority equity in a private startup without binding anti-dilution protections.
- **WHEN:** Holding founder or early-stage equity in a private corporation where SEC public-company protections are weaker and a 50%+1 vote authorizes new share issuances.
- **WHY:** Whoever holds 50%+1 of voting power can legally authorize selective or large new share issuances—such as structuring an issuance alongside an acquisition—to shrink a non-voting minority holder's ownership percentage toward zero without needing the minority holder's consent.
- **PROOF:** Eduardo Saverin's Facebook stake dilution (money.stackexchange.com/a/10910): Saverin surrendered voting control and was diluted via a share issuance paired with the buyout of a Florida company. ([source](https://money.stackexchange.com/a/10910))

### `FIN-073` — tax_wash_sale (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT tax-loss harvest an index ETF by rotating within 30 days into another ETF with over 95% underlying holdings overlap—nor assume historical IRS leniency on mutual funds protects ETFs.
- **WHEN:** When selling a broad-market ETF at a loss (e.g., SPY) and immediately redeploying proceeds into a near-twin ETF tracking virtually the same stock basket (e.g., IVV or VTI) inside the 30-day window.
- **WHY:** Although former IRS Publication 564 stated one mutual fund was 'ordinarily' not substantially identical to another (and mutual funds cannot pass through individual stock losses), index ETFs with ~99% stock correlation sit in an unresolved IRS grey zone where >95% overlap risks wash-sale disallowance.
- **PROOF:** StackExchange Money ETF wash-sale analysis citing Kitces guidance and former IRS Publication 564: rotating from SPY into IVV or VTI (~99% underlying stock correlation) creates material 'substantially identical' wash-sale exposure, unlike rotating across low-overlap bond funds such as CMF into AGG or NYF. ([source](https://money.stackexchange.com/a/73239))

### `FIN-112` — mna_option_settlement (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER hold options through a pending all-cash corporate buyout without verifying exchange special settlement rules and exercise deadlines
- **WHEN:** Holding long-dated OTM or ITM equity options on a target company undergoing an all-cash acquisition
- **WHY:** In an all-cash buyout, target shares cease to exist rather than converting into acquirer options, pinning stock near the deal price so higher strikes expire worthless while ITM holders risk missing broker/CBOE special exercise cutoffs.
- **PROOF:** Google all-cash acquisition of Motorola ($38 buyout example stranding $40 calls vs $30 calls) and CBOE special settlement rules ([source](https://money.stackexchange.com/questions/10277/what-happens-to-options-if-a-company-is-acquired-bought-out))

### `FIN-182` — efp_logistics_basis_blowout (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER treat London spot bullion and New York futures linked by Exchange-for-Physical (EFP) contracts as fungible when bar-size refining or air-freight bottlenecks can sever delivery.
- **WHEN:** Running cross-hub bullion or physical-to-futures EFP arbitrage books across London Good Delivery (400 oz) and COMEX deliverable bars.
- **WHY:** EFP spreads remain tight only while physical metal can be cheaply flown in passenger belly cargo and refined into exchange-deliverable bar specs. When flights ground and refineries shut, deliverable futures decouple from spot hubs, blowing out the EFP basis and triggering massive mark-to-market VaR breaches on hedged books.
- **PROOF:** March 2020 Gold EFP crisis: COVID-19 grounded passenger cargo flights and shuttered Swiss refineries, blowing the London-COMEX EFP spread out to ~$70/oz; HSBC disclosed a single-day ~$200M loss and 12 VaR breaches that month. ([source](https://www.financemagnates.com/institutional-forex/hsbc-takes-200-million-hit-on-gold-volatility-spurred-by-cocona/))

### `FIN-236` — regulatory_reporting_blind_spots (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER treat cash-equity 5% beneficial ownership filings or traditional prime-brokerage loan limits as upper bounds on synthetic market crowding.
- **WHEN:** When evaluating single-stock crowding, short-squeeze fragility, or counterparty credit exposure across equity markets.
- **WHY:** US Section 13(d) ownership thresholds omit cash-settled TRSs, family-office exemptions bypass Form PF/FSOC oversight, and fragmented trade-repository reporting leaves both regulators and lending banks blind to multi-dealer leverage build-up.
- **PROOF:** Archegos Capital Management (2021, ESMA Report 50-165-2096): As a family office, Archegos was exempt from SEC/FSOC reporting, avoided US 5% share-ownership disclosures by using synthetic TRSs instead of cash shares, and defaulted in March 2021—seven months before SEC Regulation SBSR security-based swap reporting took effect in November 2021. ([source](https://www.esma.europa.eu/sites/default/files/library/esma50-165-2096_leverage_and_derivatives_the_case_of_archegos.pdf))

### `FIN-245` — ccp_trade_cancellation_hazard (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER rely on CCP novation as an unconditional guarantee of extreme-tail trade finality when exchange rulebooks grant broad "market disorder" trade-cancellation authority.
- **WHEN:** When trading or market-making during violent short squeezes where clearing-member losses threaten to exhaust the CCP default waterfall.
- **WHY:** Exchanges facing systemic member-default contagion can retroactively void hours of validly matched trades to relieve distressed shorts, erasing counterparties' hedges and realized gains while weakening CCP incentives to police member risk ex ante.
- **PROOF:** LME Nickel Crisis (Mar 2022, US Treasury OFR WP 24-09): To avert ~$2.6B in clearing-member default losses ($220M above its $1.1B default fund), LME suspended nickel trading on March 8, 2022 and canceled 8 hours of executed trades—voiding profitable sales such as Elliott Associates' 9,660 mt—an exercise of "market disorder" powers upheld by the UK High Court. ([source](https://www.financialresearch.gov/working-papers/files/OFRwp-24-09_central-clearing-and-trade-cancellation.pdf))

### `FIN-250` — currency_peg_defense (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT assume short-squeeze overnight funding spikes at a currency-band floor can defeat macro shorts when asymmetric band geometry caps short-side loss
- **WHEN:** When a pegged currency sits within 1% of its mandatory intervention floor and central bank reserves are visibly draining despite triple-digit annualized overnight funding rates
- **WHY:** A hard bilateral band provides speculators a one-way option with bounded downside and large devaluation upside, meaning brief carry pain is rational to endure while official intervention supplies cheap liquidity to exit into.
- **PROOF:** RiskHub analysis of Black Wednesday (Sept 16, 1992): despite overnight sterling funding hitting 100% and weekend money 180% annualized as BoE bought £2B/hour and borrowed ECU 10B, Quantum Fund and macro peers (reported >$10B short, >$1B profit) stayed short at the DM 2.7780 floor because maximum upside inside the ±6% band around DM 2.95 was tiny versus a >6%–13% drop (DM 2.61 on Sept 18; DM 2.5095 on Sept 30). ([source](https://riskhub.org/blogs/the-1992-black-wednesday-currency-crisis))

### `FIN-255` — commodity_financing (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER rely on a single repo bank to fund illiquid transshipment-BL commodity inventories when an exchange short squeeze threatens regulatory mark-to-market ceilings
- **WHEN:** When spot commodity prices double during an exchange squeeze, pushing a repo bank near its regulatory physical mark-to-market cap while transshipment BLs prevent repo novation
- **WHY:** Rising prices inflate exchange variation margin and the repo lender's regulatory exposure simultaneously; because other banks reject transshipment BLs, the borrower cannot refinance the inventory and faces abrupt termination and multi-hundred-million-dollar cash buy-backs.
- **PROOF:** During the March 8–18, 2022 LME Nickel squeeze (detailed in [2026] EWHC 159 (Comm) [106]–[110]), Citi financed ~27,000 MT (~$800M at $30k/T) for Trafigura; internal emails warned that at $50k/MT Citi's regulatory physical MTM cap would force an immediate 11 KT ($550M) buy-back and that Trafigura "cannot really transfer this material to another repo because of the transhipment BLs," before Citi terminated the $850M line on Oct 27, 2022. ([source](https://www.judiciary.uk/judgments/trafigura-v-gupta-and-others/))

### `FIN-256` — cross_border_enforcement (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER assume an offshore common-law financial-center freezing order can be routed via "conduit jurisdiction" to freeze fraudster assets in the adjacent onshore jurisdiction
- **WHEN:** When enforcing an English High Court fraud judgment or Chabra asset-freezing injunction through an offshore enclave court (such as DIFC) against assets located onshore
- **WHY:** Offshore enclave courts can reject conduit enforcement for interim freezing orders, barring asset seizure in the surrounding onshore jurisdiction and forcing claimants into separate onshore proceedings while assets risk dissipation.
- **PROOF:** Following Trafigura's January 30, 2026 UK Commercial Court judgment for >$700M against Prateek Gupta, the DIFC Court of First Instance (H.E. Justice Robert French AC, CFI 040/2025, 9 Sept & 13 Oct 2026) ruled that "conduit jurisdiction" is unavailable for onshore enforcement of DIFC freezing orders against Ms Ginni Gupta and mandated an undertaking not to enforce outside the DIFC without Court permission. ([source](https://www.difccourts.ae/rules-and-decisions/judgements-orders/2026/10/13/cfi-0402025-1-trafigura-pte-ltd-2-trafigura-india-pvt-ltd-v-1-mr-prateek-gupta-2-ms-ginni-gupta))

### `FIN-061` — leverage, overconfidence & forecast error (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:monte_carlo_quant`)
- **DON'T:** Do NOT take on debt or financial leverage based on point-estimate return or income projections (e.g., borrowing at 5% for an expected 8% return) without explicitly modeling a forecast error rate.
- **WHEN:** Making borrowing, margin, or capital-structure decisions predicated on expected asset returns or rising future income.
- **WHY:** Omitting an error rate from expected-return projections makes leverage appear mathematically superior to equity dilution, causing overconfident actors to lever up until an inevitable projection error triggers forced insolvency and systemic fragility.
- **PROOF:** Nassim Nicholas Taleb, EconTalk '03-May-2010 Taleb on Black Swans, Fragility, and Mistakes (Part 2)'—argues overconfidence maps 1-to-1 into debt accumulation when projections omit error rates, contrasting modern leverage with ancient Mediterranean prohibitions on debt. ([source](https://www.youtube.com/watch?v=J2g0atBzmW0))

### `FIN-063` — leverage_futures (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:monte_carlo_quant`)
- **DON'T:** DO NOT take leveraged positions in historically volatile commodities assuming your downside is capped at the cash equity you originally posted.
- **WHEN:** When trading commodities with extreme historical price swings (such as soybeans or cocoa) using borrowed funds from a bank or brokerage.
- **WHY:** Leverage magnifies downside moves against a thin equity base; when a volatile commodity suffers a sudden 40%+ crash, position losses rapidly exceed 100% of initial capital, leaving the borrower legally on the hook for debt beyond the original cash put in.
- **PROOF:** StackExchange Money historical volatility breakdown citing soybeans (~60% ROI in 1960–61 followed by at least three ~40% spikes and crashes in each direction over the ensuing decade) and cocoa (~900% ROI swings in the 1970s), where leveraged buyers face liability exceeding original cash invested. ([source](https://money.stackexchange.com/a/162990))

### `FIN-067` — options_spreads (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:monte_carlo_quant`)
- **DON'T:** DO NOT enter calendar spreads (short near-term, long far-term at the same strike) on the assumption that the underlying stock will stay pinned at the strike.
- **WHEN:** Trading single-stock time spreads to profit from near-term expiration decay before writing new near-term contracts against the far-term leg.
- **WHY:** Single stocks rarely remain range-bound through expiration; a significant move away from the strike destroys the salvage value of the long far-term option and eliminates the ability to roll and write against it profitably.
- **PROOF:** Calendar spread breakdown in money.stackexchange.com/a/130344 noting that stocks "rarely" cooperate enough to preserve far-term salvage value for subsequent overwrites. ([source](https://money.stackexchange.com/a/130344))

### `FIN-094` — short_horizon_sample_size (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:monte_carlo_quant`)
- **DON'T:** NEVER assign capital to or accept a short-horizon trading strategy before collecting at least n = (2 * s * alpha / Delta)^2 trade or return samples.
- **WHEN:** When validating positive expected edge for strategies with holding periods under 1 week and signal-to-execution latency under 1 minute (or low-frequency monthly models) given measured return standard deviation s, confidence critical value alpha, and target confidence-interval width Delta.
- **WHY:** Because standard error shrinks only with sqrt(n), under-sampled backtests or live pilots leave the 95% confidence interval wider than the expected edge—turning random variance into apparent alpha (e.g., a 2 bps/trade market-making model with 45 bps std dev needs 3,458 trades for a 3 bps interval, and a 1.5%/mo Sharpe-3 model with 1.7% std dev needs 45 months for a 1% interval).
- **PROOF:** quant.SE "How much data is needed to validate a short-horizon trading strategy?" standard-error sample-size formula n = (2*s*alpha/Delta)^2 with worked market-making (s=0.0045, Delta=0.0003, n=3458 trades) and monthly (s=0.017, Delta=0.01, n=45 months) calculations. ([source](https://quant.stackexchange.com/questions/1891/how-much-data-is-needed-to-validate-a-short-horizon-trading-strategy))

### `FIN-096` — multiple_hypothesis_data_snooping (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:monte_carlo_quant`)
- **DON'T:** NEVER rely on single-model cross-validation, AIC, BIC, Mallows' Cp, or a holdout check alone when selecting among multiple candidate strategy families tested on the same historical dataset.
- **WHEN:** When evaluating a pool of candidate trading models, indicators, or parameter families sequentially or simultaneously against the same asset return series.
- **WHY:** Halbert White's data-snooping mechanism shows that reusing one dataset across many hypothesis tests guarantees a high probability that at least one model looks strong on the holdout purely by chance—requiring multiple-testing controls like Benjamini-Hochberg, White's Reality Check, or Romano-Wolf rather than single-model criteria or overly conservative Bonferroni corrections.
- **PROOF:** Halbert White's data-snooping criterion and Hastie-Friedman-Tibshirani "The Elements of Statistical Learning" Ch. 7, alongside Benjamini-Hochberg, White, and Romano-Wolf multiple-testing procedures cited in quant.SE "What are the popular methodologies to minimize data snooping?". ([source](https://quant.stackexchange.com/questions/140/what-are-the-popular-methodologies-to-minimize-data-snooping))

### `FIN-097` — ohlc_next_bar_torture_test (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:monte_carlo_quant`)
- **DON'T:** DO NOT simulate multi-day OHLC equity strategies with same-bar signal fills or mid/close prices before verifying survival under the next-bar worst-case torture test.
- **WHEN:** When backtesting multi-day equity holding strategies on minute or daily OHLC bars without tick-level order-book data.
- **WHY:** Executing on the signal bar embeds lookahead bias and favorable intrabar fill assumptions that vanish in live routing; bounding fills on the bar following the signal bar—entering longs at the next bar's high and exiting at its low (and entering shorts at the next bar's low and exiting at its high)—exposes strategies whose edge relies on phantom intrabar fill precision.
- **PROOF:** quant.SE "How to design a custom equity backtester?" "torture test" specification: next-bar high entry / low exit for longs and next-bar low entry / high exit for shorts. ([source](https://quant.stackexchange.com/questions/839/how-to-design-a-custom-equity-backtester))

### `FIN-098` — strategy_eval_worst_loss_margin (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:monte_carlo_quant`)
- **DON'T:** DO NOT rank, compare, or size leveraged automated trading strategies using average losing-trade size while omitting worst-case single-trade loss, margin ratios, and capital utilization.
- **WHEN:** When comparing heterogeneous automated strategies (e.g., 1-lot single-currency vs. multi-currency variable-lot or martingale/doubling-up systems) on margin.
- **WHY:** Average loss masks asymmetric tail exposure from position doubling and multi-currency correlation; in live leveraged accounts, the single worst-case loss—not the mean losing trade—triggers the margin call and forces liquidation before long-run expectancy can materialize.
- **PROOF:** quant.SE "Evaluating automated trading strategies: accepted practice" contrasting average losses of losing trades against worst loss ("The latter is what decides the margin call") across varying lot-sizing and doubling-up FX systems. ([source](https://quant.stackexchange.com/questions/2256/evaluating-automated-trading-strategies-accepted-practice))

### `FIN-099` — high_vix_market_timing_breakdown (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:monte_carlo_quant`)
- **DON'T:** DO NOT run unattenuated directional market-timing forecasts during high-VIX or uncharted volatility regimes without shrinking exposure toward a cash prior.
- **WHEN:** When deploying regime-dependent return-forecasting models during high-VIX spikes or structural market regimes outside historical training support.
- **WHY:** Although cross-sectional factor models gain explanatory power in bear markets, elevated VIX sharply degrades directional market-factor predictability (market timing) and pushes markets into non-linear uncharted phases where standard forecasting models break down, requiring Bayesian shrinkage toward cash or flat risk.
- **PROOF:** quant.SE "How to build a regime-switching model which knows its own limits?" observation that high VIX degrades market-factor timing predictability and recommendation to apply Bayesian shrinkage toward a cash prior when VIX is high. ([source](https://quant.stackexchange.com/questions/2092/how-to-build-a-regime-switching-model-which-knows-its-own-limits))

### `FIN-101` — gaussian_synthetic_fx_backtest (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:monte_carlo_quant`)
- **DON'T:** NEVER estimate parameters for, accept, or reject high-frequency FX trading strategies using synthetic price bars generated from Gaussian noise around a trend.
- **WHEN:** When constructing artificial FX tick or bar series to evaluate algorithmic trading rules or calibrate high-frequency model parameters.
- **WHY:** High-frequency FX return distributions grow increasingly fat-tailed and unstable as sampling intervals shrink, obey power-law scaling laws, and exhibit strong daily and weekly seasonal heteroskedasticity; Gaussian draws erase extreme tail jumps and volatility clustering, invalidating parameter fits and drawdown estimates.
- **PROOF:** "An Introduction to High Frequency Finance" (Ch. 5, p. 122) findings on fat-tailed unstable HF return distributions, scaling laws, and daily/weekly seasonal heteroskedasticity cited in quant.SE "How to generate synthetic FX data for backtesting?". ([source](https://quant.stackexchange.com/questions/1684/how-to-generate-synthetic-fx-data-for-backtesting))

### `FIN-102` — orderbook_replayer_double_liquidity (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:monte_carlo_quant`)
- **DON'T:** DO NOT backtest market-making or microstructure strategies on a raw historical order-book replayer without enforcing single-consumption liquidity caps and realistic latency limits.
- **WHEN:** When inserting simulated limit or market orders into recorded historical L2/L3 order-book states to evaluate high-frequency or market-making algorithms.
- **WHY:** An unconstrained replayer lets a strategy consume the same resting historical liquidity multiple times and react faster than live network/exchange latency allows, while omitting adverse reactions from other market participants (including predatory order flow), producing phantom fills and overstated PnL.
- **PROOF:** Robert Almgren "Using a Simulator to Develop Execution Algorithms" sanity limitations (preventing double liquidity removal and unrealistically fast reactions) cited in quant.SE "Backtesting Market Making Strategy or Microstructure Strategy". ([source](https://quant.stackexchange.com/questions/38781/backtesting-market-making-strategy-or-microstructure-strategy))

### `FIN-104` — static_spread_fee_on_adjusted_close (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:monte_carlo_quant`)
- **DON'T:** DO NOT proxy bid-ask spreads and execution costs across multi-year equity backtests using a single flat percentage deduction on adjusted close prices.
- **WHEN:** When simulating daily-rebalanced equity or multi-asset portfolios (e.g., DJIA stocks over 2000–2012) using historical adjusted close prices without bid-ask quotes.
- **WHY:** Bid-ask spreads are the dynamic market price of liquidity rather than a fixed brokerage fee—they shift dramatically across asset classes, multi-year liquidity regimes, intraday timing, and order size—and MOC orders frequently execute away from the exact close price unless special contract terms guarantee closing fills.
- **PROOF:** quant.SE "How to account for transaction costs in a simulated market environment?" analysis of why a flat 0.2% fee on 2000-2012 DJIA adjusted closes mismodels liquidity-driven spreads and Market-on-Close execution variance. ([source](https://quant.stackexchange.com/questions/3573/how-to-account-for-transaction-costs-in-a-simulated-market-environment))

### `FIN-105` — ohlc_analytic_eod_slippage_blindspot (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:monte_carlo_quant`)
- **DON'T:** DO NOT estimate end-of-day execution slippage analytically from daily OHLC bars or a uniform per-trade penalty without modeling intraday momentum and order-book aggression.
- **WHEN:** When backtesting EOD execution on free Yahoo/Google daily OHLC data using limit or market-on-close orders.
- **WHY:** Daily OHLC bars erase the intraday price action and book depth needed to distinguish execution slippage (cost above mid) from tracking slippage (fill vs. close); attempting to buy near the close during upward intraday momentum forces aggressive order enrichment deep into the ask book, creating asymmetric slippage that flat penalties or OHLC formulas miss.
- **PROOF:** quant.SE "How to simulate slippage" breakdown of execution vs. tracking slippage, EOD book-crossing enrichment vs. standing-order tracking error, and failure of analytic OHLC slippage models under upward vs. downward momentum. ([source](https://quant.stackexchange.com/questions/1264/how-to-simulate-slippage))

### `FIN-108` — short_volatility_tail_risk (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:monte_carlo_quant`)
- **DON'T:** NEVER sell naked straddles or naked strangles instead of butterflies or iron condors to bet on price stagnation
- **WHEN:** Structuring neutral, range-bound options trades expecting low realized volatility before expiration
- **WHY:** Naked short straddles and strangles retain open-ended risk past strike plus or minus credit received, whereas adding outer long wings (butterfly or iron condor) caps worst-case loss at a defined strike width.
- **PROOF:** Practitioner comparison of uncovered short straddle/strangle tail losses against wing-hedged iron condors and butterflies ([source](https://money.stackexchange.com/questions/130340/how-do-i-bet-that-a-stock-price-will-not-move))

### `FIN-113` — deep_itm_option_exit (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:monte_carlo_quant`)
- **DON'T:** DO NOT exercise a profitable in-the-money call option early to take profits when you can sell to close at or above parity
- **WHEN:** Closing a long call that has moved deep ITM before expiration when bid prices reflect full intrinsic parity
- **WHY:** Exercising forfeits remaining time value and requires full cash or margin to hold 100 shares per contract with extra commissions, whereas STC captures intrinsic plus time value unless bids trade below parity—and holding at delta ~1.00 exposes gains 1:1 to reversal.
- **PROOF:** August $27 call bought at $0.80 rising to $8.00 intrinsic ($7.20 net) at $35 stock price with delta near 1.00 ([source](https://money.stackexchange.com/questions/96320/a-beginner-question-on-call-option))

### `FIN-115` — long_put_cost_drag (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:monte_carlo_quant`)
- **DON'T:** DO NOT buy standalone put options to express a modest short thesis without verifying the underlying drop required to overcome premium cost
- **WHEN:** Expressing a bearish directional view on volatile equities where implied volatility prices rich put premiums
- **WHY:** Unlike short sales that profit on small price declines, long puts impose a steep upfront insurance cost—requiring the stock to fall substantially (e.g., 20% in the TSLA comparison) just to reach breakeven.
- **PROOF:** TSLA put-vs-short comparison where put option cost consumed ~20% of total zero-bound short profit ([source](https://money.stackexchange.com/questions/96889/why-do-speculators-short-sell-a-stock-when-they-wish-to-go-short-rather-than-pu))

### `FIN-117` — futures_gap_debt_risk (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:monte_carlo_quant`)
- **DON'T:** NEVER assume a stop-loss order caps your maximum loss to posted account equity when trading leveraged futures contracts
- **WHEN:** Holding leveraged index or commodity futures positions across volatile market sessions or overnight gaps
- **WHY:** Futures carry no structural risk limiter; a sharp gap up or down executes past your resting stop-loss price, wiping out deposited margin capital and leaving you legally liable for deficit debt.
- **PROOF:** CFTC-regulated futures leverage analysis showing large gaps blowing past stops into negative account debt ([source](https://money.stackexchange.com/questions/131073/why-are-options-more-popular-than-futures-among-retail-investors))

### `FIN-118` — black_scholes_american_pricing (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:monte_carlo_quant`)
- **DON'T:** DO NOT use the standard European Black-Scholes formula unmodified to value American-style options or stocks paying known discrete cash dividends
- **WHEN:** Pricing equity options with continuous early-exercise rights or near-term known dollar cash dividend payouts
- **WHY:** Closed-form Black-Scholes assumes point-in-time European settlement and proportional dividends, omitting early-exercise value and discrete cash dividend drops that require binomial lattices, finite-difference grids, or American adjustments.
- **PROOF:** Black-Scholes European point-in-time derivation vs Merton early-exercise tweaks and lattice/grid methods for discrete cash dividends ([source](https://money.stackexchange.com/questions/8898/does-the-black-scholes-model-apply-to-american-style-options))

### `FIN-157` — monte_carlo_quote_margining (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:monte_carlo_quant`)
- **DON'T:** NEVER turn raw simulation fair value directly into a client quote without separating simulation noise from model-assumption uncertainty and adding protective margin
- **WHEN:** Converting Monte Carlo option pricing output (e.g., with 45% assumed gas volatility) into an executable client quote on a trading desk
- **WHY:** Monte Carlo standard error and confidence intervals only measure sampling variance for fixed inputs, not error in the volatility or curve assumptions themselves; quoting raw expected fair value without margining assumption uncertainty leaves the desk uncompensated when market inputs are wrong.
- **PROOF:** Durga Analytics ("What a Front-Office Quant Actually Does | Price a Gas Option in Python | Ch 1") emphasizes separating Monte Carlo simulation uncertainty from assumption uncertainty and keeping extra protective margin because model inputs and forecasts themselves can be wrong. ([source](https://www.youtube.com/watch?v=ZZotfE6ap38))

### `FIN-158` — energy_equity_model_transfer (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:monte_carlo_quant`)
- **DON'T:** DO NOT apply textbook banking Black-Scholes-Merton equity, bond, or FX pricing assumptions unmodified to physical gas and power contracts
- **WHEN:** Building or adapting quantitative option pricing models for physical natural gas (e.g., NBP, TTF) and traded power desks
- **WHY:** Classic 1970s Black-Scholes-Merton models were engineered for financial shares, bonds, and currencies, whereas physical gas and power exhibit daily delivery windows, physical scheduling quirks, and contract structures that break unmodified financial-asset formulas.
- **PROOF:** Durga Analytics ("What a Front-Office Quant Actually Does | Price a Gas Option in Python | Ch 1") explains that energy borrowed finance's core pricing seed after European gas and power markets opened in the 1990s–2000s, then had to rebuild much of the toolkit because physical energy breaks textbook finance. ([source](https://www.youtube.com/watch?v=ZZotfE6ap38))

### `FIN-181` — stack_and_roll_basis_squeeze (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:monte_carlo_quant`)
- **DON'T:** NEVER hedge multi-year fixed-price physical supply commitments by stacking and rolling front-month futures without stress-testing cash margin drains across contango-to-backwardation shifts.
- **WHEN:** Structuring long-term fixed-price refined product or energy delivery contracts hedged with short-term rolling exchange futures.
- **WHY:** Front-month futures settle in immediate cash while long-term physical supply revenues arrive years later. When spot prices drop or curve basis shifts unfavorably, rolling the futures stack crystallizes massive realized variation-margin cash outflows upfront despite theoretical long-term economic offset, causing fatal liquidity exhaustion.
- **PROOF:** Metallgesellschaft AG / M&M Refining (1993–1994): Hedging long-term fixed-price heating oil and gasoline supply contracts with rolling short-term futures caused ~$1.3B in losses when oil crashed and basis shifted. ([source](https://drpress.org/ojs/index.php/HBEM/article/view/9403/9160))

### `FIN-183` — borrowing_base_lag_haircut (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:monte_carlo_quant`)
- **DON'T:** DO NOT assume rising commodity prices automatically expand available working capital under borrowing-base facilities fast enough to fund higher-cost replacement cargoes.
- **WHEN:** Financing physical inventories and receivables under periodic weekly or monthly borrowing-base credit lines during rapid price inflation.
- **WHY:** Borrowing-base availability resets on lagged periodic reporting schedules while banks apply 20% to 40% liquidity haircuts (advance-rate discounts) on volatile commodities. When prices surge, you need cash immediately at the higher spot price to buy cargoes and post margin, creating an acute liquidity deficit before the next redetermination clears.
- **PROOF:** ICC / trade finance borrowing-base mechanics: Volatile metal and soft commodity inventories face 20%–40% liquidity haircuts (60%–80% advance rates) with weekly or monthly valuation lags that squeeze cash during rapid price inflation. ([source](https://academy.iccwbo.org/trade-finance/article/a-comprehensive-introduction-to-commodity-trade-finance/))

### `FIN-055` — corporate_finance (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT repeatedly issue large amounts of overvalued company stock to finance acquisitions of other companies.
- **WHEN:** Publicly traded companies operating during market valuation bubbles using equity issuance as primary M&A currency instead of minor (<0.1%) organic capital raises.
- **WHY:** Massive equity issuance severely dilutes existing shareholders while acquiring assets priced at bubble multiples; when market valuations revert and acquired earnings fail to support the bloated share count, share price collapses to exchange delisting thresholds.
- **PROOF:** Dot-com bubble M&A acquirers cited in money.stackexchange.com/a/10910 that diluted themselves with stock-for-company deals and were subsequently delisted. ([source](https://money.stackexchange.com/a/10910))

### `FIN-059` — ex_post_risk_evaluation (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** Do NOT infer whether an investment was safe or risky from its realized outcome, nor assume risk can be quantified precisely even in hindsight.
- **WHEN:** Reviewing completed investments in post-mortems after observing a gain or loss.
- **WHY:** A single realized outcome cannot distinguish genuine safety from a risky bet that got lucky; because risk arises from ignorance over unobservable alternative outcomes, it remains unquantifiable both before and after the fact.
- **PROOF:** Howard Marks, 'How to Think About Risk' (Part 2), explaining that a doubled investment could have been a safe bet or a lucky risky bet and quoting Peter Bernstein on inherent future ignorance. ([source](https://www.youtube.com/watch?v=WXQBUSryfdM))

### `FIN-068` — portfolio_construction_and_opportunity_risk (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** Do NOT optimize a portfolio exclusively to minimize the probability of loss while ignoring the risk of missing opportunities ('not taking enough risk').
- **WHEN:** Setting portfolio risk budgets or retreating into overly defensive holdings.
- **WHY:** Loss probability is only one of two dozen risk dimensions; avoiding all downside exposure guarantees under-participation in return-generating opportunities and erodes long-term wealth compounding.
- **PROOF:** Howard Marks, 'How to Think About Risk' (Part 2), referencing his memo 'Risk Revisited Again' on 24–25 distinct forms of risk, including opportunity-cost risk. ([source](https://www.youtube.com/watch?v=WXQBUSryfdM))

### `FIN-070` — risk_measurement_and_pricing (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** Do NOT equate price volatility with investment risk or use volatility as your primary risk metric.
- **WHEN:** Sizing investments, demanding risk compensation, or applying academic portfolio-theory risk models.
- **WHY:** Volatility is only a quantifiable symptom or indicator of risk, not risk itself (which is the probability of permanent loss); treating low volatility as safety or high volatility as permanent loss misprices real downside exposure.
- **PROOF:** Howard Marks, 'How to Think About Risk' (Part 1), critiquing 1960s University of Chicago investment theory for adopting volatility solely because it is readily quantifiable, rather than measuring real-world probability of loss. ([source](https://www.youtube.com/watch?v=WXQBUSryfdM))

### `FIN-071` — short_selling (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT hold short positions in heavily shorted stocks without pricing in sudden share recalls and float cornering.
- **WHEN:** Short-selling equities where total short interest is high relative to available float and borrowed shares remain recallable on demand.
- **WHY:** Shorted shares are borrowed under ongoing interest charges and recall terms; brokers and clearing houses give zero leeway on recalls, forcing immediate buy-ins. When coordinated buyers absorb the remaining supply, forced short covering meets an empty ask book and spikes losses to 50%-200%+ above the initial sale price.
- **PROOF:** GameStop (GME) short squeeze (money.stackexchange.com/a/135469): retail buyers accumulated shares against heavily shorted stock, driving prices over $300 and forcing shorts to cover at 50%-200%+ losses. ([source](https://money.stackexchange.com/a/135469))

### `FIN-085` — feeder_fund_subcustodian_independence (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT appoint an executing broker-dealer or external investment manager as sub-custodian of a feeder fund's own investments held with that same entity.
- **WHEN:** Structuring custody and administration agreements for pooled feeder funds allocating client capital to an external broker-dealer or asset manager.
- **WHY:** Eliminating independent sub-custody places asset verification inside the counterparty being monitored, allowing fraud (such as BLMIS) to go undetected until SIPA liquidation freezes assets and triggers Trustee avoidance and recovery claims.
- **PROOF:** Picard v. HSBC Bank PLC (In re Bernard L. Madoff Investment Securities LLC), Bankr. S.D.N.Y. (Dec. 14, 2016) (Alpha Prime Fund Limited and Senator Fund SPC cross-claims alleging HSBC Defendants appointed BLMIS as sub-custodian of their investments with BLMIS) ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `FIN-091` — offshore_feeder_single_manager_funneling (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER allocate capital to offshore multi-jurisdictional feeder funds without independently verifying that assets are not secretly funneled into a single external manager.
- **WHEN:** Conducting due diligence on foreign-domiciled investment funds (e.g., Irish, Cayman Islands, or Luxembourg vehicles) marketed as diversified or absolute-return funds.
- **WHY:** Offshore vehicles across distinct jurisdictions can silently funnel up to 100% of investor assets into a single underlying broker-dealer; when that manager's fraud collapses into bankruptcy asset freezes, the feeder funds immediately suspend redemptions and enter receivership with catastrophic investor losses.
- **PROOF:** Trezziova v. Kohn (2d Cir. Sept. 16, 2013) (Thema International Fund plc in Ireland with >$1B, Herald Fund SPC in Cayman with >=$1.5B, Herald Lux in Luxembourg with >=$255M, and Primeo funds secretly funneling assets to Madoff Securities, resulting in suspension and receivership) ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `FIN-092` — spv_structured_entity_credit_illusion (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT underwrite a deteriorating issuer's creditworthiness or foreign-expansion equity offers when bank-formed special-purpose companies sit in the transaction structure.
- **WHEN:** Evaluating corporate debt, equity solicitations, or audited financials of an issuer utilizing newly formed offshore holding entities linked to major lending banks and foreign subsidiary capital raises.
- **WHY:** Captive or bank-structured holding vehicles (such as FHL and DHL) can be used to manufacture artificial profitability and creditworthiness on financial statements, masking deteriorating solvency while allowing corrupt insiders and allied bank entities to extract funds before collapse.
- **PROOF:** Food Holdings Ltd. v. Bank of America Corp., S.D.N.Y. No. 05 Civ. 9934 (Feb. 28, 2007) (Parmalat Finanziaria S.p.A. and Bank of America creating FHL and DHL and soliciting investments purportedly for Parmalat's Brazilian operations while exaggerating pre-December 2003 financial statements) ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `FIN-095` — broker_feed_tick_subsampling (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT use Interactive Brokers' 250ms real-time or 1-second historical feeds (or treat OTC FX quotes as canonical exchange prints) to record or backtest tick-by-tick microstructure strategies.
- **WHEN:** When capturing ES index futures, ETFs, or currency data for tick-level order-flow, market-depth, or sub-second execution modeling.
- **WHY:** Interactive Brokers' Java API throttles real-time updates to 250ms snapshots and historical bars to 1-second granularity, discarding intra-interval ticks and queue changes, while FX lacks any centralized exchange so quote feeds are venue-subjective rather than true market-wide prints.
- **PROOF:** quant.SE "What broker/feed/APIsetup allows for recording the most accurate data (cheaply)?" documenting IB Java API 250ms real-time / 1-second historical update caps versus true tick-by-tick feeds like DTN IQFeed and the absence of a centralized FX exchange. ([source](https://quant.stackexchange.com/questions/37/what-broker-feed-apisetup-allows-for-recording-the-most-accurate-data-cheaply))

### `FIN-106` — short_selling_recall (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER hold short equity positions in heavily shorted stocks assuming you control when to cover the borrowed shares
- **WHEN:** Shorting equities with elevated short interest where float availability can tighten rapidly
- **WHY:** Brokers and clearing houses owe zero leeway on share loans and can recall borrowed stock at any moment; if buyers corner the float, forced buy-ins compel covering at arbitrary squeeze prices while borrow interest accrues.
- **PROOF:** GameStop (GME) short squeeze above $300 where retail buying cornered float and forced short buy-ins ([source](https://money.stackexchange.com/questions/135411/can-someone-explain-the-gme-short-squeeze-situation-to-a-non-stock-trader))

### `FIN-107` — startup_equity_dilution (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT accept startup equity or minority shares while surrendering voting rights without explicit anti-dilution protections
- **WHEN:** Holding minority stock or employee options in a private corporation or acquisition-driven company
- **WHY:** Private corporations face lighter SEC regulation than listed firms, and a 50%+1 voting majority can legally authorize new share issuances or structured buyouts that dilute non-voting minority ownership stakes toward zero.
- **PROOF:** Eduardo Saverin dilution in Facebook Inc. combined with a buyout and dot-com bubble stock-issuance delistings ([source](https://money.stackexchange.com/questions/10904/if-a-startup-can-always-issue-new-shares-what-value-is-there-to-stocks-options))

### `FIN-109` — option_expiration_liquidity (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER hold out-of-the-money options into the final day expecting to exit via an open-market salvage sale
- **WHEN:** Holding OTM option contracts within roughly one day of expiration after the underlying failed to cross the strike
- **WHY:** Near-expiry OTM options commonly lose all market-maker and buyer demand, leaving $0.00 bids so you cannot sell to close even for $0.01 and must absorb 100% premium expiration loss.
- **PROOF:** OTM call contracts one day before expiration failing to fill even at $0.01 due to empty bid books ([source](https://money.stackexchange.com/questions/98422/my-out-of-the-money-call-options-are-near-expiration-and-wont-sell-in-the-open))

### `FIN-110` — mna_equity_vesting (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT assume unvested RSUs or employee stock options will automatically accelerate or vest identically upon an acquisition
- **WHEN:** Evaluating compensation or buyout outcomes while holding unvested RSUs or employee options in an acquired public firm
- **WHY:** Only negotiated Change-in-Control (CIC) provisions in the original grant agreement guarantee immediate vesting; standard employee grants are frequently converted at the deal price onto a new schedule with adjusted units and strikes.
- **PROOF:** M&A employee grant treatment split between executive Change-in-Control (CIC) clauses and regular schedule conversion ([source](https://money.stackexchange.com/questions/1465/what-typically-happens-to-unvested-stock-during-an-acquisition))

### `FIN-122` — financial_ml_data_engineering (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT treat messy, interconnected financial market data as a clean, independent textbook machine learning problem.
- **WHEN:** Applying standard off-the-shelf supervised ML pipelines and statistical assumptions to financial time series.
- **WHY:** Financial observations are noisy, non-stationary, and deeply interconnected rather than clean i.i.d. textbook samples, causing standard ML training and cross-validation pipelines to overfit artifacts and fail to earn a dollar in live production.
- **PROOF:** A Human in the Loop summary of Marcos Lopez de Prado's 'Advances in Financial Machine Learning' identifying 'mistaken identity' as one of the three core sins causing multi-million dollar quant ML projects to fail. ([source](https://www.youtube.com/watch?v=BrVwYJ8oo4Q))

### `FIN-123` — alternative_data_alpha (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT expect durable predictive alpha from clean, off-the-shelf market data that every competing quant team already possesses.
- **WHEN:** Sourcing datasets for systematic alpha generation in crowded quantitative markets.
- **WHY:** Clean standardized datasets are universally accessible and already priced in by competitors, whereas genuine predictive edge typically resides in messy alternative datasets whose ingestion and cleaning make data teams miserable.
- **PROOF:** A Human in the Loop summary of Marcos Lopez de Prado's 'Advances in Financial Machine Learning' noting that easy clean data is commoditized while real edge hides in messy satellite images, shipping manifests, and web searches. ([source](https://www.youtube.com/watch?v=BrVwYJ8oo4Q))

### `FIN-127` — alpha_decay_crowding (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT assume pre-publication backtest returns of an academic factor or return-predicting anomaly will persist unchanged once published.
- **WHEN:** Implementing or sizing capital for trading strategies derived from published financial papers or known anomalies.
- **WHY:** Unlike planets, market participants read research and crowd into published signals while initial statistical luck mean-reverts, cutting average out-of-sample returns by over 50% after publication.
- **PROOF:** Ancient Alpha ('Why Your Perfect Backtest May Fail', part 2) citing research tracking 97 published return-predicting patterns whose average return dropped by more than half post-publication. ([source](https://www.youtube.com/watch?v=A5ALW6dFmjA))

### `FIN-128` — backtest_sanity_diagnostics (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER deploy a systematic strategy whose multi-year backtest shows zero losing years without treating its smoothness as an overfitting red flag.
- **WHEN:** Auditing an equity curve that climbs smoothly like a staircase with no significant annual drawdowns before committing live capital.
- **WHY:** Genuine market edges experience unfavorable regimes and losing years; a spotless backtest almost always indicates excessive curve-fitting or data leakage that collapses as soon as live market data arrives.
- **PROOF:** Ancient Alpha ('Why Your Perfect Backtest May Fail', part 2) warning that almost every real strategy has bad years and a backtest with none likely found 'an owl' rather than real edge. ([source](https://www.youtube.com/watch?v=A5ALW6dFmjA))

### `FIN-138` — investment_time_horizon_arbitrage (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT anchor an investment thesis on the 3-to-6-month short-term narrative that market sentiment is already trading on.
- **WHEN:** When evaluating a crowded equity whose near-term catalysts are heavily debated across consensus commentary.
- **WHY:** Market sentiment clusters heavily inside a 3-to-6-month window, meaning near-term narratives are rapidly priced in; failing to separate current sentiment from longer-term outcomes eliminates your edge and leaves you with crowd returns.
- **PROOF:** Mr.Multibagger (Taezun and Ryan, Ep. 10 on Howard Marks) observing that market sentiment concentrates in a 3-to-6-month span and edge requires looking past what the crowd focuses on in the moment. ([source](https://www.youtube.com/watch?v=h5oxjj6m2pA))

### `FIN-140` — macro_and_crisis_risk_modeling (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER rely on Efficient Market Hypothesis or rational-actor mathematical models to assume market prices remain smoothly calibrated under stress.
- **WHEN:** When building risk assumptions or evaluating asset mispricings under the premise that markets price all known information accurately.
- **WHY:** Smooth equilibrium models assume rational behavior, but real-world markets are driven by emotional human beings; during crises like the dot-com bust or Lehman collapse, rational curves shatter violently into chaotic panic and extreme mispricing.
- **PROOF:** Alpha Byte analysis of Howard Marks contrasting Chicago School Efficient Market Hypothesis models against the dot-com bubble burst and Lehman Brothers collapse. ([source](https://www.youtube.com/watch?v=Sat4rP2kza4))

### `FIN-147` — contrarian_expectation_arbitrage (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT bet against or avoid a stock solely because an upcoming or reported quarter is objectively weak without first quantifying consensus expectations.
- **WHEN:** When evaluating an out-of-favor stock where widespread consensus expects severe fundamental deterioration or a terrible quarter.
- **WHY:** Asset prices move on actual outcomes relative to priced-in consensus expectations rather than absolute quality; if the market already prices in a terrible quarter and results are merely mildly bad, the positive surprise drives the stock higher.
- **PROOF:** AlphaBrief Daily demonstrating how determining consensus reveals why a "mildly bad" quarter lifts a stock when everyone expected a "terrible" quarter. ([source](https://www.youtube.com/watch?v=-Lrz7yxzv1k))

### `FIN-148` — institutional_cash_vs_repo_collateral (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT leave large institutional cash pools in unsecured bank deposits when government bonds and repo funding are available.
- **WHEN:** Managing large institutional cash reserves where bank solvency risk and idle deposit opportunity cost are material.
- **WHY:** Keeping large sums on deposit forces you to forfeit bond yield and trust the bank not to go bust, whereas holding government bonds as repo collateral preserves bond yield while avoiding unsecured deposit credit exposure.
- **PROOF:** HN veteran wcoenen in "Repo Blowup Was Fueled by Big Banks and Hedge Funds, BIS Says" (#21742702), explaining that borrowers hold government bonds instead of bank deposits to earn bond yield and avoid trusting a bank not to go bust. ([source](https://news.ycombinator.com/item?id=21742702))

### `FIN-149` — sovereign_bond_repo_liquidity (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT assume a shutdown in the multi-trillion-dollar repo market will remain isolated from government bond prices.
- **WHEN:** Assessing sovereign bond liquidity and Treasury funding risk during periods of severe repo market stress.
- **WHY:** Because borrowers hold government bonds largely to pledge as repo collateral, a repo market shutdown eliminates their collateral utility, triggering widespread bond dumping across trillions in contracts and causing a catastrophic surge in government borrowing costs.
- **PROOF:** HN veteran wcoenen in "Repo Blowup Was Fueled by Big Banks and Hedge Funds, BIS Says" (#21742702), noting that trillions in outstanding repo contracts link a repo shutdown directly to mass government bond dumping and borrowing-cost spikes. ([source](https://news.ycombinator.com/item?id=21742702))

### `FIN-150` — money_market_rate_spike_lending (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT count on capturing sustained windfall yields from short-term repo rate spikes by sitting on the sidelines in cash.
- **WHEN:** Holding uninvested liquidity on the sidelines to profit from acute money-market funding squeezes.
- **WHY:** When short-term funding rates spike above policy targets, the Fed intervenes directly with overnight and term repo lending to tamp down short-term rates, eliminating the profit opportunity for private institutions waiting on the sidelines.
- **PROOF:** HN commentators undersuit and NovemberWhiskey in "Repo Blowup Was Fueled by Big Banks and Hedge Funds, BIS Says" (#21742702), describing how Fed overnight and term repo lending tamps down short-term rate spikes that sideline lenders hoped to monetize. ([source](https://news.ycombinator.com/item?id=21742702))

### `FIN-151` — fed_liquidity_balance_sheet_analysis (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT conflate Fed overnight and term repo operations with Treasury-bill reserve management operations when projecting balance-sheet growth.
- **WHEN:** Analyzing Federal Reserve money-market interventions to gauge bank reserve expansion and central-bank balance-sheet growth.
- **WHY:** Overnight and term repo operations are short-term tools to hit policy target rates and do not cause significant balance-sheet growth, whereas reserve management operations buy Treasury bills and roll them at maturity, persistently expanding reserves and the Fed balance sheet.
- **PROOF:** HN practitioner NovemberWhiskey in "Repo Blowup Was Fueled by Big Banks and Hedge Funds, BIS Says" (#21742702), citing NY Fed operating policy to distinguish rolling T-bill reserve management from non-expansionary short-term repo operations. ([source](https://news.ycombinator.com/item?id=21742702))

### `FIN-156` — options_desk_instinct_quoting (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT let a trader quote multi-period daily optionality on market instinct instead of running a quantitative valuation within the live call window
- **WHEN:** A client waits on a live call (e.g., a 6-minute window) for a quote on a multi-million pound annual strip of daily energy options
- **WHY:** The value of daily optionality depends on daily price distributions, sharp jumps, and cumulative exercise rights that cannot be solved on instinct; missing the fair price by even a few percent either loses the deal to a rival or locks the desk into losing money every day for a year.
- **PROOF:** Durga Analytics ("What a Front-Office Quant Actually Does | Price a Gas Option in Python | Ch 1") illustrates this with Northstar Energy's 6-minute live client call on a multi-million pound 365-day NBP deal at 45% annualized volatility, where human instinct fails and a few percent error causes a year-long daily loss. ([source](https://www.youtube.com/watch?v=ZZotfE6ap38))

### `FIN-161` — baas_middleware_disintermediation (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT underwrite a BaaS middleware business on fintech-acquisition take-rates when sponsor banks bear statutory liability for fourth-party BSA/AML and TPRM compliance.
- **WHEN:** Operating an API middleware layer monetizing transaction volume by onboarding startups onto sponsor banks.
- **WHY:** Regulators hold the chartered bank—not the middleware—liable for AML look-backs, CIP gaps, and partner exit plans; once consent orders hit, banks ban unvetted startup onboarding and internalize compliance, eliminating the middleware's high-volume startup pipeline.
- **PROOF:** Amid 2024 sponsor-bank enforcement orders, BaaS middleware Solid abruptly wound down while Treasury Prime executed sweeping layoffs and abandoned fintech acquisition to pivot into selling software directly to banks. ([source](https://www.bankingdive.com/news/treasury-prime-lay-off-40-50-employees-marketing-liaison-direct-fintech-partner-chris-dean/708770/))

### `FIN-188` — semiliquid_gating_run_cascade (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT pair hard 2%/5% semi-liquid NAV redemption caps with preferential MFN side-letter liquidity carve-outs
- **WHEN:** When structuring semi-liquid real estate/private credit vehicles or institutional funds with MFN side letters.
- **WHY:** Once redemption queues breach 2% monthly/5% quarterly caps, MFN-elected shorter lock-ups force managers to liquidate the most liquid assets first for favored LPs while gating and concentrating illiquidity on remaining investors.
- **PROOF:** Non-listed perpetual vehicles like BREIT/BCRED cap repurchases at 2% monthly and 5% quarterly NAV via pro-rata gating; granting preferential side-letter liquidity via MFN clauses drains liquid reserves onto non-preferred LPs. ([source](https://www.privatedebtinvestor.com/cliffwater-blackstone-cap-redemptions-from-semi-liquid-funds/))

### `FIN-196` — subprime_abs_repurchase_risk (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT rely on originator Representation and Warranty (R&W) repurchase covenants as primary credit protection against collateral fraud in subprime auto ABS
- **WHEN:** Sizing credit enhancement, subordination, and originator counterparty risk in subprime auto ABS tranches
- **WHY:** R&W buybacks exhibit acute wrong-way risk: the exact discovery of pervasive powerbooking or invalid collateral that triggers mandatory sponsor repurchases also triggers regulatory fines and warehouse freezes that render the sponsor insolvent.
- **PROOF:** KBRA auto ABS rating methodology: systemic origination fraud or powerbooking triggers R&W loan-buyback obligations and CFPB/regulatory enforcement simultaneously, bankrupting thinly capitalized originators before they can fund ABS trust repurchases. ([source](https://www.kbra.com/publications/VLpSzykg))

### `FIN-207` — ccp_recovery_mechanisms (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER apply Variation Margin Gains Haircutting (VMGH) to CCP Non-Default Losses (NDL) or treat VMGH as neutral for cross-venue hedged portfolios
- **WHEN:** Drafting CCP rulebook recovery provisions for cyber/custody/operational Non-Default Losses or risk-managing hedged derivatives books
- **WHY:** A market-neutral trader hedged across a CCP and an uncleared bilateral leg must still pay 100% variation margin on the losing outside leg while its winning CCP leg is haircutted, turning a hedged book into cash-flow insolvency. Moreover, in an NDL event the CCP itself can be insolvent while all members are solvent, so VMGH neither restores CCP solvency nor matches loss allocation to operational risk controllers.
- **PROOF:** ISDA (CCP Loss Allocation at the End of the Waterfall, Aug 2013, Sec. II.B & Sec. VIII) proves VMGH creates acute hedge-break liquidity mismatch when a participant must pay 100% on an external hedge leg while receiving haircutted CCP gains, and rejects VMGH for NDL because NDL losses must fall on CCP equity and debt holders rather than solvent clearing participants. ([source](https://www.isda.org/a/jTDDE/ccp-loss-allocation-waterfall-0807.pdf))

### `FIN-235` — margin_and_liquidity_haircuts (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT allow synthetic derivative notional in a single equity to exceed multiples of average daily trading volume (ADV) without exponential liquidity-concentration margin add-ons.
- **WHEN:** When cumulative swap notional in an underlying name exceeds ~1x ADV or 3% of free float across prime-brokerage desks.
- **WHY:** In a market-neutral long-single-stock / short-index-ETF book, dealers' own delta-hedging share purchases drive up the illiquid single stock's price, generating paper variation-margin gains that fund further leverage until the first price drop freezes exit liquidity.
- **PROOF:** Archegos Capital Management (2021, ESMA Report 50-165-2096): Partial EEA30 EMIR data alone showed Archegos's top 5 longs formed 80% of long exposure (360% of net), with average swap initial margin falling from 20% to 7.5% and "Stock A" surging 35x from Aug 2020 to Mar 17, 2021 (>3% of free float and ~2x ADV) before triggering >$10B in bank losses ($5.5B at Credit Suisse) on Mar 26. ([source](https://www.esma.europa.eu/sites/default/files/library/esma50-165-2096_leverage_and_derivatives_the_case_of_archegos.pdf))

### `FIN-244` — central_clearing_and_ccp_governance (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER size central-counterparty (CCP) default funds or member credit limits solely against cleared exchange open interest when bilateral OTC short books exceed deliverable supply.
- **WHEN:** When physical producers or major clients accumulate opaque off-exchange short forwards with clearing banks while exchange warehouse deliverable stocks shrink.
- **WHY:** During a supply-shock short squeeze, OTC dealer banks hedge and transmit variation-margin calls into the CCP simultaneously—triggering multi-day margin breaches (up to 8.1% daily account breach rate vs 0.003% baseline) that overwhelm the entire default waterfall.
- **PROOF:** LME Nickel Crisis (Mar 2022, US Treasury OFR WP 24-09): Tsingshan held 100,000–300,000 mt short (~5x LME deliverable stock, ~80% OTC); as 3M nickel surged from ~$27k/mt to >$101k/mt on Mar 8, LME Clear Q1 margin breaches hit $23.3B (max single account $2.0B = 182% of its $1.1B default fund), and a $19.75B 7:30 a.m. call would have defaulted 7 of ~45 members. ([source](https://www.financialresearch.gov/working-papers/files/OFRwp-24-09_central-clearing-and-trade-cancellation.pdf))

### `FIN-066` — margin_debt (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT leave even a tiny brokerage margin debit unpaid or assume a small dollar amount shields your credit score.
- **WHEN:** Holding a small negative margin balance after a bounced or declined ACH transfer locks out online brokerage payment methods.
- **WHY:** Credit reports surface the count of derogatory/default events without emphasizing dollar magnitude; an unpaid $10-$50 margin balance reported as a default flags credit negligence identically to much larger defaults and raises future borrowing costs far beyond the debt size.
- **PROOF:** Retail trader with ~$50 TD Ameritrade margin debt after a declined bank transfer caused an ACH lockout (money.stackexchange.com/a/138031). ([source](https://money.stackexchange.com/a/138031))

### `FIN-130` — backtest_code_architecture (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** NEVER collapse data loading, signal generation, position sizing, cost-adjusted return calculation, and evaluation into clever one-line expressions in backtest code.
- **WHEN:** Implementing vectorized or script-based backtesting engines in Python, NumPy, or Pandas.
- **WHY:** Entangling pipeline stages obscures subtle alignment and indexing bugs—especially optimistic look-ahead errors—that survive researcher selection precisely because they make the equity curve look attractive.
- **PROOF:** hander quant ('Why Almost Every Backtest Lies: Build an Honest Backtest in Python') warning that mixing the five backtest building blocks into one clever line hides optimistic bugs. ([source](https://www.youtube.com/watch?v=mzXxkAdfswE))

## Tier B — Behavioral, Cognitive & Social Mechanics (4)

### `FIN-120` — quant_research_org_design (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT organize quantitative machine learning research into isolated, secretive lone-PM silos where researchers hide failures and pursue intuition-led ideas alone.
- **WHEN:** Structuring quantitative alpha or financial ML research teams inside a fund or trading desk.
- **WHY:** Secrecy prevents researchers from learning from peers' failed experiments, causing teams to repeatedly waste compute and talent pushing doomed intuition-led ideas uphill like Sisyphus without generating live profit.
- **PROOF:** A Human in the Loop summary of Marcos Lopez de Prado's 'Advances in Financial Machine Learning' describing the 'Sisyphus paradigm' where isolated PhDs push strategies alone in secret and nobody learns from others' mistakes. ([source](https://www.youtube.com/watch?v=BrVwYJ8oo4Q))

### `FIN-137` — market_cycle_risk_assessment (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT treat calm, widespread investor comfort and optimism as a low-risk environment for deploying capital.
- **WHEN:** When taking the temperature of a market cycle across early, mid, or late stages while consensus optimism dominates.
- **WHY:** Market swings oscillate between extreme optimism and pessimism; risk is actually highest when investors feel safest at late-stage peaks and lowest when fear is widespread, so buying into perceived safety maximizes drawdown exposure.
- **PROOF:** Mr.Multibagger (Ryan and Taezun, Ep. 10 on Howard Marks) noting that risk is highest when investors feel safest and lowest when fear is widespread. ([source](https://www.youtube.com/watch?v=h5oxjj6m2pA))

### `FIN-141` — behavioral_asset_mispricing (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT equate a market's speed at processing new information with accuracy in pricing that information into intrinsic value.
- **WHEN:** When deciding whether the prevailing quote immediately following a news event reflects fair intrinsic value.
- **WHY:** Markets react instantaneously to headlines, but investors act as a herd swinging between euphoric greed and paralyzing fear, distorting quoted asset prices well above or below true intrinsic value.
- **PROOF:** Alpha Byte on Howard Marks' core distinction that markets process information quickly yet systematically fail to price it accurately due to human herd psychology. ([source](https://www.youtube.com/watch?v=Sat4rP2kza4))

### `FIN-146` — earnings_and_news_expectations (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER judge corporate news or earnings on a consensus darling (such as Nvidia) by asking "is this news good?" instead of comparing it to what is priced in.
- **WHEN:** When reacting to earnings releases, guidance, or major news catalysts on heavily watched equities.
- **WHY:** Through Kahneman's attribute substitution, the brain quietly swaps the grueling question ("is this better than what the price already assumes?") for a one-second headline check ("is this news good?"), creating an illusion of analysis while ignoring cost.
- **PROOF:** AlphaBrief Daily applying Daniel Kahneman's attribute substitution and Howard Marks' second-level thinking to Nvidia headline and earnings reactions. ([source](https://www.youtube.com/watch?v=-Lrz7yxzv1k))
