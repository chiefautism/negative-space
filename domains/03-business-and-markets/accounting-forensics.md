# Corporate Accounting & Tax Audits (`180` walls · `4` code-provable [2.2%] · `176` informal-only · `62` Diamond S3)

> WorldCom CapEx fraud, Repo 105, §6672 payroll liability, Wayfair & 1099s  
> Pillar: [Business, Finance, Sales & Law](README.md) · [Epistemic Audit](../../EPISTEMIC_AUDIT.md) · [Root](../../README.md)

## Tier S — Hard Laws, Proofs, Filings, Recalls, Exploits & Precedents (148)

### `ACCT-043` — litigation_contingency_footnote_bankruptcy_lag (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT treat management and legal counsel's 'more likely than not' non-recovery footnote opinion and an unqualified audit report as sufficient protection against catastrophic loss from pending fraud or rescission suits.
- **WHEN:** During audit sign-off or investment underwriting of a company facing active fraud and rescission litigation whose potential trial verdict exceeds balance-sheet liquidity.
- **WHY:** A preliminary 'more likely than not' non-recovery assessment in a financial statement footnote—even when accompanied by an unqualified audit report and independent investor legal diligence—does not prevent an adverse trial verdict from forcing the issuer into federal bankruptcy years before an appellate reversal can overturn the judgment.
- **PROOF:** Sioux, Ltd. v. Coopers & Lybrand (5th Cir. Sept. 20, 1990) (Footnote 8 of Rapada Corp.'s October 31, 1980 statements opined management and counsel believed plaintiffs would more likely than not fail in the Ratner fraud/rescission litigation and Coopers & Lybrand issued an unqualified audit report; $5.6 million VC investors suffered insolvency losses when an April 1982 $13 million jury verdict drove Rapada into federal bankruptcy before the 5th Circuit reversed the judgment in Ratner v. Sioux Natural Gas Corp., 770 F.2d 512 (5th Cir. 1985)). ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `ACCT-045` — debt_classification (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER classify revolving credit borrowings as long-term debt when the credit agreement pairs a subjective acceleration clause with a traditional lock-box arrangement, even if stated maturity or automatic renewal extends beyond 12 months.
- **WHEN:** Classifying revolving credit facility balances on the consolidated balance sheet where cash receipts sweep through a lock-box and the lender holds a subjective acceleration clause.
- **WHY:** Under US GAAP (ASC 470-10-45-5), combining a subjective acceleration clause with a lock-box arrangement that automatically applies customer remittances to pay down the revolver makes the obligation effectively callable on demand, forcing short-term debt classification and triggering Item 4.02 non-reliance even when total liabilities, net income, equity, and cash flows are unchanged.
- **PROOF:** Star Equity Holdings, Inc. (CIK 0000707388, Form 8-K filed 2021-03-29) restated all periods from March 31, 2019 onward after reclassifying its Sterling National Bank revolver (maturing March 2024) and EdgeBuilder/Glenbrook Gerber Finance revolver (automatic annual renewal) from long-term to short-term debt due to paired subjective acceleration clauses and lock-box requirements. ([source](https://www.sec.gov/Archives/edgar/data/707388/000092189521000879/form8k09271004_03302021.htm))

### `ACCT-049` — cash_flow_fx_reconciliation (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER park unrealized foreign-exchange gains and losses inside the bottom 'Effect of exchange rate changes on cash' cash-flow line instead of reconciling them within 'Net cash flows used in operating activities'.
- **WHEN:** Preparing consolidated statements of cash flows under the indirect method when subsidiaries or monetary balances generate unrealized foreign currency remeasurement gains or losses.
- **WHY:** Only the translation effect of exchange rate changes on cash and cash equivalents held in foreign currencies belongs in the bottom cash-reconciliation line; non-cash unrealized FX transaction/remeasurement gains and losses included in net loss must be reversed inside Operating Activities, or Operating Cash Flow is materially misstated even though ending cash and the balance sheet are unaffected.
- **PROOF:** SmartKem, Inc. (CIK 0001817760, Form 8-K filed 2022-08-15) issued an Item 4.02 non-reliance notice covering its FY2021 Form 10-K and Form 10-Qs from March 31, 2021 through March 31, 2022 because placing unrealized FX gains/losses in 'Effect of exchange rate changes on cash' instead of operating cash flows overstated net cash used in operating activities across every period. ([source](https://www.sec.gov/Archives/edgar/data/1817760/000110465922091420/tm2223484-1_8k.htm))

### `ACCT-051` — equity_issuance_costs (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER capitalize or net general operating costs against equity proceeds as stock issuance costs when issuing convertible preferred stock.
- **WHEN:** Allocating legal, advisory, or administrative expenditures incurred alongside a convertible preferred stock financing on interim or annual financial statements.
- **WHY:** Only specific incremental costs directly attributable to a successful equity offering may reduce additional paid-in capital/proceeds; classifying ongoing or non-incremental expenses as issuance costs shifts period expenses off the income statement into equity, understating operating loss and triggering an Item 4.02 restatement despite zero change in cash.
- **PROOF:** Titan Pharmaceuticals, Inc. (CIK 0000910267, Form 8-K filed 2024-04-01) issued an Item 4.02 non-reliance notice on its Q3 2023 Form 10-Q after year-end audit review revealed $406,000 had been inappropriately classified as equity issuance costs for Series AA Convertible Preferred Stock instead of operating expense for the three- and nine-month periods ended September 30, 2023. ([source](https://www.sec.gov/Archives/edgar/data/910267/000182912624002106/titanpharma_8k.htm))

### `ACCT-052` — rd_prepaid_cutoff (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER expense upfront vendor or clinical service payments immediately into R&D during quarterly closes without testing whether future economic benefits require Prepaid Asset capitalization.
- **WHEN:** Recording R&D vendor retainers, clinical trial deposits, or advance service billings during interim quarterly closes before goods are delivered or services performed.
- **WHY:** Cash disbursement does not govern expense recognition under accrual GAAP; expensing unconsumed advances front-loads R&D burn into earlier quarters and understates current/other assets on the balance sheet, forcing multi-quarter Item 4.02 restatements at year-end audit even when ending cash is identical.
- **PROOF:** Annovis Bio, Inc. (CIK 0001477845, Form 8-K filed 2023-03-06) declared non-reliance on all three 2022 Form 10-Q filings (March 31, June 30, and September 30, 2022) after its year-end close revealed material amounts had been expensed as R&D that should have been classified as prepaid assets and other assets. ([source](https://www.sec.gov/Archives/edgar/data/1477845/000110465923029078/tm238624d1_8k.htm))

### `ACCT-060` — spac_temporary_equity_classification (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER classify any portion of SPAC IPO or overallotment redeemable common stock as permanent equity based on a charter's $5,000,001 minimum net tangible assets threshold.
- **WHEN:** Accounting for SPAC public common stock subject to possible redemption upon future events outside the issuer's control under ASC 480-10-S99.
- **WHY:** Because redemption is triggered by events outside the SPAC's control, ASC 480-10-S99 requires 100% of redeemable shares to be carried in temporary equity at redemption value; excluding a charter net-tangible-asset slice misstates permanent vs. mezzanine equity, APIC, and accumulated deficit, invalidating the IPO balance sheet and subsequent 10-Qs.
- **PROOF:** Global Consumer Acquisition Corp (CIK 0001846288, SEC Form 8-K filed 2021-11-24) restated its June 28, 2021 balance sheet and June 30, 2021 Form 10-Q after initially carving out permanent equity under its $5,000,001 charter threshold instead of recording all redeemable shares in temporary equity against APIC, accumulated deficit, and common stock. ([source](https://www.sec.gov/Archives/edgar/data/1846288/000110465921143642/tm2133749d1_8ka.htm))

### `ACCT-061` — spac_eps_allocation (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER reclassify SPAC redeemable common shares from permanent equity to temporary equity without recalculating and reallocating net income or loss in EPS across share classes.
- **WHEN:** Restating or adjusting balance sheet equity classification between permanent equity and ASC 480-10-S99 temporary equity for redeemable SPAC shares.
- **WHY:** Changing redeemable common stock to temporary equity alters the contractual participation rights and two-class/proportional earnings allocation mechanics; leaving historical EPS unadjusted leaves reported net income or loss per share misallocated across classes even though net income itself did not change.
- **PROOF:** Global Consumer Acquisition Corp (CIK 0001846288, SEC Form 8-K filed 2021-11-24) was forced to restate its earnings per share calculation to allocate net income (loss) proportionally evenly in connection with reclassifying its redeemable common stock to temporary equity. ([source](https://www.sec.gov/Archives/edgar/data/1846288/000110465921143642/tm2133749d1_8ka.htm))

### `ACCT-070` — lease_straightline_cutoff (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER recognize full monthly lease revenue or expense direct costs upfront in the billing month for mid-month leases solely because early termination does not entitle the lessee to a refund.
- **WHEN:** Recognizing revenue and direct costs on month-to-month equipment leases commencing throughout a calendar month under ASC 840 or ASC 842.
- **WHY:** Contractual entitlement to the full monthly payment regardless of early termination does not accelerate the lease service period; both ASC 840 and ASC 842 mandate straight-line (daily pro-rata) recognition of lease revenue and matching deferral of direct costs across month-end.
- **PROOF:** Viemed Healthcare, Inc. (VMD, CIK 0001729149, SEC Form 8-K filed 2020-03-03) restated its Q2 and Q3 2019 financial statements after recognizing full monthly durable medical equipment rental revenue in the billing month instead of deferring and recognizing both net revenues and associated direct costs on a daily pro-rata (straight-line) basis under ASC 840 and ASC 842. ([source](https://www.sec.gov/Archives/edgar/data/1729149/000172914920000002/form8-kq42019earningsrelea.htm))

### `ACCT-073` — divisible_payroll_tax_refund_procedure (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT pay only a single quarter's one-employee trust fund tax when suing for a § 6672 refund covering multiple delinquent quarters, or assume a partial payment shields the rest from counterclaim.
- **WHEN:** When contesting a multi-quarter 26 U.S.C. § 6672 trust fund assessment in the U.S. Court of Federal Claims under the divisible-tax partial-payment rule.
- **WHY:** Employment trust fund taxes are divisible per quarter and per employee, requiring payment of one employee's withheld tax for each contested quarter (all four quarters of 2009 in Noffke), and filing the refund complaint immediately triggers a government counterclaim for the entire unpaid assessment balance.
- **PROOF:** Noffke v. United States, No. 14-106T (Court of Federal Claims, 2016-12-13): Mark V. Noffke paid the trust fund portion for one employee for each of Q1, Q2, Q3, and Q4 2009 for BOOMj.com, Inc. to sue for refund, triggering a government counterclaim for all unpaid portions. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `ACCT-076` — tax_litigation_6103_discovery (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT rely on civil discovery motions in a § 6672 refund suit to compel production of a co-responsible individual's personal federal tax transcripts.
- **WHEN:** When a § 6672 plaintiff attempts to prove that payments or a settlement by a third-party co-responsible officer should reduce the plaintiff's own penalty liability.
- **WHY:** Third-party federal tax transcripts are protected return information under 26 U.S.C. § 6103; under 26 U.S.C. § 6103(e)(9), the government satisfies disclosure by providing the corporate entity's transcripts and stating the co-responsible party's collection/liability status, causing motions to compel—even for in camera review—to be denied.
- **PROOF:** Jenkins v. United States (Court of Federal Claims, 2009-12-14): court denied Timothy L. Jenkins's motion to compel Gary Puckrein's federal tax transcripts under 26 U.S.C. § 6103 after the government produced DDI's corporate transcripts and a § 6103(e)(9) disclosure. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `ACCT-077` — trust_fund_co_officer_oic (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER assume a co-responsible officer's IRS Offer in Compromise reducing that officer's § 6672 liability to zero eliminates or reduces your own § 6672 assessment.
- **WHEN:** When multiple corporate officers are assessed under 26 U.S.C. § 6672 for the same unpaid corporate payroll taxes and one officer settles via an Offer in Compromise.
- **WHY:** An Offer in Compromise that reduces one co-responsible officer's personal § 6672 liability to zero does not extinguish the underlying unpaid corporate withholding tax or bar the IRS from pursuing and levying another responsible officer for the full unpaid trust fund penalty.
- **PROOF:** Jenkins v. United States (Court of Federal Claims, 2009-12-14): although co-officer Gary Puckrein entered an offer in compromise reducing his § 6672 liability for Dialogue Diaspora, Inc. to zero, the IRS collected the § 6672 penalty against Timothy L. Jenkins by levy. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `ACCT-081` — chapter_13_debt_ceiling_6672 (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT file Chapter 13 personal bankruptcy assuming a disputed § 6672 IRS trust fund claim is excluded from statutory Chapter 13 eligibility debt limits.
- **WHEN:** When an individual debtor with a large disputed IRS § 6672 assessment files Chapter 13 and objects to the IRS proof of claim.
- **WHY:** Under 11 U.S.C. § 109(e), an IRS § 6672 responsible-person claim counts toward statutory Chapter 13 debt ceilings regardless of whether it is classified as secured or unsecured; if the debtor's claim objection is overruled, the allowed debt immediately disqualifies the debtor from Chapter 13 relief.
- **PROOF:** In re Bourque, 153 B.R. 87 (Bankr. D. Mass. 1993-04-12): Janice T. Bourque listed a disputed $364,414.20 IRS claim and the IRS filed a $390,046.41 § 6672 proof of claim for COPYQUIK, INC.; the court noted overruling her objection would render her ineligible for Chapter 13 under 11 U.S.C. § 109(e). ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `ACCT-091` — responsible_officer_sales_tax_excise_classification (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER schedule a state responsible-officer corporate sales tax assessment as a dischargeable general unsecured debt in Chapter 7 without accounting for 11 U.S.C. § 507(a)(7)(E) excise-tax priority.
- **WHEN:** When preparing Chapter 7 bankruptcy schedules or adversary dischargeability complaints for officers personally assessed for a corporation's unpaid retail sales taxes.
- **WHY:** Even though the liability is imposed derivatively on officers under a state responsible-officer statute rather than directly on the retail sale, bankruptcy appellate courts classify it as an "excise tax" under 11 U.S.C. § 507(a)(7)(E), making it nondischargeable under 11 U.S.C. § 523(a)(1)(A).
- **PROOF:** George v. California State Board of Equalization (In re George), 95 B.R. 718 (B.A.P. 9th Cir. 1989), affirming summary judgment that a $10,935.28 Cal. Rev. & Tax. Code § 6829 responsible-officer liability was an "excise tax" under § 507(a)(7)(E) and nondischargeable under § 523(a)(1)(A). ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `ACCT-092` — cba_trust_fund_withholding_exposure (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER disburse worker stipends or program payments from a union or multi-employer collective-bargaining trust fund without income tax withholding on the belief that trust status exempts the payer.
- **WHEN:** When an industry joint board or educational trust fund created under a collective bargaining agreement makes direct cash payments to covered workers.
- **WHY:** The IRS can assess the trust fund directly for multi-year unwithheld income taxes, statutory interest, and failure-to-withhold penalties across every recipient payment, leaving the fund liable for the full uncollected tax burden.
- **PROOF:** In re Educational Fund of the Electrical Industry v. United States, 426 F.2d 1053 (2d Cir. 1970), upholding $168,338.53 (less $45.76) in assessed withholding taxes, interest, and penalties for 1958–1961 against a Local 3 IBEW/employer joint educational trust fund. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `ACCT-093` — withholding_refund_per_recipient_proof_burden (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT litigate a refund claim for assessed payroll withholding taxes, interest, and penalties unless you can prove for each individual recipient that the payee reported the payment and paid the income tax due.
- **WHEN:** When a payer or trust fund seeks recovery in district court of previously paid IRS assessments for unwithheld income taxes on worker disbursements.
- **WHY:** Courts reject aggregate refund theories once withholding was required; relief from the withholding tax assessment is strictly limited on a recipient-by-recipient basis to the exact tax attributable to payments affirmatively proven at trial to have been self-reported and paid by the payee.
- **PROOF:** In re Educational Fund of the Electrical Industry v. United States, 426 F.2d 1053 (2d Cir. 1970), affirming dismissal of a $168,338.53 refund suit except for $45.76 attributable to a single $140 payment proven at trial to have been reported and paid by that one individual. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `ACCT-119` — crypto_hard_fork_unsold_tax_liability (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT assume hard-forked cryptocurrency carries zero current-year tax liability simply because you have not sold or unloaded the new coins.
- **WHEN:** When holding cryptocurrency across a chain split or hard fork where you gain dominion and control over the forked asset at a non-zero fair market value.
- **WHY:** Under IRS guidance, tax is triggered at receipt of the new asset rather than at sale, leaving holders owing ordinary income tax at their marginal rate in USD even if they still hold illiquid or crashing forked coins.
- **PROOF:** HN veteran nothanks1 in "IRS issues additional guidance on tax treatment for cryptocurrency" (id=21206142), noting holders of unsold BTG and BSV bags owe marginal income tax in USD regardless of whether they unloaded the coins. ([source](https://news.ycombinator.com/item?id=21206142))

### `ACCT-122` — rpo_rollover_consumption_timing_lag (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT treat Remaining Performance Obligations (RPO) in prepaid credit contracts as a deterministic 12-month revenue waterfall.
- **WHEN:** Capacity-credit SaaS models recognizing revenue under ASC 606 upon consumption while granting unused-credit rollover rights at renewal.
- **WHY:** Unlike ratable seat subscriptions, ASC 606 defers revenue until credits are actually burned; delayed customer deployment and renewal rollover clauses push recognized revenue out past the original contract period, breaking cRPO conversion models.
- **PROOF:** Snowflake's Form 10-K explicitly warns investors that RPO is driven by customer consumption and not indicative of future product revenue growth, citing slower-than-expected drawdowns and credit rollover clauses upon renewal. ([source](https://investors.snowflake.com/financials/quarterly-results/default.aspx))

### `ACCT-124` — interchange_mix_compression (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT underwrite embedded payment gross margins on a fixed flat card rate without stress-testing rewards-card mix shifts and debit interchange cap vacatur.
- **WHEN:** When a vertical POS or SaaS PayFac charges merchants a uniform blended flat fee while absorbing underlying Visa/Mastercard interchange schedules.
- **WHY:** Interchange varies steeply by card tier while flat merchant pricing stays fixed: consumer shifts toward premium rewards cards destroy two-thirds of residual spread on identical tickets, and judicial vacatur of Regulation II debit caps threatens the entire debit cross-subsidy.
- **PROOF:** Elriz Technology's Oct 2026 Visa USA interchange audit on a $20 lunch at Square Free's 2.6%+$0.15 ($0.67 fee) shows capped big-bank debit ($0.23 Reg II interchange) leaves $0.44 residual, whereas Visa Signature (2.6% = $0.52) leaves just $0.15 (-66%); the Eighth Circuit vacated Reg II's cap in late 2026. ([source](https://elriztechnology.com/blog/how-pos-companies-make-money/))

### `ACCT-128` — haas_asc842_embedded_lease (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER report bundled HaaS or RaaS subscription fees as pure SaaS ARR or assume straight-line service accounting without auditing contracts for ASC 842 embedded leases.
- **WHEN:** When a HaaS or RaaS contract dedicates identifiable physical hardware at a customer site in exchange for multi-year periodic payments.
- **WHY:** Dedicated hardware triggers ASC 842 lessor accounting: Sales-Type classification recognizes hardware revenue and COGS upfront (turning ARR into a financing receivable), while Operating Lease classification keeps hardware depreciating inside COGS, compressing margins below SaaS 70-80% benchmarks and prompting debt-like EV adjustments.
- **PROOF:** Hardfin, PwC, and Aventis Advisors ASC 842 analyses show lessor classification splits HaaS deals between upfront Sales-Type COGS/revenue and balance-sheet Operating Lease depreciation, while public RaaS 10-K filings embed hardware depreciation in Cost of Revenues. ([source](https://blog.hardfin.com/hardware-as-a-service-haas-accounting-the-3-standards-your-finance-team-needs-to-know))

### `ACCT-132` — bnpl_cecl_provisioning_lag (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER scale held-for-investment multi-month BNPL installment loans off short-duration Pay-in-4 working-capital assumptions without reserving equity for upfront CECL provisioning lag.
- **WHEN:** Transitioning a BNPL portfolio from ~39-day Pay-in-4 receivables to 6–24 month interest-bearing loans retained on balance sheet.
- **WHY:** Under CECL accounting, 100% of lifetime expected credit losses must be expensed at origination on day one while interest income accrues linearly over 6–24 months; accelerating loan originations mechanically widens GAAP losses and consumes regulatory/equity capital before yield arrives.
- **PROOF:** Klarna swung to ~$1.65B in operating losses in 2022 with credit provisions peaking near ~0.96% of GMV during rapid expansion before tight underwriting resets compressed provisions to 0.45%–0.72% of GMV, yet still posted a $273M net loss in FY2025. ([source](https://sacra.com/c/klarna/))

### `ACCT-136` — non_cpeo_double_fica_reset (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT migrate client employees onto a non-certified PEO or staffing W-2 mid-calendar-year without pricing or preventing statutory FICA/FUTA wage-base resets.
- **WHEN:** Transitioning active mid-year W-2 employees from a client entity into a traditional (non-CPEO) PEO or staffing co-employment arrangement.
- **WHY:** Because a traditional uncertified PEO is treated as a separate legal employer lacking IRC § 3515 Certified PEO continuity rules, mid-year onboarding resets the annual Social Security (FICA) and FUTA taxable wage-base caps—causing duplicate employer payroll tax charges on high earners and employee over-withholding disputes that wreck client economics.
- **PROOF:** IRS CPEO rules (IRC § 3515) and PEO tax analyses document that without Certified PEO status or predecessor-successor continuity, mid-year transfers restart annual FICA and FUTA wage-base caps ('double FICA'). ([source](https://www.trinet.com/insights/aca-fact-sheet-full-time-variable-hour-and-seasonal-employees))

### `ACCT-137` — ibuying_lcnrv_asymmetry (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER model iBuyer inventory on a portfolio-netted mark-to-market basis where winning properties offset underwater homes
- **WHEN:** Carrying physical single-family homes as GAAP inventory on a corporate balance sheet across quarterly reporting cycles
- **WHY:** Under GAAP lower-of-cost-or-net-realizable-value (LCNRV), write-downs are recorded property-by-property into Cost of Revenue, expected gains on appreciated homes cannot offset losers, and valuation adjustments cannot be reversed upward if prices rebound.
- **PROOF:** Opendoor's Form 10-K disclosures reflect property-by-property LCNRV accounting that forced $737M in non-offsettable, non-reversible inventory valuation adjustments in FY 2022. ([source](https://www.sec.gov/Archives/edgar/data/1801169/000180116923000024/open-20221231.htm))

### `ACCT-155` — trader_tax_mark_to_market (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER miss the prior-year unextended tax-return due date to file an IRC § 475(f) mark-to-market election if you trade high-turnover equities in an individual or pass-through prop account.
- **WHEN:** Structuring tax elections for an active proprietary trader or high-frequency trading entity outside a corporate broker-dealer.
- **WHY:** Without a timely § 475(f) election (due by the prior year's unextended April return deadline, or 75 days from inception for new entities), wash-sale disallowances (IRC § 1091) and the $3,000 capital loss limit create phantom taxable income; continuing to trade past the deadline bars retroactive 9100 relief under Knish.
- **PROOF:** IRS IRC § 475(f) and Tax Court rulings Vines v. Commissioner (126 T.C. 279, relief granted because trading stopped) vs. Knish v. Commissioner (T.C. Memo. 2006-268, § 301.9100-3 relief denied because post-deadline trading constituted prohibited hindsight). ([source](https://cases.justia.com/federal/appellate-courts/ca9/06-16820/0616820-2011-02-25.pdf?ts=1411055758))

### `ACCT-156` — cannabis_280e_cogs_cap (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER rely on IRC Section 263A uniform capitalization (UNICAP) rules to absorb cannabis dispensary rent, overhead, or retail labor into COGS under Section 280E.
- **WHEN:** When structuring tax accounting, unit economics, and store-level EBITDA models for state-legal cannabis dispensaries and resellers.
- **WHY:** Harborside held that IRC § 280E bars § 263A capitalization for Schedule I/II traffickers, confining retail dispensaries to narrow § 471 invoice-and-freight COGS while disallowing rent, SG&A, payroll, and interest—pushing effective tax rates above 70% and triggering positive federal cash taxes even on pre-tax GAAP net losses.
- **PROOF:** Patients Mutual Assistance Collective Corp. v. Commissioner (Harborside), 151 T.C. No. 11 (2018): U.S. Tax Court endorsed IRS CCA 201504011, reading IRC § 263A out of the code for § 280E taxpayers and limiting cannabis resellers to narrow pre-1986 IRC § 471 inventory cost rules. ([source](https://www.gmlaw.com/news/another-280e-defeat-for-the-cannabis-business-taxpayer/))

### `ACCT-159` — sportsbook_ggr_promo_tax_cliff (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER deploy national promotional bonus budgets uniformly into jurisdictions that tax Gross Gaming Revenue (GGR) without full promotional credit deductions.
- **WHEN:** When pricing sign-up bonuses, bonus bets, and VIP free-play offers for regulated mobile sportsbooks.
- **WHY:** When a jurisdiction taxes GGR at 51% without deducting promotional credits, every bonus bet won by a customer or hedged by a matched-betting arbitrageur incurs 51% state tax on the gross win with zero tax shield on the bonus cost, inverting unit contribution margins on low-hold straight bets.
- **PROOF:** New York State Comptroller Report (Sports Wagering in New York): New York enforces a 51% tax on mobile sports betting GGR with zero deduction permitted for promotional free bets or bonus credits. ([source](https://www.osc.ny.gov/files/reports/pdf/sports-wagering-in-new-york.pdf))

### `ACCT-163` — valuation_allowance_and_interest_tax_trap (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER model zero cash income tax during GAAP pre-tax losses in leveraged, high-interest GPU buildouts
- **WHEN:** When forecasting post-tax cash flows and liquidity runways for leveraged AI infrastructure companies
- **WHY:** Nondeductible warrant/preferred fair-value adjustments, statutory business interest deduction limitations (IRC § 163(j)), and full deferred tax asset valuation allowances prevent net operating losses from offsetting taxable income across jurisdictions, creating real cash tax leakage during GAAP loss years.
- **PROOF:** CoreWeave's 2025 Form 10-K shows $119M income tax expense in 2024 despite a $(744)M pre-tax loss (-16% effective tax rate) and $36M tax expense in 2023 on a $(558)M pre-tax loss, caused by nondeductible fair-value losses ($756M in 2024), business interest deduction caps, and a full valuation allowance on U.S. deferred tax assets. ([source](https://www.sec.gov/Archives/edgar/data/1769628/000176962826000104/crwv-20251231.htm))

### `ACCT-166` — personal_goodwill_tax_allocation (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER allocate veterinary sale proceeds to personal goodwill for capital-gains tax treatment if the seller signed a prior corporate non-compete
- **WHEN:** Structuring tax allocations in veterinary practice buyouts where sellers seek to bypass C-corp double taxation
- **WHY:** Sellers routinely try to reclassify practice value as personal goodwill to pay capital-gains rates and avoid corporate-level tax, but an existing employment contract or non-compete with the clinic entity legally vests that goodwill in the corporation, causing the IRS to disallow personal goodwill and impose double taxation.
- **PROOF:** In Martin Ice Cream Co. v. Commissioner, 110 T.C. 189 (1998) and Norwalk, the Tax Court held personal goodwill belongs to the shareholder only when no prior employment agreement or non-compete transferred client relationships and intangible reputation to the corporation before the sale. ([source](https://www.thetaxadviser.com/issues/2015/apr/tax-clinic-07-apr-2015/))

### `ACCT-167` — contingency_case_cost_tax (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT deduct advanced client litigation expenses under IRC § 162 on a contingency firm's tax return when operating under a standard net-fee retainer.
- **WHEN:** Modeling working capital, cash taxes, and retainer agreements for contingency-fee law firms
- **WHY:** The IRS treats reimbursable case advances as balance-sheet client loans rather than current expenses, forcing firms to pay ordinary income tax on cash spent on experts and discovery while waiting years for a case loss under IRC § 166 or settlement reimbursement.
- **PROOF:** Under IRS Rev. Rul. 75-120 and Canelo v. Commissioner, net-fee client cost advances are non-deductible loans deductible only as bad debt under IRC § 166 when lost; Boccardo v. Commissioner, 56 F.3d 1016 (9th Cir. 1995), permitted IRC § 162 deductions only for gross-fee contracts with no client repayment obligation, which the IRS rejects outside the Ninth Circuit. ([source](https://www.woodllp.com/Publications/Articles/pdf/Lawyers_Who_Deduct.pdf))

### `ACCT-168` — tax_credit_promoter_liability (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT assume Ridgely v. Lew shields a contingency-fee ERC or specialty credit boutique from federal promoter classification and fee-crippling penalties.
- **WHEN:** Structuring pricing, revenue mix, or client onboarding for an ERC or specialty employment-tax credit boutique.
- **WHY:** Crossing the 20% contingent-fee or 50% gross-receipts promoter threshold shifts the business out of ordinary preparer defenses into strict promoter liability, exposing both the firm to 50% gross-income penalties and clients to 20% employment-tax penalties that trigger immediate fee-refund and malpractice demands.
- **PROOF:** Statutory COVID-ERTC promoter rules classify firms deriving >20% of gross receipts from ERC work with contingent fees (or >50% overall, or >20% exceeding $500,000), triggering $1,000 per-failure due-diligence fines, IRC § 6700 penalties (50% of gross income derived), and IRC § 6676's 20% excessive-claim penalty expanded to employment taxes (Form 941-X). ([source](https://kpmg.com/kpmg-us/content/dam/kpmg/pdf/2025/emp-retention-credit-rules.pdf))

### `ACCT-170` — rd_tax_credit_eligibility (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT claim IRC § 41 R&D tax credits on fixed-price client engineering or software contracts without proving success-contingent payment and retained IP rights.
- **WHEN:** Scoping and underwriting R&D tax credit studies for B2B engineering, architecture, or custom software development clients.
- **WHY:** Standard fixed-price SOWs look 'at-risk' to non-tax operators, but unless compensation literally fails if the research fails and the contractor retains substantial IP rights under Treas. Reg. § 1.41-4A(d), 100% of the claimed credit collapses on audit.
- **PROOF:** In Meyer, Borgman & Johnson, Inc. v. Commissioner (8th Cir. 2024, ~$190,000 disallowed) and Tangel v. Commissioner (T.C. Memo. 2021-1), courts held that fixed-price contracts requiring professional performance—rather than payment contingent on research success—or broad IP/NDA clauses trigger the § 41(d)(4)(H) funded-research exclusion. ([source](https://law.justia.com/cases/federal/appellate-courts/ca8/23-1523/23-1523-2024-05-06.html))

### `ACCT-172` — section_174_compliance (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT pitch standalone IRC § 41 R&D credit studies without modeling IRC § 174 capitalization and mandatory accounting method changes.
- **WHEN:** Selling or amending R&D tax credits for software or R&D-heavy SMBs with low cash reserves or foreign contractors.
- **WHY:** Identifying additional QREs without coordinating § 174 amortization forces clients to defer deductions over 5 to 15 years, creating phantom taxable income whose near-term tax bill can exceed the credit and trigger client lawsuits.
- **PROOF:** Starting in 2022 under TCJA IRC § 174 rules, companies had to capitalize and amortize domestic R&D expenses over 5 years (and 15 years for foreign R&D) and execute complex accounting method changes, turning uncoordinated § 41 R&D credit claims into immediate cash-flow crunches. ([source](https://www.eisneramper.com/insights/technology/section-174a-rd-expensing-deduction-strategy-0426/))

### `ACCT-173` — auditor_independence_contracts (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT include client indemnification or hold-harmless clauses covering the auditor's own negligence in an SEC audit engagement letter.
- **WHEN:** Drafting or reusing commercial advisory engagement-letter templates for SEC-registered or attest audit engagements.
- **WHY:** Standard B2B limitation-of-liability and indemnity boilerplate protects advisory margins, but in an audit engagement it creates a prohibited mutuality of interest that invalidates the firm's independence and voids the issued audit report.
- **PROOF:** Under SEC Rule 2-01 of Regulation S-X and Codification Section 602.02.f.i ('Indemnification by Client'), an engagement letter releasing or indemnifying the auditor for its own negligent acts destroys independence, unlike clauses limited solely to knowing misrepresentations by management. ([source](https://www.sec.gov/files/litigation/admin/2016/34-77447.pdf))

### `ACCT-174` — auditor_independence_ar (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT issue an audit or attest report while carrying significant prior-year unpaid client fees older than one year.
- **WHEN:** Issuing current-year attest opinions for cash-constrained clients with aged accounts receivable balances.
- **WHY:** Partners routinely carry slow-paying audit clients to preserve the relationship, unaware that >1-year-old receivables legally convert into a prohibited financial stake in the client's solvency and disqualify the audit opinion.
- **PROOF:** Under AICPA Code of Professional Conduct ET sec. 1.230.010, independence threats are unacceptable if significant unpaid fees at the current attest report's issue date relate to services provided more than one year prior; SEC rules similarly bar significant unpaid prior-period fees on issuer audits. ([source](https://pub.aicpa.org/codeofconduct/ethicsresources/et-cod.pdf))

### `ACCT-177` — private_equity_aps_governance (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT assume a PE-backed Alternative Practice Structure MSO firewall insulates the attest entity from SEC or PCAOB independence rules.
- **WHEN:** Structuring private-equity roll-ups or MSO/ASA splits of CPA firms that retain public or regulated attest practices.
- **WHY:** Founders treat the MSO/attest legal split as a complete regulatory wall, only to discover that the PE fund's unrelated portfolio investments and MSO-leased labor can poison attest independence across the entire firm.
- **PROOF:** Under SEC Rule 2-01, AICPA PEEC guidance, and NASBA/state board reviews, shared branding, IT systems, leased staff under an Administrative Services Agreement (ASA), and commercial links between a PE sponsor's portfolio companies and the attest firm still trigger disqualifying independence impairments. ([source](https://www.icpas.org/resources/publications/insight-magazine/article-search/detail/summer-2025/the-ethics-of-alternative-practice-structures-in-the-accounting-profession))

### `ACCT-179` — fractional_cfo_payroll_liability (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT accept bank check-signing, EFT release, or AP creditor-prioritization authority as a fractional CFO for distressed startups.
- **WHEN:** Scoping bank-access, treasury-approval, and cash-management duties in fractional CFO or outsourced controller engagements.
- **WHY:** Fractional CFOs take payment-approval seats to be 'hands-on,' unknowingly crossing into § 6672 responsible-person status where paying even essential suppliers or net wages ahead of IRS payroll deposits creates non-dischargeable personal tax liability.
- **PROOF:** Under IRC § 6672 (Trust Fund Recovery Penalty), federal courts apply a 'totality of the circumstances' control test regardless of 'fractional' or contractor titles; directing cash to vendors over withheld payroll taxes with knowledge satisfies 'willfulness' without evil intent, imposing 100% personal liability. ([source](https://tax.thomsonreuters.com/news/cfo-was-liable-for-the-trust-fund-recovery-penalty/))

### `ACCT-181` — preneed_cashflow_j_curve (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER scale commission-heavy preneed installment sales without funding the multi-decade cash-flow J-curve created by state trust-deposit mandates and ASC 606 deferral.
- **WHEN:** Structuring preneed cemetery/funeral sales compensation, working capital, and growth targets.
- **WHY:** State statutes lock 80% to 100% of customer cash inside third-party trusts until death or physical delivery decades later, and ASC 606 defers revenue recognition until performance, while 100% of sales commissions and overhead are paid in cash upfront—starving operating liquidity even as deferred revenue backlog grows past $1B.
- **PROOF:** StoneMor Inc. 2021 Form 10-K ($1,056.3M deferred revenue backlog trapped until delivery while state laws force 80%-100% trust deposits) and SEC Administrative Proceeding 34-87732 (restatements misstating LP capital by >$10M and understating revenue by ~$30M). ([source](https://www.sec.gov/Archives/edgar/data/1753886/000095017022005236/ston-20211231.htm))

### `ACCT-182` — landfill_expansion_airspace_cliff (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER take per-ton landfill depletion and ARO accrual rates at face value without isolating unpermitted 'probable expansion' airspace assumptions.
- **WHEN:** Auditing landfill unit economics, depreciation/depletion margins, or municipal permitting risk.
- **WHY:** Operators amortize capital and closure/post-closure costs per ton over both permitted and unpermitted 'probable expansion' airspace. If state or local authorities deny an expansion permit, remaining tons collapse abruptly—spiking per-ton depletion and ARO catch-up charges and pulling closure forward by decades.
- **PROOF:** Waste Management 2025 Form 10-K (p. 58: per-ton depletion and closure/post-closure rates divide basis by 'remaining permitted and expansion airspace'; $898M depletion on 129M tons = $6.96/ton in 2025) and Republic Services 2015 Form 10-K (5B cubic yards of permitted and probable expansion capacity subject to expansion permits). ([source](https://www.sec.gov/Archives/edgar/data/823768/000110465926012049/wm-20251231x10k.htm))

### `ACCT-192` — lifo_inventory_taxation (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT draw down year-end vehicle inventory counts at a LIFO-elected dealership without budgeting for the IRC § 472 LIFO-layer liquidation tax recapture bill.
- **WHEN:** When managing year-end stock levels or allocation shortfalls for an auto dealership reporting inventory on LIFO.
- **WHY:** LIFO defers income tax by matching high current vehicle replacement costs against sales while leaving decades-old low-cost layers on the balance sheet. When supply shocks or intentional de-stocking drop year-end unit counts below historical baselines, those low-cost layers liquidate, triggering a massive phantom ordinary-income tax bill with no cash relief.
- **PROOF:** IRC § 472 dealer LIFO accounting & Supply Chain Disruptions Relief Act (IRC § 473 relief effort): pandemic-era microchip and production shortages emptied dealership lots, liquidating historical LIFO layers and converting decades of deferred LIFO reserves into immediate taxable ordinary income. ([source](https://www.barnesdennig.com/lifo-relief-dealerships/))

### `ACCT-193` — cash_reporting_aml (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER treat cashier's checks, money orders, or bank drafts of $10,000 or less as exempt from IRS Form 8300 reporting on a motor vehicle sale.
- **WHEN:** When receiving split down payments, cash, cashier's checks, or money orders at a retail vehicle finance desk.
- **WHY:** General businesses ignore cashier's checks under $10,000 because issuing banks file CTRs above $10,000. Because car sales are statutory "designated reporting transactions" under 26 U.S.C. § 6050I, multiple <=$10,000 cashier's checks or cash combinations aggregating >$10,000 trigger mandatory 15-day Form 8300 filings and criminal anti-structuring exposure.
- **PROOF:** 26 U.S.C. § 6050I / IRS Form 8300: auto sales are classified as "designated reporting transactions," expanding "cash" to include cashier's checks, bank drafts, and money orders of <=$10,000 and requiring Form 8300 filing within 15 days plus written customer notice by Jan 31. ([source](https://www.irs.gov/businesses/small-businesses-self-employed/report-of-cash-payments-over-10000-received-in-a-trade-or-business-motor-vehicle-dealership-qas))

### `ACCT-196` — merchant_model_tax_interchange_drag (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT shift an OTA from agency commission to merchant-of-record payments without pricing interchange, fraud chargebacks, and municipal occupancy-tax 'pay-to-play' litigation reserves
- **WHEN:** Transitioning accommodation or tour distribution from 'Hotel Collect' (agency) to 'Merchant of Record' checkout flows
- **WHY:** Acting as merchant of record exposes the platform's full retail markup to local occupancy/excise tax audits and 'pay-to-play' procedural rules that force full cash prepayment of tax, interest, and penalties just to access judicial review—simultaneously draining cash while card interchange and chargebacks eat into net take rate.
- **PROOF:** Booking Holdings' 2024 10-K notes that shifting toward merchant revenues ($14.142B vs $8.524B agency) increases variable payment-processing and credit-loss expenses that compress operating margins; Expedia's 2022 10-K warns that municipalities (e.g., City of Los Angeles) impose 'pay-to-play' prepayment of disputed hotel occupancy taxes before permitting court challenges. ([source](https://s202.q4cdn.com/757635260/files/doc_financials/2022/ar/EXPE2022-Annual-Report-FINAL.pdf))

### `ACCT-199` — section_174_nre_tax_trap (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT expense bespoke CAM toolpath engineering, prototype fixture design, or process-development NRE as immediate COGS without screening for IRC Section 174 capitalization.
- **WHEN:** When a custom fabrication shop incurs heavy upfront engineering, CAM programming, and experimental fixture NRE on novel customer parts.
- **WHY:** Under TCJA-amended IRC Section 174, Specified Research and Experimental (SRE) labor and CAM/process-development costs must be capitalized and amortized over 5 years domestically rather than deducted in-year, creating phantom taxable income and cash tax bills even when NRE margins are zero or negative.
- **PROOF:** TCJA-amended IRC Section 174 requiring 5-year domestic capitalization and amortization of Specified Research and Experimental (SRE) engineering, tooling-development, and software/CAM programming expenditures. ([source](https://www.cbh.com/insights/articles/irc-section-174-news-accounting-guidance-for-tax-year-2024/))

### `ACCT-201` — ma_personal_goodwill_tax (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT sign a blanket IP/employment assignment transferring personal audience goodwill into a C-Corp—nor assert personal goodwill in an asset sale without an independent valuation.
- **WHEN:** Structuring an M&A asset sale of a creator-led C-Corp or S-Corp with built-in gains exposure
- **WHY:** Under Martin Ice Cream Co. v. Commissioner (110 T.C. 189), personal goodwill avoids 40%-50% corporate-plus-shareholder double taxation only if never assigned to the entity via employment/IP agreements; conversely, arbitrary APA allocations trigger IRS recharacterization as ordinary non-compete income.
- **PROOF:** Martin Ice Cream Co. v. Commissioner (110 T.C. 189) allows single-layer capital gains on personal goodwill only absent corporate employment/IP assignments, saving 40%-50% C-Corp asset-sale double taxation when backed by independent valuation. ([source](https://bluecloudcpa.com/guides/small-business-tax-planning-personal-goodwill-business-sale-strategy))

### `ACCT-202` — deferred_revenue_tax_mismatch (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT sell multi-year or 'lifetime' upfront coaching and community bundles assuming income taxes defer pro-rata across the contract life like GAAP ASC 606 revenue.
- **WHEN:** Collecting 2-year, 3-year, or lifetime upfront cash packages on accrual accounting to fund CAC or commissions
- **WHY:** While ASC 606 spreads deferred revenue over all service years, IRC § 451(c) caps tax deferral at the immediately following tax year—accelerating 100% of remaining Year 2+ cash into Year 2 taxable income and creating a phantom tax bill after cash was spent.
- **PROOF:** ASC 606 vs. IRC § 451(c)(1)(B) and Treas. Reg. § 1.451-8 allow at most a 1-year tax deferral of advance payments, accelerating all remaining Year 2+ unearned cash from multi-year memberships into Year 2 taxable income. ([source](https://www.thetaxadviser.com/issues/2022/jul/sec-451-regulations-reduce-revenue-acceleration/))

### `ACCT-207` — incentive_design_governance_blindness (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER treat rising waves of frontline employee terminations for policy gaming as proof that compliance controls work while keeping aggressive quotas intact.
- **WHEN:** Boards or executives review elevated disciplinary termination metrics alongside aggressive centralized sales-quota compliance.
- **WHY:** High firing counts trick leadership into believing ethics enforcement is functioning, when sustained mass misconduct among thousands of ordinary employees is actually a diagnostic proof that the central quota cannot be met honestly.
- **PROOF:** Wells Fargo's April 2017 Independent Directors' Report and OCC filings showed leadership fired thousands of branch staff for opening unauthorized accounts under extreme retail quotas, yet CEO John Stumpf and Carrie Tolstedt dismissed them as 'bad apples' before facing $185M in Sept 2016 penalties, $180M+ in clawbacks, and a 2018 asset cap. ([source](https://www.occ.gov/static/enforcement-actions/ean20-001.pdf))

### `ACCT-215` — corporate_tax_residency_cmc (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER instruct offshore subsidiary boards to execute uncommercial parent-financed transactions without documented independent commercial evaluation in the subsidiary's own interest.
- **WHEN:** When a UK or onshore parent company forms Jersey or offshore SPVs with local directors to execute group tax or asset-restructuring steps.
- **WHY:** Even when local offshore directors physically meet in the offshore jurisdiction and sign formal resolutions, agreeing to carry out uncommercial transactions on the parent's say-so proves they abdicated decision-making authority, shifting Central Management and Control—and corporate tax residency—to the parent's country.
- **PROOF:** HMRC v Development Securities plc & Ors [2020] EWCA Civ 1705 (Court of Appeal, 2020): Reinstated the FTT ruling that Jersey-incorporated SPVs designed for a PwC-devised tax plan were UK tax resident because the Jersey directors followed UK parent instructions to enter uncommercial transactions without independent judgment. ([source](https://www.rpclegal.com/thinking/tax-take/development-securities-court-of-appeal-considers-company-tax-residence/))

### `ACCT-218` — permanent_establishment_fixed_place (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER assume a 3-day event, pop-up operation, or partner-owned facility cannot create a Fixed Place Permanent Establishment when contracts grant operational control.
- **WHEN:** When an international rights holder, event operator, or contractor operates intensively inside a local partner's physical premises for recurring short windows.
- **WHY:** Ownership or a multi-year lease is unnecessary for a Fixed Place PE; if commercial agreements place a partner's premises "at the disposal" of the foreign company for intense, recurring revenue-generating activity, even a 3-day annual window establishes a taxable PE and mandatory withholding tax (TDS) liability.
- **PROOF:** Formula One World Championship Ltd. v. Commissioner of Income Tax-3 (Supreme Court of India, Civil Appeal Nos. 3849-3851 of 2017, April 24, 2017): Held UK-based FOWC had an Indian Fixed Place PE at the partner-owned Buddh International Circuit during 3-day Grand Prix races in 2011–2013 under Article 5 of the India-UK DTAA, triggering Section 195 TDS withholding. ([source](https://tpcases.com/india-vs-formula-one-world-championship-ltd-april-2017-indias-supreme-court/))

### `ACCT-220` — us_international_information_returns (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER assume a tax-free foreign family gift or reliance on a CPA's verbal assurance prevents a 25% IRS Form 3520 penalty upon delinquent disclosure.
- **WHEN:** When a U.S. person receives a large gift or inheritance from a non-U.S. relative and submits a late Form 3520 under delinquent filing procedures.
- **WHY:** The IRS systematically auto-assesses up to 25% penalties under IRC § 6039F on late Form 3520s even when the underlying gift owes zero income tax and the taxpayer relied on an accountant; administrative IRS Appeals often grants only partial abatement, forcing taxpayers to pay upfront and litigate in District Court to establish Boyle reasonable cause.
- **PROOF:** Wrzesinski v. United States (E.D. Pa.): After receiving lottery-winning gifts from his mother in Poland and relying on an accountant who confirmed zero income tax but missed Form 3520, the taxpayer filed under DIIRSP and was hit with >$207,000 in 25% penalties; only after paying and suing in federal District Court did the DOJ Tax Division concede and refund. ([source](https://patellawoffices.com/blog/foreign-gift-received-form-3520-penalties-eliminated-in-new-court-case/))

### `ACCT-222` — us_statute_of_limitations (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER assume a 3-year IRS audit statute of limitations protects your domestic U.S. income if a single Form 8621 (PFIC) or Form 5471 was omitted.
- **WHEN:** When a U.S. taxpayer holds an undisclosed foreign fund or foreign corporation—even one generating zero distributions or tax.
- **WHY:** Under IRC § 6501(c)(8), the normal 3-year assessment period never starts running until 3 years AFTER the missing Form 8621 (§ 1298(f)) or Form 5471 (§ 6038) is finally filed; worse, absent proven reasonable cause, the entire Form 1040 stays open indefinitely, letting the IRS audit unrelated domestic deductions decades later.
- **PROOF:** IRC § 6501(c)(8) Statutory Freeze (Andrew Mitchel / Withum analysis): Omitting Form 8621 under § 1298(f) or Form 5471 under § 6038 suspends the 3-year § 6501(a) audit statute indefinitely for the entire tax return (not merely the foreign item unless reasonable cause is shown) until 3 years after filing. ([source](https://www.andrewmitchel.com/blog/2014_02_statute-of-limitations-for-foreign-related-items))

### `ACCT-227` — vie_consolidation_and_revenue_recognition (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER accept "intercompany elimination under VIE consolidation" as proof against channel stuffing when the captive entity was previously undisclosed
- **WHEN:** WHEN an issuer secretly buys a $0-strike option on a captive distributor (~7% of revenue) and cites ASC 280's 10% rule to omit M&A footnote disclosure
- **WHY:** Conflating ASC 280 segment-customer thresholds with FASB M&A materiality obscures captive pharmacy networks that manipulate payer reimbursement and inventory relief; once exposed, abruptly cutting off the captive channel strands ~5% of inventory and forces write-offs.
- **PROOF:** Valeant Pharmaceuticals / Philidor (2015): Valeant concealed Philidor (7% of sales, ~5% of inventory) and R&O until Oct 2015, paying $100 for a $0-exercise purchase option while Controller Tanya Carro cited ASC 280's 10% customer threshold ($111M revenue) to omit footnote disclosure; Valeant severed ties and shut Philidor within days after fake-email revelations. ([source](https://francinemckenna.com/2015/11/02/the-case-of-valeant-not-over-by-a-long-shot/))

### `ACCT-229` — hidden_leverage_and_working_capital (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER take reported net debt at face value when an issuer uses delisted supply-chain finance notes or classifies acquisitions as operating leases
- **WHEN:** WHEN an emerging-market operator posts outlier margins above local listed peers alongside delisted reverse-factoring notes and unexplained capex inflation
- **WHY:** Supply-chain reverse factoring converts trade payables into hidden financial debt outside reported leverage covenants, while misclassifying finance leases and overpaying related parties for capex disguises true debt load until credit lines collapse.
- **PROOF:** NMC Health plc (2019): Muddy Waters exposed reverse-factoring facilities via Credit Suisse and Channel Finance (delisted Nov 2019) omitted from debt, ~$320M of understated FY18 Aspen Healthcare finance leases, and anomalous capex ($107.4M Royal Women's Hospital, $36.4M for 70% of Premier Care) alongside margins far exceeding UAE peers Mediclinic and Aster DM. ([source](https://muddywatersresearch.com/research/nmc/mw-is-short-nmc/))

### `ACCT-230` — consolidation_and_leverage_manipulation (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT rely on consolidated net-debt-to-EBITDA ratios when an issuer fully consolidates operating entities in which it owns 0% equity
- **WHEN:** WHEN both a public company and a controlling family holding vehicle simultaneously consolidate the exact same subsidiaries on their balance sheets
- **WHY:** Double-consolidating 0%-owned affiliates lets the listed company capture ~40% of earnings via Non-Controlling Interests to suppress headline leverage (6x vs. 10x–13x), while undisclosed loans and advances to a 27x-levered family vehicle hide debt-service fragility.
- **PROOF:** Grifols SA (2024): Gotham City Research showed both Grifols (0% equity) and family vehicle Scranton Enterprises (8.4% Grifols holder, 27x leverage) fully consolidated Haema and BPC Plasma—accounting for ~40% of Grifols' NCI earnings and >100% of Scranton's—while omitting a $95M 2018 loan and €59M 2021 advance, masking 10x–13x true leverage (shares fell >50% / >€4.5B). ([source](https://www.gothamcityresearch.com/post/grifols-sa-scranton-and-the-undisclosed-debts))

### `ACCT-232` — irc_280e_deduction_disallowance (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER assume IRC §280E only disallows §162 SG&A expenses while preserving §164 state tax, §167 depreciation, or §199A QBI deductions for cannabis operators.
- **WHEN:** When preparing federal income tax returns or modeling cash flow for any state-legal Schedule I or II controlled-substance business.
- **WHY:** IRC §280E sits in Part IX of Subchapter B and overrides all Part VI deductions under §161, disallowing §162 operating costs, §164 state/local taxes, §165 losses, §167 depreciation, and §199A deductions—taxing gross profit and pushing effective tax rates to 70% or higher even on net-unprofitable operators, with no Eighth Amendment defense.
- **PROOF:** In Northern California Small Business Assistants Inc. v. Commissioner, 153 T.C. No. 4 (Oct. 23, 2019), the U.S. Tax Court upheld a $1,264,212 tax deficiency and $252,842 IRC §6662(a) penalty against a state-legal California medical marijuana dispensary after disallowing $1.5M in deductions, ruling §280E bars §164 and §167 deductions as well as §162 and is not an Eighth Amendment Excessive Fine. ([source](https://www.journalofaccountancy.com/issues/2020/feb/irs-ec-280e-fine-marijuana-business/))

### `ACCT-233` — irc_280e_cogs_capitalization (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER capitalize retail rent, budtender payroll, or store overhead into Cost of Goods Sold under IRC §263A UNICAP rules for a cannabis dispensary.
- **WHEN:** When designing inventory cost-accounting policies or attempting to shift dispensary SG&A overhead into COGS under IRC §280E.
- **WHY:** Although COGS is excluded from gross receipts rather than barred as a deduction, the Tax Court restricts controlled-substance taxpayers to pre-UNICAP IRC §471 inventory rules (Treas. Reg. §1.471-3); retail resellers can include only inventory purchase price and freight, whereas only producers may capitalize indirect production costs under §471.
- **PROOF:** In Patients Mutual Assistance Collective Corp. v. Commissioner (Harborside), 151 T.C. 11, aff'd 9th Cir. (Apr. 22, 2021), and Northern California SBA, 153 T.C. No. 4 (2019), the Tax Court and Ninth Circuit rejected §263A UNICAP capitalization for retail cannabis dispensaries, limiting resellers to strict §471 purchase price and freight costs. ([source](https://www.eisneramper.com/insights/manufacturing-distribution/cannabis-industry-deductions-denied-0120/))

### `ACCT-234` — irc_409a_discounted_options (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER treat discounted nonstatutory stock options as exempt from IRC §409A under pre-2004 Supreme Court exercise-date doctrine or the 2.5-month short-term deferral rule.
- **WHEN:** When granting, ratifying, or exercising nonstatutory stock options whose exercise price is below grant-date fair market value.
- **WHY:** An option priced below grant-date FMV loses the §409A exclusion and becomes nonqualified deferred compensation; a multi-year exercise window violates §409A's fixed-payment-date rules, and Notice 2005-1/Treas. Reg. §1.409A-1(b)(4) disqualifies the short-term deferral exception upon vesting—triggering immediate ordinary income tax, a 20% federal surtax, and premium interest before exercise.
- **PROOF:** In Sutardja v. United States, No. 11-724T (Fed. Cl. Feb. 27, 2013), Marvell Technology Group co-founders Sehat Sutardja and Weili Dai faced a $5,282,125 dispute (including $3,172,832 in 20% §409A(a)(1)(B)(i)(II) tax, $304,456 in §409A(a)(1)(B)(i)(I) tax, and $704,883.49 interest) after the court rejected LoBue/Smith and 30-day post-termination short-term deferral arguments on options ratified Jan. 16, 2004 at $43.64 pre-split FMV vs $36.50 strike. ([source](https://ecf.cofc.uscourts.gov/cofc/opinions/WHEELER.SUTARDJA022713.pdf))

### `ACCT-235` — irc_6672_unencumbered_funds (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER pay vendors, rent, or other creditors with unencumbered corporate cash after learning of prior unpaid federal payroll withholding taxes.
- **WHEN:** When a founder, officer, or financial controller with disbursement authority discovers past-due Form 941 trust-fund payroll taxes.
- **WHY:** Even if a responsible person was unaware when the payroll tax default occurred, IRC §6672 imposes an affirmative duty upon discovery to apply all existing and after-acquired unencumbered funds (cash not legally subordinated to a superior secured creditor under Honey, 963 F.2d 1083) to the IRS ahead of all other creditors or face 100% personal liability.
- **PROOF:** Per U.S. Bankruptcy Court SBSE Associate Area Counsel guidance (Nov. 29, 2008) citing Slodov v. United States, 436 U.S. 238 (1978), Garsky v. United States, 600 F.2d 86 (7th Cir. 1979), and United States v. Kim, 111 F.3d 1351 (7th Cir. 1997), responsible persons who fail to divert existing and subsequently acquired unencumbered funds after notice of delinquency incur 100% personal §6672 liability. ([source](https://www.wieb.uscourts.gov/sites/default/files/chambers/svk/LouJones/lj12.9.08outline.pdf))

### `ACCT-236` — irc_6672_third_party_piercing (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER let external lenders, sureties, outside accounting firms, or bookkeepers direct which corporate creditors are paid while payroll withholding taxes remain unpaid.
- **WHEN:** When a distressed company delegates check-signing, cash-sweep, or creditor-prioritization authority to an outside lender, accounting firm, or bookkeeper.
- **WHY:** IRC §6672 'responsible person' status turns on functional control over disbursement priority rather than officer title or stock ownership; third parties outside the corporation who dictate paying vendors over the IRS pierce all corporate boundaries and become 100% jointly and severally liable for unpaid employee withholding.
- **PROOF:** Per U.S. Bankruptcy Court SBSE Associate Area Counsel outline (2008), §6672 TFRP liability has been sustained against outside lenders (Adams v. United States, 504 F.2d 73 (7th Cir. 1974)), accounting firms (Quattrone Accountants, Inc. v. IRS, 895 F.2d 921 (3d Cir. 1990)), sureties (McCarty v. United States, 437 F.2d 961 (Ct. Cl. 1971)), and bookkeepers controlling disbursement priority (Bax v. United States, 92-2 U.S.T.C. ¶ 50,354). ([source](https://www.wieb.uscourts.gov/sites/default/files/chambers/svk/LouJones/lj12.9.08outline.pdf))

### `ACCT-224` — tax_reconciliation_forensics (`DIAMOND-S3` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** NEVER accept reported high-margin product-mix shifts without reconciling effective VAT rates across differential tax brackets
- **WHEN:** WHEN a multi-category retailer reports a surging mix of higher-taxed packaged goods while its aggregate reported VAT rate stays flat
- **WHY:** When freshly brewed drinks carry a 6% VAT rate and packaged goods carry 13%, inflating non-core mix from 7% to 23% mechanically forces the blended VAT rate up to 7.6%; a stagnant 6.5% effective VAT rate mathematically exposes either fabricated revenue or tax evasion.
- **PROOF:** Luckin Coffee (2020): 25,843 customer receipts across 2,213 stores proved "other products" (13% PRC VAT) were only 6.2% of items vs. 22%–23% reported (~400% inflation) and ASP was RMB 9.97 vs. RMB 11.2 reported; Luckin's reported 6.5% VAT rate reconciled to ~7% mix rather than the 7.6% implied by filings. ([source](https://cdn.gmtresearch.com/public-ckfinder/Short-sellers/Unknown%20author/Luckin%20Coffee_Anonymous.pdf))

### `ACCT-139` — job_borrow_overbilling_illusion (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:monte_carlo_quant`)
- **DON'T:** NEVER spend overbilled Schedule-of-Values cash on corporate overhead or other jobs without verifying remaining contract billings exceed remaining cost to complete
- **WHEN:** Managing multiple active fixed-price construction jobs using front-loaded progress billing schedules under ASC 606
- **WHY:** Overbilling creates positive bank cash that is actually an unearned contract liability; unlike profits earned over time, ASC 606 forces 100% of an expected job loss to be booked immediately, exposing negative unbilled cash flow and forcing the contractor to pay out-of-pocket just to finish work already billed.
- **PROOF:** Construction CPA WIP audits warn that when 'job borrow' (Billings in Excess of Costs spent elsewhere) collides with ASC 606 immediate 100% recognition of projected loss contracts, remaining billable cash falls below remaining costs to complete and triggers surety bond freezes. ([source](https://wm-cpa.com/accounting-insight/job-borrow-how-to-identify-and-avoid-a-serious-cash-flow-issue/))

### `ACCT-195` — booking_to_departure_fx_mismatch (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:monte_carlo_quant`)
- **DON'T:** NEVER hedge booking-to-departure FX exposure solely on forecasted annual merchant revenue while ignoring daily-fluctuating net foreign-denominated payable and deposit balances
- **WHEN:** Managing multi-currency merchant-of-record OTAs or tour operators collecting traveler payments in one currency weeks or months before paying hotel/airline suppliers in another
- **WHY:** Booking-to-stay settlement lags create volatile, path-dependent balance-sheet remeasurement exposure across deferred merchant bookings and merchant accounts payable. Static or revenue-only forward hedges mismatch daily shifts in currency mix and cancellation timing, locking in unexpected P&L FX losses when rates swing.
- **PROOF:** Expedia Group's FY2022 10-K discloses $40M in net foreign exchange rate losses in 2022 (and $48M in 2021) despite holding $2.8B notional in FX forwards, because the net asset/liability composition of foreign-denominated cash, AR, deferred merchant bookings, and merchant AP fluctuates daily. ([source](https://s202.q4cdn.com/757635260/files/doc_financials/2022/ar/EXPE2022-Annual-Report-FINAL.pdf))

### `ACCT-041` — securitization_lease_model_validation (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT rely on unverified custom financial models to project income and expense across multi-year auto lease securitization transactions without independent model-logic verification.
- **WHEN:** When booking periodic income and expense from structured auto lease securitization pools over multi-year reporting periods.
- **WHY:** Accounting errors embedded in a predictive securitization cash-flow model compound silently across every reporting period the pools remain active, distorting cumulative earnings over multiple years and forcing a retroactive multi-year restatement of operating results once discovered.
- **PROOF:** Merzin v. Provident Financial Group, Inc., 311 F. Supp. 2d 674 (S.D. Ohio 2004) (March 5, 2003 restatement of 1997 through 2002 operating results caused by accounting errors in a financial model created to predict income and expense on nine auto lease securitization transactions). ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `ACCT-042` — lease_classification_income_timing_restatement (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER dismiss an improper lease classification on securitized auto leases as inconsequential merely because it shifts income timing rather than reducing total lifetime income.
- **WHEN:** When reviewing lease classification on securitized auto lease portfolios across multi-year financial reporting windows.
- **WHY:** Even when misclassifying leases only shifts the timing of income recognition without lowering total lifetime income, rectifying the classification retroactively eliminates tens of millions of dollars of previously reported earnings across prior periods, triggering material restatements and securities fraud claims.
- **PROOF:** Merzin v. Provident Financial Group, Inc., 311 F. Supp. 2d 674 (S.D. Ohio 2004) (April 15, 2003 second restatement correcting auto lease classification reduced reported income by $44.4 million for the eight-year period from 1994 through 2002 despite management characterizing the error as a timing shift rather than an income reduction). ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `ACCT-044` — broker_dealer_interpartnership_audit (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER issue a clean audit opinion on a registered broker-dealer without auditing its interpartnership account with an affiliated unregistered investment vehicle.
- **WHEN:** When an audited registered broker-dealer maintains an interpartnership account or funds flow with a related unregistered investment vehicle and a commonly controlled investment advisor.
- **WHY:** Auditing only the regulated broker-dealer while leaving the interpartnership account with an unregistered affiliate unexamined allows multi-entity fraudsters to conceal a Ponzi scheme across entity boundaries for over a decade (1996–2009) behind an unqualified audit opinion, exposing the auditor to § 10(b) and aiding-and-abetting litigation even where the pleaded audit omissions are ultimately characterized as negligent 'shoddy' auditing rather than scienter-level recklessness.
- **PROOF:** Iowa Public Employees' Retirement System v. Deloitte & Touche LLP (S.D.N.Y. 2013-09-27, denying reconsideration of 919 F. Supp. 2d 321): Paul Greenwood and Stephen Walsh ran a multimillion-dollar Ponzi scheme (1996–2009) using registered broker-dealer WG Trading Company, LP (WGTC), registered investment advisor Westridge Capital Management, Inc. (WCM), and unregistered investment vehicle WG Trading Investors, L.P. (WGTI), while auditor Deloitte & Touche issued a clean opinion on WGTC without auditing the WGTC–WGTI interpartnership account. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `ACCT-046` — equity_investment_measurement (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER route unrealized gains or losses on equity securities into Other Comprehensive Income (OCI) instead of Net Income merely because the shares sit in a third-party trust account under a contractual sale lock-up.
- **WHEN:** Accounting for mark-to-market fair value changes on equity investments subject to transfer lock-ups or held in third-party escrow/trust accounts under ASU 2016-01 (ASC 321 / Subtopic 825-10).
- **WHY:** ASU 2016-01 eliminated available-for-sale OCI treatment for equity investments; contractual lock-ups and external trust custody do not exempt the investment from fair-value-through-net-income recognition, so booking unrealized swings to OCI misstates net income (loss) and forces an Item 4.02 restatement despite zero impact on cash or liquidity.
- **PROOF:** Black Ridge Oil & Gas, Inc. (CIK 0001490161, Form 8-K filed 2020-05-15) restated its FY2019 Form 10-K and Q3 2019 Form 10-Q under ASU 2016-01 (Subtopic 825-10) after auditor M&K CPAS, PLLC determined that unrealized gains/losses on Allied Esports Entertainment, Inc. shares held in a Continental Stock trust account under lock-up until August 2020 had to be recognized in net income rather than OCI. ([source](https://www.sec.gov/Archives/edgar/data/1490161/000168316820001630/brog_8k.htm))

### `ACCT-047` — cash_flow_statement_classification (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER net losses on the disposal of assets against capital expenditure cash outflows in Investing Activities instead of adding those non-cash losses back in Operating Activities on the Statement of Cash Flows.
- **WHEN:** Preparing the indirect-method Consolidated Statement of Cash Flows for a period containing fixed-asset disposals and capital expenditures.
- **WHY:** A loss on disposal is a non-cash charge embedded in net income, not an investing cash inflow or CapEx reduction; subtracting it from investing CapEx outflows simultaneously understates investing cash outflows and overstates operating cash outflows (or understates operating cash inflows), triggering an Item 4.02 restatement even with zero impact on ending cash or the income statement.
- **PROOF:** BRC Inc. (CIK 0001891101, Form 8-K filed 2024-03-06) declared non-reliance on its Q3 2023 Form 10-Q because reporting asset disposal losses as a reduction to capital expenditure cash outflows overstated cash used in operating activities and understated cash used in investing activities by $4.4 million for the nine months ended September 30, 2023. ([source](https://www.sec.gov/Archives/edgar/data/1891101/000114036124011734/ef20023446_8k.htm))

### `ACCT-048` — cash_flow_noncash_capex (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER apply unverified accrual-subtraction formulas for non-cash capital expenditures in the cash flow bridge without reconciling unpaid PP&E additions directly between Investing CapEx and Operating working capital.
- **WHEN:** Adjusting Consolidated Statement of Cash Flows operating and investing sections for capital expenditures accrued in accounts payable or accrued liabilities at period end.
- **WHY:** Miscalculating the change in unpaid capital expenditures fails to strip non-cash CapEx out of Investing Activities and misstates the Accounts Payable working-capital adjustment in Operating Activities by an equal and offsetting amount, distorting Operating Cash Flow and Free Cash Flow metrics while leaving total cash unchanged.
- **PROOF:** BRC Inc. (CIK 0001891101, Form 8-K filed 2024-03-06) restated its Q3 2023 Form 10-Q cash flow statement after discovering that an incorrect calculation method for the non-cash portion of capital expenditures overstated cash used in operating activities and understated cash used in investing activities by approximately $2.3 million. ([source](https://www.sec.gov/Archives/edgar/data/1891101/000114036124011734/ef20023446_8k.htm))

### `ACCT-054` — balance_sheet_and_cash_flow_classification (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER dismiss long-term-to-short-term debt and deferred-tax balance sheet reclassifications or investing cash-flow misclassifications as immaterial solely because debt covenants remain unbroken.
- **WHEN:** Assessing materiality of current-versus-noncurrent debt, deferred tax, and available-for-sale securities cash flow misclassifications across comparative 10-K periods.
- **WHY:** Working capital ratios, current liquidity metrics, and investing cash flow composition are primary decision inputs for investors independent of technical loan-covenant default thresholds; shifting $10.8M+ between long-term and short-term obligations distorts liquidity analysis and mandates restatement alongside material weakness disclosure.
- **PROOF:** Central Vermont Public Service Corp (CIK 0000018808, Form 8-K filed 2006-03-14) restated its 2004 balance sheet and 2003-2004 cash flow statements to reclassify $10.8 million of long-term debt to short-term, ~$3.0 million of deferred income taxes from long-term to short-term, and available-for-sale securities within investing cash flows, even after determining debt covenants were unaffected. ([source](https://www.sec.gov/Archives/edgar/data/18808/000001880806000036/fnl8k.htm))

### `ACCT-059` — convertible_debt_derivatives (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER omit fair-value measurement and separate classification for warrants and embedded derivative features on convertible debt on the assumption that non-cash adjustments leave cash and total assets untouched.
- **WHEN:** Accounting for convertible debt issuances that include attached warrants or embedded conversion/redemption features requiring bifurcation and fair-value measurement under ASC 815 / ASC 480.
- **WHY:** Failing to bifurcate and mark warrants and embedded derivatives to fair value misstates debt discount amortization, derivative liabilities, stockholders' equity, and non-operating fair-value gain/loss in the income statement; zero impact on cash or total assets does not prevent materiality or an Item 4.02 restatement alongside a material weakness in disclosure controls.
- **PROOF:** iCoreConnect Inc. (CIK 0001906133, Form 8-K filed 2025-05-30) declared Item 4.02 non-reliance on its September 30, 2024 Form 10-Q after audit discussions with Marcum LLP confirmed it had to restate to fair-value and classify warrant and embedded derivative features on its convertible debt, even though cash, cash equivalents, and total assets were unchanged. ([source](https://www.sec.gov/Archives/edgar/data/1906133/000147793225004246/icct_8k.htm))

### `ACCT-062` — spv_debt_omission (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER omit a subsidiary or special-purpose vehicle note obligation from consolidated liabilities when its governing agreement or amendment establishes a prior effective interest accrual date.
- **WHEN:** Consolidating SPVs or executing debt amendments where contractual interest accrual dates back to an earlier fiscal period.
- **WHY:** Effective interest commencement signals an existing substantive obligation in that prior period; omitting the SPV note understates consolidated debt and accrued interest expense across all intervening audited periods and invalidates registration statement financials under Item 4.02.
- **PROOF:** Allarity Therapeutics, Inc. (ALLR, CIK 0001860657, SEC Form 8-K filed 2022-04-18) concluded that a note accruing interest effective April 6, 2018 should have been recorded as a liability of OV-SPV2 in 2018, forcing restatement of its 2019 and 2020 audited financials in its Form S-1 and triggering an additional ICFR material weakness. ([source](https://www.sec.gov/Archives/edgar/data/1860657/000121390022020426/ea158533-8k_allarity.htm))

### `ACCT-064` — warrant_liability_materiality (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER treat equity-versus-liability misclassification of warrants measured at fair value as immaterial solely because cash, marketable securities, and cash runway are unaffected.
- **WHEN:** Evaluating materiality of misclassified equity-linked warrants that require mark-to-market liability remeasurement at each balance sheet date.
- **WHY:** Non-cash mark-to-market swings on liability-classified warrants directly distort total liabilities, shareholders' equity, and non-operating fair-value gain/loss on the income statement; zero impact on cash or liquidity runway does not prevent an Item 4.02 non-reliance determination across every affected 10-K and 10-Q.
- **PROOF:** Unity Biotechnology, Inc. (UBX, CIK 0001463361, SEC Form 8-K filed 2024-03-20) had to restate five periods (FY 2022 Form 10-K and Q3 2022, Q1 2023, Q2 2023, Q3 2023 Form 10-Qs) because August 2022 warrants were misclassified as equity rather than fair-value liabilities, even though cash balances and Q3 2025 cash runway were completely unchanged. ([source](https://www.sec.gov/Archives/edgar/data/1463361/000095017024034175/ubx-20240319.htm))

### `ACCT-066` — sec_filing_delisting_cascade (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER rely on a Form 12b-25 late-filing notice to protect exchange listing compliance when an open Item 4.02 accounting review prevents timely Form 10-Q filing.
- **WHEN:** Managing SEC periodic reporting deadlines while an Item 4.02 non-reliance review or restatement investigation remains unresolved at quarter-end.
- **WHY:** Form 12b-25 grants only a brief fixed extension (5 calendar days for a 10-Q), which forensic accounting reviews routinely exceed; missing the extended deadline automatically breaches exchange timely-filing covenants (e.g., Nasdaq Rule 4310(c)(14)) and forces delisting deficiency notices and extension hearings.
- **PROOF:** Ixia (CIK 0001120295, SEC Form 8-K filed 2006-11-13) disclosed that its ongoing Item 4.02(a) accounting review prevented filing its Q3 2006 Form 10-Q by November 9, 2006 or even within the Form 12b-25 grace window ending November 14, 2006, triggering anticipated Nasdaq Marketplace Rule 4310(c)(14) delisting proceedings. ([source](https://www.sec.gov/Archives/edgar/data/1120295/000095012406006799/v25163e8vk.htm))

### `ACCT-067` — billing_code_revenue_controls (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER transition medical or diagnostic billing to a new billing code without re-engineering and testing revenue recognition and liability accrual controls for the new billing mechanics.
- **WHEN:** Implementing new healthcare/diagnostic billing practices or transitioning assays to a new Proprietary Laboratory Analyses (PLA) code.
- **WHY:** A billing code change alters payer reimbursement rates, collection expectations, and refund/payback obligations; legacy revenue recognition controls lack the precision to capture revised variable consideration and payer liabilities, simultaneously inflating AR/revenue and suppressing other liabilities.
- **PROOF:** Exagen Inc. (XGN, CIK 0001274737, SEC Form 8-K filed 2022-11-14) overstated revenue by $1.4 million and accounts receivable by $0.9 million while understating other liabilities by $0.5 million in its June 30, 2022 Form 10-Q due to inadequate control precision during its transition to the PLA billing code for AVISE CTD. ([source](https://www.sec.gov/Archives/edgar/data/1274737/000127473722000070/exdx-20221114.htm))

### `ACCT-068` — multi_offering_warrant_classification (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER default warrants issued across heterogeneous equity offerings to permanent equity classification without per-issuance liability and fair-value remeasurement testing.
- **WHEN:** Accounting for warrants bundled into repeated common public offerings and preferred registered direct offerings across multiple quarters.
- **WHY:** Different offering structures introduce distinct settlement, anti-dilution, or fundamental-transaction clauses that preclude equity classification; applying a blanket equity template across deals causes compounding balance-sheet and fair-value remeasurement errors across consecutive 10-Ks and 10-Qs.
- **PROOF:** Agile Therapeutics Inc. (AGRX, CIK 0001261249, SEC Form 8-K filed 2023-02-27) had to restate FY 2021 and Q1-Q3 2022 financial statements after improperly recording warrants as equity across three distinct offerings: an October 2021 common stock public offering, a March 2022 preferred stock registered direct offering, and a July 2022 common stock public offering. ([source](https://www.sec.gov/Archives/edgar/data/1261249/000155837023002116/agrx-20230223x8k.htm))

### `ACCT-071` — immaterial_policy_drift (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER leave a flawed revenue cutoff or accrual policy uncorrected merely because its cumulative misstatement was immaterial in prior reporting periods.
- **WHEN:** Reviewing recurring revenue or expense cutoff exceptions that passed materiality thresholds in earlier quarters or fiscal years.
- **WHY:** An accounting policy error that stays below quantitative materiality at lower volume or steady growth silently compounds; as lease volume or mid-month billing timing shifts, the exact same unfixed policy breaches materiality and forces a formal Item 4.02 non-reliance restatement.
- **PROOF:** Viemed Healthcare, Inc. (VMD, CIK 0001729149, SEC Form 8-K filed 2020-03-03) noted that its improper full-month billing recognition for mid-month leases caused immaterial errors across Q1-Q3 2018, FY 2018, and Q1 2019 before escalating into a material Item 4.02 restatement for Q2 and Q3 2019. ([source](https://www.sec.gov/Archives/edgar/data/1729149/000172914920000002/form8-kq42019earningsrelea.htm))

### `ACCT-072` — court_of_claims_fraud_forfeiture (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER file a divisible § 6672 payroll tax refund suit in the U.S. Court of Federal Claims if the taxpayer took fraudulent steps to obstruct IRS collection.
- **WHEN:** When a responsible person pays a nominal divisible portion of a § 6672 payroll tax assessment and sues for a refund in the Court of Federal Claims.
- **WHY:** Initiating a partial-payment refund suit invites a government counterclaim for the entire unpaid trust fund liability ($1,492,978.20 in Farkas) and triggers 28 U.S.C. § 2514, which forfeits the taxpayer's claim upon proof of fraudulent obstruction of IRS collection while leaving them liable on the counterclaim.
- **PROOF:** Farkas v. United States (Court of Federal Claims, 2003-07-01): plaintiff paid $101.29 toward Q4 1992/1994 payroll taxes, the United States counterclaimed for $1,492,978.20, and the court held his claim forfeited under 28 U.S.C. § 2514 for fraudulently preventing IRS collection. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `ACCT-074` — sole_proprietorship_employee_6672 (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER assume a salaried employee or spouse in an unincorporated sole proprietorship is immune from personal 26 U.S.C. § 6672 trust fund tax assessments.
- **WHEN:** When a sole proprietorship fails to remit withheld payroll taxes, lacks funds to pay the IRS, and a salaried employee-spouse has business involvement while knowing other creditors are paid.
- **WHY:** Once neither the sole proprietorship nor the sole proprietor can pay delinquent payroll taxes, the IRS examines other personnel's operational involvement and can personally assess an employee under § 6672 ($70,242.92 in Keohan) if they knew trust fund taxes were owed while other creditors were paid ahead of the IRS.
- **PROOF:** Keohan v. United States, 138 F. Supp. 2d 62 (D. Mass. 2001-03-19): IRS assessed Diane M. Keohan $70,242.92 under 26 U.S.C. § 6672 for Q4 1992 and 1993 taxes of her husband Timothy Keohan's sole proprietorship, Keohan Masonry, where she was a salaried employee who knew taxes were owed and other creditors were being paid. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `ACCT-075` — trust_account_segregation_of_duties (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT let the same office manager who handles trust-account bank deposits receive or respond to bank NSF notices and regulatory audit inquiries.
- **WHEN:** When a fiduciary or professional practice operates a client trust account and delegates routine banking deposits and incoming mail intake to an office manager.
- **WHY:** If a dishonored trust-account check ($1,000 NSF in Campbell) triggers mandatory bank reporting to oversight counsel, an office manager controlling both deposits and regulatory mail can intercept investigation notices and file unauthorized replies blaming late deposits, concealing shortfalls and resulting in a definite suspension for the principal.
- **PROOF:** In the Matter of Shawn M. Campbell, Opinion No. 28061 (Supreme Court of South Carolina, 2021-09-22): after a $1,000 NSF check in respondent's trust account, the office manager intercepted ODC investigation letters and sent unauthorized responses without respondent's knowledge, leading to a four-month definite suspension. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `ACCT-078` — trust_fund_reckless_disregard_willfulness (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT treat lack of actual intent to evade taxes as a defense to § 6672 willfulness when a responsible officer ignores obvious risks to withheld FICA remittances.
- **WHEN:** When a corporate officer responsible for payroll tax compliance oversees a company withholding employee FICA taxes amid signs of non-remittance risk.
- **WHY:** Under 26 U.S.C. § 6672, willfulness does not require actual knowledge or fraudulent intent; reckless disregard of a known or obvious risk that the company will fail to remit all withheld FICA taxes to the IRS is legally sufficient to uphold personal liability after trial.
- **PROOF:** Gann v. United States, No. 10-359T (Court of Federal Claims, 2017-03-21): following a post-trial opinion, the court held the IRS properly imposed a personal § 6672 penalty on Scott B. Gann because he recklessly disregarded the possibility that Humanity Capital, Inc. would fail to remit all withheld FICA taxes. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `ACCT-079` — chapter_11_nondebtor_6672_injunction (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER rely on a corporate Chapter 11 reorganization plan or bankruptcy injunction to bar the IRS from assessing or collecting § 6672 trust fund taxes from a non-debtor officer.
- **WHEN:** When a debtor corporation owing unpaid withheld payroll taxes files Chapter 11 to halt IRS collection and seeks plan confirmation enjoining IRS action against its non-debtor owner-president.
- **WHY:** A bankruptcy court lacks subject-matter jurisdiction to enjoin the IRS from assessing and collecting 26 U.S.C. § 6672 trust fund taxes from a non-debtor corporate officer, causing appellate courts to vacate the injunction even when the IRS is the debtor's primary creditor and collection drove the bankruptcy.
- **PROOF:** United States v. Prescription Home Health Care, Inc., 316 F.3d 542 (5th Cir. 2002-12-30): Fifth Circuit vacated a bankruptcy court injunction affirmed by the district court that had barred the IRS from assessing and collecting ~$250,000 in § 6672 trust fund taxes from non-debtor president and sole owner Edward Z. Pena. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `ACCT-080` — chapter_7_postpetition_6672_assessment (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER assume filing personal Chapter 7 bankruptcy prevents the IRS from later assessing § 6672 trust fund liabilities for pre-petition or straddling corporate quarters.
- **WHEN:** When a sole corporate owner and president files personal Chapter 7 bankruptcy while the corporation owes unpaid quarterly payroll withholding taxes.
- **WHY:** A personal Chapter 7 petition does not bar the IRS from assessing the debtor years post-petition under 26 U.S.C. § 6672 for unpaid corporate trust fund quarters spanning up to the filing date ($355,008.23 assessed nearly three years post-petition in Howard), forcing core adversary litigation under 28 U.S.C. § 157(b)(2)(B).
- **PROOF:** Howard v. United States (In re Howard), 301 B.R. 456 (Bankr. E.D.N.C. 2003-09-18): Charles R. Howard filed Chapter 7 on June 3, 1999, yet the IRS assessed him $355,008.23 under 26 U.S.C. § 6672 on April 18, 2002 for Howard Roofing Systems, Inc.'s quarters ending June 30, 1998 through June 30, 1999. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `ACCT-082` — trust_fund_bankruptcy_discharge (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER rely on personal bankruptcy to discharge federal 26 U.S.C. § 6672 trust-fund penalties arising from unpaid corporate withholding and Social Security taxes.
- **WHEN:** When a corporate managing officer or sole stockholder is assessed 100% responsible-person penalties for collected-but-unpaid employee payroll taxes.
- **WHY:** Under Supreme Court and bankruptcy precedent, 26 U.S.C. § 6672 penalties predicated on a willful failure to pay over withheld taxes—rather than a failure initially to collect them—are legally nondischargeable in bankruptcy, leaving the individual personally liable for the full tax evaded.
- **PROOF:** Osborn v. United States Department of Treasury-Internal Revenue Service (In re Osborn), 4 B.R. 431 (Bankr. W.D. Mo. 1979), citing United States v. Sotelo, 436 U.S. 268 (1978), holding $60,927.26 in § 6672 penalties nondischargeable. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `ACCT-086` — irs_overpayment_setoff_partnership_941 (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER project or promise a cash payout of personal income tax overpayments—including Tax Court adjustments, Trustee remittances, or 26 U.S.C. § 6611 interest—while unresolved partnership Form 941 payroll tax debts exist.
- **WHEN:** When a partner or debtor accumulates personal income tax overpayments across multiple tax years or bankruptcy trustee payments while a partnership owes unpaid Form 941 withholding and Social Security taxes.
- **WHY:** Even after Tax Court litigation establishes an income tax overpayment with statutory interest under 26 U.S.C. § 6611, the IRS is entitled to set off that entire overpayment against any other tax liabilities of the taxpayer, including unpaid Form 941 payroll taxes owed by their partnership.
- **PROOF:** In re Horton, 95 B.R. 436 (Bankr. N.D. Tex. 1989), holding that the debtor's $25,517.89 income tax overpayment plus § 6611 interest was subject to IRS setoff for other liabilities including Form 941 taxes of the American Mail Service partnership. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `ACCT-087` — chapter13_open_tax_determination (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT assume Chapter 13 plan confirmation caps or extinguishes IRS claims for personal income or partnership Form 941 payroll taxes when the confirmation order leaves the IRS liability amount open.
- **WHEN:** When confirming a Chapter 13 bankruptcy plan prior to final resolution of IRS proofs of claim or pending Tax Court disputes.
- **WHY:** Leaving the IRS liability open at plan confirmation preserves full post-confirmation adjudication under 11 U.S.C. § 505, allowing the IRS to establish partnership Form 941 withholding and Social Security liabilities and absorb subsequent trustee and tax-return overpayments via setoff.
- **PROOF:** In re Horton, 95 B.R. 436 (Bankr. N.D. Tex. 1989), where the 1985 confirmed Chapter 13 plan left IRS liability open, resulting in a 1988 § 505 hearing over both income tax overpayments and American Mail Service Form 941 withholding/Social Security liabilities. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `ACCT-088` — state_sales_withholding_bankruptcy_bar (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER advise a corporate officer, majority shareholder, or director that state corporate sales, use, or payroll withholding tax liabilities are dischargeable in personal bankruptcy.
- **WHEN:** When an individual officer who controlled corporate funds files personal bankruptcy after a state revenue department assesses unpaid corporate sales and withholding taxes against them personally.
- **WHY:** Appellate courts hold that statutory responsible-officer liabilities for unremitted state sales and employee withholding taxes survive personal bankruptcy as nondischargeable tax obligations, overturning trial-level discharge rulings and increasing judgment amounts to match amended complaints.
- **PROOF:** State, Indiana Department of Revenue v. Hogo, Inc. (Ind. Ct. App. Feb. 28, 1990), reversing a trial court's bankruptcy-discharge ruling against Hogo, Inc. president/majority stockholder Jerry Horn under Ind. Code §§ 6-2.5-9-8 and 6-3-4-8(f) and increasing judgment from $9,093.41 to $10,956.84. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `ACCT-089` — unprotested_state_assessment_direct_suit (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT ignore a state revenue notice of assessment for corporate sales or withholding taxes on the assumption that the state must sue the corporation first or cannot pursue officers directly.
- **WHEN:** When a state taxing authority issues a notice of assessment for unpaid corporate withholding and sales taxes to both the corporation and its managing officer.
- **WHY:** If neither the corporation nor the officer protests or pays the assessment, the state can file separate collection lawsuits directly against the individual officer (without naming the corporation in the withholding suit) and obtain personal liability even over claimed disputes about fund control.
- **PROOF:** State, Indiana Department of Revenue v. Hogo, Inc. (Ind. Ct. App. Feb. 28, 1990), where neither Hogo, Inc. nor president Jerry Horn protested the 1979 assessment, enabling direct Grant Circuit Court suits against the Horns without joining Hogo, Inc. and resulting in personal liability. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `ACCT-090` — prebankruptcy_bank_sweep_sales_tax_trap (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER transfer all remaining corporate assets to a secured bank creditor immediately prior to filing personal Chapter 7 in expectation of avoiding responsible-officer state sales tax liability.
- **WHEN:** When sole shareholders and officers of a distressed retail corporation liquidate or surrender business assets to a lender before seeking personal bankruptcy relief.
- **WHY:** Under state responsible-officer statutes such as Cal. Rev. & Tax. Code § 6829, surrendering corporate assets and ceasing operations triggers personal assessment against sole shareholders/officers for unpaid corporate sales taxes, which remains nondischargeable in a concurrent Chapter 7 filing.
- **PROOF:** George v. California State Board of Equalization (In re George), 95 B.R. 718 (B.A.P. 9th Cir. 1989), where debtors transferred all Edgemark, Inc. assets to Feather River State Bank in March 1985 and filed Chapter 7 on May 29, 1985, receiving a same-day $10,935.28 personal § 6829 assessment. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `ACCT-094` — payroll_nonpayment_felony_7202_exposure (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER treat unpaid federal income tax withholdings and FICA contributions as a purely civil 26 U.S.C. § 6672 penalty risk when corporate principals coordinate to withhold remittances from the IRS.
- **WHEN:** When business owners or officers fail to pay over withheld employee income taxes and FICA contributions while impeding IRS collection or misreporting personal taxes.
- **WHY:** Willful failure to pay over withholding taxes and FICA contributions exposes principals to federal felony prosecution under 26 U.S.C. § 7202 and conspiracy to defraud the United States under 18 U.S.C. § 371 (alongside 26 U.S.C. § 7201 evasion), resulting in multi-year federal incarceration.
- **PROOF:** United States v. Evangelista, 122 F.3d 112 (2d Cir. 1997), affirming 18 U.S.C. § 371 and 26 U.S.C. § 7202 convictions (plus § 7201 for Sr.) with sentences of 51 months prison for Louis Evangelista, Sr. and 46 months prison for Claude Evangelista. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `ACCT-109` — irs_filing_extension_payment (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT assume filing IRS Form 4868 grants you an extension of time to pay taxes owed; pay your estimated liability by the original deadline.
- **WHEN:** When requesting an automatic six-month extension to file a US federal individual income tax return while waiting for complete records.
- **WHY:** Form 4868 strictly extends the deadline to file the return, not the deadline to pay taxes due, leaving unpaid balances exposed to statutory interest and failure-to-pay penalties from April 15.
- **PROOF:** HN veteran sokoloff in "IRS audits poorest families at five times the rate for everyone else" (id=32430032), explicitly warning that Form 4868 gives an automatic extension of time to file "but not to pay". ([source](https://news.ycombinator.com/item?id=32430032))

### `ACCT-110` — capital_loss_ordinary_income_offset (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT deduct more than $3,000 of net capital losses against ordinary income in a single tax year, and DO NOT treat that deduction as a dollar-for-dollar tax credit.
- **WHEN:** When offsetting realized net capital losses against ordinary income (such as wages) on a US individual tax return after netting capital gains.
- **WHY:** Capital losses first cancel capital gains dollar-for-dollar, after which at most $3,000 reduces taxable ordinary income (not taxes owed directly), with any remaining excess carried forward to subsequent years.
- **PROOF:** HN commenter danzig13 in "The IRS Tried to Take on the Ultrawealthy" (id=19582547), illustrating a $5,000 loss netting $1,000 gain, reducing $100,000 taxable income to $97,000 via the $3,000 ordinary-income limit, and carrying $1,000 forward. ([source](https://news.ycombinator.com/item?id=19582547))

### `ACCT-120` — crypto_fork_cost_basis_double_taxation (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT leave the cost basis of forked cryptocurrency at $0 upon subsequent sale if you already recognized its fair market value as ordinary income at receipt.
- **WHEN:** When calculating capital gains or losses upon selling forked coins that had an established fair market value ($X) when you gained access to them.
- **WHY:** Failing to step up the cost basis to the $X income amount already taxed upon receipt forces you to pay tax twice on the same $X value when you later dispose of the coins.
- **PROOF:** HN veteran gamblor956 in "IRS issues additional guidance on tax treatment for cryptocurrency" (id=21206142), explaining that if a forkcoin is worth $X at receipt, you are taxed on $X ordinary income and your cost basis is set to $X (whereas $0 FMV at instant access yields $0 income and $0 basis). ([source](https://news.ycombinator.com/item?id=21206142))

### `ACCT-121` — crypto_receipt_income_classification (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT report the receipt of zero-cost-basis cryptocurrency from forks, airdrops, or grants as a capital gains transaction instead of ordinary income.
- **WHEN:** When receiving cryptocurrency worth fair market value $X for which you paid $0 upon receipt or transfer.
- **WHY:** Misclassifying an initial receipt of property as a capital transaction misstates tax rates and holding periods; receipt of $X worth of crypto with $0 paid is an ordinary income recognition event under IRS rules.
- **PROOF:** HN veteran gamblor956 in "IRS issues additional guidance on tax treatment for cryptocurrency" (id=21206142), emphasizing that receiving $X of crypto paid $0 for is "not a capital gains transaction. It's a receipt of income transaction" incurring income tax on $X. ([source](https://news.ycombinator.com/item?id=21206142))

### `ACCT-123` — rolling_reserve_setoff_traps (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT treat aged rolling-reserve cohorts or stated post-termination hold periods as committed operating cash until funds settle into your bank account.
- **WHEN:** When a PayFac or vertical platform models cash runway across rolling-reserve cohorts, seasonal volume declines, or processor termination.
- **WHY:** Sponsored-merchant agreements permit acquirers to hold aged cohorts via discretionary reviews, negative-balance clawbacks, and multi-month post-termination delivery/chargeback tails; counting restricted reserves as available working capital creates an acute liquidity gap when volume drops or processing stops.
- **PROOF:** Tomberg & Partners' acquiring-terms review citing Mastercard Rules (Dec 2026 edition) and Visa's PayFac Risk Guide shows cohort release eligibility is decoupled from actual payout due to broad set-off rights, minimum balances, replenishment clauses, and surviving post-termination dispute tails. ([source](https://tombergpartners.com/card-acquiring/rolling-reserves-settlement/))

### `ACCT-127` — vertical_data_royalty_cogs (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT model vertical SaaS steady-state gross margins at 80% when core quoting, parts, or underwriting workflows require volume-linked third-party data royalties.
- **WHEN:** When a vertical SaaS platform depends on licensed OEM part catalogs, manufacturer pricing, or supplier inventory feeds embedded in daily user workflows.
- **WHY:** Per-transaction or revenue-indexed data royalties sit directly inside COGS and scale linearly with GPV/ARR, preventing software gross-margin operating leverage while handing pricing-power holdout leverage to upstream data owners.
- **PROOF:** CJ Gustafson's Vertical SaaS CFO framework (Mostly Metrics) isolates 'Royalty COGS as a % of Revenue' (supplier inventory and OEM part-measurement feeds) as a distinct margin bucket alongside Cloud and Support that scales linearly and creates third-party platform risk. ([source](https://www.mostlymetrics.com/p/the-top-metrics-for-vertical-saas-76a))

### `ACCT-129` — prepaid_card_trial_cliff (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT model free-trial-to-paid conversion or standard dunning recovery uniformly across prepaid, debit, and credit cards without screening prepaid BINs at signup
- **WHEN:** Consumer subscriptions offering free trials or low-friction initial signups where users can enroll with prepaid or gift cards
- **WHY:** Unlike credit or bank-linked debit accounts, a prepaid card has no replenishing balance and no replacement card issued upon expiry or depletion, so retry schedules and dunning emails cannot rehabilitate an empty credential and the customer drops out on the first real charge after full acquisition cost is sunk.
- **PROOF:** Redux Payments audit of 22,988 post-trial prepaid subscriptions (within $500M+ failed-payment dataset): prepaid cards were 6.8% of subscriptions yet 10.5% of first-payment failures and 10.9% of 90-day churn; 90.4% failed their first post-trial charge (92% typical in 2027 study vs. 42% debit and 20% credit), only 6.4% recovered, and 90-day survival was 10.6%–24.9% vs. 77.9% for credit. ([source](https://www.reduxpayments.com/blog/involuntary-churn-guide))

### `ACCT-131` — multi_bank_ledger_drift (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER route customer deposits across multiple sponsor banks and sweep networks from a single un-audited middleware ledger without automated daily zero-variance tie-outs.
- **WHEN:** Scaling a BaaS deposit program across two or more partner banks and sweep programs from a unified fintech ledger.
- **WHY:** Asymmetric settlement windows, misdirected fund sweeps, and unposted fees across disparate bank cores accumulate silent ledger drift over years; once a partner dispute or termination triggers a freeze, no single bank holds complete transaction provenance to reconcile user balances.
- **PROOF:** Synapse's Chapter 11 trustee reports established that the multi-million-dollar cash deficit across partner banks was not a single-day theft, but years of accumulated unresolved ledger drift and misdirected multi-bank transfers requiring forensic reconstruction. ([source](https://safeheld.com/resources/synapse-collapse-reconciliation-lessons))

### `ACCT-133` — edtech_emi_revrec_mismatch (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER recognize multi-year EdTech course revenue upfront at third-party EMI loan origination or pay immediate sales commissions on recourse-backed financed bookings.
- **WHEN:** Selling expensive multi-year consumer learning packages financed through NBFC/EMI installment loans with vendor guarantees or cancellation exposure.
- **WHY:** Accounting standards (Ind AS 115 / ASC 606) require recognizing revenue over the multi-year service delivery period, not upon loan signing. Paying cash sales commissions upfront on financed contracts while absorbing cancellations and loan-default recourse creates phantom paper revenue, auditor resignations, and cash insolvency.
- **PROOF:** Think & Learn (Byju's) booked multi-year EMI-financed sales upfront while delaying FY21/FY22 financials 17-22 months; statutory auditor Deloitte Haskins & Sells resigned in June 2023 over delayed accounts and unverified records, preceding BCCI insolvency and $1.2B Term Loan B default litigation. ([source](https://timesofindia.indiatimes.com/business/india-business/byjus-rise-and-fall-one-edtech-giants-unravelling-a-lesson-for-many/articleshow/125592526.cms))

### `ACCT-134` — asc606_onerous_contract_loss (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER allow fixed-price scope creep to push estimated cost-at-completion above contract price under ASC 606 without immediate change-order repricing.
- **WHEN:** When a consulting or dev firm recognizes fixed-bid revenue over time via cost-to-cost progress under US GAAP ASC 606.
- **WHY:** Once total estimated cost exceeds the fixed fee, GAAP mandates immediate recognition of the entire projected future loss plus reversal of over-recognized unbilled WIP assets, causing sudden quarterly earnings shocks and debt covenant defaults.
- **PROOF:** Under US GAAP ASC 606 onerous-contract accounting rules, once estimated cost-to-complete exceeds fixed transaction price, 100% of the projected loss must be expensed immediately rather than amortized over remaining delivery. ([source](https://www.revenuehub.org/article/loss-contracts))

### `ACCT-135` — gross_billing_payroll_tax_commingling (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT commingle client-collected payroll tax withholdings with operating working capital during cash crunches, because IRC § 6672 pierces corporate shields.
- **WHEN:** Operating a staffing agency, PEO, or employment administrative services platform collecting gross billings inclusive of W-2 wages and withholdings.
- **WHY:** Under IRC § 6672, withheld employee income taxes and FICA are statutory trust fund taxes carrying a 100% personal Trust Fund Recovery Penalty (TFRP) against third-party payers and responsible officers; diverting collected tax funds to plug weekly operating deficits triggers compounding IRS liens, tax-court disputes, and auditor going-concern qualifications.
- **PROOF:** ShiftPixy, Inc. SEC Form 10-K/10-Q filings disclose multi-million-dollar delinquent payroll tax liabilities, IRS enforcement notices/tax liens, and auditor going-concern warnings; IRS third-party payer guidance explicitly extends IRC § 6672 TFRP enforcement to PEO/staffing firms. ([source](https://reportify-1252068037.cos.ap-beijing.myqcloud.com/media/production/PIXY932b9b841a6c8edbc23daeea425583d9_20240703044509.pdf))

### `ACCT-138` — reverse_factoring_debt_disguise (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER use supply-chain reverse factoring to stretch vendor payables while classifying the bank obligation as ordinary trade payables instead of financial debt
- **WHEN:** Operating a low-margin contracting business (1%-3% net margin) reliant on bank-intermediated early-payment facilities to fund working capital
- **WHY:** Reverse factoring masks short-term bank debt inside accounts payable; the moment a single project write-down impairs reported solvency, banks pull the uncommitted credit line, forcing the contractor to fund 120 days of payables in cash simultaneously and triggering immediate liquidation.
- **PROOF:** Carillion pushed suppliers to 120-day terms via its bank Early Payment Facility classified as trade payables while running 1%-3% margins; a July 2017 £845M contract write-down shattered lender confidence and left £7B in liabilities against £29M in cash at its Jan 2018 collapse. ([source](https://committees.parliament.uk/work/3897/collapse-of-carillion-inquiry/))

### `ACCT-140` — cro_passthrough_margin_illusion (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT evaluate a CRO's revenue growth or operating leverage using GAAP total revenue without stripping out zero-margin pass-through investigator and site costs.
- **WHEN:** When underwriting, pricing, or benchmarking Contract Research Organizations under ASC 606 gross revenue reporting.
- **WHY:** Because site grants, lab fees, and patient travel reimbursements flow through GAAP top-line revenue and operating expense dollar-for-dollar at 0% margin, rising trial inflation inflates headline revenue while masking stagnant billable service revenue and compressing consolidated margin percentages, hiding unabsorbed CRA bench overhead.
- **PROOF:** CRO 10-K peer analyses (IQVIA, ICON, Syneos Health, Charles River) require isolating Net Service Revenue from Total Revenue because zero-margin pass-through mix shifts distort consolidated operating margins and obscure core labor-utilization deterioration. ([source](https://ibinterviewquestions.com/guides/healthcare-investment-banking/cro-business-model))

### `ACCT-142` — double_pledged_collateral_silos (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER rely on originator-submitted loan tapes or UCC-1 filings without cross-lender asset-ID deduplication and independent underlying-collateral verification
- **WHEN:** Extending warehouse credit lines or asset-backed facilities to non-bank lenders in fragmented private-credit markets lacking a centralized asset registry
- **WHY:** Because competing warehouse banks and ABS trustees cannot see each other's pledged loan schedules, a distressed originator can double- or triple-pledge identical asset IDs (such as VINs or invoice numbers) across multiple facilities to manufacture liquidity. Once a single lender audits or halts advances, the originator cannot roll funds to mask the gap and all overlapping lenders face massive unrecoverable principal shortfalls.
- **PROOF:** Tricolor Holdings collapsed after pledging ~$2.2B in subprime auto loan collateral across warehouse and ABS lenders when only ~$1.4B existed—leaving an ~$800M shortfall by duplicating identical Vehicle Identification Numbers (VINs) across siloed facilities. ([source](https://www.justice.gov/usao-sdny/pr/ceo-cfo-coo-charged-connection-billion-dollar-collapse-tricolor-auto))

### `ACCT-145` — dcaa_incurred_cost_backlog_penalties (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER bill commercial-style indirect pools, incentive compensation, or unscreened legal/lobbying G&A under provisional billing rates on cost-reimbursable contracts assuming silent acceptance during DCAA audit delays.
- **WHEN:** When a contractor operates under cost-reimbursement or T&M government contracts submitting annual Incurred Cost Proposals (ICPs) while DCAA audits lag multiple fiscal years behind.
- **WHY:** Because DCAA Incurred Cost Audits often occur years after provisional billing, a classification error in Year 1 repeats across every subsequent open fiscal year; once deemed "expressly unallowable" under FAR 31.205, FAR 42.709 imposes statutory double penalties (2x) plus interest compounded across all backlog years alongside true-up clawbacks.
- **PROOF:** In Raytheon Co. v. Secretary of Defense, the Federal Circuit upheld ASBCA rulings enforcing FAR 42.709 statutory penalties on lobbying employee salaries as "expressly unallowable"; Hill ASC Inc. paid $14.75 million in July 2025 partly over unallowable incentive compensation costs. ([source](https://governmentcontractsnavigator.com/2019/11/11/federal-circuit-maintains-that-contractors-must-read-between-the-lines-to-determine-expressly-unallowable-costs/))

### `ACCT-146` — fixed_price_development_reach_forward (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER sign a firm-fixed-price (FFP) contract with embedded unpriced or capped LRIP production options for immature hardware or NRE development.
- **WHEN:** When bidding on "must-win" military hardware, satellite, or aerospace programs requiring first-of-a-kind engineering development alongside fixed-price low-rate initial production (LRIP) lots.
- **WHY:** Under GAAP/ASC 606, inflation, supply-chain disruption, or engineering rework on a fixed-price development program forces immediate current-quarter recognition of 100% of projected lifetime "reach-forward losses," crushing operating margins and balance sheets years before units ship.
- **PROOF:** Boeing accumulated >$5 billion in 2024 fixed-price development reach-forward losses across KC-46A, T-7A, MQ-25, and VC-25B; Lockheed Martin took $950M-$1.3B single-quarter charges on a classified FPD aero program; Northrop Grumman took multi-billion B-21 Raider and NASA HALO FPD charges. ([source](https://envantermedya.com/en/cost-plus-vs-fixed-price-defense-contracts-investors/))

### `ACCT-147` — tina_defective_pricing_clawback (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER close a sole-source federal contract or modification above TINA thresholds using stale vendor quotes or omitted cost-reduction data prior to price agreement.
- **WHEN:** When negotiating non-competitive or sole-source DoD/federal contracts and modifications requiring a Certificate of Current Cost or Pricing Data.
- **WHY:** Under the Truthful Cost or Pricing Data Act (TINA), failing to disclose complete, accurate, and current vendor quotes or internal cost data up to price agreement triggers mandatory downward price adjustments plus interest—and escalates into DOJ False Claims Act treble-damage settlements.
- **PROOF:** In Oct 2024, Raytheon agreed to >$950M in total penalties including a $428M False Claims Act settlement—the second-largest procurement fraud FCA recovery—for failing to disclose truthful current cost/pricing data on sole-source Patriot and radar contracts (2009-2020); Teledyne paid $27.5M. ([source](https://www.justice.gov/archives/opa/pr/raytheon-company-pay-over-950m-connection-defective-pricing-foreign-bribery-and-export))

### `ACCT-148` — active_subscriber_accounting_mirage (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT define active subscribers using trailing 52-week order windows or allow unpenalized week-skipping without tracking order-cadence decay
- **WHEN:** Reporting KPIs or forecasting inventory for skippable or flexible-cadence physical subscription models
- **WHY:** A trailing 12-month active-user definition and frictionless skip buttons keep dormant or effectively churned customers counted as retained on paper for up to a year, delaying CAC cuts and causing systematic inventory over-ordering against phantom recurring demand.
- **PROOF:** Stitch Fix Form 10-K defined an 'active client' as anyone checking out a Fix or shipping a Freestyle item in the preceding 52 weeks, masking recurring engagement erosion as active clients later compressed from >3.8-4.0M peak to ~2.27M; Blue Apron's S-1 similarly allowed easy week-skipping while implied monthly active-order churn ran 10%-15%. ([source](https://investors.stitchfix.com/financials/quarterly-results/default.aspx))

### `ACCT-152` — ticketing_advance_payout_credit_risk (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT advance ticket face-value proceeds to event organizers before event completion without full collateralization or issuer credit underwriting
- **WHEN:** Operating a low-take-rate primary ticketing marketplace acting as merchant of record for third-party event creators
- **WHY:** Advancing 100% of gross ticket proceeds to earn a small platform fee converts a SaaS-like marketplace into an unsecured lender to cash-poor promoters; if the promoter spends the cash on production and cancels or goes insolvent, cardholders charge back the entire ticket face value, forcing the platform to absorb 10-20x its fee revenue as an operating loss.
- **PROOF:** Eventbrite's Form 10-K reported $101.2M-$126.6M in outstanding advance payouts and a $10.3M chargeback/refund reserve as of Dec 31, 2024 ($5.2M specifically for advance payout losses, spiking above $33M-$89M in 2020), noting fee losses hit contra-revenue while unrecoverable ticket face-value losses hit operating expense. ([source](https://www.sec.gov/Archives/edgar/data/1475115/000147511525000026/eb-20241231.htm))

### `ACCT-153` — trade_show_insurance_renewal_cliff (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT value trade-show operators off pandemic-era margins or legacy insurance limits once post-2022 renewals strip communicable disease cover
- **WHEN:** Underwriting or modeling B2B trade-show organizers with large upfront exhibitor deposit balances
- **WHY:** Legacy pandemic payouts flowed through Other Income to absorb massive exhibitor refund liabilities, masking structural fragility; after 2022 renewals removed communicable disease coverage, any future health-driven show cancellation leaves deferred exhibitor revenues unbacked by insurance.
- **PROOF:** Emerald Holding's Form 10-K disclosed collecting >$370M in cumulative 2020-2021 cancellation insurance proceeds (recorded as Other Income, net) under legacy $100M-$190M limits, while explicitly warning that post-2022 policy renewals exclude communicable disease coverage. ([source](https://www.sec.gov/Archives/edgar/data/1579214/000156459020023198/eex-10q_20200331.htm))

### `ACCT-157` — cannabis_280e_uncertain_tax_positions (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER treat early IRS refund checks received from amended non-280E tax returns as permanent free cash flow or unencumbered liquidity.
- **WHEN:** When valuing multi-state cannabis operators (MSOs) or underwriting debt covenants tied to post-tax cash flow prior to final federal rescheduling.
- **WHY:** The IRS continues to reject non-280E amended claims and warn that § 280E remains enforceable until DEA rescheduling is finalized, forcing operators that receive automated refund disbursements to record offsetting Uncertain Tax Position liabilities subject to full clawback, interest, and penalties.
- **PROOF:** Trulieve Cannabis Corp. Form 8-K (Feb 29, 2024) & HBK analysis: Trulieve filed amended returns claiming $174M ($143M federal, $31M state), collected ~$113M, received a $1.2M rejection notice, and booked a $180M Uncertain Tax Position liability ($152M tied to the 280E challenge) on its Dec 31, 2023 balance sheet. ([source](https://hbkgroup.com/insights/trulieves-amended-returns/))

### `ACCT-158` — cannabis_280e_entity_taint (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER bundle ancillary non-cannabis services, consulting, or lounges inside a plant-touching legal entity without separate, economically viable stand-alone books.
- **WHEN:** When designing legal entity structures for cannabis operators bundling wellness services, lounges, tech, or real estate with THC sales.
- **WHY:** While CHAMP allowed deductions for a genuinely separate caregiving business, Olive established that ancillary amenities or services lacking independent revenue and profit intent collapse into a single Schedule I trafficking business, tainting and disallowing 100% of the entity's operating expense deductions under § 280E.
- **PROOF:** CHAMP v. Commissioner (128 T.C. 173, 2007) vs. Olive v. Commissioner (792 F.3d 1146, 9th Cir. 2015) & Canna Care (Freeman Law 280E analysis): Courts disallow 100% of SG&A deductions unless the non-cannabis activity proves an independent trade or business with separate revenue and profit motive. ([source](https://freemanlaw.com/section-280e-and-the-taxation-of-cannabis-businesses/))

### `ACCT-160` — sportsbook_per_wager_tax_shock (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER model state sportsbook taxes as fixed flat-rate GGR percentages insulated from mid-cycle progressive bracket hikes or per-wager transaction taxes.
- **WHEN:** When underwriting multi-year unit economics, minimum stake thresholds, and micro-betting products in state-licensed iGaming.
- **WHY:** States can stack graduated AGR brackets (scaling to 40% in Illinois) with flat statutory per-wager fees (up to $0.50/bet regardless of stake or promo status), destroying unit margins on sub-$5 recreational and bonus bets and forcing politically damaging customer surcharges.
- **PROOF:** DraftKings Inc. SEC Form 8-K Exhibit 99.1 (June 12, 2025): DraftKings disclosed Illinois tax hikes "more than triple[d] our tax rate over the past two years," forcing it to announce a $0.50 per-wager transaction fee on all IL mobile bets effective Sept 1, 2025. ([source](https://www.sec.gov/Archives/edgar/data/1883685/000110465925058959/tm2517895d1_ex99-1.htm))

### `ACCT-161` — fbo_omnibus_subledger_shortfall (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER delegate end-user sub-ledgering of pooled FBO omnibus accounts to BaaS middleware without daily automated bank-to-ledger reconciliation
- **WHEN:** Operating neobank, wallet, or payment-ramp programs atop sponsor-bank For-Benefit-Of (FBO) custodial accounts
- **WHY:** When middleware maintains sub-ledgers separately from the sponsor bank's pooled FBO cash accounts, settlement timing mismatches, fees, and chargebacks compound into an unattributable cash shortfall. Upon middleware insolvency, partner banks freeze all omnibus FBO withdrawals and regulators enforce consumer-protection and safety-and-soundness orders.
- **PROOF:** Synapse Financial Technologies filed Chapter 11 in April 2024 leaving a $65M-$96M FBO ledger reconciliation shortfall at Evolve Bank & Trust, triggering a June 14, 2024 Federal Reserve cease-and-desist order against Evolve and an August 2025 CFPB stipulated judgment against Synapse. ([source](https://www.consumerfinance.gov/enforcement/actions/synapse-financial-technologies-inc/))

### `ACCT-162` — tax_lease_rev_proc_2001_28 (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER structure a tax-advantaged equipment lease with under 20% initial at-risk equity or under 20% expected end-of-term residual value
- **WHEN:** Pricing single-investor or leveraged equipment leases that pass accelerated tax depreciation benefits to lessees via lower rent
- **WHY:** Breaching the 20% equity or 20% residual floor strips the lessor of tax ownership and retroactively disallows accelerated depreciation deductions, turning thin-margin tax-arbitrage leases deeply negative after tax recapture and penalties.
- **PROOF:** IRS Rev. Proc. 2001-28 safe-harbor guidelines: true-lease tax status requires >=20% minimum unconditional equity investment and >=20% expected residual value of original cost at lease expiration, or the IRS recharacterizes the deal as a conditional sale. ([source](https://www.warren-selbert.com/docs/definitions/Leasing/IRSTrueLeaseGuidelines.pdf))

### `ACCT-164` — asc606_distributor_variable_consideration (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER recognize gross sell-in revenue on distributor shipments under ASC 606 without modeling variable-consideration reserves for ship-and-debit, price protection, and stock rotation
- **WHEN:** Recognizing revenue on semiconductor sales routed through global franchised component distributors
- **WHY:** Distributor list prices at shipment rarely equal final net realization because OEM design-reg quotes trigger retroactive ship-and-debit claims and cyclical ASP erosion triggers price-protection credits across unsold channel inventory. Underestimating these ASC 606 variable-consideration reserves artificially inflates gross margin until channel claims hit.
- **PROOF:** Under US GAAP ASC 606, semiconductor 10-Ks disclose replacing sell-through deferral with sell-in recognition upon shipment, requiring upfront contra-revenue reserves for ship-and-debit design-registration rebates, channel price-protection credits on ASP drops, and refund liabilities/recovery assets for stock-rotation returns (typically 5%–10% semi-annually). ([source](https://www.sec.gov/Archives/edgar/data/833640/000083364017000126/R9.htm))

### `ACCT-165` — ip_royalty_audit_clawback (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER treat self-reported licensee royalty accruals or independent regional licensing JVs as settled revenue without enforceable unit-shipment audit access
- **WHEN:** Structuring per-die semiconductor IP royalty reporting, accrual accounting, and regional sub-licensing joint ventures
- **WHY:** Complex multi-architecture royalty tiers (e.g., Armv9) create systematic reporting mismatches settled only via adversarial audits and retroactive clawbacks; delegating local enforcement to an autonomous regional JV can sever the licensor's ability to verify shipment volumes or collect disputed royalties.
- **PROOF:** Arm Holdings plc Form 20-F discloses that accrual-based royalty revenue relies on licensee estimates subject to retroactive true-ups and royalty audit clawbacks, and details historical friction enforcing Intellectual Property License Agreement (IPLA) audit rights and obtaining timely financial data from independent entity Arm China. ([source](https://investors.arm.com/node/8281/html?ref=vlsi.kr))

### `ACCT-169` — contingent_fee_ethics (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT charge contingent fees once a tax return or refund claim crosses into an IRS examination or involves an audit-client relationship.
- **WHEN:** Extending a tax-credit or refund boutique's contingent fee structure into IRS audit defense or attest-firm cross-sells.
- **WHY:** Founders over-read Ridgely as a blanket green light for success fees; the moment an exam notice arrives or an attest affiliate touches the account, contingent billing triggers Circular 230 discipline or total audit-opinion disqualification.
- **PROOF:** While Ridgely v. Lew (D.D.C. 2014) enjoined Circular 230 (31 C.F.R. § 10.27) for pre-audit ordinary refund claims outside 31 U.S.C. § 330 'practice,' § 10.27 still governs adversarial IRS representation, and PCAOB Rule 3521 voids independence if a registered firm charges any contingent fee to an audit client. ([source](https://www.journalofaccountancy.com/news/2014/jul/201410558/))

### `ACCT-171` — rd_credit_substantiation (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT aggregate an entire first-of-a-kind engineering or software project into § 41 QREs without proving 80% systematic experimentation.
- **WHEN:** Preparing R&D tax credit substantiation studies for custom manufacturing, shipbuilding, or bespoke engineering firms.
- **WHY:** Boutiques routinely conflate novelty or custom client-specification testing with statutory experimentation; falling even slightly below the 80% threshold on a business component wipes out the entire credit for that project, not just the unsubstantiated fraction.
- **PROOF:** In Little Sandy Coal Company, Inc. v. Commissioner (7th Cir. 2023), the Seventh Circuit affirmed complete disallowance of R&D credits on first-in-class vessel designs because the taxpayer failed to substantiate the IRC § 41(d)(1)(C) 'substantially all' (80%) process-of-experimentation threshold. ([source](https://www.dlapiper.com/en/insights/publications/2023/03/whats-enough-seventh-circuit-affirms-tax-courts-disallowance-of-section-41))

### `ACCT-175` — pcaob_non_audit_services (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT bundle financial-system design or executive personal tax prep with an issuer audit engagement to expand account LTV.
- **WHEN:** Cross-selling advisory software implementation or C-suite individual tax compliance into public-company audit accounts.
- **WHY:** High-margin advisory and executive tax add-ons trigger strict non-audit independence bans even when priced at hourly rates, forcing issuer restatements/re-audits and multi-million-dollar SEC disgorgement and penalties.
- **PROOF:** In Sept 2019, the SEC fined PwC >$7.9 million across 19 engagements for 15 issuers after PwC performed prohibited IT/GRC software design and management functions and violated PCAOB Rule 3525; PCAOB Rule 3523 independently bars any tax service to officers in financial reporting oversight roles or their immediate family. ([source](https://www.sec.gov/newsroom/press-releases/2019-184))

### `ACCT-176` — auditor_marketing_independence (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT showcase or advocate for the investment potential of active audit clients at firm-sponsored investor conferences.
- **WHEN:** Designing growth marketing, capital-markets roadshows, or investor-showcase events for an audit practice.
- **WHY:** Using audit-firm brand equity to help small-cap audit clients raise capital aligns the auditor with management's stock promotion, triggering PCAOB advocacy-threat independence sanctions across dozens of engagements at once.
- **PROOF:** In 2019, the PCAOB sanctioned Marcum LLP and Marcum Bernstein & Pinchuk LLP (and their heads of independence) for impairing auditor independence by hosting Microcap and China investor conferences where the firms publicly advocated for the investment potential of dozens of active audit clients. ([source](https://pcaobus.org/news-events/news-releases/news-release-detail/pcaob-sanctions-two-firms-and-one-individual-for-auditor-independence-violations_712))

### `ACCT-180` — preneed_loss_contract_impairment (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER project future expected trust investment returns to offset rising fulfillment costs when testing price-guaranteed preneed contracts for loss-contract impairment.
- **WHEN:** Valuing or auditing price-guaranteed preneed funeral and cemetery trust portfolios under US GAAP.
- **WHY:** GAAP loss-contract testing requires deducting current unrealized portfolio losses from contract proceeds without crediting anticipated future yield. When interest rates rise or markets dip, paper unrealized losses immediately push estimated trust proceeds below inflation-adjusted delivery costs, forcing immediate earnings charges and potential operating cash top-ups.
- **PROOF:** Service Corporation International Form 10-K ('Loss Contract Analysis' compares sales price + realized earnings minus net unrealized losses at current quoted prices against direct delivery costs, explicitly excluding future expected returns) and Carriage Services 2025 Form 10-K (Note 8: 0.25% rate rise cuts fixed-income trust value ~0.82%). ([source](https://www.sec.gov/Archives/edgar/data/89089/000008908917000006/sci-12312016x10k.htm))

### `ACCT-183` — fincen_31cfr1027_aml (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER operate a secondary luxury watch or jewelry resale business above $50,000/year without a formal written BSA/AML program, compliance officer, training, and independent audit.
- **WHEN:** When buying and selling pre-owned gold or platinum watches and gemstone jewelry exceeding $50,000 in annual volume.
- **WHY:** Under FinCEN's 31 CFR Part 1027, finished watches or jewelry deriving >=50% of their value from precious metals or stones are "covered goods"; crossing $50,000 in prior-year purchases and sales legally converts a fashion/watch reseller into a BSA-regulated dealer with mandatory AML testing and IRS Form 8300 reporting over $10,000 cash.
- **PROOF:** FinCEN rule 31 CFR Part 1027 classifies dealers buying and selling >=$50,000/year in finished watches/jewelry deriving >=50% of value from precious metals or stones as "covered dealers" requiring a written risk-based AML program, independent audits, and Form 8300 filings within 15 days for >$10,000 cash. ([source](https://www.fincen.gov/news/news-releases/dealers-precious-metals-stones-or-jewels-required-establish-anti-money-0))

### `ACCT-184` — cayman_pfic_tax_trap (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT hold fractionalized physical art inside an offshore segregated portfolio company without automating annual PFIC QEF compliance for U.S. shareholders.
- **WHEN:** Structuring cross-border fractional art vehicles through Cayman Islands Segregated Portfolio Companies for U.S. investors.
- **WHY:** Offshore SPCs holding passive artwork trigger U.S. Passive Foreign Investment Company (PFIC) or CFC rules; without timely annual QEF elections and Form 8621 filings, gains face punitive excess-distribution ordinary tax rates plus IRS interest penalties.
- **PROOF:** Masterworks 2025 SEC Form 1-A (CIK 0001956601) discloses that each Series holds artwork via a segregated portfolio of Masterworks Cayman, SPC, causing it to be treated as a PFIC and/or CFC whose art-sale gains allocate PFIC/Subpart F income to shareholders absent protective elections. ([source](https://www.sec.gov/Archives/edgar/data/1956601/000149315225011207/partiiandiii.htm))

### `ACCT-185` — collectibles_capital_gains_ira_prohibition (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT market fine art or fractional collectibles as eligible for IRA custody or standard 15-20% long-term capital gains rates.
- **WHEN:** Pitching after-tax return comparisons or retirement-account suitability for art, rare coins, wine, and collectibles funds.
- **WHY:** Collectibles suffer a 28% statutory federal LTCG ceiling plus NIIT, and IRC § 408(m) disqualifies IRA purchases into immediate deemed distributions—destroying modeled after-tax compounding if founders assume standard equity tax treatment.
- **PROOF:** Fried Frank's Taxation of Collectibles memorandum documents that long-term gains on artworks, antiques, and collectibles face a 28% maximum federal capital gains rate (rather than standard preferential rates) and IRC § 408(m) treats any IRA acquisition of collectibles as an immediate taxable distribution. ([source](https://www.friedfrank.com/uploads/siteFiles/Publications/Zhang_TN_Taxation%20of%20Collectibles.pdf))

### `ACCT-186` — asc_926_content_impairment (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER reclassify or pull SVOD streaming originals from a platform or pivot distribution models without modeling immediate ASC 926-20 fair-value impairment write-downs.
- **WHEN:** Managing SVOD content libraries, rationalizing merged catalogs, or shifting content off owned DTC platforms
- **WHY:** Capitalized film and series costs carry unamortized balance-sheet value predicated on a specific 'predominant monetization strategy' (individual vs. group library); removing titles or altering monetization triggers immediate non-cash P&L impairment for the excess carrying value over discounted cash flows.
- **PROOF:** Under FASB ASC 926-20-35-12 / ASU 2019-02, Paramount Global recorded $2.37B (2023) and $1.12B (2024) in strategic programming impairments, Warner Bros. Discovery took $2B–$3.5B in content write-downs (plus $9.1B goodwill impairment), and Disney booked ~$1.5B in streaming content removal charges. ([source](https://ir.paramount.com/static-files/fa6ba7ec-196f-4d13-b8c1-bc9f80053c43))

### `ACCT-187` — irc_181_expiration_timing (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER pitch immediate Year-1 production-cost tax write-offs under IRC § 181 for U.S. films commencing principal photography after December 31, 2025.
- **WHEN:** Structuring U.S. film/TV private equity syndications and investor tax-shield cash flow projections
- **WHY:** Investors expecting an immediate Year-1 write-off against production spend face a 1–3 year deduction delay until commercial release ('placed in service') under § 168(k), blowing up promised after-tax IRR timelines.
- **PROOF:** IRC Section 181 (which allowed immediate expensing of up to $15M/$20M in production costs when incurred) expired for productions starting after Dec 31, 2025; fallback 100% bonus depreciation under IRC § 168(k) is deferred until the film is 'placed in service' (released). ([source](https://www.peasebell.com/insights/section-181-expired-film-production-2026/))

### `ACCT-188` — royalty_accrual_double_counting (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER book accrued music royalty receivables across multi-quarter lag periods without track-level cash-to-statement reconciliation against prior-period estimates
- **WHEN:** When preparing GAAP/IFRS financial statements or NAV updates for music funds receiving lagged foreign and PRO royalty statements
- **WHY:** Foreign collecting societies and sub-publishers remit royalties 6 to 18 months in arrears with opaque statement cutoffs; booking pipeline accruals without automated cash-application reversals double-counts the same royalty period and inflates reported NAV and adviser fees.
- **PROOF:** Hipgnosis Songs Fund RNS / Portfolio Adviser (March 18, 2024): a double-counting error in accrued revenue by investment adviser Hipgnosis Song Management forced an additional 7.6% reduction in Operative NAV from 92.08p to 85.02p per share on top of the Shot Tower valuation markdown. ([source](https://portfolio-adviser.com/hipgnosis-valuation-reduced-further-7-6-following-double-counting-error/))

### `ACCT-190` — returnable_consignment_reserves (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER recognize gross shipment value as earned cash or revenue on trade books sold on a returnable basis without booking an ASC 606 refund liability
- **WHEN:** When shipping physical frontlist or trade books to bookstores, wholesalers, or mass merchants under returnable trade terms
- **WHY:** Under ASC 606, shipments with a right of return cannot be recognized in full; publishers must record a refund liability and recovery asset, and small swings in return rates trigger multi-million-dollar operating-income hits and cash/credit clawbacks 6-12 months post-shipment.
- **PROOF:** ASC 606 refund liability accounting and Scholastic Corporation Form 10-K sensitivity disclosures showing a 1 percentage-point shift in its reserve-for-returns rate moves operating income by $2.4M (FY2020), $4.3M (FY2024), and $5.1M (FY2026). ([source](https://investor.scholastic.com/static-files/625d6a1c-8459-4bb2-a9a5-c684632e80fa))

### `ACCT-191` — unearned_advance_impairment (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER value capitalized unearned author advances on a publisher balance sheet as recoverable assets without strict historical earndown write-offs
- **WHEN:** When underwriting frontlist book advances or auditing prepaid royalty-advance assets on a publisher balance sheet
- **WHY:** Upfront advances sit on the balance sheet as assets until earned out, yet most frontlist books never earn out; once future recovery looks doubtful, accounting rules force immediate impairment write-offs directly against operating income.
- **PROOF:** Scholastic Corporation's FY2026 Form 10-K carries a $92.7M reserve against unearned royalty advances (up from $86.9M prior year); United States v. Penguin Random House trial evidence showed $250k+ advances (~2% of commercial books / ~1,200 titles/year) rely on rare blockbusters to subsidize widespread frontlist write-offs. ([source](https://investor.scholastic.com/static-files/625d6a1c-8459-4bb2-a9a5-c684632e80fa))

### `ACCT-194` — fleet_depreciation_accounting (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER underwrite shared micro-mobility unit economics on 12-to-18-month straight-line vehicle depreciation or "Ride Profit before Vehicle Depreciation" metrics.
- **WHEN:** When modeling scooter/e-bike payback periods, reporting unit margins to investors, or sizing fleet capex facilities.
- **WHY:** Presenting "Ride Profit" excluding depreciation hides physical attrition from vandalism, theft, and multi-rider fatigue; early consumer-grade fleets suffered sub-30-day average lifespans before reaching 3-to-6-month break-even, turning positive trip contribution margins into structural cash burn.
- **PROOF:** Quartz analysis of Louisville open-data trip records showed early Bird scooters averaged a 28.8-day lifespan versus 3-to-6-month break-even targets, while Bird's SEC S-1/10-K separated "Ride Profit before Vehicle Depreciation" from "Depreciation on revenue-earning vehicles" (modeled over 12-18 months) before its Dec 2023 Chapter 11 filing. ([source](https://qz.com/1561654/how-long-does-a-scooter-last-less-than-a-month-louisville-data-suggests))

### `ACCT-197` — childcare_ebitda_quality (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER underwrite trailing childcare center EBITDA or cost-of-services ratios without stripping out ERC and stabilization grants booked as opex offsets
- **WHEN:** Performing Quality of Earnings diligence or valuing multi-site childcare acquisitions off historical 2021-2024 financials
- **WHY:** Large childcare operators book government relief grants and Employee Retention Credits as direct reductions to 'Cost of services' rather than non-operating income, artificially depressing reported labor-to-revenue percentages and inflating apparent unit-level EBITDA that vanishes once grants expire.
- **PROOF:** KinderCare Learning Companies SEC Form S-1/10-K disclosures show government assistance, stabilization grants, and Employee Retention Credits (ERC) are recorded as direct offsets reducing 'Cost of services (excluding depreciation and impairment),' masking underlying 72%-83% run-rate cost ratios. ([source](https://www.sec.gov/Archives/edgar/data/1873529/000095017025043210/klc-20241228.htm))

### `ACCT-198` — section_179_recapture_cliff (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT elect full IRC Section 179 expensing on a debt-financed $200k-$500k 5-axis CNC without modeling multi-year >50% business-use continuity against customer churn.
- **WHEN:** When a machine shop claims upfront Section 179 expensing on high-capex CNC or additive equipment placed in service for an anchor program.
- **WHY:** If anchor-customer reshoring or order cuts drop active business use of the machine to 50% or less (or trigger liquidation) during its recovery period, Form 4797 Part IV recaptures the excess Section 179 deduction over MACRS as ordinary taxable income precisely when shop cash flow is distressed.
- **PROOF:** IRS Publication 946 & Form 4797 Part IV Section 179 recapture rules requiring >50% business use throughout the asset recovery period or triggering ordinary-income recapture of the excess deduction over standard MACRS. ([source](https://www.irs.gov/publications/p946))

### `ACCT-200` — reverse_factoring_liquidity_snapback (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER treat 90-to-120-day supplier payables backed by bank reverse-factoring facilities as permanent free working capital rather than short-term financial debt.
- **WHEN:** When funding low-margin facilities management growth by stretching subcontractor payment terms via bank Early Payment Facilities.
- **WHY:** Classifying reverse-factored supplier payables under trade creditors disguises true financial leverage and flatters operating cash flow. When fixed-price contract losses hit and credit confidence dips, banks pull the facility and suppliers demand cash upfront—instantly reversing working capital and forcing liquidation.
- **PROOF:** Carillion plc 2018 UK Parliamentary Joint Inquiry & NAO report: Carillion stretched suppliers to 120 days and classified ~£498 million in Santander Early Payment Facility bank debt as "other creditors," collapsing after an £845 million July 2017 contract profit warning. ([source](https://committees.parliament.uk/committee/164/work-and-pensions-committee/news/97957/carillion-used-its-suppliers-to-prop-up-failing-business-model/))

### `ACCT-203` — chargeback_guarantee_economics (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER value or underwrite an indemnified fraud/KYC guarantee business at software SaaS gross-margin multiples without pricing vertical-specific CTB (Chargebacks-to-Billings) loss ratios.
- **WHEN:** Pricing indemnification/chargeback-guaranteed onboarding or transaction-approval APIs across heterogeneous merchant verticals.
- **WHY:** Guarantee APIs function economically as short-duration insurance underwriters rather than 80%-margin software; a single attack wave or mix shift into high-chargeback verticals spikes the CTB ratio and permanently caps GAAP gross margins near ~52%.
- **PROOF:** Riskified Ltd.'s FY2024 and FY2025 Form 20-F filings report GAAP gross profit margins of 51%-52% ($344.6M FY2025 revenue) because net chargeback guarantee payouts sit in Cost of Revenue and fluctuate with high-risk verticals like Tickets & Travel. ([source](https://www.sec.gov/Archives/edgar/data/1851112/000185111226000007/rskd-20251231.htm))

### `ACCT-205` — special_purpose_entities_consolidation (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER rely on a formal bright-line minority equity threshold to deconsolidate a Special Purpose Entity without tracing whether the parent covertly backs that outside stake.
- **WHEN:** Structuring or auditing off-balance-sheet Special Purpose Entities (SPEs) that claim non-consolidation via minimum third-party equity tests.
- **WHY:** Numeric deconsolidation bright lines invite engineering around the legal form while retaining 100% of the economic downside through secret parent guarantees or side-letters; when asset values drop, hidden recourse collapses the parent's balance sheet all at once.
- **PROOF:** Enron (2001, DOJ filings and Feb 2002 Powers Report) formed Chewco Investments to buy out CalPERS in JEDI under accounting rules permitting SPE deconsolidation with a 3% outside equity stake, but secretly guaranteed Chewco's equity itself—invalidating off-balance-sheet treatment and forcing retroactive consolidation. ([source](https://www.justice.gov/archive/enron/exhibit/05-01/BBC-0001/Images/EXH010-02549.PDF))

### `ACCT-206` — mark_to_market_illiquid_contracts (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT apply mark-to-market revenue recognition to illiquid long-term commercial contracts by booking full estimated lifetime net profit on day one before cash arrives.
- **WHEN:** Valuing multi-year non-exchange-traded energy, infrastructure, or service contracts that lack observable market-clearing prices.
- **WHY:** Recognizing decades of projected margin upfront converts unverified internal discount-rate assumptions into immediate GAAP earnings, creating an unsustainable deal-origination treadmill where next quarter's profits require ever-larger speculative contracts to bury prior write-down risk.
- **PROOF:** After securing 1992 SEC approval for mark-to-market accounting on long-term energy and broadband contracts, Enron booked total estimated future net profits immediately upon signing—masking failing ventures such as broadband by originating newer deals until its 2001 collapse. ([source](https://medium.com/@PipelineProdigy/the-enron-scandal-a-data-driven-analysis-of-corporate-deception-and-its-modern-implications-74d5816f68d0))

### `ACCT-208` — goodharts_law_kpi_corruption (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER tie frontline compensation or executive scorecards to gross product-count cross-sell quotas without independent customer-consent and active-usage verification.
- **WHEN:** Designing sales incentives and investor-facing growth KPIs centered on increasing products per customer in retail financial services.
- **WHY:** Once an unverified volume metric becomes both the Wall Street valuation story and daily branch quota, Goodhart's Law corrupts internal dashboards into celebrating phantom account proliferation while accumulating massive UDAAP regulatory liability.
- **PROOF:** Wells Fargo built its corporate identity on maximizing the retail 'cross-sell' ratio of products per customer, driving employees to open millions of unauthorized accounts and culminating in $185 million in Sept 2016 CFPB/OCC/Los Angeles penalties and permanent elimination of retail sales goals in 2017. ([source](https://corpgov.law.harvard.edu/2017/04/22/lessons-learned-from-the-wells-fargo-sales-practices-investigation-report/))

### `ACCT-211` — sanctions_indirect_distribution (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER rely on third-party distributors or volume-licensing resellers to screen end-users under OFAC programs without end-user telemetry and reconciliation.
- **WHEN:** When selling software licenses, cloud seats, or incentive-backed volume deals through multi-tier foreign resellers or VARs.
- **WHY:** OFAC enforces civil sanctions on a strict-liability basis where multi-tier reseller invoices, aliases, and incentive programs obscure the true end-user, causing thousands of automated license activations in sanctioned regions (such as Crimea or Iran) even with zero intent by the U.S. parent.
- **PROOF:** Microsoft Corporation OFAC/BIS settlement (April 2023): Microsoft paid $2,980,265.86 to OFAC (part of a $3.3M joint resolution with BIS) for 1,339 apparent sanctions violations across Cuba, Iran, Syria, and Ukraine/Russia stemming from third-party distributors and resellers in volume licensing programs. ([source](https://ofac.treasury.gov/recent-actions/20230406))

### `ACCT-212` — sanctions_ma_integration (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER treat pre-acquisition purchase conditions and post-close compliance trainings as sufficient to halt a newly acquired foreign subsidiary's sanctioned sales.
- **WHEN:** When acquiring an overseas manufacturing or distribution subsidiary that historically transacted with embargoed jurisdictions like Iran.
- **WHY:** Local subsidiary managers incentivized by existing revenue streams routinely circumvent paper training by routing identical goods through transshipment hubs (such as UAE intermediaries) using falsified shipping paperwork, exposing the U.S. parent to strict civil liability unless physical audits and invoice controls are enforced immediately post-close.
- **PROOF:** Stanley Black & Decker, Inc. / Jiangsu Guoqiang Tools (GQ) OFAC settlement (March 2019): Paid $1,869,144 for 23 apparent ITSR violations after pre-acquisition diligence conditioned the deal on halting Iran sales and parent provided training, yet GQ secretly shipped power tools for 2 years via UAE intermediaries with falsified documents. ([source](https://ofac.treasury.gov/system/files/126/20190327_decker_1.pdf))

### `ACCT-213` — sanctions_foreign_subsidiaries (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER allow foreign subsidiaries of a U.S. parent to ship non-U.S.-origin goods to third-country intermediaries when any employee has reason to know of onward resale to Iran.
- **WHEN:** When a European or Turkish subsidiary sells hardware through local or Dubai/UAE trading companies that serve Iranian downstream buyers.
- **WHY:** Under the Iranian Transactions and Sanctions Regulations (ITSR), U.S.-owned or -controlled foreign entities are directly subject to U.S. prohibitions just like U.S. persons, and local knowledge that an intermediary distributor intends onward shipment to Iran triggers parent-level multi-million-dollar settlements even when zero goods touch U.S. soil.
- **PROOF:** Berkshire Hathaway Inc. OFAC settlement (October 2020): Paid $4,144,651 after its indirectly wholly owned Turkish subsidiary Iscar Turkey sold cutting tools to third-party Turkish distributors knowing they would be reshipped to an Iranian distributor; mirrored by Rice Lake Weighing Systems (August 2026, $60,764 settlement via Italian subsidiary Dini Argeo S.r.l. shipping through a UAE distributor). ([source](https://ofac.treasury.gov/media/48756/download?inline))

### `ACCT-217` — permanent_establishment_agency (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER rely on keeping formal contract execution or automated click-to-sign buttons in Ireland or a low-tax hub when local staff negotiate and close the commercial terms.
- **WHEN:** When an offshore principal sells SaaS, ads, or enterprise contracts into a European market using a local sales-support subsidiary.
- **WHY:** European supreme courts have shifted from formalistic signature tests to substance: if the local subsidiary habitually negotiates and decides customer contracts while the offshore parent's validation is routine or automatic, the local team constitutes a Dependent Agent PE subject to retroactive corporate tax, VAT, and up to 80% concealment penalties.
- **PROOF:** Ministre de l'Action et des Comptes publics c/ Société Conversant International Ltd (formerly ValueClick), French Conseil d'État No. 420174 (December 11, 2020): Ruled Irish digital company had a French PE via ValueClick France SARL despite automated Irish contract signatures, upholding 2008–2012 assessments of ~€4.4M VAT and ~€1.6M corporate income tax plus 80% activité occulte penalties. ([source](https://www.conseil-etat.fr/fr/arianeweb/CE/decision/2020-12-11/420174))

### `ACCT-219` — us_international_information_returns (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER assume the IRS must sue in federal district court before levying $10,000-to-$60,000 annual Form 5471 penalties on omitted foreign corporations.
- **WHEN:** When a U.S. founder, officer, director, or 10%+ shareholder misses or late-files Form 5471 for a controlled or foreign corporation.
- **WHY:** Under IRC § 6038(b), each missing Form 5471 carries an automatic $10,000 initial penalty plus $10,000 per 30-day continuation period (capped at $50,000, totaling $60,000/yr per form), and the D.C. Circuit reversed the Tax Court to hold the IRS can administratively assess and collect these penalties via liens and levies without prior judicial action.
- **PROOF:** Farhy v. Commissioner, 160 T.C. 399 (2023), rev'd, 100 F.4th 223 (D.C. Cir. 2024): D.C. Circuit overturned the Tax Court's 2023 taxpayer victory, holding the IRS holds statutory authority to administratively assess IRC § 6038(b) $10,000 initial and up to $50,000 continuation penalties ($60,000/yr per missing Form 5471). ([source](https://law.justia.com/cases/federal/appellate-courts/cadc/23-1179/23-1179-2024-05-03.html))

### `ACCT-221` — us_pfic_foreign_funds (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER buy non-U.S.-domiciled ETFs, mutual funds, or foreign pooled funds as a U.S. person without making a timely QEF or Mark-to-Market election.
- **WHEN:** When a U.S. expat or founder invests surplus cash through a foreign brokerage into UCITS ETFs or local mutual funds.
- **WHY:** Under IRC § 1291, 100% of any sale gain—plus distributions exceeding 125% of the prior 3-year average—is thrown back ratably across every holding day and taxed at the highest historical ordinary income tax bracket (up to 39.6%+) rather than capital gains rates, topped with daily-compounding interest charges and per-fund Form 8621 compliance costs that can wipe out returns.
- **PROOF:** IRC § 1291 & Form 8621 Excess Distribution Regime (Form8621.com / Hodgen Law practitioner postmortems): Default PFIC taxation applies peak historical ordinary rates plus daily compounded interest across multi-year holding periods, with portfolios of dozens or 207+ foreign funds generating massive Section 1291 tax-plus-interest and accounting bills. ([source](https://form8621.com/about-pfics/pfic-taxation/section-1291-taxation/))

### `ACCT-226` — related_party_earnings_laundering (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT rely on unqualified audit opinions or reported net income when a complex multi-hundred-subsidiary conglomerate uses a micro audit firm
- **WHEN:** WHEN an enterprise with hundreds of subsidiaries, thousands of related-party deals, and rapid CFO turnover retains a tiny local auditor with junior signing partners
- **WHY:** Under-resourced micro-firms lack the forensic capacity or independence to trace cross-border shell transfers, allowing impaired assets to be shifted from listed subsidiaries to undisclosed private promoter entities and written off outside public income statements.
- **PROOF:** Adani Group (2023): Adani's 7 key listed entities had 578 subsidiaries and 6,025 FY22 related-party transactions while Adani Enterprises cycled through 5 CFOs in 8 years; auditor Shah Dhandharia had 4 partners, 11 employees, INR 32,000 ($435) monthly rent, and 23–24-year-old signing partners, missing an undisclosed Singapore asset transfer immediately impaired off-book. ([source](https://hindenburgresearch.com/adani/))

### `ACCT-228` — cash_confirmation_and_escrow_fraud (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER accept cash balance confirmations routed through an external trustee or intermediary instead of direct depositary-bank verification
- **WHEN:** WHEN >50% of reported group profit originates from opaque third-party acquirers whose cash purportedly sits in offshore trustee escrow accounts
- **WHY:** Interposing a trustee breaks the auditor's direct confirmation chain, letting fraudsters forge balance letters to mask non-existent TPA revenue while core regulated units lose €740M; a single direct inquiry to the named banks vaporizes 25% of the balance sheet overnight.
- **PROOF:** Wirecard AG (2020): Three TPAs accounted for €541M (~50%) of revenue and >90% of profits in 2016–2017, yet sent Wirecard only €85M cash while receiving €250M credit; when EY directly checked Philippine banks BDO and BPI in June 2020, €1.9B (~25% of assets) proved nonexistent, exposing €740M in ex-Asia losses and triggering a €3.5B insolvency. ([source](https://leap.luiss.it/wp-content/uploads/2022/09/WP5.21-The-Wirecard-scandal-and-the-role-of-Bafin.pdf))

### `ACCT-231` — mark_to_model_and_earnings_quality (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER treat Day-1 present-value gains on illiquid multi-variable long-term derivatives as recurring cash-equivalent operating earnings
- **WHEN:** WHEN a leveraged firm earns <7% pre-tax ROIC, trades at 6–10x book, books merchant gains above the line, and shifts losses into discontinued operations
- **WHY:** Mark-to-model accounting on 15-year illiquid contracts with 4–6 volatile inputs lets executives manufacture instant bonus-driving paper income that auditors cannot disprove, while undisclosed equity "make-good" guarantees to offshore SPEs turn asset write-downs into fatal dilution spirals.
- **PROOF:** Enron Corp. (2000–2001): Jim Chanos shorted Enron in Nov 2000 after spotting mark-to-model front-loading on 15-year power/weather contracts, GAAP matching violations (gains booked above the line vs. losses dumped in discontinued ops), pre-tax ROIC of ~6%–7% below cost of capital vs. 6–10x book valuation, and undisclosed stock "make-good" guarantees to Raptor offshore entities. ([source](https://www.businessinsider.com/qa-with-jim-chanos-part-iii-the-fall-of-enron-2010-4))

### `ACCT-237` — irc_6672_bankruptcy_survival (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER rely on superior's orders, secured lender shutdown threats, corporate bankruptcy stays, or personal Chapter 7/11 bankruptcy to escape §6672 payroll tax liability.
- **WHEN:** When an operating business faces liquidity distress and executives debate paying net wages under lender covenants or filing corporate/personal bankruptcy.
- **WHY:** The IRS need not pursue the employer first and corporate automatic stays do not shield officers; paying net wages hoping future revenue covers taxes, obeying a boss under threat of termination, or yielding to creditor coercion all satisfy §6672 'willfulness,' and the resulting 100% penalty is statutory non-dischargeable tax debt in personal Chapter 7/11 bankruptcy.
- **PROOF:** Per 11 U.S.C. §§523(a)(1)(A), 507(a)(8)(C) and United States v. Sotelo, 436 U.S. 268 (1978), plus Howard v. United States, 711 F.2d 729 (5th Cir. 1983), Kalb v. United States, 505 F.2d 506 (2d Cir. 1974), and La Salle v. U.S. Dept. of Treasury, 832 F.2d 390 (7th Cir. 1987), TFRP survives personal bankruptcy and is not excused by firing threats or lender coercion. ([source](https://www.wieb.uscourts.gov/sites/default/files/chambers/svk/LouJones/lj12.9.08outline.pdf))

### `ACCT-178` — tax_data_privacy_7216 (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT transmit taxpayer return data to third-party AI copilots or offshore preparers without a standalone IRC § 7216 written consent.
- **WHEN:** Deploying generative AI tax workflows or offshoring Form 1040 preparation to cut seasonal labor costs.
- **WHY:** Unlike general B2B SaaS NDAs, § 7216 contains no automatic exception for 'enterprise AI' or anonymized prompts, and return preparation cannot be conditioned on signing consent—exposing preparers to criminal misdemeanor prosecution and FTC Safeguards Rule enforcement.
- **PROOF:** Under Treas. Reg. § 301.7216-1(b)(5) and Rev. Proc. 2013-14, sending client data to external AI platforms (even no-training enterprise tiers) or overseas preparers without explicit, non-conditioned prior consent naming the vendor violates IRC § 7216 (criminal misdemeanor: up to 1 year prison/$1,000 fine) and § 6713 ($250/disclosure, up to $10,000/yr). ([source](https://www.cpajournal.com/2025/08/26/considerations-for-tax-return-preparers-outsourcing-overseas/))

### `ACCT-210` — retail_unit_economics_pos_fabrication (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** NEVER trust rapid post-IPO retail unit-economics or POS logs solely because internal receipts reconcile, without out-of-band physical store-throughput verification.
- **WHEN:** Underwriting or auditing hyper-growth consumer retail chains whose growth narrative rests on store-level order volume and promotional coupon loops.
- **WHY:** Closed-loop dummy transactions paired with promotional coupons generate internally consistent POS databases and cash movements that pass automated ledger reconciliation; only physical, out-of-band observation of customer traffic and items served breaks the fabrication.
- **PROOF:** Following its 2019 NASDAQ IPO, Luckin Coffee fabricated RMB 2.12 billion ($310 million) in sales via dummy orders, fake coupons, and inflated store metrics—exposed by Muddy Waters' Jan 2020 89-page report on items per store and daily customers, leading to a Dec 2020 $180M SEC penalty and Chapter 11 restructuring. ([source](https://www.mdpi.com/1911-8074/17/11/514))

### `ACCT-223` — channel_check_forensics (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT rely on sequential app order-ID deltas to estimate store sales volume without physical counter observation
- **WHEN:** WHEN an app-first retailer switches order pickup IDs from +1 increments to random skips right after analysts begin scraping daily counts
- **WHY:** Management can inject synthetic gaps between opening and closing three-digit pickup numbers to fool remote order-ID trackers, inflating apparent daily store volume by 72% (34–232 phantom orders/day) while actual store traffic stagnates.
- **PROOF:** Luckin Coffee (2020): 92 full-time and 1,418 part-time staff recorded 11,260 hours of video across 981 store-days (620 stores), proving Luckin inflated items/store/day by 69% in 3Q19 (444 vs. 263) and 88% in 4Q19 (483–506 vs. 263) after changing pickup IDs on Nov 23, 2019 to skip randomly (avg 106 phantom orders/day across 151 tracked store-days). ([source](https://cdn.gmtresearch.com/public-ckfinder/Short-sellers/Unknown%20author/Luckin%20Coffee_Anonymous.pdf))

### `ACCT-225` — expense_round_tripping (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT treat sudden above-line marketing spend spikes as real customer acquisition without third-party broadcast tracking verification
- **WHEN:** WHEN a cash-burning issuer reports a sudden inflection to store-level profit alongside unexplained non-broadcast advertising surges
- **WHY:** Management can overstate below-store-level marketing invoices to push cash out through media intermediaries and recycle nearly identical sums back as phantom store revenue, fabricating unit profitability while masking 24.7%–28% store-level operating losses.
- **PROOF:** Luckin Coffee (2020): CTR Market Research broadcast tracking showed Luckin's 3Q19 Focus Media ad spend was RMB 46M (12% of the RMB 382M reported, a RMB 336M overstatement), nearly matching its RMB 397M overstated 3Q19 store-level operating profit (RMB 186M reported vs. -RMB 210.9M real). ([source](https://cdn.gmtresearch.com/public-ckfinder/Short-sellers/Unknown%20author/Luckin%20Coffee_Anonymous.pdf))

## Tier A — Empirical Failure Modes & Postmortems (30)

### `ACCT-144` — factoring_concentration_cap_cliff (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:monte_carlo_quant`)
- **DON'T:** NEVER model working-capital availability as proportional to gross accounts receivable growth when single-customer sales exceed the factor's concentration cap
- **WHEN:** Financing fast-growing B2B suppliers through factoring or ABL facilities with 20%–30% single-debtor concentration limits
- **WHY:** Landing an anchor enterprise customer often pushes that single buyer above the 30% concentration ceiling, causing every dollar above the cap to be excluded from the eligible borrowing base. The supplier must fund raw materials and fulfillment costs for the large order upfront while receiving zero incremental factoring liquidity, inducing a cash crunch during rapid top-line expansion.
- **PROOF:** Standard commercial factoring agreements enforce single-debtor concentration caps (e.g., 30% of ledger), automatically stripping excess exposure (such as 20% of total AR when one customer reaches 50% of sales) as ineligible for cash advances. ([source](https://fundingsolutions.co.uk/finance-guides/guides/invoice-finance-concentration-limit/))

### `ACCT-238` — irc_1202_redemption_traps (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER execute corporate share buybacks exceeding $10,000 and 2% (individual 4-year window) or 5% of total stock value (company-wide 2-year window) near a QSBS issuance.
- **WHEN:** Within 2 years before/after issuing stock to a shareholder or related person (§§267(b)/707(b)), or 1 year before/after any new QSBS grant.
- **WHY:** IRC §1202(c)(3) and Treas. Reg. §1.1202-2 aggregate small redemptions across the testing windows regardless of benign intent; crossing the de minimis safe harbor retroactively strips QSBS exclusion from the entire newly issued block—even for unrelated hires or investors—unless contemporaneously documented under a narrow termination, death, disability, or divorce exception.
- **PROOF:** Per Galek Tax Law analysis of IRC §1202(c)(3)(A)-(B) and Treas. Reg. §1.1202-2 (Aug. 11, 2026), three separate 1% buybacks aggregate to breach the 2% de minimis limit over the 4-year (±2 year) individual window, and a >5% buyback from an unrelated investor within ±1 year disqualifies the entire block of newly issued shares. ([source](https://galek.tax/insights/tax-planning/qsbs-redemption-risks))

### `ACCT-239` — irc_1202_rate_and_state_traps (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER assume a 3-year or 4-year post-July 4, 2025 QSBS exit taxes the non-excluded slice at 20% LTCG rates, or that California conforms to §1202 exclusions.
- **WHEN:** When modeling post-tax founder proceeds on a sub-5-year C-corp exit, LLC-to-C-corp conversion, or California-resident equity sale.
- **WHY:** IRC §1(h)(7) taxes the non-excluded portion of 50% (3-year) or 75% (4-year) QSBS gains at a 28% statutory maximum plus 3.8% NIIT (31.8% vs 23.8% standard LTCG); additionally, pre-conversion LLC/S-corp built-in appreciation is locked out of §1202 via FMV basis under §1202(i), exceeding the $15M annual issuer cap sets future-year exclusion to zero, and California completely ignores §§1202 and 1045.
- **PROOF:** Per Madras Accountancy analysis of post-July 4, 2025 IRC §1202 tiered rules and IRC §1(h)(7), selling QSBS with an $8,000,000 gain at Year 3 (50% exclusion) taxes the unexcluded $4,000,000 at 31.8% (28% + 3.8% NIIT) for $1,272,000 federal tax (15.9% effective rate vs 0% at Year 5), while California taxes 100% of the gain. ([source](https://madrasaccountancy.com/blog-posts/qsbs-and-the-qualified-small-business-stock-exclusion))

### `ACCT-108` — irs_transcript_reconciliation (`DIAMOND-S3` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT rely on IRS Get Transcript records pulled on or before April 15 as a complete inventory of your third-party tax filings.
- **WHEN:** When reconciling W-2s, 1099s, and other IRS-reported income documents ahead of the April 15 US tax filing deadline.
- **WHY:** IRS account transcripts are typically still incomplete on April 15 and only become reasonably complete by mid-summer, causing premature reliance to miss late-posted forms and trigger underreporting notices.
- **PROOF:** HN veteran sokoloff in "IRS audits poorest families at five times the rate for everyone else" (id=32430032), noting they check irs.gov/individuals/get-transcript annually but find it incomplete on April 15 until mid-summer. ([source](https://news.ycombinator.com/item?id=32430032))

### `ACCT-204` — special_audit_scope_limitations (`DIAMOND-S3` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** NEVER treat an auditor's scope limitation or inability to verify third-party data as affirmative evidence that balance-sheet fraud does not exist.
- **WHEN:** Interpreting forensic or special audit findings where counterparties withhold underlying records, bank data, or transaction trails.
- **WHY:** Management routinely exploits the linguistic gap between 'insufficient evidence to confirm' and 'evidence of forgery' to buy time with boards and markets. Data opacity at material third-party partners is itself an acute solvency risk rather than a neutral technicality.
- **PROOF:** When KPMG's April 27-28, 2020 special audit stated it could not verify Wirecard's 2016–2018 third-party acquiring (TPA) revenues or escrow balances because third parties withheld data, Wirecard management spun the report as finding no evidence of balance sheet forgery less than two months before insolvency. ([source](https://wirecard.com/wp-content/uploads/2021/01/AH_2020_04_28_KPMG-report.pdf))

### `ACCT-143` — factoring_dilution_contra_setoff (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:monte_carlo_quant`)
- **DON'T:** NEVER advance standard 80%–90% factoring rates on gross invoice face value without subtracting contra-account payables and stressing historical non-cash dilution rates
- **WHEN:** Underwriting B2B invoice factoring in industries with reciprocal buyer-supplier relationships, rebates, freight claims, or high return rates
- **WHY:** When an account debtor is also a vendor to the factoring client (a contra-account), the debtor can legally offset what it owes against unpaid payables during distress. Combined with non-cash dilution from returns and chargebacks, net collected cash drops below the advanced principal, wiping out the 10%–20% reserve and leaving the factor with worthless recourse claims against a cash-starved client.
- **PROOF:** Commercial factoring risk benchmarks demonstrate that standard 20% reserve buffers (80% advance rates) are exhausted when reciprocal contra-account setoffs and non-cash dilution (returns, allowances, disputes) reduce realized collections below advanced cash plus fees. ([source](https://gatewaycfs.com/legal-risk/))

### `ACCT-095` — private_equity_return_audit (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER accept private equity fund return metrics in fundraising proposals without independently auditing the underlying calculation methodology.
- **WHEN:** Auditing or underwriting a private equity fund offering memorandum or pension allocation proposal before committing LP capital.
- **WHY:** Fund managers can present calculated return figures that distort true economic performance; relying on unverified GP-reported numbers leads institutional allocators and pensions to lock capital into subpar funds under false return assumptions.
- **PROOF:** Warren Buffett (via The Long-Term Investor, 'Private Equity Firms Are Typically Very Dishonest [part 1]') notes having reviewed numerous private equity fund proposals whose returns were not calculated in a manner he would regard as honest. ([source](https://www.youtube.com/watch?v=r3_41Whvr1I))

### `ACCT-096` — pension_valuation_mark_to_market (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT allocate pension or institutional funds to illiquid alternative assets in order to avoid marking portfolios down during market panics.
- **WHEN:** Evaluating private equity or alternative asset allocations for a public or institutional pension fund during or ahead of market downturns.
- **WHY:** Valuation leniency only conceals economic losses on financial statements without reducing underlying asset risk, causing trustees to over-allocate to illiquid holdings for cosmetic accounting stability rather than genuine intrinsic value.
- **PROOF:** Charlie Munger (via The Long-Term Investor, 'Private Equity Firms Are Typically Very Dishonest [part 1]') criticizes pension investments favored because managers 'don't have to mark it down as much as it should be in the middle of the panics,' calling leniency in marking a silly reason to buy. ([source](https://www.youtube.com/watch?v=r3_41Whvr1I))

### `ACCT-097` — fund_fee_structure_forensics (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER commit institutional capital to a 10-year lock-up fund paying 1% to 1.5% annual AUM fees regardless of investment performance.
- **WHEN:** Reviewing limited partnership agreements (LPAs) for multi-billion-dollar private funds with decade-long capital lock-ups.
- **WHY:** Guaranteed management fees on locked-up AUM decouple the general partner's compensation from actual investment outcomes, creating a one-sided contract where the manager collects tens or hundreds of millions annually even while delivering poor returns.
- **PROOF:** Warren Buffett (via The Long-Term Investor) calculates that a 1% fee on $1B yields $10M/year and 1.5% on a $10B fund locked up for 10 years secures generational wealth for the GP even if they are 'the dumbest investor in the world.' ([source](https://www.youtube.com/watch?v=r3_41Whvr1I))

### `ACCT-099` — buyout_leverage_supply_underwriting (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER underwrite private equity buyout funds using historical 10-to-20-year-old return assumptions when $1T+ of committed capital is leveraged 2-for-1.
- **WHEN:** Forecasting expected returns and acquisition multiples for leveraged private buyout funds in crowded capital markets.
- **WHY:** When trillions in leveraged buying power compete for a constrained pool of businesses genuinely for sale, acquisition prices get bid up and leverage amplifies downside risk, invalidating return models extrapolated from less competitive eras.
- **PROOF:** Warren Buffett (via The Long-Term Investor) warns that ~$1T of committed equity leveraged 2-for-1 creates ~$3T of buying power chasing the subset of a ~$30T+ U.S. market actually for sale, fundamentally worsening deal supply-demand versus 10–20 years prior. ([source](https://www.youtube.com/watch?v=r3_41Whvr1I))

### `ACCT-104` — tax_audit_defense_liability (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT rely on consumer tax software audit-defense promises to cover IRS challenges against deductions or write-offs you entered yourself.
- **WHEN:** Claiming itemized or business write-offs in self-service tax software based on vendor marketing about audit protection.
- **WHY:** Fine print in consumer tax software limits vendor responsibility strictly to calculation bugs or math errors in the software itself; because deduction validity rests solely on what the user entered, the software will not defend disputed write-offs in an IRS audit.
- **PROOF:** Practitioner jjeaff on HN ("Launch HN: Keeper Tax (YC W19)") warning that tax software fine print only covers audits triggered by software math errors or bugs while deductions depend entirely on user-entered data. ([source](https://news.ycombinator.com/item?id=19283990))

### `ACCT-105` — financial_data_privacy_vendor_vetting (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT connect full bank or purchase transaction histories to a paid tax tool whose terms only say it has "no plans at the moment" to monetize data instead of explicitly banning mining or resale.
- **WHEN:** Onboarding onto automated expense-scanning or tax-writeoff software that requests continuous access to personal purchase histories.
- **WHY:** A non-binding statement that a vendor has no current plans leaves the door open to future data mining or resale of granular purchase histories, exposing sensitive personal financial behavior even though the customer is already paying for the service.
- **PROOF:** Practitioner kelnos on HN ("Launch HN: Keeper Tax (YC W19)") refusing to share full purchase history with a paid tax-writeoff startup unless it explicitly commits never to mine or sell that data. ([source](https://news.ycombinator.com/item?id=19283990))

### `ACCT-107` — tax_saas_cashflow_pricing (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT price a standalone tax-tracking SaaS solely as an annual April lump sum when you have no off-season follow-on products.
- **WHEN:** Designing subscription billing for a tax-writeoff or filing-support product without year-round ancillary revenue streams.
- **WHY:** Concentrating all revenue into a single April annual charge starves the company of operating cash flow for the rest of the year and forfeits revenue from customers who drop out mid-year before ever using the compiled data.
- **PROOF:** Practitioner kelnos on HN ("Launch HN: Keeper Tax (YC W19)") explaining why $10/month beats $120/year paid in April for cash flow and keeping fees from mid-year cancellations when no follow-on products exist. ([source](https://news.ycombinator.com/item?id=19283990))

### `ACCT-115` — cloud_datacenter_physical_audit_tours (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT promise or attempt to arrange a physical datacenter tour of a hyperscale cloud provider like AWS to satisfy a client's compliance audit.
- **WHEN:** When a prospective enterprise client's compliance team demands physical facility inspections for workloads hosted on public cloud infrastructure.
- **WHY:** Hyperscale providers like AWS will flatly reject physical tour requests, and failing to align expectations beforehand leads client security teams to suspect concealment and stall or jeopardize the contract.
- **PROOF:** HN veteran oliwarner in "Our security auditor is an idiot (2011)" (id=36382456), describing bending over backwards for a client inspecting low-grade PII only to be refused by AWS and accused of hiding something until high-level meetings explained AWS's third-party certifications. ([source](https://news.ycombinator.com/item?id=36382456))

### `ACCT-118` — shared_cdn_ip_allowlisting (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT allowlist the entire IP address range of a shared multi-tenant CDN or edge provider to satisfy a vendor's infrastructure migration request.
- **WHEN:** When a third-party vendor moves behind a shared edge network like Cloudflare and asks your security team to whitelist all provider IPs.
- **WHY:** Allowlisting a shared CDN's entire IP space punches a blanket hole for every unrelated tenant sharing those edge nodes, nullifying IP-based network access controls across your security platform.
- **PROOF:** HN veteran ocdtrekkie in "Our security auditor is an idiot (2011)" (id=36382456), noting a vendor moving to Cloudflare asked to whitelist Cloudflare's entire IP set on their security platform and had to be refused. ([source](https://news.ycombinator.com/item?id=36382456))

### `ACCT-125` — payfac_graduation_volume_threshold (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT build full in-house PayFac compliance infrastructure below $50M annual payment volume, nor remain on ~3% managed aggregators past $100M GPV.
- **WHEN:** When a vertical SaaS platform chooses between managed payment facilitation (e.g., Stripe Connect), white-label PayFacs, and full in-house PayFac licensing.
- **WHY:** Below $50M GPV, fixed sponsor-bank underwriting, risk staff, and PCI/AML compliance expenses exceed incremental basis-point spreads; conversely, delaying PayFac graduation past $100M GPV surrenders ~50 bps of pure-profit payment spread to the upstream aggregator.
- **PROOF:** Apideck and Fractal Software's embedded-payments unit-economics analysis establishes that in-house PayFac registration (50-100 bps net) requires >=$50M annual GPV to justify compliance overhead, while routing $100M/year through managed PayFac rails forfeits ~$500,000/year in gross margin. ([source](https://www.apideck.com/blog/embedded-finance-vertical-saas))

### `ACCT-126` — embedded_accounting_reconciliation_gap (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT layer embedded payments, MCA loan deductions, tips, and payroll onto a vertical SaaS product without automated line-item general-ledger (GL) reconciliation.
- **WHEN:** When a vertical SaaS platform bundles multiple embedded financial flows (card settlements, tips, tax withholdings, daily loan sweeps) for SMB operators.
- **WHY:** Netted multi-rail payouts break merchant bookkeeping when disconnected from QuickBooks/Xero ledgers, forcing operators back to manual three-system CSV exports—turning intended financial lock-in into higher support overhead and bookkeeping-driven churn.
- **PROOF:** Apideck's analysis (citing Open Ledger and Toast's xtraCHEF/Restaurant365 stack) reports platforms closing the embedded accounting loop earn 38% higher ARPU and 20% higher LTV, while Roofstock's Stessa Cash Management saw 3.5x higher retention once bookkeeping was integrated. ([source](https://www.apideck.com/blog/embedded-finance-vertical-saas))

### `ACCT-141` — wip_percent_complete_ebitda_distortion (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER close an acquisition of a project-based contractor or AEC firm on trailing-12-month EBITDA without auditing Work-in-Progress (WIP) schedules, unapproved change orders, and retainage conversion.
- **WHEN:** When acquiring or rolling up architecture, engineering, construction (AEC), or specialty trades businesses using percentage-of-completion accounting.
- **WHY:** Aggressive cost-to-complete assumptions and unapproved change orders pull forward paper EBITDA into the trailing period while trapping cash in underbillings and retainage; post-close project margin fade triggers immediate earnings write-downs and cash shortfalls.
- **PROOF:** Auxo Capital Advisors AEC QoE diligence analysis documents how premature percentage-of-completion revenue recognition, speculative change orders, and slow retainage collection inflate trailing EBITDA and force post-LOI price re-trades, margin write-downs, or working capital peg adjustments. ([source](https://auxocapitaladvisors.com/aec-quality-of-earnings-qoe/))

### `ACCT-149` — clawback_working_capital_squeeze (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER pay sub-affiliates or paid-media invoices faster than your downstream advertiser locking window closes without holding rolling clawback reserves
- **WHEN:** When running a lead-gen network or performance aggregator that arbitrages traffic from sub-publishers or ad networks into enterprise advertisers
- **WHY:** Advertiser locking/audit windows run 30-90 days with explicit post-lock offset and refund clawback clauses; paying publishers or Google Ads upfront creates an asymmetric cash-flow trap where a single traffic-quality clawback wave wipes out liquidity and breaches credit covenants
- **PROOF:** Affiliate locking windows span 30-90 days with explicit clawback/offset deductions against future payouts, while regulatory fines and chargeback spikes force networks to impose rolling reserves and tighten downstream publisher terms to avoid liquidity crises ([source](https://adcrime.com/playbook))

### `ACCT-150` — royalty_net_sales_leakage (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER use an open-ended 'Net Sales' royalty base without an exhaustive deduction cap, zero-discount bundling rules, and arm's-length affiliate pricing
- **WHEN:** Structuring percentage-of-revenue royalties across wholesale, SaaS/hardware bundles, or multi-entity corporate distribution networks
- **WHY:** Self-reporting licensees systematically classify promotional discounts, co-op advertising, internal handling, and anticipated return reserves as 'Net Sales' deductions—or allocate zero value to licensed IP inside product bundles—silently shrinking the royalty base by double-digit percentages.
- **PROOF:** Empirical royalty-audit data compiled by Stout and Modus Alliance shows 85% to 90% of audited licensees underreport royalties, with formal audits recovering an average of 10% to 25% (up to 30%) of previously reported royalties—frequently caused by unauthorized promotional allowances, bundled free-goods allocation, and below-market affiliate transfers. ([source](https://www.stout.com/en/insights/article/auditing-self-reporting-agreements))

### `ACCT-189` — royalty_incontestability_timebar (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER sign a label or publishing deal with a 1-to-2-year royalty incontestability clause lacking a fraud/manifest-error tolling carve-out and fee-shifting threshold
- **WHEN:** When executing recording, distribution, or publishing administration contracts with multi-year recoupment horizons
- **WHY:** Artists rarely audit while unrecouped in years 1-3; once a 1- or 2-year incontestability bar lapses, historical misallocations of foreign streaming receipts or uncredited advances become legally unrecoverable even if later discovered.
- **PROOF:** UpSound Music Business Glossary (Accounting & Audit Rights): record and publishing contracts issue semi-annual statements (60-90 days post June 30 / Dec 31) paired with incontestability windows that bar challenges after 1-3 years unless extended to 3+ years with 5%-10% underpayment fee-shifting. ([source](https://upsound.org/en/glossary/audit-rights/))

### `ACCT-209` — channel_stuffing_circular_buy_sell (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER recognize interim profit on component 'buy-sell' transfers to contract manufacturers when the originating firm expects to repurchase finished products.
- **WHEN:** Auditing B2B component sales to third-party contract assemblers or manufacturing partners near quarterly close.
- **WHY:** Standalone invoices and legal title transfers make circular component shipments look like genuine external revenue, concealing that economic risk never left the firm and future periods must absorb inflated buyback costs.
- **PROOF:** Per Toshiba's 2015 Independent Investigation Committee report, Visual Products and PC divisions inflated earnings during the ¥224.8 billion ($2 billion) 2008–2015 misstatement using 'carry-over' expense deferrals and 'buy-sell' channel-stuffing transactions to book artificial short-term margin. ([source](https://riskhub.org/blogs/the-toshiba-accounting-scandal))

### `ACCT-214` — sanctions_services_travel (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER permit foreign subsidiary engineers to perform warranty repairs, software support, or field maintenance on legacy equipment in sanctioned countries after acquisition.
- **WHEN:** When integrating an acquired foreign industrial supplier whose pre-acquisition installed base includes machines located in Iran or other embargoed states.
- **WHY:** Teams often focus exclusively on blocking new product shipments while forgetting that sending engineers or spare parts to service pre-existing machines constitutes prohibited exportation of services; however, immediate voluntary self-disclosure and firing non-compliant managers drastically compresses penalties.
- **PROOF:** Kollmorgen Corporation / Elsim Elektroteknik Sistemler OFAC settlement (February 2019): Settled 6 apparent ITSR violations for $13,381 after Turkish subsidiary Elsim employees traveled to Iran post-acquisition to service machines and supply parts, with penalty mitigated by swift voluntary self-disclosure and terminating responsible management. ([source](https://ofac.treasury.gov/recent-actions/20190207))

### `ACCT-216` — corporate_tax_residency_cmc (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER assume a foreign operating company with valid local incorporation and Dutch/EU directors stays non-UK resident if a single UK-based principal negotiates core deals unilaterally.
- **WHEN:** When a founder or dominant shareholder relocates to the UK while retaining de facto veto or deal-making authority over an existing European holding entity.
- **WHY:** Tax tribunals look past corporate org charts to who actually negotiates and decides strategic share sales and financing; once a dominant shareholder in the UK bypasses formal board deliberation to cut deals on the company's behalf, corporate residency migrates into the UK.
- **PROOF:** Laerstate BV v HMRC [2009] UKFTT 209 (TC) (2009): Dutch-incorporated company used by investor Dieter Bock for Lonrho plc share transactions was ruled UK tax resident because Mr. Bock exercised central management and control from the UK outside formal Dutch governance. ([source](https://www.casemine.com/commentary/uk/laerstate-bv-v-revenue-%26-customs-2009%3A-central-management-and-control-determines-corporate-residency-in-the-uk/view))

### `ACCT-240` — irc_280g_golden_parachute (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER let change-in-control compensation equal or exceed 3x a disqualified individual's 5-year Base Amount, nor ignore IRC §280G/§4999 in non-US parent M&A deals.
- **WHEN:** When structuring accelerated equity vesting, deal bonuses, or severance in any corporate M&A or 1/3-gross-asset sale involving US-taxpayer executives.
- **WHY:** Crossing the 3x Base Amount cliff converts ALL parachute payments above 1x Base Amount (not just the slice above 3x) into 'excess parachute payments' hit by a 20% non-deductible §4999 excise tax on the recipient plus total §280G corporate deduction loss; foreign corporations (§7701(a)(5)) with zero US deductions still expose US-taxpayer officers or 1% shareholders to the 20% excise tax.
- **PROOF:** Per Sullivan & Cromwell LLP analysis of IRC §§280G/4999 (Journal of Compensation and Benefits, July/Aug. 2017), a $100 Base Amount with $500 in CIC payments exceeds the $300 (3x) threshold and makes $400 (all excess over 1x) an excess parachute payment—triggering an $80 (20%) excise tax—and applies to foreign corporations with US-taxpayer DIs. ([source](https://www.sullcrom.com/SullivanCromwell/_Assets/PDFs/General/Friestedt_Journal_Compensation_Benefits_July_August_2017.pdf))

### `ACCT-102` — tax_software_upsell_avoidance (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT pay an online tax software W-2 import convenience upsell without first choosing manual entry to check if registered-employer auto-fetch triggers anyway.
- **WHEN:** Filing taxes on a web-based consumer tax platform that displays popups charging an extra convenience fee to import W-2 forms.
- **WHY:** Web tax platforms use repeated convenience popups to upsell W-2 importing even when selecting manual entry still connects to registered employers and auto-populates the exact same W-2 information, causing filers to pay unnecessarily.
- **PROOF:** Practitioner nickpsecurity on HN ("Launch HN: Keeper Tax (YC W19)") recounting how H&R Block's free online tax filing repeatedly pushed a paid W-2 import popup, yet selecting manual entry still automatically pulled W-2 data from registered employers at no charge. ([source](https://news.ycombinator.com/item?id=19283990))

### `ACCT-117` — datacenter_cable_color_segregation (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** NEVER patch a server in a physically segregated security network using an Ethernet cable color assigned to a different network zone.
- **WHEN:** When cabling or maintaining multi-tenant or air-gapped datacenter racks governed by strict network-isolation compliance controls.
- **WHY:** Even if both ends of the cable terminate inside the same isolated network 1U apart, any visual inspection or audit spotting a mismatched cable color immediately triggers a formal security incident.
- **PROOF:** HN veteran gizmo686 in "Our security auditor is an idiot (2011)" (id=36382456), describing a datacenter with non-touching networks where plugging a blue cable into a red server causes an incident even when the other end connects to another red server 1U down. ([source](https://news.ycombinator.com/item?id=36382456))

### `ACCT-130` — decline_code_routing_mismatch (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT apply a single retry cadence across all bank decline codes—never keep retrying "payment method revoked" or "stop retrying" hard declines, and never abandon "do not honor" after one failure
- **WHEN:** Subscription billing systems handling high recurring card-not-present volume across multiple issuer decline reasons
- **WHY:** About a quarter of failed renewals are permanently revoked/stop-retry cards where repeated retries yield near-zero recovery and incur card-network penalty fees, while treating soft declines like "do not honor" as permanent discards roughly half of recoverable revenue.
- **PROOF:** YOCTO 2026 benchmark: "Payment method revoked" (13% of failures) and "Card retry declined / stop retrying" (12% of failures) recover 0% and 1% on plain retries (9%–10% only with a new card), whereas "Do not honor" (5% of failures) recovers 46% (31% on plain retry). ([source](https://yocto.agency/involuntary-churn-benchmarks/))

### `ACCT-151` — royalty_general_ledger_reconciliation (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** NEVER conduct a royalty audit solely against licensee-prepared summary schedules instead of reconciling down to the general ledger, invoices, and shipping logs
- **WHEN:** Auditing self-reporting IP licensees across multi-SKU product catalogs or multi-tier distribution channels
- **WHY:** Summary statements only show SKUs and channels the licensee's billing/spreadsheet logic tagged as royalty-bearing; without full general-ledger and shipment-log reconciliation, uncoded product variants, sublicenses, and resold returns stay completely invisible.
- **PROOF:** Forensic royalty auditors (Modus Alliance, ThinkAstute, AuditPeak) report that 85%–90% of audited licensees underpay—often through uncoded new SKU extensions, unreported third-party sublicenses, and deducting reserves for returned goods later refurbished and resold—which never appear on summary royalty statements. ([source](https://modusalliance.com/insights/royalty-audits/))

### `ACCT-154` — deduction_dispute_window_expiry (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** NEVER defer reconciling UNFI or KeHE shortage, overage, and compliance chargebacks beyond monthly close cycles.
- **WHEN:** Operating a lean CPG finance team selling through UNFI or KeHE without automated deduction portals and EDI root-cause remediation.
- **WHY:** Strict contractual dispute clocks permanently forfeit invalid deductions once expired, while unaddressed root causes—like wrong Price Spec dimensions or SPS Commerce EDI mismatches—automatically regenerate identical fines on every subsequent PO.
- **PROOF:** Distributor portal rules enforce a strict ~6-month (180-day) dispute expiration at KeHE and 12 months at UNFI, permanently writing off unchallenged shortages and repeating EDI/case-spec fines. ([source](https://www.confidotech.com/resources/launching-into-kehe-deductions-and-cash-application))

## Tier B — Behavioral, Cognitive & Social Mechanics (2)

### `ACCT-112` — password_policy_audit_compliance (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT enforce rigid character-class password rules (upper-case, lower-case, and digits) while blocking long passphrases or hiding rules until after submission fails.
- **WHEN:** When designing or auditing authentication compliance policies for user-facing enterprise or consumer accounts.
- **WHY:** Frustrated users whose strong passphrases are unexpectedly rejected after submission fall back to predictable, weak patterns like a capitalized name plus birthday, lowering real security while passing checkbox rules.
- **PROOF:** HN veteran wisty in "Auditor's response to 'Our security auditor is an idiot'" (id=2820567), recounting how iTunes' hidden upper/lower/number rule pushed users away from strong passphrases toward capitalized names and birthdays. ([source](https://news.ycombinator.com/item?id=2820567))

### `ACCT-116` — soc2_auditor_terminology_alignment (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT answer a checkbox compliance auditor's direct yes/no control question with technical synonyms or architectural deep dives before stating the exact control keyword.
- **WHEN:** During SOC 2 or similar framework audit interviews when an auditor is verifying control presence against a standardized checklist.
- **WHY:** Auditors blindly mapping answers to checklist wording (such as "MFA") can fail to recognize equivalent technical implementations (such as describing TOTP and WebAuthn as "2FA"), creating unnecessary follow-up friction or mislogged gaps.
- **PROOF:** HN veteran atonse in "Our security auditor is an idiot (2011)" (id=36382456), recounting a SOC 2 auditor re-asking "do you have any MFA configured" after hearing a minute-long explanation of TOTP and WebAuthn referred to as "2FA". ([source](https://news.ycombinator.com/item?id=36382456))
