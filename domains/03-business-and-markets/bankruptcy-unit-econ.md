# Business & Chapter 11 Bankruptcies (`289` walls · `15` code-provable [5.2%] · `274` informal-only · `66` Diamond S3)

> SEC Chapter 11 & Item 4.02 restatements, DIP cliffs & scaling deaths  
> Pillar: [Business, Finance, Sales & Law](README.md) · [Epistemic Audit](../../EPISTEMIC_AUDIT.md) · [Root](../../README.md)

## Tier S — Hard Laws, Proofs, Filings, Recalls, Exploits & Precedents (206)

### `BIZ-183` — gpu_depreciation_debt_mismatch (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:monte_carlo_quant`)
- **DON'T:** DO NOT finance owned GPU clusters with high-yield debt amortized over 5-6 year accounting lives while silicon obsoletes every 18-24 months.
- **WHEN:** Operating leveraged neocloud or self-hosted GPU data centers funded by debt facilities backed by depreciating NVIDIA hardware.
- **WHY:** Long 6-year depreciation artificially inflates EBITDA while 18-24 month chip cycles crush year-3-to-6 rental pricing and collateral value, leaving interest expense larger than operating income and forcing continuous credit-market access to avoid maturity default.
- **PROOF:** CoreWeave depreciates GPUs over 6 years (up from 5 pre-2023) to post a 62% Q3 2026 Adjusted EBITDA margin, yet logged a $709M GAAP net loss ($846M net interest on ~$46.9B debt, $10.974B due 2027) and 5-yr CDS near 1,208 bps (61-68% implied default odds); Kerrisdale's GB200 model drops from ~20.5% EBIT at 6-yr life to <=0% at 4-5 yr lives, while H100s fell from $40k-$50k to $18k-$22k. ([source](https://www.useluminix.com/reports/industry-analysis/deep-dive-on-the-neocloud-gpu-rental-industry-coreweave-lambda-crusoe))

### `BIZ-193` — haas_borrowing_base_lockbox (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:monte_carlo_quant`)
- **DON'T:** NEVER finance deployed HaaS fleets with asset-backed credit facilities whose borrowing base marks down idle, churned, or impaired collateral without an unencumbered liquidity buffer.
- **WHEN:** When a HaaS operator uses asset-backed debt or warehouse lines with 60-80% advance rates, minimum DSCR or Asset Coverage Ratios, and mandatory borrowing-base compliance certificates.
- **WHY:** Customer churn, contract defaults, or hardware idling immediately removes units from eligible collateral, shrinking the borrowing base and triggering mandatory prepayments or a senior-lender lockbox cash sweep precisely when cash is needed to refurbish and redeploy hardware.
- **PROOF:** Stifel HaaS debt-structuring guidance highlights 60-80% advance-rate facilities with DSCR/ACR covenants and lockbox cash sweeps, while VanMoof's July 2023 bankruptcy trustee report listed EUR 77.9M owed to secured VC lenders led by TriplePoint out of EUR 143.8M total liabilities. ([source](https://bankwithstifel.com/insights/deep-tech-debt-hardware-as-a-service/))

### `BIZ-202` — cat_retention_escalation_insolvency (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:monte_carlo_quant`)
- **DON'T:** DO NOT model catastrophe reinsurance renewal risk solely as a premium rate-on-line increase without stress-testing statutory surplus against forced multi-fold retention attachment hikes.
- **WHEN:** Operating a thin-surplus regional or single-state catastrophe property insurer reliant on annual excess-of-loss (XoL) cat towers.
- **WHY:** When global reinsurers pull back from catastrophe-exposed states, they simultaneously raise pricing and push attachment retentions sharply upward. Regional carriers must then absorb far larger first-dollar catastrophe losses from both major hurricanes and regional convective storms out of thin statutory surplus, rapidly triggering insolvency and court-ordered liquidation.
- **PROOF:** Florida property insurers including FedNat Insurance Company and United Property & Casualty (UPC) saw hardening reinsurance markets force sharply higher catastrophe retentions alongside unaffordable tower costs; gross storm losses exhausted surplus and led to court-ordered liquidation of FedNat in September 2022. ([source](https://www.artemis.bm/news/fednat-says-q2-catastrophe-losses-wont-trigger-reinsurance/))

### `BIZ-004` — bank_holding_company_ring_fencing (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** Do not assume a parent bank holding company's Chapter 11 bankruptcy filing forces the closure or operational freeze of its subsidiary bank branches.
- **WHEN:** Evaluating customer-facing deposit continuity or counterparty risk when a bank holding company enters Chapter 11 while its operating bank subsidiary remains outside bankruptcy/receivership.
- **WHY:** The parent holding company reorganizes its holding-company debt and DIP obligations under Bankruptcy Court jurisdiction as a separate legal entity from the chartered bank, allowing subsidiary branches to continue normal customer operations.
- **PROOF:** AmericanWest Bancorporation (2010-10-28 Form 8-K): When the holding company filed voluntary Chapter 11 in the Eastern District of Washington and entered a DIP Credit Agreement on October 28, 2010, it explicitly disclosed that "the Bank's branches shall remain open and will continue serving their customers as usual." ([source](https://www.sec.gov/Archives/edgar/data/726990/000119312510239975/d8k.htm))

### `BIZ-007` — bond_indentures (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER assume a consensual, prepackaged Chapter 11 reorganization petition avoids triggering an Event of Default and automatic debt acceleration under existing bond indentures.
- **WHEN:** Filing a voluntary prepackaged Chapter 11 petition for a parent and finance-subsidiary issuers/guarantors with standard bankruptcy-default indenture clauses.
- **WHY:** Standard indenture ipso facto provisions (such as Section 6.1(11)(a)(i)) define the mere commencement of a voluntary bankruptcy case as an immediate Event of Default, automatically accelerating full principal and obligations across the debt stack with zero grace period regardless of prepackaged creditor consent.
- **PROOF:** CEDC's April 7, 2013 voluntary Chapter 11 filing to effectuate a prepackaged reorganization constituted an Event of Default under Section 6.1(11)(a)(i) of CEDC FinCo's 2016 Notes Indenture, triggering automatic acceleration of outstanding debt under SEC "Chapter 11 Covenant 8-K: CENTRAL EUROPEAN DISTRIBUTION CORP  (CIK 0001046880) (2013-04-08)".04. ([source](https://www.sec.gov/Archives/edgar/data/1046880/000119312513145696/d518135d8k.htm))

### `BIZ-011` — chapter11_tax_attribute_preservation (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT allow unrestricted common-stock transfers or stockholder declarations of worthlessness without court-ordered notice, hearing, and ownership-disclosure procedures upon entering Chapter 11.
- **WHEN:** Immediately upon a publicly traded corporation filing a voluntary Chapter 11 petition while holding valuable tax attributes (e.g., J. C. Penney on May 15-16, 2020).
- **WHY:** Unrestricted post-petition transfers of common stock or stockholder declarations of stock worthlessness can impair or forfeit the debtor estate's tax attributes; without immediate court-enforced notice, hearing, and ownership-reporting restrictions binding current and potential stockholders, ordinary equity activity can destroy tax assets before reorganization.
- **PROOF:** J. C. Penney Company, Inc. Form 8-K (2020-05-18), Case No. 20-20182 (DRJ) (Bankr. S.D. Tex.): one day after its May 15, 2020 Chapter 11 filing, the Bankruptcy Court entered Docket No. 104 imposing mandatory notification, hearing, and stock-ownership disclosure procedures on common-stock transfers and declarations of worthlessness to preserve tax attributes. ([source](https://www.sec.gov/Archives/edgar/data/1166126/000119312520144411/d813078d8k.htm))

### `BIZ-024` — dip_financing (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER count a DIP facility's face commitment as net new operational liquidity or assume pre-petition bank debt stays subordinated when the DIP embeds a FILO tranche and Final-Order roll-up.
- **WHEN:** Evaluating or entering a Chapter 11 DIP facility alongside an incumbent secured revolver (e.g., hhgregg's FILO + Revolver DIP rolling up Wells Fargo's Prior Facility).
- **WHY:** The high-rate FILO tranche (LIBOR + 10.00%) immediately retires part of the pre-petition debt and Final Order entry sweeps Revolver proceeds to extinguish the rest, converting pre-petition exposure into superpriority post-petition debt and leaving far less net new cash for operations than the headline facility size suggests.
- **PROOF:** hhgregg's DIP required FILO Loans (at 1-month LIBOR + 10.00%) to repay a portion of Wells Fargo's Prior Facility immediately, and required Revolving Loans (Base Rate + 3.00%) upon Final Order entry to repay all remaining Prior Facility loans, secured by substantially all debtor property. ([source](https://www.sec.gov/Archives/edgar/data/1396279/000139627917000023/a8-kshell3617.htm))

### `BIZ-031` — foreign_operations_deferred_tax_allocation (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** Do NOT omit allocating U.S. deferred income taxes to foreign currency translation adjustments (CTA) when initially recognizing deferred taxes on foreign operations.
- **WHEN:** When initially recognizing U.S. deferred income taxes attributable to foreign subsidiaries or foreign operations with CTA balances.
- **WHY:** Failing to allocate deferred tax components to CTA distorts both accumulated other comprehensive income in stockholders' equity and tax expense in continuing and discontinued operations, forcing multi-year restatements even though total operating cash flows do not change.
- **PROOF:** El Paso Corp. disclosed in its June 16, 2005 Form 8-K that upon initially recognizing U.S. deferred income taxes related to certain foreign operations it failed to properly allocate taxes to CTA, requiring restatement of 2003 and 2004 losses and a $1M decrease to total stockholders' equity as of December 31, 2004. ([source](https://www.sec.gov/Archives/edgar/data/1066107/000095012905006276/h26291e8vk.htm))

### `BIZ-032` — fx_cash_flow_statement_presentation (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** Do NOT present unrealized foreign exchange gains and losses under 'Effect of exchange rate changes on cash' instead of reconciling them within 'Net cash flows used in operating activities' on the consolidated statement of cash flows.
- **WHEN:** When preparing indirect-method consolidated statements of cash flows for entities recognizing unrealized gains and losses from foreign exchange rate changes.
- **WHY:** Non-cash unrealized FX remeasurement gains and losses embedded in net loss must be adjusted inside operating cash flows rather than pushed to the ending cash FX reconciliation line; misrouting them systematically distorts operating cash burn across every filing period even while ending cash, the balance sheet, and the income statement are unaffected.
- **PROOF:** SmartKem, Inc. (SMTK) restated its FY2021 Form 10-K and Form 10-Qs from March 31, 2021 through March 31, 2022 because placing unrealized FX gains and losses in 'Effect of exchange rate changes on cash' instead of operating cash flows materially overstated net cash used in operating activities. ([source](https://www.sec.gov/Archives/edgar/data/1817760/000110465922091420/tm2223484-1_8k.htm))

### `BIZ-082` — fiduciary_self_dealing_limitations (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER assume statutes of limitations bar bankruptcy trustee claims against self-dealing corporate managers for fiduciary breaches or fraudulent transfers.
- **WHEN:** When corporate managers or insiders engage in self-dealing transfers from a debtor and later move to dismiss a bankruptcy trustee's fiduciary-duty or avoidance complaint as time-barred.
- **WHY:** Bankruptcy courts hold that the protections of statutes of limitations are unavailable to self-dealing fiduciaries, stripping managers of time-bar defenses against estate recovery claims.
- **PROOF:** Collins v. Kohlberg & Co. (In Re Southwest Supermarkets, LLC), 325 B.R. 417 (Bankr. D. Ariz. 2005) ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `BIZ-083` — sec_544a2_hypothetical_creditor_discovery_rule (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT rely on actual creditor or debtor knowledge to trigger pre-petition limitations bars against a bankruptcy trustee's § 544(a)(2) actual fraudulent transfer claim.
- **WHEN:** When defending an actual fraudulent transfer claim brought by a bankruptcy trustee standing in the shoes of a hypothetical creditor under 11 U.S.C. § 544(a)(2).
- **WHY:** The discovery rule applicable to actual fraudulent transfers prevents statutes of limitations from running against the hypothetical creditor of 11 U.S.C. § 544(a)(2), because that hypothetical creditor is statutorily defined to lack knowledge.
- **PROOF:** Collins v. Kohlberg & Co. (In Re Southwest Supermarkets, LLC), 325 B.R. 417 (Bankr. D. Ariz. 2005) ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `BIZ-087` — bulk_sales_notice_fraudulent_transfer_exposure (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER assume statutory Bulk Sales Act notice compliance insulates an asset purchase from Fraudulent Transfer Act or Civil Code § 3440 avoidance claims.
- **WHEN:** When acquiring substantially all assets of a debtor-seller while creditor litigation is pending against the seller or its principals, even after complying with California Bulk Sales Act notice rules (Cal. U. Com. Code § 6101 et seq.).
- **WHY:** Compliance with Bulk Sales Act notice procedures does not preempt or bar claims under the Fraudulent Transfer Act and California Civil Code § 3440, leaving the buyer exposed to avoidance, constructive trust, and fraud liability if the transfer is actually or constructively fraudulent.
- **PROOF:** Monastra v. Konica Business Machines, U.S.A., Inc., 43 Cal. App. 4th 1628, 51 Cal. Rptr. 2d 528 (Cal. Ct. App. 1996) ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `BIZ-100` — sipa_settlement_bar_injunction (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT assume defrauded customers can preserve separate state-law recovery suits against a settling third party once the bankruptcy or SIPA trustee settles with that party.
- **WHEN:** When a bankruptcy or SIPA trustee negotiates a global estate settlement recovering net withdrawals or assets from an alleged co-conspirator for the benefit of all customers.
- **WHY:** Upon approving the trustee's settlement (such as returning $5B to the BLMIS estate plus ~$2.2B forfeiture), the bankruptcy court can issue a final injunction permanently precluding all third-party claims that were duplicative, derivative, or could have been brought by the trustee, extinguishing parallel customer class actions.
- **PROOF:** Fox v. Picard (S.D.N.Y., affirming approval of Picard-Picower $5 billion settlement and final injunction in BLMIS SIPA proceeding) ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `BIZ-102` — derivative_safe_harbor_mutuality (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER rely on derivative safe harbors under 11 U.S.C. §§ 560 and 561 or ISDA Master Agreement setoff clauses to override § 553(a)'s strict mutuality requirement.
- **WHEN:** When a financial counterparty or depository bank holds a Chapter 11 debtor's deposit account while also holding guarantor or ISDA derivative claims involving affiliated entities.
- **WHY:** The 2005 Bankruptcy Code amendments to § 560 and enactment of § 561 do not displace 11 U.S.C. § 553(a)'s bedrock precept that setoff requires strict mutuality between the debt owed to the debtor and the obligation owed by the debtor; contractual setoff language in derivative agreements cannot create valid non-mutual setoff rights.
- **PROOF:** In Re Lehman Bros. Holdings, Inc., 433 B.R. 101 (Bankr. S.D.N.Y. May 5, 2010) (rejecting Swedbank AB's §§ 560/561 setoff defense regarding LBHI's Stockholm deposit account and ISDA guaranties) ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `BIZ-112` — preference_contemporaneous_exchange (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT rely on the 11 U.S.C. § 547(c)(1) contemporaneous-exchange exception to defeat a bankruptcy trustee's preference-avoidance counterclaim on a delayed purchase-money vehicle lien.
- **WHEN:** When a secured lender seeks to defend a vehicle security interest perfected after the debtor took possession on closing day against a 11 U.S.C. § 547 preference counterclaim.
- **WHY:** Even if lower courts treat a loan closing and subsequent title-service perfection as a contemporaneous exchange under § 547(c)(1), appellate precedent reverses that application as a matter of law and exposes the lien to preference avoidance.
- **PROOF:** Union Bank & Trust Co., Erie v. Baker (In re Tressler), 771 F.2d 791 (3d Cir. Sept. 4, 1985): Third Circuit reversed both the bankruptcy court and district court, which had applied § 547(c)(1) to grant § 362 stay relief and dismiss the Chapter 13 trustee's § 547 preference counterclaim. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `BIZ-185` — baas_fbo_ledger_shortfall (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT hold end-user deposits in pooled For-Benefit-Of (FBO) accounts where individual beneficial-owner balances exist solely on unchartered middleware sub-ledgers.
- **WHEN:** When an embedded-finance platform manages multi-customer wallets, escrow, or sub-merchant funds through BaaS middleware across partner banks.
- **WHY:** If the middleware collapses or disconnects its ledger, partner banks can only disburse funds verified against their own records; un-reconciled FBO gaps freeze customer cash without FDIC pass-through protection (which requires bank failure, not middleware failure) and spark protracted insolvency contests.
- **PROOF:** Synapse Financial Technologies' April 2024 Chapter 11 bankruptcy left a $60M-$90M FBO shortfall ($265M owed vs. $180M held), locked 100,000+ users out of funds outside FDIC coverage, triggered an Evolve Fed cease-and-desist (June 2024), and required $55,214,058 from the CFPB Civil Penalty Fund. ([source](https://fintechly.com/infrastructure/what-synapses-collapse-taught-us-banks-about-baas-risk/))

### `BIZ-196` — baas_fbo_ledger_commingling (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT delegate beneficial-owner sub-ledgering exclusively to a BaaS middleware layer above a pooled FBO omnibus account without daily bank-side core tie-outs.
- **WHEN:** Operating a three-party BaaS deposit program where fintech end-user balances are commingled inside omnibus "For Benefit Of" accounts at sponsor banks.
- **WHY:** When the middleware collapses and its proprietary ledger goes dark, the sponsor bank holds cash in aggregate without knowing which end-user owns which dollar, while years of unreconciled transfers create an unattributable shortfall that freezes all withdrawals indefinitely.
- **PROOF:** In Synapse Financial Technologies' April 2024 Chapter 11 bankruptcy, trustee Jelena McWilliams reported fintech end-users were owed ~$265M while partner banks (Evolve, Lineage, AMG, American Bank) held ~$180M—a $65M–$96M shortfall freezing 100,000+ users. ([source](https://instnt.ai/resources/blog/after-synapse-who-owns-the-loss/))

### `BIZ-200` — aca_risk_adjustment_transfer_cliff (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT price ACA exchange or risk-pooled health plans aggressively to win healthy digital-first enrollees without reserving full actuarial liabilities for retroactive federal risk-adjustment transfer payables.
- **WHEN:** Scaling a digital health carrier on state or federal ACA exchanges where enrollment skews younger or healthier than the statewide risk pool.
- **WHY:** Under the HHS-operated ACA risk-adjustment program, plans enrolling healthier-than-average members must pay massive retroactive wealth-transfer balances to competing insurers covering sicker cohorts. Rapidly scaling plans that underprice premiums and burn cash on growth get hit the next year with lump-sum risk-adjustment bills exceeding liquid statutory surplus, triggering immediate state DOI receivership and liquidation.
- **PROOF:** Friday Health Plans collapsed into state receivership and liquidation across operating states in mid-2023 owing nearly $780M in 2022 benefit-year ACA risk-adjustment payments (having paid ~5%), while Bright Health Group exited the 2022 ACA market facing a ~$380M remaining risk-adjustment deficit (after paying ~$1.5B) and saw its Texas subsidiary placed into receivership by the Texas DOI. ([source](https://www.beckerspayer.com/payer/insurers-to-lose-1-1b-in-risk-adjustment-payments-from-bright-health-friday-health-plan-exits/))

### `BIZ-205` — whole_business_securitization (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER treat a restaurant Whole Business Securitization as covenant-free cheap debt without modeling DSCR rapid amortization and backup-manager takeover triggers.
- **WHEN:** A franchisor securitizes brand IP, franchise agreements, and royalty streams into Whole Business Securitization notes while operating thin corporate cash reserves.
- **WHY:** When system-wide sales drop below Debt Service Coverage Ratio thresholds, WBS indentures trigger rapid amortization that sweeps residual cash to bondholders; missed auditor or backup-manager reporting deadlines empower the trustee to oust the corporate parent as manager, stripping operational control over brand IP.
- **PROOF:** TGI Fridays Inc. (TGIF Funding LLC Series 2017-1, $375M Class B notes) entered rapid amortization in Q2 2020 on SWS/DSCR breaches; trustee Citibank declared a Manager Termination Event on Sept 3, 2024 installing FTI Consulting before Case No. 24-80069 (Bankr. N.D. Tex.). ([source](https://www.kbra.com/publications/fvhsJDwV))

### `BIZ-208` — franchise_capex_mandates (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT run a leveraged multi-unit franchise portfolio without stress-testing variable-rate debt service against mandatory franchisor remodel capex cycles.
- **WHEN:** A multi-unit QSR franchisee finances acquisitions with floating-rate debt while the franchisor requires $500k-$1.8M per-store remodels alongside prime-cost inflation.
- **WHY:** Doubling interest expense and food/labor inflation crush store EBITDA just as franchisor co-investment favors high-volume sites, leaving over-leveraged operators unable to fund mandatory remodels or pay royalties and forcing court-supervised unit auctions.
- **PROOF:** 90-unit Burger King franchisee Toms King Holdings filed Chapter 11 in Jan 2023 with $35.5M secured debt and $14M unsecured debt including unpaid royalties; 1,200-Pizza Hut / 400-Wendy's operator NPC International filed Chapter 11 with ~$903M-$950M debt and closed ~300 Pizza Huts. ([source](https://www.qsrmagazine.com/uncategorized/90-unit-burger-king-operator-declares-bankruptcy/))

### `BIZ-210` — gift_card_bankruptcy_claims (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT treat unredeemed non-expiring gift card cash as free working capital or rely on breakage revenue without modeling state escheatment and M&A buyer haircuts.
- **WHEN:** A hospitality or restaurant chain sells decades of non-expiring gift cards and spends breakage float while delaying or avoiding state escheatment compliance.
- **WHY:** Although bankruptcy courts classify gift cards as general unsecured claims rather than § 507(a)(7) priority deposits, state unclaimed-property authorities pursue unremitted escheatment claims and stalking-horse asset buyers discount valuations heavily or refuse to assume tens of millions in overhanging dining obligations.
- **PROOF:** TGI Fridays entered Nov 2024 Chapter 11 carrying ~$49.7M in non-expiring gift card liabilities dating back to 2003, drawing Texas bankruptcy judge scrutiny over restructuring viability, while Buca di Beppo carried >$1.3M in unredeemed gift cards into its Aug 2024 filing. ([source](https://fortune.com/2024/11/05/tgi-fridays-50-million-gift-cards-chapter-11-bankruptcy/))

### `BIZ-211` — sequential_liability_ad_spend (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT link an agency credit line or billing profile to Meta or Google ad accounts without upfront client pre-funding of media spend.
- **WHEN:** When a media or performance agency buys digital ad inventory for clients while relying on a sequential-liability clause in its client MSA.
- **WHY:** Platform Terms of Service override agency-client sequential liability by binding whoever owns the billing profile as jointly and severally liable; on a 15% fee, a single client bankruptcy forces the agency to pay 100% of gross ad spend while recovering pennies in bankruptcy court.
- **PROOF:** Under standard Google and Meta platform terms analyzed in agency insolvency reviews, platforms reject sequential-liability clauses and hold the billing-profile agency jointly and severally liable as principal when a client goes bankrupt. ([source](https://quority.com/agency-client-bad-debt-ad-spend/))

### `BIZ-212` — bankruptcy_preference_clawback (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT treat catch-up payments collected from a distressed client within 90 days of its bankruptcy filing as unrestricted operating cash.
- **WHEN:** When an agency collects overdue receivables from a financially distressed client shortly before that client enters Chapter 7 or Chapter 11.
- **WHY:** Payments on antecedent invoices inside the 90-day pre-petition preference window can be clawed back by the bankruptcy trustee, forcing the agency to refund cash already spent on delivery payroll and become an unsecured creditor.
- **PROOF:** Agency-client insolvency guidance documents that bankruptcy trustees pursue preference-clawback claims under U.S. bankruptcy law for payments made within the 90-day pre-petition window, forcing vendors to return collected fees. ([source](https://quority.com/agency-client-bad-debt-ad-spend/))

### `BIZ-215` — scf_reverse_factoring_illusion (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER treat reverse-factoring supply chain finance or off-balance-sheet inventory SPVs as non-debt trade working capital without strict collateral segregation
- **WHEN:** When a wholesale distributor or manufacturer stretches supplier payables via third-party reverse factoring or inventory SPVs
- **WHY:** Classifying financial obligations as trade payables inflates operating cash flow and hides true leverage until credit insurers pull coverage or lenders uncover double-pledged collateral, causing instantaneous refinancing failure.
- **PROOF:** First Brands Group's 2025 Chapter 11 exposed >$11B liabilities including ~$3B in unsecured SCF/factoring and billions in off-balance-sheet inventory SPVs with double-pledged collateral; Carillion (2018, ~£7B liabilities) disguised ~£500M of debt via early-payment facilities; Abengoa stretched >$2B in reverse factoring (>200 payable days). ([source](https://www.abfjournal.com/after-first-brands-what-a-verified-fraud-record-means-for-middle-market-underwriting/))

### `BIZ-220` — itc_section_50_recapture (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER assume IRA tax-credit transferability or asset-level SPV transfers eliminate 5-year tax-credit recapture liability during corporate workouts or foreclosures.
- **WHEN:** Restructuring, selling, or foreclosing on solar or storage assets within five years of their Placed-in-Service date under IRC Section 48/48E.
- **WHY:** Under IRC Section 50(a), ITCs vest ratably at 20% per year over five years; any foreclosure, unauthorized ownership transfer, or cessation of qualifying use triggers 20%-100% IRS recapture directly against the tax equity partner or credit buyer, activating seller indemnity claims.
- **PROOF:** IRC Section 50(a) imposes 100%/80%/60%/40%/20% recapture across Years 1-5; Sunrun 10-K disclosures note waiting out the 5-year recapture window before repurchasing tax-equity fund interests, and IRA transferability deals require seller indemnities and recapture insurance. ([source](https://www.reunioninfra.com/insights/a-real-world-case-of-investment-tax-credit-recapture))

### `BIZ-238` — ip_license_bankruptcy_assumption (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER assume a non-exclusive inbound patent or copyright license survives Chapter 11 reorganization or a reverse triangular merger without explicit licensor consent
- **WHEN:** Operating or acquiring an IP-dependent licensee under Chapter 11 in 'hypothetical test' jurisdictions (3rd, 4th, 9th, and 11th Circuits)
- **WHY:** Because federal law bars non-consensual assignment of non-exclusive patent/copyright licenses, courts applying the hypothetical test forbid a debtor-in-possession from even assuming the license for itself—handing the licensor holdout veto power to block reorganization or extract ransom fees.
- **PROOF:** In In re Catapult Entertainment, Inc. (9th Cir. 1999), the Ninth Circuit applied 11 U.S.C. § 365(c)(1)'s 'hypothetical test' to bar Catapult from assuming Stephen Perlman's non-exclusive patent licenses during a reverse triangular merger into Mpath Interactive, derailing the restructuring despite no third-party asset transfer. ([source](https://www.stblaw.com/wp-content/uploads/2026/05/pub399.pdf))

### `BIZ-239` — trademark_license_rejection (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER buy distressed brand IP out of bankruptcy assuming the debtor's Section 365 contract rejection extinguishes existing trademark licensees' usage rights
- **WHEN:** Acquiring trademark portfolios in Section 363 bankruptcy sales or restructuring encumbered brand-licensing estates
- **WHY:** Acquirers often underwrite clean, unencumbered mark ownership based on Section 365(n)'s omission of trademarks, only to discover that rejected pre-petition licensees retain full operational rights to sell under the brand for years, destroying exclusive territory resale value.
- **PROOF:** In Mission Product Holdings, Inc. v. Tempnology, LLC, 139 S. Ct. 1652 (2019), the Supreme Court held 8–1 that despite 11 U.S.C. § 365(n) omitting trademarks, a bankrupt licensor's rejection of a trademark license acts only as a breach—not rescission—allowing the licensee to keep using the marks through the contract term. ([source](https://www.millercanfield.com/resources-Trademark-Bankruptcy-Mission-Product-Holdings-Tempnology.html))

### `BIZ-242` — cannabis_bankruptcy_exclusion (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER underwrite secured cannabis debt or leaseholds assuming federal Chapter 11 reorganization, automatic stay, or cramdown will be available upon distress.
- **WHEN:** When structuring distressed debt workouts, landlord leases, or corporate restructurings for active or formerly plant-touching cannabis companies.
- **WHY:** Federal bankruptcy trustees cannot administer CSA Schedule I assets or confirm plans funded by cannabis proceeds—and under In re Burton, even defunct operators holding potential cannabis litigation recoveries face mandatory dismissal, forcing workouts into fragmented state-court receiverships without interstate automatic stays.
- **PROOF:** Burton v. Maney (In re Burton), 610 B.R. 633 (B.A.P. 9th Cir. 2020) & In re Arenas, 535 B.R. 845 (B.A.P. 10th Cir. 2015): 9th Cir. BAP affirmed dismissal of Chapter 13 even for defunct cannabis firm Agricann, LLC because pending contract litigation proceeds tainted the bankruptcy estate under the Controlled Substances Act. ([source](https://www.duanemorris.com/articles/panel_affirms_dismissal_bankruptcy_filed_owners_defunct_marijuana_company_1121.html))

### `BIZ-243` — forward_delivery_chargeback_tail (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER underwrite forward-delivery travel, airline, or custom-furniture merchants using standard 30-to-120-day rolling reserve math
- **WHEN:** Acquiring or acting as Merchant of Record for prepaid travel, ticketing, or custom goods delivered months after checkout
- **WHY:** Under Visa Dispute Condition 13.1 and Mastercard Goods/Services Not Provided rules, the 120-day chargeback clock starts on the expected future delivery or flight date (capped at 540 calendar days from processing). When the merchant enters insolvency, 100% of undelivered-order refunds cascade upward onto the acquiring bank or PayFac long after merchant settlement cash is gone.
- **PROOF:** Visa Dispute Condition 13.1 and Mastercard non-delivery rules extend chargebacks up to 540 days; Thomas Cook's 2019 collapse generated over £500M in acquirer chargebacks against ~£50M held on deposit across Worldpay, First Data/Fiserv, and Adyen, alongside Monarch Airlines (2017) and Made.com (2022). ([source](https://www.standard.co.uk/business/thomas-cook-collapse-triggers-higher-payment-costs-for-travel-sector-a4255566.html))

### `BIZ-245` — hybrid_lease_502b6_recharacterization (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER underwrite 15-year colocation leases or SPV notes assuming full-term recovery under Bankruptcy Code § 502(b)(6)
- **WHEN:** When lending against long-term data center colocation leases or structuring data center ABS/CMBS collateral
- **WHY:** In Chapter 11, real-property lease rejection damages are capped under 11 U.S.C. § 502(b)(6) at the greater of 1 year or 15% (max 3 years) of remaining rent, while hybrid power-and-equipment agreements risk recharacterization as personal-property leases (§ 365(d)(5) 60-day deferral) or bifurcated secured financings (§ 506(a)).
- **PROOF:** PSZJ notes Cyxtera rejected leases with 11-14 years left (including an ABS-pledged Chicago STACK lease with 11.6 yrs remaining) where § 502(b)(6) caps landlord damages at 1-3 years; hybrid MW-priced agreements (Riot 191 MW, Applied Digital 15-yr CoreWeave leases backing $2.35B 9.25% SPV notes) also face § 506(a) disguised-financing cramdown risk. ([source](https://www.pszjlaw.com/powering-down-what-a-distressed-ai-data-center-might-look-like-in-chapter-11/))

### `BIZ-246` — interconnection_collateral_anti_assignment (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER assume project-finance UCC liens automatically perfect over utility interconnection queue positions and permits
- **WHEN:** When taking collateral over greenfield or converted crypto-to-AI data center power rights in project financings
- **WHY:** Large-load interconnection agreements, queue positions, and air/water permits are site- and applicant-specific regulatory rights that may trigger Bankruptcy Code § 365(c)(1) anti-assignment bars unless structured with subsidiary equity pledges and § 364(c)(2) proceeds liens.
- **PROOF:** PSZJ highlights that while Core Scientific's $9B bid and Riot's $9.1B Rockdale lease hinged on approved interconnections, ISO/RTO tariffs and Texas S.B. 6 (2025) restrict transfer without utility consent; no reported decision confirms a DIP or prepetition lien attaches directly over a non-transferable load queue position under § 365(c)(1). ([source](https://www.pszjlaw.com/powering-down-what-a-distressed-ai-data-center-might-look-like-in-chapter-11/))

### `BIZ-247` — utility_366_deposit_and_ppa_safe_harbor (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER ignore § 366 utility adequate-assurance cash deposits or § 556 forward-contract termination rights on power PPAs
- **WHEN:** When sizing day-one liquidity or drafting power purchase agreements for high-density AI data centers
- **WHY:** A 24/7 multi-hundred-MW campus faces massive statutory adequate-assurance cash lockups by day 30 under § 366, and competitive electricity suppliers or behind-the-meter PPA counterparties may assert forward-contract safe harbors (§§ 546(e), 556) to terminate power immediately upon filing.
- **PROOF:** PSZJ notes 11 U.S.C. § 366(b)-(c) lets utilities demand multi-million-dollar 2-week power deposits within 30 days for 100+ MW campuses, while split decisions (In re Agrifos vs. In re Erving Indus.; In re Clear Peak Energy 488 B.R. 647) leave bilateral/retail electricity PPAs exposed to § 556 forward-contract termination outside the stay. ([source](https://www.pszjlaw.com/powering-down-what-a-distressed-ai-data-center-might-look-like-in-chapter-11/))

### `BIZ-250` — lease_rejection_502b6 (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER fund heavy upfront tenant improvements (TIs) or free rent on a commercial lease backed only by a cash security deposit instead of a third-party Letter of Credit, assuming unamortized TI clawbacks bypass 11 U.S.C. § 502(b)(6).
- **WHEN:** Structuring high-TI, front-loaded free-rent leases for credit-risk office, coworking, or retail tenants.
- **WHY:** Upon § 365 lease rejection in Chapter 11, bankruptcy courts sweep unamortized TIs and free-rent inducements inside the § 502(b)(6) statutory cap and apply cash deposits against that capped unsecured claim, wiping out recovery of the landlord's upfront capital buildout.
- **PROOF:** Under 11 U.S.C. § 502(b)(6), highlighted in Proskauer's analysis of the Rite Aid and WeWork Chapter 11 lease rejections, landlord future rejection damages (including unamortized TIs/concessions swept in as termination damages) are capped at the greater of 1 year's rent or 15% of remaining term (max 3 years) and paid as general unsecured claims. ([source](https://www.proskauer.com/alert/navigating-a-tenants-bankruptcy-tips-and-observations))

### `BIZ-251` — project_finance_priority (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT price senior commercial bank debt on a US P3 toll road assuming federal TIFIA loans stay subordinated through distress.
- **WHEN:** Structuring senior project-finance debt or mezzanine tranches alongside a USDOT TIFIA direct loan on revenue-risk infrastructure.
- **WHY:** Federal TIFIA loan agreements contain a statutory springing lien that remains junior during normal cash sweeps to attract senior bank debt, but automatically elevates to pari passu first-lien parity upon bankruptcy or insolvency. Senior commercial lenders suddenly share distressed collateral pro-rata with hundreds of millions in government debt.
- **PROOF:** South Bay Expressway L.P. (SR 125 South) filed Chapter 11 in March 2010, triggering the TIFIA springing lien so its $140M federal loan sprang to pari passu priority alongside $340M of BBVA-led senior bank debt, giving USDOT resized debt, pro-rata equity, and a board seat. ([source](https://www.infrastructureinvestor.com/tifia-survives-south-bay-bankruptcy/))

### `BIZ-256` — unfinished_business_clawback (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER assume Heller Ehrman and Thelen shield departing contingency-fee portfolios or pre-dissolution WIP from bankruptcy estate and secured-lender claims.
- **WHEN:** Acquiring lateral contingency partners or underwriting collateral recovery on a distressed law firm's portable docket
- **WHY:** Heller Ehrman and Thelen carved out hourly fee work based on at-will client choice for future labor, leaving contingency matters and pre-dissolution quantum meruit exposed to Jewel v. Boxer estate claims and secured-funder liens that strip economics from the lateral-hiring firm.
- **PROOF:** Heller Ehrman LLP v. Davis Wright Tremaine LLP (Cal.) and In re Thelen LLP (Geron v. Seyfarth Shaw LLP, N.Y.) excluded pending hourly matters from estate property, whereas unfinished contingency matters under Jewel v. Boxer (1984) and pre-dissolution quantum meruit remain subject to estate and creditor recovery claims. ([source](https://scholarship.law.stjohns.edu/cgi/viewcontent.cgi?article=1178&context=bankruptcy_research_library))

### `BIZ-258` — supersedeas_bond_wipeout (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER underwrite leveraged roll-ups in jurisdictions with uncapped punitive-damage exposure without modeling statutory supersedeas appeal-bond liquidity requirements.
- **WHEN:** Financing funeral-home consolidation or facing major local tort/antitrust verdicts during M&A disputes.
- **WHY:** State appeal-bond statutes (such as Mississippi's 125% supersedeas bond rule) can require posting cash or surety exceeding the entire judgment within days to stay asset seizure. Debt-heavy roll-ups with illiquid real estate cannot post nine-figure bonds, effectively forfeiting appellate rights and triggering distressed settlements or Chapter 11 insolvency.
- **PROOF:** The Loewen Group, Inc. v. United States (ICSID Case No. ARB(AF)/98/3) and Alderwoods Group SEC Form 424B3: a 1995 Mississippi jury awarded $500M ($400M punitive) over a ~$4M dispute; the MS Supreme Court demanded a $625M (125%) bond within 7 days, forcing a $175M settlement and Loewen's 1999 Chapter 11 bankruptcy. ([source](https://icsid.worldbank.org/sites/default/files/parties_publications/C9734/D%20-%20Statement%20of%20Claim%20-%2006.10.%202022/Legal%20Authorities/CL-0045-ENG%20-%20Loewen%20Group%20v%20USA.pdf))

### `BIZ-265` — ucc_consignment_creditor_seizure (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER deliver luxury watches, handbags, or designer inventory on consignment to a multi-brand retailer without filing an Article 9 UCC-1 financing statement and notifying existing secured lenders.
- **WHEN:** When placing high-value consignment stock with a boutique, marketplace, or watch dealer that operates under its own trade name.
- **WHY:** Under UCC § 2-326 ("sale or return"), consigned goods in the possession of a merchant dealing in goods of that kind under its own name are legally treated as the merchant's property subject to its secured lenders' liens and bankruptcy estate unless perfected under Article 9.
- **PROOF:** UCC § 2-326 treats unperfected consigned inventory as "sale or return" reachable by the retailer's creditors in insolvency; only an Article 9 UCC-1 financing statement plus prior written notice to existing secured creditors under UCC § 2-326/Article 9 preserves consignor title. ([source](https://www.law.cornell.edu/ucc/2/2-326))

### `BIZ-268` — section_365_cum_onere (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER assume 11 U.S.C. § 365 allows a Chapter 11 debtor RSN to unilaterally slash contractually fixed team rights fees while continuing to broadcast that team's games.
- **WHEN:** Using Chapter 11 to restructure live sports broadcast rights or executory licensing contracts
- **WHY:** Section 365 forces a binary choice under the 'cum onere' rule: either assume the executory rights contract in full—curing defaults and paying full contractual rights fees—or reject it outright and lose the live broadcast inventory immediately.
- **PROOF:** Under the § 365 'cum onere' doctrine in Diamond Sports Group's S.D. Tex. Chapter 11, Judge Christopher Lopez ordered Diamond to pay full contractual rights fees to the Diamondbacks, Guardians, Twins, and Rangers, while Diamond's missed payment on the Padres terminated the deal and handed broadcasts to MLB. ([source](https://apnews.com/article/mlb-bally-sports-diamondbacks-guardians-twins-rangers-e8f13ad842edba82919c0c812f8ad3e0))

### `BIZ-269` — studio_co_finance_section_365 (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER treat co-financing derivative rights or pre-paid studio distribution agreements as bankruptcy-remote property rather than 11 U.S.C. § 365 executory contracts.
- **WHEN:** Structuring co-financing slate deals, sequel/derivative rights, or pre-paid studio output agreements
- **WHY:** Unless rights are conveyed as perfected true-sale copyright assignments rather than executory co-financing/licensing obligations, a counterparty's Chapter 11 filing exposes sequel/derivative rights to § 365 rejection or § 363 free-and-clear auction transfer.
- **PROOF:** In Village Roadshow Entertainment Group's March 2025 Delaware Chapter 11 (precipitated by liquidity strain and Warner Bros. arbitration), co-financing/derivative/pre-sale agreements became entangled in § 365 executory-contract disputes alongside a ~$440M Section 363 asset sale to Alcon Media Group. ([source](https://www.soliccapital.com/solic-capital-advisors-village-roadshow-alcon-media-sale/))

### `BIZ-270` — abs_fleet_securitization (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT finance unhedged non-program rental fleets with ABS facilities without sizing cash reserves for monthly mark-to-market collateral true-up triggers.
- **WHEN:** When structuring bankruptcy-remote rental fleet securitizations backed by non-program "risk" vehicles.
- **WHY:** Unlike corporate term loans, rental ABS SPVs enforce continuous monthly mark-to-market tests comparing net book value against wholesale guide prices. Any drop in used-car values automatically ratchets up required overcollateralization or credit enhancement, forcing immediate liquidity drains or rapid debt amortization.
- **PROOF:** Fitch Ratings HVF III (Hertz Vehicle Financing III LLC) ABS criteria: monthly mark-to-market vehicle value tests against third-party NADA/J.D. Power guides and minimum monthly depreciation tests on non-program vehicles trigger dynamic overcollateralization/credit-enhancement increases when wholesale values fall. ([source](https://www.fitchratings.com/research/structured-finance/fitch-rates-hertz-vehicle-financing-iii-llc-2026-3-2026-4-affirms-outstanding-notes-27-08-2026))

### `BIZ-271` — abs_master_lease_rejection (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER assume a rental company in Chapter 11 can selectively reject excess vehicles under Bankruptcy Code § 365 while keeping core cars inside an ABS master lease.
- **WHEN:** When modeling downside fleet-contraction flexibility in Chapter 11 for securitized car-rental operators.
- **WHY:** ABS fleet structures lease the entire vehicle pool to operating entities through a single indivisible Master Lease Agreement. Attempting to split the master lease to shed idle cars threatens the bankruptcy-remoteness of the entire securitization market, provoking unified bondholder litigation that forces expensive forbearance and de-fleeting compromises.
- **PROOF:** In re The Hertz Corporation (2020 Chapter 11): Hertz's June 11, 2020 motion under 11 U.S.C. § 365(a) and § 105 to selectively reject leases on ~144,000 vehicles (~30% of its fleet) drew Structured Finance Association amicus opposition and forced an indefinite adjournment under structured HVF II forbearance orders. ([source](https://structuredfinance.org/resources/sfa-files-amicus-brief-in-hertz-bankruptcy-case/))

### `BIZ-278` — senior_living_payer_mix (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT model assisted living private-pay census as static or assume Medicaid HCBS waivers reimburse full monthly rent and meals after resident spend-down
- **WHEN:** Projecting 3-to-5-year stabilized NOI and resident-tenure cohorts in private-pay assisted living facilities
- **WHY:** Long-stay private-pay seniors paying $5,000-$6,000+/month systematically exhaust liquid assets ('spend down') into Medicaid eligibility; unlike institutional nursing homes, Medicaid HCBS 1915(c) waivers legally exclude room and board, capping housing revenue at resident SSI/Social Security alongside below-cost care rates.
- **PROOF:** Senior Housing News, NIC, and NCOA document private-pay spend-down compressing assisted living margins because Medicaid HCBS 1915(c) waivers only reimburse personal/nursing care services while prohibiting room-and-board coverage and capping state waiver slots. ([source](https://seniorhousingnews.com/2011/07/28/assisted-living-residents-face-challenges-when-transitioning-from-private-pay-to-medicaid/))

### `BIZ-279` — hell_or_high_water_lease_bankruptcy (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT finance CNC or industrial 3D-printing equipment under a commercial true lease expecting OEM breakdowns or Chapter 11 filing to pause or cram down monthly payments.
- **WHEN:** When acquiring high-dollar 5-axis spindles or metal printers via third-party equipment finance leases instead of secured term loans.
- **WHY:** Under UCC Article 2A-407 hell-or-high-water clauses, rent obligations become unconditional upon acceptance even if the machine fails or the OEM collapses; if the shop enters Chapter 11, Bankruptcy Code § 365(d)(5) requires paying full contract rent starting 60 days post-petition until formal assumption or rejection, blocking § 506 fair-market-value cram-down.
- **PROOF:** UCC Article 2A-407 hell-or-high-water finance lease irrevocability and U.S. Bankruptcy Code § 365(d)(5) 60-day post-petition full-payment mandate (contrast with § 506 secured-loan cram-down). ([source](https://media.akb.uscourts.gov/7abr/7abr514.htm))

### `BIZ-280` — mepp_withdrawal_liability (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER acquire or exit a unionized building-services contract or subsidiary without underwriting off-balance-sheet multiemployer pension plan (MEPP) withdrawal liability.
- **WHEN:** When bidding unionized sites, acquiring regional janitorial/security firms, or restructuring subsidiaries participating in union MEPPs.
- **WHY:** MEPP contributions are pooled rather than segregated per employer, so when peer employers stop contributing, unfunded obligations shift onto remaining employers. Losing enough union hours or exiting a plan triggers statutory ERISA/MPPAA withdrawal liability that pierces subsidiary walls via common-control joint-and-several liability.
- **PROOF:** ABM Industries Form 10-K (Employee Benefit Plans disclosure) & Baker Donelson ERISA/MPPAA analysis: ABM warns complete or partial MEPP withdrawal can trigger material statutory liabilities, and entities under common control face joint and several liability. ([source](https://www.sec.gov/Archives/edgar/data/771497/000162828018015372/abm10312018-10k.htm))

### `BIZ-293` — goodwill_impairment_attribution (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT calibrate post-acquisition goodwill write-downs to match share-price drops without documented attribution to target accounting misstatements
- **WHEN:** When incoming management takes an impairment charge on a troubled prior acquisition while publicly blaming seller fraud
- **WHY:** Using a sweeping goodwill impairment to reset expectations or absorb the buyer's own post-close mismanagement and market-cap compression destroys credibility in quantum trials, where courts strip out discount-rate hikes and synergy shortfalls to award a fraction of the headline charge.
- **PROOF:** HP-Autonomy ([2025] EWHC 1877 (Ch), July 22, 2025): High Court Judge Hildyard ruled HP's $8.8B write-down and $5B fraud claim 'substantially exaggerated'—finding fraud added £2.50/share (~£698M / ~$1.1B, an eighth of the write-down), while $3.6B came from raising the discount rate from 10% to 16% and internal emails admitted no formal irregularity attribution existed. ([source](https://www.researchtesseract.com/blog/hp-autonomy-due-diligence))

### `BIZ-294` — internal_silo_cannibalization (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT restructure merged retail stores and departments into adversarial profit centers that forbid cross-store customer referrals for out-of-stock items
- **WHEN:** When post-merger management attempts to instill market discipline by splitting stores and product lines into competing autonomous P&Ls
- **WHY:** Incentivizing local managers to hoard traffic and refuse cross-store inventory referrals converts temporary stockouts into permanent customer defection to outside competitors, destroying the core network advantage of a multi-store chain.
- **PROOF:** Sears-Kmart (2005–2018, The Food Institute): Under CEO Eddie Lampert, stores and internal departments were forced to compete against one another, including barring stores in the same chain from referring shoppers to sister locations for out-of-stock goods, accelerating brand abandonment ahead of the 2018 bankruptcy. ([source](https://foodinstitute.com/focus/what-killed-kmart-key-retail-missteps-led-to-demise/))

### `BIZ-300` — trade_credit_contraction (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER execute accelerated cash share buybacks immediately after a negative-comp or loss quarter in a trade-credit-dependent business.
- **WHEN:** When a retailer or distributor relies on unsecured open-account supplier terms to finance seasonal working-capital inventory.
- **WHY:** Burning cash on share repurchases signals repayment risk to merchandise vendors, who rationally cut credit limits and demand cash-in-advance—sparking a self-fulfilling liquidity death spiral where empty shelves accelerate revenue collapse.
- **PROOF:** Bed Bath & Beyond Ch. 11 (2021–2023): Holding $1.1B cash and $2B liquidity in Sept 2021, BBBY accelerated buybacks ($400M in H2 2021) right after a net loss; cash and liquidity each fell ~$1B by June 2022, and CRO Holly Etlin testified this spooked vendors into demanding cash up front, driving April 2023 Ch. 11 liquidation. ([source](https://www.supplychaindive.com/news/bed-bath-beyond-bankruptcy-suppliers-trust-buybacks/648627/))

### `BIZ-302` — commercial_lease_rejection (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER underwrite long-term commercial leases with multi-entity tenant SPVs at full face value without discounting for the Section 502(b)(6) rejection cap.
- **WHEN:** When a commercial landlord leases long-term office or retail space to an operator structured across hundreds of subsidiary tenant entities.
- **WHY:** Under Bankruptcy Code §§ 365 and 502(b)(6), a debtor can unilaterally reject unprofitable leases and cap total future-rent claims at the greater of 1 year or 15% (max 3 years) of remaining term—paid as unsecured cents on the dollar—forcing landlords into deep out-of-court concessions.
- **PROOF:** WeWork Ch. 11 (Nov 6, 2023, D.N.J.): Filing with several hundred affiliates and an RSA covering ~92% of secured notes, WeWork moved immediately to reject leases (targeting >30% of wholly-owned sites per 8-K cleansing materials), capping landlord damages under § 502(b)(6) at 1–3 years as general unsecured claims. ([source](https://www.legal500.com/intelligence/united-states/real-estate-and-construction/wework-files-chapter-11-issues-for-landlords))

### `BIZ-308` — erp_valuation_architecture (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER force retail-price (shelf-value) inventory accounting into an ERP whose core stock ledger is architected on purchase-price (supplier-cost) valuation.
- **WHEN:** When migrating a high-volume, low-margin retail chain from proprietary merchandising systems onto packaged ERP retail modules.
- **WHY:** Switching between shelf-price and supplier-cost valuation is not a configuration toggle—it redefines the monetary unit of every stock movement, markdown, and historical margin comparison, forcing invasive core rewrites (Anpassungsaufwand) that destroy upgradeability.
- **PROOF:** Lidl eLWIS SAP programme (2011–July 2018): after ~7 years and ~€500M spent reconciling SAP purchase-price ledgers with Lidl retail-price stock logic, Lidl cancelled without going live in core markets and reverted to Wawi. ([source](https://www.thraexsoftware.com/guides/lidl-sap-programme-ended/))

### `BIZ-311` — supply_chain_data_integrity (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT allow predictive demand-planning modules to auto-delete or purge ordering records before physical factory fulfillment and ERP reconciliation complete.
- **WHEN:** When automated planning software issues overseas factory purchase orders across 6–9 month manufacturing lead times without immutable PO retention.
- **WHY:** Silent deletion of order history 6–8 weeks post-entry hides duplicate or dropped factory orders until physical shipment windows close, forcing double margin compression from retail markdowns on unwanted SKUs and 5–10x emergency air-freight costs.
- **PROOF:** Nike i2 failure (2000–2001): i2's demand planner deleted ordering data 6–8 weeks after entry, blinding planners to duplicated/missing factory POs; Foot Locker slashed Air Garnett IIIs from $140 to $90 while Nike air-freighted late shoes at $4–$8/pair vs $0.75 by boat. ([source](https://www.henricodolfing.ch/en/case-study-16-nikes-100-million-dollar-supply-chain-speed-bump/))

### `BIZ-315` — holding_company_solvency (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER treat liquid assets trapped inside state-regulated insurance operating subsidiaries as fungible group liquidity for parent-guaranteed non-insurance liabilities
- **WHEN:** When a parent holding company guarantees short-term commercial paper or OTC derivatives of an unregulated affiliate while holding core liquidity in statutory insurance subsidiaries
- **WHY:** State insurance commissioners ring-fence operating subsidiaries to protect statutory policyholder reserves during stress, stranding parent-level obligations in an immediate cash insolvency despite consolidated asset size
- **PROOF:** AIG Holding Company liquidity crunch (Sept 12, 2008, FCIC Final Report Ch. 19): Despite holding >$1 trillion in consolidated assets, AIG had only $9B cash and $4B revolving credit at the parent against $33B in downgrade liquidity needs and $20B commercial paper, because state regulators barred cash upstreaming from regulated insurers ([source](https://fcic-static.law.stanford.edu/cdn_media/fcic-reports/fcic_final_report_chapter19.pdf))

### `BIZ-319` — sponsor_supplier_self_dealing (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT allow an equity sponsor who is also the exclusive commodity supplier to dictate menu loss-leader promotions
- **WHEN:** A controlling private-equity or corporate parent holds both board governance and exclusive protein supply contracts for flagship menu items.
- **WHY:** The dual sponsor-supplier captures wholesale margin on every pound shipped regardless of store profitability, incentivizing volume-maximizing promotions that force stores to absorb above-market inventory at a loss.
- **PROOF:** In re Red Lobster Management LLC (2024, Case No. 6:24-bk-02486): creditor filings investigated whether equity sponsor and primary shrimp supplier Thai Union Group forced above-market inventory absorption via Endless Shrimp. ([source](https://www.seafoodsource.com/news/business-finance/red-lobster-files-for-bankruptcy-says-it-s-investigating-thai-union-s-undue-influence-in-shrimp-purchasing-decisions))

### `BIZ-325` — securitization_ip_ring_fencing (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER assume corporate-operated restaurant stores can tap ring-fenced whole-business securitization IP royalties during Chapter 11
- **WHEN:** A franchisor pledges brand IP and royalty streams into bankruptcy-remote securitization vehicles while retaining lease-heavy corporate stores on the operating balance sheet.
- **WHY:** Securitization ring-fencing isolates brand royalties for bondholders, stranding the corporate store debtor with rigid lease and supply-chain liabilities and no internal royalty cushion to fund restructuring.
- **PROOF:** TGI Fridays Inc. Chapter 11 filing (late 2024, N.D. Tex.): corporate U.S. store operations entered bankruptcy while global IP and master franchise agreements remained ring-fenced in separate securitization entities. ([source](https://tgifridays.com/wp-content/uploads/2024/11/TGI-Fridays-Inc-Files-Voluntary-Chapter-11-Petitions-.pdf))

### `BIZ-327` — non_recourse_carveouts (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER execute a non-recourse CMBS loan guaranty incorporating "will remain solvent and pay debts as due" SPE covenants without an explicit cash-flow shortfall carve-out
- **WHEN:** When a mortgage or note places an unqualified solvency or timely debt-payment requirement inside SPE separateness covenants tied to a springing recourse guaranty
- **WHY:** Outside states with anti-Cherryland statutes, courts enforce unambiguous boilerplate literally regardless of commercial expectations: an asset-value decline or inability to pay debt service from property cash flow breaches SPE status and converts non-recourse debt into full personal recourse.
- **PROOF:** In Wells Fargo Bank, NA v. Cherryland Mall L.P., 295 Mich. App. 99, 812 N.W.2d 799 (2011) and 51382 Gratiot Avenue Holdings, LLC v. Chesterfield Development Co., 835 F. Supp. 2d 384 (E.D. Mich. 2011), courts held market-driven SPE insolvency triggered full personal deficiency liability under boilerplate solvency covenants, forcing Michigan to enact the Nonrecourse Mortgage Loan Act (SB 992) in March 2012 to bar retroactive enforcement. ([source](https://www.fennemorelaw.com/Templates/media/files/insights/materials/Bad%20Boy%20Guarantees%20Article_Nov%202012%20(Final).pdf))

### `BIZ-329` — non_recourse_carveouts (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT take out unconsented junior financing or permit unbonded liens on a non-recourse CMBS property assuming subsequent payoff cures the carve-out trigger
- **WHEN:** When a liquidity-strapped borrower records an unconsented bridge second mortgage or subordinate lien intending to pay it off well before any senior loan default
- **WHY:** Courts classify subordinate-lien carve-outs as contractually defined conditions fixing liability rather than liquidated-damage penalties requiring lender harm; once the unconsented lien is recorded, full-recourse liability locks in permanently and cannot be cured by later payoff.
- **PROOF:** In CSFB 2001-CP-4 Princeton Park Corporate Center, LLC v. SB Rental I, LLC, 410 N.J. Super. 114 (2009), the borrower obtained an unconsented $400,000 second mortgage and repaid it in full prior to defaulting on the senior CMBS loan; the court held subsequent payoff was legally ineffective and enforced full personal deficiency liability against the guarantors. ([source](https://www.fennemorelaw.com/Templates/media/files/insights/materials/Bad%20Boy%20Guarantees%20Article_Nov%202012%20(Final).pdf))

### `BIZ-336` — title_iv_90_10_arbitrage (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER inflate career-college tuition above federal Title IV limits to manufacture a private-loan 90/10 buffer or exploit GI Bill loopholes to reach 95% government-aid dependency.
- **WHEN:** When tuition exceeds public community-college prices by >4x while combined Title IV, GI Bill, and DoD tuition revenue exceeds 85%–90% of total cash receipts.
- **WHY:** Raising tuition to force subprime students into predatory gap loans (~64% default rate) and targeting veterans to satisfy the 10% non-Title IV cap leaves the school totally uncompetitive without taxpayer subsidies and exposed to simultaneous VA/ED/CFPB enforcement.
- **PROOF:** Per the October 2016 ITT Collapse report citing Senate HELP and SEC 10-Q filings, ITT Tech priced 2-year associate degrees at ~$45,000 (vs $9,385 at Ivy Tech community college) to create a funding gap for 90/10 compliance, pulled $178M in Post-9/11 GI Bill aid (2009–2011, second highest nationally) before loophole closure, relied on ~95% total government-sourced revenue in its final 10-Q, and suffered an estimated 64% default rate on private student loans. ([source](https://vetsedsuccess.org/wp-content/uploads/2016/10/itt-tech-collaspe-white-paper.pdf))

### `BIZ-343` — capital_allocation_and_pivots (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT sink six figures into building a regulated consumer fintech product before testing whether the manual research spreadsheet behind it is the real product.
- **WHEN:** Building a capital-intensive, regulated startup while manually compiling niche industry contacts or datasets to operate
- **WHY:** Regulated consumer products burn massive engineering and compliance capital before achieving distribution, whereas packaging the painful 600-row research database itself solves an immediate transactional bottleneck with near-zero burn.
- **PROOF:** Rashid Khasanov burned roughly $220,000 and maxed out credit cards on a failed SEC-registered robo-advisor startup before turning the 600-investor Excel sheet he manually compiled while fundraising into Angel Match (plus Investor Hunt and Journalist Hunt), reaching $32,000-$42,000/month MRR. ([source](https://www.youtube.com/watch?v=5-G9WHwQMwQ))

### `BIZ-186` — hardware_subsidy_mortality_trap (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:monte_carlo_quant`)
- **DON'T:** DO NOT subsidize POS hardware and installation below cost assuming multi-year SaaS and payment payback without adjusting for Year 1-3 SMB business mortality.
- **WHEN:** When a vertical POS/SaaS vendor sells terminals at negative gross margin or via daily card-split leases recovered over 14-22 months.
- **WHY:** Front-loading >2x hardware/onboarding losses creates a structural race against SMB failure clocks: when 17%-26% of venues close or turn over in Year 1 and 60% within three years, early churn leaves hardware CAC unrecovered while Easy Pay leases and MCA loans cannibalize the same dwindling card stream.
- **PROOF:** Toast's 2025 10-K recorded a $220M gross loss on hardware/installation ($400M cost vs. $180M revenue, $2.22 spent per $1 billed) with mid-teens-month payback (22 months in 2019), while Lightspeed lost $26M ($1.62 per $1) and Square lost ~$142M against empirical 26% Y1 / 60% 3-year restaurant mortality (Parsa et al.). ([source](https://elriztechnology.com/blog/how-pos-companies-make-money/))

### `BIZ-190` — brokerage_working_capital_squeeze (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:monte_carlo_quant`)
- **DON'T:** NEVER fund a B2B marketplace's supplier quick-pay (1-to-30 day) vs. buyer Net-30/60 receivables gap out of operating cash without dedicated credit underwriting.
- **WHEN:** Asset-light B2B freight or wholesale marketplaces paying fragmented suppliers rapidly while extending Net-30/60 credit terms to enterprise buyers.
- **WHY:** Acting as an unhedged balance-sheet lender across thousands of loads ties up cash in multi-week receivables; when credit tightens or gross margin per load drops below overhead plus financing interest, scaling volume accelerates insolvency.
- **PROOF:** FreightWaves' working-capital analysis of Convoy's collapse details how brokers act as short-term banks financing multi-day carrier-to-shipper cash gaps; when margins fell and funding dried up in 2023, the resulting negative operating leverage and working-capital crunch forced Convoy's sudden shutdown. ([source](https://www.freightwaves.com/news/how-are-freight-brokers-staying-afloat))

### `BIZ-192` — haas_working_capital_chasm (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:monte_carlo_quant`)
- **DON'T:** NEVER fund multi-year deployed hardware CapEx out of equity or cancelable monthly SaaS inflows without dedicated non-recourse equipment financing matched to asset payback.
- **WHEN:** When a Hardware-as-a-Service or RaaS vendor scales unit deployments faster than cumulative net monthly inflows recover upfront BOM, shipping, and installation outlays.
- **WHY:** Accelerating bookings deepens negative operating and investing cash flows because 100% of BOM, assembly, and deployment cash exits on day zero while fees trickle back over 18-36 months, multiplying the cash trough with unit volume.
- **PROOF:** Stifel and S2G Investments HaaS/RaaS unit-economics analyses document 18-36 month cash payback lags where rapid unit scaling starves liquidity before payback, contributing to capital-intensive operators like Zume shutting down and liquidating in 2023. ([source](https://www.s2ginvestments.com/insights/report-hardware-as-a-service))

### `BIZ-207` — mca_daily_holdback_spiral (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:monte_carlo_quant`)
- **DON'T:** NEVER fund restaurant working capital with a Merchant Cash Advance or daily gross-receipt holdback exceeding the unit's realistic net operating margin.
- **WHEN:** A thin-margin restaurant covers payroll or vendor shortfalls using daily ACH or card-split receivables advances outside conventional term loans.
- **WHY:** Drafted as receivables purchases to bypass state usury caps, 10-20% gross daily holdbacks siphon more cash than the restaurant earns in net profit, starving bi-weekly payroll and forcing desperate MCA stacking until 30-40% daily sweeps and COJ freezes trigger insolvency.
- **PROOF:** Restaurant restructuring analyses document operators on 3-10% net margins taking 10-20% gross daily holdbacks, stacking multiple MCAs to 30-40% of daily card sales, and filing Subchapter V Chapter 11 to stay Confessions of Judgment and recharacterize receivables sales. ([source](https://www.qsrmagazine.com/story/how-merchant-cash-advances-can-strain-restaurant-cash-flow-and-how-to-recover/))

### `BIZ-216` — master_lease_lc_collateral_spiral (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:monte_carlo_quant`)
- **DON'T:** NEVER rely on bank Letters of Credit (LCs) in place of cash deposits to scale master leases without modeling collateralization spirals
- **WHEN:** Securing a large master-lease footprint using bank-issued landlord Letters of Credit backed by corporate credit facilities
- **WHY:** As operator credit deteriorates, issuing banks demand full cash collateralization or refuse LC renewals while defaulting landlords draw LCs immediately—siphoning huge restricted cash reserves right when operating liquidity is collapsing.
- **PROOF:** Ahead of WeWork's November 2023 Chapter 11 filing, SoftBank affiliates (SVF II) had to deposit roughly $1.5B in cash collateral to satisfy obligations under WeWork's pre-petition LC credit agreements. ([source](https://www.sec.gov/Archives/edgar/data/1813756/000181375623000067/wework2023q310q.htm))

### `BIZ-222` — solar_abs_discount_rate_mismatch (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:monte_carlo_quant`)
- **DON'T:** NEVER value 20-25 year residential solar lease portfolios using a static 6% unlevered discount rate when ABS securitization yields and corporate debt costs exceed that threshold.
- **WHEN:** Reporting "Gross/Net Earning Assets" on long-dated solar lease/PPA portfolios during tightening credit spreads and rising Treasury/ABS yields.
- **WHY:** Static 6% WACC assumptions inherited from low-rate securitizations mask negative unit spread once corporate/ABS funding costs climb above 6%, overstating equity value while debt service consumes unencumbered cash flows—leading to liquidity crunches and Chapter 11.
- **PROOF:** Sunrun and Sunnova 10-K filings anchored Net Earning Assets on a 6% unlevered discount rate tied to historical securitizations; Sunnova subsequently issued going-concern warnings and filed Chapter 11 in mid-2025 with ~$8.5B-$8.9B in funded debt and ~$10B total liabilities. ([source](https://octus.com/resources/articles/case-summary-sunnova-energy-enters-chapter-11/))

### `BIZ-227` — warehouse_borrowing_base_haircut (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:monte_carlo_quant`)
- **DON'T:** NEVER fund illiquid SMB loans via revolving SPV warehouse lines without equity liquidity buffers sized for simultaneous ineligibility stripping and advance-rate haircuts
- **WHEN:** Financing SMB term loans or MCAs through institutional SPV warehouse facilities with 70%–85% advance rates and 30/60-day delinquency eligibility triggers
- **WHY:** When portfolio delinquencies cross 30-to-60-day triggers, affected loans become instantly ineligible and are stripped from the borrowing base at zero collateral credit while warehouse lenders simultaneously slash advance rates (e.g., 80% down to 60%). The resulting borrowing-base deficiency forces an immediate cash margin call on the originator right when borrower collections fall, triggering insolvency or fire-sale M&A.
- **PROOF:** OnDeck Capital—valued near $1.5B at its 2014 IPO—suffered severe 2020 pandemic delinquencies threatening warehouse eligibility and amortization covenants, forcing a distressed acquisition by Enova International initially valued at ~$90M (closing at ~$122M). ([source](https://www.fintechfutures.com/m-a/enova-international-acquires-struggling-lender-ondeck-in-90m-deal))

### `BIZ-252` — toll_road_capital_structure (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:monte_carlo_quant`)
- **DON'T:** NEVER bridge early-year toll-road ramp-up deficits using accreting interest-rate swaps or capital appreciation debt.
- **WHEN:** Underwriting 30-to-75-year revenue-risk highway concessions with steep projected traffic curves and multi-billion-dollar upfront payments.
- **WHY:** Accreting swaps defer early cash interest into compounding principal while locking in fixed rates. When commercial truck or commuter traffic misses forecasts by 40% to 50%, toll EBITDA never overtakes the compounding debt curve, forcing Chapter 11 restructuring once grace periods expire.
- **PROOF:** Indiana Toll Road Concession Co. ($3.8B lease) filed Chapter 11 in Sept 2014 carrying ~$6B in debt (~27x Debt/EBITDA) inflated by accreting structures; SH 130 Concession Co. filed Chapter 11 in March 2016 with >$1.3B debt after actual traffic hit half of projections, wiping out $1.4B in debt and >$220M equity. ([source](https://repository.upenn.edu/bitstreams/d12a1a2a-a042-4a82-9019-27cf36584bf1/download))

### `BIZ-275` — merchant_acquirer_holdbacks (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:monte_carlo_quant`)
- **DON'T:** NEVER fund current operating burn or supplier payables out of unsegregated customer deposits without stress-testing merchant acquirer holdback triggers
- **WHEN:** Structuring treasury and merchant-acquiring agreements for tour operators, OTAs, or airlines collecting advance bookings months before departure
- **WHY:** Because credit card schemes (Visa/Mastercard) make the merchant acquirer contingently liable for undelivered travel chargebacks, acquirers unilaterally impose 50%–100% rolling reserves or cash collateral holds at the first sign of distress. Forward-deposit inflows freeze simultaneously as bookings slow, triggering an instant cash-crunch death spiral even while balance-sheet bookings look healthy.
- **PROOF:** In Thomas Cook's 2019 compulsory liquidation, merchant acquirers demanded £50M in cash collateral holdbacks as distress mounted, choking off liquidity ahead of £585M in liquidator-reported customer claims; similarly, Virgin Atlantic's 2020 £1B+ rescue required acquirers to release £200M of held cash (Teneo Insights, Oct 2021). ([source](http://www.teneo.com/wp-content/uploads/2021/10/Aquiring-Banks-thought-piece_v6.pdf))

### `BIZ-276` — customer_deposit_working_capital (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:monte_carlo_quant`)
- **DON'T:** NEVER build a cruise line liquidity plan that treats record customer deposits as permanent working capital without unencumbered liquidity to survive a credit-card reserve trigger
- **WHEN:** Managing cruise-line balance sheets with multi-billion-dollar unearned passenger revenue and heavy euro-denominated newbuild CapEx commitments
- **WHY:** In a booking slowdown, sailing pause, or credit downgrade, a negative working-capital flywheel reverses violently: new deposits dry up, passengers demand refunds on existing deposits, and card processors simultaneously withhold cash via reserve triggers—hitting precisely as fixed ship-delivery debt and $3.6B+ annual CapEx come due.
- **PROOF:** Carnival Corporation's FY2025 Form 10-K discloses an $8.9B working capital deficit ($8.2B in FY2024) driven by $6.8B in current customer deposits, and explicitly notes that credit-card processor agreements allow processors to demand a 'capped reserve fund in cash' under adverse conditions (with cash provided in 2024 from releasing prior credit card reserves). ([source](https://www.carnivalcorp.com/wp-content/uploads/2025/03/2025-Form-10-K_MA_final.pdf))

### `BIZ-350` — subscription_unit_economics (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:python_math_sim`)
- **DON'T:** NEVER treat gross 28-day App Store cash collections as true MRR when annual upfront plans dominate checkout
- **WHEN:** Forecasting runway or burn on consumer mobile subscriptions offering both monthly ($10) and annual ($79) tiers
- **WHY:** Annual upfront cash spikes short-term bank balances nearly 2x above real monthly recurring run-rate before Apple takes 15%-30%, masking Day-30/Day-90 churn until renewal cliffs hit.
- **PROOF:** Ben Guez (Canary, Starter Story) hit $25,000 in 28-day gross cash flow because 60% of paying users picked the $79/year plan over $10/month, while actual MRR was ~$14,000 ($13,880) before Apple's 15%-30% fee. ([source](https://www.youtube.com/watch?v=KgS3hbpxTzE))

### `BIZ-002` — ar_hardware_unit_economics (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT ship optical see-through AR headsets for production use before solving real/virtual lightfield blending, framerate lock, thermal dissipation, and dark-on-light occlusion.
- **WHEN:** Direct optical-overlay AR headset startups targeting production deployment rather than camera-passthrough VR.
- **WHY:** Optical see-through optics cannot physically render dark overlays over brighter real surfaces and struggle to match framerate, depth-of-field, and lightfields seamlessly—producing dizziness, heat discomfort, and broken immersion that stall developer adoption.
- **PROOF:** Developers working on Magic Leap documented heat, discomfort, dizziness, and software instability worse than a 2014 Oculus Rift DK2, while heavily funded AR headset startups including Daqri shut down amid immature hardware. ([source](https://news.ycombinator.com/item?id=20963881))

### `BIZ-008` — cash_flow_reporting (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** Do not report losses on the disposal of assets as a reduction to capital expenditure (CapEx) cash outflows in Investing Activities instead of reconciling them within Operating Activities on the Statement of Cash Flows.
- **WHEN:** When preparing a GAAP Consolidated Statement of Cash Flows for a reporting period that includes both fixed-asset disposals at a loss and capital expenditures.
- **WHY:** A disposal loss is a non-cash charge embedded in Net Income that must be added back in Operating Activities; netting it against Investing CapEx outflows artificially lowers Investing cash outflows and inflates Operating cash outflows dollar-for-dollar while leaving net cash unchanged.
- **PROOF:** BRC Inc. (SEC Form 8-K, 2024-03-06) restated its Q3 2023 Form 10-Q Consolidated Statement of Cash Flows after discovering losses on asset disposals were subtracted from CapEx outflows rather than reported in Operating Activities, overstating cash used in operating activities and understating cash used in investing activities by $4.4 million. ([source](https://www.sec.gov/Archives/edgar/data/1891101/000114036124011734/ef20023446_8k.htm))

### `BIZ-009` — cash_flow_reporting (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** Do not calculate the non-cash portion of capital expenditures using unverified or improper working-capital/accrual netting methods when preparing the Statement of Cash Flows.
- **WHEN:** When separating cash capital expenditures from non-cash fixed-asset additions (such as unpaid CapEx in accounts payable or accrued liabilities) across Operating and Investing cash flows.
- **WHY:** An error in isolating non-cash CapEx misallocates cash outflows between Operating Activities and Investing Activities while cancelling out in total net change in cash, corrupting both Operating Cash Flow and reported CapEx without triggering any balance-sheet or income-statement discrepancy.
- **PROOF:** BRC Inc. (SEC Form 8-K, 2024-03-06) disclosed that an incorrect method for calculating the non-cash portion of capital expenditures in its Q3 2023 Form 10-Q overstated cash used in operating activities and understated cash used in investing activities by approximately $2.3 million, with zero impact on cash balances, balance sheet, or income statement. ([source](https://www.sec.gov/Archives/edgar/data/1891101/000114036124011734/ef20023446_8k.htm))

### `BIZ-010` — chapter11_equity_and_warrant_wipeout (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER price or hold post-petition OTC 'Q'-suffixed common stock, exercisable warrants, or employee equity-incentive awards as retaining residual recovery value once a debtor confirms a Chapter 11 plan of liquidation.
- **WHEN:** After an exchange-listed company files Chapter 11, transitions to OTC trading (e.g., TRKAQ / TRKAWQ), and confirms a Joint Chapter 11 Plan of Liquidation.
- **WHY:** Post-petition OTC trading creates the appearance of live equity optionality between petition and confirmation, but on the confirmed Plan's Effective Date all outstanding common shares, shares issuable under equity incentive plans, and exercisable warrants are legally canceled and discharged with zero property or recovery distributed to holders.
- **PROOF:** Troika Media Group, Inc. Form 8-K (2024-04-01) (Bankr. S.D.N.Y.): after filing Chapter 11 on Dec 7, 2023 and shifting common stock and warrants to OTC trading as TRKAQ and TRKAWQ on Dec 18, 2023, the confirmed Joint Chapter 11 Plan of Liquidation became effective March 29, 2024, canceling and discharging all common shares, equity-plan award shares, and warrants with zero property distributed to holders. ([source](https://www.sec.gov/Archives/edgar/data/1021096/000162828024014061/trka-20240329.htm))

### `BIZ-012` — corporate_entity_carveouts (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** Never sweep captive self-insurance, charitable, or ring-fenced special subsidiaries blindly into an omnibus domestic Chapter 11 filing.
- **WHEN:** When preparing a mass jointly administered Chapter 11 filing across dozens of domestic corporate subsidiaries.
- **WHY:** Self-insurance vehicles, charitable entities, and ring-fenced subsidiaries carry segregated regulatory/fiduciary obligations that would be compromised or frozen if pulled into the general bankruptcy estate, requiring explicit corporate exclusions from the debtor group.
- **PROOF:** Collins & Aikman Corp. Form 8-K (2005-05-20), "SEC 8-K Event of Default & Ch.11: COLLINS & AIKMAN CORP  (CIK 0000846815) (2005-05-20)".03: Filed Chapter 11 in E.D. Michigan (Case Nos. 05-55927 through 05-55992) for the Company and substantially all domestic subsidiaries 'other than Carcorp, Inc., certain self-insurance subsidiaries and charitable subsidiaries.' ([source](https://www.sec.gov/Archives/edgar/data/846815/000095016205000558/ca8k-052005.txt))

### `BIZ-013` — credit_covenants (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER fall behind on store lease payments as a cash-conservation measure when your senior secured credit agreement contains a lease-obligation default covenant.
- **WHEN:** Managing tight retail liquidity under a senior secured credit facility with lease-payment cross-covenants (e.g., Bakers Footwear Group under its June 2012 Crystal Financial facility).
- **WHY:** Late lease payments directly breach the credit facility's non-financial lease covenant, giving the secured lender an immediate Event of Default, termination of credit availability, default-rate interest, and full debt acceleration—precipitating a Chapter 11 filing within 24 hours.
- **PROOF:** Bakers Footwear defaulted under its Crystal Financial senior secured credit facility in part via a covenant relating to late payment and other obligations on certain leases, leading to acceleration of ~$17.8 million on October 2, 2012 and a Chapter 11 filing on October 3, 2012. ([source](https://www.sec.gov/Archives/edgar/data/1171032/000095013812000487/oct3bakers8k.htm))

### `BIZ-015` — cross_border_entity_ringfencing (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** Do not reflexively include foreign operating subsidiaries in a U.S. parent and domestic-subsidiary Chapter 11 filing.
- **WHEN:** When a multinational corporate group restructures its U.S. parent and U.S. operating subsidiaries under Chapter 11.
- **WHY:** Dragging foreign subsidiaries into U.S. Chapter 11 petitions exposes non-U.S. operations to U.S. Bankruptcy Court jurisdiction and cross-border insolvency conflicts; excluding foreign subsidiaries preserves their ability to operate outside the U.S. debtor-in-possession estate.
- **PROOF:** Midway Games Inc. Form 8-K (2009-02-12), "SEC 8-K Event of Default & Ch.11: MIDWAY GAMES INC  (CIK 0001022080) (2009-02-12)".03: Midway Games Inc. and its U.S. Operating Subsidiaries filed Chapter 11 in Delaware, explicitly noting 'The Company's foreign subsidiaries were not included in the Chapter 11 filings.' ([source](https://www.sec.gov/Archives/edgar/data/1022080/000115752309001196/a5895266.htm))

### `BIZ-016` — cross_border_entity_scoping (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** Do not automatically pull foreign subsidiaries into U.S. Chapter 11 petitions alongside the domestic parent and U.S. operating entities.
- **WHEN:** Structuring Chapter 11 entity filings for a corporate group operating both U.S. subsidiaries and foreign subsidiaries.
- **WHY:** Excluding foreign subsidiaries avoids dragging non-U.S. operations into U.S. Bankruptcy Court administration and cross-border insolvency complications while allowing domestic entities to operate under joint Chapter 11 administration.
- **PROOF:** Chesapeake Corp. /VA/ (2009-01-05 Form 8-K): On December 29, 2008, the Company, its U.S. Operating Subsidiaries, and WTM I Company filed voluntary Chapter 11 petitions for joint administration, while explicitly excluding foreign subsidiaries ("The Company's foreign subsidiaries were not included in the Chapter 11 filings"). ([source](https://www.sec.gov/Archives/edgar/data/19731/000001973109000005/form8k.htm))

### `BIZ-017` — cross_border_insolvency_jurisdiction (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT rely on a U.S. Chapter 11 filing alone to shield foreign subsidiaries or cross-border operating assets without seeking ancillary foreign-main-proceeding recognition in the local jurisdiction.
- **WHEN:** When a cross-border corporate group incorporated or holding operating assets outside the United States (e.g., British Columbia parent and ULC/BC holding companies alongside U.S. subsidiaries) files voluntary Chapter 11 petitions in a U.S. Bankruptcy Court.
- **WHY:** A U.S. Chapter 11 petition only places the debtors under U.S. Bankruptcy Court jurisdiction; without an ancillary proceeding under local insolvency law (such as Canada's Companies' Creditors Arrangement Act in the provincial court) recognizing the Chapter 11 cases as 'foreign main proceedings,' the debtors' assets and operations in the foreign jurisdiction remain unprotected.
- **PROOF:** Midway Gold Corp. Form 8-K (2015-06-22), Case No. 15-16835MER (Bankr. D. Colo.): British Columbia corporation Midway Gold Corp. and its Canadian and U.S. subsidiaries filed Chapter 11 in Colorado and designated Midway Gold US Inc. as Foreign Representative to seek ancillary CCAA 'foreign main proceedings' recognition in the Supreme Court of British Columbia to protect Canadian assets and operations. ([source](https://www.sec.gov/Archives/edgar/data/1319009/000113717115000132/midway8k06222015.htm))

### `BIZ-018` — dip_acceleration_triggers (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** Never attempt a piecemeal Section 363 asset sale of an individual subsidiary without securing a waiver or full payoff of the consolidated DIP facility.
- **WHEN:** When multiple debtor entities share a single cross-guaranteed DIP Credit Agreement containing a single-debtor Section 363 maturity trigger.
- **WHY:** Because the maturity clause triggers upon a Section 363 sale of substantially all assets of *any* Debtor (not merely the parent or all Debtors combined), divesting one subsidiary accelerates 100% of the group's DIP obligations.
- **PROOF:** hhgregg, Inc. Form 8-K (2017-03-07): Full repayment of all DIP Credit Agreement obligations is triggered upon 'a sale of all or substantially all of the assets of any Debtor under Section 363 of the Chapter 11 of Title 11 of the United States Code.' ([source](https://www.sec.gov/Archives/edgar/data/1396279/000139627917000023/a8-kshell3617.htm))

### `BIZ-019` — dip_budget_and_pricing (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** Never budget small-cap Chapter 11 DIP working capital assuming flexible spend or sub-7% credit spreads.
- **WHEN:** When relying on a small-cap DIP financing facility ($11M aggregate, $6M revolver) to fund Chapter 11 working capital.
- **WHY:** Small-cap DIP lenders extract high floating spreads (3-month LIBOR + 7.50% quarterly, escalating +3.0% to +10.50% over LIBOR on default or maturity non-payment) and lock every working-capital disbursement behind a dual-approved (lender + Bankruptcy Court) budget.
- **PROOF:** Arlington Hospitality Inc. Form 8-K (2005-09-01), "SEC 8-K Event of Default & Ch.11: ARLINGTON HOSPITALITY INC  (CIK 0000778423) (2005-09-01)".03: The $6M DIP Revolver with Arlington LF, LLC carries 3-month LIBOR + 7.50% payable quarterly, steps up by up to +3.0% on Event of Default or non-repayment at maturity, and restricts uses to a lender-agreed, court-approved budget. ([source](https://www.sec.gov/Archives/edgar/data/778423/000095013705010961/c98222e8vk.txt))

### `BIZ-020` — dip_financing (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER budget Chapter 11 post-petition liquidity assuming immediate day-one access to the full Debtor-in-Possession (DIP) commitment.
- **WHEN:** Filing Chapter 11 with a court-approved DIP term loan facility (e.g., International Shipholding Corp.'s August 4, 2016 DIP Credit Agreement).
- **WHY:** DIP facilities bifurcate availability by court-order milestones: less than half of the headline commitment unlocks at the interim order, while the remainder is blocked until entry of the final DIP order and satisfaction of conditions—starving immediate cash needs if final approval is delayed or contested.
- **PROOF:** ISH's DIP Credit Facility provided up to $16 million in term loans, with only up to $7 million available upon entry of the interim DIP order and the remaining $9 million gated behind entry of the final DIP order and satisfaction of facility terms. ([source](https://www.sec.gov/Archives/edgar/data/278041/000027804116000125/c041-20160804x8k.htm))

### `BIZ-021` — dip_financing (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER treat DIP loan proceeds as unrestricted working capital or assume unencumbered asset cushions remain once a DIP facility closes.
- **WHEN:** Entering a Chapter 11 DIP credit agreement containing pre-petition facility payoff mandates and lender-approved budget controls (e.g., ISH's SEACOR/DVB DIP).
- **WHY:** Proceeds are legally earmarked to extinguish specified pre-petition secured debt in full and fund operations strictly within a DIP-lender-approved budget, while encumbering all debtor assets at 12.00% p.a. (increasing +2.00% on overdue amounts upon default), eliminating unencumbered collateral and off-budget flexibility.
- **PROOF:** ISH's $16 million DIP Credit Facility mandated proceeds be used first to repay all obligations under its ING Bank N.V. facility and restricted maintenance fees to a DIP-lender-approved budget, secured by all debtor assets at 12.00% per annum plus a 2.00% overdue default step-up. ([source](https://www.sec.gov/Archives/edgar/data/278041/000027804116000125/c041-20160804x8k.htm))

### `BIZ-022` — dip_financing (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER assume subsidiary guarantors or pre-petition collateral liens remain unprimed or protected from compounding claims once a borrower enters Chapter 11.
- **WHEN:** Holding pre-petition claims or subsidiary guarantees when a distressed corporate group files Chapter 11 with a § 364(c)–(d) multi-draw DIP facility.
- **WHY:** Court-approved § 364(c)(2), (c)(3), and (d)(1) DIP facilities pull guarantees from all debtor subsidiaries and attach first-priority/priming liens across all debtor assets (subject only to a carve-out and adequate protection liens), while hybrid 6.0% cash + 6.0% PIK monthly interest compounds the superpriority claim ahead of pre-petition recoveries.
- **PROOF:** Allied Nevada Gold's $78.0 million DIP Credit Agreement was guaranteed by all debtor subsidiaries and secured under Bankruptcy Code §§ 364(c)(2), (c)(3), and (d)(1) by perfected first-priority and priming liens on all debtor property, bearing 12.0% annual interest (6.0% monthly cash + 6.0% PIK). ([source](https://www.sec.gov/Archives/edgar/data/1376610/000119312515084300/d889389d8k.htm))

### `BIZ-023` — dip_financing (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER rely on a DIP facility's nominal 12-month maturity date as true restructuring runway when the agreement includes an accelerated Final-Order drop-dead clause.
- **WHEN:** Operating in Chapter 11 under an interim DIP credit agreement containing a court-order milestone maturity trigger (e.g., hhgregg's 35-day Final Order deadline).
- **WHY:** Any delay or objection that prevents Bankruptcy Court entry of the Final Order within 35 calendar days immediately accelerates full maturity of all DIP obligations—collapsing a nominal 1-year runway into a 5-week default cliff with +2% penalty interest—while a § 363 sale also forces immediate full payoff.
- **PROOF:** hhgregg's March 6, 2017 DIP Credit Agreement matured on the earliest of 12 months, a Section 363 all-asset sale, or 35 calendar days after March 6, 2017 if the Bankruptcy Court's Final Order was not entered, with a +2% per annum default rate step-up. ([source](https://www.sec.gov/Archives/edgar/data/1396279/000139627917000023/a8-kshell3617.htm))

### `BIZ-025` — dip_financing_mechanics (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** Do not assume an amended-and-restated DIP credit agreement preserves any unused borrowing commitments from pre-petition lenders.
- **WHEN:** Forecasting post-petition liquidity when a Chapter 11 DIP facility amends and restates a pre-petition credit agreement in its entirety.
- **WHY:** Restating the prior credit facility carries pre-petition drawn balances into the DIP agreement while extinguishing pre-petition lenders' obligations to advance new money, restricting liquidity strictly to new post-petition lender commitments.
- **PROOF:** Chesapeake Corp. /VA/ (2009-01-05 Form 8-K): Its December 30, 2008 DIP Credit Agreement amended and restated the Prior Credit Agreement in its entirety; pre-petition loans remained outstanding under the DIP Credit Agreement's terms, but "there is no further commitment on the part of pre-petition lenders to advance funds." ([source](https://www.sec.gov/Archives/edgar/data/19731/000001973109000005/form8k.htm))

### `BIZ-026` — dip_financing_milestones (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** Never assume a Chapter 11 DIP Credit Agreement gives the debtor a multi-month runway to resolve creditor objections before entry of a Final Order.
- **WHEN:** When entering Chapter 11 under a DIP Credit Agreement containing an unentered Final Order drop-dead date (such as hhgregg's March 6, 2017 facility).
- **WHY:** If the Bankruptcy Court does not enter the Final Order within 35 calendar days of closing, the entire DIP facility automatically matures and becomes immediately due and payable, precipitating an immediate liquidity crisis or conversion/liquidation.
- **PROOF:** hhgregg, Inc. Form 8-K (2017-03-07): All DIP Credit Agreement obligations become due and payable in full on the earliest of five triggers, including '35 calendar days after March 6, 2017 if the Final Order is not entered.' ([source](https://www.sec.gov/Archives/edgar/data/1396279/000139627917000023/a8-kshell3617.htm))

### `BIZ-027` — dip_liquidity_sizing (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** Do not equate the headline face amount of a DIP revolving credit facility with available cash liquidity when large letter-of-credit and swing-line sublimits sit inside the revolver.
- **WHEN:** Sizing operational cash runway from a DIP revolver in an operating business that requires substantial letters of credit.
- **WHY:** Non-cash letter-of-credit commitments (here up to $75M of a $130M revolver, or 57.7%) consume revolver headroom directly, shrinking net cash borrowing availability, and the entire commitment remains unenforceable prior to Bankruptcy Court approval.
- **PROOF:** Allied Holdings, Inc. (2005-08-01 Form 8-K): Across 23 related Chapter 11 filings (Case Nos. 05-12515 through 05-12537), the Company entered $230 million of DIP Facilities (subject to Bankruptcy Court approval) whose $130 million Revolver carved out up to $75 million for letters of credit and $10 million for swing-line commitments. ([source](https://www.sec.gov/Archives/edgar/data/909950/000095014405007988/g96574e8vk.htm))

### `BIZ-028` — dip_maturity_and_court_approval (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** Do not treat an interim first-day DIP court approval as permanent financing or assume multi-quarter reorganization runway when post-petition commitments carry a short auction-aligned termination date.
- **WHEN:** Entering a DIP credit facility upon an interim Bankruptcy Court order while preparing a Chapter 11 auction and sale.
- **WHY:** Interim approval leaves the entire DIP agreement conditioned on a subsequent final Bankruptcy Court order, and post-petition lenders enforce tight hard-stop maturities (5 months in Chesapeake's case) that force a rapid sale timeline unless extended.
- **PROOF:** Chesapeake Corp. /VA/ (2009-01-05 Form 8-K): Entered its DIP Credit Agreement on December 30, 2008 under interim Bankruptcy Court approval explicitly "subject to final approval" to operate through a sale auction, with post-petition lender commitments terminating on May 31, 2009 (or earlier) unless extended. ([source](https://www.sec.gov/Archives/edgar/data/19731/000001973109000005/form8k.htm))

### `BIZ-029` — dip_rollup_mechanics (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** Do not expect post-petition DIP Revolver and FILO liquidity to remain segregated for post-petition operations when a pre-petition ABL facility exists.
- **WHEN:** When a Chapter 11 debtor obtains a DIP Credit Agreement with FILO and Revolving tranches while indebted under a pre-petition Loan and Security Agreement (e.g., Wells Fargo Bank, N.A. Prior Facility).
- **WHY:** The DIP facility enforces a staged full roll-up: FILO Loans immediately pay down part of the Prior Facility, and entry of the Final Order forces Revolving Loan proceeds to pay off all remaining Prior Facility loans—converting pre-petition debt into post-petition super-secured obligations guaranteed by every Debtor and secured by substantially all real and personal property.
- **PROOF:** hhgregg, Inc. Form 8-K (2017-03-07): FILO Loans must repay a portion of the March 29, 2011 Wells Fargo Prior Facility, and upon entry of the Final Order, Revolving Loan proceeds must be used for 'the repayment of any remaining outstanding "Loans" under the Prior Facility.' ([source](https://www.sec.gov/Archives/edgar/data/1396279/000139627917000023/a8-kshell3617.htm))

### `BIZ-030` — expense_and_asset_classification (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** Do not classify upfront vendor payments or advances that represent prepaid assets or other assets as immediate research and development (R&D) expenses during quarterly closes.
- **WHEN:** During quarterly (Form 10-Q) closes in R&D-intensive companies making upfront payments or prepayments before the underlying R&D services are delivered.
- **WHY:** Cash leaves immediately so bank and cash-position reconciliations appear clean, while expensing prepayments upfront overstates interim R&D operating expenses and understates prepaid/other assets across every interim and year-to-date period until year-end audit procedures force a multi-quarter restatement.
- **PROOF:** Annovis Bio, Inc. (SEC Form 8-K, 2023-03-06) restated its unaudited Q1, Q2, and Q3 2022 Form 10-Q financial statements during its FY2022 year-end close after identifying material amounts misclassified as R&D expenses that should have been recorded as prepaid assets and other assets, with no expected change to ending cash positions. ([source](https://www.sec.gov/Archives/edgar/data/1477845/000110465923029078/tm238624d1_8k.htm))

### `BIZ-034` — intercompany_consolidation_eliminations (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** Do NOT omit intercompany eliminations on net sales and cost of sales in consolidated statements of operations, even when equal offsetting errors leave net income, EPS, balance sheet, and cash flows untouched.
- **WHEN:** When consolidating parent and subsidiary income statements containing intercompany inventory or product transfers that net to zero profit impact.
- **WHY:** Failing to eliminate intercompany transfers inflates both top-line net sales and cost of sales by the exact intercompany volume, distorting revenue scale and gross margin ratios and triggering an Item 4.02 non-reliance restatement regardless of zero bottom-line EPS or cash impact.
- **PROOF:** Coffee Holding Co., Inc. (JVA) restated its FY2020 consolidated statement of operations via an amended Form 10-K after inaccurate intercompany eliminations overstated both net sales and cost of sales by approximately $8.3M, despite having zero effect on net income, EPS, equity, balance sheet, or cash flows. ([source](https://www.sec.gov/Archives/edgar/data/1007019/000149315223002481/form8-k.htm))

### `BIZ-035` — internal_controls_icfr (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** Do not assume unchanged cash or total-asset balances indicate effective financial reporting controls when complex convertible debt instruments coexist with unremediated Exchange Act Rule 13a-15(e)/15d-15(e) material weaknesses.
- **WHEN:** When a reporting company with previously disclosed material weaknesses in disclosure controls carries complex non-cash financing instruments (convertible debt, warrants, embedded derivatives).
- **WHY:** Unremediated control deficiencies over technical non-cash valuation and classification rules repeatedly miss embedded-derivative and warrant fair-value errors at quarterly close, sustaining ineffective disclosure controls and triggering Item 4.02 non-reliance filings despite stable cash and asset totals.
- **PROOF:** iCoreConnect Inc. (SEC Form 8-K, 2025-05-30) reported that its disclosure controls and procedures were ineffective as of September 30, 2024 due to an existing material weakness alongside previously reported material weaknesses, coinciding with its Q3 2024 non-cash restatement of convertible debt warrants and embedded derivatives that left total assets and cash unchanged. ([source](https://www.sec.gov/Archives/edgar/data/1906133/000147793225004246/icct_8k.htm))

### `BIZ-040` — plan_support_agreements (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER execute a Chapter 11 Plan Support and Lock-Up Agreement unless the draft Plan and Disclosure Statement are already finalized as exhibits for immediate post-petition filing.
- **WHEN:** Entering Chapter 11 under a secured-lender Plan Support and Lock-Up Agreement with compressed statutory and sale milestones (5/45/90/11-day clock).
- **WHY:** Missing the 5-day filing deadline or taking any action that materially delays the 45-day Disclosure Statement, 90-day confirmation, or 11-day closing milestones grants Supporting Lenders a termination right—shattering the voting lock-up mid-bankruptcy if drafting is incomplete at petition date.
- **PROOF:** Edge Petroleum's September 30, 2009 Plan Support Agreement attached the draft Plan and Disclosure Statement as exhibits and terminated lender support if the debtors failed to file them within 5 days, gain Disclosure Statement approval within 45 days, confirm within 90 days, and close the sale within 11 days post-confirmation. ([source](https://www.sec.gov/Archives/edgar/data/1021010/000110465909057472/a09-29439_18k.htm))

### `BIZ-041` — plan_support_agreements (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER attempt to solicit existing credit-facility lenders into backing a competing restructuring plan once a Plan Support and Lock-Up Agreement binds >=2/3 of principal and >1/2 of lender headcount.
- **WHEN:** Proposing an alternative restructuring or third-party objection after a Chapter 11 class-supermajority Plan Support Agreement is executed.
- **WHY:** The lock-up contractually commits the decisive Bankruptcy Code voting supermajority (>=2/3 principal, >1/2 lender count) to oppose any inconsistent restructuring and bars them from soliciting or supporting rival proposals or objections, foreclosing competing plans unless PSA termination triggers fire.
- **PROOF:** Edge Petroleum's Plan Support Agreement bound Supporting Lenders holding >=2/3 of principal and >1/2 of lender count to vote for the Plan, vote against any inconsistent restructuring, and never seek, solicit, support, or encourage any other plan or third-party objection. ([source](https://www.sec.gov/Archives/edgar/data/1021010/000110465909057472/a09-29439_18k.htm))

### `BIZ-043` — regulated_license_subsidiary_structuring (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** Do not file Chapter 11 for a media or regulated-license parent company while omitting its dedicated license-holding subsidiaries from coordinated joint administration.
- **WHEN:** Reorganizing a corporate group where operating businesses and regulatory broadcast licenses reside in separate subsidiaries.
- **WHY:** Separating operating entities from special-purpose license subsidiaries outside a jointly administered proceeding fractures operational-to-license integration and disrupts unified plan confirmation.
- **PROOF:** Granite Broadcasting Corp. (2006-12-13 Form 8-K): Filed voluntary Chapter 11 petitions in S.D.N.Y. on December 11, 2006 for the parent alongside both operating and paired license entities (WXON, Inc., WXON License, Inc., KBWB, Inc., KBWB License, Inc., and WEEK-TV License, Inc.) for joint administration under Case No. 06-12984. ([source](https://www.sec.gov/Archives/edgar/data/839621/000110465906081239/a06-25579_18k.htm))

### `BIZ-045` — restatement_remediation (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** Do not absorb a material prior-period customer-contract revenue omission via a prospective catch-up entry in the discovery quarter; instead, restate all impacted prior quarterly and annual periods (and bundle previously unadjusted immaterial errors into that restatement).
- **WHEN:** When a material multi-quarter GAAP revenue cut-off error is discovered in a subsequent fiscal year across already-filed 10-Qs and 10-Ks.
- **WHY:** Recognizing omitted prior-year revenue prospectively in the discovery quarter distorts current-period revenue growth and leaves historical comparative periods materially understated, violating GAAP error-correction rules and forcing restatement of every open affected filing.
- **PROOF:** Rambus Inc. (SEC Form 8-K, 2021-03-16) discovered in Q1 2021 that revenue from a single contract should have started in Q3 2019 and consequently declared non-reliance across all 10-Qs and 10-Ks from Q3 2019 through FY2020 to restate the $7.0M–$8.0M omission along with other immaterial errors. ([source](https://www.sec.gov/Archives/edgar/data/917273/000119312521082252/d154551d8k.htm))

### `BIZ-046` — revenue_and_reserve_accounting (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** Do not calculate quarterly contractual rebate reserve provisions using static or simplified rebate rates that omit distributor-held inventory units, prescription dispensing trends, processing lag, plan contract terms/timing, sales volumes, or product pricing.
- **WHEN:** When estimating quarterly rebate liabilities for products sold through distributors that become eligible for government-program and private health-plan rebates only when prescriptions are dispensed.
- **WHY:** Because rebate obligations trigger at prescription dispensing rather than wholesale shipment, omitting distributor channel inventory, dispensing velocity, contract terms, and processing lags from reserve models causes systematic understatement of period-end rebate liabilities and forces multi-period restatements.
- **PROOF:** Connetics Corp. (SEC Form 8-K, 2006-05-03) concluded its FY2005 financial statements could no longer be relied upon after finding that the rebate rates and method used to calculate its rebate liability failed to fully capture plan timing/terms, processing time, pricing, sales volumes, distributor inventory, and prescription trends, understating 2005 rebate reserves. ([source](https://www.sec.gov/Archives/edgar/data/1004960/000089161806000188/f20198e8vk.htm))

### `BIZ-048` — super_priority_dip_rollups (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** Do not treat the headline size of a super-priority DIP facility as incremental operating cash when proceeds are earmarked to refinance pre-petition debt and repayment relies on noncore asset sales.
- **WHEN:** Evaluating debtor liquidity and recovery waterfalls in a Chapter 11 case using a super-priority DIP facility alongside planned asset dispositions.
- **WHY:** Applying DIP proceeds to refinance pre-existing debt consumes headline facility capacity while elevating prior debt into senior secured super-priority claims, leaving actual deleveraging dependent on executing noncore asset sales under bankruptcy conditions.
- **PROOF:** Cal Dive International, Inc. (2015-03-09 Form 8-K): Following its March 3, 2015 Chapter 11 filing with its U.S. subsidiaries in Delaware, the Company entered a Senior Secured, Super-Priority DIP Credit Agreement of up to $120.0 million (Bank of America, N.A., administrative agent) anticipating using DIP proceeds to "(i) refinance" existing debt while seeking to sell noncore assets during Chapter 11 to retire indebtedness. ([source](https://www.sec.gov/Archives/edgar/data/1364100/000136410015000004/form8k030315.htm))

### `BIZ-049` — superpriority_dip_priming (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** Never expect existing pre-petition claims to retain top priority when a debtor files Chapter 11 with a private-credit superpriority ABL DIP motion.
- **WHEN:** When a debtor enters Chapter 11 seeking court approval for a senior secured superpriority DIP facility (e.g., $49M total with $27M ABL revolver from Salus Capital Partners, LLC).
- **WHY:** Granting senior secured superpriority status elevates up to $49M of new DIP ABL/term obligations above pre-petition administrative and unsecured/junior claims upon Bankruptcy Court approval.
- **PROOF:** Kid Brands, Inc. Form 8-K (2014-06-19), "Chapter 11 Covenant 8-K: KID BRANDS, INC  (CIK 0000739878) (2014-06-19)".03: Kid Brands and certain U.S. subsidiaries filed Case No. 14-22582 (D.N.J.) and immediately sought court approval for Salus Capital Partners, LLC 'senior secured superpriority debtor-in-possession financing facilities in an aggregate amount of up to $49 million, consisting of a $27 million asset based revolving credit facility.' ([source](https://www.sec.gov/Archives/edgar/data/739878/000119312514242130/d744442d8k.htm))

### `BIZ-050` — warehouse_and_residual_dip_facilities (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** Do not count un-syndicated DIP tranches, residual interest-only strip borrowing bases, or MAC-conditioned commitment letters as firm day-one bankruptcy liquidity.
- **WHEN:** Relying on a pre-filing DIP commitment letter for a specialty finance or mortgage originator backed by residual securitization assets.
- **WHY:** Unsyndicated capacity ($50M) is unavailable until third-party lenders commit, working capital advances ($65M) fluctuate down with volatile IO-strip and servicing valuations, and a Material Adverse Change clause plus definitive-document conditions let the lender walk away before closing.
- **PROOF:** American Business Financial Services Inc. /DE/ (2005-01-27 Form 8-K): Greenwich Capital's Jan 21, 2005 commitment letter for up to $500.0M capped the mortgage warehouse component at $450.0M until $50.0M was syndicated, subjected the $65.0M working capital line to borrowing availability against residual interest-only strips and servicing rights, and conditioned entry on definitive agreements, court approval, and no material adverse change. ([source](https://www.sec.gov/Archives/edgar/data/772349/000118811205000139/t8k-4711.txt))

### `BIZ-084` — deceased_insolvent_fraudulent_transfer_standing (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT assume an unsecured creditor lacks standing to void a deceased insolvent debtor's fraudulent transfer without first reducing the claim to a money judgment.
- **WHEN:** When a debtor dies insolvent after transferring substantially all property to an executor or administrator who claims the assets personally and refuses to administer them for the estate.
- **WHY:** Under New York Laws of 1889 ch. 487 and equity precedent (Harvey v. McDonnell), when an executor participates in the fraud, a creditor need not hold a prior judgment to sue both personally and representatively to set aside the transfer for all estate creditors.
- **PROOF:** Cook v. Chase, 72 N.Y. St. Rep. 731 (N.Y. Sup. Ct. 1895) (citing Laws of 1889, ch. 487 and Harvey v. McDonnell, 113 N.Y. 526) ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `BIZ-086` — chapter13_tax_sale_sec548_no_unsecured_harm (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT file a § 548 fraudulent-conveyance action to unwind a fully consummated prepetition tax sale for inadequate price when all estate creditors are fully or over-secured.
- **WHEN:** When a Chapter 13 debtor lost residential title over five months prepetition in a properly noticed, deed-recorded tax sale after breaching a stay-of-sale agreement and missing the 30-day statutory exception window, and the only creditors are oversecured or adequately secured lienholders.
- **WHY:** Where the sole creditors holding claims against the bankruptcy estate are an oversecured mortgagee and an adequately secured lienholder, no unsecured creditor pool is harmed by the below-value statutory tax sale, defeating avoidance under 11 U.S.C. § 548.
- **PROOF:** Weisman v. Eastlake Development Co. (In Re Weisman), 112 B.R. 138 (Bankr. W.D. Pa. 1990) ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `BIZ-088` — insider_unpaid_installment_fair_consideration (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT rely on an insider's unperformed promise to pay future vehicle installments as fair consideration to shield an insolvent debtor's transfer from creditor execution.
- **WHEN:** When an insolvent judgment debtor transfers title to an asset still registered in the debtor's name to a spouse in exchange for a promise to finish paying an unspecified balance without actual payment.
- **WHY:** Under Tennessee fair-consideration law (Acts 1909, ch. 125, § 3), a conveyance is voidable as fraudulent unless supported by a fair equivalent actually exchanged in good faith; where the spouse pays nothing and fails to prove the balance due, she has parted with no value.
- **PROOF:** Testerman v. Hart, 12 Tenn. App. 494 (Tenn. Ct. App. 1931) ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `BIZ-099` — automatic_stay_derivative_claims (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER file independent state-law class actions against alleged co-conspirators or transferees of a bankrupt SIPA debtor after bankruptcy proceedings commence.
- **WHEN:** When a debtor is in SIPA or bankruptcy liquidation and investors seek to sue alleged co-conspirators or net-withdrawal recipients directly in another forum.
- **WHY:** Claims arising from the debtor's scheme that are duplicative or derivative of claims belonging to the estate trustee fall under the automatic stay; commencing separate state-law suits violates the stay order, renders those lawsuits void at the outset, and triggers preliminary injunctions halting the litigation.
- **PROOF:** Fox v. Picard (S.D.N.Y., affirming Bankruptcy Court Lifland, B.J. in BLMIS SIPA proceeding; Florida Actions against Picower defendants held void at the outset) ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `BIZ-101` — preference_period_lis_pendens (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER record a notice of lis pendens within 90 days before a debtor's bankruptcy petition in an effort to cure or protect an unperfected mortgage interest.
- **WHEN:** When a lender holds an unperfected or defective real-property security interest and records a notice of lis pendens against the debtor's property inside the 90-day pre-petition window.
- **WHY:** Recording a notice of lis pendens within the 90-day statutory preference period constitutes an avoidable transfer under 11 U.S.C. § 547; the Chapter 7 trustee can avoid and set aside the lis pendens on summary judgment, leaving the lender's interest unperfected and inferior to the trustee's strong-arm rights under § 544(a)(1)-(3).
- **PROOF:** Simon v. JP Morgan Chase Bank, N.A. (In Re Lebbos), 455 B.R. 607 (Bankr. E.D. Mich. Aug. 23, 2011) (granting Trustee's § 547 summary judgment on $160,000 WaMu loan) ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `BIZ-103` — post_petition_deposit_freeze (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT freeze or withhold post-petition funds in a Chapter 11 debtor's general deposit account under an asserted non-mutual derivative or guaranty setoff claim.
- **WHEN:** When post-petition funds accumulate in a Chapter 11 debtor's general bank account and the depository bank seeks to retain them against pre-petition ISDA or guaranty exposures lacking § 553(a) mutuality.
- **WHY:** Without valid mutual setoff rights under 11 U.S.C. § 553(a), withholding a debtor's post-petition deposit account funds violates the automatic stay under § 362 and triggers a bankruptcy court enforcement and turnover order under §§ 105(a) and 362 compelling immediate payment to the estate.
- **PROOF:** In Re Lehman Bros. Holdings, Inc., 433 B.R. 101 (Bankr. S.D.N.Y. May 5, 2010) (granting Debtors' §§ 105(a) and 362 motion compelling payment of post-petition funds by Swedbank AB) ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `BIZ-104` — admiralty_foreclosure_automatic_stay (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER proceed with a preferred ship mortgage foreclosure sale after the vessel owners file Chapter 11, even if a U.S. Marshal already arrested and attached the vessel pre-petition.
- **WHEN:** When a maritime lender institutes in rem and in personam foreclosure and obtains pre-petition U.S. Marshal attachment of a commercial vessel, and the debtor business subsequently files Chapter 11.
- **WHY:** A pre-petition admiralty arrest and attachment of the collateral does not exempt the pending foreclosure action from the Bankruptcy Code's automatic stay; upon the Chapter 11 filing, the district court stays the foreclosure proceedings pending adjudication in bankruptcy court.
- **PROOF:** Coastal Production Credit Ass'n v. the Oil Screw "Santee", 51 B.R. 1018 (S.D. Ga. Aug. 2, 1985) (staying foreclosure after Feb. 15 U.S. Marshal attachment and Feb. 19 Chapter 11 filing) ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `BIZ-107` — repeat_filer_stay_expiration (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER assume merely filing a stay-extension motion within 30 days preserves the automatic stay for an individual repeat filer under Chapter 7, 11, or 13.
- **WHEN:** When an individual debtor (including a sole proprietor or personal guarantor) files a Chapter 7, 11, or 13 case within one year after a prior bankruptcy case was dismissed.
- **WHY:** Under 11 U.S.C. § 362(c)(3)(A)-(B), the automatic stay regarding debts, secured property, and leases terminates on the 30th day after the new petition date unless a party in interest both moves to extend AND completes notice and a hearing before the 30-day period expires while demonstrating good faith.
- **PROOF:** In Re Chaney, 362 B.R. 690 (Bankr. E.D. Va. Jan. 17, 2007) (quoting 11 U.S.C. § 362(c)(3)(A)-(B) mandatory 30-day hearing completion deadline) ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `BIZ-110` — post_petition_execution_disbursement (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER accept or negotiate a court-clerk execution disbursement check after receiving notice of the debtor's bankruptcy filing, even if the sheriff collected the funds pre-petition.
- **WHEN:** When a judgment creditor's pre-petition execution yielded funds held by a sheriff or court clerk within 90 days of filing, and the clerk disburses the check post-petition after bankruptcy notice.
- **WHY:** Negotiating the clerk's execution check post-petition after notice of the bankruptcy—particularly where pre-petition money orders from the debtor's wholly owned business were within 90 days and scheduled as exempt—exposes the creditor and its counsel to adversary claims for stay-violation punitive damages (§ 362), exempt-property recovery (§ 522(h)/(i)), and preference avoidance (§§ 547(b), 550).
- **PROOF:** Schwartz v. Pitman-Moore, Inc. (In Re Schwartz), 54 B.R. 321 (Bankr. W.D. Wis. Oct. 8, 1985) (clerk disbursed $940 execution check Feb. 26 after Jan. 30 Chapter 7 petition and notice) ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `BIZ-111` — cba_arbitration_stay_reversal (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER assume a bankruptcy court automatic-stay order insulating a Chapter 11 debtor from union collective-bargaining arbitration or wet-leasing injunction suits will survive district court review.
- **WHEN:** When a Chapter 11 trustee relies on bankruptcy court stay orders to block a union from arbitrating collective-bargaining labor protective provisions or suing to enjoin operational workarounds like wet-leasing aircraft and crews.
- **WHY:** District courts exercising appellate review can reverse bankruptcy court orders that stay union CBA arbitration and CBA-enforcement injunction actions, exposing the Chapter 11 estate's operational restructuring tactics (such as wet-leasing) to non-bankruptcy labor litigation and arbitration.
- **PROOF:** In re Ionosphere Clubs, Inc. and Eastern Airlines, Inc., 922 F.2d 984 (2d Cir. Dec. 21, 1990) (noting April 10, 1990 S.D.N.Y. order reversing two bankruptcy court orders staying ALPA arbitration and wet-leasing suit) ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `BIZ-113` — collateral_perfection_chain (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER surrender vehicle possession to a borrower at loan closing while delegating lien perfection to an unmonitored multi-hop dealer, third-party title service, and state DMV mail chain.
- **WHEN:** When financing a debtor's vehicle purchase where the borrower takes same-day possession under a note and security agreement before the state certificate of title is issued.
- **WHY:** Dealer mailing delays (4 days post-closing) and intermediary title-service handling (8 days post-closing to receipt before forwarding to the state DOT) create a perfection lag that leaves the security interest vulnerable to trustee preference avoidance.
- **PROOF:** Union Bank & Trust Co., Erie v. Baker (In re Tressler), 771 F.2d 791 (3d Cir. Sept. 4, 1985): Debtors took possession of the car on Feb. 9, 1984 ($10,343.87 loan); dealer mailed documents Feb. 13; P.A.A. Services received them Feb. 17 before forwarding to PennDOT, resulting in reversal of stay relief under § 547. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `BIZ-114` — stay_relief_preference_exposure (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT file a 11 U.S.C. § 362 motion for relief from the automatic stay on a post-possession perfected loan without first auditing the perfection timeline for 11 U.S.C. § 547 preference exposure.
- **WHEN:** When a lender holds a security agreement executed contemporaneously with a loan and debtor possession, but title/lien perfection occurred days later through third-party intermediaries.
- **WHY:** Moving for § 362 stay relief invites the bankruptcy trustee to assert a § 547 preference-avoidance counterclaim; even if the bankruptcy and district courts dismiss the counterclaim under § 547(c)(1), the Third Circuit reverses and reinstates the preference challenge.
- **PROOF:** Union Bank & Trust Co., Erie v. Baker (In re Tressler), 771 F.2d 791 (3d Cir. Sept. 4, 1985): Union Bank's § 362 stay-relief action prompted the Chapter 13 trustee's § 547 preference counterclaim, and the Third Circuit reversed the lower courts' dismissal of that counterclaim. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `BIZ-115` — repeat_filer_estate_stay (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER assume property of the bankruptcy estate remains protected by the automatic stay past day 30 when refiling within one year of a prior dismissed case without a § 362(c)(3)(B) extension.
- **WHEN:** When a debtor files a Chapter 7, 11, or 13 petition within one year of having a prior bankruptcy case dismissed and no party in interest obtains a stay continuation under 11 U.S.C. § 362(c)(3)(B).
- **WHY:** Although the majority view reads 11 U.S.C. § 362(c)(3)(A)'s termination "with respect to the debtor" as leaving property of the estate protected, courts following the minority view terminate the automatic stay in its entirety after 30 days, exposing estate property to creditor action.
- **PROOF:** Smith v. Maine Bureau of Revenue Servs. (D. Me.): District Court affirmed Bankruptcy Court's adoption of the minority view of 11 U.S.C. § 362(c)(3)(A), holding the automatic stay terminated in its entirety—including as to estate property—after the repeat Dec. 28, 2016 Chapter 13 filing following a Nov. 2016 dismissal. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `BIZ-116` — plan_confirmation_stay_lapse (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT rely on subsequent confirmation of a Chapter 13 plan to restore or moot an automatic stay that already terminated 30 days post-petition under 11 U.S.C. § 362(c)(3)(A).
- **WHEN:** When a repeat-filer debtor obtains Chapter 13 plan confirmation after the 30-day § 362(c)(3)(A) window lapsed and a creditor has sought stay-termination clarification under 11 U.S.C. § 362(j).
- **WHY:** Plan confirmation does not cure a pre-confirmation § 362(c)(3)(A) stay lapse or moot a creditor's § 362(j) motion, allowing the court to confirm post-confirmation that the stay terminated as to estate property and leaving the estate exposed to enforcement.
- **PROOF:** Smith v. Maine Bureau of Revenue Servs. (D. Me.): Despite confirming the debtor's Chapter 13 plan on Mar. 22, 2017, the Bankruptcy Court adjudicated MRS's Feb. 16, 2017 § 362(j) request regarding its ~$52,000 claim and confirmed stay termination, which the District Court affirmed. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `BIZ-118` — retroactive_stay_annulment (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT count on a lack of willfulness or post-petition ignorance to obtain retroactive annulment of the automatic stay under 11 U.S.C. § 362(d) for a post-petition lien recording.
- **WHEN:** When a creditor non-willfully records a memorandum of judgment after the debtor's bankruptcy petition and moves for retroactive stay annulment under 11 U.S.C. § 362(d) to save its lien.
- **WHY:** Lack of willfulness only insulates a creditor from statutory damages; it does not entitle the creditor to retroactive stay annulment under § 362(d), leaving the court free to deny annulment and void the post-petition judgment lien ab initio.
- **PROOF:** In re Magallanez, 403 B.R. 558 (Bankr. N.D. Ill. Mar. 31, 2009): Although the court found LDS's stay violation was not willful, it expressly denied LDS's request to annul the stay retroactively under § 362(d) and voided LDS's memorandum of judgment ab initio. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `BIZ-119` — corporate_creditor_stay_damages (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER seek statutory damages, attorney's fees, or costs under 11 U.S.C. § 362(h) [now § 362(k)] when the movant enforcing the automatic stay is a bank, trustee, or other non-individual entity.
- **WHEN:** When a corporate creditor, national banking association, or institutional trustee prosecutes a competing creditor's post-petition violation of 11 U.S.C. § 362(a)(4).
- **WHY:** Section 362(h) [now § 362(k)] limits recovery of damages, attorney's fees, and costs to an injured "individual"; non-individual institutional entities lack statutory eligibility for monetary relief even when they succeed in voiding the offending lien.
- **PROOF:** In re Magallanez, 403 B.R. 558 (Bankr. N.D. Ill. Mar. 31, 2009): U.S. Bank National Association, as Trustee, prevailed in voiding LDS's judgment lien under § 362(a)(4), but the court denied § 362(h) damages, fees, and costs in part because "U.S. Bank is not an individual." ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `BIZ-182` — future_token_curve_underpricing (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT underprice launch tiers for a projected 18-month future gross margin assuming frontier token costs halve every 9-12 months.
- **WHEN:** Subsidizing growth-first AI applications that rely on flagship frontier models whose next-generation releases re-anchor top-tier pricing.
- **WHY:** Pricing for tomorrow's assumed cost curve turns product-market fit into an accelerating cash burn at launch, and because buyers demand the latest frontier tier rather than older cheaper checkpoints, negative -110% to -200% unit margins can exhaust runway before price cuts arrive.
- **PROOF:** 1752vc calculates that a product priced for 25% gross margin 18 months out (assuming 9-12 month capability-cost halving) starts at roughly -110% to -200% gross margin today; Anthropic's flagship list rate fell 3.75x from Opus 4/4.1 ($15/$75) to Opus 5.5 ($4/$20), yet newer top-tier models still launched at $10/$50. ([source](https://www.1752.vc/learn/ai-gross-margins-and-inference-costs))

### `BIZ-184` — take_or_pay_counterparty_power_risk (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT treat take-or-pay GPU backlog as risk-free contracted cash flow when concentrated in few counterparties or unenergized power capacity.
- **WHEN:** Capitalizing owned GPU data centers via customer prepayments and take-or-pay leases ahead of facility power interconnection and hardware delivery.
- **WHY:** Take-or-pay revenue remains legally contingent on SLA delivery timelines—exposing operators to penalties and credits if utilities or NVIDIA slip—while deposits do not prevent customer insolvency or non-performance when cash-burning AI buyers stall.
- **PROOF:** Axe Compute Inc.'s SEC Exhibit 99.1 (2025 Form 10-K) warns that take-or-pay deposits and monthly advance payments cannot guarantee customer solvency or contract enforceability across its concentrated client base, and that grid curtailment or NVIDIA delivery delays on its targeted Q3 2026 dedicated cluster risk SLA penalties and lost revenue. ([source](https://www.sec.gov/Archives/edgar/data/1446159/000117184326004008/exh_991.htm))

### `BIZ-189` — foundation_standard_commoditization (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT raise late-stage mega-rounds to commercialize a proprietary/open-core orchestration layer once a hyperscaler donates a competing standard to a neutral foundation
- **WHEN:** A venture-backed infrastructure vendor sells a commercial platform wrapper around an orchestration layer facing a foundation-governed open standard backed by a cloud giant
- **WHY:** Foundation neutrality neutralizes multi-vendor lock-in fears while hyperscalers subsidize the competing standard to commoditize the orchestration layer and sell compute underneath, stranding the standalone vendor's R&D and enterprise pipeline until insolvency or ABC asset liquidation.
- **PROOF:** Mesosphere/D2iQ raised ~$245M-$250M in VC around Apache Mesos and DC/OS, saw a ~$250M Google acquisition fall through around 2020 as Google/CNCF-backed Kubernetes won container orchestration, and wound down operations via an Assignment for the Benefit of Creditors (ABC) before Nutanix acquired its assets in 2023-2024. ([source](https://7wdata.be/company/d2iq/))

### `BIZ-191` — percentage_spread_compression (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER build a SaaS-sized fixed software and corporate burn rate atop a percentage spread in a cyclical commodity brokerage.
- **WHEN:** Digital freight or commodity brokerages valued on SaaS multiples whose net revenue is a percentage take rate on volatile spot market prices.
- **WHY:** A cyclical downturn in underlying spot prices slashes gross margin dollars per transaction even if percentage take rate stays constant, leaving fixed engineering and corporate overhead structurally uncovered.
- **PROOF:** Peaking at a $3.8B valuation in early 2022, digital freight broker Convoy saw post-COVID spot rates drop roughly 30%, collapsing its absolute dollar spread per load below its heavy software overhead before shutting down in October 2023. ([source](https://ideaproof.io/failure/convoy))

### `BIZ-194` — raas_depreciation_cogs_cliff (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER underwrite connected-fleet unit economics on contribution margin before hardware depreciation when street or field conditions shorten physical asset life below accounting schedules.
- **WHEN:** When an asset-heavy operator deploys $500+ physical units in public or harsh field environments and evaluates per-use profit excluding depreciation.
- **WHY:** Real-world vandalism, wear, and component failure slash physical lifespan far below accounting schedules, forcing accelerated asset depreciation directly into Cost of Revenue so deployed hardware dies before recovering manufacturing cost.
- **PROOF:** Bird Global's SEC filings defined Sharing gross margin net of sharing-vehicle depreciation (later adjusting useful-life benchmarks to 18 months) while <2 daily rides and harsh early lifespans under 30 days failed to pay back $500+ scooters prior to its December 2023 Chapter 11 filing. ([source](https://www.sec.gov/Archives/edgar/data/1861449/000186144923000054/brds-20221231.htm))

### `BIZ-195` — safety_recall_covenant_squeeze (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER run lean minimum-liquidity debt covenants on a connected-hardware balance sheet without sizing cash buffers for full installed-base product recalls and supplier cancellation settlements.
- **WHEN:** When a connected-hardware company carries senior secured debt with minimum-liquidity covenants alongside a large installed base of consumer equipment.
- **WHY:** A mechanical safety defect triggers CPSC stop-sales, refunds, and multi-million-unit reverse-logistics repairs booked into hardware Cost of Revenue, colliding simultaneously with supplier-commitment cancellation settlements and minimum-cash debt default floors.
- **PROOF:** Peloton's SEC Form 10-Ks and CPSC disclosures recorded a $165M hit from the 125,000-unit Tread+ recall, a ~$19M CPSC civil penalty, a May 2023 recall of ~2.2M Bike seat posts, ~$22.0M in FY2023 supplier settlements, a scrapped $400M Ohio factory, and $700M Senior Secured Notes refinancing with minimum-liquidity covenants. ([source](https://www.sec.gov/Archives/edgar/data/1639825/000163982524000045/filename1.htm))

### `BIZ-197` — fdic_pass_through_trap (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER market or underwrite BaaS fintech deposits as "FDIC-insured liquidity" without bank-held beneficial-owner records capable of surviving intermediary insolvency.
- **WHEN:** Structuring consumer checking or savings accounts via non-bank fintechs routing funds into custodial FBO accounts at insured sponsor banks.
- **WHY:** FDIC pass-through insurance up to $250,000 per user is triggered only if the insured bank itself fails AND individual ownership is provable from bank or good-faith intermediary records; if the non-bank middleware fails while the bank stays solvent, FDIC insurance pays nothing and frozen funds trap depositors in bankruptcy limbo.
- **PROOF:** Following Synapse's 2024 bankruptcy (where sponsor banks did not fail), locked-out depositors received zero FDIC payout, prompting the FDIC's late-2024 Custodial Deposit Accounts proposed rule mandating direct bank-side beneficial-owner recordkeeping. ([source](https://www.dwt.com/blogs/financial-services-law-advisor/2024/10/fdic-proposes-bank-fintech-rules-after-synapse))

### `BIZ-199` — reinsurance_loc_verification_failure (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER accept standby Letters of Credit (LOCs) backing collateralized reinsurance or fronted MGA programs solely through an ILS marketplace or broker without direct issuing-bank head-office SWIFT authentication and NAIC SVO qualification verification.
- **WHEN:** Ceding risk to collateralized reinsurance vehicles, segregated account cells (SACs), or unrated ILS platforms backed by third-party bank LOCs.
- **WHY:** Fronting carriers and cedents remain 100% legally liable to policyholders and state regulators even if collateralized reinsurance defaults. When standby LOCs are forged or unauthenticated at the issuing bank's head office, the purported collateral vanishes instantly, causing immediate impairment write-downs, Schedule F surplus erosion, AM Best rating reviews, and emergency replacement of capacity against an insolvent counterparty estate.
- **PROOF:** In re: Vesttoo Ltd., et al. (D. Del. Case No. 23-11160-MFW), over $2B–$3B in purported China Construction Bank standby LOCs were exposed as forged against an estate holding ~$25M in direct assets; Porch Group's Homeowners of America booked a $48.2M impairment charge on a $175M cat contract (seizing $47.6M in trust funds and settling constructive trust claims for $7.1M), while Clear Blue's AM Best A- rating went under negative review until injecting $25M and replacing programs. ([source](https://www.brownejacobson.com/insights/london-market-quarterly-spring-2024/vesttoo))

### `BIZ-201` — demotech_rating_cliff_spiral (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT operate a residential homeowners carrier near minimum Demotech "A" Financial Stability Rating surplus thresholds without pre-arranged contingent capital before catastrophe treaty renewals.
- **WHEN:** Underwriting residential property policies for mortgaged homes subject to Fannie Mae and Freddie Mac servicing requirements.
- **WHY:** Secondary mortgage market covenants require borrowers to hold policies from carriers rated at least "A" by Demotech (or equivalent). Dropping below "A" or having a rating withdrawn immediately disqualifies the carrier's book for mortgage compliance, triggering mass policy cancellations, lender force-placed replacements, sudden unearned-premium refund runs, and court-ordered state DOI liquidation.
- **PROOF:** In 2022, Demotech downgraded United Property & Casualty (UPC) to "M" (Moderate) and withdrew FedNat Insurance Company's rating after surplus erosion and reinsurance pressures; mortgage-lender rejections accelerated runoff, and a Florida court placed FedNat into liquidation in September 2022. ([source](https://www.insurancebusinessmag.com/us/news/breaking-news/three-property-insurers-see-their-ratings-downgraded-withdrawn-415442.aspx))

### `BIZ-203` — opm_tuition_share_leverage (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER finance Online Program Management (OPM) tuition-share contracts or M&A roll-ups with heavy acquisition debt while fronting 100% of student marketing CAC.
- **WHEN:** Operating a university OPM taking 40%-70% of gross tuition while funding 100% of upfront program build and paid recruitment.
- **WHY:** As disclosed in 2U's 10-K filings, heavy marketing outlays occur quarters before students enroll and generate tuition, creating a structural working-capital lag. When digital ad CAC inflates or marquee university partners unwind programs, top-line revenue drops immediately while fixed debt service and amortization remain, forcing goodwill impairments and insolvency.
- **PROOF:** 2U paid $750M for Trilogy (2019) and $800M for edX (2021), accumulated >$900M in debt, saw marquee partner USC wind down three online schools in late 2023, slashed S&M 44% ($254M to $143M in 2023), and filed prepackaged Chapter 11 in July 2024 wiping ~$527M of debt. ([source](https://www.highereddive.com/news/judge-signs-off-on-2u-bankruptcy-plan/726776/))

### `BIZ-204` — vet_tec_milestone_clawback (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT scale cohort capacity or raise sticker tuition to public-voucher caps when half of tuition is contingent on 180-day post-graduation employment.
- **WHEN:** Operating vocational programs heavily dependent on milestone-contingent government funding such as VA VET TEC.
- **WHY:** Schools spend upfront tuition tranches on instructors, rent, and acquisition while assuming full back-end collection. When macro hiring freezes prevent graduates from clearing the 180-day in-field employment threshold, the agency withholds the remaining 50% payout and claws back overpayments—triggering immediate payroll failure.
- **PROOF:** San Antonio coding bootcamp Codeup scaled tuition and enrollment around VA VET TEC caps where 50% tuition depended on 180-day relevant tech employment, failed placement thresholds during the hiring freeze, owed over $760,000 back to the VA, and abruptly shut down mid-program in December 2023. ([source](https://sanantonioreport.org/codeup-va-graduates-coding-veterans-affairs-tuition-inside/))

### `BIZ-206` — sale_leaseback_leverage (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT finance a restaurant buyout or dividend recapitalization via master sale-leasebacks on owned real estate when store traffic and prime costs are cyclical.
- **WHEN:** A mature restaurant chain monetizes owned land and buildings through long-term triple-net master leases to REITs or institutional landlords.
- **WHY:** Selling owned real estate replaces a zero-rent equity buffer with rigid, escalating fixed occupancy charges; when food or labor costs spike or guest counts dip, management cannot flex rent downward without court-supervised lease rejection, turning modest traffic declines into insolvency.
- **PROOF:** Golden Gate Capital sold over 500 Red Lobster properties in a $1.5B sale-leaseback during its $2.1B 2014 buyout, saddling the chain with ~$190.5M in annual rent obligations ahead of its May 2024 Chapter 11 bankruptcy filing in M.D. Florida. ([source](https://gfmag.com/capital-raising-corporate-finance/red-lobster-shrimp-thai-union-bankruptcy/))

### `BIZ-209` — franchise_cross_default (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER sign multi-unit franchise and affiliate lease agreements containing blanket cross-default clauses across every operating location in your portfolio.
- **WHEN:** A multi-unit operator expands under master development agreements or paired franchise-and-lease contracts that cross-default across units.
- **WHY:** A rent or royalty default at one failing legacy store legally triggers defaults across healthy, profitable sister stores and blocks selective contract assumption under Bankruptcy Code § 365, turning isolated unit distress into whole-portfolio insolvency.
- **PROOF:** Franchise bankruptcy rulings under 11 U.S.C. § 365 show cross-defaulted franchise and lease agreements legally prevent debtors from assuming profitable units independently if a single tied agreement or store lease is rejected or uncured. ([source](https://foxrothschild.gjassets.com/content/uploads/2023/11/EB_BankruptcyIssuesInFranchising_-AnOverview.pdf))

### `BIZ-213` — vms_timecard_lag_and_pay_when_paid (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER price enterprise VMS/MSP staffing contracts off nominal Net-90 terms or sign pay-when-paid clauses without a dedicated 120-day funding buffer.
- **WHEN:** Supplying contract labor through enterprise Vendor Management Systems (VMS) and Managed Service Providers (MSP) on low-margin volume accounts.
- **WHY:** VMS timecard approval bottlenecks, invoice ingestion cycles, and corporate accounting cutoffs routinely stretch nominal Net-90 into 120-day cash conversion; layered MSP/VMS percentage fees compress gross margins while pay-when-paid clauses shift 100% of end-client stall or insolvency risk onto the staffing agency after weekly payroll has already been paid.
- **PROOF:** Industry VMS/MSP cash-flow analyses document nominal Net-90 terms stretching to ~120 days due to VMS timecard approval bottlenecks, alongside layered MSP/VMS fees and pay-when-paid pass-through contingencies. ([source](https://vetodraft.com/resources/negotiate-net-90))

### `BIZ-217` — bankruptcy_502b6_lease_cap (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER underwrite a master-leased building to a flex-space or co-living operator assuming a 10-to-15-year lease guarantees full future rent in distress
- **WHEN:** Evaluating landlord credit risk on long-term master leases with a single-purpose or venture-backed tenant subject to U.S. Chapter 11
- **WHY:** Bankruptcy Section 365 lets the tenant cherry-pick and reject underwater leases while Section 502(b)(6) slashes landlord rejection damages to a statutory fraction paid in unsecured cents on the dollar, forcing landlords into steep rent concessions.
- **PROOF:** In WeWork's 2023 Chapter 11 restructuring, 11 U.S.C. § 502(b)(6) capped landlords' lease-rejection damages at the greater of 1 year or 15% of the remaining term (max 3 years), converting billions in future rent into restricted unsecured claims. ([source](https://www.legal500.com/intelligence/united-states/insolvency-bankruptcy-re-structuring/does-wework's-going-concern-warning-signal-a-potential-bankruptcy-filing))

### `BIZ-218` — licensing_deal_termination_cliff (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER bet a distressed master-lease operator's survival on a legacy hotelier licensing deal without modeling PMS integration drag and unilateral default termination
- **WHEN:** Attempting to rescue a cash-burning hospitality master-lease operator by migrating distribution onto a major brand's loyalty stack
- **WHY:** Conflicting PMS and pricing tech delays revenue ramp while debt and lease obligations keep ticking; once solvency or payment defaults hit, the licensor terminates the brand pipe overnight to protect guest safety, forcing an abrupt Chapter 7 shutdown.
- **PROOF:** Despite a 20-year Marriott licensing deal ($146M financing) signed in August 2024, integration friction and plunging revenues pushed Sonder into default; Marriott terminated the deal on Nov 9, 2025, triggering Chapter 7 liquidation on Nov 14, 2025. ([source](https://en.10minhotel.com/2025/11/10/what-happened-with-the-marriott-sonder-partnership/))

### `BIZ-219` — lump_sum_ma_backlog_inheritance (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER acquire an EPC competitor carrying legacy fixed-price megaproject backlog without ring-fencing those contracts from the parent balance sheet and credit facilities
- **WHEN:** Executing M&A in heavy engineering and construction where the target holds uncompleted lump-sum turnkey backlog
- **WHY:** Undervalued cost-to-complete assumptions on inherited fixed-price jobs convert acquired goodwill into sudden multi-billion-dollar GAAP write-downs, breaching leverage covenants and freezing letter-of-credit facilities across the combined enterprise.
- **PROOF:** McDermott International merged with CB&I in 2018, inherited legacy fixed-price Cameron LNG and Freeport LNG cost overruns, posted a $1.9B quarterly loss in late 2019, and filed Chapter 11 on Jan 21, 2020 to equitize ~$4B of debt and sell Lummus Technology for $2.725B. ([source](https://www.davispolk.com/experience/mcdermott-international-emerges-chapter-11-bankruptcy))

### `BIZ-221` — solar_milestone_funding_clawback (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT disburse substantial-completion (M1) solar loan or TPO payouts solely on roof-install photos without holdbacks, completion bonds, or utility interconnection verification.
- **WHEN:** Funding third-party solar dealers through staged milestone draws (M1 at physical installation, M2 at utility Permission to Operate) during margin compression.
- **WHY:** Insolvent dealers collect large upfront M1 cash draws upon panel mounting and collapse before completing electrical tie-in, inspection, and PTO—leaving lenders/TPO sponsors holding unenergized systems, FTC Holder Rule rescission claims, and unrecoverable Chapter 7 clawbacks.
- **PROOF:** Following Titan Solar Power's June 2024 Chapter 7 liquidation (which left tens of thousands of incomplete/orphaned systems and triggered FTC Holder Rule claims), lenders like Sunlight Financial tightened M1/M2 verification and enforced dealer holdbacks/offsets. ([source](https://solarlawfirm.us/2025/07/12/titan-solar-power-bankruptcy-what-it-means-for-homeowners-and-how-you-can-protect-yourself/))

### `BIZ-223` — solar_bankruptcy_orphan_servicing (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER assume a bankrupt solar originator's operational wind-down cancels customer lease/PPA obligations or preserves roof/workmanship warranty funding inside the operating entity.
- **WHEN:** Structuring or investing in residential solar TPO platforms where physical assets and long-term customer contracts are isolated in bankruptcy-remote ABS Special Purpose Vehicles (SPVs).
- **WHY:** In Chapter 11/7 insolvencies, securitized lease/PPA receivables are transferred to third-party servicers who enforce uninterrupted monthly customer billing, while parent-level workmanship warranties and O&M budgets vanish in liquidation—driving customer disputes, defaults, and servicing cost spikes.
- **PROOF:** In SunPower's 2024 Chapter 11 and Sunnova's 2025 Chapter 11, securitized lease/PPA portfolios shifted to third-party servicer SunStrong Management for continued billing while operations wound down; Titan Solar's Chapter 7 liquidation erased workmanship warranties overnight. ([source](https://www.sunnova.com/))

### `BIZ-224` — out_of_network_idr_arbitrage (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER underwrite hospital-based physician staffing leverage on out-of-network emergency or ancillary balance-billing spreads.
- **WHEN:** Operating or acquiring emergency, anesthesiology, or radiology staffing groups in the U.S. commercial payer market.
- **WHY:** Federal No Surprises Act protections shift out-of-network payment disputes into Independent Dispute Resolution (IDR) while banning patient balance billing, allowing commercial insurers to slash out-of-network arbitrage rates simultaneously as debt service and clinician labor costs stay fixed.
- **PROOF:** KKR-backed Envision Healthcare (~$10B 2018 buyout) buckled under ~$7.7B in debt and filed Chapter 11 in May 2023 after No Surprises Act implementation, UnitedHealthcare payer disputes, and staffing inflation wiped out KKR's multi-billion-dollar equity. ([source](https://www.healthcaredive.com/news/envision-chapter-11-bankruptcy/650277/))

### `BIZ-225` — sale_leaseback_dividend_stripping (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER extract cash from an LBO operating company via a real-estate sale-leaseback to fund sponsor dividends while converting owned hard assets into long-term non-cancelable lease liabilities.
- **WHEN:** When a private equity sponsor owns asset-heavy operators (hospitals or retail chains) and monetizes owned real estate through a REIT sale-leaseback to accelerate fund distributions.
- **WHY:** Selling owned real estate replaces flexible asset ownership with rigid, senior master-lease rent obligations that cannot be deferred in a downturn; stripping sale proceeds as sponsor dividends drains liquidity buffers, starves vendors and operations, and traps the estate in un-reorganizable lease debt.
- **PROOF:** Private Equity Stakeholder Project (July 2024): after Cerberus's 5-year Massachusetts monitoring period expired in 2016, Steward Health Care sold hospital real estate to Medical Properties Trust for $1.2B to fund a $484M Cerberus dividend; Steward filed Chapter 11 on May 6, 2024 with >$9B in liabilities ($6.6B long-term MPT lease liabilities), $144.8M deferred rent, and $12.5M unpaid rent. ([source](https://pestakeholder.org/wp-content/uploads/2024/07/PESP_report_Steward-Bankruptcy_2024.pdf))

### `BIZ-226` — regulatory_pricing_lbo_collapse (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT underwrite a 7x+ EBITDA leveraged buyout on a business model whose pricing power depends on statutory billing loopholes or unilateral out-of-network reimbursement threats.
- **WHEN:** When acquiring regulated healthcare or specialty service providers with high floating-rate LBO debt justified by 'light maintenance CapEx' and high free cash flow conversion.
- **WHY:** Statutory bans on aggressive billing mechanisms (like balance billing) instantly eliminate pricing leverage and embolden payors to escalate claim denials; because the operator has minimal discretionary CapEx to cut and rigid/rising physician labor costs, EBITDA drops straight into a debt-service wall.
- **PROOF:** KKR's 2018 $10B LBO of Envision Healthcare ($6.5B debt, $3.5B equity, 7.5x EBITDA) ended in May 2023 Chapter 11 wiping out KKR's equity after COVID erased $415M EBITDA, doctor compensation rose ~$330M/yr, the No Surprises Act banned balance billing in Jan 2022, and UnitedHealthcare claim denials jumped from 18% to 48% (~$250M/yr hit). ([source](https://restructuringnewsletter.com/p/envision-disaster-deep-dive))

### `BIZ-228` — microfinance_jlg_overindebtedness (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER scale uncollateralized Joint Liability Group (JLG) microfinance without centralized real-time credit bureaus tracking cross-lender household debt
- **WHEN:** Expanding commercial for-profit microfinance portfolios with volume-incentivized field officers in competitive, overlapping lending territories
- **WHY:** Without cross-lender credit visibility, borrowers take new JLG loans from rival MFIs to pay prior installments and smooth household consumption. Once debt service outstrips cash flow, social joint liability collapses from peer support into synchronized group insolvency, provoking coercive officer collections, political intervention, and statutory collection bans that destroy portfolio recoverability overnight.
- **PROOF:** Following SKS Microfinance's July 2010 IPO, overlapping JLG lending without shared credit bureaus triggered mass over-indebtedness and the Oct 2010 Andhra Pradesh Ordinance restricting weekly collections, crashing MFI recovery rates from ~99% to near zero. ([source](https://www.cgdev.org/blog/backgrounder-indias-microfinance-crisis))

### `BIZ-229` — mcn_commingled_creator_payouts (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER allow a Multi-Channel Network or media intermediary to collect platform AdSense payouts into commingled corporate operating accounts instead of segregated trust accounts.
- **WHEN:** Contracting with an MCN, talent network, or ad-sales intermediary that receives AdSense or programmatic revenue prior to paying creators.
- **WHY:** Under secured-lending law, revenue collected into a borrower's commingled operating account becomes corporate property subject to senior lender liens; upon default or insolvency, banks sweep creator earnings to satisfy corporate debt, leaving talent as unsecured creditors.
- **PROOF:** When MCN Defy Media abruptly collapsed in November 2018, its senior lender Ally Bank froze and seized company accounts containing ~$1.7 million in unpaid YouTube AdSense earnings belonging to roughly 50 independent creators (Tubefilter). ([source](https://www.tubefilter.com/2019/02/15/matthew-patrick-defy-media-creators-adsense-ally-bank/))

### `BIZ-230` — niche_crate_sku_working_capital_trap (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER fragment a themed subscription-box catalog into dozens of small-batch niche crate lines with separate licensed inventory commitments
- **WHEN:** Scaling mystery or licensed curated boxes across fragmented sub-segments with upfront minimum order quantities
- **WHY:** Each niche crate requires distinct minimum-order custom manufacturing and kitting runs; when any sub-line misses subscriber forecasts, illiquid dead stock traps working capital and triggers supplier credit freezes across the entire company.
- **PROOF:** After topping the 2016 Inc. 5000, Loot Crate launched excessive specialized niche crate lines, inflating custom-licensed SKU commitments and warehouse overhead; slowing growth left unsold stock and >$30M in trade debt, triggering loan defaults, layoffs, and its Aug 2019 Chapter 11 filing. ([source](https://www.gamesindustry.biz/loot-crate-files-for-bankruptcy-lays-off-over-50))

### `BIZ-231` — gym_bankruptcy_lease_deferred_revenue (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT treat upfront annual gym dues or deferred membership fees as unrestricted growth capital when carrying 10-to-15-year fixed commercial leases.
- **WHEN:** Operating corporate-owned multi-location fitness chains financed with leveraged-buyout debt and long-term fixed real estate leases.
- **WHY:** When doors close or cash stalls, upfront cash booked as deferred revenue is already spent, leaving the balance sheet unable to absorb member freeze/refund demands while rigid multi-year leases keep accruing rent—forcing Section 365 lease rejections and lender takeovers.
- **PROOF:** In its 2020 Chapter 11 restructuring, 24 Hour Fitness permanently closed over 100 clubs, rejected leases with capped landlord damages, and eliminated ~$1.2B of funded debt after lockdowns halted cash inflows against LBO debt and rigid leases. ([source](https://www.healthclubmanagement.co.uk/health-club-management-news/24-Hour-Fitness-to-exit-bankruptcy-after-confirming-reorganisation-plan-dumps-1.2bn-dollar-debt/346884))

### `BIZ-232` — corporate_vs_franchise_lease_exposure (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT hold primary long-term urban gym leases on the parent corporate balance sheet once unit economics are proven enough to franchise.
- **WHEN:** Scaling multi-unit gym brands across high-rent metropolitan markets exposed to local membership density drops or mandated closures.
- **WHY:** Corporate-owned gym operators absorb 100% of fixed urban rent and deferred rent accrual during revenue shocks, whereas pure-play franchisors isolate store-level lease liabilities inside individual franchisee entities, insulating the parent from chain-wide insolvency.
- **PROOF:** Gold's Gym's 2020 Chapter 11 bankruptcy permanently closed ~30 corporate-owned gyms to shed lease burdens while independently owned franchisee locations operated outside the corporate bankruptcy estate. ([source](https://www.financierworldwide.com/fw-news/2020/5/7/golds-gym-files-for-chapter-11-bankruptcy))

### `BIZ-233` — mvno_take_or_pay_commitments (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT sign multi-year MNO wholesale agreements with fixed take-or-pay minimum purchase commitments without pro-rata step-downs upon subscriber divestiture or migration.
- **WHEN:** Negotiating host-network wholesale contracts for an MVNO anticipating M&A carve-outs, multi-carrier migration, or subscriber churn.
- **WHY:** Take-or-pay commitments decouple wholesale COGS from active subscriber volume; after divesting or migrating a core cohort, the stranded residual tail cannot generate enough traffic to meet the floor, forcing cash shortfall penalties until contract expiration with zero pricing leverage.
- **PROOF:** Tucows Inc. disclosed in its SEC Form 10-K that after selling most of its Ting Mobile subscriber base to DISH in August 2020, its retained subscriber subset on a legacy third-party MNO contract failed to clear take-or-pay minimums, accruing recurring underutilization penalties. ([source](https://www.sec.gov/Archives/edgar/data/909494/000143774924010358/tcx20231231_10k.htm))

### `BIZ-234` — ftth_take_rate_irr_collapse (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER underwrite debt-financed FTTH overbuilds on raw "homes passed" targets requiring >35% mature penetration in competitive multi-operator footprints.
- **WHEN:** Financing last-mile fiber-to-the-home (FTTH) networks with commercial debt priced around 30-40%+ mature take-rate assumptions.
- **WHY:** Upfront build CapEx stays fixed per home passed regardless of adoption; when take-up stalls at 13-18% instead of 35-40%, fixed interest and amortization per active subscriber roughly double, breaching debt covenants and forcing lender takeovers or haircuts.
- **PROOF:** KPMG and UK fiber market analyses show debt-fueled UK altnets averaged 13-18% take-up versus 35-40% for incumbent Openreach, pushing G.Network (>£300M debt) into distressed restructuring and triggering lender takeovers at Gigaclear and Toob. ([source](https://assets.kpmg.com/content/dam/kpmgsites/uk/pdf/2025/06/home-stretch-for-uk-fibre.pdf.coredownload.inline.pdf))

### `BIZ-235` — spectrum_debt_fcc_buildout_cliff (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER pledge wireless spectrum licenses as secured debt collateral without multi-year liquidity buffers sized to satisfy mandatory FCC buildout deadlines.
- **WHEN:** Financing spectrum auction acquisitions and greenfield 5G or direct-to-device wireless buildouts via leveraged debt facilities.
- **WHY:** FCC spectrum licenses carry enforceable population-coverage milestones; if liquidity runs short or extension waivers are challenged, license revocation risk evaporates bondholder collateral, forcing distressed debt exchanges, Chapter 11 filings, and fire-sale spectrum divestitures.
- **PROOF:** EchoStar (DISH) faced suffocating spectrum debt maturities alongside FCC scrutiny over AWS-4 and 2 GHz buildout extensions, pushing DISH entities toward Chapter 11 restructuring paths and forced multi-billion-dollar 3.45 GHz and 600 MHz spectrum sales to AT&T and SpaceX. ([source](https://www.fierce-network.com/wireless/fcc-ends-investigation-echostars-5g-build-spectrum-use))

### `BIZ-236` — brokerage_gross_revenue_leverage_trap (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER size venture debt, fixed opex, or credit-line covenants against gross freight billings rather than 13%–15% net revenue contribution dollars.
- **WHEN:** Financing a freight brokerage with fixed-interest venture debt or gross-revenue-scaled software/ops overhead during a rate boom.
- **WHY:** Roughly 85%–87% of a broker's top-line billing is pure carrier pass-through, leaving only ~13%–15% net revenue margin; when freight rates fall 30%+ and margins compress simultaneously, net contribution dollars collapse nonlinearly while fixed debt service and tech payroll remain rigid.
- **PROOF:** Convoy raised $100M in Hercules Capital venture debt and a $150M J.P. Morgan credit line in April 2022 at a $3.8B valuation before collapsing in October 2023; Surge Transportation hit ~$200M in 2022 gross revenue yet filed Chapter 11 (Case No. 3:23-bk-01712) in July 2023. ([source](https://www.forbes.com/sites/alanohnsman/2022/04/21/digital-freight-service-convoy-hauls-in-260-million-to-build-out-trucking-platform/))

### `BIZ-237` — factoring_ineligibility_freeze (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER rely on a single dominant carrier factoring network without pre-negotiated credit-risk triggers and diversified quick-pay liquidity.
- **WHEN:** Brokering freight with small-to-midsize motor carriers who depend on third-party factoring companies for working capital.
- **WHY:** Factoring firms act as real-time credit gatekeepers; the moment one major factor designates a broker's invoices ineligible due to rising DSO or financial distress, owner-operators immediately refuse tenders unless paid upfront, triggering an overnight capacity freeze and insolvency spiral.
- **PROOF:** In Surge Transportation's July 2023 Chapter 11 (Case No. 3:23-bk-01712, ~$12M owed to ~5,000 carriers), RTS Financial marked Surge receivables ineligible for factoring, immediately crippling load fulfillment until Triumph funded a court-approved segregated 3-day Quick Pay facility. ([source](https://www.americanlegal.com/request-document/ce724bfe02da8e2de4bf146edcfa7d8f))

### `BIZ-240` — net_capital_withdrawal_lockup (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER assume trading profits or excess cash inside a U.S. broker-dealer subsidiary can be freely swept upstream to fund parent debt or sister prop desks.
- **WHEN:** Structuring holding-company liquidity, partner distributions, or intercompany loans around a U.S. registered broker-dealer market maker.
- **WHY:** SEC Rule 15c3-1(e) bars equity withdrawals that push net capital below 120% of minimum dollar requirements or raise aggregate indebtedness above 10-to-1 (1,000%), and FINRA Rule 4110(c) freezes distributions over 10% of excess net capital in any 35-day window without prior approval, trapping liquidity during market stress.
- **PROOF:** SEC Rule 15c3-1(e) (120% minimum dollar threshold and 10-to-1 aggregate indebtedness cap) and FINRA Rule 4110(c) requiring prior written approval when rolling 35-day distributions exceed 10% of excess net capital, as disclosed in Virtu Financial's Form 10-K subsidiary dividend restrictions. ([source](https://www.finra.org/rules-guidance/rulebooks/finra-rules/4110))

### `BIZ-244` — section_1110_return_conditions (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER waive or leave ambiguous post-petition return-condition covenants during a 60-day 11 U.S.C. § 1110 or § 1168 election
- **WHEN:** Negotiating 11 U.S.C. § 1110 (aircraft) or § 1168 (railcar) stipulations and redelivery protocols in carrier Chapter 11 restructurings
- **WHY:** Engine overhauls and heavy checks routinely cost millions per asset; sloppy § 1110 stipulation drafting downgrades unpaid return-condition damages from 100-cent administrative priority into pennies-on-the-dollar general unsecured claims.
- **PROOF:** In re TWA & 11 U.S.C. §§ 1110/1168 jurisprudence: breaching mandated aircraft or railcar return conditions after a debtor elects § 1110 performance elevates repair/maintenance shortfalls to first-priority administrative expense claims rather than unsecured rejection claims. ([source](https://www.chapman.com/media/publication/1011_Chapman_Bankruptcy_and_Aircraft_Finance_0420.pdf))

### `BIZ-248` — wafer_supply_deposit_subordination (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER post multi-hundred-million-dollar unsecured refundable wafer capacity deposits with a capital-intensive foundry without perfected collateral or escrow protections
- **WHEN:** Structuring long-term wafer supply agreements (LTAs) with cash prepayments or capacity-reservation deposits to foundries
- **WHY:** An unsecured "refundable" customer deposit ranks behind secured lenders in a foundry Chapter 11 filing triggered by fab ramp overruns or market gluts. When the foundry restructures, the buyer loses both immediate liquidity and priority recovery, taking a forced equity/note haircut.
- **PROOF:** Renesas Electronics provided a $2.0B (amended to $2.062B) unsecured refundable deposit to Wolfspeed under a 10-year SiC wafer supply agreement; in Wolfspeed's prepackaged Chapter 11 restructuring, Renesas had to convert the $2.062B deposit into $204M convertible notes, ~38.7% common stock, and 5% warrants, recording a ~$1.6B–$1.7B (¥235B–¥250B) loss. ([source](https://www.renesas.com/en/about/newsroom/renesas-announces-expected-loss-resulting-signing-restructuring-support-agreement-wolfspeed))

### `BIZ-249` — cmbs_bankruptcy_carveouts (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER assume a defensive Chapter 11 filing stays foreclosure without personal fallout or that courts will void "springing recourse" voluntary-bankruptcy carve-outs as unenforceable ipso facto penalties against public policy.
- **WHEN:** Executing a non-recourse mortgage or mezzanine bad-boy guaranty or considering a borrower Chapter 11 filing to halt a foreclosure sale.
- **WHY:** Courts uniformly enforce voluntary-bankruptcy carve-outs because they do not legally prohibit filing—they merely shift economic liability to the guarantor—trapping sponsors between corporate fiduciary duties to insolvent entities and nine-figure personal judgments.
- **PROOF:** Following Extended Stay Inc.'s 2009 Chapter 11 filing on its $8 billion LBO debt, New York courts in Bank of America, N.A. v. Lightstone Holdings, LLC enforced the springing-recourse bankruptcy carve-out guaranty, resulting in a $100 million judgment against David Lichtenstein and Lightstone Holdings. ([source](https://www.cliffordchance.com/content/dam/cliffordchance/PDF/Bad_Boy_Guaranties_-_Does_the_Punishment_Fit_the_Crime.pdf))

### `BIZ-253` — ring_fenced_utility_holdco_default (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER underwrite HoldCo debt above a licensed utility assuming upstream OpCo dividends remain available during financial or operational stress.
- **WHEN:** Lending to holding companies layered above ring-fenced water, power, or gas distribution licensees subject to regulatory lock-up covenants.
- **WHY:** Utility licenses impose cash lock-up triggers tied to credit ratings, gearing, and operational metrics that legally sever upstream dividends to HoldCo. Without OpCo cash distributions, HoldCo debt faces immediate payment default even before OpCo enters administration.
- **PROOF:** After Thames Water (>£15B debt) was placed into Ofwat's regulatory cash lock-up blocking upstream distributions, ultimate parent Kemble Water Finance defaulted on its debt when shareholders pulled a promised £500M equity injection. ([source](https://www.theguardian.com/business/2024/apr/05/thames-water-parent-tells-creditors-it-has-defaulted-on-debt))

### `BIZ-254` — ppp_spv_counterparty_contagion (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT let one conglomerate serve simultaneously as PFI equity sponsor, builder, and FM operator without ring-fenced retentions and rapid replacement liquidity.
- **WHEN:** Structuring availability-payment PPP/PFI hospital, school, or road SPVs dependent on continuous hard-FM service delivery to avoid payment deductions.
- **WHY:** Compulsory liquidation of an integrated FM contractor triggers cross-default cure periods on SPV debt even when the physical asset is healthy. Without escrowed retentions and pre-vetted standby operators, service outages compound deductions and invite authority termination.
- **PROOF:** Carillion's overnight Jan 2018 compulsory liquidation triggered Event-of-Default and cure clocks across UK PFI SPVs where Carillion held equity, construction, and FM roles, stranding un-ringfenced supply-chain retentions and forcing emergency FM replacements by Serco and Kier. ([source](https://www.nao.org.uk/wp-content/uploads/2018/06/Investigation-into-the-governments-handling-of-the-collapse-of-Carillion.pdf))

### `BIZ-255` — partner_capital_clawbacks (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT rely on partner capital accounts or pre-insolvency profit distributions as unencumbered personal liquidity when a leveraged law partnership faces partner flight.
- **WHEN:** Evaluating law-firm partnership debt guarantees, partner capital buy-ins, and late-stage distributions
- **WHY:** Because partnerships lack limited-liability equity buffers and rely on retained partner capital, debt defaults erase capital accounts completely and turn pre-bankruptcy draws taken during insolvency into fraudulent-transfer clawbacks against individual partners.
- **PROOF:** In major law-firm bankruptcies such as Dewey & LeBoeuf (2012) and Heller Ehrman (2008), partner capital accounts were wiped out while bankruptcy estates pursued clawback lawsuits against partners for capital withdrawals and profit distributions made while the firms were already insolvent. ([source](https://blog.lawbiz.com/2008/10/management/heller-ehrman-business-as-usual-or-a-disaster-waiting-to-happen/))

### `BIZ-257` — bankruptcy_stay_duration_trap (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER model mass-tort settlement timelines without pricing in Chapter 11 § 362 automatic stays and § 105(a) non-debtor injunction freezes from Texas Two-Step filings.
- **WHEN:** Underwriting duration, borrowing cost, or trial leverage in corporate mass-tort dockets
- **WHY:** Even when appellate courts eventually dismiss solvent-parent subsidiary bankruptcies for lacking immediate financial distress, the § 362 stay and § 105(a) litigation freeze trials and settlement cashflows for years, compounding interest on law-firm credit lines and eroding funder IRR.
- **PROOF:** Johnson & Johnson (LTL Management) and 3M (Aearo Technologies) placed tort liabilities into parent-funded subsidiaries and sought Chapter 11 § 362 automatic stays and § 105(a) non-debtor stays, halting active MDL litigation for years while appellate courts litigated good-faith and immediate-financial-distress dismissals. ([source](https://www.legal500.com/intelligence/united-states/insolvency-bankruptcy-re-structuring/opinion-alert-third-circuit-dismisses-ltl-mass-tort-bankruptcy-holding-good-faith-requires-immediate-financial-distress))

### `BIZ-259` — third_party_preneed_insolvency (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER treat third-party preneed insurers or state association master trusts as zero-recourse off-balance-sheet protection without auditing policy-loan and asset-duration controls.
- **WHEN:** Funding preneed funeral contracts via state master trusts or third-party preneed insurance carriers.
- **WHY:** When a third-party master trust or preneed insurer suffers fraud or investment collapse—as in NPS's multi-state policy-loan stripping—state guaranty caps and contractual obligations leave funeral homes and state associations exposed to fulfilling decades-old guaranteed contracts at massive out-of-pocket losses.
- **PROOF:** U.S. DOJ Eastern District of Missouri prosecution of National Prearranged Services (NPS) executives (multi-state preneed fraud looting trusts and stripping life-insurance policy values via unauthorized policy loans) and IFDA Master Trust shortfall litigation. ([source](https://www.justice.gov/usao-edmo/pr/former-president-national-prearranged-services-inc-and-ceo-lincoln-memorial-life))

### `BIZ-260` — subtitle_d_financial_assurance_cliff (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER rely on the 40 CFR § 258.74 corporate financial test for landfill self-bonding without dedicated revolver LOC capacity to survive a credit downgrade.
- **WHEN:** Structuring debt covenants and environmental financial assurance for landfill operators.
- **WHY:** Failing the RCRA Subtitle D corporate financial test (triggered by dropping below BBB/Baa3 investment-grade ratings or net-worth thresholds) forces immediate replacement of self-assurance with third-party surety bonds or cash-backed LOCs, consuming bank revolver capacity and triggering surety collateral calls right as credit tightens.
- **PROOF:** 40 CFR § 258.74 (eCFR Subpart G corporate financial test requiring investment-grade BBB/Baa bond ratings), Republic Services 2015 Form 10-K (citing BBB+/Baa3/BBB ratings for financial access), and WM 2025 Form 10-K (Note 10: letters of credit backed by $3.5B revolving credit facility). ([source](https://www.ecfr.gov/current/title-40/chapter-I/subchapter-I/part-258/subpart-G/section-258.74))

### `BIZ-261` — landfill_leachate_potw_rejection (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER underwrite landfill operating margins on historical municipal POTW sewer leachate agreements without pricing on-site PFAS pretreatment or hauling contingencies.
- **WHEN:** Forecasting landfill operating costs, leachate disposal contracts, and site capex budgets.
- **WHY:** Municipal wastewater plants (POTWs) cannot destroy PFAS and increasingly reject landfill leachate or impose surcharges as water limits tighten, forcing landfills to fund costly on-site PFAS concentration/destruction systems or long-haul industrial disposal.
- **PROOF:** Waste Management 2025 Form 10-K (Item 1A: warns state patchwork of PFAS water limits and EPA 'evaluating landfill discharges of PFAS in leachate' will drive compliance expense) and EPA CERCLA PFAS Enforcement Policy (identifying POTWs and biosolids as PFAS pass-through vectors). ([source](https://www.sec.gov/Archives/edgar/data/823768/000110465926012049/wm-20251231x10k.htm))

### `BIZ-262` — title_iv_cash_monitoring_liquidity (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT operate a Title IV-dependent institution on a thin working-capital buffer assuming federal student aid drawdowns will continue on a 24-to-72-hour advance-payment cycle.
- **WHEN:** When managing treasury, credit facilities, or regulatory contingencies for a tuition-dependent private or proprietary college.
- **WHY:** The Department of Education can shift a school from Advance Payment to Heightened Cash Monitoring (HCM1 with waiting periods or HCM2 reimbursement-only), forcing the school to disburse institutional cash for student tuition and stipends weeks before receiving federal reimbursement. Even a 21-day drawdown freeze immediately turns negative-working-capital tuition billing into an unbridgeable payroll and vendor liquidity crisis.
- **PROOF:** Corinthian Colleges (June 2014) was placed on Heightened Cash Monitoring (HCM1) with an unprecedented 21-day waiting period on Title IV drawdowns (normally 24-72 hours), triggering immediate insolvency, forced campus divestitures, and 2015 bankruptcy. ([source](https://www.sec.gov/Archives/edgar/data/1066134/000110465914046978/a14-15736_18k.htm))

### `BIZ-263` — composite_score_surety_cliff (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER assume a low Department of Education Financial Responsibility Composite Score (<1.5) merely results in a compliance warning rather than an immediate collateral call.
- **WHEN:** When structuring capital reserves, credit lines, or debt covenants at any Title IV-participating college or university.
- **WHY:** Under 34 CFR §§ 668.171 and 668.175, a composite score below 1.0 (or regulatory triggering events) forces the school into provisional certification and requires posting an irrevocable Letter of Credit (LOC) starting at 10% of annual Title IV volume and escalating to 40%+. Posting a 10%-40% LOC consumes bank credit capacity dollar-for-dollar, breaches senior lender covenants, and drains cash precisely when margins are weakest.
- **PROOF:** ITT Educational Services (Aug 2016) saw ED hike its irrevocable Letter of Credit from $94.4M to $247.3M (40% of its 2015 Title IV aid volume) alongside a ban on new Title IV enrollments, causing ITT Tech to shut down within weeks. ([source](https://www.11alive.com/article/news/local/itt-tech-sanctions-could-put-it-out-of-business/85-309721760))

### `BIZ-264` — borrower_defense_trigger_spiral (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT model Borrower Defense to Repayment (BDR) liabilities as slow, multi-year litigation reserves that stay off your current-year liquidity statement.
- **WHEN:** When assessing contingent legal liabilities, M&A diligence, or Title IV recertification risk at a proprietary or tuition-driven institution.
- **WHY:** Under 34 CFR § 668.171, the moment the Department of Education initiates a Borrower Defense recoupment action to recover discharged student loans from an institution, that pending proceeding operates as a mandatory financial responsibility triggering event. Before any final adjudication, the school can be forced into provisional certification and ordered to post a Letter of Credit (>=10% of Title IV volume), creating an immediate cash squeeze.
- **PROOF:** 34 CFR § 668.171 financial responsibility triggering events, under which an initiated ED Borrower Defense recoupment action independently mandates posting financial protection (>=10% Title IV Letter of Credit) and provisional certification. ([source](https://www.duanemorris.com/alerts/department_education_issues_guidance_recent_borrower_defense_repayment_actions_1123.html))

### `BIZ-266` — uk_administration_rot_moratorium (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER assume a contractual Retention of Title (ROT) clause allows immediate repossession of unpaid luxury inventory when a UK e-tailer enters administration.
- **WHEN:** When supplying luxury brands or consignment-like seasonal stock on credit to UK multi-brand platforms and department stores.
- **WHY:** Upon UK insolvency administration, a statutory moratorium immediately freezes all creditor self-help remedies, blocking suppliers from entering warehouses or reclaiming ROT-covered goods without the administrator's consent or a court order while inventory sits frozen and depreciates.
- **PROOF:** When Matchesfashion entered UK administration under Teneo in early 2024 following Frasers Group's acquisition, designers with Retention of Title (ROT) clauses were barred by the statutory administration moratorium from immediately reclaiming trapped warehouse inventory. ([source](https://www.rwkgoodman.com/info-hub/what-is-retention-of-title-clause-and-what-does-it-mean-for-retailers/))

### `BIZ-267` — rsn_carriage_concentration (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER underwrite Regional Sports Network (RSN) leverage against fixed multi-year team rights guarantees when MVPD carriage lacks inflation-indexed floors or concentrates over half of affiliate revenue in top-three distributors.
- **WHEN:** Modeling RSN debt capacity, team broadcast rights guarantees, or MVPD carriage renewal forecasts
- **WHY:** MVPD affiliation agreements tie affiliate cash flow to expanded-basic minimum penetration thresholds while team rights fees escalate rigidly, so dropping below penetration floors or losing a top-three distributor triggers simultaneous tier demotion and EBITDA collapse against unyielding fixed obligations.
- **PROOF:** Diamond Sports Group (Sinclair's $10.6B 2019 acquisition of Fox RSNs) relied on Comcast, Charter, and DirecTV for ~81% of affiliate revenue; cord-cutting eroded subscriber penetration while team rights stayed fixed, driving nearly $9B debt into March 2023 S.D. Tex. Chapter 11 and a $495M Sinclair settlement of a $1.5B lawsuit. ([source](https://www.paulweiss.com/insights/client-news/diamond-sports-group-obtains-court-approval-of-chapter-11-plan))

### `BIZ-272` — oem_repurchase_risk (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT treat OEM repurchase or guaranteed-depreciation "program car" agreements as risk-free residual hedges without pricing OEM bankruptcy contract-rejection risk.
- **WHEN:** When relying on manufacturer buyback programs to cap residual depreciation and boost ABS advance rates in a rental fleet.
- **WHY:** Program cars shift residual exposure onto the OEM only so long as the OEM remains solvent. In an automaker Chapter 11, rejection or impairment of executory repurchase commitments instantaneously converts protected program inventory into unhedged risk cars during a synchronized industry downturn.
- **PROOF:** FDIC / rental ABS structural analysis of the 2008–2009 GM and Chrysler Chapter 11 bankruptcies: automaker insolvencies jeopardized OEM repurchase contracts, exposing rental fleets and ABS pools to sudden reclassification of "program cars" into unhedged "risk cars" at distressed auction values. ([source](https://www.fdic.gov/system/files/2024-06/11c228ad74.pdf))

### `BIZ-274` — fleet_collateral_recovery (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER underwrite senior secured credit facilities to micro-mobility operators assuming physical scooters retain meaningful liquidation value outside the live software network.
- **WHEN:** When structuring venture debt, asset-backed lines, or Chapter 11 DIP/credit-bid facilities for connected micro-mobility fleets.
- **WHY:** Custom fleet scooters with proprietary IoT telematics, geofencing firmware, and non-consumer chargers have near-zero secondary resale value as standalone hardware; lenders are forced to credit-bid the entire operating platform or suffer near-total collateral write-offs.
- **PROOF:** After NYSE delisting and years of cash burn, Bird Global filed Chapter 11 in Dec 2023; senior lender MidCap Financial (Apollo affiliate) and a creditor group had to acquire substantially all operating assets out of bankruptcy for ~$145M (reorganized as Third Lane Mobility) rather than liquidating hardware. ([source](https://multiples.vc/private-comps/bird-us))

### `BIZ-277` — senior_housing_master_leases (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER bundle heterogeneous senior living or skilled nursing properties into a single indivisible cross-defaulted NNN master lease without property-level release rights
- **WHEN:** Structuring sale-leaseback financing or multi-facility REIT master leases for assisted living and skilled nursing portfolios
- **WHY:** Under indivisible cross-defaulted triple-net master leases, operators cannot selectively shed underwater buildings in distress; unprofitable sites siphon cash from healthy properties or sister home-health divisions until the entire enterprise breaches coverage covenants and enters Chapter 11.
- **PROOF:** HCR ManorCare's 289-facility NNN master lease ($39.5M/month minimum rent) amassed $445M-$446M in unpaid rent arrears and $7.1B total debt before its March 2018 Chapter 11 wiped out equity and forced landlord Quality Care Properties (QCP) to abandon REIT status to take ownership. ([source](https://www.privateequityinternational.com/hcr-manorcare-files-for-bankruptcy-with-7-1-billion-in-debt-reuters/))

### `BIZ-282` — cloud_tethered_asset_transfer (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER couple vehicle operability and OTA updates to monolithic vendor cloud infrastructure without pre-built tenant data export and standalone cloud-transfer capability.
- **WHEN:** When designing connected vehicles or commercial hardware fleets whose residual resale or liquidation value depends on continued telematics and OTA patching.
- **WHY:** If vehicle telemetry and OTA control planes cannot be migrated off the OEM's cloud during insolvency, bulk fleet buyers face acquiring stranded hardware and can halt closing, forcing emergency IP licensing and multi-year cloud escrow deals.
- **PROOF:** On October 8, 2024, Fisker told $46.25M fleet buyer American Lease (~3,300 Ocean SUVs) it could not transfer required vehicle data to a non-Fisker server, threatening to derail Chapter 11 confirmation until a last-minute settlement granted American Lease a non-exclusive IP license and 5-year Fisker cloud funding starting January 1, 2025 (Davis Polk, Oct 21, 2024; TechCrunch). ([source](https://www.davispolk.com/experience/fisker-confirms-and-consummates-chapter-11-plan))

### `BIZ-284` — indenture_automatic_acceleration (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER initiate subsidiary or parent Chapter 11 filings without modeling automatic debt acceleration clauses across senior convertible note indentures.
- **WHEN:** When planning distressed corporate restructurings or subsidiary bankruptcy filings in capital structures carrying convertible senior notes.
- **WHY:** Filing a subsidiary Chapter 11 case under standard senior indentures constitutes an automatic Event of Default that accelerates 100% of future note principal and interest immediately, wiping out equity recovery.
- **PROOF:** Fisker Group Inc.'s June 17, 2024 Chapter 11 petition (Case No. 24-11390, D. Del.) triggered an Event of Default under its July 11, 2023 Senior Indenture for 2.50% Convertible Senior Notes due 2026, automatically accelerating all principal and interest and leaving equity holders with zero recovery (SEC Form 8-K Items 1.03 & 2.04, June 17, 2024). ([source](https://www.sec.gov/Archives/edgar/data/1720990/000119312524167032/d798771d8k.htm))

### `BIZ-286` — intragroup_outsourcing_governance (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER treat an intra-group IT subsidiary executing a core platform migration as an internal upgrade exempt from arm's-length outsourcing risk gates and independent dress-rehearsal audits
- **WHEN:** Migrating regulated banking or critical infrastructure platforms onto a parent-company or affiliate IT subsidiary's stack
- **WHY:** Corporate affiliation induces blind executive deference to parent-group assurances, bypassing independent volume-simulation sign-off, contractual SLAs, and viable rollback engineering.
- **PROOF:** In Dec 2022 FCA/PRA Final Notices fining TSB £48.65M (on top of £330M+ direct costs and £32.7M redress), UK regulators ruled TSB improperly treated Banco Sabadell's SABIS Spain as an internal upgrade rather than critical outsourcing, glossing over unresolved dress-rehearsal flaws before locking out 5.2M customers on April 20–22, 2018. ([source](https://www.geldards.com/insights/tsb-fined-48-65m-by-the-fca-and-pra-for-operational-resilience-failings/))

### `BIZ-288` — renegotiation_liability_waiver_trap (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER sign contractor liability waivers during distressed mid-project ERP renegotiations just to keep the vendor at the table before verifying independent defect-remediation viability
- **WHEN:** Renegotiating troubled enterprise integration contracts when a prime vendor threatens walk-away over shifting requirements
- **WHY:** Waiving prior breach/liability claims out of sunk-cost desperation eliminates financial accountability precisely when complex domain rules (e.g., healthcare shift awards) remain unverified, leaving the client bearing 100% of post-launch stabilization costs.
- **PROOF:** Queensland Health's March 14, 2010 SAP/Workbrain payroll rollout (IBM) failed across complex health awards, mispaying ~78,000 workers, forcing 1,000+ manual clerks, and costing A$1.2B–A$1.25B; the 2013 Chesterman Commission of Inquiry exposed how a mid-project liability waiver signed during renegotiations crippled the state's legal recovery against IBM. ([source](https://www.govtechreview.com.au/content/gov-tech/article/back-in-court-mdash-ibm-vs-qld-government-961723659))

### `BIZ-289` — depositor_run_dynamics (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER model bank deposit stickiness using historical retail-branch run curves when over half the deposit base is uninsured, industry-concentrated, and digitally connected.
- **WHEN:** Sizing liquidity buffers, deposit-runoff assumptions, and contingency funding plans for banks or fintechs serving tightly networked institutional or startup treasuries.
- **WHY:** Common VC investors and social networks synchronize withdrawal decisions across thousands of corporate accounts within hours, while mobile/API wires execute instant transfers—collapsing multi-week historical bank-run timelines into a single business day.
- **PROOF:** Federal Reserve SVB Review (April 28, 2023) & OIG MLR (Sept 2023): Over 94% of SVB's year-end 2022 deposits were uninsured and concentrated in VC-backed tech firms; on March 9, 2023, depositors initiated over $40B ($42B) in single-day withdrawals with $100B+ expected next day (~85% of deposit base), vs Wachovia's $10B over 8 days in 2008. ([source](https://oig.federalreserve.gov/reports/board-material-loss-review-silicon-valley-bank-sep2023.pdf))

### `BIZ-290` — liquidity_contingency_planning (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT count central-bank discount-window or wholesale repo lines in Contingency Funding Plans without live periodic borrowing drills and pre-positioned, operationally verified collateral.
- **WHEN:** Certifying bank contingency funding plans (CFPs) and emergency liquidity capacity before stress events occur.
- **WHY:** Unverified legal documentation, unpledged securities custodianship, and untested settlement rails take days to clear under panic conditions, rendering theoretical borrowing capacity completely inaccessible during an intraday digital run.
- **PROOF:** Federal Reserve SVB Review (April 28, 2023): SVBFG's July 2022 ILST shortfall plan relied on expanding repo capacity and central-bank facilities, yet SVB failed to test its discount-window borrowing capacity in 2022 and lacked completed collateral/operational arrangements when the March 9, 2023 run hit. ([source](https://www.federalreserve.gov/publications/files/svb-review-20230428.pdf))

### `BIZ-291` — liquidity_coverage_failure (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER treat statutory Liquidity Coverage Ratio (LCR) compliance as sufficient protection against confidence runs by wealthy depositors or early-redeemable term deposits.
- **WHEN:** Stress-testing bank liquidity buffers, term-deposit stickiness assumptions, and wealth-management funding concentration beyond Basel LCR baselines.
- **WHY:** Standard LCR weights underestimate how rapidly high-net-worth clients execute digital transfers and assume contractual term deposits remain locked until maturity, whereas banks under reputational stress honor early-breakage requests to avoid signaling insolvency.
- **PROOF:** FINMA Report "Lessons Learned from the CS Crisis" (Dec 19, 2023): LCR modeled CHF 91B of 30-day outflows, yet Credit Suisse suffered CHF 138B in Q4 2022 deposit withdrawals (on a ~CHF 370B base), including 51% of all term deposits withdrawn early and 81% of investment-bank deposits lost digitally. ([source](https://www.finma.ch/en/~/media/finma/dokumente/dokumentencenter/myfinma/finma-publikationen/cs-bericht/20231219-finma-bericht-cs.pdf))

### `BIZ-292` — central_bank_collateral_cliff (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER assume ordinary central-bank Emergency Liquidity Assistance (ELA) can bridge a full-scale G-SIB run without pre-staged collateral far exceeding LCR high-quality liquid assets.
- **WHEN:** Planning resolution liquidity, collateral encumbrance limits, and lender-of-last-resort access for large or globally systemically important banks.
- **WHY:** Once market counterparties cut repo lines and uninsured deposits flee, a bank exhausts central-bank-eligible unencumbered collateral long before deposit outflows stabilize, creating an insolvency-like funding cliff without extraordinary state backstops.
- **PROOF:** FINMA CS Lessons Learned Report (Dec 19, 2023): Standard SNB liquidity assistance required full eligible collateral at all times; as Credit Suisse's March 2023 withdrawals hit CHF 168B in total SNB support, eligible collateral exhausted, forcing emergency Swiss Federal Council ordinances for uncollateralized-preferential ELA+ and Public Liquidity Backstop (PLB) alongside UBS acquisition. ([source](https://www.finma.ch/en/~/media/finma/dokumente/dokumentencenter/myfinma/finma-publikationen/cs-bericht/20231219-finma-bericht-cs.pdf))

### `BIZ-295` — sale_leaseback_structuring (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER fund hospital or thin-margin operating acquisitions via triple-net sale-leasebacks with compounding minimum rent escalators.
- **WHEN:** When a private equity sponsor monetizes an operator's owned clinical or physical real estate through a REIT sale-leaseback to finance buyouts or expansion.
- **WHY:** Automatic rent escalators convert flexible asset ownership into non-negotiable fixed lease liabilities that ratchet upward regardless of reimbursement cuts or patient volume, starving clinical payroll and medical supplies until liquidity collapses and replacement operators refuse the sites.
- **PROOF:** Steward Health Care Ch. 11 (2024): Escalating MPT lease obligations forced Steward down to $21M cash vs. $27M accrued payroll by Sept 4, 2024, requiring a Sept 2024 global settlement forgiving ~$7.5B in lease obligations while interim operators still faced ~$160M/yr rent (~95% of Q4 2026 escalator minimums). ([source](https://www.healthcaredive.com/news/steward-mpt-deal-keep-hospitals-open-slashes-debt/726706/))

### `BIZ-296` — chapter_11_litigation_settlement (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT wait until accrued payroll exceeds cash on hand to litigate disguised-financing or fraudulent-transfer claims against an essential REIT landlord.
- **WHEN:** When an unsecured creditors' committee uncovers pre-petition clawback claims against a dominant landlord who holds sale-consent leverage over operating sites.
- **WHY:** Terminal illiquidity hands the landlord veto power over cash collateral and facility transfers; to prevent immediate site closures, the debtor and bankruptcy court are forced to release billion-dollar estate clawback claims in exchange for emergency payroll bridge cash.
- **PROOF:** Steward Health Care Ch. 11 (Sept 2024): Although the unsecured creditors' committee found evidence of >$1B in alleged fraudulent or preferential transfers to MPT, Steward had only $21M cash against $27M accrued payroll and had to waive all lawsuits against MPT to unlock $395M in Florida hospital sale proceeds and $9.1M in payroll funding. ([source](https://www.healthcaredive.com/news/steward-mpt-deal-keep-hospitals-open-slashes-debt/726706/))

### `BIZ-305` — chapter_22_repeat_filings (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT treat a rapid balance-sheet prepackaged Chapter 11 as a durable fix if post-exit liquidity leaves critical specialty vendors unpaid or fearful.
- **WHEN:** When a PE-leveraged specialty retailer exits an expedited prepackaged Chapter 11 with high SKU-complementarity dependencies.
- **WHY:** Even when >95% of stores are four-wall profitable, supplier production cutbacks starve key complementary SKUs (like thread for fabric), destroying basket conversion and driving a second "Chapter 22" liquidation within a year.
- **PROOF:** Joann (2024–2025): After its 2011 $1.6B Leonard Green LBO, Joann cut ~$505M debt in a 2024 prepack where 96% of 815 stores were profitable; frightened vendors (owed $7.5M to The Woobles, $5.2M to Singer/SVP) halted production, cutting in-stock >10% and forcing a Jan 15, 2025 Ch. 11 ($615M debt) and May 2025 full shutdown. ([source](https://www.pagetwentyone.com/post/why-did-joann-fail))

### `BIZ-306` — chapter_22_repeat_filings (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER base a Chapter 11 exit plan on non-binding assumptions that vendors will normalize trade terms or contingent liquidity tranches will clear in full.
- **WHEN:** When a distressed pharmacy or retail chain exits Chapter 11 with a shrunken footprint and fragile supplier confidence.
- **WHY:** If post-exit liquidity misses plan and vendors withhold promised credit easing, empty front-of-store shelves erase impulse margin while pharmacy customers defect on distress headlines, collapsing enterprise value within months.
- **PROOF:** Rite Aid (2023–2025): Exiting its Oct 2023 Ch. 11 in Sept 2024 with ~$2B less debt and ~$2.5B exit financing, Rite Aid secured only $66.75M of an expected $166M liquidity tranche while vendors failed to ease terms; CTO Marc Liebman cited an empty-shelf "vicious cycle" upon its May 2025 repeat Ch. 11 ("Chapter 22") across 1,277 stores. ([source](https://www.healthcaredive.com/news/rite-aid-files-bankruptcy-8-months-after-exiting-chapter-11-chapter-22/747207/))

### `BIZ-309` — rollout_validation (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT extrapolate enterprise ERP production readiness from live go-lives in low-volume peripheral subsidiaries while flagship high-volume markets remain unvalidated.
- **WHEN:** When multi-country ERP transformations claim milestone momentum from small regional deployments while deferring high-throughput core geographies.
- **WHY:** Low-volume subsidiaries create an illusion of "activity without proof" and sustain sunk-cost funding for years even though transaction intensity and latency limits make the customized architecture economically unviable at flagship scale.
- **PROOF:** Lidl SAP eLWIS (2011–2018): working rollouts in Austria, Northern Ireland, and the US plus a 2017 SAP customer award masked non-viability in core high-volume markets, preceding CEO Sven Seidel's 2017 exit and a ~€500M cancellation in July 2018. ([source](https://www.henricodolfing.ch/en/case-study-12-lidls-e500-million-sap-debacle/))

### `BIZ-310` — erp_customization_limits (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT exceed a supply-chain vendor's hard customization ceiling (10–15%) to force heterogeneous legacy SKU rules into a single global planning instance.
- **WHEN:** When consolidating dozens of regional order systems with tens of millions of SKU numbers and divergent business rules onto a single-instance SCM engine.
- **WHY:** Excess custom code bloats transaction latency past usable thresholds (over 1 minute per entry) and crashes planning runs under SKU cardinality, corrupting automated factory purchase orders into simultaneous excess stock and critical stockouts.
- **PROOF:** Nike i2 Technologies NSC Phase 1 (2000–2001): customizing i2 beyond its 10–15% limit across 27 legacy order systems caused 1-minute+ entry stalls and crashes, driving >$100M in lost Q3 sales, a 19.8%–20% Nike stock drop, and a 22.4% i2 stock drop. ([source](https://www.henricodolfing.ch/en/case-study-16-nikes-100-million-dollar-supply-chain-speed-bump/))

### `BIZ-314` — derivatives_collateral_triggers (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER write credit default swaps with credit-rating-linked collateral step-down triggers without holding liquid variation-margin reserves equal to stressed exposure
- **WHEN:** When an insurer guarantees OTC derivative Credit Support Annexes that waive initial margin and tie mark-to-market posting thresholds to an AA/Aa credit rating
- **WHY:** Non-zero thresholds allow unpaid mark-to-market losses to accumulate as hidden debt overhang until a downgrade collapses the threshold, converting gradual asset declines into an instant multi-billion-dollar cash margin call just as commercial paper and repo markets freeze
- **PROOF:** AIG Financial Products (Sept 15, 2008, Chicago Fed WP 2014-07): S&P (3 notches to A-), Moody's (A2), and Fitch (A) downgrades erased CSA thresholds (Goldman 4% threshold on $17.09B notional; Merrill 8% on $9.90B), triggering $8.6B in single-day collateral calls ($32B cumulative vs $19.5B posted) and an $85B Fed bailout ($182B total) ([source](https://www.chicagofed.org/~/media/publications/working-papers/2014/wp2014-07-pdf.pdf))

### `BIZ-316` — securities_lending_alm (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER invest callable one-day securities-lending cash collateral into illiquid RMBS or accept sub-100% borrower cash haircuts to raise emergency funding
- **WHEN:** When an insurer's securities-lending desk funds long-dated, illiquid mortgage assets with demand-callable borrower cash or accepts <100% cash collateral haircuts
- **WHY:** Simultaneous 1-day borrower recalls force fire-sales of illiquid RMBS that wipe out statutory life-insurer capital, while below-100% cash collateral (e.g., 90%) reclassifies loans as GAAP asset sales ($2.4B AIG 2008 sales loss) and state receiverships lack uniform QFC safe harbors
- **PROOF:** AIG Global Securities Lending (2007–2008, Chicago Fed WP 2014-07): Peak payables hit $88.4B (>15% of domestic life assets; 65% invested in MBS/ABS/CDOs vs 33% peer average); borrowers pulled $5.2B on Sept 15, 2008 alone ($24B Sept 12–30), generating $21B+ losses (54% of ML II RMBS written down) and requiring $13.3B bailout cash for life subsidiaries ([source](https://www.chicagofed.org/~/media/publications/working-papers/2014/wp2014-07-pdf.pdf))

### `BIZ-318` — residual_market_contagion (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT operate a residual-market catastrophe pool with thin ex-ante reserves and uncapped ex-post assessments tied to voluntary insurers' prior market share
- **WHEN:** When a state residual insurer expands policy caps ($3M residential / $20M commercial) while holding cash reserves below a single conflagration's retention layer
- **WHY:** One correlated wildfire event wipes out thin reserves and triggers massive ex-post cash calls on admitted carriers—draining private insurers' liquidity concurrently with their own disaster payouts and socializing concentrated WUI losses statewide
- **PROOF:** California FAIR Plan (Feb 11, 2025, CDI Order No. 2025-1, UC Berkeley Haas / Brookings 2026): Pre-2025 reserves of ~$377M against a $900M retention ($5.8B reinsurance tower; reinsurance spend up 42% from $299M to $425M) were exhausted by the Jan 2025 Eaton and Palisades fires, triggering a $1B member-insurer assessment under Cal. Ins. Code § 10094 ([source](https://haas.berkeley.edu/wp-content/uploads/Brookings__California_FAIR_Plan-11.pdf))

### `BIZ-320` — franchise_supply_chain_squeeze (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER structure franchisor profitability around mandatory corporate-distributor markups on franchisee core ingredients
- **WHEN:** Franchise agreements mandate exclusive sourcing of meats, bread, and packaging through corporate affiliates without open-market price benchmarks.
- **WHY:** Capturing profit on input markups instead of store-sales royalties aligns corporate revenue with unit volume rather than operator health, destroying store-level cash flow and triggering class-action fraud suits and mass closures.
- **PROOF:** Quiznos 2009 $95M class-action settlement and Feb 2014 Chapter 11 ($400M debt wiped out): captive REGO Foods markups on meats, cheeses, and bread helped shrink ~4,700-5,000 peak units by >90%-95%. ([source](https://www.restaurantbusinessonline.com/financing/brief-history-quiznos-collapse))

### `BIZ-321` — hospitality_lease_arbitrage_mismatch (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT finance hospitality expansion via fixed long-term commercial master leases backed only by volatile short-term ADR cash flows
- **WHEN:** Multi-year fixed master-lease rent commitments exceed 12 months of unrestricted cash while nightly ADR and occupancy reprice daily.
- **WHY:** Rental-arbitrage hospitality carries extreme negative operating leverage: nightly ADR and occupancy drop instantaneously in macro downturns while fixed master-lease obligations remain legally enforceable until insolvency.
- **PROOF:** Sonder Holdings Inc. Chapter 7 filing (Nov 2025, Bankr. D. Del. Case No. 25-12040): fixed master-lease obligations overwhelmed short-term aparthotel ADR revenue, forcing abrupt liquidation and abandonment of thousands of units. ([source](https://irglobal.com/article/sonder-holdings-inc-files-for-chapter-7-bankruptcy/))

### `BIZ-322` — gop_vs_corporate_solvency (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER rely on sequential unit-level ADR, RevPAR, or GOP margin gains as proof of entity-level solvency under master leases
- **WHEN:** Investor disclosures highlight property-level RevPAR and GOP expansion while consolidated operating cash flow and debt service remain deeply negative.
- **WHY:** Property-level GOP excludes corporate SG&A, capital-lease interest, and legacy debt service; even improving RevPAR fails to close structural cash burn when master rents and convertible debt maturities compound.
- **PROOF:** Selina Hospitality PLC SEC Form 6-K filings: despite citing sequential ADR, RevPAR, and GOP margin improvements, fixed master-lease burdens and debt triggered defaults on convertible notes and IDB Invest loans plus subsidiary liquidations. ([source](https://www.sec.gov/Archives/edgar/data/1909417/000149315224004895/form6-k.htm))

### `BIZ-323` — sale_leaseback_occupancy_trap (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER extract upfront buyout liquidity via restaurant sale-leasebacks without capping long-term occupancy-to-sales ratios
- **WHEN:** Monetizing fee-simple restaurant real estate via REIT sale-leasebacks to fund buyouts or dividends, locking in fixed annual occupancy charges.
- **WHY:** Replacing zero-rent owned stores with rigid long-term lease obligations strips the chain of operating cushion during multi-year traffic declines, converting store EBITDA into guaranteed REIT rent until Chapter 11.
- **PROOF:** CBS News / Red Lobster Chapter 11 filings (2024): legacy sale-leaseback deals left ~$190.5M in annual lease/occupancy obligations, turning a ~30% traffic drop since 2019 into a $76M 2023 net loss and bankruptcy. ([source](https://www.cbsnews.com/news/red-lobster-bankruptcy-chapter-11-sale-restaurants/))

### `BIZ-328` — non_recourse_carveouts (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER authorize a distressed SPE borrower's Chapter 11 petition assuming federal bankruptcy policy voids a springing bad-boy guaranty or that business-judgment advice shields directors
- **WHEN:** When borrower counsel recommends filing voluntary bankruptcy to stay foreclosure on an underwater non-recourse SPE loan backed by a principal's springing guaranty
- **WHY:** Courts hold that springing recourse clauses do not prohibit bankruptcy—they merely price the consequence—enforcing full accelerated debt in state court while denying conflicted director-guarantors business-judgment protection in malpractice suits.
- **PROOF:** In Lichtenstein v. Willkie Farr & Gallagher, LLP, 120 A.D.3d 1095, 992 N.Y.S.2d 242 (2014), filing bankruptcy on a $4.1M mortgage loan on counsel's fiduciary-duty advice exposed guarantors to $100M in personal liability and the court dismissed their malpractice claim because the business-judgment rule only protects disinterested directors; UBS 2007-FLI v. Garrison (N.Y. Sup. Ct. 2013) and 172 Madison v. NMP-Group (N.Y. Sup. Ct. 2013) similarly enforced full springing recourse on voluntary filings. ([source](https://www.diamondmccarthy.com/wp-content/uploads/2020/12/nonrecourse_carve_outs_badboy_guaranties_and_personal_liability_webinar.pdf))

### `BIZ-332` — mezzanine_ucc_foreclosure (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER underwrite a CMBS senior workout or borrower modification assuming mezzanine lender incentives are static or visible from origination prospectuses
- **WHEN:** When a troubled CMBS mortgage allows post-closing mezzanine debt or when distressed mezzanine notes trade at steep discounts (e.g., ~61 cents on the dollar) near maturity
- **WHY:** CMBS servicing disclosures often omit post-issuance mezzanine incurrence and secondary mezz loan sales; a distressed buyer acquiring mezz debt at a lower cost basis flips workout incentives toward aggressive UCC equity foreclosure or intercreditor litigation that stalls servicer modifications.
- **PROOF:** Academy Securities' March 22, 2023 CMBS Credit Focus documented $824.8M of mezzanine debt behind troubled CMBS loans—including Parkmerced ($1.5B senior; $275M mezz sold for $167.5M), CXP 2022-CXP1 ($1,557.8M senior; $125M mezz), and Gas Company Tower ($350M senior; $115M mezz)—and noted a $16M post-issuance mezz lender on Distrikt Hotel ($33.0M, MSBAM 2012-C5) dragged the mortgage lender into NY Supreme Court litigation despite failing to block senior foreclosure. ([source](https://academysecurities.com/wp-content/uploads/CMBS_Credit_Focus_Mezz.pdf))

### `BIZ-334` — isa_consumer_credit (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER market deferred-tuition Income Share Agreements as non-loans or risk-free while omitting TILA/Reg Z APR disclosures and FTC Holder Rule buyer-defense notices.
- **WHEN:** When an EdTech or bootcamp finances tuition via income-contingent contracts with default triggers and immediately assigns or sells receivables to third-party investors.
- **WHY:** Federal regulators classify income-contingent tuition contracts carrying financing fees and default triggers as private consumer credit; omitting statutory APR disclosures and Holder Rule clauses voids investor insulation and triggers CFPA deceptive/abusive liability, mandatory debt rescission, and permanent lending bans.
- **PROOF:** In its April 17, 2024 consent order against BloomTech Inc. (Bloom Institute of Technology) and CEO Austen Allred, the CFPB found ISAs defaulted on a single missed payment, omitted finance-charge/APR disclosures (violating TILA/Reg Z) and FTC Holder Rule notices while immediately being sold to third-party investors, resulting in a permanent consumer-lending ban for BloomTech, a 10-year ban for Allred, ISA debt cancellation, and $164,235 in combined penalties ($64,235 BloomTech; $100,000 Allred). ([source](https://www.mcguirewoods.com/client-resources/alerts/2024/4/cfpb-for-profit-school-misrepresented-isas-made-false-claims-about-grads-employment-rates/))

### `BIZ-335` — opm_regulatory_arbitrage (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT structure university online degree expansion around OPM tuition-share deals relying on regulatory loopholes without closed-program student discharge protections.
- **WHEN:** When an OPM extracts gross tuition revenue shares via bundled marketing/recruitment contracts and enrolls tens of thousands of students into high-tuition online programs.
- **WHY:** Revenue-sharing tied to enrollment volume forces aggressive sales pipelines and inflated master's tuition while leaving host universities bearing regulatory liability and students stranded without Title IV closed-school discharge relief if the third-party OPM fails.
- **PROOF:** New America's July 25, 2024 analysis of 2U's Chapter 11 filing documented that OPMs relied on the Education Department's 2011 'bundled services' exemption from the 1992 HEA incentive-compensation ban to sign tuition-share contracts skewed toward high-priced master's degrees, leaving ~70,000 FTE students in 2U degree and bootcamp programs (2024 SEC filings) with no federal closed-school loan discharge rule if an OPM shutters programs independently of a university. ([source](https://www.newamerica.org/insights/2us-bankruptcy-signals-urgent-need-for-federal-action/))

### `BIZ-337` — accreditor_capture_liquidity_cliff (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT rely on captured national accreditors to sustain a Title IV-dependent balance sheet lacking unencumbered cash buffers for sudden HCM2 and surety escalations.
- **WHEN:** When an institution's accreditor receives a federal derecognition recommendation or issues a show-cause directive alongside rising ED surety demands.
- **WHY:** Simultaneous loss of new Title IV advance drawdowns, imposition of student-by-student HCM2 reimbursement, and a jump in letter-of-credit surety from 10% to 40% creates an instant working-capital cliff that bankrupts cash-strapped chains within days.
- **PROOF:** Although national accreditor ACICS named 90 fraud-investigated schools to its honor roll (2010–2015), NACIQI voted to revoke ACICS (June 23, 2016) and ACICS continued ITT's show-cause order (Aug 17, 2016); on Aug 25, 2016 ED ordered ITT to raise surety from $124M to $247.29M (40% of 2015 Title IV aid) within 30 days, imposed HCM2 reimbursement, and banned new Title IV enrollments—forcing ITT to shut all 130+ campuses within 12 days (Sept 6, 2016) and file bankruptcy Sept 16. ([source](https://vetsedsuccess.org/wp-content/uploads/2016/10/itt-tech-collaspe-white-paper.pdf))

### `BIZ-340` — edtech_ltv_retention (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT underwrite B2C EdTech customer-LTV or subscription models on repeat-enrollment assumptions extrapolated from initial free MOOC sign-up surges.
- **WHEN:** When first-year learner return rates fall below 15% year-over-year and top-of-funnel organic enrollments plateau after initial launch waves.
- **WHY:** Education exhibits natural career-milestone stopping points rather than habitual social-app engagement; once learners acquire a specific skill or abandon self-paced study, repeat consumption collapses and destroys consumer subscription/LTV unit economics.
- **PROOF:** Reich and Ruipérez-Valiente's January 2019 Science paper (reported in EdSurge) found that among 1.1 million first-time MITx/HarvardX MOOC learners in 2015–16, only 12% enrolled in an additional course the next year, with year-over-year retention dropping from 38% (2012–13) to 7% (2016–17) and overall enrollments declining after 2016—forcing platforms to pivot toward paid professional certificates and online degrees. ([source](https://www.edsurge.com/news/2019-01-10-article-in-journal-science-argues-mooc-participation-is-declining-as-providers-pivot))

### `BIZ-341` — edtech_structural_churn (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT model B2C coding or education subscription unit economics on low-churn B2B SaaS retention assumptions
- **WHEN:** When forecasting LTV, payback windows, and acquisition budgets for an online learning or skills platform.
- **WHY:** Education subscriptions carry unavoidable structural churn at both ends: students who succeed and land a job cancel, and students who burn out cancel—capping LTV and demanding constant top-of-funnel acquisition rather than compounding seat expansion.
- **PROOF:** Lane Wagner (Boot.dev, $1M/mo) highlighted that unlike traditional B2B software kept indefinitely, an online coding platform has built-in terminal churn when learners get hired or quit, forcing Boot.dev to rely heavily on continuous free-content SEO (~30 free readable courses) and massive creator sponsorships. ([source](https://www.youtube.com/watch?v=tMkpiFIW8Xg))

### `BIZ-342` — platform_and_affiliate_risk (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER build a niche content business predominantly dependent on Amazon Associates affiliate payouts
- **WHEN:** Monetizing high-traffic SEO or educational niche content sites
- **WHY:** A single unilateral affiliate commission cut from Amazon instantly slashes revenue across every ranked article, destroying site cash flow and forcing distress asset sales or debt.
- **PROOF:** Matt Giovanisci (Swim University) suffered severe revenue shocks when Amazon cut affiliate commission rates (2018 and 2020), crushing his Roasty Coffee site and forcing him to sell Roasty for ~$55,000 to pay off debt while pivoting Swim University toward high-margin digital products ($500K-$1M/yr). ([source](https://www.youtube.com/watch?v=7pCgbhUWW54))

### `BIZ-345` — platform_dependency_risk (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER tie 100% of your SaaS product and personal distribution to a single social platform's API or account standing without portfolio hedging.
- **WHEN:** Building creator-growth SaaS tools atop third-party social networks like X/Twitter or LinkedIn.
- **WHY:** Host networks enforce abrupt API pricing/access changes and opaque, unappealable account bans that can instantaneously break product functionality and cut off founder-led distribution.
- **PROOF:** Tibo (@tibo_maker, Tweet Hunter & Taplio) navigated sudden X/Twitter API policy shifts and suffered an unreversed July 4 LinkedIn personal account ban without stated cause, prompting him to diversify across Revid.ai, Outrank.so, and SuperX.so. ([source](https://www.tmaker.io/blog/i-failed))

### `BIZ-346` — working_capital_cashflow (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER scale upfront TikTok creator retainers and paid UGC ad spend faster than your liquid cash buffer can cover Apple's 45-day payout delay
- **WHEN:** When scaling a viral iOS subscription app past $100K+ MRR using paid influencer retainers and performance ads
- **WHY:** Apple withholds App Store subscription payouts for roughly 45 days after purchase, so rapid ad and creator spend drains bank liquidity before revenue settles, pushing profitable-on-paper apps toward insolvency.
- **PROOF:** Zach Yadegari and Blake Anderson (Cal AI) nearly ran out of liquid cash despite hyper-growth because outgoing influencer marketing and hiring spend outpaced Apple's 45-day payout cycle, forcing Yadegari to inject cash from his prior venture (Totally Science) to bridge the gap. ([source](https://www.youtube.com/watch?v=sAr9FWEQZAk))

### `BIZ-347` — cash_flow_management (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER scale paid UGC or ad-reinvestment loops on an iOS subscription app using only Apple's standard 30-to-45-day payout schedule.
- **WHEN:** When reinvesting early organic TikTok slideshow revenue into paid UGC creators and ad spend as a bootstrapped mobile founder.
- **WHY:** Apple's 30-to-45-day App Store payout lag locks up earned subscription cash while creators and ad platforms demand immediate payment, starving working capital mid-scale.
- **PROOF:** Misha Manevich (Stackr, ~$50K in 28 days / $23K MRR) bridged Apple's 30-to-45-day payout delay using expedited payouts plus upfront annual subscriptions to immediately recycle cash into TikTok UGC ads. ([source](https://www.youtube.com/watch?v=6otF6mgxzNs))

### `BIZ-348` — unit_economics_and_lifetime_deals (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT fund early SaaS traction with AppSumo-style lifetime deals when every active user incurs ongoing API, server, and support costs
- **WHEN:** Pricing an early-stage SaaS product that hosts background jobs, third-party API integrations, or persistent cloud workloads
- **WHY:** Upfront lifetime cash disguises negative long-term unit economics while locking in permanent server, API, and customer-support liabilities from bargain-hunting users who never convert into recurring revenue.
- **PROOF:** Nevo David (Postiz) cited the lifetime deal mistake from his earlier 7 years of failed SaaS products like Linvo, where cheap lifetime deals brought upfront cash but saddled the business with perpetual infrastructure and support costs for non-recurring users, sinking past ventures before he switched Postiz to recurring managed cloud tiers ($29+/mo) alongside open-source self-hosting. ([source](https://www.youtube.com/watch?v=n7Obxh9-Rc8))

### `BIZ-349` — platform_dependency (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER build your entire business and burn your savings on an unsanctioned scraping or automation tool dependent on a single host platform's DOM or private API
- **WHEN:** Developing SaaS products whose core execution relies on automating or scraping a closed social network without official API rights
- **WHY:** One silent DOM refactor, endpoint deprecation, or anti-bot rule change by the host platform instantly bricks 100% of product functionality and customer value with zero legal recourse, destroying the business overnight.
- **PROOF:** Before lemlist ($30M ARR, $150M+ valuation), Starter Story founder Guillaume Moubeche spent his savings hiring freelance developers in Russia to build a LinkedIn automation tool—only for LinkedIn to alter its code and block the functionality overnight, wiping him out down to his last $1,000. ([source](https://www.youtube.com/watch?v=ZEIPj7QbZeI))

### `BIZ-351` — working_capital_cash_cycle (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER pay freelance delivery contractors on fast cycles while invoicing B2B productized-service clients on delayed net terms.
- **WHEN:** When bootstrapping a contractor-heavy productized service scaling rapidly past 15 employees and hundreds of freelancers without VC funding.
- **WHY:** Rapid top-line expansion widens the timing gap between outgoing contractor payroll and incoming client receivables, creating a negative cash cycle that drains bank reserves dangerously low right as delivery volume peaks.
- **PROOF:** Karl Hughes (Draft.dev, $2.5M/yr in 2 years) hit dangerously low cash balances during bootstrapped hyper-growth (15+ staff, hundreds of writers) due to a negative cash cycle, forcing an urgent switch to upfront client retainers to make payroll. ([source](https://www.youtube.com/watch?v=i6kCkGmJc9M))

### `BIZ-352` — revenue_concentration_risk (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER rely exclusively on display banner ads to monetize a physical-world utility app tied to daily commuter or travel foot traffic.
- **WHEN:** When choosing the primary monetization model for a high-DAU consumer utility app like live transit, travel, or local navigation.
- **WHY:** Sudden real-world shocks (such as lockdowns or transit collapses) simultaneously crush daily active usage and advertiser CPMs, wiping out 100% of banner-ad cashflow overnight because there is no recurring subscriber base to cushion the drop.
- **PROOF:** John McEvoy's transit app Momego peaked at ~$8,000/month purely from banner ads until COVID-19 disrupted public transit and completely wiped out his ad revenue, forcing an emergency August 2020 rebuild into subscriptions. ([source](https://www.youtube.com/watch?v=T5zMsTw8GWQ))

### `BIZ-353` — product_market_retention (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER mistake mainstream TV press, App Store featuring, or millions of casual MAUs for a viable business when solving an episodic, non-monetizable discovery problem.
- **WHEN:** When raising venture capital or scaling user acquisition for a consumer local-discovery, nightlife, or "what to do tonight" app.
- **WHY:** Mass press spikes flood the funnel with one-time browsers who have no recurring workflow lock-in or reason to pay, collapsing long-term retention and monetization to zero despite 7-figure headline MAU counts.
- **PROOF:** Hunter Hammonds raised a seed round for Impulsy, landed on The Today Show and App Store features, and hit 3.2 million monthly active users—yet suffered zero real retention or monetization because nightlife discovery could not sustain recurring paid usage. ([source](https://www.youtube.com/watch?v=wqN-gjnpns8))

### `BIZ-354` — runway_and_ua_burn (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT hire paid marketing agencies or scale paid UA before proving short-form hooks hit 100K+ organic views and buyer-intent comments on <5K-follower accounts.
- **WHEN:** When scaling user acquisition for a consumer mobile app on limited cash runway before validating organic content-to-install conversion.
- **WHY:** Paid agencies and ad auctions burn cash rapidly amplifying unproven creative hooks and reward whoever outspends the channel, draining runway toward insolvency before isolating whether the underlying format actually converts viewers into paying users.
- **PROOF:** An Nayal (Flamme, -VlJIgj6gM4) nearly ran out of cash after paid marketing and agencies failed to yield sustainable growth, spending 2 months building the VSC Framework (100K+ organic views on <5K-follower accounts, scalable cadence, convertible comments) to reach $10K+ MRR. ([source](https://www.youtube.com/watch?v=-VlJIgj6gM4))

### `BIZ-355` — vertical_concentration_risk (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER concentrate 100% of a B2B SaaS product's customer base inside a single physical brick-and-mortar venue vertical
- **WHEN:** When picking a vertical SaaS niche where every customer shares identical physical-venue, foot-traffic, or regulatory closure exposure.
- **WHY:** A single macro shock, lockdown, or venue shutdown order hits every paying account on the same day, collapsing recurring revenue to zero within days with zero cross-industry diversification buffer.
- **PROOF:** Marc Lou (VirallyBot) grew his gamified marketing SaaS for physical escape rooms to $1,500–$3,000 MRR, only for March 2020 COVID-19 lockdowns to shut down escape rooms globally and drop his MRR to $0 within a single week. ([source](https://www.youtube.com/watch?v=WGVxAmmJUmY))

### `BIZ-121` — adversary_proceeding_waiver (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT pursue a declaratory judgment or lien-validity ruling over an automatic-stay violation via a Rule 9014 contested-matter motion without an explicit Rule 7001(2), (7), and (9) waiver stipulation.
- **WHEN:** When a party seeks declaratory relief and lien invalidation arising from a § 362(a)(4) stay violation by contested-matter motion rather than an adversary complaint.
- **WHY:** Federal Rule of Bankruptcy Procedure 7001(2), (7), and (9) entitles opposing parties to formal adversary-proceeding procedures for lien validity, equitable relief, and declaratory judgments, barring Rule 9014 motion adjudication absent an explicit waiver stipulation.
- **PROOF:** In re Magallanez, 403 B.R. 558 (Bankr. N.D. Ill. Mar. 31, 2009): U.S. Bank sought a declaratory judgment under § 362(a)(4), and the court proceeded by Rule 9014 motion only because counsel stipulated to waive adjudication as an adversary proceeding under Fed. R. Bankr. P. 7001(2), (7), and (9). ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

## Tier A — Empirical Failure Modes & Postmortems (65)

### `BIZ-140` — startup_cash_flow_contingency (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT rely on future investor fundraising as your sole survival plan when default dead, even if revenue is growing faster than 5x per year.
- **WHEN:** When a default-dead startup counts on external capital to survive, even when revenue or usage growth looks steep.
- **WHY:** The more you depend on raising money, the harder raising becomes; investors are fickle and can still be spooked by specific flaws in your business despite 5x growth, leaving you insolvent without a written survival Plan B.
- **PROOF:** Paul Graham in 'Default Alive or Default Dead?', urging founders to separate facts from hopes ('We're default dead, but we're counting on investors to save us') and always write down a concrete Plan B. ([source](https://paulgraham.com/aord.html))

### `BIZ-187` — correlated_vertical_lending_risk (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT assume real-time platform transaction visibility reduces portfolio credit risk when underwriting embedded loans concentrated in a single industry vertical.
- **WHEN:** When a vertical SaaS platform expands from payments into embedded merchant cash advances or working-capital lending repaid from daily GPV.
- **WHY:** Unlike diversified commercial banks, a single-vertical SaaS lender holds 100% correlated exposure: a macro or sector shock simultaneously elevates borrower default rates while shrinking the daily card volume from which both loan repayments and payment fees are deducted.
- **PROOF:** Baringa's Sept 2026 embedded-finance analysis warns that even with live POS transaction data across 164,000 Toast locations or Shopify Capital's $4.2B in 2025 originations, vertical SaaS lending books remain structurally exposed to single-sector concentration and correlation risk. ([source](https://www.baringa.com/en/insights/balancing-human-tech-ai/beyond-the-subscription/))

### `BIZ-214` — recourse_factoring_reserve_chargeback (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT rely on recourse invoice factoring to finance 90-to-120-day VMS staffing receivables when MSPs retain retroactive timecard-dispute rights.
- **WHEN:** Using payroll factoring (80%–90% advance, 10%–20% reserve) at 1%–4% per 30 days to fund temporary staffing payroll.
- **WHY:** Under recourse factoring, if an end-client stalls or an MSP issues a retroactive timecard chargeback or fee adjustment months later, the factor drains the 10%–20% reserve and demands an immediate cash chargeback from the agency—while cumulative 1%–4% per-30-day discount fees across a 90–120-day cycle erase thin light-industrial spreads.
- **PROOF:** Staffing factoring breakdowns show 80%–90% advances with 10%–20% reserves and 1%–4% per-30-day fees, where recourse chargebacks on disputed or past-due VMS/MSP invoices trigger immediate cash clawbacks and acute liquidity crises. ([source](https://flexent.com/invoice-factoring-staffing/))

### `BIZ-303` — counterparty_bankruptcy_exposure (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT treat flex-space "membership" contracts as protected subleases or accept non-ordinary-course arrears workouts within 90 days of tenant insolvency.
- **WHEN:** When negotiating enterprise occupancy agreements or pre-petition arrears settlements with a distressed master-lease flex-office or retail tenant.
- **WHY:** Master-lease rejection strips space occupants of Section 365 possession rights if their contract is drafted as a revocable license rather than a sublease, while irregular catch-up payments within 90 days pre-petition can be clawed back as avoidable preferences.
- **PROOF:** WeWork Ch. 11 (Nov 2023): Facing ~$25.1B in undiscounted lease obligations across 777 spaces and >500 lessee subsidiaries, WeWork counterparties were warned that only formal subtenants—not "license"-holding members—retain § 365 occupancy protections on rejection, and non-ordinary-course payments within 90 days face preference clawback. ([source](https://www.nixonpeabody.com/insights/alerts/2023/11/06/wework-bankruptcy-what-should-counterparties-expect))

### `BIZ-324` — chapter11_master_lease_indivisibility (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT bundle multiple restaurant locations into a single indivisible master lease if store-level closures may be needed in distress
- **WHEN:** Executing a multi-unit lease portfolio where a single cross-defaulted master agreement governs both top-decile and negative-EBITDA stores.
- **WHY:** Under § 365 of the Bankruptcy Code, landlords enforce master-lease indivisibility so the debtor cannot reject losing sites without defaulting on profitable sites, paralyzing footprint rationalization in Chapter 11.
- **PROOF:** MMCG Invest restaurant bankruptcy analysis (2024-2025): landlords bundle dozens of units under indivisible master leases to block debtors from cherry-picking profitable stores for assumption under 11 U.S.C. § 365. ([source](https://www.mmcginvest.com/post/the-great-american-store-closure-tracker-2026-edition))

### `BIZ-339` — distressed_school_winddown (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT engineer distressed transfers of failing for-profit campuses to non-educator debt collectors or steer students into comparable transfers that forfeit Closed School Discharges.
- **WHEN:** When an insolvent Title IV chain nears collapse and regulators or rival for-profits urge students to transfer credits immediately into comparable programs.
- **WHY:** Transferring into a comparable program voids students' statutory right to automatic federal Closed School Loan Discharge (applicable within 120 days of closure), while reselling campuses to non-educator debt collectors creates regulator conflicts of interest and perpetuates predatory practices.
- **PROOF:** In Corinthian Colleges' 2015 collapse, ED held a $17.5M 7-year financial stake in selling 53 campuses to debt-collection firm ECMC (Zenith), which rehired Corinthian's senior VP/academic officer, kept dispute barriers, and obscured federal Closed School Discharge rights; by contrast, in ITT's 2016 collapse (estimated $500M discharge cost vs $124M surety held), ED rejected rescue sales and directed students to automatic discharges and low-tuition community colleges. ([source](https://vetsedsuccess.org/wp-content/uploads/2016/10/itt-tech-collaspe-white-paper.pdf))

### `BIZ-330` — non_recourse_carveouts (`DIAMOND-S3` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** NEVER file procedural oppositions to foreclosure or receiver appointment on a defaulted non-recourse loan without auditing "hinders, delays, or interferes" carve-out triggers
- **WHEN:** When a guarantor considers opposing a lender's receiver motion or raising procedural foreclosure defenses to gain workout leverage on a defaulted non-recourse loan
- **WHY:** Standard CMBS carve-outs strip non-recourse protection if the borrower or guarantor contests, delays, or hinders foreclosure or receivership; courts rule that while borrowers retain the right to oppose, exercising it forfeits their non-recourse exemption.
- **PROOF:** In Bank of America v. Freed, 983 N.E.2d 509 (Ill. App. Ct. 2012), defendants contested foreclosure and appointment of a receiver on a non-recourse loan containing a carve-out for contesting, delaying, or hindering foreclosure; the Illinois Appellate Court rejected penalty and due-process defenses and enforced full personal repayment liability against the guarantors. ([source](https://www.diamondmccarthy.com/wp-content/uploads/2020/12/nonrecourse_carve_outs_badboy_guaranties_and_personal_liability_webinar.pdf))

### `BIZ-056` — capex_working_capital_death_spiral (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:monte_carlo_quant`)
- **DON'T:** Do not adopt an asset-heavy rental business model (such as renting expensive hardware) under the assumption that accelerating sales volume will cure business problems.
- **WHEN:** Scaling a capital-intensive hardware-rental startup experiencing exponential customer growth before recouping upfront equipment costs.
- **WHY:** Each new customer requires immediate upfront CapEx to purchase expensive hardware while revenue arrives only incrementally via rent; exponential sales growth therefore generates exponential capital requirements, causing rapid growth itself to exhaust capital and kill the business.
- **PROOF:** Comment by [catwell] in HN thread 'Ask HN: Important nonobvious startup/business lessons you've learned?' describing a fast-growing hardware-rental startup. ([source](https://news.ycombinator.com/item?id=31312820))

### `BIZ-051` — asset_liquidation (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT assume standalone source code is your highest-value liquidation asset in a shutdown or expect a high sale price without bundling integration labor.
- **WHEN:** Winding down an unsuccessful software startup and trying to monetize leftover assets rather than shutting down empty-handed.
- **WHY:** Unmaintained startup code has low standalone demand compared to customer lists, email lists, pre-qualified leads, and ad designs; buyers only pay well for code when avoiding late-delivery contract penalties and when the original team is contracted to integrate and ship it.
- **PROOF:** Founder `fxtentacle` reported that source code alone typically fetches less than customer contacts, email lists, leads, and ad designs—good code sales only occurred when buyers had overpromised to contractually bound customers and hired the sellers for a month to integrate CI and ship it. ([source](https://news.ycombinator.com/item?id=21743302))

### `BIZ-059` — competitive_benchmarking (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT benchmark your startup's organic growth rate against a rival's headline metrics or force strategy to match their pace without verifying that the rival's numbers are real.
- **WHEN:** Venture-backed markets where investors evaluate startups relative to high-growth peers whose user or ad-click metrics have not been independently audited.
- **WHY:** Fraudulent players skew market dynamics and investor expectations with artificially inflated metrics, punishing honest operators who refuse to fake numbers and pressuring them toward unsustainable growth tactics.
- **PROOF:** In HN #36475376, founders recounted repeatedly being pressed by investors on why they were not growing as fast as rival "X", only to later learn X was fabricating growth via fake users or inflated attributed clicks all along. ([source](https://news.ycombinator.com/item?id=36475376))

### `BIZ-060` — content_platform_strategy (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT build a niche subscription streaming platform purely on non-exclusive licensed catalog without reinvesting growth into exclusive original content.
- **WHEN:** Operating a subscription video platform in a saturated digital media market where content abundance pushes consumer willingness-to-pay toward zero.
- **WHY:** Non-exclusive content owners can outcompete you directly on the identical catalog at a lower price or license it to cheaper rivals; without exclusive content control, saturation triggers a race to free that erodes subscriber retention and pricing power.
- **PROOF:** Launch HN discussion for BlackOakTV (YC S21, id=28087309), citing Netflix's aggressive reinvestment into exclusive high-quality originals to defend pricing power and cultural relevance. ([source](https://news.ycombinator.com/item?id=28087309))

### `BIZ-062` — creditor_triage (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** Do not pay off a small legal bill to a large law firm ahead of urgent creditors when winding down an insolvent startup with dwindling cash.
- **WHEN:** An insolvent startup owes a modest balance (e.g., ~$3k) to a large law firm while facing immediate cash-crunch pressure from multiple creditors.
- **WHY:** A large-firm lawyer carrying a $2-3M+ book of business experiences negligible financial impact from a $3k non-collection and has a relationship incentive to agree to a deferred payment arrangement, whereas paying them first needlessly drains scarce cash.
- **PROOF:** Ask HN thread "My startup failed. $9k in debt and need to pay most of it in 12 days." (id=1724247), comment by [jimdotrose] contrasting a $3k unpaid bill against a big-firm partner's $2-3M+ book. ([source](https://news.ycombinator.com/item?id=1724247))

### `BIZ-063` — delivery_pricing_elasticity (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT stack delivery fees, taxes, and tips onto an everyday commodity meal until all-in checkout cost approaches ~2x the walk-in local substitute, expecting $20 promo credits to sustain retention.
- **WHEN:** Urban lunchtime meal-delivery startups competing directly against $9–$10 local restaurant/walk-in substitutes.
- **WHY:** While $20 acquisition promos temporarily subsidize trial orders, an all-in $17 price point for an everyday lunch destroys organic repeat demand once credits expire, leaving fixed fleet and kitchen costs unsustainable.
- **PROOF:** A prospective customer replying directly to Sprig's SF manager's "$20 from Sprig" promo email (HN #14425837) rejected the service solely on price because a normal lunch cost $9–$10 while Sprig's lunch with all fees reached $17; Sprig, Bento, and Spoonrocket all shut down. ([source](https://news.ycombinator.com/item?id=14425837))

### `BIZ-064` — founder_decision_hygiene (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** Do not agree to relaunch or expand an exhausting venture into a broader market with an enthusiastic outside promoter immediately after burning out on a solo run.
- **WHEN:** Finishing a prolonged solo startup grind in a state of exhaustion, financial depletion, and isolation when an external business partner (e.g., an MBA) pitches a rebranded, broader-market relaunch.
- **WHY:** Fatigue, financial desperation, and founder loneliness erode critical due diligence and negotiation leverage, making it easy to be talked into taking on a brand-new entity and expanded market scope while lacking the energy to execute or vet the partner.
- **PROOF:** Ask HN thread "Founders whose startups have failed, where did life take you afterwards?" (id=8578514), comment by [xinterp] (Variant 2) on being convinced by an MBA while tired, broke, and lonely. ([source](https://news.ycombinator.com/item?id=8578514))

### `BIZ-066` — founder_equity_governance (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT contribute pure technical sweat equity for a minority (<50%) stake alongside a capital-contributing co-founder without explicit continuation and IP governance terms.
- **WHEN:** Two-founder startups where one co-founder funds cash expenses for >50% ownership and the technical co-founder contributes only labor for <50%.
- **WHY:** The majority cash co-founder holds unilateral control over winding down the legal entity (e.g., for year-end tax closure) and can carry the pivoted business forward without the minority technical founder.
- **PROOF:** In HN #21743302, the technical co-founder (`sad_cofounder`) owned <50% after investing time while the co-founder funded a designer/product owner; on shutdown, the co-founder enforced year-end closure of the entity and continued pursuing their last pivot without the technical founder. ([source](https://news.ycombinator.com/item?id=21743302))

### `BIZ-068` — hardware_org_architecture (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT let remote R&D scientists build core algorithms (e.g., computer vision/world tracking) on an incompatible OS stack from the shipping hardware team.
- **WHEN:** Multi-office hardware/deep-tech startups scaling rapidly (12 to ~300 staff) across separate engineering and research locations.
- **WHY:** Cross-office communication silos combined with divergent OS platforms (iOS R&D vs. Android hardware) render flagship research demos non-integrable into the shipping device, wasting R&D headcount without product output.
- **PROOF:** At AR headset startup Daqri (which grew from ~12 to ~300 employees before shutting down), the helmet was built on Android in LA while Sunnyvale vision scientists built on iOS, yielding an impressive world-tracking demo that could not be used in the product. ([source](https://news.ycombinator.com/item?id=20963881))

### `BIZ-070` — idea_selection_and_moats (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** Do not attempt to resurrect a failed startup idea from a post-mortem repository in a domain where you do not personally experience the problem and lack the prior founders' exact failure context.
- **WHEN:** Evaluating defunct startups or post-mortem summaries to pick up and relaunch a seemingly good idea.
- **WHY:** Public summaries omit the non-obvious fatal flaws that only the original founders learned, causing you to hit the same hidden trap—and if early traction appears, a domain insider who actually suffers the problem and knows its edge cases can enter and wipe you out.
- **PROOF:** Ask HN thread "Is there a repository of failed startups (re-usable startups idea)?" (id=3438079), comment by [kogir] warning against blind idea resurrection. ([source](https://news.ycombinator.com/item?id=3438079))

### `BIZ-071` — insolvency_decisions (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT take on massive personal debt ($700k+) or refuse to fold an insolvent company out of pride or trying to "do the right thing" during a severe downturn.
- **WHEN:** Founders/owners confronting deep insolvency during macroeconomic shocks (e.g., 2008 financial crisis) where winding down the entity is still viable.
- **WHY:** Bridging insolvency with heavy personal debt traps the operator for years in a high-stress treadmill where multi-million-dollar revenue must be maintained merely to service legacy debt and survive, rather than resetting cleanly.
- **PROOF:** Founder `datahack` went $700k in the hole during the 2008 financial crisis trying to "do the right thing," spending four years forced to operate a multi-million-dollar revenue business just to stay afloat and dig out—concluding it was far worse than folding. ([source](https://news.ycombinator.com/item?id=7140231))

### `BIZ-074` — product_iteration (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT stop maintaining a newly shipped v1 product to pivot into building a v2 rewrite before achieving real customer traction on v1.
- **WHEN:** Early-stage software startups post-v1 launch with limited runway and unproven product-market fit.
- **WHY:** Halting maintenance on the live v1 product kills any emerging user adoption and feedback loop while burning remaining time and capital on an unvalidated v2 build, leaving zero traction when co-founder patience or runway ends.
- **PROOF:** Shutting-down co-founder `sad_cofounder` attributed having zero real customer traction to pivoting away from their newly released app, ceasing maintenance on it, and sinking remaining effort into v2 instead. ([source](https://news.ycombinator.com/item?id=21743302))

### `BIZ-075` — product_validation (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT build software solely to solve your own personal workflow annoyance and try to monetize it retroactively without validating external buyer demand.
- **WHEN:** Attempting to turn a solo side project built for personal use into a commercial software product.
- **WHY:** Building for yourself first skips verifying how many prospects share the pain point, how much they are willing to pay, and how you will reach and convert them—leaving a finished product with unvalidated willingness to pay and no distribution path.
- **PROOF:** HN "Ask HN: What do I do with my side projects?" (id=39507831), analyzing why personal utility projects (such as a keyboard-shortcut learning tool) fail to convert into paying businesses when built backwards from personal tasks. ([source](https://news.ycombinator.com/item?id=39507831))

### `BIZ-077` — startup_wind_down (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT take possession of a shut-down startup's codebase informally or cancel hosting accounts without notarized IP transfer, explicit user-data custody decisions, and overwriting server data.
- **WHEN:** Multi-founder software shutdowns where one founder retains the source code and decommissions production infrastructure.
- **WHY:** Informal handoffs leave code ownership legally disputed for future projects, while canceling hosts without overwriting stored user data with junk values and explicitly closing free/paid accounts leaves residual data exposure and lingering account liabilities.
- **PROOF:** Experienced shutdown procedure in HN #21743302 specifies signing and notarizing a code transfer/duplication agreement, deciding data ownership, overwriting server/service data with junk values before cancellation, and canceling both monthly and free services. ([source](https://news.ycombinator.com/item?id=21743302))

### `BIZ-079` — turnaround_restructuring (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER predicate an out-of-court turnaround strategy on simultaneously securing voluntary concessions from business and labor partners plus unclosed external financing after liquidity has begun deteriorating.
- **WHEN:** Executing a turnaround in a capital- and labor-intensive retail business with deteriorating liquidity (e.g., The Great Atlantic & Pacific Tea Company in December 2010).
- **WHY:** Multi-party negotiation friction with business and labor partners stalls cost reductions while external financing fails to close, allowing ongoing cash burn to exhaust liquidity and force a Chapter 11 filing and superpriority DIP encumbrance across all U.S. entities.
- **PROOF:** A&P's December 12, 2010 Chapter 11 filing was triggered by deteriorating liquidity combined with failures to implement additional financing initiatives and obtain necessary cost concessions from business and labor partners, blocking its previously announced turnaround strategy; it entered a superpriority DIP within two days. ([source](https://www.sec.gov/Archives/edgar/data/43300/000119312510281423/d8k.htm))

### `BIZ-081` — unit_economics_quality_death_spiral (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT slash product quality via institutional mass-production shortcuts (hiring airline/cafeteria mass-catering leadership) to rescue margins on a premium consumer service.
- **WHEN:** Premium-priced on-demand food delivery startups facing cash burn and unit-margin pressure.
- **WHY:** Customers paying premium delivered prices immediately punish visible drops to institutional food quality and narrow menus; word-of-mouth reputational damage persists and cannot be reversed fast enough even after restoring high-end culinary partners.
- **PROOF:** During financial desperation at meal-delivery startup Sprig, hiring airline mass-food and cafeteria executives reduced offerings to "$13+ airplane food (pre fees, tax, tip)", provoking fierce customer backlash that caused irreparable brand damage even after later partnering with Dosa and Blue Bottle before shutting down. ([source](https://news.ycombinator.com/item?id=14425837))

### `BIZ-092` — pricing_and_moat_illusions (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER treat early customer retention as product-market fit validation without verifying the buyer's switching rationale against alternatives.
- **WHEN:** First-customer retention periods (e.g., 3-6 months of usage) in markets with existing substitute tools.
- **WHY:** Price-only selection masquerades as product demand; if a customer uses you strictly because you are cheaper, you lack defensible differentiation and waste months building features for a non-repeatable wedge.
- **PROOF:** Alan Wang described working 6 months with a customer as a "6-month death cycle" after discovering at the end that being cheaper—not any differentiated value proposition—was the sole reason the customer used them. ([source](https://www.youtube.com/watch?v=M7CsbprY4JQ))

### `BIZ-096` — cofounder_vetting (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT form a founding team with a co-founder with whom you have zero pre-existing personal, academic, or workplace stress-tested history.
- **WHEN:** Co-founder pairing prior to incorporation or raising institutional seed capital.
- **WHY:** Startup adversity places extreme strain on working dynamics; without prior context from shared projects, jobs, or friendships, founders cannot predict conflict resilience under crisis, leading to team fracture.
- **PROOF:** Michael Seibel (Y Combinator, Twitch co-founder) flagged choosing unfamiliar co-founders as a leading first-year startup mistake, stressing prior shared context from friendships, co-working, or school projects. ([source](https://www.youtube.com/watch?v=D56QeyyQMLI))

### `BIZ-123` — startup_geographic_hubs (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT headquarter a startup outside established startup hubs in cities with negligible startup density.
- **WHEN:** Choosing a city in which to build, hire for, and operate a new technology startup.
- **WHY:** Outside major hubs you lose access to dense pools of industry experts, lower your internal quality bar due to weaker local standards, and lack sympathetic peers and investors who understand how startups actually operate.
- **PROOF:** Paul Graham in "The 18 Mistakes That Kill Startups" notes that Silicon Valley dominates, followed by Boston, Seattle, Austin, Denver, and New York (already ~1/20th Silicon Valley's startups per capita), while Houston, Chicago, and Detroit are too small to measure. ([source](https://paulgraham.com/startupmistakes.html))

### `BIZ-127` — startup_technical_hiring (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT found a software startup with purely non-technical business founders intending to hire programmers to build it.
- **WHEN:** Assembling the founding team and early engineering hires for a software-centric startup.
- **WHY:** Non-programmers cannot evaluate engineering talent (not even to hire a technical evaluator), and top engineers refuse to act as mere implementers of a business person's vision, leaving the company stuck with slow, low-caliber developers who lose to technical rivals.
- **PROOF:** Paul Graham in "The 18 Mistakes That Kill Startups" cites 1990s e-commerce startups killed when business founders hired weak developers based on credentials like "Microsoft Certified Developer" and lumbered like WWII bombers against technical jet-fighter competitors. ([source](https://paulgraham.com/startupmistakes.html))

### `BIZ-139` — startup_runway_and_burn_diagnostics (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT run a startup past 8 to 9 months without calculating whether constant expenses and recent revenue growth reach profitability on remaining cash.
- **WHEN:** When a startup exits its earliest infancy (past 8–9 months of operating) and begins burning cash against a finite bank balance.
- **WHY:** Founders who wait too long to check whether they are default alive or default dead drift unknowingly into the 'fatal pinch'—default dead plus slow growth plus too little runway left to fix it—when investors will refuse to rescue them.
- **PROOF:** Paul Graham in 'Default Alive or Default Dead?', noting half of founders he talks to do not know their status and pointing to Trevor Blackwell's calculator so founders check early before hitting the fatal pinch. ([source](https://paulgraham.com/aord.html))

### `BIZ-141` — startup_headcount_and_burn_management (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT hire rapidly right after raising your first round to force growth on a moderately appealing product or satisfy VC growth pressure.
- **WHEN:** When a startup with decent initial traction closes a seed round, faces heavy workload, and sees mediocre growth while investors urge scaling headcount.
- **WHY:** Adding employees rarely fixes weak product appeal—it impedes founder-led product evolution while inflating burn; when growth stalls, high expenses plus slow growth make the startup uninvestable and kill it, while VCs remain protected by portfolio diversification.
- **PROOF:** Paul Graham and Sam Altman in 'Default Alive or Default Dead?', noting Airbnb waited 4 months after Y Combinator funding to hire employee #1 and YC's top companies were never the fastest to hire. ([source](https://paulgraham.com/aord.html))

### `BIZ-144` — founder_attention_and_fundraising_mode (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT fundraise part-time while running operations, and DO NOT attend investor pitch or partner meetings when you are not in fundraising mode.
- **WHEN:** When an investor offers to 'just meet and chat' or requests one partner meeting while your startup is focused on building rather than fundraising.
- **WHY:** Fundraising hijacks the top idea in a founder's mind and grinds product and growth execution to a halt; early-stage growth collapses without founder attention, and casual chats drag you down a slippery slope into premature fundraising.
- **PROOF:** Paul Graham in 'Fundraising Survival Guide', instructing founders to tell non-mode investors 'no' even to a single partner meeting unless they invest with zero convincing and zero negotiation on standard uncapped or well-capped convertible notes. ([source](https://paulgraham.com/fr.html))

### `BIZ-146` — investor_sourcing_and_social_proof (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT rely on cold business-plan submissions or raise first on AngelList, FundersClub, or WeFunder before securing self-sourced lead investors.
- **WHEN:** When initiating a phase 2 seed fundraise and choosing how to source initial investors and sequence fundraising platforms.
- **WHY:** Phase 2 investors ignore unsolicited cold business plans, and crowdfunding or syndicate platforms yield weaker investors and stall unless you can already cite commitments from well-known investors who backed you first.
- **PROOF:** Paul Graham in 'Fundraising Survival Guide', advising startups to treat AngelList, FundersClub, and WeFunder strictly as auxiliary money raised after getting warm-intro commitments from reputable investors. ([source](https://paulgraham.com/fr.html))

### `BIZ-148` — fundraising_pipeline_execution (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT talk to investors serially one at a time or spend equal attention on low-probability, slow-deciding investors.
- **WHEN:** When scheduling and prioritizing investor conversations across an active phase 2 fundraising round.
- **WHY:** Serial pitching drags fundraising out over months of runway and eliminates competitive FOMO pressure between investors, while unweighted attention lets flaky or slow-deciding firms waste your calendar instead of dropping off naturally.
- **PROOF:** Paul Graham in 'Fundraising Survival Guide', prescribing EV-weighted breadth-first search so parallel conversations create urgency and unresponsive investors drop in priority like failed processors in a distributed algorithm. ([source](https://paulgraham.com/fr.html))

### `BIZ-151` — investor_social_proof_signaling (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT treat friends-and-family checks of any dollar size as a credible first commitment that signals momentum to outside investors.
- **WHEN:** When trying to secure an initial anchor commitment to unlock follow-on investor interest during a seed raise.
- **WHY:** Most investors base their conviction heavily on other investors' opinions; friends-and-family checks carry zero market validation regardless of amount, failing to catalyze the momentum needed to close institutional or angel follow-ons.
- **PROOF:** Paul Graham in 'Fundraising Survival Guide', explaining that friends-and-family money does not count as a substantial offer regardless of amount, whereas $50k from a well-known VC firm or angel usually starts the snowball. ([source](https://paulgraham.com/fr.html))

### `BIZ-152` — fundraising_closing_mechanics (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT consider a fundraising commitment closed or report it as money raised until the cash is physically wired into your bank account.
- **WHEN:** When investors have verbally committed or started paperwork and you are counting available runway or round completion.
- **WHY:** Investors oscillate between fear of missing out and fear of backing a flop; until funds actually hit your bank account, commitments can evaporate if sentiment shifts, leaving founders who counted un-wired pledges abruptly out of cash.
- **PROOF:** Paul Graham in 'Fundraising Survival Guide', noting inexperienced founders claim '$800,000 raised' when zero is in the bank and warning that 'it's not a deal till the money's in the bank.' ([source](https://paulgraham.com/fr.html))

### `BIZ-154` — startup_wind_down_team_retention (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT lay off and scatter a proven startup team when a venture fails if you have the ability to keep the group intact for a new company.
- **WHEN:** Winding down a failing early-stage startup when you still have a cohesive, high-performing core team or co-founder group.
- **WHY:** Releasing a proven team destroys hard-won working chemistry and forces you to rebuild trust and recruiting from scratch on your next venture, forfeiting the main salvageable asset from the failed business.
- **PROOF:** HN practitioner patrickyeon citing Ottawa telecom investor Terry Matthews in "Ask HN: My Startup is Going to Die Because I Messed Up": "if you've got a good team, don't lay them off and lose them. Keep them together and start another company with that team." ([source](https://news.ycombinator.com/item?id=2622238))

### `BIZ-155` — startup_runway_triage (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT divert a final 60-day startup runway into rebranding or panic instead of testing whether you can acquire customers with materials already on hand.
- **WHEN:** Facing an external trademark or operational crisis when your startup only has 60 days of planned runway remaining.
- **WHY:** Spending your last 60 days on a rebrand or administrative overhaul burns through the remaining window without answering the only survival question—whether customers will actually pay—guaranteeing an unvalidated failure.
- **PROOF:** HN practitioner trevelyan advising founder Caleb in "Ask HN: My Startup is Going to Die Because I Messed Up" notes that with only 60 days planned, the only question that matters is getting customers in that timeframe using materials on hand. ([source](https://news.ycombinator.com/item?id=2622238))

### `BIZ-159` — venture_term_sheet_economics (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT concede jargon-filled investor rights like participating preferred or super pro rata just to secure a higher headline valuation or press-release raise amount.
- **WHEN:** Negotiating an equity term sheet when investors offer to meet your target valuation or raise size in exchange for non-standard rights.
- **WHY:** Investors exploit founders' desire for high valuation optics by embedding punitive economic and follow-on clauses that severely damage founder outcomes even though the headline price looks flattering.
- **PROOF:** Y Combinator partners Dalton Caldwell and Michael Seibel ("Understanding Investor Terms & Incentives || Rookie Mistakes", part 1) recount YC founders giving up participating preferred and super pro rata terms they did not understand in exchange for headline valuation asks. ([source](https://www.youtube.com/watch?v=wnyI7ZM_Mrk))

### `BIZ-160` — startup_board_governance (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER surrender majority control of your startup's board of directors in order to close an early $1M financing round.
- **WHEN:** Structuring governance terms during a seed or early-stage raise around the $1M check size.
- **WHY:** Once investors hold majority board control, they possess the legal authority to terminate the founders, resulting in founders actually getting fired from the company they started.
- **PROOF:** Y Combinator ("Understanding Investor Terms & Incentives || Rookie Mistakes", part 1) describes founders who gave up board control to raise $1M and were subsequently fired from their own companies. ([source](https://www.youtube.com/watch?v=wnyI7ZM_Mrk))

### `BIZ-162` — investor_incentive_alignment (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER take venture capital from investors lacking billion-dollar exit experience without verifying their documents do not optimize for forced $10M-$20M sales.
- **WHEN:** Evaluating term sheets from local, international, or smaller funds pitched on local expertise rather than a track record of public-scale companies.
- **WHY:** Investors who have never experienced a billion-dollar outcome structure legal terms to protect their fund against dying on small deals, misaligning incentives toward premature $10M-$20M exits instead of building a massive company.
- **PROOF:** Y Combinator ("Understanding Investor Terms & Incentives || Rookie Mistakes", part 1) highlights international and local investors who have never seen a $1B deal and structure documents to protect their fund via $10M-$20M base-hit exits. ([source](https://www.youtube.com/watch?v=wnyI7ZM_Mrk))

### `BIZ-163` — venture_round_syndication (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT treat a partial-commitment term sheet (such as $1M committed on a $3M round requiring you to raise $2M elsewhere) as a closed or guaranteed round.
- **WHEN:** Receiving a high-valuation term sheet where the lead investor commits only a fraction of the stated round size.
- **WHY:** Despite looking like a signed $3M financing at a flattering valuation, the funding is unclosed and leaves the founder stuck scrambling to syndicate the missing $2M before any deal can actually close.
- **PROOF:** Y Combinator ("Understanding Investor Terms & Incentives || Rookie Mistakes", part 1) flags the trap where an investor gives a $3M term sheet at a great valuation while only committing $1M and forcing founders to hunt for the remaining $2M. ([source](https://www.youtube.com/watch?v=wnyI7ZM_Mrk))

### `BIZ-165` — product_audience_focus (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT keep building a broad horizontal product for a user base your founding team dislikes or lacks genuine affinity for after early growth appears.
- **WHEN:** Observing real users adopt an early platform whose demographics or use cases do not match who the founders actually care about serving.
- **WHY:** General excitement about a technology (like democratizing live video) cannot sustain product intuition when you do not love the actual users; refocusing on a user group a founder genuinely loves (like Emmett with gamers at Twitch) is required to unlock real product execution.
- **PROOF:** Michael Seibel (Y Combinator, "The Biggest Mistakes First-Time Founders Make", part 1) cites early Justin.tv struggling because the founders were not in love with the users adopting general live video until Emmett Shear refocused the company around gamers to create Twitch. ([source](https://www.youtube.com/watch?v=D56QeyyQMLI))

### `BIZ-177` — web3_tokenomics_securities_compliance (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER assume a crypto project is safe from securities enforcement just because the base token itself avoids security classification.
- **WHEN:** Designing Web3 tokenomics and smart contracts where platform fees route through a primary staking contract or centralized custodians.
- **WHY:** Regulators can bypass the token itself and sanction the fee-linked staking smart contract as an unregistered securities vending machine or target centralized custodians like Coinbase, Binance, or Gemini, cutting off user access.
- **PROOF:** HN veteran yieldcrv in the Web3 startup postmortem thread, detailing how even an unproblematic token leaves a project exposed when regulators sanction its fee-linked staking contract or centralized custodians. ([source](https://news.ycombinator.com/item?id=36672447))

### `BIZ-180` — consumer_hardware_appliance_strategy (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT ship a locked-down, crippled-PC consumer hardware appliance whose main differentiator is a shiny UI over restricted capability.
- **WHEN:** Designing a living-room hardware product (such as a set-top box) that competes against general-purpose laptops or HTPCs connected via HDMI.
- **WHY:** Walled-garden restrictions on codecs, apps, and sources frustrate real users; customers repeatedly choose an ugly, unconstrained PC that plays everything reliably over a polished appliance that limits utility.
- **PROOF:** HN veteran ChrisNorstrom in the Bye-bye Boxee postmortem thread, explaining why set-top boxes like Boxee, GoogleTV, and AppleTV fail against a standard HDMI-connected PC. ([source](https://news.ycombinator.com/item?id=5990342))

### `BIZ-181` — open_source_commercialization_hardware (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER fork an active open-source project, close the source, and shut down third-party addons unless you can fund ongoing maintenance alone.
- **WHEN:** Commercializing an open-source media or software stack onto dedicated consumer hardware with an OEM partner like D-Link.
- **WHY:** Closing the source severs upstream community fixes and kills the addon ecosystem; when your company or OEM partner inevitably fails to keep up with updates, users abandon your hardware for cheap open boards like Raspberry Pi running upstream code.
- **PROOF:** HN veteran buster in the Bye-bye Boxee postmortem thread, noting Boxee's management killed a strong product by forking XBMC, closing the source, shutting down addons, and failing to ship updates via D-Link. ([source](https://news.ycombinator.com/item?id=5990342))

### `BIZ-188` — b2b_debtor_vs_supplier_underwriting (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT deploy supplier-credit factoring or marketplace checkout underwriting inside B2B vertical SaaS where thin-file subcontractors bill enterprise buyers on 30-90 day terms.
- **WHEN:** When a construction, staffing, or logistics vertical SaaS platform embeds instant invoice payouts for subcontractors waiting on corporate debtors.
- **WHY:** Underwriting the SMB supplier rejects creditworthy invoices owed by blue-chip buyers due to thin supplier credit files, while checkout-oriented marketplace engines lack dual-sided verification—causing either near-zero financing adoption or fake-invoice spoofing fraud losses.
- **PROOF:** Aria's B2B vertical-SaaS financing analysis (citing staffing platform Job&Talent, 300,000 workers across 10 countries and EUR 1.8B 2024 revenue) shows shifting from supplier factoring to buyer-underwritten invoice advances with KYB liveness cut financing lead time from 14 days to 24 hours. ([source](https://www.helloaria.eu/resources/which-embedded-financing-providers-work-with-vertical-saas-platforms-not-just-marketplaces/))

### `BIZ-198` — captive_bank_ma_shutdown (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER tether a consumer neobank's deposit base and brand survival to a single parent bank without portability covenants in the event of parent M&A.
- **WHEN:** Operating a digital banking brand owned by or exclusively tethered to a traditional regional bank parent.
- **WHY:** Traditional bank acquirers value low-cost core deposits rather than high-burn consumer fintech UX teams; when the parent bank is acquired or restructures, the new megabank parent sunsets the independent sub-brand to migrate depositors onto its legacy core and eliminate duplicate compliance overhead.
- **PROOF:** Neobank pioneer Simple was acquired by BBVA for $117M in 2014, then permanently shut down in 2021 when BBVA sold its U.S. operations to PNC, stranding Simple's loyal user base. ([source](https://www.fintechfutures.com/paytech/bbva-shutters-simple-after-paying-117m-for-it-in-2014))

### `BIZ-241` — merchant_reserve_insolvency (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT treat a 10-20% 180-day rolling reserve as bankruptcy-remote escrowed cash or accept uncapped reserves with thinly capitalized payment facilitators.
- **WHEN:** When negotiating merchant processing agreements and working capital facilities for high-risk subscription or delayed-fulfillment businesses.
- **WHY:** Rolling reserves are legally collateral held on the processor's balance sheet or pooled FBO account, often held 180 days and extendable up to 540 days; if the PSP fails or freezes funds on a volume drop, the merchant becomes an unsecured creditor while cardholders can still file chargebacks directly against the merchant.
- **PROOF:** Ballerine Merchant Reserve Account & Cyogate Rolling Reserve analyses: Acquirers withhold 5-20% for 120-180 days (extendable up to 540 days for long-cycle subscriptions/delivery) as unsegregated collateral rather than merchant-owned escrow, converting merchant reserves into unsecured claims on PSP insolvency. ([source](https://ballerine.com/glossary/reserve-merchant-reserve-account))

### `BIZ-273` — gig_rebalancing_unit_economics (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT rely on non-swappable batteries with gig-contractor retrieval bounties when average fare revenue per ride is under $5.
- **WHEN:** When designing charging logistics and battery architecture for dockless micro-mobility fleets.
- **WHY:** Whole-vehicle overnight pickup bounties scale steeply for stranded or dispersed units, turning charging and retrieval into the single largest variable cost per trip; a single $10-$20 retrieval bounty wipes out the gross contribution of multiple entire charge cycles.
- **PROOF:** Leaked Bird financial data showed $3.65 average revenue per ride (at $1.00 unlock + $0.15/min) yielding ~$0.70 net ride profit (19% margin) before depreciation and overhead, as charging alone cost ~$1.72 per ride on top of $0.51 maintenance, while "Charger"/"Juicer" bounties ranged from $3-$6 standard up to $10-$20 for hard-to-find units. ([source](https://news.crunchbase.com/venture/the-revenue-costs-and-margins-behind-birds-scooters/))

### `BIZ-281` — checkout_surface_disintermediation (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER build a standalone one-click checkout layer without owning either the merchant storefront platform or the underlying payment vault
- **WHEN:** Building B2B2C fintech, checkout, or identity middleware that sits on top of existing commerce platforms and PSPs
- **WHY:** Incumbents that already hold merchant relationships and saved payment credentials can ship the identical UX natively at zero customer acquisition cost, rendering a third-party button redundant and impossible to distribute.
- **PROOF:** Fast raised $124.5M ($102M Series B led by Stripe on Jan 26, 2021 at ~$580M valuation) yet earned only ~$600k in 2021 revenue (1/50th of rival Bolt) while burning up to $10M/month; NPR's Feb 2022 investigation found named partners did not deploy Fast across all products, and Fast shut down April 5, 2022 as Shopify Shop Pay and Stripe Link owned the native checkout surface. ([source](https://www.venturegraph.me/articles/fast-startup-failure-2022))

### `BIZ-283` — statutory_recall_remediation_priority (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER budget Chapter 11 reorganizations or liquidations assuming federal safety recalls can be satisfied by supplying parts while shifting repair labor onto vehicle owners.
- **WHEN:** When modeling distressed OEM restructuring waterfalls or Chapter 11 wind-downs involving NHTSA-regulated motor vehicles.
- **WHY:** Federal motor vehicle safety law prohibits charging owners for recall repair labor; attempting a parts-only carve-out triggers DOJ/NHTSA objections that block bankruptcy plan confirmation until full parts-and-labor remediation is funded.
- **PROOF:** On September 18, 2024, Fisker proposed covering recall parts while requiring Ocean owners to pay labor out-of-pocket; on October 7, 2024, the DOJ (for NHTSA) objected that shifting recall labor costs to owners is illegal, forcing Fisker to reverse and fund full recall remediation before its Chapter 11 plan was confirmed on October 16, 2024 (TechCrunch timeline). ([source](https://techcrunch.com/2025/08/30/the-fall-of-ev-startup-fisker-a-comprehensive-timeline/))

### `BIZ-285` — non_captive_user_adoption_risk (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER roll out high-friction, multi-step ERP order-entry workflows to independent commission-only sellers who lack salaried employer lock-in
- **WHEN:** Replacing order-management or CRM front-ends used by contractors, franchisees, gig workers, or direct-sales representatives
- **WHY:** Salaried staff must endure broken enterprise UX, whereas independent part-time sellers have near-zero switching costs and immediately churn when administrative friction exceeds their modest earnings margin, destroying the revenue base before bugs can be patched.
- **PROOF:** Avon piloted its SAP + WebSphere 'Service Model Transformation' ('Promise') system in Canada in May 2013; login failures, unsaved orders, and added steps drove ~16,000 part-time Canadian reps to quit (over one-third under one 300-rep leader), forcing global cancellation in Dec 2013 with a $100M–$125M write-down. ([source](https://www.computerworld.com/article/1509310/avon-halts-work-on-big-sap-implementation-cites-lack-of-roi.html))

### `BIZ-287` — kpi_gaming_replenishment_override (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT tie local store or supply-chain KPIs to in-stock percentages while permitting manual overrides of automated ERP replenishment triggers during data failures
- **WHEN:** Managing distributed retail or fulfillment operators under strict KPI targets during an unstable ERP rollout
- **WHY:** Manual overrides to hit surface KPIs sever the closed-loop demand-sensing signal between point-of-sale and vendor purchasing, masking catastrophic inventory divergence until physical cash burn forces liquidation.
- **PROOF:** Target Canada postmortems documented staff bypassing data blocks with ad-hoc manual entries and overriding or switching off automated SAP replenishment triggers to game local in-stock KPIs, distorting true demand signals to suppliers and blinding Minneapolis headquarters to systemic collapse. ([source](https://contra.com/p/WFllBMqr-industry-research-target-canada-sap-failure))

### `BIZ-297` — covenant_trap (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER rely on unmonetized fee-simple real estate as a future PropCo liquidity escape hatch once an LBO enters operating distress.
- **WHEN:** When a leveraged operator's downside thesis assumes owned stores or real estate can be carved out and refinanced during an operational downturn.
- **WHY:** Secured credit-agreement covenants restrict asset transfers and spin-offs precisely when leverage or coverage ratios trip in distress, bolting shut the PropCo escape hatch until Chapter 11 liquidation.
- **PROOF:** Toys "R" Us Ch. 11 (2017): A planned "Propco" real-estate spinoff intended to unlock value from owned store properties was blocked by bank debt covenants once Toys "R" Us entered distress, forcing the Sept 2017 Chapter 11 petition and 2018 liquidation. ([source](https://privateequitymodels.com/blog/toys-r-us-lbo-failure))

### `BIZ-298` — dividend_recapitalization (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT authorize debt-funded dividend recapitalizations on internal board reviews alone without an independent third-party solvency opinion.
- **WHEN:** When a PE-backed company raises asset-backed debt to fund extraordinary cash distributions to shareholders while facing secular demand pressure.
- **WHY:** Bankruptcy constructive-fraud provisions require zero malicious intent; if the payout leaves the borrower with unreasonably small capital or unable to pay debts as they mature, directors face personal liability exposure and estates face clawback litigation.
- **PROOF:** Payless ShoeSource Ch. 11 (2017): Following its 2012 LBO from Collective Brands, Payless borrowed to pay PE owners ~$350M across two dividend recaps; after its 2017 Ch. 11 filing, the UCC pursued constructive fraudulent-conveyance claims, forcing a $25M settlement (~20 cents on the dollar) to unsecured trade creditors. ([source](https://www.stout.com/en/insights/commentary/bankrupt-payless-shoesource-investigates-dividends-to-pe-sponsors))

### `BIZ-299` — sale_leaseback_structuring (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER strip a restaurant or retail operator's owned land via sale-leaseback without stress-testing four-wall EBITDAR against 2%+ annual rent escalators.
- **WHEN:** When financing a buyout by converting an operator's debt-free, owned store footprint into long-term triple-net third-party leases.
- **WHY:** Replacing zero-rent property ownership with escalating leases locks permanent fixed overhead onto marginal locations, turning normal traffic fluctuations into structural cash burn that forces bankruptcy even while customers are still showing up.
- **PROOF:** Red Lobster Ch. 11 (May 20, 2024): After buying Red Lobster for >$2.1B in 2014, Golden Gate Capital sold >500 restaurant properties for $1.5B in a sale-leaseback with 2% annual rent increases; by 2024, rent exceeded $190M/yr ($64M on underperforming sites), cash dropped from $100M to <$30M in six months, and net losses hit $76M. ([source](https://www.restaurantdive.com/news/bad-real-estate-deal-sunk-red-lobster/718267/))

### `BIZ-301` — private_label_working_capital (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT pivot from national brands to imported private labels while simultaneously cutting traffic-driving coupons on legacy distribution systems.
- **WHEN:** When executing a retail gross-margin turnaround by replacing fast-turn domestic brands with overseas-sourced private-label assortments.
- **WHY:** Overseas private labels lengthen working-capital lockup and freight lead times; when outdated DCs stall replenishment and loyal shoppers lose familiar national brands and traffic coupons, customers defect permanently.
- **PROOF:** Bed Bath & Beyond Ch. 11 (2021–2023): Under CEO Mark Tritton, BBBY pushed private labels from 10% toward 30% across 10 new brands while cutting 20% coupons; port backups left shelves empty, causing ~$100M lost sales in Q3 2021 and ~$175M in Q4 2021, a $1.5B FY21 revenue drop, and ~$650M/quarter cash burn before 2023 liquidation. ([source](https://restructuringnewsletter.com/p/bed-bath-bankrupt))

### `BIZ-304` — commercial_lease_rejection (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT assume Chapter 11 administrative-priority rules guarantee uninterrupted cash rent collection between the petition date and lease rejection.
- **WHEN:** When a commercial tenant files Chapter 11 mid-month and stretches its statutory Section 365(d)(4) assumption-or-rejection timeline.
- **WHY:** Bankruptcy courts can grant up to 60-day extensions for post-petition lease obligations and defer mid-month stub rent, trapping landlords into funding property taxes, utilities, and mortgages while the automatic stay bars eviction.
- **PROOF:** WeWork Ch. 11 (Nov 2023, D.N.J.): Landlord guidance on WeWork's Chapter 11 noted the automatic stay bars eviction and security-deposit draws, courts can defer post-petition rent performance up to 60 days across a 120+90 day decision window, and debtors may avoid timely payment of mid-month "stub rent." ([source](https://www.legal500.com/intelligence/united-states/real-estate-and-construction/wework-files-chapter-11-issues-for-landlords))

### `BIZ-307` — dividend_recapitalization (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT rely on a pre-negotiated restructuring agreement with senior secured lenders to immunize sponsor dividend recaps from UCC litigation holds.
- **WHEN:** When entering Chapter 11 with senior-lender consensus while pre-petition debt-funded sponsor distributions remain inside fraudulent-transfer lookback windows.
- **WHY:** An Official Committee of Unsecured Creditors gains standing to investigate pre-petition recaps and threaten director clawbacks, forcing senior-backed plans to pay substantial settlement carve-outs to clear confirmation.
- **PROOF:** Payless ShoeSource Ch. 11 (2017): Despite a restructuring agreement already in place with senior secured lenders, the unsecured creditors' committee's probe into ~$350M in pre-bankruptcy PE dividend recaps forced Payless to pay $25M (~20 cents on the dollar, far above baseline recovery) to settle and confirm its reorganization. ([source](https://www.stout.com/en/insights/commentary/bankrupt-payless-shoesource-investigates-dividends-to-pe-sponsors))

### `BIZ-312` — forecasting_architecture (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER replace advance retailer commitment signals with black-box historical demand-forecasting algorithms in long-lead-time futures-order manufacturing.
- **WHEN:** When manufacturers with 6–9 month production cycles attempt to replace pre-committed dealer orders with statistical historical-sales extrapolation.
- **WHY:** Unstandardized historical POS data cannot predict volatile new-release demand without retailer consensus input, causing automated factory over-commitments that require pulling short/medium-range planning back to deterministic order-and-invoice ERP ledgers.
- **PROOF:** Nike Supply Chain postmortem (2001–2004): after >$100M in lost footwear sales from algorithmic over/under-ordering across 120,000 products, Nike dropped i2 for short/medium sneaker planning in spring 2001 and moved planning into SAP's order/invoice-grounded ERP. ([source](https://www.cio.com/article/264637/enterprise-resource-planning-nike-rebounds-how-nike-recovered-from-its-supply-chain-disaster.html))

### `BIZ-313` — syndicate_governance (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER allow insurance brokers to own syndicate managing agencies or let follow-underwriters mimic a lead rate without aggregate exposure tracking
- **WHEN:** When an underwriting market rapidly expands capacity with passive capital while brokers control managing agencies and syndicates herd behind lead underwriters
- **WHY:** Brokers extract commissions on every retrocession turn and steer toxic exposures onto outsider "dustbin" syndicates while reserving prime risks for insider "baby" syndicates, and lead-follow herding suppresses skepticism until unlimited-liability investors face catastrophic personal calls
- **PROOF:** Lloyd's of London crisis (1970–1996, Economic History Society): Lowered wealth thresholds grew unlimited-liability Names from 6,000 to >32,000 by 1988; broker-controlled agencies churned LMX (>25% of Lloyd's business by 1990) and offloaded bad risks onto outsider "dustbin" syndicates, ending in a £3.1B 1996 settlement and 80% corporate capital takeover ([source](https://ehs.org.uk/delusions-of-competence-the-near-death-of-lloyds-of-london-1980-2002/))

### `BIZ-317` — regulatory_arbitrage (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER rely on a narrow depository thrift charter supervisor to satisfy consolidated group oversight over a global OTC derivatives subsidiary
- **WHEN:** When a conglomerate shops for a weak home-country regulator under cross-border equivalence rules while booking complex derivatives in an unregulated foreign unit
- **WHY:** Resource-starved examiners defer inspections of unfamiliar off-balance-sheet derivatives even after initial margin disputes erupt, leaving regulators blind to $2.7T derivatives books and systemic contagion until days before collapse
- **PROOF:** OTS supervision of AIG (2004–2008, FCIC Final Report Ch. 19): OTS sought EU FCD consolidated-supervisor status in 2004–2005 despite lacking swaps staff ("a gnat on an elephant"), deferred a July 2007 CDS review one week before Goldman's first collateral call as "too small to be measured," and launched an in-depth review only 10 days before the Sept 2008 rescue ([source](https://fcic-static.law.stanford.edu/cdn_media/fcic-reports/fcic_final_report_chapter19.pdf))

### `BIZ-326` — bank_cre_distress (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER treat falling CRE CLO or agency delinquency rates as proof that regional bank multifamily balance-sheet credit is stabilizing
- **WHEN:** When 30-89 day bank past-due loans remain flat (~0.30%) while 90+ day late and nonaccrual multifamily balances jump abruptly at $1B-$10B regional banks
- **WHY:** Securitized loans report monthly and resolve via modifications, whereas bank balance-sheet loans lack monthly loan-level disclosure and jump directly into 90+ day nonaccrual when stale appraisals fall below loan balances and modification deadlines expire.
- **PROOF:** CRED iQ's November 30, 2026 analysis of bank regulatory filings showed delinquent bank multifamily loans jumped from $9.4B (1.41%) in June 2026 to $11.7B (1.74% of $675B, highest since Q1 2013), with $1B-$10B banks surging from 1.05% to 2.69% and Midwest banks jumping from 0.92% to 1.71% while CRE CLO delinquency fell from 10.18% to 5.08%; Orlando's Lorenzo at East Mil dropped from $88.7M (July 2022) to $48.9M (Aug. 2026) below its $50.8M loan. ([source](https://cred-iq.com/blog/))

### `BIZ-333` — mezzanine_ucc_foreclosure (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT execute a UCC Article 9 equity foreclosure on a mezzanine loan without capital committed to service senior debt and cure cash-trap covenants
- **WHEN:** When property valuation approaches the senior mortgage attachment point or senior cash traps block distributions to the mezzanine borrower
- **WHY:** Because a mezzanine loan holds only an equity pledge rather than a real property lien, a 30-90 day UCC Article 9 foreclosure wipes out common equity but inherits the property subject to the senior mortgage; without cash to cure senior defaults, a subsequent senior foreclosure wipes out 100% of the mezzanine position.
- **PROOF:** Janover's December 30, 2026 mezzanine financing analysis documents typical capital stacks at 75%-85% combined LTV (up to 90%) and 10%-18% interest-only mezz coupons over 2-5 year terms where UCC Article 9 equity foreclosures complete in 30-90 days solely on pledged entity interests—leaving the senior mortgage intact and requiring the foreclosing mezz lender to step into the borrower's shoes and continue servicing senior debt. ([source](https://janover.pro/glossary/mezzanine-financing))

### `BIZ-338` — compliance_metric_gaming (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER use third-party forbearance contractors or OPEID campus consolidations to push defaults past the 3-year Cohort Default Rate window or mask 90/10 breaches.
- **WHEN:** When borrower loan defaults spike sharply in year 4 after the statutory 3-year CDR measurement window closes or multi-campus OPEIDs are merged.
- **WHY:** Serial forbearance temporarily suppresses measured default rates while capitalizing interest onto distressed borrowers, and OPEID mergers mask failing campuses; both invite risk-based program reviews, borrower-defense group claims, and sudden Title IV eligibility revocation.
- **PROOF:** The October 2016 ITT Collapse report (citing the 2012 Senate HELP investigation of 30 for-profit chains) documented schools hiring contractors to steer at-risk borrowers into deferment and forbearance purely to push defaults beyond the 3-year CDR window (even as sector CDRs rose 32.6% from 17.5% in 2005 to 22.6% in 2008) and consolidating >90%-aid campus OPEIDs with <90% campuses to evade federal sanctions. ([source](https://vetsedsuccess.org/wp-content/uploads/2016/10/itt-tech-collaspe-white-paper.pdf))

### `BIZ-344` — channel_concentration_and_churn (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER treat Month-1 viral TikTok spike revenue as stable SaaS MRR when 100% of signups arrive from algorithmic short-form feeds
- **WHEN:** When committing fixed costs or forecasting recurring revenue immediately after a viral TikTok breakout
- **WHY:** Social-feed curiosity traffic carries high initial churn compared to search intent, and algorithmic distribution cools quickly after a breakout clip. Scaling fixed overhead against Month-1 peak revenue creates an immediate cash crunch when monthly revenue decays.
- **PROOF:** Natural Write (Nikita and Evgeniy, Starter Story) hit $100K in 90 days driven by a ~4M-view viral TikTok peak on one account, yet monthly revenue declined every month—$41,000 in Month 1, $32,000 in Month 2, and $27,000 in Month 3—reflecting impulse-traffic churn and algorithmic decay while keeping infra at $65/month. ([source](https://www.youtube.com/watch?v=1nfPvJKrYYQ))

## Tier B — Behavioral, Cognitive & Social Mechanics (18)

### `BIZ-135` — startup_corp_dev_ma (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT take meetings with corporate development when your fast-growing startup is under a year old or in a mid-stage growth phase and you do not want to sell immediately.
- **WHEN:** Receiving inbound meeting requests from a larger company's Corporate Development ("corp dev") team while growing an early-stage startup.
- **WHY:** Corp dev exists strictly to acquire companies; engaging mid-stage when you lack mature valuation leverage consumes scarce executive attention in a grueling process that typically ends in a surprisingly low offer or wasted months.
- **PROOF:** Paul Graham in "Don't Talk to Corp Dev" states it is usually a mistake for promising startups under a year old to even speak with corp dev, noting exceptions only when doing terribly (about to die) or really well (commanding high prices). ([source](https://paulgraham.com/corpdev.html))

### `BIZ-156` — trademark_dispute_insolvency_leverage (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT surrender an exact-match domain or settle a trademark threat for free when you can offer to sell the domain and LLC or dissolve as planned.
- **WHEN:** Receiving a hostile trademark lawsuit threat while operating an exact-match domain and already planning to wind down within two months.
- **WHY:** Capitulating for free forfeits your only salvageable assets to offset losses, whereas offering to sell the domain and LLC—or taking two months for paperwork and shutting down if sued—forces an unreasonable claimant to waste legal fees suing a dissolved entity while alienating the domain owner.
- **PROOF:** HN practitioner trevelyan in "Ask HN: My Startup is Going to Die Because I Messed Up" recommends offering to sell the domain and LLC to cut losses, buying two months for paperwork, and shutting down if sued so the claimant wastes legal fees on a defunct company and alienates the exact-match domain holder. ([source](https://news.ycombinator.com/item?id=2622238))

### `BIZ-098` — solo_founder_resilience (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT run a first-time venture-backed startup as a solo founder without a peer co-founder to absorb operational and emotional load.
- **WHEN:** First-time founders entering high-intensity accelerators or early company building without a co-founder.
- **WHY:** Underestimating extreme startup emotional stress leaves solo founders isolated, driving them to lean on investors or accelerator partners as pseudo-cofounders—degrading advisory boundaries while failing to share real execution load.
- **PROOF:** Michael Seibel (Y Combinator) cited lack of a co-founder as a major driver of YC startup failure, noting that solo first-time founders routinely try to adopt their YC group partner as a surrogate co-founder. ([source](https://www.youtube.com/watch?v=ZLLPW2Z2cCg))

### `BIZ-122` — startup_cofounder_formation (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT launch a startup as a solo founder without at least one committed cofounder alongside you.
- **WHEN:** Founding a new startup venture and deciding whether to incorporate solo or recruit partners.
- **WHY:** Going solo signals a vote of no confidence—suggesting even friends who know you best refused to join—and leaves you without peers to sanity-check bad decisions or sustain morale during severe lows where mutual obligation keeps cofounders from quitting.
- **PROOF:** Paul Graham (Y Combinator) in "The 18 Mistakes That Kill Startups" observes that almost no successful startups had a single founder—even companies perceived as solo-founded like Oracle actually had cofounders. ([source](https://paulgraham.com/startupmistakes.html))

### `BIZ-124` — startup_market_selection (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT deliberately pick a tiny, marginal market niche solely to avoid facing competitors.
- **WHEN:** Evaluating and narrowing down target markets or product scopes during early startup ideation.
- **WHY:** Any genuinely valuable product inevitably attracts competition; the only reliable way to avoid competitors is to build something unimportant, so optimizing against competition unconsciously traps you in marginal, low-upside problems.
- **PROOF:** Paul Graham in "The 18 Mistakes That Kill Startups" compares shrinking from big problems to an eight-year-old closing his eyes and holding up his glove to avoid being hit by a fly ball rather than trying to catch it. ([source](https://paulgraham.com/startupmistakes.html))

### `BIZ-134` — startup_founder_commitment (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT hedge your startup with parallel life commitments—such as staying in grad school, moving home, or taking consulting work—while claiming you will keep building it.
- **WHEN:** Deciding whether to commit full-time to a startup versus keeping an academic, geographic, or consulting fallback active.
- **WHY:** Parallel commitments create a socially acceptable escape hatch ("we had a startup on the side that didn't go anywhere"), undermining the all-in resolve and fear of visible failure needed to survive inevitable existential crises.
- **PROOF:** Paul Graham in "How Not to Die" warns that any sentence ending with "but we're going to keep working on the startup" signals big trouble, contrasting part-time grad-school founders with Octopart dropping out and committing completely. ([source](https://paulgraham.com/die.html))

### `BIZ-136` — startup_ma_negotiation_psychology (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT agree to corp dev meetings out of flattery, curiosity to "see their offer," or fear of offending a big company by declining.
- **WHEN:** Drafting a response to an inbound corp dev inquiry when you have no intention of selling the company right now.
- **WHY:** Corp dev never emails an instant buyout number; entering talks out of politeness or curiosity plants an imaginary windfall in your head that shatters operating flow and erodes morale while dragging you through a months-long distraction.
- **PROOF:** Paul Graham in "Don't Talk to Corp Dev" explains that declining with "Sorry, we're focusing on growing the company" earns Big Company founders' respect, whereas taking the meeting disrupts startup flow like asking a marathoner at mile 20 if they want to rest. ([source](https://paulgraham.com/corpdev.html))

### `BIZ-137` — ma_corp_dev_negotiation (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT take even an initial exploratory meeting with corporate development if you are not ready to sell your company right now.
- **WHEN:** When an acquirer's corp dev team invites your startup for a casual introductory chat while you are still mid-game and not actively seeking an immediate exit.
- **WHY:** Corp dev is measured solely on how cheaply they buy you; taking the first meeting exposes you to demoralizing lowball offers, triggers mid-game fatigue like hearing a final whistle, and pulls you down a manipulative acquisition slope.
- **PROOF:** Paul Graham in 'Don't Talk to Corp Dev', comparing abstaining from the first M&A meeting to John D. Rockefeller avoiding alcoholism by never taking the first drink. ([source](https://paulgraham.com/corpdev.html))

### `BIZ-138` — ma_corp_dev_negotiation (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT treat an agreed acquisition price with corporate development as a locked-in deal or rely on the acquirer's benevolent company reputation.
- **WHEN:** When negotiating an M&A exit with an acquirer's corporate development team after both sides appear to have agreed on a purchase price.
- **WHY:** Corp dev teams routinely return after a seemingly done deal claiming a superior vetoed the price and slashing the offer by more than half, magnified by large-company indecisiveness whose flakiness is indistinguishable from dishonesty.
- **PROOF:** Paul Graham in 'Don't Talk to Corp Dev', recounting nasty M&A tricks pulled by Google corp dev on a YC startup ('I don't think corp dev got the memo' on Don't be Evil) and noting post-agreement 50% price cuts happen all the time. ([source](https://paulgraham.com/corpdev.html))

### `BIZ-145` — venture_investor_filtering (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT take meetings from cold emails sent by VC associates, even when your startup is actively in fundraising mode.
- **WHEN:** When an associate at a venture capital firm sends a cold email asking to meet and learn more about your company.
- **WHY:** Actual venture deals do not originate from VC associate cold outreach; taking those meetings drains scarce founder attention during a concentrated raise with practically zero probability of closing capital.
- **PROOF:** Paul Graham in 'Fundraising Survival Guide', stating flatly that founders should not meet off cold emails from VC associates even while fundraising because 'deals don't happen that way.' ([source](https://paulgraham.com/fr.html))

### `BIZ-147` — investor_commitment_verification (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT treat encouraging investor language as a yes; NEVER count a commitment unless it is an unequivocal written offer with no contingencies.
- **WHEN:** When an investor uses warm, positive phrasing that sounds like an imminent commitment after a pitch or diligence meeting.
- **WHY:** Investors stall or silently stop replying to emails to preserve a free option on your round; combining their ambiguous phrasing with founder wishful thinking wastes weeks of runway unless you immediately test reality in writing.
- **PROOF:** Paul Graham in 'Fundraising Survival Guide', describing the YC protocol requiring founders to request written confirmation of any perceived commitment to flush out investor sketchiness or founder wishful thinking. ([source](https://paulgraham.com/fr.html))

### `BIZ-150` — investor_diligence_tracking (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT leave an investor meeting without asking what exact steps remain before wiring money, or judge standing by words instead of actions.
- **WHEN:** When concluding any meeting with a prospective investor during active fundraising and assessing how close you are to a check.
- **WHY:** Investors habitually project more enthusiasm than they feel; failing to pin down partner meetings, open issues, and timelines leaves you blind to stalling, whereas genuinely interested investors willingly walk through their internal approval track.
- **PROOF:** Paul Graham in 'Fundraising Survival Guide', advising inexperienced founders to confess they are fundraising noobs and explicitly ask how the investor's internal process works and where they stand on it. ([source](https://paulgraham.com/fr.html))

### `BIZ-170` — startup_hiring_personal_network (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT hire a pre-existing best friend into an operational startup role expecting standard employee accountability.
- **WHEN:** Recruiting for a dedicated role at an early-stage company (around 2.5 years in) where execution discipline is critical.
- **WHY:** Pre-existing friendship creates an implicit belief that normal workplace rules do not apply, leading the friend to cherry-pick interesting tasks, flake, or complain while stunting growth and forcing founders into exhausting micromanagement.
- **PROOF:** HN veteran testcase_delta in the Postmortem Samsamia thread, who brought a best friend into a 2.5-year-old startup and lost a year of growth before concluding it is far better to make friends through work. ([source](https://news.ycombinator.com/item?id=17169080))

### `BIZ-171` — cofounder_vetting_stress_testing (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER launch a high-pressure startup with a close friend unless you have already survived a severe mutual crisis together.
- **WHEN:** Selecting a co-founder or core partner from your personal circle before committing to multi-year startup stress.
- **WHY:** Normal social friendship conceals how someone reacts under acute financial or operational strain; startup pressure exposes their true crisis character for the first time, causing partners to bolt when things get ugly.
- **PROOF:** HN veteran plinkplonk in the Postmortem Samsamia thread, warning that startup pressure reveals true character even in best friends unless they have already proven they stay when going through hell. ([source](https://news.ycombinator.com/item?id=17169080))

### `BIZ-175` — engineering_leadership_product_ethics (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT take a senior engineering or tech-lead role on a product where acting in the user's best interest means telling them to uninstall.
- **WHEN:** Considering or staying in a product-heavy engineering role that requires modeling user personas to improve retention and growth.
- **WHY:** Good tech leads must think from the customer's perspective to ship useful features; if your honest persona check says users should quit the app, you either waste time on a doomed business or suffer burnout pushing harmful retention.
- **PROOF:** HN veteran nine_k in the Web3 startup postmortem thread, explaining why a tech lead cannot build retention features when the honest answer to a user's best interest is to discontinue and uninstall. ([source](https://news.ycombinator.com/item?id=36672447))

### `BIZ-091` — customer_discovery (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT withhold direct competitive-comparison questions from an active customer out of fear they will discover a rival and churn.
- **WHEN:** Early post-launch B2B engagements where the startup has an active customer alongside established competitors.
- **WHY:** Avoiding uncomfortable differentiation questions hides whether the customer sees any unique value beyond price, trapping the team in a 6-month false-positive feedback loop instead of exposing a missing moat on day one.
- **PROOF:** Alan Wang's startup worked with one customer for 6 months while avoiding asking why they were chosen over a competitor out of churn paranoia, only to learn at month 6 that price alone drove the choice. ([source](https://www.youtube.com/watch?v=M7CsbprY4JQ))

### `BIZ-179` — candidate_due_diligence_interviews (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** NEVER accept an engineering offer if interviewers cannot name the hiring manager, the exact position, or the first 5 things you will work on.
- **WHEN:** Evaluating a prospective employer during technical interviews to gauge internal operational clarity before joining.
- **WHY:** Interviewers who do not know the hiring manager, role name, or immediate 5 deliverables expose a chaotic, uncoordinated organization with no coherent onboarding or execution plan for your seat.
- **PROOF:** Starfighter co-founder Thomas Ptacek (elptacek) in the Ask HN: Starfighter postmortem thread, recounting interview loops where nobody could answer "What are the first 5 things you'll have me work on?" or name the hiring manager. ([source](https://news.ycombinator.com/item?id=37985450))

### `BIZ-331` — non_recourse_carveouts (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT terminate or modify easements, parking agreements, or ancillary contracts tied to CMBS collateral without written lender consent under due-on-transfer clauses
- **WHEN:** When an operator terminates an underperforming ancillary parking, access, or shared-service contract executed at loan origination without seeking senior lender consent
- **WHY:** Courts interpret "transfer" in non-recourse carve-outs broadly enough to capture termination of ancillary agreements tied to the mortgaged property, converting routine operational contract changes into full personal recourse.
- **PROOF:** In J.E. Robert Co. v. Signature Properties, LLC, 2010 WL 796774, at *13 (Conn. Super. Ct. Feb. 3, 2010), the borrower terminated a parking agreement it had been required to execute at origination; the Connecticut Superior Court broadly construed "transfer of any part of the property" to include terminating the ancillary parking agreement without lender consent, triggering personal recourse. ([source](https://www.diamondmccarthy.com/wp-content/uploads/2020/12/nonrecourse_carve_outs_badboy_guaranties_and_personal_liability_webinar.pdf))
