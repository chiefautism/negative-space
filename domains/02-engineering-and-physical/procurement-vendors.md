# Procurement & Vendor Management (`103` walls · `4` code-provable [3.9%] · `99` informal-only · `28` Diamond S3)

> Boeing 787 outsourcing hollowing, vendor lock-in, lowballing & counterfeits  
> Pillar: [Engineering, Hardware & Physical World](README.md) · [Epistemic Audit](../../EPISTEMIC_AUDIT.md) · [Root](../../README.md)

## Tier S — Hard Laws, Proofs, Filings, Recalls, Exploits & Precedents (66)

### `PROC-005` — procurement_auction_design (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:python_math_sim`)
- **DON'T:** Do not use a minimum bid-count cancellation requirement (canceling unless two or more bids are received) instead of a reserve price in procurement auctions when supplier entry costs are high or signals are informative.
- **WHEN:** Structuring government or enterprise first-price procurement auctions with endogenous bidder entry under high bid-preparation costs or informative cost signals.
- **WHY:** Requiring at least two bids or else canceling the contract reduces expected returns to entering bidders, causing zero-entry auction failures and raising procurement costs, whereas reserve prices sustain positive entry across broader conditions.
- **PROOF:** arXiv:2503.03996v3 ("Managing Procurement Auction Failure: Bid Requirements or Reserve Prices") shows in a first-price procurement model with endogenous entry that bid requirements trigger zero-entry failure more often and yield higher procurement costs than reserve prices, especially under high entry costs or sufficiently informative signals. ([source](http://arxiv.org/abs/2503.03996v3))

### `PROC-125` — cost_plus_adverse_selection (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:python_math_sim`)
- **DON'T:** DO NOT run an open lowest-fee competitive auction to award a cost-plus contract when contractor competence drives total project cost
- **WHEN:** High-uncertainty projects where a buyer abandons fixed-price contracting for cost-plus reimbursement (cost + fee pi) but tries to preserve competitive tendering over the fee margin
- **WHY:** Reputable, cost-efficient contractors command strong outside opportunities and refuse razor-thin management fees, whereas low-ability, inefficient firms with weak outside options bid the lowest fees—producing reverse adverse selection that awards the riskiest project to the worst contractor.
- **PROOF:** Tadelis (2012, International Journal of Industrial Organization 30:297-302, Section 3): proves formally that competitive bidding over the 'plus' management fee selects the highest-cost, least reputable supplier, explaining why construction standards ban auctions on cost-plus work and rely on negotiated awards with vetted contractors. ([source](https://faculty.haas.berkeley.edu/stadelis/Pub_Proc_Des.pdf))

### `PROC-128` — design_completeness_tradeoff (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:python_math_sim`)
- **DON'T:** NEVER try to eliminate change orders on highly complex builds by mandating exhaustive 100% upfront blueprint completeness before vendor engagement
- **WHEN:** High-complexity custom engineering or IT projects where upfront design cost scales multiplicatively with technical complexity and post-award contingencies remain likely
- **WHY:** Because complexity and design completeness are complements in engineering cost, marginal pre-bid design costs explode while unforeseen field changes still force renegotiation anyway, burning engineering capital for near-zero reduction in ex-post adaptation friction.
- **PROOF:** Tadelis (2012, International Journal of Industrial Organization 30:297-302, Proposition 1, p. 299): proves mathematically that higher project complexity reduces the marginal 'bang-for-your-buck' of upfront specification completeness, making partial design paired with negotiated cost-plus adaptation strictly superior. ([source](https://faculty.haas.berkeley.edu/stadelis/Pub_Proc_Des.pdf))

### `PROC-047` — statutory_contract_execution_formalities (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT rely on informal or unfiled supply and freight agreements with War, Navy, or Interior bureaus governed by R.S. § 3744 written-filing mandates.
- **WHEN:** Supply or cargo transport engagements with the U.S. Departments of War, Navy, or Interior subject to R.S. § 3744 (Act of June 2, 1862) statutory contract rules.
- **WHY:** R.S. § 3744 strictly requires contracts to be reduced to writing, signed by the parties at the end, and filed in the Returns Office within 30 days; failure to execute and file invites contract-invalidity defenses—historically defeating claims against the government and invoked even by defaulting carriers to deny contract formation.
- **PROOF:** United States v. New York & P. R. S. S. Co. (S.D.N.Y. 1912): after failing to haul two Navy coal cargoes from Chesapeake Bay to San Francisco, the carrier defended against breach claims by citing noncompliance with R.S. § 3744's end-signature and 30-day Returns Office filing mandate. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `PROC-055` — purchase_order_integration (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER treat a buyer purchase order as a fully integrated contract that blocks shrinkwrap or form license terms shipped later with software or goods.
- **WHEN:** Issuing a purchase order to a vendor or authorized dealer without an explicit integration clause and an express written rejection of post-PO shrinkwrap, diskette, or shipped form terms.
- **WHY:** When a buyer's purchase order is not an integrated final agreement, courts incorporate the vendor's standard form license and remedy-limitation clauses delivered with the media or goods into the binding contract, stripping the buyer of unstated warranty and damages remedies.
- **PROOF:** M.A. Mortenson Co. v. Timberline Software Corp., 970 P.2d 803, 93 Wash. App. 819 (Wash. Ct. App. 1999): the Washington Court of Appeals affirmed summary judgment for the vendor, holding that Mortenson's purchase order was not an integrated contract and that the form license agreement shipped with the software diskettes—including its limitation-of-remedies clause—became an enforceable part of the contract. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `PROC-057` — implied_warranty_economic_loss (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER rely on statutory products-liability seller immunity to defeat a buyer's UCC implied warranty of merchantability claim when only economic loss is claimed.
- **WHEN:** Supplying or installing third-party manufactured parts for commercial buyers where a defect causes repair, replacement, or downtime costs without personal injury or collateral property damage.
- **WHY:** Statutory products-liability immunities for non-manufacturing sellers or installers are scoped to tort claims involving personal injury or property damage; when the buyer sues strictly for economic loss (the cost of the defective part and labor), the claim stays in contract under the UCC and bypasses statutory tort immunity.
- **PROOF:** Des Moines Flying Service, Inc. v. Aerial Services Inc., Iowa Supreme Court (Cady, C.J.): after DMFS billed $69,655.58 including $19,323.63 each for two replacement Piper Cheyenne II windshields plus $6,300 labor, the Iowa Supreme Court reversed the lower courts and held that statutory products-liability immunity applies only to personal injury or property damage claims, not pure economic-loss claims under UCC implied warranty of merchantability. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `PROC-060` — cover_damages_resale_offset (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER assume a breaching seller can credit a buyer-trader's resale profits from late goods against UCC 2-712 cover damages after drawing on the buyer's letter of credit.
- **WHEN:** Calculating UCC 2-712(2) cover damages after a seller breaches delivery deadlines, the buyer covers elsewhere, and the seller nonetheless presents and collects on the buyer's letter of credit.
- **WHY:** Under UCC 2-712(2), "expenses saved in consequence of the seller's breach" are strictly limited to costs that would have arisen had there been no breach; when a seller's draw on a letter of credit compels the buyer to retain and resell late nonconforming goods to a fourth party, any resulting resale profit is not an expense saved and does not offset cover damages.
- **PROOF:** Fertico Belgium S.A. v. Phosphate Chemicals Export Ass'n (N.Y. Ct. App., Bellacosa, J.): Phoschem missed Nov 20 and Nov 30, 1978 fertilizer delivery deadlines for 35,000 tons, forcing Fertico to cover from Unifert for Altawreed; Phoschem presented and collected on Fertico's letter of credit anyway, and the NY Court of Appeals held Phoschem received zero credit under UCC 2-712(2) from Fertico's resale profit to Janssens. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `PROC-068` — implied_warranty_tort_apportionment (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER assume a Texas UCC Article 2 breach of implied warranty claim for injury or death is exempt from Chapter 33 fault apportionment.
- **WHEN:** When litigating or allocating vendor liability under Texas UCC Article 2 breach of implied warranty for death or personal injury (Tex. Civ. Prac. & Rem. Code § 33.002(a)(1)).
- **WHY:** The Texas Supreme Court rejected the view that UCC Article 2 creates a self-contained remedial framework for transacting parties and held that seeking death or personal injury damages on an implied warranty claim is a tort action subject to Chapter 33 proportionate responsibility apportionment.
- **PROOF:** JCW Electronics, Inc. v. Garza, No. 05-1042 (Tex. Sup. Ct., argued Oct. 18, 2007), reversing 176 S.W.3d 618, 633 and distinguishing Garcia v. Tex. Instruments, Inc., 610 S.W.2d 456, 461 (Tex. 1980). ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `PROC-094` — consignment_ucc_perfection (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER ship inventory on consignment to a B2B retailer without filing UCC-1 financing statements and notifying the buyer's senior secured lenders pre-delivery
- **WHEN:** When supplying physical goods on consignment to a leveraged retail or wholesale buyer with an existing asset-based credit facility
- **WHY:** Under UCC Article 9, unperfected consignment inventory is legally subordinated to the buyer's existing secured lenders' floating inventory liens unless consigned goods exceed roughly 20% of the merchant's total stock, allowing banks in Chapter 11 to seize your unsold inventory and force disgorgement of post-petition sales proceeds.
- **PROOF:** In TSA Stores, Inc. v. Sport Dimension Inc. (Sports Authority 2016 Chapter 11), ~160 consignment vendors had ~$85M in consigned inventory; because consigned goods were only ~14% of total inventory (below the ~20% UCC exception), Judge Mary F. Walrath ruled Bank of America's floating inventory liens took priority and ordered vendors to disgorge post-petition sales proceeds. ([source](https://www.rimonlaw.com/sports-authority-and-consignments-lessons-for-lenders-and-vendors/))

### `PROC-097` — reclamation_lien_subordination (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT rely on UCC reclamation rights as downside credit protection when shipping peak-season inventory to a distressed retail chain
- **WHEN:** When extending trade credit on physical goods shipped within 45 days of a leveraged buyer's potential insolvency
- **WHY:** UCC § 546(c) reclamation is legally subordinate to the buyer's pre-existing bank floating liens on inventory, yielding zero recovery unless goods strictly qualify as physical goods received inside the narrow 20-day Bankruptcy Code § 503(b)(9) administrative priority window.
- **PROOF:** In the 2017–2018 Toys "R" Us Chapter 11 liquidation, major suppliers (Mattel, Hasbro, Lego, Jakks Pacific) lost hundreds of millions on pre-petition deliveries as secured/DIP floating inventory liens wiped out UCC reclamation, forcing a $200M court-approved pool solely for 20-day § 503(b)(9) administrative claims. ([source](https://www.kirkland.com/news/in-the-news/2018/07/toys-r-us-inks-200m-creditor-deal-to-ease-winddown))

### `PROC-105` — gsa_price_reductions_clause (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER grant an ad-hoc discount, promotional concession, or lower pricing tier to a commercial "Basis of Award" customer while holding an active GSA Multiple Award Schedule (MAS) contract without triggering matching federal price cuts.
- **WHEN:** When a dual-use SaaS or hardware vendor sells on both a GSA Schedule and commercial enterprise channels where sales reps discount commercial deals to close quarters.
- **WHY:** The GSA Price Reductions Clause ties federal pricing to a commercial "Basis of Award" ratio; any unapproved commercial price drop automatically obligates retroactive discounts across federal sales, turning unadjusted government invoices into False Claims Act violations with treble damages.
- **PROOF:** CA, Inc. paid $45 million and Corning Incorporated paid $5.65 million in DOJ False Claims Act settlements resolving allegations that they failed to disclose commercial discounts and pass mandatory Price Reductions Clause cuts to GSA buyers. ([source](https://whistleblowerjustice.net/ca-inc/))

### `PROC-107` — far_9_5_oci_production_ban (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER accept a government systems-engineering (SETA), requirements-drafting, or architecture-specification advisory contract if your business model requires bidding on the downstream production Program of Record.
- **WHEN:** When a defense tech vendor takes early-stage engineering or technical-direction consulting work to build relationships with a Program Executive Office before the production RFP drops.
- **WHY:** Under FAR 9.505-2 ("biased ground rules") and 9.505-3/4, shaping specifications, statements of work, or evaluation criteria creates an unmitigable Organizational Conflict of Interest that legally disqualifies the firm from bidding on the follow-on production contract.
- **PROOF:** Under FAR Subpart 9.505-2, GAO bid-protest and agency OCI rulings routinely disqualify development or SETA contractors that helped write SOWs or design criteria from supplying the resulting production system unless narrow government-control exceptions apply. ([source](https://www.governmentcontractslaw.com/2021/09/the-gao-sustains-protest-based-on-awardees-organizational-conflicts-of-interest-an-important-lesson-for-all-contractors/))

### `PROC-114` — capacity_allocation_contracts (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER cancel long-lead semiconductor foundry allocations during a temporary demand downturn without binding take-or-pay re-entry rights.
- **WHEN:** Negotiating or revising foundry and Tier-1 electronics purchase orders during an acute macro demand dip
- **WHY:** Foundries reallocate vacated wafer starts to higher-margin consumer electronics customers; because automotive-grade fab lines require multi-quarter cycle times and qualification, cancelling an allocation forfeits queue priority for 18 to 24 months even after demand snaps back.
- **PROOF:** 2020–2021 Global Automotive Semiconductor Shortage (AlixPartners, Sept 23, 2021): automakers cut 2020 chip orders, consumer electronics absorbed TSMC/foundry capacity, and auto OEMs lost an estimated 7.7 million vehicles and $210 billion in 2021 revenues. ([source](https://www.alixpartners.com/newsroom/press-release-shortages-related-to-semiconductors-to-cost-the-auto-industry-210-billion-in-revenues-this-year-says-new-alixpartners-forecast/))

### `PROC-126` — unbalanced_bidding_adaptation_costs (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER assume post-award quantity reductions or scope deductions save money proportionally in unit-price low-bid construction contracts
- **WHEN:** Unit-price public works or civil engineering tenders where bidders inspect incomplete plans prior to award and engineers later issue quantity adjustments or scope deductions
- **WHY:** Contractors strategically hunt blueprint flaws to bid low and extract margins via unbalanced unit prices and change orders, and cutting scope triggers crew disruption and opportunistic haggling over 4x costlier per dollar than additions—all of which bidders price back into their base bids.
- **PROOF:** Bajari, Houghton, & Tadelis (2006 / AER 2014), structural study of 414 Caltrans highway contracts ($2.2B total, 1,938 bids, 1999-2000): every $1 of downward compensation adjustment (|A-|) generates $12.07 in adaptation cost and $1 of deduction (|D|) generates $8.71—vs. $2.66 per $1 of upward adjustment (A+)—totaling $189M (median 14.6%-18.1% of project estimate, >100% of winning profit). ([source](https://www.tse-fr.eu/sites/default/files/medias/doc/conf/ea/bajari.pdf))

### `PROC-130` — epc_lump_sum_contracting (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT assume parent-company EPC guarantors retain termination or project-abandonment offsets once the EPC contractor enters Chapter 11 reorganization
- **WHEN:** When structuring or auditing parent-company completion guarantees for an EPC subsidiary with concentrated mega-project exposure
- **WHY:** Standard parent-guaranty "hell-or-high-water" waivers strip the guarantor of defenses tied to contract rejection in bankruptcy or owner project cancellation, accelerating billions in cash settlement obligations onto the solvent parent even when construction permanently stops.
- **PROOF:** Toshiba Corp. Nov. 19, 2017 News Release & SEC Settlement Ex. 99.2 (2017): after Westinghouse's March 2017 Ch. 11 filing and V.C. Summer abandonment, Toshiba's parent guaranty obligations became immediately due and irrevocable—forcing $3.68B in installment payouts to Vogtle owners (Oct. 2017-Jan. 2021) and $2.168B to V.C. Summer owners regardless of whether the plant was suspended or abandoned, forcing Toshiba to exit overseas nuclear construction. ([source](https://www.global.toshiba/ww/news/corporate/2017/11/pr1901.html))

### `PROC-132` — epc_lump_sum_contracting (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT treat record EPC backlog as liquidity safety when fixed-price projects require heavy cash-collateralized letters of credit and immediate GAAP full-loss accruals
- **WHEN:** When an EPC contractor reports growing backlog alongside rising restricted cash for LCs, unapproved change orders, or cumulative catch-up write-downs
- **WHY:** Securing new backlog consumes cash collateral for performance letters of credit and upfront procurement while even approved change orders temporarily lower job percentage-of-completion and defer revenue, starving free cash flow at the exact moment loss contracts demand cash funding.
- **PROOF:** McDermott International 2019 Form 10-K (Item 1, Item 7, Note 7): despite $18.6B near-record backlog at Dec. 31, 2019, Cameron and Freeport LNG cash burn combined with $393M restricted cash collateralizing LC facilities triggered a Sept. 2019 liquidity crisis—compounded because ASC 606 requires immediate full recognition of projected contract losses and cumulative catch-up revenue reversals if unapproved change orders or liquidated-damages exclusions fail. ([source](https://www.sec.gov/Archives/edgar/data/708819/000156459020007841/mdr-10k_20191231.htm))

### `PROC-133` — epc_m_and_a_due_diligence (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER treat completed cost-reimbursable EPC contracts in M&A diligence as free of catastrophic post-completion arbitration exposure
- **WHEN:** When auditing contingent liabilities of an EPC contractor whose historical portfolio relies on cost-reimbursable megaprojects
- **WHY:** Owners on cost-reimbursable megaprojects frequently pursue multi-billion-dollar post-completion ICC arbitrations alleging mismanagement, imprudent costs, and consequential delay damages, leaving unreserved off-balance-sheet claim exposure that survives project closeout for years.
- **PROOF:** McDermott International 2019 Form 10-K (Note 23): Refineria de Cartagena S.A. commenced ICC arbitration on March 8, 2016 against CB&I over a completed cost-reimbursable Colombian refinery project, claiming total damages exceeding $4.5 billion for cost overruns, delays, and consequential damages (vs. McDermott's $250M counterclaim), despite minimal reserves on CB&I/McDermott's balance sheet. ([source](https://www.sec.gov/Archives/edgar/data/708819/000156459020007841/mdr-10k_20191231.htm))

### `PROC-136` — bom_part_number_discipline (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER list abbreviated generic IC part numbers in a factory BOM without exact manufacturer suffixes for logic family, package, RoHS plating, and reel pack quantity.
- **WHEN:** When a schematic uses shorthand device names (such as "7404" or an un-suffixed regulator) that pass lab review and enter CM procurement quoting.
- **WHY:** Omitting a single suffix character silently orders incompatible silicon input thresholds (CMOS vs. TTL), leaded solder that fails EU RoHS customs compliance, or 1,000-piece vs. 3,000-piece reels that force 2,000-unit MOQ overbuys or triple reel shipping volume.
- **PROOF:** Bunnie Huang (2013) documented a VHC-for-VHCT substitution on a 74VHCT04AMTC shifting TTL to CMOS thresholds with asymmetric signal response, and showed omitting "/NOPB" or "X" on LM3670MFX-3.3/NOPB orders leaded parts or changes 3,000 vs. 1,000-piece reels. ([source](https://www.bunniestudios.com/blog/the-factory-floor-part-1-of-4the-quotation-or-how-to-make-a-bom/))

### `PROC-141` — payment_escrow_working_capital (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER process long-lead hardware pre-orders through payment processors with 20-day pre-sale escrow holds without cash reserves to absorb trapped funds.
- **WHEN:** When opening direct website pre-orders alongside an unfulfilled crowdfunding queue to raise bridge cash for factory tooling and assembly.
- **WHY:** Payment gateways freeze pre-sale cash until tracking numbers show shipment within ~20 days, distorting factory priorities toward shipping uncalibrated units to late buyers ahead of early backers just to unlock escrow liquidity.
- **PROOF:** Torquing Group took £561,794 in Zano website pre-orders mainly via PayPal (Mark Harris Kickstarter report, 2016); PayPal's 20-day pre-sale hold pressured Torquing to ship ~600 barely flying "bunny-hopping" drones to pre-order buyers before Kickstarter backers in Sept 2015, preceding Nov 18, 2015 liquidation with >£1M debt. ([source](https://medium.com/kickstarter/how-zano-raised-millions-on-kickstarter-and-left-backers-with-nearly-nothing-85c0abe4a6cb))

### `PROC-144` — bis_foreign_direct_product_rule_scope (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER evaluate BIS Foreign Direct Product Rule (FDPR) applicability solely at the final assembly stage of an overseas manufacturing line
- **WHEN:** Manufacturing products entirely outside the United States for an Entity List footnote-designated buyer using semiconductor or test equipment
- **WHY:** Under the Huawei FDPR, an overseas item becomes subject to the EAR if any plant or major component of a plant used in any stage of its production is a direct product of specified U.S.-origin technology or software, rendering last-stage-only screening legally fatal.
- **PROOF:** On April 19, 2023, BIS imposed a record $300 million civil penalty (>2x estimated net profits) plus a 5-year suspended Denial Order on Seagate US and Seagate Singapore for exporting ~7,420,496 foreign-made HDDs ($1,104,732,205 across 429 transactions, Aug 17, 2020–Sept 29, 2021) to Huawei after misinterpreting the Aug 17, 2020 Huawei FDPR to require evaluating only the last manufacturing stage despite an equipment vendor warning. ([source](https://www.bis.gov/node/20250))

### `PROC-145` — ofac_50_percent_rule_aggregation (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER screen counterparties solely by exact legal name against the OFAC SDN List without aggregating multi-tier indirect equity across sanctions programs
- **WHEN:** Onboarding foreign corporate suppliers, joint ventures, or financial counterparties whose beneficial ownership includes minority state or oligarch stakes
- **WHY:** Name-only SDN matching misses subsidiaries automatically blocked through combined >=50% ownership across multiple SDNs or chained >=50% holding layers, exposing the transacting party to strict-liability sanctions violations without any SDN listing notice.
- **PROOF:** Per OFAC FAQ 399 and FAQ 401 (revised Aug 13, 2014), an unlisted entity owned 50% or more in the aggregate across different OFAC programs—directly or indirectly through >=50%-owned holding entities (e.g., SDN X owning 50% of A and 50% of B, each holding 25% of C)—is automatically treated as blocked by operation of law. ([source](https://ofac.treasury.gov/faqs/topic/1521))

### `PROC-146` — ofac_blocked_signatory_and_divestment_lock (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT execute contracts with a non-blocked <50% SDN-owned entity when a blocked person signs, or release frozen assets after a foreign post-blocking divestment
- **WHEN:** Contracting with entities controlled or managed by SDN individuals holding <50% equity, or handling U.S.-held assets after a sanctioned shareholder divests offshore
- **WHY:** OFAC prohibits dealing with a blocked individual acting as corporate signatory regardless of equity share, and does not recognize unlicensed transfers of a blocked person's interest after property has been blocked in U.S. custody—permanently freezing those assets despite ownership dilution.
- **PROOF:** Per OFAC FAQ 398, 400 (Aug 13, 2014 / Aug 11, 2020), and 402 (Aug 13, 2014), U.S. persons are barred from entering contracts signed by a blocked executive even on behalf of a non-blocked company, and once a >=50% blocked entity's property enters U.S. custody, subsequent foreign divestment below 50% does not unblock those frozen assets without OFAC authorization or SDN delisting. ([source](https://ofac.treasury.gov/faqs/topic/1521))

### `PROC-149` — uflpa_zero_de_minimis_presumption (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER assume a negligible trace weight or percentage of Xinjiang-sourced material qualifies for a de minimis exemption under UFLPA border enforcement
- **WHEN:** Importing multi-material finished goods or industrial assemblies containing minor raw material fractions sourced from China
- **WHY:** Unlike EAR content rules, UFLPA imposes a zero-de-minimis strict rebuttable presumption where even a microscopic trace of XUAR or Entity List input taints the entire shipment unless overcome by "clear and convincing evidence."
- **PROOF:** Per DHS's August 19, 2025 UFLPA Strategy Update (implementing Pub. L. No. 117-78 and 19 U.S.C. § 1307, effective June 21, 2022), the rebuttable presumption bars entry of any good produced wholly or in part in XUAR or by a listed entity with no de minimis threshold, driving >16,000 CBP shipment exams (~$3.7B value through July 2025) and a 48% denial rate on detained 2024 shipments. ([source](https://www.dhs.gov/sites/default/files/2025-08/25_0819_plcy_uflpa-strategy-2025-update-508.pdf))

### `PROC-001` — contract_supplement_qa (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** Do not accept or distribute contract-manufactured "extreme" pre-workout blends without independent finished-lot chromatographic screening (LC-MS/GC-MS) for undeclared synthetic amines like DMAA.
- **WHEN:** White-labeling or distributing flavored pre-workout supplement powders produced by third-party blenders or ingredient brokers.
- **WHY:** Gray-market premixes and contract blenders can spike formulations with synthetic DMAA to simulate high potency without declaring it on the batch sheet, exposing the label-holding distributor to FDA recall liability once independent testing detects the hidden amine.
- **PROOF:** FDA Food Recall (Not Yet Classified): Advanced Nutritional Supplements LLC had to recall United Nutra Superior Formulations Pre-Formance Black Extreme Preworkout powder (390 gm, UPC 725272730843) after testing revealed undeclared DMAA absent from the product label. ([source](https://www.accessdata.fda.gov/scripts/ires/index.cfm?Product=N/A))

### `PROC-002` — cross_border_additive_compliance (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** Do NOT import foreign snack pellets (such as sago fryums) into the United States relying on country-of-origin food-color approvals when they contain Carmoisine (CI 14720 / Acid Red 14 / Ext D&C Red 10).
- **WHEN:** Importing brightly colored extruded or fried ethnic snacks in retail bags and wholesale cases for US distribution.
- **WHY:** Carmoisine (CI 14720 / Acid Red 14) is permitted in certain overseas jurisdictions but is a nonpermitted, uncertified color additive in US food; unlike mere label omissions that might be stickered, a banned colorant legally adulterates the entire imported lot and forces a Class II recall.
- **PROOF:** FDA Food Recall H-0291-2027 (Class II): United Trading Inc. recalled 20x14oz wholesale cases of "Gazab Sago Fryums" (UPC 841970020267) because the snacks contained the undeclared, nonpermitted color additive Carmoisine (CI 14720, formerly certifiable as Ext D&C Red 10, also known as Acid Red 14). ([source](https://www.accessdata.fda.gov/scripts/ires/index.cfm?Product=H-0291-2027))

### `PROC-003` — import_lot_qa_testing (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** Do not release imported single-origin frozen produce lots into U.S. distribution solely on exporter paperwork without lot-level analytical screening for non-U.S.-aligned agrochemicals like chlorfenapyr and lufenuron.
- **WHEN:** Sourcing frozen vegetables across agricultural jurisdictions with different pesticide registrations and Maximum Residue Limits (MRLs) before packing into master cases.
- **WHY:** Foreign growers may apply insecticides that have zero or strictly lower U.S. commodity tolerances; without pre-release multi-residue testing against destination MRLs, non-compliant lots are packed into multi-bag cases and shipped downstream before detection.
- **PROOF:** FDA Food Recall H-0242-2027 (Class III): Distributed by J.R. Simplot Company (Boise, ID) under SIMPLOT GLOBAL FOOD LLC, Simplot Simple Goodness Whole Edamame (Product of China) had to be recalled after finished frozen 15 lb cases tested above tolerance for chlorfenapyr and lufenuron. ([source](https://www.accessdata.fda.gov/scripts/ires/index.cfm?Product=H-0242-2027))

### `PROC-004` — multi_phase_sku_adulteration_qa (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** Do not market or retail split AM/PM multi-tablet supplement regimens under a single box without independently assaying both the AM and PM tablet matrices for distinct hidden pharmaceutical or toxic adulterants.
- **WHEN:** Sourcing or distributing dual-phase (AM/PM) weight-loss kits packaged together under one SKU and unified dosage instructions.
- **WHY:** Split dosing lets adulterators hide completely different chemical hazards in separate pill batches (an SSRI in morning pills and a lethal mitochondrial uncoupler in bedtime pills); testing only one pill type misses the second Class I hazard while consumers following the box directions ingest both daily.
- **PROOF:** FDA Food Recall H-0228-2027 (Class I): Lipofit Extreme Fat Burner 2.0 (60 tablets/box, Ana Salazar Modela Tu Cuerpo, directing 1 AM tablet in the morning and 1 PM tablet before bedtime) concealed fluoxetine in the AM tablets and 2,4-dinitrophenol in the PM tablets, neither listed on the label. ([source](https://www.accessdata.fda.gov/scripts/ires/index.cfm?Product=H-0228-2027))

### `PROC-006` — upstream_supplier_recall_cascade (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** Do NOT co-pack multi-component foodservice sandwiches across customer brands using outsourced biscuits without strict lot-to-finished-case component traceability and dual-supplier contingency.
- **WHEN:** Procuring pre-baked commodity bread/biscuit components for multi-ingredient assembled sandwiches sold into cafe and bulk foodservice channels.
- **WHY:** A single upstream contamination event at a biscuit vendor cascades simultaneously across multiple independent downstream assemblers and private-label brands, forcing full Class I recalls of high-value multi-ingredient finished goods (sausage, egg, cheese, packaging).
- **PROOF:** FDA Food Recalls H-0247-2027 (Class I, SK Food Group / Aroma Joe's 24-ct frozen cases) and H-0273-2027 (Class I, FRESHPOINT CENTRAL FLORIDA, INC. 40-ct fresh bulk packs) were both triggered downstream by supplier-recalled biscuits contaminated with Listeria monocytogenes. ([source](https://www.accessdata.fda.gov/scripts/ires/index.cfm?Product=H-0247-2027))

### `PROC-041` — public_bid_spec_integrity (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT submit a fixed bid or execute a public works contract on "abiding faith" of fair post-award resolution when massive pre-bid addenda signal rushed, defective specs.
- **WHEN:** Public construction or engineering procurements bound by rigid external grant deadlines (e.g., 12-month bid windows) where pre-bid addenda exceed normal scope (e.g., 6 addenda totaling 125 pages).
- **WHY:** Voluminous last-minute addenda legally put all bidders on notice that the underlying architectural and engineering drawings are materially flawed; proceeding on informal optimism rather than pricing contingencies or demanding clarified terms locks the vendor into defective baselines and triggers protracted post-award disputes and arbitration.
- **PROOF:** Evans Electrical Construction Co. v. University of Kansas Medical Center (Sup. Ct. Kan. 1981): contractor bid despite 6 pre-bid addenda totaling 125 pages on hurried 12-month federal-grant plans, relying on "abiding faith" of fair resolution, culminating in contested arbitration. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `PROC-042` — gov_bid_protest_standing (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER assume a federal procurement agency is immune from a disappointed bidder's lawsuit when canceling an IFB and shifting to a two-step LRFTP award.
- **WHEN:** Federal two-step procurements (Letter Request for Technical Proposal following a canceled Invitation for Bids) where a losing bidder alleges arbitrary and capricious award action.
- **WHY:** Disappointed bidders possess legal standing in the U.S. Court of Claims to challenge government contract awards to competitors; factual inferences of arbitrary or capricious evaluation defeat government summary judgment and force a full trial on the procurement record.
- **PROOF:** Keco Industries, Inc. v. The United States, 428 F.2d 1233 (Ct. Cl. 1970): after Air Materiel Command canceled an IFB and shifted to a two-step LRFTP for air-conditioning units, the Court of Claims denied summary judgment, holding the losing bidder had standing and raised a triable inference of arbitrary and capricious action. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `PROC-044` — post_award_bid_rejection_liability (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT attempt to cure an improper post-opening award bypass by subsequently rejecting all bids after entering negotiations with the top-ranked vendor.
- **WHEN:** Public RFP awards where an evaluation committee has already identified the most advantageous proposal, entered contract negotiations, and then pivoted to a lower-ranked bidder.
- **WHY:** Once a public buyer breaches its own procurement code by injecting post-opening criteria and awarding out of rank order, a belated blanket rejection of all bids does not retroactively extinguish the top-ranked bidder's reliance damages for proposal preparation.
- **PROOF:** Planning & Design Solutions v. City of Santa Fe, 885 P.2d 628 (N.M. 1994): after negotiating with #1 bidder PDS and improperly awarding to #4 bidder Mazria, Santa Fe rejected all bids, yet the New Mexico Supreme Court affirmed bid-preparation cost damages against the City. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `PROC-048` — settlement_fraud_waiver (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT execute a compromise or settlement agreement with a vendor or carrier after receiving notice of its principal's suspected fraud unless fraud defenses are explicitly preserved.
- **WHEN:** Commercial claims, indemnity, or vendor-dispute settlements where the paying party already possesses information (~1 month prior) implicating the counterparty in misconduct.
- **WHY:** Entering an unconditional settlement agreement while already on notice of the counterparty's alleged procurement or loss-causing fraud waives fraud-in-the-inducement as a ground to rescind, leaving the payor bound to pay the agreed settlement sum.
- **PROOF:** Stanley Trucking Co. v. National Indemnity Co. (Minn. 1965): insurer informed ~1 month prior of trucking president's possible involvement in tractor-trailer theft still settled for $8,750, and the court treated fraud-in-the-inducement as waived if known before settlement. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `PROC-049` — boa_vendor_specification_capture (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT allow a Basic Ordering Agreement (BOA) vendor's embedded personnel to author recovery plans or make-vs-buy justification papers for work that vendor may later bid to subcontract.
- **WHEN:** Major government management-and-operations (M&O) prime contracts where external BOA staff support internal recovery planning and agency approval briefings.
- **WHY:** Embedding a prospective subcontractor's employee to draft briefing papers persuading the agency to outsource work—especially when internal cost estimates show in-house execution is cheaper—creates an acute organizational conflict of interest (OCI) that taints the entire $2.75M subcontract award.
- **PROOF:** US ex rel. Harrison v. Westinghouse Savannah River Co. (4th Cir. 2003): WSRC manager used a General Physics Corp. (GPC) BOA employee to prepare briefing papers convincing DOE to subcontract ITP training despite cheaper in-house estimates, creating an OCI underlying affirmed FCA liability. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `PROC-050` — oci_certification_fca_liability (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT certify "no organizational conflicts of interest (OCI)" to a federal agency on a proposed subcontract without auditing BOA and advisory contractor involvement in acquisition planning.
- **WHEN:** Prime contractor submissions seeking federal agency approval for a subcontract (e.g., DOE M&O subcontracting) accompanied by mandatory no-OCI certifications.
- **WHY:** Certifying that no OCI exists between the prime and subcontractor when the subcontractor's BOA staff helped shape the outsourcing Recovery Plan constitutes a false certification under the False Claims Act (31 U.S.C. § 3729), exposing the prime contractor to qui tam trial judgments.
- **PROOF:** US ex rel. Harrison v. Westinghouse Savannah River Co. (4th Cir. 2003): Fourth Circuit affirmed False Claims Act judgment for qui tam relator against Westinghouse for falsely certifying to DOE that no OCI existed with GPC on a $2.75M subcontract. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `PROC-051` — contested_termination_reprocurement (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT issue a replacement RFP to reprocure a multi-year supply contract immediately after a contested early termination without resolving termination legality or anticipating injunctive stays.
- **WHEN:** Long-term defense logistics fuel or commodity supply contracts (e.g., 5-year DFSC/DLA contracts with ~3 years remaining) terminated early while the incumbent disputes termination authority.
- **WHY:** Launching a replacement RFP while the terminated supplier maintains the original contract remains legally in force triggers emergency TRO and preliminary-injunction litigation in the Court of Claims, forcing the agency to pause replacement awards pending judicial hearings.
- **PROOF:** Golden Eagle Refining Co. v. United States (Ct. Cl. 1984): after DFSC terminated a 5-year JP-4 jet fuel contract (DLA600-82-D0456) nearly 3 years early and issued a replacement RFP, the supplier sought a TRO and injunction, halting further replacement awards until after the TRO hearing. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `PROC-052` — freight_rate_escalation (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT assume a contractual freight rate-adjustment clause covers excess costs from switching transport modes after a carrier embargo.
- **WHEN:** Subcontractor elects a standard-specification freight rate-adjustment clause (§ 9-5.62 / § 9-5.5(c)) by filing a baseline unit rate ($5.65/ton for rail) before a route embargo forces truck shipping.
- **WHY:** Explicit specification terms (§ 9-5) strictly govern when rate-increase compensation applies; even if an arbitration board finds the bidder expected rail availability and could not foresee the embargo, an appellate court will reverse an excess-cost award (~$26,000) because the contract is not susceptible to recovery for mode-switch freight expenses.
- **PROOF:** Department of Transportation v. MacAsphalt, Inc., Fla. Dist. Ct. App. (1983-04-05) ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `PROC-053` — bid_protest_litigation (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT allow a trial court to state a Rule 65(a)(2) merits consolidation without objecting if you only prepared for a preliminary injunction.
- **WHEN:** Disappointed bidder seeks to enjoin a government procurement (e.g., an Army RFTS hardware selection) after failing test requirements and the district court announces at trial start that the injunction request is consolidated with the trial on the merits under Rule 65(a)(2).
- **WHY:** Failing to object on the record forfeits preliminary-injunction review standards on appeal; even when both parties subsequently cite preliminary-injunction appellate standards in their briefs, the circuit court treats the appeal as taken from a full-fledged trial on the merits.
- **PROOF:** Wesson v. United States, 1st Cir. (1986-02-04) ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `PROC-058` — dealer_invoice_disclaimers (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER omit written warranty disclaimers from maintenance or parts invoices when acting as an authorized dealer installing mandatory OEM sole-source parts.
- **WHEN:** Acting as an authorized dealer or maintenance vendor installing sole-source OEM parts whose manufacturer warranty is time-capped and narrower than UCC implied warranties.
- **WHY:** Even when regulatory or type-design rules force the dealer to install a single OEM part number with a short manufacturer warranty, failing to include conspicuous UCC warranty disclaimers on the dealer's own invoice leaves the dealer directly liable for implied warranty of merchantability claims for economic loss.
- **PROOF:** Des Moines Flying Service, Inc. v. Aerial Services Inc., Iowa Supreme Court (Cady, C.J.): DMFS installed Piper-specified PPG windshields (the only part approved without a PMA alternative) under a Piper limited warranty (6 months post-purchase, max 24 months post-shipment), omitted any warranties or disclaimers on its $69,655.58 invoice, and faced a reinstated UCC implied warranty of merchantability suit for economic loss. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `PROC-062` — letter_of_credit_delivery_gating (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER issue an irrevocable letter of credit for time-critical back-to-back procurement without strict latest-shipment documentary cutoffs that block payment after supplier delay.
- **WHEN:** Funding time-sensitive commodity or back-to-back resale purchases via a buyer letter of credit where substitute cover will be required immediately upon missed delivery dates.
- **WHY:** Because a letter of credit is honored upon compliant documentary presentation independent of underlying contract performance, an overly permissive LC allows a breaching seller to collect payment even after the buyer has already covered elsewhere, trapping the buyer with unwanted nonconforming inventory that must be liquidated.
- **PROOF:** Fertico Belgium S.A. v. Phosphate Chemicals Export Ass'n (N.Y. Ct. App., Bellacosa, J.): despite Phoschem knowing Fertico required delivery by Nov 20 and Nov 30, 1978 and breaching those deadlines—forcing Fertico to cover from Unifert—Phoschem presented Fertico's letter of credit and had it honored, leaving Fertico no commercially reasonable alternative but to retain and resell the unwanted fertilizer. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `PROC-064` — contract_formation_damages_caps (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER execute plant or capital-equipment modifications across fragmented quotes and work orders without expressly superseding prior vendor contracts containing damages-limitation clauses.
- **WHEN:** Engaging an OEM or engineering vendor for recurring equipment modifications or retrofits where earlier proposals or master agreements included limitation-of-damages language.
- **WHY:** Ambiguity across exchanged procurement documents may survive initial dispositive motions, but once discovery ties the work to any underlying contract document containing a damages-limitation clause, that cap binds both the buyer and its property-insurer subrogee, eliminating most failure damages on summary judgment.
- **PROOF:** Agri-Mark, Inc. v. Niro, Inc., 233 F. Supp. 2d 200 (D. Mass. 2002): after two failures of an industrial milk evaporator modified by Niro, early summary judgment failed due to uncertainty over which contract existed, but once discovery established documents comprising an underlying contract, the court enforced its damages-limitation clause on summary judgment against both Agri-Mark and subrogee Travelers Indemnity Co. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `PROC-065` — magnuson_moss_parts_only_warranty (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER assume a parts-only limited warranty that shifts freight, installation, and labor costs onto the buyer shields a manufacturer from actual damages and Magnuson-Moss attorney fees.
- **WHEN:** Issuing written limited warranties on products subject to the Magnuson-Moss Warranty Act where the warrantor restricts its obligation to supplying replacement parts at the buyer's labor and shipping expense.
- **WHY:** When a warranted system fails to function and the warrantor's parts-only remedy fails to cure the defect, the warrantor remains liable for actual damages and statutory fee-shifting under 15 U.S.C.A. § 2303 et seq. (which can exceed the underlying actual damages award), though routine warranty breach alone does not support punitive damages.
- **PROOF:** Fedders Corp. v. Boatright, 493 So. 2d 301 (Miss. 1986): Fedders' Year 1 limited warranty covered only furnishing a new or rebuilt heat-pump part while requiring the owner to pay all delivery, installation, and labor costs; the Mississippi Supreme Court affirmed $3,000 actual damages plus $5,000 attorney fees and $310.74 trial expenses under the Magnuson-Moss Act (15 U.S.C.A. § 2303 et seq.), reversing only $20,000 in punitive damages. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `PROC-066` — ucc_warranty_statute_of_limitations (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER assume a shorter tort personal-injury statute of limitations extinguishes a buyer's or end-user's UCC express or implied warranty claim arising from sold goods.
- **WHEN:** Assessing long-tail warranty exposure or moving to dismiss personal-injury lawsuits pleaded as UCC Article 2 express or implied warranty breaches after the tort limitations period expires.
- **WHY:** In jurisdictions that apply the UCC statute of limitations to personal-injury claims framed as breaches of UCC product warranties (§§ 2-313 to -315), the longer UCC accrual and limitations window keeps vendor exposure alive even after tort personal-injury deadlines have lapsed.
- **PROOF:** Badilla v. Wal-Mart Stores East, Inc. (Badilla II), 2015-NMSC-029, 357 P.3d 936, discussed in No. 31,162 (N.M. Ct. App. Sept. 15, 2016): the New Mexico Supreme Court resolved the limitations conflict for personal injury claims arising from the sale of goods and product warranties in favor of the UCC period (NMSA 1978, §§ 55-2-313 to -315), holding the plaintiff's claims were not time-barred. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `PROC-069` — secured_credit_guarantor_notice (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER sell repossessed collateral and sue a non-owner guarantor for a deficiency balance without first giving the guarantor foreclosure-sale notice.
- **WHEN:** When a secured creditor enforces a UCC Article 9 security interest (D.C. Code §§ 28:9-105(1)(d), 28:9-504(3)) and seeks a deficiency judgment against a guarantor who does not own the collateral.
- **WHY:** Under UCC Article 9 (D.C. Code § 28:9-105(1)(d)), a guarantor who holds no ownership interest in the collateral is still legally a 'debtor' entitled to prior notice of a foreclosure sale under § 28:9-504(3); failing to notify the guarantor defeats enforcement of the guaranty for the deficiency balance.
- **PROOF:** HEW Federal Credit Union v. Battle (D.C. Ct. App.): HEW sold a repossessed 1988 Porsche for $12,000 without prior notice to guarantor Sharon Battle and lost its $23,683.34 deficiency claim on summary judgment. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `PROC-096` — abl_chargeback_borrowing_base (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER pledge unreconciled manufacturer EDI chargeback receivables into an Asset-Based Lending borrowing base without aging out disputed claims
- **WHEN:** When a B2B distributor sells below invoice cost under manufacturer contract pricing and relies on chargeback recoveries for working capital
- **WHY:** Booking disputed EDI 844/849 claims as eligible collateral masks margin erosion until a lender field audit strips the stale "ghost receivables" and invokes cross-aging rules, triggering an instantaneous over-advance default and revolver freeze.
- **PROOF:** Wholesale distribution ABL postmortems show 30%–50% of stale EDI 844/849 chargeback receivables fail field-exam collectibility audits, while standard ABL cross-aging clauses disqualify 100% of a counterparty's invoices once 25%–50% of its balance exceeds 60–90 day thresholds. ([source](https://www.business-software.com/blog/distributor-chargebacks/))

### `PROC-099` — deflation_price_protection_gap (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT value slow-moving distributor inventory at purchase cost without deducting vendor price-protection caps and stock-rotation percentage limits
- **WHEN:** When an industrial or electronics wholesale distributor holds multi-month stock during rapid price deflation or product lifecycle transitions
- **WHY:** Vendor stock-rotation rights are strictly capped as a percentage of prior purchases; once deflation or obsolescence exceeds those caps, ASC 330 Lower-of-Cost-or-NRV forces immediate non-cash write-downs directly through single-digit gross margins.
- **PROOF:** Form 10-K filings for Arrow Electronics, Avnet, and Ingram Micro flag inventory E&O valuation and reliance on capped supplier price-protection and stock-rotation rights as Critical Audit Matters across billions in purchase obligations and stock. ([source](https://www.sec.gov/Archives/edgar/data/7536/000110465926012765/arw-20251231x10k.htm))

### `PROC-101` — cro_nhp_supply_chain_freeze (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT run a preclinical toxicology CRO or biologic IND-enabling pipeline dependent on single-country non-human primate (NHP) imports without dual-geography breeding contingencies.
- **WHEN:** When scheduling IND-enabling GLP toxicology studies for biologics, gene therapies, or monoclonal antibodies requiring cynomolgus macaques.
- **WHY:** Single-corridor NHP imports face sudden DOJ/wildlife-trafficking enforcement and shipment halts; an import freeze immediately bottlenecks GLP toxicology slots across the entire industry, forcing preclinical CROs to suspend shipments, delay IND timelines, and absorb rapid equity and margin shocks.
- **PROOF:** In Feb 2023, Charles River Laboratories received a DOJ subpoena over Cambodian long-tailed macaque imports tied to an alleged wild-caught laundering investigation, prompting suspension of Cambodian NHP shipments, industry-wide supply constraints, and an 8%–14% stock drop. ([source](https://endpoints.news/charles-river-handed-subpoena-by-doj-over-non-human-primate-supply/))

### `PROC-102` — sbir_ota_valley_of_death (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER treat a DoD SBIR Phase II, STRATFI pilot, or DIU prototype OTA award as repeatable commercial traction or a guaranteed bridge to production revenue.
- **WHEN:** When scaling a dual-use or defense startup out of non-dilutive R&D grants ($500k-$1.5M+ SBIR Phase II) or prototype OTAs without an operational Program Executive Office (PEO) holding mapped procurement/O&M funds.
- **WHY:** Federal "colors of money" legally segregate R&D funds from procurement and O&M budgets mapped years ahead in the Program Objective Memorandum (POM) cycle; Phase III has no dedicated SBIR funding pool, and DoD innovation units lack systematic transition pipelines into Programs of Record, dropping revenue to zero when pilots expire.
- **PROOF:** GAO-25-107546 found the DoD obligated over $16 billion via prototype OTAs without systematic tracking data to evaluate transition into production contracts; DoD spends roughly $1.7 billion annually on SBIR/STTR yet faces systemic post-Phase II transition failure. ([source](https://www.gao.gov/products/gao-25-107546))

### `PROC-106` — taa_country_of_origin_fca (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER list hardware, electronics, or bundled commercial SKUs on a GSA Schedule or federal procurement catalog without component-level "substantial transformation" verification against non-TAA countries.
- **WHEN:** When a defense or GovTech hardware/IT vendor or reseller sources subassemblies or commodity peripherals from non-designated countries such as China while certifying GSA Schedule compliance.
- **WHY:** Under the Trade Agreements Act (19 U.S.C. § 2501), selling even routine SKUs not manufactured or substantially transformed in the U.S. or eligible countries under a TAA certification exposes the entire historical federal sales volume to qui tam False Claims Act treble-damage clawbacks.
- **PROOF:** OMNI Business Systems paid $80,944 (EDVA) and OCE North America paid $1.2 million in DOJ False Claims Act settlements over selling non-TAA-compliant hardware/toner products via GSA Advantage. ([source](https://www.justice.gov/usao-edva/pr/government-contractor-settles-false-claims-act-allegations-based-violations-trade))

### `PROC-108` — cui_nist_800_171_fca_clawback (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER store Controlled Unclassified Information (CUI) in non-FedRAMP-Moderate-equivalent commercial SaaS tools or self-attest NIST SP 800-171 compliance with unresolved System Security Plan gaps.
- **WHEN:** When a defense contractor or subcontractor stores technical drawings, contract data, or telemetry in commercial cloud apps while bidding on or executing DoD/NASA contracts.
- **WHY:** Under DOJ False Claims Act enforcement, cybersecurity controls are a material condition of payment; storing CUI on non-FedRAMP-equivalent clouds or misrepresenting NIST SP 800-171 / SSP readiness turns every submitted invoice into a False Claim carrying treble damages even without a breach.
- **PROOF:** In Nov 2026, ILC Dover LP & ILC Astrospace LLC paid $13 million to settle DOJ FCA claims over storing CUI with a third-party cloud provider lacking FedRAMP Moderate-equivalent security; Johnson Controls paid $5M, Aero Turbine & Gallant Capital paid $1.75M, and LOGZONE paid $507,144. ([source](https://www.justice.gov/opa/pr/defense-and-aerospace-contractors-ilc-dover-and-ilc-astrospace-agree-pay-13m-resolve))

### `PROC-109` — termination_for_convenience_backlog (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER underwrite debt, valuation multiples, or fixed facility commitments against multi-year government contract ceilings or unexercised option years as guaranteed ARR.
- **WHEN:** When a defense or GovTech vendor signs multi-year federal IDIQs, option-year contracts, or program awards reported as backlog.
- **WHY:** Every federal contract embeds unilateral Termination for Convenience (FAR Part 49) and non-appropriation rights, allowing cancellation at will without breach damages—capping settlement at allowable incurred costs plus modest profit on completed work, subject to a DCAA termination audit.
- **PROOF:** Palantir's SEC Form S-1/10-K filings explicitly disclose that government contracts contain unilateral termination-for-convenience clauses and option exercise restrictions, meaning stated contract values and ceilings may never convert to realized revenue. ([source](https://www.sec.gov/Archives/edgar/data/1321655/000132165526000011/pltr-20251231.htm))

### `PROC-110` — ncnr_bullwhip_backlog_trap (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER treat 12-month NCNR (Non-Cancellable, Non-Reschedulable) backlog accumulated during shortages as genuine end-market demand when loading wafer starts
- **WHEN:** Allocating scarce semiconductor supply via NCNR backlog lock-ins or capacity-priority programs
- **WHY:** NCNR allocation rules force OEMs and distributors to stack phantom double-orders across multiple suppliers to secure survival quotas. Once lead times normalize, enforcing NCNR triggers customer hostility and legal/commercial standoffs, forcing the supplier to abandon the program and absorb a violent collapse into short-term turns ordering.
- **PROOF:** Microchip Technology's Preferred Supply Program (PSP) required 12 months of continuous NCNR backlog during the 2021 shortage, incentivizing customer double-ordering; when the inventory glut hit, Microchip terminated PSP for new orders on Feb 1, 2024, returning to turns orders while burning down 251–266 days of channel/internal inventory. ([source](https://ir.microchip.com/sec-filings/all-sec-filings/content/0000827054-24-000132/0000827054-24-000132.pdf))

### `PROC-111` — control_panel_per_account_licensing (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER sell unlimited-domain or sub-$3/month shared hosting bundles on fixed annual pricing atop WebPros cPanel/WHM per-account licensing.
- **WHEN:** When pricing shared hosting, agency reseller plans, or multi-site cPanel nodes where sub-accounts scale faster than physical servers.
- **WHY:** After WebPros shifted from flat per-server pricing to per-account tiers in mid-2019, every staging site, parked domain, or WHM sub-account pushes nodes past 100 accounts into uncapped per-account fees that compound annually regardless of customer revenue, turning low-ARPU reseller slots negative-margin.
- **PROOF:** WebPros cPanel Premier (100 accounts) rose from $45.00/mo ($0.20/extra account) in mid-2019 to $48.50 ($0.30) in Jan 2021, $59.99 ($0.39) by Dec 2022, $65.99 ($0.45) in Dec 2024, and $69.99 ($0.49) in Dec 2025—a 145% jump in per-account overage fees. ([source](https://adminbolt.com/cpanel-price-increase/))

### `PROC-113` — registry_wholesale_price_escalator (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER sell multi-year loss-leader domain bundles or lifetime renewal guarantees at fixed retail prices without pass-through registry escalator clauses.
- **WHEN:** When underwriting multi-year hosting-plus-domain packages or thin-margin registrar acquisition pricing on .com inventory.
- **WHY:** VeriSign is contractually permitted under its ICANN/U.S. registry agreement to hike .com wholesale registration and renewal prices up to 7% in four of every six years, steadily compressing fixed-price renewal bundles where price-sensitive SMBs churn if retail rates increase.
- **PROOF:** VeriSign's SEC Form 10-K filings detail its .com Registry Agreement authority to raise wholesale registration and renewal prices by up to 7% annually in each of the final four years of every six-year cycle. ([source](https://investor.verisign.com/static-files/d6f4bc8b-d65c-4082-8a47-f16535cdb8ee))

### `PROC-116` — regulatory_qualification_lockin (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT credit unvalidated "alternative foundry transferability" in continuity plans unless backup lines are pre-qualified with reserved capacity.
- **WHEN:** Auditing supplier disaster-recovery and fab-portability clauses for regulated or high-utilization electronics
- **WHY:** Technical manufacturability at a second fab is worthless during an industry-wide capacity crunch if mask sets, safety qualifications, and wafer slots are not already contracted; external foundries cannot bump existing customers overnight.
- **PROOF:** March 22, 2021 Renesas Naka Fire Official Notice (Renesas Electronics): although roughly two-thirds of N3 Building products could technically be produced at alternative internal or external foundries, surging semiconductor demand prevented immediate alternative production. ([source](https://www.renesas.com/en/about/press-room/notice-regarding-semiconductor-manufacturing-factory-naka-factory-fire-summary-updates))

### `PROC-119` — sole_source_rebate_contracts (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER structure public-benefit procurement around exclusive sole-source rebate contracts without split-award redundancy and substitution waivers.
- **WHEN:** Designing government or monopsony rebate contracts for essential pediatric, clinical, or nutritional commodities
- **WHY:** Winner-take-all rebate monopsonies lock beneficiaries into one manufacturer's brand while concentrating national volume into mega-plants; when a safety recall halts that plant, statutory brand restrictions prevent families from switching even where substitutes exist.
- **PROOF:** 2022–2025 Abbott Sturgis Infant Formula DOJ Settlement (U.S. DOJ, Nov 2025 complaint / Sept 2026 announcement): Abbott paid $384,999,040 ($348.7M federal FCA + $36.3M state Medicaid/WIC) after Sturgis contamination and shutdown choked taxpayer-funded formula supply. ([source](https://www.justice.gov/opa/pr/abbott-agrees-pay-over-384m-settle-allegations-related-contaminated-infant-formula))

### `PROC-122` — outsourcing_incentive_design (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER pool controllable delay penalties across risk-sharing Tier-1 suppliers while letting each partner pocket 100% of its direct cost savings
- **WHEN:** Multi-tier joint development programs where suppliers self-fund upfront design and tooling and get paid only upon final integrated aircraft or system delivery
- **WHY:** Because each supplier retains 100% of direct cost savings from understaffing, skipping QA tests, or deferring assembly ('traveled work') while spreading indirect delay penalties across Boeing and co-suppliers, intentional schedule slips become the dominant Nash equilibrium in a Prisoner's Dilemma.
- **PROOF:** Zhao (2013, Rutgers Business School NSF-funded study of Boeing 787): at least 4 of 7 major delays (22+ of 40 delivery-delay months and >$10B overrun toward ~$40B total) stemmed from controllable partner slips (e.g., Vought using novice student inspectors, General Aeronautica skipping FAA training) that stopped only after Boeing bought out Global Aeronautica (2008) and Vought Charleston (July 2009). ([source](http://zhao.rutgers.edu/787-paper-12-02-2013.pdf))

### `PROC-123` — supplier_capacity_bargaining (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER squeeze unit prices on a capacity-constrained commodity bottleneck supplier while letting Tier-1 assemblers source hardware independently
- **WHEN:** Cyclical industry supply crunches for specialized standard hardware (such as aerospace fasteners) combined with decentralized Tier-1 ordering and aggressive launch schedules
- **WHY:** Fragmented Tier-1 purchasing blinds raw manufacturers to aggregate program demand while unit-price squeezing incentivizes the bottleneck supplier to withhold capacity allocation as bargaining leverage, forcing assembly lines to install undocumented temporary parts that later require blind teardown and re-certification.
- **PROOF:** Zhao (2013, Boeing 787, Exhibit 6 & Exhibit 8 citing Lee & Anupindi 2009): Alcoa quoted a 60-week fastener lead time while bargaining for better terms; Boeing pressed harder on unit pricing instead of capacity relief, prolonging the shortage, forcing undocumented temporary fasteners on LN1+ fuselages, and driving the October 2007 7-month first-flight delay until Boeing centralized fastener procurement. ([source](http://zhao.rutgers.edu/787-paper-12-02-2013.pdf))

### `PROC-124` — incomplete_contract_auctions (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER mandate fixed-price competitive low-bid auctions for complex custom engineering or IT projects whose blueprints remain incomplete at tender
- **WHEN:** Custom infrastructure, defense, or enterprise software procurement where unforeseen site conditions or evolving functional requirements make post-award design modifications highly likely
- **WHY:** High-powered fixed-price incentives bind the vendor solely to the flawed original drawings rather than cooperative adaptation, turning every mandatory post-award specification change into bilateral monopoly hold-up where renegotiation haggling destroys initial price gains.
- **PROOF:** Tadelis (2012, International Journal of Industrial Organization 30:297-302, synthesizing Bajari & Tadelis 2001): empirical and theoretical procurement analysis showing private-sector buyers overwhelmingly bypass competitive fixed-price auctions in favor of negotiated cost-plus contracts on complex custom builds because ex-post adaptation and hold-up losses swamp static auction savings. ([source](https://faculty.haas.berkeley.edu/stadelis/Pub_Proc_Des.pdf))

### `PROC-129` — epc_lump_sum_contracting (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER enter lump-sum turnkey EPC contracts for first-of-a-kind nuclear or complex energy facilities backed by unhedged parent-company performance guarantees
- **WHEN:** When an owner demands fixed-price turnkey delivery and parent-company guarantees for FOAK or post-regulatory-change megaprojects
- **WHY:** Unpriced engineering rework, nuclear module fabrication bottlenecks, and post-Fukushima regulatory redesigns compound linearly inside a fixed-price cap, wiping out the EPC subsidiary's equity and converting the parent guarantee into a multi-billion-dollar direct balance-sheet liability.
- **PROOF:** Westinghouse Electric Co. Ch. 11 (Case No. 17-10751-MEW, S.D.N.Y., filed March 29, 2017) & July 27, 2017 Toshiba-SCE&G/Santee Cooper Settlement Agreement (SEC Ex. 99.2): fixed-price EPC overruns on FOAK AP1000 reactors (Vogtle and V.C. Summer) crushed Westinghouse into Ch. 11 and triggered Toshiba's parent guaranty—locking Toshiba into a $2.168B settlement for V.C. Summer (plus $3.68B for Vogtle) even though Section 2.1 waived defenses based on EPC rejection or Summer facility abandonment. ([source](https://www.sec.gov/Archives/edgar/data/91882/000075473717000040/scanasettlementagreement-v.htm))

### `PROC-131` — epc_m_and_a_due_diligence (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER close an M&A acquisition of a fixed-price EPC contractor without stress-testing its lump-sum Focus Projects for correlated labor-productivity and ASC 606 loss-recognition cascades
- **WHEN:** When acquiring or underwriting an EPC contractor carrying legacy lump-sum LNG or power construction backlog
- **WHY:** Correlated Gulf Coast craft-labor shortages and engineering revisions across concurrent fixed-price megaprojects overwhelm acquisition fair-value loss reserves, triggering cascading goodwill write-downs, spike in cost-of-capital discount rates, and debt-covenant default.
- **PROOF:** McDermott International 2019 Form 10-K (Note 2, Note 6, Item 7): after combining with CB&I on May 10, 2018 ($374M initial loss accrual), McDermott suffered $689M in net unfavorable NCSA cost-estimate revisions in 2019 alone ($180M Cameron LNG, $138M Freeport LNG, $144M Power, $78M Rota 3), triggering full NCSA goodwill impairment, a 33.5%-to-35.5% discount rate spike, and prepackaged Ch. 11 in S.D. Tex. on Jan. 21, 2020 (NYSE Form 25 delisting Feb. 6, 2020). ([source](https://www.sec.gov/Archives/edgar/data/708819/000156459020007841/mdr-10k_20191231.htm))

### `PROC-135` — subcontractor_payment_risk (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER conflate "pay-when-paid" timing clauses with express "condition precedent" pay-if-paid clauses, nor overlook payment-bond incorporation-by-reference or off-site supplier exclusions
- **WHEN:** When drafting, underwriting, or reviewing downstream subcontracts, material-supply POs, and payment bonds against owner-insolvency risk
- **WHY:** Ambiguous timing wording traps the GC into funding insolvent-owner shortfalls within a "reasonable time," whereas true condition-precedent wording plus bond incorporation-by-reference cascades owner or GC insolvency straight onto subcontractors and off-site material suppliers unprotected by mechanic's liens or anti-pay-if-paid statutes.
- **PROOF:** Thos. J. Dyer Co. v. Bishop International Eng. Co., 303 F.2d 655 (6th Cir. 1962) & Fullerton/FBT construction-law analyses: phrasing like "within 5 days after Owner pays" only sets a reasonable payment timing window and forces a GC to pay subcontractors even if the owner becomes insolvent; conversely, an express "condition precedent" pay-if-paid clause can defeat a subcontractor's claim upon owner bankruptcy—and even become a surety defense if a payment bond incorporates the subcontract by reference, while off-site suppliers with no on-site presence can fall outside statutory pay-if-paid bans (e.g., Virginia). ([source](https://fullertonlaw.com/newsletters-published/pay-when-paid-and-condition-precedent-pay-if-paid))

### `PROC-139` — crowdfunding_unit_economics (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER price crowdfunding or pre-order hardware below a 2.5x BOM-to-MSRP ratio or omit bulky-parcel freight, tooling NRE, and import duty buffers from unit economics.
- **WHEN:** When setting early-bird crowdfunding pledge tiers for a multi-subsystem heavy appliance before final DFM quotes, dimensional shipping weights, and landed duties are locked.
- **WHY:** First-run component tiers, tooling amortization, oversized parcel freight, and customs duties flip contribution margins negative on every backer unit, trapping the startup in an insolvency spiral where shipping more rewards loses more cash.
- **PROOF:** Coolest Cooler raised $13M on Kickstarter (Aug 2014) at ~$185/unit vs. $400+ retail (Engadget, Oct 2016), ran out of cash on BOM/freight overruns, shipped only 3/5 of backers, and triggered 315 Oregon DOJ consumer complaints. ([source](https://www.engadget.com/2016-10-03-coolest-kickstarter-oregon-investigation.html))

### `PROC-140` — regulatory_fulfillment_compliance (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER strip shipping addresses or phone numbers from prepaid hardware checkouts, or retain unconsented deposits past 30-day shipping slips under the FTC Mail Order Rule.
- **WHEN:** When optimizing a pre-order modal for conversion by collecting only name, email, zip, and card, then missing the initially promised ship window by over 30 days.
- **WHY:** Under 16 C.F.R. § 435, delays exceeding 30 days mandate affirmative buyer consent or automatic cancellation and refund; when ~50% of buyers never open delay emails and no street address or phone exists, retaining funds violates federal mail-order law and forces asset freezes.
- **PROOF:** San Francisco DA v. Lily Robotics (CGC-17-556365, Jan 2017; paras 48–60) proved Lily's single-popup checkout omitted shipping addresses and phone numbers to reduce friction, leaving ~50% of buyers unreachable by email while willfully violating 16 C.F.R. §§ 435.1–435.3 and pledging preorder cash for a $4M loan. ([source](https://www.courthousenews.com/wp-content/uploads/2017/01/Drones.pdf))

### `PROC-151` — uflpa_high_priority_sector_expansion (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER scope UFLPA forced-labor mapping solely to apparel cotton and solar polysilicon while ignoring industrial chemicals and battery minerals
- **WHEN:** Procuring EV batteries, industrial chemicals, copper wiring, steel hardware, or PVC components for U.S.-bound manufacturing
- **WHY:** FLETF continuously promotes upstream commodity inputs (such as caustic soda, lithium, copper, aluminum, and PVC) into high-priority enforcement tiers and lists battery-chain suppliers, rapidly converting previously unscreened industrial bills of materials into CBP detention targets.
- **PROOF:** In its August 19, 2025 UFLPA Strategy Update, DHS expanded the Entity List from 20 to 144 entities (including upstream suppliers to CATL and Gotion in 2024) and added caustic soda, copper, jujubes, lithium, and steel as high-priority enforcement sectors alongside aluminum, PVC, seafood, apparel/cotton, silica/polysilicon, and tomatoes. ([source](https://www.dhs.gov/sites/default/files/2025-08/25_0819_plcy_uflpa-strategy-2025-update-508.pdf))

### `PROC-100` — unbalanced_penny_bid_rejection (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** NEVER submit front-end loaded or nominal 'penny' unit prices in public unit-price construction tenders to accelerate early cash flow or game quantity overruns
- **WHEN:** Preparing unit-price schedules for municipal, utility, or public infrastructure competitive sealed tenders
- **WHY:** Public procurement rules treat nominal or artificially skewed unit pricing as a non-waivable material defect designed to extract unauthorized advance payments or windfalls on overestimated quantities, resulting in automatic bid rejection and bid-bond forfeiture risk.
- **PROOF:** In Montana Construction Corp. v. J. Fletcher Creamer & Son (N.J. App. Div. 2015), a bidder's inclusion of 14 nominal unit-price items rendered its bid materially unbalanced and non-responsive, upholding disqualification despite its competitive total price. ([source](https://procurementoffice.com/court-upholds-rejection-of-unbalanced-bid/))

### `PROC-121` — lifecycle_expiry_regulation (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT discard or rotate out near-expiry sterile emergency stock during a supplier shutdown before checking emergency FDA shelf-life extensions.
- **WHEN:** Managing hospital pharmacy or strategic reserve inventories during an acute upstream sterile-manufacturing outage
- **WHY:** Labeled expiration dates on sterile fluids often reflect conservative commercial stability filings rather than chemical degradation; discarding stock under automatic FIFO rules destroys usable emergency supply days before regulators grant 12-month expiry extensions.
- **PROOF:** Oct 2024 Hurricane Helene Baxter IV Disruption (Virginia Dept. of Health Clinician Letter #3, Oct 29, 2024): Baxter obtained Oct 28, 2024 FDA authorization extending expiry by up to 12 months (24 months total) on 50+ IV and irrigation codes alongside CDC HAN conservation and compounding guidance. ([source](https://www.vdh.virginia.gov/clinicians/clinician-letters/disruption-in-production-of-intravenous-iv-fluid-due-to-impacts-from-hurricane-helene-update-3/))

## Tier A — Empirical Failure Modes & Postmortems (34)

### `PROC-127` — bidder_entry_shortlisting (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:python_math_sim`)
- **DON'T:** DO NOT open complex, moderately specified RFPs to unrestricted bidder entry on the assumption that maximizing bidder count lowers final cost
- **WHEN:** Complex custom tenders where preparing an accurate cost estimate requires substantial upfront engineering expense and unqualified low-ballers are free to participate
- **WHY:** Qualified suppliers anticipate that unqualified low-ballers will underprice flawed specs to win the award; facing negative expected returns on costly bid engineering, top-tier firms rationally refuse to bid at all, leaving the buyer with an adverse pool of opportunistic low-ballers.
- **PROOF:** Tadelis (2012, International Journal of Industrial Organization 30:297-302, Section 3, p. 300): demonstrates why sophisticated private procurers restrict entry to 'invited bidders' shortlists rather than open tenders to preserve qualified contractors' bid-preparation ROI. ([source](https://faculty.haas.berkeley.edu/stadelis/Pub_Proc_Des.pdf))

### `PROC-112` — per_core_licensing_floors (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER deploy low-core-count high-clock dual-socket servers under per-core hypervisor licensing without modeling the 16-core-per-socket billing floor.
- **WHEN:** When sizing bare-metal hosts for single-thread-optimized VPS workloads using 8-core or 12-core CPUs under per-core licensing.
- **WHY:** Per-physical-core subscriptions enforce a minimum 16-core floor per CPU socket, so a dual-socket server with 8-core processors pays for 32 licensed cores while only monetizing 16 physical cores—instantly doubling hypervisor software cost per sellable vCPU.
- **PROOF:** Broadcom's VMware Cloud Foundation (VCF) and vSphere Foundation (VVF) per-core subscription rules enforce a strict 16-core-per-CPU minimum floor regardless of actual socket core count, alongside reported 72-core minimum order controversies that priced smaller deployments out. ([source](https://getuniqcli.com/news/vmware-broadcom-pricing-audits-2026))

### `PROC-118` — asymmetric_loss_leverage (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER calibrate your business interruption risk to the upstream component supplier's own direct revenue exposure.
- **WHEN:** Evaluating supplier financial skin-in-the-game, force-majeure liability caps, and disruption severity
- **WHY:** A component vendor's insured loss on low-ASP silicon is orders of magnitude smaller than the downstream OEM's lost system revenue; contractual damages against the vendor cannot cover the OEM's market-share collapse.
- **PROOF:** March 2000 Philips Albuquerque Fab Fire (Stratrix): Philips lost only ~$40 million in revenue from a minor fire damaging 8 wafer trays, whereas single-sourced Ericsson fell ~7 million phones short and exited standalone handsets while dual-sourced Nokia lost zero phones. ([source](https://www.stratrix.com/vertical-integration/ericsson-philips-fab-fire))

### `PROC-142` — tariff_customs_bom_exposure (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER lock a domestic final-assembly ("last-screw") BOM relying on imported components and subassemblies without modeling tariff duties against finished-goods exemptions.
- **WHEN:** When importing discrete electronics, bare PCBs, and subassemblies for domestic final kitting or system integration while overseas competitors ship fully assembled SKUs.
- **WHY:** Component-level tariff schedules levy 25% duties on individual BOM parts and assembly tools while giving finished consumer electronics a free pass, inverting landed unit costs and forcing domestic integrators either to offshore final assembly or absorb fatal margin losses.
- **PROOF:** Bunnie Huang's June 19, 2018 analysis of USTR List 1 & List 2 25% tariffs (effective July 6, 2018) showed duties taxing imported PCBs, LEDs, capacitors, resistors, and tools (impacting Chibitronics' incoming container) while exempting finished cellular phones and TVs. ([source](https://www.bunniestudios.com/blog/category/the-factory-floor/page/2/))

### `PROC-148` — ofac_ip_geolocation_silo_failure (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT rely on customer self-reported country fields while leaving security/fraud IP geolocation logs disconnected from OFAC sanctions blocking
- **WHEN:** Storing user IP geolocation for cybersecurity or anti-fraud while onboarding online accounts via user-declared country strings
- **WHY:** Siloing IP telemetry inside security logs does not shield compliance: OFAC imputes knowledge of every IP address the company collects anywhere in its stack, creating strict liability and forfeiting voluntary-self-disclosure mitigation when breaches surface.
- **PROOF:** In its Dec 30, 2020 settlement with BitGo, Inc. ($93,380/$98,830 settlement vs. >$53M statutory maximum due to no voluntary self-disclosure), OFAC found BitGo had "reason to know" users were in Crimea, Cuba, Iran, Sudan, and Syria across 183 transactions ($9,127.79) because BitGo logged IP geolocation for account security while relying only on self-reported location since April 2018. ([source](https://www.legal500.com/intelligence/united-states/international-law/recent-ofac-settlement-highlights-need-to-consider-ip-address-geolocation-data))

### `PROC-028` — saas_automation_unbundling_pricing (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER build core operational workflows on a SaaS vendor's bundled automation features without contractual protection against future per-event metering.
- **WHEN:** When adopting enterprise SaaS platforms (such as Atlassian) that include zero-cost workflow automation hooks at initial purchase.
- **WHY:** Once business processes depend on the vendor's proprietary workflow triggers, the vendor can unbundle and meter execution—such as introducing a "serverless event" fee—slapping $5k-$10k surcharges on small firms and six-figure markups on enterprise accounts for a previously free capability.
- **PROOF:** Atlassian introducing a "serverless event" fee on existing workflow automation tasks, adding $5k-$10k markups for small companies and six-figure increases for enterprise customers. ([source](https://news.ycombinator.com/item?id=44203494))

### `PROC-029` — k8s_provider_extension_lockin (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER assume Kubernetes workloads remain portable across cloud vendors once manifests depend on provider-specific StorageClass, CNI, or CSI configurations.
- **WHEN:** When procuring managed Kubernetes (EKS, AKS, GKE) or bare kubeadm clusters under the assumption that standard K8s APIs guarantee vendor portability.
- **WHY:** Base Kubernetes API parity across kubeadm, EKS, AKS, and GKE stops at core scheduling primitives; as soon as workloads encode hard dependencies on StorageClass settings for PVCs, custom CNIs, or CSIs, deployments bind tightly to the host provider's storage and networking substrate.
- **PROOF:** Practitioner comparison of bare kubeadm vs. EKS, AKS, and GKE demonstrating base-API portability collapses upon StorageClass PVC, CNI, and CSI dependencies. ([source](https://news.ycombinator.com/item?id=36571951))

### `PROC-030` — linux_host_kernel_vdso_mismatch (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT treat container userlands as host-OS agnostic when migrating production workloads between distinct Linux distributions or appliance kernels.
- **WHEN:** When switching host OS vendors (such as RHEL to Ubuntu) or deploying modern TLS/crypto userlands onto stripped vendor or niche OS kernels.
- **WHY:** Containers still execute against the host kernel ABI: switching between RHEL and Ubuntu causes VDSO mismatches that trigger severe performance regressions with or without containers, while appliance kernels like Synology omit syscalls required by current OpenSSL and Devuan kernels can trigger undiagnosed segfaults.
- **PROOF:** Practitioner reports of severe VDSO-mismatch performance regressions switching between RHEL and Ubuntu, missing OpenSSL syscalls on Synology kernels, and kernel segfaults on Devuan. ([source](https://news.ycombinator.com/item?id=36571951))

### `PROC-031` — capital_equipment_os_software_lockin (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER procure high-value industrial or lab hardware controlled by OS-locked vendor software without verifying a reproducible, standalone OS and license rebuild path.
- **WHEN:** When purchasing specialized capital equipment (e.g., $250,000 hardware) bundled with proprietary control software tied to one specific Windows or enterprise Linux build.
- **WHY:** Fragile vendor-locked control suites rely on undocumented host state and exact boot/UI sequences; if the software cannot be cleanly reinstalled, a single shared controller laptop becomes an irreplaceable point of failure where any OS corruption or update risks stranding $250,000 hardware.
- **PROOF:** Practitioner case of proprietary $$$ control software driving $250,000 equipment where teams had to dedicate and restrict a single shared laptop because its OS install was irreplaceable. ([source](https://news.ycombinator.com/item?id=36571951))

### `PROC-032` — lowest_common_denominator_abstraction (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT engineer lowest-common-denominator abstraction layers across multiple database or cloud vendors unless multi-vendor execution is an explicit current requirement.
- **WHEN:** When designing application persistence or infrastructure layers primarily as a hedge against hypothetical future vendor switching.
- **WHY:** Targeting simultaneous compatibility (e.g., MySQL, PostgreSQL, SQLite, Oracle, and SQL Server) strips away vendor-native features down to the lowest common denominator, degrading capability today while still requiring substantial migration engineering if an actual switch ever occurs.
- **PROOF:** Practitioner analysis of cross-DBMS abstraction layers (MySQL/PostgreSQL/SQLite/Oracle/SQL Server) losing native capabilities while still failing to make an actual database switch low-effort. ([source](https://news.ycombinator.com/item?id=15400873))

### `PROC-033` — active_multicloud_vs_portable_app (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER run live active multi-cloud deployments spanning separate providers solely to mitigate vendor lock-in risk.
- **WHEN:** When choosing between active multi-cloud clustering (e.g., spanning AWS, GCP, and Azure) versus portable single-cloud architecture for exit optionality.
- **WHY:** Cross-cloud clusters introduce severe inter-provider network latency, force complex custom load-balancing and routing logic, and double operational administration, whereas designing an application to be easily moved between single clouds achieves lock-in protection at an order of magnitude lower cost.
- **PROOF:** Practitioner dissection of multi-cloud architecture showing cross-cloud latency spikes, extra routing/LB complexity, and 2x administration burden compared to portable single-cloud design. ([source](https://news.ycombinator.com/item?id=15400873))

### `PROC-034` — local_cloud_emulator_parity_trap (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT treat local open-source cloud emulators as behavioral substitutes for managed cloud services when validating vendor-decoupled serverless applications.
- **WHEN:** When running integration tests or local development against open-source AWS service clones such as dynalite or fake-s3.
- **WHY:** Third-party emulators like dynalite and fake-s3 diverge from production AWS DynamoDB and S3 behavior on subtle API semantics and edge cases, producing green local tests that mask incompatibilities and break against the real managed vendor service.
- **PROOF:** Practitioner report that local AWS stand-ins dynalite and fake-s3 failed to behave like the actual AWS DynamoDB and S3 services in real usage. ([source](https://news.ycombinator.com/item?id=19727218))

### `PROC-037` — observability_dashboard_export_illusion (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER accept a vendor's raw data or dashboard JSON export capability as evidence of low switching costs in observability procurement.
- **WHEN:** When assessing exit portability for monitoring platforms (e.g., migrating from Datadog to open-source stacks like Grafana).
- **WHY:** Observability lock-in sits in the interpretation and display layer rather than ingestion: proprietary query languages lack a 1:1 translation to Grafana, and dashboard hierarchies and visualization widgets are incompatible, forcing full manual re-authoring despite export support.
- **PROOF:** Practitioner analysis of Datadog-to-Grafana migration showing Datadog's export capability cannot be ported directly due to non-1:1 query languages and incompatible dashboard/visualization models. ([source](https://news.ycombinator.com/item?id=38086082))

### `PROC-038` — opaque_flexible_pricing_shell_game (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT accept "flexible" multi-dimensional enterprise vendor pricing structures at face value without modeling real workload peaks across all metered billing axes.
- **WHEN:** When negotiating observability or SaaS contracts below whale-tier spend leverage where vendors offer custom "flexible" pricing tiers.
- **WHY:** Without whale-level spend leverage, vendors refuse genuine price concessions and instead deploy complex multi-variable billing models where apparent flexibility on one axis is clawed back on secondary usage meters, resulting in nearly identical total spend.
- **PROOF:** Practitioner account of observability vendor contract negotiations where non-whale customers received no real price flexibility and "flexible pricing" converged to the same bill via complicated billing mechanics. ([source](https://news.ycombinator.com/item?id=38086082))

### `PROC-039` — iac_terraform_portability_myth (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT rely on Infrastructure-as-Code tools like Terraform as a sufficient safeguard against cloud or observability vendor lock-in.
- **WHEN:** When justifying proprietary vendor integrations on the grounds that Terraform scripts make infrastructure reproducible and portable.
- **WHY:** Terraform codifies resource provisioning against a single provider's APIs; it does not abstract or migrate application-layer dependencies, proprietary query semantics, or behavioral details, still requiring heavy application-layer re-engineering during a vendor exit.
- **PROOF:** Practitioner observability lock-in postmortem noting Terraform only manages provisioning with code and fails to solve application-layer migration between providers. ([source](https://news.ycombinator.com/item?id=38086082))

### `PROC-070` — enterprise_software_rfp_requirements (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT include generic commodity workflows (e.g., "create a sales order") in an enterprise software RFP; include only differentiating requirements with exact field-level capture details.
- **WHEN:** When authoring business requirements for an ERP, CRM, or HCM vendor RFP to distinguish between competing systems.
- **WHY:** Every mainstream ERP system handles commodity workflows and will mark them "Yes", flooding the scorecard with undifferentiated positive responses while obscuring whether the software can capture your organization's unique operational data and edge cases.
- **PROOF:** Eric Kimberling (Third Stage Consulting, "How to Manage a Software Vendor RFP Process") warning that generic requirements like "create a sales order" fail to differentiate ERP systems because every platform covers commodity functions. ([source](https://www.youtube.com/watch?v=0aLhz2snrSQ))

### `PROC-073` — enterprise_software_vendor_demos (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER let enterprise software vendors run an unscripted "bells and whistles" sales pitch during RFP demos; mandate scripted day-in-the-life operational scenarios tailored to your business.
- **WHEN:** When scheduling and running product demonstrations with shortlisted ERP, CRM, or HCM vendors during an RFP cycle.
- **WHY:** Open-ended vendor demos spotlight polished UI strengths while steering away from broken end-to-end transitions, preventing buyers from catching inflated written RFP coverage claims before contract award.
- **PROOF:** Eric Kimberling (Third Stage Consulting, "How to Manage a Software Vendor RFP Process") advising buyers to replace standard vendor sales demos with specific day-in-the-life scenarios to validate written RFP claims. ([source](https://www.youtube.com/watch?v=0aLhz2snrSQ))

### `PROC-075` — enterprise_software_risk_audit (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT sign off on a software evaluation that uncovers zero weaknesses or gaps in your leading candidate—even if your organization is already leaning heavily toward Vendor A.
- **WHEN:** When conducting final vendor due diligence or validating a pre-favored ERP/SI selection prior to contract execution.
- **WHY:** Every enterprise system has functional blind spots; failing to surface weaknesses means you relied on biased vendor inputs, leaving you unprepared for the exact gaps that drive budget overruns and schedule delays during implementation.
- **PROOF:** Eric Kimberling (Third Stage Consulting, "How to Manage a Software Vendor RFP Process") noting that when clients pre-favor Vendor A and find no weaknesses, it signals a shallow, biased evaluation that blinds them to implementation risks. ([source](https://www.youtube.com/watch?v=0aLhz2snrSQ))

### `PROC-076` — system_integrator_tco_analysis (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT compare system integrator (SI) or vendor implementation quotes on headline price without normalizing underlying assumptions and adding excluded buyer-side workstreams (data migration, data cleansing, OCM, BPI).
- **WHEN:** When building a Total Cost of Ownership (TCO) comparison across bids from software vendors, third-party resellers, and system integrators.
- **WHY:** SI bids assume best-case timelines and silently shift heavy workstreams like data cleansing, migration, organizational change management, and process improvement onto the buyer, causing unnormalized TCO models to grossly understate real project spend.
- **PROOF:** Eric Kimberling (Third Stage Consulting, "How to Manage a Software Vendor RFP Process") warning that SI proposals use rose-colored assumptions and routinely exclude data migration, data cleansing, organizational change management, and business process improvement from TCO. ([source](https://www.youtube.com/watch?v=0aLhz2snrSQ))

### `PROC-095` — retail_otif_chargeback_math (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER price big-box wholesale accounts on thin 3%–5% net margins without modeling early-delivery and COGS-based OTIF deductions into gross-to-net revenue
- **WHEN:** When shipping into big-box retail distribution centers operating strict Must-Arrive-By-Date (MABD) windows
- **WHY:** OTIF fines penalize early trucks just as severely as late ones and compute the 3% penalty on total COGS rather than vendor net profit, deducting lump sums directly from accounts receivable remittances and forcing dispute proof onto understaffed supplier back offices.
- **PROOF:** Walmart's OTIF (~98% delivery target) and SQEP programs assess an automatic 3% chargeback on Cost of Goods Sold per non-compliant case (historically bundled into quarterly HighRadius/APDP deductions), contributing to average retail vendor compliance losses of 1%–5% (up to ~6%) of gross invoice value. ([source](https://www.daserv.com/top-5-walmart-retail-chargebacks/))

### `PROC-098` — distributor_deduction_asymmetry (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT sign broadline wholesale distribution agreements lacking explicit audit rights, late-payment invalidation of prompt-pay discounts, and strict chargeback dispute deadlines
- **WHEN:** When an emerging CPG brand scales through consolidated national wholesale distributors
- **WHY:** Distributors offset thin distribution spreads by automatically deducting unilateral shortage/spoilage claims and unearned early-pay discounts from remittances, turning nominal top-line growth into negative net cash contribution for smaller vendors.
- **PROOF:** A class-action lawsuit by NYSM Organics and individual litigation by Omaha Industries against United Natural Foods, Inc. (UNFI) allege systematic deduction of hundreds of thousands of dollars in disputed chargebacks and taking prompt-pay discounts even on late remittances. ([source](https://www.newhope.com/industry-news/massachusetts-organic-food-supplier-accuses-unfi-deceptive-practices-breach-of-contract))

### `PROC-103` — fedramp_ato_cash_burn (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT commit venture runway to a standalone FedRAMP Moderate authorization or hire a federal GTM sales team before locking in an agency sponsor or inheriting a pre-certified GovCloud PaaS boundary.
- **WHEN:** When an early-stage B2B SaaS vendor targets federal civilian or DoD cloud deployments requiring a FedRAMP Moderate Authority to Operate (ATO) and 3PAO audit.
- **WHY:** Federal buyers rarely sign contracts until an ATO is secured, yet finding a sponsor takes 3-12+ months and the full authorization runs 18-24 months while pulling 2-4 senior engineers off product for GovCloud re-architecture, exhausting Seed/Series A runway before the first federal dollar arrives.
- **PROOF:** GAO data and industry postmortems show first-time FedRAMP Moderate authorization costs $800,000 to $3.7 million all-in (including $150k-$400k+ 3PAO audits and $200k-$500k advisory) across 18 to 24 months. ([source](https://medium.com/@gutweinr/the-real-cost-of-fedramp-what-vendors-wont-tell-you-f15aaa111ac4))

### `PROC-104` — fedramp_scr_velocity_freeze (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER deploy commercial multi-tenant SaaS architectures or rapid CI/CD dependency changes inside a FedRAMP-authorized boundary without isolating a separate commercial release track.
- **WHEN:** When a SaaS startup achieves a FedRAMP ATO and attempts to keep shipping daily product updates, infrastructure refactors, or third-party cloud dependencies across a unified codebase.
- **WHY:** Post-ATO Continuous Monitoring mandates monthly vulnerability scans, strict POA&M remediation, and formal Significant Change Requests (SCRs) for major architectural or dependency updates—freezing production releases for months pending PMO/agency review and killing commercial product-market velocity.
- **PROOF:** FedRAMP Continuous Monitoring imposes $100,000-$500,000+ per year in ongoing scans, annual 3PAO assessments, and Significant Change Request (SCR) reviews that stall architectural or dependency updates for months post-ATO. ([source](https://38northsecurity.com/article/understanding-fedramp-certification-cost-a-breakdown-of-expenses-and-tips-to-reduce-expenses/))

### `PROC-115` — deep_tier_dependency (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER assume dual-sourcing Tier-1 module vendors eliminates single-point failure without mapping Tier-3 and Tier-4 wafer fab provenance.
- **WHEN:** Certifying supplier redundancy across competing Tier-1 subassembly or ECU manufacturers
- **WHY:** Independent Tier-1 suppliers routinely procure identical microcontroller families from the exact same Tier-3/4 fab; box-level dual-sourcing creates a false sense of security that collapses simultaneously when that single fab goes dark.
- **PROOF:** March 19, 2021 Renesas Naka N3 Fire (EcoComityChain / KPMG 2021 analysis): Renesas held ~30% of global automotive MCUs with zero dual-source qualification at Tier 3–4 for critical MCU nodes, causing a 3+ month restart and contributing to $210B in 2021 auto losses. ([source](https://www.ecocomitychain.ai/resources/renesas-case/))

### `PROC-120` — risk_sharing_outsourcing (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER outsource unproven core technology to risk-sharing Tier-1 suppliers without embedded on-site engineering managers and direct oversight.
- **WHEN:** Structuring "risk-sharing" Tier-1 development contracts for novel aerospace, defense, or complex hardware architectures
- **WHY:** Risk-sharing contracts without embedded buyer oversight incentivize Tier-1 vendors to mask technical failures and ship incomplete subassemblies, forcing catastrophic out-of-sequence rework and emergency vertical re-integration at the buyer's expense.
- **PROOF:** Boeing 787 Dreamliner Outsourcing Postmortem (EXSYN / YaleGlobal): Boeing outsourced 65% of the airframe (vs. 52% at Airbus) including unproven composite fuselages at Vought Aerostructures without Toyota-style embedded managers, suffering 5 major delays (33+ months, ~3 years late) and buying out Vought's plant. ([source](https://www.exsyn.com/blog/learn-from-boeing-787-production-troubles))

### `PROC-134` — epc_lump_sum_contracting (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT execute owner-demanded schedule acceleration on a fixed-price megaproject when weekly cash burn exceeds monthly owner progress payments without binding funding amendments
- **WHEN:** When an EPC owner demands schedule ramp-up or out-of-sequence acceleration while disputing change-order funding on a mega-project
- **WHY:** Ramping craft headcount to hit owner milestones locks in weekly payroll burn exceeding $40M/week while owner progress payments remain capped at original baseline rates, rapidly exhausting contractor equity and forcing Chapter 11 exit to shed the joint venture.
- **PROOF:** Zachry Group Ch. 11 (S.D. Tex., May 21, 2024; ENR May 23, 2024): leading the ~$10B-$10.5B Golden Pass LNG expansion in Sabine Pass, TX (70% QatarEnergy / 30% ExxonMobil), Zachry incurred >$40M/week in payroll and vendor burn while receiving only ~$70M/month from the owner amid a >$2.4B mid-2022 funding gap for owner-demanded acceleration, draining >$1B of Zachry capital before bankruptcy filing for Zachry and 20 subsidiaries. ([source](https://www.enr.com/articles/58703-zachry-details-big-texas-lng-project-woes-in-suit-against-owners-qatar-energy-exxonmobil))

### `PROC-137` — packaging_fulfillment_bom (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER omit packaging inserts, serial-number labels, user manuals, or export master cartons from the initial production BOM and lead-time critical path.
- **WHEN:** When locking the electronics PCBA BOM for a crowdfunded or seed-stage hardware run while deferring printed inserts and outer cartons as late-stage graphics tasks.
- **WHY:** Individual retail boxes cannot ship safely without export master cartons and regulatory inserts, so missing a ten-cent printed leaflet or carton strands completed PCBA inventory on the dock and freezes working capital for weeks.
- **PROOF:** Bunnie Huang's Shenzhen BOM postmortem (2013) documents hardware startups leaving $100,000+ of finished electronics idling unpaid in factory warehouses because user manuals, box art, or master cartons were omitted from initial BOM ordering. ([source](https://www.bunniestudios.com/blog/the-factory-floor-part-1-of-4the-quotation-or-how-to-make-a-bom/))

### `PROC-138` — inventory_po_exposure (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER commit to tens of millions in non-cancelable China raw inventory against retail POs in a one-off consumer hardware model without a liquid margin buffer.
- **WHEN:** When scaling retail distribution (Best Buy, carrier, or big-box channels) for a commoditizing one-off hardware SKU backed by long-lead China component commitments.
- **WHY:** Macro downturns or rival launches cancel downstream retail demand overnight while factory component obligations remain non-cancelable, stranding tens of millions in raw stock that must be liquidated below cost via wholesale dump channels.
- **PROOF:** Jawbone CEO Hosain Rahman (Sequoia Crucible Moments) disclosed 2M open retail POs vanishing in 2008 while holding $50M–$60M in non-cancelable China raw inventory; CB Insights (2017) notes Jawbone burned $929.9M in funding before liquidating in July 2017. ([source](https://www.cbinsights.com/research/report/hardware-startups-failure-success/))

### `PROC-143` — bis_denial_order_servicing_extraterritoriality (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT supply, finance, or service any item of any origin for a Denied Party or its agent affiliates if any EAR-controlled tool or part is used
- **WHEN:** Fulfilling pre-existing orders, maintenance contracts, or affiliate transactions after a counterparty or parent enters a BIS Denial Order
- **WHY:** Denial Orders prohibit non-U.S. and U.S. firms alike from servicing even non-U.S.-origin equipment if any EAR-controlled part, software, or test gear touches the service, and sweep in unlisted subsidiaries whenever they act on behalf of the named denied entities.
- **PROOF:** Per Covington & Burling's April 20, 2018 analysis of the ZTE Denial Order (effective April 15, 2018), standard BIS Denial Orders bar both U.S. and non-U.S. persons from servicing (installing, maintaining, repairing, modifying, testing) any item owned/controlled by the denied party using any EAR-exported item, with civil penalties of $295,141 per violation or 2x transaction value and criminal penalties up to $1M or 20 years imprisonment. ([source](https://www.cov.com/-/media/files/corporate/publications/2018/04/department_of_commerce_activates_denial_order_against_chinese_telecommunications_company_zte.pdf))

### `PROC-147` — ofac_downstream_recipient_telemetry_screening (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER restrict IP geolocation and email TLD sanctions screening to direct B2B merchant clients while excluding downstream payout or reward recipients
- **WHEN:** Operating B2B2C digital payout, gift-card, or instant-payment platforms that collect end-recipient IP addresses or email domains during delivery
- **WHY:** OFAC treats unscreened IP and top-level-domain metadata already in a firm's possession as constructive "reason to know" of sanctioned-jurisdiction nexus, converting routine downstream reward redemptions into thousands of per-transaction sanctions violations.
- **PROOF:** On Sept 30, 2022, OFAC fined Tango Card, Inc. $116,048 (after voluntary self-disclosure; statutory max $9,168,949,062) because between Sept 2016 and Sept 2021 it screened merchant clients but failed to block reward recipients with Cuba, Iran, Syria, North Korea, or Crimea IP addresses or .ir/.cu email TLDs across 27,720 cards ($386,828). ([source](https://www.paulweiss.com/insights/client-memos/ofac-enforcement-action-again-highlights-the-importance-of-ip-address-blocking-ofac-also-issues-guidance-for-instant-payments-industry))

### `PROC-150` — uflpa_subtier_component_and_third_country_detention (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT treat non-China country-of-origin declarations or Tier-1 factory audits outside Xinjiang as insulation against UFLPA port detentions
- **WHEN:** Sourcing electronics, motors, drones, or automotive sub-assemblies through third-country assembly hubs or Tier-1 suppliers outside Xinjiang
- **WHY:** CBP targets lower-value sub-components and third-country re-exports containing upstream Chinese inputs; without bill-of-materials tracing to raw mine/farm level across hundreds of parts, importers cannot meet the statutory evidentiary bar and suffer indefinite port holds or exclusion.
- **PROOF:** In 2024 CBP enforcement (Jan–Nov 2024), 70 of 107 UFLPA Entity List entities were located outside Xinjiang, Electronics detentions reached 2,173 shipments, Automotive/Aerospace detentions surged 1,579.7% (59 to 991, spiking to 523 in Nov 2024), and declared origins shifted toward India, Thailand, and "other" hubs (e.g., Singapore) while denials hit 48% due to unmapped multi-tier sub-components like motor parts. ([source](https://www.millerchevalier.com/publication/trade-compliance-flash-uflpa-enforcement-2024-year-review))

### `PROC-152` — uflpa_entity_list_injunction_asymmetry (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT count on federal court injunctions to rapidly unblock UFLPA Entity List imports even when FLETF's public listing notice omits factual details
- **WHEN:** Challenging a UFLPA Entity List designation or CBP exclusion order in the Court of International Trade to restore U.S. market access
- **WHY:** Even where an agency's failure to disclose the confidential basis excuses administrative exhaustion, the underlying confidential informant record can defeat preliminary injunctive relief on the merits, leaving the supplier blacklisted throughout multi-year delisting proceedings.
- **PROOF:** In Ninestar Corp. v. United States (CIT, filed Nov 2023 after June 2023 UFLPA listing), Judge Katzmann excused administrative exhaustion under 28 U.S.C. § 2637(d) because FLETF gave only a near-verbatim statutory recitation, yet still denied a preliminary injunction after the government produced confidential informant evidence of XUAR labor transfers in the Public Administrative Record. ([source](https://lawreview.uchicago.edu/online-archive/future-forced-labor-enforcing-uflpa-wake-ninestar-corp-v-united-states))

### `PROC-154` — eu_cadmium_cable_alloy_seizure (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT allow sub-tier cable, plastic, or alloy suppliers to ship unverified batches into EU warehouses under the assumption low user-contact excuses cadmium limits
- **WHEN:** Clearing bulk electronics or consumer accessories through EU entry hubs with subcontracted PVC cables, connectors, or metal alloys
- **WHY:** EU environmental and REACH limits (0.01% cadmium by weight) are enforced at customs irrespective of direct dermal exposure risk, stranding entire regional distribution hubs and requiring physical disassembly and component rework across millions of units.
- **PROOF:** In December 2001, Dutch authorities blocked >1.3 million Sony PlayStation (PS one) consoles and 800,000 accessories in a Netherlands warehouse after peripheral cables tested at 3x to 20x the EU 0.01% by-weight cadmium limit, forcing Sony to halt shipments and replace cables across inventory despite arguing no direct user health risk; similarly, EU Safety Gate Alert SR/03796/26 (2026) withdrew necklace V48677314 for 81.3% cadmium under REACH. ([source](https://www.cnet.com/culture/sony-swaps-playstation-one-cables/))

### `PROC-117` — vendor_incident_reporting (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** NEVER accept a supplier's optimistic "one-week delay" assessment after a cleanroom incident without sending your own engineers on site.
- **WHEN:** Receiving an informal initial outage update from a critical component supplier after a fire, flood, or contamination event
- **WHY:** Suppliers systematically understate cleanroom contamination early to avoid panicking customers; by the time they revise a "one-week" estimate to months, rival buyers who inspected first have already locked up all global spare capacity.
- **PROOF:** March 17, 2000 Philips Albuquerque Fire (Navo24 / Sheffi & Hau Lee case): Philips phoned on March 20 claiming a 1-week delay; Nokia sent two engineers who saw cleanrooms needed weeks and bought out Japan/U.S. stock, while Ericsson believed the 1-week claim and lost months of output. ([source](https://navo24.com/blog/supply-chain-resilience-what-nokia-had-and-ericsson-lacked/))

## Tier B — Behavioral, Cognitive & Social Mechanics (3)

### `PROC-079` — supplier_relationship_leverage (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT dismiss a supplier's verified upstream cost pressures ("we can't help that, absorb the cost"); trade operational concessions like partial shipments or extended lead times to preserve unit pricing.
- **WHEN:** When an incumbent supplier raises verified fuel, labor, or capacity constraints during contract price negotiations.
- **WHY:** Refusing to adjust non-price operational levers forces unmitigated margin compression onto the supplier, which destroys goodwill and pushes your account to the back of the queue for priority capacity, crisis allocation, and flexible payment terms.
- **PROOF:** 10 Min For Supply Chain ("Purchasing Negotiation Skills : Do's & Don'ts") role-play on fuel and labor cost pressures, warning that forcing raw cost absorption forfeits priority capacity, crisis support, and extended payment terms. ([source](https://www.youtube.com/watch?v=Dv5JAR1sgaU))

### `PROC-093` — negotiation_timing_leverage (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT initiate supplier negotiations immediately when simply waiting and doing nothing will improve your bargaining position.
- **WHEN:** When market conditions, internal demand timelines, or external shifts are moving in your favor if engagement is deferred.
- **WHY:** Bargaining prematurely locks your team into weaker initial leverage and invites unnecessary concessions, whereas passive waiting naturally strengthens your position before any offer is exchanged.
- **PROOF:** Zerite Network ('How to apply COMMERCIAL NEGOTIATION to procurement and supply'), citing Lewicki, Saunders, Barry, and Minton ('Essentials of Negotiation'), advises avoiding negotiation whenever waiting and doing nothing will improve your position. ([source](https://www.youtube.com/watch?v=w1-vDBvqudM))

### `PROC-153` — eu_rohs_homogeneous_material_solder_limit (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** NEVER assess EU RoHS lead-in-solder compliance by whole-product weight or accept tier-1 BOM attestations without homogeneous-material lab testing
- **WHEN:** Contract-manufacturing consumer electronics, lighting, or small appliances for EU import using subcontracted PCB assembly lines
- **WHY:** RoHS thresholds apply strictly per homogeneous material rather than total device mass, so a sub-tier assembly shop substituting cheaper Sn-Pb solder on a single board triggers immediate EU border rejection and cross-border Safety Gate marketplace delisting.
- **PROOF:** In EU Safety Gate Alert SR/03947/26 (published Dec 28, 2026; border rejection effective Dec 14, 2026), Swedish authorities rejected China-made USB projector G303 at the border under RoHS 2 because its solder contained up to 27% lead by weight—270x the 0.1% per-homogeneous-material limit—propagating alerts across EU member states and online marketplaces. ([source](https://walsay.com/eu-safety-gate-lead-cadmium-dec28-en/))
