# Macroeconomics & Public Policy (`104` distilled walls · `21` Diamond S3)

> Price controls, hyperinflation, Dutch disease, Jevons/Peltzman & Lucas critique  
> Pillar: [Strategy, Game Theory & Institutions](README.md) · [Root](../../README.md)

## Tier S — Hard Laws, Proofs, Filings, Recalls, Exploits & Precedents (40)

### `ECON-018` — monetary_policy (`DIAMOND-S3` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT charge positive interest on central-bank base-money loans while keeping the monetary base fixed and withholding central-bank net interest profits from fiscal or public circulation.
- **WHEN:** Sovereign monetary regimes where the central bank is the sole issuer of base money and lends reserves to commercial banks at positive nominal interest.
- **WHY:** Borrowers cannot collectively repay more base money (principal plus interest) than the central bank created unless net interest earnings exit the central bank without a repayment obligation; retaining those profits creates an insoluble base-money squeeze and growing debt owed to the central bank.
- **PROOF:** Monetary-circuit proof in the post: if the central bank lends $10 (the entire monetary base) at 10% interest ($11 owed) while the government spends $5, remitting the $1 central-bank interest profit to the Treasury cuts required taxes from $5 to $4, leaving $1 net in public hands to repay the $1 interest (as with the Fed's $78B Treasury remittance in 2013). ([source](https://economics.stackexchange.com/a/5470))

### `ECON-056` — social_choice_universal_domain (`DIAMOND-S3` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER replace Universal Domain with a single free-triple domain condition when proving Arrow-style impossibility theorems.
- **WHEN:** When defining the admissible preference-profile domain D for a social welfare function S: D -> R over |A| >= 3 alternatives.
- **WHY:** Requiring only that one triple of alternatives exhibits all conceivable individual preference orderings leaves enough structure for non-dictatorial, complete, transitive social welfare functions to exist alongside Arrow's other four axioms.
- **PROOF:** Blau (1957), 'The Existence of Social Welfare Functions', Econometrica Vol. 25, No. 2, pp. 302-313, refuting the 1951 first edition of Arrow's Social Choice and Individual Values (corrected to Universal Domain in the 1963 second edition). ([source](https://economics.stackexchange.com/questions/5305/seminal-papers-that-later-were-proven-to-contain-errors))

### `ECON-088` — rent_control_takings_remedies (`DIAMOND-S3` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT rely on inverse condemnation damages suits against a municipality to recover losses from confiscatory past rent-control ceilings where future rent adjustments are available.
- **WHEN:** When challenging California municipal rent-control ceilings that were previously set so low as to be confiscatory.
- **WHY:** Under the Kavanau rule reaffirmed in Galland v. City of Clovis, an administrative upward adjustment of future rents (a Kavanau adjustment) is generally sufficient to compensate landlords for prior confiscatory rent ceilings, thereby precluding a judicial claim for inverse condemnation damages.
- **PROOF:** Galland v. City of Clovis, 24 Cal. 4th 1003, 16 P.3d 130 (Cal. 2001), applying Kavanau v. Santa Monica Rent Control Bd., 16 Cal. 4th 761 (1997) ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `ECON-090` — bank_holding_cross_guarantee_liability (`DIAMOND-S3` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT assume transferring commercial banking assets to a sister bank insulates a commonly owned depository institution from sister-bank failure assessments under 12 U.S.C. § 1815(e) while it remains FDIC-insured.
- **WHEN:** When a bank holding company owns multiple FDIC-insured institutions and shifts commercial banking assets and liabilities out of one subsidiary, leaving it operating only trust services while retaining FDIC insurance.
- **WHY:** Under the Federal Deposit Insurance Act's cross-guarantee provision (12 U.S.C. § 1815(e)), the FDIC can validly assess the surviving commonly owned institution for the full amount of losses caused by its sister bank's failure—even after commercial banking operations ceased—and that assessment is not an unconstitutional Fifth Amendment taking.
- **PROOF:** Meriden Trust and Safe Deposit Co. v. FDIC, 62 F.3d 449 (2d Cir. 1995) ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `ECON-119` — central_bank_nbfi_backstops (`DIAMOND-S3` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER deploy central-bank repo loans directly to leveraged funds trapped in a deleveraging spiral instead of lending to unleveraged parent sponsors or buying assets outright
- **WHEN:** Designing central-bank financial stability liquidity facilities for leveraged non-bank financial intermediaries (NBFIs)
- **WHY:** When forced selling is driven by contractual leverage limits and collapsing net worth rather than simple illiquidity, extending collateralized repo loans to the leveraged fund leaves its leverage ratio unchanged and fails to halt asset liquidation. Only equity injections (financed via conditional lending to parent investors) or temporary outright asset purchases break the deleveraging feedback loop.
- **PROOF:** Bandera & Stevens (Bank of England Staff Working Paper 1,070 / Bank Underground, Dec 2024) replicate the 2022 UK LDI crisis in a DSGE model and prove central-bank repo loans to LDI funds fail because they merely swap one form of debt leverage for another, whereas lending 0.23% of GDP to pension schemes conditioned on injecting equity into LDI funds matches the stabilizing effect of 0.9% of GDP in outright gilt purchases. ([source](https://bankunderground.co.uk/2024/12/05/stable-gilts-and-stable-prices-assessing-the-bank-of-englands-response-to-the-ldi-crisis/))

### `ECON-123` — ccp_default_waterfall_design (`DIAMOND-S3` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER shift a CCP's fixed pool of prefunded waterfall resources toward Initial Margin at the expense of its mutualized Guarantee Fund assuming equal tail-shock protection
- **WHEN:** Calibrating the allocation between Initial Margin (IM), Guarantee Fund (GF), and CCP capital in a clearinghouse waterfall
- **WHY:** Initial Margin is strictly defaulter-pays and legally ring-fenced per member, meaning surviving members' excess IM cannot absorb another member's overrun, whereas Guarantee Fund contributions are mutualized across any default. Overweighting IM within a fixed total resource budget starves the CCP of cross-subsidizing buffers and causes earlier waterfall failure under concentrated member defaults.
- **PROOF:** Paddrik & Zhang (US Treasury OFR Working Paper 20-04, June 2020), analyzing PFMI filings across 60 global CCPs and US DTCC CDS positions under the 2015 CCAR Severely Adverse Scenario, prove that CCPs with higher IM-to-mutualized-funds ratios (North America averaging 85.2% IM / 13.5% GF / 1.3% CCP capital vs Europe 74.0% / 25.3% / 0.7% and Asia 69.2% / 18.7% / 12.2%) breach their default frontier at smaller shocks. ([source](https://www.financialresearch.gov/working-papers/files/OFRwp-20-04_central-counterparty-default-waterfalls-and-systemic-loss.pdf))

### `ECON-125` — ccp_recovery_mechanisms (`DIAMOND-S3` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER assume Variation Margin Gains Haircutting (VMGH) protects surviving clearing members better than direct cash assessments or Initial Margin Haircutting (IMH) simply because VMGH avoids upfront member cash calls
- **WHEN:** Designing CCP end-of-waterfall loss-allocation rules and modeling equilibrium spillovers across clearing members and bilateral markets
- **WHY:** Although VMGH extends CCP survival under extreme shortfalls beyond finite assessment caps, haircutting outgoing VM gains starves liquidity-constrained winning firms of cash needed to honor external bilateral and client obligations. Those secondary defaults cascade back across the payment network onto clearing members—inflicting greater equilibrium losses on members than if they had funded direct assessments or IMH.
- **PROOF:** Paddrik & Zhang (OFR WP 20-04, June 2020, Appendix D, Fig. D.2 & Table D.1) compute network equilibria at α = 1.35× CCAR shock (Assessments cap at α=1.36, IMH at α=1.87): VMGH generates $4.9B total systemic loss vs $4.2B under Assessments/IMH, and clearing members themselves suffer higher absolute losses ($3.2B under VMGH vs $3.1B under Assessments and $3.0B under IMH). ([source](https://www.financialresearch.gov/working-papers/files/OFRwp-20-04_central-counterparty-default-waterfalls-and-systemic-loss.pdf))

### `ECON-014` — international_monetary_policy (`DIAMOND-S3` · `SPEC` · `ENCYC`)
- **DON'T:** DO NOT rely exclusively on merchandise trade deficits to supply global FX reserve liquidity instead of using non-trade mechanisms like central bank swap lines or direct transfers when trade drains threaten domestic external balances.
- **WHEN:** Operating a fiat global reserve currency regime where annual goods trade deficits scale to persistent structural drains (e.g., post-1985 U.S. debtor transition and ~$1 trillion/year goods deficits).
- **WHY:** Fulfilling global reserve demand solely via the goods trade deficit creates a continuous balance-of-trade drain that permanently shifts the reserve issuer from a creditor to a debtor nation, whereas direct transfers and swap lines supply liquidity without requiring merchandise deficits.
- **PROOF:** "the United States accepted the burden of such an ongoing trade deficit in 1985 with its permanent transformation from a creditor to a debtor nation. The U.S. goods trade deficit is currently on the order of one trillion dollars per year. Such a continuing drain to the United States in its balance of trade leads to ongoing tension... Alternatives to international trade that address this tension include direct transfer of dollars via foreign aid and swap lines." ([source](https://en.wikipedia.org/wiki/Triffin_dilemma))

### `ECON-001` — capital_taxation (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT tax nominal capital gains without indexing the cost basis for inflation.
- **WHEN:** Long-term capital investments held across multi-year periods of positive inflation (e.g., 3.5% annually over 20 years).
- **WHY:** Inflation raises nominal asset prices even when real purchasing power is unchanged, so taxing the nominal gain confiscates real principal and forces negative real after-tax returns on zero real economic gain.
- **PROOF:** StackExchange numerical proof: $100 income taxed at 20% yields $80 invested; at 3.5% annual inflation over 20 years it doubles nominally to $160 (equal to $80 in real purchasing power), so a 20% tax on the $80 nominal gain ($16) leaves $72 in real spending power—an $8 real loss requiring returns of 125% of inflation just to break even. ([source](https://economics.stackexchange.com/a/330))

### `ECON-003` — econometrics_ai_governance (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** Do NOT allow an AI workflow to execute a named causal identification strategy without first enforcing an explicit method-data contract and data audit.
- **WHEN:** Running AI-assisted causal analysis where identification strategies can be named and executed faster than human analysts can audit them.
- **WHY:** Collapsing the barrier between naming an identification method and executing it induces method-data mismatch, where AI bypasses execution-time expertise and applies identification machinery to data that violate its prerequisites.
- **PROOF:** arXiv paper 'Vibe Econometrics and the Analysis Contract' (arXiv:2605.08071v1) defines 'method-data mismatch' in AI-assisted causal analysis and requires a method-data contract and data audit prior to making causal claims. ([source](http://arxiv.org/abs/2605.08071v1))

### `ECON-004` — econometrics_ai_governance (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** Do NOT publish or accept AI-assisted causal inference claims without an ex-ante pre-commitment defining what would count as a disconfirming result.
- **WHEN:** Producing causal claims in AI-assisted ('vibe methodology') workflows that can iterate rapidly across specifications.
- **WHY:** Without prior disconfirmation criteria, rapid AI iteration enables invisible forking across model specifications and identification choices, packaging fragile findings as rigorous causal results.
- **PROOF:** arXiv paper 'Vibe Econometrics and the Analysis Contract' (arXiv:2605.08071v1) formalizes 'invisible forking' across execution and presentation and proposes the Analysis Contract requiring a pre-commitment disconfirmation statement before any causal claim is made. ([source](http://arxiv.org/abs/2605.08071v1))

### `ECON-005` — econometrics_difference_in_differences (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** Do NOT apply unweighted standard difference-in-differences estimation when pre-intervention outcome trends diverge between intervention and comparison groups; reweight on pre-intervention outcome trends instead.
- **WHEN:** Observational difference-in-differences studies where pre-intervention outcome trajectories indicate a potential violation of the parallel trends assumption.
- **WHY:** Non-parallel pre-intervention trends directly violate the canonical DiD identifying assumption, biasing unweighted estimates unless intervention and comparison groups are reweighted to balance pre-intervention outcome trends under entropy-balancing assumptions.
- **PROOF:** arXiv paper 'Reducing bias in difference-in-differences models using entropy balancing' (arXiv:2011.04826v1) verifies via simulation that entropy balancing on pre-intervention outcome trends removes bias when the parallel trends assumption is not directly satisfied. ([source](http://arxiv.org/abs/2011.04826v1))

### `ECON-006` — econometrics_difference_in_differences (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** Do NOT use an entire unmatched, substantially dissimilar control population in a difference-in-differences analysis spanning major historical or regulatory shocks.
- **WHEN:** Difference-in-differences studies evaluated across historical shocks (such as the 1990 Clean Air Act Amendments) when the overall control group differs considerably from the treated group.
- **WHY:** Historical events interact differentially with dissimilar baseline groups ('history interacting with group bias'), systematically distorting DiD estimates unless the control group is restricted to a closely matched subset of controls.
- **PROOF:** arXiv paper 'Constructing a More Closely Matched Control Group in a Difference-in-Differences Analysis: Its Effect on History Interacting with Group Bias' (arXiv:2009.06935v1) shows in simulations and an analysis of mountaintop removal mining (MRM) mortality after the 1990 Clean Air Act Amendments that a closely matched control subset reduces history-by-group bias and yields a 95% CI spanning adverse, null, and small beneficial effects. ([source](http://arxiv.org/abs/2009.06935v1))

### `ECON-007` — econometrics_difference_in_differences (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** Do NOT assume canonical difference-in-differences ATT estimates are robust to omitted variable bias without quantifying confounding strength in the treatment assignment mechanism.
- **WHEN:** Canonical difference-in-differences designs (such as minimum wage effects on teen employment) where unobserved confounders can induce departures from parallel trends.
- **WHY:** Unobserved confounding violates parallel trends primarily in proportion to how strongly it governs the treatment assignment mechanism (through changes in treated treatment odds, treated-vs-control confounding imbalance, or treatment-odds variance explained among the untreated), directly biasing the ATT estimate.
- **PROOF:** arXiv paper 'Omitted Variable Bias in Difference-in-Differences Designs' (arXiv:2609.19386v1) derives the DiD ATT OVB formula showing bias is governed by treatment-assignment confounding via treated treatment-odds shifts, treated-control confounding imbalance, and untreated treatment-odds variation explained. ([source](http://arxiv.org/abs/2609.19386v1))

### `ECON-008` — econometrics_difference_in_differences (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** Do NOT publish difference-in-differences causal claims without sensitivity statistics for minimum overturning confounding strength and formal bounds anchored to observed covariates or pre-trends.
- **WHEN:** Reporting empirical difference-in-differences estimates where unobserved confounding in treatment assignment cannot be ruled out.
- **WHY:** Without sensitivity thresholds specifying the minimum confounding strength required to overturn conclusions and formal bounds calibrated to observed covariates or pre-trends, researchers cannot tell whether an estimated ATT reflects a causal effect or OVB-induced parallel-trends failure.
- **PROOF:** arXiv paper 'Omitted Variable Bias in Difference-in-Differences Designs' (arXiv:2609.19386v1) introduces sensitivity statistics and ML-enabled formal ATT bounds calibrated against observed covariates and pre-trends, demonstrated on minimum wage and teen employment data. ([source](http://arxiv.org/abs/2609.19386v1))

### `ECON-011` — fractional-reserve-banking (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT abolish fractional reserve banking by restricting commercial bank lending strictly to M0 base cash.
- **WHEN:** Modern credit economies where bank deposit liabilities form ~98% of circulating money (<=2% reserve ratios) and private contracts carry fixed nominal debt obligations.
- **WHY:** Because deposit money created by bank lending is the de facto medium of exchange while existing nominal debt payments do not scale down with the money supply, restricting lending to M0 instantly slashes circulating money by ~98% and credit by a third or more, making non-bank debts unpayable and igniting cascading corporate defaults.
- **PROOF:** Reserve requirements are now down to 2% or less in most countries. So taken literally, the question is what happens to an economy when its money supply is reduced by 98%, and at the same time total lending shrinks by whatever proportion bank lending is of total lending in the economy (typically 1/3 or more). In the short run, congratulations, you no longer have an economy. Nobody can pay their non-bank debts any more, because there isn´t enough money to pay them with. Bear in mind debt payments do not automatically adjust to changes in the money supply. That triggers a debt cascade causing wide-spread company failure. ([source](https://economics.stackexchange.com/a/450))

### `ECON-015` — limits_to_arbitrage_bubbles (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** Do NOT assume rational arbitrageurs will automatically trade against and burst an inflating speculative asset bubble before it crashes.
- **WHEN:** Markets with heterogeneous agents, noise traders, limits to arbitrage, and uncoordinated rational traders during speculative bubbles.
- **WHY:** Because rational traders face limits to arbitrage and cannot synchronize corrective shorting, their optimal response is to ride noise-trader momentum ("surf" the bubble), reinforcing rather than extinguishing mispricing until a herding bifurcation triggers a crash.
- **PROOF:** Paper "Market bubbles and crashes" (arXiv:0812.2449v1): synthesizes heterogeneous-agent models showing that limits to arbitrage and synchronization difficulties prevent rational agents from bursting bubbles early and instead incentivize them to anticipate noise traders and surf the bubble. ([source](http://arxiv.org/abs/0812.2449v1))

### `ECON-017` — monetary-measurement (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT infer price inflation solely from growth in aggregate token or money stock, nor from price differences across isolated currency zones.
- **WHEN:** Analyzing closed-loop virtual/reputation economies or positive-sum point systems with fixed administrative prices and separate isolated sub-economies.
- **WHY:** Inflation measures rising nominal prices over time within a single currency area, not cumulative growth in total wealth/token balances; when unit prices and privilege thresholds remain fixed over time, expanding total stock increases wealth without devaluing purchasing power, and higher prices in separate closed sites reflect distinct economies rather than inflation.
- **PROOF:** these prices (1-point cost of each downvote and privilege thresholds) have never changed. And so, there has never been inflation. What has merely happened is that 'wealth' (the total stock of reputation points) has kept increasing... Each individual SE site is its own individual 'economy' that is sealed off from all other SE sites... What matters is whether 'prices' have changed over time, within each SE site. ([source](https://economics.stackexchange.com/a/27798))

### `ECON-020` — panel_data_causal_inference (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** Do NOT use conventional imputation-based ATT estimators in panel data with interactive fixed effects without explicit confidence-interval allowance for counterfactual approximation bias.
- **WHEN:** Estimating average treatment effects on the treated (ATT) in panel data models with interactive fixed effects where counterfactual imputation accuracy cannot be verified from observed data alone.
- **WHY:** Because counterfactual imputation accuracy is not identifiable solely from observed data, neglecting remaining approximation bias in conventional imputation estimators understates uncertainty and causes invalid coverage and misleading causal inference.
- **PROOF:** arXiv paper 'Bias-robust causal inference for panel data' (arXiv:2608.09837v2) demonstrates in simulations and an Election Day Registration application that conventional imputation estimators ignore counterfactual approximation error, producing misleading inference. ([source](http://arxiv.org/abs/2608.09837v2))

### `ECON-021` — panel_data_causal_inference (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** Do NOT report unadjusted bias-aware minimax panel confidence intervals without correcting imputed counterfactuals using weighted untreated residuals when untreated residuals are available.
- **WHEN:** Constructing bias-aware minimax confidence intervals for panel-data ATT with interactive fixed effects.
- **WHY:** Omitting the weighted untreated residual correction couples bias protection with suboptimal estimation efficiency, unnecessarily inflating confidence interval widths by ~13% without improving coverage.
- **PROOF:** arXiv paper 'Bias-robust causal inference for panel data' (arXiv:2608.09837v2) shows that correcting imputed counterfactuals with weighted untreated residuals reduces confidence interval length by approximately 13% relative to uncorrected bias-aware inference while preserving empirical coverage. ([source](http://arxiv.org/abs/2608.09837v2))

### `ECON-022` — price-indices (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT include residential property purchase prices directly inside a Consumer Price Index (CPI).
- **WHEN:** Constructing or interpreting a Consumer Price Index designed to compare the cost of current-period consumption bundles across time.
- **WHY:** Property purchase prices bundle current housing consumption with the capitalized asset value of future housing services; mixing multi-period asset prices into a point-in-time consumption basket corrupts intertemporal comparisons instead of tracking the flow price of shelter (rents and owner-occupied equivalent rents).
- **PROOF:** Real estate prices are not the price of something consumed because they contain the value of current housing consumption but also the capitalized value of future housing consumption. As such, including house prices would make the CPI a mixture of consumption at different times, and therefore unsuitable for comparing the price of consumption bundles at distinct times. Instead, they use a purer measure of the price of housing consumption: rents. ([source](https://economics.stackexchange.com/a/4779))

### `ECON-023` — taxation-and-vat (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT structure small-scale service transactions as barter expecting VAT savings when annual turnover falls below the statutory VAT registration threshold.
- **WHEN:** Service providers operating below their jurisdiction's mandatory VAT registration turnover threshold (e.g., £85,000 in the UK, though unusually low at €1,345 in the Netherlands).
- **WHY:** Businesses below the statutory threshold are already exempt from registering and charging VAT on monetary sales, so replacing cash payments with direct barter incurs double-coincidence-of-wants search friction and multi-period valuation complexity for zero VAT reduction.
- **PROOF:** most countries with VAT have a significant 'VAT threshold'... In the UK, for example, the threshold is currently £85,000. So an individual could provide services not exceeding that amount in any year and would not have to charge VAT. If two such individuals were to enter into a barter arrangement, there would be no VAT saving. ([source](https://economics.stackexchange.com/a/20484))

### `ECON-084` — municipal_zoning_licensing (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT assume a valid municipal home-business license or topographic impossibility of rear-yard operation exempts ground-anchored equipment from rear-yard structure bans.
- **WHEN:** When operating a licensed home-based business under zoning ordinances defining "structure" as anything constructed on or attached to the ground.
- **WHY:** Broadly drafted zoning definitions of "structure" encompass concrete-anchored commercial equipment like a 12-by-12-foot satellite antenna, enabling the municipality to enjoin front-yard placement even where it granted a business license and lot topography prevents line-of-sight reception in the rear yard.
- **PROOF:** Gouge v. City of Snellville, 249 Ga. 91, 287 S.E.2d 539 (Ga. 1982) ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `ECON-085` — environmental_mitigation_takings (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER treat mandatory wetland-mitigation land set-asides required as a condition for Clean Water Act Section 404 fill permits as automatically compensable Fifth Amendment takings.
- **WHEN:** When developing large commercial or industrial parcels (e.g., 2,425 acres) where the Army Corps of Engineers requires setting aside mitigation wetlands under 33 U.S.C. § 1344 to offset filled wetlands.
- **WHY:** Under the federal "no net loss of wetlands" permit-conditioning framework, requiring a developer to create and set aside mitigation wetlands (here 220.85 acres) in exchange for Section 404 authorization to impact other wetlands does not constitute a compensable taking of property under the Fifth Amendment.
- **PROOF:** Norman v. United States (Ct. Fed. Cl. post-trial opinion on 220.85-acre Double Diamond Ranch § 404 mitigation wetlands) ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `ECON-087` — incremental_downzoning_takings (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER assume incremental municipal downzoning that effectively eliminates residential buildability on a sub-threshold parcel will automatically compel Fifth Amendment just compensation.
- **WHEN:** When holding sub-threshold parcels (under 10 acres) across multi-decade comprehensive plan revisions that step down allowable density (e.g., from 1 home/acre to 1 unit/10 acres) alongside an administrative beneficial-use determination process.
- **WHY:** As Judge Shepherd's dissent in Ganson Jr. highlights, appellate courts can allow local governments to ratchet down allowable density incrementally over time—effectively eliminating development possibilities on a parcel under 10 acres—without awarding just compensation as a classic physical or regulatory taking.
- **PROOF:** Ganson Jr. v. City of Marathon (Fla. 3d DCA denial of rehearing en banc, Shepherd, J., dissenting on Monroe County 1986 downzoning of <9-acre Beyer island) ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `ECON-089` — rent_stabilization_corporate_tenancy (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT draft or price rent-stabilization statutes assuming primary-residence rules terminate corporate prime tenancies if statutory carve-outs look only to subtenant residency.
- **WHEN:** When a rent-stabilization amendment (such as New York Chapter 940 of the Laws of 1984) grants not-for-profit institutional prime tenants renewal rights conditioned on "affiliated" subtenants' primary residence.
- **WHY:** Shifting the primary-residence requirement from the prime tenant to rotating affiliated subtenants enables an interminable corporate entity—which could never itself be a primary resident—to maintain stabilization coverage and compel renewal leases effectively in perpetuity.
- **PROOF:** Manocherian v. Lenox Hill Hospital (N.Y. App. Div. 1st Dep't Jan. 8, 1993 affirmance & Sullivan, J.P., dissent on N.Y. Laws 1984, ch. 940 covering 6 + 48 NYC units) ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `ECON-091` — rent_control_vacancy_control (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT enforce or assume "vacancy control" rent caps on incoming mobilehome buyers based on general space-rent review language when the ordinance lacks an express vacancy-control clause.
- **WHEN:** When a municipal rent-control initiative (such as Escondido Proposition K) regulates mobilehome space rents without an explicit provision maintaining current-tenant rent caps upon coach sale or transfer.
- **WHY:** Courts will not read implied vacancy control into a rent-review ordinance that omits an express vacancy-control mandate; park owners remain free to negotiate mutually agreeable rents with prospective coach purchasers, and municipal attempts to enforce implied vacancy caps will be enjoined.
- **PROOF:** Thomsen v. City of Escondido, 49 Cal.App.4th 884 (Cal. Ct. App. 1996) ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `ECON-092` — wetland_lot_area_zoning (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT assume a subdivision lot rendered unbuildable by minimum upland-area zoning exclusions (zero wetland or flood-plain overlap) constitutes a per se categorical taking under Lucas.
- **WHEN:** When a municipal zoning by-law (e.g., Bedford § 6.2.1 requiring at least 26,000 sq ft with zero flood-plain or wetland overlay) causes building-permit denial on a non-compliant subdivision lot.
- **WHY:** Even where an upland-only minimum lot-area rule prevents residential construction on a specific 1965 subdivision parcel, the Land Court ruled that the permit denial neither deprives the owner of all economically beneficial use under Lucas nor establishes a taking under the four-factor test of FIC Homes of Blackstone.
- **PROOF:** Zanghi v. Board of Appeals (Mass. App. Ct., upholding Land Court ruling on Bedford zoning by-law § 6.2.1 and Lot 36) ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `ECON-093` — regulatory_takings_investment_expectations (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER base a Fifth Amendment regulatory takings claim on asset value losses caused by a statutory or regulatory restraint that already existed when the asset was purchased.
- **WHEN:** When an investor or operating firm acquires commercial assets with prior knowledge of an existing federal or local regulatory restraint.
- **WHY:** Under Creppel, Concrete Pipe, and Loveladies Harbor, a purchaser with notice of a restraint assumes the risk of economic loss and lacks a reasonable investment-backed expectation because the market already discounted the asset's purchase price for the restraint; takings compensation would confer an unearned windfall.
- **PROOF:** Maritrans Inc. v. United States (Ct. Fed. Cl., Hodges, J., quoting Loveladies Harbor, 28 F.3d 1171, and Creppel, 41 F.3d 627) ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `ECON-094` — personal_property_takings_standing (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT dismiss or discount Fifth Amendment takings exposure merely because the affected assets are personal property rather than real estate or operate in a heavily regulated industry.
- **WHEN:** When evaluating or defending regulatory mandates imposed on movable commercial capital goods (such as maritime tankers) in heavily regulated federal sectors.
- **WHY:** As held in Maritrans Inc. v. United States, neither non-real-property status nor heavy pre-existing federal regulation strips commercial chattels of Fifth Amendment property rights; courts reject categorical exclusions and evaluate takings claims on an ad hoc, fact-specific basis.
- **PROOF:** Maritrans Inc. v. United States (Ct. Fed. Cl., Hodges, J., ruling plaintiffs possess Fifth Amendment property rights in federally regulated tankers) ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `ECON-120` — mmlr_backstop_pricing (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER anchor Market-Maker of Last Resort (MMLR) auction reserve cutoffs solely to a relative spread over market mid-yields in dislocated or illiquid securities
- **WHEN:** Calibrating central-bank emergency asset-purchase auctions to backstop dysfunctional bond markets without distorting price discovery
- **WHY:** In deeply illiquid or concentrated market segments such as long-dated inflation-linked bonds, bid-ask spreads widen and traded quotes disperse so sharply that observed 'market mid-yields' lose informational reliability. Pricing crisis auctions strictly at a relative spread over noisy mid-quotes risks either failing to clear distressed forced sellers or overpaying and subsidizing non-distressed dealers.
- **PROOF:** Alexander et al. (Bank of England Quarterly Bulletin, 2023) document that while a private reserve spread relative to market mid-yields worked for conventional gilts (£12.1B bought), expanding operations to index-linked gilts on Oct 11, 2022 (£7.2B bought) required imposing an additional absolute minimum 'reference yield' floor because wide price dispersion rendered market mid-yields poorly defined. ([source](https://www.bankofengland.co.uk/quarterly-bulletin/2023/2023/financial-stability-buy-sell-tools-a-gilt-market-case-study))

### `ECON-121` — settlement_cycle_mismatch (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER compress securities settlement cycles to T+1 without verifying that cross-border FX funding swaps clear inside multilateral PvP instruction cutoff times
- **WHEN:** Shortening equity or bond clearinghouse settlement cycles to T+1 in markets reliant on cross-border FX funding
- **WHY:** Major multilateral PvP engines such as CLSSettlement are built around T+1/T+2 cycles with strict overnight submission cutoffs and exclude same-day (T+0) FX trades. Shortening securities settlement compresses post-trade confirmation windows across time zones and forces cross-border investors into T+0 FX swaps—inadvertently pushing FX funding out of riskless PvP protection into gross bilateral Herstatt exposure.
- **PROOF:** Drehmann et al. (BIS Quarterly Review, June 2026, 2025 Triennial Survey) find 37% of the $1.4 trillion/day in gross bilateral FX settlement stemmed from trade-type ineligibility—principally same-day (T+0) trades excluded by PvP submission cutoffs (such as 12:00 am CET)—and warn that T+1 securities settlement cycles increase T+0 FX funding swaps, shifting flows back into unprotected Herstatt risk and raising settlement fails ($1.4B/month with non-reporting financial institutions). ([source](https://www.bis.org/publications/qr-202606/uncovering-fx-settlement-risk-new-measures-2025-bis-triennial-survey))

### `ECON-122` — payment_gridlock_dynamics (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER rely on unilateral pay-after-receipt settlement timing controls across correspondent accounts as a systemic substitute for atomic PvP
- **WHEN:** Designing bank FX settlement risk controls for non-PvP currencies or non-member NBFI and corporate counterparties
- **WHY:** Holding outgoing currency legs until incoming counterparty payments reach finality transfers asymmetric principal risk onto the counterparty and creates an uncoordinated waiting game. Under market stress, participants symmetrically delay outgoing transfers to conserve intraday liquidity, converting local credit controls into system-wide payment gridlock.
- **PROOF:** Drehmann et al. (BIS Quarterly Review, June 2026) report that 3% of global daily FX settlement (and 10% of settlement with non-financial customers) relies on dealer bank accounts with timing controls, creating asymmetric exposure for clients and amplifying delayed settlements, liquidity hoarding, and reduced FX trading during stress. ([source](https://www.bis.org/publications/qr-202606/uncovering-fx-settlement-risk-new-measures-2025-bis-triennial-survey))

### `ECON-124` — ccp_default_waterfall_design (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER thin a CCP's mutualized Guarantee Fund to attract higher central clearing volume under the assumption that greater clearing participation monotonically lowers systemic loss
- **WHEN:** Evaluating clearing mandates or competitive CCP collateral concessions between clearing rate and guarantee fund sizing
- **WHY:** While higher central clearing shrinks bilateral counterparty networks during moderate shocks, it concentrates payment obligations onto a single clearing hub. If competition for clearing flow erodes the mutualized guarantee fund, extreme tail shocks exhaust the thinned waterfall and propagate amplified systemic losses through the centralized clearing network.
- **PROOF:** Paddrik & Zhang (OFR WP 20-04, June 2020, Fig. 6 & Fig. 9) show US CDS clearing rose from 31% (Oct 2014) to ~60% while mutualized guarantee fund shares declined; network equilibrium tests show +20% clearing lowers loss only for shocks α < 1.25× CCAR Severely Adverse, whereas for α ≥ 1.25×, 20% lower clearing with a strong guarantee fund yields strictly lower systemic loss than +20% clearing with a weak guarantee fund. ([source](https://www.financialresearch.gov/working-papers/files/OFRwp-20-04_central-counterparty-default-waterfalls-and-systemic-loss.pdf))

### `ECON-127` — ccp_governance_incentives (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER assume a CCP's nominal Skin-in-the-Game (SITG) or bank-user ownership prevents margin under-sizing and tail-risk moral hazard
- **WHEN:** Evaluating CCP capital incentives, exchange-owned vs. bank-owned governance, and new-product risk approvals
- **WHY:** CCP equity slices are tiny relative to mutualized default funds and are typically sized as flat regulatory-capital percentages rather than risk-sensitive buffers, leaving clearing members exposed to 97%+ of tail losses. Meanwhile, user/bank-owned CCPs face collective governance pressure from member-owners to suppress daily margin costs, weakening pre-crisis solvency insulation.
- **PROOF:** Domanski, Gambacorta & Picillo (BIS Quarterly Review, Dec 2015, Box 1, Table A & fn 11) report that capital across the 5 largest swap CCPs equals just 2.6% of total margin plus default funds and is uncorrelated with product risk, while a probit model of EU15/US banks in 2007–09 finds higher crisis solvency deterioration in systems where CCPs were bank-owned. ([source](https://www.bis.org/publications/central-clearing-trends-and-current-issues))

### `ECON-128` — ccp_interconnectedness (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER calibrate CCP concentration IM add-ons solely on single-CCP positions or neglect the reverse-repo market footprint of CCP cash collateral reinvestment
- **WHEN:** Assessing macroprudential CCP systemic risk across overlapping dealer memberships and wholesale money markets
- **WHY:** Large dealers fragment correlated exposures across multiple CCPs, leaving each CCP blind to the aggregate liquidation size of a defaulting common member and under-sizing concentration margins while exposing multiple CCPs to simultaneous default. Concurrently, CCPs reinvesting tens of billions in cash collateral via reverse repos can transmit sudden collateral shifts directly into repo funding rates and market liquidity.
- **PROOF:** Domanski, Gambacorta & Picillo (BIS Quarterly Review, Dec 2015) highlight cross-CCP IM underestimation when global dealers split positions across competing CCPs—causing simultaneous multi-CCP strain on common-member default—and document huge CCP cash-collateral reverse-repo footprints (end-2014 ICE held $40B cash of $68B collateral; LCH.Clearnet Ltd held $30B cash of $76B). ([source](https://www.bis.org/publications/central-clearing-trends-and-current-issues))

### `ECON-129` — procyclical_initial_margin (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER deploy short-window VaR Initial Margin models at CCPs without Anti-Procyclicality (APC) floors and transparent forward margin simulation tools
- **WHEN:** Designing CCP initial margin models and cross-market liquidity stress scenarios for abrupt volatility spikes
- **WHY:** Backward-looking VaR IM models drift down during calm markets and then spike violently on volatility jumps, whereas slower-moving bilateral IM regimes remain flat—creating an abrupt, unpredictable cash drain toward CCPs at the exact moment participants face peak Variation Margin outflows and forcing procyclical asset sales.
- **PROOF:** BCBS-CPMI-IOSCO (Review of Margining Practices, Oct 2021) documents that during March 2020's 'dash for cash', variation margin calls surged sharply above Feb 2020 levels and centrally cleared Initial Margin spiked substantially with wide dispersion across/within asset classes, whereas non-centrally cleared IM stayed relatively stable. ([source](https://www.bis.org/publications/202110-consultation-review-margining-practices))

### `ECON-013` — international_monetary_policy (`SCAR-S2` · `SPEC` · `ENCYC`)
- **DON'T:** DO NOT attempt to simultaneously maintain global reserve currency status for a national currency and eliminate structural trade deficits through national trade policy.
- **WHEN:** Managing trade and monetary policy for a sovereign state whose currency serves as the world's primary foreign exchange (FX) reserve asset.
- **WHY:** Other nations must acquire the reserve currency for FX reserves to support international trade; when supplied through trade, the reserve issuer is structurally required to run a persistent trade deficit, creating an irreconcilable conflict between domestic trade-balance goals and global reserve provision.
- **PROOF:** "a country whose currency is the global reserve currency, held by other nations as foreign exchange (FX) reserves to support international trade, must somehow supply the world with its currency in order to fulfill world demand for these FX reserves. This supply function is nominally accomplished by international trade, with the country holding reserve currency status being required to run an inevitable trade deficit... ongoing tension between its national trade policies and its global monetary policy to maintain the U.S. dollar as the current global reserve currency." ([source](https://en.wikipedia.org/wiki/Triffin_dilemma))

### `ECON-016` — macroeconomic_modeling (`SCAR-S2` · `SPEC` · `ENCYC`)
- **DON'T:** DO NOT predict the effects of a macroeconomic policy change solely from relationships observed in historical, highly aggregated data or fixed Keynesian decision rules.
- **WHEN:** Evaluating or forecasting the impact of a change in government fiscal, monetary, or regulatory policy variables using econometric models estimated under a prior policy regime.
- **WHY:** Aggregate economic relationships such as the consumption function reflect agents' optimal decision rules under existing rules; when government policy variables shift, those decision rules are not policy-invariant and change endogenously, invalidating predictions extrapolated from historical correlations.
- **PROOF:** "The Lucas critique argues that it is naive to try to predict the effects of a change in economic policy entirely on the basis of relationships observed in historical data, especially highly aggregated historical data. More formally, it states that the decision rules of Keynesian models—such as the consumption function—cannot be considered as structural in the sense of being invariant with respect to changes in government policy variables." ([source](https://en.wikipedia.org/wiki/Lucas_critique))

### `ECON-019` — monetary_regimes (`SCAR-S2` · `SPEC` · `ENCYC`)
- **DON'T:** DO NOT legally mandate equal face value (par legal tender) for circulating monies or coins that have different intrinsic or commodity values.
- **WHEN:** Monetary systems with two or more circulating currencies or metallic coins of unequal intrinsic value forced by law to exchange at the same face value.
- **WHY:** Because the intrinsic value of the "good" money exceeds its legally fixed face value while the debased "bad" money is overvalued at par, holders hoard, melt, or export the good money and spend only the bad money, driving good money out of circulation.
- **PROOF:** Gresham-Copernicus Law (named by Henry Dunning Macleod in 1857 after Sir Thomas Gresham's Tudor coinage warnings to Queen Elizabeth; defined by Nicolaus Copernicus and observed since Classical Antiquity). ([source](https://en.wikipedia.org/wiki/Gresham%27s_law))

## Tier A — Empirical Failure Modes & Postmortems (58)

### `ECON-033` — inflation-targeting (`DIAMOND-S3` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT target 0% inflation in labor markets exhibiting downward nominal wage rigidity.
- **WHEN:** Economic downturns or negative labor-demand shocks where firms and workers resist nominal wage cuts.
- **WHY:** When equilibrium real wages must fall to preserve employment but nominal wages are downward-rigid, 0% inflation blocks real wage adjustment; firms instead clear labor markets via increased layoffs and job separations.
- **PROOF:** nominal wages seem to be downward rigid... in crises, once presented with the choice of more firings or reduction of wages, most firms/workers decide to not cut wages but rather respond to the slump with increased separations... the central bank can enforce a reduction in real wages through increased inflation rates, and thus preventing separations to some extent. ([source](https://economics.stackexchange.com/a/5862))

### `ECON-058` — minimum_wage_low_skill_tax_coexistence (`DIAMOND-S3` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER pair a binding pre-tax minimum wage with a positive tax rate on low-skilled labor when participation drives labor supply.
- **WHEN:** When labor supply adjusts primarily along the extensive (participation) margin, regardless of whether minimum-wage job rationing is efficient.
- **WHY:** Co-existence of a binding minimum wage and positive low-skill labor taxation is strictly second-best Pareto inefficient; lowering the pre-tax minimum wage while holding the post-tax wage constant via transfers funded by higher earners achieves a strict Pareto improvement.
- **PROOF:** Lee and Saez (2012), 'Optimal Labor Income Taxation', Handbook of Public Economics, Chapter 7. ([source](https://economics.stackexchange.com/questions/429/what-is-the-economic-purpose-of-increasing-the-minimum-wage))

### `ECON-059` — minimum_wage_rationing_welfare_assumption (`DIAMOND-S3` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT claim a binding minimum wage increases aggregate welfare without verifying that induced unemployment hits lowest-surplus workers first.
- **WHEN:** When modeling occupational labor markets with endogenous wages to justify a minimum-wage price floor on efficiency grounds.
- **WHY:** Theoretical welfare gains from a minimum wage depend strictly on the strong rationing assumption that displaced workers are those with the lowest job surplus; if higher-surplus workers are rationed out of employment instead, the welfare improvement breaks down.
- **PROOF:** Lee and Saez (2012) occupational labor model welfare conditions, Handbook of Public Economics, Chapter 7. ([source](https://economics.stackexchange.com/questions/429/what-is-the-economic-purpose-of-increasing-the-minimum-wage))

### `ECON-068` — nonlinear_nk_determinacy (`DIAMOND-S3` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER rely on local Blanchard-Kahn uniqueness to certify global equilibrium determinacy under passive monetary and positive-feedback fiscal policy.
- **WHEN:** When analyzing a nonlinear New Keynesian model with costly price adjustment under passive monetary policy and an active fiscal rule whose response to government liabilities is positive yet below the steady-state real interest rate.
- **WHY:** Even when local Blanchard-Kahn conditions hold, multiple off-saddle inflation trajectories still satisfy the private sector's transversality condition and converge asymptotically to the central bank's target rate, creating global indeterminacy.
- **PROOF:** "Fiscal Dominance and Global Determinacy" (2026-10-23) proves local Blanchard-Kahn uniqueness fails to rule out multiple off-saddle target-converging inflation paths when the fiscal response to liabilities is positive but below the steady-state real interest rate. ([source](http://arxiv.org/abs/2610.32963v1))

### `ECON-069` — fiscal_dominance_regime_design (`DIAMOND-S3` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT expect global equilibrium determinacy in nonlinear New Keynesian models outside a pure fiscal dominance regime with zero debt feedback.
- **WHEN:** When ruling out self-fulfilling hyperinflations, liquidity traps, and off-saddle inflation paths in nonlinear New Keynesian monetary-fiscal models.
- **WHY:** Active monetary/passive fiscal regimes permit global indeterminacy with liquidity traps and self-fulfilling hyperinflations, and even weak positive fiscal feedback allows off-saddle paths; only primary surpluses set independently of real liabilities force off-saddle paths to violate transversality, no-Ponzi, or feasibility.
- **PROOF:** "Fiscal Dominance and Global Determinacy" (2026-10-23) shows that only pure fiscal dominance with liability-independent primary surpluses pins down a unique initial inflation jump onto the saddle path via the government debt valuation equation. ([source](http://arxiv.org/abs/2610.32963v1))

### `ECON-114` — trade_deficit_currency_devaluation (`DIAMOND-S3` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT suppress interest rates to weaken the domestic currency for "export competitiveness" in an economy running a large net trade deficit.
- **WHEN:** When policymakers attempt to boost domestic manufacturing by keeping rates low to depreciate the exchange rate in an import-dependent economy.
- **WHY:** Unlike major net exporters, a trade-deficit economy buys more foreign goods than it sells; weakening the currency raises the local cost of imported inputs and consumer goods, directly accelerating domestic inflation and stifling local industries.
- **PROOF:** Economics Explained ("How Has Turkey Been Going?"), explaining why Turkey's attempt to emulate China's currency-driven export model backfired because Turkey is a net importer with a large trade deficit. ([source](https://www.youtube.com/watch?v=aEirB081k1A))

### `ECON-035` — international_monetary_policy (`DIAMOND-S3` · `SPEC` · `ENCYC`)
- **DON'T:** DO NOT anchor the global monetary system on a single country's domestic currency without a widely adopted supranational reserve asset (like Bancor or scaled SDRs) if global savings and investment imbalances must be prevented.
- **WHEN:** Architecting or operating an international reserve system (e.g., Bretton Woods or the post-1971 dollar reserve regime) across interconnected surplus and deficit economies.
- **WHY:** Using one nation's domestic currency as the global reserve asset subordinates global liquidity to domestic monetary conditions and forces asymmetric reserve accumulation, generating global savings and investment imbalances that contribute to systemic crises such as 2008.
- **PROOF:** "John Maynard Keynes had anticipated this difficulty and had advocated the use of a global reserve currency called 'Bancor'. Historically, the IMF's SDRs have been the closest thing to the proposed Bancor but they have not been adopted widely enough to replace the dollar as the global reserve currency. During the 2008 financial crisis, the governor of the People's Bank of China named the reserve currency status of the US dollar as a contributing factor to global savings and investment imbalances that led to the crisis." ([source](https://en.wikipedia.org/wiki/Triffin_dilemma))

### `ECON-042` — regulatory_policy (`DIAMOND-S3` · `SPEC` · `ENCYC`)
- **DON'T:** DO NOT enact or evaluate moral, public-interest market restrictions without auditing for covert "bootlegger" suppliers profiting from the suppression of legal competition.
- **WHEN:** Regulatory politics surrounding restricted goods, operating hours, or licensing where both public-interest advocates and illicit or protected competitors are active.
- **WHY:** Public-interest advocates ("Baptists") supply moral legitimacy that lowers politicians' cost of granting favors, while rent-seeking restricted or illegal suppliers ("Bootleggers") quietly lobby for the rules because curtailing legal supply expands their monopoly or illicit profits.
- **PROOF:** Bruce Yandle's analysis of 20th-century US Sunday alcohol closing laws, supported publicly by evangelical Baptists on moral grounds and quietly by illegal bootleggers behind closed doors. ([source](https://en.wikipedia.org/wiki/Bootleggers_and_Baptists))

### `ECON-044` — resource_and_environmental_policy (`DIAMOND-S3` · `SPEC` · `ENCYC`)
- **DON'T:** DO NOT rely on technological improvements in resource-use efficiency to reduce aggregate consumption of a resource when demand is price-elastic.
- **WHEN:** Production or energy sectors where resource demand is sufficiently price-elastic and efficiency gains raise real incomes and growth.
- **WHY:** Greater efficiency reduces the resource required per unit of output, lowering the effective cost of using the resource and boosting real incomes and economic growth; under elastic demand, the resulting expansion in quantity demanded outweighs per-unit savings and increases total consumption.
- **PROOF:** William Stanley Jevons's 1865 finding that steam-engine technological improvements increasing coal-use efficiency led to rising total coal consumption across British industries rather than a decline. ([source](https://en.wikipedia.org/wiki/Jevons_paradox))

### `ECON-049` — trade_and_exchange_rates (`DIAMOND-S3` · `SPEC` · `ENCYC`)
- **DON'T:** DO NOT allow large foreign-currency inflows from a booming natural-resource sector, foreign aid surge, or FDI wave to appreciate the domestic currency unchecked if you intend to preserve non-boom tradable sectors.
- **WHEN:** Open economies experiencing a rapid natural-resource export boom or a sudden large inflow of foreign currency from aid or foreign direct investment.
- **WHY:** Surging foreign-currency inflows strengthen the domestic exchange rate against foreign currencies, simultaneously raising the foreign-currency price of non-boom exports (manufacturing, agriculture) and cheapening competing imports, eroding competitiveness and contracting traditional tradable industries.
- **PROOF:** Corden & Neary (1982) Dutch disease model and the historical contraction of the Dutch manufacturing sector following the 1959 Groningen gas field discovery (coined by The Economist, 1977). ([source](https://en.wikipedia.org/wiki/Dutch_disease))

### `ECON-024` — capital_taxation (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT cut long-term capital gains tax rates expecting to raise net national savings in a fully leveraged economy.
- **WHEN:** Economies where households and firms are fully leveraged and aggregate borrowing matches or offsets gross saving.
- **WHY:** Lower tax rates tied to holding duration incentivize holding existing assets longer rather than increasing aggregate net saving, because concurrent borrowing neutralizes gross saving gains.
- **PROOF:** US historical evidence cited in the post: preferential long-term capital gains rates (1921–1986), the 1991 28% cap, and 1997 rate reductions failed to increase net national savings because the US remains fully leveraged, borrowing as much as is saved. ([source](https://economics.stackexchange.com/a/330))

### `ECON-025` — cash-abolition (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT abolish physical cash to force negative interest rates (e.g., -20%) on electronic bank deposits.
- **WHEN:** Monetary authorities eliminating paper cash to prevent hoarding and trap depositors under punitive negative interest rates or total transaction traceability.
- **WHY:** Physical cash fulfills persistent demands for anonymity, low-friction settlement, and access for unbanked or informal actors; banning cash while taxing deposits drives citizens to invent durable, portable commodity substitute monies (analogous to canned fish, stamps, and cigarettes in US prisons and WWII POW camps).
- **PROOF:** possession of money is forbidden to US convicts. Nevertheless, they have developed internal monetary economies based around canned fish, shelf-stable pastries, as well as cigarettes and stamps. Cigarettes also emerged as money in WWII P.O.W. camps, showing that even the Nazis couldn't keep a monetary economy from forming. ([source](https://economics.stackexchange.com/a/10478))

### `ECON-026` — cash-abolition (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT attempt unilateral cash abolition in a country sharing open borders with neighbors that issue physical currency.
- **WHEN:** Open economies (such as Sweden) seeking to eliminate domestic physical banknotes while bordering neighboring states (such as Norway and Finland) that continue circulating physical cash.
- **WHY:** Domestic legal prohibitions cannot extinguish cash demand when physical banknotes from neighboring jurisdictions remain geographically accessible across open borders, causing citizens to substitute foreign physical cash for trapped domestic deposits.
- **PROOF:** Sweden in particular has a significant additional obstacle to keeping currency out of their economy. They share boarders with Norway and Finland, each with their own currency. ([source](https://economics.stackexchange.com/a/10478))

### `ECON-028` — fiscal-monetary-circulation (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT collect taxes and hoard the revenue inside the treasury while holding the central bank money supply constant.
- **WHEN:** Any monetary economy where the central bank fixes nominal money supply and the fiscal authority levies transaction or income taxes without spending or transferring the proceeds back into private hands.
- **WHY:** If tax receipts are removed from circulation rather than recycled via public procurement or transfers, each spending round loses a fixed fraction t of circulating liquidity ((1-t)^n decay), progressively draining the economy of exchange media, eliminating public goods, and forcing agents back into barter.
- **PROOF:** Sure if the government would keep all the money they tax, and if money supply would be kept constant by central bank, then at some point all the money would be eventually siphoned out of the economy and government would get 'all the money', while the economy would be in ruin because people would have to revert to barter and there would be no provision of basic public goods such as police etc. ([source](https://economics.stackexchange.com/a/54520))

### `ECON-030` — fixed-supply-currency (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT adopt a fixed-supply currency as the primary money in an economy with positive real GDP growth.
- **WHEN:** Growing economies using a strictly capped nominal money supply (such as a fixed-coin cryptocurrency) as the unit of account and medium of exchange.
- **WHY:** Real output growing faster than a fixed nominal money stock produces structural deflation; because money gains purchasing power over time, agents hoard currency rather than spend it, collapsing aggregate demand into recession while preventing downward real-wage adjustment and inflating real debt burdens.
- **PROOF:** unless you expect GDP growth to stop, fixed nominal supply currencies will lead to deflation... In a deflationary environment there is an incentive to put money under your mattress and spend it in a year when it has greater purchasing power. If everbody does this then the lack of demand will lead to a decrease in overall economic activity (i.e. a recession). ([source](https://economics.stackexchange.com/a/168))

### `ECON-034` — inflation-targeting (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT target 0% inflation assuming central banks can hold price growth steady without dipping into deflation.
- **WHEN:** Monetary policy regimes setting point inflation targets under imperfect control and stochastic macroeconomic shocks.
- **WHY:** Because monetary authorities cannot pin inflation exactly to a point target, targeting 0% leaves no positive buffer against negative demand or velocity shocks, virtually guaranteeing periodic overshoots into deflation and triggering cash-hoarding recessions.
- **PROOF:** it is very hard to hold inflation constant at some target level so attempting to hit zero inflation will almost certainly result in occasional lapses into deflation, with the attendant negative economic consequences. ([source](https://economics.stackexchange.com/a/168))

### `ECON-037` — monetary-contraction (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT allow a severe contraction in the commercial bank deposit (liability) money supply without expecting relative price distortions to break physical supply chains.
- **WHEN:** Credit-driven production and distribution economies undergoing rapid shrinkage of deposit liabilities (e.g., 20%+ contraction as in the US 1930–1933).
- **WHY:** Rapid deposit-money contraction hits goods and input prices unevenly across sectors, mispricing output relative to logistics inputs; farm-gate food prices can fall below the cost of fuel needed to transport crops to market, halting physical distribution.
- **PROOF:** The accompanying impact on all prices causes massive disruption in the supply chain, because everything in the economy is now completely mis-priced relative to everything else. A 20% reduction in the liability money supply in the US in 1930-33 for example caused the price of food bought from farmers in some parts of the USA to be less than the cost of the fuel required to get [it to market]. ([source](https://economics.stackexchange.com/a/450))

### `ECON-038` — monetary-policy (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT hold baseline inflation near 0% if recession policy relies on cutting interest rates to discourage cash hoarding.
- **WHEN:** Central bank rate-setting entering a recession where real interest rates must turn negative or fall sharply to stimulate spending.
- **WHY:** Because nominal interest rates face a lower bound near zero, starting from 0% inflation eliminates the central bank's headroom to push real interest rates negative via nominal rate cuts, leaving households and firms unpenalized for hoarding cash during slumps.
- **PROOF:** In recessions, you want to be able to decrease nominal interest rates in order to punish households and firms for 'holding cash' and incentivize them to spend it instead. ([source](https://economics.stackexchange.com/a/5862))

### `ECON-039` — pigovian-taxation (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT enact visible Pigovian taxes (such as carbon or fuel levies) assuming theoretical zero deadweight loss or promised revenue-neutral rebates will prevent political rejection.
- **WHEN:** Democratic jurisdictions introducing direct carbon or oil taxes intended to internalize externalities alongside promises of revenue-neutral household rebates or offsetting tax cuts.
- **WHY:** Taxpayers experience immediate, salient cost increases on energy and inputs while distrusting government commitments to return the proceeds revenue-neutrally, mobilizing concentrated affected groups and voters into street protests (e.g., French Yellow Jackets, Dutch farmers) or ballot-box rejections.
- **PROOF:** In France you get yellow jacket protests in Netherlands farmers protests, in Washington voters refused carbon taxes in referendum last year... People of any political affiliations generally don’t like taxes when they are taxes on them as well. I suppose many people also are skeptical the government will make it revenue neutral later by lets say sending check to all people so their income stays th[e same]. ([source](https://economics.stackexchange.com/a/33268))

### `ECON-048` — systemic_risk_and_forecasting (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** Do NOT apply Central Limit Theorem or thin-tailed statistical models to forecast outcomes in internet-connected, interdependent systems.
- **WHEN:** Modeling demand, market moves, or societal outcomes in networked environments where agents observe and imitate each other across regions.
- **WHY:** Interdependence ('complexification') violates the statistical independence assumption required for the Central Limit Theorem, converting distributions from thin-tailed to fat-tailed and prone to extreme events that standard models cannot predict.
- **PROOF:** Nassim Nicholas Taleb, 'Black Swans, Fragility, and Mistakes' (03-May-2010), citing how cross-border correlated behavior (e.g., movie buyers in New York reacting to buyers in Spain) breaks independence and produces unforecastable fat tails ('Black Swans' / 'Grey Swans'). ([source](https://www.youtube.com/watch?v=J2g0atBzmW0))

### `ECON-057` — zero_inflation_rate_cut_headroom (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER anchor steady-state inflation near zero if monetary policy relies on nominal rate cuts to fight recessions.
- **WHEN:** In normal economic expansions where central bank nominal policy rates sit around 2-3% or lower prior to a downturn.
- **WHY:** Low baseline inflation compresses equilibrium nominal interest rates toward zero, leaving the central bank with insufficient room to cut nominal rates during a slump to penalize cash holding and incentivize household and firm spending.
- **PROOF:** Paul Krugman's post-2008 monetary policy critique regarding insufficient nominal interest-rate cut headroom under low-inflation targets. ([source](https://economics.stackexchange.com/questions/5861/is-zero-inflation-desirable))

### `ECON-060` — currency_union_internal_devaluation (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER absorb sustained capital-inflow-driven wage inflation inside a monetary union without an adjustment mechanism for external competitiveness.
- **WHEN:** When a currency-union member experiences large cross-border capital inflows that push domestic wages and prices above peer countries before a downturn.
- **WHY:** Without a sovereign currency to depreciate automatically as exports fall, inflated labor costs price the economy out of export markets; downward nominal wage rigidity then blocks rapid pay cuts, forcing internal devaluation through prolonged mass unemployment.
- **PROOF:** Spain's Eurozone capital-inflow boom and subsequent ~25% unemployment crisis analyzed in Paul Krugman's 'End This Depression Now!'. ([source](https://economics.stackexchange.com/questions/1808/what-has-caused-the-recent-25-unemployment-rate-in-spain))

### `ECON-061` — fixed_money_supply_deflationary_hoarding (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER adopt a strictly fixed nominal supply currency as a national medium of exchange in a growing real economy.
- **WHEN:** When real GDP expands over time against a hard-capped monetary base (such as Bitcoin-style fixed coin schedules).
- **WHY:** Output growth against a fixed money supply forces persistent deflation, incentivizing households to hoard cash under the mattress for higher future purchasing power; synchronized spending deferral collapses aggregate demand into recession while preventing debt erosion and real-wage adjustment.
- **PROOF:** Macroeconomic ramification analysis of fixed-supply cryptocurrencies (Bitcoin) under positive real GDP growth. ([source](https://economics.stackexchange.com/questions/166/from-an-economics-perspective-what-are-the-ramifications-of-a-currency-with-fix))

### `ECON-062` — zero_inflation_stochastic_deflation_lapse (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER target exactly zero percent inflation assuming monetary policy can hold the price level constant without variance.
- **WHEN:** Under real-world central banking where supply, demand, and transmission shocks prevent exact zero-variance inflation control.
- **WHY:** Because inflation cannot be held strictly constant at target, aiming for zero percent almost certainly produces periodic overshoots into deflation, triggering consumer cash hoarding, collapsing aggregate demand, and magnifying downward nominal wage rigidity.
- **PROOF:** Monetary target-variance failure analysis showing zero-inflation regimes lapse into deflationary recessions. ([source](https://economics.stackexchange.com/questions/166/from-an-economics-perspective-what-are-the-ramifications-of-a-currency-with-fix))

### `ECON-064` — minimum_wage_short_run_did_extrapolation (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER extrapolate small or null short-run difference-in-differences employment estimates to long-run minimum-wage impacts.
- **WHEN:** When interpreting quasi-experimental minimum-wage studies (e.g., border fast-food DiDs) measured shortly after a statutory wage hike.
- **WHY:** Short-run labor demand elasticities understate long-run responsiveness because firms take years to substitute capital for labor and adjust entry/exit; large minimum-wage increases can therefore cause severe long-term employment losses invisible in short-horizon DiDs.
- **PROOF:** Critique of Card and Krueger (AER 1994, 'Minimum Wages and Employment: A Case Study of the Fast-Food Industry in New Jersey and Pennsylvania') by Isaac Sorkin and Jonathan Meer & Jeremy West ('Effects of the Minimum Wage on Employment Dynamics'). ([source](https://economics.stackexchange.com/questions/47/unemployment-and-the-minimum-wage-what-are-the-main-counter-arguments-to-card))

### `ECON-065` — fiscal_spillover_channels (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT treat informal cross-border cryptocurrency remittance channels as a major leakage neutralizing direct domestic fiscal stimulus.
- **WHEN:** When modeling international spillovers from sudden direct fiscal transfers (such as US stimulus checks) across high-income economies.
- **WHY:** Transaction-level difference-in-differences identification of cross-border crypto vehicle flows shows only a sharp, temporary outflow spike bounded above at 2.52% of fiscal expenditure, making informal remittance leakage modest.
- **PROOF:** "Fiscal Spillovers through Informal Financial Channels" (2025-08-08) places a 2.52% upper bound on US stimulus check spillovers through bilateral cross-border crypto vehicle outflows. ([source](http://arxiv.org/abs/2508.06662v1))

### `ECON-066` — hank_debt_liquidity_modeling (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT rely solely on micro-level household heterogeneity moments to calibrate fiscal inflation and determinacy in 2-asset HANK models.
- **WHEN:** When using analytically tractable or quantitative two-asset Heterogeneous Agent New Keynesian (HANK) models to evaluate monetary-fiscal interactions.
- **WHY:** Household heterogeneity shapes the liquidity value of public debt without pinning it down, so asset-market assumptions unrelated to standard micro moments generate wildly disparate predictions for inflation, model determinacy, and fiscal self-financing unless disciplined by macro evidence on public debt and treasury returns.
- **PROOF:** "How much inflation can fiscal policy create? Separating household heterogeneity and liquidity" (2024-03-01) demonstrates disparate 2-asset HANK fiscal-inflation and determinacy outcomes across micro-moment-equivalent asset market assumptions. ([source](http://arxiv.org/abs/2403.00471v3))

### `ECON-067` — fiscal_last_mile_inflation (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT assume that disciplining public-debt liquidity with treasury-return data eliminates persistent last-mile inflation after large fiscal shocks.
- **WHEN:** When forecasting post-shock disinflation paths following large fiscal expansions in macro-disciplined two-asset HANK frameworks.
- **WHY:** Calibrating the liquidity channel to macro evidence on public debt and treasury returns moderates the inflationary impact of public debt dynamics but leaves it non-negligible, still generating persistently elevated last-mile inflation.
- **PROOF:** "How much inflation can fiscal policy create? Separating household heterogeneity and liquidity" (2024-03-01) shows that even macro-disciplined public-debt liquidity dynamics produce persistently elevated "last mile" inflation after large fiscal shocks. ([source](http://arxiv.org/abs/2403.00471v3))

### `ECON-071` — hyperinflation_lucas_critique (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER fit a single time-invariant nonlinear-feedback parameter set across an entire hyperinflation episode spanning monetary or fiscal policy shifts.
- **WHEN:** When calibrating power-law nonlinear-feedback (NLF) hyperinflation models across multi-year episodes interrupted by stabilization or policy reforms.
- **WHY:** Policy regime changes alter private agents' inflation feedback behavior mid-episode—consistent with the Lucas critique—invalidating constant-parameter trajectories and critical-time crash forecasts.
- **PROOF:** "Hyperinflation in Brazil, Israel, and Nicaragua revisited" (2016-01-01) shows Brazil's hyperinflation time series cannot be fit with a unique parameter set due to policy-induced structural breaks. ([source](http://arxiv.org/abs/1601.00092v3))

### `ECON-073` — hyperinflation_regime_crossover (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT interpret empirical price paths as uncontaminated finite-time singularities when a cross-over to a stationary inflation regime is underway.
- **WHEN:** When diagnosing super-exponential hyperinflationary divergence using generalized Cagan positive-feedback ODEs or discrete double-exponential approximations.
- **WHY:** An emerging cross-over toward a stationary regime significantly contaminates super-exponential growth, causing deviations from pure power-law singularity dynamics observed in terminal crashes.
- **PROOF:** "Finite-Time Singularity Signature of Hyperinflation" (2003-01-06) contrasts clean singularity fits in Germany, Hungary, Peru, and Bolivia against stationary-regime contamination in Brazil, Israel, and Nicaragua. ([source](http://arxiv.org/abs/physics/0301007v1))

### `ECON-074` — subnational_fiscal_asymmetry (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT assume local governments respond symmetrically to positive and negative windfalls from volatile tax bases by smoothing both equally.
- **WHEN:** When modeling subnational fiscal policy reactions to large, rare, volatile revenue shocks (such as immovable property gains taxes).
- **WHY:** Asymmetric fiscal conservatism leads local policymakers to smooth positive revenue windfalls while absorbing negative revenue shocks through expenditure cuts rather than symmetric borrowing or reserve drawdowns.
- **PROOF:** "The fiscal response to revenue shocks" (2021-01-19) uses post-double-selection LASSO on Zurich property gains tax shocks to show positive shocks are smoothed while negative shocks trigger spending cuts. ([source](http://arxiv.org/abs/2101.07661v1))

### `ECON-075` — small_open_economy_multipliers (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT extrapolate North American small-open-economy spending multipliers directly to euro area small open economies without local SVAR-IV identification.
- **WHEN:** When calibrating two-year cumulative government spending multipliers for euro area small open economies or accounting for systematic endogenous fiscal policy.
- **WHY:** Using trading-partner output forecast errors as an external instrument to isolate systematic fiscal policy reveals a two-year cumulative multiplier near 0.5 in euro area small open economies versus roughly 1.0 in Canada, creating twofold stimulus overestimation if ported unadjusted.
- **PROOF:** "Identification of fiscal SVAR-IVs in small open economies" (2024-06-20) estimates baseline two-year cumulative spending multipliers of ~1 for Canada versus ~0.5 for euro area small open economies. ([source](http://arxiv.org/abs/2406.14382v2))

### `ECON-077` — zlb_fiscal_austerity_traps (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT enforce rigid debt-targeting fiscal rules during deflationary slumps when nominal interest rates hit a binding lower bound.
- **WHEN:** When nominal monetary policy is constrained at the effective lower bound in economies populated by finite-horizon overlapping-generations agents.
- **WHY:** Under debt-targeting rules, forward-looking agents anticipate post-slump fiscal austerity following deflationary downturns, depressing demand and exacerbating self-fulfilling liquidity traps.
- **PROOF:** "Fiscal Stimulus of Last Resort" (2021-04-06) proves that debt-targeting rules heighten self-fulfilling liquidity-trap risk at the nominal lower bound due to anticipated post-deflation austerity. ([source](http://arxiv.org/abs/2104.02753v1))

### `ECON-078` — zlb_fiscal_overstimulus_instability (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT calibrate counter-deflationary fiscal stimulus of last resort above the sustainable threshold at a binding nominal interest rate lower bound.
- **WHEN:** When deploying activist intertemporally balanced tax cuts or transfers to pull an economy out of a ZLB liquidity trap toward the inflation target.
- **WHY:** Overly aggressive fiscal responses to disinflationary trajectories generate spiral dynamics around the liquidity-trap steady state rather than monotonic convergence, reintroducing global indeterminacy.
- **PROOF:** "Fiscal Stimulus of Last Resort" (2021-04-06) demonstrates that overly aggressive fiscal stimulus of last resort triggers spiral dynamics around the liquidity-trap steady state and causes global indeterminacy. ([source](http://arxiv.org/abs/2104.02753v1))

### `ECON-079` — debt_servicing_fiscal_multipliers (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT rely on government spending shocks to stimulate output when debt-servicing costs already impose a binding fiscal burden.
- **WHEN:** When evaluating expansionary government spending shocks in a high-debt-service regime where sovereign debt sustainability constrains borrowing.
- **WHY:** To preserve debt sustainability under heavy debt-service burdens, the fiscal authority curtails new debt issuance—muting the short-run spending expansion, inducing long-run spending reversals, and nullifying fiscal stimulus.
- **PROOF:** "The Fiscal Cost of Public Debt and Government Spending Shocks" (2023-09-14) uses U.S. historical data to show heavy debt-service burdens cause restricted debt issuance, muted short-run spending, and long-run spending reversals. ([source](http://arxiv.org/abs/2309.07371v1))

### `ECON-081` — fiscal_transition_dynamics (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER schedule or anchor a structural public expenditure reform on immediate net reductions in total government spending during the early transition.
- **WHEN:** When launching administrative restructuring, pension reform, and gradual reallocation toward human capital and productivity-enhancing investment.
- **WHY:** Overlapping institutional systems, labor adjustment frictions, and pension transition liabilities create front-loaded transitional costs that generate a J-shaped expenditure trajectory in which total spending initially rises before converging to a more efficient long-run allocation.
- **PROOF:** Simulations in "Nonlinear Fiscal Transitions and the Dynamics of Public Expenditure Reform" (arXiv:2603.05563v1) for Uruguay's 2026-2030 fiscal period produce a J-shaped expenditure trajectory in which total spending initially increases prior to long-run convergence. ([source](http://arxiv.org/abs/2603.05563v1))

### `ECON-082` — pension_and_administrative_reform (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT book fiscal savings from pension reform or administrative restructuring without explicitly provisioning transitional outlays for overlapping systems and legacy liabilities.
- **WHEN:** When phasing out legacy pension or administrative structures while standing up replacement public expenditure programs over a multi-year budget cycle.
- **WHY:** Running overlapping old and new institutional systems alongside labor adjustment frictions and legacy pension transition liabilities creates concurrent mandatory outlays, driving acute short-to-medium-run fiscal costs before long-run efficiency gains materialize.
- **PROOF:** "Nonlinear Fiscal Transitions and the Dynamics of Public Expenditure Reform" (arXiv:2603.05563v1) identifies overlapping institutional systems, labor adjustment frictions, and pension transition liabilities as the concrete drivers of front-loaded transitional fiscal costs. ([source](http://arxiv.org/abs/2603.05563v1))

### `ECON-083` — public_budget_reallocation (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER model or mandate uniform adjustment speeds and linear reallocation costs across transfers, the public wage bill, operating expenditures, and public investment.
- **WHEN:** When reallocating public expenditure away from entrenched current spending toward human capital and productivity-enhancing public investment.
- **WHY:** Public spending categories exhibit heterogeneous institutional rigidity and convex adjustment costs, so rapid or uniform cuts to rigid lines like wages and transfers generate disproportionate friction costs rather than one-for-one fiscal space.
- **PROOF:** "Nonlinear Fiscal Transitions and the Dynamics of Public Expenditure Reform" (arXiv:2603.05563v1) explicitly models heterogeneous institutional rigidity and convex adjustment costs across Uruguay's transfers, wage bill, operating outlays, and public investment. ([source](http://arxiv.org/abs/2603.05563v1))

### `ECON-096` — quantitative_easing_transmission (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT assume central-bank Quantitative Easing buying long-term Treasuries and MBS will immediately spark consumer price inflation.
- **WHEN:** When commercial banks face stricter post-crisis lending regulations or weak borrower demand and park inflows as excess reserves above the ~10% reserve requirement.
- **WHY:** Newly created central-bank reserves remain trapped on commercial bank balance sheets rather than being lent out into the real economy, preventing broad money velocity and consumer prices from rising despite monetary-base expansion.
- **PROOF:** CrashCourse Economics #10 (Jacob Clifford & Adriene Hill) explaining why post-2008 QE buying MBS and Treasuries failed to produce immediate inflation because banks hoarded excess reserves instead of lending the 90% share. ([source](https://www.youtube.com/watch?v=1dq7mMort9o))

### `ECON-098` — fed_rate_transmission_mechanics (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT model the Federal Reserve as directly setting commercial retail interest rates on mortgages, auto loans, or business credit.
- **WHEN:** When forecasting how FOMC policy decisions transmit into consumer loan pricing and corporate borrowing costs.
- **WHY:** The Fed can only influence bank lending capacity indirectly via reserve requirements, the discount rate, and Open Market Operations; when banks refuse to lend or hoard reserves, retail loan rates decouple from policy intentions.
- **PROOF:** CrashCourse Economics #10 (Jacob Clifford) noting the Fed has no legal power to dictate what interest rate commercial banks charge borrowers and can only shift rates indirectly by altering bank liquidity and the money supply. ([source](https://www.youtube.com/watch?v=1dq7mMort9o))

### `ECON-100` — fed_put_equity_drawdown_threshold (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT expect the Federal Reserve to keep hiking until inflation hits 2% if the S&P 500 or Nasdaq falls another 20% from current levels.
- **WHEN:** When projecting the terminal point of an inflation-fighting tightening cycle after earlier sector volatility has failed to halt rate hikes.
- **WHY:** Because the Fed treats broad financial stability as an implicit mandate alongside inflation, a 20% equity drawdown threatens to pull financial institutions down with it, prompting an abrupt pivot from rate hikes to liquidity injections and rate cuts.
- **PROOF:** Komal Sri-Kumar on David Lin warning that already-absorbed volatility does not count toward a Fed pivot and that a fresh 20% drop in the Nasdaq or broader S&P 500 triggers liquidity operations and rate cuts before 2% inflation is reached. ([source](https://www.youtube.com/watch?v=EIdMkbemupQ))

### `ECON-101` — banking_crisis_qt_pivot (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT assume Quantitative Tightening will continue uninterrupted merely because broad stock indices have not dropped 20% if a mid-sized bank fails.
- **WHEN:** When tight monetary policy exposes balance-sheet concentration or unrealized credit losses at regional or medium-sized banks.
- **WHY:** Even a single prominent mid-sized bank failure triggers systemic fear of contagion to peer institutions, compelling the Fed to abandon QT, restart QE liquidity operations, and cut rates even if equity benchmarks have not suffered a 20% crash.
- **PROOF:** Komal Sri-Kumar and David Lin citing the 2023 Silicon Valley Bank collapse forcing an abrupt Fed switch from QT to QE, alongside seven recent bank failures including asset-concentrated United Fidelity. ([source](https://www.youtube.com/watch?v=EIdMkbemupQ))

### `ECON-102` — corporate_private_credit_stress (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT treat positive headline GDP growth as proof of corporate credit safety when low-rated spreads jump >2.5 percentage points and private credit funds gate redemptions.
- **WHEN:** When headline GDP is still expanding while hiring stalls and central banks globally continue raising interest rates.
- **WHY:** Higher-for-longer rates break leveraged corporate borrowers, private credit vehicles, and credit-exposed insurers before headline growth turns negative, locking investors behind redemption gates and creating acute credit contagion.
- **PROOF:** David Lin and Komal Sri-Kumar highlighting lowest-rated corporate bond spreads widening by >2.5 percentage points since September, Blackstone's flagship private credit fund gating 9% redemption requests to 5% payouts, and life insurer stock collapses. ([source](https://www.youtube.com/watch?v=EIdMkbemupQ))

### `ECON-103` — tariff_inflation_passthrough_lag (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER conclude that new tariffs are non-inflationary just because consumer price indices show minimal impact within 3 to 6 months.
- **WHEN:** When governments impose or accelerate tariffs on foreign imports while central banks debate whether inflation pressures have peaked.
- **WHY:** Importers, distributors, and manufacturers absorb or stagger cost increases across inventory cycles, causing final consumer price hikes to materialize 12 to 24 months later and prolonging inflation long after initial policy announcements.
- **PROOF:** Komal Sri-Kumar on David Lin explaining that when tariffs are imposed or accelerated, consumer price pass-through does not occur in 3 or 6 months but instead spreads out over 12 to 24 months. ([source](https://www.youtube.com/watch?v=EIdMkbemupQ))

### `ECON-104` — core_vs_headline_spillover (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER dismiss elevated headline inflation (such as 3.7% vs 2.9% core) on the assumption that Core PCE is permanently insulated from energy and food shocks.
- **WHEN:** When energy and food prices remain elevated and policymakers justify patience by citing lower Core PCE figures that strip out food and energy.
- **WHY:** Energy costs bleed into transportation, production, and service pricing across non-oil and non-food categories over time, pulling Core inflation higher with a lag and making the core-versus-headline distinction artificial in sustained inflation regimes.
- **PROOF:** Komal Sri-Kumar on David Lin noting that with headline inflation at 3.7% and core at 2.9%, core tracks headline upward with a lag as elevated energy costs spill into non-oil and non-food sectors. ([source](https://www.youtube.com/watch?v=EIdMkbemupQ))

### `ECON-108` — monetary_policy_transmission_lag (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER judge a tightening cycle as ineffective or keep hiking based solely on immediate CPI prints without accounting for the up-to-two-year policy transmission lag.
- **WHEN:** When a central bank is raising policy rates to bring elevated inflation back down toward a 2% target.
- **WHY:** Rate hikes take up to two years to fully propagate through borrowing costs, investment, employment, and retail prices; continuing to hike aggressively until current inflation prints drop causes policymakers to overshoot and crash the economy into recession.
- **PROOF:** The Economist ("How does raising interest rates control inflation?"), explaining that interest rate changes act like a delayed brake pedal taking up to two years to show full results and that even accurate forecasts can still cause an economic crash. ([source](https://www.youtube.com/watch?v=R8VBRCs2jTU))

### `ECON-109` — disinflation_recession_threshold (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT assume a central bank can bring inflation down from above 5% back to a 2% target through rate hikes without causing a recession.
- **WHEN:** When headline inflation has exceeded 5% and monetary authorities attempt disinflation using interest rate hikes.
- **WHY:** Breaking entrenched inflation above 5% requires pushing borrowing costs high enough to sharply depress investment, job creation, and household demand—historically forcing severe downturns such as the 1981 slump when US rates hit 19%.
- **PROOF:** The Economist ("How does raising interest rates control inflation?"), citing the Fed's 1981 rate peak of 19% and noting that in over 70 years the United States has never reduced inflation from above 5% without triggering a recession. ([source](https://www.youtube.com/watch?v=R8VBRCs2jTU))

### `ECON-111` — variable_rate_mortgage_shock (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT calibrate rate-hike pacing using fixed-rate housing assumptions in economies dominated by variable-rate mortgages linked to the policy rate.
- **WHEN:** When tightening monetary policy in countries like Finland or Australia where most household mortgages float with the central bank rate.
- **WHY:** Unlike fixed-rate borrowers who remain insulated, variable-rate mortgage holders lose disposable income almost immediately after each hike, which abruptly compresses non-housing spending, depresses home prices, and creates a negative wealth effect.
- **PROOF:** The Economist ("How does raising interest rates control inflation?"), contrasting Finland and Australia where widespread variable-rate mortgages pass central bank hikes into household cash flow almost immediately. ([source](https://www.youtube.com/watch?v=R8VBRCs2jTU))

### `ECON-112` — excess_reserve_rate_floor (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT expect commercial banks to keep lending at prior rates once the central bank raises the interest rate paid on excess reserves.
- **WHEN:** When a central bank raises its policy rate on excess commercial bank reserves to tighten financial conditions.
- **WHY:** Because commercial banks earn a higher risk-free return simply leaving excess reserves parked at the central bank, lending to households and businesses becomes unattractive unless banks raise commercial loan rates to compensate, spreading tighter credit economy-wide.
- **PROOF:** The Economist ("How does raising interest rates control inflation?"), explaining how commercial banks deposit excess reserves at the central bank and reprice commercial loans upward whenever risk-free reserve returns rise. ([source](https://www.youtube.com/watch?v=R8VBRCs2jTU))

### `ECON-116` — fx_denominated_private_debt_boom (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER allow domestic private-sector borrowers to fund speculative local booms—especially in unproductive real estate—using near-zero foreign-currency debt.
- **WHEN:** When domestic growth is rapid and local borrowing rates sit far above near-zero interest rates in major reserve currencies like USD or EUR.
- **WHY:** Repaying foreign-denominated loans forces continuous selling of domestic currency for hard currency while foreign investors transact in their own currency to dodge FX risk, leaving persistent one-way sell pressure on the local currency without productive export revenue to service the debt.
- **PROOF:** Economics Explained ("How Has Turkey Been Going?"), showing how Turkish investors borrowed near-0% EUR and USD debt post-GFC to speculate in domestic real estate, saddling the private sector with FX-denominated liabilities. ([source](https://www.youtube.com/watch?v=aEirB081k1A))

### `ECON-117` — fx_debt_interest_rate_trap (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT rely on modest domestic rate hikes alone to stabilize a currency once private debt is largely foreign-denominated and FX depreciation exceeds the rate spread.
- **WHEN:** When domestic interest rates are nominally higher than Western rates but local currency depreciation produces negative FX-adjusted real returns.
- **WHY:** Holders still lose purchasing power relative to hard currencies and keep selling the local currency, while pushing domestic loan rates even higher widens the cost gap against foreign loans and incentivizes businesses to take on even more FX-denominated debt.
- **PROOF:** Economics Explained ("How Has Turkey Been Going?"), explaining why Turkey's central bank could not hike fast enough when lira devaluation wiped out nominal yield spreads and higher local rates drove borrowers into more foreign debt. ([source](https://www.youtube.com/watch?v=aEirB081k1A))

### `ECON-126` — ccp_recovery_netting_sets (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER embed discretionary forced allocation, compulsory invoicing back, or non-voluntary partial tear-up into a CCP's routine member-default recovery waterfall
- **WHEN:** Structuring CCP end-of-waterfall recovery rulebooks for prudentially regulated bank clearing members
- **WHY:** Regulatory capital netting requires both a legal close-out netting opinion upon CCP insolvency AND factual certainty that today's outstanding trade set will be the exact population entering close-out netting. Unilateral CCP powers to extinguish or reassign subsets of trades during member defaults invalidate that factual premise—forcing regulated banks to gross up CCP exposures and breach single-counterparty credit limits.
- **PROOF:** ISDA (CCP Loss Allocation at the End of the Waterfall, Aug 2013, Sec. III.B, pp. 12–14) establishes that forced allocation, invoicing back, and non-voluntary partial tear-up prevent bank clearing members from certifying that current cleared trades match the insolvency close-out set, breaking Basel netting-set eligibility and requiring gross-exposure RWA treatment unless restricted to full product-line tear-up at 100% VMGH exhaustion. ([source](https://www.isda.org/a/jTDDE/ccp-loss-allocation-waterfall-0807.pdf))

### `ECON-070` — hyperinflation_singularity_estimation (`SCAR-S2` · `CRAFT` · `PRIMARY`)
- **DON'T:** DO NOT collapse primitive model parameters into composite groups when estimating hyperinflation finite-time singularities from noisy price indices.
- **WHEN:** When fitting power-law adaptive-expectations hyperinflation models (such as Sornette-Takayasu-Zhou) to measured consumer price index time series.
- **WHY:** Combining theoretical parameters obscures how price-index measurement errors propagate into the estimated critical crash time, preventing unambiguous uncertainty quantification via Monte Carlo simulation.
- **PROOF:** "Finite-time singularity in the evolution of hyperinflation episodes" (2008-02-25) re-parameterizes the Sornette-Takayasu-Zhou model explicitly in uncombined parameters for Weimar Germany, Peru, Greece, Yugoslavia, and Zimbabwe. ([source](http://arxiv.org/abs/0802.3553v1))

### `ECON-072` — hyperinflation_singularity_degeneracy (`SCAR-S2` · `CRAFT` · `PRIMARY`)
- **DON'T:** DO NOT force a finite-time singularity crash date from a power-law nonlinear-feedback model when estimation drives the exponent beta toward zero.
- **WHEN:** When applying finite-time singularity hyperinflation models to milder or slower-accelerating hyperinflationary episodes (such as Israel).
- **WHY:** As the nonlinear feedback exponent approaches zero, the power-law singularity degenerates into a linear feedback formulation that mathematically admits no finite-time critical crash date.
- **PROOF:** "Hyperinflation in Brazil, Israel, and Nicaragua revisited" (2016-01-01) demonstrates that fitting Israel's weaker hyperinflation yields beta -> 0, collapsing to linear feedback with no predictable crash time t_c. ([source](http://arxiv.org/abs/1601.00092v3))

### `ECON-031` — hyperinflation (`SCAR-S2` · `SPEC` · `ENCYC`)
- **DON'T:** DO NOT direct a central bank to purchase hard foreign currency with newly printed domestic paper money at any price to cover sovereign debt or hard-cash external obligations.
- **WHEN:** Post-war sovereign debt overhangs paired with hard-currency external payment demands (such as reparations).
- **WHY:** Price-insensitive central-bank purchases of hard currency with paper notes expand the domestic money supply without bound and drive exponential exchange-rate depreciation, wiping out nominal debts, forcing retroactive debt revaluations, and triggering severe internal political instability.
- **PROOF:** Weimar Papiermark hyperinflation (1921–1923): facing 156B marks in WWI debt and 50B marks in reparations, the German central bank began buying hard cash with paper marks at any price in August 1921, collapsing the mark from 320 per USD (mid-1922) to 7,400 (Dec 1922) to 4,210,500,000,000 (Nov 1923) until paper printing was blocked and the mortgage-backed Rentenmark stabilized the currency in 1924. ([source](https://en.wikipedia.org/wiki/Hyperinflation_in_the_Weimar_Republic))

### `ECON-040` — public_infrastructure (`SCAR-S2` · `SPEC` · `ENCYC`)
- **DON'T:** DO NOT build large-scale public irrigation schemes evaluated solely on agricultural water delivery without controlling for waterborne disease vector expansion.
- **WHEN:** Planning and deploying agricultural irrigation infrastructure in regions susceptible to waterborne parasitic or infectious diseases.
- **WHY:** Expanding standing and slow-moving surface water for crops simultaneously creates breeding and transmission habitats for aquatic vectors and pathogens, producing an unexpected public-health drawback (rising prevalence of diseases such as schistosomiasis) alongside crop benefits.
- **PROOF:** "Unexpected drawback: an unexpected detrimental effect, occurring in addition to the desired one. For example, while irrigation schemes may provide farmers with water for agriculture, they may also lead to a rise in the prevalence of waterborne diseases such as schistosomiasis." ([source](https://en.wikipedia.org/wiki/Unintended_consequences))

### `ECON-043` — regulatory_policy (`SCAR-S2` · `SPEC` · `ENCYC`)
- **DON'T:** DO NOT establish regulatory authorities or public programs where most or all benefits accrue to a single small interest while costs are dispersed across a large population (all taxpayers) without structural anti-capture safeguards.
- **WHEN:** Designing sector-specific regulation, licensing, or subsidy programs governing concentrated industries, professions, or localities funded or borne by dispersed taxpayers.
- **WHY:** Concentrated beneficiaries capture disproportionate returns from lobbying and co-opting the regulator or policymaker (rent-seeking), while the diffused public lacks equivalent per-capita incentive to monitor, causing the authority to serve the minor constituency over the public interest and generating a net societal loss.
- **PROOF:** "When regulatory capture occurs, a special interest is prioritized over the general interests of the public, leading to a net loss for society... client politics 'occurs when most or all of the benefits of a program go to some single, reasonably small interest (e.g., industry, profession, or locality) but most or all of the costs will be borne by a large number of people (for example, all taxpayers)'." ([source](https://en.wikipedia.org/wiki/Regulatory_capture))

### `ECON-045` — resource_and_environmental_policy (`SCAR-S2` · `SPEC` · `ENCYC`)
- **DON'T:** DO NOT pursue sustainability solely through resource-efficiency policies without pairing them with cost-raising conservation instruments (such as green taxes or cap-and-trade) when true social cost exceeds market price.
- **WHEN:** Commodities or fuels whose market price omits external costs (true cost exceeds market price).
- **WHY:** Without policy instruments that keep the effective cost of use flat or higher, efficiency gains further cheapen usage and trigger a demand rebound that accelerates overall resource depletion.
- **PROOF:** Environmental economics analysis of the Jevons rebound effect warning that efficiency gains are self-defeating for sustainability where true commodity cost exceeds market price unless paired with cap-and-trade or green taxes. ([source](https://en.wikipedia.org/wiki/Jevons_paradox))

## Tier B — Behavioral, Cognitive & Social Mechanics (6)

### `ECON-053` — behavioral_public_policy (`DIAMOND-S3` · `SPEC` · `ENCYC`)
- **DON'T:** DO NOT assume fixed driver spacing and braking margins when calculating net collision reductions from vehicle safety hardware such as anti-lock braking systems (ABS).
- **WHEN:** Forecasting safety outcomes of automotive safety mandates or engineering interventions that lower drivers' perceived crash risk.
- **WHY:** Motorists compensate for feeling better protected by reducing safety margins—such as driving closer to the vehicle ahead with ABS—which erodes the engineering intervention's expected safety benefit or can increase net risk.
- **PROOF:** "people typically adjust their behavior in response to perceived levels of risk, becoming more careful where they sense greater risk and less careful if they feel more protected. This effect is usually small in comparison to the fundamental benefits of safety interventions, but it can reduce the overall benefits or even result in increased risks. For example, it has been observed that motorists drove closer to the vehicle in front when their vehicles were fitted with anti-lock brakes." ([source](https://en.wikipedia.org/wiki/Risk_compensation))

### `ECON-054` — behavioral_public_policy (`DIAMOND-S3` · `SPEC` · `ENCYC`)
- **DON'T:** DO NOT deploy public-health barrier distribution programs (such as condom distribution for HIV prevention) while assuming baseline sexual risk-taking behavior remains invariant.
- **WHEN:** Designing and evaluating infectious-disease prevention campaigns centered on distributing protective barriers to curb HIV prevalence.
- **WHY:** Perceived protection from barrier availability can trigger behavioral disinhibition, leading participants to engage in riskier sexual behavior both with and without condoms and preventing the program from reversing population HIV prevalence.
- **PROOF:** "There is also evidence that the risk compensation phenomenon could explain the failure of condom distribution programs to reverse HIV prevalence and that condoms may foster disinhibition, with people engaging in risky sex both with and without condoms." ([source](https://en.wikipedia.org/wiki/Risk_compensation))

### `ECON-055` — behavioral_public_policy (`DIAMOND-S3` · `SPEC` · `ENCYC`)
- **DON'T:** DO NOT engineer urban streets to maximize drivers' perceived safety and certainty if the policy objective is slowing traffic and reducing crash injury severity.
- **WHEN:** Designing mixed-use urban streetscapes and traffic-calming policy interventions.
- **WHY:** Lowering perceived risk and uncertainty prompts motorists to compensate with higher speeds and lower vigilance, whereas deliberately raising perceived risk and uncertainty via shared-space design forces slower driving and reduces both injury frequency and severity.
- **PROOF:** "By contrast, shared space is an urban street design method which consciously aims to increase the level of perceived risk and uncertainty, with the intention of slowing traffic and reducing the number and seriousness of injuries." ([source](https://en.wikipedia.org/wiki/Risk_compensation))

### `ECON-107` — fomc_political_timing_trap (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT price Federal Reserve rate decisions scheduled days before national elections or under intense presidential pressure as purely apolitical.
- **WHEN:** When an FOMC meeting occurs immediately before midterm or national elections (e.g., five days prior) or amid active executive branch attacks on rate hikes.
- **WHY:** Central bankers frequently delay warranted tightening into high inflation to avoid triggering election-week or presidential backlash, creating avoidable policy lags and forcing politically fraught catch-up hikes at subsequent meetings.
- **PROOF:** Komal Sri-Kumar on David Lin citing the Fed skipping an October hike five days before the midterm elections under Chair Kevin Warsh despite raging inflation, delaying until December and facing political uncertainty over consecutive January hikes. ([source](https://www.youtube.com/watch?v=EIdMkbemupQ))

### `ECON-110` — inflation_expectations_wage_spiral (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER conduct stop-start "seesaw" rate cuts before inflation expectations are anchored to the central bank's 2% target.
- **WHEN:** When sustained price increases are eroding real wages and households and businesses doubt the central bank's resolve.
- **WHY:** If workers and firms expect inflation to stay elevated, employees demand higher wages to offset lost purchasing power, raising business costs and forcing further price hikes in a self-reinforcing wage-price spiral that requires harsher future hikes.
- **PROOF:** The Economist ("How does raising interest rates control inflation?"), detailing how unanchored inflation drives workers to demand higher wages and why central bankers prioritize credible commitment to 2% to avoid seesaw rate cycles. ([source](https://www.youtube.com/watch?v=R8VBRCs2jTU))

### `ECON-118` — post_hyperinflation_currency_credibility (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER assume late rate hikes or cosmetic currency redenomination will restore domestic currency usage after a population has endured two failed currencies.
- **WHEN:** When monetary authorities belatedly raise rates or drop zeros off a currency after decades of severe purchasing-power destruction (e.g., 96% loss vs. USD).
- **WHY:** Redenomination changes nothing in real economic terms if monetary discipline breaks again; once a population has lived through two hyperinflationary or collapsed currencies, citizens and businesses anchor in foreign currencies and ignore belated domestic rate hikes.
- **PROOF:** Economics Explained ("How Has Turkey Been Going?"), noting Turkey's 2005 1,000,000:1 currency replacement, subsequent 96% drop against USD, and continued public reliance on foreign currencies despite recent rate hikes. ([source](https://www.youtube.com/watch?v=aEirB081k1A))
