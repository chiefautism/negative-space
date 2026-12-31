# Business & Chapter 11 Bankruptcies (`182` constraints)

> SEC Chapter 11 & Item 4.02 restatements, DIP cliffs & scaling deaths  
> Pillar: [Business, Finance, Sales & Law](README.md) · [Root](../../README.md)

## Tier S — Hard Laws, Proofs, Filings, Recalls, Exploits & Precedents (80)

### `BIZ-002` — ar_hardware_unit_economics (`PRIMARY`)
- **DON'T:** DO NOT ship optical see-through AR headsets for production use before solving real/virtual lightfield blending, framerate lock, thermal dissipation, and dark-on-light occlusion.
- **WHEN:** Direct optical-overlay AR headset startups targeting production deployment rather than camera-passthrough VR.
- **WHY:** Optical see-through optics cannot physically render dark overlays over brighter real surfaces and struggle to match framerate, depth-of-field, and lightfields seamlessly—producing dizziness, heat discomfort, and broken immersion that stall developer adoption.
- **PROOF:** Developers working on Magic Leap documented heat, discomfort, dizziness, and software instability worse than a 2014 Oculus Rift DK2, while heavily funded AR headset startups including Daqri shut down amid immature hardware. ([source](https://news.ycombinator.com/item?id=20963881))

### `BIZ-003` — balance_sheet_maturity_classification (`PRIMARY`)
- **DON'T:** Do NOT classify short-term debt obligations or short-term deferred income tax balances as long-term items on the consolidated balance sheet.
- **WHEN:** When preparing consolidated balance sheets that separate current (short-term) from non-current (long-term) debt and deferred income tax balances.
- **WHY:** Placing short-term debt and deferred tax items into long-term lines overstates working capital and understates near-term obligations; even when debt covenants are not breached, the liquidity distortion constitutes a material misstatement requiring an Item 4.02 restatement.
- **PROOF:** Central Vermont Public Service Corp. restated its 2004 consolidated balance sheet to reclassify $10.8M of long-term debt to short-term and approximately $3.0M of deferred income taxes from long-term to short-term, alongside disclosing a material weakness in internal controls over financial reporting. ([source](https://www.sec.gov/Archives/edgar/data/18808/000001880806000036/fnl8k.htm))

### `BIZ-004` — bank_holding_company_ring_fencing (`PRIMARY`)
- **DON'T:** Do not assume a parent bank holding company's Chapter 11 bankruptcy filing forces the closure or operational freeze of its subsidiary bank branches.
- **WHEN:** Evaluating customer-facing deposit continuity or counterparty risk when a bank holding company enters Chapter 11 while its operating bank subsidiary remains outside bankruptcy/receivership.
- **WHY:** The parent holding company reorganizes its holding-company debt and DIP obligations under Bankruptcy Court jurisdiction as a separate legal entity from the chartered bank, allowing subsidiary branches to continue normal customer operations.
- **PROOF:** AmericanWest Bancorporation (2010-10-28 Form 8-K): When the holding company filed voluntary Chapter 11 in the Eastern District of Washington and entered a DIP Credit Agreement on October 28, 2010, it explicitly disclosed that "the Bank's branches shall remain open and will continue serving their customers as usual." ([source](https://www.sec.gov/Archives/edgar/data/726990/000119312510239975/d8k.htm))

### `BIZ-007` — bond_indentures (`PRIMARY`)
- **DON'T:** NEVER assume a consensual, prepackaged Chapter 11 reorganization petition avoids triggering an Event of Default and automatic debt acceleration under existing bond indentures.
- **WHEN:** Filing a voluntary prepackaged Chapter 11 petition for a parent and finance-subsidiary issuers/guarantors with standard bankruptcy-default indenture clauses.
- **WHY:** Standard indenture ipso facto provisions (such as Section 6.1(11)(a)(i)) define the mere commencement of a voluntary bankruptcy case as an immediate Event of Default, automatically accelerating full principal and obligations across the debt stack with zero grace period regardless of prepackaged creditor consent.
- **PROOF:** CEDC's April 7, 2013 voluntary Chapter 11 filing to effectuate a prepackaged reorganization constituted an Event of Default under Section 6.1(11)(a)(i) of CEDC FinCo's 2016 Notes Indenture, triggering automatic acceleration of outstanding debt under SEC "Chapter 11 Covenant 8-K: CENTRAL EUROPEAN DISTRIBUTION CORP  (CIK 0001046880) (2013-04-08)".04. ([source](https://www.sec.gov/Archives/edgar/data/1046880/000119312513145696/d518135d8k.htm))

### `BIZ-008` — cash_flow_reporting (`PRIMARY`)
- **DON'T:** Do not report losses on the disposal of assets as a reduction to capital expenditure (CapEx) cash outflows in Investing Activities instead of reconciling them within Operating Activities on the Statement of Cash Flows.
- **WHEN:** When preparing a GAAP Consolidated Statement of Cash Flows for a reporting period that includes both fixed-asset disposals at a loss and capital expenditures.
- **WHY:** A disposal loss is a non-cash charge embedded in Net Income that must be added back in Operating Activities; netting it against Investing CapEx outflows artificially lowers Investing cash outflows and inflates Operating cash outflows dollar-for-dollar while leaving net cash unchanged.
- **PROOF:** BRC Inc. (SEC Form 8-K, 2024-03-06) restated its Q3 2023 Form 10-Q Consolidated Statement of Cash Flows after discovering losses on asset disposals were subtracted from CapEx outflows rather than reported in Operating Activities, overstating cash used in operating activities and understating cash used in investing activities by $4.4 million. ([source](https://www.sec.gov/Archives/edgar/data/1891101/000114036124011734/ef20023446_8k.htm))

### `BIZ-009` — cash_flow_reporting (`PRIMARY`)
- **DON'T:** Do not calculate the non-cash portion of capital expenditures using unverified or improper working-capital/accrual netting methods when preparing the Statement of Cash Flows.
- **WHEN:** When separating cash capital expenditures from non-cash fixed-asset additions (such as unpaid CapEx in accounts payable or accrued liabilities) across Operating and Investing cash flows.
- **WHY:** An error in isolating non-cash CapEx misallocates cash outflows between Operating Activities and Investing Activities while cancelling out in total net change in cash, corrupting both Operating Cash Flow and reported CapEx without triggering any balance-sheet or income-statement discrepancy.
- **PROOF:** BRC Inc. (SEC Form 8-K, 2024-03-06) disclosed that an incorrect method for calculating the non-cash portion of capital expenditures in its Q3 2023 Form 10-Q overstated cash used in operating activities and understated cash used in investing activities by approximately $2.3 million, with zero impact on cash balances, balance sheet, or income statement. ([source](https://www.sec.gov/Archives/edgar/data/1891101/000114036124011734/ef20023446_8k.htm))

### `BIZ-010` — chapter11_equity_and_warrant_wipeout (`PRIMARY`)
- **DON'T:** NEVER price or hold post-petition OTC 'Q'-suffixed common stock, exercisable warrants, or employee equity-incentive awards as retaining residual recovery value once a debtor confirms a Chapter 11 plan of liquidation.
- **WHEN:** After an exchange-listed company files Chapter 11, transitions to OTC trading (e.g., TRKAQ / TRKAWQ), and confirms a Joint Chapter 11 Plan of Liquidation.
- **WHY:** Post-petition OTC trading creates the appearance of live equity optionality between petition and confirmation, but on the confirmed Plan's Effective Date all outstanding common shares, shares issuable under equity incentive plans, and exercisable warrants are legally canceled and discharged with zero property or recovery distributed to holders.
- **PROOF:** Troika Media Group, Inc. Form 8-K (2024-04-01) (Bankr. S.D.N.Y.): after filing Chapter 11 on Dec 7, 2023 and shifting common stock and warrants to OTC trading as TRKAQ and TRKAWQ on Dec 18, 2023, the confirmed Joint Chapter 11 Plan of Liquidation became effective March 29, 2024, canceling and discharging all common shares, equity-plan award shares, and warrants with zero property distributed to holders. ([source](https://www.sec.gov/Archives/edgar/data/1021096/000162828024014061/trka-20240329.htm))

### `BIZ-011` — chapter11_tax_attribute_preservation (`PRIMARY`)
- **DON'T:** DO NOT allow unrestricted common-stock transfers or stockholder declarations of worthlessness without court-ordered notice, hearing, and ownership-disclosure procedures upon entering Chapter 11.
- **WHEN:** Immediately upon a publicly traded corporation filing a voluntary Chapter 11 petition while holding valuable tax attributes (e.g., J. C. Penney on May 15-16, 2020).
- **WHY:** Unrestricted post-petition transfers of common stock or stockholder declarations of stock worthlessness can impair or forfeit the debtor estate's tax attributes; without immediate court-enforced notice, hearing, and ownership-reporting restrictions binding current and potential stockholders, ordinary equity activity can destroy tax assets before reorganization.
- **PROOF:** J. C. Penney Company, Inc. Form 8-K (2020-05-18), Case No. 20-20182 (DRJ) (Bankr. S.D. Tex.): one day after its May 15, 2020 Chapter 11 filing, the Bankruptcy Court entered Docket No. 104 imposing mandatory notification, hearing, and stock-ownership disclosure procedures on common-stock transfers and declarations of worthlessness to preserve tax attributes. ([source](https://www.sec.gov/Archives/edgar/data/1166126/000119312520144411/d813078d8k.htm))

### `BIZ-012` — corporate_entity_carveouts (`PRIMARY`)
- **DON'T:** Never sweep captive self-insurance, charitable, or ring-fenced special subsidiaries blindly into an omnibus domestic Chapter 11 filing.
- **WHEN:** When preparing a mass jointly administered Chapter 11 filing across dozens of domestic corporate subsidiaries.
- **WHY:** Self-insurance vehicles, charitable entities, and ring-fenced subsidiaries carry segregated regulatory/fiduciary obligations that would be compromised or frozen if pulled into the general bankruptcy estate, requiring explicit corporate exclusions from the debtor group.
- **PROOF:** Collins & Aikman Corp. Form 8-K (2005-05-20), "SEC 8-K Event of Default & Ch.11: COLLINS & AIKMAN CORP  (CIK 0000846815) (2005-05-20)".03: Filed Chapter 11 in E.D. Michigan (Case Nos. 05-55927 through 05-55992) for the Company and substantially all domestic subsidiaries 'other than Carcorp, Inc., certain self-insurance subsidiaries and charitable subsidiaries.' ([source](https://www.sec.gov/Archives/edgar/data/846815/000095016205000558/ca8k-052005.txt))

### `BIZ-013` — credit_covenants (`PRIMARY`)
- **DON'T:** NEVER fall behind on store lease payments as a cash-conservation measure when your senior secured credit agreement contains a lease-obligation default covenant.
- **WHEN:** Managing tight retail liquidity under a senior secured credit facility with lease-payment cross-covenants (e.g., Bakers Footwear Group under its June 2012 Crystal Financial facility).
- **WHY:** Late lease payments directly breach the credit facility's non-financial lease covenant, giving the secured lender an immediate Event of Default, termination of credit availability, default-rate interest, and full debt acceleration—precipitating a Chapter 11 filing within 24 hours.
- **PROOF:** Bakers Footwear defaulted under its Crystal Financial senior secured credit facility in part via a covenant relating to late payment and other obligations on certain leases, leading to acceleration of ~$17.8 million on October 2, 2012 and a Chapter 11 filing on October 3, 2012. ([source](https://www.sec.gov/Archives/edgar/data/1171032/000095013812000487/oct3bakers8k.htm))

### `BIZ-014` — credit_covenants (`PRIMARY`)
- **DON'T:** NEVER sign a senior secured credit facility with strict maximum borrowing limits, excess-repayment triggers, and steep early-termination fees while carrying ongoing operating losses and fragile sales projections.
- **WHEN:** Refinancing or securing working capital during prior losses and below-plan retail sales (e.g., Bakers Footwear four months before its October 2012 Chapter 11).
- **WHY:** Revenue shortfalls compress borrowing capacity below drawn balances and trigger mandatory cash repayments of excess amounts the borrower cannot fund; within months, the lender terminates the facility, imposes default interest, and crystallizes a $900,000 early termination penalty, derailing out-of-court lease sales.
- **PROOF:** Bakers Footwear entered its Crystal Financial credit agreement on June 13, 2012; lower-than-planned sales breached maximum borrowing limits and excess-repayment requirements, resulting in facility termination, default interest, and acceleration of ~$17.8 million (including a $900,000 early termination fee) by October 2, 2012. ([source](https://www.sec.gov/Archives/edgar/data/1171032/000095013812000487/oct3bakers8k.htm))

### `BIZ-015` — cross_border_entity_ringfencing (`PRIMARY`)
- **DON'T:** Do not reflexively include foreign operating subsidiaries in a U.S. parent and domestic-subsidiary Chapter 11 filing.
- **WHEN:** When a multinational corporate group restructures its U.S. parent and U.S. operating subsidiaries under Chapter 11.
- **WHY:** Dragging foreign subsidiaries into U.S. Chapter 11 petitions exposes non-U.S. operations to U.S. Bankruptcy Court jurisdiction and cross-border insolvency conflicts; excluding foreign subsidiaries preserves their ability to operate outside the U.S. debtor-in-possession estate.
- **PROOF:** Midway Games Inc. Form 8-K (2009-02-12), "SEC 8-K Event of Default & Ch.11: MIDWAY GAMES INC  (CIK 0001022080) (2009-02-12)".03: Midway Games Inc. and its U.S. Operating Subsidiaries filed Chapter 11 in Delaware, explicitly noting 'The Company's foreign subsidiaries were not included in the Chapter 11 filings.' ([source](https://www.sec.gov/Archives/edgar/data/1022080/000115752309001196/a5895266.htm))

### `BIZ-016` — cross_border_entity_scoping (`PRIMARY`)
- **DON'T:** Do not automatically pull foreign subsidiaries into U.S. Chapter 11 petitions alongside the domestic parent and U.S. operating entities.
- **WHEN:** Structuring Chapter 11 entity filings for a corporate group operating both U.S. subsidiaries and foreign subsidiaries.
- **WHY:** Excluding foreign subsidiaries avoids dragging non-U.S. operations into U.S. Bankruptcy Court administration and cross-border insolvency complications while allowing domestic entities to operate under joint Chapter 11 administration.
- **PROOF:** Chesapeake Corp. /VA/ (2009-01-05 Form 8-K): On December 29, 2008, the Company, its U.S. Operating Subsidiaries, and WTM I Company filed voluntary Chapter 11 petitions for joint administration, while explicitly excluding foreign subsidiaries ("The Company's foreign subsidiaries were not included in the Chapter 11 filings"). ([source](https://www.sec.gov/Archives/edgar/data/19731/000001973109000005/form8k.htm))

### `BIZ-017` — cross_border_insolvency_jurisdiction (`PRIMARY`)
- **DON'T:** DO NOT rely on a U.S. Chapter 11 filing alone to shield foreign subsidiaries or cross-border operating assets without seeking ancillary foreign-main-proceeding recognition in the local jurisdiction.
- **WHEN:** When a cross-border corporate group incorporated or holding operating assets outside the United States (e.g., British Columbia parent and ULC/BC holding companies alongside U.S. subsidiaries) files voluntary Chapter 11 petitions in a U.S. Bankruptcy Court.
- **WHY:** A U.S. Chapter 11 petition only places the debtors under U.S. Bankruptcy Court jurisdiction; without an ancillary proceeding under local insolvency law (such as Canada's Companies' Creditors Arrangement Act in the provincial court) recognizing the Chapter 11 cases as 'foreign main proceedings,' the debtors' assets and operations in the foreign jurisdiction remain unprotected.
- **PROOF:** Midway Gold Corp. Form 8-K (2015-06-22), Case No. 15-16835MER (Bankr. D. Colo.): British Columbia corporation Midway Gold Corp. and its Canadian and U.S. subsidiaries filed Chapter 11 in Colorado and designated Midway Gold US Inc. as Foreign Representative to seek ancillary CCAA 'foreign main proceedings' recognition in the Supreme Court of British Columbia to protect Canadian assets and operations. ([source](https://www.sec.gov/Archives/edgar/data/1319009/000113717115000132/midway8k06222015.htm))

### `BIZ-018` — dip_acceleration_triggers (`PRIMARY`)
- **DON'T:** Never attempt a piecemeal Section 363 asset sale of an individual subsidiary without securing a waiver or full payoff of the consolidated DIP facility.
- **WHEN:** When multiple debtor entities share a single cross-guaranteed DIP Credit Agreement containing a single-debtor Section 363 maturity trigger.
- **WHY:** Because the maturity clause triggers upon a Section 363 sale of substantially all assets of *any* Debtor (not merely the parent or all Debtors combined), divesting one subsidiary accelerates 100% of the group's DIP obligations.
- **PROOF:** hhgregg, Inc. Form 8-K (2017-03-07): Full repayment of all DIP Credit Agreement obligations is triggered upon 'a sale of all or substantially all of the assets of any Debtor under Section 363 of the Chapter 11 of Title 11 of the United States Code.' ([source](https://www.sec.gov/Archives/edgar/data/1396279/000139627917000023/a8-kshell3617.htm))

### `BIZ-019` — dip_budget_and_pricing (`PRIMARY`)
- **DON'T:** Never budget small-cap Chapter 11 DIP working capital assuming flexible spend or sub-7% credit spreads.
- **WHEN:** When relying on a small-cap DIP financing facility ($11M aggregate, $6M revolver) to fund Chapter 11 working capital.
- **WHY:** Small-cap DIP lenders extract high floating spreads (3-month LIBOR + 7.50% quarterly, escalating +3.0% to +10.50% over LIBOR on default or maturity non-payment) and lock every working-capital disbursement behind a dual-approved (lender + Bankruptcy Court) budget.
- **PROOF:** Arlington Hospitality Inc. Form 8-K (2005-09-01), "SEC 8-K Event of Default & Ch.11: ARLINGTON HOSPITALITY INC  (CIK 0000778423) (2005-09-01)".03: The $6M DIP Revolver with Arlington LF, LLC carries 3-month LIBOR + 7.50% payable quarterly, steps up by up to +3.0% on Event of Default or non-repayment at maturity, and restricts uses to a lender-agreed, court-approved budget. ([source](https://www.sec.gov/Archives/edgar/data/778423/000095013705010961/c98222e8vk.txt))

### `BIZ-020` — dip_financing (`PRIMARY`)
- **DON'T:** NEVER budget Chapter 11 post-petition liquidity assuming immediate day-one access to the full Debtor-in-Possession (DIP) commitment.
- **WHEN:** Filing Chapter 11 with a court-approved DIP term loan facility (e.g., International Shipholding Corp.'s August 4, 2016 DIP Credit Agreement).
- **WHY:** DIP facilities bifurcate availability by court-order milestones: less than half of the headline commitment unlocks at the interim order, while the remainder is blocked until entry of the final DIP order and satisfaction of conditions—starving immediate cash needs if final approval is delayed or contested.
- **PROOF:** ISH's DIP Credit Facility provided up to $16 million in term loans, with only up to $7 million available upon entry of the interim DIP order and the remaining $9 million gated behind entry of the final DIP order and satisfaction of facility terms. ([source](https://www.sec.gov/Archives/edgar/data/278041/000027804116000125/c041-20160804x8k.htm))

### `BIZ-021` — dip_financing (`PRIMARY`)
- **DON'T:** NEVER treat DIP loan proceeds as unrestricted working capital or assume unencumbered asset cushions remain once a DIP facility closes.
- **WHEN:** Entering a Chapter 11 DIP credit agreement containing pre-petition facility payoff mandates and lender-approved budget controls (e.g., ISH's SEACOR/DVB DIP).
- **WHY:** Proceeds are legally earmarked to extinguish specified pre-petition secured debt in full and fund operations strictly within a DIP-lender-approved budget, while encumbering all debtor assets at 12.00% p.a. (increasing +2.00% on overdue amounts upon default), eliminating unencumbered collateral and off-budget flexibility.
- **PROOF:** ISH's $16 million DIP Credit Facility mandated proceeds be used first to repay all obligations under its ING Bank N.V. facility and restricted maintenance fees to a DIP-lender-approved budget, secured by all debtor assets at 12.00% per annum plus a 2.00% overdue default step-up. ([source](https://www.sec.gov/Archives/edgar/data/278041/000027804116000125/c041-20160804x8k.htm))

### `BIZ-022` — dip_financing (`PRIMARY`)
- **DON'T:** NEVER assume subsidiary guarantors or pre-petition collateral liens remain unprimed or protected from compounding claims once a borrower enters Chapter 11.
- **WHEN:** Holding pre-petition claims or subsidiary guarantees when a distressed corporate group files Chapter 11 with a § 364(c)–(d) multi-draw DIP facility.
- **WHY:** Court-approved § 364(c)(2), (c)(3), and (d)(1) DIP facilities pull guarantees from all debtor subsidiaries and attach first-priority/priming liens across all debtor assets (subject only to a carve-out and adequate protection liens), while hybrid 6.0% cash + 6.0% PIK monthly interest compounds the superpriority claim ahead of pre-petition recoveries.
- **PROOF:** Allied Nevada Gold's $78.0 million DIP Credit Agreement was guaranteed by all debtor subsidiaries and secured under Bankruptcy Code §§ 364(c)(2), (c)(3), and (d)(1) by perfected first-priority and priming liens on all debtor property, bearing 12.0% annual interest (6.0% monthly cash + 6.0% PIK). ([source](https://www.sec.gov/Archives/edgar/data/1376610/000119312515084300/d889389d8k.htm))

### `BIZ-023` — dip_financing (`PRIMARY`)
- **DON'T:** NEVER rely on a DIP facility's nominal 12-month maturity date as true restructuring runway when the agreement includes an accelerated Final-Order drop-dead clause.
- **WHEN:** Operating in Chapter 11 under an interim DIP credit agreement containing a court-order milestone maturity trigger (e.g., hhgregg's 35-day Final Order deadline).
- **WHY:** Any delay or objection that prevents Bankruptcy Court entry of the Final Order within 35 calendar days immediately accelerates full maturity of all DIP obligations—collapsing a nominal 1-year runway into a 5-week default cliff with +2% penalty interest—while a § 363 sale also forces immediate full payoff.
- **PROOF:** hhgregg's March 6, 2017 DIP Credit Agreement matured on the earliest of 12 months, a Section 363 all-asset sale, or 35 calendar days after March 6, 2017 if the Bankruptcy Court's Final Order was not entered, with a +2% per annum default rate step-up. ([source](https://www.sec.gov/Archives/edgar/data/1396279/000139627917000023/a8-kshell3617.htm))

### `BIZ-024` — dip_financing (`PRIMARY`)
- **DON'T:** NEVER count a DIP facility's face commitment as net new operational liquidity or assume pre-petition bank debt stays subordinated when the DIP embeds a FILO tranche and Final-Order roll-up.
- **WHEN:** Evaluating or entering a Chapter 11 DIP facility alongside an incumbent secured revolver (e.g., hhgregg's FILO + Revolver DIP rolling up Wells Fargo's Prior Facility).
- **WHY:** The high-rate FILO tranche (LIBOR + 10.00%) immediately retires part of the pre-petition debt and Final Order entry sweeps Revolver proceeds to extinguish the rest, converting pre-petition exposure into superpriority post-petition debt and leaving far less net new cash for operations than the headline facility size suggests.
- **PROOF:** hhgregg's DIP required FILO Loans (at 1-month LIBOR + 10.00%) to repay a portion of Wells Fargo's Prior Facility immediately, and required Revolving Loans (Base Rate + 3.00%) upon Final Order entry to repay all remaining Prior Facility loans, secured by substantially all debtor property. ([source](https://www.sec.gov/Archives/edgar/data/1396279/000139627917000023/a8-kshell3617.htm))

### `BIZ-025` — dip_financing_mechanics (`PRIMARY`)
- **DON'T:** Do not assume an amended-and-restated DIP credit agreement preserves any unused borrowing commitments from pre-petition lenders.
- **WHEN:** Forecasting post-petition liquidity when a Chapter 11 DIP facility amends and restates a pre-petition credit agreement in its entirety.
- **WHY:** Restating the prior credit facility carries pre-petition drawn balances into the DIP agreement while extinguishing pre-petition lenders' obligations to advance new money, restricting liquidity strictly to new post-petition lender commitments.
- **PROOF:** Chesapeake Corp. /VA/ (2009-01-05 Form 8-K): Its December 30, 2008 DIP Credit Agreement amended and restated the Prior Credit Agreement in its entirety; pre-petition loans remained outstanding under the DIP Credit Agreement's terms, but "there is no further commitment on the part of pre-petition lenders to advance funds." ([source](https://www.sec.gov/Archives/edgar/data/19731/000001973109000005/form8k.htm))

### `BIZ-026` — dip_financing_milestones (`PRIMARY`)
- **DON'T:** Never assume a Chapter 11 DIP Credit Agreement gives the debtor a multi-month runway to resolve creditor objections before entry of a Final Order.
- **WHEN:** When entering Chapter 11 under a DIP Credit Agreement containing an unentered Final Order drop-dead date (such as hhgregg's March 6, 2017 facility).
- **WHY:** If the Bankruptcy Court does not enter the Final Order within 35 calendar days of closing, the entire DIP facility automatically matures and becomes immediately due and payable, precipitating an immediate liquidity crisis or conversion/liquidation.
- **PROOF:** hhgregg, Inc. Form 8-K (2017-03-07): All DIP Credit Agreement obligations become due and payable in full on the earliest of five triggers, including '35 calendar days after March 6, 2017 if the Final Order is not entered.' ([source](https://www.sec.gov/Archives/edgar/data/1396279/000139627917000023/a8-kshell3617.htm))

### `BIZ-027` — dip_liquidity_sizing (`PRIMARY`)
- **DON'T:** Do not equate the headline face amount of a DIP revolving credit facility with available cash liquidity when large letter-of-credit and swing-line sublimits sit inside the revolver.
- **WHEN:** Sizing operational cash runway from a DIP revolver in an operating business that requires substantial letters of credit.
- **WHY:** Non-cash letter-of-credit commitments (here up to $75M of a $130M revolver, or 57.7%) consume revolver headroom directly, shrinking net cash borrowing availability, and the entire commitment remains unenforceable prior to Bankruptcy Court approval.
- **PROOF:** Allied Holdings, Inc. (2005-08-01 Form 8-K): Across 23 related Chapter 11 filings (Case Nos. 05-12515 through 05-12537), the Company entered $230 million of DIP Facilities (subject to Bankruptcy Court approval) whose $130 million Revolver carved out up to $75 million for letters of credit and $10 million for swing-line commitments. ([source](https://www.sec.gov/Archives/edgar/data/909950/000095014405007988/g96574e8vk.htm))

### `BIZ-028` — dip_maturity_and_court_approval (`PRIMARY`)
- **DON'T:** Do not treat an interim first-day DIP court approval as permanent financing or assume multi-quarter reorganization runway when post-petition commitments carry a short auction-aligned termination date.
- **WHEN:** Entering a DIP credit facility upon an interim Bankruptcy Court order while preparing a Chapter 11 auction and sale.
- **WHY:** Interim approval leaves the entire DIP agreement conditioned on a subsequent final Bankruptcy Court order, and post-petition lenders enforce tight hard-stop maturities (5 months in Chesapeake's case) that force a rapid sale timeline unless extended.
- **PROOF:** Chesapeake Corp. /VA/ (2009-01-05 Form 8-K): Entered its DIP Credit Agreement on December 30, 2008 under interim Bankruptcy Court approval explicitly "subject to final approval" to operate through a sale auction, with post-petition lender commitments terminating on May 31, 2009 (or earlier) unless extended. ([source](https://www.sec.gov/Archives/edgar/data/19731/000001973109000005/form8k.htm))

### `BIZ-029` — dip_rollup_mechanics (`PRIMARY`)
- **DON'T:** Do not expect post-petition DIP Revolver and FILO liquidity to remain segregated for post-petition operations when a pre-petition ABL facility exists.
- **WHEN:** When a Chapter 11 debtor obtains a DIP Credit Agreement with FILO and Revolving tranches while indebted under a pre-petition Loan and Security Agreement (e.g., Wells Fargo Bank, N.A. Prior Facility).
- **WHY:** The DIP facility enforces a staged full roll-up: FILO Loans immediately pay down part of the Prior Facility, and entry of the Final Order forces Revolving Loan proceeds to pay off all remaining Prior Facility loans—converting pre-petition debt into post-petition super-secured obligations guaranteed by every Debtor and secured by substantially all real and personal property.
- **PROOF:** hhgregg, Inc. Form 8-K (2017-03-07): FILO Loans must repay a portion of the March 29, 2011 Wells Fargo Prior Facility, and upon entry of the Final Order, Revolving Loan proceeds must be used for 'the repayment of any remaining outstanding "Loans" under the Prior Facility.' ([source](https://www.sec.gov/Archives/edgar/data/1396279/000139627917000023/a8-kshell3617.htm))

### `BIZ-030` — expense_and_asset_classification (`PRIMARY`)
- **DON'T:** Do not classify upfront vendor payments or advances that represent prepaid assets or other assets as immediate research and development (R&D) expenses during quarterly closes.
- **WHEN:** During quarterly (Form 10-Q) closes in R&D-intensive companies making upfront payments or prepayments before the underlying R&D services are delivered.
- **WHY:** Cash leaves immediately so bank and cash-position reconciliations appear clean, while expensing prepayments upfront overstates interim R&D operating expenses and understates prepaid/other assets across every interim and year-to-date period until year-end audit procedures force a multi-quarter restatement.
- **PROOF:** Annovis Bio, Inc. (SEC Form 8-K, 2023-03-06) restated its unaudited Q1, Q2, and Q3 2022 Form 10-Q financial statements during its FY2022 year-end close after identifying material amounts misclassified as R&D expenses that should have been recorded as prepaid assets and other assets, with no expected change to ending cash positions. ([source](https://www.sec.gov/Archives/edgar/data/1477845/000110465923029078/tm238624d1_8k.htm))

### `BIZ-031` — foreign_operations_deferred_tax_allocation (`PRIMARY`)
- **DON'T:** Do NOT omit allocating U.S. deferred income taxes to foreign currency translation adjustments (CTA) when initially recognizing deferred taxes on foreign operations.
- **WHEN:** When initially recognizing U.S. deferred income taxes attributable to foreign subsidiaries or foreign operations with CTA balances.
- **WHY:** Failing to allocate deferred tax components to CTA distorts both accumulated other comprehensive income in stockholders' equity and tax expense in continuing and discontinued operations, forcing multi-year restatements even though total operating cash flows do not change.
- **PROOF:** El Paso Corp. disclosed in its June 16, 2005 Form 8-K that upon initially recognizing U.S. deferred income taxes related to certain foreign operations it failed to properly allocate taxes to CTA, requiring restatement of 2003 and 2004 losses and a $1M decrease to total stockholders' equity as of December 31, 2004. ([source](https://www.sec.gov/Archives/edgar/data/1066107/000095012905006276/h26291e8vk.htm))

### `BIZ-032` — fx_cash_flow_statement_presentation (`PRIMARY`)
- **DON'T:** Do NOT present unrealized foreign exchange gains and losses under 'Effect of exchange rate changes on cash' instead of reconciling them within 'Net cash flows used in operating activities' on the consolidated statement of cash flows.
- **WHEN:** When preparing indirect-method consolidated statements of cash flows for entities recognizing unrealized gains and losses from foreign exchange rate changes.
- **WHY:** Non-cash unrealized FX remeasurement gains and losses embedded in net loss must be adjusted inside operating cash flows rather than pushed to the ending cash FX reconciliation line; misrouting them systematically distorts operating cash burn across every filing period even while ending cash, the balance sheet, and the income statement are unaffected.
- **PROOF:** SmartKem, Inc. (SMTK) restated its FY2021 Form 10-K and Form 10-Qs from March 31, 2021 through March 31, 2022 because placing unrealized FX gains and losses in 'Effect of exchange rate changes on cash' instead of operating cash flows materially overstated net cash used in operating activities. ([source](https://www.sec.gov/Archives/edgar/data/1817760/000110465922091420/tm2223484-1_8k.htm))

### `BIZ-034` — intercompany_consolidation_eliminations (`PRIMARY`)
- **DON'T:** Do NOT omit intercompany eliminations on net sales and cost of sales in consolidated statements of operations, even when equal offsetting errors leave net income, EPS, balance sheet, and cash flows untouched.
- **WHEN:** When consolidating parent and subsidiary income statements containing intercompany inventory or product transfers that net to zero profit impact.
- **WHY:** Failing to eliminate intercompany transfers inflates both top-line net sales and cost of sales by the exact intercompany volume, distorting revenue scale and gross margin ratios and triggering an Item 4.02 non-reliance restatement regardless of zero bottom-line EPS or cash impact.
- **PROOF:** Coffee Holding Co., Inc. (JVA) restated its FY2020 consolidated statement of operations via an amended Form 10-K after inaccurate intercompany eliminations overstated both net sales and cost of sales by approximately $8.3M, despite having zero effect on net income, EPS, equity, balance sheet, or cash flows. ([source](https://www.sec.gov/Archives/edgar/data/1007019/000149315223002481/form8-k.htm))

### `BIZ-035` — internal_controls_icfr (`PRIMARY`)
- **DON'T:** Do not assume unchanged cash or total-asset balances indicate effective financial reporting controls when complex convertible debt instruments coexist with unremediated Exchange Act Rule 13a-15(e)/15d-15(e) material weaknesses.
- **WHEN:** When a reporting company with previously disclosed material weaknesses in disclosure controls carries complex non-cash financing instruments (convertible debt, warrants, embedded derivatives).
- **WHY:** Unremediated control deficiencies over technical non-cash valuation and classification rules repeatedly miss embedded-derivative and warrant fair-value errors at quarterly close, sustaining ineffective disclosure controls and triggering Item 4.02 non-reliance filings despite stable cash and asset totals.
- **PROOF:** iCoreConnect Inc. (SEC Form 8-K, 2025-05-30) reported that its disclosure controls and procedures were ineffective as of September 30, 2024 due to an existing material weakness alongside previously reported material weaknesses, coinciding with its Q3 2024 non-cash restatement of convertible debt warrants and embedded derivatives that left total assets and cash unchanged. ([source](https://www.sec.gov/Archives/edgar/data/1906133/000147793225004246/icct_8k.htm))

### `BIZ-036` — lease_accounting_asc842 (`PRIMARY`)
- **DON'T:** Do NOT omit right-of-use (ROU) assets and corresponding lease liabilities for office leases from the balance sheet.
- **WHEN:** When accounting for commercial office or facility leases across annual Form 10-K and quarterly Form 10-Q financial statements.
- **WHY:** Omitting lease ROU assets and liabilities keeps contractual obligations off-balance-sheet, understating both total assets and liabilities and corrupting MD&A disclosures despite zero impact on cash flows or liquidity, which triggers an auditor-advised Item 4.02(b) restatement.
- **PROOF:** Veroni Brands Corp. was advised by M&K CPA, PLLC on August 18, 2021 that its 2019 Form 10-K and Q1 2020 Form 10-Q could not be relied upon because it failed to record the right-of-use asset and lease liability for its office lease at 2275 Half Day Road due to a material weakness in internal control over financial reporting. ([source](https://www.sec.gov/Archives/edgar/data/1693690/000149315221020659/form8-k.htm))

### `BIZ-038` — loan_system_credit_allowance_controls (`PRIMARY`)
- **DON'T:** Do NOT rely on a newly implemented loan management system for financial reporting without independently validating its allowance for bad debts and uncollectible interest calculations.
- **WHEN:** When deploying or migrating onto a new loan management system that computes bad debt allowances, uncollectible interest, and finance charge revenue.
- **WHY:** Defects in a new loan management system's allowance and uncollectible interest logic propagate directly into both revenue (finance charges) and credit expense (provision for bad debts) across multiple interim quarters without leaving any footprint in the statement of cash flows.
- **PROOF:** Conn's, Inc. (CONNQ) restated its three- and nine-month condensed consolidated interim financial statements ended October 31, 2019 in its FY2020 Form 10-K after discovering errors in finance charges, other revenues, and provision for bad debts resulting from an allowance for bad debts and uncollectible interest error tied to implementing its new loan management system. ([source](https://www.sec.gov/Archives/edgar/data/1223389/000122338920000015/a8-k13120earningsrelease.htm))

### `BIZ-040` — plan_support_agreements (`PRIMARY`)
- **DON'T:** NEVER execute a Chapter 11 Plan Support and Lock-Up Agreement unless the draft Plan and Disclosure Statement are already finalized as exhibits for immediate post-petition filing.
- **WHEN:** Entering Chapter 11 under a secured-lender Plan Support and Lock-Up Agreement with compressed statutory and sale milestones (5/45/90/11-day clock).
- **WHY:** Missing the 5-day filing deadline or taking any action that materially delays the 45-day Disclosure Statement, 90-day confirmation, or 11-day closing milestones grants Supporting Lenders a termination right—shattering the voting lock-up mid-bankruptcy if drafting is incomplete at petition date.
- **PROOF:** Edge Petroleum's September 30, 2009 Plan Support Agreement attached the draft Plan and Disclosure Statement as exhibits and terminated lender support if the debtors failed to file them within 5 days, gain Disclosure Statement approval within 45 days, confirm within 90 days, and close the sale within 11 days post-confirmation. ([source](https://www.sec.gov/Archives/edgar/data/1021010/000110465909057472/a09-29439_18k.htm))

### `BIZ-041` — plan_support_agreements (`PRIMARY`)
- **DON'T:** NEVER attempt to solicit existing credit-facility lenders into backing a competing restructuring plan once a Plan Support and Lock-Up Agreement binds >=2/3 of principal and >1/2 of lender headcount.
- **WHEN:** Proposing an alternative restructuring or third-party objection after a Chapter 11 class-supermajority Plan Support Agreement is executed.
- **WHY:** The lock-up contractually commits the decisive Bankruptcy Code voting supermajority (>=2/3 principal, >1/2 lender count) to oppose any inconsistent restructuring and bars them from soliciting or supporting rival proposals or objections, foreclosing competing plans unless PSA termination triggers fire.
- **PROOF:** Edge Petroleum's Plan Support Agreement bound Supporting Lenders holding >=2/3 of principal and >1/2 of lender count to vote for the Plan, vote against any inconsistent restructuring, and never seek, solicit, support, or encourage any other plan or third-party objection. ([source](https://www.sec.gov/Archives/edgar/data/1021010/000110465909057472/a09-29439_18k.htm))

### `BIZ-043` — regulated_license_subsidiary_structuring (`PRIMARY`)
- **DON'T:** Do not file Chapter 11 for a media or regulated-license parent company while omitting its dedicated license-holding subsidiaries from coordinated joint administration.
- **WHEN:** Reorganizing a corporate group where operating businesses and regulatory broadcast licenses reside in separate subsidiaries.
- **WHY:** Separating operating entities from special-purpose license subsidiaries outside a jointly administered proceeding fractures operational-to-license integration and disrupts unified plan confirmation.
- **PROOF:** Granite Broadcasting Corp. (2006-12-13 Form 8-K): Filed voluntary Chapter 11 petitions in S.D.N.Y. on December 11, 2006 for the parent alongside both operating and paired license entities (WXON, Inc., WXON License, Inc., KBWB, Inc., KBWB License, Inc., and WEEK-TV License, Inc.) for joint administration under Case No. 06-12984. ([source](https://www.sec.gov/Archives/edgar/data/839621/000110465906081239/a06-25579_18k.htm))

### `BIZ-045` — restatement_remediation (`PRIMARY`)
- **DON'T:** Do not absorb a material prior-period customer-contract revenue omission via a prospective catch-up entry in the discovery quarter; instead, restate all impacted prior quarterly and annual periods (and bundle previously unadjusted immaterial errors into that restatement).
- **WHEN:** When a material multi-quarter GAAP revenue cut-off error is discovered in a subsequent fiscal year across already-filed 10-Qs and 10-Ks.
- **WHY:** Recognizing omitted prior-year revenue prospectively in the discovery quarter distorts current-period revenue growth and leaves historical comparative periods materially understated, violating GAAP error-correction rules and forcing restatement of every open affected filing.
- **PROOF:** Rambus Inc. (SEC Form 8-K, 2021-03-16) discovered in Q1 2021 that revenue from a single contract should have started in Q3 2019 and consequently declared non-reliance across all 10-Qs and 10-Ks from Q3 2019 through FY2020 to restate the $7.0M–$8.0M omission along with other immaterial errors. ([source](https://www.sec.gov/Archives/edgar/data/917273/000119312521082252/d154551d8k.htm))

### `BIZ-046` — revenue_and_reserve_accounting (`PRIMARY`)
- **DON'T:** Do not calculate quarterly contractual rebate reserve provisions using static or simplified rebate rates that omit distributor-held inventory units, prescription dispensing trends, processing lag, plan contract terms/timing, sales volumes, or product pricing.
- **WHEN:** When estimating quarterly rebate liabilities for products sold through distributors that become eligible for government-program and private health-plan rebates only when prescriptions are dispensed.
- **WHY:** Because rebate obligations trigger at prescription dispensing rather than wholesale shipment, omitting distributor channel inventory, dispensing velocity, contract terms, and processing lags from reserve models causes systematic understatement of period-end rebate liabilities and forces multi-period restatements.
- **PROOF:** Connetics Corp. (SEC Form 8-K, 2006-05-03) concluded its FY2005 financial statements could no longer be relied upon after finding that the rebate rates and method used to calculate its rebate liability failed to fully capture plan timing/terms, processing time, pricing, sales volumes, distributor inventory, and prescription trends, understating 2005 rebate reserves. ([source](https://www.sec.gov/Archives/edgar/data/1004960/000089161806000188/f20198e8vk.htm))

### `BIZ-048` — super_priority_dip_rollups (`PRIMARY`)
- **DON'T:** Do not treat the headline size of a super-priority DIP facility as incremental operating cash when proceeds are earmarked to refinance pre-petition debt and repayment relies on noncore asset sales.
- **WHEN:** Evaluating debtor liquidity and recovery waterfalls in a Chapter 11 case using a super-priority DIP facility alongside planned asset dispositions.
- **WHY:** Applying DIP proceeds to refinance pre-existing debt consumes headline facility capacity while elevating prior debt into senior secured super-priority claims, leaving actual deleveraging dependent on executing noncore asset sales under bankruptcy conditions.
- **PROOF:** Cal Dive International, Inc. (2015-03-09 Form 8-K): Following its March 3, 2015 Chapter 11 filing with its U.S. subsidiaries in Delaware, the Company entered a Senior Secured, Super-Priority DIP Credit Agreement of up to $120.0 million (Bank of America, N.A., administrative agent) anticipating using DIP proceeds to "(i) refinance" existing debt while seeking to sell noncore assets during Chapter 11 to retire indebtedness. ([source](https://www.sec.gov/Archives/edgar/data/1364100/000136410015000004/form8k030315.htm))

### `BIZ-049` — superpriority_dip_priming (`PRIMARY`)
- **DON'T:** Never expect existing pre-petition claims to retain top priority when a debtor files Chapter 11 with a private-credit superpriority ABL DIP motion.
- **WHEN:** When a debtor enters Chapter 11 seeking court approval for a senior secured superpriority DIP facility (e.g., $49M total with $27M ABL revolver from Salus Capital Partners, LLC).
- **WHY:** Granting senior secured superpriority status elevates up to $49M of new DIP ABL/term obligations above pre-petition administrative and unsecured/junior claims upon Bankruptcy Court approval.
- **PROOF:** Kid Brands, Inc. Form 8-K (2014-06-19), "Chapter 11 Covenant 8-K: KID BRANDS, INC  (CIK 0000739878) (2014-06-19)".03: Kid Brands and certain U.S. subsidiaries filed Case No. 14-22582 (D.N.J.) and immediately sought court approval for Salus Capital Partners, LLC 'senior secured superpriority debtor-in-possession financing facilities in an aggregate amount of up to $49 million, consisting of a $27 million asset based revolving credit facility.' ([source](https://www.sec.gov/Archives/edgar/data/739878/000119312514242130/d744442d8k.htm))

### `BIZ-050` — warehouse_and_residual_dip_facilities (`PRIMARY`)
- **DON'T:** Do not count un-syndicated DIP tranches, residual interest-only strip borrowing bases, or MAC-conditioned commitment letters as firm day-one bankruptcy liquidity.
- **WHEN:** Relying on a pre-filing DIP commitment letter for a specialty finance or mortgage originator backed by residual securitization assets.
- **WHY:** Unsyndicated capacity ($50M) is unavailable until third-party lenders commit, working capital advances ($65M) fluctuate down with volatile IO-strip and servicing valuations, and a Material Adverse Change clause plus definitive-document conditions let the lender walk away before closing.
- **PROOF:** American Business Financial Services Inc. /DE/ (2005-01-27 Form 8-K): Greenwich Capital's Jan 21, 2005 commitment letter for up to $500.0M capped the mortgage warehouse component at $450.0M until $50.0M was syndicated, subjected the $65.0M working capital line to borrowing availability against residual interest-only strips and servicing rights, and conditioned entry on definitive agreements, court approval, and no material adverse change. ([source](https://www.sec.gov/Archives/edgar/data/772349/000118811205000139/t8k-4711.txt))

### `BIZ-082` — fiduciary_self_dealing_limitations (`PRIMARY`)
- **DON'T:** NEVER assume statutes of limitations bar bankruptcy trustee claims against self-dealing corporate managers for fiduciary breaches or fraudulent transfers.
- **WHEN:** When corporate managers or insiders engage in self-dealing transfers from a debtor and later move to dismiss a bankruptcy trustee's fiduciary-duty or avoidance complaint as time-barred.
- **WHY:** Bankruptcy courts hold that the protections of statutes of limitations are unavailable to self-dealing fiduciaries, stripping managers of time-bar defenses against estate recovery claims.
- **PROOF:** Collins v. Kohlberg & Co. (In Re Southwest Supermarkets, LLC), 325 B.R. 417 (Bankr. D. Ariz. 2005) ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `BIZ-083` — sec_544a2_hypothetical_creditor_discovery_rule (`PRIMARY`)
- **DON'T:** DO NOT rely on actual creditor or debtor knowledge to trigger pre-petition limitations bars against a bankruptcy trustee's § 544(a)(2) actual fraudulent transfer claim.
- **WHEN:** When defending an actual fraudulent transfer claim brought by a bankruptcy trustee standing in the shoes of a hypothetical creditor under 11 U.S.C. § 544(a)(2).
- **WHY:** The discovery rule applicable to actual fraudulent transfers prevents statutes of limitations from running against the hypothetical creditor of 11 U.S.C. § 544(a)(2), because that hypothetical creditor is statutorily defined to lack knowledge.
- **PROOF:** Collins v. Kohlberg & Co. (In Re Southwest Supermarkets, LLC), 325 B.R. 417 (Bankr. D. Ariz. 2005) ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `BIZ-084` — deceased_insolvent_fraudulent_transfer_standing (`PRIMARY`)
- **DON'T:** DO NOT assume an unsecured creditor lacks standing to void a deceased insolvent debtor's fraudulent transfer without first reducing the claim to a money judgment.
- **WHEN:** When a debtor dies insolvent after transferring substantially all property to an executor or administrator who claims the assets personally and refuses to administer them for the estate.
- **WHY:** Under New York Laws of 1889 ch. 487 and equity precedent (Harvey v. McDonnell), when an executor participates in the fraud, a creditor need not hold a prior judgment to sue both personally and representatively to set aside the transfer for all estate creditors.
- **PROOF:** Cook v. Chase, 72 N.Y. St. Rep. 731 (N.Y. Sup. Ct. 1895) (citing Laws of 1889, ch. 487 and Harvey v. McDonnell, 113 N.Y. 526) ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `BIZ-085` — adversary_proceeding_rfa_deemed_admissions (`PRIMARY`)
- **DON'T:** NEVER fail to respond to Requests for Admission in a bankruptcy avoidance adversary proceeding or omit moving under FRCP 36(b) to withdraw any deemed admissions.
- **WHEN:** When a transferee-defendant receives Requests for Admission under FRCP 36 and FRBP 7036 in an adversary proceeding seeking avoidance under 11 U.S.C. §§ 547(b), 548(a), or 549.
- **WHY:** Under FRCP 36(a)(3) as applied via FRBP 7036, unanswered RFAs are automatically deemed admitted and conclusively establish every factual element of preference, postpetition, and fraudulent transfer liability unless the court grants a formal motion to withdraw under FRCP 36(b).
- **PROOF:** Everett v. Thomas Capital Investments (In re Pacific Thomas Corp.), 543 B.R. 7 (Bankr. N.D. Cal. 2015) ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `BIZ-086` — chapter13_tax_sale_sec548_no_unsecured_harm (`PRIMARY`)
- **DON'T:** DO NOT file a § 548 fraudulent-conveyance action to unwind a fully consummated prepetition tax sale for inadequate price when all estate creditors are fully or over-secured.
- **WHEN:** When a Chapter 13 debtor lost residential title over five months prepetition in a properly noticed, deed-recorded tax sale after breaching a stay-of-sale agreement and missing the 30-day statutory exception window, and the only creditors are oversecured or adequately secured lienholders.
- **WHY:** Where the sole creditors holding claims against the bankruptcy estate are an oversecured mortgagee and an adequately secured lienholder, no unsecured creditor pool is harmed by the below-value statutory tax sale, defeating avoidance under 11 U.S.C. § 548.
- **PROOF:** Weisman v. Eastlake Development Co. (In Re Weisman), 112 B.R. 138 (Bankr. W.D. Pa. 1990) ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `BIZ-087` — bulk_sales_notice_fraudulent_transfer_exposure (`PRIMARY`)
- **DON'T:** NEVER assume statutory Bulk Sales Act notice compliance insulates an asset purchase from Fraudulent Transfer Act or Civil Code § 3440 avoidance claims.
- **WHEN:** When acquiring substantially all assets of a debtor-seller while creditor litigation is pending against the seller or its principals, even after complying with California Bulk Sales Act notice rules (Cal. U. Com. Code § 6101 et seq.).
- **WHY:** Compliance with Bulk Sales Act notice procedures does not preempt or bar claims under the Fraudulent Transfer Act and California Civil Code § 3440, leaving the buyer exposed to avoidance, constructive trust, and fraud liability if the transfer is actually or constructively fraudulent.
- **PROOF:** Monastra v. Konica Business Machines, U.S.A., Inc., 43 Cal. App. 4th 1628, 51 Cal. Rptr. 2d 528 (Cal. Ct. App. 1996) ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `BIZ-088` — insider_unpaid_installment_fair_consideration (`PRIMARY`)
- **DON'T:** DO NOT rely on an insider's unperformed promise to pay future vehicle installments as fair consideration to shield an insolvent debtor's transfer from creditor execution.
- **WHEN:** When an insolvent judgment debtor transfers title to an asset still registered in the debtor's name to a spouse in exchange for a promise to finish paying an unspecified balance without actual payment.
- **WHY:** Under Tennessee fair-consideration law (Acts 1909, ch. 125, § 3), a conveyance is voidable as fraudulent unless supported by a fair equivalent actually exchanged in good faith; where the spouse pays nothing and fails to prove the balance due, she has parted with no value.
- **PROOF:** Testerman v. Hart, 12 Tenn. App. 494 (Tenn. Ct. App. 1931) ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `BIZ-099` — automatic_stay_derivative_claims (`PRIMARY`)
- **DON'T:** NEVER file independent state-law class actions against alleged co-conspirators or transferees of a bankrupt SIPA debtor after bankruptcy proceedings commence.
- **WHEN:** When a debtor is in SIPA or bankruptcy liquidation and investors seek to sue alleged co-conspirators or net-withdrawal recipients directly in another forum.
- **WHY:** Claims arising from the debtor's scheme that are duplicative or derivative of claims belonging to the estate trustee fall under the automatic stay; commencing separate state-law suits violates the stay order, renders those lawsuits void at the outset, and triggers preliminary injunctions halting the litigation.
- **PROOF:** Fox v. Picard (S.D.N.Y., affirming Bankruptcy Court Lifland, B.J. in BLMIS SIPA proceeding; Florida Actions against Picower defendants held void at the outset) ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `BIZ-100` — sipa_settlement_bar_injunction (`PRIMARY`)
- **DON'T:** DO NOT assume defrauded customers can preserve separate state-law recovery suits against a settling third party once the bankruptcy or SIPA trustee settles with that party.
- **WHEN:** When a bankruptcy or SIPA trustee negotiates a global estate settlement recovering net withdrawals or assets from an alleged co-conspirator for the benefit of all customers.
- **WHY:** Upon approving the trustee's settlement (such as returning $5B to the BLMIS estate plus ~$2.2B forfeiture), the bankruptcy court can issue a final injunction permanently precluding all third-party claims that were duplicative, derivative, or could have been brought by the trustee, extinguishing parallel customer class actions.
- **PROOF:** Fox v. Picard (S.D.N.Y., affirming approval of Picard-Picower $5 billion settlement and final injunction in BLMIS SIPA proceeding) ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `BIZ-101` — preference_period_lis_pendens (`PRIMARY`)
- **DON'T:** NEVER record a notice of lis pendens within 90 days before a debtor's bankruptcy petition in an effort to cure or protect an unperfected mortgage interest.
- **WHEN:** When a lender holds an unperfected or defective real-property security interest and records a notice of lis pendens against the debtor's property inside the 90-day pre-petition window.
- **WHY:** Recording a notice of lis pendens within the 90-day statutory preference period constitutes an avoidable transfer under 11 U.S.C. § 547; the Chapter 7 trustee can avoid and set aside the lis pendens on summary judgment, leaving the lender's interest unperfected and inferior to the trustee's strong-arm rights under § 544(a)(1)-(3).
- **PROOF:** Simon v. JP Morgan Chase Bank, N.A. (In Re Lebbos), 455 B.R. 607 (Bankr. E.D. Mich. Aug. 23, 2011) (granting Trustee's § 547 summary judgment on $160,000 WaMu loan) ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `BIZ-102` — derivative_safe_harbor_mutuality (`PRIMARY`)
- **DON'T:** NEVER rely on derivative safe harbors under 11 U.S.C. §§ 560 and 561 or ISDA Master Agreement setoff clauses to override § 553(a)'s strict mutuality requirement.
- **WHEN:** When a financial counterparty or depository bank holds a Chapter 11 debtor's deposit account while also holding guarantor or ISDA derivative claims involving affiliated entities.
- **WHY:** The 2005 Bankruptcy Code amendments to § 560 and enactment of § 561 do not displace 11 U.S.C. § 553(a)'s bedrock precept that setoff requires strict mutuality between the debt owed to the debtor and the obligation owed by the debtor; contractual setoff language in derivative agreements cannot create valid non-mutual setoff rights.
- **PROOF:** In Re Lehman Bros. Holdings, Inc., 433 B.R. 101 (Bankr. S.D.N.Y. May 5, 2010) (rejecting Swedbank AB's §§ 560/561 setoff defense regarding LBHI's Stockholm deposit account and ISDA guaranties) ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `BIZ-103` — post_petition_deposit_freeze (`PRIMARY`)
- **DON'T:** DO NOT freeze or withhold post-petition funds in a Chapter 11 debtor's general deposit account under an asserted non-mutual derivative or guaranty setoff claim.
- **WHEN:** When post-petition funds accumulate in a Chapter 11 debtor's general bank account and the depository bank seeks to retain them against pre-petition ISDA or guaranty exposures lacking § 553(a) mutuality.
- **WHY:** Without valid mutual setoff rights under 11 U.S.C. § 553(a), withholding a debtor's post-petition deposit account funds violates the automatic stay under § 362 and triggers a bankruptcy court enforcement and turnover order under §§ 105(a) and 362 compelling immediate payment to the estate.
- **PROOF:** In Re Lehman Bros. Holdings, Inc., 433 B.R. 101 (Bankr. S.D.N.Y. May 5, 2010) (granting Debtors' §§ 105(a) and 362 motion compelling payment of post-petition funds by Swedbank AB) ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `BIZ-104` — admiralty_foreclosure_automatic_stay (`PRIMARY`)
- **DON'T:** NEVER proceed with a preferred ship mortgage foreclosure sale after the vessel owners file Chapter 11, even if a U.S. Marshal already arrested and attached the vessel pre-petition.
- **WHEN:** When a maritime lender institutes in rem and in personam foreclosure and obtains pre-petition U.S. Marshal attachment of a commercial vessel, and the debtor business subsequently files Chapter 11.
- **WHY:** A pre-petition admiralty arrest and attachment of the collateral does not exempt the pending foreclosure action from the Bankruptcy Code's automatic stay; upon the Chapter 11 filing, the district court stays the foreclosure proceedings pending adjudication in bankruptcy court.
- **PROOF:** Coastal Production Credit Ass'n v. the Oil Screw "Santee", 51 B.R. 1018 (S.D. Ga. Aug. 2, 1985) (staying foreclosure after Feb. 15 U.S. Marshal attachment and Feb. 19 Chapter 11 filing) ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `BIZ-105` — insurer_coverage_action_stay (`PRIMARY`)
- **DON'T:** NEVER continue prosecuting a pre-petition declaratory judgment action over insurance policy coverage against a corporate debtor outside the bankruptcy court once Chapter 11 is filed.
- **WHEN:** When an insurer has a pending state or federal district court coverage lawsuit initiated before the insured manufacturer files Chapter 11 due to mass-tort or product-liability claims.
- **WHY:** The debtor's Chapter 11 petition immediately triggers the automatic stay under 11 U.S.C. § 362(a)(1) even as to coverage litigation commenced years pre-petition, halting the non-bankruptcy declaratory suit and forcing the insurer to file an adversary proceeding in the bankruptcy court.
- **PROOF:** Commercial Union Insurance v. Johns-Manville Corp. (In Re Johns-Manville Corp.), 31 B.R. 965 (S.D.N.Y. Apr. 21, 1983) (coverage action filed Jan. 4, 1980 stayed by J-M's 1982 Chapter 11 filing) ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `BIZ-106` — conditional_stay_relief_foreclosure (`PRIMARY`)
- **DON'T:** NEVER conduct a foreclosure sale or rely on foreclosure-acquired title under a bankruptcy stay-modification order without strictly satisfying every specified circumstance in that order.
- **WHEN:** When a secured creditor obtains an order modifying the 11 U.S.C. § 362 automatic stay that authorizes foreclosure of real property only under specified terms or circumstances.
- **WHY:** A bankruptcy court's conditional stay modification lifts the § 362 stay only within its express terms; any foreclosure sale conducted outside those specified circumstances violates the automatic stay, rendering the foreclosure sale legally void and defeating the purchaser's fee-simple title.
- **PROOF:** Stephens v. Hemyari (Tex. App.—Dallas, citing 216 S.W.3d 526, 529) (reversing summary judgment and rendering judgment that foreclosure sale under conditional stay modification was void) ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `BIZ-107` — repeat_filer_stay_expiration (`PRIMARY`)
- **DON'T:** NEVER assume merely filing a stay-extension motion within 30 days preserves the automatic stay for an individual repeat filer under Chapter 7, 11, or 13.
- **WHEN:** When an individual debtor (including a sole proprietor or personal guarantor) files a Chapter 7, 11, or 13 case within one year after a prior bankruptcy case was dismissed.
- **WHY:** Under 11 U.S.C. § 362(c)(3)(A)-(B), the automatic stay regarding debts, secured property, and leases terminates on the 30th day after the new petition date unless a party in interest both moves to extend AND completes notice and a hearing before the 30-day period expires while demonstrating good faith.
- **PROOF:** In Re Chaney, 362 B.R. 690 (Bankr. E.D. Va. Jan. 17, 2007) (quoting 11 U.S.C. § 362(c)(3)(A)-(B) mandatory 30-day hearing completion deadline) ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `BIZ-108` — corporate_stay_nondebtor_defendants (`PRIMARY`)
- **DON'T:** NEVER assume a corporate debtor's bankruptcy stay pauses appellate rulings or excuses untimely motions to reopen and amend as to non-debtor individual executive defendants.
- **WHEN:** When a corporate defendant in parallel securities-fraud litigation enters bankruptcy while claims against former executives and individual defendants remain pending on appeal.
- **WHY:** The debtor corporation's bankruptcy stay suspends appellate disposition only as to the corporate debtor, not as to individual non-debtor defendants; appellate courts still affirm dismissal or refusal to permit untimely amended complaints directly against the individual defendants.
- **PROOF:** In Re: Hertz Global Holdings, Inc. Securities Litigation, No. 19-3532 (3d Cir. Oct. 13, 2020) (affirming refusal to reopen/amend as untimely only as to individual defendants due to Hertz's bankruptcy) ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `BIZ-109` — affiliated_adversary_principal_stay (`PRIMARY`)
- **DON'T:** NEVER file a third-party "single business enterprise" claim against an individual principal inside an affiliated corporate bankruptcy's adversary proceeding without verifying the principal is not in an active personal bankruptcy.
- **WHEN:** When a creditor sued by a corporate liquidating trustee in an affiliated corporate bankruptcy seeks to join the company's principal via a third-party complaint while the principal has an active Chapter 7 case.
- **WHY:** Asserting a third-party action directly against an individual who is a debtor in a pending Chapter 7 case without stay relief violates the § 362 automatic stay in the individual's case and initiates a core proceeding under 28 U.S.C. §§ 1334(b) and 157(b)(2) for willful stay-violation damages.
- **PROOF:** In re Adkins (Bankr. N.D. Tex. May 12, 2014 hearing; R.L. Adkins Corp. Case No. 11-10241 / Morton Adversary No. 13-01057; McLoba Partners third-party action against Chapter 7 debtor Adkins) ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `BIZ-110` — post_petition_execution_disbursement (`PRIMARY`)
- **DON'T:** NEVER accept or negotiate a court-clerk execution disbursement check after receiving notice of the debtor's bankruptcy filing, even if the sheriff collected the funds pre-petition.
- **WHEN:** When a judgment creditor's pre-petition execution yielded funds held by a sheriff or court clerk within 90 days of filing, and the clerk disburses the check post-petition after bankruptcy notice.
- **WHY:** Negotiating the clerk's execution check post-petition after notice of the bankruptcy—particularly where pre-petition money orders from the debtor's wholly owned business were within 90 days and scheduled as exempt—exposes the creditor and its counsel to adversary claims for stay-violation punitive damages (§ 362), exempt-property recovery (§ 522(h)/(i)), and preference avoidance (§§ 547(b), 550).
- **PROOF:** Schwartz v. Pitman-Moore, Inc. (In Re Schwartz), 54 B.R. 321 (Bankr. W.D. Wis. Oct. 8, 1985) (clerk disbursed $940 execution check Feb. 26 after Jan. 30 Chapter 7 petition and notice) ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `BIZ-111` — cba_arbitration_stay_reversal (`PRIMARY`)
- **DON'T:** NEVER assume a bankruptcy court automatic-stay order insulating a Chapter 11 debtor from union collective-bargaining arbitration or wet-leasing injunction suits will survive district court review.
- **WHEN:** When a Chapter 11 trustee relies on bankruptcy court stay orders to block a union from arbitrating collective-bargaining labor protective provisions or suing to enjoin operational workarounds like wet-leasing aircraft and crews.
- **WHY:** District courts exercising appellate review can reverse bankruptcy court orders that stay union CBA arbitration and CBA-enforcement injunction actions, exposing the Chapter 11 estate's operational restructuring tactics (such as wet-leasing) to non-bankruptcy labor litigation and arbitration.
- **PROOF:** In re Ionosphere Clubs, Inc. and Eastern Airlines, Inc., 922 F.2d 984 (2d Cir. Dec. 21, 1990) (noting April 10, 1990 S.D.N.Y. order reversing two bankruptcy court orders staying ALPA arbitration and wet-leasing suit) ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `BIZ-112` — preference_contemporaneous_exchange (`PRIMARY`)
- **DON'T:** DO NOT rely on the 11 U.S.C. § 547(c)(1) contemporaneous-exchange exception to defeat a bankruptcy trustee's preference-avoidance counterclaim on a delayed purchase-money vehicle lien.
- **WHEN:** When a secured lender seeks to defend a vehicle security interest perfected after the debtor took possession on closing day against a 11 U.S.C. § 547 preference counterclaim.
- **WHY:** Even if lower courts treat a loan closing and subsequent title-service perfection as a contemporaneous exchange under § 547(c)(1), appellate precedent reverses that application as a matter of law and exposes the lien to preference avoidance.
- **PROOF:** Union Bank & Trust Co., Erie v. Baker (In re Tressler), 771 F.2d 791 (3d Cir. Sept. 4, 1985): Third Circuit reversed both the bankruptcy court and district court, which had applied § 547(c)(1) to grant § 362 stay relief and dismiss the Chapter 13 trustee's § 547 preference counterclaim. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `BIZ-113` — collateral_perfection_chain (`PRIMARY`)
- **DON'T:** NEVER surrender vehicle possession to a borrower at loan closing while delegating lien perfection to an unmonitored multi-hop dealer, third-party title service, and state DMV mail chain.
- **WHEN:** When financing a debtor's vehicle purchase where the borrower takes same-day possession under a note and security agreement before the state certificate of title is issued.
- **WHY:** Dealer mailing delays (4 days post-closing) and intermediary title-service handling (8 days post-closing to receipt before forwarding to the state DOT) create a perfection lag that leaves the security interest vulnerable to trustee preference avoidance.
- **PROOF:** Union Bank & Trust Co., Erie v. Baker (In re Tressler), 771 F.2d 791 (3d Cir. Sept. 4, 1985): Debtors took possession of the car on Feb. 9, 1984 ($10,343.87 loan); dealer mailed documents Feb. 13; P.A.A. Services received them Feb. 17 before forwarding to PennDOT, resulting in reversal of stay relief under § 547. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `BIZ-114` — stay_relief_preference_exposure (`PRIMARY`)
- **DON'T:** DO NOT file a 11 U.S.C. § 362 motion for relief from the automatic stay on a post-possession perfected loan without first auditing the perfection timeline for 11 U.S.C. § 547 preference exposure.
- **WHEN:** When a lender holds a security agreement executed contemporaneously with a loan and debtor possession, but title/lien perfection occurred days later through third-party intermediaries.
- **WHY:** Moving for § 362 stay relief invites the bankruptcy trustee to assert a § 547 preference-avoidance counterclaim; even if the bankruptcy and district courts dismiss the counterclaim under § 547(c)(1), the Third Circuit reverses and reinstates the preference challenge.
- **PROOF:** Union Bank & Trust Co., Erie v. Baker (In re Tressler), 771 F.2d 791 (3d Cir. Sept. 4, 1985): Union Bank's § 362 stay-relief action prompted the Chapter 13 trustee's § 547 preference counterclaim, and the Third Circuit reversed the lower courts' dismissal of that counterclaim. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `BIZ-115` — repeat_filer_estate_stay (`PRIMARY`)
- **DON'T:** NEVER assume property of the bankruptcy estate remains protected by the automatic stay past day 30 when refiling within one year of a prior dismissed case without a § 362(c)(3)(B) extension.
- **WHEN:** When a debtor files a Chapter 7, 11, or 13 petition within one year of having a prior bankruptcy case dismissed and no party in interest obtains a stay continuation under 11 U.S.C. § 362(c)(3)(B).
- **WHY:** Although the majority view reads 11 U.S.C. § 362(c)(3)(A)'s termination "with respect to the debtor" as leaving property of the estate protected, courts following the minority view terminate the automatic stay in its entirety after 30 days, exposing estate property to creditor action.
- **PROOF:** Smith v. Maine Bureau of Revenue Servs. (D. Me.): District Court affirmed Bankruptcy Court's adoption of the minority view of 11 U.S.C. § 362(c)(3)(A), holding the automatic stay terminated in its entirety—including as to estate property—after the repeat Dec. 28, 2016 Chapter 13 filing following a Nov. 2016 dismissal. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `BIZ-116` — plan_confirmation_stay_lapse (`PRIMARY`)
- **DON'T:** DO NOT rely on subsequent confirmation of a Chapter 13 plan to restore or moot an automatic stay that already terminated 30 days post-petition under 11 U.S.C. § 362(c)(3)(A).
- **WHEN:** When a repeat-filer debtor obtains Chapter 13 plan confirmation after the 30-day § 362(c)(3)(A) window lapsed and a creditor has sought stay-termination clarification under 11 U.S.C. § 362(j).
- **WHY:** Plan confirmation does not cure a pre-confirmation § 362(c)(3)(A) stay lapse or moot a creditor's § 362(j) motion, allowing the court to confirm post-confirmation that the stay terminated as to estate property and leaving the estate exposed to enforcement.
- **PROOF:** Smith v. Maine Bureau of Revenue Servs. (D. Me.): Despite confirming the debtor's Chapter 13 plan on Mar. 22, 2017, the Bankruptcy Court adjudicated MRS's Feb. 16, 2017 § 362(j) request regarding its ~$52,000 claim and confirmed stay termination, which the District Court affirmed. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `BIZ-117` — post_petition_judgment_recording (`PRIMARY`)
- **DON'T:** NEVER obtain or record a memorandum of judgment after the judgment debtor has filed a bankruptcy petition, even within 24 hours of filing and on a valid pre-petition judgment.
- **WHEN:** When a creditor holds a pre-petition state-court money judgment and attempts to obtain or record a memorandum of judgment on or after the debtor's bankruptcy petition date.
- **WHY:** Obtaining and recording a memorandum of judgment post-petition violates the automatic stay under 11 U.S.C. § 362(a)(4), and the bankruptcy court declares the resulting memorandum of judgment void ab initio.
- **PROOF:** In re Magallanez, 403 B.R. 558 (Bankr. N.D. Ill. Mar. 31, 2009): L.D.S., L.L.C. obtained a $30,000 judgment on Apr. 29, 2004, debtors filed Chapter 7 on June 30, 2004, and LDS obtained and recorded a memorandum of judgment on July 1, 2004; the court held it violated § 362(a)(4) and voided it ab initio. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `BIZ-118` — retroactive_stay_annulment (`PRIMARY`)
- **DON'T:** DO NOT count on a lack of willfulness or post-petition ignorance to obtain retroactive annulment of the automatic stay under 11 U.S.C. § 362(d) for a post-petition lien recording.
- **WHEN:** When a creditor non-willfully records a memorandum of judgment after the debtor's bankruptcy petition and moves for retroactive stay annulment under 11 U.S.C. § 362(d) to save its lien.
- **WHY:** Lack of willfulness only insulates a creditor from statutory damages; it does not entitle the creditor to retroactive stay annulment under § 362(d), leaving the court free to deny annulment and void the post-petition judgment lien ab initio.
- **PROOF:** In re Magallanez, 403 B.R. 558 (Bankr. N.D. Ill. Mar. 31, 2009): Although the court found LDS's stay violation was not willful, it expressly denied LDS's request to annul the stay retroactively under § 362(d) and voided LDS's memorandum of judgment ab initio. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `BIZ-119` — corporate_creditor_stay_damages (`PRIMARY`)
- **DON'T:** NEVER seek statutory damages, attorney's fees, or costs under 11 U.S.C. § 362(h) [now § 362(k)] when the movant enforcing the automatic stay is a bank, trustee, or other non-individual entity.
- **WHEN:** When a corporate creditor, national banking association, or institutional trustee prosecutes a competing creditor's post-petition violation of 11 U.S.C. § 362(a)(4).
- **WHY:** Section 362(h) [now § 362(k)] limits recovery of damages, attorney's fees, and costs to an injured "individual"; non-individual institutional entities lack statutory eligibility for monetary relief even when they succeed in voiding the offending lien.
- **PROOF:** In re Magallanez, 403 B.R. 558 (Bankr. N.D. Ill. Mar. 31, 2009): U.S. Bank National Association, as Trustee, prevailed in voiding LDS's judgment lien under § 362(a)(4), but the court denied § 362(h) damages, fees, and costs in part because "U.S. Bank is not an individual." ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `BIZ-120` — unwillful_stay_violation_sanctions (`PRIMARY`)
- **DON'T:** DO NOT budget for or expect fee-shifting or damages under 11 U.S.C. § 362(h) [now § 362(k)] upon proving a competing creditor's § 362(a)(4) stay violation unless you also prove the violation was willful.
- **WHEN:** When moving for declaratory voidance and monetary sanctions against a creditor that recorded a judgment lien one day post-petition without proven knowledge or willful intent.
- **WHY:** Although an unwillful post-petition recording still violates § 362(a)(4) and voids the lien ab initio, § 362(h) monetary recovery (damages, fees, and costs) independently requires willfulness and is denied in full when willfulness is absent.
- **PROOF:** In re Magallanez, 403 B.R. 558 (Bankr. N.D. Ill. Mar. 31, 2009): The court granted U.S. Bank's motion voiding LDS's July 1, 2004 memorandum of judgment under § 362(a)(4), yet denied all damages, fees, and costs under § 362(h) because "the stay violation was not willful." ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `BIZ-121` — adversary_proceeding_waiver (`PRIMARY`)
- **DON'T:** DO NOT pursue a declaratory judgment or lien-validity ruling over an automatic-stay violation via a Rule 9014 contested-matter motion without an explicit Rule 7001(2), (7), and (9) waiver stipulation.
- **WHEN:** When a party seeks declaratory relief and lien invalidation arising from a § 362(a)(4) stay violation by contested-matter motion rather than an adversary complaint.
- **WHY:** Federal Rule of Bankruptcy Procedure 7001(2), (7), and (9) entitles opposing parties to formal adversary-proceeding procedures for lien validity, equitable relief, and declaratory judgments, barring Rule 9014 motion adjudication absent an explicit waiver stipulation.
- **PROOF:** In re Magallanez, 403 B.R. 558 (Bankr. N.D. Ill. Mar. 31, 2009): U.S. Bank sought a declaratory judgment under § 362(a)(4), and the court proceeded by Rule 9014 motion only because counsel stipulated to waive adjudication as an adversary proceeding under Fed. R. Bankr. P. 7001(2), (7), and (9). ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `BIZ-001` — accounting_fraud_and_internal_controls (`ENCYC`)
- **DON'T:** NEVER falsify balance-sheet entries or overstate corporate assets to artificially inflate reported earnings and prop up a public company's stock price.
- **WHEN:** Senior executives at a large public telecom carrier face pressure to sustain earnings growth and stock valuation across consecutive reporting periods (1999–2002).
- **WHY:** Internal audit reviews and subsequent investigations expose the multi-billion-dollar ledger fabrication, triggering immediate collapse into bankruptcy and multi-decade federal prison sentences for leadership.
- **PROOF:** Between 1999 and 2002, WorldCom executives led by CEO Bernard Ebbers overstated assets by over $11 billion (including $3.8 billion in fraudulent balance-sheet entries uncovered by VP Cynthia Cooper's internal audit), causing WorldCom's July 2002 bankruptcy and a 25-year prison sentence for Ebbers in 2005. ([source](https://en.wikipedia.org/wiki/WorldCom_scandal))

### `BIZ-005` — banking_deposit_concentration (`ENCYC`)
- **DON'T:** NEVER allow a commercial bank's funding base to reach ~30% concentration in a single volatile sector (cryptocurrency businesses) while nearly 90% of total deposits sit above insured coverage limits.
- **WHEN:** A commercial bank with $82.6B in deposits relies heavily on uninsured specialty balances and peer banks in the same niche or uninsured tier fail.
- **WHY:** Uninsured depositors face principal loss above statutory FDIC caps, so peer bank closures trigger immediate, correlated panic withdrawals ($10B+ in days) that exhaust liquidity and force state banking regulators to seize and close the institution.
- **PROOF:** By 2021 cryptocurrency businesses represented 30 percent of Signature Bank's deposits and 89.3 percent of its deposits were uninsured (4th highest in the U.S.); following Silvergate Bank's closure and Silicon Valley Bank's collapse, nervous customers withdrew over $10 billion and New York officials closed Signature on March 12, 2023. ([source](https://en.wikipedia.org/wiki/Signature_Bank))

### `BIZ-006` — banking_risk_governance (`ENCYC`)
- **DON'T:** DO NOT rapidly scale commercial bank deposits, geographic offices, and specialty industry verticals without proportionally scaling risk controls and corporate governance.
- **WHEN:** A single-metro relationship bank expands nationally across high-growth specialty verticals (commercial real estate, venture banking, crypto) to reach $110.4B in assets.
- **WHY:** Informal relationship-era oversight fails to measure or contain concentrated liquidity and sector exposures at scale, drawing adverse FDIC and state regulatory findings and leaving the bank unable to withstand sudden funding stress.
- **PROOF:** Internal reviews by the FDIC and New York state regulators noted that Signature Bank's risk control and corporate governance had not grown commensurate with its rapid increase in deposits during the late 2010s and early 2020s, ahead of its March 2023 closure. ([source](https://en.wikipedia.org/wiki/Signature_Bank))

### `BIZ-033` — government_financing_compliance (`ENCYC`)
- **DON'T:** DO NOT submit inaccurate financial or operational information to government agencies (such as the Department of Energy) when securing federal loan guarantees.
- **WHEN:** A private manufacturer applies for or draws down taxpayer-backed federal loan guarantees under public and political scrutiny.
- **WHY:** Misleading federal underwriters triggers FBI raids, multi-year DOJ and Inspector General probes, and intense political scandal upon insolvency—even when the investigation ultimately closes without criminal charges.
- **PROOF:** Following Solyndra's 2011 bankruptcy, it was publicized that the company used inaccurate information to mislead the Department of Energy in obtaining government loan guarantees, leading to an FBI raid on its offices and a four-year joint DOJ and DOE Inspector General investigation. ([source](https://en.wikipedia.org/wiki/Solyndra))

### `BIZ-037` — leverage_and_mass_tort_litigation (`ENCYC`)
- **DON'T:** NEVER carry a large corporate debt load alongside thousands of unresolved mass-tort lawsuits without resolving or ring-fencing the combined legal and financial burden early.
- **WHEN:** A multi-thousand-store retail pharmacy chain (Rite Aid peaked at over 5,000 stores) faces systemic mass-tort litigation (opioid crisis claims) on top of heavy debt.
- **WHY:** Simultaneous debt-service demands and multi-thousand-claim legal exposure overwhelm operating cash flows and restructuring negotiations, forcing bankruptcy and ultimately full asset liquidation.
- **PROOF:** Rite Aid filed for Chapter 11 bankruptcy in October 2023 due to a large debt load, thousands of lawsuits alleging involvement in the opioid crisis, and a failed restructuring, eventually liquidating all remaining assets in May 2025. ([source](https://en.wikipedia.org/wiki/Rite_Aid))

### `BIZ-039` — m_and_a_antitrust_execution (`ENCYC`)
- **DON'T:** NEVER walk away from an agreed strategic merger (Frontier) to accept a higher competing bid (JetBlue) without pricing in fatal DOJ and state antitrust block risk.
- **WHEN:** A financially vulnerable airline receives a higher rival takeover offer that raises clear federal and state horizontal antitrust concerns.
- **WHY:** Antitrust litigation delays closure for years and ends in a court injunction terminating the deal, stranding the standalone target without its original merger partner and pushing it into bankruptcy months later.
- **PROOF:** After agreeing to merge with Frontier Airlines in 2022, Spirit accepted a competing JetBlue proposal; a federal judge blocked the JetBlue deal in January 2024 following a DOJ and state attorneys general antitrust suit, the airlines terminated the deal in March 2024, and Spirit filed Chapter 11 in November 2024. ([source](https://en.wikipedia.org/wiki/Spirit_Airlines))

### `BIZ-042` — regulated_deeptech_fraud (`ENCYC`)
- **DON'T:** DO NOT raise mega-rounds or commercialize regulated clinical diagnostics based on unvalidated or false hardware accuracy claims.
- **WHEN:** Venture-backed healthcare/diagnostics companies raising large private rounds ($700M+, $9B valuation) and signing commercial clinical partnerships without independently verified analytical validity.
- **WHY:** Physical clinical assays are empirically testable by independent medical researchers and clinical biochemists; once validity is publicly challenged, cascading regulatory enforcement (CMS, SEC, state attorneys general) and partner/investor litigation simultaneously destroy operating licenses and equity value.
- **PROOF:** Theranos raised >$700M to a $9B valuation (2013–2014) claiming rapid, accurate small-volume blood tests; after 2015 scrutiny from John Ioannidis, Eleftherios Diamandis, and WSJ journalist John Carreyrou, SEC, CMS, state AG, partner, investor, and patient actions wiped Elizabeth Holmes' net worth from $4.5B to "nothing" by June 2016. ([source](https://en.wikipedia.org/wiki/Theranos))

### `BIZ-044` — regulatory_and_aml_compliance (`ENCYC`)
- **DON'T:** NEVER onboard fast-growing or high-risk specialty client verticals (such as cryptocurrency businesses) without strict anti-money-laundering (AML) transaction scrutiny.
- **WHEN:** A commercial bank opens its deposit and payment rails to a high-velocity, high-risk sector (cryptocurrency businesses) to accelerate deposit growth.
- **WHY:** Lax client-activity vetting violates federal AML obligations and triggers Department of Justice investigations, compounding liquidity distress with severe criminal and regulatory enforcement exposure.
- **PROOF:** Two days after Signature Bank was closed on March 12, 2023, it became known that the U.S. Department of Justice was investigating the bank concerning its failure to properly scrutinize clients' activities for signs of money laundering. ([source](https://en.wikipedia.org/wiki/Signature_Bank))

### `BIZ-047` — subscription_unit_economics (`ENCYC`)
- **DON'T:** NEVER price an uncapped retail-cost subscription ($9.95/month for up to one movie ticket per day) below the marginal retail price of a single usage event when fulfilling via third-party retail payments.
- **WHEN:** Consumer subscription intermediaries reimbursing full third-party retail ticket prices per user transaction at high usage frequency.
- **WHY:** Because each ticket is funded at full retail cost on a prepaid debit card against a fixed $9.95/month fee, aggressive growth among heavy users scales negative gross margins linearly with utilization until cash reserves collapse into insolvency.
- **PROOF:** After Helios and Matheson Analytics acquired MoviePass in 2017 and cut pricing to $9.95/month for up to a ticket a day loaded onto a prepaid debit card, membership ballooned past 3 million by June 2018, causing financial distress, shutdown in September 2019, and Chapter 7 bankruptcy on January 28, 2020. ([source](https://en.wikipedia.org/wiki/MoviePass))

## Tier A — Empirical Failure Modes & Postmortems (71)

### `BIZ-051` — asset_liquidation (`PRIMARY`)
- **DON'T:** DO NOT assume standalone source code is your highest-value liquidation asset in a shutdown or expect a high sale price without bundling integration labor.
- **WHEN:** Winding down an unsuccessful software startup and trying to monetize leftover assets rather than shutting down empty-handed.
- **WHY:** Unmaintained startup code has low standalone demand compared to customer lists, email lists, pre-qualified leads, and ad designs; buyers only pay well for code when avoiding late-delivery contract penalties and when the original team is contracted to integrate and ship it.
- **PROOF:** Founder `fxtentacle` reported that source code alone typically fetches less than customer contacts, email lists, leads, and ad designs—good code sales only occurred when buyers had overpromised to contractually bound customers and hired the sellers for a month to integrate CI and ship it. ([source](https://news.ycombinator.com/item?id=21743302))

### `BIZ-056` — capex_working_capital_death_spiral (`PRIMARY`)
- **DON'T:** Do not adopt an asset-heavy rental business model (such as renting expensive hardware) under the assumption that accelerating sales volume will cure business problems.
- **WHEN:** Scaling a capital-intensive hardware-rental startup experiencing exponential customer growth before recouping upfront equipment costs.
- **WHY:** Each new customer requires immediate upfront CapEx to purchase expensive hardware while revenue arrives only incrementally via rent; exponential sales growth therefore generates exponential capital requirements, causing rapid growth itself to exhaust capital and kill the business.
- **PROOF:** Comment by [catwell] in HN thread 'Ask HN: Important nonobvious startup/business lessons you've learned?' describing a fast-growing hardware-rental startup. ([source](https://news.ycombinator.com/item?id=31312820))

### `BIZ-059` — competitive_benchmarking (`PRIMARY`)
- **DON'T:** DO NOT benchmark your startup's organic growth rate against a rival's headline metrics or force strategy to match their pace without verifying that the rival's numbers are real.
- **WHEN:** Venture-backed markets where investors evaluate startups relative to high-growth peers whose user or ad-click metrics have not been independently audited.
- **WHY:** Fraudulent players skew market dynamics and investor expectations with artificially inflated metrics, punishing honest operators who refuse to fake numbers and pressuring them toward unsustainable growth tactics.
- **PROOF:** In HN #36475376, founders recounted repeatedly being pressed by investors on why they were not growing as fast as rival "X", only to later learn X was fabricating growth via fake users or inflated attributed clicks all along. ([source](https://news.ycombinator.com/item?id=36475376))

### `BIZ-060` — content_platform_strategy (`PRIMARY`)
- **DON'T:** DO NOT build a niche subscription streaming platform purely on non-exclusive licensed catalog without reinvesting growth into exclusive original content.
- **WHEN:** Operating a subscription video platform in a saturated digital media market where content abundance pushes consumer willingness-to-pay toward zero.
- **WHY:** Non-exclusive content owners can outcompete you directly on the identical catalog at a lower price or license it to cheaper rivals; without exclusive content control, saturation triggers a race to free that erodes subscriber retention and pricing power.
- **PROOF:** Launch HN discussion for BlackOakTV (YC S21, id=28087309), citing Netflix's aggressive reinvestment into exclusive high-quality originals to defend pricing power and cultural relevance. ([source](https://news.ycombinator.com/item?id=28087309))

### `BIZ-062` — creditor_triage (`PRIMARY`)
- **DON'T:** Do not pay off a small legal bill to a large law firm ahead of urgent creditors when winding down an insolvent startup with dwindling cash.
- **WHEN:** An insolvent startup owes a modest balance (e.g., ~$3k) to a large law firm while facing immediate cash-crunch pressure from multiple creditors.
- **WHY:** A large-firm lawyer carrying a $2-3M+ book of business experiences negligible financial impact from a $3k non-collection and has a relationship incentive to agree to a deferred payment arrangement, whereas paying them first needlessly drains scarce cash.
- **PROOF:** Ask HN thread "My startup failed. $9k in debt and need to pay most of it in 12 days." (id=1724247), comment by [jimdotrose] contrasting a $3k unpaid bill against a big-firm partner's $2-3M+ book. ([source](https://news.ycombinator.com/item?id=1724247))

### `BIZ-063` — delivery_pricing_elasticity (`PRIMARY`)
- **DON'T:** DO NOT stack delivery fees, taxes, and tips onto an everyday commodity meal until all-in checkout cost approaches ~2x the walk-in local substitute, expecting $20 promo credits to sustain retention.
- **WHEN:** Urban lunchtime meal-delivery startups competing directly against $9–$10 local restaurant/walk-in substitutes.
- **WHY:** While $20 acquisition promos temporarily subsidize trial orders, an all-in $17 price point for an everyday lunch destroys organic repeat demand once credits expire, leaving fixed fleet and kitchen costs unsustainable.
- **PROOF:** A prospective customer replying directly to Sprig's SF manager's "$20 from Sprig" promo email (HN #14425837) rejected the service solely on price because a normal lunch cost $9–$10 while Sprig's lunch with all fees reached $17; Sprig, Bento, and Spoonrocket all shut down. ([source](https://news.ycombinator.com/item?id=14425837))

### `BIZ-064` — founder_decision_hygiene (`PRIMARY`)
- **DON'T:** Do not agree to relaunch or expand an exhausting venture into a broader market with an enthusiastic outside promoter immediately after burning out on a solo run.
- **WHEN:** Finishing a prolonged solo startup grind in a state of exhaustion, financial depletion, and isolation when an external business partner (e.g., an MBA) pitches a rebranded, broader-market relaunch.
- **WHY:** Fatigue, financial desperation, and founder loneliness erode critical due diligence and negotiation leverage, making it easy to be talked into taking on a brand-new entity and expanded market scope while lacking the energy to execute or vet the partner.
- **PROOF:** Ask HN thread "Founders whose startups have failed, where did life take you afterwards?" (id=8578514), comment by [xinterp] (Variant 2) on being convinced by an MBA while tired, broke, and lonely. ([source](https://news.ycombinator.com/item?id=8578514))

### `BIZ-065` — founder_endurance_and_problem_selection (`PRIMARY`)
- **DON'T:** Do not pick a startup problem solely because it looks fast-growing or cool if you lack enough personal conviction to work on it for five or more years.
- **WHEN:** Selecting an initial company idea before committing multi-year founder equity and career opportunity cost.
- **WHY:** Early-stage startups routinely endure prolonged stretches without traction; without deep personal connection to the problem, founder motivation collapses mid-journey and the company dies of abandonment.
- **PROOF:** Michael Seibel (YC) talk "The Biggest Mistakes First-Time Founders Make": Seibel observes that many startups fail not from external competition alone but because founders picked a problem they thought sounded cool or fast-growing and lost motivation before putting in the 5+ years required to solve it. ([source](https://www.youtube.com/watch?v=D56QeyyQMLI))

### `BIZ-066` — founder_equity_governance (`PRIMARY`)
- **DON'T:** DO NOT contribute pure technical sweat equity for a minority (<50%) stake alongside a capital-contributing co-founder without explicit continuation and IP governance terms.
- **WHEN:** Two-founder startups where one co-founder funds cash expenses for >50% ownership and the technical co-founder contributes only labor for <50%.
- **WHY:** The majority cash co-founder holds unilateral control over winding down the legal entity (e.g., for year-end tax closure) and can carry the pivoted business forward without the minority technical founder.
- **PROOF:** In HN #21743302, the technical co-founder (`sad_cofounder`) owned <50% after investing time while the co-founder funded a designer/product owner; on shutdown, the co-founder enforced year-end closure of the entity and continued pursuing their last pivot without the technical founder. ([source](https://news.ycombinator.com/item?id=21743302))

### `BIZ-067` — growth_metrics_integrity (`PRIMARY`)
- **DON'T:** DO NOT raise growth rounds or report unicorn user metrics—or fire internal employees who flag bot traffic—when user activity is dominated by automated or fake accounts.
- **WHEN:** Consumer social/messaging startups chasing late-stage VC valuations ($1.2B+) where MAU/DAU growth drives capital allocation.
- **WHY:** Silencing internal whistleblowers allows 95% synthetic bot traffic to masquerade as organic network growth; once exposed, the absence of genuine human retention destroys investor trust and forces immediate company shutdown.
- **PROOF:** Messaging startup IRL ("In Real Life") raised $200M to a $1.2B valuation, allegedly fired a former employee who voiced concerns that users were bots, and shut down after 95% of its users were exposed as fake. ([source](https://news.ycombinator.com/item?id=36475376))

### `BIZ-068` — hardware_org_architecture (`PRIMARY`)
- **DON'T:** DO NOT let remote R&D scientists build core algorithms (e.g., computer vision/world tracking) on an incompatible OS stack from the shipping hardware team.
- **WHEN:** Multi-office hardware/deep-tech startups scaling rapidly (12 to ~300 staff) across separate engineering and research locations.
- **WHY:** Cross-office communication silos combined with divergent OS platforms (iOS R&D vs. Android hardware) render flagship research demos non-integrable into the shipping device, wasting R&D headcount without product output.
- **PROOF:** At AR headset startup Daqri (which grew from ~12 to ~300 employees before shutting down), the helmet was built on Android in LA while Sunnyvale vision scientists built on iOS, yielding an impressive world-tracking demo that could not be used in the product. ([source](https://news.ycombinator.com/item?id=20963881))

### `BIZ-070` — idea_selection_and_moats (`PRIMARY`)
- **DON'T:** Do not attempt to resurrect a failed startup idea from a post-mortem repository in a domain where you do not personally experience the problem and lack the prior founders' exact failure context.
- **WHEN:** Evaluating defunct startups or post-mortem summaries to pick up and relaunch a seemingly good idea.
- **WHY:** Public summaries omit the non-obvious fatal flaws that only the original founders learned, causing you to hit the same hidden trap—and if early traction appears, a domain insider who actually suffers the problem and knows its edge cases can enter and wipe you out.
- **PROOF:** Ask HN thread "Is there a repository of failed startups (re-usable startups idea)?" (id=3438079), comment by [kogir] warning against blind idea resurrection. ([source](https://news.ycombinator.com/item?id=3438079))

### `BIZ-071` — insolvency_decisions (`PRIMARY`)
- **DON'T:** DO NOT take on massive personal debt ($700k+) or refuse to fold an insolvent company out of pride or trying to "do the right thing" during a severe downturn.
- **WHEN:** Founders/owners confronting deep insolvency during macroeconomic shocks (e.g., 2008 financial crisis) where winding down the entity is still viable.
- **WHY:** Bridging insolvency with heavy personal debt traps the operator for years in a high-stress treadmill where multi-million-dollar revenue must be maintained merely to service legacy debt and survive, rather than resetting cleanly.
- **PROOF:** Founder `datahack` went $700k in the hole during the 2008 financial crisis trying to "do the right thing," spending four years forced to operate a multi-million-dollar revenue business just to stay afloat and dig out—concluding it was far worse than folding. ([source](https://news.ycombinator.com/item?id=7140231))

### `BIZ-074` — product_iteration (`PRIMARY`)
- **DON'T:** DO NOT stop maintaining a newly shipped v1 product to pivot into building a v2 rewrite before achieving real customer traction on v1.
- **WHEN:** Early-stage software startups post-v1 launch with limited runway and unproven product-market fit.
- **WHY:** Halting maintenance on the live v1 product kills any emerging user adoption and feedback loop while burning remaining time and capital on an unvalidated v2 build, leaving zero traction when co-founder patience or runway ends.
- **PROOF:** Shutting-down co-founder `sad_cofounder` attributed having zero real customer traction to pivoting away from their newly released app, ceasing maintenance on it, and sinking remaining effort into v2 instead. ([source](https://news.ycombinator.com/item?id=21743302))

### `BIZ-075` — product_validation (`PRIMARY`)
- **DON'T:** DO NOT build software solely to solve your own personal workflow annoyance and try to monetize it retroactively without validating external buyer demand.
- **WHEN:** Attempting to turn a solo side project built for personal use into a commercial software product.
- **WHY:** Building for yourself first skips verifying how many prospects share the pain point, how much they are willing to pay, and how you will reach and convert them—leaving a finished product with unvalidated willingness to pay and no distribution path.
- **PROOF:** HN "Ask HN: What do I do with my side projects?" (id=39507831), analyzing why personal utility projects (such as a keyboard-shortcut learning tool) fail to convert into paying businesses when built backwards from personal tasks. ([source](https://news.ycombinator.com/item?id=39507831))

### `BIZ-077` — startup_wind_down (`PRIMARY`)
- **DON'T:** DO NOT take possession of a shut-down startup's codebase informally or cancel hosting accounts without notarized IP transfer, explicit user-data custody decisions, and overwriting server data.
- **WHEN:** Multi-founder software shutdowns where one founder retains the source code and decommissions production infrastructure.
- **WHY:** Informal handoffs leave code ownership legally disputed for future projects, while canceling hosts without overwriting stored user data with junk values and explicitly closing free/paid accounts leaves residual data exposure and lingering account liabilities.
- **PROOF:** Experienced shutdown procedure in HN #21743302 specifies signing and notarizing a code transfer/duplication agreement, deciding data ownership, overwriting server/service data with junk values before cancellation, and canceling both monthly and free services. ([source](https://news.ycombinator.com/item?id=21743302))

### `BIZ-079` — turnaround_restructuring (`PRIMARY`)
- **DON'T:** NEVER predicate an out-of-court turnaround strategy on simultaneously securing voluntary concessions from business and labor partners plus unclosed external financing after liquidity has begun deteriorating.
- **WHEN:** Executing a turnaround in a capital- and labor-intensive retail business with deteriorating liquidity (e.g., The Great Atlantic & Pacific Tea Company in December 2010).
- **WHY:** Multi-party negotiation friction with business and labor partners stalls cost reductions while external financing fails to close, allowing ongoing cash burn to exhaust liquidity and force a Chapter 11 filing and superpriority DIP encumbrance across all U.S. entities.
- **PROOF:** A&P's December 12, 2010 Chapter 11 filing was triggered by deteriorating liquidity combined with failures to implement additional financing initiatives and obtain necessary cost concessions from business and labor partners, blocking its previously announced turnaround strategy; it entered a superpriority DIP within two days. ([source](https://www.sec.gov/Archives/edgar/data/43300/000119312510281423/d8k.htm))

### `BIZ-081` — unit_economics_quality_death_spiral (`PRIMARY`)
- **DON'T:** DO NOT slash product quality via institutional mass-production shortcuts (hiring airline/cafeteria mass-catering leadership) to rescue margins on a premium consumer service.
- **WHEN:** Premium-priced on-demand food delivery startups facing cash burn and unit-margin pressure.
- **WHY:** Customers paying premium delivered prices immediately punish visible drops to institutional food quality and narrow menus; word-of-mouth reputational damage persists and cannot be reversed fast enough even after restoring high-end culinary partners.
- **PROOF:** During financial desperation at meal-delivery startup Sprig, hiring airline mass-food and cafeteria executives reduced offerings to "$13+ airplane food (pre fees, tax, tip)", provoking fierce customer backlash that caused irreparable brand damage even after later partnering with Dosa and Blue Bottle before shutting down. ([source](https://news.ycombinator.com/item?id=14425837))

### `BIZ-089` — pre_launch_validation (`PRIMARY`)
- **DON'T:** DO NOT commit multi-month engineering cycles to building an infrastructure product before defining numeric kill/continue validation metrics.
- **WHEN:** Early-stage seed or accelerator startups (e.g., pre-PMF data infrastructure teams) entering full product development.
- **WHY:** Spending 7-8 months building before validating demand locks founders into sunk-cost bias, incentivizing them to rationalize a broken product rather than pivot objectively, burning 13-14 months of seed runway.
- **PROOF:** Alan Wang and Albert raised $500,000 from Y Combinator for a data infrastructure idea and spent 7-8 months building before realizing nobody wanted it, failing over 13-14 months. ([source](https://www.youtube.com/watch?v=M7CsbprY4JQ))

### `BIZ-092` — pricing_and_moat_illusions (`PRIMARY`)
- **DON'T:** NEVER treat early customer retention as product-market fit validation without verifying the buyer's switching rationale against alternatives.
- **WHEN:** First-customer retention periods (e.g., 3-6 months of usage) in markets with existing substitute tools.
- **WHY:** Price-only selection masquerades as product demand; if a customer uses you strictly because you are cheaper, you lack defensible differentiation and waste months building features for a non-repeatable wedge.
- **PROOF:** Alan Wang described working 6 months with a customer as a "6-month death cycle" after discovering at the end that being cheaper—not any differentiated value proposition—was the sole reason the customer used them. ([source](https://www.youtube.com/watch?v=M7CsbprY4JQ))

### `BIZ-095` — user_segment_alignment (`PRIMARY`)
- **DON'T:** NEVER build a horizontal consumer or creator platform for a user base you do not genuinely understand or enjoy serving.
- **WHEN:** Early product-market discovery when general-purpose platforms attract early adopters outside the founders' own affinities.
- **WHY:** Abstract technical excitement cannot sustain relentless product iteration if founders lack affinity for their actual users, stalling growth until the product narrows to a community a founder authentically loves serving.
- **PROOF:** At Justin.tv, founders were excited by democratizing live video broadly but did not love their early users; the company only broke out as Twitch when gamer Emmett Shear refocused it on video game streaming for gamers. ([source](https://www.youtube.com/watch?v=D56QeyyQMLI))

### `BIZ-096` — cofounder_vetting (`PRIMARY`)
- **DON'T:** DO NOT form a founding team with a co-founder with whom you have zero pre-existing personal, academic, or workplace stress-tested history.
- **WHEN:** Co-founder pairing prior to incorporation or raising institutional seed capital.
- **WHY:** Startup adversity places extreme strain on working dynamics; without prior context from shared projects, jobs, or friendships, founders cannot predict conflict resilience under crisis, leading to team fracture.
- **PROOF:** Michael Seibel (Y Combinator, Twitch co-founder) flagged choosing unfamiliar co-founders as a leading first-year startup mistake, stressing prior shared context from friendships, co-working, or school projects. ([source](https://www.youtube.com/watch?v=D56QeyyQMLI))

### `BIZ-097` — unit_economics_and_burn (`PRIMARY`)
- **DON'T:** NEVER equate $1M to $10M in ARR bought with $25M-$50M of venture funding with a viable, profitable, or $100M+ scalable business.
- **WHEN:** Post-seed and growth phases where large venture capital pools are available to subsidize acquisition or delivery.
- **WHY:** Smart founders can brute-force top-line ARR by spending $1 to extract $0.20 in revenue, creating an illusion of product-market fit that collapses once funding tightens because unit economics cannot scale to profitability or $100M-$1B revenue.
- **PROOF:** Michael Seibel (Y Combinator Managing Director) warned on Summation that given $25M-$50M, smart founders can push a weak business to $10M ARR simply by spending a dollar to extract 20 cents, without ever reaching profitability or $100M+ revenue. ([source](https://www.youtube.com/watch?v=ZLLPW2Z2cCg))

### `BIZ-123` — startup_geographic_hubs (`PRIMARY`)
- **DON'T:** DO NOT headquarter a startup outside established startup hubs in cities with negligible startup density.
- **WHEN:** Choosing a city in which to build, hire for, and operate a new technology startup.
- **WHY:** Outside major hubs you lose access to dense pools of industry experts, lower your internal quality bar due to weaker local standards, and lack sympathetic peers and investors who understand how startups actually operate.
- **PROOF:** Paul Graham in "The 18 Mistakes That Kill Startups" notes that Silicon Valley dominates, followed by Boston, Seattle, Austin, Denver, and New York (already ~1/20th Silicon Valley's startups per capita), while Houston, Chicago, and Detroit are too small to measure. ([source](https://paulgraham.com/startupmistakes.html))

### `BIZ-125` — startup_ideation_problem_discovery (`PRIMARY`)
- **DON'T:** DO NOT base a startup on imitating an existing successful company with minor feature variations.
- **WHEN:** Generating and validating the core thesis for a new startup product.
- **WHY:** Starting from an existing company and working backward yields shallow variations incumbents easily ignore, whereas durable startups start from specific unsolved problems observed firsthand and work forward to the software needed.
- **PROOF:** Paul Graham in "The 18 Mistakes That Kill Startups" contrasts copycat Facebook variations with Viaweb (born because online stores were hand-coded), Apple (Wozniak wanting a computer), Google (search frustration), and Hotmail (webmail at work). ([source](https://paulgraham.com/startupmistakes.html))

### `BIZ-126` — startup_pivot_discipline (`PRIMARY`)
- **DON'T:** DO NOT cling rigidly to your initial startup plan when evidence contradicts it, nor pivot erratically every week.
- **WHEN:** Reassessing product direction after initial user feedback contradicts your founding hypothesis.
- **WHY:** Startups operate by empirical discovery rather than fixed-goal execution like winning an Olympic medal; obstinately refusing to discard a flawed initial thesis starves the real opportunity, while unlinked weekly pivots prevent any direction from compounding.
- **PROOF:** Paul Graham in "The 18 Mistakes That Kill Startups" notes that most successful startups end up doing something unrecognizable from their original plan, and recommends testing whether pivots form a coherent progression. ([source](https://paulgraham.com/startupmistakes.html))

### `BIZ-127` — startup_technical_hiring (`PRIMARY`)
- **DON'T:** DO NOT found a software startup with purely non-technical business founders intending to hire programmers to build it.
- **WHEN:** Assembling the founding team and early engineering hires for a software-centric startup.
- **WHY:** Non-programmers cannot evaluate engineering talent (not even to hire a technical evaluator), and top engineers refuse to act as mere implementers of a business person's vision, leaving the company stuck with slow, low-caliber developers who lose to technical rivals.
- **PROOF:** Paul Graham in "The 18 Mistakes That Kill Startups" cites 1990s e-commerce startups killed when business founders hired weak developers based on credentials like "Microsoft Certified Developer" and lumbered like WWII bombers against technical jet-fighter competitors. ([source](https://paulgraham.com/startupmistakes.html))

### `BIZ-128` — startup_platform_selection (`PRIMARY`)
- **DON'T:** DO NOT build server-side startup products on platforms chosen from mainstream enterprise hype rather than proven technical scalability.
- **WHEN:** Selecting the operating system, runtime, language, or application delivery framework for a new software startup.
- **WHY:** Platforms that look safe and respectable to outsiders can impose fatal throughput limits or dead-end delivery mechanisms under real production load, crippling scalability or wiping out the product when the underlying stack fails.
- **PROOF:** Paul Graham in "The 18 Mistakes That Kill Startups" cites Max Levchin proving PayPal's code scaled only 1% as well on Windows as Unix (forcing a CEO switch after merging with X.com), Hotmail staying on FreeBSD for years post-Microsoft acquisition, and Java applets killing ~100% of startups that bet on them. ([source](https://paulgraham.com/startupmistakes.html))

### `BIZ-129` — startup_launch_cadence (`PRIMARY`)
- **DON'T:** DO NOT delay your initial product launch chasing 100% completion, perfection, or fear of user judgment.
- **WHEN:** Building the first release of a software product and debating whether to ship or keep polishing features.
- **WHY:** Waiting until software feels finished guarantees indefinite delay because 85% completion persists forever, depriving you of the user contact required to actually understand the problem and expose mistaken assumptions before burning runway.
- **PROOF:** Paul Graham in "The 18 Mistakes That Kill Startups" observes that software is perpetually "85% done" and estimates launching too slowly has killed roughly 100x more startups than launching too fast. ([source](https://paulgraham.com/startupmistakes.html))

### `BIZ-130` — startup_mvp_scoping (`PRIMARY`)
- **DON'T:** DO NOT launch a barebones release that fails to do anything useful on its own just to ship quickly.
- **WHEN:** Scoping the minimum feature set required before opening a newly built product to early adopters.
- **WHY:** While early adopters tolerate missing features, they reject products with zero functional utility; shipping a broken or useless first version permanently burns your reputation with early adopters who try it once and never return.
- **PROOF:** Paul Graham in "The 18 Mistakes That Kill Startups" advises shipping the smallest subset that is both useful on its own and incrementally expandable, warning that early adopters abandon products that do nothing useful. ([source](https://paulgraham.com/startupmistakes.html))

### `BIZ-131` — startup_user_discovery (`PRIMARY`)
- **DON'T:** DO NOT rely on personal intuition when building for vague user groups you do not belong to, such as teenagers or generic business users.
- **WHEN:** Designing product features for a target market whose problems the founders do not personally experience.
- **WHY:** Without firsthand experience of the user's pain, founder intuition produces ungrounded guesses; unless you recruit specific target users to talk to and empirically measure their responses, you build into an invisible void.
- **PROOF:** Paul Graham in "The 18 Mistakes That Kill Startups" calls "people interested in local events" a perennial tarpit and warns that building for non-self users (like gas stations or movie studios) requires "flying on instruments" via direct user measurement. ([source](https://paulgraham.com/startupmistakes.html))

### `BIZ-133` — startup_pmf_iteration (`PRIMARY`)
- **DON'T:** DO NOT quit when your initial launch meets user indifference, nor sit idle without iterating toward a small core of ecstatic users.
- **WHEN:** Evaluating a flat initial product launch where broad user adoption fails to materialize.
- **WHY:** Startups rarely nail product-market fit on launch day; interpreting initial silence as terminal failure forfeits viable permutations in the problem space, while failing to isolate and double down on what even a handful of users love starves both growth and morale.
- **PROOF:** Paul Graham in "How Not to Die" cites Blogger, Delicious, and Wufoo—all of which took years to succeed by starting with a tiny core of fanatically devoted users and incrementally expanding what that core loved. ([source](https://paulgraham.com/die.html))

### `BIZ-139` — startup_runway_and_burn_diagnostics (`PRIMARY`)
- **DON'T:** DO NOT run a startup past 8 to 9 months without calculating whether constant expenses and recent revenue growth reach profitability on remaining cash.
- **WHEN:** When a startup exits its earliest infancy (past 8–9 months of operating) and begins burning cash against a finite bank balance.
- **WHY:** Founders who wait too long to check whether they are default alive or default dead drift unknowingly into the 'fatal pinch'—default dead plus slow growth plus too little runway left to fix it—when investors will refuse to rescue them.
- **PROOF:** Paul Graham in 'Default Alive or Default Dead?', noting half of founders he talks to do not know their status and pointing to Trevor Blackwell's calculator so founders check early before hitting the fatal pinch. ([source](https://paulgraham.com/aord.html))

### `BIZ-140` — startup_cash_flow_contingency (`PRIMARY`)
- **DON'T:** DO NOT rely on future investor fundraising as your sole survival plan when default dead, even if revenue is growing faster than 5x per year.
- **WHEN:** When a default-dead startup counts on external capital to survive, even when revenue or usage growth looks steep.
- **WHY:** The more you depend on raising money, the harder raising becomes; investors are fickle and can still be spooked by specific flaws in your business despite 5x growth, leaving you insolvent without a written survival Plan B.
- **PROOF:** Paul Graham in 'Default Alive or Default Dead?', urging founders to separate facts from hopes ('We're default dead, but we're counting on investors to save us') and always write down a concrete Plan B. ([source](https://paulgraham.com/aord.html))

### `BIZ-141` — startup_headcount_and_burn_management (`PRIMARY`)
- **DON'T:** DO NOT hire rapidly right after raising your first round to force growth on a moderately appealing product or satisfy VC growth pressure.
- **WHEN:** When a startup with decent initial traction closes a seed round, faces heavy workload, and sees mediocre growth while investors urge scaling headcount.
- **WHY:** Adding employees rarely fixes weak product appeal—it impedes founder-led product evolution while inflating burn; when growth stalls, high expenses plus slow growth make the startup uninvestable and kill it, while VCs remain protected by portfolio diversification.
- **PROOF:** Paul Graham and Sam Altman in 'Default Alive or Default Dead?', noting Airbnb waited 4 months after Y Combinator funding to hire employee #1 and YC's top companies were never the fastest to hire. ([source](https://paulgraham.com/aord.html))

### `BIZ-142` — unit_economics_and_scaling (`PRIMARY`)
- **DON'T:** DO NOT scale up an early-stage business that still has bad unit economics just to manufacture impressive top-line growth metrics.
- **WHEN:** When a young company has initial traction with flawed unit economics and considers pouring capital into expansion.
- **WHY:** Scaling a business with broken unit economics accelerates cash burn dramatically while adding organizational rigidity, making the core model far harder to fix once large and driving rapid cash exhaustion.
- **PROOF:** Paul Buchheit in 'Default Alive or Default Dead?', warning against premature scaling when founders take a small business with bad unit economics and scale it up for impressive growth numbers. ([source](https://paulgraham.com/aord.html))

### `BIZ-143` — startup_fundraising_timing (`PRIMARY`)
- **DON'T:** DO NOT attempt to raise outside funding before you can convince investors, or when outside capital will not actually accelerate your growth.
- **WHEN:** When considering phase 2 fundraising before achieving convincing product or growth proof, or running a business that does not benefit from rapid expansion.
- **WHY:** Launching a fundraise before you are convincing does not merely waste weeks of execution time—it permanently burns your reputation with those investors so they dismiss you even if you return later.
- **PROOF:** Paul Graham in 'Fundraising Survival Guide', warning founders against trying to raise money before they can convince investors because it wastes time and damages future credibility. ([source](https://paulgraham.com/fr.html))

### `BIZ-144` — founder_attention_and_fundraising_mode (`PRIMARY`)
- **DON'T:** DO NOT fundraise part-time while running operations, and DO NOT attend investor pitch or partner meetings when you are not in fundraising mode.
- **WHEN:** When an investor offers to 'just meet and chat' or requests one partner meeting while your startup is focused on building rather than fundraising.
- **WHY:** Fundraising hijacks the top idea in a founder's mind and grinds product and growth execution to a halt; early-stage growth collapses without founder attention, and casual chats drag you down a slippery slope into premature fundraising.
- **PROOF:** Paul Graham in 'Fundraising Survival Guide', instructing founders to tell non-mode investors 'no' even to a single partner meeting unless they invest with zero convincing and zero negotiation on standard uncapped or well-capped convertible notes. ([source](https://paulgraham.com/fr.html))

### `BIZ-146` — investor_sourcing_and_social_proof (`PRIMARY`)
- **DON'T:** DO NOT rely on cold business-plan submissions or raise first on AngelList, FundersClub, or WeFunder before securing self-sourced lead investors.
- **WHEN:** When initiating a phase 2 seed fundraise and choosing how to source initial investors and sequence fundraising platforms.
- **WHY:** Phase 2 investors ignore unsolicited cold business plans, and crowdfunding or syndicate platforms yield weaker investors and stall unless you can already cite commitments from well-known investors who backed you first.
- **PROOF:** Paul Graham in 'Fundraising Survival Guide', advising startups to treat AngelList, FundersClub, and WeFunder strictly as auxiliary money raised after getting warm-intro commitments from reputable investors. ([source](https://paulgraham.com/fr.html))

### `BIZ-148` — fundraising_pipeline_execution (`PRIMARY`)
- **DON'T:** DO NOT talk to investors serially one at a time or spend equal attention on low-probability, slow-deciding investors.
- **WHEN:** When scheduling and prioritizing investor conversations across an active phase 2 fundraising round.
- **WHY:** Serial pitching drags fundraising out over months of runway and eliminates competitive FOMO pressure between investors, while unweighted attention lets flaky or slow-deciding firms waste your calendar instead of dropping off naturally.
- **PROOF:** Paul Graham in 'Fundraising Survival Guide', prescribing EV-weighted breadth-first search so parallel conversations create urgency and unresponsive investors drop in priority like failed processors in a distributed algorithm. ([source](https://paulgraham.com/fr.html))

### `BIZ-151` — investor_social_proof_signaling (`PRIMARY`)
- **DON'T:** DO NOT treat friends-and-family checks of any dollar size as a credible first commitment that signals momentum to outside investors.
- **WHEN:** When trying to secure an initial anchor commitment to unlock follow-on investor interest during a seed raise.
- **WHY:** Most investors base their conviction heavily on other investors' opinions; friends-and-family checks carry zero market validation regardless of amount, failing to catalyze the momentum needed to close institutional or angel follow-ons.
- **PROOF:** Paul Graham in 'Fundraising Survival Guide', explaining that friends-and-family money does not count as a substantial offer regardless of amount, whereas $50k from a well-known VC firm or angel usually starts the snowball. ([source](https://paulgraham.com/fr.html))

### `BIZ-152` — fundraising_closing_mechanics (`PRIMARY`)
- **DON'T:** DO NOT consider a fundraising commitment closed or report it as money raised until the cash is physically wired into your bank account.
- **WHEN:** When investors have verbally committed or started paperwork and you are counting available runway or round completion.
- **WHY:** Investors oscillate between fear of missing out and fear of backing a flop; until funds actually hit your bank account, commitments can evaporate if sentiment shifts, leaving founders who counted un-wired pledges abruptly out of cash.
- **PROOF:** Paul Graham in 'Fundraising Survival Guide', noting inexperienced founders claim '$800,000 raised' when zero is in the bank and warning that 'it's not a deal till the money's in the bank.' ([source](https://paulgraham.com/fr.html))

### `BIZ-153` — startup_prelaunch_cash_burn (`PRIMARY`)
- **DON'T:** DO NOT spend pre-launch startup cash printing business cards before development is finished unless you are actively attending conferences.
- **WHEN:** Running a cash-constrained, pre-revenue startup while product development is still unfinished.
- **WHY:** Buying printed business cards before shipping drains scarce runway on premature vanity collateral that cannot convert into revenue, unlike essential working tools such as a whiteboard.
- **PROOF:** HN practitioner bmelton in "Ask HN: My Startup is Going to Die Because I Messed Up" states as a personal rule not allowing the luxury of business cards until finished with development or attending conferences, while defending a whiteboard as necessary. ([source](https://news.ycombinator.com/item?id=2622238))

### `BIZ-154` — startup_wind_down_team_retention (`PRIMARY`)
- **DON'T:** DO NOT lay off and scatter a proven startup team when a venture fails if you have the ability to keep the group intact for a new company.
- **WHEN:** Winding down a failing early-stage startup when you still have a cohesive, high-performing core team or co-founder group.
- **WHY:** Releasing a proven team destroys hard-won working chemistry and forces you to rebuild trust and recruiting from scratch on your next venture, forfeiting the main salvageable asset from the failed business.
- **PROOF:** HN practitioner patrickyeon citing Ottawa telecom investor Terry Matthews in "Ask HN: My Startup is Going to Die Because I Messed Up": "if you've got a good team, don't lay them off and lose them. Keep them together and start another company with that team." ([source](https://news.ycombinator.com/item?id=2622238))

### `BIZ-155` — startup_runway_triage (`PRIMARY`)
- **DON'T:** DO NOT divert a final 60-day startup runway into rebranding or panic instead of testing whether you can acquire customers with materials already on hand.
- **WHEN:** Facing an external trademark or operational crisis when your startup only has 60 days of planned runway remaining.
- **WHY:** Spending your last 60 days on a rebrand or administrative overhaul burns through the remaining window without answering the only survival question—whether customers will actually pay—guaranteeing an unvalidated failure.
- **PROOF:** HN practitioner trevelyan advising founder Caleb in "Ask HN: My Startup is Going to Die Because I Messed Up" notes that with only 60 days planned, the only question that matters is getting customers in that timeframe using materials on hand. ([source](https://news.ycombinator.com/item?id=2622238))

### `BIZ-159` — venture_term_sheet_economics (`PRIMARY`)
- **DON'T:** DO NOT concede jargon-filled investor rights like participating preferred or super pro rata just to secure a higher headline valuation or press-release raise amount.
- **WHEN:** Negotiating an equity term sheet when investors offer to meet your target valuation or raise size in exchange for non-standard rights.
- **WHY:** Investors exploit founders' desire for high valuation optics by embedding punitive economic and follow-on clauses that severely damage founder outcomes even though the headline price looks flattering.
- **PROOF:** Y Combinator partners Dalton Caldwell and Michael Seibel ("Understanding Investor Terms & Incentives || Rookie Mistakes", part 1) recount YC founders giving up participating preferred and super pro rata terms they did not understand in exchange for headline valuation asks. ([source](https://www.youtube.com/watch?v=wnyI7ZM_Mrk))

### `BIZ-160` — startup_board_governance (`PRIMARY`)
- **DON'T:** NEVER surrender majority control of your startup's board of directors in order to close an early $1M financing round.
- **WHEN:** Structuring governance terms during a seed or early-stage raise around the $1M check size.
- **WHY:** Once investors hold majority board control, they possess the legal authority to terminate the founders, resulting in founders actually getting fired from the company they started.
- **PROOF:** Y Combinator ("Understanding Investor Terms & Incentives || Rookie Mistakes", part 1) describes founders who gave up board control to raise $1M and were subsequently fired from their own companies. ([source](https://www.youtube.com/watch?v=wnyI7ZM_Mrk))

### `BIZ-162` — investor_incentive_alignment (`PRIMARY`)
- **DON'T:** NEVER take venture capital from investors lacking billion-dollar exit experience without verifying their documents do not optimize for forced $10M-$20M sales.
- **WHEN:** Evaluating term sheets from local, international, or smaller funds pitched on local expertise rather than a track record of public-scale companies.
- **WHY:** Investors who have never experienced a billion-dollar outcome structure legal terms to protect their fund against dying on small deals, misaligning incentives toward premature $10M-$20M exits instead of building a massive company.
- **PROOF:** Y Combinator ("Understanding Investor Terms & Incentives || Rookie Mistakes", part 1) highlights international and local investors who have never seen a $1B deal and structure documents to protect their fund via $10M-$20M base-hit exits. ([source](https://www.youtube.com/watch?v=wnyI7ZM_Mrk))

### `BIZ-163` — venture_round_syndication (`PRIMARY`)
- **DON'T:** DO NOT treat a partial-commitment term sheet (such as $1M committed on a $3M round requiring you to raise $2M elsewhere) as a closed or guaranteed round.
- **WHEN:** Receiving a high-valuation term sheet where the lead investor commits only a fraction of the stated round size.
- **WHY:** Despite looking like a signed $3M financing at a flattering valuation, the funding is unclosed and leaves the founder stuck scrambling to syndicate the missing $2M before any deal can actually close.
- **PROOF:** Y Combinator ("Understanding Investor Terms & Incentives || Rookie Mistakes", part 1) flags the trap where an investor gives a $3M term sheet at a great valuation while only committing $1M and forcing founders to hunt for the remaining $2M. ([source](https://www.youtube.com/watch?v=wnyI7ZM_Mrk))

### `BIZ-165` — product_audience_focus (`PRIMARY`)
- **DON'T:** DO NOT keep building a broad horizontal product for a user base your founding team dislikes or lacks genuine affinity for after early growth appears.
- **WHEN:** Observing real users adopt an early platform whose demographics or use cases do not match who the founders actually care about serving.
- **WHY:** General excitement about a technology (like democratizing live video) cannot sustain product intuition when you do not love the actual users; refocusing on a user group a founder genuinely loves (like Emmett with gamers at Twitch) is required to unlock real product execution.
- **PROOF:** Michael Seibel (Y Combinator, "The Biggest Mistakes First-Time Founders Make", part 1) cites early Justin.tv struggling because the founders were not in love with the users adopting general live video until Emmett Shear refocused the company around gamers to create Twitch. ([source](https://www.youtube.com/watch?v=D56QeyyQMLI))

### `BIZ-168` — startup_exit_horizon (`PRIMARY`)
- **DON'T:** DO NOT plan your startup's timeline or personal commitment around outlier 6-month exits like Socialcam instead of an 8-to-12-year exit horizon.
- **WHEN:** Setting career expectations, personal runway, and staying power as an early-stage founder in year one.
- **WHY:** Anchor bias from rare rapid spin-outs like Socialcam creates a false get-rich-quick illusion; when founders hit multi-year pivots (like Twitch's 5 years to find direction) and an 8-to-12-year path to exit, unprepared founders get disillusioned and quit prematurely.
- **PROOF:** Dalton Caldwell and Michael Seibel ("How Startup Founders Actually Get Rich (Quick?)", part 1) cite a Wilson Sonsini lawyer's startup study showing 8 to 12 years to exit—matching Dalton's own 8-year exit and Twitch taking 5 years just to figure out what to build before later selling. ([source](https://www.youtube.com/watch?v=rtSDhpBWw7E))

### `BIZ-169` — equity_and_contractor_agreements (`PRIMARY`)
- **DON'T:** NEVER work for free as a contractor on a verbal promise of future cash or holding-company shares, even for friends of decades.
- **WHEN:** Helping build a new venture or joint holding structure where cash flow stalls before formal equity paperwork is executed.
- **WHY:** Without executed shares in the new legal entity, your unpaid labor builds the venture's value while the formal owners retain full legal power to push you out before any promised payout materializes.
- **PROOF:** HN veteran JeanMarcS in the Postmortem Samsamia thread, who worked unpaid for a decade-long friend on a verbal promise of holding-company shares and cash only to be kicked out at the end. ([source](https://news.ycombinator.com/item?id=17169080))

### `BIZ-172` — early_stage_idea_validation (`PRIMARY`)
- **DON'T:** DO NOT launch a venture around an idea that only works on paper without delivering measurable utility over what users already do.
- **WHEN:** Evaluating a consumer or e-commerce startup concept before raising venture funding or scaling fulfillment.
- **WHY:** Like Pets.com in 1999, an offering that creates neither monetary nor social value leaves target buyers no better off than ignoring it, starving the business of organic demand and unit economics.
- **PROOF:** HN veteran derefr in the Postmortem of Venture-Backed Startup, Sonar thread, contrasting utility-driven adoption with Pets.com failing in 1999 because nobody was better served using it than ignoring it. ([source](https://news.ycombinator.com/item?id=9420991))

### `BIZ-177` — web3_tokenomics_securities_compliance (`PRIMARY`)
- **DON'T:** NEVER assume a crypto project is safe from securities enforcement just because the base token itself avoids security classification.
- **WHEN:** Designing Web3 tokenomics and smart contracts where platform fees route through a primary staking contract or centralized custodians.
- **WHY:** Regulators can bypass the token itself and sanction the fee-linked staking smart contract as an unregistered securities vending machine or target centralized custodians like Coinbase, Binance, or Gemini, cutting off user access.
- **PROOF:** HN veteran yieldcrv in the Web3 startup postmortem thread, detailing how even an unproblematic token leaves a project exposed when regulators sanction its fee-linked staking contract or centralized custodians. ([source](https://news.ycombinator.com/item?id=36672447))

### `BIZ-178` — technical_hiring_process_design (`PRIMARY`)
- **DON'T:** DO NOT substitute preferred certifications or generic interviews for work-sample testing when hiring technical staff.
- **WHEN:** Building an engineering hiring pipeline for a growing technology company or developer-tools organization.
- **WHY:** Certifications assume standardized exam prep maps onto your unique organization and grant real operational insight, while skipping work-sample tests produces messy hiring loops that fail to measure actual on-the-job capability.
- **PROOF:** Starfighter co-founder Thomas Ptacek (elptacek) in the Ask HN: Starfighter postmortem thread, critiquing artificial certification filters and the lack of work-sample testing. ([source](https://news.ycombinator.com/item?id=37985450))

### `BIZ-180` — consumer_hardware_appliance_strategy (`PRIMARY`)
- **DON'T:** DO NOT ship a locked-down, crippled-PC consumer hardware appliance whose main differentiator is a shiny UI over restricted capability.
- **WHEN:** Designing a living-room hardware product (such as a set-top box) that competes against general-purpose laptops or HTPCs connected via HDMI.
- **WHY:** Walled-garden restrictions on codecs, apps, and sources frustrate real users; customers repeatedly choose an ugly, unconstrained PC that plays everything reliably over a polished appliance that limits utility.
- **PROOF:** HN veteran ChrisNorstrom in the Bye-bye Boxee postmortem thread, explaining why set-top boxes like Boxee, GoogleTV, and AppleTV fail against a standard HDMI-connected PC. ([source](https://news.ycombinator.com/item?id=5990342))

### `BIZ-181` — open_source_commercialization_hardware (`PRIMARY`)
- **DON'T:** NEVER fork an active open-source project, close the source, and shut down third-party addons unless you can fund ongoing maintenance alone.
- **WHEN:** Commercializing an open-source media or software stack onto dedicated consumer hardware with an OEM partner like D-Link.
- **WHY:** Closing the source severs upstream community fixes and kills the addon ecosystem; when your company or OEM partner inevitably fails to keep up with updates, users abandon your hardware for cheap open boards like Raspberry Pi running upstream code.
- **PROOF:** HN veteran buster in the Bye-bye Boxee postmortem thread, noting Boxee's management killed a strong product by forking XBMC, closing the source, shutting down addons, and failing to ship updates via D-Link. ([source](https://news.ycombinator.com/item?id=5990342))

### `BIZ-182` — consumer_hardware_firmware_maintenance (`PRIMARY`)
- **DON'T:** DO NOT halt firmware bug-fix releases on shipped always-on hardware while network-scan crashes and uptime lockups remain unresolved.
- **WHEN:** Supporting an installed base of networked consumer appliances (such as living-room media boxes) after pivoting or winding down development.
- **WHY:** Unpatched defects—such as SMB share scanning causing 30-second reboot loops, 24-hour connectivity lockups, and frozen shutdown menus—make shipped hardware unusable in daily life and permanently destroy customer trust.
- **PROOF:** HN veteran engtech in the Bye-bye Boxee postmortem thread, detailing 30-second reboot loops from Windows network share scanning, daily lockups, and shutdown freezes left unpatched after updates stopped. ([source](https://news.ycombinator.com/item?id=5990342))

### `BIZ-052` — banking_liquidity (`ENCYC`)
- **DON'T:** NEVER allow an investment bank and brokerage reliant on customer funding to accumulate concentrated subprime mortgage exposure.
- **WHEN:** Operating a large investment bank and brokerage firm exposed to systemic housing-credit deterioration (e.g., Bear Stearns in 2007–2008).
- **WHY:** When subprime mortgage exposure undermines confidence in balance-sheet solvency during a credit crisis, brokerage customers stage a rapid liquidity run—draining funding faster than distressed mortgage assets can be cleared and forcing a rescue merger that extinguishes independence.
- **PROOF:** Bear Stearns was hit in the 2007–2008 financial crisis due to its subprime mortgage exposure, triggering a liquidity run by its customers that forced a merger with JPMorgan Chase and ended the Bear Stearns name in 2010. ([source](https://en.wikipedia.org/wiki/Bear_Stearns))

### `BIZ-053` — bankruptcy_restructuring_and_emergence (`ENCYC`)
- **DON'T:** DO NOT exit Chapter 11 bankruptcy under a restructuring plan that leaves the underlying debt burden or store-level unit economics unsustainable.
- **WHEN:** A distressed retail chain emerges from an initial Chapter 11 restructuring without having cured its core operational viability and debt overhang.
- **WHY:** Incomplete balance-sheet and operational fixes leave the reorganized company unable to absorb ongoing losses, triggering a rapid second filing ('Chapter 22') within 12 months that ends in total liquidation rather than turnaround.
- **PROOF:** After filing Chapter 11 in October 2023 and shrinking toward 1,200 stores, Rite Aid emerged from bankruptcy in September 2024, only to file for bankruptcy again less than a year later in May 2025 and liquidate all remaining assets. ([source](https://en.wikipedia.org/wiki/Rite_Aid))

### `BIZ-054` — bankruptcy_restructuring_and_emergence (`ENCYC`)
- **DON'T:** DO NOT treat a Chapter 11 corporate-entity reorganization (converting Inc. to LLC under a new holding company) as sufficient when underlying operating and fuel pressures remain unresolved.
- **WHEN:** An airline exits Chapter 11 protection while material fuel (oil price), labor, and aircraft cost pressures persist and emergency financing is unsecured.
- **WHY:** Legal-entity restructuring does not cure negative operating cash flow; persistent cost pressures force a second Chapter 11 within five months and immediate flight cessation once lenders and federal officials decline further funding.
- **PROOF:** Spirit Airlines emerged from its initial Chapter 11 in March 2025 as an LLC subsidiary of Spirit Aviation Holdings, Inc., filed Chapter 11 a second time on August 29, 2025 amid continued operational pressures, and ceased all flight operations on May 2, 2026 after failing to secure new financing or federal aid. ([source](https://en.wikipedia.org/wiki/Spirit_Airlines))

### `BIZ-055` — business_model_disruption_and_fixed_costs (`ENCYC`)
- **DON'T:** DO NOT defend a 9,000-store brick-and-mortar retail footprint without adapting to lower-overhead mail-order, automated kiosk, and digital streaming substitutes.
- **WHEN:** A physical media-rental chain carrying heavy retail store and payroll overhead enters a macroeconomic downturn (Great Recession) while digital and automated rivals scale.
- **WHY:** High fixed store leases and labor cannot compete on cost or convenience with mail-order, automated kiosks, and on-demand streaming, causing rapid revenue collapse during a recession and forcing bankruptcy and store-network liquidation.
- **PROOF:** Peaking at 9,094 stores and 84,300 employees in 2004, Blockbuster suffered steep late-2000s revenue losses from the Great Recession and growing competition from Netflix mail-order/streaming and Redbox kiosks, filing for bankruptcy in 2010 and closing its last 300 company-owned stores by 2014. ([source](https://en.wikipedia.org/wiki/Blockbuster_%28retailer%29))

### `BIZ-057` — capital_allocation_scaling (`ENCYC`)
- **DON'T:** DO NOT commit $1B+ to fixed fulfillment infrastructure and simultaneous 10–26 city expansion purely to chase "first-mover advantage" before proving delivery unit economics.
- **WHEN:** Capital-intensive 30-minute grocery/logistics startups scaling during funding bubbles under investor pressure for geographic land-grab.
- **WHY:** Locking in massive fixed buildout contracts (e.g., $1B to Bechtel) and multi-city overhead immediately after launch burns capital faster than dense local order volume or profitable unit economics can materialize, leading to rapid bankruptcy.
- **PROOF:** After starting SF Bay Area orders in June 1999, Webvan expanded to 10 US areas while targeting 26 cities by 2001, placed a $1 billion order with Bechtel under investor pressure for rapid first-mover growth, and filed for bankruptcy in 2001 after three years. ([source](https://en.wikipedia.org/wiki/Webvan))

### `BIZ-058` — capital_intensive_unit_economics (`ENCYC`)
- **DON'T:** NEVER use massive federal loan guarantees ($535M) to scale a proprietary manufacturing architecture (cylindrical CIGS thin-film solar) that cannot match conventional incumbent unit economics (crystalline silicon).
- **WHEN:** A capital-intensive clean-tech hardware manufacturer scales debt-backed production into a commoditizing market where conventional incumbents can aggressively cut prices.
- **WHY:** Debt-financed factory overhead cannot survive aggressive price undercutting (including predatory pricing) by lower-cost conventional silicon producers, forcing insolvency long before slow post-bankruptcy antitrust litigation can recover a fraction of losses.
- **PROOF:** Co-signed for $535 million in federal loans in 2009, Solyndra could not compete with conventional crystalline silicon solar panel manufacturers and filed for bankruptcy on September 1, 2011, resulting in major taxpayer losses despite later recovering $52.5 million in predatory-pricing antitrust settlements. ([source](https://en.wikipedia.org/wiki/Solyndra))

### `BIZ-061` — corporate_governance_ipo_and_spac_bypass (`ENCYC`)
- **DON'T:** DO NOT file for a public IPO while carrying unresolved corporate governance defects, and DO NOT treat a subsequent SPAC merger as a substitute for fixing the underlying business before going public.
- **WHEN:** When a heavily venture-funded private company ($12.8B raised up to a $47B valuation) with unaddressed governance issues seeks public-market liquidity.
- **WHY:** Filing IPO registration documentation exposes internal corporate governance defects to institutional public-market investors, triggering an investor revolt that forces cancellation of the IPO and ouster of the CEO; bypassing that IPO gate two years later via a SPAC merger fails to cure the underlying fragility, ending in Chapter 11 bankruptcy, forced shrinkage via real estate sales and hundreds of lease cancellations/amendments, and reorganization equity transfer.
- **PROOF:** WeWork (Wikipedia): after raising $12.8 billion at valuations up to $47 billion, WeWork's September 2019 IPO filing revealed corporate governance issues that led investors to force IPO cancellation and CEO Adam Neumann's resignation; a 2021 SPAC merger preceded a November 6, 2023 Chapter 11 filing and 2024 reorganization (60% Cupar Grimmond, 20% SoftBank affiliates, 20% other investors) alongside selling all owned real estate and canceling or amending hundreds of leases. ([source](https://en.wikipedia.org/wiki/WeWork))

### `BIZ-069` — hardware_scaling (`ENCYC`)
- **DON'T:** NEVER rely on billion-dollar venture capital raises and federal loan commitments to absorb repeated automotive production deadline misses.
- **WHEN:** Scaling a capital-intensive luxury PHEV/EV automaker funded by private VC alongside government loan facilities (e.g., Fisker Automotive, 2007–2014).
- **WHY:** Repeatedly slipping production schedules triggers suspension of government loan disbursements before manufacturing reaches viable volume, stranding capital-heavy tooling and plant overhead, imposing losses on public lenders, and forcing distressed liquidation of IP, tooling, and factory assets.
- **PROOF:** Despite over $1 billion in private investment and a $529 million federal loan, Fisker Automotive repeatedly missed production deadlines; its federal loan was suspended in 2011 (generating a $139 million government loss), Karma production halted in November 2012 after ~2,450 builds and >2,000 sales, and its assets were sold to Wanxiang in 2014. ([source](https://en.wikipedia.org/wiki/Fisker_Automotive))

### `BIZ-072` — liquidity_and_balance_sheet_risk (`ENCYC`)
- **DON'T:** DO NOT concentrate an investment bank's balance sheet in less liquid assets (such as subprime mortgage exposure) that depend on sustained credit ratings and institutional client confidence.
- **WHEN:** A major global investment bank operating across trading, derivatives, and institutional client services enters a credit downturn (e.g., the 2008 subprime mortgage crisis).
- **WHY:** When credit rating agencies devalue illiquid holdings, equity prices collapse and institutional clients flee simultaneously, destroying funding liquidity and forcing immediate Chapter 11 bankruptcy and piecemeal asset sales to competitors (Barclays, Nomura).
- **PROOF:** Lehman Brothers filed the largest bankruptcy in U.S. history on September 15, 2008, largely due to its involvement in the subprime mortgage crisis and exposure to less liquid assets, immediately following asset devaluations by credit rating agencies, drastic stock price declines, and the exodus of most of its clients. ([source](https://en.wikipedia.org/wiki/Lehman_Brothers))

### `BIZ-073` — platform_competition (`ENCYC`)
- **DON'T:** NEVER assume category-leading hardware market share and peak equity valuation insulate a proprietary mobile platform from simultaneous rival ecosystem expansion.
- **WHEN:** Holding incumbent leadership in an emerging device market during rapid multi-competitor platform scaling (e.g., BlackBerry/RIM post-2010 against iPhone and Android).
- **WHY:** Failing to sustain competitive ecosystem presence as Apple and Google scale concurrently erodes flagship regional market share first (U.S. post-2010, then Indonesia) and collapses device/OS viability, forcing complete hardware exit and OS discontinuation.
- **PROOF:** BlackBerry led U.S. smartphones until the 2010 iPhone 4 announcement (worth more than Adidas, MTV, or Ben & Jerry's in 2010) and Indonesia in the early 2010s, yet withered against Apple and Google—forcing a 2016 mobile spinoff, 2018 final phone, 2022 BlackBerry 10 shutdown, and pivot to cybersecurity software. ([source](https://en.wikipedia.org/wiki/BlackBerry_Limited))

### `BIZ-076` — regulatory_deregulation_and_monopoly_moats (`ENCYC`)
- **DON'T:** NEVER assume near-monopoly route exclusivity and 'unofficial national carrier' status will remain viable once industry deregulation opens routes to new competition.
- **WHEN:** A dominant incumbent carrier built during a regulated monopoly era (Pan Am pre-mid-1970s) enters a deregulated market regime.
- **WHY:** Statutory deregulation removes route protection and invites rising competition that legacy cost structures and internal/external rigidities fail to absorb, culminating in dissolution.
- **PROOF:** After enjoying a mid-20th-century near-monopoly on international routes as the unofficial U.S. national carrier, Pan Am faced internal and external challenges alongside rising competition from U.S. airline deregulation starting in the mid-1970s, leading to its dissolution on December 4, 1991. ([source](https://en.wikipedia.org/wiki/Pan_Am))

### `BIZ-078` — technology_transition_and_legacy_liabilities (`ENCYC`)
- **DON'T:** NEVER sit on an internally invented disruptive technology in R&D while keeping commercial operations anchored to a legacy cash-cow product and heavy legacy liabilities until competitors force a late turnaround.
- **WHEN:** An incumbent market leader (e.g., photographic film) faces rising rival competition (Fujifilm) and an industry format shift while carrying large legacy liabilities.
- **WHY:** Delayed commercialization lets rivals erode core cash-cow margins, failed diversification burns capital, and a late aggressive pivot cannot generate enough margin to service legacy liabilities, forcing Chapter 11 restructuring to shed those liabilities.
- **PROOF:** Kodak invented integral color image sensors and the first self-contained digital camera prototype in the mid-1970s, yet struggled with the film-to-digital transition under Fujifilm competition; after failed chemical diversification and an aggressive 2000s pivot to digital photography and printing failed to improve finances, it filed Chapter 11 in January 2012 and only emerged in September 2013 after shedding large legacy liabilities and exiting businesses. ([source](https://en.wikipedia.org/wiki/Kodak))

### `BIZ-080` — unit_economics_and_pricing_moats (`ENCYC`)
- **DON'T:** NEVER rely on an ultra-low-cost, unbundled base-fare airline model without a cost buffer against legacy 'basic economy' price matching and input-cost inflation.
- **WHEN:** An ultra-low-cost carrier dependent on price-conscious leisure travelers faces legacy airlines launching basic-economy fares alongside rising labor, aircraft, and oil prices.
- **WHY:** Legacy basic-economy products erode the ULCC's price advantage while thin base-fare margins cannot absorb simultaneous spikes in labor, fleet, and fuel costs, exhausting cash and forcing shutdown when financing dries up.
- **PROOF:** Spirit Airlines' ultra-low-cost unbundled model left it sensitive to cost and demand shifts; as legacy carriers expanded basic economy offerings and labor, aircraft, operating, and oil costs rose, Spirit filed Chapter 11 twice (Nov 2024, Aug 2025) and ceased all flights on May 2, 2026. ([source](https://en.wikipedia.org/wiki/Spirit_Airlines))

## Tier B — Behavioral, Cognitive & Social Mechanics (31)

### `BIZ-090` — sunk_cost_governance (`PRIMARY`)
- **DON'T:** NEVER wait until after a product is built and launched to decide what success metrics justify continuing the company.
- **WHEN:** Pre-build ideation and scoping phases when founders still have low emotional and time investment in a specific architecture.
- **WHY:** Once significant engineering hours are sunk into a codebase, founder psychology shifts from objective testing to defending prior effort, distorting interpretation of weak adoption signals and delaying necessary pivots.
- **PROOF:** In their postmortem of a 13-14 month Y Combinator failure, Alan Wang and Albert emphasized that once heavy engineering time is poured into a product, founders feel pressured to make it work unless kill criteria were set beforehand. ([source](https://www.youtube.com/watch?v=M7CsbprY4JQ))

### `BIZ-091` — customer_discovery (`PRIMARY`)
- **DON'T:** DO NOT withhold direct competitive-comparison questions from an active customer out of fear they will discover a rival and churn.
- **WHEN:** Early post-launch B2B engagements where the startup has an active customer alongside established competitors.
- **WHY:** Avoiding uncomfortable differentiation questions hides whether the customer sees any unique value beyond price, trapping the team in a 6-month false-positive feedback loop instead of exposing a missing moat on day one.
- **PROOF:** Alan Wang's startup worked with one customer for 6 months while avoiding asking why they were chosen over a competitor out of churn paranoia, only to learn at month 6 that price alone drove the choice. ([source](https://www.youtube.com/watch?v=M7CsbprY4JQ))

### `BIZ-093` — cofounder_decision_velocity (`PRIMARY`)
- **DON'T:** NEVER stall co-founder group decisions chasing a perfectly optimal choice on low-leverage disagreements.
- **WHEN:** Co-founder debates over operational or product choices where execution speed matters more than marginal decision accuracy.
- **WHY:** Drawing out contested decisions breeds lingering interpersonal emotional friction between co-founders; the unresolved emotional toll and lost execution velocity kill the startup faster than a suboptimal choice would.
- **PROOF:** Alan Wang and Albert cited failing to "pick your battles" in their 14-month YC failure, noting that what kills a team is not whether a minor decision was right or wrong, but failing to move past the emotional fallout of disagreement. ([source](https://www.youtube.com/watch?v=M7CsbprY4JQ))

### `BIZ-094` — founder_problem_fit (`PRIMARY`)
- **DON'T:** DO NOT choose a startup problem solely for perceived market hype, speed of growth, or cool factor if you lack genuine commitment to it.
- **WHEN:** Company formation and initial problem-selection stage for first-time founders committing to a multi-year startup.
- **WHY:** Startups require 5+ years of sustained grinding through setbacks; without intrinsic care for the problem, founders suffer motivation collapse mid-journey and abandon the company before compounding traction takes hold.
- **PROOF:** Michael Seibel (Y Combinator) identified picking a problem founders do not deeply care about—expecting it to grow fast or seem cool—as a primary first-year mistake causing founders to lose motivation and fail. ([source](https://www.youtube.com/watch?v=D56QeyyQMLI))

### `BIZ-098` — solo_founder_resilience (`PRIMARY`)
- **DON'T:** DO NOT run a first-time venture-backed startup as a solo founder without a peer co-founder to absorb operational and emotional load.
- **WHEN:** First-time founders entering high-intensity accelerators or early company building without a co-founder.
- **WHY:** Underestimating extreme startup emotional stress leaves solo founders isolated, driving them to lean on investors or accelerator partners as pseudo-cofounders—degrading advisory boundaries while failing to share real execution load.
- **PROOF:** Michael Seibel (Y Combinator) cited lack of a co-founder as a major driver of YC startup failure, noting that solo first-time founders routinely try to adopt their YC group partner as a surrogate co-founder. ([source](https://www.youtube.com/watch?v=ZLLPW2Z2cCg))

### `BIZ-122` — startup_cofounder_formation (`PRIMARY`)
- **DON'T:** DO NOT launch a startup as a solo founder without at least one committed cofounder alongside you.
- **WHEN:** Founding a new startup venture and deciding whether to incorporate solo or recruit partners.
- **WHY:** Going solo signals a vote of no confidence—suggesting even friends who know you best refused to join—and leaves you without peers to sanity-check bad decisions or sustain morale during severe lows where mutual obligation keeps cofounders from quitting.
- **PROOF:** Paul Graham (Y Combinator) in "The 18 Mistakes That Kill Startups" observes that almost no successful startups had a single founder—even companies perceived as solo-founded like Oracle actually had cofounders. ([source](https://paulgraham.com/startupmistakes.html))

### `BIZ-124` — startup_market_selection (`PRIMARY`)
- **DON'T:** DO NOT deliberately pick a tiny, marginal market niche solely to avoid facing competitors.
- **WHEN:** Evaluating and narrowing down target markets or product scopes during early startup ideation.
- **WHY:** Any genuinely valuable product inevitably attracts competition; the only reliable way to avoid competitors is to build something unimportant, so optimizing against competition unconsciously traps you in marginal, low-upside problems.
- **PROOF:** Paul Graham in "The 18 Mistakes That Kill Startups" compares shrinking from big problems to an eight-year-old closing his eyes and holding up his glove to avoid being hit by a fly ball rather than trying to catch it. ([source](https://paulgraham.com/startupmistakes.html))

### `BIZ-132` — startup_founder_accountability (`PRIMARY`)
- **DON'T:** DO NOT go silent for months or ignore check-in messages and regular demo checkpoints when your startup is struggling.
- **WHEN:** Experiencing slow progress or setbacks after funding while operating under investor or accelerator check-in cadences.
- **WHY:** Withdrawal removes external forcing functions—such as weekly mini-Demo-Day accountability that compels deals and releases to avoid embarrassment—allowing demoralized teams to quietly stall and crawl off to die without intervention.
- **PROOF:** Paul Graham (Y Combinator) in "How Not to Die" reports across ~10 failed YC startups that not hearing from a startup for a couple of months—and founders failing to reply to check-in emails—was a 100% accurate predictor of startup death. ([source](https://paulgraham.com/die.html))

### `BIZ-134` — startup_founder_commitment (`PRIMARY`)
- **DON'T:** DO NOT hedge your startup with parallel life commitments—such as staying in grad school, moving home, or taking consulting work—while claiming you will keep building it.
- **WHEN:** Deciding whether to commit full-time to a startup versus keeping an academic, geographic, or consulting fallback active.
- **WHY:** Parallel commitments create a socially acceptable escape hatch ("we had a startup on the side that didn't go anywhere"), undermining the all-in resolve and fear of visible failure needed to survive inevitable existential crises.
- **PROOF:** Paul Graham in "How Not to Die" warns that any sentence ending with "but we're going to keep working on the startup" signals big trouble, contrasting part-time grad-school founders with Octopart dropping out and committing completely. ([source](https://paulgraham.com/die.html))

### `BIZ-135` — startup_corp_dev_ma (`PRIMARY`)
- **DON'T:** DO NOT take meetings with corporate development when your fast-growing startup is under a year old or in a mid-stage growth phase and you do not want to sell immediately.
- **WHEN:** Receiving inbound meeting requests from a larger company's Corporate Development ("corp dev") team while growing an early-stage startup.
- **WHY:** Corp dev exists strictly to acquire companies; engaging mid-stage when you lack mature valuation leverage consumes scarce executive attention in a grueling process that typically ends in a surprisingly low offer or wasted months.
- **PROOF:** Paul Graham in "Don't Talk to Corp Dev" states it is usually a mistake for promising startups under a year old to even speak with corp dev, noting exceptions only when doing terribly (about to die) or really well (commanding high prices). ([source](https://paulgraham.com/corpdev.html))

### `BIZ-136` — startup_ma_negotiation_psychology (`PRIMARY`)
- **DON'T:** DO NOT agree to corp dev meetings out of flattery, curiosity to "see their offer," or fear of offending a big company by declining.
- **WHEN:** Drafting a response to an inbound corp dev inquiry when you have no intention of selling the company right now.
- **WHY:** Corp dev never emails an instant buyout number; entering talks out of politeness or curiosity plants an imaginary windfall in your head that shatters operating flow and erodes morale while dragging you through a months-long distraction.
- **PROOF:** Paul Graham in "Don't Talk to Corp Dev" explains that declining with "Sorry, we're focusing on growing the company" earns Big Company founders' respect, whereas taking the meeting disrupts startup flow like asking a marathoner at mile 20 if they want to rest. ([source](https://paulgraham.com/corpdev.html))

### `BIZ-137` — ma_corp_dev_negotiation (`PRIMARY`)
- **DON'T:** DO NOT take even an initial exploratory meeting with corporate development if you are not ready to sell your company right now.
- **WHEN:** When an acquirer's corp dev team invites your startup for a casual introductory chat while you are still mid-game and not actively seeking an immediate exit.
- **WHY:** Corp dev is measured solely on how cheaply they buy you; taking the first meeting exposes you to demoralizing lowball offers, triggers mid-game fatigue like hearing a final whistle, and pulls you down a manipulative acquisition slope.
- **PROOF:** Paul Graham in 'Don't Talk to Corp Dev', comparing abstaining from the first M&A meeting to John D. Rockefeller avoiding alcoholism by never taking the first drink. ([source](https://paulgraham.com/corpdev.html))

### `BIZ-138` — ma_corp_dev_negotiation (`PRIMARY`)
- **DON'T:** DO NOT treat an agreed acquisition price with corporate development as a locked-in deal or rely on the acquirer's benevolent company reputation.
- **WHEN:** When negotiating an M&A exit with an acquirer's corporate development team after both sides appear to have agreed on a purchase price.
- **WHY:** Corp dev teams routinely return after a seemingly done deal claiming a superior vetoed the price and slashing the offer by more than half, magnified by large-company indecisiveness whose flakiness is indistinguishable from dishonesty.
- **PROOF:** Paul Graham in 'Don't Talk to Corp Dev', recounting nasty M&A tricks pulled by Google corp dev on a YC startup ('I don't think corp dev got the memo' on Don't be Evil) and noting post-agreement 50% price cuts happen all the time. ([source](https://paulgraham.com/corpdev.html))

### `BIZ-145` — venture_investor_filtering (`PRIMARY`)
- **DON'T:** DO NOT take meetings from cold emails sent by VC associates, even when your startup is actively in fundraising mode.
- **WHEN:** When an associate at a venture capital firm sends a cold email asking to meet and learn more about your company.
- **WHY:** Actual venture deals do not originate from VC associate cold outreach; taking those meetings drains scarce founder attention during a concentrated raise with practically zero probability of closing capital.
- **PROOF:** Paul Graham in 'Fundraising Survival Guide', stating flatly that founders should not meet off cold emails from VC associates even while fundraising because 'deals don't happen that way.' ([source](https://paulgraham.com/fr.html))

### `BIZ-147` — investor_commitment_verification (`PRIMARY`)
- **DON'T:** DO NOT treat encouraging investor language as a yes; NEVER count a commitment unless it is an unequivocal written offer with no contingencies.
- **WHEN:** When an investor uses warm, positive phrasing that sounds like an imminent commitment after a pitch or diligence meeting.
- **WHY:** Investors stall or silently stop replying to emails to preserve a free option on your round; combining their ambiguous phrasing with founder wishful thinking wastes weeks of runway unless you immediately test reality in writing.
- **PROOF:** Paul Graham in 'Fundraising Survival Guide', describing the YC protocol requiring founders to request written confirmation of any perceived commitment to flush out investor sketchiness or founder wishful thinking. ([source](https://paulgraham.com/fr.html))

### `BIZ-149` — fundraising_pipeline_execution (`PRIMARY`)
- **DON'T:** DO NOT let how much you want a specific investor influence your estimate of how likely they are to invest in you.
- **WHEN:** When assigning expected-value priorities to prospective investors in a parallel fundraising pipeline.
- **WHY:** Inflating probabilities for prestigious investors you admire breaks expected-value prioritization, causing you to over-allocate founder time to firms that are stalling while starving investors ready to close.
- **PROOF:** Paul Graham in 'Fundraising Survival Guide', warning that EV-weighted breadth-first search fails unless founders stay disciplined about probabilities and exclude their own desire from the estimate. ([source](https://paulgraham.com/fr.html))

### `BIZ-150` — investor_diligence_tracking (`PRIMARY`)
- **DON'T:** DO NOT leave an investor meeting without asking what exact steps remain before wiring money, or judge standing by words instead of actions.
- **WHEN:** When concluding any meeting with a prospective investor during active fundraising and assessing how close you are to a check.
- **WHY:** Investors habitually project more enthusiasm than they feel; failing to pin down partner meetings, open issues, and timelines leaves you blind to stalling, whereas genuinely interested investors willingly walk through their internal approval track.
- **PROOF:** Paul Graham in 'Fundraising Survival Guide', advising inexperienced founders to confess they are fundraising noobs and explicitly ask how the investor's internal process works and where they stand on it. ([source](https://paulgraham.com/fr.html))

### `BIZ-156` — trademark_dispute_insolvency_leverage (`PRIMARY`)
- **DON'T:** DO NOT surrender an exact-match domain or settle a trademark threat for free when you can offer to sell the domain and LLC or dissolve as planned.
- **WHEN:** Receiving a hostile trademark lawsuit threat while operating an exact-match domain and already planning to wind down within two months.
- **WHY:** Capitulating for free forfeits your only salvageable assets to offset losses, whereas offering to sell the domain and LLC—or taking two months for paperwork and shutting down if sued—forces an unreasonable claimant to waste legal fees suing a dissolved entity while alienating the domain owner.
- **PROOF:** HN practitioner trevelyan in "Ask HN: My Startup is Going to Die Because I Messed Up" recommends offering to sell the domain and LLC to cut losses, buying two months for paperwork, and shutting down if sued so the claimant wastes legal fees on a defunct company and alienates the exact-match domain holder. ([source](https://news.ycombinator.com/item?id=2622238))

### `BIZ-157` — trademark_dispute_founder_negotiation (`PRIMARY`)
- **DON'T:** DO NOT fold passively to a trademark claim via remote messages when you lack cash to rebrand without flying out to pitch an equity-and-link accommodation.
- **WHEN:** Confronting a late-stage trademark infringement complaint from another business owner when your startup has no cash left to rebrand.
- **WHY:** Handling an existential trademark conflict remotely leaves the claimant no reason to cooperate; showing up in person with company materials to explain the cash constraint and offer ~5% equity plus a homepage link for a covenant not to sue turns a fatal legal threat into a structured deal.
- **PROOF:** HN practitioner turbojerry in "Ask HN: My Startup is Going to Die Because I Messed Up" advises researching the owner, flying to their offices with company materials, taking them to lunch or dinner, and offering ~5% equity plus a homepage link for an agreement not to sue. ([source](https://news.ycombinator.com/item?id=2622238))

### `BIZ-158` — founder_settlement_negotiation_batna (`PRIMARY`)
- **DON'T:** NEVER negotiate an equity-for-trademark-release settlement without preparing a counteroffer pairing lower equity with capital investment, a hard walk-away point, and an employment fallback.
- **WHEN:** Negotiating in person with a rival business owner in the same industry who counters your initial trademark-accommodation equity offer.
- **WHY:** Entering settlement talks after admitting you cannot afford a rebrand without a capital-investment counteroffer, a walk-away threshold, or an employee pitch leaves you with zero leverage and forces either a predatory deal or immediate shutdown.
- **PROOF:** HN practitioner turbojerry in "Ask HN: My Startup is Going to Die Because I Messed Up" specifies countering the owner's counteroffer with less equity plus a capital investment, being prepared to walk away if no deal works, and pitching yourself as an employee if both companies share the same line of business. ([source](https://news.ycombinator.com/item?id=2622238))

### `BIZ-161` — startup_legal_negotiation (`PRIMARY`)
- **DON'T:** DO NOT negotiate custom fundraising paperwork solo against repeat-player investors without standard startup documents and an experienced startup lawyer.
- **WHEN:** First-time founders reviewing or negotiating a financing term sheet and closing documents with professional investors.
- **WHY:** Professional investors negotiate deals daily across many companies while first-time founders do it rarely, so asymmetric experience lets unfavorable jargon-laden clauses slip in unless standardized documents and startup-savvy counsel enforce market norms.
- **PROOF:** Dalton Caldwell and Michael Seibel (Y Combinator, "Understanding Investor Terms & Incentives || Rookie Mistakes", part 1) warn that first-time founders lose negotiating against investors who run the process daily unless protected by standard paperwork and startup-specialized counsel. ([source](https://www.youtube.com/watch?v=wnyI7ZM_Mrk))

### `BIZ-164` — startup_problem_selection (`PRIMARY`)
- **DON'T:** DO NOT start a company around a problem you picked purely because it seemed cool or fast-growing if you are unwilling to spend 5+ years solving it.
- **WHEN:** Choosing an initial startup idea during company formation or the first year of operation.
- **WHY:** Startups require sustained multi-year effort (5+ years), so without a deep connection to the problem, founders burn through initial excitement, lose motivation to keep grinding, and let the company fail.
- **PROOF:** Michael Seibel (Y Combinator, "The Biggest Mistakes First-Time Founders Make", part 1) notes that many startups fail simply because founders lose motivation when working on problems they had no deep personal connection to. ([source](https://www.youtube.com/watch?v=D56QeyyQMLI))

### `BIZ-166` — cofounder_team_formation (`PRIMARY`)
- **DON'T:** NEVER co-found a startup with someone you just met who has zero pre-existing context as a friend, coworker, or school project partner.
- **WHEN:** Recruiting or committing equity to a co-founder prior to incorporation or early product development.
- **WHY:** Startups are punishingly difficult, and without prior shared context from friendship, work, or school projects, you have no evidence of whether the partnership can survive hard times and high-stress conflict without breaking apart.
- **PROOF:** Michael Seibel (Y Combinator, "The Biggest Mistakes First-Time Founders Make", part 1) warns against choosing co-founders "off the street yesterday" without prior shared history to gauge resilience under stress. ([source](https://www.youtube.com/watch?v=D56QeyyQMLI))

### `BIZ-167` — cofounder_operating_alignment (`PRIMARY`)
- **DON'T:** DO NOT leave co-founder alignment on effort parity, shared goals, and explicit ownership of engineering, product, and customer outreach unspoken.
- **WHEN:** Managing day-to-day co-founder dynamics during the first year and whenever workload, direction, or role ambiguity emerges.
- **WHY:** Avoiding structured, transparent conversations about who works how hard, what goal the company targets, and who owns engineering, product, and customer talks causes resentment to compound silently until delayed confrontation erupts into a company-harming fight.
- **PROOF:** Michael Seibel (Y Combinator, "The Biggest Mistakes First-Time Founders Make", part 1) identifies unspoken disagreements over work ethic, goals, and functional roles as the trigger that turns quiet resentment into destructive co-founder fights. ([source](https://www.youtube.com/watch?v=D56QeyyQMLI))

### `BIZ-170` — startup_hiring_personal_network (`PRIMARY`)
- **DON'T:** DO NOT hire a pre-existing best friend into an operational startup role expecting standard employee accountability.
- **WHEN:** Recruiting for a dedicated role at an early-stage company (around 2.5 years in) where execution discipline is critical.
- **WHY:** Pre-existing friendship creates an implicit belief that normal workplace rules do not apply, leading the friend to cherry-pick interesting tasks, flake, or complain while stunting growth and forcing founders into exhausting micromanagement.
- **PROOF:** HN veteran testcase_delta in the Postmortem Samsamia thread, who brought a best friend into a 2.5-year-old startup and lost a year of growth before concluding it is far better to make friends through work. ([source](https://news.ycombinator.com/item?id=17169080))

### `BIZ-171` — cofounder_vetting_stress_testing (`PRIMARY`)
- **DON'T:** NEVER launch a high-pressure startup with a close friend unless you have already survived a severe mutual crisis together.
- **WHEN:** Selecting a co-founder or core partner from your personal circle before committing to multi-year startup stress.
- **WHY:** Normal social friendship conceals how someone reacts under acute financial or operational strain; startup pressure exposes their true crisis character for the first time, causing partners to bolt when things get ugly.
- **PROOF:** HN veteran plinkplonk in the Postmortem Samsamia thread, warning that startup pressure reveals true character even in best friends unless they have already proven they stay when going through hell. ([source](https://news.ycombinator.com/item?id=17169080))

### `BIZ-173` — founder_strategy_case_study_analysis (`PRIMARY`)
- **DON'T:** DO NOT model your startup playbook on survivor-biased origin stories that spotlight one winning deal while hiding 100 near-death mistakes.
- **WHEN:** Studying famous tech company histories (such as Google or Facebook) to make early-stage strategic decisions.
- **WHY:** Survivor-biased narratives omit the roughly 100 critical failures that nearly killed those companies, giving founders false confidence and leaving them blind to avoidable traps that burn scarce time and runway.
- **PROOF:** HN veteran allendoerfer in the Postmortem of Venture-Backed Startup, Sonar thread, noting that Google and Facebook origin stories hide the 100 near-death cases where knowing what not to do saves fatal mistakes. ([source](https://news.ycombinator.com/item?id=9420991))

### `BIZ-174` — b2b_founder_market_fit (`PRIMARY`)
- **DON'T:** NEVER co-found or commit to building a B2B startup in a domain you have zero genuine interest in.
- **WHEN:** Choosing a B2B vertical (such as enterprise data integration) or evaluating whether to co-found a niche software company.
- **WHY:** B2B products demand relentless persistence through dry customer integration and domain minutiae; founders who lack genuine passion for the field cannot sustain the grind and consistently fail by every metric.
- **PROOF:** HN veteran siva7 in the Web3 startup postmortem thread, observing that successful B2B data-integration founders are deeply passionate about their field while disinterested founders fail by every metric. ([source](https://news.ycombinator.com/item?id=36672447))

### `BIZ-175` — engineering_leadership_product_ethics (`PRIMARY`)
- **DON'T:** DO NOT take a senior engineering or tech-lead role on a product where acting in the user's best interest means telling them to uninstall.
- **WHEN:** Considering or staying in a product-heavy engineering role that requires modeling user personas to improve retention and growth.
- **WHY:** Good tech leads must think from the customer's perspective to ship useful features; if your honest persona check says users should quit the app, you either waste time on a doomed business or suffer burnout pushing harmful retention.
- **PROOF:** HN veteran nine_k in the Web3 startup postmortem thread, explaining why a tech lead cannot build retention features when the honest answer to a user's best interest is to discontinue and uninstall. ([source](https://news.ycombinator.com/item?id=36672447))

### `BIZ-176` — regulatory_compliance_incentive_bias (`PRIMARY`)
- **DON'T:** NEVER bet a startup's survival on outsmarting laws with creative terminology while your salary depends on ignoring the legal risk.
- **WHEN:** Operating or joining a startup in a legally gray domain where business viability hinges on avoiding regulatory classification.
- **WHY:** Financial dependence blinds teams into believing clever phrasing or technicalities will shield them from enforcement, causing founders to ignore obvious legal defects until regulators shut down or sanction the business.
- **PROOF:** HN veteran tredre3 in the Web3 startup postmortem thread, warning against teams betting on creative terms to skirt laws when their salaries depend on not understanding the risk. ([source](https://news.ycombinator.com/item?id=36672447))

### `BIZ-179` — candidate_due_diligence_interviews (`PRIMARY`)
- **DON'T:** NEVER accept an engineering offer if interviewers cannot name the hiring manager, the exact position, or the first 5 things you will work on.
- **WHEN:** Evaluating a prospective employer during technical interviews to gauge internal operational clarity before joining.
- **WHY:** Interviewers who do not know the hiring manager, role name, or immediate 5 deliverables expose a chaotic, uncoordinated organization with no coherent onboarding or execution plan for your seat.
- **PROOF:** Starfighter co-founder Thomas Ptacek (elptacek) in the Ask HN: Starfighter postmortem thread, recounting interview loops where nobody could answer "What are the first 5 things you'll have me work on?" or name the hiring manager. ([source](https://news.ycombinator.com/item?id=37985450))
