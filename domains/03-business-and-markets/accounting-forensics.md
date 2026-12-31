# Corporate Accounting & Tax Audits (`116` distilled walls · `27` Diamond S3)

> WorldCom CapEx fraud, Repo 105, §6672 payroll liability, Wayfair & 1099s  
> Pillar: [Business, Finance, Sales & Law](README.md) · [Root](../../README.md)

## Tier S — Hard Laws, Proofs, Filings, Recalls, Exploits & Precedents (87)

### `ACCT-043` — litigation_contingency_footnote_bankruptcy_lag (`DIAMOND-S3` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT treat management and legal counsel's 'more likely than not' non-recovery footnote opinion and an unqualified audit report as sufficient protection against catastrophic loss from pending fraud or rescission suits.
- **WHEN:** During audit sign-off or investment underwriting of a company facing active fraud and rescission litigation whose potential trial verdict exceeds balance-sheet liquidity.
- **WHY:** A preliminary 'more likely than not' non-recovery assessment in a financial statement footnote—even when accompanied by an unqualified audit report and independent investor legal diligence—does not prevent an adverse trial verdict from forcing the issuer into federal bankruptcy years before an appellate reversal can overturn the judgment.
- **PROOF:** Sioux, Ltd. v. Coopers & Lybrand (5th Cir. Sept. 20, 1990) (Footnote 8 of Rapada Corp.'s October 31, 1980 statements opined management and counsel believed plaintiffs would more likely than not fail in the Ratner fraud/rescission litigation and Coopers & Lybrand issued an unqualified audit report; $5.6 million VC investors suffered insolvency losses when an April 1982 $13 million jury verdict drove Rapada into federal bankruptcy before the 5th Circuit reversed the judgment in Ratner v. Sioux Natural Gas Corp., 770 F.2d 512 (5th Cir. 1985)). ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `ACCT-045` — debt_classification (`DIAMOND-S3` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER classify revolving credit borrowings as long-term debt when the credit agreement pairs a subjective acceleration clause with a traditional lock-box arrangement, even if stated maturity or automatic renewal extends beyond 12 months.
- **WHEN:** Classifying revolving credit facility balances on the consolidated balance sheet where cash receipts sweep through a lock-box and the lender holds a subjective acceleration clause.
- **WHY:** Under US GAAP (ASC 470-10-45-5), combining a subjective acceleration clause with a lock-box arrangement that automatically applies customer remittances to pay down the revolver makes the obligation effectively callable on demand, forcing short-term debt classification and triggering Item 4.02 non-reliance even when total liabilities, net income, equity, and cash flows are unchanged.
- **PROOF:** Star Equity Holdings, Inc. (CIK 0000707388, Form 8-K filed 2021-03-29) restated all periods from March 31, 2019 onward after reclassifying its Sterling National Bank revolver (maturing March 2024) and EdgeBuilder/Glenbrook Gerber Finance revolver (automatic annual renewal) from long-term to short-term debt due to paired subjective acceleration clauses and lock-box requirements. ([source](https://www.sec.gov/Archives/edgar/data/707388/000092189521000879/form8k09271004_03302021.htm))

### `ACCT-049` — cash_flow_fx_reconciliation (`DIAMOND-S3` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER park unrealized foreign-exchange gains and losses inside the bottom 'Effect of exchange rate changes on cash' cash-flow line instead of reconciling them within 'Net cash flows used in operating activities'.
- **WHEN:** Preparing consolidated statements of cash flows under the indirect method when subsidiaries or monetary balances generate unrealized foreign currency remeasurement gains or losses.
- **WHY:** Only the translation effect of exchange rate changes on cash and cash equivalents held in foreign currencies belongs in the bottom cash-reconciliation line; non-cash unrealized FX transaction/remeasurement gains and losses included in net loss must be reversed inside Operating Activities, or Operating Cash Flow is materially misstated even though ending cash and the balance sheet are unaffected.
- **PROOF:** SmartKem, Inc. (CIK 0001817760, Form 8-K filed 2022-08-15) issued an Item 4.02 non-reliance notice covering its FY2021 Form 10-K and Form 10-Qs from March 31, 2021 through March 31, 2022 because placing unrealized FX gains/losses in 'Effect of exchange rate changes on cash' instead of operating cash flows overstated net cash used in operating activities across every period. ([source](https://www.sec.gov/Archives/edgar/data/1817760/000110465922091420/tm2223484-1_8k.htm))

### `ACCT-051` — equity_issuance_costs (`DIAMOND-S3` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER capitalize or net general operating costs against equity proceeds as stock issuance costs when issuing convertible preferred stock.
- **WHEN:** Allocating legal, advisory, or administrative expenditures incurred alongside a convertible preferred stock financing on interim or annual financial statements.
- **WHY:** Only specific incremental costs directly attributable to a successful equity offering may reduce additional paid-in capital/proceeds; classifying ongoing or non-incremental expenses as issuance costs shifts period expenses off the income statement into equity, understating operating loss and triggering an Item 4.02 restatement despite zero change in cash.
- **PROOF:** Titan Pharmaceuticals, Inc. (CIK 0000910267, Form 8-K filed 2024-04-01) issued an Item 4.02 non-reliance notice on its Q3 2023 Form 10-Q after year-end audit review revealed $406,000 had been inappropriately classified as equity issuance costs for Series AA Convertible Preferred Stock instead of operating expense for the three- and nine-month periods ended September 30, 2023. ([source](https://www.sec.gov/Archives/edgar/data/910267/000182912624002106/titanpharma_8k.htm))

### `ACCT-052` — rd_prepaid_cutoff (`DIAMOND-S3` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER expense upfront vendor or clinical service payments immediately into R&D during quarterly closes without testing whether future economic benefits require Prepaid Asset capitalization.
- **WHEN:** Recording R&D vendor retainers, clinical trial deposits, or advance service billings during interim quarterly closes before goods are delivered or services performed.
- **WHY:** Cash disbursement does not govern expense recognition under accrual GAAP; expensing unconsumed advances front-loads R&D burn into earlier quarters and understates current/other assets on the balance sheet, forcing multi-quarter Item 4.02 restatements at year-end audit even when ending cash is identical.
- **PROOF:** Annovis Bio, Inc. (CIK 0001477845, Form 8-K filed 2023-03-06) declared non-reliance on all three 2022 Form 10-Q filings (March 31, June 30, and September 30, 2022) after its year-end close revealed material amounts had been expensed as R&D that should have been classified as prepaid assets and other assets. ([source](https://www.sec.gov/Archives/edgar/data/1477845/000110465923029078/tm238624d1_8k.htm))

### `ACCT-060` — spac_temporary_equity_classification (`DIAMOND-S3` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER classify any portion of SPAC IPO or overallotment redeemable common stock as permanent equity based on a charter's $5,000,001 minimum net tangible assets threshold.
- **WHEN:** Accounting for SPAC public common stock subject to possible redemption upon future events outside the issuer's control under ASC 480-10-S99.
- **WHY:** Because redemption is triggered by events outside the SPAC's control, ASC 480-10-S99 requires 100% of redeemable shares to be carried in temporary equity at redemption value; excluding a charter net-tangible-asset slice misstates permanent vs. mezzanine equity, APIC, and accumulated deficit, invalidating the IPO balance sheet and subsequent 10-Qs.
- **PROOF:** Global Consumer Acquisition Corp (CIK 0001846288, SEC Form 8-K filed 2021-11-24) restated its June 28, 2021 balance sheet and June 30, 2021 Form 10-Q after initially carving out permanent equity under its $5,000,001 charter threshold instead of recording all redeemable shares in temporary equity against APIC, accumulated deficit, and common stock. ([source](https://www.sec.gov/Archives/edgar/data/1846288/000110465921143642/tm2133749d1_8ka.htm))

### `ACCT-061` — spac_eps_allocation (`DIAMOND-S3` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER reclassify SPAC redeemable common shares from permanent equity to temporary equity without recalculating and reallocating net income or loss in EPS across share classes.
- **WHEN:** Restating or adjusting balance sheet equity classification between permanent equity and ASC 480-10-S99 temporary equity for redeemable SPAC shares.
- **WHY:** Changing redeemable common stock to temporary equity alters the contractual participation rights and two-class/proportional earnings allocation mechanics; leaving historical EPS unadjusted leaves reported net income or loss per share misallocated across classes even though net income itself did not change.
- **PROOF:** Global Consumer Acquisition Corp (CIK 0001846288, SEC Form 8-K filed 2021-11-24) was forced to restate its earnings per share calculation to allocate net income (loss) proportionally evenly in connection with reclassifying its redeemable common stock to temporary equity. ([source](https://www.sec.gov/Archives/edgar/data/1846288/000110465921143642/tm2133749d1_8ka.htm))

### `ACCT-070` — lease_straightline_cutoff (`DIAMOND-S3` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER recognize full monthly lease revenue or expense direct costs upfront in the billing month for mid-month leases solely because early termination does not entitle the lessee to a refund.
- **WHEN:** Recognizing revenue and direct costs on month-to-month equipment leases commencing throughout a calendar month under ASC 840 or ASC 842.
- **WHY:** Contractual entitlement to the full monthly payment regardless of early termination does not accelerate the lease service period; both ASC 840 and ASC 842 mandate straight-line (daily pro-rata) recognition of lease revenue and matching deferral of direct costs across month-end.
- **PROOF:** Viemed Healthcare, Inc. (VMD, CIK 0001729149, SEC Form 8-K filed 2020-03-03) restated its Q2 and Q3 2019 financial statements after recognizing full monthly durable medical equipment rental revenue in the billing month instead of deferring and recognizing both net revenues and associated direct costs on a daily pro-rata (straight-line) basis under ASC 840 and ASC 842. ([source](https://www.sec.gov/Archives/edgar/data/1729149/000172914920000002/form8-kq42019earningsrelea.htm))

### `ACCT-073` — divisible_payroll_tax_refund_procedure (`DIAMOND-S3` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT pay only a single quarter's one-employee trust fund tax when suing for a § 6672 refund covering multiple delinquent quarters, or assume a partial payment shields the rest from counterclaim.
- **WHEN:** When contesting a multi-quarter 26 U.S.C. § 6672 trust fund assessment in the U.S. Court of Federal Claims under the divisible-tax partial-payment rule.
- **WHY:** Employment trust fund taxes are divisible per quarter and per employee, requiring payment of one employee's withheld tax for each contested quarter (all four quarters of 2009 in Noffke), and filing the refund complaint immediately triggers a government counterclaim for the entire unpaid assessment balance.
- **PROOF:** Noffke v. United States, No. 14-106T (Court of Federal Claims, 2016-12-13): Mark V. Noffke paid the trust fund portion for one employee for each of Q1, Q2, Q3, and Q4 2009 for BOOMj.com, Inc. to sue for refund, triggering a government counterclaim for all unpaid portions. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `ACCT-076` — tax_litigation_6103_discovery (`DIAMOND-S3` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT rely on civil discovery motions in a § 6672 refund suit to compel production of a co-responsible individual's personal federal tax transcripts.
- **WHEN:** When a § 6672 plaintiff attempts to prove that payments or a settlement by a third-party co-responsible officer should reduce the plaintiff's own penalty liability.
- **WHY:** Third-party federal tax transcripts are protected return information under 26 U.S.C. § 6103; under 26 U.S.C. § 6103(e)(9), the government satisfies disclosure by providing the corporate entity's transcripts and stating the co-responsible party's collection/liability status, causing motions to compel—even for in camera review—to be denied.
- **PROOF:** Jenkins v. United States (Court of Federal Claims, 2009-12-14): court denied Timothy L. Jenkins's motion to compel Gary Puckrein's federal tax transcripts under 26 U.S.C. § 6103 after the government produced DDI's corporate transcripts and a § 6103(e)(9) disclosure. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `ACCT-077` — trust_fund_co_officer_oic (`DIAMOND-S3` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER assume a co-responsible officer's IRS Offer in Compromise reducing that officer's § 6672 liability to zero eliminates or reduces your own § 6672 assessment.
- **WHEN:** When multiple corporate officers are assessed under 26 U.S.C. § 6672 for the same unpaid corporate payroll taxes and one officer settles via an Offer in Compromise.
- **WHY:** An Offer in Compromise that reduces one co-responsible officer's personal § 6672 liability to zero does not extinguish the underlying unpaid corporate withholding tax or bar the IRS from pursuing and levying another responsible officer for the full unpaid trust fund penalty.
- **PROOF:** Jenkins v. United States (Court of Federal Claims, 2009-12-14): although co-officer Gary Puckrein entered an offer in compromise reducing his § 6672 liability for Dialogue Diaspora, Inc. to zero, the IRS collected the § 6672 penalty against Timothy L. Jenkins by levy. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `ACCT-081` — chapter_13_debt_ceiling_6672 (`DIAMOND-S3` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT file Chapter 13 personal bankruptcy assuming a disputed § 6672 IRS trust fund claim is excluded from statutory Chapter 13 eligibility debt limits.
- **WHEN:** When an individual debtor with a large disputed IRS § 6672 assessment files Chapter 13 and objects to the IRS proof of claim.
- **WHY:** Under 11 U.S.C. § 109(e), an IRS § 6672 responsible-person claim counts toward statutory Chapter 13 debt ceilings regardless of whether it is classified as secured or unsecured; if the debtor's claim objection is overruled, the allowed debt immediately disqualifies the debtor from Chapter 13 relief.
- **PROOF:** In re Bourque, 153 B.R. 87 (Bankr. D. Mass. 1993-04-12): Janice T. Bourque listed a disputed $364,414.20 IRS claim and the IRS filed a $390,046.41 § 6672 proof of claim for COPYQUIK, INC.; the court noted overruling her objection would render her ineligible for Chapter 13 under 11 U.S.C. § 109(e). ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `ACCT-091` — responsible_officer_sales_tax_excise_classification (`DIAMOND-S3` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER schedule a state responsible-officer corporate sales tax assessment as a dischargeable general unsecured debt in Chapter 7 without accounting for 11 U.S.C. § 507(a)(7)(E) excise-tax priority.
- **WHEN:** When preparing Chapter 7 bankruptcy schedules or adversary dischargeability complaints for officers personally assessed for a corporation's unpaid retail sales taxes.
- **WHY:** Even though the liability is imposed derivatively on officers under a state responsible-officer statute rather than directly on the retail sale, bankruptcy appellate courts classify it as an "excise tax" under 11 U.S.C. § 507(a)(7)(E), making it nondischargeable under 11 U.S.C. § 523(a)(1)(A).
- **PROOF:** George v. California State Board of Equalization (In re George), 95 B.R. 718 (B.A.P. 9th Cir. 1989), affirming summary judgment that a $10,935.28 Cal. Rev. & Tax. Code § 6829 responsible-officer liability was an "excise tax" under § 507(a)(7)(E) and nondischargeable under § 523(a)(1)(A). ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `ACCT-092` — cba_trust_fund_withholding_exposure (`DIAMOND-S3` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER disburse worker stipends or program payments from a union or multi-employer collective-bargaining trust fund without income tax withholding on the belief that trust status exempts the payer.
- **WHEN:** When an industry joint board or educational trust fund created under a collective bargaining agreement makes direct cash payments to covered workers.
- **WHY:** The IRS can assess the trust fund directly for multi-year unwithheld income taxes, statutory interest, and failure-to-withhold penalties across every recipient payment, leaving the fund liable for the full uncollected tax burden.
- **PROOF:** In re Educational Fund of the Electrical Industry v. United States, 426 F.2d 1053 (2d Cir. 1970), upholding $168,338.53 (less $45.76) in assessed withholding taxes, interest, and penalties for 1958–1961 against a Local 3 IBEW/employer joint educational trust fund. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `ACCT-093` — withholding_refund_per_recipient_proof_burden (`DIAMOND-S3` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT litigate a refund claim for assessed payroll withholding taxes, interest, and penalties unless you can prove for each individual recipient that the payee reported the payment and paid the income tax due.
- **WHEN:** When a payer or trust fund seeks recovery in district court of previously paid IRS assessments for unwithheld income taxes on worker disbursements.
- **WHY:** Courts reject aggregate refund theories once withholding was required; relief from the withholding tax assessment is strictly limited on a recipient-by-recipient basis to the exact tax attributable to payments affirmatively proven at trial to have been self-reported and paid by the payee.
- **PROOF:** In re Educational Fund of the Electrical Industry v. United States, 426 F.2d 1053 (2d Cir. 1970), affirming dismissal of a $168,338.53 refund suit except for $45.76 attributable to a single $140 payment proven at trial to have been reported and paid by that one individual. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `ACCT-119` — crypto_hard_fork_unsold_tax_liability (`DIAMOND-S3` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT assume hard-forked cryptocurrency carries zero current-year tax liability simply because you have not sold or unloaded the new coins.
- **WHEN:** When holding cryptocurrency across a chain split or hard fork where you gain dominion and control over the forked asset at a non-zero fair market value.
- **WHY:** Under IRS guidance, tax is triggered at receipt of the new asset rather than at sale, leaving holders owing ordinary income tax at their marginal rate in USD even if they still hold illiquid or crashing forked coins.
- **PROOF:** HN veteran nothanks1 in "IRS issues additional guidance on tax treatment for cryptocurrency" (id=21206142), noting holders of unsold BTG and BSV bags owe marginal income tax in USD regardless of whether they unloaded the coins. ([source](https://news.ycombinator.com/item?id=21206142))

### `ACCT-122` — rpo_rollover_consumption_timing_lag (`DIAMOND-S3` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT treat Remaining Performance Obligations (RPO) in prepaid credit contracts as a deterministic 12-month revenue waterfall.
- **WHEN:** Capacity-credit SaaS models recognizing revenue under ASC 606 upon consumption while granting unused-credit rollover rights at renewal.
- **WHY:** Unlike ratable seat subscriptions, ASC 606 defers revenue until credits are actually burned; delayed customer deployment and renewal rollover clauses push recognized revenue out past the original contract period, breaking cRPO conversion models.
- **PROOF:** Snowflake's Form 10-K explicitly warns investors that RPO is driven by customer consumption and not indicative of future product revenue growth, citing slower-than-expected drawdowns and credit rollover clauses upon renewal. ([source](https://investors.snowflake.com/financials/quarterly-results/default.aspx))

### `ACCT-124` — interchange_mix_compression (`DIAMOND-S3` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT underwrite embedded payment gross margins on a fixed flat card rate without stress-testing rewards-card mix shifts and debit interchange cap vacatur.
- **WHEN:** When a vertical POS or SaaS PayFac charges merchants a uniform blended flat fee while absorbing underlying Visa/Mastercard interchange schedules.
- **WHY:** Interchange varies steeply by card tier while flat merchant pricing stays fixed: consumer shifts toward premium rewards cards destroy two-thirds of residual spread on identical tickets, and judicial vacatur of Regulation II debit caps threatens the entire debit cross-subsidy.
- **PROOF:** Elriz Technology's Oct 2026 Visa USA interchange audit on a $20 lunch at Square Free's 2.6%+$0.15 ($0.67 fee) shows capped big-bank debit ($0.23 Reg II interchange) leaves $0.44 residual, whereas Visa Signature (2.6% = $0.52) leaves just $0.15 (-66%); the Eighth Circuit vacated Reg II's cap in late 2026. ([source](https://elriztechnology.com/blog/how-pos-companies-make-money/))

### `ACCT-128` — haas_asc842_embedded_lease (`DIAMOND-S3` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER report bundled HaaS or RaaS subscription fees as pure SaaS ARR or assume straight-line service accounting without auditing contracts for ASC 842 embedded leases.
- **WHEN:** When a HaaS or RaaS contract dedicates identifiable physical hardware at a customer site in exchange for multi-year periodic payments.
- **WHY:** Dedicated hardware triggers ASC 842 lessor accounting: Sales-Type classification recognizes hardware revenue and COGS upfront (turning ARR into a financing receivable), while Operating Lease classification keeps hardware depreciating inside COGS, compressing margins below SaaS 70-80% benchmarks and prompting debt-like EV adjustments.
- **PROOF:** Hardfin, PwC, and Aventis Advisors ASC 842 analyses show lessor classification splits HaaS deals between upfront Sales-Type COGS/revenue and balance-sheet Operating Lease depreciation, while public RaaS 10-K filings embed hardware depreciation in Cost of Revenues. ([source](https://blog.hardfin.com/hardware-as-a-service-haas-accounting-the-3-standards-your-finance-team-needs-to-know))

### `ACCT-132` — bnpl_cecl_provisioning_lag (`DIAMOND-S3` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER scale held-for-investment multi-month BNPL installment loans off short-duration Pay-in-4 working-capital assumptions without reserving equity for upfront CECL provisioning lag.
- **WHEN:** Transitioning a BNPL portfolio from ~39-day Pay-in-4 receivables to 6–24 month interest-bearing loans retained on balance sheet.
- **WHY:** Under CECL accounting, 100% of lifetime expected credit losses must be expensed at origination on day one while interest income accrues linearly over 6–24 months; accelerating loan originations mechanically widens GAAP losses and consumes regulatory/equity capital before yield arrives.
- **PROOF:** Klarna swung to ~$1.65B in operating losses in 2022 with credit provisions peaking near ~0.96% of GMV during rapid expansion before tight underwriting resets compressed provisions to 0.45%–0.72% of GMV, yet still posted a $273M net loss in FY2025. ([source](https://sacra.com/c/klarna/))

### `ACCT-136` — non_cpeo_double_fica_reset (`DIAMOND-S3` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT migrate client employees onto a non-certified PEO or staffing W-2 mid-calendar-year without pricing or preventing statutory FICA/FUTA wage-base resets.
- **WHEN:** Transitioning active mid-year W-2 employees from a client entity into a traditional (non-CPEO) PEO or staffing co-employment arrangement.
- **WHY:** Because a traditional uncertified PEO is treated as a separate legal employer lacking IRC § 3515 Certified PEO continuity rules, mid-year onboarding resets the annual Social Security (FICA) and FUTA taxable wage-base caps—causing duplicate employer payroll tax charges on high earners and employee over-withholding disputes that wreck client economics.
- **PROOF:** IRS CPEO rules (IRC § 3515) and PEO tax analyses document that without Certified PEO status or predecessor-successor continuity, mid-year transfers restart annual FICA and FUTA wage-base caps ('double FICA'). ([source](https://www.trinet.com/insights/aca-fact-sheet-full-time-variable-hour-and-seasonal-employees))

### `ACCT-137` — ibuying_lcnrv_asymmetry (`DIAMOND-S3` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER model iBuyer inventory on a portfolio-netted mark-to-market basis where winning properties offset underwater homes
- **WHEN:** Carrying physical single-family homes as GAAP inventory on a corporate balance sheet across quarterly reporting cycles
- **WHY:** Under GAAP lower-of-cost-or-net-realizable-value (LCNRV), write-downs are recorded property-by-property into Cost of Revenue, expected gains on appreciated homes cannot offset losers, and valuation adjustments cannot be reversed upward if prices rebound.
- **PROOF:** Opendoor's Form 10-K disclosures reflect property-by-property LCNRV accounting that forced $737M in non-offsettable, non-reversible inventory valuation adjustments in FY 2022. ([source](https://www.sec.gov/Archives/edgar/data/1801169/000180116923000024/open-20221231.htm))

### `ACCT-006` — corporate_governance (`DIAMOND-S3` · `SPEC` · `ENCYC`)
- **DON'T:** DO NOT assume privately held companies are exempt from the Sarbanes–Oxley Act (SOX) when destroying records or impeding federal investigations.
- **WHEN:** Privately held U.S. corporations facing or anticipating a federal investigation.
- **WHY:** While most SOX governance sections target public company boards, management, and public accounting firms, SOX criminal provisions—including willful destruction of evidence to impede a federal investigation—apply directly to private companies as well.
- **PROOF:** Sarbanes–Oxley Act of 2002 (Pub. L. 107–204, 116 Stat. 745, enacted July 30, 2002). ([source](https://en.wikipedia.org/wiki/Sarbanes%E2%80%93Oxley_Act))

### `ACCT-009` — forensic_accounting (`DIAMOND-S3` · `SPEC` · `ENCYC`)
- **DON'T:** DO NOT apply Benford's law as a fraud test to single-order-of-magnitude datasets or treat leading significant digits as statistically independent of subsequent digits.
- **WHEN:** Running digit-distribution tests on narrowly bounded number sets or testing multi-digit combinations across first, second, and third positions.
- **WHY:** Benford's law requires values spanning multiple orders of magnitude to approximate logarithmic uniformity, and the 1995 joint-distribution corollary proves significant digits are statistically dependent; ignoring either condition yields false-positive anomaly flags.
- **PROOF:** Frank Benford (1938), "The Law of Anomalous Numbers", and the 1995 nth-digit and joint-distribution generalizations. ([source](https://en.wikipedia.org/wiki/Benford%27s_law))

### `ACCT-019` — payroll_tax_liability (`DIAMOND-S3` · `SPEC` · `ENCYC`)
- **DON'T:** NEVER fail to remit withheld employee Medicare and Social Security deductions to tax authorities under the assumption that corporate business-entity status shields directors or officers.
- **WHEN:** U.S. business entity obligated to collect and pay over required payroll deductions on behalf of employees.
- **WHY:** Unpaid employee-side payroll deductions pierce entity insulation, triggering personal assessment of the Trust Fund Recovery Penalty directly against the business entity's directors or officers.
- **PROOF:** U.S. Trust Fund Recovery Penalty enforcement assessing personal tax penalties against directors or officers of business entities that failed to pay employee Medicare and Social Security deductions. ([source](https://en.wikipedia.org/wiki/Trust_Fund_Recovery_Penalty))

### `ACCT-041` — securitization_lease_model_validation (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT rely on unverified custom financial models to project income and expense across multi-year auto lease securitization transactions without independent model-logic verification.
- **WHEN:** When booking periodic income and expense from structured auto lease securitization pools over multi-year reporting periods.
- **WHY:** Accounting errors embedded in a predictive securitization cash-flow model compound silently across every reporting period the pools remain active, distorting cumulative earnings over multiple years and forcing a retroactive multi-year restatement of operating results once discovered.
- **PROOF:** Merzin v. Provident Financial Group, Inc., 311 F. Supp. 2d 674 (S.D. Ohio 2004) (March 5, 2003 restatement of 1997 through 2002 operating results caused by accounting errors in a financial model created to predict income and expense on nine auto lease securitization transactions). ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `ACCT-042` — lease_classification_income_timing_restatement (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER dismiss an improper lease classification on securitized auto leases as inconsequential merely because it shifts income timing rather than reducing total lifetime income.
- **WHEN:** When reviewing lease classification on securitized auto lease portfolios across multi-year financial reporting windows.
- **WHY:** Even when misclassifying leases only shifts the timing of income recognition without lowering total lifetime income, rectifying the classification retroactively eliminates tens of millions of dollars of previously reported earnings across prior periods, triggering material restatements and securities fraud claims.
- **PROOF:** Merzin v. Provident Financial Group, Inc., 311 F. Supp. 2d 674 (S.D. Ohio 2004) (April 15, 2003 second restatement correcting auto lease classification reduced reported income by $44.4 million for the eight-year period from 1994 through 2002 despite management characterizing the error as a timing shift rather than an income reduction). ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `ACCT-044` — broker_dealer_interpartnership_audit (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER issue a clean audit opinion on a registered broker-dealer without auditing its interpartnership account with an affiliated unregistered investment vehicle.
- **WHEN:** When an audited registered broker-dealer maintains an interpartnership account or funds flow with a related unregistered investment vehicle and a commonly controlled investment advisor.
- **WHY:** Auditing only the regulated broker-dealer while leaving the interpartnership account with an unregistered affiliate unexamined allows multi-entity fraudsters to conceal a Ponzi scheme across entity boundaries for over a decade (1996–2009) behind an unqualified audit opinion, exposing the auditor to § 10(b) and aiding-and-abetting litigation even where the pleaded audit omissions are ultimately characterized as negligent 'shoddy' auditing rather than scienter-level recklessness.
- **PROOF:** Iowa Public Employees' Retirement System v. Deloitte & Touche LLP (S.D.N.Y. 2013-09-27, denying reconsideration of 919 F. Supp. 2d 321): Paul Greenwood and Stephen Walsh ran a multimillion-dollar Ponzi scheme (1996–2009) using registered broker-dealer WG Trading Company, LP (WGTC), registered investment advisor Westridge Capital Management, Inc. (WCM), and unregistered investment vehicle WG Trading Investors, L.P. (WGTI), while auditor Deloitte & Touche issued a clean opinion on WGTC without auditing the WGTC–WGTI interpartnership account. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `ACCT-046` — equity_investment_measurement (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER route unrealized gains or losses on equity securities into Other Comprehensive Income (OCI) instead of Net Income merely because the shares sit in a third-party trust account under a contractual sale lock-up.
- **WHEN:** Accounting for mark-to-market fair value changes on equity investments subject to transfer lock-ups or held in third-party escrow/trust accounts under ASU 2016-01 (ASC 321 / Subtopic 825-10).
- **WHY:** ASU 2016-01 eliminated available-for-sale OCI treatment for equity investments; contractual lock-ups and external trust custody do not exempt the investment from fair-value-through-net-income recognition, so booking unrealized swings to OCI misstates net income (loss) and forces an Item 4.02 restatement despite zero impact on cash or liquidity.
- **PROOF:** Black Ridge Oil & Gas, Inc. (CIK 0001490161, Form 8-K filed 2020-05-15) restated its FY2019 Form 10-K and Q3 2019 Form 10-Q under ASU 2016-01 (Subtopic 825-10) after auditor M&K CPAS, PLLC determined that unrealized gains/losses on Allied Esports Entertainment, Inc. shares held in a Continental Stock trust account under lock-up until August 2020 had to be recognized in net income rather than OCI. ([source](https://www.sec.gov/Archives/edgar/data/1490161/000168316820001630/brog_8k.htm))

### `ACCT-047` — cash_flow_statement_classification (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER net losses on the disposal of assets against capital expenditure cash outflows in Investing Activities instead of adding those non-cash losses back in Operating Activities on the Statement of Cash Flows.
- **WHEN:** Preparing the indirect-method Consolidated Statement of Cash Flows for a period containing fixed-asset disposals and capital expenditures.
- **WHY:** A loss on disposal is a non-cash charge embedded in net income, not an investing cash inflow or CapEx reduction; subtracting it from investing CapEx outflows simultaneously understates investing cash outflows and overstates operating cash outflows (or understates operating cash inflows), triggering an Item 4.02 restatement even with zero impact on ending cash or the income statement.
- **PROOF:** BRC Inc. (CIK 0001891101, Form 8-K filed 2024-03-06) declared non-reliance on its Q3 2023 Form 10-Q because reporting asset disposal losses as a reduction to capital expenditure cash outflows overstated cash used in operating activities and understated cash used in investing activities by $4.4 million for the nine months ended September 30, 2023. ([source](https://www.sec.gov/Archives/edgar/data/1891101/000114036124011734/ef20023446_8k.htm))

### `ACCT-048` — cash_flow_noncash_capex (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER apply unverified accrual-subtraction formulas for non-cash capital expenditures in the cash flow bridge without reconciling unpaid PP&E additions directly between Investing CapEx and Operating working capital.
- **WHEN:** Adjusting Consolidated Statement of Cash Flows operating and investing sections for capital expenditures accrued in accounts payable or accrued liabilities at period end.
- **WHY:** Miscalculating the change in unpaid capital expenditures fails to strip non-cash CapEx out of Investing Activities and misstates the Accounts Payable working-capital adjustment in Operating Activities by an equal and offsetting amount, distorting Operating Cash Flow and Free Cash Flow metrics while leaving total cash unchanged.
- **PROOF:** BRC Inc. (CIK 0001891101, Form 8-K filed 2024-03-06) restated its Q3 2023 Form 10-Q cash flow statement after discovering that an incorrect calculation method for the non-cash portion of capital expenditures overstated cash used in operating activities and understated cash used in investing activities by approximately $2.3 million. ([source](https://www.sec.gov/Archives/edgar/data/1891101/000114036124011734/ef20023446_8k.htm))

### `ACCT-054` — balance_sheet_and_cash_flow_classification (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER dismiss long-term-to-short-term debt and deferred-tax balance sheet reclassifications or investing cash-flow misclassifications as immaterial solely because debt covenants remain unbroken.
- **WHEN:** Assessing materiality of current-versus-noncurrent debt, deferred tax, and available-for-sale securities cash flow misclassifications across comparative 10-K periods.
- **WHY:** Working capital ratios, current liquidity metrics, and investing cash flow composition are primary decision inputs for investors independent of technical loan-covenant default thresholds; shifting $10.8M+ between long-term and short-term obligations distorts liquidity analysis and mandates restatement alongside material weakness disclosure.
- **PROOF:** Central Vermont Public Service Corp (CIK 0000018808, Form 8-K filed 2006-03-14) restated its 2004 balance sheet and 2003-2004 cash flow statements to reclassify $10.8 million of long-term debt to short-term, ~$3.0 million of deferred income taxes from long-term to short-term, and available-for-sale securities within investing cash flows, even after determining debt covenants were unaffected. ([source](https://www.sec.gov/Archives/edgar/data/18808/000001880806000036/fnl8k.htm))

### `ACCT-059` — convertible_debt_derivatives (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER omit fair-value measurement and separate classification for warrants and embedded derivative features on convertible debt on the assumption that non-cash adjustments leave cash and total assets untouched.
- **WHEN:** Accounting for convertible debt issuances that include attached warrants or embedded conversion/redemption features requiring bifurcation and fair-value measurement under ASC 815 / ASC 480.
- **WHY:** Failing to bifurcate and mark warrants and embedded derivatives to fair value misstates debt discount amortization, derivative liabilities, stockholders' equity, and non-operating fair-value gain/loss in the income statement; zero impact on cash or total assets does not prevent materiality or an Item 4.02 restatement alongside a material weakness in disclosure controls.
- **PROOF:** iCoreConnect Inc. (CIK 0001906133, Form 8-K filed 2025-05-30) declared Item 4.02 non-reliance on its September 30, 2024 Form 10-Q after audit discussions with Marcum LLP confirmed it had to restate to fair-value and classify warrant and embedded derivative features on its convertible debt, even though cash, cash equivalents, and total assets were unchanged. ([source](https://www.sec.gov/Archives/edgar/data/1906133/000147793225004246/icct_8k.htm))

### `ACCT-062` — spv_debt_omission (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER omit a subsidiary or special-purpose vehicle note obligation from consolidated liabilities when its governing agreement or amendment establishes a prior effective interest accrual date.
- **WHEN:** Consolidating SPVs or executing debt amendments where contractual interest accrual dates back to an earlier fiscal period.
- **WHY:** Effective interest commencement signals an existing substantive obligation in that prior period; omitting the SPV note understates consolidated debt and accrued interest expense across all intervening audited periods and invalidates registration statement financials under Item 4.02.
- **PROOF:** Allarity Therapeutics, Inc. (ALLR, CIK 0001860657, SEC Form 8-K filed 2022-04-18) concluded that a note accruing interest effective April 6, 2018 should have been recorded as a liability of OV-SPV2 in 2018, forcing restatement of its 2019 and 2020 audited financials in its Form S-1 and triggering an additional ICFR material weakness. ([source](https://www.sec.gov/Archives/edgar/data/1860657/000121390022020426/ea158533-8k_allarity.htm))

### `ACCT-064` — warrant_liability_materiality (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER treat equity-versus-liability misclassification of warrants measured at fair value as immaterial solely because cash, marketable securities, and cash runway are unaffected.
- **WHEN:** Evaluating materiality of misclassified equity-linked warrants that require mark-to-market liability remeasurement at each balance sheet date.
- **WHY:** Non-cash mark-to-market swings on liability-classified warrants directly distort total liabilities, shareholders' equity, and non-operating fair-value gain/loss on the income statement; zero impact on cash or liquidity runway does not prevent an Item 4.02 non-reliance determination across every affected 10-K and 10-Q.
- **PROOF:** Unity Biotechnology, Inc. (UBX, CIK 0001463361, SEC Form 8-K filed 2024-03-20) had to restate five periods (FY 2022 Form 10-K and Q3 2022, Q1 2023, Q2 2023, Q3 2023 Form 10-Qs) because August 2022 warrants were misclassified as equity rather than fair-value liabilities, even though cash balances and Q3 2025 cash runway were completely unchanged. ([source](https://www.sec.gov/Archives/edgar/data/1463361/000095017024034175/ubx-20240319.htm))

### `ACCT-066` — sec_filing_delisting_cascade (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER rely on a Form 12b-25 late-filing notice to protect exchange listing compliance when an open Item 4.02 accounting review prevents timely Form 10-Q filing.
- **WHEN:** Managing SEC periodic reporting deadlines while an Item 4.02 non-reliance review or restatement investigation remains unresolved at quarter-end.
- **WHY:** Form 12b-25 grants only a brief fixed extension (5 calendar days for a 10-Q), which forensic accounting reviews routinely exceed; missing the extended deadline automatically breaches exchange timely-filing covenants (e.g., Nasdaq Rule 4310(c)(14)) and forces delisting deficiency notices and extension hearings.
- **PROOF:** Ixia (CIK 0001120295, SEC Form 8-K filed 2006-11-13) disclosed that its ongoing Item 4.02(a) accounting review prevented filing its Q3 2006 Form 10-Q by November 9, 2006 or even within the Form 12b-25 grace window ending November 14, 2006, triggering anticipated Nasdaq Marketplace Rule 4310(c)(14) delisting proceedings. ([source](https://www.sec.gov/Archives/edgar/data/1120295/000095012406006799/v25163e8vk.htm))

### `ACCT-067` — billing_code_revenue_controls (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER transition medical or diagnostic billing to a new billing code without re-engineering and testing revenue recognition and liability accrual controls for the new billing mechanics.
- **WHEN:** Implementing new healthcare/diagnostic billing practices or transitioning assays to a new Proprietary Laboratory Analyses (PLA) code.
- **WHY:** A billing code change alters payer reimbursement rates, collection expectations, and refund/payback obligations; legacy revenue recognition controls lack the precision to capture revised variable consideration and payer liabilities, simultaneously inflating AR/revenue and suppressing other liabilities.
- **PROOF:** Exagen Inc. (XGN, CIK 0001274737, SEC Form 8-K filed 2022-11-14) overstated revenue by $1.4 million and accounts receivable by $0.9 million while understating other liabilities by $0.5 million in its June 30, 2022 Form 10-Q due to inadequate control precision during its transition to the PLA billing code for AVISE CTD. ([source](https://www.sec.gov/Archives/edgar/data/1274737/000127473722000070/exdx-20221114.htm))

### `ACCT-068` — multi_offering_warrant_classification (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER default warrants issued across heterogeneous equity offerings to permanent equity classification without per-issuance liability and fair-value remeasurement testing.
- **WHEN:** Accounting for warrants bundled into repeated common public offerings and preferred registered direct offerings across multiple quarters.
- **WHY:** Different offering structures introduce distinct settlement, anti-dilution, or fundamental-transaction clauses that preclude equity classification; applying a blanket equity template across deals causes compounding balance-sheet and fair-value remeasurement errors across consecutive 10-Ks and 10-Qs.
- **PROOF:** Agile Therapeutics Inc. (AGRX, CIK 0001261249, SEC Form 8-K filed 2023-02-27) had to restate FY 2021 and Q1-Q3 2022 financial statements after improperly recording warrants as equity across three distinct offerings: an October 2021 common stock public offering, a March 2022 preferred stock registered direct offering, and a July 2022 common stock public offering. ([source](https://www.sec.gov/Archives/edgar/data/1261249/000155837023002116/agrx-20230223x8k.htm))

### `ACCT-071` — immaterial_policy_drift (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER leave a flawed revenue cutoff or accrual policy uncorrected merely because its cumulative misstatement was immaterial in prior reporting periods.
- **WHEN:** Reviewing recurring revenue or expense cutoff exceptions that passed materiality thresholds in earlier quarters or fiscal years.
- **WHY:** An accounting policy error that stays below quantitative materiality at lower volume or steady growth silently compounds; as lease volume or mid-month billing timing shifts, the exact same unfixed policy breaches materiality and forces a formal Item 4.02 non-reliance restatement.
- **PROOF:** Viemed Healthcare, Inc. (VMD, CIK 0001729149, SEC Form 8-K filed 2020-03-03) noted that its improper full-month billing recognition for mid-month leases caused immaterial errors across Q1-Q3 2018, FY 2018, and Q1 2019 before escalating into a material Item 4.02 restatement for Q2 and Q3 2019. ([source](https://www.sec.gov/Archives/edgar/data/1729149/000172914920000002/form8-kq42019earningsrelea.htm))

### `ACCT-072` — court_of_claims_fraud_forfeiture (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER file a divisible § 6672 payroll tax refund suit in the U.S. Court of Federal Claims if the taxpayer took fraudulent steps to obstruct IRS collection.
- **WHEN:** When a responsible person pays a nominal divisible portion of a § 6672 payroll tax assessment and sues for a refund in the Court of Federal Claims.
- **WHY:** Initiating a partial-payment refund suit invites a government counterclaim for the entire unpaid trust fund liability ($1,492,978.20 in Farkas) and triggers 28 U.S.C. § 2514, which forfeits the taxpayer's claim upon proof of fraudulent obstruction of IRS collection while leaving them liable on the counterclaim.
- **PROOF:** Farkas v. United States (Court of Federal Claims, 2003-07-01): plaintiff paid $101.29 toward Q4 1992/1994 payroll taxes, the United States counterclaimed for $1,492,978.20, and the court held his claim forfeited under 28 U.S.C. § 2514 for fraudulently preventing IRS collection. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `ACCT-074` — sole_proprietorship_employee_6672 (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER assume a salaried employee or spouse in an unincorporated sole proprietorship is immune from personal 26 U.S.C. § 6672 trust fund tax assessments.
- **WHEN:** When a sole proprietorship fails to remit withheld payroll taxes, lacks funds to pay the IRS, and a salaried employee-spouse has business involvement while knowing other creditors are paid.
- **WHY:** Once neither the sole proprietorship nor the sole proprietor can pay delinquent payroll taxes, the IRS examines other personnel's operational involvement and can personally assess an employee under § 6672 ($70,242.92 in Keohan) if they knew trust fund taxes were owed while other creditors were paid ahead of the IRS.
- **PROOF:** Keohan v. United States, 138 F. Supp. 2d 62 (D. Mass. 2001-03-19): IRS assessed Diane M. Keohan $70,242.92 under 26 U.S.C. § 6672 for Q4 1992 and 1993 taxes of her husband Timothy Keohan's sole proprietorship, Keohan Masonry, where she was a salaried employee who knew taxes were owed and other creditors were being paid. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `ACCT-075` — trust_account_segregation_of_duties (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT let the same office manager who handles trust-account bank deposits receive or respond to bank NSF notices and regulatory audit inquiries.
- **WHEN:** When a fiduciary or professional practice operates a client trust account and delegates routine banking deposits and incoming mail intake to an office manager.
- **WHY:** If a dishonored trust-account check ($1,000 NSF in Campbell) triggers mandatory bank reporting to oversight counsel, an office manager controlling both deposits and regulatory mail can intercept investigation notices and file unauthorized replies blaming late deposits, concealing shortfalls and resulting in a definite suspension for the principal.
- **PROOF:** In the Matter of Shawn M. Campbell, Opinion No. 28061 (Supreme Court of South Carolina, 2021-09-22): after a $1,000 NSF check in respondent's trust account, the office manager intercepted ODC investigation letters and sent unauthorized responses without respondent's knowledge, leading to a four-month definite suspension. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `ACCT-078` — trust_fund_reckless_disregard_willfulness (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT treat lack of actual intent to evade taxes as a defense to § 6672 willfulness when a responsible officer ignores obvious risks to withheld FICA remittances.
- **WHEN:** When a corporate officer responsible for payroll tax compliance oversees a company withholding employee FICA taxes amid signs of non-remittance risk.
- **WHY:** Under 26 U.S.C. § 6672, willfulness does not require actual knowledge or fraudulent intent; reckless disregard of a known or obvious risk that the company will fail to remit all withheld FICA taxes to the IRS is legally sufficient to uphold personal liability after trial.
- **PROOF:** Gann v. United States, No. 10-359T (Court of Federal Claims, 2017-03-21): following a post-trial opinion, the court held the IRS properly imposed a personal § 6672 penalty on Scott B. Gann because he recklessly disregarded the possibility that Humanity Capital, Inc. would fail to remit all withheld FICA taxes. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `ACCT-079` — chapter_11_nondebtor_6672_injunction (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER rely on a corporate Chapter 11 reorganization plan or bankruptcy injunction to bar the IRS from assessing or collecting § 6672 trust fund taxes from a non-debtor officer.
- **WHEN:** When a debtor corporation owing unpaid withheld payroll taxes files Chapter 11 to halt IRS collection and seeks plan confirmation enjoining IRS action against its non-debtor owner-president.
- **WHY:** A bankruptcy court lacks subject-matter jurisdiction to enjoin the IRS from assessing and collecting 26 U.S.C. § 6672 trust fund taxes from a non-debtor corporate officer, causing appellate courts to vacate the injunction even when the IRS is the debtor's primary creditor and collection drove the bankruptcy.
- **PROOF:** United States v. Prescription Home Health Care, Inc., 316 F.3d 542 (5th Cir. 2002-12-30): Fifth Circuit vacated a bankruptcy court injunction affirmed by the district court that had barred the IRS from assessing and collecting ~$250,000 in § 6672 trust fund taxes from non-debtor president and sole owner Edward Z. Pena. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `ACCT-080` — chapter_7_postpetition_6672_assessment (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER assume filing personal Chapter 7 bankruptcy prevents the IRS from later assessing § 6672 trust fund liabilities for pre-petition or straddling corporate quarters.
- **WHEN:** When a sole corporate owner and president files personal Chapter 7 bankruptcy while the corporation owes unpaid quarterly payroll withholding taxes.
- **WHY:** A personal Chapter 7 petition does not bar the IRS from assessing the debtor years post-petition under 26 U.S.C. § 6672 for unpaid corporate trust fund quarters spanning up to the filing date ($355,008.23 assessed nearly three years post-petition in Howard), forcing core adversary litigation under 28 U.S.C. § 157(b)(2)(B).
- **PROOF:** Howard v. United States (In re Howard), 301 B.R. 456 (Bankr. E.D.N.C. 2003-09-18): Charles R. Howard filed Chapter 7 on June 3, 1999, yet the IRS assessed him $355,008.23 under 26 U.S.C. § 6672 on April 18, 2002 for Howard Roofing Systems, Inc.'s quarters ending June 30, 1998 through June 30, 1999. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `ACCT-082` — trust_fund_bankruptcy_discharge (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER rely on personal bankruptcy to discharge federal 26 U.S.C. § 6672 trust-fund penalties arising from unpaid corporate withholding and Social Security taxes.
- **WHEN:** When a corporate managing officer or sole stockholder is assessed 100% responsible-person penalties for collected-but-unpaid employee payroll taxes.
- **WHY:** Under Supreme Court and bankruptcy precedent, 26 U.S.C. § 6672 penalties predicated on a willful failure to pay over withheld taxes—rather than a failure initially to collect them—are legally nondischargeable in bankruptcy, leaving the individual personally liable for the full tax evaded.
- **PROOF:** Osborn v. United States Department of Treasury-Internal Revenue Service (In re Osborn), 4 B.R. 431 (Bankr. W.D. Mo. 1979), citing United States v. Sotelo, 436 U.S. 268 (1978), holding $60,927.26 in § 6672 penalties nondischargeable. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `ACCT-086` — irs_overpayment_setoff_partnership_941 (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER project or promise a cash payout of personal income tax overpayments—including Tax Court adjustments, Trustee remittances, or 26 U.S.C. § 6611 interest—while unresolved partnership Form 941 payroll tax debts exist.
- **WHEN:** When a partner or debtor accumulates personal income tax overpayments across multiple tax years or bankruptcy trustee payments while a partnership owes unpaid Form 941 withholding and Social Security taxes.
- **WHY:** Even after Tax Court litigation establishes an income tax overpayment with statutory interest under 26 U.S.C. § 6611, the IRS is entitled to set off that entire overpayment against any other tax liabilities of the taxpayer, including unpaid Form 941 payroll taxes owed by their partnership.
- **PROOF:** In re Horton, 95 B.R. 436 (Bankr. N.D. Tex. 1989), holding that the debtor's $25,517.89 income tax overpayment plus § 6611 interest was subject to IRS setoff for other liabilities including Form 941 taxes of the American Mail Service partnership. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `ACCT-087` — chapter13_open_tax_determination (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT assume Chapter 13 plan confirmation caps or extinguishes IRS claims for personal income or partnership Form 941 payroll taxes when the confirmation order leaves the IRS liability amount open.
- **WHEN:** When confirming a Chapter 13 bankruptcy plan prior to final resolution of IRS proofs of claim or pending Tax Court disputes.
- **WHY:** Leaving the IRS liability open at plan confirmation preserves full post-confirmation adjudication under 11 U.S.C. § 505, allowing the IRS to establish partnership Form 941 withholding and Social Security liabilities and absorb subsequent trustee and tax-return overpayments via setoff.
- **PROOF:** In re Horton, 95 B.R. 436 (Bankr. N.D. Tex. 1989), where the 1985 confirmed Chapter 13 plan left IRS liability open, resulting in a 1988 § 505 hearing over both income tax overpayments and American Mail Service Form 941 withholding/Social Security liabilities. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `ACCT-088` — state_sales_withholding_bankruptcy_bar (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER advise a corporate officer, majority shareholder, or director that state corporate sales, use, or payroll withholding tax liabilities are dischargeable in personal bankruptcy.
- **WHEN:** When an individual officer who controlled corporate funds files personal bankruptcy after a state revenue department assesses unpaid corporate sales and withholding taxes against them personally.
- **WHY:** Appellate courts hold that statutory responsible-officer liabilities for unremitted state sales and employee withholding taxes survive personal bankruptcy as nondischargeable tax obligations, overturning trial-level discharge rulings and increasing judgment amounts to match amended complaints.
- **PROOF:** State, Indiana Department of Revenue v. Hogo, Inc. (Ind. Ct. App. Feb. 28, 1990), reversing a trial court's bankruptcy-discharge ruling against Hogo, Inc. president/majority stockholder Jerry Horn under Ind. Code §§ 6-2.5-9-8 and 6-3-4-8(f) and increasing judgment from $9,093.41 to $10,956.84. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `ACCT-089` — unprotested_state_assessment_direct_suit (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT ignore a state revenue notice of assessment for corporate sales or withholding taxes on the assumption that the state must sue the corporation first or cannot pursue officers directly.
- **WHEN:** When a state taxing authority issues a notice of assessment for unpaid corporate withholding and sales taxes to both the corporation and its managing officer.
- **WHY:** If neither the corporation nor the officer protests or pays the assessment, the state can file separate collection lawsuits directly against the individual officer (without naming the corporation in the withholding suit) and obtain personal liability even over claimed disputes about fund control.
- **PROOF:** State, Indiana Department of Revenue v. Hogo, Inc. (Ind. Ct. App. Feb. 28, 1990), where neither Hogo, Inc. nor president Jerry Horn protested the 1979 assessment, enabling direct Grant Circuit Court suits against the Horns without joining Hogo, Inc. and resulting in personal liability. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `ACCT-090` — prebankruptcy_bank_sweep_sales_tax_trap (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER transfer all remaining corporate assets to a secured bank creditor immediately prior to filing personal Chapter 7 in expectation of avoiding responsible-officer state sales tax liability.
- **WHEN:** When sole shareholders and officers of a distressed retail corporation liquidate or surrender business assets to a lender before seeking personal bankruptcy relief.
- **WHY:** Under state responsible-officer statutes such as Cal. Rev. & Tax. Code § 6829, surrendering corporate assets and ceasing operations triggers personal assessment against sole shareholders/officers for unpaid corporate sales taxes, which remains nondischargeable in a concurrent Chapter 7 filing.
- **PROOF:** George v. California State Board of Equalization (In re George), 95 B.R. 718 (B.A.P. 9th Cir. 1989), where debtors transferred all Edgemark, Inc. assets to Feather River State Bank in March 1985 and filed Chapter 7 on May 29, 1985, receiving a same-day $10,935.28 personal § 6829 assessment. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `ACCT-094` — payroll_nonpayment_felony_7202_exposure (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER treat unpaid federal income tax withholdings and FICA contributions as a purely civil 26 U.S.C. § 6672 penalty risk when corporate principals coordinate to withhold remittances from the IRS.
- **WHEN:** When business owners or officers fail to pay over withheld employee income taxes and FICA contributions while impeding IRS collection or misreporting personal taxes.
- **WHY:** Willful failure to pay over withholding taxes and FICA contributions exposes principals to federal felony prosecution under 26 U.S.C. § 7202 and conspiracy to defraud the United States under 18 U.S.C. § 371 (alongside 26 U.S.C. § 7201 evasion), resulting in multi-year federal incarceration.
- **PROOF:** United States v. Evangelista, 122 F.3d 112 (2d Cir. 1997), affirming 18 U.S.C. § 371 and 26 U.S.C. § 7202 convictions (plus § 7201 for Sr.) with sentences of 51 months prison for Louis Evangelista, Sr. and 46 months prison for Claude Evangelista. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `ACCT-109` — irs_filing_extension_payment (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT assume filing IRS Form 4868 grants you an extension of time to pay taxes owed; pay your estimated liability by the original deadline.
- **WHEN:** When requesting an automatic six-month extension to file a US federal individual income tax return while waiting for complete records.
- **WHY:** Form 4868 strictly extends the deadline to file the return, not the deadline to pay taxes due, leaving unpaid balances exposed to statutory interest and failure-to-pay penalties from April 15.
- **PROOF:** HN veteran sokoloff in "IRS audits poorest families at five times the rate for everyone else" (id=32430032), explicitly warning that Form 4868 gives an automatic extension of time to file "but not to pay". ([source](https://news.ycombinator.com/item?id=32430032))

### `ACCT-110` — capital_loss_ordinary_income_offset (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT deduct more than $3,000 of net capital losses against ordinary income in a single tax year, and DO NOT treat that deduction as a dollar-for-dollar tax credit.
- **WHEN:** When offsetting realized net capital losses against ordinary income (such as wages) on a US individual tax return after netting capital gains.
- **WHY:** Capital losses first cancel capital gains dollar-for-dollar, after which at most $3,000 reduces taxable ordinary income (not taxes owed directly), with any remaining excess carried forward to subsequent years.
- **PROOF:** HN commenter danzig13 in "The IRS Tried to Take on the Ultrawealthy" (id=19582547), illustrating a $5,000 loss netting $1,000 gain, reducing $100,000 taxable income to $97,000 via the $3,000 ordinary-income limit, and carrying $1,000 forward. ([source](https://news.ycombinator.com/item?id=19582547))

### `ACCT-120` — crypto_fork_cost_basis_double_taxation (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT leave the cost basis of forked cryptocurrency at $0 upon subsequent sale if you already recognized its fair market value as ordinary income at receipt.
- **WHEN:** When calculating capital gains or losses upon selling forked coins that had an established fair market value ($X) when you gained access to them.
- **WHY:** Failing to step up the cost basis to the $X income amount already taxed upon receipt forces you to pay tax twice on the same $X value when you later dispose of the coins.
- **PROOF:** HN veteran gamblor956 in "IRS issues additional guidance on tax treatment for cryptocurrency" (id=21206142), explaining that if a forkcoin is worth $X at receipt, you are taxed on $X ordinary income and your cost basis is set to $X (whereas $0 FMV at instant access yields $0 income and $0 basis). ([source](https://news.ycombinator.com/item?id=21206142))

### `ACCT-121` — crypto_receipt_income_classification (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT report the receipt of zero-cost-basis cryptocurrency from forks, airdrops, or grants as a capital gains transaction instead of ordinary income.
- **WHEN:** When receiving cryptocurrency worth fair market value $X for which you paid $0 upon receipt or transfer.
- **WHY:** Misclassifying an initial receipt of property as a capital transaction misstates tax rates and holding periods; receipt of $X worth of crypto with $0 paid is an ordinary income recognition event under IRS rules.
- **PROOF:** HN veteran gamblor956 in "IRS issues additional guidance on tax treatment for cryptocurrency" (id=21206142), emphasizing that receiving $X of crypto paid $0 for is "not a capital gains transaction. It's a receipt of income transaction" incurring income tax on $X. ([source](https://news.ycombinator.com/item?id=21206142))

### `ACCT-123` — rolling_reserve_setoff_traps (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT treat aged rolling-reserve cohorts or stated post-termination hold periods as committed operating cash until funds settle into your bank account.
- **WHEN:** When a PayFac or vertical platform models cash runway across rolling-reserve cohorts, seasonal volume declines, or processor termination.
- **WHY:** Sponsored-merchant agreements permit acquirers to hold aged cohorts via discretionary reviews, negative-balance clawbacks, and multi-month post-termination delivery/chargeback tails; counting restricted reserves as available working capital creates an acute liquidity gap when volume drops or processing stops.
- **PROOF:** Tomberg & Partners' acquiring-terms review citing Mastercard Rules (Dec 2026 edition) and Visa's PayFac Risk Guide shows cohort release eligibility is decoupled from actual payout due to broad set-off rights, minimum balances, replenishment clauses, and surviving post-termination dispute tails. ([source](https://tombergpartners.com/card-acquiring/rolling-reserves-settlement/))

### `ACCT-127` — vertical_data_royalty_cogs (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT model vertical SaaS steady-state gross margins at 80% when core quoting, parts, or underwriting workflows require volume-linked third-party data royalties.
- **WHEN:** When a vertical SaaS platform depends on licensed OEM part catalogs, manufacturer pricing, or supplier inventory feeds embedded in daily user workflows.
- **WHY:** Per-transaction or revenue-indexed data royalties sit directly inside COGS and scale linearly with GPV/ARR, preventing software gross-margin operating leverage while handing pricing-power holdout leverage to upstream data owners.
- **PROOF:** CJ Gustafson's Vertical SaaS CFO framework (Mostly Metrics) isolates 'Royalty COGS as a % of Revenue' (supplier inventory and OEM part-measurement feeds) as a distinct margin bucket alongside Cloud and Support that scales linearly and creates third-party platform risk. ([source](https://www.mostlymetrics.com/p/the-top-metrics-for-vertical-saas-76a))

### `ACCT-129` — prepaid_card_trial_cliff (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT model free-trial-to-paid conversion or standard dunning recovery uniformly across prepaid, debit, and credit cards without screening prepaid BINs at signup
- **WHEN:** Consumer subscriptions offering free trials or low-friction initial signups where users can enroll with prepaid or gift cards
- **WHY:** Unlike credit or bank-linked debit accounts, a prepaid card has no replenishing balance and no replacement card issued upon expiry or depletion, so retry schedules and dunning emails cannot rehabilitate an empty credential and the customer drops out on the first real charge after full acquisition cost is sunk.
- **PROOF:** Redux Payments audit of 22,988 post-trial prepaid subscriptions (within $500M+ failed-payment dataset): prepaid cards were 6.8% of subscriptions yet 10.5% of first-payment failures and 10.9% of 90-day churn; 90.4% failed their first post-trial charge (92% typical in 2027 study vs. 42% debit and 20% credit), only 6.4% recovered, and 90-day survival was 10.6%–24.9% vs. 77.9% for credit. ([source](https://www.reduxpayments.com/blog/involuntary-churn-guide))

### `ACCT-131` — multi_bank_ledger_drift (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER route customer deposits across multiple sponsor banks and sweep networks from a single un-audited middleware ledger without automated daily zero-variance tie-outs.
- **WHEN:** Scaling a BaaS deposit program across two or more partner banks and sweep programs from a unified fintech ledger.
- **WHY:** Asymmetric settlement windows, misdirected fund sweeps, and unposted fees across disparate bank cores accumulate silent ledger drift over years; once a partner dispute or termination triggers a freeze, no single bank holds complete transaction provenance to reconcile user balances.
- **PROOF:** Synapse's Chapter 11 trustee reports established that the multi-million-dollar cash deficit across partner banks was not a single-day theft, but years of accumulated unresolved ledger drift and misdirected multi-bank transfers requiring forensic reconstruction. ([source](https://safeheld.com/resources/synapse-collapse-reconciliation-lessons))

### `ACCT-133` — edtech_emi_revrec_mismatch (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER recognize multi-year EdTech course revenue upfront at third-party EMI loan origination or pay immediate sales commissions on recourse-backed financed bookings.
- **WHEN:** Selling expensive multi-year consumer learning packages financed through NBFC/EMI installment loans with vendor guarantees or cancellation exposure.
- **WHY:** Accounting standards (Ind AS 115 / ASC 606) require recognizing revenue over the multi-year service delivery period, not upon loan signing. Paying cash sales commissions upfront on financed contracts while absorbing cancellations and loan-default recourse creates phantom paper revenue, auditor resignations, and cash insolvency.
- **PROOF:** Think & Learn (Byju's) booked multi-year EMI-financed sales upfront while delaying FY21/FY22 financials 17-22 months; statutory auditor Deloitte Haskins & Sells resigned in June 2023 over delayed accounts and unverified records, preceding BCCI insolvency and $1.2B Term Loan B default litigation. ([source](https://timesofindia.indiatimes.com/business/india-business/byjus-rise-and-fall-one-edtech-giants-unravelling-a-lesson-for-many/articleshow/125592526.cms))

### `ACCT-134` — asc606_onerous_contract_loss (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER allow fixed-price scope creep to push estimated cost-at-completion above contract price under ASC 606 without immediate change-order repricing.
- **WHEN:** When a consulting or dev firm recognizes fixed-bid revenue over time via cost-to-cost progress under US GAAP ASC 606.
- **WHY:** Once total estimated cost exceeds the fixed fee, GAAP mandates immediate recognition of the entire projected future loss plus reversal of over-recognized unbilled WIP assets, causing sudden quarterly earnings shocks and debt covenant defaults.
- **PROOF:** Under US GAAP ASC 606 onerous-contract accounting rules, once estimated cost-to-complete exceeds fixed transaction price, 100% of the projected loss must be expensed immediately rather than amortized over remaining delivery. ([source](https://www.revenuehub.org/article/loss-contracts))

### `ACCT-135` — gross_billing_payroll_tax_commingling (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT commingle client-collected payroll tax withholdings with operating working capital during cash crunches, because IRC § 6672 pierces corporate shields.
- **WHEN:** Operating a staffing agency, PEO, or employment administrative services platform collecting gross billings inclusive of W-2 wages and withholdings.
- **WHY:** Under IRC § 6672, withheld employee income taxes and FICA are statutory trust fund taxes carrying a 100% personal Trust Fund Recovery Penalty (TFRP) against third-party payers and responsible officers; diverting collected tax funds to plug weekly operating deficits triggers compounding IRS liens, tax-court disputes, and auditor going-concern qualifications.
- **PROOF:** ShiftPixy, Inc. SEC Form 10-K/10-Q filings disclose multi-million-dollar delinquent payroll tax liabilities, IRS enforcement notices/tax liens, and auditor going-concern warnings; IRS third-party payer guidance explicitly extends IRC § 6672 TFRP enforcement to PEO/staffing firms. ([source](https://reportify-1252068037.cos.ap-beijing.myqcloud.com/media/production/PIXY932b9b841a6c8edbc23daeea425583d9_20240703044509.pdf))

### `ACCT-138` — reverse_factoring_debt_disguise (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER use supply-chain reverse factoring to stretch vendor payables while classifying the bank obligation as ordinary trade payables instead of financial debt
- **WHEN:** Operating a low-margin contracting business (1%-3% net margin) reliant on bank-intermediated early-payment facilities to fund working capital
- **WHY:** Reverse factoring masks short-term bank debt inside accounts payable; the moment a single project write-down impairs reported solvency, banks pull the uncommitted credit line, forcing the contractor to fund 120 days of payables in cash simultaneously and triggering immediate liquidation.
- **PROOF:** Carillion pushed suppliers to 120-day terms via its bank Early Payment Facility classified as trade payables while running 1%-3% margins; a July 2017 £845M contract write-down shattered lender confidence and left £7B in liabilities against £29M in cash at its Jan 2018 collapse. ([source](https://committees.parliament.uk/work/3897/collapse-of-carillion-inquiry/))

### `ACCT-139` — job_borrow_overbilling_illusion (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER spend overbilled Schedule-of-Values cash on corporate overhead or other jobs without verifying remaining contract billings exceed remaining cost to complete
- **WHEN:** Managing multiple active fixed-price construction jobs using front-loaded progress billing schedules under ASC 606
- **WHY:** Overbilling creates positive bank cash that is actually an unearned contract liability; unlike profits earned over time, ASC 606 forces 100% of an expected job loss to be booked immediately, exposing negative unbilled cash flow and forcing the contractor to pay out-of-pocket just to finish work already billed.
- **PROOF:** Construction CPA WIP audits warn that when 'job borrow' (Billings in Excess of Costs spent elsewhere) collides with ASC 606 immediate 100% recognition of projected loss contracts, remaining billable cash falls below remaining costs to complete and triggers surety bond freezes. ([source](https://wm-cpa.com/accounting-insight/job-borrow-how-to-identify-and-avoid-a-serious-cash-flow-issue/))

### `ACCT-140` — cro_passthrough_margin_illusion (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT evaluate a CRO's revenue growth or operating leverage using GAAP total revenue without stripping out zero-margin pass-through investigator and site costs.
- **WHEN:** When underwriting, pricing, or benchmarking Contract Research Organizations under ASC 606 gross revenue reporting.
- **WHY:** Because site grants, lab fees, and patient travel reimbursements flow through GAAP top-line revenue and operating expense dollar-for-dollar at 0% margin, rising trial inflation inflates headline revenue while masking stagnant billable service revenue and compressing consolidated margin percentages, hiding unabsorbed CRA bench overhead.
- **PROOF:** CRO 10-K peer analyses (IQVIA, ICON, Syneos Health, Charles River) require isolating Net Service Revenue from Total Revenue because zero-margin pass-through mix shifts distort consolidated operating margins and obscure core labor-utilization deterioration. ([source](https://ibinterviewquestions.com/guides/healthcare-investment-banking/cro-business-model))

### `ACCT-142` — double_pledged_collateral_silos (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER rely on originator-submitted loan tapes or UCC-1 filings without cross-lender asset-ID deduplication and independent underlying-collateral verification
- **WHEN:** Extending warehouse credit lines or asset-backed facilities to non-bank lenders in fragmented private-credit markets lacking a centralized asset registry
- **WHY:** Because competing warehouse banks and ABS trustees cannot see each other's pledged loan schedules, a distressed originator can double- or triple-pledge identical asset IDs (such as VINs or invoice numbers) across multiple facilities to manufacture liquidity. Once a single lender audits or halts advances, the originator cannot roll funds to mask the gap and all overlapping lenders face massive unrecoverable principal shortfalls.
- **PROOF:** Tricolor Holdings collapsed after pledging ~$2.2B in subprime auto loan collateral across warehouse and ABS lenders when only ~$1.4B existed—leaving an ~$800M shortfall by duplicating identical Vehicle Identification Numbers (VINs) across siloed facilities. ([source](https://www.justice.gov/usao-sdny/pr/ceo-cfo-coo-charged-connection-billion-dollar-collapse-tricolor-auto))

### `ACCT-145` — dcaa_incurred_cost_backlog_penalties (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER bill commercial-style indirect pools, incentive compensation, or unscreened legal/lobbying G&A under provisional billing rates on cost-reimbursable contracts assuming silent acceptance during DCAA audit delays.
- **WHEN:** When a contractor operates under cost-reimbursement or T&M government contracts submitting annual Incurred Cost Proposals (ICPs) while DCAA audits lag multiple fiscal years behind.
- **WHY:** Because DCAA Incurred Cost Audits often occur years after provisional billing, a classification error in Year 1 repeats across every subsequent open fiscal year; once deemed "expressly unallowable" under FAR 31.205, FAR 42.709 imposes statutory double penalties (2x) plus interest compounded across all backlog years alongside true-up clawbacks.
- **PROOF:** In Raytheon Co. v. Secretary of Defense, the Federal Circuit upheld ASBCA rulings enforcing FAR 42.709 statutory penalties on lobbying employee salaries as "expressly unallowable"; Hill ASC Inc. paid $14.75 million in July 2025 partly over unallowable incentive compensation costs. ([source](https://governmentcontractsnavigator.com/2019/11/11/federal-circuit-maintains-that-contractors-must-read-between-the-lines-to-determine-expressly-unallowable-costs/))

### `ACCT-146` — fixed_price_development_reach_forward (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER sign a firm-fixed-price (FFP) contract with embedded unpriced or capped LRIP production options for immature hardware or NRE development.
- **WHEN:** When bidding on "must-win" military hardware, satellite, or aerospace programs requiring first-of-a-kind engineering development alongside fixed-price low-rate initial production (LRIP) lots.
- **WHY:** Under GAAP/ASC 606, inflation, supply-chain disruption, or engineering rework on a fixed-price development program forces immediate current-quarter recognition of 100% of projected lifetime "reach-forward losses," crushing operating margins and balance sheets years before units ship.
- **PROOF:** Boeing accumulated >$5 billion in 2024 fixed-price development reach-forward losses across KC-46A, T-7A, MQ-25, and VC-25B; Lockheed Martin took $950M-$1.3B single-quarter charges on a classified FPD aero program; Northrop Grumman took multi-billion B-21 Raider and NASA HALO FPD charges. ([source](https://envantermedya.com/en/cost-plus-vs-fixed-price-defense-contracts-investors/))

### `ACCT-147` — tina_defective_pricing_clawback (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER close a sole-source federal contract or modification above TINA thresholds using stale vendor quotes or omitted cost-reduction data prior to price agreement.
- **WHEN:** When negotiating non-competitive or sole-source DoD/federal contracts and modifications requiring a Certificate of Current Cost or Pricing Data.
- **WHY:** Under the Truthful Cost or Pricing Data Act (TINA), failing to disclose complete, accurate, and current vendor quotes or internal cost data up to price agreement triggers mandatory downward price adjustments plus interest—and escalates into DOJ False Claims Act treble-damage settlements.
- **PROOF:** In Oct 2024, Raytheon agreed to >$950M in total penalties including a $428M False Claims Act settlement—the second-largest procurement fraud FCA recovery—for failing to disclose truthful current cost/pricing data on sole-source Patriot and radar contracts (2009-2020); Teledyne paid $27.5M. ([source](https://www.justice.gov/archives/opa/pr/raytheon-company-pay-over-950m-connection-defective-pricing-foreign-bribery-and-export))

### `ACCT-148` — active_subscriber_accounting_mirage (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT define active subscribers using trailing 52-week order windows or allow unpenalized week-skipping without tracking order-cadence decay
- **WHEN:** Reporting KPIs or forecasting inventory for skippable or flexible-cadence physical subscription models
- **WHY:** A trailing 12-month active-user definition and frictionless skip buttons keep dormant or effectively churned customers counted as retained on paper for up to a year, delaying CAC cuts and causing systematic inventory over-ordering against phantom recurring demand.
- **PROOF:** Stitch Fix Form 10-K defined an 'active client' as anyone checking out a Fix or shipping a Freestyle item in the preceding 52 weeks, masking recurring engagement erosion as active clients later compressed from >3.8-4.0M peak to ~2.27M; Blue Apron's S-1 similarly allowed easy week-skipping while implied monthly active-order churn ran 10%-15%. ([source](https://investors.stitchfix.com/financials/quarterly-results/default.aspx))

### `ACCT-152` — ticketing_advance_payout_credit_risk (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT advance ticket face-value proceeds to event organizers before event completion without full collateralization or issuer credit underwriting
- **WHEN:** Operating a low-take-rate primary ticketing marketplace acting as merchant of record for third-party event creators
- **WHY:** Advancing 100% of gross ticket proceeds to earn a small platform fee converts a SaaS-like marketplace into an unsecured lender to cash-poor promoters; if the promoter spends the cash on production and cancels or goes insolvent, cardholders charge back the entire ticket face value, forcing the platform to absorb 10-20x its fee revenue as an operating loss.
- **PROOF:** Eventbrite's Form 10-K reported $101.2M-$126.6M in outstanding advance payouts and a $10.3M chargeback/refund reserve as of Dec 31, 2024 ($5.2M specifically for advance payout losses, spiking above $33M-$89M in 2020), noting fee losses hit contra-revenue while unrecoverable ticket face-value losses hit operating expense. ([source](https://www.sec.gov/Archives/edgar/data/1475115/000147511525000026/eb-20241231.htm))

### `ACCT-153` — trade_show_insurance_renewal_cliff (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT value trade-show operators off pandemic-era margins or legacy insurance limits once post-2022 renewals strip communicable disease cover
- **WHEN:** Underwriting or modeling B2B trade-show organizers with large upfront exhibitor deposit balances
- **WHY:** Legacy pandemic payouts flowed through Other Income to absorb massive exhibitor refund liabilities, masking structural fragility; after 2022 renewals removed communicable disease coverage, any future health-driven show cancellation leaves deferred exhibitor revenues unbacked by insurance.
- **PROOF:** Emerald Holding's Form 10-K disclosed collecting >$370M in cumulative 2020-2021 cancellation insurance proceeds (recorded as Other Income, net) under legacy $100M-$190M limits, while explicitly warning that post-2022 policy renewals exclude communicable disease coverage. ([source](https://www.sec.gov/Archives/edgar/data/1579214/000156459020023198/eex-10q_20200331.htm))

### `ACCT-001` — audit_cutoff_forensics (`SCAR-S2` · `SPEC` · `ENCYC`)
- **DON'T:** DO NOT rely on point-in-time published balance-sheet snapshots to verify deleveraging without auditing post-publication cash borrowings and repurchases of recently "sold" assets.
- **WHEN:** External audits or forensic leverage reviews of financial institutions reporting asset sales and debt reductions right before financial-statement cutoff dates.
- **WHY:** Period-end snapshots completely miss circular repo-as-sale maneuvers in which debt is paid down solely for the reporting date and immediately reinstated once financial reports are issued.
- **PROOF:** Lehman Brothers' Repo 105 mechanism, where temporary debt paydowns lasted only long enough to appear on published balance sheets before post-publication borrowing and asset repurchase. ([source](https://en.wikipedia.org/wiki/Repo_105))

### `ACCT-003` — audit_risk (`SCAR-S2` · `SPEC` · `ENCYC`)
- **DON'T:** DO NOT leave substantive Detection Risk (DR) high or rely on light sampling when Inherent Risk (IR) or Control Risk (CR) is elevated.
- **WHEN:** Auditing financial statements under ISA 200 for cash-settled transactions (elevated IR) or entities lacking well-defined separation of duties (elevated CR).
- **WHY:** Audit risk multiplies across AR = IR × CR × DR; when IR and CR are elevated, failing to lower DR by controlling both sampling error and non-sampling error causes the auditor to issue an inappropriate opinion on materially misstated statements.
- **PROOF:** ISA 200 Audit Risk Model (AR = IR × CR × DR). ([source](https://en.wikipedia.org/wiki/Audit_risk))

### `ACCT-004` — balance_sheet_window_dressing (`SCAR-S2` · `SPEC` · `ENCYC`)
- **DON'T:** NEVER classify a short-term repurchase agreement (repo) as an asset sale to temporarily pay down debt solely across published balance-sheet reporting dates.
- **WHEN:** Leveraged financial institutions preparing period-end published balance sheets while using short-term repo financing.
- **WHY:** Treating a collateralized borrowing as a sale temporarily strips liabilities from the published balance sheet at the reporting snapshot, only for the firm to re-borrow cash and repurchase the same assets immediately after publication—misrepresenting true leverage.
- **PROOF:** Lehman Brothers' Repo 105 accounting maneuver used prior to its 2008 collapse. ([source](https://en.wikipedia.org/wiki/Repo_105))

### `ACCT-007` — earnings_management (`SCAR-S2` · `SPEC` · `ENCYC`)
- **DON'T:** DO NOT book discretionary expenses unlinked to a specific accounting period as inflated reserve liabilities in profitable years to release and mask losses in lean years ("cookie jar accounting").
- **WHEN:** Public company financial reporting in high-profit periods used to absorb discretionary liabilities that can be drawn down during subsequent low-profit periods.
- **WHY:** Reducing the pre-built reserve liability instead of recognizing current-period expenses understates actual lean-year losses, misleads investors about true operating performance, and violates SEC rules.
- **PROOF:** U.S. Securities and Exchange Commission (SEC) prohibition on cookie jar reserves for public companies. ([source](https://en.wikipedia.org/wiki/Cookie_jar_accounting))

### `ACCT-008` — forensic_accounting (`SCAR-S2` · `SPEC` · `ENCYC`)
- **DON'T:** NEVER fabricate or expect uniform ~11.1% leading-digit frequencies in multi-order-of-magnitude natural or financial datasets.
- **WHEN:** Forensic auditing in base 10 of datasets spanning multiple orders of magnitude (e.g., electricity bills, stock prices, house prices, population numbers), especially power-law processes.
- **WHY:** Values uniformly distributed on a logarithmic scale produce ~30% leading '1's and <5% leading '9's; uniform ~11.1% fabricated numbers violate the Newcomb–Benford distribution and immediately flag manipulation.
- **PROOF:** Simon Newcomb (1881) and Frank Benford (1938), "The Law of Anomalous Numbers". ([source](https://en.wikipedia.org/wiki/Benford%27s_law))

### `ACCT-010` — ifrs_ebitda_distortion (`SCAR-S2` · `SPEC` · `ENCYC`)
- **DON'T:** NEVER treat EBITDA—especially after adjusting back IFRS 16 capitalized lease expenses—as a complete measure of economic profitability or cash sustainability.
- **WHEN:** Financial analysis of indebted, capital-intensive, or lease-heavy companies reporting operating profitability under IFRS 16 or GAAP.
- **WHY:** EBITDA explicitly excludes interest on debt, government tax obligations, and depreciation/amortization required to maintain the asset base—and adding back IFRS 16 lease depreciation as "operational" further masks real lease-asset consumption.
- **PROOF:** IFRS 16 lease-capitalization treatment and SEC GAAP exclusion of EBITDA (omitting indebtedness, state-mandated payments, and asset-base maintenance costs). ([source](https://en.wikipedia.org/wiki/Earnings_before_interest%2C_taxes%2C_depreciation_and_amortization))

### `ACCT-011` — intangible_assets (`SCAR-S2` · `SPEC` · `ENCYC`)
- **DON'T:** NEVER recognize self-created (internally generated) goodwill as an intangible asset on the balance sheet.
- **WHEN:** Balance-sheet recognition of customer acquisition/retention capacity or going-concern value outside an arm's-length business acquisition.
- **WHY:** Under U.S. GAAP and IFRS, goodwill exists solely as the acquisition premium paid over the net value of identifiable assets when purchasing a firm as a going concern; self-created goodwill is barred from balance-sheet capitalization.
- **PROOF:** U.S. GAAP and IFRS goodwill recognition standards. ([source](https://en.wikipedia.org/wiki/Goodwill_%28accounting%29))

### `ACCT-012` — intangible_assets (`SCAR-S2` · `SPEC` · `ENCYC`)
- **DON'T:** DO NOT amortize goodwill at a public company under U.S. GAAP or IFRS.
- **WHEN:** Post-acquisition accounting for publicly traded companies (unlike U.S. private companies, which may elect ≤10-year amortization under the FASB Private Company Council alternative).
- **WHY:** Public-company goodwill is classified as having an indefinite useful life and must be evaluated annually for impairment rather than written off via scheduled amortization.
- **PROOF:** U.S. GAAP, IFRS, and FASB Private Company Council (PCC) 10-year private-company amortization election. ([source](https://en.wikipedia.org/wiki/Goodwill_%28accounting%29))

### `ACCT-013` — intangible_assets (`SCAR-S2` · `SPEC` · `ENCYC`)
- **DON'T:** NEVER write up goodwill above its historical acquisition cost when fair market value rises, and NEVER skip recording an impairment when fair market value falls below historical cost.
- **WHEN:** Annual management valuation of goodwill carrying amounts against fair market value under U.S. GAAP and IFRS.
- **WHY:** Goodwill valuation is strictly one-way downward: drops below historical purchase cost require an impairment charge down to fair market value, whereas increases in fair market value cannot be recognized as goodwill gains (and must be attributed to other assets if applicable).
- **PROOF:** U.S. GAAP and IFRS annual goodwill impairment rules. ([source](https://en.wikipedia.org/wiki/Goodwill_%28accounting%29))

### `ACCT-014` — international_transfer_pricing (`SCAR-S2` · `SPEC` · `ENCYC`)
- **DON'T:** NEVER price cross-border intragroup transfers of goods, services, loans, or IP/brand royalties away from arm's-length market rates.
- **WHEN:** Cross-border controlled transactions between enterprises under common ownership or control across OECD/G20 jurisdictions.
- **WHY:** Tax authorities will override distorted intragroup prices under the arm's-length principle—reducing purchase deductions for goods from affiliated foreign manufacturers or raising royalties charged to foreign subsidiaries—and assess higher domestic taxable income.
- **PROOF:** OECD Transfer Pricing Guidelines for Multinational Enterprises and Tax Administrations (implemented by 19 of 20 G20 member states via treaties and domestic law). ([source](https://en.wikipedia.org/wiki/Transfer_pricing))

### `ACCT-015` — international_transfer_pricing (`SCAR-S2` · `SPEC` · `ENCYC`)
- **DON'T:** DO NOT omit Country-by-Country (CbC) reporting or treat aggressive intragroup debt and intangible pricing as insulated from cross-border profit-shifting enforcement.
- **WHEN:** Multinational corporate tax structuring utilizing intragroup debt or intellectual property transfers under post-2015 OECD BEPS rules.
- **WHY:** Aggressive intragroup pricing of debt and intangibles triggered the 2013 OECD BEPS Action Plan and 2015 BEPS Country-by-Country reporting mandates, giving tax administrations cross-border visibility to challenge and reallocate shifted profits.
- **PROOF:** OECD Base Erosion and Profit Shifting (BEPS) Action Plan (2013) and 2015 Final BEPS Reports. ([source](https://en.wikipedia.org/wiki/Transfer_pricing))

### `ACCT-018` — off_balance_sheet_reporting (`SCAR-S2` · `SPEC` · `ENCYC`)
- **DON'T:** DO NOT omit legal liabilities or unconsolidated subsidiary obligations from the balance sheet once a loss is probable, measurable, and meaningful.
- **WHEN:** Evaluating pending damages lawsuits (once judgment against the company is likely and estimable) or debt obligations of non-wholly-owned unconsolidated subsidiaries.
- **WHY:** While unlikely, unestimable, or trivial claims stay off-balance-sheet, omitting probable, measurable, and meaningful obligations—or hiding parent-binding debt in unconsolidated entities—creates deceptive incognito leverage.
- **PROOF:** Enron unconsolidated subsidiary accounting fraud and GAAP/IFRS contingent liability recognition thresholds. ([source](https://en.wikipedia.org/wiki/Off-balance-sheet))

### `ACCT-020` — sales_tax_nexus (`SCAR-S2` · `SPEC` · `ENCYC`)
- **DON'T:** NEVER assume an out-of-state Internet or mail-order seller is exempt from collecting state sales or use tax solely because it lacks physical presence in the buyer's state.
- **WHEN:** Interstate remote/electronic sales into U.S. states enforcing remote-seller sales/use tax statutes after June 21, 2018.
- **WHY:** Wayfair abolished Quill's Dormant Commerce Clause physical-presence rule as "unsound and incorrect" in the Internet age, allowing states to compel out-of-state sellers without local stores, warehouses, or staff to collect and remit sales/use taxes.
- **PROOF:** South Dakota v. Wayfair, Inc., 585 U.S. 162 (2018) (5–4 Supreme Court decision overturning Quill Corp. v. North Dakota, 1992, following >20 state "kill Quill" laws and a 2017 GAO estimate of >$13B in uncollected state taxes). ([source](https://en.wikipedia.org/wiki/South_Dakota_v._Wayfair%2C_Inc.))

### `ACCT-021` — sec_non_gaap_reporting (`SCAR-S2` · `SPEC` · `ENCYC`)
- **DON'T:** NEVER present EBITDA in U.S. SEC securities registration statements or periodic filings without reconciling it directly to GAAP net income.
- **WHEN:** Companies registering securities with the U.S. Securities and Exchange Commission (SEC) or filing periodic SEC reports that display EBITDA on or alongside an income statement.
- **WHY:** Because the SEC does not recognize EBITDA as part of Generally Accepted Accounting Principles (GAAP), presenting un-reconciled EBITDA omits borrowing costs, taxes, and asset-depreciation charges and violates SEC periodic-reporting rules.
- **PROOF:** U.S. SEC requirement that companies registering securities with it and filing periodic reports reconcile non-GAAP EBITDA to GAAP net income. ([source](https://en.wikipedia.org/wiki/Earnings_before_interest%2C_taxes%2C_depreciation_and_amortization))

## Tier A — Empirical Failure Modes & Postmortems (27)

### `ACCT-144` — factoring_concentration_cap_cliff (`DIAMOND-S3` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER model working-capital availability as proportional to gross accounts receivable growth when single-customer sales exceed the factor's concentration cap
- **WHEN:** Financing fast-growing B2B suppliers through factoring or ABL facilities with 20%–30% single-debtor concentration limits
- **WHY:** Landing an anchor enterprise customer often pushes that single buyer above the 30% concentration ceiling, causing every dollar above the cap to be excluded from the eligible borrowing base. The supplier must fund raw materials and fulfillment costs for the large order upfront while receiving zero incremental factoring liquidity, inducing a cash crunch during rapid top-line expansion.
- **PROOF:** Standard commercial factoring agreements enforce single-debtor concentration caps (e.g., 30% of ledger), automatically stripping excess exposure (such as 20% of total AR when one customer reaches 50% of sales) as ineligible for cash advances. ([source](https://fundingsolutions.co.uk/finance-guides/guides/invoice-finance-concentration-limit/))

### `ACCT-108` — irs_transcript_reconciliation (`DIAMOND-S3` · `CRAFT` · `PRIMARY`)
- **DON'T:** DO NOT rely on IRS Get Transcript records pulled on or before April 15 as a complete inventory of your third-party tax filings.
- **WHEN:** When reconciling W-2s, 1099s, and other IRS-reported income documents ahead of the April 15 US tax filing deadline.
- **WHY:** IRS account transcripts are typically still incomplete on April 15 and only become reasonably complete by mid-summer, causing premature reliance to miss late-posted forms and trigger underreporting notices.
- **PROOF:** HN veteran sokoloff in "IRS audits poorest families at five times the rate for everyone else" (id=32430032), noting they check irs.gov/individuals/get-transcript annually but find it incomplete on April 15 until mid-summer. ([source](https://news.ycombinator.com/item?id=32430032))

### `ACCT-095` — private_equity_return_audit (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER accept private equity fund return metrics in fundraising proposals without independently auditing the underlying calculation methodology.
- **WHEN:** Auditing or underwriting a private equity fund offering memorandum or pension allocation proposal before committing LP capital.
- **WHY:** Fund managers can present calculated return figures that distort true economic performance; relying on unverified GP-reported numbers leads institutional allocators and pensions to lock capital into subpar funds under false return assumptions.
- **PROOF:** Warren Buffett (via The Long-Term Investor, 'Private Equity Firms Are Typically Very Dishonest [part 1]') notes having reviewed numerous private equity fund proposals whose returns were not calculated in a manner he would regard as honest. ([source](https://www.youtube.com/watch?v=r3_41Whvr1I))

### `ACCT-096` — pension_valuation_mark_to_market (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT allocate pension or institutional funds to illiquid alternative assets in order to avoid marking portfolios down during market panics.
- **WHEN:** Evaluating private equity or alternative asset allocations for a public or institutional pension fund during or ahead of market downturns.
- **WHY:** Valuation leniency only conceals economic losses on financial statements without reducing underlying asset risk, causing trustees to over-allocate to illiquid holdings for cosmetic accounting stability rather than genuine intrinsic value.
- **PROOF:** Charlie Munger (via The Long-Term Investor, 'Private Equity Firms Are Typically Very Dishonest [part 1]') criticizes pension investments favored because managers 'don't have to mark it down as much as it should be in the middle of the panics,' calling leniency in marking a silly reason to buy. ([source](https://www.youtube.com/watch?v=r3_41Whvr1I))

### `ACCT-097` — fund_fee_structure_forensics (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER commit institutional capital to a 10-year lock-up fund paying 1% to 1.5% annual AUM fees regardless of investment performance.
- **WHEN:** Reviewing limited partnership agreements (LPAs) for multi-billion-dollar private funds with decade-long capital lock-ups.
- **WHY:** Guaranteed management fees on locked-up AUM decouple the general partner's compensation from actual investment outcomes, creating a one-sided contract where the manager collects tens or hundreds of millions annually even while delivering poor returns.
- **PROOF:** Warren Buffett (via The Long-Term Investor) calculates that a 1% fee on $1B yields $10M/year and 1.5% on a $10B fund locked up for 10 years secures generational wealth for the GP even if they are 'the dumbest investor in the world.' ([source](https://www.youtube.com/watch?v=r3_41Whvr1I))

### `ACCT-099` — buyout_leverage_supply_underwriting (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER underwrite private equity buyout funds using historical 10-to-20-year-old return assumptions when $1T+ of committed capital is leveraged 2-for-1.
- **WHEN:** Forecasting expected returns and acquisition multiples for leveraged private buyout funds in crowded capital markets.
- **WHY:** When trillions in leveraged buying power compete for a constrained pool of businesses genuinely for sale, acquisition prices get bid up and leverage amplifies downside risk, invalidating return models extrapolated from less competitive eras.
- **PROOF:** Warren Buffett (via The Long-Term Investor) warns that ~$1T of committed equity leveraged 2-for-1 creates ~$3T of buying power chasing the subset of a ~$30T+ U.S. market actually for sale, fundamentally worsening deal supply-demand versus 10–20 years prior. ([source](https://www.youtube.com/watch?v=r3_41Whvr1I))

### `ACCT-104` — tax_audit_defense_liability (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT rely on consumer tax software audit-defense promises to cover IRS challenges against deductions or write-offs you entered yourself.
- **WHEN:** Claiming itemized or business write-offs in self-service tax software based on vendor marketing about audit protection.
- **WHY:** Fine print in consumer tax software limits vendor responsibility strictly to calculation bugs or math errors in the software itself; because deduction validity rests solely on what the user entered, the software will not defend disputed write-offs in an IRS audit.
- **PROOF:** Practitioner jjeaff on HN ("Launch HN: Keeper Tax (YC W19)") warning that tax software fine print only covers audits triggered by software math errors or bugs while deductions depend entirely on user-entered data. ([source](https://news.ycombinator.com/item?id=19283990))

### `ACCT-105` — financial_data_privacy_vendor_vetting (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT connect full bank or purchase transaction histories to a paid tax tool whose terms only say it has "no plans at the moment" to monetize data instead of explicitly banning mining or resale.
- **WHEN:** Onboarding onto automated expense-scanning or tax-writeoff software that requests continuous access to personal purchase histories.
- **WHY:** A non-binding statement that a vendor has no current plans leaves the door open to future data mining or resale of granular purchase histories, exposing sensitive personal financial behavior even though the customer is already paying for the service.
- **PROOF:** Practitioner kelnos on HN ("Launch HN: Keeper Tax (YC W19)") refusing to share full purchase history with a paid tax-writeoff startup unless it explicitly commits never to mine or sell that data. ([source](https://news.ycombinator.com/item?id=19283990))

### `ACCT-107` — tax_saas_cashflow_pricing (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT price a standalone tax-tracking SaaS solely as an annual April lump sum when you have no off-season follow-on products.
- **WHEN:** Designing subscription billing for a tax-writeoff or filing-support product without year-round ancillary revenue streams.
- **WHY:** Concentrating all revenue into a single April annual charge starves the company of operating cash flow for the rest of the year and forfeits revenue from customers who drop out mid-year before ever using the compiled data.
- **PROOF:** Practitioner kelnos on HN ("Launch HN: Keeper Tax (YC W19)") explaining why $10/month beats $120/year paid in April for cash flow and keeping fees from mid-year cancellations when no follow-on products exist. ([source](https://news.ycombinator.com/item?id=19283990))

### `ACCT-115` — cloud_datacenter_physical_audit_tours (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT promise or attempt to arrange a physical datacenter tour of a hyperscale cloud provider like AWS to satisfy a client's compliance audit.
- **WHEN:** When a prospective enterprise client's compliance team demands physical facility inspections for workloads hosted on public cloud infrastructure.
- **WHY:** Hyperscale providers like AWS will flatly reject physical tour requests, and failing to align expectations beforehand leads client security teams to suspect concealment and stall or jeopardize the contract.
- **PROOF:** HN veteran oliwarner in "Our security auditor is an idiot (2011)" (id=36382456), describing bending over backwards for a client inspecting low-grade PII only to be refused by AWS and accused of hiding something until high-level meetings explained AWS's third-party certifications. ([source](https://news.ycombinator.com/item?id=36382456))

### `ACCT-118` — shared_cdn_ip_allowlisting (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT allowlist the entire IP address range of a shared multi-tenant CDN or edge provider to satisfy a vendor's infrastructure migration request.
- **WHEN:** When a third-party vendor moves behind a shared edge network like Cloudflare and asks your security team to whitelist all provider IPs.
- **WHY:** Allowlisting a shared CDN's entire IP space punches a blanket hole for every unrelated tenant sharing those edge nodes, nullifying IP-based network access controls across your security platform.
- **PROOF:** HN veteran ocdtrekkie in "Our security auditor is an idiot (2011)" (id=36382456), noting a vendor moving to Cloudflare asked to whitelist Cloudflare's entire IP set on their security platform and had to be refused. ([source](https://news.ycombinator.com/item?id=36382456))

### `ACCT-125` — payfac_graduation_volume_threshold (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT build full in-house PayFac compliance infrastructure below $50M annual payment volume, nor remain on ~3% managed aggregators past $100M GPV.
- **WHEN:** When a vertical SaaS platform chooses between managed payment facilitation (e.g., Stripe Connect), white-label PayFacs, and full in-house PayFac licensing.
- **WHY:** Below $50M GPV, fixed sponsor-bank underwriting, risk staff, and PCI/AML compliance expenses exceed incremental basis-point spreads; conversely, delaying PayFac graduation past $100M GPV surrenders ~50 bps of pure-profit payment spread to the upstream aggregator.
- **PROOF:** Apideck and Fractal Software's embedded-payments unit-economics analysis establishes that in-house PayFac registration (50-100 bps net) requires >=$50M annual GPV to justify compliance overhead, while routing $100M/year through managed PayFac rails forfeits ~$500,000/year in gross margin. ([source](https://www.apideck.com/blog/embedded-finance-vertical-saas))

### `ACCT-126` — embedded_accounting_reconciliation_gap (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT layer embedded payments, MCA loan deductions, tips, and payroll onto a vertical SaaS product without automated line-item general-ledger (GL) reconciliation.
- **WHEN:** When a vertical SaaS platform bundles multiple embedded financial flows (card settlements, tips, tax withholdings, daily loan sweeps) for SMB operators.
- **WHY:** Netted multi-rail payouts break merchant bookkeeping when disconnected from QuickBooks/Xero ledgers, forcing operators back to manual three-system CSV exports—turning intended financial lock-in into higher support overhead and bookkeeping-driven churn.
- **PROOF:** Apideck's analysis (citing Open Ledger and Toast's xtraCHEF/Restaurant365 stack) reports platforms closing the embedded accounting loop earn 38% higher ARPU and 20% higher LTV, while Roofstock's Stessa Cash Management saw 3.5x higher retention once bookkeeping was integrated. ([source](https://www.apideck.com/blog/embedded-finance-vertical-saas))

### `ACCT-141` — wip_percent_complete_ebitda_distortion (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER close an acquisition of a project-based contractor or AEC firm on trailing-12-month EBITDA without auditing Work-in-Progress (WIP) schedules, unapproved change orders, and retainage conversion.
- **WHEN:** When acquiring or rolling up architecture, engineering, construction (AEC), or specialty trades businesses using percentage-of-completion accounting.
- **WHY:** Aggressive cost-to-complete assumptions and unapproved change orders pull forward paper EBITDA into the trailing period while trapping cash in underbillings and retainage; post-close project margin fade triggers immediate earnings write-downs and cash shortfalls.
- **PROOF:** Auxo Capital Advisors AEC QoE diligence analysis documents how premature percentage-of-completion revenue recognition, speculative change orders, and slow retainage collection inflate trailing EBITDA and force post-LOI price re-trades, margin write-downs, or working capital peg adjustments. ([source](https://auxocapitaladvisors.com/aec-quality-of-earnings-qoe/))

### `ACCT-143` — factoring_dilution_contra_setoff (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER advance standard 80%–90% factoring rates on gross invoice face value without subtracting contra-account payables and stressing historical non-cash dilution rates
- **WHEN:** Underwriting B2B invoice factoring in industries with reciprocal buyer-supplier relationships, rebates, freight claims, or high return rates
- **WHY:** When an account debtor is also a vendor to the factoring client (a contra-account), the debtor can legally offset what it owes against unpaid payables during distress. Combined with non-cash dilution from returns and chargebacks, net collected cash drops below the advanced principal, wiping out the 10%–20% reserve and leaving the factor with worthless recourse claims against a cash-starved client.
- **PROOF:** Commercial factoring risk benchmarks demonstrate that standard 20% reserve buffers (80% advance rates) are exhausted when reciprocal contra-account setoffs and non-cash dilution (returns, allowances, disputes) reduce realized collections below advanced cash plus fees. ([source](https://gatewaycfs.com/legal-risk/))

### `ACCT-149` — clawback_working_capital_squeeze (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER pay sub-affiliates or paid-media invoices faster than your downstream advertiser locking window closes without holding rolling clawback reserves
- **WHEN:** When running a lead-gen network or performance aggregator that arbitrages traffic from sub-publishers or ad networks into enterprise advertisers
- **WHY:** Advertiser locking/audit windows run 30-90 days with explicit post-lock offset and refund clawback clauses; paying publishers or Google Ads upfront creates an asymmetric cash-flow trap where a single traffic-quality clawback wave wipes out liquidity and breaches credit covenants
- **PROOF:** Affiliate locking windows span 30-90 days with explicit clawback/offset deductions against future payouts, while regulatory fines and chargeback spikes force networks to impose rolling reserves and tighten downstream publisher terms to avoid liquidity crises ([source](https://adcrime.com/playbook))

### `ACCT-150` — royalty_net_sales_leakage (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER use an open-ended 'Net Sales' royalty base without an exhaustive deduction cap, zero-discount bundling rules, and arm's-length affiliate pricing
- **WHEN:** Structuring percentage-of-revenue royalties across wholesale, SaaS/hardware bundles, or multi-entity corporate distribution networks
- **WHY:** Self-reporting licensees systematically classify promotional discounts, co-op advertising, internal handling, and anticipated return reserves as 'Net Sales' deductions—or allocate zero value to licensed IP inside product bundles—silently shrinking the royalty base by double-digit percentages.
- **PROOF:** Empirical royalty-audit data compiled by Stout and Modus Alliance shows 85% to 90% of audited licensees underreport royalties, with formal audits recovering an average of 10% to 25% (up to 30%) of previously reported royalties—frequently caused by unauthorized promotional allowances, bundled free-goods allocation, and below-market affiliate transfers. ([source](https://www.stout.com/en/insights/article/auditing-self-reporting-agreements))

### `ACCT-102` — tax_software_upsell_avoidance (`SCAR-S2` · `CRAFT` · `PRIMARY`)
- **DON'T:** DO NOT pay an online tax software W-2 import convenience upsell without first choosing manual entry to check if registered-employer auto-fetch triggers anyway.
- **WHEN:** Filing taxes on a web-based consumer tax platform that displays popups charging an extra convenience fee to import W-2 forms.
- **WHY:** Web tax platforms use repeated convenience popups to upsell W-2 importing even when selecting manual entry still connects to registered employers and auto-populates the exact same W-2 information, causing filers to pay unnecessarily.
- **PROOF:** Practitioner nickpsecurity on HN ("Launch HN: Keeper Tax (YC W19)") recounting how H&R Block's free online tax filing repeatedly pushed a paid W-2 import popup, yet selecting manual entry still automatically pulled W-2 data from registered employers at no charge. ([source](https://news.ycombinator.com/item?id=19283990))

### `ACCT-117` — datacenter_cable_color_segregation (`SCAR-S2` · `CRAFT` · `PRIMARY`)
- **DON'T:** NEVER patch a server in a physically segregated security network using an Ethernet cable color assigned to a different network zone.
- **WHEN:** When cabling or maintaining multi-tenant or air-gapped datacenter racks governed by strict network-isolation compliance controls.
- **WHY:** Even if both ends of the cable terminate inside the same isolated network 1U apart, any visual inspection or audit spotting a mismatched cable color immediately triggers a formal security incident.
- **PROOF:** HN veteran gizmo686 in "Our security auditor is an idiot (2011)" (id=36382456), describing a datacenter with non-touching networks where plugging a blue cable into a red server causes an incident even when the other end connects to another red server 1U down. ([source](https://news.ycombinator.com/item?id=36382456))

### `ACCT-130` — decline_code_routing_mismatch (`SCAR-S2` · `CRAFT` · `PRIMARY`)
- **DON'T:** DO NOT apply a single retry cadence across all bank decline codes—never keep retrying "payment method revoked" or "stop retrying" hard declines, and never abandon "do not honor" after one failure
- **WHEN:** Subscription billing systems handling high recurring card-not-present volume across multiple issuer decline reasons
- **WHY:** About a quarter of failed renewals are permanently revoked/stop-retry cards where repeated retries yield near-zero recovery and incur card-network penalty fees, while treating soft declines like "do not honor" as permanent discards roughly half of recoverable revenue.
- **PROOF:** YOCTO 2026 benchmark: "Payment method revoked" (13% of failures) and "Card retry declined / stop retrying" (12% of failures) recover 0% and 1% on plain retries (9%–10% only with a new card), whereas "Do not honor" (5% of failures) recovers 46% (31% on plain retry). ([source](https://yocto.agency/involuntary-churn-benchmarks/))

### `ACCT-151` — royalty_general_ledger_reconciliation (`SCAR-S2` · `CRAFT` · `PRIMARY`)
- **DON'T:** NEVER conduct a royalty audit solely against licensee-prepared summary schedules instead of reconciling down to the general ledger, invoices, and shipping logs
- **WHEN:** Auditing self-reporting IP licensees across multi-SKU product catalogs or multi-tier distribution channels
- **WHY:** Summary statements only show SKUs and channels the licensee's billing/spreadsheet logic tagged as royalty-bearing; without full general-ledger and shipment-log reconciliation, uncoded product variants, sublicenses, and resold returns stay completely invisible.
- **PROOF:** Forensic royalty auditors (Modus Alliance, ThinkAstute, AuditPeak) report that 85%–90% of audited licensees underpay—often through uncoded new SKU extensions, unreported third-party sublicenses, and deducting reserves for returned goods later refurbished and resold—which never appear on summary royalty statements. ([source](https://modusalliance.com/insights/royalty-audits/))

### `ACCT-154` — deduction_dispute_window_expiry (`SCAR-S2` · `CRAFT` · `PRIMARY`)
- **DON'T:** NEVER defer reconciling UNFI or KeHE shortage, overage, and compliance chargebacks beyond monthly close cycles.
- **WHEN:** Operating a lean CPG finance team selling through UNFI or KeHE without automated deduction portals and EDI root-cause remediation.
- **WHY:** Strict contractual dispute clocks permanently forfeit invalid deductions once expired, while unaddressed root causes—like wrong Price Spec dimensions or SPS Commerce EDI mismatches—automatically regenerate identical fines on every subsequent PO.
- **PROOF:** Distributor portal rules enforce a strict ~6-month (180-day) dispute expiration at KeHE and 12 months at UNFI, permanently writing off unchallenged shortages and repeating EDI/case-spec fines. ([source](https://www.confidotech.com/resources/launching-into-kehe-deductions-and-cash-application))

### `ACCT-028` — cross_border_insolvency_governance (`SCAR-S2` · `SPEC` · `ENCYC`)
- **DON'T:** DO NOT assume foreign headquarters or local-market operations insulate a U.S.-listed company from U.S. bankruptcy oversight, class-action liability, or forced management replacement after financial fraud.
- **WHEN:** Foreign-headquartered (Xiamen, China) corporation listed on a U.S. exchange (NASDAQ) facing verified revenue-inflation allegations.
- **WHY:** U.S.-listed foreign issuers remain subject to exchange delisting, U.S. Chapter 15 cross-border insolvency proceedings, federal court settlement supervision, and forced replacement of accountable executives.
- **PROOF:** Luckin Coffee's June 29, 2020 NASDAQ delisting, February 2021 U.S. Chapter 15 bankruptcy filing, December 2021 Manhattan federal judge approval of $460M debt restructuring and class-action settlements, and 2022 top-management replacement. ([source](https://en.wikipedia.org/wiki/Luckin_Coffee))

### `ACCT-031` — fair_value_accounting (`SCAR-S2` · `SPEC` · `ENCYC`)
- **DON'T:** DO NOT rely exclusively on historical cost accounting for market-sensitive investment portfolios when current market prices diverge sharply.
- **WHEN:** Accounting for financial assets and liabilities exposed to fluctuating market prices under U.S. GAAP fair-value principles.
- **WHY:** Historical cost only summarizes past transactions and conceals real-time balance-sheet deterioration as market conditions shift, masking massive unrealized losses until insolvency erupts.
- **PROOF:** Orange County Bankruptcy (caused by failure to use mark-to-market accounting). ([source](https://en.wikipedia.org/wiki/Mark-to-market_accounting))

### `ACCT-034` — forensic_asset_tracing (`SCAR-S2` · `SPEC` · `ENCYC`)
- **DON'T:** DO NOT overlook regional property-market collapses or founder real-estate distress when investigating potential account falsification and cash diversion at founder-led companies.
- **WHEN:** Forensic audits of public corporations whose founders or directors hold concentrated local property investments during a regional real-estate downturn (Hyderabad, late 2008).
- **WHY:** External property-market crashes break the asset sink concealing siphoned corporate cash, exposing an unmistakable money trail back to falsified corporate financial statements.
- **PROOF:** Late-2008 Hyderabad property market collapse leaving a forensic trail back to Satyam Computer Services' falsified accounts and forcing chairman Byrraju Ramalinga Raju's 2009 confession. ([source](https://en.wikipedia.org/wiki/Satyam_scandal))

### `ACCT-035` — forensic_due_diligence (`SCAR-S2` · `SPEC` · `ENCYC`)
- **DON'T:** DO NOT assume that restricting all customer purchases to an online mobile app insulates falsified operational and financial figures from external forensic verification.
- **WHEN:** Audit or market diligence of cashless, app-gated retail networks reporting rapid unit-economic growth.
- **WHY:** External short-seller investigators can still compile empirical operational and financial dossiers that expose fabricated store-level revenue, collapsing management denials into formal fraud disclosures.
- **PROOF:** Muddy Waters Research's 2020 89-page investigative report on app-only Luckin Coffee, which forced Luckin to retract its denials and admit up to US$310 million in inflated 2019 sales revenue. ([source](https://en.wikipedia.org/wiki/Luckin_Coffee))

### `ACCT-039` — revenue_recognition (`SCAR-S2` · `SPEC` · `ENCYC`)
- **DON'T:** NEVER force more inventory through a distribution channel than downstream distributors can sell (trade loading / channel stuffing) to hit short-term revenue quotas.
- **WHEN:** End-of-period sales pushes by management or poorly managed sales teams attempting to meet short-term quotas or inflate top-line sales.
- **WHY:** Stuffing channels beyond true sell-through capacity artificially inflates current sales at the expense of future demand, harming long-term company performance once saturated distributors halt orders or return unsold stock.
- **PROOF:** Corporate channel stuffing / trade loading practices documented in financial reporting enforcement. ([source](https://en.wikipedia.org/wiki/Channel_stuffing))

## Tier B — Behavioral, Cognitive & Social Mechanics (2)

### `ACCT-112` — password_policy_audit_compliance (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT enforce rigid character-class password rules (upper-case, lower-case, and digits) while blocking long passphrases or hiding rules until after submission fails.
- **WHEN:** When designing or auditing authentication compliance policies for user-facing enterprise or consumer accounts.
- **WHY:** Frustrated users whose strong passphrases are unexpectedly rejected after submission fall back to predictable, weak patterns like a capitalized name plus birthday, lowering real security while passing checkbox rules.
- **PROOF:** HN veteran wisty in "Auditor's response to 'Our security auditor is an idiot'" (id=2820567), recounting how iTunes' hidden upper/lower/number rule pushed users away from strong passphrases toward capitalized names and birthdays. ([source](https://news.ycombinator.com/item?id=2820567))

### `ACCT-116` — soc2_auditor_terminology_alignment (`SCAR-S2` · `CRAFT` · `PRIMARY`)
- **DON'T:** DO NOT answer a checkbox compliance auditor's direct yes/no control question with technical synonyms or architectural deep dives before stating the exact control keyword.
- **WHEN:** During SOC 2 or similar framework audit interviews when an auditor is verifying control presence against a standardized checklist.
- **WHY:** Auditors blindly mapping answers to checklist wording (such as "MFA") can fail to recognize equivalent technical implementations (such as describing TOTP and WebAuthn as "2FA"), creating unnecessary follow-up friction or mislogged gaps.
- **PROOF:** HN veteran atonse in "Our security auditor is an idiot (2011)" (id=36382456), recounting a SOC 2 auditor re-asking "do you have any MFA configured" after hearing a minute-long explanation of TOTP and WebAuthn referred to as "2FA". ([source](https://news.ycombinator.com/item?id=36382456))
