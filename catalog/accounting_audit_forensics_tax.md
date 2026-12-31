# Corporate Accounting, Forensics & Tax Audits — Negative-Space Constraints (`39` verified)

> WorldCom CapEx fraud, Repo 105, payroll trust-fund §6672 personal liability, Wayfair nexus & 1099s  
> **Compressed constraints:** `39` | **Back to:** [README.md](../README.md)

## Tier S — Hard Laws, Proofs, Filings, Recalls, Exploits & Precedents (23)

### `ACCT-001` — audit_cutoff_forensics
- **DON'T:** DO NOT rely on point-in-time published balance-sheet snapshots to verify deleveraging without auditing post-publication cash borrowings and repurchases of recently "sold" assets.
- **WHEN (Context/Regime):** External audits or forensic leverage reviews of financial institutions reporting asset sales and debt reductions right before financial-statement cutoff dates.
- **WHY IT BREAKS:** Period-end snapshots completely miss circular repo-as-sale maneuvers in which debt is paid down solely for the reporting date and immediately reinstated once financial reports are issued.
- **PROOF:** Lehman Brothers' Repo 105 mechanism, where temporary debt paydowns lasted only long enough to appear on published balance sheets before post-publication borrowing and asset repurchase. ([source](https://en.wikipedia.org/wiki/Repo_105))

### `ACCT-002` — audit_forensics
- **DON'T:** NEVER destroy audit or corporate documents relevant to an active or impending SEC investigation.
- **WHEN (Context/Regime):** External auditors or corporate personnel handling working papers and records during an SEC investigation.
- **WHY IT BREAKS:** Illegal document destruction triggers felony liability and voids a public accounting firm's license to audit public companies, permanently destroying the firm even if an appellate court later reverses the conviction.
- **PROOF:** Criminal obstruction conviction and collapse of Big Five accounting firm Arthur Andersen LLC following the Enron SEC investigation (firm effectively closed before the U.S. Supreme Court later overturned the ruling). ([source](https://en.wikipedia.org/wiki/Enron_scandal))

### `ACCT-003` — audit_risk
- **DON'T:** DO NOT leave substantive Detection Risk (DR) high or rely on light sampling when Inherent Risk (IR) or Control Risk (CR) is elevated.
- **WHEN (Context/Regime):** Auditing financial statements under ISA 200 for cash-settled transactions (elevated IR) or entities lacking well-defined separation of duties (elevated CR).
- **WHY IT BREAKS:** Audit risk multiplies across AR = IR × CR × DR; when IR and CR are elevated, failing to lower DR by controlling both sampling error and non-sampling error causes the auditor to issue an inappropriate opinion on materially misstated statements.
- **PROOF:** ISA 200 Audit Risk Model (AR = IR × CR × DR). ([source](https://en.wikipedia.org/wiki/Audit_risk))

### `ACCT-004` — balance_sheet_window_dressing
- **DON'T:** NEVER classify a short-term repurchase agreement (repo) as an asset sale to temporarily pay down debt solely across published balance-sheet reporting dates.
- **WHEN (Context/Regime):** Leveraged financial institutions preparing period-end published balance sheets while using short-term repo financing.
- **WHY IT BREAKS:** Treating a collateralized borrowing as a sale temporarily strips liabilities from the published balance sheet at the reporting snapshot, only for the firm to re-borrow cash and repurchase the same assets immediately after publication—misrepresenting true leverage.
- **PROOF:** Lehman Brothers' Repo 105 accounting maneuver used prior to its 2008 collapse. ([source](https://en.wikipedia.org/wiki/Repo_105))

### `ACCT-005` — corporate_governance
- **DON'T:** DO NOT mislead the board of directors and audit committee regarding high-risk accounting practices or pressure external auditors to ignore accounting issues.
- **WHEN (Context/Regime):** Executive financial management (CEO/CFO level) interacting with board audit committees and external public accounting firms.
- **WHY IT BREAKS:** Deceiving governance oversight and compromising auditor independence converts aggressive reporting into criminal fraud, resulting in felony indictments and prison sentences for senior officers.
- **PROOF:** Indictments, convictions, and prison sentences of Enron executives including CEO Jeffrey Skilling and Chairman Kenneth Lay. ([source](https://en.wikipedia.org/wiki/Enron_scandal))

### `ACCT-006` — corporate_governance
- **DON'T:** DO NOT assume privately held companies are exempt from the Sarbanes–Oxley Act (SOX) when destroying records or impeding federal investigations.
- **WHEN (Context/Regime):** Privately held U.S. corporations facing or anticipating a federal investigation.
- **WHY IT BREAKS:** While most SOX governance sections target public company boards, management, and public accounting firms, SOX criminal provisions—including willful destruction of evidence to impede a federal investigation—apply directly to private companies as well.
- **PROOF:** Sarbanes–Oxley Act of 2002 (Pub. L. 107–204, 116 Stat. 745, enacted July 30, 2002). ([source](https://en.wikipedia.org/wiki/Sarbanes%E2%80%93Oxley_Act))

### `ACCT-007` — earnings_management
- **DON'T:** DO NOT book discretionary expenses unlinked to a specific accounting period as inflated reserve liabilities in profitable years to release and mask losses in lean years ("cookie jar accounting").
- **WHEN (Context/Regime):** Public company financial reporting in high-profit periods used to absorb discretionary liabilities that can be drawn down during subsequent low-profit periods.
- **WHY IT BREAKS:** Reducing the pre-built reserve liability instead of recognizing current-period expenses understates actual lean-year losses, misleads investors about true operating performance, and violates SEC rules.
- **PROOF:** U.S. Securities and Exchange Commission (SEC) prohibition on cookie jar reserves for public companies. ([source](https://en.wikipedia.org/wiki/Cookie_jar_accounting))

### `ACCT-008` — forensic_accounting
- **DON'T:** NEVER fabricate or expect uniform ~11.1% leading-digit frequencies in multi-order-of-magnitude natural or financial datasets.
- **WHEN (Context/Regime):** Forensic auditing in base 10 of datasets spanning multiple orders of magnitude (e.g., electricity bills, stock prices, house prices, population numbers), especially power-law processes.
- **WHY IT BREAKS:** Values uniformly distributed on a logarithmic scale produce ~30% leading '1's and <5% leading '9's; uniform ~11.1% fabricated numbers violate the Newcomb–Benford distribution and immediately flag manipulation.
- **PROOF:** Simon Newcomb (1881) and Frank Benford (1938), "The Law of Anomalous Numbers". ([source](https://en.wikipedia.org/wiki/Benford%27s_law))

### `ACCT-009` — forensic_accounting
- **DON'T:** DO NOT apply Benford's law as a fraud test to single-order-of-magnitude datasets or treat leading significant digits as statistically independent of subsequent digits.
- **WHEN (Context/Regime):** Running digit-distribution tests on narrowly bounded number sets or testing multi-digit combinations across first, second, and third positions.
- **WHY IT BREAKS:** Benford's law requires values spanning multiple orders of magnitude to approximate logarithmic uniformity, and the 1995 joint-distribution corollary proves significant digits are statistically dependent; ignoring either condition yields false-positive anomaly flags.
- **PROOF:** Frank Benford (1938), "The Law of Anomalous Numbers", and the 1995 nth-digit and joint-distribution generalizations. ([source](https://en.wikipedia.org/wiki/Benford%27s_law))

### `ACCT-010` — ifrs_ebitda_distortion
- **DON'T:** NEVER treat EBITDA—especially after adjusting back IFRS 16 capitalized lease expenses—as a complete measure of economic profitability or cash sustainability.
- **WHEN (Context/Regime):** Financial analysis of indebted, capital-intensive, or lease-heavy companies reporting operating profitability under IFRS 16 or GAAP.
- **WHY IT BREAKS:** EBITDA explicitly excludes interest on debt, government tax obligations, and depreciation/amortization required to maintain the asset base—and adding back IFRS 16 lease depreciation as "operational" further masks real lease-asset consumption.
- **PROOF:** IFRS 16 lease-capitalization treatment and SEC GAAP exclusion of EBITDA (omitting indebtedness, state-mandated payments, and asset-base maintenance costs). ([source](https://en.wikipedia.org/wiki/Earnings_before_interest%2C_taxes%2C_depreciation_and_amortization))

### `ACCT-011` — intangible_assets
- **DON'T:** NEVER recognize self-created (internally generated) goodwill as an intangible asset on the balance sheet.
- **WHEN (Context/Regime):** Balance-sheet recognition of customer acquisition/retention capacity or going-concern value outside an arm's-length business acquisition.
- **WHY IT BREAKS:** Under U.S. GAAP and IFRS, goodwill exists solely as the acquisition premium paid over the net value of identifiable assets when purchasing a firm as a going concern; self-created goodwill is barred from balance-sheet capitalization.
- **PROOF:** U.S. GAAP and IFRS goodwill recognition standards. ([source](https://en.wikipedia.org/wiki/Goodwill_%28accounting%29))

### `ACCT-012` — intangible_assets
- **DON'T:** DO NOT amortize goodwill at a public company under U.S. GAAP or IFRS.
- **WHEN (Context/Regime):** Post-acquisition accounting for publicly traded companies (unlike U.S. private companies, which may elect ≤10-year amortization under the FASB Private Company Council alternative).
- **WHY IT BREAKS:** Public-company goodwill is classified as having an indefinite useful life and must be evaluated annually for impairment rather than written off via scheduled amortization.
- **PROOF:** U.S. GAAP, IFRS, and FASB Private Company Council (PCC) 10-year private-company amortization election. ([source](https://en.wikipedia.org/wiki/Goodwill_%28accounting%29))

### `ACCT-013` — intangible_assets
- **DON'T:** NEVER write up goodwill above its historical acquisition cost when fair market value rises, and NEVER skip recording an impairment when fair market value falls below historical cost.
- **WHEN (Context/Regime):** Annual management valuation of goodwill carrying amounts against fair market value under U.S. GAAP and IFRS.
- **WHY IT BREAKS:** Goodwill valuation is strictly one-way downward: drops below historical purchase cost require an impairment charge down to fair market value, whereas increases in fair market value cannot be recognized as goodwill gains (and must be attributed to other assets if applicable).
- **PROOF:** U.S. GAAP and IFRS annual goodwill impairment rules. ([source](https://en.wikipedia.org/wiki/Goodwill_%28accounting%29))

### `ACCT-014` — international_transfer_pricing
- **DON'T:** NEVER price cross-border intragroup transfers of goods, services, loans, or IP/brand royalties away from arm's-length market rates.
- **WHEN (Context/Regime):** Cross-border controlled transactions between enterprises under common ownership or control across OECD/G20 jurisdictions.
- **WHY IT BREAKS:** Tax authorities will override distorted intragroup prices under the arm's-length principle—reducing purchase deductions for goods from affiliated foreign manufacturers or raising royalties charged to foreign subsidiaries—and assess higher domestic taxable income.
- **PROOF:** OECD Transfer Pricing Guidelines for Multinational Enterprises and Tax Administrations (implemented by 19 of 20 G20 member states via treaties and domestic law). ([source](https://en.wikipedia.org/wiki/Transfer_pricing))

### `ACCT-015` — international_transfer_pricing
- **DON'T:** DO NOT omit Country-by-Country (CbC) reporting or treat aggressive intragroup debt and intangible pricing as insulated from cross-border profit-shifting enforcement.
- **WHEN (Context/Regime):** Multinational corporate tax structuring utilizing intragroup debt or intellectual property transfers under post-2015 OECD BEPS rules.
- **WHY IT BREAKS:** Aggressive intragroup pricing of debt and intangibles triggered the 2013 OECD BEPS Action Plan and 2015 BEPS Country-by-Country reporting mandates, giving tax administrations cross-border visibility to challenge and reallocate shifted profits.
- **PROOF:** OECD Base Erosion and Profit Shifting (BEPS) Action Plan (2013) and 2015 Final BEPS Reports. ([source](https://en.wikipedia.org/wiki/Transfer_pricing))

### `ACCT-016` — off_balance_sheet_reporting
- **DON'T:** DO NOT keep operating leases off the balance sheet under modern U.S. GAAP or IFRS.
- **WHEN (Context/Regime):** Corporate financial reporting of operating lease obligations under current U.S. GAAP (ASC 842) and international (IFRS 16) rules.
- **WHY IT BREAKS:** Although older standards allowed operating leases as off-balance-sheet financing ("incognito leverage"), ASC 842 and IFRS 16 require on-balance-sheet recognition; omitting them violates GAAP/IFRS and understates leverage.
- **PROOF:** U.S. GAAP ASC 842 and IFRS 16 lease accounting standards. ([source](https://en.wikipedia.org/wiki/Off-balance-sheet))

### `ACCT-017` — off_balance_sheet_reporting
- **DON'T:** NEVER record client-owned brokerage or managed trust securities on a financial institution's own balance sheet, and DO NOT conflate "assets under management" (AUM) with firm-owned assets.
- **WHEN (Context/Regime):** Financial institutions providing asset management, brokerage, or depository services for client-owned securities held directly or in trust.
- **WHY IT BREAKS:** Because the institution holds only fiduciary duties and no direct ownership claim to client securities, putting them on the firm's balance sheet overstates corporate assets and distorts solvency.
- **PROOF:** GAAP/IFRS off-balance-sheet treatment of client trust/brokerage securities versus Assets Under Management (AUM) disclosures. ([source](https://en.wikipedia.org/wiki/Off-balance-sheet))

### `ACCT-018` — off_balance_sheet_reporting
- **DON'T:** DO NOT omit legal liabilities or unconsolidated subsidiary obligations from the balance sheet once a loss is probable, measurable, and meaningful.
- **WHEN (Context/Regime):** Evaluating pending damages lawsuits (once judgment against the company is likely and estimable) or debt obligations of non-wholly-owned unconsolidated subsidiaries.
- **WHY IT BREAKS:** While unlikely, unestimable, or trivial claims stay off-balance-sheet, omitting probable, measurable, and meaningful obligations—or hiding parent-binding debt in unconsolidated entities—creates deceptive incognito leverage.
- **PROOF:** Enron unconsolidated subsidiary accounting fraud and GAAP/IFRS contingent liability recognition thresholds. ([source](https://en.wikipedia.org/wiki/Off-balance-sheet))

### `ACCT-019` — payroll_tax_liability
- **DON'T:** NEVER fail to remit withheld employee Medicare and Social Security deductions to tax authorities under the assumption that corporate business-entity status shields directors or officers.
- **WHEN (Context/Regime):** U.S. business entity obligated to collect and pay over required payroll deductions on behalf of employees.
- **WHY IT BREAKS:** Unpaid employee-side payroll deductions pierce entity insulation, triggering personal assessment of the Trust Fund Recovery Penalty directly against the business entity's directors or officers.
- **PROOF:** U.S. Trust Fund Recovery Penalty enforcement assessing personal tax penalties against directors or officers of business entities that failed to pay employee Medicare and Social Security deductions. ([source](https://en.wikipedia.org/wiki/Trust_Fund_Recovery_Penalty))

### `ACCT-020` — sales_tax_nexus
- **DON'T:** NEVER assume an out-of-state Internet or mail-order seller is exempt from collecting state sales or use tax solely because it lacks physical presence in the buyer's state.
- **WHEN (Context/Regime):** Interstate remote/electronic sales into U.S. states enforcing remote-seller sales/use tax statutes after June 21, 2018.
- **WHY IT BREAKS:** Wayfair abolished Quill's Dormant Commerce Clause physical-presence rule as "unsound and incorrect" in the Internet age, allowing states to compel out-of-state sellers without local stores, warehouses, or staff to collect and remit sales/use taxes.
- **PROOF:** South Dakota v. Wayfair, Inc., 585 U.S. 162 (2018) (5–4 Supreme Court decision overturning Quill Corp. v. North Dakota, 1992, following >20 state "kill Quill" laws and a 2017 GAO estimate of >$13B in uncollected state taxes). ([source](https://en.wikipedia.org/wiki/South_Dakota_v._Wayfair%2C_Inc.))

### `ACCT-021` — sec_non_gaap_reporting
- **DON'T:** NEVER present EBITDA in U.S. SEC securities registration statements or periodic filings without reconciling it directly to GAAP net income.
- **WHEN (Context/Regime):** Companies registering securities with the U.S. Securities and Exchange Commission (SEC) or filing periodic SEC reports that display EBITDA on or alongside an income statement.
- **WHY IT BREAKS:** Because the SEC does not recognize EBITDA as part of Generally Accepted Accounting Principles (GAAP), presenting un-reconciled EBITDA omits borrowing costs, taxes, and asset-depreciation charges and violates SEC periodic-reporting rules.
- **PROOF:** U.S. SEC requirement that companies registering securities with it and filing periodic reports reconcile non-GAAP EBITDA to GAAP net income. ([source](https://en.wikipedia.org/wiki/Earnings_before_interest%2C_taxes%2C_depreciation_and_amortization))

### `ACCT-022` — tax_compliance
- **DON'T:** NEVER cross from lawful tax avoidance into criminal tax evasion by underreporting earned income/profits/gains, overstating deductions, hiding funds in secret locations, or bribing officials.
- **WHEN (Context/Regime):** Corporate, trust, or individual tax reporting in self-assessing tax jurisdictions.
- **WHY IT BREAKS:** Unlike lawful tax avoidance using statutory provisions, deliberate misrepresentation of financial affairs creates illegal unreported "tax gap" liability and exposes taxpayers to criminal tax fraud prosecution.
- **PROOF:** Statutory distinction between legal tax avoidance and illegal tax evasion ("tax gap" unreported-income enforcement). ([source](https://en.wikipedia.org/wiki/Tax_evasion))

### `ACCT-023` — worker_classification_tax
- **DON'T:** NEVER misclassify statutory employees as independent contractors ("false self-employment") to evade U.S. employer payroll taxes or Fair Labor Standards Act (FLSA) obligations.
- **WHEN (Context/Regime):** U.S. employer-worker engagements governed jointly by federal IRS tax-treatment rules and the Fair Labor Standards Act (FLSA), or analogous international false self-employment regimes.
- **WHY IT BREAKS:** Misclassification omits mandatory payroll, Social Security, Medicare, and unemployment insurance tax remittances while breaching FLSA statutory status, creating uncollected tax exposure audited by the IRS and GAO.
- **PROOF:** Fair Labor Standards Act (FLSA) legal classification and U.S. Government Accountability Office (GAO) report documenting millions of dollars in uncollected IRS payroll, Social Security, Medicare, and unemployment insurance taxes from contractor misclassification. ([source](https://en.wikipedia.org/wiki/Independent_contractor-employee_distinction_in_the_United_States))

## Tier A — Repeated Empirical Failure Modes & Postmortems (16)

### `ACCT-024` — auditor_tenure_risk
- **DON'T:** DO NOT treat decades-long audit continuity from an incumbent external auditor as proof of financial-reporting integrity when whistleblower evidence and internal document leaks indicate systemic malpractice.
- **WHEN (Context/Regime):** Board, investor, or regulatory assessment of a long-tenured external auditor (Ernst & Young at Wirecard) amid sustained external fraud allegations.
- **WHY IT BREAKS:** Long-tenured audit relationships can fail to challenge persistent accounting malpractice across complex payment subsidiaries, delaying detection until multi-billion-euro losses trigger insolvency and criminal arrests.
- **PROOF:** Wirecard scandal scrutiny of longtime auditor Ernst & Young following 2019 Financial Times whistleblower/internal-document investigations and Wirecard's June 25, 2020 insolvency over €1.9 billion in missing funds. ([source](https://en.wikipedia.org/wiki/Wirecard_scandal))

### `ACCT-025` — bank_liquidity_risk
- **DON'T:** NEVER concentrate a leveraged investment bank's balance sheet in illiquid subprime mortgage exposures whose funding stability depends on unbroken credit-rating endorsements and short-term client retention.
- **WHEN (Context/Regime):** Major U.S. investment bank (e.g., fourth-largest, ~25,000 employees) operating across fixed-income, derivatives, and trading during a subprime mortgage crisis (2008).
- **WHY IT BREAKS:** Credit rating agency asset devaluations trigger simultaneous client exodus and stock-price collapse, stranding illiquid holdings and forcing Chapter 11 bankruptcy, global market contagion, and piecemeal division sell-offs.
- **PROOF:** Lehman Brothers Chapter 11 bankruptcy on September 15, 2008 (largest in U.S. history), triggered by subprime mortgage and illiquid-asset exposure, followed by global market collapse and division sales to Barclays and Nomura. ([source](https://en.wikipedia.org/wiki/Lehman_Brothers))

### `ACCT-026` — corporate_embezzlement_fraud
- **DON'T:** NEVER falsify corporate accounts to inflate share prices and siphon stolen corporate cash into concentrated, illiquid regional real estate.
- **WHEN (Context/Regime):** Founder- and director-dominated public outsourcing company diverting misappropriated funds into a regional real-estate market (Hyderabad, pre-2008).
- **WHY IT BREAKS:** Parking stolen corporate funds in local property ties concealment to regional real-estate liquidity; when the property market crashes, asset illiquidity exposes a direct trail back to the falsified corporate ledger and forces confession.
- **PROOF:** Satyam Computer Services scandal (India's largest corporate fraud until 2010), uncovered in late 2008 when the Hyderabad property market collapsed and confirmed by chairman Byrraju Ramalinga Raju's 2009 confession. ([source](https://en.wikipedia.org/wiki/Satyam_scandal))

### `ACCT-027` — corporate_fraud
- **DON'T:** NEVER conceal billions in debt from failed projects inside off-balance-sheet special purpose entities (SPEs) paired with aggressive mark-to-market accounting loopholes.
- **WHEN (Context/Regime):** Corporate capital-project reporting involving failing deals and unconsolidated SPE structures at publicly traded issuers.
- **WHY IT BREAKS:** Hiding project debt in SPEs masks true leverage and insolvency while inflating reported earnings until market confidence breaks, collapsing equity (Enron fell from $90.75/share in August 2000 to <$1 by November 2001) and forcing bankruptcy.
- **PROOF:** Enron Corporation Chapter 11 bankruptcy (December 2, 2001; $63.4B in assets) and $7.2B settlement of the $40B shareholder lawsuit. ([source](https://en.wikipedia.org/wiki/Enron_scandal))

### `ACCT-028` — cross_border_insolvency_governance
- **DON'T:** DO NOT assume foreign headquarters or local-market operations insulate a U.S.-listed company from U.S. bankruptcy oversight, class-action liability, or forced management replacement after financial fraud.
- **WHEN (Context/Regime):** Foreign-headquartered (Xiamen, China) corporation listed on a U.S. exchange (NASDAQ) facing verified revenue-inflation allegations.
- **WHY IT BREAKS:** U.S.-listed foreign issuers remain subject to exchange delisting, U.S. Chapter 15 cross-border insolvency proceedings, federal court settlement supervision, and forced replacement of accountable executives.
- **PROOF:** Luckin Coffee's June 29, 2020 NASDAQ delisting, February 2021 U.S. Chapter 15 bankruptcy filing, December 2021 Manhattan federal judge approval of $460M debt restructuring and class-action settlements, and 2022 top-management replacement. ([source](https://en.wikipedia.org/wiki/Luckin_Coffee))

### `ACCT-029` — earnings_management
- **DON'T:** NEVER use hyper-complex, novel recharacterizations of income, assets, or liabilities that follow the letter of accounting rules while subverting their spirit ("creative accounting").
- **WHEN (Context/Regime):** Preparing corporate financial statements with intent to steer reader interpretation using aggressive or "innovative" classifications.
- **WHY IT BREAKS:** Systematic misrepresentation via convoluted rule-bending blurs rapidly into outright financial and securities fraud, precipitating catastrophic investor repricing and market downturns once irregularities are exposed.
- **PROOF:** 2002 U.S. stock market downturn following accounting irregularity revelations at Enron and WorldCom (coined "creative accounting" / "Hollywood accounting" per David Ehrenstein on Mel Brooks' 1968 The Producers). ([source](https://en.wikipedia.org/wiki/Creative_accounting))

### `ACCT-030` — external_audit_verification
- **DON'T:** NEVER sign off on the financial statements of a payment processor with licensed banking subsidiaries without independently verifying the physical existence of reported cash and trust balances.
- **WHEN (Context/Regime):** External audits of blue-chip (DAX-index) payment processors and card-issuing groups operating licensed banking subsidiaries (Wirecard Bank AG) with international financial contracts.
- **WHY IT BREAKS:** Failing to independently verify reported balances enables multi-year fraudulent reporting to accumulate (€1.9B missing), ending in abrupt insolvency, criminal executive arrest, and auditor malpractice investigations.
- **PROOF:** Wirecard scandal (June 25, 2020 insolvency after €1.9 billion was revealed "missing," termination and arrest of CEO Markus Braun, and malpractice scrutiny of longtime auditor Ernst & Young). ([source](https://en.wikipedia.org/wiki/Wirecard_scandal))

### `ACCT-031` — fair_value_accounting
- **DON'T:** DO NOT rely exclusively on historical cost accounting for market-sensitive investment portfolios when current market prices diverge sharply.
- **WHEN (Context/Regime):** Accounting for financial assets and liabilities exposed to fluctuating market prices under U.S. GAAP fair-value principles.
- **WHY IT BREAKS:** Historical cost only summarizes past transactions and conceals real-time balance-sheet deterioration as market conditions shift, masking massive unrealized losses until insolvency erupts.
- **PROOF:** Orange County Bankruptcy (caused by failure to use mark-to-market accounting). ([source](https://en.wikipedia.org/wiki/Mark-to-market_accounting))

### `ACCT-032` — fair_value_accounting
- **DON'T:** NEVER apply mark-to-market fair-value accounting using over-optimistic cash-flow and earnings assumptions when market prices are unavailable, volatile, or backed by unreliable information.
- **WHEN (Context/Regime):** Valuing illiquid or long-term contracts lacking observable prices for identical or similar assets/liabilities where future income and expenses cannot be accurately valued.
- **WHY IT BREAKS:** Subjective, over-optimistic cash-flow forecasts inflate phantom balance-sheet assets and income, producing severe volatility and sudden collapse when actual cash flows fail to materialize.
- **PROOF:** Enron scandal, bankruptcy, and closure of Arthur Andersen. ([source](https://en.wikipedia.org/wiki/Mark-to-market_accounting))

### `ACCT-033` — financial_statement_fraud
- **DON'T:** NEVER record fraudulent balance-sheet entries to overstate assets and artificially inflate reported earnings in order to maintain a public company's stock price.
- **WHEN (Context/Regime):** Senior executives at a large U.S. public corporation (e.g., the second-largest U.S. long-distance telecom) facing pressure to sustain stock price across multi-year reporting cycles (1999–2002).
- **WHY IT BREAKS:** Overstating balance-sheet assets creates multi-billion-dollar ledger discrepancies that unravel under audit investigation, forcing corporate bankruptcy and resulting in multi-decade prison sentences for senior executives.
- **PROOF:** WorldCom scandal (discovered June 2002; >$3.8B fraudulent balance-sheet entries and >$11B asset overstatement; July 2002 bankruptcy; 25-year prison sentence for CEO Bernard Ebbers in 2005). ([source](https://en.wikipedia.org/wiki/WorldCom_scandal))

### `ACCT-034` — forensic_asset_tracing
- **DON'T:** DO NOT overlook regional property-market collapses or founder real-estate distress when investigating potential account falsification and cash diversion at founder-led companies.
- **WHEN (Context/Regime):** Forensic audits of public corporations whose founders or directors hold concentrated local property investments during a regional real-estate downturn (Hyderabad, late 2008).
- **WHY IT BREAKS:** External property-market crashes break the asset sink concealing siphoned corporate cash, exposing an unmistakable money trail back to falsified corporate financial statements.
- **PROOF:** Late-2008 Hyderabad property market collapse leaving a forensic trail back to Satyam Computer Services' falsified accounts and forcing chairman Byrraju Ramalinga Raju's 2009 confession. ([source](https://en.wikipedia.org/wiki/Satyam_scandal))

### `ACCT-035` — forensic_due_diligence
- **DON'T:** DO NOT assume that restricting all customer purchases to an online mobile app insulates falsified operational and financial figures from external forensic verification.
- **WHEN (Context/Regime):** Audit or market diligence of cashless, app-gated retail networks reporting rapid unit-economic growth.
- **WHY IT BREAKS:** External short-seller investigators can still compile empirical operational and financial dossiers that expose fabricated store-level revenue, collapsing management denials into formal fraud disclosures.
- **PROOF:** Muddy Waters Research's 2020 89-page investigative report on app-only Luckin Coffee, which forced Luckin to retract its denials and admit up to US$310 million in inflated 2019 sales revenue. ([source](https://en.wikipedia.org/wiki/Luckin_Coffee))

### `ACCT-036` — internal_audit_governance
- **DON'T:** DO NOT accept senior-executive earnings and balance-sheet representations at face value without empowering an independent internal audit unit to inspect underlying balance-sheet entries.
- **WHEN (Context/Regime):** Corporate governance and forensic review of large U.S. public issuers where the founder/CEO and senior executives direct financial reporting.
- **WHY IT BREAKS:** Senior-executive collusion can conceal multi-billion-dollar asset inflation across years unless an internal audit unit independently inspects raw balance-sheet entries to expose the misstatements.
- **PROOF:** WorldCom scandal June 2002 discovery by internal audit Vice President Cynthia Cooper's unit, which identified over $3.8 billion in fraudulent balance-sheet entries despite involvement by CEO Bernard Ebbers and senior executives. ([source](https://en.wikipedia.org/wiki/WorldCom_scandal))

### `ACCT-037` — regulatory_supervision
- **DON'T:** NEVER dismiss recurring early-stage accounting-malpractice allegations, whistleblower complaints, and leaked internal documents simply because a firm is a major index constituent holding a banking licence.
- **WHEN (Context/Regime):** National financial supervisory authorities (e.g., BaFin) overseeing a DAX-listed financial services provider with a licensed banking subsidiary (Wirecard Bank AG).
- **WHY IT BREAKS:** Prolonged watchdog inaction permits corrupt practices and fraudulent reporting to compound for years until press investigations with whistleblower evidence force disclosure of €1.9 billion in missing assets and sudden insolvency.
- **PROOF:** Wirecard scandal and regulatory failure of Germany's Federal Financial Supervisory Authority (BaFin) despite early-incorporation allegations and 2019 Financial Times investigations citing whistleblowers and internal documents before June 25, 2020 insolvency. ([source](https://en.wikipedia.org/wiki/Wirecard_scandal))

### `ACCT-038` — revenue_fabrication
- **DON'T:** NEVER fabricate or inflate top-line sales revenue to justify aggressive store-count expansion and surpass incumbent competitors in public equity markets.
- **WHEN (Context/Regime):** Hyper-growth U.S.-listed (NASDAQ) retail chain scaling rapidly beyond established incumbents (surpassing Starbucks store count in China by 2019).
- **WHY IT BREAKS:** Falsifying annual sales figures precipitates stock collapse, trading suspension, exchange delisting, Chapter 15 bankruptcy restructuring, executive firings, and hundreds of millions in class-action and debt settlements.
- **PROOF:** Luckin Coffee accounting scandal (April 2020 admission of up to US$310M inflated 2019 revenue; NASDAQ delisting on 29 June 2020; February 2021 Chapter 15 bankruptcy; December 2021 court approval of $460M debt restructuring and class-action settlements). ([source](https://en.wikipedia.org/wiki/Luckin_Coffee))

### `ACCT-039` — revenue_recognition
- **DON'T:** NEVER force more inventory through a distribution channel than downstream distributors can sell (trade loading / channel stuffing) to hit short-term revenue quotas.
- **WHEN (Context/Regime):** End-of-period sales pushes by management or poorly managed sales teams attempting to meet short-term quotas or inflate top-line sales.
- **WHY IT BREAKS:** Stuffing channels beyond true sell-through capacity artificially inflates current sales at the expense of future demand, harming long-term company performance once saturated distributors halt orders or return unsold stock.
- **PROOF:** Corporate channel stuffing / trade loading practices documented in financial reporting enforcement. ([source](https://en.wikipedia.org/wiki/Channel_stuffing))
