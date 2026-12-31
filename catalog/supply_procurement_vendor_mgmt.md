# Procurement, Outsourcing & Vendor Management — Negative-Space Constraints (`27` verified)

> Boeing 787 outsourcing hollowing, vendor lock-in, change-order lowballing & counterfeit parts  
> **Compressed constraints:** `27` | **Back to:** [README.md](../README.md)

## Tier S — Hard Laws, Proofs, Filings, Recalls, Exploits & Precedents (6)

### `PROC-001` — contract_supplement_qa
- **DON'T:** Do not accept or distribute contract-manufactured "extreme" pre-workout blends without independent finished-lot chromatographic screening (LC-MS/GC-MS) for undeclared synthetic amines like DMAA.
- **WHEN (Context/Regime):** White-labeling or distributing flavored pre-workout supplement powders produced by third-party blenders or ingredient brokers.
- **WHY IT BREAKS:** Gray-market premixes and contract blenders can spike formulations with synthetic DMAA to simulate high potency without declaring it on the batch sheet, exposing the label-holding distributor to FDA recall liability once independent testing detects the hidden amine.
- **PROOF:** FDA Food Recall (Not Yet Classified): Advanced Nutritional Supplements LLC had to recall United Nutra Superior Formulations Pre-Formance Black Extreme Preworkout powder (390 gm, UPC 725272730843) after testing revealed undeclared DMAA absent from the product label. ([source](https://www.accessdata.fda.gov/scripts/ires/index.cfm?Product=N/A))

### `PROC-002` — cross_border_additive_compliance
- **DON'T:** Do NOT import foreign snack pellets (such as sago fryums) into the United States relying on country-of-origin food-color approvals when they contain Carmoisine (CI 14720 / Acid Red 14 / Ext D&C Red 10).
- **WHEN (Context/Regime):** Importing brightly colored extruded or fried ethnic snacks in retail bags and wholesale cases for US distribution.
- **WHY IT BREAKS:** Carmoisine (CI 14720 / Acid Red 14) is permitted in certain overseas jurisdictions but is a nonpermitted, uncertified color additive in US food; unlike mere label omissions that might be stickered, a banned colorant legally adulterates the entire imported lot and forces a Class II recall.
- **PROOF:** FDA Food Recall H-0291-2027 (Class II): United Trading Inc. recalled 20x14oz wholesale cases of "Gazab Sago Fryums" (UPC 841970020267) because the snacks contained the undeclared, nonpermitted color additive Carmoisine (CI 14720, formerly certifiable as Ext D&C Red 10, also known as Acid Red 14). ([source](https://www.accessdata.fda.gov/scripts/ires/index.cfm?Product=H-0291-2027))

### `PROC-003` — import_lot_qa_testing
- **DON'T:** Do not release imported single-origin frozen produce lots into U.S. distribution solely on exporter paperwork without lot-level analytical screening for non-U.S.-aligned agrochemicals like chlorfenapyr and lufenuron.
- **WHEN (Context/Regime):** Sourcing frozen vegetables across agricultural jurisdictions with different pesticide registrations and Maximum Residue Limits (MRLs) before packing into master cases.
- **WHY IT BREAKS:** Foreign growers may apply insecticides that have zero or strictly lower U.S. commodity tolerances; without pre-release multi-residue testing against destination MRLs, non-compliant lots are packed into multi-bag cases and shipped downstream before detection.
- **PROOF:** FDA Food Recall H-0242-2027 (Class III): Distributed by J.R. Simplot Company (Boise, ID) under SIMPLOT GLOBAL FOOD LLC, Simplot Simple Goodness Whole Edamame (Product of China) had to be recalled after finished frozen 15 lb cases tested above tolerance for chlorfenapyr and lufenuron. ([source](https://www.accessdata.fda.gov/scripts/ires/index.cfm?Product=H-0242-2027))

### `PROC-004` — multi_phase_sku_adulteration_qa
- **DON'T:** Do not market or retail split AM/PM multi-tablet supplement regimens under a single box without independently assaying both the AM and PM tablet matrices for distinct hidden pharmaceutical or toxic adulterants.
- **WHEN (Context/Regime):** Sourcing or distributing dual-phase (AM/PM) weight-loss kits packaged together under one SKU and unified dosage instructions.
- **WHY IT BREAKS:** Split dosing lets adulterators hide completely different chemical hazards in separate pill batches (an SSRI in morning pills and a lethal mitochondrial uncoupler in bedtime pills); testing only one pill type misses the second Class I hazard while consumers following the box directions ingest both daily.
- **PROOF:** FDA Food Recall H-0228-2027 (Class I): Lipofit Extreme Fat Burner 2.0 (60 tablets/box, Ana Salazar Modela Tu Cuerpo, directing 1 AM tablet in the morning and 1 PM tablet before bedtime) concealed fluoxetine in the AM tablets and 2,4-dinitrophenol in the PM tablets, neither listed on the label. ([source](https://www.accessdata.fda.gov/scripts/ires/index.cfm?Product=H-0228-2027))

### `PROC-005` — procurement_auction_design
- **DON'T:** Do not use a minimum bid-count cancellation requirement (canceling unless two or more bids are received) instead of a reserve price in procurement auctions when supplier entry costs are high or signals are informative.
- **WHEN (Context/Regime):** Structuring government or enterprise first-price procurement auctions with endogenous bidder entry under high bid-preparation costs or informative cost signals.
- **WHY IT BREAKS:** Requiring at least two bids or else canceling the contract reduces expected returns to entering bidders, causing zero-entry auction failures and raising procurement costs, whereas reserve prices sustain positive entry across broader conditions.
- **PROOF:** arXiv:2503.03996v3 ("Managing Procurement Auction Failure: Bid Requirements or Reserve Prices") shows in a first-price procurement model with endogenous entry that bid requirements trigger zero-entry failure more often and yield higher procurement costs than reserve prices, especially under high entry costs or sufficiently informative signals. ([source](http://arxiv.org/abs/2503.03996v3))

### `PROC-006` — upstream_supplier_recall_cascade
- **DON'T:** Do NOT co-pack multi-component foodservice sandwiches across customer brands using outsourced biscuits without strict lot-to-finished-case component traceability and dual-supplier contingency.
- **WHEN (Context/Regime):** Procuring pre-baked commodity bread/biscuit components for multi-ingredient assembled sandwiches sold into cafe and bulk foodservice channels.
- **WHY IT BREAKS:** A single upstream contamination event at a biscuit vendor cascades simultaneously across multiple independent downstream assemblers and private-label brands, forcing full Class I recalls of high-value multi-ingredient finished goods (sausage, egg, cheese, packaging).
- **PROOF:** FDA Food Recalls H-0247-2027 (Class I, SK Food Group / Aroma Joe's 24-ct frozen cases) and H-0273-2027 (Class I, FRESHPOINT CENTRAL FLORIDA, INC. 40-ct fresh bulk packs) were both triggered downstream by supplier-recalled biscuits contaminated with Listeria monocytogenes. ([source](https://www.accessdata.fda.gov/scripts/ires/index.cfm?Product=H-0247-2027))

## Tier A — Repeated Empirical Failure Modes & Postmortems (19)

### `PROC-007` — aerospace_subcontracting
- **DON'T:** DO NOT roll out a prototype airframe lacking major operating systems while simultaneously relying on unprecedented global subcontractor dispersion and novel composite/electrical integration.
- **WHEN (Context/Regime):** Clean-sheet wide-body airliner development combining a first-of-kind composite primary airframe, expanded electrical systems, and heavily outsourced global subcontractor manufacturing.
- **WHY IT BREAKS:** Rolling out an unintegrated airframe shell masks missing subsystem readiness; combined with global multi-tier subcontractor dependencies and novel composite/electrical integration risks, integration defects cascade into multi-year certification and delivery delays.
- **PROOF:** Boeing 787 Dreamliner program (launched April 2004 with a 50-aircraft All Nippon Airways order targeting 2008 entry; prototype rolled out July 8, 2007 without major operating systems; delayed until December 15, 2009 maiden flight and September 2011 first delivery). ([source](https://en.wikipedia.org/wiki/Boeing_787_Dreamliner))

### `PROC-008` — bid_rigging
- **DON'T:** DO NOT treat subcontracting from a winning bidder back to losing co-bidders as benign post-award load-sharing.
- **WHEN (Context/Regime):** Competitive call-for-bids procurement (such as public construction tenders) where losing bidders appear as subcontractors on the winning firm's contract.
- **WHY IT BREAKS:** Subcontracting parts of the awarded work to losing bidders is a standard cartel compensation mechanism enabling firms to submit artificially non-competitive cover bids in exchange for guaranteed downstream revenue at inflated prices borne by taxpayers or buyers.
- **PROOF:** Government construction contract bid-rigging cartels documented in procurement enforcement, where winning bidders pay off losing co-conspirators by subcontracting portions of the awarded contract ("sharing the spoils"). ([source](https://en.wikipedia.org/wiki/Bid_rigging))

### `PROC-009` — bid_rigging
- **DON'T:** NEVER audit a competitive call-for-bids in isolation without tracking cross-contract winner rotation and side-payments.
- **WHEN (Context/Regime):** Repeated procurement cycles across multiple tenders or contracts involving an overlapping pool of suppliers or contractors.
- **WHY IT BREAKS:** Colluding firms sustain uncompetitive pricing on any single tender by designating different members to win separate contracts or settling via cash side-payments, so single-tender compliance checks miss systematic market allocation.
- **PROOF:** Multi-tender bid-rigging and market-allocation schemes in public procurement where losing bidders are compensated via cash payments or designated wins on separate contracts. ([source](https://en.wikipedia.org/wiki/Bid_rigging))

### `PROC-010` — bid_rigging
- **DON'T:** DO NOT limit bid-rigging detection solely to seller-side price inflation.
- **WHEN (Context/Regime):** Call-for-bids or disposal auctions where competing firms act as buyers bidding to acquire contracts, goods, or assets.
- **WHY IT BREAKS:** Buyer-side bid rigging reverses the price distortion—depressing winning bids below competitive levels via coordinated bid suppression or rotation—inflicting equivalent economic loss on the selling agency or public.
- **PROOF:** Procurement and auction bid-rigging schemes in which colluding buyers coordinate bids to obtain contracts or goods at artificially depressed prices. ([source](https://en.wikipedia.org/wiki/Bid_rigging))

### `PROC-011` — contract_force_majeure
- **DON'T:** DO NOT invoke or draft force majeure expecting it to excuse non-performance caused by a party's own negligence or malfeasance.
- **WHEN (Context/Regime):** Contractual non-performance where an external disruption coincides with inadequate preparation, operational neglect, or misconduct by the claiming party.
- **WHY IT BREAKS:** Force majeure applies strictly to extraordinary occurrences beyond a party's reasonable control; any materially adverse effect on performance stemming from the party's own negligence or malfeasance voids the defense and leaves the party liable for breach.
- **PROOF:** Contract law force majeure doctrine excluding any inability to perform resulting from a party's own negligence or malfeasance. ([source](https://en.wikipedia.org/wiki/Force_majeure))

### `PROC-012` — contract_force_majeure
- **DON'T:** NEVER rely on force majeure for ordinary weather or even severe natural hazards at a site with known exposure.
- **WHEN (Context/Regime):** Performance or event contracts executed in environments with foreseeable weather or sited on a known flood plain or torrential-rain zone.
- **WHY IT BREAKS:** Force majeure excludes the usual and natural consequences of external forces as well as foreseeable location-specific hazards, so even a damaging flash flood fails to qualify as force majeure if the venue was on a known flood plain.
- **PROOF:** Contract law force majeure precedent for outdoor public events distinguishing unforeseen flash floods from ordinary predictable rain and from venues sited on a known flood plain or torrential-rain area. ([source](https://en.wikipedia.org/wiki/Force_majeure))

### `PROC-013` — contract_force_majeure
- **DON'T:** DO NOT assume force majeure overrides risks or cancellation triggers already expressly contemplated in the contract.
- **WHEN (Context/Regime):** Contracts that contain explicit provisions permitting, requiring, or pricing cancellation for a specific contingency (e.g., rain clauses).
- **WHY IT BREAKS:** Any circumstance specifically contemplated and allocated in the contract falls outside the scope of force majeure, forcing resolution under the contract's explicit cancellation or liability clause rather than suspending obligations.
- **PROOF:** Contract law force majeure rule excluding circumstances specifically contemplated in the agreement, such as outdoor event contracts explicitly permitting or requiring rain cancellation. ([source](https://en.wikipedia.org/wiki/Force_majeure))

### `PROC-014` — contract_force_majeure
- **DON'T:** NEVER treat heightened operational difficulty short of material impossibility as valid force majeure.
- **WHEN (Context/Regime):** Disruptions (such as unusually heavy rain) that make contractual fulfillment significantly more difficult or costly without making it impossible.
- **WHY IT BREAKS:** Force majeure requires an irresistible force preventing fulfillment or making performance materially impossible; invoking it merely because performance became burdensome or significantly harder exposes the claiming party to breach liability.
- **PROOF:** Contract law and international law force majeure standards contrasting borderline heavy-rain difficulty with events making performance or international obligations materially impossible. ([source](https://en.wikipedia.org/wiki/Force_majeure))

### `PROC-015` — contract_force_majeure
- **DON'T:** DO NOT treat a force majeure event as permanently extinguishing contractual obligations rather than temporarily suspending them.
- **WHEN (Context/Regime):** Contract interruption caused by a qualifying temporary extraordinary event such as a labor strike, epidemic, or natural disaster.
- **WHY IT BREAKS:** Most force majeure clauses only suspend performance for the duration of the qualifying event rather than terminating liability outright, so treating the contract as permanently excused puts the party in breach once normal conditions resume.
- **PROOF:** Commercial contract force majeure practice under which most clauses suspend non-performance for the duration of the event rather than excusing performance entirely. ([source](https://en.wikipedia.org/wiki/Force_majeure))

### `PROC-016` — incomplete_contracting
- **DON'T:** NEVER sink noncontractible, relationship-specific investments before locking down quality specifications, delivery timelines, and unit quantities in an enforceable contract.
- **WHEN (Context/Regime):** Bilateral transactions requiring relationship-specific upfront commitments where optimal quality specs, delivery schedules, or unit volumes cannot be determined with certainty beforehand.
- **WHY IT BREAKS:** Once Party A commits relationship-specific capital to Party B under an incomplete contract, Party B acquires post-commitment bargaining leverage to "hold up" Party A for the value of that sunk commitment, inflicting severe economic loss and inducing chronic underinvestment.
- **PROOF:** Incomplete-contract hold-up problem in bilateral vendor-buyer transactions where ex-ante relationship-specific investments precede enforceable terms for quality, delivery time, and quantity. ([source](https://en.wikipedia.org/wiki/Hold-up_problem))

### `PROC-017` — procurement_collusion
- **DON'T:** NEVER rely on vendor self-attestations of independence without auditing for hidden relationships, kickbacks, and market division.
- **WHEN (Context/Regime):** Competitive sourcing, wage/price discovery, or vendor selection relying on multiple supposedly independent bidders or counterparties.
- **WHY IT BREAKS:** Colluding parties secretly coordinate to fix prices or wages, divide markets, or exchange kickbacks while misrepresenting their independence; beyond distorting pricing, all acts effected by collusion are considered legally void, jeopardizing contract enforceability.
- **PROOF:** Legal and procurement collusion cases involving price/wage fixing, kickbacks, and misrepresentation of party independence where all acts effected by collusion are legally void. ([source](https://en.wikipedia.org/wiki/Collusion))

### `PROC-018` — project_scope_control
- **DON'T:** NEVER assume upfront scope definition prevents scope creep and omit post-launch detection and change control.
- **WHEN (Context/Regime):** Any active software, engineering, or government/military project after execution begins, where scope enlargement or feature additions accumulate.
- **WHY IT BREAKS:** Scope creep occurs to some degree in every project and cannot be entirely prevented upfront; failing to monitor and actively manage scope changes after they appear allows uncontrolled growth that drives severe cost and schedule overruns and endangers project viability.
- **PROOF:** Software, engineering, and government/military project failures caused by unmanaged requirement creep, feature creep, and mission creep ("kitchen sink syndrome") producing budget and schedule overruns. ([source](https://en.wikipedia.org/wiki/Scope_creep))

### `PROC-019` — tender_design
- **DON'T:** DO NOT issue a rigid price-and-quality Invitation to Tender (ITT) when the procurement requires vendors to propose an original, bespoke product or service.
- **WHEN (Context/Regime):** Complex procurement where the buyer defines an organizational need but requires suppliers to architect an original solution.
- **WHY IT BREAKS:** Invitations to Tender award contracts strictly on price and quality against a pre-fixed tender spec, stripping suppliers of the flexibility provided by an RFP reverse auction to propose original solutions aligned with the buyer's actual needs.
- **PROOF:** Complex procurement tender frameworks contrasting price-and-quality Invitations to Tender with flexible Requests for Proposal (RFPs). ([source](https://en.wikipedia.org/wiki/Request_for_proposal))

### `PROC-020` — trade_finance_lc
- **DON'T:** NEVER rely on a documentary Letter of Credit (LC) to verify or guarantee the physical quality or completeness of delivered goods.
- **WHEN (Context/Regime):** Cross-border trade settled via documentary credit against presentation of a bill of lading, commercial invoice, and insurance certificate.
- **WHY IT BREAKS:** A bank's duty to pay is legally separate from the sales contract and turns solely on documentary compliance; if the seller presents compliant paperwork, the bank must pay even if the physical cargo is missing or poor quality (absent proven fraud).
- **PROOF:** Documentary credit principle under ICC UCP 600 and UCC Article 5 establishing that banks deal with documents, not goods, independent of the underlying sales contract. ([source](https://en.wikipedia.org/wiki/Letter_of_credit))

### `PROC-021` — trade_finance_lc
- **DON'T:** DO NOT present shipping, invoice, or insurance documents under a Letter of Credit with minor discrepancies assuming substantial compliance will be paid.
- **WHEN (Context/Regime):** Exporter presentation of shipment documents to an issuing or advising bank to draw funds under a Letter of Credit.
- **WHY IT BREAKS:** Banks enforce strict compliance rather than substantial performance; any discrepancy against the LC text allows the bank to withhold payment unless corrected before expiry or waived by the buyer, leaving the seller unpaid after shipment.
- **PROOF:** ICC UCP 600 strict documentary compliance standard requiring bills of lading, invoices, and insurance certificates to match the credit's terms strictly. ([source](https://en.wikipedia.org/wiki/Letter_of_credit))

### `PROC-022` — trade_finance_lc
- **DON'T:** NEVER treat an unconfirmed Letter of Credit as eliminating issuing-bank failure or sovereign/legal interference risk.
- **WHEN (Context/Regime):** Cross-border exports where the buyer's issuing bank sits in an unfamiliar jurisdiction or carries institutional, legal, or sovereign risk.
- **WHY IT BREAKS:** An LC shifts buyer payment default risk onto the issuing bank, but leaves the exporter exposed to issuing-bank insolvency and legal or government blocking actions unless an independent confirming bank adds its own promise to pay.
- **PROOF:** International trade finance structure under UCP 600 distinguishing unconfirmed issuing-bank credits from confirmed letters of credit carrying a second bank's independent promise to pay. ([source](https://en.wikipedia.org/wiki/Letter_of_credit))

### `PROC-023` — trade_finance_lc
- **DON'T:** DO NOT assume ICC UCP 600 rules automatically govern a Letter of Credit without explicit incorporation.
- **WHEN (Context/Regime):** Drafting or accepting a documentary credit or standby letter of credit in cross-border trade finance.
- **WHY IT BREAKS:** UCP 600 is not self-executing statute and binds the credit only when expressly incorporated; omitting incorporation leaves documentary standards and bank obligations governed solely by divergent national laws.
- **PROOF:** ICC Uniform Customs and Practice for Documentary Credits (UCP 600, effective 2007), which applies only when parties include it in their arrangements alongside local statutes like UCC Article 5. ([source](https://en.wikipedia.org/wiki/Letter_of_credit))

### `PROC-024` — trade_incoterms
- **DON'T:** NEVER rely on an Incoterms rule (including Incoterms 2020) to establish where legal title or ownership of goods transfers.
- **WHEN (Context/Regime):** International sales and procurement contracts incorporating ICC three-letter Incoterms terms to govern cross-border shipment.
- **WHY IT BREAKS:** Incoterms allocate transport responsibilities, costs, and risk of loss during delivery, but they never define where title passes; omitting a separate title-transfer clause leaves ownership, insolvency reclamation, and collateral rights ambiguous across jurisdictions.
- **PROOF:** ICC Incoterms rules (1936 through Incoterms 2020), which explicitly govern delivery tasks, costs, and risk transfer while excluding transfer of title to goods. ([source](https://en.wikipedia.org/wiki/Incoterms))

### `PROC-025` — trade_incoterms
- **DON'T:** DO NOT treat an Incoterms trade term as concluding a sales contract or specifying price, currency, credit terms, or governing law.
- **WHEN (Context/Regime):** International purchase orders or commercial quotes referencing a three-letter Incoterm in place of a full governing sales agreement.
- **WHY IT BREAKS:** Incoterms do not themselves conclude a contract, determine price payable, currency, or credit terms, or select governing law; relying on a bare Incoterm leaves essential commercial and legal terms undefined and forces fallback to statutory rules such as CISG Article 66.
- **PROOF:** ICC Incoterms 2020 scope rules and CISG Article 66 supplementation for inadequate Incoterms specifications. ([source](https://en.wikipedia.org/wiki/Incoterms))

## Tier B — Behavioral, Cognitive & Social Failure Mechanics (2)

### `PROC-026` — agency_governance
- **DON'T:** DO NOT assign a single agent or contractor to act for multiple principals without unified governance alignment.
- **WHEN (Context/Regime):** Public-sector or multi-stakeholder engagements where multiple principals share authority over a single executing agent.
- **WHY IT BREAKS:** The multiple-principal problem triggers a collective-action failure in governance: individual principals privately lobby or steer the agent toward narrow objectives, fracturing accountability and degrading collective outcomes.
- **PROOF:** Public-sector and organizational multiple-principal governance failures where competing principals lobby shared agents in their individual interests rather than collective goals. ([source](https://en.wikipedia.org/wiki/Principal%E2%80%93agent_problem))

### `PROC-027` — agency_governance
- **DON'T:** NEVER delegate costly-to-observe, high-effort work to a self-interested agent on flat pay without performance measurement, bonding, or incentive alignment.
- **WHEN (Context/Regime):** Delegated operations where the agent holds asymmetric information and tasks valuable to the principal are costly for the agent to perform and costly for the principal to observe.
- **WHY IT BREAKS:** Information asymmetry and unaligned incentives induce moral hazard (hidden shirking) and adverse selection (hidden information), driving up agency costs as the agent avoids costly unobservable effort unless constrained by incentive pay, performance audits, or posted bonds.
- **PROOF:** Principal–agent moral hazard and adverse selection failures in corporate management, brokerage, and employment relationships lacking piece rates, profit sharing, efficiency wages, audits, or agent bonding. ([source](https://en.wikipedia.org/wiki/Principal%E2%80%93agent_problem))
