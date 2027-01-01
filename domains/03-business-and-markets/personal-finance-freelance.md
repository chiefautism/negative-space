# Personal Finance, Scams & Freelancing (`118` walls · `7` code-provable [5.9%] · `111` informal-only · `17` Diamond S3)

> Predatory debt, scams, scope creep, non-payment & sequence-of-returns  
> Pillar: [Business, Finance, Sales & Law](README.md) · [Epistemic Audit](../../EPISTEMIC_AUDIT.md) · [Root](../../README.md)

## Tier S — Hard Laws, Proofs, Filings, Recalls, Exploits & Precedents (58)

### `PERS-160` — options_pin_risk (`DIAMOND-S3` · `CRAFT` · `CODE-PROVABLE:monte_carlo_quant`)
- **DON'T:** DO NOT hold physically settled ETF options spreads into expiration near the short strike assuming the position stays capped-risk after the 4:00 PM ET equity close.
- **WHEN:** When trading 0DTE vertical credit spreads on physically settled ETFs (e.g., SPY) rather than cash-settled European index contracts (e.g., SPX).
- **WHY:** Post-4:00 PM price drift can push a pinned short strike in-the-money after the long leg expires worthless, silently converting a defined-risk spread into massive leveraged overnight equity exposure across illiquid extended-hours gaps.
- **PROOF:** Option Alpha's 0DTE partial-ITM assignment analysis documents how physically settled ETF options (SPY, 100 shares/contract) held into expiration near the short strike can result in the short leg being assigned via the OCC while the long leg expires OTM, leaving traders holding unwanted overnight share exposure vulnerable to after-hours and next-open price gaps unlike cash-settled European SPX options. ([source](https://optionalpha.com/learn/0dte-partial-in-the-money-assignment))

### `PERS-057` — usury_borrower_liability (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT assume proving a loan is usurious allows the borrower to retain the principal completely free of statutory interest penalties.
- **WHEN:** When a borrower successfully establishes a usury defense in a jurisdiction with statutory public-fund forfeiture provisions such as Iowa Code § 535.5 (1979).
- **WHY:** Even though the usurious lender loses all contractual interest, costs, attorney fees, and foreclosure rights, the statute enters an 8% interest judgment on the unpaid principal directly against the borrower for the county school fund.
- **PROOF:** CBS Real Estate of Cedar Rapids, Inc. v. Harper, 316 N.W.2d 170 (Iowa 1982) (8% judgment on $4,231 unpaid principal for Linn County school fund under Iowa Code § 535.5) ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `PERS-135` — beneficiary_designation_coordination (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER write specific dollar bequests in a living trust without verifying that enough assets sit inside the trust rather than in IRAs, life insurance, or annuities.
- **WHEN:** Funding a $3M estate with $350,000 in trust-titled home/accounts and $2.5M in IRAs while directing $100,000 trust gifts to each of 10 grandchildren.
- **WHY:** Beneficiary designations on IRAs, life insurance, and annuities legally override the trust and pay directly outside it, starving the trust of liquidity so promised cash bequests shrink proportionally or fail completely.
- **PROOF:** American Estate Planning Series (attorney Paul Rabalais) citing a $3M estate where $2.5M in IRAs went to three children via beneficiary forms, leaving only $350,000 in the trust and cutting ten $100,000 grandchild bequests to $35,000 each. ([source](https://www.youtube.com/watch?v=9KSD878UHFE))

### `PERS-142` — living_trust_incapacity_determination (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT rely on a probate court order clause to establish trustee mental incapacity in a revocable living trust instead of a private notarized disability panel.
- **WHEN:** Drafting mental-incapacity succession provisions in a living trust, especially for grantors holding active businesses or real estate in escrow.
- **WHY:** Escrow companies and third parties reject family verbal claims and require formal proof; a court-order clause forces a probate petition, physician medical examination, and judge review taking 3 to 4 months, killing buyer escrows and halting business payroll, rent, and vendor payments.
- **PROOF:** Talai Law Offices, Inc. ("LAWYER: 5 Mistakes to AVOID When Creating a California Living Trust") reports that 90–95% of 3,000+ reviewed trusts require a 3–4 month probate court order for incapacity, versus their private disability panel notarized in 1 hour. ([source](https://www.youtube.com/watch?v=PbPIa8In_Ts))

### `PERS-163` — equity_compensation (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER exercise illiquid or volatile ISOs and hold shares past December 31 without cash reserves for the full AMT liability.
- **WHEN:** An employee holds Incentive Stock Options with a large paper spread and exercises them without executing a same-year sale.
- **WHY:** Under IRC § 56(b)(3), the bargain element at ISO exercise triggers Alternative Minimum Tax locked to the exercise calendar year, whereas a subsequent collapse to zero is an IRC § 165 capital loss that cannot be carried back to erase prior-year AMT—leaving the taxpayer owing massive cash tax on vanished phantom income.
- **PROOF:** In Robert J. Merlo v. Commissioner, 492 F.3d 618 (5th Cir. 2007), Merlo exercised Exodus Communications ISOs in December 2000 for $9,225 when FMV exceeded $1.07 million; Exodus went bankrupt and shares became worthless in November 2001, yet the Fifth Circuit upheld the full 2000 AMT bill and barred carrying back the 2001 capital loss as an ATNOL. ([source](https://caselaw.findlaw.com/court/us-5th-circuit/1311045.html))

### `PERS-167` — equity_compensation (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER file an IRC § 83(b) election on unvested restricted stock with a material spread unless you have verified both attrition risk and zero-refund forfeiture terms.
- **WHEN:** An early employee receives restricted stock or early-exercises unvested options with a nontrivial valuation spread subject to multi-year vesting.
- **WHY:** An 83(b) election becomes irrevocable after 30 days (valuation drops do not qualify as a mistake of fact under Rev. Proc. 2006-31), and if unvested shares are forfeited on departure, the taxpayer receives zero tax refund and zero loss deduction for the previously reported compensation income.
- **PROOF:** Next Level CPA (Dec 2026) citing IRC § 83(b) and Rev. Proc. 2006-31 illustrates an employee paying $0.10/share ($4,000) for 40,000 shares at $0.50 FMV ($16,000 income, $5,600 tax): forfeiting 30,000 unvested shares returns $3,000 cash basis while the $4,200 tax paid on forfeited income yields zero refund or deduction. ([source](https://nxtlevelcpa.com/insights/83b-election/))

### `PERS-173` — sba_personal_guarantees (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER sign an SBA or COVID EIDL loan above $200,000 as a 20%+ owner without pricing non-judicial federal wage garnishment and mortgage blocks
- **WHEN:** Taking on SBA disaster or 7(a) debt above $200,000 for a volatile startup while assuming corporate status or state wage/asset exemptions protect your household
- **WHY:** Federal agency administrative wage garnishment and Treasury Offset operate without a court lawsuit or judgment, bypassing state statutory exemptions that only apply in court litigation while locking the guarantor out of federally backed home mortgages.
- **PROOF:** Alper Law's 2026 review details that COVID EIDLs above $200,000 required unconditional personal guarantees from every 20%+ owner, triggering 90-day acceleration, 120-day Treasury Offset tax-refund seizure, 180-day cross-servicing, 31 U.S.C. § 3717 interest plus up to 6%/yr penalties, non-judicial administrative wage garnishment that overrides state-court exemptions (e.g., Florida), and federal credit blocks barring FHA, VA, and USDA mortgages. ([source](https://articles.alperlaw.com/florida-asset-protection/florida-judgment-collection-laws/eidl-loan-default/))

### `PERS-176` — venture_cap_table_liquidity (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT assume common shareholders share M&A proceeds when preferred investors hold drag-along rights and can fund management-only carve-outs
- **WHEN:** An underwater venture-backed company replaces founding leadership or enters distressed M&A negotiations with preferred-controlled drag-along provisions
- **WHY:** When common equity is underwater, preferred investors can bypass common resistance entirely by paying cash retention bonuses exclusively to current executives to secure board approval, extinguishing former founders' and employees' stock without compensation.
- **PROOF:** Dealroom's 2024 analysis of FanDuel's 2018 exit shows two major preferred investors used drag-along rights to force common acceptance of a $465M sale below the $559M preference stack by allocating a ~$30M retention/parachute carve-out to sitting executives ($11M+ CEO, $6M+ CLO, $13M exec team), leaving 100+ ex-employees with $0 whose 2020 lawsuit failed on appeal in 2022. ([source](https://dealroom.co/news/51625-sell-for-half-a-billion-get-almost-nothing-fanduel-exit-fiasco-explained/))

### `PERS-156` — retirement_wash_sales (`DIAMOND-S3` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT buy or dividend-reinvest substantially identical securities inside any IRA within 30 days before or after a taxable tax-loss sale.
- **WHEN:** When harvesting capital losses in a taxable brokerage account while holding overlapping ETFs or stocks in Traditional or Roth IRAs.
- **WHY:** Under IRS Revenue Ruling 2008-5, a replacement purchase inside an IRA within the 61-day window triggers IRC § 1091 wash-sale disallowance, yet IRC § 1091(d) cannot step up IRA cost basis, permanently destroying the tax loss.
- **PROOF:** IRS Revenue Ruling 2008-5 & IRC § 1091(d) (IRS.gov): taxable loss disallowed when substantially identical stock is bought in a Traditional or Roth IRA within 61 days, with zero basis adjustment permitted—permanently forfeiting the deduction. ([source](https://www.irs.gov/irb/2008-03_IRB))

### `PERS-159` — options_assignment_ui_risk (`DIAMOND-S3` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** NEVER treat an overnight negative cash balance on a defined-risk multi-leg options spread after assignment as your true net loss without checking unexercised protective legs.
- **WHEN:** When a short leg of an equity or ETF options spread is assigned overnight or over expiration while the long protective option has not yet been exercised or netted.
- **WHY:** Broker interfaces can immediately book the gross assigned share-purchase debit as a massive negative cash balance and margin call while hiding offsetting protective legs, triggering extreme panic when human support is unreachable.
- **PROOF:** In June 2020 (Banking Dive, Feb 9, 2021 wrongful-death suit report), 20-year-old Robinhood trader Alex Kearns believed his spread max loss was <$10,000, saw an estimated -$730,000 negative balance and a ~$178,000 deposit-demand email after one leg was assigned without clearly displaying his offsetting exercisable options or offering live phone support (sending three overnight auto-replies), and died by suicide. ([source](https://www.bankingdive.com/news/robinhood-lawsuit-wrongful-death-alex-kearns/594768/))

### `PERS-162` — broker_execution_and_clearing_latency (`DIAMOND-S3` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** NEVER assume a brokerage's "market" or "stop" order executes unconditionally at market, or that retail clearing pipelines remain intact past 1.4x baseline volume.
- **WHEN:** When executing market/stop orders or transferring accounts during extreme market volatility, stock splits, or crypto-linked volume surges on high-growth retail brokerages.
- **WHY:** Hidden order "collaring" converts market orders into limit orders that cancel unexecuted in fast moves, while un-load-tested clearing batch runners back up for hours—delaying margin calls, options deposit files, and ACATS transfers into double sellouts.
- **PROOF:** FINRA AWC No. 2019060756501 (March 7, 2025; $26M fine + $3.75M restitution) found Robinhood silently "collared" market/stop orders into limit orders (causing $3.75M in inferior re-entry losses after cancellations), suffered 5+ hour "Sickle" clearing runner lag in 2020–Jan 2021 (incapable of >1.4x volume, causing double sellouts and near-missed 9:30 PM options-deposit files), and improperly rejected >116,000 ACATS transfers. ([source](https://www.finra.org/sites/default/files/2025-03/robinhood-AWC-030725.pdf))

### `PERS-164` — equity_compensation (`DIAMOND-S3` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** NEVER hold depreciated ISO shares across year-end solely to preserve long-term capital gains treatment over a disqualifying sale.
- **WHEN:** Public or liquid shares acquired via ISO exercise earlier in the calendar year fall sharply below their exercise-date FMV before December 31.
- **WHY:** While disqualifying sales normally carry higher ordinary income tax rates (~20 percentage points above LTCG), holding past December 31 locks in AMT on the higher exercise-date spread; selling before year-end disqualifies the option, eliminates the AMT preference item, and limits tax to the smaller actual gain realized.
- **PROOF:** Kahn Litwin (KLR) and Kitces.com (Oct 2025) document that during tech-bubble crashes, employees who held exercised ISOs through the 1-year window owed more in AMT than the shares' gross liquidation proceeds a year later, whereas a pre-December 31 disqualifying disposition erases the AMT adjustment entirely. ([source](https://kahnlitwin.com/blogs/tax-blog/got-incentive-stock-options-beware-of-the-amt))

### `PERS-168` — tax_planning (`DIAMOND-S3` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** NEVER harvest a capital loss in a taxable brokerage account within 30 days before or after buying the same security inside an IRA or Roth IRA.
- **WHEN:** An investor realizes a year-end tax loss in a taxable account while automatic dividend reinvestment or rebalancing buys the same ticker in an IRA within ±30 days.
- **WHY:** Unlike a taxable-to-taxable wash sale that merely defers the loss by adding it to the replacement shares' basis, an IRA/Roth IRA cannot receive an IRC § 1091(d) basis step-up—so triggering a cross-account wash sale permanently destroys the tax loss forever.
- **PROOF:** IRS Revenue Ruling 2008-5 (Internal Revenue Bulletin 2008-3, Jan 22, 2008) ruled that selling 100 shares for $600 ($1,000 basis) on Dec 20, 2007 and buying 100 shares in an IRA/Roth IRA on Dec 21, 2007 disallows the $400 loss under § 1091 and prohibits any § 1091(d) basis increase in the IRA. ([source](https://www.irs.gov/irb/2008-03_IRB))

### `PERS-172` — insolvency_fraudulent_transfer (`DIAMOND-S3` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** NEVER transfer remaining corporate cash or equipment to yourself personally when shutting down an entity carrying a >$25,000 SBA UCC-lien loan
- **WHEN:** Winding down a failed LLC or C-corp with an EIDL balance between $25,001 and $200,000 where remaining bank cash or equipment looks tempting to sweep to owners
- **WHY:** Even when no personal guarantee exists, a state-perfected SBA blanket lien encumbers all entity assets; distributing cash or chattels to owners ahead of the secured creditor converts a non-recourse entity debt into a direct personal fraudulent-transfer claim.
- **PROOF:** According to Alper Law's 2026 SBA COVID EIDL analysis, loans from $25,001 to $200,000 carry no personal guarantee but are secured by a perfected state UCC blanket lien on all business cash, equipment, inventory, and receivables; draining corporate accounts or taking business assets personally after default triggers personal fraudulent-transfer liability regardless of the $200,000 guarantee cutoff (369,588 EIDLs >$25k totaling >$47B charged off through Dec. 18, 2024). ([source](https://articles.alperlaw.com/florida-asset-protection/florida-judgment-collection-laws/eidl-loan-default/))

### `PERS-001` — credit-card (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:monte_carlo_quant`)
- **DON'T:** DO NOT treat a "0% promotional financing" offer as zero-cost credit without factoring upfront setup or administrative fees into the effective interest rate.
- **WHEN:** When financing retail purchases (such as furniture or electronics) on a store credit card advertising 0% promotional interest despite having cash on hand.
- **WHY:** Fixed account-setup or administrative fees act mathematically as prepaid interest; dividing a flat fee across a modest principal and short promotional window converts nominal 0% financing into high-APR debt immediately at origination.
- **PROOF:** A $75 "administrative" setup fee on a $1,000 one-year deferred-interest furniture purchase equals a 7.5% effective interest rate even if paid off before interest begins. ([source](https://money.stackexchange.com/a/303))

### `PERS-003` — debt (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:monte_carlo_quant`)
- **DON'T:** DO NOT justify keeping debt by comparing a loan's interest rate directly against gross, pre-tax expected investment returns.
- **WHEN:** When deciding whether to pay off low-to-moderate interest loans (e.g., 3% education or 4.75% car loans) or invest spare cash in equities or taxable assets.
- **WHY:** Investment gains are typically taxed as income, shrinking the net yield toward or below the loan rate, and market returns carry variance and downside risk whereas debt repayment yields a risk-free, tax-free guaranteed return.
- **PROOF:** Comparing a 3% student loan against a 6% stock return fails unless you deduct investment taxes from the effective return and account for stock downside risk versus the guaranteed return of paying off debt. ([source](https://money.stackexchange.com/a/3795))

### `PERS-010` — insurance (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:monte_carlo_quant`)
- **DON'T:** DO NOT reject insurance against catastrophic losses on expected-value grounds, even at high net worth below billionaire scale.
- **WHEN:** Low-probability, high-severity risks (e.g., cancer, serious auto accident, home fire) where an uninsured loss would cause bankruptcy or severe wealth destruction.
- **WHY:** Insurers price premiums above expected loss to cover profit and operations, making the average financial return negative; however, expected value averages across separate outcomes, whereas a single individual experiences only one realization—either paying a bounded premium or suffering unrecoverable ruin.
- **PROOF:** StackExchange answer (108 upvotes) explains that comparing expected loss against premiums is impractical for catastrophic events because the insured faces two separate outcomes (wasted premium vs. bankruptcy), and even high-net-worth individuals would find losing their home catastrophic unless they are billionaires with multiple $10M+ mansions. ([source](https://money.stackexchange.com/a/77570))

### `PERS-169` — retirement_drawdown (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:python_math_sim`)
- **DON'T:** NEVER model multi-decade retirement spending using a flat average inflation assumption without stress-testing early-decade inflation spikes.
- **WHEN:** A household enters retirement with inflation-indexed living expenses during elevated CPI regimes or relies on long-run average CPI forecasts.
- **WHY:** Inflation has its own sequence risk: elevated early-retirement inflation permanently ratchets up the baseline dollar withdrawal level upon which all subsequent decades of lower inflation continue to compound, draining ~37% more cumulative cash at the same 30-year average CPI.
- **PROOF:** Michael Kitces (Oct 1, 2014) demonstrates that on $40,000/yr initial spending with an identical 4.6% 30-year compound inflation rate, 3% inflation for 20 years then 8% for 10 years costs $2.12M total, whereas 8% in Decade 1 then 3% in Decades 2–3 costs $2.90M (~37% more cumulative withdrawals). ([source](https://www.kitces.com/blog/understanding-sequence-of-return-risk-safe-withdrawal-rates-bear-market-crashes-and-bad-decades/))

### `PERS-175` — venture_cap_table_liquidity (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:monte_carlo_quant`)
- **DON'T:** NEVER stack senior or 1x participating liquidation preferences above a realistic downside M&A sale price while holding 99% net worth in common stock
- **WHEN:** Raising late-stage preferred rounds or bridge notes at peak paper valuations while refusing secondary liquidity or ignoring cumulative preference multiples
- **WHY:** Senior and participating liquidation preferences act as non-linear debt traps in M&A events, wiping common stock to zero across nine-figure headline exits and permanently taxing common upside at every valuation tier.
- **PROOF:** In FanDuel's 2018 $465M stock sale to Paddy Power Betfair, $444M in equity/convertible funding (including a $275M Series E at $1.2B) plus $158M debt created a $559M preference wall that paid founders and common employees $0 (Dealroom, 2024); Equidam's 2026 waterfall model further shows 1x participating preferred ('double dip') never converts, permanently draining 55% × $12M = $6.6M from common even at a $150M exit. ([source](https://dealroom.co/news/51625-sell-for-half-a-billion-get-almost-nothing-fanduel-exit-fiasco-explained/))

### `PERS-008` — freelancing:contracts (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER word solo freelance contracts to imply you have a multi-person company or omit a force majeure clause.
- **WHEN:** When a solo freelancer drafts contracts for clients seeking institutional continuity assurance.
- **WHY:** Representing agency-level redundancy removes personal incapacitation as an excuse; without transparent solo status and a force majeure clause, an injury or medical emergency constitutes unexcused breach of contract with full penalty liability.
- **PROOF:** Top answer (21 upvotes) warns that hiding a one-man operation exposes you to strict continuity demands ("pass the project to your coworkers") if you "get hit by a bus and break both your arms" without a force majeure exit clause. ([source](https://freelancing.stackexchange.com/a/180))

### `PERS-014` — money:debt (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT add your name to someone else's mortgage if you plan to buy your own home or use first-time buyer programs later.
- **WHEN:** Before you have purchased your own primary residence or claimed first-time homebuyer incentives.
- **WHY:** Underwriters count the full co-signed mortgage debt against your debt-to-income borrowing capacity for up to decades, and holding mortgage/title participation legally extinguishes statutory first-time buyer eligibility.
- **PROOF:** Top answer (326 upvotes) notes that carrying a friend's mortgage liability prevents or severely limits obtaining your own mortgage while the debt exists and permanently disqualifies you from first-time buyer assistance schemes. ([source](https://money.stackexchange.com/a/76729))

### `PERS-055` — payday_deferred_presentment (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER assume deferred-presentment check-cashing transactions are exempt from state usury caps simply because a money-transmitters or check-cashing statute exists.
- **WHEN:** When advancing cash (e.g., $200) in exchange for deferred-presentment checks ($230 face value) under Florida's 1997 Money Transmitters' Code (Chapter 560).
- **WHY:** The Fourth District Court of Appeal reversed summary judgment for the check casher, holding that Chapter 560 (1997) does not automatically insulate deferred-presentment transactions from Florida usury and consumer-protection claims.
- **PROOF:** Betts v. McKenzie Check Advance of Florida, LLC, 879 So. 2d 667 (Fla. 4th DCA 2004) ($200 cash advanced for two $115 deferred-presentment checks) ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `PERS-056` — employer_employee_lending (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER pass through your own bank borrowing rate onto an employee loan or second mortgage when that rate exceeds the statutory usury ceiling.
- **WHEN:** When an employer borrows from a bank at 15% and re-lends to an employee on consolidated notes and a second mortgage while Iowa Code § 535.2(3)(a) caps the rate at 11%, even in a non-consumer transaction.
- **WHY:** Cost-of-funds parity and non-consumer status do not exempt the note from usury; the court forfeited all interest, costs, and attorney fees and denied mortgage foreclosure, leaving the employer with only the bare unpaid $4,231 principal.
- **PROOF:** CBS Real Estate of Cedar Rapids, Inc. v. Harper, 316 N.W.2d 170 (Iowa 1982) (15% bank pass-through note and second mortgage vs. 11% statutory cap) ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `PERS-059` — currency_discount_usury (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER disburse a loan in depreciated notes valued at par while requiring repayment at maturity in full-value lawful money.
- **WHEN:** When a lender deducts a nominally lawful discount (e.g., within a 6% annual statutory cap) but funds the loan in currency known to be depreciated at nominal value for repayment in lawful or less-depreciated money.
- **WHY:** The spread between the lower actual market value of the depreciated bills advanced and the higher value of the currency to be repaid constitutes prohibited indirect usurious gain, rendering the bond and contract utterly void.
- **PROOF:** Ehringhaus v. Ford (N.C. 1843) (North Carolina 6% usury statute; depreciated currency lent at nominal face value) ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `PERS-060` — debtor_accounting_demands (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT rely on post-lawsuit demand letters for a principal-and-interest accounting without tendering payment to trigger statutory interest forfeiture.
- **WHEN:** When a borrower or guarantor already in collection litigation sends written demands for a principal-and-interest accounting under Fla. Stat. § 687.08 without making or tendering any payment.
- **WHY:** Fla. Stat. § 687.08 is a payment-receipt statute designed to provide debtors with receipts for payments actually made, not an entitlement to an account-status report on demand; ignoring payment-free letters causes zero forfeiture of interest.
- **PROOF:** Securities Investment Co. of St. Louis v. Indian Waters Development Corp., 501 F.2d 662 (5th Cir. 1974) (construing Fla. Stat. § 687.08) ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `PERS-061` — loan_novation_usury_waiver (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER settle and roll a usurious mutual-association loan into a new replacement loan with shareholder credits if you intend to offset past illegal payments.
- **WHEN:** When a mutual building-and-loan borrower (or land purchaser who succeeds to membership) held an earlier loan made without statutorily required open-meeting competitive bidding and later executed a settlement adjustment and new loan accepting association profit credits.
- **WHY:** Although illegal payments on an unbid 1889-statute loan could ordinarily be forced as principal credits, settling and adjusting that debt into a new note while accepting shareholder profit credits cuts off the retroactive usury-credit claim on the first loan.
- **PROOF:** Callison v. Trenton Building & Loan Ass'n (Mo. Ct. App. 1903) (1894 unbid $400 loan settled into Nov. 1897 replacement loan; judgment for association) ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `PERS-062` — litigation_financing_usury (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER cross-collateralize a non-recourse litigation funding advance against attorney fees recovered in unrelated cases.
- **WHEN:** When structuring or signing a litigation financing agreement whose repayment obligation arises not only from the client's recovery in the funded case, but also from attorney fees the client's lawyer recovers in unrelated litigation.
- **WHY:** Extending repayment recourse beyond the single funded case into unrelated attorney-fee recoveries weakens the pure-contingency non-recourse defense and exposes the financing agreement to classification as a "loan" or "cover for usury."
- **PROOF:** Fast Trak Investment Co. v. Richard Sax, No. 18-17270 (9th Cir. June 11, 2020) (Certification Order to New York Court of Appeals) ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `PERS-063` — foreclosure_injunction_usury (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT assume a borrower is automatically barred from enjoining a foreclosure sale without tendering the full disputed debt when an unwaived loan bonus makes the note usurious.
- **WHEN:** When a lender advances $3,000 on a $3,500 deed-of-trust note by withholding a $500 bonus, refuses to waive the usurious charge, and advertises the secured land for foreclosure sale.
- **WHY:** The Supreme Court of North Carolina overruled the lender's demurrer, holding that equitable relief to restrain a foreclosure sale is only refused under the "do equity" rule when the mortgagee waives or eliminates the usurious charges.
- **PROOF:** Adams v. Angier Bank & Trust Co. (N.C. 1924) ($3,500 deed-of-trust note where only $3,000 was lent and $500 was a bonus) ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `PERS-064` — criminal_usury_calculation (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER calculate interest against the nominal face amount rather than the proceeds actually received by the borrower when pricing high-rate loans.
- **WHEN:** When making any private loan in a jurisdiction with criminal usury laws such as Florida C.G.L. § 6942 (4855), even if you are not engaged in a licensed small-loan business.
- **WHY:** Under C.G.L. § 6942 (4855), no business license is required to commit the offense: willfully charging or accepting over 25% interest per annum on the amount actually received by the borrower is a misdemeanor punishable by fine or up to 90 days' imprisonment.
- **PROOF:** Beasley v. Coleman (Fla. 1938) (construing Fla. C.G.L. § 6942 (4855) statewide criminal usury threshold) ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `PERS-065` — small_loan_licensing (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER rely on staying below the 25% criminal usury cap to make repeated small loans (<= $300) above 10% APR without checking county-population licensing rules.
- **WHEN:** When engaging in the business of making loans of $300 or less in a Florida county with a population of 40,000 or more under Chapter 10177, Acts of 1925.
- **WHY:** Staying under 25% only avoids the statewide 1909 criminal usury statute; in counties of 40,000+ residents, lending <= $300 as a business without a license at more than 10% per annum is an independent misdemeanor carrying up to a $500 fine and six months' imprisonment.
- **PROOF:** Beasley v. Coleman (Fla. 1938) (distinguishing Fla. C.G.L. § 6942 from Chapter 10177, Acts of 1925 / C.G.L. §§ 3999, 7880) ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `PERS-069` — usury_tied_sales (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER condition a maximum-rate loan on purchasing a discounted merchandise coupon or goods withheld from loan proceeds.
- **WHEN:** When originating a loan priced at the jurisdiction's constitutional or statutory interest ceiling (such as 10% per annum in Arkansas).
- **WHY:** Withholding $7.50 for a tied coupon from a $100 face-value note delivers only $92.50 cash while charging 10% on $100; courts look past the merchandise disguise and void the entire loan contract under Arkansas Constitution Art. 19, § 13.
- **PROOF:** Hogan v. Thompson (Supreme Court of Arkansas, 1932-11-14): lender withheld $7.50 from a $100 six-month 10% note for a $10 Merchants' Coupon Service Company coupon. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `PERS-070` — usury_lender_intent (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT rely on a borrower's apparent ability or presumed intent to redeem a bundled coupon to defeat a usury defense.
- **WHEN:** When a borrower agrees to buy a tied merchandise coupon solely to obtain a loan already bearing the maximum legal interest rate.
- **WHY:** Even where the lender has no knowledge at origination that the borrower never intends to use the $10 coupon on a $40+ purchase, constitutional usury prohibitions cannot be avoided by any trick or device if the transaction's real substance is a money loan.
- **PROOF:** Hogan v. Thompson (Supreme Court of Arkansas, 1932-11-14): agreed facts showed lender did not know borrower never intended to use the coupon, yet Ark. Const. art. 19, § 13 voids any device exceeding 10%. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `PERS-071` — unlicensed_lending_forfeiture (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER engage in the business of lending money above 6% per annum in the District of Columbia without holding a statutory lending license.
- **WHEN:** When a corporate lender regularly extends loans at interest rates exceeding 6% per annum in the District of Columbia.
- **WHY:** Violating the D.C. Loan Shark Law bars the unlicensed lender and its chattel-deed trustee from recovering even the unpaid principal of the loan, not merely the interest overcharge.
- **PROOF:** Hartman v. Lubar (D.C. Court of Appeals, 1946-11-14), citing Hartman v. Lubar, 77 U.S.App.D.C. 95, 133 F.2d 44, cert. denied 319 U.S. 767, under the D.C. Loan Shark Law. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `PERS-073` — usury_principal_offset (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT count previously collected interest payments as earned revenue when suing on a usurious loan obligation.
- **WHEN:** When a creditor brings an action on a usurious debt governed by D.C. Code 1940, § 28-2705 after receiving prior payments.
- **WHY:** In an enforcement action on a usurious obligation, the creditor is capped at recovering principal only, and all prior interest payments collected directly or indirectly are statutorily credited against principal.
- **PROOF:** Hartman v. Lubar (D.C. Court of Appeals, 1946-11-14), applying D.C. Code 1940, § 28-2705. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `PERS-074` — secured_collateral_replevin (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT assume a valid usury or illegal-lending defense will stop pre-trial auction of pledged chattels or prevent a co-debtor from confessing judgment.
- **WHEN:** When borrowing with a business partner on a note secured by a chattel deed of trust and facing default.
- **WHY:** The trustee can replevy and auction pledged business chattels prior to trial at distress prices ($522.47 realized on a $1,000 note), while a co-maker can confess judgment, forcing the remaining debtor to litigate usury defenses after the collateral is already liquidated.
- **PROOF:** Hartman v. Lubar (D.C. Court of Appeals, 1946-11-14): partner Rosenblum confessed judgment on the $1,000 note ($80 paid) and replevied chattels were sold at public auction for $522.47 prior to trial. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `PERS-077` — loan_maturity_usury_trap (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER draft a maximum-rate promissory note with an earlier maturity date than intended for the charged interest—even by clerical inadvertence.
- **WHEN:** When issuing promissory notes at the statutory interest ceiling (10% per annum) whose balances may later be rolled into a settlement note.
- **WHY:** Making a 10% note mature earlier than the full interest period compresses repayment into fewer days while collecting the full interest amount, raising the effective annualized rate above the legal ceiling and exposing both the original notes and any subsequent settlement note to a usury defense.
- **PROOF:** Smythe v. Allen (Mississippi Supreme Court, 1889-10-15): lender admitted two prior notes nominally at 10% per annum were "through inadvertence... made to mature a short time before it was intended they should mature." ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `PERS-131` — pour_over_will_probate_trap (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT rely on a pour-over will as a backup for failing to retitle real estate and financial accounts into your revocable living trust.
- **WHEN:** Creating a revocable living trust and pour-over will while leaving your home or financial accounts in your personal name.
- **WHY:** Assets still titled in your individual name at death are frozen, forcing your survivors to open a court probate proceeding with lawyers and judges just to transfer those assets into the trust via the pour-over will.
- **PROOF:** American Estate Planning Series (attorney Paul Rabalais) on 9 Revocable Living Trust Mistakes, explaining that unfunded assets left outside the trust still force survivors into court probate even when a pour-over will exists. ([source](https://www.youtube.com/watch?v=9KSD878UHFE))

### `PERS-132` — medicaid_revocable_trust_spenddown (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER transfer your home, rental property, or savings into a revocable living trust expecting to shield them from nursing home expenses or Medicaid spend-down.
- **WHEN:** Middle-class estate planning where an owner tries to protect life savings, IRAs, and rental real estate from $6,000-$10,000/month nursing home bills.
- **WHY:** Because a revocable living trust lets you amend, revoke, and pull assets back into your personal name at any time, Medicaid rules treat all trust assets as within your control and require spending them down below $2,000 before covering care.
- **PROOF:** American Estate Planning Series (attorney Paul Rabalais) on 9 Revocable Living Trust Mistakes, detailing how Medicaid counts revocable trust assets against the sub-$2,000 threshold during $6,000-$10,000/month nursing home stays. ([source](https://www.youtube.com/watch?v=9KSD878UHFE))

### `PERS-133` — revocable_trust_creditor_protection (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT move personal or business assets into a revocable living trust to protect them from credit card judgments or personal guarantees on business debt.
- **WHEN:** Setting up a revocable living trust while carrying five- or six-figure credit card balances or signing personal guarantees for business obligations.
- **WHY:** A revocable living trust provides zero legal creditor shield because you retain ownership control over the assets, leaving them fully reachable to satisfy personal credit card debts and personally guaranteed business liabilities.
- **PROOF:** American Estate Planning Series (attorney Paul Rabalais) on 9 Revocable Living Trust Mistakes, warning that revocable trusts give zero creditor protection against five- or six-figure credit card debt or personal business guarantees. ([source](https://www.youtube.com/watch?v=9KSD878UHFE))

### `PERS-134` — incapacity_ancillary_documents (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER execute a revocable living trust as a standalone incapacity plan without a separate Durable Power of Attorney covering non-trust retirement accounts.
- **WHEN:** Becoming incapacitated while holding Traditional IRAs, Roth IRAs, or other accounts titled in your personal name outside your living trust.
- **WHY:** Your successor trustee can only transact assets titled in the trust's name; Traditional and Roth IRAs are not transferred to the trust, so without a Durable Power of Attorney, no agent has legal authority to manage them during your incapacity.
- **PROOF:** American Estate Planning Series (attorney Paul Rabalais) on 9 Revocable Living Trust Mistakes, noting that Traditional and Roth IRAs stay in individual names and cannot be transacted by a successor trustee without a Durable Power of Attorney. ([source](https://www.youtube.com/watch?v=9KSD878UHFE))

### `PERS-138` — joint_bank_account_creditor_exposure (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER add an adult child's name as a co-owner on your bank or brokerage account merely so they can pay your bills or access cash quickly after your death.
- **WHEN:** Adding a trusted child onto a checking or brokerage account for bill-paying convenience during illness or fast liquidity after death.
- **WHY:** Adding a child's name transfers a legal ownership interest rather than mere check-writing access, exposing 100% of your account balance to your child's existing hidden debts or future judgments from business failures or auto accidents.
- **PROOF:** Greg Jimeno (Chesapeake Wills & Trusts) in 'The #1 Maryland Estate Planning Mistake', showing how a child's hidden $100,000 credit card judgment allows creditors to seize funds from a parent's co-owned bank account. ([source](https://www.youtube.com/watch?v=CI_hFWJ3i5Y))

### `PERS-140` — access_without_ownership_structuring (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER use joint account ownership instead of pairing a bank-filed Power of Attorney (or trust disability clause) with Payable-on-Death (POD) or Transfer-on-Death (TOD) designations.
- **WHEN:** Setting up bank and investment accounts so a child can pay for your food, healthcare, and shelter during incapacity and inherit immediately at death without probate.
- **WHY:** Joint ownership gives the child attachable title, whereas a bank-filed Power of Attorney grants bill-paying access with zero ownership—shielding the account even against a child's $1,000,000 creditor—and POD/TOD transfers funds immediately upon death without probate.
- **PROOF:** Greg Jimeno (Chesapeake Wills & Trusts) explaining that a bank-filed Power of Attorney protects an account even if the child owes $1,000,000, while POD/TOD delivers immediate probate-free payout at death. ([source](https://www.youtube.com/watch?v=CI_hFWJ3i5Y))

### `PERS-141` — california_trust_asset_assignment (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER leave California real estate, LLC membership interests, or corporate shares in your personal name after signing a revocable living trust without executing Grant Deeds and assignments.
- **WHEN:** Establishing a California revocable living trust while owning a personal residence, an LLC, or shares in a corporation.
- **WHY:** A California living trust only shields assets formally transferred into it; without recording a Grant Deed for real estate and assigning LLC membership interests or corporate shares to the trust, those assets stay personally owned and land in long, costly California probate court.
- **PROOF:** Al Talai (Talai Law Offices, Inc.) in '5 Mistakes to AVOID When Creating a California Living Trust', specifying Grant Deeds for personal residences and formal assignments for LLC membership interests and corporate stock. ([source](https://www.youtube.com/watch?v=PbPIa8In_Ts))

### `PERS-143` — beneficiary_inheritance_trust_shielding (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT distribute trust inheritances or real property outright into beneficiaries' personal names (e.g., as tenants in common) when an internal inheritance sub-trust can be drafted.
- **WHEN:** Structuring post-death distribution provisions at the back end of a revocable living trust for adult children or other beneficiaries.
- **WHY:** Assets held outright in a beneficiary's personal name have zero statutory shielding in California or across the US against future car-accident judgments, lawsuits, divorces, or estate claims on death, whereas a built-in inheritance trust (with the child as trustee at age 25, 30, or 35) provides identical access while shielding principal.
- **PROOF:** Talai Law Offices, Inc. ("LAWYER: 5 Mistakes to AVOID When Creating a California Living Trust") contrasts outright tenant-in-common transfers—which expose inheritances to lawsuits, car accidents, and divorces—against self-trusteed inheritance sub-trusts springing at death. ([source](https://www.youtube.com/watch?v=PbPIa8In_Ts))

### `PERS-144` — joint_trust_first_death_administration (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT skip immediate trust administration and legal review when the first spouse in a joint living trust passes away.
- **WHEN:** Following the death of one spouse under a joint revocable living trust where the surviving spouse continues as trustee.
- **WHY:** Joint trust terms typically require the surviving trustee to execute specific trust administration steps, file time-sensitive tax returns, and submit documents to the county assessor's office; delaying review causes missed statutory deadlines and defective tax or property-tax filings.
- **PROOF:** Talai Law Offices, Inc. ("LAWYER: 5 Mistakes to AVOID When Creating a California Living Trust") warns that surviving spouses under joint trusts face mandatory, time-sensitive tax returns and county assessor filings requiring immediate post-death review. ([source](https://www.youtube.com/watch?v=PbPIa8In_Ts))

### `PERS-147` — living_trust_asset_funding (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT execute a revocable living trust and leave real estate, bank accounts, or newly acquired assets titled outside the trust ("an empty bucket").
- **WHEN:** Immediately after signing a revocable living trust and whenever acquiring new assets during the grantor's lifetime.
- **WHY:** A trust only governs assets formally transferred into it; any asset left untitled in the trust at death bypasses the trust's probate-avoidance mechanism and must go through probate court, triggering prolonged delays, legal fees, and emotional drain.
- **PROOF:** Glenn R. Matecun (Michigan estate planning & elder law attorney, "Top Five Estate Planning Mistakes") compares an unfunded trust to an "empty bucket" that forces families through expensive, lengthy probate court upon death. ([source](https://www.youtube.com/watch?v=yZTJWQXPQZs))

### `PERS-148` — blended_family_joint_ownership_trap (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT hold assets jointly or leave everything outright to a second spouse in a blended family if you intend for your own children to inherit.
- **WHEN:** Estate planning for second or subsequent marriages involving children from prior relationships ("his kids, her kids, and our kids").
- **WHY:** Jointly held or outright-inherited assets pass 100% under the surviving second spouse's unrestricted legal ownership upon your death, allowing that spouse to subsequently redirect all combined assets to their own heirs or third parties and legally disinherit your biological children.
- **PROOF:** Glenn R. Matecun ("Top Five Estate Planning Mistakes") explains that joint assets in second marriages pass outright to the surviving spouse, who can then legally leave them wherever they choose and unintentionally disinherit the first spouse's children. ([source](https://www.youtube.com/watch?v=yZTJWQXPQZs))

### `PERS-149` — nonprobate_beneficiary_designation_mismatch (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT assume your will or trust controls bank accounts, IRAs, 401(k)s, or life insurance policies without auditing each account's beneficiary designation.
- **WHEN:** Drafting, updating, or auditing an estate plan that includes financial accounts, retirement plans, and insurance policies alongside a will or trust.
- **WHY:** Beneficiary designations on bank accounts, IRAs, 401(k)s, and life insurance policies operate outside probate and legally override the terms of a will or trust, sending those assets to mismatched or outdated recipients regardless of what the written estate plan says.
- **PROOF:** Glenn R. Matecun ("Top Five Estate Planning Mistakes") notes that routine reviews repeatedly uncover bank accounts, IRAs, and insurance policies whose beneficiary forms conflict with what the client's will and trust specify. ([source](https://www.youtube.com/watch?v=yZTJWQXPQZs))

### `PERS-151` — child_joint_bank_account_creditor_exposure (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT add your adult child directly onto your personal bank account as a joint owner for convenience or informal inheritance.
- **WHEN:** Attempting to simplify bill-paying or avoid probate on cash accounts by adding a son or daughter onto an existing bank account while alive.
- **WHY:** Adding a child directly onto title gives them an attachable ownership interest immediately while you are still living; if that child gets into a car accident, goes through a divorce, or faces personal creditors, claimants can reach into and seize your bank account.
- **PROOF:** Glenn R. Matecun ("Top Five Estate Planning Mistakes") warns that placing a son directly on a bank account exposes the parent's funds during the parent's lifetime to the son's car accidents, divorces, and creditors. ([source](https://www.youtube.com/watch?v=yZTJWQXPQZs))

### `PERS-152` — startup_equity_iso_amt (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER assume a massive AMT capital loss from crashed ISO shares can be carried back or deducted in full against prior-year AMT.
- **WHEN:** When selling or writing off ISO shares in a year after exercise where the AMT cost basis far exceeds the collapsed sale price.
- **WHY:** Even though AMT creates a higher separate tax basis in exercised ISO shares, the standard $3,000/year ($1,500 married filing separately) capital loss deduction limit applies equally under AMT, blocking a lump-sum offset or carryback.
- **PROOF:** U.S. Tax Court precedent in Merlo v. Commissioner (Journal of Accountancy): upheld that separate AMT basis capital losses remain strictly capped at $3,000/year ($1,500 MFS) and cannot carry back to erase prior-year AMT. ([source](https://www.journalofaccountancy.com/issues/2006/sep/cancapitallossesbecarriedbackfortheamt/))

### `PERS-157` — retirement_prohibited_transactions (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER borrow from an IRA, sell personal property to it, or use IRA-owned property for personal benefit even briefly.
- **WHEN:** When using a self-directed IRA to invest in real estate, private business deals, or related-party transactions involving disqualified persons.
- **WHY:** Under IRC § 4975 and § 408(e)(2)(A), a prohibited transaction strips the entire IRA of tax-exempt status retroactively to January 1 of that year, taxing 100% of the account balance as ordinary income plus early-distribution penalties.
- **PROOF:** U.S. Tax Court ruling in Marks v. Commissioner under IRC § 408(e)(2)(A) (Greenleaf Trust): affirmed that a prohibited transaction deems 100% of the IRA distributed on January 1 of the violation year with ordinary income and penalty taxes. ([source](https://greenleaftrust.com/missives/ira-prohibited-transactions-beating-the-irs-with-its-own-rules/))

### `PERS-171` — litigation_evidence_spoliation (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER route board, special-committee, or crisis communications through auto-deleting Signal or casual WhatsApp threads once dispute risk arises
- **WHEN:** Legal counsel flags potential stockholder, buyer, or co-founder litigation, or executives move sensitive deal discussions off corporate email onto disappearing messaging apps
- **WHY:** Ephemeral chat settings adopted around foreseeable disputes invite adverse judicial inferences that strip away corporate safe-harbor credibility in Delaware Chancery, while surviving co-party chat backups are routinely subpoenaed as smoking-gun trial exhibits in federal criminal prosecutions.
- **PROOF:** In In re Cloudflare, Inc. Stockholder Litigation, Consol. C.A. No. 2026-0772-JTL (Del. Ch. Oct. 16, 2026), founders and directors used auto-deleting Signal chats despite advice to anticipate litigation, destroying credibility in Chancery; in U.S. v. Javice (2025), private WhatsApp chats (GX 801-18, GX 801-45) and false civil counterclaims became prosecution exhibits and triggered PSR § 3C1.1 obstruction findings. ([source](https://www.reedsmith.com/our-insights/blogs/viewpoints/102o5se/delaware-court-of-chancery-enjoins-founder-control-recapitalization-despite-appro/))

### `PERS-177` — founder_equity_governance (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER execute a conflicted reverse-forward stock split via loyalist directors and secret valuations to squeeze out a minority co-founder
- **WHEN:** A majority founder attempts to eliminate a departed or dissenting co-founder/relative's unvested-free equity via unilateral board packing or cash-out splits
- **WHY:** Self-interested squeeze-outs trigger Delaware's entire fairness standard (requiring proof of both fair dealing and fair price), empowering Chancery to claw back the controller's own shares via constructive trust and impose personal bad-faith fee-shifting.
- **PROOF:** In Ramadurgam v. Destiny XYZ Inc., C.A. No. 2024-0057-PAF (Del. Ch. July 23, 2026), Destiny Tech100's controller appointed two loyalists, hired a banker secretly, and held a cameras-off Zoom meeting sharing the valuation in chat to cash out a co-founder who requested independent directors; Chancery ruled the squeeze-out failed entire fairness, imposed a constructive trust restoring plaintiff's relative equity, and shifted attorneys' fees personally for bad faith. ([source](https://www.hirschlerlaw.com/newsroom-publications-delaware-court-of-chancery-imposes-constructive-trust-over-founders-shares))

### `PERS-002` — credit-card (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT rely on store-card billing reminders to pay off a deferred-interest 0% promotional balance before the expiration date.
- **WHEN:** When holding a deferred-interest promotional balance on a retail credit card with a fixed payoff deadline.
- **WHY:** Lenders profit from missed deadlines and may omit clear payoff alerts; missing the promotional cutoff by even a day triggers retroactive interest assessed from the original purchase date rather than only on the remaining balance.
- **PROOF:** Retail deferred-interest plans may not send a bill when final payoff is due, letting the customer slip past the cutoff date and triggering interest owed retroactively from the original date of purchase. ([source](https://money.stackexchange.com/a/303))

### `PERS-004` — debt (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT make extra payments on a long-term mortgage or student loan without verifying they are applied to principal rather than future interest and checking for prepayment penalties.
- **WHEN:** When sending extra money above the scheduled monthly installment on an amortizing mortgage or student loan.
- **WHY:** Loan servicers may apply uninstructed overpayments toward future scheduled interest/installments instead of reducing principal balance, negating compound interest savings, or trigger contractual early-repayment fees.
- **PROOF:** Early extra payments on multi-year loans create large compound savings only if applied to principal rather than interest and not offset by early repayment penalties. ([source](https://money.stackexchange.com/a/3795))

### `PERS-154` — startup_equity_83b (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** NEVER file an IRC Section 83(b) election with substantial upfront tax outlay unless you have high conviction you will clear the vesting schedule.
- **WHEN:** When early-exercising options or taking restricted stock with a meaningful spread subject to a multi-year vesting cliff or high termination risk.
- **WHY:** Filing an 83(b) election accelerates income recognition to the grant or exercise date; if you leave or are terminated before vesting and forfeit the unvested shares, you cannot easily reclaim the upfront taxes already paid.
- **PROOF:** IRC Section 83(b) forfeiture rule (Sprintlaw): election cannot be undone once filed, and subsequent forfeiture of unvested shares does not permit easily reclaiming taxes paid upfront. ([source](https://www.sprintlaw.com/articles/83-b-election-timing-what-to-review-before-a-new-deal-or-raise/))

### `PERS-161` — retail_0dte_microstructure (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** NEVER mistake low nominal contract prices or exchange "price-improvement" auctions on 0DTE options for low effective transaction drag.
- **WHEN:** When retail traders repeatedly trade single-leg, upfront-debit, or high-implied-volatility 0DTE index options expecting lottery-like intraday payoffs.
- **WHY:** Exchange price improvement narrows quoted ticks without neutralizing rapid intraday gamma/theta decay and bid-ask crossing drag, turning high-frequency single-leg 0DTE trading into a structural net transfer to market makers.
- **PROOF:** Beckmeyer, Branger, & Gayda (Dec 2023) studied Cboe SPX retail trades (Feb 2021–Sept 2023; >75% of retail SPX volume in 0DTE, 72% 1-contract orders): despite smaller effective spreads from Cboe's AIM auction, retail traders lost >$125M total ($241K/day, surging to $350K/day after May 16, 2022 daily expirations), with >$90M lost purely to transaction costs and >$100M lost in single-leg positions. ([source](https://wp.lancs.ac.uk/fofi2024/files/2024/04/FoFI-2024-146-Leander-Gayda.pdf))

### `PERS-165` — equity_compensation (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** NEVER delay an intended exercise-and-hold ISO transaction until the second half of the calendar year if you need share proceeds to pay AMT.
- **WHEN:** An employee plans to exercise ISOs and hold 12+ months for qualified LTCG treatment while relying on the stock itself to cover tax due.
- **WHY:** AMT from an ISO exercise is due by April 15 of the following year, while qualified disposition requires holding >1 year post-exercise; exercising after mid-April forces the tax deadline to arrive before a qualified sale can occur, creating a forced liquidity crunch or early disqualification.
- **PROOF:** Kitces.com (Zajac, Oct 2025, Examples 3 & 4) shows a July 2025 ISO exercise triggers 2025 AMT due April 2026 before the 1-year qualified hold expires in July 2026, whereas a March 1, 2025 exercise satisfies the 1-year hold in March 2026—funding the April 2026 AMT bill directly from qualified sale proceeds. ([source](https://www.kitces.com/blog/incentive-stock-options-iso-amt-financial-plan-taxes-portfolio/))

## Tier A — Empirical Failure Modes & Postmortems (42)

### `PERS-032` — freelancing:contracts (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT demand a 50% upfront deposit on multi-month or multi-year contracts, nor weight the final milestone smaller than earlier milestones.
- **WHEN:** When structuring payment schedules for long-duration (multi-month to multi-year) projects.
- **WHY:** Requiring half of a large multi-year sum before work begins creates prohibitive counterparty risk for the client, while under-weighting the final milestone weakens the contractor's financial incentive to finish end-stage deliverables.
- **PROOF:** Top answer (22 upvotes) contrasts short single-deliverable jobs (50% upfront / 50% delivery) with multi-month/year projects where 50% upfront blocks client buy-in and a larger final milestone preserves completion incentive and client satisfaction. ([source](https://freelancing.stackexchange.com/a/470))

### `PERS-153` — startup_equity_iso_amt (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT rely on the Form 8801 Minimum Tax Credit to quickly refund ISO AMT cash if your future income drops.
- **WHEN:** When forecasting post-exercise cash recovery after an ISO AMT event followed by layoff, lower compensation, or stock collapse.
- **WHY:** While Form 8801 Minimum Tax Credits carry forward indefinitely, they can only be claimed in years when regular income tax exceeds tentative minimum tax; low or stagnant future income traps the cash with the IRS for years.
- **PROOF:** IRS Form 8801 Minimum Tax Credit rules (Propulsion Capital Management): MTC offsets tax only to the extent regular tax exceeds tentative minimum tax, delaying recovery indefinitely without high future ordinary income. ([source](https://www.propulsioncapitalmanagement.com/post/recovering-the-amt-credit-after-an-iso-exercise-a-multi-year-process))

### `PERS-179` — minority_dilution_remedies (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT rely on post-hoc direct stockholder litigation to remedy voting dilution without contractual vetoes or Rule 23.1 demand-futility readiness
- **WHEN:** Accepting minority founder, advisor, or early-employee common equity under a controlling stockholder without explicit charter protective provisions or vesting parity
- **WHY:** Because Delaware bars direct dilution claims under Brookfield, diluted minority holders cannot sue individually in their own right and face immediate Rule 23.1 dismissal unless they overcome strict board demand-futility barriers.
- **PROOF:** As analyzed by Harvard Law CorpGov (June 5, 2025) on the April 10, 2025 dismissal of BGC's Up-C reorganization suit under Tooley and Brookfield Asset Management v. Rosson (overruling Gentile), Delaware treats controller voting-power dilution claims as exclusively derivative rather than direct, causing failure to plead demand futility under Chancery Rule 23.1 to end in threshold dismissal. ([source](https://corpgov.law.harvard.edu/2025/06/05/court-finds-up-c-reorganization-claim-derivative/))

### `PERS-170` — retirement_drawdown (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:monte_carlo_quant`)
- **DON'T:** NEVER lock retirement spending onto a rigid inflation-adjusted 4% track without pre-committed upside ratcheting guardrails.
- **WHEN:** A retiree adopts a static worst-case-calibrated safe withdrawal rate with no pre-defined rules to raise spending after strong early markets.
- **WHY:** Compounding creates severe positive skewness in return sequences: calibrating purely to the bottom-decile sequence without dynamic upward guardrails forces most retirees into severe permanent under-consumption, leaving 2x–6x unspent wealth at death.
- **PROOF:** Michael Kitces (Feb 20, 2019) shows that at a 4% initial withdrawal rate, the 10% probability of finishing with roughly starting principal equals the 10% probability of finishing with 6x starting principal (>800% growth), and at 5% early depletion odds equal tripling starting principal after 30 years of draws. ([source](https://www.kitces.com/blog/url-upside-potential-sequence-of-return-risk-in-retirement-median-final-wealth/))

### `PERS-021` — credential_vs_continuity (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** Do not leave an already well-performing applied technical career for a multi-year Ph.D. expecting academic credentials alone to put you ahead in industry.
- **WHEN:** You already have positive momentum in an applied technical field (e.g., applied math and computing for national security) and consider pausing for a 4-year doctoral degree.
- **WHY:** Although the Ph.D. increases formal qualification, exiting the workforce breaks career continuity and puts you roughly four years behind peers in industry tenure, progression, and compounding opportunities.
- **PROOF:** Ask HN thread "What huge mistake did you make early in your career?" (id=27548204), comment by [graycat] on leaving DC applied math/national security computing for a 4-year applied math Ph.D. ([source](https://news.ycombinator.com/item?id=27548204))

### `PERS-030` — freelancing:contracts (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT quote fixed-price contracts from high-level gut estimates or un-decomposed task blocks larger than one day.
- **WHEN:** When scoping and pricing fixed-bid software or web development projects.
- **WHY:** Coarse estimates overlook component-level implementation, data-population effort, and bug remediation, causing actual labor to exceed the fixed-hour budget while the contract caps revenue at the quoted fee.
- **PROOF:** Freelancer quoted $2,500 for 45 hours on a WordPress theme and hit 45 hours unfinished; top answer (33 upvotes) mandates decomposing pages into components and 1–2 hour subtasks plus a 30% bug buffer. ([source](https://freelancing.stackexchange.com/a/79))

### `PERS-031` — freelancing:contracts (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT absorb post-signoff external shifts (new laws, third-party API changes, user requests) or client-side disciplines (QA, art, mockups) as free "little updates".
- **WHEN:** After client sign-off when maintaining goodwill with small post-launch requests.
- **WHY:** Failing to separate your own code bugs from external environment changes and non-dev roles creates an unbounded free-maintenance precedent where accumulated "little changes" quietly equal an entire unbilled site rebuild.
- **PROOF:** Top answer (26 upvotes) distinguishes defect warranty from billable external changes (laws, dependency APIs, user community requests) and explicitly excludes free QA, art, HTML/CSS mockups, or team collaboration. ([source](https://freelancing.stackexchange.com/a/64))

### `PERS-033` — freelancing:scope-creep (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER draft a fixed-price scope of work that lists only included deliverables without explicitly enumerating anticipated out-of-scope exclusions.
- **WHEN:** When writing statements of work for fixed-price software builds with predictable add-on features.
- **WHY:** Ambiguity around "a complete solution" allows clients to classify unquoted feature modules as included necessities, forcing you to either build unpriced modules for free or fight mid-project change-order disputes.
- **PROOF:** Client approved a forum layout and then demanded a comment star-rating module under the "fixed price for the solution"; top answer (14 upvotes) stresses explicitly defining both module specs and what is NOT in scope. ([source](https://freelancing.stackexchange.com/a/122))

### `PERS-037` — freelancing:scope-creep (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT fulfill ad-hoc support calls from a corporate client's staff during a flat-fee engagement without a single authorized requester or per-request hourly billing clause.
- **WHEN:** When executing a flat-fee project for a cost-conscious corporate client that declined a support retainer and gates budgets behind executive approval.
- **WHY:** Answering informal staff requests bypasses the CFO approval gate, leaving you trapped between eating unbilled support labor or having invoices rejected because the calling employee lacked spending authority.
- **PROOF:** Client refused a maintenance retainer and required CFO sign-off on estimates while support staff called directly during a flat-fee upgrade; top answer (5 upvotes) mandates either one authorized point of contact or contractual hourly billing (e.g., for every request >15 minutes). ([source](https://freelancing.stackexchange.com/a/3366))

### `PERS-038` — freelancing:scope-creep (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER offer unlimited revisions on fixed-price bespoke art, illustration, or logo projects—or accept piecemeal unbatched change requests.
- **WHEN:** When pricing fixed-fee creative work (illustrations, logos) or managing design proof cycles.
- **WHY:** Unlike minor text/layout edits, bespoke artwork requires full redrawing on each direction change, while unbatched single-item requests multiply turnaround overhead until effective hourly pay collapses on a small fixed fee.
- **PROOF:** Freelancer lost weekends to "aesthetics creep" on a tiny fixed-price art job; top answer (5 upvotes) specifically caps revisions on art/logos (unlike layout work) because full redraws cannot be done cheaply and requires bulked feedback. ([source](https://freelancing.stackexchange.com/a/3369))

### `PERS-039` — geographic_hub_lockin (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** Do not relocate away from a specialized geographic career hub assuming your career trajectory will transfer to another city without verified local demand.
- **WHEN:** Your career success was built inside a concentrated industry hub (e.g., Washington DC national security, NYC finance, or Silicon Valley) and you consider moving elsewhere.
- **WHY:** High-density opportunity markets for specialized domains are often unique to specific geographic hubs; leaving without concrete evidence of local demand severs the employer ecosystem that sustained your career.
- **PROOF:** Ask HN thread "What huge mistake did you make early in your career?" (id=27548204), comment by [graycat] on assuming a DC-rooted career would work outside DC. ([source](https://news.ycombinator.com/item?id=27548204))

### `PERS-040` — insurance (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT skip insurance on a vehicle or vessel solely because you can afford to lose the asset's purchase price, without evaluating third-party liability exposure.
- **WHEN:** Owning or operating assets (e.g., a $10,000 boat) whose standalone replacement cost would not cause financial hardship.
- **WHY:** Property policies typically bundle third-party liability coverage; foregoing the policy to save a small planned premium leaves you personally exposed if a guest is injured on your property or you damage someone else's property.
- **PROOF:** StackExchange answer (78 upvotes) on insuring a $10,000 live-aboard boat notes that while the asset loss may be bearable, most policies also cover liability if someone gets hurt on the boat or you cause damage with it. ([source](https://money.stackexchange.com/a/84412))

### `PERS-043` — scams (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER pass along unexplained inbound funds from an unknown sender by sending a documented outbound transfer or "gift" in your own name.
- **WHEN:** When someone sends money from an unidentified or third-party source into your account and asks you to forward or return it under a clean transaction label.
- **WHY:** Criminals use you to break the link to dirty funds; in a subsequent financial audit, the inbound money traces to criminal activity while your outbound transfer carries a clear paper trail under your identity, implicating you in laundering.
- **PROOF:** Money launderers transfer dirty funds from unidentified sources and have the recipient send a documented "gift" back; during an audit, the recipient must explain why an incarcerated criminal sent them $1,000 of drug money. ([source](https://money.stackexchange.com/a/68111))

### `PERS-049` — startup_equity_career_roi (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** Do not work purely for equity as an early Employee #1 or #2 with ambiguous founder status on the assumption that building a product from scratch will slot you into a more senior role after a failure.
- **WHEN:** Joining an early-stage startup for multiple years (e.g., 2.5 years) without cash pay or clear founder equity/status, expecting "learn a ton" greenfield experience to accelerate post-startup hiring level.
- **WHY:** Subsequent employers discount unexited startup titles and zero-to-one product experience, slotting you into the same level (legacy maintenance, bugs, and tickets) you would have received beforehand while leaving you with zero cash and worthless equity.
- **PROOF:** Ask HN thread "Founders whose startups have failed, where did life take you afterwards?" (id=8578514), comment by [michaelochurch] describing 2.5 years working purely for equity. ([source](https://news.ycombinator.com/item?id=8578514))

### `PERS-050` — workplace_incentive_misalignment (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** Do not burn yourself out doing invisible off-hours problem solving at nights and weekends while neglecting visible core-hours presence in a face-time-driven firm.
- **WHEN:** Working (especially as an hourly employee) in a high-visibility finance or hedge fund environment where coworkers and managers anchor on trading-hours presence ("asses in seats").
- **WHY:** Management evaluates contribution through observable presence during active trading hours rather than unseen off-hours work, so grinding alone at nights and weekends yields zero political credit, accelerates burnout, and leads to termination.
- **PROOF:** Ask HN thread "What huge mistake did you make early in your career?" (id=27548204), comment by [busterarm] on working off-hours as an hourly employee at a toxic hedge fund before getting burned out and fired within a year. ([source](https://news.ycombinator.com/item?id=27548204))

### `PERS-086` — freelance_tax_exemption_registration (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT incorporate or launch a one-person freelance business without checking and explicitly applying for first-year tax relief programs (such as France's 0% first-year tax program).
- **WHEN:** At company formation when registering a solo consultancy in jurisdictions with time-bounded startup or first-year tax incentives.
- **WHY:** First-year tax exemptions are not always granted automatically; failing to discover the program and submit the application on time forfeits a 0% first-year tax rate and forces full tax liability from day one.
- **PROOF:** HN practitioner `kffcc` in 'Ask HN: What mistakes did you make when starting as a consultant/freelancer?' highlighted a French one-person business program granting a 0% first-year tax rate that you only receive if you know it exists and apply. ([source](https://news.ycombinator.com/item?id=21728436))

### `PERS-087` — freelance_corporate_tax_structuring (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER default to employing yourself or choosing an arbitrary corporate structure in high-tax jurisdictions without modeling tax rates at your starting revenue tier.
- **WHEN:** When choosing a legal and payroll structure for a new freelance business while initial billing rates are still modest (e.g., in France).
- **WHY:** Employing yourself directly can trigger up to 70% in combined taxes, and an ill-fitted corporate structure can tax low early earnings at up to 45% instead of roughly 25%, wiping out early cash runway.
- **PROOF:** HN practitioner `kffcc` in 'Ask HN: What mistakes did you make when starting as a consultant/freelancer?' reported that in France employing yourself can cost 70% taxes and picking the right corporate structure at low initial rates cuts taxes from up to 45% down to ~25%. ([source](https://news.ycombinator.com/item?id=21728436))

### `PERS-089` — freelance_pricing_global_arbitrage (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT try to win $200/hour standalone hourly rates on a global remote marketplace against worldwide developer competition.
- **WHEN:** When pitching freelance software development or prototype builds on open worldwide platforms where buyers compare hourly rates across regions.
- **WHY:** Developers with equivalent technical skills in lower-cost economic climates view $50/hour as a better living than $200/hour is in Silicon Valley, making $200/hour impossible to justify unless you charge fixed project prices like $3,500 and deliver in a fraction of the hours.
- **PROOF:** HN thread "Show HN: Betatype" (commenter lugg) on why $200/hr hourly billing loses to global $50/hr parity unless fixed-price prototypes ($3,500) let fast builders finish in 1/10th the time. ([source](https://news.ycombinator.com/item?id=7664240))

### `PERS-091` — remote_client_channel_selection (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT build your remote freelance pipeline on commodity platforms like Upwork when higher-tier vetted networks like Gigster or Toptal are accessible.
- **WHEN:** When transitioning to remote-only software freelancing without an existing local or personal client network.
- **WHY:** Open marketplaces compress project quality, client sophistication, and pay into a commodity race, whereas vetted networks like Toptal (long-term hourly) and Gigster (multi-gig scope and reputation pricing) place you in a completely higher tier of clients, resume-building projects, and peer collaborators.
- **PROOF:** HN thread "Ask HN: How do you find clients when you have no network and can only do remote?" (commenter gameproducer) contrasting Gigster and Toptal client quality, project variety, and compensation against Upwork. ([source](https://news.ycombinator.com/item?id=14842684))

### `PERS-098` — technical_advisory_scoping (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT treat every "build X for me" inquiry from a non-technical founder or struggling team as a pure code-writing contract.
- **WHEN:** When approached by non-technical business owners hiring outside devs or startups whose existing internal or external developers are stuck.
- **WHY:** Defaulting to hands-on coding overlooks what the client actually lacks—independent verification that another contractor delivered real value, diagnostic recovery/training for stalled teams, or strategic tech guidance—costing you higher-leverage advisory retainers.
- **PROOF:** HN thread "Ask HN: How do you find clients?" (commenter IceCreamYou) breaking down three recurring non-coding client engagements: contractor verification, dev-team rescue/training, and startup tech strategy. ([source](https://news.ycombinator.com/item?id=4471030))

### `PERS-102` — consulting_rate_calculation (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER set your independent consulting hourly rate equal to 1x your full-time employee salary hourly equivalent.
- **WHEN:** When calculating your freelance or consulting hourly rate while transitioning out of a salaried tech role (such as a $200K-$300K FAANG package).
- **WHY:** Full-time employment hides massive non-salary compensation, benefits, taxes, and paid non-billable hours; billing at 1x salary ($100-$150/hr instead of the 2x benchmark of $200-$300/hr) leaves you earning far less per real hour after unbilled gaps and self-employment overhead.
- **PROOF:** HN thread "Ask HN: When to make the jump to freelance/consultant?" (commenter throwaway81523) establishing the 2x FTE hourly rule ($300/hr for $300K total comp, or $200/hr on $200K base salary). ([source](https://news.ycombinator.com/item?id=34400435))

### `PERS-105` — enterprise_consulting_macro_risk (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT assume enterprise backlog for new-product consulting guarantees steady demand during an economic downturn.
- **WHEN:** When forecasting consulting demand from large enterprise clients or deciding whether to rely on new product builds versus ongoing support retainers.
- **WHY:** Enterprise budgets split into new product development (which requires upfront investment and gets cut first in recessions) and existing-system support (which stays nearly flat with ~5% annual attrition), so pure new-build consultants face abrupt freezes while support contracts endure.
- **PROOF:** HN thread "Ask HN: When to make the jump to freelance/consultant?" (commenter simne) dissecting enterprise economics into new-product investment vs steady existing-product support (~5%/year US enterprise decline). ([source](https://news.ycombinator.com/item?id=34400435))

### `PERS-107` — creative_agency_contract_scoping (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT write generic "includes three rounds of feedback" clauses in creative agency agreements without specifying which exact deliverable phase each round covers.
- **WHEN:** When drafting a statement of work or client agreement for design, branding, print, or website projects.
- **WHY:** Unanchored feedback clauses leave open whether rounds apply only to sketches, to polished designs, or to press-ready and live beta builds, stripping you of contractual leverage when clients demand late-stage overhauls across every milestone.
- **PROOF:** Michael Janda ("This Simple Trick Stops Scope Creep Fast!") calls out generic "three rounds of feedback" contract language as ambiguous across sketches, design, press-ready files, and live beta builds, advising agencies to specify exact named rounds instead. ([source](https://www.youtube.com/watch?v=-aF18aLoOec))

### `PERS-108` — creative_agency_project_estimation (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT scope or promise "one round of design" in a client proposal when real projects inevitably require multi-stage iteration across sketches, comps, and production files.
- **WHEN:** When estimating project timelines, revision budgets, and deliverable milestones for a creative client engagement.
- **WHY:** Clients almost never approve creative work without iterating; real engagements routinely run ~8 rounds (initial sketches, revised sketches, first/second design, final approval, and press-ready rounds), so 1-round pricing immediately blows past budget.
- **PROOF:** Michael Janda ("This Simple Trick Stops Scope Creep Fast!") states "nobody gets one round of design" and walks through how a typical creative project actually expands to around eight rounds across sketches, design, approval, and press-ready feedback. ([source](https://www.youtube.com/watch?v=-aF18aLoOec))

### `PERS-113` — project_governance_triple_constraint (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER kick off a project without locking a Scope, Time, and Budget Priority Matrix with senior management that defines which axis is constrained, optimized, or flexible.
- **WHEN:** At project initiation with executive sponsors before delivery pressure and competing stakeholder requests begin.
- **WHY:** If trade-off rules are not agreed upon while stakes are calm, mid-project scope requests force ad-hoc political negotiations where scope expands while deadlines and budgets remain frozen, guaranteeing burnout or missed targets.
- **PROOF:** Adriana Girdler ("Project Management Scope Creep [MANAGE IT LIKE A PRO]") recommends completing the Scope/Time/Budget Priority Matrix with senior management at project start ("when things are fine, easy-peasy") to pre-authorize trade-off boundaries. ([source](https://www.youtube.com/watch?v=_c-qzFV5yM4))

### `PERS-115` — agency_subcontracting_business_model (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT walk away from a client project inquiry solely because the required technical craft (e.g., web development, 3D, or video) is outside your personal execution skillset.
- **WHEN:** When a solo practitioner or small studio receives client inquiries for deliverables outside their in-house technical capabilities.
- **WHY:** Restricting offers to your own hands-on skills caps business revenue to personal capacity and forfeits high-value client relationships that could be profitably fulfilled by subcontracting best-in-class specialists under your direction.
- **PROOF:** Chris Do on The Futur ("Am I An Entrepreneur? How to make the transition from design to business") contrasts selling "what you do" versus "what the world can do," explaining how he sells websites and video by hiring specialists like Al Martinez and marking up their cost. ([source](https://www.youtube.com/watch?v=gm66Etsi2-c))

### `PERS-116` — agency_subcontractor_pricing_margin (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT price subcontracted agency engagements at a thin margin above vendor cost ("the fool's rate"); always quote enough to hire the best specialist available plus a wide markup gap.
- **WHEN:** When pricing a client project for a 1-, 2-, or 5-person shop that will rely on hired specialists or external vendors.
- **WHY:** Slim markups provide no cushion for inevitable mistakes, client revisions, misfires, or project contingencies; a single unexpected round of rework or vendor overrun wipes out your margin and leaves you paying out of pocket.
- **PROOF:** Chris Do on The Futur ("Am I An Entrepreneur? How to make the transition from design to business") warns "don't get the fool's rate" and advises creating a big markup gap over top-tier contractor costs to absorb mistakes, changes, and contingencies. ([source](https://www.youtube.com/watch?v=gm66Etsi2-c))

### `PERS-117` — agency_financial_accounting_pricing (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT confuse gross profit (revenue minus cost of goods sold) with net profit or price client engagements from direct production line items while omitting unbilled company overhead.
- **WHEN:** When building project budgets, evaluating agency margins, or setting rates after moving beyond solo freelancing.
- **WHY:** Essential non-billable overhead—including bookkeeping, legal/attorney counsel, founder time, and office intangibles—cannot be billed as direct project COGS line items, so pricing only against COGS drains cash reserves and makes the agency unprofitable.
- **PROOF:** Chris Do on The Futur ("Am I An Entrepreneur? How to make the transition from design to business") distinguishes gross profit (revenue minus COGS) from net profit, noting that his own role, bookkeeper Monica, and the company attorney are not project line items yet must be paid out of that margin. ([source](https://www.youtube.com/watch?v=gm66Etsi2-c))

### `PERS-119` — agency_cashflow_runway_calculation (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER calculate agency survival runway without subtracting a full 1-month "worry date" buffer from (cash in bank + unpaid invoices) / monthly overhead.
- **WHEN:** When assessing how many months a design or consulting agency can survive if zero new client revenue arrives.
- **WHY:** Waiting until your raw cash runway hits zero leaves no lead time to execute layoffs or cut fixed overhead, forcing a sudden "hard landing" insolvency instead of a controlled course correction one month earlier.
- **PROOF:** The Futur (citing Mike Janda) in "Am I An Entrepreneur? How to make the transition from design to business." computes total accounts receivable (cash in bank + unpaid invoices) divided by monthly overhead (e.g., $100 / $25 = 4 months) and subtracts 1 month to set a 3-month "worry date" trigger before zero. ([source](https://www.youtube.com/watch?v=gm66Etsi2-c))

### `PERS-121` — agency_working_capital_credit_line (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT operate a client-services agency on invoice timing alone without securing a liquid bank line of credit sized above one month's overhead (e.g., $30k LOC for $25k monthly burn).
- **WHEN:** When covering recurring monthly agency payroll and fixed overhead while waiting on client invoice payments.
- **WHY:** Even healthy agencies face receivable delays; without a dedicated revolving line of credit scaled to your monthly burn rate, a few late client payments will freeze payroll and operations despite booked revenue.
- **PROOF:** The Futur in "Am I An Entrepreneur? How to make the transition from design to business." stresses that a pre-established liquid line of credit (illustrating $30k for a $25k monthly burn, scaled larger for bigger firms) is how businesses survive late-paying clients without getting stuck in a cash-flow trap. ([source](https://www.youtube.com/watch?v=gm66Etsi2-c))

### `PERS-123` — business_banking_relationship_tenure (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT hop between business banks or treat commercial banking as purely transactional instead of concentrating cash flow at one bank for multi-year tenure.
- **WHEN:** When managing commercial checking accounts, cash inflows/outflows, and credit sourcing over the life of an agency.
- **WHY:** Fragmented or short-term banking histories prevent relationship managers from seeing long-term cash-flow reliability, forfeiting VIP institutional status and proactive rate improvements on lines of credit.
- **PROOF:** The Futur host in "Am I An Entrepreneur? How to make the transition from design to business." credits staying with the same bank for 20 years while consistently moving money in and out for VIP status across branches and his banker Mark proactively calling with better rates and plans. ([source](https://www.youtube.com/watch?v=gm66Etsi2-c))

### `PERS-136` — ira_trust_beneficiary_structuring (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT name your revocable living trust as the beneficiary of your IRA when your heirs are responsible, harmonious adult children who need no asset oversight.
- **WHEN:** Designating beneficiaries on an IRA where adult children get along, manage money well, and have no special-needs protections required.
- **WHY:** Routing an IRA through a living trust unnecessarily forces heirs into extra complexity with lawyers, accountants, and financial advisors, whereas naming adult children directly in equal shares lets them claim funds straight from the custodian with a death certificate.
- **PROOF:** American Estate Planning Series (attorney Paul Rabalais) advising parents of capable adult children to name each child directly on the IRA instead of routing the IRA through a living trust. ([source](https://www.youtube.com/watch?v=9KSD878UHFE))

### `PERS-137` — married_joint_trust_drafting (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER leave first-spouse-death mechanics or the split between income beneficiaries and principal beneficiaries ambiguously drafted in a married couple's living trust.
- **WHEN:** Married spouses drafting a joint revocable living trust governing lifetime administration, survivor rights, and ultimate inheritance.
- **WHY:** Imprecise trust language regarding income versus principal beneficiaries and what happens when the first spouse dies sparks conflict at the first death and prevents assets from passing according to either spouse's intent.
- **PROOF:** American Estate Planning Series (attorney Paul Rabalais) on poorly written trusts failing to separate income from principal beneficiaries and failing to nail down first-spouse-death outcomes. ([source](https://www.youtube.com/watch?v=9KSD878UHFE))

### `PERS-145` — specific_bequest_ademption_ambiguity (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT leave specific asset-to-child distribution clauses un-updated after selling a named property, acquiring new real estate, or losing a named beneficiary.
- **WHEN:** Managing a living trust that assigns specific properties to specific beneficiaries (e.g., Property 1 to Child 1, Property 2 to Child 2) across property sales, acquisitions, or beneficiary deaths.
- **WHY:** If a specifically devised property is sold, a new asset is acquired, or a named beneficiary dies without fallback clauses or a trust amendment, the document creates unresolved ambiguity over replacement proceeds and how unmentioned property must be divided.
- **PROOF:** Talai Law Offices, Inc. ("LAWYER: 5 Mistakes to AVOID When Creating a California Living Trust") details how selling a specifically assigned property or acquiring new property without updating specific-distribution clauses creates distribution ambiguity. ([source](https://www.youtube.com/watch?v=PbPIa8In_Ts))

### `PERS-150` — retirement_account_beneficiary_tax_trap (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT name beneficiaries on 401(k)s or IRAs without evaluating the specific retirement-account income tax consequences with an estate planning attorney.
- **WHEN:** Designating primary or contingent beneficiaries on tax-deferred 401(k) and IRA retirement accounts within an estate plan.
- **WHY:** Retirement accounts carry distinct statutory tax and distribution consequences depending on the beneficiary structure chosen; assigning beneficiaries blindly without retirement-tax analysis triggers avoidable income tax burdens for heirs.
- **PROOF:** Glenn R. Matecun ("Top Five Estate Planning Mistakes") highlights that clients routinely misunderstand the specific tax consequences of naming beneficiaries on 401(k)s and IRAs compared to non-retirement assets. ([source](https://www.youtube.com/watch?v=yZTJWQXPQZs))

### `PERS-155` — variable_annuity_share_classes (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER purchase a short-surrender L-share variable annuity if your holding horizon is long-term or you are attaching a long-term income rider.
- **WHEN:** When evaluating multi-share-class deferred variable annuities (B-share vs. L-share) for retirement income or multi-decade accumulation.
- **WHY:** L-share variable annuities trade a shorter surrender period for permanently higher ongoing mortality and expense charges; holding long-term or pairing with long-term income riders creates severe uncompensated fee drag.
- **PROOF:** FINRA multi-share-class variable annuity enforcement actions (Carlton Fields): firms penalized for recommending short-term L-share contracts with higher mortality/expense fees to long-horizon investors or income-rider buyers. ([source](https://www.carltonfields.com/insights/publications/finra-fines-firms-for-not-supervising-l-share-annu))

### `PERS-158` — consumer_credit_fintech (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT treat employer-partnered Earned Wage Access (Covered EWA) expedite fees and tips as TILA-regulated or capped credit charges.
- **WHEN:** When employees repeatedly draw accrued wages early through Covered EWA apps charging optional expedite fees or voluntary tips.
- **WHY:** Under the CFPB advisory opinion, Covered EWA advances (capped at accrued wages with no legal recourse or credit underwriting) are not 'credit' under Regulation Z, excluding expedite fees and tips from TILA APR disclosures.
- **PROOF:** CFPB Earned Wage Access Advisory Opinion (Thomson Reuters): excludes employer-partnered non-recourse Covered EWA from Regulation Z 'credit', meaning expedite fees and voluntary tips are not treated as TILA finance charges. ([source](https://tax.thomsonreuters.com/news/cfpb-issues-advisory-opinion-clarifying-earned-wage-access-is-not-credit-under-tila/))

### `PERS-166` — equity_compensation (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER assume AMT paid on an ISO exercise is an automatically refundable prepayment recoverable on a predictable schedule.
- **WHEN:** A taxpayer pays substantial ISO AMT during a peak-compensation year and subsequently faces income declines, layoffs, or low regular-tax headroom.
- **WHY:** Excess AMT generates a nonrefundable Minimum Tax Credit that can only be claimed in years when regular tax exceeds Tentative Minimum Tax; if income drops or regular-versus-TMT spreads narrow, the credit cannot be unlocked for years or decades.
- **PROOF:** NCEO guidance on Stock Options and AMT explains that Minimum Tax Credit (MTC) recovery in future years is strictly limited to the excess of regular tax over Tentative Minimum Tax (illustrated in Kitces Example 2: $50,000 AMT paid with $51,000 regular tax vs $43,000 TMT recovers only $8,000/yr, leaving $42,000 carried forward). ([source](https://www.nceo.org/articles/stock-options-alternative-minimum-tax-amt))

### `PERS-178` — founder_control_recapitalization (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER lobby, text resignation threats to, or pre-anchor special-committee directors during a founder-conflicted equity or control recapitalization
- **WHEN:** A special committee of nominally independent directors is formed to negotiate founder voting-control retention, secondary liquidity, or related-party terms
- **WHY:** Under Delaware's 2025 DGCL § 144 Safe Harbor Statute, disinterestedness alone no longer shields a transaction if back-channel founder pressure shows the committee lacked good faith, stripping statutory protection and restoring entire fairness injunction risk.
- **PROOF:** In In re Cloudflare, Inc. Stockholder Litigation, Consol. C.A. No. 2026-0772-JTL (Del. Ch. Oct. 16, 2026), founders sought a dual-class recapitalization enabling ~$2.1B in equity sales without losing 50.3% voting control (only 15.6%-17.7% outside votes favored it); despite 2025 DGCL § 144's disinterested-director presumption, late-night resignation texts, unauthorized assurances, and advisor 'narrative' notes showed a 'controlled mindset,' forfeiting safe harbor and enjoining the deal. ([source](https://www.reedsmith.com/our-insights/blogs/viewpoints/102o5se/delaware-court-of-chancery-enjoins-founder-control-recapitalization-despite-appro/))

### `PERS-027` — freelancing:contracts (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT engage in social coffee meetings, emotional persuasion, or non-payment discussions with a delinquent client who happens to be a friend after contract delivery.
- **WHEN:** After delivering completed contract work to a personal acquaintance or "friend" whose payment is past due.
- **WHY:** Social framing converts an unambiguous contractual debt into open-ended personal negotiation; the delinquent party already knows money is owed, so debating fairness or meeting socially only legitimizes stalling and delays small-claims action or collection.
- **PROOF:** Freelancer delivered an award-winning project under a signed contract nearly a year prior; the unpaid "friend" sought coffee "to get to know me better" and discussed personal goals, which the top answer (61 upvotes) identifies as stalling tactics requiring sole focus on "We have a contract. Pay me." or legal action/write-off. ([source](https://freelancing.stackexchange.com/a/6422))

### `PERS-100` — trigger_based_cold_outreach (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** NEVER send unresearched cold pitches to random local businesses without tying your outreach to a recent funding windfall or grant.
- **WHEN:** When cold-calling or emailing local businesses in your geographic market to land long-term website or software contracts.
- **WHY:** Businesses without fresh capital rarely have spare budget or urgency for web revamps, whereas scanning local news for recent grant recipients or funding windfalls targets owners actively looking to spend new cash on upgrading their online presence.
- **PROOF:** HN thread "Ask HN: How do you find clients?" (commenter CowboyRobot) landing long-term contracts by monitoring local news for businesses that recently won grants or windfall funding before cold calling. ([source](https://news.ycombinator.com/item?id=4471030))

### `PERS-174` — distressed_debt_windows (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT allow a distressed SBA EIDL to cross the 90-day hardship cutoff or 180-day Treasury cross-servicing transfer clock unaddressed
- **WHEN:** Cash runway drops below 90 days of debt service on an SBA EIDL loan while the company is still operating
- **WHY:** Missing the 90-day and 180-day statutory clocks permanently forfeits internal SBA hardship relief and reinstatement rights, compounding principal with 31 U.S.C. § 3717 interest, 6% penalties, and Treasury cross-servicing collection fees.
- **PROOF:** Alper Law's 2026 timeline shows SBA 50% six-month payment reductions require the loan to be current and <90 days past due; at 120 days Treasury Offset begins, and at 180 days the SBA charges off the loan and transfers servicing to Treasury (cross-servicing exemption expired March 31, 2026), locking out SBA reinstatement and shifting settlement to Treasury norms of roughly 50% of an inflated balance carrying fees and 6%/yr penalties. ([source](https://articles.alperlaw.com/florida-asset-protection/florida-judgment-collection-laws/eidl-loan-default/))

## Tier B — Behavioral, Cognitive & Social Mechanics (18)

### `PERS-054` — scams (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT proceed with a suspicious financial proposition merely because you cannot reverse-engineer the exact mechanism by which the counterparty could scam you.
- **WHEN:** When a high-stakes deal fails the smell test by deviating from standard legal or banking protections, yet you feel tempted to proceed because you cannot pinpoint the exact fraud vector.
- **WHY:** Counterparties frequently omit critical paper-trail or jurisdictional details; insisting on a complete causal proof of fraud before walking away exposes you to novel or adapted variants engineered specifically to defeat known checklists.
- **PROOF:** Relying on knowing a specific scam script ("A then B then C") fails when a cleverer scammer adapts so "A does not apply" while still exploiting omitted paper-trail details or jurisdictional loopholes outside regular safeguards. ([source](https://money.stackexchange.com/a/88217))

### `PERS-080` — personal_guaranty_drafting (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT accept indirect obligation language like "the undersigned agree to see that he is paid" in lieu of an explicit direct promise to pay.
- **WHEN:** When controlling shareholders sign a personal commission memorandum for corporate fundraising while the cash-strapped corporation itself is not a signatory.
- **WHY:** Phrasing that signers will "see that" the finder is paid—rather than directly promising to pay—creates structural ambiguity over whether the individuals assumed primary personal liability or merely undertook to procure corporate payment once stock placement fails.
- **PROOF:** Scudder v. Hoyt (NY Appellate Division, 1926-06-04): July 24, 1917 memorandum signed by J. M. Hoyt and C. B. Little without the corporation stated "the undersigned agree to see that he is paid his commission" after treasury stock failed to sell. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `PERS-082` — freelance_unpaid_spec_work (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER build a working demo site or half-populated pages (even with lorem ipsum) for a prospective freelance client before taking payment.
- **WHEN:** During early sales pitches with inbound web design or development leads who ask to see something before signing or paying a deposit.
- **WHY:** Doing uncompensated speculative setup shifts all commitment risk onto you; prospects routinely stall with 'I'll get back to you' or drag out delivery indefinitely after extracting free prototype labor.
- **PROOF:** HN practitioner `mattbgates` in 'Ask HN: What mistakes did you make when starting as a consultant/freelancer?' built half-page lorem-ipsum demo websites without payment, only for prospects to vanish or stall indefinitely. ([source](https://news.ycombinator.com/item?id=21728436))

### `PERS-084` — freelance_client_self_inflicted_fixes (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER rush to fix client-inflicted website or system mistakes for free outside your scope when the client broke things themselves.
- **WHEN:** After handing over CMS, admin, or website edit access to a freelance client who subsequently modifies content or settings and breaks the site.
- **WHY:** Immediately rescuing self-inflicted client errors without billing or pushback trains the client to treat your time as an unlimited free warranty for their own operational mistakes.
- **PROOF:** HN practitioner `mattbgates` in 'Ask HN: What mistakes did you make when starting as a consultant/freelancer?' recounted clients going into their websites, making mistakes unrelated to his work, and him rushing to fix everything for them. ([source](https://news.ycombinator.com/item?id=21728436))

### `PERS-088` — freelance_skill_positioning_specialization (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT market yourself as merely workplace-competent across 10 to 50 languages or frameworks instead of becoming world-class in one core stack.
- **WHEN:** When positioning a solo consulting or freelancing practice to attract inbound client work and command premium rates.
- **WHY:** Clients hire specialists to solve one specific stack problem reliably; generalist breadth across dozens of technologies creates zero inbound pull compared to deep reputation in a single niche.
- **PROOF:** HN practitioner `AlchemistCamp` in 'Ask HN: What mistakes did you make when starting as a consultant/freelancer?' noted clients only care that you know their one stack, and nobody chases generalist competence in 10–50 frameworks while clients beat a path to someone world-class in one. ([source](https://news.ycombinator.com/item?id=21728436))

### `PERS-093` — initial_client_rate_discounting (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT slash your freelance rate down to dirt-cheap levels just to win a first contract and build client goodwill.
- **WHEN:** When bidding on early remote contract postings with zero existing client relationships to establish initial trust and portfolio proof.
- **WHY:** While a modest strategic discount can reduce buyer friction on a first engagement so you can later raise rates, dropping to dirt-cheap pricing traps you with low-margin work and destroys the anchor needed to step up to sustainable rates.
- **PROOF:** HN thread "Ask HN: How do you find clients when you have no network and can only do remote?" (commenter tixocloud) advising modest initial rate flexibility to build trust while warning explicitly against going dirt-cheap. ([source](https://news.ycombinator.com/item?id=14842684))

### `PERS-099` — offline_referral_networking (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT neglect salespeople and former coworkers from unglamorous cubicle jobs or rely solely on pure technical skill to win freelance gigs.
- **WHEN:** When trying to source reliable, repeat freelance clients outside of cold online job boards.
- **WHY:** Salespeople constantly meet decision-makers who actually hold budgets for software work, and clients routinely hire freelancers they perceive as likable, trustworthy "good guys" over marginally more skilled strangers you cannot reach without warm social access.
- **PROOF:** HN thread "Ask HN: How do you find clients?" (commenter CowboyRobot) sharing that their most reliable clients came from past cubicle-job contacts and attending social events frequented by salespeople. ([source](https://news.ycombinator.com/item?id=4471030))

### `PERS-101` — value_based_pricing_qualification (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT quote value-based project fees to a prospective client who does not understand or buy into value-based pricing.
- **WHEN:** When presenting a high-margin fixed fee anchored to client business value rather than estimated hours worked.
- **WHY:** If the buyer does not grasp value-based economics—common among budget-constrained buyers compared to wealthier, ROI-oriented clients—they mentally divide your fee by your visible hours and reject the proposal as outrageously overpriced.
- **PROOF:** HN thread "Ask HN: How do you find clients?" (commenter Schwolop) noting that value pricing fails whenever the payee does not grok the concept and simply perceives the quote as too high. ([source](https://news.ycombinator.com/item?id=4471030))

### `PERS-114` — stakeholder_scope_management (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT blindly absorb or dismiss mid-project change requests without first investigating whether a legitimate business driver exists versus stakeholders misunderstanding downstream ramifications.
- **WHEN:** When stakeholders repeatedly approach the team during active delivery asking for extra items beyond the original scope.
- **WHY:** Expecting zero changes leaves you defenseless against constant stakeholder asks, while blindly accommodating requests from stakeholders ignorant of schedule and resource impacts causes cascading project paralysis.
- **PROOF:** Adriana Girdler ("Project Management Scope Creep [MANAGE IT LIKE A PRO]") notes that non-PM stakeholders rarely grasp how disruptive scope creep is and urges PMs to accept change as constant while investigating why each request is happening. ([source](https://www.youtube.com/watch?v=_c-qzFV5yM4))

### `PERS-118` — agency_sales_value_based_pricing (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT run a creative agency using school-taught hourly invoicing and CV/resume pitching while avoiding direct money conversations, orders-of-magnitude bidding, and asking for the sale.
- **WHEN:** When transitioning from a freelance designer to an agency founder negotiating scopes and budgets with prospective clients.
- **WHY:** Relying on hourly rates and portfolio credentials without value-based pricing, orders-of-magnitude qualification, and direct closing habits leaves you undercharging for business impact and losing deals by failing to ask for the sale.
- **PROOF:** Chris Do on The Futur ("Am I An Entrepreneur? How to make the transition from design to business") criticizes design schools for teaching hourly rates and CVs rather than value-based pricing, orders-of-magnitude bidding, financial dynamics, and how to talk money and ask for the sale. ([source](https://www.youtube.com/watch?v=gm66Etsi2-c))

### `PERS-126` — founder_financial_alert_delegation (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT drown a creative principal in granular accounting spreadsheets without establishing a trusted financial gatekeeper as a "canary in the coal mine" for new-business drops.
- **WHEN:** When structuring financial reporting between a creative agency founder, financial advisors, and an internal money manager or partner.
- **WHY:** Forcing a creative lead through excessive accounting minutiae triggers mental shutdown and avoidance, whereas pairing concise top-line health checks with an active gatekeeper watching cash movement catches pipeline drops immediately without paralyzing creative work.
- **PROOF:** The Futur host in "Am I An Entrepreneur? How to make the transition from design to business." notes that deep financial advisor sessions make his eyes glaze over and shut off his creative brain, so he tracks top-line health and retirement dates while relying on his wife moving money across accounts as a "canary in the coal mine" whenever new business slows. ([source](https://www.youtube.com/watch?v=gm66Etsi2-c))

### `PERS-130` — agency_inbound_prospect_vetting (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT publish generic website copy and messaging that hides your real standards instead of pre-vetting inbound prospects before they ever contact you.
- **WHEN:** When writing your agency website, positioning statements, and public communications to generate inbound leads.
- **WHY:** Bland, non-committal positioning fails to filter misaligned buyers upfront, flooding your sales pipeline with low-value prospects who waste discovery calls and later turn into clients you have to fire.
- **PROOF:** The Futur host in "Am I An Entrepreneur? How to make the transition from design to business." explains that "your website, who you are, all those things help to vet people—the way you write, the way you talk," which is how the agency intentionally attracts "powerful business people." ([source](https://www.youtube.com/watch?v=gm66Etsi2-c))

### `PERS-139` — joint_account_survivorship_disparity (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT pair different children as co-owners on separate bank or brokerage accounts under the assumption they will share the unequal balances fairly after you die.
- **WHEN:** A parent with multiple children puts one child's name on a high-value brokerage account ($250,000) and another child's name on a small checking account ($2,500).
- **WHY:** At death, each co-owned account passes outright to the surviving child named on that specific account rather than into an equalizing pool, creating extreme windfalls ($250,000 vs. $2,500) that trigger post-death family fights and litigation.
- **PROOF:** Greg Jimeno (Chesapeake Wills & Trusts) in 'The #1 Maryland Estate Planning Mistake', contrasting a son placed on a $250,000 brokerage account against a daughter placed on a $2,500 checking account. ([source](https://www.youtube.com/watch?v=CI_hFWJ3i5Y))

### `PERS-053` — interview_to_offer_leverage (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** Do not wait until offer negotiation to learn what Year-1 success looks like; never complete interviews without building a "role definition grid" of discrete, objective goals and proving past execution.
- **WHEN:** During the job interview loop prior to receiving a job offer.
- **WHY:** If you fail to extract the hiring manager's exact Year-1 deliverables (e.g., new market entry, pipeline generation, team hiring) and attach your past evidence to them during interviews, you lack the objective foundation required to justify higher compensation when an offer arrives.
- **PROOF:** Career coach Andy in "How to Negotiate Salary After Job Offer | Show Your Value in a Counteroffer" warns that "if you are not clear about what success looks like you can't make an argument by how well you're going to achieve that and the value you're going to create," advising candidates to map the employer's discrete goals in a role definition grid during interviews. ([source](https://www.youtube.com/watch?v=SjvS20YqUJ4))

### `PERS-097` — social_outbound_prospecting (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT send a cold sales pitch to a prospective client on social media before earning rapport through 3 to 4 intelligent replies.
- **WHEN:** When building a curated list of target businesses (such as a themed Twitter List) and spending 20-30 minutes daily engaging prospects.
- **WHY:** Pitching strangers immediately triggers defensive sales-spam rejection, whereas leaving 3-4 genuinely thoughtful replies on their posts shifts you into the "online friend" category so interested buyers check your bio and initiate inbound calls or emails themselves.
- **PROOF:** HN thread "Ask HN: How do you find clients?" (commenter betaout) detailing a 20-30 min/day Twitter List workflow where 3-4 intelligent replies converted prospects into inbound inquiries with zero pitching. ([source](https://news.ycombinator.com/item?id=4471030))

### `PERS-109` — client_presentation_scope_control (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** NEVER deliver a client design presentation without persistent visual round-progress indicators marking completed rounds with a slash and highlighting the active round or feedback step.
- **WHEN:** At the opening slide and closing "next steps" slide of every client milestone delivery presentation.
- **WHY:** Without a visible countdown of spent versus remaining rounds, dissatisfied clients panic early and endless-tweakers push into 20, 50, or 100+ unpaid iterations because they never feel the approaching boundary requiring final sign-off.
- **PROOF:** Michael Janda ("This Simple Trick Stops Scope Creep Fast!") demonstrates the gold-highlight and slash-through round tracker from a Google event booklet project and contrasts it with his early logo clients who dragged projects out to ~100 logos. ([source](https://www.youtube.com/watch?v=-aF18aLoOec))

### `PERS-110` — client_design_review_facilitation (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT unveil creative comps or layouts to a client before stating that specific round's objective and giving explicit guidelines on what type of feedback is useful.
- **WHEN:** Before presenting initial design concepts, mood boards, or layout spreads in a client review meeting.
- **WHY:** Untrained clients judge exploratory comps as finished production pieces or give unfocused critiques, derailing direction-setting rounds and forcing extra revision cycles later to resolve foundational alignment questions.
- **PROOF:** Michael Janda ("This Simple Trick Stops Scope Creep Fast!") details his Google booklet presentation script: setting the round objective ("establish the design direction") and coaching the client on what to evaluate (title treatment, patterns, brand match) before showing covers or spreads. ([source](https://www.youtube.com/watch?v=-aF18aLoOec))

### `PERS-111` — creative_direction_client_iteration (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT treat client "Frankenstein" feedback—combining elements from different design comps—as a process failure or refuse to synthesize preferences across concepts.
- **WHEN:** When presenting multiple design directions (e.g., three mockups) and the client mixes a title treatment from one with a layout or texture from another.
- **WHY:** Fighting cross-comp synthesis stalls collaboration and alienates clients who are simply articulating specific component preferences; failing to integrate those cues into a unified next-round comp needlessly prolongs approval.
- **PROOF:** Michael Janda ("This Simple Trick Stops Scope Creep Fast!") recounts the Google event booklet client taking most of one comp plus pieces from another, noting that designers already remix mood boards the same way and must merge feedback into a cohesive whole. ([source](https://www.youtube.com/watch?v=-aF18aLoOec))
