# Macroeconomics, Policy & Incentives — Negative-Space Constraints (`55` verified)

> Price controls, hyperinflation, Dutch disease, Jevons/Peltzman/Lucas traps & regulatory capture  
> **Compressed constraints:** `55` | **Back to:** [README.md](../README.md)

## Tier S — Hard Laws, Proofs, Filings, Recalls, Exploits & Precedents (23)

### `ECON-001` — capital_taxation
- **DON'T:** DO NOT tax nominal capital gains without indexing the cost basis for inflation.
- **WHEN (Context/Regime):** Long-term capital investments held across multi-year periods of positive inflation (e.g., 3.5% annually over 20 years).
- **WHY IT BREAKS:** Inflation raises nominal asset prices even when real purchasing power is unchanged, so taxing the nominal gain confiscates real principal and forces negative real after-tax returns on zero real economic gain.
- **PROOF:** StackExchange numerical proof: $100 income taxed at 20% yields $80 invested; at 3.5% annual inflation over 20 years it doubles nominally to $160 (equal to $80 in real purchasing power), so a 20% tax on the $80 nominal gain ($16) leaves $72 in real spending power—an $8 real loss requiring returns of 125% of inflation just to break even. ([source](https://economics.stackexchange.com/a/330))

### `ECON-002` — econometrics_ai_governance
- **DON'T:** Do NOT infer methodological validity of an AI-assisted causal or econometric estimate from the polish, formatting, or apparent rigor of the model's output.
- **WHEN (Context/Regime):** Using AI assistants for causal inference or econometrics ('vibe inference') where method validity depends on assumptions unverifiable from output alone.
- **WHY IT BREAKS:** AI workflows amplify the persuasive force of formatted output via confidence laundering; the output does not reliably signal assumption invalidity, and spotting subtle invalidity signals requires the exact domain expertise the workflow bypassed.
- **PROOF:** arXiv paper 'Vibe Econometrics and the Analysis Contract' (arXiv:2605.08071v1) identifies 'confidence laundering' as a primary failure mode of AI-assisted causal inference ('vibe econometrics'), noting that formatted outputs conceal weak empirical foundations. ([source](http://arxiv.org/abs/2605.08071v1))

### `ECON-003` — econometrics_ai_governance
- **DON'T:** Do NOT allow an AI workflow to execute a named causal identification strategy without first enforcing an explicit method-data contract and data audit.
- **WHEN (Context/Regime):** Running AI-assisted causal analysis where identification strategies can be named and executed faster than human analysts can audit them.
- **WHY IT BREAKS:** Collapsing the barrier between naming an identification method and executing it induces method-data mismatch, where AI bypasses execution-time expertise and applies identification machinery to data that violate its prerequisites.
- **PROOF:** arXiv paper 'Vibe Econometrics and the Analysis Contract' (arXiv:2605.08071v1) defines 'method-data mismatch' in AI-assisted causal analysis and requires a method-data contract and data audit prior to making causal claims. ([source](http://arxiv.org/abs/2605.08071v1))

### `ECON-004` — econometrics_ai_governance
- **DON'T:** Do NOT publish or accept AI-assisted causal inference claims without an ex-ante pre-commitment defining what would count as a disconfirming result.
- **WHEN (Context/Regime):** Producing causal claims in AI-assisted ('vibe methodology') workflows that can iterate rapidly across specifications.
- **WHY IT BREAKS:** Without prior disconfirmation criteria, rapid AI iteration enables invisible forking across model specifications and identification choices, packaging fragile findings as rigorous causal results.
- **PROOF:** arXiv paper 'Vibe Econometrics and the Analysis Contract' (arXiv:2605.08071v1) formalizes 'invisible forking' across execution and presentation and proposes the Analysis Contract requiring a pre-commitment disconfirmation statement before any causal claim is made. ([source](http://arxiv.org/abs/2605.08071v1))

### `ECON-005` — econometrics_difference_in_differences
- **DON'T:** Do NOT apply unweighted standard difference-in-differences estimation when pre-intervention outcome trends diverge between intervention and comparison groups; reweight on pre-intervention outcome trends instead.
- **WHEN (Context/Regime):** Observational difference-in-differences studies where pre-intervention outcome trajectories indicate a potential violation of the parallel trends assumption.
- **WHY IT BREAKS:** Non-parallel pre-intervention trends directly violate the canonical DiD identifying assumption, biasing unweighted estimates unless intervention and comparison groups are reweighted to balance pre-intervention outcome trends under entropy-balancing assumptions.
- **PROOF:** arXiv paper 'Reducing bias in difference-in-differences models using entropy balancing' (arXiv:2011.04826v1) verifies via simulation that entropy balancing on pre-intervention outcome trends removes bias when the parallel trends assumption is not directly satisfied. ([source](http://arxiv.org/abs/2011.04826v1))

### `ECON-006` — econometrics_difference_in_differences
- **DON'T:** Do NOT use an entire unmatched, substantially dissimilar control population in a difference-in-differences analysis spanning major historical or regulatory shocks.
- **WHEN (Context/Regime):** Difference-in-differences studies evaluated across historical shocks (such as the 1990 Clean Air Act Amendments) when the overall control group differs considerably from the treated group.
- **WHY IT BREAKS:** Historical events interact differentially with dissimilar baseline groups ('history interacting with group bias'), systematically distorting DiD estimates unless the control group is restricted to a closely matched subset of controls.
- **PROOF:** arXiv paper 'Constructing a More Closely Matched Control Group in a Difference-in-Differences Analysis: Its Effect on History Interacting with Group Bias' (arXiv:2009.06935v1) shows in simulations and an analysis of mountaintop removal mining (MRM) mortality after the 1990 Clean Air Act Amendments that a closely matched control subset reduces history-by-group bias and yields a 95% CI spanning adverse, null, and small beneficial effects. ([source](http://arxiv.org/abs/2009.06935v1))

### `ECON-007` — econometrics_difference_in_differences
- **DON'T:** Do NOT assume canonical difference-in-differences ATT estimates are robust to omitted variable bias without quantifying confounding strength in the treatment assignment mechanism.
- **WHEN (Context/Regime):** Canonical difference-in-differences designs (such as minimum wage effects on teen employment) where unobserved confounders can induce departures from parallel trends.
- **WHY IT BREAKS:** Unobserved confounding violates parallel trends primarily in proportion to how strongly it governs the treatment assignment mechanism (through changes in treated treatment odds, treated-vs-control confounding imbalance, or treatment-odds variance explained among the untreated), directly biasing the ATT estimate.
- **PROOF:** arXiv paper 'Omitted Variable Bias in Difference-in-Differences Designs' (arXiv:2609.19386v1) derives the DiD ATT OVB formula showing bias is governed by treatment-assignment confounding via treated treatment-odds shifts, treated-control confounding imbalance, and untreated treatment-odds variation explained. ([source](http://arxiv.org/abs/2609.19386v1))

### `ECON-008` — econometrics_difference_in_differences
- **DON'T:** Do NOT publish difference-in-differences causal claims without sensitivity statistics for minimum overturning confounding strength and formal bounds anchored to observed covariates or pre-trends.
- **WHEN (Context/Regime):** Reporting empirical difference-in-differences estimates where unobserved confounding in treatment assignment cannot be ruled out.
- **WHY IT BREAKS:** Without sensitivity thresholds specifying the minimum confounding strength required to overturn conclusions and formal bounds calibrated to observed covariates or pre-trends, researchers cannot tell whether an estimated ATT reflects a causal effect or OVB-induced parallel-trends failure.
- **PROOF:** arXiv paper 'Omitted Variable Bias in Difference-in-Differences Designs' (arXiv:2609.19386v1) introduces sensitivity statistics and ML-enabled formal ATT bounds calibrated against observed covariates and pre-trends, demonstrated on minimum wage and teen employment data. ([source](http://arxiv.org/abs/2609.19386v1))

### `ECON-009` — fiscal_macro_accounting
- **DON'T:** DO NOT treat spending on repairs or recovery from physical destruction as a net economic benefit or wealth-creating stimulus.
- **WHEN (Context/Regime):** Evaluating macroeconomic stimulus, GDP accounting, or public-policy claims arguing that vandalism, disasters, or asset destruction benefit the economy by generating repair jobs and spending.
- **WHY IT BREAKS:** Counting visible repair expenditures ("that which is seen") ignores the unseen opportunity cost—the productive goods, services, or investments that would have been purchased had the original asset remained intact ("that which is not seen")—leaving society poorer by the value of the destroyed capital (the broken window / glazier's fallacy).
- **PROOF:** "illustrate why destruction, and the money spent to recover from destruction, is not actually a net benefit to society. The parable seeks to show how opportunity costs, as well as the law of unintended consequences, affect economic activity in ways that are unseen or ignored. The belief that destruction is good for the economy is consequently known as the broken window fallacy or glazier's fallacy." ([source](https://en.wikipedia.org/wiki/Parable_of_the_broken_window))

### `ECON-010` — fiscal_policy
- **DON'T:** DO NOT raise tax rates past an economy's revenue-maximizing elasticity threshold expecting to collect higher tax revenue.
- **WHEN (Context/Regime):** High-taxation regimes operating on the downward-sloping region of the Laffer curve approaching extreme marginal rates.
- **WHY IT BREAKS:** Because taxable income contracts elastically as tax rates rise (yielding zero revenue at 100%), raising rates beyond the interior peak shrinks the taxable base faster than the higher rate collects, causing total government revenue to fall.
- **PROOF:** Laffer curve boundary theorem (0% and 100% tax rates both yield zero revenue, implying an interior maximum governed by taxable income elasticity) and New Palgrave Dictionary of Economics mid-range revenue-maximizing income tax estimates around 70%. ([source](https://en.wikipedia.org/wiki/Laffer_curve))

### `ECON-011` — fractional-reserve-banking
- **DON'T:** DO NOT abolish fractional reserve banking by restricting commercial bank lending strictly to M0 base cash.
- **WHEN (Context/Regime):** Modern credit economies where bank deposit liabilities form ~98% of circulating money (<=2% reserve ratios) and private contracts carry fixed nominal debt obligations.
- **WHY IT BREAKS:** Because deposit money created by bank lending is the de facto medium of exchange while existing nominal debt payments do not scale down with the money supply, restricting lending to M0 instantly slashes circulating money by ~98% and credit by a third or more, making non-bank debts unpayable and igniting cascading corporate defaults.
- **PROOF:** Reserve requirements are now down to 2% or less in most countries. So taken literally, the question is what happens to an economy when its money supply is reduced by 98%, and at the same time total lending shrinks by whatever proportion bank lending is of total lending in the economy (typically 1/3 or more). In the short run, congratulations, you no longer have an economy. Nobody can pay their non-bank debts any more, because there isn´t enough money to pay them with. Bear in mind debt payments do not automatically adjust to changes in the money supply. That triggers a debt cascade causing wide-spread company failure. ([source](https://economics.stackexchange.com/a/450))

### `ECON-012` — international_macro
- **DON'T:** DO NOT attempt to maintain a fixed foreign exchange rate, free capital movement, and an independent monetary policy at the same time.
- **WHEN (Context/Regime):** Open economies integrated with international financial markets under the uncovered interest rate parity condition.
- **WHY IT BREAKS:** Under uncovered interest rate parity and open capital accounts, setting domestic interest rates independently of the peg anchor induces cross-border arbitrage flows that overwhelm currency reserves or force interest rates back into alignment, causing at least one of the three goals to collapse.
- **PROOF:** Mundell-Fleming Impossible Trinity (1960–1963) and historical macro regimes: pre-1914 (fixed FX + free capital, sacrificed monetary autonomy), 1950–1971 Bretton Woods (fixed FX + monetary autonomy, required capital controls), and post-1970s (free capital + monetary autonomy, abandoned fixed FX). ([source](https://en.wikipedia.org/wiki/Impossible_trinity))

### `ECON-013` — international_monetary_policy
- **DON'T:** DO NOT attempt to simultaneously maintain global reserve currency status for a national currency and eliminate structural trade deficits through national trade policy.
- **WHEN (Context/Regime):** Managing trade and monetary policy for a sovereign state whose currency serves as the world's primary foreign exchange (FX) reserve asset.
- **WHY IT BREAKS:** Other nations must acquire the reserve currency for FX reserves to support international trade; when supplied through trade, the reserve issuer is structurally required to run a persistent trade deficit, creating an irreconcilable conflict between domestic trade-balance goals and global reserve provision.
- **PROOF:** "a country whose currency is the global reserve currency, held by other nations as foreign exchange (FX) reserves to support international trade, must somehow supply the world with its currency in order to fulfill world demand for these FX reserves. This supply function is nominally accomplished by international trade, with the country holding reserve currency status being required to run an inevitable trade deficit... ongoing tension between its national trade policies and its global monetary policy to maintain the U.S. dollar as the current global reserve currency." ([source](https://en.wikipedia.org/wiki/Triffin_dilemma))

### `ECON-014` — international_monetary_policy
- **DON'T:** DO NOT rely exclusively on merchandise trade deficits to supply global FX reserve liquidity instead of using non-trade mechanisms like central bank swap lines or direct transfers when trade drains threaten domestic external balances.
- **WHEN (Context/Regime):** Operating a fiat global reserve currency regime where annual goods trade deficits scale to persistent structural drains (e.g., post-1985 U.S. debtor transition and ~$1 trillion/year goods deficits).
- **WHY IT BREAKS:** Fulfilling global reserve demand solely via the goods trade deficit creates a continuous balance-of-trade drain that permanently shifts the reserve issuer from a creditor to a debtor nation, whereas direct transfers and swap lines supply liquidity without requiring merchandise deficits.
- **PROOF:** "the United States accepted the burden of such an ongoing trade deficit in 1985 with its permanent transformation from a creditor to a debtor nation. The U.S. goods trade deficit is currently on the order of one trillion dollars per year. Such a continuing drain to the United States in its balance of trade leads to ongoing tension... Alternatives to international trade that address this tension include direct transfer of dollars via foreign aid and swap lines." ([source](https://en.wikipedia.org/wiki/Triffin_dilemma))

### `ECON-015` — limits_to_arbitrage_bubbles
- **DON'T:** Do NOT assume rational arbitrageurs will automatically trade against and burst an inflating speculative asset bubble before it crashes.
- **WHEN (Context/Regime):** Markets with heterogeneous agents, noise traders, limits to arbitrage, and uncoordinated rational traders during speculative bubbles.
- **WHY IT BREAKS:** Because rational traders face limits to arbitrage and cannot synchronize corrective shorting, their optimal response is to ride noise-trader momentum ("surf" the bubble), reinforcing rather than extinguishing mispricing until a herding bifurcation triggers a crash.
- **PROOF:** Paper "Market bubbles and crashes" (arXiv:0812.2449v1): synthesizes heterogeneous-agent models showing that limits to arbitrage and synchronization difficulties prevent rational agents from bursting bubbles early and instead incentivize them to anticipate noise traders and surf the bubble. ([source](http://arxiv.org/abs/0812.2449v1))

### `ECON-016` — macroeconomic_modeling
- **DON'T:** DO NOT predict the effects of a macroeconomic policy change solely from relationships observed in historical, highly aggregated data or fixed Keynesian decision rules.
- **WHEN (Context/Regime):** Evaluating or forecasting the impact of a change in government fiscal, monetary, or regulatory policy variables using econometric models estimated under a prior policy regime.
- **WHY IT BREAKS:** Aggregate economic relationships such as the consumption function reflect agents' optimal decision rules under existing rules; when government policy variables shift, those decision rules are not policy-invariant and change endogenously, invalidating predictions extrapolated from historical correlations.
- **PROOF:** "The Lucas critique argues that it is naive to try to predict the effects of a change in economic policy entirely on the basis of relationships observed in historical data, especially highly aggregated historical data. More formally, it states that the decision rules of Keynesian models—such as the consumption function—cannot be considered as structural in the sense of being invariant with respect to changes in government policy variables." ([source](https://en.wikipedia.org/wiki/Lucas_critique))

### `ECON-017` — monetary-measurement
- **DON'T:** DO NOT infer price inflation solely from growth in aggregate token or money stock, nor from price differences across isolated currency zones.
- **WHEN (Context/Regime):** Analyzing closed-loop virtual/reputation economies or positive-sum point systems with fixed administrative prices and separate isolated sub-economies.
- **WHY IT BREAKS:** Inflation measures rising nominal prices over time within a single currency area, not cumulative growth in total wealth/token balances; when unit prices and privilege thresholds remain fixed over time, expanding total stock increases wealth without devaluing purchasing power, and higher prices in separate closed sites reflect distinct economies rather than inflation.
- **PROOF:** these prices (1-point cost of each downvote and privilege thresholds) have never changed. And so, there has never been inflation. What has merely happened is that 'wealth' (the total stock of reputation points) has kept increasing... Each individual SE site is its own individual 'economy' that is sealed off from all other SE sites... What matters is whether 'prices' have changed over time, within each SE site. ([source](https://economics.stackexchange.com/a/27798))

### `ECON-018` — monetary_policy
- **DON'T:** DO NOT charge positive interest on central-bank base-money loans while keeping the monetary base fixed and withholding central-bank net interest profits from fiscal or public circulation.
- **WHEN (Context/Regime):** Sovereign monetary regimes where the central bank is the sole issuer of base money and lends reserves to commercial banks at positive nominal interest.
- **WHY IT BREAKS:** Borrowers cannot collectively repay more base money (principal plus interest) than the central bank created unless net interest earnings exit the central bank without a repayment obligation; retaining those profits creates an insoluble base-money squeeze and growing debt owed to the central bank.
- **PROOF:** Monetary-circuit proof in the post: if the central bank lends $10 (the entire monetary base) at 10% interest ($11 owed) while the government spends $5, remitting the $1 central-bank interest profit to the Treasury cuts required taxes from $5 to $4, leaving $1 net in public hands to repay the $1 interest (as with the Fed's $78B Treasury remittance in 2013). ([source](https://economics.stackexchange.com/a/5470))

### `ECON-019` — monetary_regimes
- **DON'T:** DO NOT legally mandate equal face value (par legal tender) for circulating monies or coins that have different intrinsic or commodity values.
- **WHEN (Context/Regime):** Monetary systems with two or more circulating currencies or metallic coins of unequal intrinsic value forced by law to exchange at the same face value.
- **WHY IT BREAKS:** Because the intrinsic value of the "good" money exceeds its legally fixed face value while the debased "bad" money is overvalued at par, holders hoard, melt, or export the good money and spend only the bad money, driving good money out of circulation.
- **PROOF:** Gresham-Copernicus Law (named by Henry Dunning Macleod in 1857 after Sir Thomas Gresham's Tudor coinage warnings to Queen Elizabeth; defined by Nicolaus Copernicus and observed since Classical Antiquity). ([source](https://en.wikipedia.org/wiki/Gresham%27s_law))

### `ECON-020` — panel_data_causal_inference
- **DON'T:** Do NOT use conventional imputation-based ATT estimators in panel data with interactive fixed effects without explicit confidence-interval allowance for counterfactual approximation bias.
- **WHEN (Context/Regime):** Estimating average treatment effects on the treated (ATT) in panel data models with interactive fixed effects where counterfactual imputation accuracy cannot be verified from observed data alone.
- **WHY IT BREAKS:** Because counterfactual imputation accuracy is not identifiable solely from observed data, neglecting remaining approximation bias in conventional imputation estimators understates uncertainty and causes invalid coverage and misleading causal inference.
- **PROOF:** arXiv paper 'Bias-robust causal inference for panel data' (arXiv:2608.09837v2) demonstrates in simulations and an Election Day Registration application that conventional imputation estimators ignore counterfactual approximation error, producing misleading inference. ([source](http://arxiv.org/abs/2608.09837v2))

### `ECON-021` — panel_data_causal_inference
- **DON'T:** Do NOT report unadjusted bias-aware minimax panel confidence intervals without correcting imputed counterfactuals using weighted untreated residuals when untreated residuals are available.
- **WHEN (Context/Regime):** Constructing bias-aware minimax confidence intervals for panel-data ATT with interactive fixed effects.
- **WHY IT BREAKS:** Omitting the weighted untreated residual correction couples bias protection with suboptimal estimation efficiency, unnecessarily inflating confidence interval widths by ~13% without improving coverage.
- **PROOF:** arXiv paper 'Bias-robust causal inference for panel data' (arXiv:2608.09837v2) shows that correcting imputed counterfactuals with weighted untreated residuals reduces confidence interval length by approximately 13% relative to uncorrected bias-aware inference while preserving empirical coverage. ([source](http://arxiv.org/abs/2608.09837v2))

### `ECON-022` — price-indices
- **DON'T:** DO NOT include residential property purchase prices directly inside a Consumer Price Index (CPI).
- **WHEN (Context/Regime):** Constructing or interpreting a Consumer Price Index designed to compare the cost of current-period consumption bundles across time.
- **WHY IT BREAKS:** Property purchase prices bundle current housing consumption with the capitalized asset value of future housing services; mixing multi-period asset prices into a point-in-time consumption basket corrupts intertemporal comparisons instead of tracking the flow price of shelter (rents and owner-occupied equivalent rents).
- **PROOF:** Real estate prices are not the price of something consumed because they contain the value of current housing consumption but also the capitalized value of future housing consumption. As such, including house prices would make the CPI a mixture of consumption at different times, and therefore unsuitable for comparing the price of consumption bundles at distinct times. Instead, they use a purer measure of the price of housing consumption: rents. ([source](https://economics.stackexchange.com/a/4779))

### `ECON-023` — taxation-and-vat
- **DON'T:** DO NOT structure small-scale service transactions as barter expecting VAT savings when annual turnover falls below the statutory VAT registration threshold.
- **WHEN (Context/Regime):** Service providers operating below their jurisdiction's mandatory VAT registration turnover threshold (e.g., £85,000 in the UK, though unusually low at €1,345 in the Netherlands).
- **WHY IT BREAKS:** Businesses below the statutory threshold are already exempt from registering and charging VAT on monetary sales, so replacing cash payments with direct barter incurs double-coincidence-of-wants search friction and multi-period valuation complexity for zero VAT reduction.
- **PROOF:** most countries with VAT have a significant 'VAT threshold'... In the UK, for example, the threshold is currently £85,000. So an individual could provide services not exceeding that amount in any year and would not have to charge VAT. If two such individuals were to enter into a barter arrangement, there would be no VAT saving. ([source](https://economics.stackexchange.com/a/20484))

## Tier A — Repeated Empirical Failure Modes & Postmortems (28)

### `ECON-024` — capital_taxation
- **DON'T:** DO NOT cut long-term capital gains tax rates expecting to raise net national savings in a fully leveraged economy.
- **WHEN (Context/Regime):** Economies where households and firms are fully leveraged and aggregate borrowing matches or offsets gross saving.
- **WHY IT BREAKS:** Lower tax rates tied to holding duration incentivize holding existing assets longer rather than increasing aggregate net saving, because concurrent borrowing neutralizes gross saving gains.
- **PROOF:** US historical evidence cited in the post: preferential long-term capital gains rates (1921–1986), the 1991 28% cap, and 1997 rate reductions failed to increase net national savings because the US remains fully leveraged, borrowing as much as is saved. ([source](https://economics.stackexchange.com/a/330))

### `ECON-025` — cash-abolition
- **DON'T:** DO NOT abolish physical cash to force negative interest rates (e.g., -20%) on electronic bank deposits.
- **WHEN (Context/Regime):** Monetary authorities eliminating paper cash to prevent hoarding and trap depositors under punitive negative interest rates or total transaction traceability.
- **WHY IT BREAKS:** Physical cash fulfills persistent demands for anonymity, low-friction settlement, and access for unbanked or informal actors; banning cash while taxing deposits drives citizens to invent durable, portable commodity substitute monies (analogous to canned fish, stamps, and cigarettes in US prisons and WWII POW camps).
- **PROOF:** possession of money is forbidden to US convicts. Nevertheless, they have developed internal monetary economies based around canned fish, shelf-stable pastries, as well as cigarettes and stamps. Cigarettes also emerged as money in WWII P.O.W. camps, showing that even the Nazis couldn't keep a monetary economy from forming. ([source](https://economics.stackexchange.com/a/10478))

### `ECON-026` — cash-abolition
- **DON'T:** DO NOT attempt unilateral cash abolition in a country sharing open borders with neighbors that issue physical currency.
- **WHEN (Context/Regime):** Open economies (such as Sweden) seeking to eliminate domestic physical banknotes while bordering neighboring states (such as Norway and Finland) that continue circulating physical cash.
- **WHY IT BREAKS:** Domestic legal prohibitions cannot extinguish cash demand when physical banknotes from neighboring jurisdictions remain geographically accessible across open borders, causing citizens to substitute foreign physical cash for trapped domestic deposits.
- **PROOF:** Sweden in particular has a significant additional obstacle to keeping currency out of their economy. They share boarders with Norway and Finland, each with their own currency. ([source](https://economics.stackexchange.com/a/10478))

### `ECON-027` — economic-warfare
- **DON'T:** DO NOT leave domestic physical currency vulnerable to external counterfeiting during armed conflict or geopolitical rivalry.
- **WHEN (Context/Regime):** Wartime or strategic conflict where a state relies on physical coinage or banknotes whose minting security can be replicated or co-opted by a foreign adversary.
- **WHY IT BREAKS:** An adversary able to mint domestic currency at scale can purchase real supplies directly inside domestic markets while injecting severe monetary inflation, simultaneously provisioning its own forces and eroding the target state's fiscal capacity to raise and pay an army.
- **PROOF:** From 1287 to 1295, the Danish nobleman Stig Andersen Hvide... managed to kidnap expert coin makers and bring them to Hjelm, where they produced counterfeit Danish coins. This allowed Stig and his supporters to buy up all the supplies they wanted in Danish merchant cities. The heavy inflation and the problems it caused for the Danish economy made it difficult for the Danish king to afford assembling an army against Stig. ([source](https://economics.stackexchange.com/a/37854))

### `ECON-028` — fiscal-monetary-circulation
- **DON'T:** DO NOT collect taxes and hoard the revenue inside the treasury while holding the central bank money supply constant.
- **WHEN (Context/Regime):** Any monetary economy where the central bank fixes nominal money supply and the fiscal authority levies transaction or income taxes without spending or transferring the proceeds back into private hands.
- **WHY IT BREAKS:** If tax receipts are removed from circulation rather than recycled via public procurement or transfers, each spending round loses a fixed fraction t of circulating liquidity ((1-t)^n decay), progressively draining the economy of exchange media, eliminating public goods, and forcing agents back into barter.
- **PROOF:** Sure if the government would keep all the money they tax, and if money supply would be kept constant by central bank, then at some point all the money would be eventually siphoned out of the economy and government would get 'all the money', while the economy would be in ruin because people would have to revert to barter and there would be no provision of basic public goods such as police etc. ([source](https://economics.stackexchange.com/a/54520))

### `ECON-029` — fiscal_policy
- **DON'T:** DO NOT assume tax cuts will increase government tax revenue without establishing that current tax rates lie above the economy's revenue-maximizing peak.
- **WHEN (Context/Regime):** Supply-side fiscal policy proposals cutting tax rates in economies where the Laffer curve's shape and taxable-income elasticity are uncertain or unverified.
- **WHY IT BREAKS:** The revenue-maximizing peak cannot be observed directly and differs across economies; cutting rates when an economy actually sits on the upward-sloping side below the peak reduces total tax revenue instead of expanding it.
- **PROOF:** Laffer curve literature and New Palgrave Dictionary of Economics noting that the revenue-maximizing rate cannot be directly observed, varies across global economies, has a disputed curve shape, and has wide-ranging mid-range income tax estimates around 70%. ([source](https://en.wikipedia.org/wiki/Laffer_curve))

### `ECON-030` — fixed-supply-currency
- **DON'T:** DO NOT adopt a fixed-supply currency as the primary money in an economy with positive real GDP growth.
- **WHEN (Context/Regime):** Growing economies using a strictly capped nominal money supply (such as a fixed-coin cryptocurrency) as the unit of account and medium of exchange.
- **WHY IT BREAKS:** Real output growing faster than a fixed nominal money stock produces structural deflation; because money gains purchasing power over time, agents hoard currency rather than spend it, collapsing aggregate demand into recession while preventing downward real-wage adjustment and inflating real debt burdens.
- **PROOF:** unless you expect GDP growth to stop, fixed nominal supply currencies will lead to deflation... In a deflationary environment there is an incentive to put money under your mattress and spend it in a year when it has greater purchasing power. If everbody does this then the lack of demand will lead to a decrease in overall economic activity (i.e. a recession). ([source](https://economics.stackexchange.com/a/168))

### `ECON-031` — hyperinflation
- **DON'T:** DO NOT direct a central bank to purchase hard foreign currency with newly printed domestic paper money at any price to cover sovereign debt or hard-cash external obligations.
- **WHEN (Context/Regime):** Post-war sovereign debt overhangs paired with hard-currency external payment demands (such as reparations).
- **WHY IT BREAKS:** Price-insensitive central-bank purchases of hard currency with paper notes expand the domestic money supply without bound and drive exponential exchange-rate depreciation, wiping out nominal debts, forcing retroactive debt revaluations, and triggering severe internal political instability.
- **PROOF:** Weimar Papiermark hyperinflation (1921–1923): facing 156B marks in WWI debt and 50B marks in reparations, the German central bank began buying hard cash with paper marks at any price in August 1921, collapsing the mark from 320 per USD (mid-1922) to 7,400 (Dec 1922) to 4,210,500,000,000 (Nov 1923) until paper printing was blocked and the mortgage-backed Rentenmark stabilized the currency in 1924. ([source](https://en.wikipedia.org/wiki/Hyperinflation_in_the_Weimar_Republic))

### `ECON-032` — inflation-dynamics
- **DON'T:** DO NOT assume unannounced or secret money printing avoids price inflation once newly created currency enters public circulation.
- **WHEN (Context/Regime):** An economy receiving a large-scale injection of new money distributed to households while physical productive capacity (factories, labor, raw materials) is constrained.
- **WHY IT BREAKS:** Recipients have a positive propensity to spend windfall cash rather than save 100% of it regardless of whether they know aggregate money supply increased; because real output is bounded by physical factories, workers, and raw materials rather than cash balances, higher nominal spending bids up prices of scarce goods.
- **PROOF:** Even if everyone thinks no one else got money. People have a tendency to spend their money to buy goods and services... What you can buy in an economy is not determined by how much cash there is, but by the productive capacity (quality of factories and workers plus availability of raw materials). ([source](https://economics.stackexchange.com/a/49917))

### `ECON-033` — inflation-targeting
- **DON'T:** DO NOT target 0% inflation in labor markets exhibiting downward nominal wage rigidity.
- **WHEN (Context/Regime):** Economic downturns or negative labor-demand shocks where firms and workers resist nominal wage cuts.
- **WHY IT BREAKS:** When equilibrium real wages must fall to preserve employment but nominal wages are downward-rigid, 0% inflation blocks real wage adjustment; firms instead clear labor markets via increased layoffs and job separations.
- **PROOF:** nominal wages seem to be downward rigid... in crises, once presented with the choice of more firings or reduction of wages, most firms/workers decide to not cut wages but rather respond to the slump with increased separations... the central bank can enforce a reduction in real wages through increased inflation rates, and thus preventing separations to some extent. ([source](https://economics.stackexchange.com/a/5862))

### `ECON-034` — inflation-targeting
- **DON'T:** DO NOT target 0% inflation assuming central banks can hold price growth steady without dipping into deflation.
- **WHEN (Context/Regime):** Monetary policy regimes setting point inflation targets under imperfect control and stochastic macroeconomic shocks.
- **WHY IT BREAKS:** Because monetary authorities cannot pin inflation exactly to a point target, targeting 0% leaves no positive buffer against negative demand or velocity shocks, virtually guaranteeing periodic overshoots into deflation and triggering cash-hoarding recessions.
- **PROOF:** it is very hard to hold inflation constant at some target level so attempting to hit zero inflation will almost certainly result in occasional lapses into deflation, with the attendant negative economic consequences. ([source](https://economics.stackexchange.com/a/168))

### `ECON-035` — international_monetary_policy
- **DON'T:** DO NOT anchor the global monetary system on a single country's domestic currency without a widely adopted supranational reserve asset (like Bancor or scaled SDRs) if global savings and investment imbalances must be prevented.
- **WHEN (Context/Regime):** Architecting or operating an international reserve system (e.g., Bretton Woods or the post-1971 dollar reserve regime) across interconnected surplus and deficit economies.
- **WHY IT BREAKS:** Using one nation's domestic currency as the global reserve asset subordinates global liquidity to domestic monetary conditions and forces asymmetric reserve accumulation, generating global savings and investment imbalances that contribute to systemic crises such as 2008.
- **PROOF:** "John Maynard Keynes had anticipated this difficulty and had advocated the use of a global reserve currency called 'Bancor'. Historically, the IMF's SDRs have been the closest thing to the proposed Bancor but they have not been adopted widely enough to replace the dollar as the global reserve currency. During the 2008 financial crisis, the governor of the People's Bank of China named the reserve currency status of the US dollar as a contributing factor to global savings and investment imbalances that led to the crisis." ([source](https://en.wikipedia.org/wiki/Triffin_dilemma))

### `ECON-036` — leverage_and_systemic_fragility
- **DON'T:** Do NOT layer heavy debt or hyper-optimization onto complex, tightly coupled systems.
- **WHEN (Context/Regime):** Managing economies, balance sheets, or institutions exposed to internet-era interdependence and fat-tailed shocks.
- **WHY IT BREAKS:** Debt and over-optimization strip away slack and natural buffers; when an unforecastable fat-tailed shock hits an interdependent system, the absence of slack converts routine variance into crippling, large-scale collapse.
- **PROOF:** Nassim Nicholas Taleb, 'Black Swans, Fragility, and Mistakes' (03-May-2010), warning that rising systemic complexification combined with 'monstrous' debt growth and over-optimization breeds extreme fragility. ([source](https://www.youtube.com/watch?v=J2g0atBzmW0))

### `ECON-037` — monetary-contraction
- **DON'T:** DO NOT allow a severe contraction in the commercial bank deposit (liability) money supply without expecting relative price distortions to break physical supply chains.
- **WHEN (Context/Regime):** Credit-driven production and distribution economies undergoing rapid shrinkage of deposit liabilities (e.g., 20%+ contraction as in the US 1930–1933).
- **WHY IT BREAKS:** Rapid deposit-money contraction hits goods and input prices unevenly across sectors, mispricing output relative to logistics inputs; farm-gate food prices can fall below the cost of fuel needed to transport crops to market, halting physical distribution.
- **PROOF:** The accompanying impact on all prices causes massive disruption in the supply chain, because everything in the economy is now completely mis-priced relative to everything else. A 20% reduction in the liability money supply in the US in 1930-33 for example caused the price of food bought from farmers in some parts of the USA to be less than the cost of the fuel required to get [it to market]. ([source](https://economics.stackexchange.com/a/450))

### `ECON-038` — monetary-policy
- **DON'T:** DO NOT hold baseline inflation near 0% if recession policy relies on cutting interest rates to discourage cash hoarding.
- **WHEN (Context/Regime):** Central bank rate-setting entering a recession where real interest rates must turn negative or fall sharply to stimulate spending.
- **WHY IT BREAKS:** Because nominal interest rates face a lower bound near zero, starting from 0% inflation eliminates the central bank's headroom to push real interest rates negative via nominal rate cuts, leaving households and firms unpenalized for hoarding cash during slumps.
- **PROOF:** In recessions, you want to be able to decrease nominal interest rates in order to punish households and firms for 'holding cash' and incentivize them to spend it instead. ([source](https://economics.stackexchange.com/a/5862))

### `ECON-039` — pigovian-taxation
- **DON'T:** DO NOT enact visible Pigovian taxes (such as carbon or fuel levies) assuming theoretical zero deadweight loss or promised revenue-neutral rebates will prevent political rejection.
- **WHEN (Context/Regime):** Democratic jurisdictions introducing direct carbon or oil taxes intended to internalize externalities alongside promises of revenue-neutral household rebates or offsetting tax cuts.
- **WHY IT BREAKS:** Taxpayers experience immediate, salient cost increases on energy and inputs while distrusting government commitments to return the proceeds revenue-neutrally, mobilizing concentrated affected groups and voters into street protests (e.g., French Yellow Jackets, Dutch farmers) or ballot-box rejections.
- **PROOF:** In France you get yellow jacket protests in Netherlands farmers protests, in Washington voters refused carbon taxes in referendum last year... People of any political affiliations generally don’t like taxes when they are taxes on them as well. I suppose many people also are skeptical the government will make it revenue neutral later by lets say sending check to all people so their income stays th[e same]. ([source](https://economics.stackexchange.com/a/33268))

### `ECON-040` — public_infrastructure
- **DON'T:** DO NOT build large-scale public irrigation schemes evaluated solely on agricultural water delivery without controlling for waterborne disease vector expansion.
- **WHEN (Context/Regime):** Planning and deploying agricultural irrigation infrastructure in regions susceptible to waterborne parasitic or infectious diseases.
- **WHY IT BREAKS:** Expanding standing and slow-moving surface water for crops simultaneously creates breeding and transmission habitats for aquatic vectors and pathogens, producing an unexpected public-health drawback (rising prevalence of diseases such as schistosomiasis) alongside crop benefits.
- **PROOF:** "Unexpected drawback: an unexpected detrimental effect, occurring in addition to the desired one. For example, while irrigation schemes may provide farmers with water for agriculture, they may also lead to a rise in the prevalence of waterborne diseases such as schistosomiasis." ([source](https://en.wikipedia.org/wiki/Unintended_consequences))

### `ECON-041` — public_infrastructure
- **DON'T:** DO NOT optimize irrigation and water-allocation projects for short-term crop yields without modeling cumulative soil salination and freshwater depletion limits.
- **WHEN (Context/Regime):** Designing multi-year agricultural water projects intended to raise long-run regional food output.
- **WHY IT BREAKS:** Short-term water expansion boosts immediate harvests while progressively concentrating salts in soil and exhausting finite freshwater reserves, generating a perverse result that collapses long-term agricultural yields below baseline.
- **PROOF:** "Perverse result: an effect contrary to what was originally intended. For example, while irrigation schemes intended to increase yields may improve water availability and increase agricultural yields in the short term, they might also lead to soil salination and the depletion of freshwater resources, decreasing yields in the long term." ([source](https://en.wikipedia.org/wiki/Unintended_consequences))

### `ECON-042` — regulatory_policy
- **DON'T:** DO NOT enact or evaluate moral, public-interest market restrictions without auditing for covert "bootlegger" suppliers profiting from the suppression of legal competition.
- **WHEN (Context/Regime):** Regulatory politics surrounding restricted goods, operating hours, or licensing where both public-interest advocates and illicit or protected competitors are active.
- **WHY IT BREAKS:** Public-interest advocates ("Baptists") supply moral legitimacy that lowers politicians' cost of granting favors, while rent-seeking restricted or illegal suppliers ("Bootleggers") quietly lobby for the rules because curtailing legal supply expands their monopoly or illicit profits.
- **PROOF:** Bruce Yandle's analysis of 20th-century US Sunday alcohol closing laws, supported publicly by evangelical Baptists on moral grounds and quietly by illegal bootleggers behind closed doors. ([source](https://en.wikipedia.org/wiki/Bootleggers_and_Baptists))

### `ECON-043` — regulatory_policy
- **DON'T:** DO NOT establish regulatory authorities or public programs where most or all benefits accrue to a single small interest while costs are dispersed across a large population (all taxpayers) without structural anti-capture safeguards.
- **WHEN (Context/Regime):** Designing sector-specific regulation, licensing, or subsidy programs governing concentrated industries, professions, or localities funded or borne by dispersed taxpayers.
- **WHY IT BREAKS:** Concentrated beneficiaries capture disproportionate returns from lobbying and co-opting the regulator or policymaker (rent-seeking), while the diffused public lacks equivalent per-capita incentive to monitor, causing the authority to serve the minor constituency over the public interest and generating a net societal loss.
- **PROOF:** "When regulatory capture occurs, a special interest is prioritized over the general interests of the public, leading to a net loss for society... client politics 'occurs when most or all of the benefits of a program go to some single, reasonably small interest (e.g., industry, profession, or locality) but most or all of the costs will be borne by a large number of people (for example, all taxpayers)'." ([source](https://en.wikipedia.org/wiki/Regulatory_capture))

### `ECON-044` — resource_and_environmental_policy
- **DON'T:** DO NOT rely on technological improvements in resource-use efficiency to reduce aggregate consumption of a resource when demand is price-elastic.
- **WHEN (Context/Regime):** Production or energy sectors where resource demand is sufficiently price-elastic and efficiency gains raise real incomes and growth.
- **WHY IT BREAKS:** Greater efficiency reduces the resource required per unit of output, lowering the effective cost of using the resource and boosting real incomes and economic growth; under elastic demand, the resulting expansion in quantity demanded outweighs per-unit savings and increases total consumption.
- **PROOF:** William Stanley Jevons's 1865 finding that steam-engine technological improvements increasing coal-use efficiency led to rising total coal consumption across British industries rather than a decline. ([source](https://en.wikipedia.org/wiki/Jevons_paradox))

### `ECON-045` — resource_and_environmental_policy
- **DON'T:** DO NOT pursue sustainability solely through resource-efficiency policies without pairing them with cost-raising conservation instruments (such as green taxes or cap-and-trade) when true social cost exceeds market price.
- **WHEN (Context/Regime):** Commodities or fuels whose market price omits external costs (true cost exceeds market price).
- **WHY IT BREAKS:** Without policy instruments that keep the effective cost of use flat or higher, efficiency gains further cheapen usage and trigger a demand rebound that accelerates overall resource depletion.
- **PROOF:** Environmental economics analysis of the Jevons rebound effect warning that efficiency gains are self-defeating for sustainability where true commodity cost exceeds market price unless paired with cap-and-trade or green taxes. ([source](https://en.wikipedia.org/wiki/Jevons_paradox))

### `ECON-046` — seigniorage-and-taxation
- **DON'T:** DO NOT abolish all taxes and attempt to fund government spending or UBI purely through newly printed fiat money.
- **WHEN (Context/Regime):** Any fiat monetary regime attempting zero-tax seigniorage financing of ongoing state operations or transfer programs.
- **WHY IT BREAKS:** Eliminating taxes removes the primary statutory demand anchor for fiat currency while turning money creation into a tax levied exclusively on holding cash (leaving gold, land, and barter commodities like cigarettes untaxed); rational agents immediately dump cash for real goods, collapsing currency demand into hyperinflation and black-market barter.
- **PROOF:** Historically speaking, governments that try to fund their operations primarily via the printing press experience not just inflation but hyper-inflation... without taxes nobody has any reason to want the government's currency. You can try to force people to use it, but that just encourages black marketeering... a policy of funding the government by printing money is equivalent to funding the government entirely with taxes on holding currency... people have an incentive to avoid holding onto money at all costs. ([source](https://economics.stackexchange.com/a/39488))

### `ECON-047` — sovereign deficits & fiscal forecasting
- **DON'T:** Do NOT trust government fiscal plans that treat current borrowing as temporary based on zero-error-rate projections of future growth and tax revenues.
- **WHEN (Context/Regime):** Evaluating sovereign deficit spending or public debt sustainability justified by projected future economic growth.
- **WHY IT BREAKS:** Governments never intend permanent deficits, yet projecting revenue without an error rate repeatedly makes borrowing look self-correcting, locking in multi-decade structural deficits that eventually force inflationary bailouts.
- **PROOF:** Nassim Nicholas Taleb, EconTalk '03-May-2010 Taleb on Black Swans, Fragility, and Mistakes (Part 2)'—cites the French government's 39 consecutive years of deficits despite never intending a permanent deficit, noting states eventually bail out deficits via inflation. ([source](https://www.youtube.com/watch?v=J2g0atBzmW0))

### `ECON-048` — systemic_risk_and_forecasting
- **DON'T:** Do NOT apply Central Limit Theorem or thin-tailed statistical models to forecast outcomes in internet-connected, interdependent systems.
- **WHEN (Context/Regime):** Modeling demand, market moves, or societal outcomes in networked environments where agents observe and imitate each other across regions.
- **WHY IT BREAKS:** Interdependence ('complexification') violates the statistical independence assumption required for the Central Limit Theorem, converting distributions from thin-tailed to fat-tailed and prone to extreme events that standard models cannot predict.
- **PROOF:** Nassim Nicholas Taleb, 'Black Swans, Fragility, and Mistakes' (03-May-2010), citing how cross-border correlated behavior (e.g., movie buyers in New York reacting to buyers in Spain) breaks independence and produces unforecastable fat tails ('Black Swans' / 'Grey Swans'). ([source](https://www.youtube.com/watch?v=J2g0atBzmW0))

### `ECON-049` — trade_and_exchange_rates
- **DON'T:** DO NOT allow large foreign-currency inflows from a booming natural-resource sector, foreign aid surge, or FDI wave to appreciate the domestic currency unchecked if you intend to preserve non-boom tradable sectors.
- **WHEN (Context/Regime):** Open economies experiencing a rapid natural-resource export boom or a sudden large inflow of foreign currency from aid or foreign direct investment.
- **WHY IT BREAKS:** Surging foreign-currency inflows strengthen the domestic exchange rate against foreign currencies, simultaneously raising the foreign-currency price of non-boom exports (manufacturing, agriculture) and cheapening competing imports, eroding competitiveness and contracting traditional tradable industries.
- **PROOF:** Corden & Neary (1982) Dutch disease model and the historical contraction of the Dutch manufacturing sector following the 1959 Groningen gas field discovery (coined by The Economist, 1977). ([source](https://en.wikipedia.org/wiki/Dutch_disease))

### `ECON-050` — trade_policy
- **DON'T:** DO NOT raise sweeping protective tariffs across broad import categories during an economic downturn to shield domestic manufacturing and employment.
- **WHEN (Context/Regime):** Formulating trade policy during a macroeconomic contraction or depression (e.g., the Smoot–Hawley Tariff Act raising duties on over 20,000 goods in June 1930).
- **WHY IT BREAKS:** Unilateral import barriers provoke trading partners to impose retaliatory tariffs of their own, causing domestic exports and total global trade to collapse and deepening the domestic downturn rather than protecting jobs.
- **PROOF:** "raised tariffs on over 20,000 imported goods in an effort to shield American industries from foreign competition during the onset of the Great Depression, which had started in October 1929... Intended to bolster domestic employment and manufacturing, the tariffs instead deepened the Depression because the U.S.'s trading partners retaliated with tariffs of their own, leading to U.S. exports and global trade plummeting." ([source](https://en.wikipedia.org/wiki/Smoot%E2%80%93Hawley_Tariff_Act))

### `ECON-051` — trade_policy
- **DON'T:** DO NOT override consensus warnings from senior economists on protectionist trade legislation to yield to partisan coalitions and domestic industry pressure.
- **WHEN (Context/Regime):** Executive sign-off on broad tariff bills when domestic business leaders and political factions demand shielding from foreign competition during economic stress.
- **WHY IT BREAKS:** Yielding to concentrated industry and party pressure ignores general-equilibrium retaliation dynamics identified by economists, locking in trade collapse and requiring subsequent reciprocal liberalization (such as the 1934 Reciprocal Trade Agreements Act) to reverse the damage.
- **PROOF:** "Hoover signed the bill against the advice of many senior economists, yielding to pressure from his party and business leaders... Economists and historians widely regard the act as a policy misstep... It was followed by more liberal trade agreements, such as the Reciprocal Trade Agreements Act of 1934." ([source](https://en.wikipedia.org/wiki/Smoot%E2%80%93Hawley_Tariff_Act))

## Tier B — Behavioral, Cognitive & Social Failure Mechanics (4)

### `ECON-052` — agency_costs_and_incentive_bias
- **DON'T:** Do not rely on professional ethics or goodwill in fee-for-service or percentage-of-cost payment models without mechanical controls that make misbehavior difficult.
- **WHEN (Context/Regime):** Structuring compensation for trusted advisors, contractors, or retail employees who control billable volume, cost bases, or uncounted cash flows.
- **WHY IT BREAKS:** Incentive-caused bias subconsciously rationalizes self-serving waste, unnecessary procedures, or theft even among otherwise respectable people unless independent mechanical audit controls (like cash registers) constrain behavior.
- **PROOF:** Charlie Munger speech "The Psychology of Human Misjudgement": Munger describes a technically skilled Lincoln, Nebraska surgeon who sent "bushel baskets full of normal gallbladders" to pathology for years due to incentive-caused bias, percentage-of-cost system abuses, and Patterson turning an unprofitable store profitable immediately after installing cash registers. ([source](https://www.youtube.com/watch?v=pqzcCfUglws))

### `ECON-053` — behavioral_public_policy
- **DON'T:** DO NOT assume fixed driver spacing and braking margins when calculating net collision reductions from vehicle safety hardware such as anti-lock braking systems (ABS).
- **WHEN (Context/Regime):** Forecasting safety outcomes of automotive safety mandates or engineering interventions that lower drivers' perceived crash risk.
- **WHY IT BREAKS:** Motorists compensate for feeling better protected by reducing safety margins—such as driving closer to the vehicle ahead with ABS—which erodes the engineering intervention's expected safety benefit or can increase net risk.
- **PROOF:** "people typically adjust their behavior in response to perceived levels of risk, becoming more careful where they sense greater risk and less careful if they feel more protected. This effect is usually small in comparison to the fundamental benefits of safety interventions, but it can reduce the overall benefits or even result in increased risks. For example, it has been observed that motorists drove closer to the vehicle in front when their vehicles were fitted with anti-lock brakes." ([source](https://en.wikipedia.org/wiki/Risk_compensation))

### `ECON-054` — behavioral_public_policy
- **DON'T:** DO NOT deploy public-health barrier distribution programs (such as condom distribution for HIV prevention) while assuming baseline sexual risk-taking behavior remains invariant.
- **WHEN (Context/Regime):** Designing and evaluating infectious-disease prevention campaigns centered on distributing protective barriers to curb HIV prevalence.
- **WHY IT BREAKS:** Perceived protection from barrier availability can trigger behavioral disinhibition, leading participants to engage in riskier sexual behavior both with and without condoms and preventing the program from reversing population HIV prevalence.
- **PROOF:** "There is also evidence that the risk compensation phenomenon could explain the failure of condom distribution programs to reverse HIV prevalence and that condoms may foster disinhibition, with people engaging in risky sex both with and without condoms." ([source](https://en.wikipedia.org/wiki/Risk_compensation))

### `ECON-055` — behavioral_public_policy
- **DON'T:** DO NOT engineer urban streets to maximize drivers' perceived safety and certainty if the policy objective is slowing traffic and reducing crash injury severity.
- **WHEN (Context/Regime):** Designing mixed-use urban streetscapes and traffic-calming policy interventions.
- **WHY IT BREAKS:** Lowering perceived risk and uncertainty prompts motorists to compensate with higher speeds and lower vigilance, whereas deliberately raising perceived risk and uncertainty via shared-space design forces slower driving and reduces both injury frequency and severity.
- **PROOF:** "By contrast, shared space is an urban street design method which consciously aims to increase the level of perceived risk and uncertainty, with the intention of slowing traffic and reducing the number and seriousness of injuries." ([source](https://en.wikipedia.org/wiki/Risk_compensation))
