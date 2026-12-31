# Procurement & Vendor Management (`99` constraints)

> Boeing 787 outsourcing hollowing, vendor lock-in, lowballing & counterfeits  
> Pillar: [Engineering, Hardware & Physical World](README.md) · [Root](../../README.md)

## Tier S — Hard Laws, Proofs, Filings, Recalls, Exploits & Precedents (35)

### `PROC-001` — contract_supplement_qa (`PRIMARY`)
- **DON'T:** Do not accept or distribute contract-manufactured "extreme" pre-workout blends without independent finished-lot chromatographic screening (LC-MS/GC-MS) for undeclared synthetic amines like DMAA.
- **WHEN:** White-labeling or distributing flavored pre-workout supplement powders produced by third-party blenders or ingredient brokers.
- **WHY:** Gray-market premixes and contract blenders can spike formulations with synthetic DMAA to simulate high potency without declaring it on the batch sheet, exposing the label-holding distributor to FDA recall liability once independent testing detects the hidden amine.
- **PROOF:** FDA Food Recall (Not Yet Classified): Advanced Nutritional Supplements LLC had to recall United Nutra Superior Formulations Pre-Formance Black Extreme Preworkout powder (390 gm, UPC 725272730843) after testing revealed undeclared DMAA absent from the product label. ([source](https://www.accessdata.fda.gov/scripts/ires/index.cfm?Product=N/A))

### `PROC-002` — cross_border_additive_compliance (`PRIMARY`)
- **DON'T:** Do NOT import foreign snack pellets (such as sago fryums) into the United States relying on country-of-origin food-color approvals when they contain Carmoisine (CI 14720 / Acid Red 14 / Ext D&C Red 10).
- **WHEN:** Importing brightly colored extruded or fried ethnic snacks in retail bags and wholesale cases for US distribution.
- **WHY:** Carmoisine (CI 14720 / Acid Red 14) is permitted in certain overseas jurisdictions but is a nonpermitted, uncertified color additive in US food; unlike mere label omissions that might be stickered, a banned colorant legally adulterates the entire imported lot and forces a Class II recall.
- **PROOF:** FDA Food Recall H-0291-2027 (Class II): United Trading Inc. recalled 20x14oz wholesale cases of "Gazab Sago Fryums" (UPC 841970020267) because the snacks contained the undeclared, nonpermitted color additive Carmoisine (CI 14720, formerly certifiable as Ext D&C Red 10, also known as Acid Red 14). ([source](https://www.accessdata.fda.gov/scripts/ires/index.cfm?Product=H-0291-2027))

### `PROC-003` — import_lot_qa_testing (`PRIMARY`)
- **DON'T:** Do not release imported single-origin frozen produce lots into U.S. distribution solely on exporter paperwork without lot-level analytical screening for non-U.S.-aligned agrochemicals like chlorfenapyr and lufenuron.
- **WHEN:** Sourcing frozen vegetables across agricultural jurisdictions with different pesticide registrations and Maximum Residue Limits (MRLs) before packing into master cases.
- **WHY:** Foreign growers may apply insecticides that have zero or strictly lower U.S. commodity tolerances; without pre-release multi-residue testing against destination MRLs, non-compliant lots are packed into multi-bag cases and shipped downstream before detection.
- **PROOF:** FDA Food Recall H-0242-2027 (Class III): Distributed by J.R. Simplot Company (Boise, ID) under SIMPLOT GLOBAL FOOD LLC, Simplot Simple Goodness Whole Edamame (Product of China) had to be recalled after finished frozen 15 lb cases tested above tolerance for chlorfenapyr and lufenuron. ([source](https://www.accessdata.fda.gov/scripts/ires/index.cfm?Product=H-0242-2027))

### `PROC-004` — multi_phase_sku_adulteration_qa (`PRIMARY`)
- **DON'T:** Do not market or retail split AM/PM multi-tablet supplement regimens under a single box without independently assaying both the AM and PM tablet matrices for distinct hidden pharmaceutical or toxic adulterants.
- **WHEN:** Sourcing or distributing dual-phase (AM/PM) weight-loss kits packaged together under one SKU and unified dosage instructions.
- **WHY:** Split dosing lets adulterators hide completely different chemical hazards in separate pill batches (an SSRI in morning pills and a lethal mitochondrial uncoupler in bedtime pills); testing only one pill type misses the second Class I hazard while consumers following the box directions ingest both daily.
- **PROOF:** FDA Food Recall H-0228-2027 (Class I): Lipofit Extreme Fat Burner 2.0 (60 tablets/box, Ana Salazar Modela Tu Cuerpo, directing 1 AM tablet in the morning and 1 PM tablet before bedtime) concealed fluoxetine in the AM tablets and 2,4-dinitrophenol in the PM tablets, neither listed on the label. ([source](https://www.accessdata.fda.gov/scripts/ires/index.cfm?Product=H-0228-2027))

### `PROC-005` — procurement_auction_design (`PRIMARY`)
- **DON'T:** Do not use a minimum bid-count cancellation requirement (canceling unless two or more bids are received) instead of a reserve price in procurement auctions when supplier entry costs are high or signals are informative.
- **WHEN:** Structuring government or enterprise first-price procurement auctions with endogenous bidder entry under high bid-preparation costs or informative cost signals.
- **WHY:** Requiring at least two bids or else canceling the contract reduces expected returns to entering bidders, causing zero-entry auction failures and raising procurement costs, whereas reserve prices sustain positive entry across broader conditions.
- **PROOF:** arXiv:2503.03996v3 ("Managing Procurement Auction Failure: Bid Requirements or Reserve Prices") shows in a first-price procurement model with endogenous entry that bid requirements trigger zero-entry failure more often and yield higher procurement costs than reserve prices, especially under high entry costs or sufficiently informative signals. ([source](http://arxiv.org/abs/2503.03996v3))

### `PROC-006` — upstream_supplier_recall_cascade (`PRIMARY`)
- **DON'T:** Do NOT co-pack multi-component foodservice sandwiches across customer brands using outsourced biscuits without strict lot-to-finished-case component traceability and dual-supplier contingency.
- **WHEN:** Procuring pre-baked commodity bread/biscuit components for multi-ingredient assembled sandwiches sold into cafe and bulk foodservice channels.
- **WHY:** A single upstream contamination event at a biscuit vendor cascades simultaneously across multiple independent downstream assemblers and private-label brands, forcing full Class I recalls of high-value multi-ingredient finished goods (sausage, egg, cheese, packaging).
- **PROOF:** FDA Food Recalls H-0247-2027 (Class I, SK Food Group / Aroma Joe's 24-ct frozen cases) and H-0273-2027 (Class I, FRESHPOINT CENTRAL FLORIDA, INC. 40-ct fresh bulk packs) were both triggered downstream by supplier-recalled biscuits contaminated with Listeria monocytogenes. ([source](https://www.accessdata.fda.gov/scripts/ires/index.cfm?Product=H-0247-2027))

### `PROC-041` — public_bid_spec_integrity (`PRIMARY`)
- **DON'T:** DO NOT submit a fixed bid or execute a public works contract on "abiding faith" of fair post-award resolution when massive pre-bid addenda signal rushed, defective specs.
- **WHEN:** Public construction or engineering procurements bound by rigid external grant deadlines (e.g., 12-month bid windows) where pre-bid addenda exceed normal scope (e.g., 6 addenda totaling 125 pages).
- **WHY:** Voluminous last-minute addenda legally put all bidders on notice that the underlying architectural and engineering drawings are materially flawed; proceeding on informal optimism rather than pricing contingencies or demanding clarified terms locks the vendor into defective baselines and triggers protracted post-award disputes and arbitration.
- **PROOF:** Evans Electrical Construction Co. v. University of Kansas Medical Center (Sup. Ct. Kan. 1981): contractor bid despite 6 pre-bid addenda totaling 125 pages on hurried 12-month federal-grant plans, relying on "abiding faith" of fair resolution, culminating in contested arbitration. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `PROC-042` — gov_bid_protest_standing (`PRIMARY`)
- **DON'T:** NEVER assume a federal procurement agency is immune from a disappointed bidder's lawsuit when canceling an IFB and shifting to a two-step LRFTP award.
- **WHEN:** Federal two-step procurements (Letter Request for Technical Proposal following a canceled Invitation for Bids) where a losing bidder alleges arbitrary and capricious award action.
- **WHY:** Disappointed bidders possess legal standing in the U.S. Court of Claims to challenge government contract awards to competitors; factual inferences of arbitrary or capricious evaluation defeat government summary judgment and force a full trial on the procurement record.
- **PROOF:** Keco Industries, Inc. v. The United States, 428 F.2d 1233 (Ct. Cl. 1970): after Air Materiel Command canceled an IFB and shifted to a two-step LRFTP for air-conditioning units, the Court of Claims denied summary judgment, holding the losing bidder had standing and raised a triable inference of arbitrary and capricious action. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `PROC-043` — rfp_evaluation_criteria_lock (`PRIMARY`)
- **DON'T:** NEVER introduce undisclosed evaluation criteria such as local-vendor preference after RFP proposals have been opened and scored.
- **WHEN:** Competitive public Requests for Proposals governed by statutory procurement codes and municipal purchasing manuals that publish fixed, weighted evaluation factors.
- **WHY:** Changing the scoring rubric post-opening—such as injecting an unannounced locality preference to elevate a fourth-ranked local firm over an out-of-state top-ranked proposer—violates statutory procurement duties and entitles the displaced top bidder to recover bid-preparation damages.
- **PROOF:** Planning & Design Solutions v. City of Santa Fe, 885 P.2d 628 (N.M. 1994): after evaluating 11 proposals under four published weights (25%/10%/30%/35%) and ranking a California firm #1, the City injected locality criteria post-opening to award to #4 local firm Mazria, incurring liability for PDS's bid-preparation costs. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `PROC-044` — post_award_bid_rejection_liability (`PRIMARY`)
- **DON'T:** DO NOT attempt to cure an improper post-opening award bypass by subsequently rejecting all bids after entering negotiations with the top-ranked vendor.
- **WHEN:** Public RFP awards where an evaluation committee has already identified the most advantageous proposal, entered contract negotiations, and then pivoted to a lower-ranked bidder.
- **WHY:** Once a public buyer breaches its own procurement code by injecting post-opening criteria and awarding out of rank order, a belated blanket rejection of all bids does not retroactively extinguish the top-ranked bidder's reliance damages for proposal preparation.
- **PROOF:** Planning & Design Solutions v. City of Santa Fe, 885 P.2d 628 (N.M. 1994): after negotiating with #1 bidder PDS and improperly awarding to #4 bidder Mazria, Santa Fe rejected all bids, yet the New Mexico Supreme Court affirmed bid-preparation cost damages against the City. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `PROC-045` — procurement_agent_self_dealing (`PRIMARY`)
- **DON'T:** NEVER allow a purchasing or transaction agent to take a secret option in its own name, omit itself from closing deeds, and pocket an undisclosed price spread.
- **WHEN:** Fiduciary agency or brokerage engagements where an agent is retained to procure a buyer or supplier at or above/below an authorized target price.
- **WHY:** An agent who finds a counterparty at a better price, acquires an intermediate option in its own name, structures a sham exchange to hide its role from the final deeds, and accounts only for the lower list price commits actionable fraud and must disgorge the concealed spread.
- **PROOF:** Doyen v. Bauer, 300 N.W. 451 (Minn. 1941): bank cashier retained as agent to sell at >=$105/acre and buy at $80/acre secretly lined up a $123/acre buyer ($19,680), optioned the target farm in his own name, kept his name off final deeds, and was sued for the fraudulently appropriated spread. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `PROC-046` — supply_broker_bypass_breach (`PRIMARY`)
- **DON'T:** DO NOT bypass an active commissioned sub-broker mid-negotiation to close directly with the buyer below the broker's authorized price floor.
- **WHEN:** Intermediated bulk supply procurements where a sub-broker holds an active mandate earning the spread above a minimum unit price and is near closing an order.
- **WHY:** Closing directly with the end buyer below the minimum quoted floor without first terminating the sub-broker's contract or granting a reasonable closing window induces withdrawal of the brokered order, wrongfully prevents consummation, and creates breach-of-contract damages.
- **PROOF:** Carns v. Bassick (N.Y. App. Div. 1919): while sub-brokers were closing a 4,000,000-lb picric acid order with the French government at $1.895/lb (above their $1.60/lb floor), prime brokers bypassed them to close directly below $1.60/lb, causing the French order to be withdrawn and triggering breach liability. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `PROC-047` — statutory_contract_execution_formalities (`PRIMARY`)
- **DON'T:** DO NOT rely on informal or unfiled supply and freight agreements with War, Navy, or Interior bureaus governed by R.S. § 3744 written-filing mandates.
- **WHEN:** Supply or cargo transport engagements with the U.S. Departments of War, Navy, or Interior subject to R.S. § 3744 (Act of June 2, 1862) statutory contract rules.
- **WHY:** R.S. § 3744 strictly requires contracts to be reduced to writing, signed by the parties at the end, and filed in the Returns Office within 30 days; failure to execute and file invites contract-invalidity defenses—historically defeating claims against the government and invoked even by defaulting carriers to deny contract formation.
- **PROOF:** United States v. New York & P. R. S. S. Co. (S.D.N.Y. 1912): after failing to haul two Navy coal cargoes from Chesapeake Bay to San Francisco, the carrier defended against breach claims by citing noncompliance with R.S. § 3744's end-signature and 30-day Returns Office filing mandate. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `PROC-048` — settlement_fraud_waiver (`PRIMARY`)
- **DON'T:** DO NOT execute a compromise or settlement agreement with a vendor or carrier after receiving notice of its principal's suspected fraud unless fraud defenses are explicitly preserved.
- **WHEN:** Commercial claims, indemnity, or vendor-dispute settlements where the paying party already possesses information (~1 month prior) implicating the counterparty in misconduct.
- **WHY:** Entering an unconditional settlement agreement while already on notice of the counterparty's alleged procurement or loss-causing fraud waives fraud-in-the-inducement as a ground to rescind, leaving the payor bound to pay the agreed settlement sum.
- **PROOF:** Stanley Trucking Co. v. National Indemnity Co. (Minn. 1965): insurer informed ~1 month prior of trucking president's possible involvement in tractor-trailer theft still settled for $8,750, and the court treated fraud-in-the-inducement as waived if known before settlement. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `PROC-049` — boa_vendor_specification_capture (`PRIMARY`)
- **DON'T:** DO NOT allow a Basic Ordering Agreement (BOA) vendor's embedded personnel to author recovery plans or make-vs-buy justification papers for work that vendor may later bid to subcontract.
- **WHEN:** Major government management-and-operations (M&O) prime contracts where external BOA staff support internal recovery planning and agency approval briefings.
- **WHY:** Embedding a prospective subcontractor's employee to draft briefing papers persuading the agency to outsource work—especially when internal cost estimates show in-house execution is cheaper—creates an acute organizational conflict of interest (OCI) that taints the entire $2.75M subcontract award.
- **PROOF:** US ex rel. Harrison v. Westinghouse Savannah River Co. (4th Cir. 2003): WSRC manager used a General Physics Corp. (GPC) BOA employee to prepare briefing papers convincing DOE to subcontract ITP training despite cheaper in-house estimates, creating an OCI underlying affirmed FCA liability. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `PROC-050` — oci_certification_fca_liability (`PRIMARY`)
- **DON'T:** DO NOT certify "no organizational conflicts of interest (OCI)" to a federal agency on a proposed subcontract without auditing BOA and advisory contractor involvement in acquisition planning.
- **WHEN:** Prime contractor submissions seeking federal agency approval for a subcontract (e.g., DOE M&O subcontracting) accompanied by mandatory no-OCI certifications.
- **WHY:** Certifying that no OCI exists between the prime and subcontractor when the subcontractor's BOA staff helped shape the outsourcing Recovery Plan constitutes a false certification under the False Claims Act (31 U.S.C. § 3729), exposing the prime contractor to qui tam trial judgments.
- **PROOF:** US ex rel. Harrison v. Westinghouse Savannah River Co. (4th Cir. 2003): Fourth Circuit affirmed False Claims Act judgment for qui tam relator against Westinghouse for falsely certifying to DOE that no OCI existed with GPC on a $2.75M subcontract. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `PROC-051` — contested_termination_reprocurement (`PRIMARY`)
- **DON'T:** DO NOT issue a replacement RFP to reprocure a multi-year supply contract immediately after a contested early termination without resolving termination legality or anticipating injunctive stays.
- **WHEN:** Long-term defense logistics fuel or commodity supply contracts (e.g., 5-year DFSC/DLA contracts with ~3 years remaining) terminated early while the incumbent disputes termination authority.
- **WHY:** Launching a replacement RFP while the terminated supplier maintains the original contract remains legally in force triggers emergency TRO and preliminary-injunction litigation in the Court of Claims, forcing the agency to pause replacement awards pending judicial hearings.
- **PROOF:** Golden Eagle Refining Co. v. United States (Ct. Cl. 1984): after DFSC terminated a 5-year JP-4 jet fuel contract (DLA600-82-D0456) nearly 3 years early and issued a replacement RFP, the supplier sought a TRO and injunction, halting further replacement awards until after the TRO hearing. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `PROC-052` — freight_rate_escalation (`PRIMARY`)
- **DON'T:** DO NOT assume a contractual freight rate-adjustment clause covers excess costs from switching transport modes after a carrier embargo.
- **WHEN:** Subcontractor elects a standard-specification freight rate-adjustment clause (§ 9-5.62 / § 9-5.5(c)) by filing a baseline unit rate ($5.65/ton for rail) before a route embargo forces truck shipping.
- **WHY:** Explicit specification terms (§ 9-5) strictly govern when rate-increase compensation applies; even if an arbitration board finds the bidder expected rail availability and could not foresee the embargo, an appellate court will reverse an excess-cost award (~$26,000) because the contract is not susceptible to recovery for mode-switch freight expenses.
- **PROOF:** Department of Transportation v. MacAsphalt, Inc., Fla. Dist. Ct. App. (1983-04-05) ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `PROC-053` — bid_protest_litigation (`PRIMARY`)
- **DON'T:** DO NOT allow a trial court to state a Rule 65(a)(2) merits consolidation without objecting if you only prepared for a preliminary injunction.
- **WHEN:** Disappointed bidder seeks to enjoin a government procurement (e.g., an Army RFTS hardware selection) after failing test requirements and the district court announces at trial start that the injunction request is consolidated with the trial on the merits under Rule 65(a)(2).
- **WHY:** Failing to object on the record forfeits preliminary-injunction review standards on appeal; even when both parties subsequently cite preliminary-injunction appellate standards in their briefs, the circuit court treats the appeal as taken from a full-fledged trial on the merits.
- **PROOF:** Wesson v. United States, 1st Cir. (1986-02-04) ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `PROC-054` — consequential_damages_exclusion (`PRIMARY`)
- **DON'T:** NEVER assume vendor missed milestone delivery dates unlock recovery of project delay costs when the supply contract excludes incidental and consequential damages.
- **WHEN:** Procuring custom or phased capital equipment with fixed delivery milestones under a contract governed by the UCC that contains a consequential and incidental damages exclusion.
- **WHY:** Under the UCC, contractual clauses excluding incidental and consequential damages remain enforceable even when a supplier breaches explicit phased delivery schedules; downstream project-delay expenses incurred by the buyer are classified as barred consequential or incidental damages unless expressly carved out as direct or liquidated damages.
- **PROOF:** McNally Wellman Co. v. New York State Electric & Gas Corp., 63 F.3d 1188, 27 UCC Rep.Serv.2d 289 (2d Cir. 1995): NYSEG contracted on June 17, 1988 for six dam spillway gates with explicit delivery dates (Nov 28, 1988; June 3, 1989; Sept 1, 1989); after delivery delays, summary judgment for the supplier was affirmed under New York UCC because the contract's exclusion of incidental and consequential damages barred NYSEG's delay-cost counterclaims. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `PROC-055` — purchase_order_integration (`PRIMARY`)
- **DON'T:** NEVER treat a buyer purchase order as a fully integrated contract that blocks shrinkwrap or form license terms shipped later with software or goods.
- **WHEN:** Issuing a purchase order to a vendor or authorized dealer without an explicit integration clause and an express written rejection of post-PO shrinkwrap, diskette, or shipped form terms.
- **WHY:** When a buyer's purchase order is not an integrated final agreement, courts incorporate the vendor's standard form license and remedy-limitation clauses delivered with the media or goods into the binding contract, stripping the buyer of unstated warranty and damages remedies.
- **PROOF:** M.A. Mortenson Co. v. Timberline Software Corp., 970 P.2d 803, 93 Wash. App. 819 (Wash. Ct. App. 1999): the Washington Court of Appeals affirmed summary judgment for the vendor, holding that Mortenson's purchase order was not an integrated contract and that the form license agreement shipped with the software diskettes—including its limitation-of-remedies clause—became an enforceable part of the contract. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `PROC-056` — software_remedy_limitation (`PRIMARY`)
- **DON'T:** NEVER submit a high-stakes bid or production commitment after observing an error in vendor-supplied software on the assumption that vendor warranties will cover the loss.
- **WHEN:** Using third-party commercial estimating or procurement software licensed with form limitation-of-remedies terms after the tool exhibits anomalous output or runtime errors.
- **WHY:** Commercial software limitation-of-remedies clauses are routinely upheld as non-unconscionable in B2B transactions, leaving the buyer bearing 100% of catastrophic downstream bidding or procurement shortfalls even when the vendor's software error triggered the miscalculation.
- **PROOF:** M.A. Mortenson Co. v. Timberline Software Corp., 970 P.2d 803, 93 Wash. App. 819 (Wash. Ct. App. 1999): contractor Mortenson encountered an error in Timberline's bid-preparation software, submitted the generated bid anyway, suffered a $2,000,000 underbid shortfall, and lost on summary judgment because the shipped license's limitation-of-remedies clause was held enforceable and not unconscionable. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `PROC-057` — implied_warranty_economic_loss (`PRIMARY`)
- **DON'T:** NEVER rely on statutory products-liability seller immunity to defeat a buyer's UCC implied warranty of merchantability claim when only economic loss is claimed.
- **WHEN:** Supplying or installing third-party manufactured parts for commercial buyers where a defect causes repair, replacement, or downtime costs without personal injury or collateral property damage.
- **WHY:** Statutory products-liability immunities for non-manufacturing sellers or installers are scoped to tort claims involving personal injury or property damage; when the buyer sues strictly for economic loss (the cost of the defective part and labor), the claim stays in contract under the UCC and bypasses statutory tort immunity.
- **PROOF:** Des Moines Flying Service, Inc. v. Aerial Services Inc., Iowa Supreme Court (Cady, C.J.): after DMFS billed $69,655.58 including $19,323.63 each for two replacement Piper Cheyenne II windshields plus $6,300 labor, the Iowa Supreme Court reversed the lower courts and held that statutory products-liability immunity applies only to personal injury or property damage claims, not pure economic-loss claims under UCC implied warranty of merchantability. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `PROC-058` — dealer_invoice_disclaimers (`PRIMARY`)
- **DON'T:** NEVER omit written warranty disclaimers from maintenance or parts invoices when acting as an authorized dealer installing mandatory OEM sole-source parts.
- **WHEN:** Acting as an authorized dealer or maintenance vendor installing sole-source OEM parts whose manufacturer warranty is time-capped and narrower than UCC implied warranties.
- **WHY:** Even when regulatory or type-design rules force the dealer to install a single OEM part number with a short manufacturer warranty, failing to include conspicuous UCC warranty disclaimers on the dealer's own invoice leaves the dealer directly liable for implied warranty of merchantability claims for economic loss.
- **PROOF:** Des Moines Flying Service, Inc. v. Aerial Services Inc., Iowa Supreme Court (Cady, C.J.): DMFS installed Piper-specified PPG windshields (the only part approved without a PMA alternative) under a Piper limited warranty (6 months post-purchase, max 24 months post-shipment), omitted any warranties or disclaimers on its $69,655.58 invoice, and faced a reinstated UCC implied warranty of merchantability suit for economic loss. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `PROC-059` — contract_vs_tort_negligence (`PRIMARY`)
- **DON'T:** NEVER rely on parallel tort negligence claims to recover equipment repair or replacement costs from a vendor when the vendor's duty arises from a supply contract.
- **WHEN:** Pursuing remedies against an equipment manufacturer or vendor for defective industrial machinery where the parties' obligations are defined by a sales contract.
- **WHY:** Because the supplier's duty to deliver conforming equipment is governed specifically by contract rather than a general tort duty of care, negligence claims are dismissed, forcing the buyer to prove UCC breach of warranty within contractual disclaimers and warranty limitation periods.
- **PROOF:** Gillette Dairy, Inc. v. Mallard Manufacturing Corp., 707 F.2d 351, 36 U.C.C. Rep. Serv. 860 (8th Cir. 1983): in a dispute over a defective conveyor system yielding a $40,805 repair-and-replacement jury verdict, the district court barred the buyer's negligence claim because the manufacturer's duty was specifically governed by contract, confining relief to breach of warranty. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `PROC-060` — cover_damages_resale_offset (`PRIMARY`)
- **DON'T:** NEVER assume a breaching seller can credit a buyer-trader's resale profits from late goods against UCC 2-712 cover damages after drawing on the buyer's letter of credit.
- **WHEN:** Calculating UCC 2-712(2) cover damages after a seller breaches delivery deadlines, the buyer covers elsewhere, and the seller nonetheless presents and collects on the buyer's letter of credit.
- **WHY:** Under UCC 2-712(2), "expenses saved in consequence of the seller's breach" are strictly limited to costs that would have arisen had there been no breach; when a seller's draw on a letter of credit compels the buyer to retain and resell late nonconforming goods to a fourth party, any resulting resale profit is not an expense saved and does not offset cover damages.
- **PROOF:** Fertico Belgium S.A. v. Phosphate Chemicals Export Ass'n (N.Y. Ct. App., Bellacosa, J.): Phoschem missed Nov 20 and Nov 30, 1978 fertilizer delivery deadlines for 35,000 tons, forcing Fertico to cover from Unifert for Altawreed; Phoschem presented and collected on Fertico's letter of credit anyway, and the NY Court of Appeals held Phoschem received zero credit under UCC 2-712(2) from Fertico's resale profit to Janssens. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `PROC-061` — cover_consequential_offset (`PRIMARY`)
- **DON'T:** NEVER claim additional consequential damages under UCC 2-712(2) from a breaching supplier when your downstream customer paid increased compensation offsetting those breach costs.
- **WHEN:** Seeking UCC 2-712(2) consequential damages in a back-to-back supply chain after covering a supplier's late delivery and renegotiating price or compensation with the end buyer.
- **WHY:** Consequential damages under UCC 2-712(2) compensate only unrecouped breach-induced losses; if the buyer's third-party customer absorbs or reimburses the extra costs through increased contract compensation, claiming those same costs from the breaching supplier fails as an impermissible double recovery.
- **PROOF:** Fertico Belgium S.A. v. Phosphate Chemicals Export Ass'n (N.Y. Ct. App., Bellacosa, J.): while allowing Fertico to recover increased cover costs for substitute Unifert fertilizer without crediting Janssens resale profits, the NY Court of Appeals barred Fertico from recovering other consequential damages because downstream buyer Altawreed provided increased compensation offsetting the additional breach-induced costs. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `PROC-062` — letter_of_credit_delivery_gating (`PRIMARY`)
- **DON'T:** NEVER issue an irrevocable letter of credit for time-critical back-to-back procurement without strict latest-shipment documentary cutoffs that block payment after supplier delay.
- **WHEN:** Funding time-sensitive commodity or back-to-back resale purchases via a buyer letter of credit where substitute cover will be required immediately upon missed delivery dates.
- **WHY:** Because a letter of credit is honored upon compliant documentary presentation independent of underlying contract performance, an overly permissive LC allows a breaching seller to collect payment even after the buyer has already covered elsewhere, trapping the buyer with unwanted nonconforming inventory that must be liquidated.
- **PROOF:** Fertico Belgium S.A. v. Phosphate Chemicals Export Ass'n (N.Y. Ct. App., Bellacosa, J.): despite Phoschem knowing Fertico required delivery by Nov 20 and Nov 30, 1978 and breaching those deadlines—forcing Fertico to cover from Unifert—Phoschem presented Fertico's letter of credit and had it honored, leaving Fertico no commercially reasonable alternative but to retain and resell the unwanted fertilizer. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `PROC-063` — equipment_lease_liability_caps (`PRIMARY`)
- **DON'T:** NEVER sign an equipment lease capping lessor liability at payments made while disclaiming implied warranties and consequential damages without verifying the OEM factory warranty.
- **WHEN:** Leasing mission-critical industrial machinery (such as gas compressors) under standard lessor agreements that pass through an OEM factory warranty while disclaiming lessor warranties.
- **WHY:** Courts enforce combined liability caps (limiting recovery to lease payments made), consequential-damages waivers, and Paragraph 17-style implied warranty disclaimers on partial summary judgment; if equipment malfunctions early in the lease term, operational downtime and consequential losses are unrecoverable and direct recovery is capped at minimal prior rent paid.
- **PROOF:** Cole Energy Development Co. v. Ingersoll-Rand Co., 678 F. Supp. 208 (C.D. Ill. 1988): under identical ESH and KOA gas compressor leases, Paragraph 18 capped lessor liability at payments made and barred consequential damages for negligence or malfunction while Paragraph 17 disclaimed implied warranties beyond delivering the factory warranty; the court granted partial summary judgment enforcing these clauses. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `PROC-064` — contract_formation_damages_caps (`PRIMARY`)
- **DON'T:** NEVER execute plant or capital-equipment modifications across fragmented quotes and work orders without expressly superseding prior vendor contracts containing damages-limitation clauses.
- **WHEN:** Engaging an OEM or engineering vendor for recurring equipment modifications or retrofits where earlier proposals or master agreements included limitation-of-damages language.
- **WHY:** Ambiguity across exchanged procurement documents may survive initial dispositive motions, but once discovery ties the work to any underlying contract document containing a damages-limitation clause, that cap binds both the buyer and its property-insurer subrogee, eliminating most failure damages on summary judgment.
- **PROOF:** Agri-Mark, Inc. v. Niro, Inc., 233 F. Supp. 2d 200 (D. Mass. 2002): after two failures of an industrial milk evaporator modified by Niro, early summary judgment failed due to uncertainty over which contract existed, but once discovery established documents comprising an underlying contract, the court enforced its damages-limitation clause on summary judgment against both Agri-Mark and subrogee Travelers Indemnity Co. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `PROC-065` — magnuson_moss_parts_only_warranty (`PRIMARY`)
- **DON'T:** NEVER assume a parts-only limited warranty that shifts freight, installation, and labor costs onto the buyer shields a manufacturer from actual damages and Magnuson-Moss attorney fees.
- **WHEN:** Issuing written limited warranties on products subject to the Magnuson-Moss Warranty Act where the warrantor restricts its obligation to supplying replacement parts at the buyer's labor and shipping expense.
- **WHY:** When a warranted system fails to function and the warrantor's parts-only remedy fails to cure the defect, the warrantor remains liable for actual damages and statutory fee-shifting under 15 U.S.C.A. § 2303 et seq. (which can exceed the underlying actual damages award), though routine warranty breach alone does not support punitive damages.
- **PROOF:** Fedders Corp. v. Boatright, 493 So. 2d 301 (Miss. 1986): Fedders' Year 1 limited warranty covered only furnishing a new or rebuilt heat-pump part while requiring the owner to pay all delivery, installation, and labor costs; the Mississippi Supreme Court affirmed $3,000 actual damages plus $5,000 attorney fees and $310.74 trial expenses under the Magnuson-Moss Act (15 U.S.C.A. § 2303 et seq.), reversing only $20,000 in punitive damages. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `PROC-066` — ucc_warranty_statute_of_limitations (`PRIMARY`)
- **DON'T:** NEVER assume a shorter tort personal-injury statute of limitations extinguishes a buyer's or end-user's UCC express or implied warranty claim arising from sold goods.
- **WHEN:** Assessing long-tail warranty exposure or moving to dismiss personal-injury lawsuits pleaded as UCC Article 2 express or implied warranty breaches after the tort limitations period expires.
- **WHY:** In jurisdictions that apply the UCC statute of limitations to personal-injury claims framed as breaches of UCC product warranties (§§ 2-313 to -315), the longer UCC accrual and limitations window keeps vendor exposure alive even after tort personal-injury deadlines have lapsed.
- **PROOF:** Badilla v. Wal-Mart Stores East, Inc. (Badilla II), 2015-NMSC-029, 357 P.3d 936, discussed in No. 31,162 (N.M. Ct. App. Sept. 15, 2016): the New Mexico Supreme Court resolved the limitations conflict for personal injury claims arising from the sale of goods and product warranties in favor of the UCC period (NMSA 1978, §§ 55-2-313 to -315), holding the plaintiff's claims were not time-barred. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `PROC-067` — packaging_puffery_fitness_warranty (`PRIMARY`)
- **DON'T:** NEVER rely on generic packaging claims combined with silent self-inspection to establish UCC warranty liability for specialized occupational hazards.
- **WHEN:** Procuring off-the-shelf PPE or gear for specialized heavy-duty occupational tasks via self-service retail inspection without communicating the specific intended use to the seller.
- **WHY:** Broad retail packaging terms ("iron tough," "rugged leather," "light to medium industrial use") do not guarantee fitness for demanding specialized trades when the buyer inspects the goods before purchase and never informs the seller of the particular purpose or relies on seller expertise, resulting in summary judgment for the vendor.
- **PROOF:** Badilla v. Wal-Mart Stores East, Inc., No. 31,162 (N.M. Ct. App. Sept. 15, 2016): a tree trimmer bought boots packaged as "iron tough," "rugged leather," "men's work boots," and "designed for light to medium industrial use" after inspecting them without any conversation with store personnel about suitability; the New Mexico Court of Appeals affirmed summary judgment for Wal-Mart on the UCC warranty claims. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `PROC-068` — implied_warranty_tort_apportionment (`PRIMARY`)
- **DON'T:** NEVER assume a Texas UCC Article 2 breach of implied warranty claim for injury or death is exempt from Chapter 33 fault apportionment.
- **WHEN:** When litigating or allocating vendor liability under Texas UCC Article 2 breach of implied warranty for death or personal injury (Tex. Civ. Prac. & Rem. Code § 33.002(a)(1)).
- **WHY:** The Texas Supreme Court rejected the view that UCC Article 2 creates a self-contained remedial framework for transacting parties and held that seeking death or personal injury damages on an implied warranty claim is a tort action subject to Chapter 33 proportionate responsibility apportionment.
- **PROOF:** JCW Electronics, Inc. v. Garza, No. 05-1042 (Tex. Sup. Ct., argued Oct. 18, 2007), reversing 176 S.W.3d 618, 633 and distinguishing Garcia v. Tex. Instruments, Inc., 610 S.W.2d 456, 461 (Tex. 1980). ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `PROC-069` — secured_credit_guarantor_notice (`PRIMARY`)
- **DON'T:** NEVER sell repossessed collateral and sue a non-owner guarantor for a deficiency balance without first giving the guarantor foreclosure-sale notice.
- **WHEN:** When a secured creditor enforces a UCC Article 9 security interest (D.C. Code §§ 28:9-105(1)(d), 28:9-504(3)) and seeks a deficiency judgment against a guarantor who does not own the collateral.
- **WHY:** Under UCC Article 9 (D.C. Code § 28:9-105(1)(d)), a guarantor who holds no ownership interest in the collateral is still legally a 'debtor' entitled to prior notice of a foreclosure sale under § 28:9-504(3); failing to notify the guarantor defeats enforcement of the guaranty for the deficiency balance.
- **PROOF:** HEW Federal Credit Union v. Battle (D.C. Ct. App.): HEW sold a repossessed 1988 Porsche for $12,000 without prior notice to guarantor Sharon Battle and lost its $23,683.34 deficiency claim on summary judgment. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

## Tier A — Empirical Failure Modes & Postmortems (49)

### `PROC-028` — saas_automation_unbundling_pricing (`PRIMARY`)
- **DON'T:** NEVER build core operational workflows on a SaaS vendor's bundled automation features without contractual protection against future per-event metering.
- **WHEN:** When adopting enterprise SaaS platforms (such as Atlassian) that include zero-cost workflow automation hooks at initial purchase.
- **WHY:** Once business processes depend on the vendor's proprietary workflow triggers, the vendor can unbundle and meter execution—such as introducing a "serverless event" fee—slapping $5k-$10k surcharges on small firms and six-figure markups on enterprise accounts for a previously free capability.
- **PROOF:** Atlassian introducing a "serverless event" fee on existing workflow automation tasks, adding $5k-$10k markups for small companies and six-figure increases for enterprise customers. ([source](https://news.ycombinator.com/item?id=44203494))

### `PROC-029` — k8s_provider_extension_lockin (`PRIMARY`)
- **DON'T:** NEVER assume Kubernetes workloads remain portable across cloud vendors once manifests depend on provider-specific StorageClass, CNI, or CSI configurations.
- **WHEN:** When procuring managed Kubernetes (EKS, AKS, GKE) or bare kubeadm clusters under the assumption that standard K8s APIs guarantee vendor portability.
- **WHY:** Base Kubernetes API parity across kubeadm, EKS, AKS, and GKE stops at core scheduling primitives; as soon as workloads encode hard dependencies on StorageClass settings for PVCs, custom CNIs, or CSIs, deployments bind tightly to the host provider's storage and networking substrate.
- **PROOF:** Practitioner comparison of bare kubeadm vs. EKS, AKS, and GKE demonstrating base-API portability collapses upon StorageClass PVC, CNI, and CSI dependencies. ([source](https://news.ycombinator.com/item?id=36571951))

### `PROC-030` — linux_host_kernel_vdso_mismatch (`PRIMARY`)
- **DON'T:** DO NOT treat container userlands as host-OS agnostic when migrating production workloads between distinct Linux distributions or appliance kernels.
- **WHEN:** When switching host OS vendors (such as RHEL to Ubuntu) or deploying modern TLS/crypto userlands onto stripped vendor or niche OS kernels.
- **WHY:** Containers still execute against the host kernel ABI: switching between RHEL and Ubuntu causes VDSO mismatches that trigger severe performance regressions with or without containers, while appliance kernels like Synology omit syscalls required by current OpenSSL and Devuan kernels can trigger undiagnosed segfaults.
- **PROOF:** Practitioner reports of severe VDSO-mismatch performance regressions switching between RHEL and Ubuntu, missing OpenSSL syscalls on Synology kernels, and kernel segfaults on Devuan. ([source](https://news.ycombinator.com/item?id=36571951))

### `PROC-031` — capital_equipment_os_software_lockin (`PRIMARY`)
- **DON'T:** NEVER procure high-value industrial or lab hardware controlled by OS-locked vendor software without verifying a reproducible, standalone OS and license rebuild path.
- **WHEN:** When purchasing specialized capital equipment (e.g., $250,000 hardware) bundled with proprietary control software tied to one specific Windows or enterprise Linux build.
- **WHY:** Fragile vendor-locked control suites rely on undocumented host state and exact boot/UI sequences; if the software cannot be cleanly reinstalled, a single shared controller laptop becomes an irreplaceable point of failure where any OS corruption or update risks stranding $250,000 hardware.
- **PROOF:** Practitioner case of proprietary $$$ control software driving $250,000 equipment where teams had to dedicate and restrict a single shared laptop because its OS install was irreplaceable. ([source](https://news.ycombinator.com/item?id=36571951))

### `PROC-032` — lowest_common_denominator_abstraction (`PRIMARY`)
- **DON'T:** DO NOT engineer lowest-common-denominator abstraction layers across multiple database or cloud vendors unless multi-vendor execution is an explicit current requirement.
- **WHEN:** When designing application persistence or infrastructure layers primarily as a hedge against hypothetical future vendor switching.
- **WHY:** Targeting simultaneous compatibility (e.g., MySQL, PostgreSQL, SQLite, Oracle, and SQL Server) strips away vendor-native features down to the lowest common denominator, degrading capability today while still requiring substantial migration engineering if an actual switch ever occurs.
- **PROOF:** Practitioner analysis of cross-DBMS abstraction layers (MySQL/PostgreSQL/SQLite/Oracle/SQL Server) losing native capabilities while still failing to make an actual database switch low-effort. ([source](https://news.ycombinator.com/item?id=15400873))

### `PROC-033` — active_multicloud_vs_portable_app (`PRIMARY`)
- **DON'T:** NEVER run live active multi-cloud deployments spanning separate providers solely to mitigate vendor lock-in risk.
- **WHEN:** When choosing between active multi-cloud clustering (e.g., spanning AWS, GCP, and Azure) versus portable single-cloud architecture for exit optionality.
- **WHY:** Cross-cloud clusters introduce severe inter-provider network latency, force complex custom load-balancing and routing logic, and double operational administration, whereas designing an application to be easily moved between single clouds achieves lock-in protection at an order of magnitude lower cost.
- **PROOF:** Practitioner dissection of multi-cloud architecture showing cross-cloud latency spikes, extra routing/LB complexity, and 2x administration burden compared to portable single-cloud design. ([source](https://news.ycombinator.com/item?id=15400873))

### `PROC-034` — local_cloud_emulator_parity_trap (`PRIMARY`)
- **DON'T:** DO NOT treat local open-source cloud emulators as behavioral substitutes for managed cloud services when validating vendor-decoupled serverless applications.
- **WHEN:** When running integration tests or local development against open-source AWS service clones such as dynalite or fake-s3.
- **WHY:** Third-party emulators like dynalite and fake-s3 diverge from production AWS DynamoDB and S3 behavior on subtle API semantics and edge cases, producing green local tests that mask incompatibilities and break against the real managed vendor service.
- **PROOF:** Practitioner report that local AWS stand-ins dynalite and fake-s3 failed to behave like the actual AWS DynamoDB and S3 services in real usage. ([source](https://news.ycombinator.com/item?id=19727218))

### `PROC-035` — homebrew_anti_lockin_framework_debt (`PRIMARY`)
- **DON'T:** DO NOT replace a well-documented legacy vendor platform with an undocumented in-house abstraction framework purely to eliminate vendor lock-in.
- **WHEN:** When engineering teams propose building bespoke internal wrappers or custom frameworks instead of adopting standard documented vendor SDKs.
- **WHY:** Custom anti-lock-in frameworks almost universally suffer from sparse documentation and brittle maintenance, creating higher operational drag, onboarding friction, and fragility than the well-documented legacy vendor platform they were built to avoid.
- **PROOF:** Practitioner observation across production teams that poorly documented homebrew anti-lock-in frameworks consistently proved worse to operate than the well-documented legacy vendor tools they replaced. ([source](https://news.ycombinator.com/item?id=19727218))

### `PROC-037` — observability_dashboard_export_illusion (`PRIMARY`)
- **DON'T:** NEVER accept a vendor's raw data or dashboard JSON export capability as evidence of low switching costs in observability procurement.
- **WHEN:** When assessing exit portability for monitoring platforms (e.g., migrating from Datadog to open-source stacks like Grafana).
- **WHY:** Observability lock-in sits in the interpretation and display layer rather than ingestion: proprietary query languages lack a 1:1 translation to Grafana, and dashboard hierarchies and visualization widgets are incompatible, forcing full manual re-authoring despite export support.
- **PROOF:** Practitioner analysis of Datadog-to-Grafana migration showing Datadog's export capability cannot be ported directly due to non-1:1 query languages and incompatible dashboard/visualization models. ([source](https://news.ycombinator.com/item?id=38086082))

### `PROC-038` — opaque_flexible_pricing_shell_game (`PRIMARY`)
- **DON'T:** DO NOT accept "flexible" multi-dimensional enterprise vendor pricing structures at face value without modeling real workload peaks across all metered billing axes.
- **WHEN:** When negotiating observability or SaaS contracts below whale-tier spend leverage where vendors offer custom "flexible" pricing tiers.
- **WHY:** Without whale-level spend leverage, vendors refuse genuine price concessions and instead deploy complex multi-variable billing models where apparent flexibility on one axis is clawed back on secondary usage meters, resulting in nearly identical total spend.
- **PROOF:** Practitioner account of observability vendor contract negotiations where non-whale customers received no real price flexibility and "flexible pricing" converged to the same bill via complicated billing mechanics. ([source](https://news.ycombinator.com/item?id=38086082))

### `PROC-039` — iac_terraform_portability_myth (`PRIMARY`)
- **DON'T:** DO NOT rely on Infrastructure-as-Code tools like Terraform as a sufficient safeguard against cloud or observability vendor lock-in.
- **WHEN:** When justifying proprietary vendor integrations on the grounds that Terraform scripts make infrastructure reproducible and portable.
- **WHY:** Terraform codifies resource provisioning against a single provider's APIs; it does not abstract or migrate application-layer dependencies, proprietary query semantics, or behavioral details, still requiring heavy application-layer re-engineering during a vendor exit.
- **PROOF:** Practitioner observability lock-in postmortem noting Terraform only manages provisioning with code and fails to solve application-layer migration between providers. ([source](https://news.ycombinator.com/item?id=38086082))

### `PROC-040` — paas_egress_pricing_load_balancer_trap (`PRIMARY`)
- **DON'T:** NEVER place high-throughput load balancers or bandwidth-relay tiers on PaaS platforms with steep per-GB egress pricing without unit-economics modeling.
- **WHEN:** When procuring hosting for global load balancing or traffic-routing infrastructure across PaaS vendors versus commodity VPS providers.
- **WHY:** Load balancers multiply pass-through network volume; deploying them on PaaS hosts with expensive traffic rates (such as Fly.io) turns bandwidth into a runaway cost center compared to pairing commodity VPS nodes with provider load balancers on DigitalOcean or Hetzner.
- **PROOF:** DollarDeploy practitioner report rejecting Fly.io for load-balancing workloads due to prohibitive traffic costs, choosing DigitalOcean and Hetzner VPS load balancers instead. ([source](https://news.ycombinator.com/item?id=43570749))

### `PROC-070` — enterprise_software_rfp_requirements (`PRIMARY`)
- **DON'T:** DO NOT include generic commodity workflows (e.g., "create a sales order") in an enterprise software RFP; include only differentiating requirements with exact field-level capture details.
- **WHEN:** When authoring business requirements for an ERP, CRM, or HCM vendor RFP to distinguish between competing systems.
- **WHY:** Every mainstream ERP system handles commodity workflows and will mark them "Yes", flooding the scorecard with undifferentiated positive responses while obscuring whether the software can capture your organization's unique operational data and edge cases.
- **PROOF:** Eric Kimberling (Third Stage Consulting, "How to Manage a Software Vendor RFP Process") warning that generic requirements like "create a sales order" fail to differentiate ERP systems because every platform covers commodity functions. ([source](https://www.youtube.com/watch?v=0aLhz2snrSQ))

### `PROC-071` — enterprise_software_rfp_scoring (`PRIMARY`)
- **DON'T:** DO NOT distribute an enterprise software RFP as an unweighted flat requirement list without classifying items into deal-breaker showstoppers, mid-tier priorities, and low priorities.
- **WHEN:** When structuring the requirement matrix and scoring rubric before issuing an enterprise software RFP to vendors.
- **WHY:** Without explicit priority tiers and scoring weights, minor cosmetic features carry the same weight as mission-critical showstoppers, enabling an architecturally unsuitable vendor to win on raw aggregate score.
- **PROOF:** Eric Kimberling (Third Stage Consulting, "How to Manage a Software Vendor RFP Process") advising buyers to explicitly tier requirements into showstoppers, moderate priorities, and low priorities so responses can be weighted. ([source](https://www.youtube.com/watch?v=0aLhz2snrSQ))

### `PROC-072` — enterprise_software_rfp_evaluation (`PRIMARY`)
- **DON'T:** DO NOT treat a vendor's written "Yes" response on an RFP matrix—even if they claim to meet nearly all (e.g., 98) requirements—as proof of fit without testing how well they execute each workflow.
- **WHEN:** When evaluating written RFP matrices where multiple competing software vendors all answer "Yes" to core business requirements.
- **WHY:** Vendors err on the side of claiming "Yes" whenever their platform can technically cover a requirement via clunky workarounds or heavy configuration, hiding stark differences in native usability and maintenance burden across vendors.
- **PROOF:** Eric Kimberling (Third Stage Consulting, "How to Manage a Software Vendor RFP Process") explaining that vendors routinely check "Yes" if software can cover a requirement in any roundabout way, masking huge capability gaps behind identical "Yes" answers. ([source](https://www.youtube.com/watch?v=0aLhz2snrSQ))

### `PROC-073` — enterprise_software_vendor_demos (`PRIMARY`)
- **DON'T:** NEVER let enterprise software vendors run an unscripted "bells and whistles" sales pitch during RFP demos; mandate scripted day-in-the-life operational scenarios tailored to your business.
- **WHEN:** When scheduling and running product demonstrations with shortlisted ERP, CRM, or HCM vendors during an RFP cycle.
- **WHY:** Open-ended vendor demos spotlight polished UI strengths while steering away from broken end-to-end transitions, preventing buyers from catching inflated written RFP coverage claims before contract award.
- **PROOF:** Eric Kimberling (Third Stage Consulting, "How to Manage a Software Vendor RFP Process") advising buyers to replace standard vendor sales demos with specific day-in-the-life scenarios to validate written RFP claims. ([source](https://www.youtube.com/watch?v=0aLhz2snrSQ))

### `PROC-074` — enterprise_software_rfp_evaluation (`PRIMARY`)
- **DON'T:** DO NOT base an enterprise software selection solely on vendor RFP answers and demos without cross-checking against objective third-party requirement comparison data.
- **WHEN:** When synthesizing evaluation findings across competing ERP, CRM, or HCM vendors to make a final procurement recommendation.
- **WHY:** Both written RFP matrices and vendor-led demos come from self-interested sellers trying to win the deal, baking systematic optimism bias into the business case unless calibrated against independent quantitative benchmarks.
- **PROOF:** Eric Kimberling (Third Stage Consulting, "How to Manage a Software Vendor RFP Process") warning that RFP responses and demos are inherently biased sales inputs and citing Third Stage's 30,000+ requirement quantitative comparison database as an objective benchmark. ([source](https://www.youtube.com/watch?v=0aLhz2snrSQ))

### `PROC-075` — enterprise_software_risk_audit (`PRIMARY`)
- **DON'T:** DO NOT sign off on a software evaluation that uncovers zero weaknesses or gaps in your leading candidate—even if your organization is already leaning heavily toward Vendor A.
- **WHEN:** When conducting final vendor due diligence or validating a pre-favored ERP/SI selection prior to contract execution.
- **WHY:** Every enterprise system has functional blind spots; failing to surface weaknesses means you relied on biased vendor inputs, leaving you unprepared for the exact gaps that drive budget overruns and schedule delays during implementation.
- **PROOF:** Eric Kimberling (Third Stage Consulting, "How to Manage a Software Vendor RFP Process") noting that when clients pre-favor Vendor A and find no weaknesses, it signals a shallow, biased evaluation that blinds them to implementation risks. ([source](https://www.youtube.com/watch?v=0aLhz2snrSQ))

### `PROC-076` — system_integrator_tco_analysis (`PRIMARY`)
- **DON'T:** DO NOT compare system integrator (SI) or vendor implementation quotes on headline price without normalizing underlying assumptions and adding excluded buyer-side workstreams (data migration, data cleansing, OCM, BPI).
- **WHEN:** When building a Total Cost of Ownership (TCO) comparison across bids from software vendors, third-party resellers, and system integrators.
- **WHY:** SI bids assume best-case timelines and silently shift heavy workstreams like data cleansing, migration, organizational change management, and process improvement onto the buyer, causing unnormalized TCO models to grossly understate real project spend.
- **PROOF:** Eric Kimberling (Third Stage Consulting, "How to Manage a Software Vendor RFP Process") warning that SI proposals use rose-colored assumptions and routinely exclude data migration, data cleansing, organizational change management, and business process improvement from TCO. ([source](https://www.youtube.com/watch?v=0aLhz2snrSQ))

### `PROC-077` — system_integrator_tco_analysis (`PRIMARY`)
- **DON'T:** DO NOT award an implementation contract to a vendor submitting an outlier low-ball bid (e.g., 2x to 3x cheaper than competing bids) when their platform also ranks lowest in functional fit.
- **WHEN:** When reconciling implementation proposals where a low-fit software bidder quotes dramatically less than better-fitting peers.
- **WHY:** Lower software fit forces heavier customization and longer deployment timelines, meaning the weakest-fit system should cost more to implement; an outlier low-ball bid 2–3x below peers indicates omitted scope or unrealistic assumptions that erupt into costly change orders post-signing.
- **PROOF:** Eric Kimberling (Third Stage Consulting, "How to Manage a Software Vendor RFP Process") explaining that when the least-fit software vendor bids 2–3x lower than competitors on implementation, the quote contradicts customization reality and signals missing scope. ([source](https://www.youtube.com/watch?v=0aLhz2snrSQ))

### `PROC-080` — total_cost_of_ownership_sourcing (`PRIMARY`)
- **DON'T:** NEVER award a sourcing contract on a lower unit sticker price (e.g., $0.50 per unit cheaper) without calculating quarterly freight, variable customs charges, inventory holding cost, and stockout exposure.
- **WHEN:** When evaluating a cheaper-per-unit overseas supplier with long transit times against a higher-unit-price local or consolidated-warehousing vendor.
- **WHY:** A seemingly attractive $0.50 per-unit discount is rapidly erased by hidden logistics overhead such as $12,000/quarter in freight and customs fees, while long overseas lead times bloat inventory holding costs and amplify late-delivery stockout risk.
- **PROOF:** 10 Min For Supply Chain ("Purchasing Negotiation Skills : Do's & Don'ts") overseas vs. local supplier comparison showing a $0.50/unit price advantage wiped out by $12,000 per quarter in freight and customs plus holding and stockout costs. ([source](https://www.youtube.com/watch?v=Dv5JAR1sgaU))

### `PROC-081` — logistics_sla_contracting (`PRIMARY`)
- **DON'T:** DO NOT write subjective quality phrasing ("good service and timely deliveries") into logistics SLAs; lock down measurable numerical thresholds (e.g., 98% on-time delivery, same-day pre-noon dispatch, <1% damage returns).
- **WHEN:** When drafting service level agreements for last-mile delivery or third-party fulfillment partners.
- **WHY:** Qualitative SLA language gives suppliers infinite wiggle room to dispute what counts as "timely" or "good", eliminating objective accountability and leaving the buyer with no enforceable remedy when delivery delays or transit damage spike.
- **PROOF:** 10 Min For Supply Chain ("Purchasing Negotiation Skills : Do's & Don'ts") e-commerce last-mile delivery SLA example replacing "good service and timely deliveries" with 98% OTD, same-day pre-noon dispatch, and <1% damage returns. ([source](https://www.youtube.com/watch?v=Dv5JAR1sgaU))

### `PROC-083` — procurement_contract_documentation (`PRIMARY`)
- **DON'T:** NEVER rely on a supplier's verbal commitment to hold prices for 12 months ("No worries, I'll remember you said that"); immediately route the commitment into a numbered contract clause revision (e.g., Clause 3.1) for legal execution.
- **WHEN:** When a supplier verbally agrees to a 12-month price freeze, rebate, or commercial concession during a negotiation call.
- **WHY:** Verbal commitments have no legal standing; account reps change roles, memories fade, and without a formal clause amendment in the signed contract, the supplier can impose uncontested price increases mid-term.
- **PROOF:** 10 Min For Supply Chain ("Purchasing Negotiation Skills : Do's & Don'ts") documentation role-play emphasizing that verbal 12-month price-lock promises have zero legal standing unless formalized by legal into Clause 3.1. ([source](https://www.youtube.com/watch?v=Dv5JAR1sgaU))

### `PROC-086` — negotiation_closing_execution (`PRIMARY`)
- **DON'T:** DO NOT end a negotiation agreed in principle with open-ended sign-offs ("Okay, I guess we're done, talk soon"); confirm exact ownership and calendar deadlines for drafting and legal review (e.g., draft Friday, legal review Monday).
- **WHEN:** At the conclusion of a supplier negotiation after pricing, KPIs, and commercial terms have been agreed in principle.
- **WHY:** Leaving next steps ambiguous kills execution momentum, creates confusion over who owns the redline draft, delays contract signature, and allows agreed commercial concessions to unravel before execution.
- **PROOF:** 10 Min For Supply Chain ("Purchasing Negotiation Skills : Do's & Don'ts") closing role-play contrasting "Okay, I guess we're done. Talk soon" against explicit milestone locking ("draft by Friday; legal team review by Monday"). ([source](https://www.youtube.com/watch?v=Dv5JAR1sgaU))

### `PROC-087` — recurring_spend_negotiation_strategy (`PRIMARY`)
- **DON'T:** DO NOT use distributive win-lose hard bargaining when negotiating recurring or periodic supply requirements.
- **WHEN:** When sourcing products or services that your organization will require periodically beyond a single one-time purchase.
- **WHY:** Distributive win-lose tactics force disadvantage onto the supplier for short-term cost savings, working completely opposite to supplier relationship management and undermining supplier development and supply continuity for future periodic orders.
- **PROOF:** Supply Chain Doctrine ('Negotiation in Procurement Management | Negotiation Strategies') states that distributive win-lose hard bargaining works completely opposite to supplier relationship management and applies only when a product or service is strictly a one-time requirement with no future need. ([source](https://www.youtube.com/watch?v=dwUnMOaUjGI))

### `PROC-088` — procurement_contract_closure (`PRIMARY`)
- **DON'T:** DO NOT treat a procurement negotiation as closed without formalizing quantity and quality performance in a signed contract and issuing a purchase order.
- **WHEN:** During the closure phase after bargaining packaging design, order quantities, or lead times with a supplier.
- **WHY:** Leaving negotiated terms unformalized without locking in expected product quantity and quality performance, executing a signed contract, and sharing a purchase order fails to bind delivery obligations and threatens uninterrupted material flow.
- **PROOF:** Supply Chain Doctrine ('Negotiation in Procurement Management | Negotiation Strategies') specifies that closure requires formalizing and locking in expected quantity and quality performance, signing a contract, and sharing a purchase order with the supplier. ([source](https://www.youtube.com/watch?v=dwUnMOaUjGI))

### `PROC-089` — precontract_representation_risk (`PRIMARY`)
- **DON'T:** DO NOT make false or unverified factual statements during pre-contract supplier negotiations on the assumption that pre-signing talk is non-binding.
- **WHEN:** During pre-contract negotiation rounds while exchanging proposals and commercial positions prior to formal offer and acceptance.
- **WHY:** Statements made before entering a contract constitute legal representations; if any turn out to be false, they legally become misrepresentation, creating legal exposure and damaging the commercial basis of the resulting contract.
- **PROOF:** Zerite Network ('How to apply COMMERCIAL NEGOTIATION to procurement and supply') warns that statements exchanged before offer and acceptance are legal representations that turn into actionable misrepresentation if false. ([source](https://www.youtube.com/watch?v=w1-vDBvqudM))

### `PROC-091` — contract_implementation_handoff (`PRIMARY`)
- **DON'T:** DO NOT treat signing the negotiated agreement as the end of procurement work while neglecting operational implementation.
- **WHEN:** Immediately after concluding commercial negotiation terms and executing an agreement with a supplier.
- **WHY:** The signed agreement itself is only part of the negotiation outcome; the most important aspect is how the terms are actually implemented, and weak operational follow-through causes negotiated savings, service levels, and protections to fail in execution.
- **PROOF:** Zerite Network ('How to apply COMMERCIAL NEGOTIATION to procurement and supply') stresses that the agreement is only part of the outcome and that the most important aspect of any negotiation is how it is implemented. ([source](https://www.youtube.com/watch?v=w1-vDBvqudM))

### `PROC-092` — competitive_bidding_selection (`PRIMARY`)
- **DON'T:** DO NOT default to direct commercial negotiation when competitive bidding can extract supplier terms more effectively.
- **WHEN:** When sourcing goods or services in a competitive supplier market where multiple qualified vendors can bid against an RFQ or tender.
- **WHY:** Treating bilateral negotiation as the default path for every purchase wastes negotiation effort and forfeits the market tension of competitive bidding, which often achieves the buyer's objective without protracted bargaining.
- **PROOF:** Zerite Network ('How to apply COMMERCIAL NEGOTIATION to procurement and supply') points out that negotiation is not the only way to obtain terms from suppliers, highlighting competitive bidding as a primary alternative. ([source](https://www.youtube.com/watch?v=w1-vDBvqudM))

### `PROC-098` — internal_demand_management (`PRIMARY`)
- **DON'T:** DO NOT engage external suppliers or issue RFQs before negotiating needs and high-level specifications internally with requesting stakeholders.
- **WHEN:** At the initial stage of the procurement cycle when internal departments submit purchase requests (such as laptops) prior to market engagement.
- **WHY:** Skipping internal demand-management negotiation locks bloated or gold-plated stakeholder preferences into external RFQs, forfeiting the primary upstream opportunity to reduce total cost before supplier bargaining begins.
- **PROOF:** Zerite Network ('How to apply COMMERCIAL NEGOTIATION to procurement and supply') stresses that procurement starts with internal demand-management negotiation over stakeholder needs and specifications—citing department laptop requests—as the main opportunity to reduce cost. ([source](https://www.youtube.com/watch?v=w1-vDBvqudM))

### `PROC-007` — aerospace_subcontracting (`ENCYC`)
- **DON'T:** DO NOT roll out a prototype airframe lacking major operating systems while simultaneously relying on unprecedented global subcontractor dispersion and novel composite/electrical integration.
- **WHEN:** Clean-sheet wide-body airliner development combining a first-of-kind composite primary airframe, expanded electrical systems, and heavily outsourced global subcontractor manufacturing.
- **WHY:** Rolling out an unintegrated airframe shell masks missing subsystem readiness; combined with global multi-tier subcontractor dependencies and novel composite/electrical integration risks, integration defects cascade into multi-year certification and delivery delays.
- **PROOF:** Boeing 787 Dreamliner program (launched April 2004 with a 50-aircraft All Nippon Airways order targeting 2008 entry; prototype rolled out July 8, 2007 without major operating systems; delayed until December 15, 2009 maiden flight and September 2011 first delivery). ([source](https://en.wikipedia.org/wiki/Boeing_787_Dreamliner))

### `PROC-008` — bid_rigging (`ENCYC`)
- **DON'T:** DO NOT treat subcontracting from a winning bidder back to losing co-bidders as benign post-award load-sharing.
- **WHEN:** Competitive call-for-bids procurement (such as public construction tenders) where losing bidders appear as subcontractors on the winning firm's contract.
- **WHY:** Subcontracting parts of the awarded work to losing bidders is a standard cartel compensation mechanism enabling firms to submit artificially non-competitive cover bids in exchange for guaranteed downstream revenue at inflated prices borne by taxpayers or buyers.
- **PROOF:** Government construction contract bid-rigging cartels documented in procurement enforcement, where winning bidders pay off losing co-conspirators by subcontracting portions of the awarded contract ("sharing the spoils"). ([source](https://en.wikipedia.org/wiki/Bid_rigging))

### `PROC-009` — bid_rigging (`ENCYC`)
- **DON'T:** NEVER audit a competitive call-for-bids in isolation without tracking cross-contract winner rotation and side-payments.
- **WHEN:** Repeated procurement cycles across multiple tenders or contracts involving an overlapping pool of suppliers or contractors.
- **WHY:** Colluding firms sustain uncompetitive pricing on any single tender by designating different members to win separate contracts or settling via cash side-payments, so single-tender compliance checks miss systematic market allocation.
- **PROOF:** Multi-tender bid-rigging and market-allocation schemes in public procurement where losing bidders are compensated via cash payments or designated wins on separate contracts. ([source](https://en.wikipedia.org/wiki/Bid_rigging))

### `PROC-010` — bid_rigging (`ENCYC`)
- **DON'T:** DO NOT limit bid-rigging detection solely to seller-side price inflation.
- **WHEN:** Call-for-bids or disposal auctions where competing firms act as buyers bidding to acquire contracts, goods, or assets.
- **WHY:** Buyer-side bid rigging reverses the price distortion—depressing winning bids below competitive levels via coordinated bid suppression or rotation—inflicting equivalent economic loss on the selling agency or public.
- **PROOF:** Procurement and auction bid-rigging schemes in which colluding buyers coordinate bids to obtain contracts or goods at artificially depressed prices. ([source](https://en.wikipedia.org/wiki/Bid_rigging))

### `PROC-011` — contract_force_majeure (`ENCYC`)
- **DON'T:** DO NOT invoke or draft force majeure expecting it to excuse non-performance caused by a party's own negligence or malfeasance.
- **WHEN:** Contractual non-performance where an external disruption coincides with inadequate preparation, operational neglect, or misconduct by the claiming party.
- **WHY:** Force majeure applies strictly to extraordinary occurrences beyond a party's reasonable control; any materially adverse effect on performance stemming from the party's own negligence or malfeasance voids the defense and leaves the party liable for breach.
- **PROOF:** Contract law force majeure doctrine excluding any inability to perform resulting from a party's own negligence or malfeasance. ([source](https://en.wikipedia.org/wiki/Force_majeure))

### `PROC-012` — contract_force_majeure (`ENCYC`)
- **DON'T:** NEVER rely on force majeure for ordinary weather or even severe natural hazards at a site with known exposure.
- **WHEN:** Performance or event contracts executed in environments with foreseeable weather or sited on a known flood plain or torrential-rain zone.
- **WHY:** Force majeure excludes the usual and natural consequences of external forces as well as foreseeable location-specific hazards, so even a damaging flash flood fails to qualify as force majeure if the venue was on a known flood plain.
- **PROOF:** Contract law force majeure precedent for outdoor public events distinguishing unforeseen flash floods from ordinary predictable rain and from venues sited on a known flood plain or torrential-rain area. ([source](https://en.wikipedia.org/wiki/Force_majeure))

### `PROC-013` — contract_force_majeure (`ENCYC`)
- **DON'T:** DO NOT assume force majeure overrides risks or cancellation triggers already expressly contemplated in the contract.
- **WHEN:** Contracts that contain explicit provisions permitting, requiring, or pricing cancellation for a specific contingency (e.g., rain clauses).
- **WHY:** Any circumstance specifically contemplated and allocated in the contract falls outside the scope of force majeure, forcing resolution under the contract's explicit cancellation or liability clause rather than suspending obligations.
- **PROOF:** Contract law force majeure rule excluding circumstances specifically contemplated in the agreement, such as outdoor event contracts explicitly permitting or requiring rain cancellation. ([source](https://en.wikipedia.org/wiki/Force_majeure))

### `PROC-014` — contract_force_majeure (`ENCYC`)
- **DON'T:** NEVER treat heightened operational difficulty short of material impossibility as valid force majeure.
- **WHEN:** Disruptions (such as unusually heavy rain) that make contractual fulfillment significantly more difficult or costly without making it impossible.
- **WHY:** Force majeure requires an irresistible force preventing fulfillment or making performance materially impossible; invoking it merely because performance became burdensome or significantly harder exposes the claiming party to breach liability.
- **PROOF:** Contract law and international law force majeure standards contrasting borderline heavy-rain difficulty with events making performance or international obligations materially impossible. ([source](https://en.wikipedia.org/wiki/Force_majeure))

### `PROC-015` — contract_force_majeure (`ENCYC`)
- **DON'T:** DO NOT treat a force majeure event as permanently extinguishing contractual obligations rather than temporarily suspending them.
- **WHEN:** Contract interruption caused by a qualifying temporary extraordinary event such as a labor strike, epidemic, or natural disaster.
- **WHY:** Most force majeure clauses only suspend performance for the duration of the qualifying event rather than terminating liability outright, so treating the contract as permanently excused puts the party in breach once normal conditions resume.
- **PROOF:** Commercial contract force majeure practice under which most clauses suspend non-performance for the duration of the event rather than excusing performance entirely. ([source](https://en.wikipedia.org/wiki/Force_majeure))

### `PROC-016` — incomplete_contracting (`ENCYC`)
- **DON'T:** NEVER sink noncontractible, relationship-specific investments before locking down quality specifications, delivery timelines, and unit quantities in an enforceable contract.
- **WHEN:** Bilateral transactions requiring relationship-specific upfront commitments where optimal quality specs, delivery schedules, or unit volumes cannot be determined with certainty beforehand.
- **WHY:** Once Party A commits relationship-specific capital to Party B under an incomplete contract, Party B acquires post-commitment bargaining leverage to "hold up" Party A for the value of that sunk commitment, inflicting severe economic loss and inducing chronic underinvestment.
- **PROOF:** Incomplete-contract hold-up problem in bilateral vendor-buyer transactions where ex-ante relationship-specific investments precede enforceable terms for quality, delivery time, and quantity. ([source](https://en.wikipedia.org/wiki/Hold-up_problem))

### `PROC-017` — procurement_collusion (`ENCYC`)
- **DON'T:** NEVER rely on vendor self-attestations of independence without auditing for hidden relationships, kickbacks, and market division.
- **WHEN:** Competitive sourcing, wage/price discovery, or vendor selection relying on multiple supposedly independent bidders or counterparties.
- **WHY:** Colluding parties secretly coordinate to fix prices or wages, divide markets, or exchange kickbacks while misrepresenting their independence; beyond distorting pricing, all acts effected by collusion are considered legally void, jeopardizing contract enforceability.
- **PROOF:** Legal and procurement collusion cases involving price/wage fixing, kickbacks, and misrepresentation of party independence where all acts effected by collusion are legally void. ([source](https://en.wikipedia.org/wiki/Collusion))

### `PROC-018` — project_scope_control (`ENCYC`)
- **DON'T:** NEVER assume upfront scope definition prevents scope creep and omit post-launch detection and change control.
- **WHEN:** Any active software, engineering, or government/military project after execution begins, where scope enlargement or feature additions accumulate.
- **WHY:** Scope creep occurs to some degree in every project and cannot be entirely prevented upfront; failing to monitor and actively manage scope changes after they appear allows uncontrolled growth that drives severe cost and schedule overruns and endangers project viability.
- **PROOF:** Software, engineering, and government/military project failures caused by unmanaged requirement creep, feature creep, and mission creep ("kitchen sink syndrome") producing budget and schedule overruns. ([source](https://en.wikipedia.org/wiki/Scope_creep))

### `PROC-019` — tender_design (`ENCYC`)
- **DON'T:** DO NOT issue a rigid price-and-quality Invitation to Tender (ITT) when the procurement requires vendors to propose an original, bespoke product or service.
- **WHEN:** Complex procurement where the buyer defines an organizational need but requires suppliers to architect an original solution.
- **WHY:** Invitations to Tender award contracts strictly on price and quality against a pre-fixed tender spec, stripping suppliers of the flexibility provided by an RFP reverse auction to propose original solutions aligned with the buyer's actual needs.
- **PROOF:** Complex procurement tender frameworks contrasting price-and-quality Invitations to Tender with flexible Requests for Proposal (RFPs). ([source](https://en.wikipedia.org/wiki/Request_for_proposal))

### `PROC-020` — trade_finance_lc (`ENCYC`)
- **DON'T:** NEVER rely on a documentary Letter of Credit (LC) to verify or guarantee the physical quality or completeness of delivered goods.
- **WHEN:** Cross-border trade settled via documentary credit against presentation of a bill of lading, commercial invoice, and insurance certificate.
- **WHY:** A bank's duty to pay is legally separate from the sales contract and turns solely on documentary compliance; if the seller presents compliant paperwork, the bank must pay even if the physical cargo is missing or poor quality (absent proven fraud).
- **PROOF:** Documentary credit principle under ICC UCP 600 and UCC Article 5 establishing that banks deal with documents, not goods, independent of the underlying sales contract. ([source](https://en.wikipedia.org/wiki/Letter_of_credit))

### `PROC-021` — trade_finance_lc (`ENCYC`)
- **DON'T:** DO NOT present shipping, invoice, or insurance documents under a Letter of Credit with minor discrepancies assuming substantial compliance will be paid.
- **WHEN:** Exporter presentation of shipment documents to an issuing or advising bank to draw funds under a Letter of Credit.
- **WHY:** Banks enforce strict compliance rather than substantial performance; any discrepancy against the LC text allows the bank to withhold payment unless corrected before expiry or waived by the buyer, leaving the seller unpaid after shipment.
- **PROOF:** ICC UCP 600 strict documentary compliance standard requiring bills of lading, invoices, and insurance certificates to match the credit's terms strictly. ([source](https://en.wikipedia.org/wiki/Letter_of_credit))

### `PROC-022` — trade_finance_lc (`ENCYC`)
- **DON'T:** NEVER treat an unconfirmed Letter of Credit as eliminating issuing-bank failure or sovereign/legal interference risk.
- **WHEN:** Cross-border exports where the buyer's issuing bank sits in an unfamiliar jurisdiction or carries institutional, legal, or sovereign risk.
- **WHY:** An LC shifts buyer payment default risk onto the issuing bank, but leaves the exporter exposed to issuing-bank insolvency and legal or government blocking actions unless an independent confirming bank adds its own promise to pay.
- **PROOF:** International trade finance structure under UCP 600 distinguishing unconfirmed issuing-bank credits from confirmed letters of credit carrying a second bank's independent promise to pay. ([source](https://en.wikipedia.org/wiki/Letter_of_credit))

### `PROC-023` — trade_finance_lc (`ENCYC`)
- **DON'T:** DO NOT assume ICC UCP 600 rules automatically govern a Letter of Credit without explicit incorporation.
- **WHEN:** Drafting or accepting a documentary credit or standby letter of credit in cross-border trade finance.
- **WHY:** UCP 600 is not self-executing statute and binds the credit only when expressly incorporated; omitting incorporation leaves documentary standards and bank obligations governed solely by divergent national laws.
- **PROOF:** ICC Uniform Customs and Practice for Documentary Credits (UCP 600, effective 2007), which applies only when parties include it in their arrangements alongside local statutes like UCC Article 5. ([source](https://en.wikipedia.org/wiki/Letter_of_credit))

### `PROC-024` — trade_incoterms (`ENCYC`)
- **DON'T:** NEVER rely on an Incoterms rule (including Incoterms 2020) to establish where legal title or ownership of goods transfers.
- **WHEN:** International sales and procurement contracts incorporating ICC three-letter Incoterms terms to govern cross-border shipment.
- **WHY:** Incoterms allocate transport responsibilities, costs, and risk of loss during delivery, but they never define where title passes; omitting a separate title-transfer clause leaves ownership, insolvency reclamation, and collateral rights ambiguous across jurisdictions.
- **PROOF:** ICC Incoterms rules (1936 through Incoterms 2020), which explicitly govern delivery tasks, costs, and risk transfer while excluding transfer of title to goods. ([source](https://en.wikipedia.org/wiki/Incoterms))

### `PROC-025` — trade_incoterms (`ENCYC`)
- **DON'T:** DO NOT treat an Incoterms trade term as concluding a sales contract or specifying price, currency, credit terms, or governing law.
- **WHEN:** International purchase orders or commercial quotes referencing a three-letter Incoterm in place of a full governing sales agreement.
- **WHY:** Incoterms do not themselves conclude a contract, determine price payable, currency, or credit terms, or select governing law; relying on a bare Incoterm leaves essential commercial and legal terms undefined and forces fallback to statutory rules such as CISG Article 66.
- **PROOF:** ICC Incoterms 2020 scope rules and CISG Article 66 supplementation for inadequate Incoterms specifications. ([source](https://en.wikipedia.org/wiki/Incoterms))

## Tier B — Behavioral, Cognitive & Social Mechanics (15)

### `PROC-036` — vendor_proprietary_metric_upsell (`PRIMARY`)
- **DON'T:** NEVER adopt a SaaS vendor's proprietary, vendor-invented diagnostic metrics into procurement KPIs or alerting baselines without independent verification.
- **WHEN:** When evaluating observability or analytics platforms that package proprietary scoring visualizations alongside standard telemetry.
- **WHY:** Vendors fabricate non-standard metrics (such as "un-monetized requests/second") paired with vendor-authored thresholds that frame normal traffic as a critical operational defect—whose packaged fix is conveniently sold by the same vendor for an additional licensing fee.
- **PROOF:** Practitioner dissection of observability vendors bundling fabricated metrics like "un-monetized requests/second" and self-serving threshold analyses to sell paid add-on licenses. ([source](https://news.ycombinator.com/item?id=38086082))

### `PROC-078` — supplier_contract_renegotiation (`PRIMARY`)
- **DON'T:** DO NOT open a supplier contract renewal with vague complaints ("deliveries were sometimes late"); confront the supplier with exact historical delay metrics (e.g., Q3 delays rising from 3 to 7 days) paired with next-year volume growth.
- **WHEN:** When renegotiating an incumbent supplier agreement after a year of delivery slippage and cost escalation.
- **WHY:** Vague, unquantified complaints frame the conversation as subjective friction rather than measurable breach, allowing the supplier to deflect accountability and withhold schedule guarantees or pricing concessions.
- **PROOF:** 10 Min For Supply Chain ("Purchasing Negotiation Skills : Do's & Don'ts") role-play on a packaging material renewal, contrasting vague delay complaints against exact Q3 delay telemetry (3 to 7 days) and 15% scaling forecasts. ([source](https://www.youtube.com/watch?v=Dv5JAR1sgaU))

### `PROC-079` — supplier_relationship_leverage (`PRIMARY`)
- **DON'T:** DO NOT dismiss a supplier's verified upstream cost pressures ("we can't help that, absorb the cost"); trade operational concessions like partial shipments or extended lead times to preserve unit pricing.
- **WHEN:** When an incumbent supplier raises verified fuel, labor, or capacity constraints during contract price negotiations.
- **WHY:** Refusing to adjust non-price operational levers forces unmitigated margin compression onto the supplier, which destroys goodwill and pushes your account to the back of the queue for priority capacity, crisis allocation, and flexible payment terms.
- **PROOF:** 10 Min For Supply Chain ("Purchasing Negotiation Skills : Do's & Don'ts") role-play on fuel and labor cost pressures, warning that forcing raw cost absorption forfeits priority capacity, crisis support, and extended payment terms. ([source](https://www.youtube.com/watch?v=Dv5JAR1sgaU))

### `PROC-082` — live_supplier_negotiation_tactics (`PRIMARY`)
- **DON'T:** DO NOT break strategic silence with self-sabotaging price concessions ("Actually, never mind, we could increase the price slightly") right after a supplier floats a conditional match (e.g., matching price for +10% volume).
- **WHEN:** During live commercial negotiations immediately after a supplier proposes a conditional price-match or pauses to gauge your reaction.
- **WHY:** Filling silence with unprompted concessions relieves the psychological pressure on the supplier, signaling eagerness and voluntarily surrendering margin you were already close to winning.
- **PROOF:** 10 Min For Supply Chain ("Purchasing Negotiation Skills : Do's & Don'ts") live negotiation role-play showing how talking past a supplier's 10%-volume price-match offer talks the buyer out of a favorable deal. ([source](https://www.youtube.com/watch?v=Dv5JAR1sgaU))

### `PROC-084` — supplier_batna_leverage (`PRIMARY`)
- **DON'T:** NEVER disclose to an incumbent supplier that you have no fallback ("You're our only supplier, we have no choice"); benchmark a competing quote (e.g., 8% lower) and reference your BATNA calmly while expressing preference to stay.
- **WHEN:** When renewing a contract with a critical incumbent supplier where switching carries operational friction.
- **WHY:** Admitting sole-source dependence strips away all competitive leverage, encouraging the incumbent to enforce unilateral price hikes and rigid terms because they know you cannot credibly walk away.
- **PROOF:** 10 Min For Supply Chain ("Purchasing Negotiation Skills : Do's & Don'ts") BATNA role-play contrasting the desperate admission "You're our only supplier" against citing a competing vendor's 8% lower benchmark. ([source](https://www.youtube.com/watch?v=Dv5JAR1sgaU))

### `PROC-085` — strategic_supplier_relationship_mgmt (`PRIMARY`)
- **DON'T:** DO NOT threaten to walk away aggressively ("If this doesn't go our way, we'll walk—plenty of fish in the sea") when negotiating multi-year strategic logistics or warehousing partnerships.
- **WHEN:** When negotiating multi-year operational agreements (such as a 3-year warehousing and distribution contract) that require shared KPIs and forecasting integration.
- **WHY:** Adversarial walk-away ultimatums alienate strategic partners, causing them to withhold collaborative forecasting tools, process innovation, and operational flexibility during downstream supply chain disruptions.
- **PROOF:** 10 Min For Supply Chain ("Purchasing Negotiation Skills : Do's & Don'ts") 3-year warehousing and distribution negotiation example warning that aggressive ultimatums destroy shared forecasting and long-term flexibility. ([source](https://www.youtube.com/watch?v=Dv5JAR1sgaU))

### `PROC-090` — negotiation_walkaway_discipline (`PRIMARY`)
- **DON'T:** DO NOT enter supplier negotiations assuming a signed deal is mandatory instead of maintaining a firm walk-away position.
- **WHEN:** When exchanging offers around diverging buyer and supplier positions where proposed compromises fail to meet your requirements.
- **WHY:** Believing negotiation must always produce a supply deal pressures buyers into bad compromises; recognizing that the outcome can be an agreement to walk away prevents locking the organization into unfavorable terms.
- **PROOF:** Zerite Network ('How to apply COMMERCIAL NEGOTIATION to procurement and supply') emphasizes that an agreement does not mean getting what you wanted and that holding a walk-away position is a valid and often necessary solution. ([source](https://www.youtube.com/watch?v=w1-vDBvqudM))

### `PROC-093` — negotiation_timing_leverage (`PRIMARY`)
- **DON'T:** DO NOT initiate supplier negotiations immediately when simply waiting and doing nothing will improve your bargaining position.
- **WHEN:** When market conditions, internal demand timelines, or external shifts are moving in your favor if engagement is deferred.
- **WHY:** Bargaining prematurely locks your team into weaker initial leverage and invites unnecessary concessions, whereas passive waiting naturally strengthens your position before any offer is exchanged.
- **PROOF:** Zerite Network ('How to apply COMMERCIAL NEGOTIATION to procurement and supply'), citing Lewicki, Saunders, Barry, and Minton ('Essentials of Negotiation'), advises avoiding negotiation whenever waiting and doing nothing will improve your position. ([source](https://www.youtube.com/watch?v=w1-vDBvqudM))

### `PROC-094` — supplier_bad_faith_screening (`PRIMARY`)
- **DON'T:** DO NOT continue negotiating with a supplier or counterparty that acts in bad faith or engages in unethical behavior.
- **WHEN:** When supplier conduct during sourcing or pre-contract discussions reveals deception, bad-faith tactics, or unethical practices.
- **WHY:** Commercial negotiation depends on good-faith resolution of diverging interests; bargaining with an unethical or bad-faith party exposes the buyer to manipulation, unfulfilled promises, and wasted cycle time on an untrustworthy relationship.
- **PROOF:** Zerite Network ('How to apply COMMERCIAL NEGOTIATION to procurement and supply'), citing Lewicki, Saunders, Barry, and Minton ('Essentials of Negotiation'), states that negotiation should be avoided if the other party acts in bad faith or unethically. ([source](https://www.youtube.com/watch?v=w1-vDBvqudM))

### `PROC-095` — negotiation_effort_triage (`PRIMARY`)
- **DON'T:** DO NOT launch a formal negotiation when the objective can be achieved without negotiating or is not worth the time and effort.
- **WHEN:** When evaluating minor purchases or straightforward terms where the expected upside is smaller than the transaction cost of bargaining.
- **WHY:** Expending commercial negotiation bandwidth on low-value objectives or issues achievable directly consumes scarce procurement time and delays higher-impact deals for negligible net return.
- **PROOF:** Zerite Network ('How to apply COMMERCIAL NEGOTIATION to procurement and supply'), citing Lewicki, Saunders, Barry, and Minton, warns to avoid negotiation if you can achieve the objective without it or if the objective is not worth the time and effort. ([source](https://www.youtube.com/watch?v=w1-vDBvqudM))

### `PROC-096` — batna_downside_protection (`PRIMARY`)
- **DON'T:** DO NOT enter a supplier negotiation when you risk losing too much by negotiating or already hold compelling walk-away alternatives.
- **WHEN:** When your organization possesses a strong alternative to a negotiated agreement or faces disproportionate exposure from bargaining.
- **WHY:** Negotiating from a position where engagement risks major downside or dilutes a superior walk-away alternative gives the counterparty unnecessary leverage to extract concessions you never needed to offer.
- **PROOF:** Zerite Network ('How to apply COMMERCIAL NEGOTIATION to procurement and supply'), citing Lewicki, Saunders, Barry, and Minton, specifies avoiding negotiation when you have compelling alternatives (a strong walk-away position) or risk losing too much by negotiating. ([source](https://www.youtube.com/watch?v=w1-vDBvqudM))

### `PROC-097` — strategic_supplier_alliances (`PRIMARY`)
- **DON'T:** DO NOT use adversarial short-range tactics when negotiating strategic collaborations such as joint ventures, R&D co-investment, or system integration.
- **WHEN:** During senior-level strategic negotiations defining long-range company direction, supply chain partnerships, or joint capability development.
- **WHY:** Strategic negotiations determine mutual competitive advantage and shared long-term direction; applying win-lose pressure instead of integrative collaboration destroys partner alignment and blocks joint value creation.
- **PROOF:** Zerite Network ('How to apply COMMERCIAL NEGOTIATION to procurement and supply') explains that strategic negotiations—such as joint ventures, supply chain strategy formulation, R&D co-investment, and system integration—must be integrative and collaborative rather than adversarial. ([source](https://www.youtube.com/watch?v=w1-vDBvqudM))

### `PROC-099` — tactical_sla_price_bargaining (`PRIMARY`)
- **DON'T:** DO NOT treat day-to-day tactical negotiations over unit prices, service levels, incentives, penalties, or disputes as non-adversarial.
- **WHEN:** During operational tactical negotiations covering supply contract pricing, SLA targets, penalty clauses, or commercial dispute resolution.
- **WHY:** At the tactical level both parties compete to maximize their own share of value gains and minimize their own share of risk; assuming benign win-win cooperation leaves your company absorbing hidden commercial risk and worse pricing.
- **PROOF:** Zerite Network ('How to apply COMMERCIAL NEGOTIATION to procurement and supply') characterizes tactical day-to-day negotiations on prices, service levels, incentives, penalties, and disputes as adversarial win-lose battles over value gains and risk allocation. ([source](https://www.youtube.com/watch?v=w1-vDBvqudM))

### `PROC-026` — agency_governance (`ENCYC`)
- **DON'T:** DO NOT assign a single agent or contractor to act for multiple principals without unified governance alignment.
- **WHEN:** Public-sector or multi-stakeholder engagements where multiple principals share authority over a single executing agent.
- **WHY:** The multiple-principal problem triggers a collective-action failure in governance: individual principals privately lobby or steer the agent toward narrow objectives, fracturing accountability and degrading collective outcomes.
- **PROOF:** Public-sector and organizational multiple-principal governance failures where competing principals lobby shared agents in their individual interests rather than collective goals. ([source](https://en.wikipedia.org/wiki/Principal%E2%80%93agent_problem))

### `PROC-027` — agency_governance (`ENCYC`)
- **DON'T:** NEVER delegate costly-to-observe, high-effort work to a self-interested agent on flat pay without performance measurement, bonding, or incentive alignment.
- **WHEN:** Delegated operations where the agent holds asymmetric information and tasks valuable to the principal are costly for the agent to perform and costly for the principal to observe.
- **WHY:** Information asymmetry and unaligned incentives induce moral hazard (hidden shirking) and adverse selection (hidden information), driving up agency costs as the agent avoids costly unobservable effort unless constrained by incentive pay, performance audits, or posted bonds.
- **PROOF:** Principal–agent moral hazard and adverse selection failures in corporate management, brokerage, and employment relationships lacking piece rates, profit sharing, efficiency wages, audits, or agent bonding. ([source](https://en.wikipedia.org/wiki/Principal%E2%80%93agent_problem))
