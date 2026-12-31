# Business & Chapter 11 Bankruptcies (`121` constraints)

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

## Tier A — Empirical Failure Modes & Postmortems (36)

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

## Tier B — Behavioral, Cognitive & Social Mechanics (5)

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
