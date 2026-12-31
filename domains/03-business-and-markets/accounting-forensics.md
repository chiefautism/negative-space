# Corporate Accounting & Tax Audits (`121` constraints)

> WorldCom CapEx fraud, Repo 105, §6672 payroll liability, Wayfair & 1099s  
> Pillar: [Business, Finance, Sales & Law](README.md) · [Root](../../README.md)

## Tier S — Hard Laws, Proofs, Filings, Recalls, Exploits & Precedents (85)

### `ACCT-040` — opex_to_capex_reclassification_fraud (`PRIMARY`)
- **DON'T:** NEVER reclassify recurring operating costs that have historically been expensed as capital expenditures to disguise declining operating performance across fiscal quarters.
- **WHEN:** During quarterly or annual close when core operating performance is declining and management seeks to keep current-period costs off the income statement.
- **WHY:** Treating historically recorded operating costs as capital expenditures removes recurring expenses from current-period earnings across consecutive fiscal quarters, artificially masking deteriorating operating performance and exposing corporate officers to criminal conspiracy and securities fraud convictions.
- **PROOF:** United States v. Bernard J. Ebbers, 458 F.3d 110 (2d Cir. 2006) (WorldCom CEO treated hundreds of millions of dollars of historically recorded operating costs as capital expenditures from Q4 2000 through Q1 2002; jury convicted on nine counts and imposed a 25-year prison sentence). ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `ACCT-041` — securitization_lease_model_validation (`PRIMARY`)
- **DON'T:** DO NOT rely on unverified custom financial models to project income and expense across multi-year auto lease securitization transactions without independent model-logic verification.
- **WHEN:** When booking periodic income and expense from structured auto lease securitization pools over multi-year reporting periods.
- **WHY:** Accounting errors embedded in a predictive securitization cash-flow model compound silently across every reporting period the pools remain active, distorting cumulative earnings over multiple years and forcing a retroactive multi-year restatement of operating results once discovered.
- **PROOF:** Merzin v. Provident Financial Group, Inc., 311 F. Supp. 2d 674 (S.D. Ohio 2004) (March 5, 2003 restatement of 1997 through 2002 operating results caused by accounting errors in a financial model created to predict income and expense on nine auto lease securitization transactions). ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `ACCT-042` — lease_classification_income_timing_restatement (`PRIMARY`)
- **DON'T:** NEVER dismiss an improper lease classification on securitized auto leases as inconsequential merely because it shifts income timing rather than reducing total lifetime income.
- **WHEN:** When reviewing lease classification on securitized auto lease portfolios across multi-year financial reporting windows.
- **WHY:** Even when misclassifying leases only shifts the timing of income recognition without lowering total lifetime income, rectifying the classification retroactively eliminates tens of millions of dollars of previously reported earnings across prior periods, triggering material restatements and securities fraud claims.
- **PROOF:** Merzin v. Provident Financial Group, Inc., 311 F. Supp. 2d 674 (S.D. Ohio 2004) (April 15, 2003 second restatement correcting auto lease classification reduced reported income by $44.4 million for the eight-year period from 1994 through 2002 despite management characterizing the error as a timing shift rather than an income reduction). ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `ACCT-043` — litigation_contingency_footnote_bankruptcy_lag (`PRIMARY`)
- **DON'T:** DO NOT treat management and legal counsel's 'more likely than not' non-recovery footnote opinion and an unqualified audit report as sufficient protection against catastrophic loss from pending fraud or rescission suits.
- **WHEN:** During audit sign-off or investment underwriting of a company facing active fraud and rescission litigation whose potential trial verdict exceeds balance-sheet liquidity.
- **WHY:** A preliminary 'more likely than not' non-recovery assessment in a financial statement footnote—even when accompanied by an unqualified audit report and independent investor legal diligence—does not prevent an adverse trial verdict from forcing the issuer into federal bankruptcy years before an appellate reversal can overturn the judgment.
- **PROOF:** Sioux, Ltd. v. Coopers & Lybrand (5th Cir. Sept. 20, 1990) (Footnote 8 of Rapada Corp.'s October 31, 1980 statements opined management and counsel believed plaintiffs would more likely than not fail in the Ratner fraud/rescission litigation and Coopers & Lybrand issued an unqualified audit report; $5.6 million VC investors suffered insolvency losses when an April 1982 $13 million jury verdict drove Rapada into federal bankruptcy before the 5th Circuit reversed the judgment in Ratner v. Sioux Natural Gas Corp., 770 F.2d 512 (5th Cir. 1985)). ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `ACCT-044` — broker_dealer_interpartnership_audit (`PRIMARY`)
- **DON'T:** NEVER issue a clean audit opinion on a registered broker-dealer without auditing its interpartnership account with an affiliated unregistered investment vehicle.
- **WHEN:** When an audited registered broker-dealer maintains an interpartnership account or funds flow with a related unregistered investment vehicle and a commonly controlled investment advisor.
- **WHY:** Auditing only the regulated broker-dealer while leaving the interpartnership account with an unregistered affiliate unexamined allows multi-entity fraudsters to conceal a Ponzi scheme across entity boundaries for over a decade (1996–2009) behind an unqualified audit opinion, exposing the auditor to § 10(b) and aiding-and-abetting litigation even where the pleaded audit omissions are ultimately characterized as negligent 'shoddy' auditing rather than scienter-level recklessness.
- **PROOF:** Iowa Public Employees' Retirement System v. Deloitte & Touche LLP (S.D.N.Y. 2013-09-27, denying reconsideration of 919 F. Supp. 2d 321): Paul Greenwood and Stephen Walsh ran a multimillion-dollar Ponzi scheme (1996–2009) using registered broker-dealer WG Trading Company, LP (WGTC), registered investment advisor Westridge Capital Management, Inc. (WCM), and unregistered investment vehicle WG Trading Investors, L.P. (WGTI), while auditor Deloitte & Touche issued a clean opinion on WGTC without auditing the WGTC–WGTI interpartnership account. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `ACCT-045` — debt_classification (`PRIMARY`)
- **DON'T:** NEVER classify revolving credit borrowings as long-term debt when the credit agreement pairs a subjective acceleration clause with a traditional lock-box arrangement, even if stated maturity or automatic renewal extends beyond 12 months.
- **WHEN:** Classifying revolving credit facility balances on the consolidated balance sheet where cash receipts sweep through a lock-box and the lender holds a subjective acceleration clause.
- **WHY:** Under US GAAP (ASC 470-10-45-5), combining a subjective acceleration clause with a lock-box arrangement that automatically applies customer remittances to pay down the revolver makes the obligation effectively callable on demand, forcing short-term debt classification and triggering Item 4.02 non-reliance even when total liabilities, net income, equity, and cash flows are unchanged.
- **PROOF:** Star Equity Holdings, Inc. (CIK 0000707388, Form 8-K filed 2021-03-29) restated all periods from March 31, 2019 onward after reclassifying its Sterling National Bank revolver (maturing March 2024) and EdgeBuilder/Glenbrook Gerber Finance revolver (automatic annual renewal) from long-term to short-term debt due to paired subjective acceleration clauses and lock-box requirements. ([source](https://www.sec.gov/Archives/edgar/data/707388/000092189521000879/form8k09271004_03302021.htm))

### `ACCT-046` — equity_investment_measurement (`PRIMARY`)
- **DON'T:** NEVER route unrealized gains or losses on equity securities into Other Comprehensive Income (OCI) instead of Net Income merely because the shares sit in a third-party trust account under a contractual sale lock-up.
- **WHEN:** Accounting for mark-to-market fair value changes on equity investments subject to transfer lock-ups or held in third-party escrow/trust accounts under ASU 2016-01 (ASC 321 / Subtopic 825-10).
- **WHY:** ASU 2016-01 eliminated available-for-sale OCI treatment for equity investments; contractual lock-ups and external trust custody do not exempt the investment from fair-value-through-net-income recognition, so booking unrealized swings to OCI misstates net income (loss) and forces an Item 4.02 restatement despite zero impact on cash or liquidity.
- **PROOF:** Black Ridge Oil & Gas, Inc. (CIK 0001490161, Form 8-K filed 2020-05-15) restated its FY2019 Form 10-K and Q3 2019 Form 10-Q under ASU 2016-01 (Subtopic 825-10) after auditor M&K CPAS, PLLC determined that unrealized gains/losses on Allied Esports Entertainment, Inc. shares held in a Continental Stock trust account under lock-up until August 2020 had to be recognized in net income rather than OCI. ([source](https://www.sec.gov/Archives/edgar/data/1490161/000168316820001630/brog_8k.htm))

### `ACCT-047` — cash_flow_statement_classification (`PRIMARY`)
- **DON'T:** NEVER net losses on the disposal of assets against capital expenditure cash outflows in Investing Activities instead of adding those non-cash losses back in Operating Activities on the Statement of Cash Flows.
- **WHEN:** Preparing the indirect-method Consolidated Statement of Cash Flows for a period containing fixed-asset disposals and capital expenditures.
- **WHY:** A loss on disposal is a non-cash charge embedded in net income, not an investing cash inflow or CapEx reduction; subtracting it from investing CapEx outflows simultaneously understates investing cash outflows and overstates operating cash outflows (or understates operating cash inflows), triggering an Item 4.02 restatement even with zero impact on ending cash or the income statement.
- **PROOF:** BRC Inc. (CIK 0001891101, Form 8-K filed 2024-03-06) declared non-reliance on its Q3 2023 Form 10-Q because reporting asset disposal losses as a reduction to capital expenditure cash outflows overstated cash used in operating activities and understated cash used in investing activities by $4.4 million for the nine months ended September 30, 2023. ([source](https://www.sec.gov/Archives/edgar/data/1891101/000114036124011734/ef20023446_8k.htm))

### `ACCT-048` — cash_flow_noncash_capex (`PRIMARY`)
- **DON'T:** NEVER apply unverified accrual-subtraction formulas for non-cash capital expenditures in the cash flow bridge without reconciling unpaid PP&E additions directly between Investing CapEx and Operating working capital.
- **WHEN:** Adjusting Consolidated Statement of Cash Flows operating and investing sections for capital expenditures accrued in accounts payable or accrued liabilities at period end.
- **WHY:** Miscalculating the change in unpaid capital expenditures fails to strip non-cash CapEx out of Investing Activities and misstates the Accounts Payable working-capital adjustment in Operating Activities by an equal and offsetting amount, distorting Operating Cash Flow and Free Cash Flow metrics while leaving total cash unchanged.
- **PROOF:** BRC Inc. (CIK 0001891101, Form 8-K filed 2024-03-06) restated its Q3 2023 Form 10-Q cash flow statement after discovering that an incorrect calculation method for the non-cash portion of capital expenditures overstated cash used in operating activities and understated cash used in investing activities by approximately $2.3 million. ([source](https://www.sec.gov/Archives/edgar/data/1891101/000114036124011734/ef20023446_8k.htm))

### `ACCT-049` — cash_flow_fx_reconciliation (`PRIMARY`)
- **DON'T:** NEVER park unrealized foreign-exchange gains and losses inside the bottom 'Effect of exchange rate changes on cash' cash-flow line instead of reconciling them within 'Net cash flows used in operating activities'.
- **WHEN:** Preparing consolidated statements of cash flows under the indirect method when subsidiaries or monetary balances generate unrealized foreign currency remeasurement gains or losses.
- **WHY:** Only the translation effect of exchange rate changes on cash and cash equivalents held in foreign currencies belongs in the bottom cash-reconciliation line; non-cash unrealized FX transaction/remeasurement gains and losses included in net loss must be reversed inside Operating Activities, or Operating Cash Flow is materially misstated even though ending cash and the balance sheet are unaffected.
- **PROOF:** SmartKem, Inc. (CIK 0001817760, Form 8-K filed 2022-08-15) issued an Item 4.02 non-reliance notice covering its FY2021 Form 10-K and Form 10-Qs from March 31, 2021 through March 31, 2022 because placing unrealized FX gains/losses in 'Effect of exchange rate changes on cash' instead of operating cash flows overstated net cash used in operating activities across every period. ([source](https://www.sec.gov/Archives/edgar/data/1817760/000110465922091420/tm2223484-1_8k.htm))

### `ACCT-050` — consolidation_intercompany_eliminations (`PRIMARY`)
- **DON'T:** NEVER skip intercompany elimination entries on the Consolidated Statement of Operations on the rationale that offsetting revenue and cost-of-sales errors leave Net Income and EPS unchanged.
- **WHEN:** Consolidating parent and subsidiary income statements where entities buy and sell inventory or services across consolidated group members.
- **WHY:** Materiality under SEC Staff Accounting Bulletin No. 99 is evaluated line-by-line and quantitatively/qualitatively on top-line revenue and gross margin metrics, not solely on bottom-line net income; failing to eliminate intra-group sales against cost of sales artificially inflates revenue and distorts gross margin percentages, forcing an Item 4.02 restatement.
- **PROOF:** Coffee Holding Co., Inc. (CIK 0001007019, Form 8-K filed 2023-01-25) declared non-reliance on its FY2020 financial statements (included in its FY2021 Form 10-K) and filed a Form 10-K/A restatement after missed intercompany eliminations overstated both net sales and cost of sales by approximately $8.3 million, despite zero impact on net income, EPS, balance sheet, equity, or cash flows. ([source](https://www.sec.gov/Archives/edgar/data/1007019/000149315223002481/form8-k.htm))

### `ACCT-051` — equity_issuance_costs (`PRIMARY`)
- **DON'T:** NEVER capitalize or net general operating costs against equity proceeds as stock issuance costs when issuing convertible preferred stock.
- **WHEN:** Allocating legal, advisory, or administrative expenditures incurred alongside a convertible preferred stock financing on interim or annual financial statements.
- **WHY:** Only specific incremental costs directly attributable to a successful equity offering may reduce additional paid-in capital/proceeds; classifying ongoing or non-incremental expenses as issuance costs shifts period expenses off the income statement into equity, understating operating loss and triggering an Item 4.02 restatement despite zero change in cash.
- **PROOF:** Titan Pharmaceuticals, Inc. (CIK 0000910267, Form 8-K filed 2024-04-01) issued an Item 4.02 non-reliance notice on its Q3 2023 Form 10-Q after year-end audit review revealed $406,000 had been inappropriately classified as equity issuance costs for Series AA Convertible Preferred Stock instead of operating expense for the three- and nine-month periods ended September 30, 2023. ([source](https://www.sec.gov/Archives/edgar/data/910267/000182912624002106/titanpharma_8k.htm))

### `ACCT-052` — rd_prepaid_cutoff (`PRIMARY`)
- **DON'T:** NEVER expense upfront vendor or clinical service payments immediately into R&D during quarterly closes without testing whether future economic benefits require Prepaid Asset capitalization.
- **WHEN:** Recording R&D vendor retainers, clinical trial deposits, or advance service billings during interim quarterly closes before goods are delivered or services performed.
- **WHY:** Cash disbursement does not govern expense recognition under accrual GAAP; expensing unconsumed advances front-loads R&D burn into earlier quarters and understates current/other assets on the balance sheet, forcing multi-quarter Item 4.02 restatements at year-end audit even when ending cash is identical.
- **PROOF:** Annovis Bio, Inc. (CIK 0001477845, Form 8-K filed 2023-03-06) declared non-reliance on all three 2022 Form 10-Q filings (March 31, June 30, and September 30, 2022) after its year-end close revealed material amounts had been expensed as R&D that should have been classified as prepaid assets and other assets. ([source](https://www.sec.gov/Archives/edgar/data/1477845/000110465923029078/tm238624d1_8k.htm))

### `ACCT-053` — investment_impairment_timing (`PRIMARY`)
- **DON'T:** NEVER defer an investment impairment charge to the current fiscal year when investee financial deterioration and growth shortfalls already evidenced impairment in an earlier audited period.
- **WHEN:** Evaluating an equity or cost-method investment for impairment after observing slower-than-expected growth or financial distress at the investee.
- **WHY:** Recording a catch-up impairment in the period management finally writes off the asset violates period cutoff when objective indicators of other-than-temporary impairment existed earlier, corrupting both the historical year's earnings and the current year's earnings (creating a false swing across periods) and triggering a material weakness and Item 4.02 restatement.
- **PROOF:** Central Vermont Public Service Corp (CIK 0000018808, Form 8-K filed 2006-03-14) had to restate its FY2004 Form 10-K and revise its 2005 earnings release after determining that its subsidiary Eversant's Q4 2005 impairment of its remaining $1.4 million investment in The Home Service Store, Inc. ($0.8 million after-tax) should have been recorded in 2002, shifting $0.8 million of earnings from 2002 to 2005. ([source](https://www.sec.gov/Archives/edgar/data/18808/000001880806000036/fnl8k.htm))

### `ACCT-054` — balance_sheet_and_cash_flow_classification (`PRIMARY`)
- **DON'T:** NEVER dismiss long-term-to-short-term debt and deferred-tax balance sheet reclassifications or investing cash-flow misclassifications as immaterial solely because debt covenants remain unbroken.
- **WHEN:** Assessing materiality of current-versus-noncurrent debt, deferred tax, and available-for-sale securities cash flow misclassifications across comparative 10-K periods.
- **WHY:** Working capital ratios, current liquidity metrics, and investing cash flow composition are primary decision inputs for investors independent of technical loan-covenant default thresholds; shifting $10.8M+ between long-term and short-term obligations distorts liquidity analysis and mandates restatement alongside material weakness disclosure.
- **PROOF:** Central Vermont Public Service Corp (CIK 0000018808, Form 8-K filed 2006-03-14) restated its 2004 balance sheet and 2003-2004 cash flow statements to reclassify $10.8 million of long-term debt to short-term, ~$3.0 million of deferred income taxes from long-term to short-term, and available-for-sale securities within investing cash flows, even after determining debt covenants were unaffected. ([source](https://www.sec.gov/Archives/edgar/data/18808/000001880806000036/fnl8k.htm))

### `ACCT-055` — lease_accounting_asc842 (`PRIMARY`)
- **DON'T:** NEVER omit right-of-use (ROU) assets and corresponding lease liabilities for operating office leases from the year-end balance sheet under ASC 842.
- **WHEN:** Closing annual or interim financial statements under ASC 842 while occupying leased office or commercial space under a multi-period lease agreement.
- **WHY:** Leaving operating lease commitments off-balance-sheet understates both total assets (ROU asset) and total liabilities (lease liability) and invalidates MD&A liquidity and contractual-obligation disclosures, forcing an Item 4.02 restatement even though operating cash flows and cash balances are unaffected.
- **PROOF:** Veroni Brands Corp. (CIK 0001693690, Form 8-K filed 2021-08-19) was advised by auditor M&K CPA, PLLC to restate its FY2019 Form 10-K and Q1 2020 Form 10-Q after failing to record the right-of-use asset and lease liability for its office lease at 2275 Half Day Road in 2019. ([source](https://www.sec.gov/Archives/edgar/data/1693690/000149315221020659/form8-k.htm))

### `ACCT-056` — debt_to_equity_conversion_cutoff (`PRIMARY`)
- **DON'T:** NEVER book the conversion of a convertible promissory note into common stock in the prior fiscal year before the legal conversion event actually occurs in the subsequent period.
- **WHEN:** Recording debt extinguishments or promissory note conversions into common shares near fiscal year-end or quarter-end.
- **WHY:** Backdating a subsequent-period debt-to-equity conversion into the prior balance sheet date prematurely extinguishes notes payable and artificially inflates stockholders' equity and share count as of year-end, distorting solvency and leverage ratios across both the prior 10-K and subsequent 10-Q.
- **PROOF:** Veroni Brands Corp. (CIK 0001693690, Form 8-K filed 2021-08-19) restated its FY2019 Form 10-K and Q1 2020 Form 10-Q because it erroneously recorded the conversion of a promissory note into common stock in 2019 when the conversion actually took place in early 2020. ([source](https://www.sec.gov/Archives/edgar/data/1693690/000149315221020659/form8-k.htm))

### `ACCT-057` — loan_system_cutover_controls (`PRIMARY`)
- **DON'T:** NEVER go live with a new loan management system across quarterly closes without parallel-testing the allowance for bad debts and uncollectible-interest calculation rules against legacy accounting outputs.
- **WHEN:** Migrating consumer credit or installment-loan subledgers to a new loan management system during an active SEC reporting year.
- **WHY:** Defects in subledger uncollectible-interest reversal and bad-debt allowance formulas simultaneously corrupt top-line finance-charge revenue and bad-debt expense across multiple interim periods, forcing Item 4.02 non-reliance on previously issued 10-Qs and earnings releases even when cash flow statements are unaffected.
- **PROOF:** Conn's, Inc. (CIK 0001223389, Form 8-K filed 2020-04-14) declared Item 4.02 non-reliance on its three- and nine-month interim financials ended October 31, 2019 after year-end close with Ernst & Young LLP uncovered errors in finance charges/other revenues and provision for bad debts caused by an allowance-for-bad-debts and uncollectible-interest bug in its newly implemented loan management system. ([source](https://www.sec.gov/Archives/edgar/data/1223389/000122338920000015/a8-k13120earningsrelease.htm))

### `ACCT-058` — sec_filing_audit_compliance (`PRIMARY`)
- **DON'T:** NEVER file required year-end annual financial statements marked as unaudited or without completed audit sign-off, regardless of filing-deadline pressure.
- **WHEN:** Submitting annual Form 10-K or year-end financial statements required under Exchange Act reporting rules.
- **WHY:** Year-end financial statements lacking required independent audit examination are legally deficient under SEC reporting rules and cannot be relied upon by investors, automatically signaling a material weakness in disclosure controls and internal control over financial reporting (ICFR) and mandating Item 4.02 non-reliance and amended filings.
- **PROOF:** Vortex Blockchain Technologies, Inc. (CIK 0001577882, Form 8-K filed 2020-06-22) was advised by M&K CPAS, PLLC to restate reports covering December 31, 2018 through December 31, 2019 because required audited year-end reports had been erroneously filed as unaudited alongside misclassified depreciable assets and equity, resulting in ineffective ICFR and disclosure controls. ([source](https://www.sec.gov/Archives/edgar/data/1577882/000157788220000014/vortex8knonreliance_8k.htm))

### `ACCT-059` — convertible_debt_derivatives (`PRIMARY`)
- **DON'T:** NEVER omit fair-value measurement and separate classification for warrants and embedded derivative features on convertible debt on the assumption that non-cash adjustments leave cash and total assets untouched.
- **WHEN:** Accounting for convertible debt issuances that include attached warrants or embedded conversion/redemption features requiring bifurcation and fair-value measurement under ASC 815 / ASC 480.
- **WHY:** Failing to bifurcate and mark warrants and embedded derivatives to fair value misstates debt discount amortization, derivative liabilities, stockholders' equity, and non-operating fair-value gain/loss in the income statement; zero impact on cash or total assets does not prevent materiality or an Item 4.02 restatement alongside a material weakness in disclosure controls.
- **PROOF:** iCoreConnect Inc. (CIK 0001906133, Form 8-K filed 2025-05-30) declared Item 4.02 non-reliance on its September 30, 2024 Form 10-Q after audit discussions with Marcum LLP confirmed it had to restate to fair-value and classify warrant and embedded derivative features on its convertible debt, even though cash, cash equivalents, and total assets were unchanged. ([source](https://www.sec.gov/Archives/edgar/data/1906133/000147793225004246/icct_8k.htm))

### `ACCT-060` — spac_temporary_equity_classification (`PRIMARY`)
- **DON'T:** NEVER classify any portion of SPAC IPO or overallotment redeemable common stock as permanent equity based on a charter's $5,000,001 minimum net tangible assets threshold.
- **WHEN:** Accounting for SPAC public common stock subject to possible redemption upon future events outside the issuer's control under ASC 480-10-S99.
- **WHY:** Because redemption is triggered by events outside the SPAC's control, ASC 480-10-S99 requires 100% of redeemable shares to be carried in temporary equity at redemption value; excluding a charter net-tangible-asset slice misstates permanent vs. mezzanine equity, APIC, and accumulated deficit, invalidating the IPO balance sheet and subsequent 10-Qs.
- **PROOF:** Global Consumer Acquisition Corp (CIK 0001846288, SEC Form 8-K filed 2021-11-24) restated its June 28, 2021 balance sheet and June 30, 2021 Form 10-Q after initially carving out permanent equity under its $5,000,001 charter threshold instead of recording all redeemable shares in temporary equity against APIC, accumulated deficit, and common stock. ([source](https://www.sec.gov/Archives/edgar/data/1846288/000110465921143642/tm2133749d1_8ka.htm))

### `ACCT-061` — spac_eps_allocation (`PRIMARY`)
- **DON'T:** NEVER reclassify SPAC redeemable common shares from permanent equity to temporary equity without recalculating and reallocating net income or loss in EPS across share classes.
- **WHEN:** Restating or adjusting balance sheet equity classification between permanent equity and ASC 480-10-S99 temporary equity for redeemable SPAC shares.
- **WHY:** Changing redeemable common stock to temporary equity alters the contractual participation rights and two-class/proportional earnings allocation mechanics; leaving historical EPS unadjusted leaves reported net income or loss per share misallocated across classes even though net income itself did not change.
- **PROOF:** Global Consumer Acquisition Corp (CIK 0001846288, SEC Form 8-K filed 2021-11-24) was forced to restate its earnings per share calculation to allocate net income (loss) proportionally evenly in connection with reclassifying its redeemable common stock to temporary equity. ([source](https://www.sec.gov/Archives/edgar/data/1846288/000110465921143642/tm2133749d1_8ka.htm))

### `ACCT-062` — spv_debt_omission (`PRIMARY`)
- **DON'T:** NEVER omit a subsidiary or special-purpose vehicle note obligation from consolidated liabilities when its governing agreement or amendment establishes a prior effective interest accrual date.
- **WHEN:** Consolidating SPVs or executing debt amendments where contractual interest accrual dates back to an earlier fiscal period.
- **WHY:** Effective interest commencement signals an existing substantive obligation in that prior period; omitting the SPV note understates consolidated debt and accrued interest expense across all intervening audited periods and invalidates registration statement financials under Item 4.02.
- **PROOF:** Allarity Therapeutics, Inc. (ALLR, CIK 0001860657, SEC Form 8-K filed 2022-04-18) concluded that a note accruing interest effective April 6, 2018 should have been recorded as a liability of OV-SPV2 in 2018, forcing restatement of its 2019 and 2020 audited financials in its Form S-1 and triggering an additional ICFR material weakness. ([source](https://www.sec.gov/Archives/edgar/data/1860657/000121390022020426/ea158533-8k_allarity.htm))

### `ACCT-063` — deferred_tax_valuation_allowance (`PRIMARY`)
- **DON'T:** NEVER understate the valuation allowance against deferred tax assets arising from net operating losses without robust positive realizability evidence.
- **WHEN:** Evaluating recoverability of deferred tax assets (DTAs) from net operating losses (NOLs) in loss-making entities during annual audits or Form S-1 filings.
- **WHY:** Over-optimistic DTA realizability assumptions leave the valuation allowance too low, artificially inflating net deferred tax assets and understating income tax expense; once audit scrutiny overturns the forecast, multi-year audited financial statements become non-reliant and ICFR fails.
- **PROOF:** Allarity Therapeutics, Inc. (ALLR, CIK 0001860657, SEC Form 8-K filed 2022-04-18) determined that its valuation allowance on deferred tax assets relating to net operating losses was understated in 2019 and 2020, contributing to non-reliance on two years of audited consolidated financial statements. ([source](https://www.sec.gov/Archives/edgar/data/1860657/000121390022020426/ea158533-8k_allarity.htm))

### `ACCT-064` — warrant_liability_materiality (`PRIMARY`)
- **DON'T:** NEVER treat equity-versus-liability misclassification of warrants measured at fair value as immaterial solely because cash, marketable securities, and cash runway are unaffected.
- **WHEN:** Evaluating materiality of misclassified equity-linked warrants that require mark-to-market liability remeasurement at each balance sheet date.
- **WHY:** Non-cash mark-to-market swings on liability-classified warrants directly distort total liabilities, shareholders' equity, and non-operating fair-value gain/loss on the income statement; zero impact on cash or liquidity runway does not prevent an Item 4.02 non-reliance determination across every affected 10-K and 10-Q.
- **PROOF:** Unity Biotechnology, Inc. (UBX, CIK 0001463361, SEC Form 8-K filed 2024-03-20) had to restate five periods (FY 2022 Form 10-K and Q3 2022, Q1 2023, Q2 2023, Q3 2023 Form 10-Qs) because August 2022 warrants were misclassified as equity rather than fair-value liabilities, even though cash balances and Q3 2025 cash runway were completely unchanged. ([source](https://www.sec.gov/Archives/edgar/data/1463361/000095017024034175/ubx-20240319.htm))

### `ACCT-065` — stock_award_timing_and_disclosures (`PRIMARY`)
- **DON'T:** NEVER issue interim Form 10-Q financial statements with unverified stock award grant timing or valuation inputs or omit required stock option disclosures.
- **WHEN:** Preparing quarterly Form 10-Q financial statements and footnotes for periods containing new or modified equity-based compensation awards.
- **WHY:** Incorrect grant-date timing alters the underlying fair-value measurement date for stock-based compensation expense, while omitted option disclosures violate GAAP footnote completeness; together they render interim filings materially misleading and perpetuate ICFR material weaknesses.
- **PROOF:** PreAxia Health Care Payment Systems Inc. (PAXH, CIK 0001350156, SEC Form 8-K filed 2026-04-21) declared non-reliance on its Q1 Form 10-Q for the three months ended August 31, 2025 due to material errors in stock award valuation and timing plus missing option disclosures, continuing its reported material weakness in ICFR. ([source](https://www.sec.gov/Archives/edgar/data/1350156/000107997326000518/paxh_8k.htm))

### `ACCT-066` — sec_filing_delisting_cascade (`PRIMARY`)
- **DON'T:** NEVER rely on a Form 12b-25 late-filing notice to protect exchange listing compliance when an open Item 4.02 accounting review prevents timely Form 10-Q filing.
- **WHEN:** Managing SEC periodic reporting deadlines while an Item 4.02 non-reliance review or restatement investigation remains unresolved at quarter-end.
- **WHY:** Form 12b-25 grants only a brief fixed extension (5 calendar days for a 10-Q), which forensic accounting reviews routinely exceed; missing the extended deadline automatically breaches exchange timely-filing covenants (e.g., Nasdaq Rule 4310(c)(14)) and forces delisting deficiency notices and extension hearings.
- **PROOF:** Ixia (CIK 0001120295, SEC Form 8-K filed 2006-11-13) disclosed that its ongoing Item 4.02(a) accounting review prevented filing its Q3 2006 Form 10-Q by November 9, 2006 or even within the Form 12b-25 grace window ending November 14, 2006, triggering anticipated Nasdaq Marketplace Rule 4310(c)(14) delisting proceedings. ([source](https://www.sec.gov/Archives/edgar/data/1120295/000095012406006799/v25163e8vk.htm))

### `ACCT-067` — billing_code_revenue_controls (`PRIMARY`)
- **DON'T:** NEVER transition medical or diagnostic billing to a new billing code without re-engineering and testing revenue recognition and liability accrual controls for the new billing mechanics.
- **WHEN:** Implementing new healthcare/diagnostic billing practices or transitioning assays to a new Proprietary Laboratory Analyses (PLA) code.
- **WHY:** A billing code change alters payer reimbursement rates, collection expectations, and refund/payback obligations; legacy revenue recognition controls lack the precision to capture revised variable consideration and payer liabilities, simultaneously inflating AR/revenue and suppressing other liabilities.
- **PROOF:** Exagen Inc. (XGN, CIK 0001274737, SEC Form 8-K filed 2022-11-14) overstated revenue by $1.4 million and accounts receivable by $0.9 million while understating other liabilities by $0.5 million in its June 30, 2022 Form 10-Q due to inadequate control precision during its transition to the PLA billing code for AVISE CTD. ([source](https://www.sec.gov/Archives/edgar/data/1274737/000127473722000070/exdx-20221114.htm))

### `ACCT-068` — multi_offering_warrant_classification (`PRIMARY`)
- **DON'T:** NEVER default warrants issued across heterogeneous equity offerings to permanent equity classification without per-issuance liability and fair-value remeasurement testing.
- **WHEN:** Accounting for warrants bundled into repeated common public offerings and preferred registered direct offerings across multiple quarters.
- **WHY:** Different offering structures introduce distinct settlement, anti-dilution, or fundamental-transaction clauses that preclude equity classification; applying a blanket equity template across deals causes compounding balance-sheet and fair-value remeasurement errors across consecutive 10-Ks and 10-Qs.
- **PROOF:** Agile Therapeutics Inc. (AGRX, CIK 0001261249, SEC Form 8-K filed 2023-02-27) had to restate FY 2021 and Q1-Q3 2022 financial statements after improperly recording warrants as equity across three distinct offerings: an October 2021 common stock public offering, a March 2022 preferred stock registered direct offering, and a July 2022 common stock public offering. ([source](https://www.sec.gov/Archives/edgar/data/1261249/000155837023002116/agrx-20230223x8k.htm))

### `ACCT-069` — subsidiary_rollforward_tieout (`PRIMARY`)
- **DON'T:** NEVER finalize or file interim Form 10-Q financial statements when a subsidiary's trial balance undistributed profits roll-forward fails to reconcile to the prior audited year-end balance.
- **WHEN:** Consolidating foreign or operating subsidiaries' interim trial balances following the close of an audited fiscal year.
- **WHY:** If a subsidiary's beginning retained earnings/undistributed profits do not tie exactly to the prior audited ending balance, prior-period adjustments, unposted audit entries, or local ledger drift leak into current-year equity and operations, corrupting both the balance sheet and statement of operations.
- **PROOF:** Fortune Valley Treasures, Inc. (FVTI, CIK 0001626745, SEC Form 8-K filed 2025-01-13) declared non-reliance on its March 31, 2024 and June 30, 2024 Form 10-Qs after discovering trial balance discrepancies including an undistributed profits mismatch at subsidiary Dongguan Fusheng Drinking Water Co., Ltd. relative to December 31, 2023 audited ending balances. ([source](https://www.sec.gov/Archives/edgar/data/1626745/000149315225001916/form8-k.htm))

### `ACCT-070` — lease_straightline_cutoff (`PRIMARY`)
- **DON'T:** NEVER recognize full monthly lease revenue or expense direct costs upfront in the billing month for mid-month leases solely because early termination does not entitle the lessee to a refund.
- **WHEN:** Recognizing revenue and direct costs on month-to-month equipment leases commencing throughout a calendar month under ASC 840 or ASC 842.
- **WHY:** Contractual entitlement to the full monthly payment regardless of early termination does not accelerate the lease service period; both ASC 840 and ASC 842 mandate straight-line (daily pro-rata) recognition of lease revenue and matching deferral of direct costs across month-end.
- **PROOF:** Viemed Healthcare, Inc. (VMD, CIK 0001729149, SEC Form 8-K filed 2020-03-03) restated its Q2 and Q3 2019 financial statements after recognizing full monthly durable medical equipment rental revenue in the billing month instead of deferring and recognizing both net revenues and associated direct costs on a daily pro-rata (straight-line) basis under ASC 840 and ASC 842. ([source](https://www.sec.gov/Archives/edgar/data/1729149/000172914920000002/form8-kq42019earningsrelea.htm))

### `ACCT-071` — immaterial_policy_drift (`PRIMARY`)
- **DON'T:** NEVER leave a flawed revenue cutoff or accrual policy uncorrected merely because its cumulative misstatement was immaterial in prior reporting periods.
- **WHEN:** Reviewing recurring revenue or expense cutoff exceptions that passed materiality thresholds in earlier quarters or fiscal years.
- **WHY:** An accounting policy error that stays below quantitative materiality at lower volume or steady growth silently compounds; as lease volume or mid-month billing timing shifts, the exact same unfixed policy breaches materiality and forces a formal Item 4.02 non-reliance restatement.
- **PROOF:** Viemed Healthcare, Inc. (VMD, CIK 0001729149, SEC Form 8-K filed 2020-03-03) noted that its improper full-month billing recognition for mid-month leases caused immaterial errors across Q1-Q3 2018, FY 2018, and Q1 2019 before escalating into a material Item 4.02 restatement for Q2 and Q3 2019. ([source](https://www.sec.gov/Archives/edgar/data/1729149/000172914920000002/form8-kq42019earningsrelea.htm))

### `ACCT-072` — court_of_claims_fraud_forfeiture (`PRIMARY`)
- **DON'T:** NEVER file a divisible § 6672 payroll tax refund suit in the U.S. Court of Federal Claims if the taxpayer took fraudulent steps to obstruct IRS collection.
- **WHEN:** When a responsible person pays a nominal divisible portion of a § 6672 payroll tax assessment and sues for a refund in the Court of Federal Claims.
- **WHY:** Initiating a partial-payment refund suit invites a government counterclaim for the entire unpaid trust fund liability ($1,492,978.20 in Farkas) and triggers 28 U.S.C. § 2514, which forfeits the taxpayer's claim upon proof of fraudulent obstruction of IRS collection while leaving them liable on the counterclaim.
- **PROOF:** Farkas v. United States (Court of Federal Claims, 2003-07-01): plaintiff paid $101.29 toward Q4 1992/1994 payroll taxes, the United States counterclaimed for $1,492,978.20, and the court held his claim forfeited under 28 U.S.C. § 2514 for fraudulently preventing IRS collection. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `ACCT-073` — divisible_payroll_tax_refund_procedure (`PRIMARY`)
- **DON'T:** DO NOT pay only a single quarter's one-employee trust fund tax when suing for a § 6672 refund covering multiple delinquent quarters, or assume a partial payment shields the rest from counterclaim.
- **WHEN:** When contesting a multi-quarter 26 U.S.C. § 6672 trust fund assessment in the U.S. Court of Federal Claims under the divisible-tax partial-payment rule.
- **WHY:** Employment trust fund taxes are divisible per quarter and per employee, requiring payment of one employee's withheld tax for each contested quarter (all four quarters of 2009 in Noffke), and filing the refund complaint immediately triggers a government counterclaim for the entire unpaid assessment balance.
- **PROOF:** Noffke v. United States, No. 14-106T (Court of Federal Claims, 2016-12-13): Mark V. Noffke paid the trust fund portion for one employee for each of Q1, Q2, Q3, and Q4 2009 for BOOMj.com, Inc. to sue for refund, triggering a government counterclaim for all unpaid portions. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `ACCT-074` — sole_proprietorship_employee_6672 (`PRIMARY`)
- **DON'T:** NEVER assume a salaried employee or spouse in an unincorporated sole proprietorship is immune from personal 26 U.S.C. § 6672 trust fund tax assessments.
- **WHEN:** When a sole proprietorship fails to remit withheld payroll taxes, lacks funds to pay the IRS, and a salaried employee-spouse has business involvement while knowing other creditors are paid.
- **WHY:** Once neither the sole proprietorship nor the sole proprietor can pay delinquent payroll taxes, the IRS examines other personnel's operational involvement and can personally assess an employee under § 6672 ($70,242.92 in Keohan) if they knew trust fund taxes were owed while other creditors were paid ahead of the IRS.
- **PROOF:** Keohan v. United States, 138 F. Supp. 2d 62 (D. Mass. 2001-03-19): IRS assessed Diane M. Keohan $70,242.92 under 26 U.S.C. § 6672 for Q4 1992 and 1993 taxes of her husband Timothy Keohan's sole proprietorship, Keohan Masonry, where she was a salaried employee who knew taxes were owed and other creditors were being paid. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `ACCT-075` — trust_account_segregation_of_duties (`PRIMARY`)
- **DON'T:** DO NOT let the same office manager who handles trust-account bank deposits receive or respond to bank NSF notices and regulatory audit inquiries.
- **WHEN:** When a fiduciary or professional practice operates a client trust account and delegates routine banking deposits and incoming mail intake to an office manager.
- **WHY:** If a dishonored trust-account check ($1,000 NSF in Campbell) triggers mandatory bank reporting to oversight counsel, an office manager controlling both deposits and regulatory mail can intercept investigation notices and file unauthorized replies blaming late deposits, concealing shortfalls and resulting in a definite suspension for the principal.
- **PROOF:** In the Matter of Shawn M. Campbell, Opinion No. 28061 (Supreme Court of South Carolina, 2021-09-22): after a $1,000 NSF check in respondent's trust account, the office manager intercepted ODC investigation letters and sent unauthorized responses without respondent's knowledge, leading to a four-month definite suspension. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `ACCT-076` — tax_litigation_6103_discovery (`PRIMARY`)
- **DON'T:** DO NOT rely on civil discovery motions in a § 6672 refund suit to compel production of a co-responsible individual's personal federal tax transcripts.
- **WHEN:** When a § 6672 plaintiff attempts to prove that payments or a settlement by a third-party co-responsible officer should reduce the plaintiff's own penalty liability.
- **WHY:** Third-party federal tax transcripts are protected return information under 26 U.S.C. § 6103; under 26 U.S.C. § 6103(e)(9), the government satisfies disclosure by providing the corporate entity's transcripts and stating the co-responsible party's collection/liability status, causing motions to compel—even for in camera review—to be denied.
- **PROOF:** Jenkins v. United States (Court of Federal Claims, 2009-12-14): court denied Timothy L. Jenkins's motion to compel Gary Puckrein's federal tax transcripts under 26 U.S.C. § 6103 after the government produced DDI's corporate transcripts and a § 6103(e)(9) disclosure. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `ACCT-077` — trust_fund_co_officer_oic (`PRIMARY`)
- **DON'T:** NEVER assume a co-responsible officer's IRS Offer in Compromise reducing that officer's § 6672 liability to zero eliminates or reduces your own § 6672 assessment.
- **WHEN:** When multiple corporate officers are assessed under 26 U.S.C. § 6672 for the same unpaid corporate payroll taxes and one officer settles via an Offer in Compromise.
- **WHY:** An Offer in Compromise that reduces one co-responsible officer's personal § 6672 liability to zero does not extinguish the underlying unpaid corporate withholding tax or bar the IRS from pursuing and levying another responsible officer for the full unpaid trust fund penalty.
- **PROOF:** Jenkins v. United States (Court of Federal Claims, 2009-12-14): although co-officer Gary Puckrein entered an offer in compromise reducing his § 6672 liability for Dialogue Diaspora, Inc. to zero, the IRS collected the § 6672 penalty against Timothy L. Jenkins by levy. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `ACCT-078` — trust_fund_reckless_disregard_willfulness (`PRIMARY`)
- **DON'T:** DO NOT treat lack of actual intent to evade taxes as a defense to § 6672 willfulness when a responsible officer ignores obvious risks to withheld FICA remittances.
- **WHEN:** When a corporate officer responsible for payroll tax compliance oversees a company withholding employee FICA taxes amid signs of non-remittance risk.
- **WHY:** Under 26 U.S.C. § 6672, willfulness does not require actual knowledge or fraudulent intent; reckless disregard of a known or obvious risk that the company will fail to remit all withheld FICA taxes to the IRS is legally sufficient to uphold personal liability after trial.
- **PROOF:** Gann v. United States, No. 10-359T (Court of Federal Claims, 2017-03-21): following a post-trial opinion, the court held the IRS properly imposed a personal § 6672 penalty on Scott B. Gann because he recklessly disregarded the possibility that Humanity Capital, Inc. would fail to remit all withheld FICA taxes. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `ACCT-079` — chapter_11_nondebtor_6672_injunction (`PRIMARY`)
- **DON'T:** NEVER rely on a corporate Chapter 11 reorganization plan or bankruptcy injunction to bar the IRS from assessing or collecting § 6672 trust fund taxes from a non-debtor officer.
- **WHEN:** When a debtor corporation owing unpaid withheld payroll taxes files Chapter 11 to halt IRS collection and seeks plan confirmation enjoining IRS action against its non-debtor owner-president.
- **WHY:** A bankruptcy court lacks subject-matter jurisdiction to enjoin the IRS from assessing and collecting 26 U.S.C. § 6672 trust fund taxes from a non-debtor corporate officer, causing appellate courts to vacate the injunction even when the IRS is the debtor's primary creditor and collection drove the bankruptcy.
- **PROOF:** United States v. Prescription Home Health Care, Inc., 316 F.3d 542 (5th Cir. 2002-12-30): Fifth Circuit vacated a bankruptcy court injunction affirmed by the district court that had barred the IRS from assessing and collecting ~$250,000 in § 6672 trust fund taxes from non-debtor president and sole owner Edward Z. Pena. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `ACCT-080` — chapter_7_postpetition_6672_assessment (`PRIMARY`)
- **DON'T:** NEVER assume filing personal Chapter 7 bankruptcy prevents the IRS from later assessing § 6672 trust fund liabilities for pre-petition or straddling corporate quarters.
- **WHEN:** When a sole corporate owner and president files personal Chapter 7 bankruptcy while the corporation owes unpaid quarterly payroll withholding taxes.
- **WHY:** A personal Chapter 7 petition does not bar the IRS from assessing the debtor years post-petition under 26 U.S.C. § 6672 for unpaid corporate trust fund quarters spanning up to the filing date ($355,008.23 assessed nearly three years post-petition in Howard), forcing core adversary litigation under 28 U.S.C. § 157(b)(2)(B).
- **PROOF:** Howard v. United States (In re Howard), 301 B.R. 456 (Bankr. E.D.N.C. 2003-09-18): Charles R. Howard filed Chapter 7 on June 3, 1999, yet the IRS assessed him $355,008.23 under 26 U.S.C. § 6672 on April 18, 2002 for Howard Roofing Systems, Inc.'s quarters ending June 30, 1998 through June 30, 1999. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `ACCT-081` — chapter_13_debt_ceiling_6672 (`PRIMARY`)
- **DON'T:** DO NOT file Chapter 13 personal bankruptcy assuming a disputed § 6672 IRS trust fund claim is excluded from statutory Chapter 13 eligibility debt limits.
- **WHEN:** When an individual debtor with a large disputed IRS § 6672 assessment files Chapter 13 and objects to the IRS proof of claim.
- **WHY:** Under 11 U.S.C. § 109(e), an IRS § 6672 responsible-person claim counts toward statutory Chapter 13 debt ceilings regardless of whether it is classified as secured or unsecured; if the debtor's claim objection is overruled, the allowed debt immediately disqualifies the debtor from Chapter 13 relief.
- **PROOF:** In re Bourque, 153 B.R. 87 (Bankr. D. Mass. 1993-04-12): Janice T. Bourque listed a disputed $364,414.20 IRS claim and the IRS filed a $390,046.41 § 6672 proof of claim for COPYQUIK, INC.; the court noted overruling her objection would render her ineligible for Chapter 13 under 11 U.S.C. § 109(e). ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `ACCT-082` — trust_fund_bankruptcy_discharge (`PRIMARY`)
- **DON'T:** NEVER rely on personal bankruptcy to discharge federal 26 U.S.C. § 6672 trust-fund penalties arising from unpaid corporate withholding and Social Security taxes.
- **WHEN:** When a corporate managing officer or sole stockholder is assessed 100% responsible-person penalties for collected-but-unpaid employee payroll taxes.
- **WHY:** Under Supreme Court and bankruptcy precedent, 26 U.S.C. § 6672 penalties predicated on a willful failure to pay over withheld taxes—rather than a failure initially to collect them—are legally nondischargeable in bankruptcy, leaving the individual personally liable for the full tax evaded.
- **PROOF:** Osborn v. United States Department of Treasury-Internal Revenue Service (In re Osborn), 4 B.R. 431 (Bankr. W.D. Mo. 1979), citing United States v. Sotelo, 436 U.S. 268 (1978), holding $60,927.26 in § 6672 penalties nondischargeable. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `ACCT-083` — multi_entity_6672_officer_liability (`PRIMARY`)
- **DON'T:** NEVER assume corporate limited liability or operating across separate corporate entities shields sole stockholders and managing officers from personal 100% liability for unpaid payroll taxes under 26 U.S.C. § 6672.
- **WHEN:** When an individual serves as sole stockholder and managing officer of one or more closely held corporations that withhold payroll and Social Security taxes without remitting them.
- **WHY:** Section 6672 pierces the corporate form directly against any person required to collect, truthfully account for, and pay over corporate withholding and Social Security taxes, imposing a personal penalty equal to 100% of the total tax evaded across all controlled entities.
- **PROOF:** Osborn v. United States Department of Treasury-Internal Revenue Service (In re Osborn), 4 B.R. 431 (Bankr. W.D. Mo. 1979), entering a $60,927.26 judgment against managing officer/sole stockholder Lary M. Osborn for taxes of Lamplighter Electric, Inc. and H & O Enterprises, Inc. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `ACCT-084` — frivolous_trust_wage_deduction (`PRIMARY`)
- **DON'T:** NEVER file an estates-and-trusts return claiming an individual wage earner is a Social Security "constructive trust" and deducting all W-2 wages, interest, and dividends as fiduciary fees.
- **WHEN:** When preparing federal and state income tax returns for an individual whose wages and W-2 withholdings were issued in their personal name.
- **WHY:** Attempting to zero out personal taxable income by characterizing the taxpayer as a Social Security Act constructive trust and deducting earned income as fiduciary fees is rejected as a frivolous tax-avoidance scheme, triggering full income restatement, statutory interest, and frivolous-return penalties.
- **PROOF:** Bond v. Commissioner of Revenue, 691 N.W.2d 831 (Minn. 2005), affirming summary judgment against taxpayer who deducted $49,499 in Honeywell W-2 wages, interest, and dividends as fiduciary fees, assessing $2,816.53 in tax, $373.95 interest, and a $500 frivolous-return penalty. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `ACCT-085` — automated_refund_audit_reversal (`PRIMARY`)
- **DON'T:** DO NOT treat an initial state or federal tax refund payout of 100% of payroll withholdings as agency approval or audit clearance of an aggressive zero-income filing position.
- **WHEN:** When a revenue department initially issues a requested withholding refund on a return reporting $0.00 taxable income based on an unconventional federal filing.
- **WHY:** Taxing authorities frequently disburse initial withholding refunds before substantive audit review; subsequent audit correction reverses the refund, recalculates taxable income from third-party W-2 and dividend records, and adds statutory interest plus frivolous-return penalties.
- **PROOF:** Bond v. Commissioner of Revenue, 691 N.W.2d 831 (Minn. 2005), where Minnesota Department of Revenue initially refunded $2,304.53 in Honeywell payroll withholdings before auditing the return and issuing a $3,690.48 assessment. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `ACCT-086` — irs_overpayment_setoff_partnership_941 (`PRIMARY`)
- **DON'T:** NEVER project or promise a cash payout of personal income tax overpayments—including Tax Court adjustments, Trustee remittances, or 26 U.S.C. § 6611 interest—while unresolved partnership Form 941 payroll tax debts exist.
- **WHEN:** When a partner or debtor accumulates personal income tax overpayments across multiple tax years or bankruptcy trustee payments while a partnership owes unpaid Form 941 withholding and Social Security taxes.
- **WHY:** Even after Tax Court litigation establishes an income tax overpayment with statutory interest under 26 U.S.C. § 6611, the IRS is entitled to set off that entire overpayment against any other tax liabilities of the taxpayer, including unpaid Form 941 payroll taxes owed by their partnership.
- **PROOF:** In re Horton, 95 B.R. 436 (Bankr. N.D. Tex. 1989), holding that the debtor's $25,517.89 income tax overpayment plus § 6611 interest was subject to IRS setoff for other liabilities including Form 941 taxes of the American Mail Service partnership. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `ACCT-087` — chapter13_open_tax_determination (`PRIMARY`)
- **DON'T:** DO NOT assume Chapter 13 plan confirmation caps or extinguishes IRS claims for personal income or partnership Form 941 payroll taxes when the confirmation order leaves the IRS liability amount open.
- **WHEN:** When confirming a Chapter 13 bankruptcy plan prior to final resolution of IRS proofs of claim or pending Tax Court disputes.
- **WHY:** Leaving the IRS liability open at plan confirmation preserves full post-confirmation adjudication under 11 U.S.C. § 505, allowing the IRS to establish partnership Form 941 withholding and Social Security liabilities and absorb subsequent trustee and tax-return overpayments via setoff.
- **PROOF:** In re Horton, 95 B.R. 436 (Bankr. N.D. Tex. 1989), where the 1985 confirmed Chapter 13 plan left IRS liability open, resulting in a 1988 § 505 hearing over both income tax overpayments and American Mail Service Form 941 withholding/Social Security liabilities. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `ACCT-088` — state_sales_withholding_bankruptcy_bar (`PRIMARY`)
- **DON'T:** NEVER advise a corporate officer, majority shareholder, or director that state corporate sales, use, or payroll withholding tax liabilities are dischargeable in personal bankruptcy.
- **WHEN:** When an individual officer who controlled corporate funds files personal bankruptcy after a state revenue department assesses unpaid corporate sales and withholding taxes against them personally.
- **WHY:** Appellate courts hold that statutory responsible-officer liabilities for unremitted state sales and employee withholding taxes survive personal bankruptcy as nondischargeable tax obligations, overturning trial-level discharge rulings and increasing judgment amounts to match amended complaints.
- **PROOF:** State, Indiana Department of Revenue v. Hogo, Inc. (Ind. Ct. App. Feb. 28, 1990), reversing a trial court's bankruptcy-discharge ruling against Hogo, Inc. president/majority stockholder Jerry Horn under Ind. Code §§ 6-2.5-9-8 and 6-3-4-8(f) and increasing judgment from $9,093.41 to $10,956.84. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `ACCT-089` — unprotested_state_assessment_direct_suit (`PRIMARY`)
- **DON'T:** DO NOT ignore a state revenue notice of assessment for corporate sales or withholding taxes on the assumption that the state must sue the corporation first or cannot pursue officers directly.
- **WHEN:** When a state taxing authority issues a notice of assessment for unpaid corporate withholding and sales taxes to both the corporation and its managing officer.
- **WHY:** If neither the corporation nor the officer protests or pays the assessment, the state can file separate collection lawsuits directly against the individual officer (without naming the corporation in the withholding suit) and obtain personal liability even over claimed disputes about fund control.
- **PROOF:** State, Indiana Department of Revenue v. Hogo, Inc. (Ind. Ct. App. Feb. 28, 1990), where neither Hogo, Inc. nor president Jerry Horn protested the 1979 assessment, enabling direct Grant Circuit Court suits against the Horns without joining Hogo, Inc. and resulting in personal liability. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `ACCT-090` — prebankruptcy_bank_sweep_sales_tax_trap (`PRIMARY`)
- **DON'T:** NEVER transfer all remaining corporate assets to a secured bank creditor immediately prior to filing personal Chapter 7 in expectation of avoiding responsible-officer state sales tax liability.
- **WHEN:** When sole shareholders and officers of a distressed retail corporation liquidate or surrender business assets to a lender before seeking personal bankruptcy relief.
- **WHY:** Under state responsible-officer statutes such as Cal. Rev. & Tax. Code § 6829, surrendering corporate assets and ceasing operations triggers personal assessment against sole shareholders/officers for unpaid corporate sales taxes, which remains nondischargeable in a concurrent Chapter 7 filing.
- **PROOF:** George v. California State Board of Equalization (In re George), 95 B.R. 718 (B.A.P. 9th Cir. 1989), where debtors transferred all Edgemark, Inc. assets to Feather River State Bank in March 1985 and filed Chapter 7 on May 29, 1985, receiving a same-day $10,935.28 personal § 6829 assessment. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `ACCT-091` — responsible_officer_sales_tax_excise_classification (`PRIMARY`)
- **DON'T:** NEVER schedule a state responsible-officer corporate sales tax assessment as a dischargeable general unsecured debt in Chapter 7 without accounting for 11 U.S.C. § 507(a)(7)(E) excise-tax priority.
- **WHEN:** When preparing Chapter 7 bankruptcy schedules or adversary dischargeability complaints for officers personally assessed for a corporation's unpaid retail sales taxes.
- **WHY:** Even though the liability is imposed derivatively on officers under a state responsible-officer statute rather than directly on the retail sale, bankruptcy appellate courts classify it as an "excise tax" under 11 U.S.C. § 507(a)(7)(E), making it nondischargeable under 11 U.S.C. § 523(a)(1)(A).
- **PROOF:** George v. California State Board of Equalization (In re George), 95 B.R. 718 (B.A.P. 9th Cir. 1989), affirming summary judgment that a $10,935.28 Cal. Rev. & Tax. Code § 6829 responsible-officer liability was an "excise tax" under § 507(a)(7)(E) and nondischargeable under § 523(a)(1)(A). ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `ACCT-092` — cba_trust_fund_withholding_exposure (`PRIMARY`)
- **DON'T:** NEVER disburse worker stipends or program payments from a union or multi-employer collective-bargaining trust fund without income tax withholding on the belief that trust status exempts the payer.
- **WHEN:** When an industry joint board or educational trust fund created under a collective bargaining agreement makes direct cash payments to covered workers.
- **WHY:** The IRS can assess the trust fund directly for multi-year unwithheld income taxes, statutory interest, and failure-to-withhold penalties across every recipient payment, leaving the fund liable for the full uncollected tax burden.
- **PROOF:** In re Educational Fund of the Electrical Industry v. United States, 426 F.2d 1053 (2d Cir. 1970), upholding $168,338.53 (less $45.76) in assessed withholding taxes, interest, and penalties for 1958–1961 against a Local 3 IBEW/employer joint educational trust fund. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `ACCT-093` — withholding_refund_per_recipient_proof_burden (`PRIMARY`)
- **DON'T:** DO NOT litigate a refund claim for assessed payroll withholding taxes, interest, and penalties unless you can prove for each individual recipient that the payee reported the payment and paid the income tax due.
- **WHEN:** When a payer or trust fund seeks recovery in district court of previously paid IRS assessments for unwithheld income taxes on worker disbursements.
- **WHY:** Courts reject aggregate refund theories once withholding was required; relief from the withholding tax assessment is strictly limited on a recipient-by-recipient basis to the exact tax attributable to payments affirmatively proven at trial to have been self-reported and paid by the payee.
- **PROOF:** In re Educational Fund of the Electrical Industry v. United States, 426 F.2d 1053 (2d Cir. 1970), affirming dismissal of a $168,338.53 refund suit except for $45.76 attributable to a single $140 payment proven at trial to have been reported and paid by that one individual. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `ACCT-094` — payroll_nonpayment_felony_7202_exposure (`PRIMARY`)
- **DON'T:** NEVER treat unpaid federal income tax withholdings and FICA contributions as a purely civil 26 U.S.C. § 6672 penalty risk when corporate principals coordinate to withhold remittances from the IRS.
- **WHEN:** When business owners or officers fail to pay over withheld employee income taxes and FICA contributions while impeding IRS collection or misreporting personal taxes.
- **WHY:** Willful failure to pay over withholding taxes and FICA contributions exposes principals to federal felony prosecution under 26 U.S.C. § 7202 and conspiracy to defraud the United States under 18 U.S.C. § 371 (alongside 26 U.S.C. § 7201 evasion), resulting in multi-year federal incarceration.
- **PROOF:** United States v. Evangelista, 122 F.3d 112 (2d Cir. 1997), affirming 18 U.S.C. § 371 and 26 U.S.C. § 7202 convictions (plus § 7201 for Sr.) with sentences of 51 months prison for Louis Evangelista, Sr. and 46 months prison for Claude Evangelista. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `ACCT-109` — irs_filing_extension_payment (`PRIMARY`)
- **DON'T:** DO NOT assume filing IRS Form 4868 grants you an extension of time to pay taxes owed; pay your estimated liability by the original deadline.
- **WHEN:** When requesting an automatic six-month extension to file a US federal individual income tax return while waiting for complete records.
- **WHY:** Form 4868 strictly extends the deadline to file the return, not the deadline to pay taxes due, leaving unpaid balances exposed to statutory interest and failure-to-pay penalties from April 15.
- **PROOF:** HN veteran sokoloff in "IRS audits poorest families at five times the rate for everyone else" (id=32430032), explicitly warning that Form 4868 gives an automatic extension of time to file "but not to pay". ([source](https://news.ycombinator.com/item?id=32430032))

### `ACCT-110` — capital_loss_ordinary_income_offset (`PRIMARY`)
- **DON'T:** DO NOT deduct more than $3,000 of net capital losses against ordinary income in a single tax year, and DO NOT treat that deduction as a dollar-for-dollar tax credit.
- **WHEN:** When offsetting realized net capital losses against ordinary income (such as wages) on a US individual tax return after netting capital gains.
- **WHY:** Capital losses first cancel capital gains dollar-for-dollar, after which at most $3,000 reduces taxable ordinary income (not taxes owed directly), with any remaining excess carried forward to subsequent years.
- **PROOF:** HN commenter danzig13 in "The IRS Tried to Take on the Ultrawealthy" (id=19582547), illustrating a $5,000 loss netting $1,000 gain, reducing $100,000 taxable income to $97,000 via the $3,000 ordinary-income limit, and carrying $1,000 forward. ([source](https://news.ycombinator.com/item?id=19582547))

### `ACCT-111` — audit_evidence_hash_verification (`PRIMARY`)
- **DON'T:** NEVER use MD5 checksums to sign, authenticate, or verify the integrity of files supplied by an external party.
- **WHEN:** When validating third-party audit artifacts, software deliveries, or evidentiary files where adversarial tampering is possible.
- **WHY:** An attacker can craft two distinct files with identical MD5 hashes within a reasonable computation time, allowing malicious or altered audit evidence to pass checksum verification undetected.
- **PROOF:** HN veteran tomjen3 in "Auditor's response to 'Our security auditor is an idiot'" (id=2820567), noting that while random collisions are rare for deduplication, MD5 collisions can be generated in reasonable time for third-party signed files. ([source](https://news.ycombinator.com/item?id=2820567))

### `ACCT-113` — pci_dss_auditor_credential_refusal (`PRIMARY`)
- **DON'T:** NEVER hand over restricted system credentials or prohibited sensitive data to satisfy an auditor whose request violates PCI-DSS.
- **WHEN:** When an external security or compliance auditor demands privileged secrets or raw sensitive artifacts outside authorized audit boundaries.
- **WHY:** Fulfilling the demand directly breaches PCI Data Security Standard controls and exposes the organization to compromise, whereas halting and escalating proves the auditor is unqualified and protects compliance posture.
- **PROOF:** HN veteran div in "Our security auditor is an idiot" (id=2796423), advising practitioners to stop the request, document the PCI-DSS violation to management, state they are not allowed to provide it, and replace the auditor. ([source](https://news.ycombinator.com/item?id=2796423))

### `ACCT-119` — crypto_hard_fork_unsold_tax_liability (`PRIMARY`)
- **DON'T:** DO NOT assume hard-forked cryptocurrency carries zero current-year tax liability simply because you have not sold or unloaded the new coins.
- **WHEN:** When holding cryptocurrency across a chain split or hard fork where you gain dominion and control over the forked asset at a non-zero fair market value.
- **WHY:** Under IRS guidance, tax is triggered at receipt of the new asset rather than at sale, leaving holders owing ordinary income tax at their marginal rate in USD even if they still hold illiquid or crashing forked coins.
- **PROOF:** HN veteran nothanks1 in "IRS issues additional guidance on tax treatment for cryptocurrency" (id=21206142), noting holders of unsold BTG and BSV bags owe marginal income tax in USD regardless of whether they unloaded the coins. ([source](https://news.ycombinator.com/item?id=21206142))

### `ACCT-120` — crypto_fork_cost_basis_double_taxation (`PRIMARY`)
- **DON'T:** DO NOT leave the cost basis of forked cryptocurrency at $0 upon subsequent sale if you already recognized its fair market value as ordinary income at receipt.
- **WHEN:** When calculating capital gains or losses upon selling forked coins that had an established fair market value ($X) when you gained access to them.
- **WHY:** Failing to step up the cost basis to the $X income amount already taxed upon receipt forces you to pay tax twice on the same $X value when you later dispose of the coins.
- **PROOF:** HN veteran gamblor956 in "IRS issues additional guidance on tax treatment for cryptocurrency" (id=21206142), explaining that if a forkcoin is worth $X at receipt, you are taxed on $X ordinary income and your cost basis is set to $X (whereas $0 FMV at instant access yields $0 income and $0 basis). ([source](https://news.ycombinator.com/item?id=21206142))

### `ACCT-121` — crypto_receipt_income_classification (`PRIMARY`)
- **DON'T:** DO NOT report the receipt of zero-cost-basis cryptocurrency from forks, airdrops, or grants as a capital gains transaction instead of ordinary income.
- **WHEN:** When receiving cryptocurrency worth fair market value $X for which you paid $0 upon receipt or transfer.
- **WHY:** Misclassifying an initial receipt of property as a capital transaction misstates tax rates and holding periods; receipt of $X worth of crypto with $0 paid is an ordinary income recognition event under IRS rules.
- **PROOF:** HN veteran gamblor956 in "IRS issues additional guidance on tax treatment for cryptocurrency" (id=21206142), emphasizing that receiving $X of crypto paid $0 for is "not a capital gains transaction. It's a receipt of income transaction" incurring income tax on $X. ([source](https://news.ycombinator.com/item?id=21206142))

### `ACCT-001` — audit_cutoff_forensics (`ENCYC`)
- **DON'T:** DO NOT rely on point-in-time published balance-sheet snapshots to verify deleveraging without auditing post-publication cash borrowings and repurchases of recently "sold" assets.
- **WHEN:** External audits or forensic leverage reviews of financial institutions reporting asset sales and debt reductions right before financial-statement cutoff dates.
- **WHY:** Period-end snapshots completely miss circular repo-as-sale maneuvers in which debt is paid down solely for the reporting date and immediately reinstated once financial reports are issued.
- **PROOF:** Lehman Brothers' Repo 105 mechanism, where temporary debt paydowns lasted only long enough to appear on published balance sheets before post-publication borrowing and asset repurchase. ([source](https://en.wikipedia.org/wiki/Repo_105))

### `ACCT-002` — audit_forensics (`ENCYC`)
- **DON'T:** NEVER destroy audit or corporate documents relevant to an active or impending SEC investigation.
- **WHEN:** External auditors or corporate personnel handling working papers and records during an SEC investigation.
- **WHY:** Illegal document destruction triggers felony liability and voids a public accounting firm's license to audit public companies, permanently destroying the firm even if an appellate court later reverses the conviction.
- **PROOF:** Criminal obstruction conviction and collapse of Big Five accounting firm Arthur Andersen LLC following the Enron SEC investigation (firm effectively closed before the U.S. Supreme Court later overturned the ruling). ([source](https://en.wikipedia.org/wiki/Enron_scandal))

### `ACCT-003` — audit_risk (`ENCYC`)
- **DON'T:** DO NOT leave substantive Detection Risk (DR) high or rely on light sampling when Inherent Risk (IR) or Control Risk (CR) is elevated.
- **WHEN:** Auditing financial statements under ISA 200 for cash-settled transactions (elevated IR) or entities lacking well-defined separation of duties (elevated CR).
- **WHY:** Audit risk multiplies across AR = IR × CR × DR; when IR and CR are elevated, failing to lower DR by controlling both sampling error and non-sampling error causes the auditor to issue an inappropriate opinion on materially misstated statements.
- **PROOF:** ISA 200 Audit Risk Model (AR = IR × CR × DR). ([source](https://en.wikipedia.org/wiki/Audit_risk))

### `ACCT-004` — balance_sheet_window_dressing (`ENCYC`)
- **DON'T:** NEVER classify a short-term repurchase agreement (repo) as an asset sale to temporarily pay down debt solely across published balance-sheet reporting dates.
- **WHEN:** Leveraged financial institutions preparing period-end published balance sheets while using short-term repo financing.
- **WHY:** Treating a collateralized borrowing as a sale temporarily strips liabilities from the published balance sheet at the reporting snapshot, only for the firm to re-borrow cash and repurchase the same assets immediately after publication—misrepresenting true leverage.
- **PROOF:** Lehman Brothers' Repo 105 accounting maneuver used prior to its 2008 collapse. ([source](https://en.wikipedia.org/wiki/Repo_105))

### `ACCT-005` — corporate_governance (`ENCYC`)
- **DON'T:** DO NOT mislead the board of directors and audit committee regarding high-risk accounting practices or pressure external auditors to ignore accounting issues.
- **WHEN:** Executive financial management (CEO/CFO level) interacting with board audit committees and external public accounting firms.
- **WHY:** Deceiving governance oversight and compromising auditor independence converts aggressive reporting into criminal fraud, resulting in felony indictments and prison sentences for senior officers.
- **PROOF:** Indictments, convictions, and prison sentences of Enron executives including CEO Jeffrey Skilling and Chairman Kenneth Lay. ([source](https://en.wikipedia.org/wiki/Enron_scandal))

### `ACCT-006` — corporate_governance (`ENCYC`)
- **DON'T:** DO NOT assume privately held companies are exempt from the Sarbanes–Oxley Act (SOX) when destroying records or impeding federal investigations.
- **WHEN:** Privately held U.S. corporations facing or anticipating a federal investigation.
- **WHY:** While most SOX governance sections target public company boards, management, and public accounting firms, SOX criminal provisions—including willful destruction of evidence to impede a federal investigation—apply directly to private companies as well.
- **PROOF:** Sarbanes–Oxley Act of 2002 (Pub. L. 107–204, 116 Stat. 745, enacted July 30, 2002). ([source](https://en.wikipedia.org/wiki/Sarbanes%E2%80%93Oxley_Act))

### `ACCT-007` — earnings_management (`ENCYC`)
- **DON'T:** DO NOT book discretionary expenses unlinked to a specific accounting period as inflated reserve liabilities in profitable years to release and mask losses in lean years ("cookie jar accounting").
- **WHEN:** Public company financial reporting in high-profit periods used to absorb discretionary liabilities that can be drawn down during subsequent low-profit periods.
- **WHY:** Reducing the pre-built reserve liability instead of recognizing current-period expenses understates actual lean-year losses, misleads investors about true operating performance, and violates SEC rules.
- **PROOF:** U.S. Securities and Exchange Commission (SEC) prohibition on cookie jar reserves for public companies. ([source](https://en.wikipedia.org/wiki/Cookie_jar_accounting))

### `ACCT-008` — forensic_accounting (`ENCYC`)
- **DON'T:** NEVER fabricate or expect uniform ~11.1% leading-digit frequencies in multi-order-of-magnitude natural or financial datasets.
- **WHEN:** Forensic auditing in base 10 of datasets spanning multiple orders of magnitude (e.g., electricity bills, stock prices, house prices, population numbers), especially power-law processes.
- **WHY:** Values uniformly distributed on a logarithmic scale produce ~30% leading '1's and <5% leading '9's; uniform ~11.1% fabricated numbers violate the Newcomb–Benford distribution and immediately flag manipulation.
- **PROOF:** Simon Newcomb (1881) and Frank Benford (1938), "The Law of Anomalous Numbers". ([source](https://en.wikipedia.org/wiki/Benford%27s_law))

### `ACCT-009` — forensic_accounting (`ENCYC`)
- **DON'T:** DO NOT apply Benford's law as a fraud test to single-order-of-magnitude datasets or treat leading significant digits as statistically independent of subsequent digits.
- **WHEN:** Running digit-distribution tests on narrowly bounded number sets or testing multi-digit combinations across first, second, and third positions.
- **WHY:** Benford's law requires values spanning multiple orders of magnitude to approximate logarithmic uniformity, and the 1995 joint-distribution corollary proves significant digits are statistically dependent; ignoring either condition yields false-positive anomaly flags.
- **PROOF:** Frank Benford (1938), "The Law of Anomalous Numbers", and the 1995 nth-digit and joint-distribution generalizations. ([source](https://en.wikipedia.org/wiki/Benford%27s_law))

### `ACCT-010` — ifrs_ebitda_distortion (`ENCYC`)
- **DON'T:** NEVER treat EBITDA—especially after adjusting back IFRS 16 capitalized lease expenses—as a complete measure of economic profitability or cash sustainability.
- **WHEN:** Financial analysis of indebted, capital-intensive, or lease-heavy companies reporting operating profitability under IFRS 16 or GAAP.
- **WHY:** EBITDA explicitly excludes interest on debt, government tax obligations, and depreciation/amortization required to maintain the asset base—and adding back IFRS 16 lease depreciation as "operational" further masks real lease-asset consumption.
- **PROOF:** IFRS 16 lease-capitalization treatment and SEC GAAP exclusion of EBITDA (omitting indebtedness, state-mandated payments, and asset-base maintenance costs). ([source](https://en.wikipedia.org/wiki/Earnings_before_interest%2C_taxes%2C_depreciation_and_amortization))

### `ACCT-011` — intangible_assets (`ENCYC`)
- **DON'T:** NEVER recognize self-created (internally generated) goodwill as an intangible asset on the balance sheet.
- **WHEN:** Balance-sheet recognition of customer acquisition/retention capacity or going-concern value outside an arm's-length business acquisition.
- **WHY:** Under U.S. GAAP and IFRS, goodwill exists solely as the acquisition premium paid over the net value of identifiable assets when purchasing a firm as a going concern; self-created goodwill is barred from balance-sheet capitalization.
- **PROOF:** U.S. GAAP and IFRS goodwill recognition standards. ([source](https://en.wikipedia.org/wiki/Goodwill_%28accounting%29))

### `ACCT-012` — intangible_assets (`ENCYC`)
- **DON'T:** DO NOT amortize goodwill at a public company under U.S. GAAP or IFRS.
- **WHEN:** Post-acquisition accounting for publicly traded companies (unlike U.S. private companies, which may elect ≤10-year amortization under the FASB Private Company Council alternative).
- **WHY:** Public-company goodwill is classified as having an indefinite useful life and must be evaluated annually for impairment rather than written off via scheduled amortization.
- **PROOF:** U.S. GAAP, IFRS, and FASB Private Company Council (PCC) 10-year private-company amortization election. ([source](https://en.wikipedia.org/wiki/Goodwill_%28accounting%29))

### `ACCT-013` — intangible_assets (`ENCYC`)
- **DON'T:** NEVER write up goodwill above its historical acquisition cost when fair market value rises, and NEVER skip recording an impairment when fair market value falls below historical cost.
- **WHEN:** Annual management valuation of goodwill carrying amounts against fair market value under U.S. GAAP and IFRS.
- **WHY:** Goodwill valuation is strictly one-way downward: drops below historical purchase cost require an impairment charge down to fair market value, whereas increases in fair market value cannot be recognized as goodwill gains (and must be attributed to other assets if applicable).
- **PROOF:** U.S. GAAP and IFRS annual goodwill impairment rules. ([source](https://en.wikipedia.org/wiki/Goodwill_%28accounting%29))

### `ACCT-014` — international_transfer_pricing (`ENCYC`)
- **DON'T:** NEVER price cross-border intragroup transfers of goods, services, loans, or IP/brand royalties away from arm's-length market rates.
- **WHEN:** Cross-border controlled transactions between enterprises under common ownership or control across OECD/G20 jurisdictions.
- **WHY:** Tax authorities will override distorted intragroup prices under the arm's-length principle—reducing purchase deductions for goods from affiliated foreign manufacturers or raising royalties charged to foreign subsidiaries—and assess higher domestic taxable income.
- **PROOF:** OECD Transfer Pricing Guidelines for Multinational Enterprises and Tax Administrations (implemented by 19 of 20 G20 member states via treaties and domestic law). ([source](https://en.wikipedia.org/wiki/Transfer_pricing))

### `ACCT-015` — international_transfer_pricing (`ENCYC`)
- **DON'T:** DO NOT omit Country-by-Country (CbC) reporting or treat aggressive intragroup debt and intangible pricing as insulated from cross-border profit-shifting enforcement.
- **WHEN:** Multinational corporate tax structuring utilizing intragroup debt or intellectual property transfers under post-2015 OECD BEPS rules.
- **WHY:** Aggressive intragroup pricing of debt and intangibles triggered the 2013 OECD BEPS Action Plan and 2015 BEPS Country-by-Country reporting mandates, giving tax administrations cross-border visibility to challenge and reallocate shifted profits.
- **PROOF:** OECD Base Erosion and Profit Shifting (BEPS) Action Plan (2013) and 2015 Final BEPS Reports. ([source](https://en.wikipedia.org/wiki/Transfer_pricing))

### `ACCT-016` — off_balance_sheet_reporting (`ENCYC`)
- **DON'T:** DO NOT keep operating leases off the balance sheet under modern U.S. GAAP or IFRS.
- **WHEN:** Corporate financial reporting of operating lease obligations under current U.S. GAAP (ASC 842) and international (IFRS 16) rules.
- **WHY:** Although older standards allowed operating leases as off-balance-sheet financing ("incognito leverage"), ASC 842 and IFRS 16 require on-balance-sheet recognition; omitting them violates GAAP/IFRS and understates leverage.
- **PROOF:** U.S. GAAP ASC 842 and IFRS 16 lease accounting standards. ([source](https://en.wikipedia.org/wiki/Off-balance-sheet))

### `ACCT-017` — off_balance_sheet_reporting (`ENCYC`)
- **DON'T:** NEVER record client-owned brokerage or managed trust securities on a financial institution's own balance sheet, and DO NOT conflate "assets under management" (AUM) with firm-owned assets.
- **WHEN:** Financial institutions providing asset management, brokerage, or depository services for client-owned securities held directly or in trust.
- **WHY:** Because the institution holds only fiduciary duties and no direct ownership claim to client securities, putting them on the firm's balance sheet overstates corporate assets and distorts solvency.
- **PROOF:** GAAP/IFRS off-balance-sheet treatment of client trust/brokerage securities versus Assets Under Management (AUM) disclosures. ([source](https://en.wikipedia.org/wiki/Off-balance-sheet))

### `ACCT-018` — off_balance_sheet_reporting (`ENCYC`)
- **DON'T:** DO NOT omit legal liabilities or unconsolidated subsidiary obligations from the balance sheet once a loss is probable, measurable, and meaningful.
- **WHEN:** Evaluating pending damages lawsuits (once judgment against the company is likely and estimable) or debt obligations of non-wholly-owned unconsolidated subsidiaries.
- **WHY:** While unlikely, unestimable, or trivial claims stay off-balance-sheet, omitting probable, measurable, and meaningful obligations—or hiding parent-binding debt in unconsolidated entities—creates deceptive incognito leverage.
- **PROOF:** Enron unconsolidated subsidiary accounting fraud and GAAP/IFRS contingent liability recognition thresholds. ([source](https://en.wikipedia.org/wiki/Off-balance-sheet))

### `ACCT-019` — payroll_tax_liability (`ENCYC`)
- **DON'T:** NEVER fail to remit withheld employee Medicare and Social Security deductions to tax authorities under the assumption that corporate business-entity status shields directors or officers.
- **WHEN:** U.S. business entity obligated to collect and pay over required payroll deductions on behalf of employees.
- **WHY:** Unpaid employee-side payroll deductions pierce entity insulation, triggering personal assessment of the Trust Fund Recovery Penalty directly against the business entity's directors or officers.
- **PROOF:** U.S. Trust Fund Recovery Penalty enforcement assessing personal tax penalties against directors or officers of business entities that failed to pay employee Medicare and Social Security deductions. ([source](https://en.wikipedia.org/wiki/Trust_Fund_Recovery_Penalty))

### `ACCT-020` — sales_tax_nexus (`ENCYC`)
- **DON'T:** NEVER assume an out-of-state Internet or mail-order seller is exempt from collecting state sales or use tax solely because it lacks physical presence in the buyer's state.
- **WHEN:** Interstate remote/electronic sales into U.S. states enforcing remote-seller sales/use tax statutes after June 21, 2018.
- **WHY:** Wayfair abolished Quill's Dormant Commerce Clause physical-presence rule as "unsound and incorrect" in the Internet age, allowing states to compel out-of-state sellers without local stores, warehouses, or staff to collect and remit sales/use taxes.
- **PROOF:** South Dakota v. Wayfair, Inc., 585 U.S. 162 (2018) (5–4 Supreme Court decision overturning Quill Corp. v. North Dakota, 1992, following >20 state "kill Quill" laws and a 2017 GAO estimate of >$13B in uncollected state taxes). ([source](https://en.wikipedia.org/wiki/South_Dakota_v._Wayfair%2C_Inc.))

### `ACCT-021` — sec_non_gaap_reporting (`ENCYC`)
- **DON'T:** NEVER present EBITDA in U.S. SEC securities registration statements or periodic filings without reconciling it directly to GAAP net income.
- **WHEN:** Companies registering securities with the U.S. Securities and Exchange Commission (SEC) or filing periodic SEC reports that display EBITDA on or alongside an income statement.
- **WHY:** Because the SEC does not recognize EBITDA as part of Generally Accepted Accounting Principles (GAAP), presenting un-reconciled EBITDA omits borrowing costs, taxes, and asset-depreciation charges and violates SEC periodic-reporting rules.
- **PROOF:** U.S. SEC requirement that companies registering securities with it and filing periodic reports reconcile non-GAAP EBITDA to GAAP net income. ([source](https://en.wikipedia.org/wiki/Earnings_before_interest%2C_taxes%2C_depreciation_and_amortization))

### `ACCT-022` — tax_compliance (`ENCYC`)
- **DON'T:** NEVER cross from lawful tax avoidance into criminal tax evasion by underreporting earned income/profits/gains, overstating deductions, hiding funds in secret locations, or bribing officials.
- **WHEN:** Corporate, trust, or individual tax reporting in self-assessing tax jurisdictions.
- **WHY:** Unlike lawful tax avoidance using statutory provisions, deliberate misrepresentation of financial affairs creates illegal unreported "tax gap" liability and exposes taxpayers to criminal tax fraud prosecution.
- **PROOF:** Statutory distinction between legal tax avoidance and illegal tax evasion ("tax gap" unreported-income enforcement). ([source](https://en.wikipedia.org/wiki/Tax_evasion))

### `ACCT-023` — worker_classification_tax (`ENCYC`)
- **DON'T:** NEVER misclassify statutory employees as independent contractors ("false self-employment") to evade U.S. employer payroll taxes or Fair Labor Standards Act (FLSA) obligations.
- **WHEN:** U.S. employer-worker engagements governed jointly by federal IRS tax-treatment rules and the Fair Labor Standards Act (FLSA), or analogous international false self-employment regimes.
- **WHY:** Misclassification omits mandatory payroll, Social Security, Medicare, and unemployment insurance tax remittances while breaching FLSA statutory status, creating uncollected tax exposure audited by the IRS and GAO.
- **PROOF:** Fair Labor Standards Act (FLSA) legal classification and U.S. Government Accountability Office (GAO) report documenting millions of dollars in uncollected IRS payroll, Social Security, Medicare, and unemployment insurance taxes from contractor misclassification. ([source](https://en.wikipedia.org/wiki/Independent_contractor-employee_distinction_in_the_United_States))

## Tier A — Empirical Failure Modes & Postmortems (30)

### `ACCT-095` — private_equity_return_audit (`PRIMARY`)
- **DON'T:** NEVER accept private equity fund return metrics in fundraising proposals without independently auditing the underlying calculation methodology.
- **WHEN:** Auditing or underwriting a private equity fund offering memorandum or pension allocation proposal before committing LP capital.
- **WHY:** Fund managers can present calculated return figures that distort true economic performance; relying on unverified GP-reported numbers leads institutional allocators and pensions to lock capital into subpar funds under false return assumptions.
- **PROOF:** Warren Buffett (via The Long-Term Investor, 'Private Equity Firms Are Typically Very Dishonest [part 1]') notes having reviewed numerous private equity fund proposals whose returns were not calculated in a manner he would regard as honest. ([source](https://www.youtube.com/watch?v=r3_41Whvr1I))

### `ACCT-096` — pension_valuation_mark_to_market (`PRIMARY`)
- **DON'T:** DO NOT allocate pension or institutional funds to illiquid alternative assets in order to avoid marking portfolios down during market panics.
- **WHEN:** Evaluating private equity or alternative asset allocations for a public or institutional pension fund during or ahead of market downturns.
- **WHY:** Valuation leniency only conceals economic losses on financial statements without reducing underlying asset risk, causing trustees to over-allocate to illiquid holdings for cosmetic accounting stability rather than genuine intrinsic value.
- **PROOF:** Charlie Munger (via The Long-Term Investor, 'Private Equity Firms Are Typically Very Dishonest [part 1]') criticizes pension investments favored because managers 'don't have to mark it down as much as it should be in the middle of the panics,' calling leniency in marking a silly reason to buy. ([source](https://www.youtube.com/watch?v=r3_41Whvr1I))

### `ACCT-097` — fund_fee_structure_forensics (`PRIMARY`)
- **DON'T:** NEVER commit institutional capital to a 10-year lock-up fund paying 1% to 1.5% annual AUM fees regardless of investment performance.
- **WHEN:** Reviewing limited partnership agreements (LPAs) for multi-billion-dollar private funds with decade-long capital lock-ups.
- **WHY:** Guaranteed management fees on locked-up AUM decouple the general partner's compensation from actual investment outcomes, creating a one-sided contract where the manager collects tens or hundreds of millions annually even while delivering poor returns.
- **PROOF:** Warren Buffett (via The Long-Term Investor) calculates that a 1% fee on $1B yields $10M/year and 1.5% on a $10B fund locked up for 10 years secures generational wealth for the GP even if they are 'the dumbest investor in the world.' ([source](https://www.youtube.com/watch?v=r3_41Whvr1I))

### `ACCT-099` — buyout_leverage_supply_underwriting (`PRIMARY`)
- **DON'T:** NEVER underwrite private equity buyout funds using historical 10-to-20-year-old return assumptions when $1T+ of committed capital is leveraged 2-for-1.
- **WHEN:** Forecasting expected returns and acquisition multiples for leveraged private buyout funds in crowded capital markets.
- **WHY:** When trillions in leveraged buying power compete for a constrained pool of businesses genuinely for sale, acquisition prices get bid up and leverage amplifies downside risk, invalidating return models extrapolated from less competitive eras.
- **PROOF:** Warren Buffett (via The Long-Term Investor) warns that ~$1T of committed equity leveraged 2-for-1 creates ~$3T of buying power chasing the subset of a ~$30T+ U.S. market actually for sale, fundamentally worsening deal supply-demand versus 10–20 years prior. ([source](https://www.youtube.com/watch?v=r3_41Whvr1I))

### `ACCT-101` — pension_style_drift_oversight (`PRIMARY`)
- **DON'T:** NEVER rely on a pension manager's prior satisfactory track record as blanket approval when the manager pivots into a different investment direction.
- **WHEN:** Conducting ongoing fiduciary audit and oversight of an incumbent retirement fund manager who begins shifting strategy or asset classes.
- **WHY:** Past competence in an established mandate does not transfer to unfamiliar alternative strategies; failing to halt or re-underwrite style drift lets losses compound behind legacy goodwill until the retirement fund suffers catastrophic impairment.
- **PROOF:** Warren Buffett (via The Long-Term Investor) notes the Omaha Public Schools retirement fund was 'doing fine' until its manager 'started going in a different direction' while trustees trusted the prior 'okay' record, resulting in a severe local failure. ([source](https://www.youtube.com/watch?v=r3_41Whvr1I))

### `ACCT-102` — tax_software_upsell_avoidance (`PRIMARY`)
- **DON'T:** DO NOT pay an online tax software W-2 import convenience upsell without first choosing manual entry to check if registered-employer auto-fetch triggers anyway.
- **WHEN:** Filing taxes on a web-based consumer tax platform that displays popups charging an extra convenience fee to import W-2 forms.
- **WHY:** Web tax platforms use repeated convenience popups to upsell W-2 importing even when selecting manual entry still connects to registered employers and auto-populates the exact same W-2 information, causing filers to pay unnecessarily.
- **PROOF:** Practitioner nickpsecurity on HN ("Launch HN: Keeper Tax (YC W19)") recounting how H&R Block's free online tax filing repeatedly pushed a paid W-2 import popup, yet selecting manual entry still automatically pulled W-2 data from registered employers at no charge. ([source](https://news.ycombinator.com/item?id=19283990))

### `ACCT-103` — tax_record_retention (`PRIMARY`)
- **DON'T:** DO NOT leave filed tax returns and source documents stored only inside a free online tax-filing account without downloading local copies immediately.
- **WHEN:** Using a free online tax-preparation tier that withholds unlimited archival access unless you pay for an upgraded plan.
- **WHY:** Free filing tiers expire access to stored tax documents after a limited retention window, leaving taxpayers with no free copy and forcing them to either pay the vendor's storage fee or pay high IRS fees to obtain records outside that window.
- **PROOF:** Practitioner nickpsecurity on HN ("Launch HN: Keeper Tax (YC W19)") noting that H&R Block's free online tier retains tax documents only for a limited window and warns users they will have to pay high IRS fees to retrieve them afterward. ([source](https://news.ycombinator.com/item?id=19283990))

### `ACCT-104` — tax_audit_defense_liability (`PRIMARY`)
- **DON'T:** DO NOT rely on consumer tax software audit-defense promises to cover IRS challenges against deductions or write-offs you entered yourself.
- **WHEN:** Claiming itemized or business write-offs in self-service tax software based on vendor marketing about audit protection.
- **WHY:** Fine print in consumer tax software limits vendor responsibility strictly to calculation bugs or math errors in the software itself; because deduction validity rests solely on what the user entered, the software will not defend disputed write-offs in an IRS audit.
- **PROOF:** Practitioner jjeaff on HN ("Launch HN: Keeper Tax (YC W19)") warning that tax software fine print only covers audits triggered by software math errors or bugs while deductions depend entirely on user-entered data. ([source](https://news.ycombinator.com/item?id=19283990))

### `ACCT-105` — financial_data_privacy_vendor_vetting (`PRIMARY`)
- **DON'T:** DO NOT connect full bank or purchase transaction histories to a paid tax tool whose terms only say it has "no plans at the moment" to monetize data instead of explicitly banning mining or resale.
- **WHEN:** Onboarding onto automated expense-scanning or tax-writeoff software that requests continuous access to personal purchase histories.
- **WHY:** A non-binding statement that a vendor has no current plans leaves the door open to future data mining or resale of granular purchase histories, exposing sensitive personal financial behavior even though the customer is already paying for the service.
- **PROOF:** Practitioner kelnos on HN ("Launch HN: Keeper Tax (YC W19)") refusing to share full purchase history with a paid tax-writeoff startup unless it explicitly commits never to mine or sell that data. ([source](https://news.ycombinator.com/item?id=19283990))

### `ACCT-107` — tax_saas_cashflow_pricing (`PRIMARY`)
- **DON'T:** DO NOT price a standalone tax-tracking SaaS solely as an annual April lump sum when you have no off-season follow-on products.
- **WHEN:** Designing subscription billing for a tax-writeoff or filing-support product without year-round ancillary revenue streams.
- **WHY:** Concentrating all revenue into a single April annual charge starves the company of operating cash flow for the rest of the year and forfeits revenue from customers who drop out mid-year before ever using the compiled data.
- **PROOF:** Practitioner kelnos on HN ("Launch HN: Keeper Tax (YC W19)") explaining why $10/month beats $120/year paid in April for cash flow and keeping fees from mid-year cancellations when no follow-on products exist. ([source](https://news.ycombinator.com/item?id=19283990))

### `ACCT-108` — irs_transcript_reconciliation (`PRIMARY`)
- **DON'T:** DO NOT rely on IRS Get Transcript records pulled on or before April 15 as a complete inventory of your third-party tax filings.
- **WHEN:** When reconciling W-2s, 1099s, and other IRS-reported income documents ahead of the April 15 US tax filing deadline.
- **WHY:** IRS account transcripts are typically still incomplete on April 15 and only become reasonably complete by mid-summer, causing premature reliance to miss late-posted forms and trigger underreporting notices.
- **PROOF:** HN veteran sokoloff in "IRS audits poorest families at five times the rate for everyone else" (id=32430032), noting they check irs.gov/individuals/get-transcript annually but find it incomplete on April 15 until mid-summer. ([source](https://news.ycombinator.com/item?id=32430032))

### `ACCT-115` — cloud_datacenter_physical_audit_tours (`PRIMARY`)
- **DON'T:** DO NOT promise or attempt to arrange a physical datacenter tour of a hyperscale cloud provider like AWS to satisfy a client's compliance audit.
- **WHEN:** When a prospective enterprise client's compliance team demands physical facility inspections for workloads hosted on public cloud infrastructure.
- **WHY:** Hyperscale providers like AWS will flatly reject physical tour requests, and failing to align expectations beforehand leads client security teams to suspect concealment and stall or jeopardize the contract.
- **PROOF:** HN veteran oliwarner in "Our security auditor is an idiot (2011)" (id=36382456), describing bending over backwards for a client inspecting low-grade PII only to be refused by AWS and accused of hiding something until high-level meetings explained AWS's third-party certifications. ([source](https://news.ycombinator.com/item?id=36382456))

### `ACCT-117` — datacenter_cable_color_segregation (`PRIMARY`)
- **DON'T:** NEVER patch a server in a physically segregated security network using an Ethernet cable color assigned to a different network zone.
- **WHEN:** When cabling or maintaining multi-tenant or air-gapped datacenter racks governed by strict network-isolation compliance controls.
- **WHY:** Even if both ends of the cable terminate inside the same isolated network 1U apart, any visual inspection or audit spotting a mismatched cable color immediately triggers a formal security incident.
- **PROOF:** HN veteran gizmo686 in "Our security auditor is an idiot (2011)" (id=36382456), describing a datacenter with non-touching networks where plugging a blue cable into a red server causes an incident even when the other end connects to another red server 1U down. ([source](https://news.ycombinator.com/item?id=36382456))

### `ACCT-118` — shared_cdn_ip_allowlisting (`PRIMARY`)
- **DON'T:** DO NOT allowlist the entire IP address range of a shared multi-tenant CDN or edge provider to satisfy a vendor's infrastructure migration request.
- **WHEN:** When a third-party vendor moves behind a shared edge network like Cloudflare and asks your security team to whitelist all provider IPs.
- **WHY:** Allowlisting a shared CDN's entire IP space punches a blanket hole for every unrelated tenant sharing those edge nodes, nullifying IP-based network access controls across your security platform.
- **PROOF:** HN veteran ocdtrekkie in "Our security auditor is an idiot (2011)" (id=36382456), noting a vendor moving to Cloudflare asked to whitelist Cloudflare's entire IP set on their security platform and had to be refused. ([source](https://news.ycombinator.com/item?id=36382456))

### `ACCT-024` — auditor_tenure_risk (`ENCYC`)
- **DON'T:** DO NOT treat decades-long audit continuity from an incumbent external auditor as proof of financial-reporting integrity when whistleblower evidence and internal document leaks indicate systemic malpractice.
- **WHEN:** Board, investor, or regulatory assessment of a long-tenured external auditor (Ernst & Young at Wirecard) amid sustained external fraud allegations.
- **WHY:** Long-tenured audit relationships can fail to challenge persistent accounting malpractice across complex payment subsidiaries, delaying detection until multi-billion-euro losses trigger insolvency and criminal arrests.
- **PROOF:** Wirecard scandal scrutiny of longtime auditor Ernst & Young following 2019 Financial Times whistleblower/internal-document investigations and Wirecard's June 25, 2020 insolvency over €1.9 billion in missing funds. ([source](https://en.wikipedia.org/wiki/Wirecard_scandal))

### `ACCT-025` — bank_liquidity_risk (`ENCYC`)
- **DON'T:** NEVER concentrate a leveraged investment bank's balance sheet in illiquid subprime mortgage exposures whose funding stability depends on unbroken credit-rating endorsements and short-term client retention.
- **WHEN:** Major U.S. investment bank (e.g., fourth-largest, ~25,000 employees) operating across fixed-income, derivatives, and trading during a subprime mortgage crisis (2008).
- **WHY:** Credit rating agency asset devaluations trigger simultaneous client exodus and stock-price collapse, stranding illiquid holdings and forcing Chapter 11 bankruptcy, global market contagion, and piecemeal division sell-offs.
- **PROOF:** Lehman Brothers Chapter 11 bankruptcy on September 15, 2008 (largest in U.S. history), triggered by subprime mortgage and illiquid-asset exposure, followed by global market collapse and division sales to Barclays and Nomura. ([source](https://en.wikipedia.org/wiki/Lehman_Brothers))

### `ACCT-026` — corporate_embezzlement_fraud (`ENCYC`)
- **DON'T:** NEVER falsify corporate accounts to inflate share prices and siphon stolen corporate cash into concentrated, illiquid regional real estate.
- **WHEN:** Founder- and director-dominated public outsourcing company diverting misappropriated funds into a regional real-estate market (Hyderabad, pre-2008).
- **WHY:** Parking stolen corporate funds in local property ties concealment to regional real-estate liquidity; when the property market crashes, asset illiquidity exposes a direct trail back to the falsified corporate ledger and forces confession.
- **PROOF:** Satyam Computer Services scandal (India's largest corporate fraud until 2010), uncovered in late 2008 when the Hyderabad property market collapsed and confirmed by chairman Byrraju Ramalinga Raju's 2009 confession. ([source](https://en.wikipedia.org/wiki/Satyam_scandal))

### `ACCT-027` — corporate_fraud (`ENCYC`)
- **DON'T:** NEVER conceal billions in debt from failed projects inside off-balance-sheet special purpose entities (SPEs) paired with aggressive mark-to-market accounting loopholes.
- **WHEN:** Corporate capital-project reporting involving failing deals and unconsolidated SPE structures at publicly traded issuers.
- **WHY:** Hiding project debt in SPEs masks true leverage and insolvency while inflating reported earnings until market confidence breaks, collapsing equity (Enron fell from $90.75/share in August 2000 to <$1 by November 2001) and forcing bankruptcy.
- **PROOF:** Enron Corporation Chapter 11 bankruptcy (December 2, 2001; $63.4B in assets) and $7.2B settlement of the $40B shareholder lawsuit. ([source](https://en.wikipedia.org/wiki/Enron_scandal))

### `ACCT-028` — cross_border_insolvency_governance (`ENCYC`)
- **DON'T:** DO NOT assume foreign headquarters or local-market operations insulate a U.S.-listed company from U.S. bankruptcy oversight, class-action liability, or forced management replacement after financial fraud.
- **WHEN:** Foreign-headquartered (Xiamen, China) corporation listed on a U.S. exchange (NASDAQ) facing verified revenue-inflation allegations.
- **WHY:** U.S.-listed foreign issuers remain subject to exchange delisting, U.S. Chapter 15 cross-border insolvency proceedings, federal court settlement supervision, and forced replacement of accountable executives.
- **PROOF:** Luckin Coffee's June 29, 2020 NASDAQ delisting, February 2021 U.S. Chapter 15 bankruptcy filing, December 2021 Manhattan federal judge approval of $460M debt restructuring and class-action settlements, and 2022 top-management replacement. ([source](https://en.wikipedia.org/wiki/Luckin_Coffee))

### `ACCT-029` — earnings_management (`ENCYC`)
- **DON'T:** NEVER use hyper-complex, novel recharacterizations of income, assets, or liabilities that follow the letter of accounting rules while subverting their spirit ("creative accounting").
- **WHEN:** Preparing corporate financial statements with intent to steer reader interpretation using aggressive or "innovative" classifications.
- **WHY:** Systematic misrepresentation via convoluted rule-bending blurs rapidly into outright financial and securities fraud, precipitating catastrophic investor repricing and market downturns once irregularities are exposed.
- **PROOF:** 2002 U.S. stock market downturn following accounting irregularity revelations at Enron and WorldCom (coined "creative accounting" / "Hollywood accounting" per David Ehrenstein on Mel Brooks' 1968 The Producers). ([source](https://en.wikipedia.org/wiki/Creative_accounting))

### `ACCT-030` — external_audit_verification (`ENCYC`)
- **DON'T:** NEVER sign off on the financial statements of a payment processor with licensed banking subsidiaries without independently verifying the physical existence of reported cash and trust balances.
- **WHEN:** External audits of blue-chip (DAX-index) payment processors and card-issuing groups operating licensed banking subsidiaries (Wirecard Bank AG) with international financial contracts.
- **WHY:** Failing to independently verify reported balances enables multi-year fraudulent reporting to accumulate (€1.9B missing), ending in abrupt insolvency, criminal executive arrest, and auditor malpractice investigations.
- **PROOF:** Wirecard scandal (June 25, 2020 insolvency after €1.9 billion was revealed "missing," termination and arrest of CEO Markus Braun, and malpractice scrutiny of longtime auditor Ernst & Young). ([source](https://en.wikipedia.org/wiki/Wirecard_scandal))

### `ACCT-031` — fair_value_accounting (`ENCYC`)
- **DON'T:** DO NOT rely exclusively on historical cost accounting for market-sensitive investment portfolios when current market prices diverge sharply.
- **WHEN:** Accounting for financial assets and liabilities exposed to fluctuating market prices under U.S. GAAP fair-value principles.
- **WHY:** Historical cost only summarizes past transactions and conceals real-time balance-sheet deterioration as market conditions shift, masking massive unrealized losses until insolvency erupts.
- **PROOF:** Orange County Bankruptcy (caused by failure to use mark-to-market accounting). ([source](https://en.wikipedia.org/wiki/Mark-to-market_accounting))

### `ACCT-032` — fair_value_accounting (`ENCYC`)
- **DON'T:** NEVER apply mark-to-market fair-value accounting using over-optimistic cash-flow and earnings assumptions when market prices are unavailable, volatile, or backed by unreliable information.
- **WHEN:** Valuing illiquid or long-term contracts lacking observable prices for identical or similar assets/liabilities where future income and expenses cannot be accurately valued.
- **WHY:** Subjective, over-optimistic cash-flow forecasts inflate phantom balance-sheet assets and income, producing severe volatility and sudden collapse when actual cash flows fail to materialize.
- **PROOF:** Enron scandal, bankruptcy, and closure of Arthur Andersen. ([source](https://en.wikipedia.org/wiki/Mark-to-market_accounting))

### `ACCT-033` — financial_statement_fraud (`ENCYC`)
- **DON'T:** NEVER record fraudulent balance-sheet entries to overstate assets and artificially inflate reported earnings in order to maintain a public company's stock price.
- **WHEN:** Senior executives at a large U.S. public corporation (e.g., the second-largest U.S. long-distance telecom) facing pressure to sustain stock price across multi-year reporting cycles (1999–2002).
- **WHY:** Overstating balance-sheet assets creates multi-billion-dollar ledger discrepancies that unravel under audit investigation, forcing corporate bankruptcy and resulting in multi-decade prison sentences for senior executives.
- **PROOF:** WorldCom scandal (discovered June 2002; >$3.8B fraudulent balance-sheet entries and >$11B asset overstatement; July 2002 bankruptcy; 25-year prison sentence for CEO Bernard Ebbers in 2005). ([source](https://en.wikipedia.org/wiki/WorldCom_scandal))

### `ACCT-034` — forensic_asset_tracing (`ENCYC`)
- **DON'T:** DO NOT overlook regional property-market collapses or founder real-estate distress when investigating potential account falsification and cash diversion at founder-led companies.
- **WHEN:** Forensic audits of public corporations whose founders or directors hold concentrated local property investments during a regional real-estate downturn (Hyderabad, late 2008).
- **WHY:** External property-market crashes break the asset sink concealing siphoned corporate cash, exposing an unmistakable money trail back to falsified corporate financial statements.
- **PROOF:** Late-2008 Hyderabad property market collapse leaving a forensic trail back to Satyam Computer Services' falsified accounts and forcing chairman Byrraju Ramalinga Raju's 2009 confession. ([source](https://en.wikipedia.org/wiki/Satyam_scandal))

### `ACCT-035` — forensic_due_diligence (`ENCYC`)
- **DON'T:** DO NOT assume that restricting all customer purchases to an online mobile app insulates falsified operational and financial figures from external forensic verification.
- **WHEN:** Audit or market diligence of cashless, app-gated retail networks reporting rapid unit-economic growth.
- **WHY:** External short-seller investigators can still compile empirical operational and financial dossiers that expose fabricated store-level revenue, collapsing management denials into formal fraud disclosures.
- **PROOF:** Muddy Waters Research's 2020 89-page investigative report on app-only Luckin Coffee, which forced Luckin to retract its denials and admit up to US$310 million in inflated 2019 sales revenue. ([source](https://en.wikipedia.org/wiki/Luckin_Coffee))

### `ACCT-036` — internal_audit_governance (`ENCYC`)
- **DON'T:** DO NOT accept senior-executive earnings and balance-sheet representations at face value without empowering an independent internal audit unit to inspect underlying balance-sheet entries.
- **WHEN:** Corporate governance and forensic review of large U.S. public issuers where the founder/CEO and senior executives direct financial reporting.
- **WHY:** Senior-executive collusion can conceal multi-billion-dollar asset inflation across years unless an internal audit unit independently inspects raw balance-sheet entries to expose the misstatements.
- **PROOF:** WorldCom scandal June 2002 discovery by internal audit Vice President Cynthia Cooper's unit, which identified over $3.8 billion in fraudulent balance-sheet entries despite involvement by CEO Bernard Ebbers and senior executives. ([source](https://en.wikipedia.org/wiki/WorldCom_scandal))

### `ACCT-037` — regulatory_supervision (`ENCYC`)
- **DON'T:** NEVER dismiss recurring early-stage accounting-malpractice allegations, whistleblower complaints, and leaked internal documents simply because a firm is a major index constituent holding a banking licence.
- **WHEN:** National financial supervisory authorities (e.g., BaFin) overseeing a DAX-listed financial services provider with a licensed banking subsidiary (Wirecard Bank AG).
- **WHY:** Prolonged watchdog inaction permits corrupt practices and fraudulent reporting to compound for years until press investigations with whistleblower evidence force disclosure of €1.9 billion in missing assets and sudden insolvency.
- **PROOF:** Wirecard scandal and regulatory failure of Germany's Federal Financial Supervisory Authority (BaFin) despite early-incorporation allegations and 2019 Financial Times investigations citing whistleblowers and internal documents before June 25, 2020 insolvency. ([source](https://en.wikipedia.org/wiki/Wirecard_scandal))

### `ACCT-038` — revenue_fabrication (`ENCYC`)
- **DON'T:** NEVER fabricate or inflate top-line sales revenue to justify aggressive store-count expansion and surpass incumbent competitors in public equity markets.
- **WHEN:** Hyper-growth U.S.-listed (NASDAQ) retail chain scaling rapidly beyond established incumbents (surpassing Starbucks store count in China by 2019).
- **WHY:** Falsifying annual sales figures precipitates stock collapse, trading suspension, exchange delisting, Chapter 15 bankruptcy restructuring, executive firings, and hundreds of millions in class-action and debt settlements.
- **PROOF:** Luckin Coffee accounting scandal (April 2020 admission of up to US$310M inflated 2019 revenue; NASDAQ delisting on 29 June 2020; February 2021 Chapter 15 bankruptcy; December 2021 court approval of $460M debt restructuring and class-action settlements). ([source](https://en.wikipedia.org/wiki/Luckin_Coffee))

### `ACCT-039` — revenue_recognition (`ENCYC`)
- **DON'T:** NEVER force more inventory through a distribution channel than downstream distributors can sell (trade loading / channel stuffing) to hit short-term revenue quotas.
- **WHEN:** End-of-period sales pushes by management or poorly managed sales teams attempting to meet short-term quotas or inflate top-line sales.
- **WHY:** Stuffing channels beyond true sell-through capacity artificially inflates current sales at the expense of future demand, harming long-term company performance once saturated distributors halt orders or return unsold stock.
- **PROOF:** Corporate channel stuffing / trade loading practices documented in financial reporting enforcement. ([source](https://en.wikipedia.org/wiki/Channel_stuffing))

## Tier B — Behavioral, Cognitive & Social Mechanics (6)

### `ACCT-098` — fund_fee_negotiation_forensics (`PRIMARY`)
- **DON'T:** DO NOT approve a 2-and-20 fee structure for an investment fund without concrete, auditable evidence that it will outperform lower-fee alternatives.
- **WHEN:** Negotiating or renewing alternative investment management mandates that demand 2% management fees and 20% carried interest.
- **WHY:** High fee schedules are often anchored purely on what the market will bear from uninformed buyers rather than demonstrable skill, permanently transferring compounding upside from beneficiaries to fund sponsors without any evidentiary basis for alpha.
- **PROOF:** Warren Buffett (via The Long-Term Investor) recounts asking a manager why he could charge 'two and twenty' without evidence of superior future returns, and receiving the reply: 'because I can't get three and 30.' ([source](https://www.youtube.com/watch?v=r3_41Whvr1I))

### `ACCT-100` — fiduciary_sales_incentive_audit (`PRIMARY`)
- **DON'T:** DO NOT allow lay public trustees to evaluate alternative fund pitches unassisted against Wall Street salespeople compensated solely for raising AUM.
- **WHEN:** Governing public pension boards or municipal retirement trustees who are pitched complex alternative investments by external fundraisers.
- **WHY:** Because fund salespeople capture massive guaranteed payouts simply by closing the capital raise, an asymmetric contest arises in which non-specialist public officials are systematically outmaneuvered into one-sided, fee-heavy mandates.
- **PROOF:** Warren Buffett (via The Long-Term Investor) highlights the Omaha Public Schools retirement fund collapse as 'not a fair fight' when decent public officials listen to salespeople motivated strictly by raising money where 'everything else is gravy after that.' ([source](https://www.youtube.com/watch?v=r3_41Whvr1I))

### `ACCT-106` — tax_saas_monetization_trust (`PRIMARY`)
- **DON'T:** DO NOT offer a year-round tax tracking service "for free" and then lock the user's accumulated tax data behind a paywall at April filing time.
- **WHEN:** Structuring pricing and paywalls for continuous expense-tracking or tax-preparation software used across the calendar year.
- **WHY:** Users invest months supplying sensitive financial records under the impression the tool is free; abruptly holding the compiled output hostage behind an April paywall feels deceptive, damages customer trust, and triggers backlash compared to upfront monthly billing.
- **PROOF:** Practitioner kelnos on HN ("Launch HN: Keeper Tax (YC W19)") warning that letting users run a tax tool "for free" all year only to hold the generated data hostage behind a filing-time paywall leaves a bad taste in customers' mouths. ([source](https://news.ycombinator.com/item?id=19283990))

### `ACCT-112` — password_policy_audit_compliance (`PRIMARY`)
- **DON'T:** DO NOT enforce rigid character-class password rules (upper-case, lower-case, and digits) while blocking long passphrases or hiding rules until after submission fails.
- **WHEN:** When designing or auditing authentication compliance policies for user-facing enterprise or consumer accounts.
- **WHY:** Frustrated users whose strong passphrases are unexpectedly rejected after submission fall back to predictable, weak patterns like a capitalized name plus birthday, lowering real security while passing checkbox rules.
- **PROOF:** HN veteran wisty in "Auditor's response to 'Our security auditor is an idiot'" (id=2820567), recounting how iTunes' hidden upper/lower/number rule pushed users away from strong passphrases toward capitalized names and birthdays. ([source](https://news.ycombinator.com/item?id=2820567))

### `ACCT-114` — audit_social_engineering_scope_check (`PRIMARY`)
- **DON'T:** NEVER treat an auditor's demand for sensitive access as legitimate solely because the scope requested is sweeping, blatant, and comprehensive.
- **WHEN:** When an unvetted or questionable auditor requests broad administrative secrets, keys, or system access upfront.
- **WHY:** Operators instinctively assume bad actors only ask for small things and mistake maximalist demands for official authority, enabling blatant social-engineering extraction of critical credentials or assets.
- **PROOF:** HN veteran shaggyfrog in "Our security auditor is an idiot" (id=2796423), comparing oversized auditor demands to shoplifters walking out with kayaks because asking for everything looks more legitimate than asking for one small item. ([source](https://news.ycombinator.com/item?id=2796423))

### `ACCT-116` — soc2_auditor_terminology_alignment (`PRIMARY`)
- **DON'T:** DO NOT answer a checkbox compliance auditor's direct yes/no control question with technical synonyms or architectural deep dives before stating the exact control keyword.
- **WHEN:** During SOC 2 or similar framework audit interviews when an auditor is verifying control presence against a standardized checklist.
- **WHY:** Auditors blindly mapping answers to checklist wording (such as "MFA") can fail to recognize equivalent technical implementations (such as describing TOTP and WebAuthn as "2FA"), creating unnecessary follow-up friction or mislogged gaps.
- **PROOF:** HN veteran atonse in "Our security auditor is an idiot (2011)" (id=36382456), recounting a SOC 2 auditor re-asking "do you have any MFA configured" after hearing a minute-long explanation of TOTP and WebAuthn referred to as "2FA". ([source](https://news.ycombinator.com/item?id=36382456))
